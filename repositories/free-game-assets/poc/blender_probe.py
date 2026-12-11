"""Measure the GLB and four extracted FBX pieces from Blender in background mode."""
import json
import math
from pathlib import Path
import sys

import bpy


def mesh_stats():
    objects = [obj for obj in bpy.context.scene.objects if obj.type == "MESH"]
    assert objects
    coords = [obj.matrix_world @ vertex.co for obj in objects for vertex in obj.data.vertices]
    lo = [min(v[i] for v in coords) for i in range(3)]
    hi = [max(v[i] for v in coords) for i in range(3)]
    triangles = 0
    for obj in objects:
        obj.data.calc_loop_triangles()
        triangles += len(obj.data.loop_triangles)
    layer_histogram = {}
    degenerate = nonfinite = uv_triangles = 0
    for obj in objects:
        mesh = obj.data
        count = len(mesh.uv_layers)
        layer_histogram[count] = layer_histogram.get(count, 0) + 1
        if not count:
            continue
        first = mesh.uv_layers[0].data
        for tri in mesh.loop_triangles:
            points = [first[index].uv for index in tri.loops]
            if not all(math.isfinite(c) for point in points for c in point):
                nonfinite += 1
                continue
            a, b, c = points
            cross = (b.x - a.x) * (c.y - a.y) - (b.y - a.y) * (c.x - a.x)
            uv_triangles += 1
            if abs(cross) < 1e-12:
                degenerate += 1
    return {
        "mesh_objects": len(objects),
        "triangles": triangles,
        "bounds_blender_m": [round(high - low, 6) for low, high in zip(lo, hi)],
        "min_blender_m": [round(x, 6) for x in lo],
        "mesh_objects_by_uv_layers": layer_histogram,
        "triangles_with_finite_uv0": uv_triangles,
        "degenerate_uv0_triangles": degenerate,
        "nonfinite_uv0_triangles": nonfinite,
        "material_slots": sorted({s.material.name for obj in objects for s in obj.material_slots if s.material}),
        "image_count": sum(img.source in {"FILE", "GENERATED"} for img in bpy.data.images
                           if img.name not in {"Render Result", "Viewer Node"}),
    }


root = Path(sys.argv[sys.argv.index("--") + 1])
bpy.ops.wm.read_factory_settings(use_empty=True)
result = {"blender": bpy.app.version_string, "fbx_pieces": {}}
glb = root / "downloads" / "anime-axe-kit.glb"
assert bpy.ops.import_scene.gltf(filepath=str(glb)) == {"FINISHED"}
result["glb"] = mesh_stats()
for path in sorted((root / "fbx").glob("*.fbx")):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    assert bpy.ops.import_scene.fbx(filepath=str(path), use_image_search=False) == {"FINISHED"}
    result["fbx_pieces"][path.stem] = mesh_stats()
assert len(result["fbx_pieces"]) == 4
print("FGA_RESULT=" + json.dumps(result, ensure_ascii=False, sort_keys=True))
