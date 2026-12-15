"""Compare three selection policies on the Hub's unchanged, pinned batch reader."""
from __future__ import annotations

import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys
import tempfile
import zipfile

from probe import ARMS, HERE, digest, encoded

PIN = "c2676a94f06ab91e66135233f892f613389c45a6"
PREFIX = "lia_agenthub/"
SOURCES = {
    "adapters/skill_consumer.py": "5a27a21effea3fa446e9c19ae03d0b32b38778ce613c7e24bf3f66ba8c0b83a1",
    "adapters/safe_extract.py": "c347fc151f68dc0330cb86619dfb7e772b70ab066af5fd1defe225c8cb1620c6",
    "domain/integrity.py": "81351479fbda651c0902bc4d099eb9c8ab204d0d3505a4fd5299f48c6fdc488b",
    "domain/paths.py": "97560e45705ef3d6ed1e1c8c98a7132117d77196554939d174d4d08359ac5045",
    "domain/errors.py": "6aa29dfd25998929491f507baf57f37dd7ee93c774ed8994bda3be5123a66d06",
}
SKILL_ID = "urn:lia:cap:abcd1234-0000-4000-8000-000000000001"


def member(key):
    return f"references/{key}.txt"


def pack(folder, turn, records, tree_hash):
    contents = {"SKILL.md": b"Local deterministic fixture."}
    contents.update({member(k): v["text"].encode() for k, v in records.items()})
    files = [
        {"path": path, "sha256": sha256(data).hexdigest(), "size": len(data)}
        for path, data in sorted(contents.items())
    ]
    tree = tree_hash({file["path"]: file["sha256"] for file in files})
    manifest = {
        "formatVersion": 1, "type": "agent-skill", "id": "fixture",
        "version": "1", "payload": {"root": "payload/", "files": files},
        "hashes": {"treeHash": tree},
    }
    package = folder / f"{turn}.zip"
    with zipfile.ZipFile(package, "w") as archive:
        archive.writestr(zipfile.ZipInfo("manifest.json"), encoded(manifest))
        archive.writestr(zipfile.ZipInfo("provenance.json"), encoded({"source": {"upstream": f"{SKILL_ID}:{turn}"}}))
        for path, data in sorted(contents.items()):
            archive.writestr(zipfile.ZipInfo("payload/" + path), data)
    pin = {
        "lockVersion": 1, "skillId": SKILL_ID, "capabilityId": "fixture", "version": "1",
        "packageSha256": sha256(package.read_bytes()).hexdigest(), "treeSha256": tree,
        "profile": "fixture", "revision": turn, "dependencies": [],
    }
    lock = folder / f"{turn}.json"
    lock.write_bytes(encoded(pin))
    return lock, package


def compare(read_contexts, tree_hash, fixture, folder):
    records = fixture["records"].copy()
    retained = {arm: {} for arm in ARMS}
    results = {
        arm: {"reader_calls": 0, "member_bytes": 0, "members": 0, "reference_errors": []}
        for arm in ARMS
    }
    for turn, draft in enumerate(fixture["turns"], 1):
        records.update(draft.get("update", {}))
        lock, package = pack(folder, turn, records, tree_hash)
        for arm, history in retained.items():
            if draft.get("checkpoint"):
                history.clear()
            selected = [
                key for key in draft["select"]
                if arm == "A" or key not in history or history[key]["text"] != records[key]["text"]
                or (arm == "C" and history[key]["rev"] != records[key]["rev"])
            ]
            result = results[arm]
            if selected:
                batch = read_contexts(lock, package, [member(key) for key in selected])
                assert batch["revision"] == turn and not batch["skipped"]
                assert [item["path"] for item in batch["items"]] == [member(key) for key in selected]
                for key, item in zip(selected, batch["items"], strict=True):
                    assert item["text"] == records[key]["text"]
                    history[key] = {"rev": records[key]["rev"], "text": item["text"]}
                result["reader_calls"] += 1
                result["member_bytes"] += batch["totalBytes"]
                result["members"] += len(batch["items"])
            result["reference_errors"].extend(
                f"{turn}:{key}" for key in draft["required"] if history.get(key) != records[key]
            )
    assert results["A"]["reference_errors"] == results["C"]["reference_errors"] == []
    assert results["B"]["reference_errors"] == ["4:origin"]
    return results


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("hub_src", type=Path, help=f"Source directory (src) of the unchanged Hub revision {PIN}")
    root = parser.parse_args().hub_src.resolve()
    for path, hashed in SOURCES.items():
        assert sha256((root / PREFIX / path).read_bytes()).hexdigest() == hashed, path

    sys.dont_write_bytecode = True
    sys.path.insert(0, str(root))
    from lia_agenthub.adapters.skill_consumer import read_contexts
    from lia_agenthub.domain.integrity import tree_hash

    fixture_file = HERE / "fixture.json"
    fixture = json.loads(fixture_file.read_bytes())["context"]
    with tempfile.TemporaryDirectory() as temp:
        arms = compare(read_contexts, tree_hash, fixture, Path(temp))
    results = {
        "pin": PIN, "source_files": SOURCES, "arms": arms,
        "fixture_sha256": sha256(fixture_file.read_bytes()).hexdigest(),
        "probe_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "provider_calls": 0, "input_tokens": "not_reported",
    }
    print(json.dumps({"results": results, "result_sha256": digest(results)}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
