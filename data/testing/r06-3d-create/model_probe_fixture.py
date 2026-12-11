"""Generate a clean two-scene fixture to reproduce defects in the historical model probe."""
import bpy
import json
from pathlib import Path
import sys

root = Path(sys.argv[sys.argv.index("--")+1])
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
mesh = bpy.data.meshes.new("SyntheticMesh")
mesh.from_pydata([(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)], [], [(0,1,2,3)])
obj = bpy.data.objects.new("Synthetic",mesh)
sc.collection.objects.link(obj)
obj.shape_key_add(name="Basis")
shape=obj.shape_key_add(name="Move")
shape.data[1].co.z=.2
shape.driver_add("value").driver.type = "AVERAGE"
sc["example"] = 0.0
sc.driver_add('["example"]').driver.type = "AVERAGE"
obj.driver_add("location", 0).driver.type = "AVERAGE"
arm_data=bpy.data.armatures.new("SyntheticArmature")
arm=bpy.data.objects.new("SyntheticArmature",arm_data)
sc.collection.objects.link(arm)
bpy.context.view_layer.objects.active=arm
arm.select_set(True)
bpy.ops.object.mode_set(mode="EDIT")
b = arm.data.edit_bones.new("Bone")
b.tail = (0,0,1)
bpy.ops.object.mode_set(mode="OBJECT")
arm_mod=obj.modifiers.new("Skin", "ARMATURE")
arm_mod.object=arm
vg=obj.vertex_groups.new(name="Bone")
vg.add([0,1,2],1.0,"REPLACE")
obj.modifiers.new("Triangulation", "TRIANGULATE")
mat=bpy.data.materials.new("SyntheticMaterial")
mat.use_nodes=True
obj.data.materials.append(mat)
nodes=mat.node_tree.nodes
group=bpy.data.node_groups.new("Nested", "ShaderNodeTree")
texture=group.nodes.new("ShaderNodeTexImage")
texture.image=bpy.data.images.new("SyntheticNestedImage",width=8,height=8)
nodes.new("ShaderNodeGroup").node_tree=group
sc2=bpy.data.scenes.new("SyntheticSecondary")
other=bpy.data.objects.new("SecondaryOnly",None)
sc2.collection.objects.link(other)
mesh.calc_loop_triangles()
truth={"active_scene_mesh_polygons": len(mesh.polygons), "active_scene_mesh_triangles":len(mesh.loop_triangles),
       "active_scene_armatures": 1, "owned_weighted_vertices":3, "deformable_vertices":4,
       "driver_owners": ["scene","object","shape keys"], "nested_image_count": 1}
(root/"truth.json").write_text(json.dumps(truth),encoding="utf-8")
bpy.ops.wm.save_as_mainfile(filepath=str(root/"fixture.blend"))
