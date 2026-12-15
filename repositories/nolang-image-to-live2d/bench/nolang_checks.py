"""Offline checks around the upstream B build. Synthetic inputs only; no SDK calls."""
from __future__ import annotations

import argparse
import contextlib
import gzip
import hashlib
import io
import json
import math
from pathlib import Path
import shutil
import sys
import tempfile
import time
from zipfile import ZipFile

from PIL import Image, ImageChops


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def expect_value_error(operation, fragment):
    try:
        operation()
    except ValueError as error:
        assert fragment in str(error), str(error)
        return True
    raise AssertionError("Expected rejection: " + fragment)


def rgba(path):
    img = Image.open(path).convert("RGBA")
    return img.width, img.height, img.tobytes()


def reference_goals(fixture):
    values = fixture["keys"]
    arm = [complex(*p) for _, p in fixture["arm"]]
    segments = [arm[1] - arm[0], arm[2] - arm[1], complex(*fixture["tip"]) - arm[2]]
    for sample in range(31):
        ms = sample * 1000 / 30
        left, right = next((a, b) for a, b in zip(values, values[1:]) if a[0] <= ms <= b[0])
        p = (ms - left[0]) / (right[0] - left[0])
        angles = [math.radians(x + (y - x) * p) for x, y in zip(left[1:], right[1:])]
        point, total = arm[0], 0
        for segment, angle in zip(segments, angles):
            total += angle
            point += segment * complex(math.cos(total), math.sin(total))
        yield [point.real, point.imag]


def check_ik(target, fixture):
    arm = dict(zip(("shoulder", "elbow", "wrist"),
                   (point for _, point in fixture["arm"]), strict=True))
    arm["tip"] = fixture["tip"]
    arm["limits"] = {"arm": [-40, 15], "elbow": [-35, 35], "wrist": [-30, 30]}
    previous = (0, 0, 0)
    errors, steps, reached = [], [], 0
    started = time.perf_counter()
    for goal in reference_goals(fixture):
        sample = target.solve(arm, goal, previous=previous)
        angles = tuple(sample[key] for key in ("arm", "elbow", "wrist"))
        assert all(arm["limits"][key][0] - 1e-8 <= value <= arm["limits"][key][1] + 1e-8
                   for key, value in zip(("arm", "elbow", "wrist"), angles))
        steps.append(math.dist(angles, previous))
        errors.append(sample["error"])
        reached += sample["reached"]
        previous = angles
    duration_ms = (time.perf_counter() - started) * 1000
    outside = target.solve(arm, [-500, 500])
    assert not outside["reached"]
    assert reached == len(errors)
    return {
        "samples": len(errors), "reached": reached,
        "max_residual_px": round(max(errors), 7), "max_interframe_joint_angle_vector_deg": round(max(steps), 5),
        "rejects_unreachable_as_reached_false": True,
        "non_finite_rejected": expect_value_error(lambda: target.solve(arm, [float("nan"), 0]), "finite"),
    }, round(duration_ms, 3)


def review_summary(scripts, fixture, build):
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(scripts))
    import check_sheets
    import guard_pixels
    import produce
    from rigpack import target

    original = fixture / "source.png"
    samples = json.loads((fixture / "fixture.json").read_text())
    values = check_sheets.check(fixture / "sheets", original)
    assert values["visual"] == "pending"
    with tempfile.TemporaryDirectory(prefix="nolang-fixture-") as temp:
        scratch = Path(temp)
        refs = scratch / "sheets"
        shutil.copytree(fixture / "sheets", refs)
        shutil.copyfile(refs / "wave.png", refs / "excited.png")
        duplicate = expect_value_error(lambda: check_sheets.check(refs, original), "duplicates")
        # Different bytes and wrong geometry pass this early check; a visual/measurement gate must follow.
        Image.new("RGBA", (12, 19), "magenta").save(refs / "excited.png")
        wrong = check_sheets.check(refs, original)
        wrong_passes_structure_only = wrong["visual"] == "pending"
        other_source = scratch / "changed.png"
        im = Image.open(original).convert("RGBA")
        im.putpixel((80, 65), (245, 0, 0, 255))
        im.save(other_source)
        wrong_source = expect_value_error(lambda: check_sheets.check(refs, other_source), "original differ")

        pad = Image.new("RGBA", (im.width + 8, im.height + 12))
        ok_art = Image.open(original).convert("RGBA")
        pad.paste(ok_art, (4, 6))
        correct_padding = check_sheets.same_art(rgba(original), (pad.width, pad.height, pad.tobytes()))
        pad.paste(im, (4, 6))
        changed_pixel = expect_value_error(
            lambda: check_sheets.same_art(rgba(original), (pad.width, pad.height, pad.tobytes())),
            "of the original were changed",
        )
        alpha = scratch / "alpha.gz"
        alpha.write_bytes(gzip.compress(bytes([255]) * 32, mtime=0))
        exact_alpha = len(list(guard_pixels.coverage_frames(alpha, 4, 2, sha(alpha)))) == 2
        wrong_alpha_hash = expect_value_error(
            lambda: list(guard_pixels.coverage_frames(alpha, 4, 2, "0" * 64)), "does not match")
        short_alpha = expect_value_error(
            lambda: list(guard_pixels.coverage_frames(alpha, 4, 3, sha(alpha))), "not enough pixels")

    phase = check_sheets.sequence(["rest", "pre", "pre", "tip", "tip", "post", "post", "rest"], "rest", "tip")
    no_ease = expect_value_error(lambda: check_sheets.sequence(["rest", "tip", "rest"], "rest", "tip"),
                                 "In-between")
    sustained = expect_value_error(
        lambda: check_sheets.sequence(["rest", "pre", "pre", "tip", "post", "post", "rest"], "rest", "tip"),
        "only 1 frame",
    )
    fingers = {
        "index": {"root": [10, 10], "tip": [10, 26], "radius": 2},
        "middle": {"root": [22, 10], "tip": [22, 26], "radius": 2},
    }
    one_finger = [(10, y) for y in range(12, 26)]
    fragment = one_finger + [(x, y) for x in (21, 22) for y in range(17, 25)]
    assert not list(guard_pixels.fragments(one_finger, "index", fingers))
    islands = list(guard_pixels.fragments(fragment, "index", fingers))
    assert len(islands) == 1 and islands[0]["neighbor"] == "middle"
    baseline = {"schema": 2, "numeric": True, "features": {"layers": ["Face", "Pin"]}, "ranges": {"Mouth": [0, 1]}}
    produce.preserve({"layers": ["Face", "Pin"]}, [baseline], {"Mouth": [0, 1]})
    deleted_layer = expect_value_error(lambda: produce.preserve({"layers": ["Face"]}, [baseline]), "layers decreased")
    reduced_range = expect_value_error(
        lambda: produce.preserve({"layers": ["Face", "Pin"]}, [baseline], {"Mouth": [0, .5]}), "range narrowed",
    )
    manifest_path = build / "export/LiaResearchFixture.model3.json"
    manifest = json.loads(manifest_path.read_text())
    refs = manifest["FileReferences"]
    packages = {}
    for path in build.glob("*-model.zip"):
        with ZipFile(path) as archive:
            packages = {name: hashlib.sha256(archive.read(name)).hexdigest() for name in sorted(archive.namelist())}
    composite = Image.open(build / "composite.png").convert("RGBA")
    inequality = [
        max(px) != 0
        for px in ImageChops.difference(composite, Image.open(original).convert("RGBA")).get_flattened_data()
    ]
    ik, wall = check_ik(target, samples)
    return {
        "fixture_source_sha256": sha(original),
        "sheet_checks": {"count": len(values["sheets"]), "visual": values["visual"],
                         "rejects_duplicate": duplicate, "rejects_other_source": wrong_source,
                         "malformed_pose_sheet_passes_structure_only": wrong_passes_structure_only,
                         "accepted_padding": correct_padding, "rejects_changed_visible_source": changed_pixel},
        "negative_controls": {"hand_variants": len(phase), "rejects_missing_intermediate": no_ease,
                              "rejects_one_frame_peak": sustained, "stray_finger_islands": islands,
                              "alpha_sequence": exact_alpha, "rejects_short_alpha": short_alpha,
                              "rejects_wrong_alpha_hash": wrong_alpha_hash, "rejects_deleted_layer": deleted_layer,
                              "rejects_narrower_parameter_range": reduced_range},
        "partial_build": {
            "static_composite_diff_rgba_pixels": sum(inequality), "composite_sha256": sha(build / "composite.png"),
            "psd_sha256": sha(build / "layers.psd"), "psd_bytes": (build / "layers.psd").stat().st_size,
            "layers": len(json.loads((build / "layout.json").read_text())),
            "atlas_sizes": [Image.open(build / "export" / name).size for name in refs["Textures"]],
            "clipping": "static_pack_only", "params": len(json.loads((build / "ranges.json").read_text())["parameters"]),
            "expressions": len(refs["Expressions"]), "motions": sum(map(len, refs["Motions"].values())),
            "physics3": "Physics" in refs, "groups": manifest["Groups"], "package_member_sha256": packages,
        },
        "ik": ik, "native_sdk_playback": "blocked_without_licensed_sdk", "paid_calls": 0,
    }, {"ik_wall_ms": wall}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("scripts", "fixture", "build"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    with contextlib.redirect_stdout(io.StringIO()):
        deterministic, metrics = review_summary(args.scripts.resolve(), args.fixture, args.build)
    print(json.dumps({"report": deterministic, "metrics": metrics}, ensure_ascii=False, indent=2, sort_keys=True))
