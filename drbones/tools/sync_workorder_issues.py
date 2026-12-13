#!/usr/bin/env python3
"""Index committed workorders in GitHub Issues; never execute their content."""
from __future__ import annotations

import json
import os
import re
import subprocess
import urllib.request
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "drbones/workorders/"
MARKER = re.compile(r"^<!-- drbones-workorder: (drbones/workorders/[^/\r\n]+\.md) -->$", re.MULTILINE)


def workorder_paths(root=ROOT):
    contract = json.loads((root / "schemas/workorder-contract.json").read_text(encoding="utf-8"))["x-pmp-contract"]
    pattern = re.compile(contract["filename_pattern"])
    excluded = set(contract["reserved_filenames"]) | {"README.md", "TEMPLATE.md"}
    return sorted(PREFIX + p.name for p in (root / "workorders").glob("*.md")
                  if p.is_file() and not p.is_symlink() and p.name not in excluded
                  and pattern.fullmatch(p.name))


def issue_markers(issues):
    found = set()
    for issue in issues:
        if "pull_request" not in issue:
            found.update(MARKER.findall(issue.get("body") or ""))
    return found


def issue_payload(path, repository, sha, server):
    url = f"{server.rstrip('/')}/{repository}/blob/{sha}/{quote(path, safe='/')}"
    return {
        "title": ("Workorder: " + Path(path).stem)[:250],
        "body": (
            f"<!-- drbones-workorder: {path} -->\n\n"
            f"Canonical workorder: [`{path}`]({url})\n\n"
            f"Registered revision: `{sha}`\n\n"
            "Intake status: queued for lead review. Registration is not authorization to execute. "
            "Read the current canonical workorder and the DrBones intake doctrine before assigning work."
        ),
    }


def sync(paths, issues, create, repository, sha, server):
    known = issue_markers(issues)
    created = []
    for path in paths:
        if path in known:
            continue
        result = create(issue_payload(path, repository, sha, server))
        known.add(path)
        created.append(result["number"])
    return created


class GitHub:
    def __init__(self, repository, api, token):
        self.url = f"{api.rstrip('/')}/repos/{repository}/issues"
        self.token = token

    def request(self, url, payload=None):
        data = None if payload is None else json.dumps(payload).encode()
        req = urllib.request.Request(url, data=data, headers={
            "Authorization": f"Bearer {self.token}",
            "Accept": "application/vnd.github+json",
            "Content-Type": "application/json",
            "User-Agent": "drbones-workorder-intake",
            "X-GitHub-Api-Version": "2022-11-28",
        })
        with urllib.request.urlopen(req, timeout=60) as response:
            return json.load(response)

    def all_issues(self):
        page = 1
        while True:
            items = self.request(f"{self.url}?state=all&per_page=100&page={page}")
            yield from items
            if len(items) < 100:
                return
            page += 1

    def create(self, payload):
        return self.request(self.url, payload)


def main():
    repository = os.environ["GITHUB_REPOSITORY"]
    sha = subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True).strip()
    client = GitHub(repository, os.environ["GITHUB_API_URL"], os.environ["GITHUB_TOKEN"])
    paths = workorder_paths()
    created = sync(paths, client.all_issues(), client.create, repository, sha,
                   os.environ["GITHUB_SERVER_URL"])
    print(f"Workorders scanned: {len(paths)}; issues created: {len(created)}")


if __name__ == "__main__":
    main()
