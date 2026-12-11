"""Exercise the existing Resource Catalog on one synthetic file and two provider records."""
import argparse
import json
import os
from pathlib import Path
from subprocess import run
import sys
from tempfile import TemporaryDirectory


def trial(research, scratch, receipt_path):
    records = json.loads(receipt_path.read_text(encoding="utf-8"))["assets"]
    by_id = {row["id"]: row for row in records}
    cases = (
        ("freegame3d", "model/anime-axe-kit", "3d", ["GLB", "FBX ZIP"]),
        ("freegameui", "ic_achievement_quest-retry-sword-loop", "2d", ["SVG", "PNG"]),
    )
    # Keep every SQLite write in a fresh scratch directory, independent of the private catalog.
    with TemporaryDirectory(dir=scratch, prefix="catalog-") as sandbox:
        root = Path(sandbox)
        local = root / "local"
        local.mkdir()
        (local / "weapon blockout.svg").write_text(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 8 8"><rect width="8" height="8"/></svg>',
            encoding="utf-8",
        )
        roots = root / "roots.json"
        roots.write_text(json.dumps([{
            "path": str(local), "label": "fixture", "profile": "content", "mode": "recursive",
        }]), encoding="utf-8")
        products = root / "products.jsonl"
        rows = []
        for provider, provider_id, category, formats in cases:
            source = by_id[provider_id]
            rows.append({
                "id": f"{provider}:{provider_id}",
                "product_id": provider_id,
                "name": source["name"],
                "category": category,
                "formats": formats,
                "tags": ["combat"],
                "origin": provider,
                "url": source["metadata_url"],
                "availability": "cloud_metadata",
                "acquisition": "public_only",
                "research_id": "LR-FORGE-058",
                "rights": [{
                    "layer": "content",
                    "status": "declared",
                    "license": source["declared_license"],
                    "evidence": source["metadata_url"],
                }],
            })
        products.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
        command = [
            sys.executable, "-B", str(research / "tools" / "resource_catalog.py"),
            "--db", str(root / "fixture.sqlite"),
        ]
        env = dict(os.environ)
        for name in ("LIA_RESOURCE_PROJECTS", "LIA_RESOURCE_DB", "GH_TOKEN", "GITHUB_TOKEN"):
            env.pop(name, None)

        def catalog(*args):
            result = run([*command, *args], check=True, capture_output=True, text=True, env=env)
            return json.loads(result.stdout) if result.stdout.strip() else None

        catalog("scan", "--roots", str(roots))
        catalog("import", "--source", "free-game-assets-fixture", "--kind", "product", "--input", str(products))
        combined = catalog("query", "weapon", "--limit", "8")["results"]
        local_only = catalog("query", "weapon", "--availability", "local")["results"]
        external = catalog("query", "weapon", "--availability", "cloud_metadata", "--license", "CC0-1.0",
                           "--license-status", "declared")["results"]
        released = catalog("query", "weapon", "--commercial-outside-unreal")["results"]
        assert (len(combined), len(local_only), len(external), len(released)) == (3, 1, 2, 0), (combined, local_only, external, released)
        assert {item["id"] for item in external} == {item["id"] for item in rows}
        return {
            "term": "weapon",
            "combined_availability": [r["availability"] for r in combined],
            "local": len(local_only),
            "external": sorted(r["id"] for r in external),
            "commercial_rights_verified": len(released),
        }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("research", type=Path)
    parser.add_argument("scratch", type=Path)
    parser.add_argument("receipt", type=Path)
    opts = parser.parse_args()
    evidence = trial(opts.research.resolve(), opts.scratch.resolve(), opts.receipt)
    print(json.dumps(evidence, ensure_ascii=False, indent=2))
