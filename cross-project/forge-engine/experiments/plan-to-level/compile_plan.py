"""Compile a synthetic two-room plan to editable glTF and deterministic QA receipts."""
import argparse
import base64
import copy
import hashlib
import json
import math
import struct
from collections import deque
from pathlib import Path

RADIUS = 0.30
STEP = 0.20
MATERIALS = {
    "concrete": [0.55, 0.54, 0.47, 1],
    "floor": [0.31, 0.26, 0.21, 1],
    "paint": [0.20, 0.46, 0.49, 1],
    "wood": [0.45, 0.26, 0.13, 1],
    "metal": [0.20, 0.21, 0.24, 1],
}
SCENARIOS = ("base", "revised", "narrow", "locked", "orphan", "conflict")


def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2) + "\n",
                    encoding="utf-8")


def box(name, center, dimensions, material, collider=True):
    return {"id": name, "position": list(center), "size": list(dimensions),
            "material": material, "collider": collider}


def wall_parts(name, wall, material):
    x0, z0, x1, z1 = wall["edge"]
    vertical = x0 == x1 and z1 > z0
    if not vertical and not (z0 == z1 and x1 > x0):
        raise ValueError(f"{name}: expected ascending axis-aligned edge")
    length = z1 - z0 if vertical else x1 - x0
    height = wall["height"]
    thickness = wall["thickness"]
    if min(height, thickness) <= 0:
        raise ValueError(f"{name}: nonpositive wall dimension")
    parts = []

    def segment(tag, a, b, bottom, top, mat=material):
        if b <= a or top <= bottom:
            return
        u = (a + b) / 2
        point = (x0 if vertical else x0 + u,
                 (bottom + top) / 2, z0 + u if vertical else z0)
        dimensions = (thickness if vertical else b - a, top - bottom,
                      b - a if vertical else thickness)
        parts.append(box(f"wall_{name}_{tag}", point, dimensions, mat))

    cursor, prior = 0, "start"
    names = set()
    for hole in sorted(wall["openings"], key=lambda x: x["span"][0]):
        a, b = hole["span"]
        bottom, top = hole["heights"]
        key = hole["id"]
        if not cursor <= a < b <= length or not 0 <= bottom < top <= height or key in names:
            raise ValueError(f"{name}: invalid or overlapping opening {key}")
        names.add(key)
        segment(f"{prior}_to_{key}", cursor, a, 0, height)
        segment(f"{key}_sill", a, b, 0, bottom)
        segment(f"{key}_lintel", a, b, top, height)
        if hole.get("locked", False):
            segment(f"{key}_leaf", a, b, bottom, top, "wood")
        cursor, prior = b, key
    segment(f"{prior}_to_end", cursor, length, 0, height)
    return parts


def make_plan(source, scenario):
    plan = copy.deepcopy(source["plan"])
    edits = copy.deepcopy(source["edits"])
    door = plan["walls"]["divider"]["openings"][0]
    if scenario == "revised":
        plan["revision"] = 2
        plan["walls"]["divider"]["edge"] = [5.5, 0, 5.5, 5]
        plan["rooms"]["left"][2] = 5.5
        plan["rooms"]["right"][0] = 5.5
    if scenario == "narrow":
        door["span"] = [2.375, 2.825]
    if scenario == "locked":
        door["locked"] = True
    if scenario == "orphan":
        del plan["assets"]["desk"]
    if scenario == "conflict":
        edits["assets"]["desk"]["local"] = [4.95, 1]
    return plan, edits


def intersects(a, b):
    return all(abs(x - y) * 2 < width + length - 1e-8
               for x, y, width, length in zip(a["position"], b["position"], a["size"], b["size"]))


def build(plan, edits):
    parts, diagnostics = [], []
    for name, wall in sorted(plan["walls"].items()):
        finish = edits["walls"].get(name, wall["material"])
        parts.extend(wall_parts(name, wall, finish))
    walls = list(parts)
    for room_id, (x0, z0, x1, z1) in sorted(plan["rooms"].items()):
        if not x0 < x1 or not z0 < z1:
            raise ValueError(f"invalid bounds for {room_id}")
        parts.append(box(f"floor_{room_id}", ((x0 + x1) / 2, -0.1, (z0 + z1) / 2),
                         (x1 - x0, 0.2, z1 - z0), "floor", False))
    for asset_id, data in sorted(plan["assets"].items()):
        room = plan["rooms"].get(data["room"])
        if room is None:
            diagnostics.append({"code": "MISSING_ROOM", "id": asset_id})
            continue
        x0, z0, _, _ = room
        override = edits["assets"].get(asset_id, {})
        x, z = override.get("local", data["local"])
        size = data["size"]
        part = box(f"asset_{asset_id}", (x0 + x, size[1] / 2, z0 + z), size,
                   override.get("material", data["material"]))
        parts.append(part)
        if any(intersects(part, wall) for wall in walls):
            diagnostics.append({"code": "ASSET_WALL_OVERLAP", "id": asset_id})
    for key in ("assets", "walls"):
        for missing in sorted(edits[key].keys() - plan[key].keys()):
            diagnostics.append({"code": "ORPHAN_OVERRIDE", "id": missing, "kind": key})
    return parts, diagnostics


def route(plan, parts, start, target):
    bounds = [(p["position"], p["size"]) for p in parts if p["collider"] and
              p["position"][1] - p["size"][1] / 2 < 1.6]

    def grid(point):
        return tuple(round(v / STEP) for v in point)

    def clear(cell):
        x, z = (v * STEP for v in cell)
        if not any(x0 <= x <= x1 and z0 <= z <= z1 for x0, z0, x1, z1 in plan["rooms"].values()):
            return False
        for (cx, _, cz), (w, _, d) in bounds:
            distance = math.hypot(max(abs(x - cx) - w / 2, 0), max(abs(z - cz) - d / 2, 0))
            if distance < RADIUS:
                return False
        return True

    first, end = grid(start), grid(target)
    if not clear(first) or not clear(end):
        return []
    previous = {first: None}
    queue = deque([first])
    while queue:
        a = queue.popleft()
        if a == end:
            points = []
            while a is not None:
                points.append([round(v * STEP, 4) for v in a])
                a = previous[a]
            return list(reversed(points))
        for dx, dz in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            nxt = a[0] + dx, a[1] + dz
            if nxt not in previous and clear(nxt):
                previous[nxt] = a
                queue.append(nxt)
    return []


def export_gltf(parts, plan):
    # Outward face normals and CCW winding for a centered unit cube.
    faces = [
        ((1, 0, 0), [(1,-1,-1),(1,1,-1),(1,1,1),(1,-1,1)]),
        ((-1, 0, 0), [(-1,-1,1),(-1,1,1),(-1,1,-1),(-1,-1,-1)]),
        ((0, 1, 0), [(-1,1,-1),(-1,1,1),(1,1,1),(1,1,-1)]),
        ((0, -1, 0), [(-1,-1,1),(-1,-1,-1),(1,-1,-1),(1,-1,1)]),
        ((0, 0, 1), [(1,-1,1),(1,1,1),(-1,1,1),(-1,-1,1)]),
        ((0, 0, -1), [(-1,-1,-1),(-1,1,-1),(1,1,-1),(1,-1,-1)]),
    ]
    positions = [f / 2 for _, quad in faces for corner in quad for f in corner]
    normals = [f for normal, quad in faces for _ in quad for f in normal]
    indices = [i * 4 + x for i in range(6) for x in (0, 1, 2, 0, 2, 3)]
    payloads = [struct.pack("<72f", *positions), struct.pack("<72f", *normals),
                struct.pack("<36H", *indices)]
    views, start = [], 0
    for chunk, target in zip(payloads, [34962, 34962, 34963]):
        views.append({"buffer": 0, "byteOffset": start, "byteLength": len(chunk), "target": target})
        start += len(chunk)
    keys = sorted({part["material"] for part in parts})
    materials = [{"name": key, "pbrMetallicRoughness": {"baseColorFactor": MATERIALS[key],
                                                        "metallicFactor": 0, "roughnessFactor": 0.7}}
                 for key in keys]
    meshes = [{"primitives": [{"attributes": {"POSITION": 0, "NORMAL": 1},
                               "indices": 2, "material": i}]} for i in range(len(keys))]
    nodes = [{"name": p["id"], "translation": p["position"], "scale": p["size"],
              "mesh": keys.index(p["material"]), "extras": {"collider": p["collider"]}} for p in parts]
    for camera in plan["cameras"]:
        px, py, pz = camera["position"]
        tx, ty, tz = camera["look"]
        yaw = math.atan2(px - tx, pz - tz) / 2
        pitch = -math.atan2(py - ty, math.hypot(px - tx, pz - tz)) / 2
        rotation = [math.sin(pitch) * math.cos(yaw), math.sin(yaw) * math.cos(pitch),
                    -math.sin(yaw) * math.sin(pitch), math.cos(yaw) * math.cos(pitch)]
        nodes.append({"name": camera["id"], "translation": camera["position"],
                      "rotation": rotation, "camera": 0})
    nodes.append({"name": "key_light", "translation": plan["light"],
                  "extensions": {"KHR_lights_punctual": {"light": 0}}})
    return {"asset": {"version": "2.0", "generator": "Lia Research synthetic plan"},
            "scene": 0, "scenes": [{"nodes": list(range(len(nodes)))}], "nodes": nodes,
            "meshes": meshes, "materials": materials, "bufferViews": views,
            "buffers": [{"byteLength": start, "uri": "data:application/octet-stream;base64," +
                         base64.b64encode(b"".join(payloads)).decode()}],
            "accessors": [{"bufferView": 0, "componentType": 5126, "type": "VEC3", "count": 24,
                           "min": [-0.5, -0.5, -0.5], "max": [0.5, 0.5, 0.5]},
                          {"bufferView": 1, "componentType": 5126, "type": "VEC3", "count": 24},
                          {"bufferView": 2, "componentType": 5123, "type": "SCALAR", "count": 36}],
            "cameras": [{"type": "perspective", "perspective": {"yfov": 0.72, "znear": 0.05}}],
            "extensionsUsed": ["KHR_lights_punctual"],
            "extensions": {"KHR_lights_punctual": {"lights": [{"type": "point", "intensity": 42}]}}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    source = json.loads(Path(__file__).with_name("fixture.json").read_text(encoding="utf-8"))
    args.out.mkdir(parents=True, exist_ok=True)
    results = {}
    for name in SCENARIOS:
        plan, edits = make_plan(source, name)
        parts, diagnostics = build(plan, edits)
        ids = {asset["id"]: asset for asset in parts}
        assert len(parts) == len(ids), "duplicate IDs"
        path = route(plan, parts, plan["start"], plan["goal"])
        receipt = {"case": name, "revision": plan["revision"], "parts": parts,
                   "route_xz": path, "start": plan["start"], "goal": plan["goal"],
                   "radius": RADIUS, "preview_only": bool(diagnostics), "diagnostics": diagnostics}
        # A rejected input can keep a QA receipt but cannot silently export a scene.
        gltf_path = args.out / f"{name}.gltf"
        if not diagnostics:
            write_json(gltf_path, export_gltf(parts, plan))
        elif gltf_path.exists():
            raise RuntimeError(f"Use a clean output folder for rejected case {name}")
        write_json(args.out / f"{name}.json", receipt)
        results[name] = {"boxes": len(parts), "route_nodes": len(path), "diagnostics": diagnostics,
                         "asset_positions": {k: v["position"] for k, v in ids.items()
                                             if k.startswith("asset_")},
                         "wall_materials": sorted({v["material"] for k, v in ids.items()
                                                   if k.startswith("wall_divider_")}),
                         "gltf_sha256": hashlib.sha256(gltf_path.read_bytes()).hexdigest()
                         if gltf_path.exists() else None}
    assert results["base"]["route_nodes"] > 0 and results["revised"]["route_nodes"] > 0
    assert not results["narrow"]["route_nodes"] and not results["locked"]["route_nodes"]
    assert [x["code"] for x in results["orphan"]["diagnostics"]] == ["ORPHAN_OVERRIDE"]
    assert [x["code"] for x in results["conflict"]["diagnostics"]] == ["ASSET_WALL_OVERLAP"]
    base, revised = results["base"], results["revised"]
    assert base["asset_positions"]["asset_desk"] == revised["asset_positions"]["asset_desk"]
    old, new = base["asset_positions"]["asset_shelf"], revised["asset_positions"]["asset_shelf"]
    assert new == [old[0] + 0.5, old[1], old[2]]
    assert base["wall_materials"] == revised["wall_materials"] == ["paint"]
    write_json(args.out / "compile-results.json", results)


if __name__ == "__main__":
    main()
