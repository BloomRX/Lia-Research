"""Compare internal context projections with original synthetic inputs, offline."""
from argparse import ArgumentParser
from dataclasses import asdict, dataclass
from hashlib import sha256
import json
from pathlib import Path
import platform
from statistics import median
from time import perf_counter_ns


def stable_json(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode("utf-8")


def fingerprint(obj):
    return sha256(stable_json(obj)).hexdigest()


@dataclass(frozen=True)
class Evidence:
    id: str
    revision: int
    domain: str
    text: str
    critical: bool = False


DOMAINS = ("arte", "vozes", "malha", "distribuição", "jogo", "recuperação")
CRITICAL = {
    "EXIT": "Código de saída diferente de zero na última revisão",
    "WARN": "Divergência crítica de lateralidade da franja",
    "GRANT": "Envio externo requer concessão específica",
    "RIGHTS": "Direitos da textura seguem em revisão",
    "HASH": "O manifesto examinado tem digest distinto do publicado",
    "REVIEW": "Alteração material exige revisão humana",
}
REQUIRED = frozenset({"arte-004", "arte-023", "malha-009", "malha-015", *CRITICAL})
BUDGET = 4600
RULE_VERSION = "v1"
TASK = {"asset": "fixture.escaravelho", "goal": "QA antes de encaminhar", "persona_revision": 2}


def fixture(invalid=False, revision=1):
    note = "A prévia sintética pode ser repetida e comparada na revisão seguinte. "
    rows = [Evidence(f"{d}-{i:03d}", revision, d, note * (2 + i % 11)) for d in DOMAINS for i in range(40)]
    for key in CRITICAL:
        value = CRITICAL[key]
        if revision == 2 and key == "WARN":
            value = "Divergência crítica de lateralidade agora afetou a segunda pose"
        if invalid and key == "RIGHTS":
            value += " ê" * 4500
        rows.append(Evidence(key, revision, "recibo", value, True))
    return rows


def projection_catalog(records):
    return [{"id": r.id, "revision": r.revision, "digest": fingerprint(asdict(r)),
             "decision": r.text if r.critical else r.text[:180]} for r in records
            if r.id in REQUIRED]


def build_manifest(records):
    return {"task": TASK, "policy": RULE_VERSION, "entries": projection_catalog(records)}


def project(records, strategy):
    source = stable_json([asdict(r) for r in records])
    if strategy == "full":
        return source
    if strategy == "prefix":
        return source[:BUDGET]
    result = stable_json(build_manifest(records))
    if len(result) > BUDGET:
        raise ValueError("critical_context_exceeds_byte_budget")
    return result


def evaluate(data, originals, strategy):
    expected = {r.id: r for r in originals if r.id in REQUIRED}
    try:
        obj = json.loads(data)
    except (UnicodeError, ValueError):
        obj = None
    if strategy == "selective":
        entries = obj["entries"]
        correct = {p["id"] for p in entries if
                   p["digest"] == fingerprint(asdict(expected[p["id"]])) and
                   (not expected[p["id"]].critical or p["decision"] == expected[p["id"]].text)}
    elif isinstance(obj, list):
        correct = {r["id"] for r in obj if r["id"] in expected and r == asdict(expected[r["id"]])}
    else:
        correct = set()
    return {"bytes_utf8": len(data), "required_records": len(expected), "valid_required": len(correct),
            "critical_preserved": len(correct.intersection(CRITICAL)), "parseable": obj is not None,
            "within_fixture_budget": len(data) <= BUDGET}


class ResultCache:
    def __init__(self):
        self.stored = {}

    def run(self, records, policy=RULE_VERSION):
        manifest = build_manifest(records)
        manifest["policy"] = policy
        key = fingerprint(manifest)
        if key in self.stored:
            return key, True
        self.stored[key] = stable_json(manifest)
        return key, False


def test():
    rows = fixture()
    result = {kind: evaluate(project(rows, kind), rows, kind) for kind in ("full", "prefix", "selective")}
    assert result["selective"]["valid_required"] == len(REQUIRED)
    assert result["selective"]["critical_preserved"] == len(CRITICAL)
    assert result["full"]["valid_required"] == len(REQUIRED)
    assert not result["full"]["within_fixture_budget"]
    assert result["prefix"]["critical_preserved"] < len(CRITICAL)
    try:
        project(fixture(invalid=True), "selective")
    except ValueError as error:
        assert str(error) == "critical_context_exceeds_byte_budget"
        oversized_blocked = True
    else:
        raise AssertionError("oversized critical fields must block projection")
    cache = ResultCache()
    first, hit = cache.run(rows)
    assert not hit and cache.run(rows) == (first, True)
    unrelated = [*rows, Evidence("outro-001", 1, "arquivo", "Uma nota de outro projeto")]
    related = [r if r.id != "WARN" else next(n for n in fixture(revision=2) if n.id == "WARN") for r in rows]
    assert cache.run(unrelated) == (first, True)
    second, hit = cache.run(related)
    assert not hit and second != first
    third, hit = cache.run(related, policy="v2")
    assert not hit and third not in (first, second)
    assert cache.run(related, policy="v2") == (third, True)
    return {"budget_bytes_fixture": BUDGET, "input_records": len(rows), "measurements": result,
            "oversized_critical_rejected": oversized_blocked,
            "cache": {"exact_repeat_hit": True, "unrelated_note_hit": True,
                      "related_warning_miss": True, "change_policy_miss": True,
                      "initial_key": first, "new_evidence_key": second, "new_policy_key": third}}


def main():
    parser = ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--repeat", type=int, default=7, choices=range(1, 51))
    args = parser.parse_args()
    runs, took = [], []
    for _ in range(args.repeat):
        start = perf_counter_ns()
        runs.append(test())
        took.append((perf_counter_ns() - start) / 1_000_000)
    assert len({fingerprint(x) for x in runs}) == 1
    output = {"host": platform.platform(), "python": platform.python_version(), "results": runs[0],
              "result_digest": fingerprint(runs[0]), "ms_per_test_suite": {"runs": took, "median": median(took)}}
    args.out.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
