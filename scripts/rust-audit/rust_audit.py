"""Turns the findings of `cargo audit` on Cargo.lock into GitHub issues.

A new advisory can be published for a version the lock file already holds,
with no change in the repository, and the check on every push (the build's
scripts/audit-dependencies.sh) does not run until someone pushes. This step is
the daily one: it runs the pinned `cargo audit` (version and checksum live in
scripts/audit-dependencies.sh, which prints the program's path with
`--print-audit`) and keeps one issue, with the label "rust-audit", for each
finding. Why: docs/board/cards/audit-rust-dependencies-every-day.md

What a finding is, and what marks two as the same (the "key"):

- an advisory of the RustSec database, found in a vulnerability or in a
  warning that carries one (unmaintained, unsound, notice): its key is the
  advisory's identifier. One crate may sit in the lock file at several
  versions hit by the same advisory: one issue names them all;
- a version withdrawn from crates.io (yanked) has no advisory: its key is the
  crate with that version, so another withdrawn version is another finding.

A hidden marker in the issue's body (not its title, which a person may edit)
holds the key and the crate versions the issue names. What a run does:

- no issue for the key: open one;
- an open issue, with the same versions: nothing; with other versions: update
  its title and body;
- a closed issue whose finding is still reported: reopen and update it. Closing
  means "accepted" or "corrected": an accepted finding is written, with its
  reason, in the `ignore` list of .cargo/audit.toml (which `cargo audit` and the
  build both read), and a corrected one leaves the lock file; a finding still
  reported is neither. A withdrawn version cannot be accepted, so its closed
  issue is reopened every day while the version stays in the lock file;
- an open issue whose finding is no longer reported: close it with a comment
  that says why. `cargo audit` does not say, so the reason is deduced:
  "accepted" if its advisory is in the ignore list; "corrected" if none of the
  versions in its marker is in Cargo.lock any more; otherwise "no longer
  reported by RustSec, probably withdrawn" (a deduction, not read from the
  database).

Run (read-only: prints what it would do, writes nothing):
  GITHUB_TOKEN=$(gh auth token) python3 scripts/rust-audit/rust_audit.py
Run and write (what the daily workflow does; needs a token that may write issues):
  GITHUB_TOKEN=... python3 scripts/rust-audit/rust_audit.py --apply
Check another lock file or project (a directory holding Cargo.lock, with its
own .cargo/audit.toml if any, or the lock file itself):
  python3 scripts/rust-audit/rust_audit.py --project path/to/dir-or-Cargo.lock
Tests: python3 -m unittest discover -s scripts/rust-audit -p 'test_*.py'

The repository is read from GITHUB_REPOSITORY (set by GitHub Actions) or, when
that is absent, from the "origin" remote. The token is optional for reading
but, on GitHub's shared runners, the unauthenticated limit of 60 requests an
hour is shared with others and is used up; it is required with --apply. It is
only ever sent to api.github.com.

Exit status: 0 when the check ran, whether or not it found something (the
issue is the signal; `cargo audit` itself exits 1 on a vulnerability even with
--json, and that is a finding, not a failure); 1 when it could not run (the
program does not start, its output is not the expected JSON, the advisory
database cannot be fetched, GitHub answers unexpectedly), so that the failed
run is mailed by GitHub; 2 for a wrong command line.

Style and the few helpers (request_headers, check, Response) follow
scripts/version-check/version_check.py; the scripts are kept free of imports
from one another, so they are written twice.
"""

import json
import os
import re
import subprocess
import sys
import tomllib
import urllib.error
import urllib.parse
import urllib.request
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from pathlib import Path

LABEL = "rust-audit"
LABEL_COLOR = "b60205"
LABEL_DESCRIPTION = "A finding of cargo audit on the Rust dependencies"
PAGE_SIZE = 100
ADVISORY_URL = "https://rustsec.org/advisories/"
AUDIT_CONFIG = Path(".cargo") / "audit.toml"
MARKER_PATTERN = re.compile(r"<!-- rust-audit: key=(\S+) versions=(\S*) -->")
REPOSITORY_PATTERNS = (
    re.compile(r"^([\w.-]+)/([\w.-]+?)(?:\.git)?$"),
    re.compile(r"^https://github\.com/([\w.-]+)/([\w.-]+?)(?:\.git)?/?$"),
    re.compile(r"^(?:ssh://)?git@github\.com[:/]([\w.-]+)/([\w.-]+?)(?:\.git)?/?$"),
)
KIND_TEXT = {
    "vulnerability": "a known vulnerability",
    "unmaintained": "a crate that is no longer maintained",
    "unsound": "a crate with an unsoundness problem",
    "notice": "a notice",
}
REASON_ACCEPTED = "accepted: the advisory is in the ignore list of `.cargo/audit.toml`"
REASON_CORRECTED = (
    "corrected: none of the versions named here is in `Cargo.lock` any more"
)
REASON_WITHDRAWN = (
    "no longer reported by RustSec, probably withdrawn. This is a deduction: "
    "the advisory is not in the ignore list and the versions named here are "
    "still in `Cargo.lock`."
)


@dataclass(frozen=True)
class CommandResult:
    returncode: int
    stdout: str
    stderr: str


# Runs a command in a directory. It returns the result whatever the exit status
# and raises only when the program cannot be started.
Runner = Callable[[list[str], Path], CommandResult]


@dataclass(frozen=True)
class Response:
    status: int
    body: bytes


# Sends a request to GitHub's API: method, URL, optional JSON payload. A status
# of 400 or more is returned, not raised, because a 404 is sometimes an answer.
Api = Callable[[str, str, object | None], Response]


class RustAuditError(Exception):
    """The check could not run or an answer was not what was expected."""


@dataclass(frozen=True)
class Finding:
    """One thing cargo audit reported, in the form an issue needs."""

    key: str  # an advisory id, or "yanked:<crate>@<version>"
    versions: tuple[str, ...]  # "<crate>@<version>", sorted
    title: str
    body: str  # Markdown, ends with the marker


@dataclass(frozen=True)
class Issue:
    number: int
    is_open: bool
    key: str
    versions: tuple[str, ...]


@dataclass(frozen=True)
class Action:
    kind: str  # "open", "update", "reopen", "close" or "nothing"
    key: str
    number: int | None = None  # the issue to change, or the one that covers it
    finding: Finding | None = None  # for open, update, reopen and nothing
    reason: str | None = None  # for close


def marker(key: str, versions: tuple[str, ...]) -> str:
    """The hidden comment that tells a later run which finding an issue is."""
    return f"<!-- rust-audit: key={key} versions={','.join(versions)} -->"


def request_headers(url: str, environment: Mapping[str, str]) -> dict[str, str]:
    """The token goes only to GitHub's API host: no other host may see it.

    Same rule as in scripts/version-check/version_check.py.
    """
    headers = {
        "User-Agent": "lucalorenzon-blog rust-audit",
        "Accept": "application/vnd.github+json",
    }
    token = environment.get("GITHUB_TOKEN")
    if token and urllib.parse.urlparse(url).hostname == "api.github.com":
        headers["Authorization"] = f"Bearer {token}"
    return headers


def http_api(method: str, url: str, payload: object | None = None) -> Response:
    headers = request_headers(url, os.environ)
    data = None
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    request = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            return Response(response.status, response.read())
    except urllib.error.HTTPError as error:
        return Response(error.code, error.read())
    except OSError as error:  # URLError and timeouts are OSErrors
        raise RustAuditError(f"cannot reach {url}: {error}") from error


def run_command(command: list[str], cwd: Path) -> CommandResult:
    try:
        result = subprocess.run(
            command, cwd=cwd, capture_output=True, text=True, check=False
        )
    except OSError as error:
        raise RustAuditError(f"cannot run {' '.join(command)}: {error}") from error
    return CommandResult(result.returncode, result.stdout, result.stderr)


def run_checked(run: Runner, command: list[str], cwd: Path) -> str:
    """The output of a command that must succeed."""
    result = run(command, cwd)
    if result.returncode != 0:
        raise RustAuditError(f"{' '.join(command)} failed: {result.stderr.strip()}")
    return result.stdout


def parse_audit_output(text: str) -> dict[str, object]:
    """cargo audit's JSON, with the parts the check reads shown to be there."""
    try:
        data = json.loads(text)
        if not isinstance(data, dict):
            raise TypeError("not an object")
        vulnerabilities = data["vulnerabilities"]["list"]
        warnings = data["warnings"]
        if not isinstance(vulnerabilities, list) or not isinstance(warnings, dict):
            raise TypeError("unexpected shape")
    except (ValueError, KeyError, TypeError) as error:
        raise RustAuditError(
            f"the output of cargo audit is not the expected JSON: {error}"
        ) from error
    return data


def run_audit(run: Runner, root: Path, lock_file: Path, cwd: Path) -> dict[str, object]:
    """Runs the pinned cargo audit on a lock file and returns its JSON.

    Exit status 1 with JSON on stdout is a vulnerability found: a finding. Any
    other status, or output that is not JSON, is a failure of the check.
    """
    path = run_checked(
        run, [str(root / "scripts" / "audit-dependencies.sh"), "--print-audit"], root
    ).strip()
    if not path:
        raise RustAuditError("scripts/audit-dependencies.sh printed no path")
    program = root / path
    result = run([str(program), "audit", "--json", "-f", str(lock_file)], cwd)
    if result.returncode not in (0, 1):
        raise RustAuditError(
            f"cargo audit failed with status {result.returncode}: "
            f"{result.stderr.strip()[-500:]}"
        )
    try:
        return parse_audit_output(result.stdout)
    except RustAuditError as error:
        # Exit 1 and no JSON is how cargo audit fails, for example when the
        # advisory database cannot be fetched.
        raise RustAuditError(
            f"{error}; stderr: {result.stderr.strip()[-500:]}"
        ) from error


def package_version(item: Mapping[str, object]) -> str:
    package = item["package"]
    if not isinstance(package, dict):
        raise TypeError("a package is not an object")
    return f"{package['name']}@{package['version']}"


def body_lines(kind: str, key: str, versions: tuple[str, ...], patched: list[str]):
    crates = ", ".join(f"`{v.replace('@', ' ')}`" for v in versions)
    if kind == "yanked":
        return [
            (
                "A version in `Cargo.lock` has been withdrawn from crates.io "
                "(yanked), usually because it was found to be broken."
            ),
            "",
            f"In the lock file: {crates}.",
            "",
            (
                "Update the crate to a version that is not withdrawn. A withdrawn "
                "version cannot be accepted: closing this issue without updating "
                "makes the next daily run reopen it."
            ),
        ]
    return [
        f"Found in `Cargo.lock`: {crates}.",
        "",
        "Patched versions: " + (", ".join(f"`{p}`" for p in patched) or "none"),
        "",
        f"Advisory: {ADVISORY_URL}{key}",
        "",
        (
            "To accept this finding, write its identifier, with the reason, in "
            "the `ignore` list of `.cargo/audit.toml`: the build then no longer "
            "reports it and the next daily run closes this issue. Closing this "
            "issue without doing that makes the next daily run reopen it."
        ),
    ]


def findings_from(data: Mapping[str, object]) -> list[Finding]:
    """One finding per advisory id and per withdrawn crate version."""
    items: list[object] = list(data["vulnerabilities"]["list"])  # type: ignore[index]
    for group in data["warnings"].values():  # type: ignore[union-attr]
        if not isinstance(group, list):
            raise RustAuditError("a group of warnings is not a list")
        items.extend(group)
    advisories: dict[str, dict[str, object]] = {}
    withdrawn: dict[str, Finding] = {}
    try:
        for item in items:
            if not isinstance(item, dict):
                raise TypeError("an entry is not an object")
            version = package_version(item)
            advisory = item.get("advisory")
            if advisory is None:
                if item["kind"] != "yanked":
                    raise ValueError(f"{version} has neither an advisory nor yanked")
                key = f"yanked:{version}"
                versions = (version,)
                crate_text = version.replace("@", " ")
                body = "\n".join(
                    [
                        *body_lines("yanked", key, versions, []),
                        "",
                        marker(key, versions),
                    ]
                )
                withdrawn[key] = Finding(
                    key, versions, f"{crate_text} is withdrawn from crates.io", body
                )
                continue
            known = advisories.setdefault(
                str(advisory["id"]),
                {
                    "title": str(advisory["title"]),
                    "kind": str(item.get("kind") or "vulnerability"),
                    "versions": set(),
                    "patched": [],
                },
            )
            known["versions"].add(version)  # type: ignore[union-attr]
            versions_info = item.get("versions") or {}
            for patched in versions_info.get("patched", []):  # type: ignore[union-attr]
                if patched not in known["patched"]:  # type: ignore[operator]
                    known["patched"].append(patched)  # type: ignore[union-attr]
    except (KeyError, TypeError, ValueError, AttributeError) as error:
        raise RustAuditError(
            f"cargo audit reported something unexpected: {error}"
        ) from error
    found = list(withdrawn.values())
    for key, info in advisories.items():
        versions = tuple(sorted(info["versions"]))  # type: ignore[arg-type]
        kind = str(info["kind"])
        crates = ", ".join(v.replace("@", " ") for v in versions)
        lines = [
            f"{key}: {info['title']}",
            "",
            f"Kind: {KIND_TEXT.get(kind, kind)}.",
            "",
            *body_lines(kind, key, versions, info["patched"]),  # type: ignore[arg-type]
            "",
            marker(key, versions),
        ]
        found.append(
            Finding(
                key, versions, f"{key}: {info['title']} ({crates})", "\n".join(lines)
            )
        )
    return sorted(found, key=lambda f: f.key)


def parse_repository(text: str) -> str:
    """'owner/name' from 'owner/name' or from a GitHub remote's address."""
    for pattern in REPOSITORY_PATTERNS:
        match = pattern.match(text.strip())
        if match:
            return f"{match.group(1)}/{match.group(2)}"
    raise RustAuditError(f"{text!r} is not a GitHub repository")


def repository(environment: Mapping[str, str], run: Runner, root: Path) -> str:
    named = environment.get("GITHUB_REPOSITORY")
    if named:
        return parse_repository(named)
    return parse_repository(
        run_checked(run, ["git", "remote", "get-url", "origin"], root)
    )


def parse_issue(item: object) -> Issue | None:
    """An issue we opened, recognised by the marker in its body; else None."""
    if not isinstance(item, dict) or "pull_request" in item:
        return None
    try:
        number, state = int(item["number"]), str(item["state"])
    except (KeyError, TypeError, ValueError) as error:
        raise RustAuditError(f"an issue has no number or state: {error}") from error
    match = MARKER_PATTERN.search(str(item.get("body") or ""))
    if not match:
        return None
    versions = tuple(v for v in match.group(2).split(",") if v)
    return Issue(number, state == "open", match.group(1), versions)


def reason_for_closing(
    issue: Issue, ignored: frozenset[str], locked: frozenset[str]
) -> str:
    if issue.key in ignored:
        return REASON_ACCEPTED
    if not any(version in locked for version in issue.versions):
        return REASON_CORRECTED
    return REASON_WITHDRAWN


def decide(
    findings: list[Finding],
    issues: list[Issue],
    ignored: frozenset[str],
    locked: frozenset[str],
) -> list[Action]:
    """What to do about each finding and each open issue.

    Pure on purpose: the whole policy is here, and the tests cover its branches.
    If two issues carry the same key (a person copied one), the open one with
    the highest number is the one that counts.
    """
    by_key: dict[str, Issue] = {}
    for issue in sorted(issues, key=lambda i: (i.is_open, i.number)):
        by_key[issue.key] = issue
    actions = []
    for finding in findings:
        issue = by_key.get(finding.key)
        if issue is None:
            actions.append(Action("open", finding.key, None, finding))
        elif not issue.is_open:
            actions.append(Action("reopen", finding.key, issue.number, finding))
        elif issue.versions != finding.versions:
            actions.append(Action("update", finding.key, issue.number, finding))
        else:
            actions.append(Action("nothing", finding.key, issue.number, finding))
    reported = {f.key for f in findings}
    for key, issue in sorted(by_key.items()):
        if issue.is_open and key not in reported:
            reason = reason_for_closing(issue, ignored, locked)
            actions.append(Action("close", key, issue.number, None, reason))
    return actions


def check(response: Response, what: str, allowed: tuple[int, ...] = ()) -> Response:
    if response.status >= 400 and response.status not in allowed:
        detail = response.body.decode("utf-8", "replace")[:200]
        raise RustAuditError(f"{what} failed with {response.status}: {detail}")
    return response


def existing_issues(api: Api, repo: str) -> list[Issue]:
    issues = []
    page = 1
    while True:
        url = (
            f"https://api.github.com/repos/{repo}/issues?labels={LABEL}"
            f"&state=all&per_page={PAGE_SIZE}&page={page}"
        )
        body = check(api("GET", url, None), "listing the issues").body
        try:
            items = json.loads(body.decode("utf-8"))
        except ValueError as error:
            raise RustAuditError(f"the list of issues is not JSON: {error}") from error
        if not isinstance(items, list):
            raise RustAuditError("the list of issues is not a list")
        issues.extend(i for i in map(parse_issue, items) if i is not None)
        if len(items) < PAGE_SIZE:
            return issues
        page += 1


def ensure_label(api: Api, repo: str) -> None:
    base = f"https://api.github.com/repos/{repo}/labels"
    found = check(api("GET", f"{base}/{LABEL}", None), "reading the label", (404,))
    if found.status != 404:
        return
    check(
        api(
            "POST",
            base,
            {"name": LABEL, "color": LABEL_COLOR, "description": LABEL_DESCRIPTION},
        ),
        "creating the label",
    )


def describe(action: Action) -> str:
    title = action.finding.title if action.finding else action.key
    if action.kind == "open":
        return f"would open an issue: {title}"
    if action.kind == "update":
        return f"would update issue #{action.number}: {title}"
    if action.kind == "reopen":
        return f"would reopen and update issue #{action.number}: {title}"
    if action.kind == "close":
        return f"would close issue #{action.number} ({action.key}), {action.reason}"
    return f"nothing to do: issue #{action.number} already covers: {title}"


def close_comment(reason: str) -> str:
    return f"Closed by the daily check: this finding is {reason}"


def apply(api: Api, repo: str, actions: list[Action]) -> list[str]:
    """Do what decide() said; returns one line per action."""
    base = f"https://api.github.com/repos/{repo}/issues"
    lines = []
    label_ready = False
    for action in actions:
        finding = action.finding
        if action.kind == "nothing":
            lines.append(describe(action))
        elif action.kind == "close":
            reason = action.reason or REASON_WITHDRAWN
            url = f"{base}/{action.number}"
            check(
                api("POST", f"{url}/comments", {"body": close_comment(reason)}),
                "commenting on an issue",
            )
            check(
                api("PATCH", url, {"state": "closed", "state_reason": "completed"}),
                "closing an issue",
            )
            lines.append(f"closed issue #{action.number} ({action.key}), {reason}")
        elif finding is None:
            raise RustAuditError(f"the action {action.kind} has no finding")
        elif action.kind == "update":
            payload = {"title": finding.title, "body": finding.body}
            check(api("PATCH", f"{base}/{action.number}", payload), "updating an issue")
            lines.append(f"updated issue #{action.number}: {finding.title}")
        elif action.kind == "reopen":
            payload = {"title": finding.title, "body": finding.body, "state": "open"}
            check(
                api("PATCH", f"{base}/{action.number}", payload), "reopening an issue"
            )
            lines.append(
                f"reopened and updated issue #{action.number}: {finding.title}"
            )
        else:
            if not label_ready:
                ensure_label(api, repo)
                label_ready = True
            payload = {
                "title": finding.title,
                "body": finding.body,
                "labels": [LABEL],
            }
            created = check(api("POST", base, payload), "opening an issue")
            try:
                number = json.loads(created.body.decode("utf-8"))["number"]
            except (ValueError, KeyError, TypeError) as error:
                raise RustAuditError(
                    f"GitHub's answer has no number: {error}"
                ) from error
            lines.append(f"opened issue #{number}: {finding.title}")
    return lines


def read_ignored(config: Path) -> frozenset[str]:
    """The advisories `cargo audit` is told to ignore, in .cargo/audit.toml."""
    if not config.is_file():
        return frozenset()
    try:
        data = tomllib.loads(config.read_text(encoding="utf-8"))
        ignore = data.get("advisories", {}).get("ignore", [])
        if not isinstance(ignore, list) or not all(isinstance(i, str) for i in ignore):
            raise TypeError("`ignore` is not a list of text")
    except (OSError, ValueError, TypeError, AttributeError) as error:
        raise RustAuditError(f"cannot read {config}: {error}") from error
    return frozenset(ignore)


def read_locked(lock_file: Path) -> frozenset[str]:
    """Every '<crate>@<version>' in the lock file."""
    try:
        data = tomllib.loads(lock_file.read_text(encoding="utf-8"))
        return frozenset(f"{p['name']}@{p['version']}" for p in data.get("package", []))
    except (OSError, ValueError, KeyError, TypeError) as error:
        raise RustAuditError(f"cannot read {lock_file}: {error}") from error


USAGE = "usage: rust_audit.py [--apply] [--project DIRECTORY-OR-CARGO.LOCK]"


def parse_arguments(argv: list[str]) -> tuple[bool, Path | None] | None:
    do_apply, project = False, None
    rest = list(argv)
    while rest:
        argument = rest.pop(0)
        if argument == "--apply" and not do_apply:
            do_apply = True
        elif argument == "--project" and project is None and rest:
            project = Path(rest.pop(0))
        else:
            return None
    return do_apply, project


def main(
    argv: list[str] | None = None,
    run: Runner | None = None,
    api: Api | None = None,
    environment: Mapping[str, str] | None = None,
    root: Path | None = None,
) -> int:
    parsed = parse_arguments(argv or [])
    if parsed is None:
        print(USAGE, file=sys.stderr)
        return 2
    do_apply, project = parsed
    environment = os.environ if environment is None else environment
    if do_apply and not environment.get("GITHUB_TOKEN"):
        print("error: --apply needs GITHUB_TOKEN to write issues", file=sys.stderr)
        return 1
    root = root or Path(__file__).resolve().parents[2]
    run = run or run_command
    api = api or http_api
    target = (project or root).resolve()
    lock_file = target if target.is_file() else target / "Cargo.lock"
    directory = lock_file.parent
    try:
        data = run_audit(run, root, lock_file, directory)
        findings = findings_from(data)
        ignored = read_ignored(directory / AUDIT_CONFIG)
        locked = read_locked(lock_file)
        repo = repository(environment, run, root)
        actions = decide(findings, existing_issues(api, repo), ignored, locked)
        if not actions:
            lines = ["No findings and no open issue"]
        elif do_apply:
            lines = apply(api, repo, actions)
        else:
            lines = [describe(a) for a in actions]
    except RustAuditError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
