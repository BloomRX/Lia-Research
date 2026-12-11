"""Generate a synthetic rig and sample its animation after Blender import."""
import json
import sys
import time
from pathlib import Path

import bpy


FPS = 30
FRAMES = 120
JOINTS = ("Hips", "RArm", "RHand", "LArm", "LHand", "RFoot", "LFoot")


def make_bvh(path):
    lines = ["HIERARCHY", "ROOT Hips", "{", "OFFSET 0 0.9 0",
             "CHANNELS 6 Xposition Yposition Zposition Zrotation Xrotation Yrotation"]
    for side, sign in (("R", 1), ("L", -1)):
        lines.extend([
            f"JOINT {side}Arm", "{", f"OFFSET {sign * 0.22} 0.4 0",
            "CHANNELS 3 Zrotation Xrotation Yrotation",
            f"JOINT {side}Hand", "{", f"OFFSET {sign * 0.42} 0 0",
            "CHANNELS 3 Zrotation Xrotation Yrotation",
            "End Site", "{", f"OFFSET {sign * 0.08} 0 0", "}", "}", "}",
            f"JOINT {side}Foot", "{", f"OFFSET {sign * 0.15} -0.9 0",
            "CHANNELS 3 Zrotation Xrotation Yrotation",
            "End Site", "{", "OFFSET 0 0 0.15", "}", "}",
        ])
    lines.extend(["}", "MOTION", f"Frames: {FRAMES}", f"Frame Time: {1 / FPS:.12f}"])
    for f in range(FRAMES):
        travel = min(max(f - 84, 0), 24) * 0.028
        right = 80 if 15 <= f < 39 else 0
        left = -80 if 51 <= f < 75 else 0
        lines.append(" ".join(map(str, [
            travel, 0, 0, 0, 0, 0,
            right, 0, 0, 0, 0, 0, 0, 0, 0,
            left, 0, 0, 0, 0, 0, 0, 0, 0,
        ])))
    path.write_text("\n".join(lines) + "\n", encoding="ascii")


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.fps = FPS
    scene.frame_end = FRAMES


def sample():
    scene = bpy.context.scene
    rig = next(obj for obj in scene.objects if obj.type == "ARMATURE")
    scene.frame_set(1)
    samples = []
    for frame in range(1, FRAMES + 1):
        scene.frame_set(frame)
        samples.append({
            name: [round(v, 6) + 0.0 for v in rig.matrix_world @ rig.pose.bones[name].head]
            for name in JOINTS
        })
    return rig, samples


def skin(rig):
    mesh = bpy.data.meshes.new("FixtureTriangle")
    mesh.from_pydata([(-0.1, 0, 0.9), (0.1, 0, 0.9), (0, 0.2, 0.9)], [], [(0, 1, 2)])
    mesh.update()
    obj = bpy.data.objects.new("FixtureTriangle", mesh)
    bpy.context.collection.objects.link(obj)
    obj.parent = rig
    obj.vertex_groups.new(name="Hips").add([0, 1, 2], 1, "REPLACE")
    obj.modifiers.new("Skin", "ARMATURE").object = rig


def run(out):
    out.mkdir(parents=True, exist_ok=True)
    src = out / "synthetic.bvh"
    make_bvh(src)
    reset()
    started = time.perf_counter()
    bpy.ops.import_anim.bvh(filepath=str(src), axis_forward="-Z", axis_up="Y", frame_start=1)
    rig, samples = sample()
    tracks = {"bvh": samples}
    timing = {"bvh_import_and_sample_s": round(time.perf_counter() - started, 5)}
    skin(rig)
    glb, fbx = out / "synthetic.glb", out / "synthetic.fbx"
    started = time.perf_counter()
    bpy.ops.export_scene.gltf(filepath=str(glb), export_format="GLB",
                              export_animation_mode="SCENE", export_draco_mesh_compression_enable=False)
    bpy.ops.export_scene.fbx(filepath=str(fbx), add_leaf_bones=False,
                             bake_anim_use_nla_strips=False, bake_anim_use_all_actions=False,
                             bake_anim_simplify_factor=0)
    timing["two_exports_s"] = round(time.perf_counter() - started, 5)
    imports = (
        ("glb", glb, bpy.ops.import_scene.gltf, {}),
        ("fbx_default", fbx, bpy.ops.import_scene.fbx, {}),
        ("fbx_aligned", fbx, bpy.ops.import_scene.fbx, {"anim_offset": 0.0}),
    )
    for key, path, operator, options in imports:
        reset()
        started = time.perf_counter()
        operator(filepath=str(path), **options)
        _, tracks[key] = sample()
        timing[f"{key}_import_and_sample_s"] = round(time.perf_counter() - started, 5)
    data = {"fps": FPS, "blender": bpy.app.version_string, "samples": tracks, "timing": timing}
    (out / "samples.json").write_text(json.dumps(data, separators=(",", ":")), encoding="utf-8")


if __name__ == "__main__":
    run(Path(sys.argv[sys.argv.index("--") + 1]).resolve())
