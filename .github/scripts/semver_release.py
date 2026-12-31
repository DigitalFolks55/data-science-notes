#!/usr/bin/env python3
"""Calculate the next Semantic Version from a merged PR title and update CHANGELOG.md."""

from __future__ import annotations

import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

TITLE_PATTERN = re.compile(
    r"^(?P<type>feat|fix|docs|refactor|perf|build|chore|ci|style|test|revert)"
    r"(?:\((?P<scope>[A-Za-z0-9._/-]+)\))?"
    r"(?P<breaking>!)?"
    r":\s+(?P<description>\S.*)$"
)

SEMVER_TAG_PATTERN = re.compile(r"^v(\d+)\.(\d+)\.(\d+)$")

SECTION_BY_TYPE = {
    "feat": "Added",
    "fix": "Fixed",
    "docs": "Documentation",
    "refactor": "Changed",
    "perf": "Changed",
    "revert": "Reverted",
    "build": "Maintenance",
    "chore": "Maintenance",
    "ci": "Maintenance",
    "style": "Maintenance",
    "test": "Maintenance",
}

CHANGELOG_HEADER = """# Changelog

All notable changes to this repository are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).
"""


def parse_pr_title(title: str) -> dict[str, str | bool | None]:
    """Parse a Conventional Commits PR title into SemVer bump metadata."""
    cleaned = title.strip()
    match = TITLE_PATTERN.match(cleaned)
    if not match:
        raise ValueError(
            f"Invalid PR title: '{cleaned}'. "
            "Expected '<type>(<optional scope>)[!]: <description>'."
        )

    pr_type = match.group("type")
    scope = match.group("scope")
    breaking = bool(match.group("breaking"))
    description = match.group("description").strip()

    if breaking:
        bump = "major"
        section = "Breaking Changes"
    elif pr_type == "feat":
        bump = "minor"
        section = SECTION_BY_TYPE[pr_type]
    else:
        bump = "patch"
        section = SECTION_BY_TYPE[pr_type]

    return {
        "type": pr_type,
        "scope": scope,
        "breaking": breaking,
        "description": description,
        "bump": bump,
        "section": section,
    }


def get_latest_semver_tag(tags: list[str]) -> tuple[str | None, tuple[int, int, int]]:
    """Return the highest vX.Y.Z tag and its numeric tuple, defaulting to v0.0.0."""
    parsed_tags: list[tuple[tuple[int, int, int], str]] = []
    for tag in tags:
        match = SEMVER_TAG_PATTERN.match(tag.strip())
        if match:
            version = (int(match.group(1)), int(match.group(2)), int(match.group(3)))
            parsed_tags.append((version, tag.strip()))

    if not parsed_tags:
        return None, (0, 0, 0)

    parsed_tags.sort(key=lambda item: item[0], reverse=True)
    best_version, best_tag = parsed_tags[0]
    return best_tag, best_version


def bump_version(current: tuple[int, int, int], bump: str) -> str:
    """Compute the next vX.Y.Z tag given current version tuple and bump level."""
    major, minor, patch = current
    if bump == "major":
        return f"v{major + 1}.0.0"
    if bump == "minor":
        return f"v{major}.{minor + 1}.0"
    if bump == "patch":
        return f"v{major}.{minor}.{patch + 1}"
    raise ValueError(f"Unsupported bump type: {bump}")


def build_changelog_entry(
    new_tag: str,
    prev_tag: str | None,
    parsed: dict[str, str | bool | None],
    pr_number: str,
    pr_url: str,
    pr_author: str,
    repo_url: str,
    release_date: str,
) -> str:
    """Format a Keep-a-Changelog entry for the new release."""
    repo_url = repo_url.rstrip("/")
    if repo_url:
        if prev_tag:
            heading = f"## [{new_tag}]({repo_url}/compare/{prev_tag}...{new_tag}) - {release_date}"
        else:
            heading = f"## [{new_tag}]({repo_url}/releases/tag/{new_tag}) - {release_date}"
    else:
        heading = f"## [{new_tag}] - {release_date}"

    scope = parsed["scope"]
    description = parsed["description"]
    bullet = f"- **{scope}**: {description}" if scope else f"- {description}"

    if pr_number and pr_url:
        bullet += f" ([#{pr_number}]({pr_url}))"
    elif pr_number:
        bullet += f" (#{pr_number})"

    if pr_author:
        bullet += f" by @{pr_author}"

    section = parsed["section"]
    return f"{heading}\n\n### {section}\n\n{bullet}"


def update_changelog(changelog_path: Path, entry: str) -> str:
    """Insert the new release entry at the top of the version history in CHANGELOG.md."""
    if changelog_path.exists():
        content = changelog_path.read_text(encoding="utf-8")
    else:
        content = CHANGELOG_HEADER

    release_heading = re.search(r"^## \[v\d+\.\d+\.\d+\]", content, flags=re.MULTILINE)
    if release_heading:
        idx = release_heading.start()
        prefix = content[:idx].rstrip()
        suffix = content[idx:].lstrip()
        updated = f"{prefix}\n\n{entry}\n\n{suffix.rstrip()}\n"
    else:
        prefix = content.rstrip()
        updated = f"{prefix}\n\n{entry}\n" if prefix else f"{entry}\n"

    changelog_path.write_text(updated, encoding="utf-8")
    return updated


def main() -> int:
    pr_title = os.environ.get("PR_TITLE", "")
    pr_number = os.environ.get("PR_NUMBER", "").strip()
    pr_url = os.environ.get("PR_URL", "").strip()
    pr_author = os.environ.get("PR_AUTHOR", "").strip()
    repo_url = os.environ.get("REPO_URL", "").strip()
    changelog_file = Path(os.environ.get("CHANGELOG_PATH", "CHANGELOG.md"))

    try:
        parsed = parse_pr_title(pr_title)
    except ValueError as exc:
        print(f"::error::{exc}", file=sys.stderr)
        return 1

    raw_tags = subprocess.check_output(["git", "tag", "--list"], text=True).splitlines()
    prev_tag, current_version = get_latest_semver_tag(raw_tags)
    new_tag = bump_version(current_version, str(parsed["bump"]))

    existing_tags = {tag.strip() for tag in raw_tags if tag.strip()}
    if new_tag in existing_tags:
        print(f"::error::Tag {new_tag} already exists.", file=sys.stderr)
        return 1

    release_date = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    entry = build_changelog_entry(
        new_tag=new_tag,
        prev_tag=prev_tag,
        parsed=parsed,
        pr_number=pr_number,
        pr_url=pr_url,
        pr_author=pr_author,
        repo_url=repo_url,
        release_date=release_date,
    )
    update_changelog(changelog_file, entry)

    github_output = os.environ.get("GITHUB_OUTPUT")
    if github_output:
        with open(github_output, "a", encoding="utf-8") as fh:
            fh.write(f"prev_tag={prev_tag or 'v0.0.0'}\n")
            fh.write(f"new_tag={new_tag}\n")
            fh.write(f"bump={parsed['bump']}\n")

    print(f"Previous version: {prev_tag or 'v0.0.0 (initial)'}")
    print(f"Bump type:        {parsed['bump']}")
    print(f"New version:      {new_tag}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
