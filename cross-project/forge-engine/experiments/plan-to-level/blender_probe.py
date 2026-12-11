"""Check glTF interoperability using Blender's built-in importer."""
import json
import sys
from pathlib import Path

import bpy

path = str(Path(sys.argv[sys.argv.index("--") + 1]).resolve())
bpy.ops.wm.read_factory_settings(use_empty=True)
result = bpy.ops.import_scene.gltf(filepath=path)
objects = list(bpy.context.scene.objects)
meshes = {o.name: o for o in objects if o.type == "MESH"}
cameras = [o.name for o in objects if o.type == "CAMERA"]
lights = [o.name for o in objects if o.type == "LIGHT"]
expected = json.loads(Path(path).with_suffix(".json").read_text(encoding="utf-8"))["parts"]
matched = sorted(p["id"] for p in expected if p["id"] in meshes
                 and meshes[p["id"]].active_material
                 and meshes[p["id"]].active_material.name == p["material"])
assert "FINISHED" in result
assert len(matched) == len(meshes) == len(expected), (matched, len(meshes), len(expected))
assert len(cameras) == 2 and len(lights) == 1, (cameras, lights)
print(json.dumps({"blender": bpy.app.version_string, "meshes": len(meshes),
                  "named_material_matches": len(matched), "cameras": sorted(cameras),
                  "lights": sorted(lights), "pass": True}, sort_keys=True))
