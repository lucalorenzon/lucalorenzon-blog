"""Writes the names of the robots the site's robots.txt blocks.

The robots.txt blocks the robots that collect text to train AI models and
lets through those that read a page for a user or index it for search. The
list of AI robots is kept by a community project; a copy of its robots.json
at a pinned commit is committed in ai-robots-txt/ next to this script, with
the project's MIT licence, which requires the notice to travel with the copy.
This step reads that copy, checks its checksum, filters it and hands the build
the names to block as a plain file (one per line, sorted). It never uses the
network: a build must not fail because GitHub's servers do.

With --check-updates it instead tells what would change in the blocked list
if the pin moved to the project's latest commit. Only this mode needs the
network. With --json as well it prints the same findings as one JSON object,
for the step that opens an issue when the blocked list would change
(scripts/version-check).

Run: python3 scripts/robots-list/robots_list.py --output FILE
     python3 scripts/robots-list/robots_list.py --check-updates [--json]
Tests: python3 -m unittest discover -s scripts/robots-list -p 'test_*.py'
"""

import argparse
import hashlib
import json
import os
import sys
import urllib.parse
import urllib.request
from collections.abc import Callable, Mapping
from pathlib import Path
from typing import Any

# The pinned source: robots.json of https://github.com/ai-robots-txt/ai.robots.txt
# at this commit (2026-12-10), committed as ai-robots-txt/robots.json. The
# commit records where the copy came from and is where --check-updates starts.
# Moving the pin is a deliberate act: run --check-updates, read what would
# change, then replace ai-robots-txt/robots.json (and LICENSE, if it changed)
# with the project's files at the new commit and change the two constants
# below.
PROJECT = "ai-robots-txt/ai.robots.txt"
PINNED_COMMIT = "c38190b10c2f25ccdd6a2fff1002fdd420e0798d"
PINNED_SHA256 = "e90642d08e2e4eb9d9fd95ee347c9f4c20aa164702e4cfc2ce6467985d6b72b0"

# Where the committed copy lives, relative to the repository.
COMMITTED_LIST = Path("scripts/robots-list/ai-robots-txt/robots.json")

# Only robots whose function is one of these pass: a robot that is new or
# unclear stays blocked until it falls into one of them.
ALLOWED_FUNCTIONS = (
    "AI Assistants",
    "AI Search Crawlers",
    "AI Agents",
    "AI Coding Agents",
)

# The categories the project uses again and again. Any other function text is
# a description of its own, which may hide a robot that reads on request.
KNOWN_FUNCTIONS = (
    *ALLOWED_FUNCTIONS,
    "AI Data Scrapers",
    "AI Data Providers",
    "Undocumented AI Agents",
)

# Robots whose own description says they only search or read on request, so
# they pass although their function is not in ALLOWED_FUNCTIONS.
EXCEPTIONS = (
    "Claude-SearchBot",
    "OAI-SearchBot",
    "PerplexityBot",
    "MistralAI-Index",
    "MistralAI-User/1.0",
    "cohere-ai",
    "iaskspider/2.0",
    "Andibot",
)

# Robots the filter would let through by their function, blocked by the
# project's choice. The rule: a search service offered to the agents of
# others, sold or free, passes only if it declares it does not train on the
# pages and gives the text together with its source. Why each robot is here
# is in its card: docs/board/cards/move-the-robots-list-pin-to-december-10.md
# (FreeSerpAIBot).
BLOCKED_BY_CHOICE = ("FreeSerpAIBot",)

# The list has an entry for this policy token. It is not a robot: the Rust
# build writes its group in robots.txt itself, so it is left out here.
USAGE_TOKEN = "__usage_ai-training"

# Robot name -> its function text, the only part of robots.json used here.
Functions = dict[str, str]


class RobotsListError(Exception):
    """The list could not be read or did not match the pin."""


def raw_url(commit: str) -> str:
    return f"https://raw.githubusercontent.com/{PROJECT}/{commit}/robots.json"


def request_headers(url: str, environment: Mapping[str, str]) -> dict[str, str]:
    """The headers to send to url.

    GitHub's API lets an unauthenticated client make 60 requests an hour per
    address, which on the shared runners of GitHub Actions is used up by
    others. So the token, if there is one, goes along, but only to the API's
    own host: any other host must never see it.
    """
    headers = {"User-Agent": "lucalorenzon-blog robots-list check"}
    token = environment.get("GITHUB_TOKEN")
    if token and urllib.parse.urlparse(url).hostname == "api.github.com":
        headers["Authorization"] = f"Bearer {token}"
    return headers


def http_get(url: str) -> bytes:
    request = urllib.request.Request(url, headers=request_headers(url, os.environ))
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            return response.read()
    except OSError as error:  # URLError and timeouts are OSErrors
        raise RobotsListError(f"cannot download {url}: {error}") from error


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def parse_functions(data: bytes) -> Functions:
    try:
        robots = json.loads(data.decode("utf-8"))
        return {name: str(entry["function"]).strip() for name, entry in robots.items()}
    except (ValueError, KeyError, TypeError, AttributeError) as error:
        raise RobotsListError(
            f"robots.json is not in the expected shape: {error}"
        ) from error


def is_blocked(name: str, function: str) -> bool:
    if name == USAGE_TOKEN:
        return False
    if name in BLOCKED_BY_CHOICE:
        return True
    return function.strip() not in ALLOWED_FUNCTIONS and name not in EXCEPTIONS


def blocked_names(functions: Functions) -> list[str]:
    return sorted(
        name for name, function in functions.items() if is_blocked(name, function)
    )


def render(names: list[str]) -> str:
    return "".join(f"{name}\n" for name in names)


def write(output: Path, text: str) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8", newline="\n")


def pinned_list(repo: Path, expected: str | None = None) -> bytes:
    """The committed robots.json, checked against the pin."""
    expected = expected or PINNED_SHA256
    path = repo / COMMITTED_LIST
    try:
        data = path.read_bytes()
    except OSError as error:
        raise RobotsListError(f"cannot read {path}: {error}") from error
    actual = sha256(data)
    if actual != expected:
        # Either the file was edited by hand or the pin was moved without it.
        raise RobotsListError(
            f"{path} does not match PINNED_SHA256 (expected {expected}, got {actual})"
        )
    return data


def compare(old: Functions, new: Functions) -> dict[str, list[str]]:
    """What changes in the blocked list when the list goes from old to new."""

    def blocked(functions: Functions, name: str) -> bool:
        return is_blocked(name, functions[name])

    added = sorted(set(new) - set(old))
    kept = sorted(set(new) & set(old))
    # A new robot with a function of its own may be one to except: tell apart.
    new_blocked = [name for name in added if blocked(new, name)]
    return {
        "allowed_to_blocked": [
            n for n in kept if not blocked(old, n) and blocked(new, n)
        ],
        "blocked_to_allowed": [
            n for n in kept if blocked(old, n) and not blocked(new, n)
        ],
        "new_blocked_own_description": [
            n for n in new_blocked if new[n] not in KNOWN_FUNCTIONS
        ],
        "new_blocked_known_category": [
            n for n in new_blocked if new[n] in KNOWN_FUNCTIONS
        ],
        "new_allowed": [n for n in added if not blocked(new, n) and n != USAGE_TOKEN],
        "vanished_exceptions": [n for n in EXCEPTIONS if n not in new],
        "vanished_blocked_by_choice": [n for n in BLOCKED_BY_CHOICE if n not in new],
    }


def report(changes: dict[str, list[str]], new: Functions) -> list[str]:
    titles = {
        "allowed_to_blocked": "Would go from allowed to blocked",
        "blocked_to_allowed": "Would go from blocked to allowed",
        "new_blocked_own_description": (
            "New and blocked, with a description of their own (maybe an exception)"
        ),
        "new_blocked_known_category": "New and blocked, in a known category",
        "new_allowed": "New and allowed",
        "vanished_exceptions": "Exceptions no longer in the list",
        "vanished_blocked_by_choice": "Blocked by choice, no longer in the list",
    }
    lines: list[str] = []
    for key, title in titles.items():
        names = changes[key]
        if not names:
            continue
        lines.append(f"{title}:")
        for name in names:
            suffix = f"  [{new[name]}]" if key.startswith("new_blocked") else ""
            lines.append(f"  {name}{suffix}")
    return lines


def newer_commits(commits: list[dict], pinned: str) -> list[dict]:
    """The commits before the pinned one in a newest-first list."""
    for position, commit in enumerate(commits):
        if commit["sha"] == pinned:
            return commits[:position]
    raise RobotsListError(
        f"the pinned commit {pinned} is not in the project's recent history"
    )


def commits_changing_list(download: Callable[[str], bytes]) -> list[dict]:
    """Commits that changed robots.json after the pinned one, newest first."""
    commits: list[dict] = []
    for page in range(1, 6):
        url = (
            f"https://api.github.com/repos/{PROJECT}/commits"
            f"?path=robots.json&per_page=100&page={page}"
        )
        try:
            batch = json.loads(download(url).decode("utf-8"))
        except ValueError as error:
            raise RobotsListError(f"GitHub's answer is not JSON: {error}") from error
        commits.extend(batch)
        if any(c["sha"] == PINNED_COMMIT for c in batch) or len(batch) < 100:
            break
    return newer_commits(commits, PINNED_COMMIT)


def find_updates(
    repo: Path, download: Callable[[str], bytes] | None = None
) -> dict[str, Any]:
    """What moving the pin to the latest commit would change.

    Text and JSON output both come from this, so they cannot disagree.
    latest_commit is None when no commit changed robots.json after the pin.
    """
    download = download or http_get
    old = parse_functions(pinned_list(repo))
    newer = commits_changing_list(download)
    if not newer:
        return {
            "pinned_commit": PINNED_COMMIT,
            "latest_commit": None,
            "latest_date": None,
            "commits_after_pin": 0,
            "blocked_list_changes": False,
            "blocked_now": len(blocked_names(old)),
            "blocked_after": len(blocked_names(old)),
            "report": [],
            "latest_sha256": None,
            "latest_url": None,
        }
    latest = newer[0]
    # A preview of the newest version: no checksum, it is not pinned yet.
    data = download(raw_url(latest["sha"]))
    new = parse_functions(data)
    return {
        "pinned_commit": PINNED_COMMIT,
        "latest_commit": latest["sha"],
        "latest_date": latest["commit"]["committer"]["date"],
        "commits_after_pin": len(newer),
        "blocked_list_changes": blocked_names(old) != blocked_names(new),
        "blocked_now": len(blocked_names(old)),
        "blocked_after": len(blocked_names(new)),
        "report": report(compare(old, new), new),
        "latest_sha256": sha256(data),
        "latest_url": raw_url(latest["sha"]),
    }


def how_to_move_the_pin(updates: dict[str, Any]) -> list[str]:
    return [
        "To move the pin:",
        f"  1. download {updates['latest_url']}",
        f"     and put it at {COMMITTED_LIST} (check LICENSE too);",
        "  2. set in robots_list.py:",
        f'     PINNED_COMMIT = "{updates["latest_commit"]}"',
        f'     PINNED_SHA256 = "{updates["latest_sha256"]}"',
    ]


def check_updates(
    repo: Path, download: Callable[[str], bytes] | None = None, as_json: bool = False
) -> int:
    updates = find_updates(repo, download)
    if as_json:
        print(json.dumps(updates, indent=2))
        return 0
    if updates["latest_commit"] is None:
        print(f"Up to date: no commit changed robots.json after {PINNED_COMMIT}.")
        return 0
    print(
        f"{updates['commits_after_pin']} commit(s) changed robots.json after the pin; "
        f"the latest is from {updates['latest_date']}."
    )
    print(
        f"Blocked now: {updates['blocked_now']}; "
        f"blocked after the move: {updates['blocked_after']}."
    )
    lines = updates["report"]
    print("\n".join(lines) if lines else "The blocked list would not change.")
    print("\n".join(how_to_move_the_pin(updates)))
    return 0


def main(argv: list[str] | None = None) -> int:
    default_repo = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(
        description="Write the names of the robots to block, or check for a newer list."
    )
    parser.add_argument("--repo", type=Path, default=default_repo)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--check-updates", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    if args.check_updates == (args.output is not None):
        parser.error("give exactly one of --output FILE and --check-updates")
    if args.json and not args.check_updates:
        parser.error("--json is only valid together with --check-updates")

    try:
        if args.check_updates:
            return check_updates(args.repo, as_json=args.json)
        # An error is an error here in the pipeline and on a laptop alike: a
        # list other than the pinned one must never reach the site.
        names = blocked_names(parse_functions(pinned_list(args.repo)))
        write(args.output, render(names))
    except RobotsListError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
