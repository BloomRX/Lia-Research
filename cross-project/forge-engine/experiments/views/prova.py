#!/usr/bin/env python3
"""Projeção UV e amostragem de sprites. Fixture e código originais, Python 3.10+."""
import argparse
import hashlib
import json
import math
import struct
import zlib
from pathlib import Path

SIZE = 96
SPAN = 5.2
ISLAND = 20
GUTTER = 2
TRANSPARENT = (0, 0, 0, 0)
CAMERAS = (
    ("frente enviesada", (1, -0.06, 0.28), (46, -30, 25), .18),
    ("direita", (0.10, 1, 0.36), (4, 2, -2), 1),
    ("costas", (-1, 0.16, 0.31), (-3, 4, 3), 1),
    ("esquerda", (0.12, -1, 0.49), (2, -3, 4), 1),
    ("acima", (0.31, 0.20, 1), (-4, 1, 2), 1),
    ("oblíqua", (1, 0.65, 0.45), (3, 0, -2), .92),
)
RESERVED = (
    ("diagonal", (0.83, -0.71, 0.39)),
    ("por baixo", (0.59, -0.25, -0.97)),
)
# Volumes sobrepostos produzem oclusão e silhueta assimétrica. Cores em espaço
# linear simplificado de 8 bits para isolar pesos e transparência.
BOXES = (
    ("corpo", (-.67, -.66, -.88), (.52, .64, .48), (47, 134, 169)),
    ("capuz", (-.53, -.51, .46), (.67, .62, 1.17), (126, 90, 164)),
    ("viseira", (.60, -.33, .60), (.79, .28, .96), (36, 202, 180)),
    ("satélite", (-.40, .53, -.63), (.14, 1.03, .39), (192, 104, 63)),
    ("bota", (-.52, -.49, -1.16), (.62, .46, -.81), (71, 84, 144)),
)


def norm(v):
    length = math.sqrt(sum(x*x for x in v))
    return tuple(x/length for x in v)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def cross(a, b):
    ax, ay, az = a
    bx, by, bz = b
    return (ay*bz-az*by, az*bx-ax*bz, ax*by-ay*bx)


def clamp(value):
    return min(255, max(0, round(value)))


def basis(vector):
    outward = norm(vector)
    right = norm(cross((0, 0, 1), outward))
    return outward, right, cross(outward, right)


def world_to_uv(point, box, face):
    lo, hi = BOXES[box][1:3]
    dimensions = [axis for axis in range(3) if axis != face // 2]
    return tuple(min(1., max(0., (point[i]-lo[i])/(hi[i]-lo[i]))) for i in dimensions)


def uv_to_world(u, v, box, face):
    lo, hi = BOXES[box][1:3]
    fixed = face // 2
    point = [0.] * 3
    point[fixed] = lo[fixed] if face % 2 else hi[fixed]
    for dim, fraction in zip((axis for axis in range(3) if axis != fixed), (u, v)):
        point[dim] = lo[dim] + fraction*(hi[dim]-lo[dim])
    return tuple(point)


def sample_true(box, face, u, v):
    if face == 0 and box == 2 and .20 <= u < .45 and .21 <= v < .66:
        return (230, 219, 89)
    if face == 2 and box == 3 and .28 < u < .81 and .18 < v < .72:
        return (234, 193, 89)
    base = BOXES[box][3]
    shift = (u - .5)*27 + (v - .5)*18 + (face - 2.5)*6
    grid = (int(u*4) + int(v*4)) % 2 * 19
    return tuple(clamp(c + shift + grid) for c in base)


def cast(plane_x, plane_y, axes):
    outward, right, up = axes
    origin = tuple(8 * out + plane_x * r + plane_y * u for out, r, u in zip(outward, right, up))
    direction = tuple(-x for x in outward)
    closest = math.inf
    result = None
    for box, (_, lo, hi, _) in enumerate(BOXES):
        near, far = -math.inf, math.inf
        face = None
        for axis, d in enumerate(direction):
            pos = origin[axis]
            if abs(d) < 1e-10:
                if pos < lo[axis] or pos > hi[axis]:
                    break
                continue
            start = (lo[axis] - pos) / d
            end = (hi[axis] - pos) / d
            enter_face = axis*2 + int(d > 0)
            if start > end:
                start, end = end, start
            if start > near:
                near, face = start, enter_face
            far = min(far, end)
            if far < near:
                break
        else:
            if 0 <= near < closest and face is not None:
                closest = near
                point = tuple(pos + near*d for pos, d in zip(origin, direction))
                result = (box, face, *world_to_uv(point, box, face))
    return result


def camera_image(vector, bias=(0, 0, 0)):
    axes = basis(vector)
    color = []
    ids = []
    for j in range(SIZE):
        y = SPAN * (.5 - (j + .5) / SIZE)
        for i in range(SIZE):
            x = SPAN * ((i+.5) / SIZE - .5)
            hit = cast(x, y, axes)
            ids.append(hit)
            if hit is None:
                color.append(TRANSPARENT)
            else:
                color.append(tuple(clamp(c+d) for c, d in zip(sample_true(*hit), bias)) + (255,))
    return axes, color, ids


def average(samples):
    if not samples:
        return TRANSPARENT
    divisor = sum(weight for _, weight in samples)
    return tuple(clamp(sum(rgb[k]*weight for rgb, weight in samples)/divisor) for k in range(3))+(255,)


def candidate(point, box, face, camera, *, checked):
    axes, colors, ids, confidence = camera
    outward, right, up = axes
    x, y = dot(point, right), dot(point, up)
    u, v = int((x/SPAN + .5) * SIZE), int((.5-y/SPAN) * SIZE)
    if not (0 <= u < SIZE and 0 <= v < SIZE):
        return None
    rgba, pixel_hit = colors[v*SIZE+u], ids[v*SIZE+u]
    if rgba[3] == 0:
        return None
    if not checked:
        return rgba, 1.
    facing = outward[face // 2] * (-1 if face % 2 else 1)
    if facing <= 0.06 or pixel_hit[:2] != (box, face):
        return None
    hit = cast(x, y, axes)
    if hit is None or hit[:2] != (box, face):
        return None
    return rgba, facing**2 * confidence


def protected_region(box, face, i, j):
    return box == 2 and face == 0 and 4 <= i <= 7 and 5 <= j <= 12


def bake(cameras):
    methods = {name: {} for name in ("truth", "mean", "visible", "weighted", "with-paint", "coverage")}
    protected = {}
    for box in range(len(BOXES)):
        for face in range(6):
            for j in range(ISLAND):
                for i in range(ISLAND):
                    idx = (box, face, i, j)
                    u, v = (i+.5)/ISLAND, (j+.5)/ISLAND
                    true = sample_true(box, face, u, v)+(255,)
                    p = uv_to_world(u, v, box, face)
                    naive = [obs for cam in cameras if (obs := candidate(p, box, face, cam, checked=False))]
                    allowed = [obs for cam in cameras if (obs := candidate(p, box, face, cam, checked=True))]
                    methods["truth"][idx] = true
                    methods["mean"][idx] = average(naive)
                    methods["visible"][idx] = average([(rgb, 1.) for rgb, _ in allowed])
                    methods["weighted"][idx] = average(allowed)
                    methods["coverage"][idx] = ((55*min(4, len(allowed)), 219, 177, 255)
                                                    if allowed else (65, 37, 69, 255))
                    if protected_region(*idx):
                        protected[idx] = true
    methods["with-paint"] = methods["weighted"] | protected
    return methods, protected


def png(path, size, pixels):
    def chunk(key, data):
        return (struct.pack(">I", len(data)) + key + data
                + struct.pack(">I", zlib.crc32(key+data) & 0xffffffff))

    w, h = size
    assert len(pixels) == w*h
    rows = b"".join(b"\0"+bytes(c for px in pixels[i:i+w] for c in px) for i in range(0, len(pixels), w))
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">2I5B", w, h, 8, 6, 0, 0, 0))
                     + chunk(b"IDAT", zlib.compress(rows, 9)) + chunk(b"IEND", b""))


def uv_pixels(atlas):
    tile = ISLAND+2*GUTTER
    layout = []
    for y in range(tile*len(BOXES)):
        box, j = divmod(y, tile)
        for x in range(tile*6):
            face, i = divmod(x, tile)
            ii, jj = min(ISLAND-1,max(0,i-GUTTER)), min(ISLAND-1,max(0,j-GUTTER))
            layout.append(atlas[(box, face, ii, jj)])
    return (tile*6, tile*len(BOXES)), layout


def pixels_from_atlas(atlas, ids):
    output = []
    for hit in ids:
        if hit is None:
            output.append(TRANSPARENT)
        else:
            box, face, u, v = hit
            idx = (box, face, min(ISLAND-1, int(u*ISLAND)), min(ISLAND-1, int(v*ISLAND)))
            output.append(atlas[idx])
    return output


def summarize(oracle, trial, geometry, valid):
    covered = [i for i in geometry if trial[i][3]]
    comparable = [i for i in covered if i in valid]
    def error(indices):
        return round(sum(abs(oracle[i][k] - trial[i][k]) for i in indices for k in range(3))
                     / (len(indices)*3), 4) if indices else None
    return {"surface_samples":len(geometry), "covered":len(covered), "missing":len(geometry)-len(covered),
            "accepted_where_visibility_unproven":sum(i not in valid for i in covered),
            "rgb_mae_known_0_255":error(comparable),
            "rgb_mae_all_geometric_0_255":error(geometry)}


def alpha_resize(source):
    backgrounds = [(28, 25, 36), (229, 221, 211)]
    def composite(pixel, bg):
        return tuple(pixel[k]*(pixel[3]/255) + bg[k]*(1-pixel[3]/255) for k in range(3))
    errors = {"straight":[0., 0.], "premultiplied":[0., 0.]}
    outputs = {"straight":[], "premultiplied":[]}
    count_edges = 0
    for j in range(0, SIZE, 2):
        for i in range(0, SIZE, 2):
            samples = [source[(j+dy)*SIZE+i+dx] for dy in range(2) for dx in range(2)]
            alpha = sum(p[3] for p in samples)
            a = clamp(alpha/4)
            rgb = tuple(clamp(sum(p[k] for p in samples)/4) for k in range(3))
            outputs["straight"].append(rgb+(a,))
            mixed = tuple(clamp(sum(p[k]*p[3] for p in samples)/alpha) for k in range(3)) if alpha else (0, 0, 0)
            outputs["premultiplied"].append(mixed+(a,))
            if 0 < alpha < 4*255:
                count_edges += 1
                for index, bg in enumerate(backgrounds):
                    truth = list(zip(*(composite(p, bg) for p in samples)))
                    oracle = [sum(chans)/4 for chans in truth]
                    for method, pixels in outputs.items():
                        observed = composite(pixels[-1], bg)
                        errors[method][index] += sum(abs(ob - want) for ob, want in zip(observed, oracle))
    return outputs, {"edge_pixels":count_edges, "backgrounds_rgb": backgrounds,
                     "edge_composited_mae_0_255":{
                          key:[round(value/(3*count_edges),4) for value in vals] for key, vals in errors.items()
                     }}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    out = parser.parse_args().out
    out.mkdir(parents=True, exist_ok=True)
    cameras = [(*camera_image(vector, bias), confidence) for _, vector, bias, confidence in CAMERAS]
    methods, protected = bake(cameras)
    truth = methods["truth"]
    reliable = {i for i, p in methods["weighted"].items() if p[3]}
    variants = ("mean", "visible", "weighted", "with-paint")
    atlas_result = {key:summarize(truth, methods[key], list(truth), reliable) for key in variants}
    assert atlas_result["mean"]["accepted_where_visibility_unproven"] > 0
    assert atlas_result["weighted"]["rgb_mae_known_0_255"] < atlas_result["visible"]["rgb_mae_known_0_255"]
    assert atlas_result["weighted"]["accepted_where_visibility_unproven"] == 0
    unrelated = set(truth)-set(protected)
    assert all(methods["weighted"][i] == methods["with-paint"][i] for i in unrelated)
    assert all(methods["with-paint"][i] == protected[i] for i in protected)
    for key in ("truth", "mean", "weighted", "with-paint", "coverage"):
        dimensions, pixels = uv_pixels(methods[key])
        png(out/f"atlas-{key}.png", dimensions, pixels)
    sprite_frames = []
    reserved_result = {}
    edge_result = None
    for num, (name, vector) in enumerate(RESERVED):
        _, oracle, ids = camera_image(vector)
        geometry = [i for i, hit in enumerate(ids) if hit is not None]
        frames = {key:pixels_from_atlas(methods[key], ids) for key in variants}
        valid = {i for i in geometry if frames["weighted"][i][3]}
        predicted = {key:summarize(oracle, p, geometry, valid) for key, p in frames.items()}
        reserved_result[name] = predicted
        sprite_frames.append((oracle, frames["mean"], frames["weighted"]))
        if num == 0:
            samples, edge_result = alpha_resize(oracle)
            for method, pixels in samples.items():
                png(out/f"sprite-edge-{method}.png", (SIZE//2,SIZE//2), pixels)
            edge_result["decoded_rgba8_sha256"] = {
                key:hashlib.sha256(bytes(c for px in pixels for c in px)).hexdigest()
                for key, pixels in samples.items()
            }
            assert max(edge_result["edge_composited_mae_0_255"]["premultiplied"]) < .32
            assert min(edge_result["edge_composited_mae_0_255"]["straight"]) > 5
            assert predicted["weighted"]["rgb_mae_known_0_255"] < predicted["mean"]["rgb_mae_known_0_255"]
        else:
            assert len(valid) < .7 * len(geometry)
    sprites = []
    for row in sprite_frames:
        for y in range(SIZE):
            for pixels in row:
                sprites.extend(pixels[y*SIZE:(y+1)*SIZE])
    png(out/"sprites-reserved.png", (SIZE*3, len(RESERVED)*SIZE), sprites)
    result = {
        "atlas": atlas_result,
        "reserved": reserved_result,
        "alpha": edge_result,
        "protected": {"texels":len(protected), "unchanged_elsewhere":len(unrelated),
                       "changed_in_protected_by_paint":sum(methods["with-paint"][i]!=methods["weighted"][i] for i in protected)},
        "fixture": {"faces":len(BOXES)*6, "island_texels":[ISLAND,ISLAND], "gutter_px":GUTTER,
                    "camera_raster_px":[SIZE,SIZE], "source_cameras":CAMERAS, "reserved_cameras":RESERVED,
                    "color_space":"Valores lineares simulados em 8 bits, sem iluminação real"},
        "artifacts_sha256": {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(out.glob("*.png"))},
    }
    (out/"result.json").write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n", encoding="utf8")


if __name__ == "__main__":
    main()
