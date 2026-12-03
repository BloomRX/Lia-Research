"""Exercise a selective handoff with synthetic files. Python 3.11+, stdlib only."""

import argparse
import hashlib
import json
from collections.abc import Callable
from pathlib import Path


def serialized(value) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()


def digest(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def fixture() -> tuple[dict, dict]:
    frozen_tokens = """---
colors:
  canvas: '#141122'
  accent: '#FF4A8E'
---
# Perfil sintético de teste
Use foco visível, rótulo de ação e nomes semânticos.
"""
    manifest = {
        "profile": {"version": "V1.2.0-FROZEN-demo", "sha256": digest(frozen_tokens)},
        "screens": {},
    }
    assets = {"DESIGN.md": frozen_tokens}
    actions = ("Revisar", "Confirmar", "Cancelar", "Voltar")
    for number in range(1, 13):
        screen = f"demo-{number:02}"
        files = {
            f"{screen}/design.html": (
                f'<main aria-label="Prancha {number}">\n'
                + "\n".join(f'<button data-state="{action.lower()}">{action}</button>' for action in actions)
                + "\n</main>\n"
            ),
            f"{screen}/review.json": serialized({
                "goal": f"Revisar a prancha fictícia {number}",
                "rules": ["Confirmar anuncia o resultado", "Cancelar preserva os dados", "Voltar restaura o foco"],
            }).decode(),
        }
        assets.update(files)
        manifest["screens"][screen] = {
            "revision": f"r{number + 1:02}",
            "review": "APPROVED" if number != 9 else "NEEDS_REVIEW",
            "viewport": [900, 600],
            "assets": {name: digest(text) for name, text in files.items()},
            "prototype": {"status": "manual_evidence_required", "dependency": "keyboard walkthrough"},
        }
    return manifest, assets


def prepare(manifest: dict, assets: dict, screen: str, revision: str, token_hash: str) -> dict:
    if manifest["profile"]["sha256"] != token_hash or digest(assets["DESIGN.md"]) != token_hash:
        raise ValueError("profile_hash_mismatch")
    selected = manifest["screens"].get(screen)
    if selected is None:
        raise ValueError("screen_unknown")
    if selected["revision"] != revision:
        raise ValueError("revision_mismatch")
    if selected["review"] != "APPROVED":
        raise ValueError("screen_needs_review")
    payload = {"DESIGN.md": assets["DESIGN.md"]}
    for filename, expected in selected["assets"].items():
        if filename not in assets:
            raise ValueError("artifact_missing")
        if digest(assets[filename]) != expected:
            raise ValueError("artifact_hash_mismatch")
        payload[filename] = assets[filename]
    return {
        "screen": screen,
        "profile": manifest["profile"],
        "selected": selected,
        "payload": payload,
    }


def assert_rejected(action: Callable, expected: str) -> str:
    try:
        action()
    except ValueError as error:
        if str(error) == expected:
            return expected
        raise
    raise AssertionError(f"Expected failure: {expected}")


def measure_public_catalog(path: Path) -> dict:
    raw = path.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    expected = "88ec3dfa066ce5060be236b0a5c0b5fb51671a7dd60d05556c028e6c4c8f0e1c"
    if sha != expected:
        raise ValueError("upstream_manifest_hash_mismatch")
    all_tools = json.loads(raw)
    read_names = {
        "list_projects", "get_project", "list_screens", "get_screen", "list_design_systems"
    }
    read_tools = []
    for tool in all_tools:
        if tool["name"] in read_names:
            read_tools.append({
                "name": tool["name"],
                "description": tool["description"],
                "inputSchema": tool["inputSchema"],
                "output_fields": sorted(tool.get("outputSchema", {}).get("properties", {})),
            })
    assert read_names == {tool["name"] for tool in read_tools}
    total = len(serialized(all_tools))
    selected = len(serialized(read_tools))
    return {
        "scope": "static manifest reduced to five allowed reads and output field names",
        "version": "stitch-sdk f6aa86cde10c3f490acf09a63cc044582a50821d",
        "sha256": sha,
        "source_bytes": len(raw),
        "baseline_compact_bytes": total,
        "selected_compact_bytes": selected,
        "baseline_tools": len(all_tools),
        "selected_tools": len(read_tools),
        "reduction_percent": round(100 * (1 - selected / total), 2),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--upstream-manifest", type=Path)
    args = parser.parse_args()
    manifest, assets = fixture()
    screen, revision = "demo-04", "r05"
    canonical = manifest["profile"]["sha256"]
    handoff = prepare(manifest, assets, screen, revision, canonical)
    assert handoff["selected"]["prototype"]["status"] == "manual_evidence_required"
    assert set(handoff["payload"]) == {"DESIGN.md", f"{screen}/design.html", f"{screen}/review.json"}
    assert all(handoff["payload"][name] == assets[name] for name in handoff["payload"])
    raw = serialized({"manifest": manifest, "payload": assets})
    selective = serialized({"manifest": manifest, "handoff": handoff})
    rejected = (
        assert_rejected(lambda: prepare(manifest, assets, "demo-09", "r10", canonical), "screen_needs_review"),
        assert_rejected(lambda: prepare(manifest, assets, screen, "r06", canonical), "revision_mismatch"),
        assert_rejected(lambda: prepare(manifest, assets, screen, revision, "00" * 32), "profile_hash_mismatch"),
        assert_rejected(lambda: prepare(manifest, assets, "other", revision, canonical), "screen_unknown"),
        assert_rejected(lambda: prepare(manifest, {**assets, f"{screen}/design.html": "altered"}, screen, revision, canonical), "artifact_hash_mismatch"),
        assert_rejected(lambda: prepare(manifest, {k: v for k, v in assets.items() if k != f"{screen}/review.json"}, screen, revision, canonical), "artifact_missing"),
    )
    assert len(raw) > len(selective)
    result = {
        "fixture": "synthetic, reconstruction available in script",
        "unit": "UTF-8 bytes of serialized JSON, excludes images",
        "screen_count": len(manifest["screens"]),
        "baseline_assets": len(assets),
        "selected_assets": len(handoff["payload"]),
        "baseline_bytes": len(raw),
        "selected_bytes": len(selective),
        "reduction_percent": round(100 * (1 - len(selective) / len(raw)), 2),
        "remaining_manual_gate": handoff["selected"]["prototype"],
        "negative_cases_observed": rejected,
    }
    if args.upstream_manifest:
        result["public_catalog"] = measure_public_catalog(args.upstream_manifest)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
