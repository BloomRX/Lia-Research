"""Headless Blender synthetic check for a topology-preserving shape-key bake."""
import json
import math
import bpy

bpy.ops.wm.read_factory_settings(use_empty=True)
base = [(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)]
mesh = bpy.data.meshes.new("FixtureMesh")
mesh.from_pydata(base, [], [(0,1,2,3)])
obj = bpy.data.objects.new("Fixture", mesh)
bpy.context.collection.objects.link(obj)
bpy.context.view_layer.objects.active = obj
obj.select_set(True)
obj.shape_key_add(name="Basis")
key = obj.shape_key_add(name="RegionLift")
key.data[1].co.z = 0.35
key.data[2].co.z = 0.15
displace = obj.modifiers.new("FixtureDisplace", "DISPLACE")
displace.direction = "Z"
displace.mid_level = 0.0
displace.strength = 0.125


def read_evaluated(source):
    bpy.context.view_layer.update()
    obj_eval = source.evaluated_get(bpy.context.evaluated_depsgraph_get())
    return ([tuple(v.co) for v in obj_eval.data.vertices],
            [tuple(poly.vertices) for poly in obj_eval.data.polygons])


key.value = 0.0
baked_basis, polygons = read_evaluated(obj)
key.value = 1.0
baked_shape, shape_polygons = read_evaluated(obj)
assert len(baked_basis) == len(baked_shape) == len(base)
assert polygons == shape_polygons == [(0,1,2,3)]
assert all(math.isclose(q[2], 0.125, abs_tol=1e-6) for q in baked_basis)
errors = []
for actual, expected in zip(baked_shape, (0, 0.35, 0.15, 0)):
    errors.append(abs((actual[2]-0.125)-expected))
assert max(errors) < 1e-6
bake_mesh = bpy.data.meshes.new("BakedBasis")
bake_mesh.from_pydata(baked_basis, [], polygons)
bake = bpy.data.objects.new("NativeBake", bake_mesh)
bpy.context.collection.objects.link(bake)
bake.shape_key_add(name="Basis")
bake_key = bake.shape_key_add(name=key.name)
for vertex, point in zip(bake_key.data, baked_shape):
    vertex.co = point
bake_key.value = 0.5
middle, topology = read_evaluated(bake)
assert topology == polygons
assert all(math.isclose(v[2], (a[2]+b[2])/2, abs_tol=1e-6)
           for v, a, b in zip(middle, baked_basis, baked_shape))
changed = obj.modifiers.new("TopologyChange", "TRIANGULATE")
_, changed_polygons = read_evaluated(obj)
assert changed.type == "TRIANGULATE" and changed_polygons != polygons
print(json.dumps({"blender": bpy.app.version_string, "scope": "displace and one relative shape",
   "matched_topology": True, "midpoint": True, "rejected_topology_change": True,
   "vertices": 4, "max_error_m": max(errors), "drivers_tested": False, "platform": "lab"}))
