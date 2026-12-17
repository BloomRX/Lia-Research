"""Read-only GitHub metadata snapshots with diffable records keyed by catalog ID."""

from __future__ import annotations

import argparse
import csv
from datetime import datetime, timezone
import hashlib
import io
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
from urllib.parse import quote


SCHEMA_VERSION = 1
RELEASE_WINDOW = 24
ANALYSIS_FIELDS = {
    "archived", "branch", "canonical_source", "disabled", "head", "license", "prerelease",
    "prerelease_coverage", "repository_id", "source", "stable", "status",
}
SOURCE = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
FIELDS = """
    id
    nameWithOwner
    isArchived
    isDisabled
    isPrivate
    visibility
    pushedAt
    defaultBranchRef { name target { oid ... on Commit { committedDate } } }
    refs(refPrefix: "refs/tags/", first: 1, orderBy: {field: TAG_COMMIT_DATE, direction: DESC}) {
      nodes { name target { oid ... on Commit { committedDate } ... on Tag { tagger { date } } } }
    }
    licenseInfo { spdxId }
    latestRelease { tagName publishedAt }
    releases(first: 24, orderBy: {field: CREATED_AT, direction: DESC}) {
      nodes { tagName publishedAt isPrerelease isDraft }
      pageInfo { hasNextPage }
    }
"""


def run_api(args: list[str], payload: dict | None = None) -> tuple[object, str | None]:
    try:
        result = subprocess.run(
            ["gh", "api", *args],
            input=json.dumps(payload) if payload is not None else None,
            capture_output=True,
            text=True,
            timeout=45,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return None, "timeout"
    except FileNotFoundError:
        return None, "gh_unavailable"

    try:
        data = json.loads(result.stdout)
    except json.JSONDecodeError:
        data = None
    status = re.search(r"\(HTTP (\d{3})\)", result.stderr)
    error = f"http_{status[1]}" if status else "api_failure" if result.returncode else None
    if data is None and not error:
        error = "invalid_json"
    return data, error


def normalize_source(value: str) -> str:
    value = value.strip().removeprefix("https://github.com/").rstrip("/").removesuffix(".git")
    if not SOURCE.fullmatch(value) or any(part in {".", ".."} for part in value.split("/")):
        raise ValueError("source must be an owner/repo name or a GitHub repository URL")
    return value


def read_targets(raw: bytes) -> list[dict]:
    rows = csv.DictReader(io.StringIO(raw.decode("utf-8-sig")), delimiter="\t")
    if rows.fieldnames is None or not {"id", "source"} <= set(rows.fieldnames):
        raise ValueError("the input TSV must have id and source columns")
    targets: dict[str, dict] = {}
    for row in rows:
        entry_id = (row["id"] or "").strip()
        if not entry_id or entry_id in targets:
            raise ValueError(f"missing or duplicate catalog ID at TSV line {rows.line_num}")
        source = (row["source"] or "").strip()
        target = {"id": entry_id, "source": None}
        if source:
            try:
                target["source"] = normalize_source(source)
            except ValueError:
                target.update(status="invalid_source", errors=["invalid_repository_source"])
        targets[entry_id] = target
    return list(targets.values())


def release(tag: str | None, published_at: str | None) -> dict | None:
    return {"tag": tag, "published_at": published_at} if tag else None


def by_publication(items: list[dict]) -> list[dict]:
    return sorted(items, key=lambda item: (item.get("published_at") or "", item["tag"]), reverse=True)


def metadata_from_graphql(node: dict) -> dict:
    branch = node.get("defaultBranchRef") or {}
    stable = node.get("latestRelease") or {}
    recent = node.get("releases") or {}
    candidates = [
        release(item.get("tagName"), item.get("publishedAt"))
        for item in recent.get("nodes") or []
        if item and item.get("tagName") and item.get("isPrerelease") and not item.get("isDraft")
    ]
    prereleases = by_publication(candidates)
    tags = (node.get("refs") or {}).get("nodes") or []
    latest_tag = tags[0] if tags and tags[0] else None
    tag_target = (latest_tag.get("target") or {}) if latest_tag else {}
    tag = {
        "name": latest_tag.get("name"),
        "oid": tag_target.get("oid"),
        "date": (tag_target.get("tagger") or {}).get("date") or tag_target.get("committedDate"),
        "order": "tag_commit_date",
    } if latest_tag else None
    return {
        "canonical_source": node.get("nameWithOwner"),
        "repository_id": node.get("id"),
        "private": node.get("isPrivate"),
        "disabled": node.get("isDisabled"),
        "visibility": node.get("visibility"),
        "branch": branch.get("name"),
        "head": (branch.get("target") or {}).get("oid"),
        "head_committed_at": (branch.get("target") or {}).get("committedDate"),
        "tag_sample": tag,
        "license": (node.get("licenseInfo") or {}).get("spdxId"),
        "archived": node.get("isArchived"),
        "pushed_at": node.get("pushedAt"),
        "stable": release(stable.get("tagName"), stable.get("publishedAt")),
        "prerelease": prereleases[0] if prereleases else None,
        "prerelease_coverage": "recent_window" if recent.get("pageInfo", {}).get("hasNextPage") else "all",
    }


def query_batch(sources: list[str]) -> tuple[dict, str | None]:
    definitions, selections, variables = [], [], {}
    for i, source in enumerate(sources):
        owner, name = source.split("/")
        variables.update({f"owner{i}": owner, f"name{i}": name})
        definitions.extend([f"$owner{i}: String!", f"$name{i}: String!"])
        selections.append(f"r{i}: repository(owner: $owner{i}, name: $name{i}) {{ {FIELDS} }}")
    query = f"query({','.join(definitions)}) {{ {' '.join(selections)} }}"
    data, error = run_api(["graphql", "--input", "-"], {"query": query, "variables": variables})
    return data if isinstance(data, dict) else {}, error


def restricted(method: str, private: bool | None) -> dict:
    return {"status": "restricted", "method": method, "source": None, "metadata": {"private": private}}


def rest_fallback(source: str, reason: str) -> dict:
    repo, error = run_api([f"repos/{source}"])
    if error or not isinstance(repo, dict):
        status = "missing_or_inaccessible" if error == "http_404" else "error"
        return {"status": status, "method": "rest_fallback", "errors": [reason, error or "invalid_repo"]}
    if repo.get("private") or (repo.get("visibility") or "public").lower() != "public":
        return restricted("rest_fallback", repo.get("private"))
    canonical = repo.get("full_name") or source
    branch = repo.get("default_branch")
    head = None
    head_committed_at = None
    errors = []
    if branch:
        commit, error = run_api([f"repos/{canonical}/commits/{quote(branch, safe='')}"])
        if isinstance(commit, dict) and not error:
            head = commit.get("sha")
            head_committed_at = (((commit.get("commit") or {}).get("committer") or {}).get("date"))
        if error and error != "http_409":
            errors.append(f"head:{error}")
    stable_json, stable_error = run_api([f"repos/{canonical}/releases/latest"])
    if stable_error and stable_error != "http_404":
        errors.append(f"stable:{stable_error}")
    stable = None
    if not stable_error and isinstance(stable_json, dict):
        stable = release(stable_json.get("tag_name"), stable_json.get("published_at"))
    recent, recent_error = run_api([f"repos/{canonical}/releases?per_page={RELEASE_WINDOW}"])
    if not isinstance(recent, list):
        recent_error = recent_error or "invalid_json"
    if recent_error:
        errors.append(f"prerelease:{recent_error}")
        recent = []
    pre = by_publication([
        release(item.get("tag_name"), item.get("published_at"))
        for item in recent
        if item.get("tag_name") and item.get("prerelease") and not item.get("draft")
    ])
    tags, tag_error = run_api([f"repos/{canonical}/tags?per_page=1"])
    tag = None
    if not tag_error and isinstance(tags, list) and tags:
        tag = {
            "name": tags[0].get("name"),
            "oid": (tags[0].get("commit") or {}).get("sha"),
            "date": None,
            "order": "rest_first",
        }
    if tag_error:
        errors.append(f"tag:{tag_error}")
    return {
        "status": "partial" if errors else "ok",
        "method": "rest_fallback",
        "fallback_reason": reason,
        "errors": errors,
        "metadata": {
            "canonical_source": canonical,
            "repository_id": repo.get("node_id"),
            "private": repo.get("private"),
            "disabled": repo.get("disabled"),
            "visibility": (repo.get("visibility") or "").upper() or None,
            "branch": branch,
            "head": head,
            "head_committed_at": head_committed_at,
            "tag_sample": tag,
            "license": (repo.get("license") or {}).get("spdx_id"),
            "archived": repo.get("archived"),
            "pushed_at": repo.get("pushed_at"),
            "stable": stable,
            "prerelease": pre[0] if pre else None,
            "prerelease_coverage": (
                "unavailable" if recent_error else
                "recent_window" if len(recent) >= RELEASE_WINDOW else "all"
            ),
        },
    }


def collect_batch(sources: list[str]) -> list[dict]:
    response, transport_error = query_batch(sources)
    data = response.get("data") or {}
    errors = response.get("errors") or []
    global_errors = [item.get("type") or "graphql_error" for item in errors if not item.get("path")]
    if not data and (global_errors or transport_error):
        return [
            {"status": "error", "method": "graphql", "errors": global_errors or [transport_error]}
            for _ in sources
        ]
    output = []
    for i, source in enumerate(sources):
        alias = f"r{i}"
        node = data.get(alias)
        problems = [item.get("type") or "graphql_error" for item in errors if (item.get("path") or [None])[0] == alias]
        if node and (node.get("isPrivate") or (node.get("visibility") or "PUBLIC") != "PUBLIC"):
            output.append(restricted("graphql", node.get("isPrivate")))
        elif not node or problems:
            reason = ",".join(sorted(set(problems))) or "graphql_missing_metadata"
            if "RATE_LIMITED" in problems:
                output.append({"status": "error", "method": "graphql", "errors": ["RATE_LIMITED"]})
            else:
                output.append(rest_fallback(source, reason))
        else:
            output.append({"status": "ok", "method": "graphql", "metadata": metadata_from_graphql(node)})
    return output


def collect(targets: list[dict], batch_size: int) -> list[dict]:
    sources = {target["source"].lower(): target["source"] for target in targets if target["source"]}
    ordered = sorted(sources)
    results = {}
    for offset in range(0, len(ordered), batch_size):
        keys = ordered[offset : offset + batch_size]
        results.update(zip(keys, collect_batch([sources[key] for key in keys]), strict=True))
    return [
        target | results[target["source"].lower()] if target["source"] else
        {"status": "no_upstream"} | target
        for target in sorted(targets, key=lambda target: target["id"])
    ]


def diff(previous_records: list[dict], records: list[dict]) -> list[dict]:
    old = {row["id"]: row for row in previous_records}
    new = {row["id"]: row for row in records}
    changes = []
    for entry_id in sorted(old.keys() | new.keys()):
        if entry_id not in old or entry_id not in new:
            changes.append({"id": entry_id, "kind": "added" if entry_id in new else "removed", "analysis_signal": True})
            continue
        before, after = old[entry_id], new[entry_id]
        fields = {}
        for key in ("source", "status"):
            if before.get(key) != after.get(key):
                if key != "source" or after.get("status") != "restricted":
                    fields[key] = {"before": before.get(key), "after": after.get(key)}
        if {before["status"], after["status"]} <= {"ok", "partial"}:
            left, right = before.get("metadata", {}), after.get("metadata", {})
            partial = "partial" in {before["status"], after["status"]}
            for key in sorted(left.keys() | right.keys()):
                if partial and (left.get(key) is None or right.get(key) is None):
                    continue
                if left.get(key) != right.get(key):
                    fields[key] = {"before": left.get(key), "after": right.get(key)}
        if fields:
            changes.append({
                "id": entry_id,
                "kind": "changed",
                "fields": fields,
                "analysis_signal": bool(ANALYSIS_FIELDS.intersection(fields)),
            })
    return changes


def select_critical(targets: list[dict], selectors: list[str]) -> list[dict]:
    requested = {value.lower() for value in selectors}
    unmatched = requested.copy()
    matches = []
    for target in targets:
        key = {target["id"].lower(), (target["source"] or "").lower()} - {""}
        if key & requested:
            matches.append(target)
            unmatched.difference_update(key)
    if unmatched:
        raise ValueError("--critical did not match: " + ", ".join(sorted(unmatched)))
    return matches


def publish(path: Path, contents: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    pending = tempfile.NamedTemporaryFile(
        dir=path.parent, mode="w", encoding="utf-8", newline="\n", delete=False
    )
    temporary = Path(pending.name)
    try:
        with pending:
            pending.write(contents)
            pending.flush()
            os.fsync(pending.fileno())
        os.link(temporary, path)
    finally:
        temporary.unlink()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, prog="check_upstream.py snapshot")
    parser.add_argument("--input", required=True, type=Path, help="TSV with id and source columns")
    parser.add_argument("--output", required=True, type=Path, help="new JSON path, never overwritten")
    parser.add_argument("--previous", type=Path, help="prior snapshot of the same schema")
    parser.add_argument("--critical", action="append", default=[], metavar="ID_OR_REPO", help="limit to selected IDs or sources, repeatable")
    parser.add_argument("--batch-size", type=int, choices=range(1, 25), default=24, metavar="1-24")
    args = parser.parse_args(argv)
    try:
        if args.output.exists():
            raise ValueError(f"snapshot already exists: {args.output}")
        raw = args.input.read_bytes()
        targets = read_targets(raw)
        previous_raw = args.previous.read_bytes() if args.previous else None
        prior = json.loads(previous_raw) if previous_raw is not None else None
        if previous_raw is not None and (
            not isinstance(prior, dict)
            or prior.get("schema_version") != SCHEMA_VERSION
            or not isinstance(prior.get("records"), list)
        ):
            raise ValueError("previous snapshot has an unsupported schema")
        old_records = prior["records"] if prior is not None else []
        if args.critical:
            targets = select_critical(targets, args.critical)
            selected_ids = {target["id"] for target in targets}
            old_records = [row for row in old_records if row["id"] in selected_ids]
        records = collect(targets, args.batch_size)
        snapshot = {
            "schema_version": SCHEMA_VERSION,
            "observed_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "input_sha256": hashlib.sha256(raw).hexdigest(),
            "previous_sha256": hashlib.sha256(previous_raw).hexdigest() if previous_raw is not None else None,
            "releases_window": RELEASE_WINDOW,
            "records": records,
            "changes": diff(old_records, records) if prior is not None else [],
        }
        contents = json.dumps(snapshot, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
        publish(args.output, contents)
    except (OSError, ValueError, KeyError) as error:
        parser.error(str(error))
    failures = sum(row["status"] in {"invalid_source", "missing_or_inaccessible", "partial", "error"} for row in records)
    print(f"{args.output}: {len(records)} registros, {len(snapshot['changes'])} mudanças, {failures} com lacunas")
    return 1 if failures else 0
