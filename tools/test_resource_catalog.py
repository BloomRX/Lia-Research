import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
import zipfile

import resource_catalog as catalog


class ResourceCatalogTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.stock = self.base / "stock"
        self.stock.mkdir()
        self.db = self.base / "catalog.sqlite"
        self.roots = self.base / "roots.json"
        self.roots.write_text(json.dumps([{"path": str(self.stock), "label": "fixture",
            "mode": "recursive", "profile": "content"}]), encoding="utf-8")

    def command(self, *argv):
        import sys
        from unittest.mock import patch
        output = io.StringIO()
        with patch.object(sys, "argv", ["catalog", "--db", str(self.db), *argv]):
            with contextlib.redirect_stdout(output):
                catalog.main()
        return json.loads(output.getvalue()) if output.getvalue() else None

    def query(self, *argv):
        return self.command("query", *argv)["results"]

    def scan(self):
        self.command("scan", "--roots", str(self.roots))

    def import_products(self, rows, *options):
        source = self.base / "fixture-products.jsonl"
        source.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
        self.command("import", "--source", "fixture", "--kind", "product", "--input", str(source), *options)

    def test_fab_alias_resolution_and_source_reimport(self):
        prior = {"id":"fab-ui:old", "name":"Test motion", "publisher":"Fixture", "acquisition":"confirmed"}
        canonical = {"id":"fab:official", "name":"Test motion", "publisher":"Fixture", "acquisition":"confirmed",
                     "prior_catalog_ids":["fab-ui:old"]}
        self.import_products([prior])
        self.import_products([canonical], "--reconcile-fab")
        self.import_products([prior])
        result = self.command("query", "--id", prior["id"])
        self.assertEqual(result["resolved_from"], prior["id"])
        self.assertEqual(result["results"][0]["id"], canonical["id"])
        self.assertEqual(self.query("--all-states", "--id", prior["id"])[0]["id"], prior["id"])
        self.assertEqual(len(self.query("--kind", "product")), 1)

    def test_fab_import_failure_rolls_back_and_can_resume(self):
        prior = {"id":"fab-ui:old", "name":"Original", "publisher":"Fixture", "acquisition":"confirmed"}
        good = {"id":"fab:next", "name":"Additional", "publisher":"Fixture", "acquisition":"confirmed"}
        wrong = {"id":"fab:wrong", "name":"Different", "publisher":"Fixture", "acquisition":"confirmed",
                 "prior_catalog_ids":["fab-ui:old"]}
        self.import_products([prior])
        with self.assertRaises(ValueError):
            self.import_products([good, wrong], "--reconcile-fab")
        self.assertEqual([row["id"] for row in self.query("--kind","product")], [prior["id"]])
        self.import_products([good], "--reconcile-fab")
        self.assertEqual(len(self.query("--kind","product")), 2)

    def test_engine_and_license_filters_and_pagination(self):
        common = {"publisher":"Fixture", "acquisition":"confirmed", "category":"animation"}
        rows = [dict(common,id=f"demo:{i}",name=f"Clip {i}",compatibility="Unreal 5.9" if i<3 else "Unity",
                     license="Fixture license", tags="movement") for i in range(4)]
        self.import_products(rows)
        flags = ("--engine", "Unreal", "--license", "fixture", "--license-status", "pending",
                 "--category", "animation", "--tags", "movement", "--limit", "2")
        first = self.command("query", *flags)
        second = self.command("query", *flags, "--offset", str(first["next_offset"]))
        self.assertEqual([r["id"] for p in (first,second) for r in p["results"]], ["demo:0","demo:1","demo:2"])
        self.assertIsNone(second["next_offset"])

    def test_license_and_status_must_match_the_same_layer(self):
        self.import_products([{"id":"fixture:mixed","name":"Mixed assets","rights":[
            {"layer":"content","license":"CC0","status":"pending"},
            {"layer":"code","license":"MIT","status":"verified","terms_url":"https://example.invalid/mit",
             "evidence":"Synthetic fixture"}]}])
        self.assertEqual(self.query("--license","CC0","--license-status","verified"), [])
        self.assertEqual(len(self.query("--license","CC0","--license-status","pending")), 1)
        self.assertEqual(len(self.query("--license","MIT","--license-status","verified")), 1)

    def test_fab_alias_rejects_competing_official_listing(self):
        name = {"name":"Shared title","publisher":"Fixture","acquisition":"confirmed"}
        self.import_products([dict(name,id="fab-ui:old")])
        with self.assertRaises(ValueError):
            self.import_products([dict(name,id="fab:one",prior_catalog_ids=["fab-ui:old"]),
                                  dict(name,id="fab:another")], "--reconcile-fab")
        self.assertEqual([r["id"] for r in self.query("--kind","product")], ["fab-ui:old"])

    def test_retag_uses_existing_metadata_after_source_goes_offline(self):
        model = self.stock / "WoodenBuilding.fbx"
        model.write_bytes(b"fixture")
        self.scan()
        rid = self.query("--tags", "architecture")[0]["id"]
        model.unlink()
        with contextlib.closing(catalog.open_db(self.db, True)) as db:
            db.execute("UPDATE resources SET tags='fixture' WHERE id=?", (rid,))
            db.commit()
        self.command("retag")
        self.command("retag")
        row = self.query("--id", rid)[0]
        self.assertIn("fixture", row["tags"])
        self.assertIn("architecture", row["tags"])

    def test_incremental_identity_and_duplicates(self):
        hair = self.stock / "hair one.fbx"
        hair.write_bytes(b"model")
        (self.stock / "hair two.fbx").write_bytes(b"model")
        self.scan()
        self.command("dedup")
        reports = self.base / "reports"
        summary = self.command("report", "--output", str(reports))
        self.assertTrue((reports / "hipoteses-de-vinculo.tsv").is_file())
        self.assertEqual(summary["duplicate_groups_paths_bytes"], [1, 2, 5])
        original = self.query("hair one")[0]
        self.assertNotIn("path", original)
        hair.write_bytes(b"changed")
        (self.stock / "hair two.fbx").unlink()
        self.scan()
        self.assertEqual(self.query("hair one")[0]["id"], original["id"])
        self.assertEqual(len(self.query("hair")), 1)
        self.assertEqual(len(self.query("hair", "--all-states")), 2)
        self.assertEqual(self.command("report")["duplicate_groups_paths_bytes"], [0, 0, 0])
        with contextlib.closing(catalog.open_db(self.db)) as db:
            self.assertEqual({r[0] for r in db.execute("SELECT event FROM changes")},
                             {"new", "modified", "removed"})

    def test_archive_filter_and_stale_members(self):
        path = self.stock / "character.zip"
        with zipfile.ZipFile(path, "w") as archive:
            archive.writestr("hair/model.fbx", b"synth")
            archive.writestr("../escape.fbx", b"x")
            archive.writestr("credentials/token.fbx", b"x")
        self.scan()
        self.command("archives")
        members = self.query("--kind", "component")
        self.assertEqual(len(members), 1)
        self.assertEqual(self.query("--parent-id", members[0]["parent_id"])[0]["name"], "model.fbx")
        with zipfile.ZipFile(path, "w") as archive:
            archive.writestr("new/model2.fbx", b"another fixture")
        self.scan()
        self.assertEqual(self.query("--kind", "component"), [])
        self.command("archives")
        self.assertEqual(self.query("--kind", "component")[0]["name"], "model2.fbx")
        self.assertFalse((self.base / "escape.fbx").exists())

    def test_verified_content_rights_require_current_version_and_all_layers(self):
        source = self.base / "products.jsonl"
        product = {"kind":"product", "id":"example:001", "name":"Synthetic asset",
                   "availability":"unknown", "acquisition":"confirmed", "version": "1"}
        yes = {"layer":"content", "status":"verified", "commercial":"yes", "incorporate":"yes",
               "engine_limit":"any_compatible", "terms_url":"https://example.invalid/terms",
               "evidence":"synthetic fixture matches version"}
        def ingest(payload):
            source.write_text(json.dumps(payload), encoding="utf-8")
            self.command("import", "--source", "fixture", "--input", str(source))
        ingest(dict(product, rights=[yes]))
        self.assertEqual(len(self.query("--commercial-outside-unreal")), 1)
        ingest(dict(product, version="2"))
        self.assertEqual(self.query("--commercial-outside-unreal"), [])
        ingest(dict(product, version="2", rights=[yes, {"layer":"code", "status":"pending"}]))
        self.assertEqual(self.query("--commercial-outside-unreal"), [])

    def test_scope_removal_protection_and_output_privacy(self):
        folder = self.stock / "materials"
        folder.mkdir()
        (folder / "magic.hdr").write_bytes(b"fixture")
        self.scan()
        folder.rename(self.base / "external")
        self.stock.rename(self.base / "backup")
        self.scan()
        self.assertEqual(len(self.query("magic")), 1)
        self.stock.mkdir()
        self.scan()
        self.assertEqual(self.query("magic"), [])
        unsafe = self.base / "repository"
        unsafe.mkdir()
        (unsafe / ".git").mkdir()
        with self.assertRaises(ValueError):
            catalog.open_db(unsafe / "private.sqlite", write=True)
