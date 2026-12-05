"""Tests for content_dates.py, on small temporary git repositories.

Run: python3 -m unittest discover -s scripts/content-dates -p 'test_*.py'
"""

import contextlib
import io
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import content_dates


def run_git(repo: Path, *args: str, author="2026-01-01", committer=None) -> None:
    env = {
        **os.environ,
        "GIT_AUTHOR_DATE": f"{author}T12:00:00+00:00",
        "GIT_COMMITTER_DATE": f"{committer or author}T12:00:00+00:00",
    }
    subprocess.run(["git", *args], cwd=repo, env=env, check=True, capture_output=True)


class RepoTestCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.repo = Path(self._tmp.name) / "repo"
        self.repo.mkdir()
        run_git(self.repo, "init", "-q")
        run_git(self.repo, "config", "user.name", "Test")
        run_git(self.repo, "config", "user.email", "test@example.com")
        run_git(self.repo, "config", "commit.gpgsign", "false")

    def commit(self, files: dict[str, str], **dates) -> None:
        for name, text in files.items():
            path = self.repo / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        run_git(self.repo, "add", "-A")
        run_git(self.repo, "commit", "-q", "-m", "change", **dates)

    def run_main(self, repo: Path | None = None):
        output = Path(self._tmp.name) / "out" / "dates.tsv"
        code = content_dates.main(
            ["--repo", str(repo or self.repo), "--output", str(output)]
        )
        return code, output


class CollectTest(RepoTestCase):
    def test_older_file_keeps_its_older_date(self):
        self.commit({"content/a.md": "a"}, author="2026-01-10")
        self.commit({"content/b.md": "b"}, author="2026-02-20")
        self.assertEqual(
            content_dates.collect(self.repo),
            [("content/a.md", "2026-01-10"), ("content/b.md", "2026-02-20")],
        )

    def test_date_is_the_last_change(self):
        self.commit({"content/a.md": "1"}, author="2026-01-10")
        self.commit({"content/a.md": "2"}, author="2026-03-05")
        self.assertEqual(
            content_dates.collect(self.repo), [("content/a.md", "2026-03-05")]
        )

    def test_file_in_subfolder(self):
        self.commit({"content/articles/x.md": "x"}, author="2026-04-01")
        self.assertEqual(
            content_dates.collect(self.repo),
            [("content/articles/x.md", "2026-04-01")],
        )

    def test_excluded_files_are_not_listed(self):
        self.commit(
            {
                "content/README.md": "r",
                "content/a.md": "a",
            }
        )
        self.assertEqual(
            [p for p, _ in content_dates.collect(self.repo)], ["content/a.md"]
        )

    def test_uncommitted_file_is_not_listed(self):
        self.commit({"content/a.md": "a"})
        (self.repo / "content" / "new.md").write_text("n", encoding="utf-8")
        self.assertEqual(
            [p for p, _ in content_dates.collect(self.repo)], ["content/a.md"]
        )

    def test_author_date_wins_over_committer_date(self):
        self.commit({"content/a.md": "a"}, author="2026-01-10", committer="2026-02-15")
        self.assertEqual(
            content_dates.collect(self.repo), [("content/a.md", "2026-01-10")]
        )

    def test_markdown_files_in_src_are_listed(self):
        self.commit({"src/page_frame.md": "f", "src/a.rs": "r"}, author="2026-05-02")
        self.assertEqual(
            content_dates.collect(self.repo), [("src/page_frame.md", "2026-05-02")]
        )

    def test_files_outside_content_are_ignored(self):
        self.commit({"other/a.md": "a", "content/a.txt": "t"})
        self.assertEqual(content_dates.collect(self.repo), [])


class ArticlesRepositoryTest(RepoTestCase):
    """The articles are dated from the history of their own repository."""

    def test_articles_are_keyed_by_the_clone_path_joined_with_their_path(self):
        self.commit({"articles/a.md": "a"}, author="2026-03-01")
        self.commit({"articles/b.md": "b"}, author="2026-03-02")
        self.commit({"articles/a.md": "a2"}, author="2026-03-03")
        self.assertEqual(
            content_dates.collect_articles(self.repo),
            [
                (f"{self.repo.as_posix()}/articles/a.md", "2026-03-03"),
                (f"{self.repo.as_posix()}/articles/b.md", "2026-03-02"),
            ],
        )

    def test_only_markdown_files_directly_in_the_articles_folder_count(self):
        self.commit(
            {
                "articles/a.md": "a",
                "articles/notes.txt": "t",
                "articles/sub/b.md": "b",
                "README.md": "r",
                "other/c.md": "c",
            }
        )
        self.assertEqual(content_dates.article_files(self.repo), ["articles/a.md"])

    def test_a_file_without_a_commit_has_no_date(self):
        self.commit({"articles/a.md": "a"})
        (self.repo / "articles" / "new.md").write_text("n", encoding="utf-8")
        self.assertEqual(
            [p for p, _ in content_dates.collect_articles(self.repo)],
            [f"{self.repo.as_posix()}/articles/a.md"],
        )

    def test_main_writes_both_repositories_in_one_sorted_file(self):
        articles = Path(self._tmp.name) / "articles-clone"
        articles.mkdir()
        run_git(articles, "init", "-q")
        run_git(articles, "config", "user.name", "Test")
        run_git(articles, "config", "user.email", "test@example.com")
        run_git(articles, "config", "commit.gpgsign", "false")
        (articles / "articles").mkdir()
        (articles / "articles" / "x.md").write_text("x", encoding="utf-8")
        run_git(articles, "add", "-A")
        run_git(articles, "commit", "-q", "-m", "x", author="2026-02-02")
        self.commit({"content/a.md": "a"}, author="2026-01-01")
        output = Path(self._tmp.name) / "out" / "dates.tsv"
        code = content_dates.main(
            [
                "--repo",
                str(self.repo),
                "--output",
                str(output),
                "--articles-repo",
                str(articles),
            ]
        )
        self.assertEqual(code, 0)
        self.assertEqual(
            output.read_text(encoding="utf-8"),
            f"{articles.as_posix()}/articles/x.md\t2026-02-02\ncontent/a.md\t2026-01-01\n",
        )

    def test_in_ci_a_clone_that_is_not_a_repository_fails(self):
        plain = Path(self._tmp.name) / "plain"
        (plain / "articles").mkdir(parents=True)
        (plain / "articles" / "a.md").write_text("a", encoding="utf-8")
        output = Path(self._tmp.name) / "out" / "dates.tsv"
        stderr = io.StringIO()
        with (
            mock.patch.dict(
                os.environ,
                {"CI": "true", "GIT_CEILING_DIRECTORIES": self._tmp.name},
            ),
            contextlib.redirect_stderr(stderr),
        ):
            code = content_dates.main(
                [
                    "--repo",
                    str(self.repo),
                    "--output",
                    str(output),
                    "--articles-repo",
                    str(plain),
                ]
            )
        self.assertNotEqual(code, 0)
        self.assertIn("error: git rev-parse --git-dir failed", stderr.getvalue())


class OutputTest(RepoTestCase):
    def test_sorted_and_exact_format(self):
        self.commit(
            {"content/b.md": "b", "content/articles/z.md": "z", "content/a.md": "a"},
            author="2026-05-06",
        )
        code, output = self.run_main()
        self.assertEqual(code, 0)
        self.assertEqual(
            output.read_bytes(),
            b"content/a.md\t2026-05-06\n"
            b"content/articles/z.md\t2026-05-06\n"
            b"content/b.md\t2026-05-06\n",
        )


class NotARepositoryTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.plain = Path(self._tmp.name) / "plain"
        (self.plain / "content").mkdir(parents=True)
        (self.plain / "content" / "a.md").write_text("a", encoding="utf-8")
        self.output = Path(self._tmp.name) / "out" / "dates.tsv"
        # Stop git from finding a repository in a parent folder.
        patcher = mock.patch.dict(
            os.environ, {"GIT_CEILING_DIRECTORIES": self._tmp.name}
        )
        patcher.start()
        self.addCleanup(patcher.stop)

    def run_main(self):
        # The program reports on stderr; hold it back from the test log,
        # where it would read like a failure, and keep it for the tests.
        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr):
            code = content_dates.main(
                ["--repo", str(self.plain), "--output", str(self.output)]
            )
        self.stderr = stderr.getvalue()
        return code

    def test_in_ci_it_fails(self):
        with mock.patch.dict(os.environ, {"CI": "true"}):
            self.assertNotEqual(self.run_main(), 0)
        self.assertFalse(self.output.exists())
        self.assertIn("error: git rev-parse --git-dir failed", self.stderr)

    def test_outside_ci_it_warns_and_writes_an_empty_file(self):
        env = {k: v for k, v in os.environ.items() if k != "CI"}
        with mock.patch.dict(os.environ, env, clear=True):
            self.assertEqual(self.run_main(), 0)
        self.assertEqual(self.output.read_text(encoding="utf-8"), "")
        self.assertIn("warning", self.stderr)

    def test_empty_ci_variable_counts_as_unset(self):
        with mock.patch.dict(os.environ, {"CI": ""}):
            self.assertEqual(self.run_main(), 0)
        self.assertIn("warning", self.stderr)


if __name__ == "__main__":
    unittest.main()
