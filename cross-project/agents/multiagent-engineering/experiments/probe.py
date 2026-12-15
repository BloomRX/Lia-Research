"""Deterministic, synthetic comparison of contract mechanisms. No external code."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARMS = ("A", "B", "C")
PROFILE_PATH = re.compile(r"(?:^[A-Za-z]:[/\\]|^/home/|^/Users/|^\\\\)")


def encoded(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()


def digest(value):
    return hashlib.sha256(encoded(value)).hexdigest()


def experiment_context(fixture, arm):
    records = fixture["records"].copy()
    retained = {}
    delivered = []
    wrong_revisions = []
    for number, turn in enumerate(fixture["turns"], 1):
        records.update(turn.get("update", {}))
        if turn.get("checkpoint"):
            retained.clear()
        sent = {}
        for key in turn["select"]:
            record = records[key]
            prior = retained.get(key)
            # A sends the selected material again. B compares only visible text.
            # C pins content and provenance together.
            unchanged = prior == record if arm == "C" else prior and prior["text"] == record["text"]
            if arm == "A" or not unchanged:
                sent[key] = record
        retained.update(sent)
        wrong = [key for key in turn["required"] if retained.get(key) != records[key]]
        wrong_revisions.extend(f"{number}:{key}" for key in wrong)
        delivered.append(len(encoded(sent)))
    return {
        "turns": len(delivered), "bytes": sum(delivered), "bytes_by_turn": delivered,
        "reference_errors": wrong_revisions,
    }


def gate(case, arm):
    if arm != "A" and case.get("field") == "launch_label":
        if PROFILE_PATH.match(case["public"]):
            return "public_path", "preflight"
    if not case["unit_pass"]:
        return "unit", "development"
    if arm != "A" and case.get("draft_before") != case.get("draft_after"):
        return "draft", "transition"
    if arm == "C" and "approved_sha" in case:
        if not case.get("package_ran") or case.get("package_sha") != case["approved_sha"]:
            return "package", "package"
    return None, None


def experiment_gates(cases, arm):
    results = []
    for case in cases:
        found, stage = gate(case, arm)
        results.append({"id": case["id"], "expected": case["expected"], "found": found, "stage": stage})
    return {
        "detected": sum(result["found"] is not None and result["expected"] == result["found"] for result in results),
        "missed": sum(result["expected"] is not None and result["expected"] != result["found"] for result in results),
        "false_positives": sum(result["expected"] is None and result["found"] is not None for result in results),
        "cases": results,
    }


def durable_append(path, event):
    with path.open("ab") as stream:
        stream.write(encoded(event) + b"\n")
        stream.flush()
        os.fsync(stream.fileno())


def write_and_interrupt(folder, case, valid):
    journal = folder / "journal.jsonl"
    route = case.get("route", valid["route"])
    durable_append(journal, {"kind": "start", "attempt": valid["attempt"], "route": route})
    durable_append(journal, {"kind": "artifact", "artifact": valid["artifact"]})
    if case["receipt"]:
        scope = case.get("scope", valid["scope"])
        durable_append(journal, {"kind": "validated", "scope": scope, "artifact": valid["artifact"]})
        event = {"kind": "usage", "attempt": valid["attempt"], "event_id": "use-1", "units": 17}
        durable_append(journal, event)
        if case.get("repeat"):
            durable_append(journal, event)
        if case.get("collision"):
            durable_append(journal, {**event, "units": 32})
    if case["bad_tail"]:
        with journal.open("ab") as stream:
            stream.write(b'{"kind":"interrup')
            stream.flush()
            os.fsync(stream.fileno())
    os._exit(19)


def recover(raw, valid, case, arm):
    entries = []
    bad_tail = False
    for idx, line in enumerate(raw.splitlines(keepends=True)):
        try:
            entries.append(json.loads(line))
        except json.JSONDecodeError:
            bad_tail = idx == raw.count(b"\n") and not line.endswith(b"\n")
            if arm != "C" or not bad_tail:
                return {"state": "review_required", "usage_events": 0, "reason": "malformed_log"}
    if arm == "A":
        return {"state": "review_required", "usage_events": 0, "reason": "no_final_ack"}

    kinds = {entry["kind"]: entry for entry in entries}
    validation = kinds.get("validated", {})
    accepts = validation.get("scope") == valid["scope"] and validation.get("artifact") == valid["artifact"]
    usage = [event for event in entries if event["kind"] == "usage"]
    if case["retry"] and usage:
        usage.append(usage[0])
    if arm == "B":
        return {"state": "complete" if accepts else "review_required", "usage_events": len(usage),
                "reason": "validation" if accepts else "missing_package_receipt"}

    if any(event["attempt"] != valid["attempt"] for event in usage):
        return {"state": "review_required", "usage_events": 0, "reason": "wrong_attempt"}
    route = kinds.get("start", {}).get("route")
    unique = {}
    for event in usage:
        key = event["attempt"], event["event_id"]
        if key in unique and unique[key] != digest(event):
            return {"state": "review_required", "usage_events": 0, "reason": "receipt_conflict"}
        unique[key] = digest(event)
    if not route or not accepts:
        return {"state": "review_required", "usage_events": 0, "reason": "missing_route_or_package"}
    return {"state": "complete", "usage_events": len(unique),
            "reason": "salvaged_tail" if bad_tail else "validation"}


def run_recovery(fixture):
    total_bytes = 0
    outputs = {arm: [] for arm in ARMS}
    with tempfile.TemporaryDirectory() as scratch:
        for case in fixture["cases"]:
            folder = Path(scratch) / case["id"]
            folder.mkdir()
            child = subprocess.run(
                [sys.executable, str(Path(__file__).resolve()), "--child", str(folder),
                 json.dumps(case), json.dumps(fixture["valid"])],
                timeout=15, capture_output=True, check=False,
            )
            assert child.returncode == 19, (case["id"], child.returncode, child.stderr)
            assert not (folder / "ack.json").exists()
            raw = (folder / "journal.jsonl").read_bytes()
            total_bytes += len(raw)
            for arm in ARMS:
                recovered = recover(raw, fixture["valid"], case, arm)
                outputs[arm].append({"id": case["id"], "expected": case["state"], **recovered})
    return total_bytes, outputs


def run():
    fixture_path = HERE / "fixture.json"
    fixture = json.loads(fixture_path.read_bytes())
    context = {arm: experiment_context(fixture["context"], arm) for arm in ARMS}
    gates = {arm: experiment_gates(fixture["gates"], arm) for arm in ARMS}
    trace_bytes, traces = run_recovery(fixture["recovery"])
    assert context["A"]["reference_errors"] == []
    assert context["B"]["reference_errors"] == ["4:origin"]
    assert context["C"]["reference_errors"] == []
    assert context["A"]["bytes"] > context["C"]["bytes"] > context["B"]["bytes"]
    assert [(gates[a]["detected"], gates[a]["missed"], gates[a]["false_positives"]) for a in ARMS] == [
        (1, 6, 0), (5, 2, 0), (7, 0, 0),
    ]
    for result in traces["C"]:
        assert result["state"] == result["expected"]
        assert result["usage_events"] == (1 if result["expected"] == "complete" else 0)
    return {
        "fixture_sha256": hashlib.sha256(fixture_path.read_bytes()).hexdigest(),
        "probe_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "context": context, "gates": gates, "recovery": traces, "journal_bytes_total": trace_bytes,
        "provider_calls": 0, "model_invocations": 0,
        "input_tokens": "not_reported", "output_tokens": "not_reported", "cache_tokens": "not_reported",
        "human_interventions": 0,
    }


def peak_rss():
    try:
        import resource
    except ImportError:
        return "not_reported"
    value = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return value if sys.platform == "darwin" else value * 1024


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--child":
        _, _, folder, case, valid = sys.argv
        write_and_interrupt(Path(folder), json.loads(case), json.loads(valid))
    parser = argparse.ArgumentParser()
    parser.add_argument("--metrics", action="store_true", help="Include time and RSS in this local run.")
    args = parser.parse_args()
    started, cpu = time.perf_counter_ns(), time.process_time_ns()
    results = run()
    output = {"results": results, "result_sha256": digest(results)}
    if args.metrics:
        output["metrics"] = {
            "os": platform.system(), "arch": platform.machine(), "python": platform.python_version(),
            "wall_ms": round((time.perf_counter_ns() - started) / 1e6, 3),
            "parent_cpu_ms": round((time.process_time_ns() - cpu) / 1e6, 3),
            "parent_peak_rss_bytes": peak_rss(),
            "children_cpu_ms": "not_reported", "vram": "not_reported",
        }
    print(json.dumps(output, indent=2, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
