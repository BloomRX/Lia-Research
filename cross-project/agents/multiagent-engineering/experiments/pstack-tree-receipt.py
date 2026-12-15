"""Compare raw GitHub recursive tree JSON captures without executing packages."""
from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path

SAMPLE = {
    "arena",
    "interrogate",
    "no-prose",
    "poteto-mode",
    "recall",
    "swarm",
}


def load_blobs(path: Path, prefix: str) -> dict:
    capture = json.loads(path.read_bytes())
    if capture["truncated"]:
        raise ValueError(f"Incomplete Git tree: {path}")
    return {
        entry["path"][len(prefix) :]: entry
        for entry in capture["tree"]
        if entry["type"] == "blob" and entry["path"].startswith(prefix)
    }


def top_skills(blobs: dict) -> dict:
    return {
        path.split("/")[1]: entry
        for path, entry in blobs.items()
        if path.startswith("skills/")
        and path.count("/") == 2
        and path.endswith("/SKILL.md")
    }


def compare(left: dict, right: dict) -> dict:
    shared = left.keys() & right.keys()
    return {
        "cursor": len(left),
        "mirror": len(right),
        "cursor_only": len(left.keys() - right.keys()),
        "mirror_only": len(right.keys() - left.keys()),
        "shared_same_blob": sum(left[k]["sha"] == right[k]["sha"] for k in shared),
        "shared_changed_blob": sum(left[k]["sha"] != right[k]["sha"] for k in shared),
    }


def summarize(cursor: dict, mirror: dict) -> dict:
    left, right = top_skills(cursor), top_skills(mirror)
    status = Counter(compare(left, right))
    detail = {
        k: {"cursor_bytes": left[k]["size"], "mirror_bytes": right[k]["size"]}
        for k in sorted(SAMPLE)
    }
    return {
        "method": "GitHub Git blob IDs, tree sizes in bytes, direct skills only",
        "trees": compare(cursor, mirror),
        "skills": dict(status),
        "skill_bytes": {
            "cursor": sum(e["size"] for e in left.values()),
            "mirror": sum(e["size"] for e in right.values()),
        },
        "principle_files": sum(k.startswith("principle-") for k in left),
        "explicit_policy_yaml_files_in_mirror": sum(
            k.startswith("skills/") and k.endswith("/agents/openai.yaml") for k in mirror
        ),
        "changed_shared_skills": sorted(
            k for k in left.keys() & right.keys() if left[k]["sha"] != right[k]["sha"]
        ),
        "sample": detail,
        "measured_runtime_context_bytes": "not_reported",
        "input_tokens": "not_reported",
        "output_tokens": "not_reported",
        "cache_tokens": "not_reported",
    }


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("cursor_tree", type=Path)
    cli.add_argument("mirror_tree", type=Path)
    args = cli.parse_args()
    cursor_blobs = load_blobs(args.cursor_tree, "pstack/")
    mirror_blobs = load_blobs(args.mirror_tree, "")
    print(json.dumps(summarize(cursor_blobs, mirror_blobs), indent=2))
