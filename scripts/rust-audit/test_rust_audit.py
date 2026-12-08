"""Tests for rust_audit.py, with no network and no subprocess.

Run: python3 -m unittest discover -s scripts/rust-audit -p 'test_*.py'

The fixtures are real `cargo audit --json` output (cargo audit 0.23.0) with the
long texts shortened: the lock file from before commit 8c38ee3, and today's.

Which acceptance test of docs/board/cards/audit-rust-dependencies-every-day.md
each class covers is said in its docstring.
"""

import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

import rust_audit

FIXTURES = Path(__file__).resolve().parent / "fixtures"
REPO = "someone/blog"
ROOT = Path("/repo")


def fixture(name: str) -> dict:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


OLD = fixture("audit-before-8c38ee3.json")
TODAY = fixture("audit-today.json")


def audit_json(vulnerabilities=(), unmaintained=(), yanked=()) -> dict:
    """A cargo audit answer, built from the entries of the fixtures' shape."""
    return {
        "vulnerabilities": {"list": list(vulnerabilities)},
        "warnings": {"unmaintained": list(unmaintained), "yanked": list(yanked)},
    }


def vulnerability(advisory: str, crate: str, version: str, patched=(">=9.0.0",)):
    return {
        "advisory": {"id": advisory, "title": f"Title of {advisory}"},
        "package": {"name": crate, "version": version},
        "versions": {"patched": list(patched), "unaffected": []},
    }


def yanked(crate: str, version: str):
    return {
        "kind": "yanked",
        "package": {"name": crate, "version": version},
        "advisory": None,
        "versions": None,
    }


def keys(findings) -> list[str]:
    return [f.key for f in findings]


def one(data: dict) -> rust_audit.Finding:
    findings = rust_audit.findings_from(data)
    assert len(findings) == 1
    return findings[0]


def issue(key: str, versions=("a@1",), number=1, is_open=True) -> rust_audit.Issue:
    return rust_audit.Issue(number, is_open, key, tuple(versions))


def finding(key: str, versions=("a@1",)) -> rust_audit.Finding:
    mark = rust_audit.marker(key, tuple(versions))
    return rust_audit.Finding(key, tuple(versions), f"title {key}", f"b\n\n{mark}")


class FindingsTests(unittest.TestCase):
    """Acceptance test 1 (what an issue holds) and 4 and 5 (the keys)."""

    def test_the_old_lock_file_gives_the_advisories_and_the_withdrawn_versions(self):
        found = rust_audit.findings_from(OLD)
        self.assertEqual(
            keys(found),
            [
                "RUSTSEC-2024-0436",
                "RUSTSEC-2026-0592",
                "RUSTSEC-2026-0649",
                "RUSTSEC-2026-0650",
                "RUSTSEC-2026-0659",
                "yanked:pin-project-lite@0.2.17",
                "yanked:serde@1.0.229",
                "yanked:serde_core@1.0.229",
                "yanked:serde_derive@1.0.229",
            ],
        )

    def test_an_advisory_names_the_crate_its_versions_patch_and_link(self):
        found = {f.key: f for f in rust_audit.findings_from(OLD)}["RUSTSEC-2026-0592"]
        self.assertEqual(found.versions, ("url@2.5.8",))
        self.assertIn("RUSTSEC-2026-0592", found.title)
        self.assertIn("url 2.5.8", found.title)
        self.assertIn("`url 2.5.8`", found.body)
        self.assertIn("`>=2.5.9`", found.body)
        self.assertIn("https://rustsec.org/advisories/RUSTSEC-2026-0592", found.body)
        self.assertIn(".cargo/audit.toml", found.body)
        self.assertTrue(
            found.body.endswith(rust_audit.marker(found.key, found.versions))
        )

    def test_a_warning_with_an_advisory_is_a_finding_with_no_patched_version(self):
        found = rust_audit.findings_from(TODAY)[0]
        self.assertEqual(found.key, "RUSTSEC-2024-0436")
        self.assertIn("no longer maintained", found.body)
        self.assertIn("Patched versions: none", found.body)

    def test_one_crate_at_two_versions_is_one_finding_naming_both(self):
        data = audit_json(
            [
                vulnerability("RUSTSEC-1", "c", "1.0.0"),
                vulnerability("RUSTSEC-1", "c", "2.0.0"),
            ]
        )
        found = one(data)
        self.assertEqual(found.versions, ("c@1.0.0", "c@2.0.0"))
        self.assertIn("`c 1.0.0`, `c 2.0.0`", found.body)

    def test_two_advisories_on_one_crate_are_two_findings(self):
        data = audit_json(
            [
                vulnerability("RUSTSEC-1", "c", "1.0.0"),
                vulnerability("RUSTSEC-2", "c", "1.0.0"),
            ]
        )
        self.assertEqual(
            keys(rust_audit.findings_from(data)), ["RUSTSEC-1", "RUSTSEC-2"]
        )

    def test_a_withdrawn_version_is_known_by_crate_and_version(self):
        found = one(audit_json(yanked=[yanked("serde", "1.0.229")]))
        self.assertEqual(found.key, "yanked:serde@1.0.229")
        self.assertEqual(found.title, "serde 1.0.229 is withdrawn from crates.io")
        self.assertIn("withdrawn from crates.io", found.body)
        self.assertIn("cannot be accepted", found.body)

    def test_two_withdrawn_versions_of_a_crate_are_two_findings(self):
        data = audit_json(
            yanked=[yanked("serde", "1.0.229"), yanked("serde", "1.0.230")]
        )
        self.assertEqual(
            keys(rust_audit.findings_from(data)),
            ["yanked:serde@1.0.229", "yanked:serde@1.0.230"],
        )

    def test_nothing_reported_is_no_finding(self):
        self.assertEqual(rust_audit.findings_from(audit_json()), [])

    def test_an_entry_with_no_advisory_that_is_not_withdrawn_is_an_error(self):
        data = audit_json(unmaintained=[{**yanked("a", "1"), "kind": "other"}])
        with self.assertRaises(rust_audit.RustAuditError):
            rust_audit.findings_from(data)

    def test_an_entry_without_a_package_is_an_error(self):
        data = audit_json(vulnerabilities=[{"advisory": {"id": "X", "title": "t"}}])
        with self.assertRaises(rust_audit.RustAuditError):
            rust_audit.findings_from(data)


class MarkerTests(unittest.TestCase):
    """The marker is in the body, not the title."""

    def test_round_trip_through_an_issue_body(self):
        found = one(
            audit_json(
                [
                    vulnerability("RUSTSEC-1", "c", "1.0.0"),
                    vulnerability("RUSTSEC-1", "c", "2.0.0"),
                ]
            )
        )
        parsed = rust_audit.parse_issue(
            {"number": 3, "state": "closed", "body": found.body}
        )
        self.assertEqual(parsed, issue("RUSTSEC-1", ("c@1.0.0", "c@2.0.0"), 3, False))

    def test_withdrawn_key_round_trips(self):
        found = one(audit_json(yanked=[yanked("serde", "1.0.229")]))
        parsed = rust_audit.parse_issue(
            {"number": 3, "state": "open", "body": found.body}
        )
        assert parsed is not None
        self.assertEqual((parsed.key, parsed.versions), (found.key, found.versions))

    def test_no_marker_pull_request_and_empty_body_are_skipped(self):
        mark = rust_audit.marker("K", ("a@1",))
        for item in (
            {"number": 1, "state": "open", "body": "hi"},
            {"number": 1, "state": "open", "body": None},
            {"number": 1, "state": "open", "body": mark, "pull_request": {}},
            {"number": 1, "state": "open", "title": "RUSTSEC-1", "body": "x"},
        ):
            self.assertIsNone(rust_audit.parse_issue(item), item)


NONE: frozenset[str] = frozenset()


class DecideTests(unittest.TestCase):
    def decide(self, found, issues, ignored=NONE, locked=NONE):
        return [
            (a.kind, a.number)
            for a in rust_audit.decide(found, issues, ignored, locked)
        ]

    def test_acceptance_1_a_finding_without_issue_opens_one(self):
        self.assertEqual(self.decide([finding("K")], []), [("open", None)])

    def test_acceptance_2_same_findings_as_before_change_nothing(self):
        self.assertEqual(
            self.decide([finding("K")], [issue("K", number=7)]), [("nothing", 7)]
        )

    def test_acceptance_3_new_versions_update_the_open_issue(self):
        found = [finding("K", ("c@1.1",))]
        self.assertEqual(
            self.decide(found, [issue("K", ("c@1.0",), 7)]), [("update", 7)]
        )

    def test_acceptance_4_a_second_version_updates_the_issue(self):
        found = [finding("K", ("c@1.0", "c@2.0"))]
        self.assertEqual(
            self.decide(found, [issue("K", ("c@1.0",), 7)]), [("update", 7)]
        )

    def test_acceptance_5_another_withdrawn_version_is_another_issue(self):
        found = [finding("yanked:c@1.1", ("c@1.1",))]
        issues = [issue("yanked:c@1.0", ("c@1.0",), 7)]
        locked = frozenset({"c@1.1"})
        self.assertEqual(
            self.decide(found, issues, locked=locked), [("open", None), ("close", 7)]
        )

    def test_acceptance_6_a_closed_issue_still_reported_is_reopened(self):
        issues = [issue("K", ("a@1",), 7, is_open=False)]
        self.assertEqual(self.decide([finding("K")], issues), [("reopen", 7)])

    def test_acceptance_6_a_closed_withdrawn_version_is_reopened_too(self):
        key = "yanked:a@1"
        issues = [issue(key, ("a@1",), 7, is_open=False)]
        self.assertEqual(self.decide([finding(key)], issues), [("reopen", 7)])

    def test_a_closed_issue_whose_finding_is_gone_is_left_alone(self):
        self.assertEqual(self.decide([], [issue("K", number=7, is_open=False)]), [])

    def test_of_two_issues_with_one_key_the_open_one_counts(self):
        issues = [issue("K", number=9, is_open=False), issue("K", number=7)]
        self.assertEqual(self.decide([finding("K")], issues), [("nothing", 7)])

    def reason(self, key, versions, ignored, locked) -> str:
        actions = rust_audit.decide([], [issue(key, versions, 7)], ignored, locked)
        self.assertEqual([(a.kind, a.number) for a in actions], [("close", 7)])
        return actions[0].reason or ""

    def test_acceptance_7_accepted_when_the_advisory_is_in_the_ignore_list(self):
        reason = self.reason("K", ("c@1",), frozenset({"K"}), frozenset({"c@1"}))
        self.assertTrue(reason.startswith("accepted"))

    def test_acceptance_7_corrected_when_no_version_is_in_the_lock_file(self):
        reason = self.reason("K", ("c@1", "c@2"), NONE, frozenset({"c@3", "d@1"}))
        self.assertTrue(reason.startswith("corrected"))

    def test_acceptance_7_one_version_still_locked_is_not_corrected(self):
        reason = self.reason("K", ("c@1", "c@2"), NONE, frozenset({"c@2"}))
        self.assertTrue(
            reason.startswith("no longer reported by RustSec, probably withdrawn")
        )
        self.assertIn("deduction", reason)

    def test_acceptance_7_accepted_wins_over_corrected(self):
        reason = self.reason("K", ("c@1",), frozenset({"K"}), NONE)
        self.assertTrue(reason.startswith("accepted"))


class FakeApi:
    """Records the calls and answers from a table of (method, url prefix)."""

    def __init__(self, answers):
        self.answers = answers
        self.calls: list[tuple[str, str, object]] = []

    def __call__(self, method: str, url: str, payload=None):
        self.calls.append((method, url, payload))
        for (m, prefix), response in self.answers:
            if m == method and url.startswith(prefix):
                return response
        raise AssertionError(f"unexpected call {method} {url}")


def ok(data, status: int = 200):
    return rust_audit.Response(status, json.dumps(data).encode("utf-8"))


API = "https://api.github.com/repos/" + REPO
ISSUES = ("GET", API + "/issues?")
LABEL_GET = ("GET", API + "/labels/rust-audit")
LABEL_POST = ("POST", API + "/labels")
ISSUE_POST = ("POST", API + "/issues")


def raw_issue(number: int, key: str, versions=("a@1",), state: str = "open"):
    return {
        "number": number,
        "state": state,
        "body": "b " + rust_audit.marker(key, tuple(versions)),
    }


class ExistingIssuesTests(unittest.TestCase):
    def test_pagination_until_a_short_page(self):
        full = [raw_issue(n, f"K{n}") for n in range(1, 101)]
        full[3] = {"number": 4, "state": "open", "body": "m", "pull_request": {}}
        pages = {1: ok(full), 2: ok([raw_issue(101, "K101", state="closed")])}

        def api(method, url, payload=None):
            self.assertEqual(method, "GET")
            self.assertIn("labels=rust-audit&state=all&per_page=100", url)
            return pages[int(url.rsplit("page=", 1)[1])]

        issues = rust_audit.existing_issues(api, REPO)
        self.assertEqual(len(issues), 100)
        self.assertEqual(issues[-1], issue("K101", ("a@1",), 101, False))

    def test_error_status_is_an_error(self):
        api = FakeApi([(ISSUES, ok({"message": "no"}, 500))])
        with self.assertRaises(rust_audit.RustAuditError):
            rust_audit.existing_issues(api, REPO)


class ApplyTests(unittest.TestCase):
    """Acceptance tests 1 to 7 as the calls made to GitHub."""

    def test_acceptance_1_label_created_on_404_then_issue_opened_with_it(self):
        api = FakeApi(
            [
                (LABEL_GET, ok({}, 404)),
                (LABEL_POST, ok({}, 201)),
                (ISSUE_POST, ok({"number": 12}, 201)),
            ]
        )
        found = finding("K")
        lines = rust_audit.apply(
            api, REPO, [rust_audit.Action("open", "K", None, found)]
        )
        self.assertEqual(lines, [f"opened issue #12: {found.title}"])
        self.assertEqual(
            [(m, u.removeprefix(API)) for m, u, _ in api.calls],
            [("GET", "/labels/rust-audit"), ("POST", "/labels"), ("POST", "/issues")],
        )
        self.assertEqual(api.calls[1][2]["name"], "rust-audit")  # type: ignore[index]
        self.assertEqual(
            api.calls[2][2],
            {"title": found.title, "body": found.body, "labels": ["rust-audit"]},
        )

    def test_existing_label_is_not_created(self):
        api = FakeApi([(LABEL_GET, ok({})), (ISSUE_POST, ok({"number": 1}, 201))])
        rust_audit.apply(
            api, REPO, [rust_audit.Action("open", "K", None, finding("K"))]
        )
        self.assertEqual([m for m, _, _ in api.calls], ["GET", "POST"])

    def test_acceptance_2_nothing_makes_no_call(self):
        api = FakeApi([])
        lines = rust_audit.apply(
            api, REPO, [rust_audit.Action("nothing", "K", 4, finding("K"))]
        )
        self.assertEqual(api.calls, [])
        self.assertIn("issue #4 already covers", lines[0])

    def test_acceptance_3_update_patches_title_and_body_only(self):
        api = FakeApi([(("PATCH", API + "/issues/4"), ok({}))])
        found = finding("K", ("a@2",))
        lines = rust_audit.apply(
            api, REPO, [rust_audit.Action("update", "K", 4, found)]
        )
        self.assertEqual(lines, [f"updated issue #4: {found.title}"])
        self.assertEqual(
            api.calls,
            [("PATCH", API + "/issues/4", {"title": found.title, "body": found.body})],
        )

    def test_acceptance_6_reopen_sets_the_state_and_updates(self):
        api = FakeApi([(("PATCH", API + "/issues/4"), ok({}))])
        found = finding("K")
        rust_audit.apply(api, REPO, [rust_audit.Action("reopen", "K", 4, found)])
        self.assertEqual(
            api.calls,
            [
                (
                    "PATCH",
                    API + "/issues/4",
                    {"title": found.title, "body": found.body, "state": "open"},
                )
            ],
        )

    def test_acceptance_7_close_comments_the_reason_then_closes(self):
        api = FakeApi(
            [
                (("POST", API + "/issues/4/comments"), ok({}, 201)),
                (("PATCH", API + "/issues/4"), ok({})),
            ]
        )
        action = rust_audit.Action("close", "K", 4, None, rust_audit.REASON_CORRECTED)
        lines = rust_audit.apply(api, REPO, [action])
        self.assertEqual(
            [(m, u.removeprefix(API)) for m, u, _ in api.calls],
            [("POST", "/issues/4/comments"), ("PATCH", "/issues/4")],
        )
        self.assertIn("corrected", api.calls[0][2]["body"])  # type: ignore[index]
        self.assertEqual(
            api.calls[1][2], {"state": "closed", "state_reason": "completed"}
        )
        self.assertIn("closed issue #4 (K), corrected", lines[0])

    def test_acceptance_9_failed_write_is_an_error(self):
        api = FakeApi([(LABEL_GET, ok({})), (ISSUE_POST, ok({"message": "x"}, 403))])
        action = rust_audit.Action("open", "K", None, finding("K"))
        with self.assertRaises(rust_audit.RustAuditError):
            rust_audit.apply(api, REPO, [action])


class HeadersTests(unittest.TestCase):
    """Acceptance test 9's last part: the token goes only to GitHub's API."""

    def test_token_only_to_the_api_host(self):
        env = {"GITHUB_TOKEN": "secret"}
        api = rust_audit.request_headers("https://api.github.com/repos/x", env)
        self.assertEqual(api["Authorization"], "Bearer secret")
        for url in ("https://github.com/x", "https://api.github.com.evil.example/x"):
            self.assertNotIn("Authorization", rust_audit.request_headers(url, env), url)

    def test_no_token_no_header(self):
        self.assertNotIn(
            "Authorization", rust_audit.request_headers("https://api.github.com/x", {})
        )


class RepositoryTests(unittest.TestCase):
    def test_accepted_forms(self):
        for text in (
            "someone/blog",
            "https://github.com/someone/blog.git",
            "git@github.com:someone/blog.git",
            "ssh://git@github.com/someone/blog.git",
        ):
            self.assertEqual(rust_audit.parse_repository(text), REPO, text)

    def test_unparseable_is_an_error(self):
        for text in ("", "blog", "https://example.com/someone/blog", "a/b/c"):
            with self.assertRaises(rust_audit.RustAuditError, msg=text):
                rust_audit.parse_repository(text)


class ConfigTests(unittest.TestCase):
    """Acceptance test 8: the ignore list the check reads."""

    def write(self, text: str) -> Path:
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        path = Path(scratch.name) / "audit.toml"
        path.write_text(text, encoding="utf-8")
        return path

    def test_ignored_advisories_are_read(self):
        path = self.write('[advisories]\nignore = ["RUSTSEC-2024-0436"]\n')
        self.assertEqual(
            rust_audit.read_ignored(path), frozenset({"RUSTSEC-2024-0436"})
        )

    def test_empty_list_missing_file_and_missing_table_are_empty(self):
        self.assertEqual(
            rust_audit.read_ignored(self.write("[advisories]\nignore = []\n")), NONE
        )
        self.assertEqual(rust_audit.read_ignored(self.write("")), NONE)
        self.assertEqual(rust_audit.read_ignored(Path("/nonexistent/audit.toml")), NONE)

    def test_a_broken_file_is_an_error(self):
        for text in (
            "[advisories",
            '[advisories]\nignore = "x"\n',
            "[advisories]\nignore = [1]\n",
        ):
            with self.assertRaises(rust_audit.RustAuditError, msg=text):
                rust_audit.read_ignored(self.write(text))

    def test_locked_versions_are_read_from_the_lock_file(self):
        path = self.write(
            '[[package]]\nname = "a"\nversion = "1.0.0"\n\n[[package]]\nname = "b"\nversion = "2.0.0"\n'
        )
        self.assertEqual(
            rust_audit.read_locked(path), frozenset({"a@1.0.0", "b@2.0.0"})
        )


def result(returncode=0, stdout="", stderr="") -> rust_audit.CommandResult:
    return rust_audit.CommandResult(returncode, stdout, stderr)


def runner(audit: rust_audit.CommandResult, calls=None):
    def run(command: list[str], cwd: Path) -> rust_audit.CommandResult:
        if calls is not None:
            calls.append((command, cwd))
        if command[0].endswith("audit-dependencies.sh"):
            assert command[1:] == ["--print-audit"]
            return result(stdout="target/tools/cargo-audit-0.23.0/cargo-audit\n")
        if command[:2] == ["git", "remote"]:
            return result(stdout="git@github.com:someone/blog.git\n")
        assert command[1:3] == ["audit", "--json"]
        return audit

    return run


class RunAuditTests(unittest.TestCase):
    """Acceptance test 9: when the check cannot run."""

    def run_audit(self, audit):
        return rust_audit.run_audit(runner(audit), ROOT, ROOT / "Cargo.lock", ROOT)

    def test_exit_1_with_json_is_a_finding_not_a_failure(self):
        data = self.run_audit(result(1, json.dumps(OLD)))
        self.assertTrue(data["vulnerabilities"]["list"])  # type: ignore[index]

    def test_exit_0_with_json_is_fine(self):
        self.assertIn("warnings", self.run_audit(result(0, json.dumps(TODAY))))

    def test_the_pinned_program_runs_on_the_lock_file_from_its_directory(self):
        calls: list = []
        rust_audit.run_audit(
            runner(result(0, json.dumps(TODAY)), calls),
            ROOT,
            Path("/p/Cargo.lock"),
            Path("/p"),
        )
        command, cwd = calls[-1]
        self.assertEqual(
            command,
            [
                "/repo/target/tools/cargo-audit-0.23.0/cargo-audit",
                "audit",
                "--json",
                "-f",
                "/p/Cargo.lock",
            ],
        )
        self.assertEqual(cwd, Path("/p"))

    def test_exit_1_without_json_is_a_failure_with_the_reason(self):
        with self.assertRaises(rust_audit.RustAuditError) as caught:
            self.run_audit(result(1, "", "error: couldn't fetch advisory database"))
        self.assertIn("couldn't fetch advisory database", str(caught.exception))

    def test_other_exit_statuses_are_failures(self):
        with self.assertRaises(rust_audit.RustAuditError):
            self.run_audit(result(2, json.dumps(TODAY), "bad"))

    def test_output_that_is_not_the_expected_json_is_a_failure(self):
        for text in (
            "",
            "<html>",
            "[]",
            "{}",
            '{"vulnerabilities": {}, "warnings": {}}',
        ):
            with self.assertRaises(rust_audit.RustAuditError, msg=text):
                self.run_audit(result(0, text))

    def test_the_getter_failing_is_a_failure(self):
        def run(command, cwd):
            return result(1, "", "error: could not download")

        with self.assertRaises(rust_audit.RustAuditError):
            rust_audit.run_audit(run, ROOT, ROOT / "Cargo.lock", ROOT)


class MainTests(unittest.TestCase):
    def project(self, lock: str, config: str | None = None) -> Path:
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        directory = Path(scratch.name)
        (directory / "Cargo.lock").write_text(lock, encoding="utf-8")
        if config is not None:
            (directory / ".cargo").mkdir()
            (directory / ".cargo" / "audit.toml").write_text(config, encoding="utf-8")
        return directory

    def main(self, argv, audit, api, project, env=None) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        environment = {"GITHUB_REPOSITORY": REPO} if env is None else env
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = rust_audit.main(
                [*argv, "--project", str(project)],
                run=runner(audit),
                api=api,
                environment=environment,
                root=ROOT,
            )
        return code, out.getvalue(), err.getvalue()

    LOCK = '[[package]]\nname = "url"\nversion = "2.5.8"\n'

    def test_acceptance_1_read_only_run_says_what_it_would_open_and_writes_nothing(
        self,
    ):
        api = FakeApi([(ISSUES, ok([]))])
        code, out, _ = self.main(
            [], result(1, json.dumps(OLD)), api, self.project(self.LOCK)
        )
        self.assertEqual(code, 0)
        for text in (
            "would open an issue: RUSTSEC-2026-0592",
            "RUSTSEC-2026-0649",
            "RUSTSEC-2026-0650",
            "RUSTSEC-2024-0436",
        ):
            self.assertIn(text, out)
        self.assertEqual([m for m, _, _ in api.calls], ["GET"])

    def test_acceptance_2_a_second_run_on_the_same_findings_changes_nothing(self):
        found = rust_audit.findings_from(TODAY)
        issues = [
            {"number": n, "state": "open", "body": f.body}
            for n, f in enumerate(found, 1)
        ]
        api = FakeApi([(ISSUES, ok(issues))])
        code, out, _ = self.main(
            ["--apply"],
            result(0, json.dumps(TODAY)),
            api,
            self.project(self.LOCK),
            {"GITHUB_REPOSITORY": REPO, "GITHUB_TOKEN": "t"},
        )
        self.assertEqual(code, 0)
        self.assertEqual(out.count("nothing to do"), len(found))
        self.assertEqual([m for m, _, _ in api.calls], ["GET"])

    def test_acceptance_8_an_ignored_advisory_that_cargo_audit_no_longer_reports_closes_its_issue(
        self,
    ):
        mark = rust_audit.marker("RUSTSEC-2024-0436", ("paste@1.0.15",))
        api = FakeApi(
            [
                (ISSUES, ok([{"number": 5, "state": "open", "body": mark}])),
                (("POST", API + "/issues/5/comments"), ok({}, 201)),
                (("PATCH", API + "/issues/5"), ok({})),
            ]
        )
        project = self.project(
            '[[package]]\nname = "paste"\nversion = "1.0.15"\n',
            '[advisories]\nignore = ["RUSTSEC-2024-0436"]\n',
        )
        code, out, _ = self.main(
            ["--apply"],
            result(0, json.dumps(audit_json())),
            api,
            project,
            {"GITHUB_REPOSITORY": REPO, "GITHUB_TOKEN": "t"},
        )
        self.assertEqual(code, 0)
        self.assertIn("closed issue #5 (RUSTSEC-2024-0436), accepted", out)

    def test_no_findings_and_no_issue(self):
        api = FakeApi([(ISSUES, ok([]))])
        code, out, _ = self.main(
            [], result(0, json.dumps(audit_json())), api, self.project(self.LOCK)
        )
        self.assertEqual((code, out), (0, "No findings and no open issue\n"))

    def test_project_can_be_the_lock_file_itself(self):
        project = self.project(self.LOCK)
        api = FakeApi([(ISSUES, ok([]))])
        code, _, _ = self.main(
            [], result(0, json.dumps(audit_json())), api, project / "Cargo.lock"
        )
        self.assertEqual(code, 0)

    def test_apply_without_token_is_an_error_before_anything_runs(self):
        def never(*args):
            raise AssertionError("must not be called")

        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = rust_audit.main(["--apply"], run=never, api=never, environment={})
        self.assertEqual((code, out.getvalue()), (1, ""))
        self.assertIn("GITHUB_TOKEN", err.getvalue())

    def test_wrong_command_lines_are_usage_errors(self):
        for argv in (["--force"], ["--project"], ["--apply", "--apply"], ["x"]):
            err = io.StringIO()
            with contextlib.redirect_stderr(err):
                code = rust_audit.main(argv, environment={})
            self.assertEqual(code, 2, argv)
            self.assertIn("usage", err.getvalue())

    def test_acceptance_9_failures_go_to_stderr_with_exit_1(self):
        project = self.project(self.LOCK)
        code, out, err = self.main([], result(1, "", "database"), FakeApi([]), project)
        self.assertEqual((code, out), (1, ""))
        self.assertIn("error:", err)

        api = FakeApi([(ISSUES, ok({"message": "boom"}, 502))])
        code, out, err = self.main([], result(0, json.dumps(TODAY)), api, project)
        self.assertEqual((code, out), (1, ""))
        self.assertIn("502", err)


if __name__ == "__main__":
    unittest.main()
