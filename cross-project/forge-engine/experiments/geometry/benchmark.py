#!/usr/bin/env python3
"""Local geometry fixture: closed solid boolean, explicit rejection, UV remap."""

import argparse
from collections import Counter
import hashlib
from importlib.metadata import version
import json
import math
from pathlib import Path
import platform
from statistics import median
import time

import manifold3d as manifold
import numpy as np
import xatlas


def read_mesh(solid):
    mesh = solid.to_mesh()
    # Manifold exposes read-only views; downstream bindings can require writable C arrays.
    return mesh.vert_properties[:, :3].copy(order="C"), mesh.tri_verts.copy(order="C")


def validate_closed(vertices, triangles):
    edge_count = Counter()
    edge_orientation = Counter()
    for triangle in triangles:
        points = [int(vertex) for vertex in triangle]
        assert len(set(points)) == 3, "triangle with repeated vertex"
        for first, second in zip(points, points[1:] + points[:1]):
            edge = tuple(sorted((first, second)))
            edge_count[edge] += 1
            edge_orientation[edge] += 1 if first < second else -1

    a, b, c = vertices[triangles].astype(np.float64).transpose(1, 0, 2)
    assert np.all(np.isfinite(vertices))
    assert np.all(np.linalg.norm(np.cross(b - a, c - a), axis=1) > 0)
    assert all(count == 2 for count in edge_count.values()), "open or nonmanifold edge"
    assert all(balance == 0 for balance in edge_orientation.values()), "inconsistent orientation"
    signed_volume = np.einsum("ij,ij->i", a, np.cross(b, c)).sum() / 6
    return float(signed_volume)


def fixtures():
    outer = manifold.Manifold.cube((2, 2, 2))
    overlap = manifold.Manifold.cube((2, 2, 2)).translate((1, .5, .5))
    cavity = manifold.Manifold.cube().translate((.5, .5, .5))
    touching = manifold.Manifold.cube((2, 2, 2)).translate((2, 0, 0))
    gap = 1e-4
    thin = manifold.Manifold.cube((2, 2, 2)).translate((2 - gap, 0, 0))
    return {
        "overlap_union": (lambda: outer + overlap, 13.75),
        "overlap_intersection": (lambda: outer ^ overlap, 2.25),
        "overlap_difference": (lambda: outer - overlap, 5.75),
        "internal_cavity": (lambda: outer - cavity, 7.0),
        "face_touching_union": (lambda: outer + touching, 16.0),
        "near_coplanar_intersection": (lambda: outer ^ thin, 4 * gap),
        "face_touching_intersection": (lambda: outer ^ touching, 0.0),
    }


def check_volume(operation, expected):
    result = operation()
    status = result.status()
    assert status == manifold.Error.NoError, str(status)
    vertices, faces = read_mesh(result)
    signed_volume = validate_closed(vertices, faces)
    assert math.isclose(signed_volume, expected, rel_tol=0, abs_tol=2e-6)
    assert math.isclose(result.volume(), expected, rel_tol=0, abs_tol=2e-6)
    assert result.is_empty() == (expected == 0.0)
    return vertices, faces, signed_volume


def timed(operation, repeats):
    durations = []
    output = operation()
    for _ in range(repeats):
        start = time.perf_counter_ns()
        operation()
        durations.append((time.perf_counter_ns() - start) / 1_000_000)
    return output, {"median_ms": median(durations), "min_ms": min(durations), "max_ms": max(durations)}


def cross(first, second):
    return first[0] * second[1] - first[1] * second[0]


def polygon_area(points):
    pairs = zip(points, points[1:] + points[:1])
    return abs(sum(cross(a, b) for a, b in pairs)) * 0.5


def clip_triangle(subject, clipper):
    # Convex polygon clipping, in UV units. Either winding of the clipper works.
    direction = math.copysign(1, cross(clipper[1] - clipper[0], clipper[2] - clipper[0]))
    points = list(subject)
    for first, second in zip(clipper, np.roll(clipper, -1, axis=0)):
        edge = second - first
        if not points:
            return []
        previous = points[-1]
        previous_distance = cross(edge, previous - first) * direction
        stage = []
        for point in points:
            distance = cross(edge, point - first) * direction
            if (previous_distance < 0) != (distance < 0):
                fraction = previous_distance / (previous_distance - distance)
                stage.append(previous + fraction * (point - previous))
            if distance >= 0:
                stage.append(point)
            previous = point
            previous_distance = distance
        points = stage
    return points


def atlas_result(vertices, faces):
    atlas = xatlas.Atlas()
    atlas.add_mesh(vertices, faces)
    options = xatlas.PackOptions()
    options.resolution = 512
    options.padding = 4
    atlas.generate(pack_options=options)
    mapping, triangles, coordinates = atlas[0]
    return atlas, mapping, triangles, coordinates


def check_atlas(vertices, faces, result):
    atlas, mapping, triangles, coordinates = result
    # xatlas may reorder faces and rotate winding-preserving tuples.
    def oriented_triangles(items):
        return Counter(
            min(tuple(row[offset:] + row[:offset]) for offset in range(3))
            for row in items.tolist()
        )

    assert oriented_triangles(mapping[triangles]) == oriented_triangles(faces)
    assert np.all(np.isfinite(coordinates))
    assert np.all((coordinates >= 0.0) & (coordinates <= 1.0))
    uv_triangles = coordinates[triangles].astype(np.float64)
    covered_area = 0.0
    overlap = 0.0
    for index, triangle in enumerate(uv_triangles):
        area = polygon_area(list(triangle))
        assert area > 1e-10
        covered_area += area
        for other in uv_triangles[index + 1:]:
            intersection = clip_triangle(triangle, other)
            if len(intersection) > 2:
                overlap = max(overlap, polygon_area(intersection))
    assert overlap <= 1e-8, overlap
    digest = hashlib.sha256(
        np.asarray(mapping, dtype="<u4").tobytes()
        + np.asarray(triangles, dtype="<u4").tobytes()
        + np.asarray(coordinates, dtype="<f4").tobytes()
    ).hexdigest()
    return {
        "source_vertices": len(vertices), "atlas_vertices": len(mapping),
        "triangles": len(triangles), "chart_count": atlas.chart_count,
        "atlas_count": atlas.atlas_count, "extent": [atlas.width, atlas.height],
        "requested_resolution": 512, "requested_padding_texels": 4,
        "covered_area_normalized": covered_area, "max_pair_overlap_normalized": overlap,
        "chart_map_sha256": digest,
    }


def write_uv_svg(path, result):
    _, _, triangles, coordinates = result
    elements = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 542">',
        '<rect x="0" y="0" width="520" height="542" fill="#141122"/>',
        '<rect x="8" y="30" width="504" height="504" fill="#1c192b" stroke="#ddc8ef"/>',
        '<text x="8" y="20" fill="#f4eafa" font-family="sans-serif" font-size="14">UV do sólido subtraído · xatlas</text>',
    ]
    for indices in triangles:
        points = " ".join(f"{8 + 504*u:.4f},{534 - 504*v:.4f}" for u, v in coordinates[indices])
        elements.append(f'<polygon points="{points}" fill="#4edea3" fill-opacity=".24" stroke="#4edea3" stroke-width="1"/>')
    elements.append("</svg>")
    path.write_text("\n".join(elements) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--repeats", type=int, default=31)
    args = parser.parse_args()
    if args.repeats < 2:
        parser.error("--repeats requires at least 2 measurements")
    args.out.mkdir(parents=True, exist_ok=True)

    operations = fixtures()
    results = {}
    for name, (operation, expected) in operations.items():
        measured, duration = timed(lambda: check_volume(operation, expected), args.repeats)
        vertices, triangles, volume = measured
        results[name] = {
            "expected_volume": expected, "measured_volume": volume, "vertices": len(vertices),
            "triangles": len(triangles), "timing_with_oracle": duration,
        }

    vertices, faces = read_mesh(manifold.Manifold.cube())
    open_solid = manifold.Manifold(manifold.Mesh(vertices, faces[:-1]))
    assert open_solid.status() == manifold.Error.NotManifold
    invalid_vertices = vertices.copy()
    invalid_vertices[0, 0] = float("nan")
    nonfinite = manifold.Manifold(manifold.Mesh(invalid_vertices, faces))
    assert nonfinite.status() == manifold.Error.NonFiniteVertex

    # Check the boolean artifact itself, including material-ready UV remap after CSG.
    difference = operations["overlap_difference"][0]()
    vertices, faces = read_mesh(difference)
    uv_fixture, duration = timed(lambda: atlas_result(vertices, faces), args.repeats)
    uv_summary = check_atlas(vertices, faces, uv_fixture)
    repeated_uv = check_atlas(vertices, faces, atlas_result(vertices, faces))
    uv_summary["second_run_same_uv_index_hash"] = (
        repeated_uv["chart_map_sha256"] == uv_summary["chart_map_sha256"]
    )
    uv_summary["timing_generate_and_read"] = duration
    write_uv_svg(args.out / "atlas.svg", uv_fixture)
    output = {
        "fixture": "solid-csg-and-uv-v1",
        "runtime": {"python": platform.python_version(), "os": platform.platform(), "backend": "CPU"},
        "dependencies": {name: version(name) for name in ("manifold3d", "xatlas", "numpy")},
        "warm_measured_repeats": args.repeats,
        "analytic_boolean": results,
        "rejected_inputs": {"one_missing_triangle": str(open_solid.status()), "nan_position": str(nonfinite.status())},
        "difference_uv_atlas": uv_summary,
    }
    (args.out / "result.json").write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
