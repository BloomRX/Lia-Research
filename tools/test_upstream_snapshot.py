"""Regression checks for the reusable snapshot policy, with no network."""

from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import upstream_snapshot as upstream


class SnapshotTests(unittest.TestCase):
    def test_deduplicates_requests_preserving_ids(self):
        targets = upstream.read_targets(b"id\tsource\nx\tOwner/Repo\ny\thttps://github.com/owner/repo\n")
        with patch.object(upstream, "collect_batch", return_value=[{"status": "ok"}]) as collect_batch:
            result = upstream.collect(targets, 24)
        collect_batch.assert_called_once_with(["owner/repo"])
        self.assertEqual([row["id"] for row in result], ["x", "y"])

    def test_timestamp_noise_does_not_trigger_analysis(self):
        before = {"id": "x", "status": "ok", "metadata": {"head": "a", "pushed_at": "t1"}}
        after = {"id": "x", "status": "ok", "metadata": {"head": "a", "pushed_at": "t2"}}
        self.assertFalse(upstream.diff([before], [after])[0]["analysis_signal"])
        after["metadata"]["head"] = "b"
        self.assertTrue(upstream.diff([before], [after])[0]["analysis_signal"])

    def test_two_partial_snapshots_detect_observed_head_changes(self):
        before = {
            "id": "x", "status": "partial",
            "metadata": {"head": "a", "stable": {"tag": "v1"}},
        }
        after = {"id": "x", "status": "partial", "metadata": {"head": "b", "stable": None}}
        change = upstream.diff([before], [after])[0]
        self.assertEqual(set(change["fields"]), {"head"})
        self.assertTrue(change["analysis_signal"])

    def test_restricted_source_does_not_leak_through_diff(self):
        previous = [{"id": "x", "source": "owner/repo", "status": "ok", "metadata": {"head": "secret"}}]
        current = [{"id": "x"} | upstream.restricted("graphql", True)]
        change = upstream.diff(previous, current)[0]
        self.assertEqual(set(change["fields"]), {"status"})
        self.assertTrue(change["analysis_signal"])

    def test_release_and_tag_channels_remain_distinct(self):
        row = upstream.metadata_from_graphql({
            "latestRelease": {"tagName": "v1"},
            "releases": {"nodes": [
                {"tagName": "v2-rc", "isPrerelease": True, "publishedAt": "2026-12-01"},
                {"tagName": "draft", "isDraft": True, "isPrerelease": True, "publishedAt": "2026-12-02"},
            ]},
            "refs": {"nodes": [{"name": "v3-dev"}]},
        })
        self.assertEqual(row["stable"]["tag"], "v1")
        self.assertEqual(row["prerelease"]["tag"], "v2-rc")
        self.assertEqual(row["tag_sample"]["name"], "v3-dev")

    def test_checkpoint_does_not_overwrite(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "snapshot.json"
            upstream.publish(output, "{}")
            with self.assertRaises(FileExistsError):
                upstream.publish(output, "changed")
            self.assertEqual(output.read_text(), "{}")
