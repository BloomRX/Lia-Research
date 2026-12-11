"""Evaluate offline retention of service receipts with synthetic sensitive values."""
import json
from pathlib import Path
import re


PLACEHOLDER = "<removido>"
ASSIGNMENT = re.compile(r"(?i)(\b(?:api_key|client_secret|authorization)\s*[:=]\s*)(.+)$")
SENSITIVE_QUERY = re.compile(r"(?i)([?&](?:signature|token|credential|key|x-[a-z]+-signature)=)[^&#\s]+")
KEY_BEGIN = re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")
KEY_END = re.compile(r"-----END [A-Z ]*PRIVATE KEY-----")


def line_mask(line):
    line = ASSIGNMENT.sub(lambda hit: hit[1] + PLACEHOLDER, line)
    return SENSITIVE_QUERY.sub(lambda hit: hit[1] + PLACEHOLDER, line)


def redact(lines):
    inside_key = False
    kept = []
    for line in lines:
        if inside_key:
            if KEY_END.search(line):
                inside_key = False
            continue
        if KEY_BEGIN.search(line):
            kept.append("[bloco de chave removido]")
            inside_key = KEY_END.search(line) is None
        else:
            kept.append(line_mask(line))
    return kept, inside_key


def main():
    fixtures = [
        ("assignment", ["api_key = FAKE_ALPHA_01", "resultado=ok"], ["FAKE_ALPHA_01"], ["resultado=ok"], False),
        ("signed_url", ["https://example.invalid/t?id=15&X-Aws-Signature=FAKE_QUERY_02"],
         ["FAKE_QUERY_02"], ["example.invalid/t?id=15"], False),
        ("key", ["etapa=start", "-----BEGIN PRIVATE KEY-----", "FAKE_KEY_BODY_03", "-----END PRIVATE KEY-----",
                 "etapa=validar"], ["FAKE_KEY_BODY_03"], ["etapa=validar"], False),
        ("truncated", ["etapa=start", "-----BEGIN EC PRIVATE KEY-----", "FAKE_KEY_BODY_04"],
         ["FAKE_KEY_BODY_04"], ["etapa=start"], True),
        ("utf8", ["música => normal", "Client_Secret: FAKE_UTF_05", "código=-7"],
         ["FAKE_UTF_05"], ["música", "código=-7"], False),
    ]
    metrics = []
    for name, lines, forbidden, preserved, incomplete in fixtures:
        baseline = "\n".join(line_mask(line) for line in lines)
        filtered, incomplete_seen = redact(lines)
        observed = "\n".join(filtered)
        assert incomplete_seen == incomplete
        assert all(expected in observed for expected in preserved)
        assert not any(value in observed for value in forbidden)
        metrics.append({"fixture":name, "line_only_leak":any(value in baseline for value in forbidden),
                        "block_aware_leak":any(value in observed for value in forbidden),
                        "incomplete_block":incomplete_seen, "required_diagnostics_preserved":True})
    payload = {"fixtures":metrics, "control_leaks":sum(row["line_only_leak"] for row in metrics),
               "block_aware_leaks":sum(row["block_aware_leak"] for row in metrics)}
    Path(__file__).with_name("resultados.json").write_text(json.dumps(payload, indent=2)+"\n", encoding="utf-8")


if __name__ == "__main__":
    main()
