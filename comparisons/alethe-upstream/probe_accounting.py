"""Exercise pinned accounting functions with synthetic data. No CLI, hook or worker starts."""

from __future__ import annotations

import argparse
import ast
import hashlib
import inspect
import json
import math
from pathlib import Path
import threading
from types import SimpleNamespace

PINS = {
    "v19": "ff06ae449d9b99b3f539a4cd0ae6b09e34ff8a132d9593e6ccab26b3be3fc70d",
    "v24": "49de2596f625695d6c3dd5b48bd62fdb66d43cef3ed04d589b2e9a942c567eb5",
    "post": "51bda7ad33fce160a94a6cb2edbe34ce1c37d7bd4625b42ac4abb3c6b614d73d",
    "lia": "c7a21fd8738a535ce068ef293924f29136d83997ad600629abf9571bcadf5a92",
}

ACCOUNTING = {
    "BudgetTracker", "number", "orchestration_refusal", "normalized_usage",
    "reported_total_tokens",
}
RESUME = {"lost_resume", "apply_resume_increments"}
CONSTANTS = {"TOKEN_PARTS", "RAN_STATUSES", "RESUME_KEEPS_SESSION_ID", "ACCUMULATING_METRICS"}


def isolated(source: Path, revision: str) -> dict:
    data = source.read_bytes()
    if hashlib.sha256(data).hexdigest() != PINS[revision]:
        raise ValueError(f"unexpected SHA-256 for {revision}")
    names = ACCOUNTING | RESUME if revision == "post" else ACCOUNTING
    tree = ast.parse(data)
    environment = {"threading": threading, "math": math, "time": SimpleNamespace(monotonic=lambda: 0.0)}
    nodes = []
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and node.name in names:
            nodes.append(node)
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id in CONSTANTS:
                    environment[target.id] = ast.literal_eval(node.value)
    if {node.name for node in nodes} != names:
        raise ValueError(f"missing inspected declarations in {revision}")
    future = ast.parse("from __future__ import annotations").body[0]
    selected = ast.Module(body=[future, *nodes], type_ignores=[])
    exec(compile(selected, f"{revision}-accounting-slice", "exec"), environment)
    return environment


def budget_case(namespace: dict) -> dict:
    tracker = namespace["BudgetTracker"]({"maxEstimatedPromptTokens": 7})
    estimated_supported = "estimated_prompt_tokens" in inspect.signature(tracker.admit).parameters
    options = {"estimated_prompt_tokens": 4} if estimated_supported else {}
    admits = [tracker.admit(worker, **options)[0] is None for worker in ("a", "b")]
    tracker.finish("a", {"totalCostUsd": -2, "usage": {"total_tokens": -7}})
    metrics = tracker.usage()
    return {
        "estimated_admission_arg": estimated_supported, "admitted": sum(admits),
        "estimate_recorded": metrics.get("estimatedPromptTokens"),
        "negative_cost_counted": metrics["reportedCostUsd"] == -2,
        "negative_tokens_counted": metrics["reportedTokens"] == -7,
    }


def row(provider, session, cost, tokens, resume=None):
    return {"provider": provider, "sessionId": session, "resume": resume, "status": "succeeded",
            "costUsd": cost, "tokens": tokens, "incremental": None}


def resume_case(namespace: dict) -> dict:
    lost = namespace["lost_resume"]
    cases = {
        "same_claude": ("claude", "thread"),
        "different_claude": ("claude", "fresh"),
        "absent_claude": ("claude", None),
        "different_agy": ("agy", "fresh"),
        "different_copilot": ("copilot", "fresh"),
    }
    detected = {
        name: bool(lost({"provider": provider, "resume": "thread"}, returned))
        for name, (provider, returned) in cases.items()
    }
    workers = [
        row("claude", "c1", 3, 20), row("claude", "c1", 5, 9, "c1"),
        row("agy", "g1", None, 40), row("agy", "g1", None, 57, "g1"),
        row("agy", "g1", None, 4, "g1"), row("agy", "g2", None, 13, "g2"),
        row("copilot", "p1", None, 6), row("copilot", "p1", None, 11, "p1"),
    ]
    namespace["apply_resume_increments"](workers)
    select = ("provider", "costUsd", "costUsdReported", "tokens", "tokensReported", "incremental")
    deltas = [{key: worker[key] for key in select} for worker in workers if worker["resume"]]
    return {"lost_resume_detected": detected, "report_increment": deltas}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    for revision in PINS:
        parser.add_argument(revision, type=Path, help="path to the source runner at the pinned revision")
    args = parser.parse_args()
    namespaces = {revision: isolated(getattr(args, revision), revision) for revision in PINS}
    budgets = {revision: budget_case(namespace) for revision, namespace in namespaces.items()}
    assert [budget["admitted"] for budget in budgets.values()] == [2, 2, 2, 1]
    assert [budget["negative_cost_counted"] for budget in budgets.values()] == [True, True, True, False]
    assert [budget["negative_tokens_counted"] for budget in budgets.values()] == [True, True, True, False]
    resume = resume_case(namespaces["post"])
    assert resume["lost_resume_detected"] == {
        "same_claude": False, "different_claude": True, "absent_claude": False,
        "different_agy": True, "different_copilot": False,
    }
    increments = resume["report_increment"]
    assert [item["incremental"] for item in increments] == ["confirmed", "confirmed", "unconfirmed", "unconfirmed", "unconfirmed"]
    assert [(item["costUsd"], item["tokens"]) for item in increments] == [(2, 9), (None, 17), (None, 4), (None, 13), (None, 11)]
    print(json.dumps({"source_sha256": PINS, "budget": budgets, "post_resume": resume,
                      "provider_calls": 0}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
