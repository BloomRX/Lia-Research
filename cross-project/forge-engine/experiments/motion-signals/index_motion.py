"""Index reviewable signals for the synthetic interchange fixture."""
import argparse
import json
import math
import sqlite3
import statistics
import time
from hashlib import sha256
from itertools import groupby
from pathlib import Path


LABELS = {
    "right_high": "direita mão pulso elevado erguer acima ombro",
    "left_high": "esquerda mão pulso elevado erguer acima ombro",
    "root_travel": "raiz deslocamento transversal root motion",
    "slide_warning": "alerta pé chão contato deslizamento",
}


def spans(track, floor, fps):
    # Scale thresholds from measured anatomy rather than assuming file units.
    span = math.dist(track[0]["RArm"], track[0]["RHand"])
    if span <= 0:
        raise ValueError("Fixture has no right forearm span")
    speed = lambda name, a, b: math.dist(a[name][:2], b[name][:2]) * fps
    masks = {
        "right_high": [f["RHand"][2] - f["RArm"][2] > span * 0.45 for f in track],
        "left_high": [f["LHand"][2] - f["LArm"][2] > span * 0.45 for f in track],
        "root_travel": [False],
        "slide_warning": [False],
    }
    for prev, now in zip(track, track[1:]):
        masks["root_travel"].append(speed("Hips", prev, now) > span)
        masks["slide_warning"].append(any(
            abs(now[joint][2] - floor) < span * 0.05 and speed(joint, prev, now) > span
            for joint in ("RFoot", "LFoot")
        ))
    events = []
    for label, values in masks.items():
        for active, run in groupby(enumerate(values), lambda item: item[1]):
            frames = [i for i, _ in run]
            if active and len(frames) >= 3:
                events.append({"code": label, "start": frames[0], "end": frames[-1] + 1})
    return sorted(events, key=lambda row: (row["start"], row["code"]))


def compare(reference, other):
    return round(max(math.dist(a[j], b[j]) for a, b in zip(reference, other) for j in a), 6)


def encoded(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()


def index_queries(events, source_hash, fps):
    queries = [
        ("mão direita acima", "right_high"), ("pulso esquerdo elevado", "left_high"),
        ("contato pé deslizamento", "slide_warning"), ("raiz deslocamento", "root_travel"),
        ("salto", None),
    ]
    with sqlite3.connect(":memory:") as index:
        index.execute("CREATE VIRTUAL TABLE clips USING fts5(code UNINDEXED, text, tokenize='unicode61 remove_diacritics 2')")
        index.executemany("INSERT INTO clips VALUES(?, ?)", ((x["code"], LABELS[x["code"]]) for x in events))
        hits = {}
        for query, expected in queries:
            terms = ["esquerda" if term == "esquerdo" else term for term in query.split()]
            row = index.execute("SELECT code FROM clips WHERE clips MATCH ? ORDER BY rank, code LIMIT 1",
                                (" AND ".join(f'"{term}"' for term in terms),)).fetchone()
            hit = row[0] if row else None
            if hit != expected:
                raise AssertionError((query, hit, expected))
            hits[query] = hit
    # Include warning evidence even when the query asks for one gesture.
    return hits, {"revision_sha256": source_hash, "fps": fps, "frame_origin": 0,
                  "events": [x for x in events if x["code"] in {"right_high", "slide_warning"}]}


def run(folder):
    input_bytes = (folder / "synthetic.bvh").read_bytes()
    rev = sha256(input_bytes).hexdigest()
    body = json.loads((folder / "samples.json").read_text(encoding="utf-8"))
    fps, tracks = body["fps"], body["samples"]
    base = tracks["bvh"]
    if any(len(clip) != 120 for clip in tracks.values()):
        raise AssertionError("Unexpected timebase for fixture")
    floor = base[0]["RFoot"][2]
    clock = []
    for _ in range(51):
        t0 = time.perf_counter()
        events = spans(base, floor, fps)
        clock.append(time.perf_counter() - t0)
    expected = [
        {"code": "right_high", "start": 15, "end": 39},
        {"code": "left_high", "start": 51, "end": 75},
        {"code": "root_travel", "start": 85, "end": 109},
        {"code": "slide_warning", "start": 85, "end": 109},
    ]
    all_events = {name: spans(clip, floor, fps) for name, clip in tracks.items()}
    if events != expected or any(all_events[key] != expected for key in ("glb", "fbx_aligned")):
        raise AssertionError(all_events)
    shifted = [dict(x, start=x["start"] + 1, end=x["end"] + 1) for x in expected]
    if all_events["fbx_default"] != shifted:
        raise AssertionError(all_events["fbx_default"])
    max_distance = {name: compare(base, clip) for name, clip in tracks.items()}
    if max_distance["fbx_default"] < 0.5 or max(max_distance["glb"], max_distance["fbx_aligned"]) > 1e-5:
        raise AssertionError(max_distance)
    scaled = [{j: [2 * v + 5 for v in pos] for j, pos in f.items()} for f in base]
    if spans(scaled, floor * 2 + 5, fps) != events:
        raise AssertionError("Scale/translation changed descriptors")
    queries, selection = index_queries(events, rev, fps)
    right = selection["events"][0]
    edit = {"source_sha256": rev, "source_fps": fps, "frame_range": [right["start"], right["end"]],
            "end_exclusive": True, "duration_s": (right["end"] - right["start"]) / fps}
    if len(base[slice(*edit["frame_range"])]) != 24 or sha256((folder / "synthetic.bvh").read_bytes()).hexdigest() != rev:
        raise AssertionError("Edit selection invalid or source modified")
    return {
        "source_sha256": rev, "blender": body["blender"], "sqlite": sqlite3.sqlite_version,
        "samples_per_input": len(base), "fps": fps, "seconds_interchange": body["timing"],
        "max_joint_distance_m": max_distance, "segments": all_events, "query_expected_hits_5_of_5": queries,
        "scale_and_translation_control": "PASS", "suggested_cut": edit,
        "payload_bytes_full_joint_series": len(encoded(base)),
        "payload_bytes_selected_with_warning": len(encoded(selection)),
        "extract_median_ms_51_repeats": round(1000 * statistics.median(clock), 4),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixtures", type=Path)
    args = parser.parse_args()
    print(json.dumps(run(args.fixtures), indent=2, sort_keys=True))
