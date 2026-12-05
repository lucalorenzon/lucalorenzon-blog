"""Writes the date of the last change of every page's Markdown file.

The sitemap needs a "last modified" date per page. Git knows it, but the
build job checks out one commit only, so this step runs where the full
history exists and hands the result to the build as a plain file.

Output: one line per file, "<path from the repository root>\t<YYYY-MM-DD>",
sorted by path. Files git has no commit for are left out.

The articles are not in this repository: they are in the repository
blog-published-content, fetched by scripts/fetch-articles.sh. With
--articles-repo DIR (the clone), the dates of its articles/*.md files are added
to the same file, under the path the build shows for them: DIR joined with
"articles/<name>.md". The build names an article the same way (its ARTICLES_FOLDER
is DIR joined with "articles"), and the sitemap looks the date up by that path,
so the two must be given the same DIR.

Run: python3 scripts/content-dates/content_dates.py --output FILE [--articles-repo DIR]
"""

import argparse
import os
import subprocess
import sys
from pathlib import Path

# Files in content/ and src/ that are not pages (the sitemap must not list them).
# Mirrors NOT_PAGES in the tests of src/sitemap.rs: change both.
EXCLUDED = ("content/README.md",)


class GitError(Exception):
    """Git did not answer: missing, not a repository, or it failed."""


def git(repo: Path, *args: str) -> str:
    try:
        result = subprocess.run(
            ["git", *args], cwd=repo, capture_output=True, text=True, check=False
        )
    except OSError as error:
        raise GitError(f"cannot run git: {error}") from error
    if result.returncode != 0:
        raise GitError(f"git {' '.join(args)} failed: {result.stderr.strip()}")
    return result.stdout


# Folders whose Markdown files are the text of a page: content/, and src/ for the
# explanation that lives beside its component's code (ADR-005).
SOURCE_FOLDERS = ("content", "src")


def content_files(repo: Path) -> list[str]:
    """Markdown files under content/ and src/, as sorted paths with forward slashes."""
    found = (
        p.relative_to(repo).as_posix()
        for folder in SOURCE_FOLDERS
        for p in (repo / folder).rglob("*.md")
    )
    return sorted(p for p in found if p not in EXCLUDED)


# The folder of the articles' repository that holds the articles.
ARTICLES_FOLDER_NAME = "articles"


def article_files(articles_repo: Path) -> list[str]:
    """The .md files of the articles' folder, as paths relative to the clone, sorted.

    Not recursive, as the build is not: a file in a subfolder is not an article.
    """
    folder = articles_repo / ARTICLES_FOLDER_NAME
    return sorted(
        p.relative_to(articles_repo).as_posix()
        for p in folder.glob("*.md")
        if p.is_file() and p.name != ".md"
    )


def last_change_date(repo: Path, path: str) -> str | None:
    # %as is the AUTHOR date, the day the change was written: a rebase keeps
    # it, while it changes the committer date.
    date = git(repo, "log", "-1", "--format=%as", "--", path).strip()
    return date or None


def collect(repo: Path) -> list[tuple[str, str]]:
    git(repo, "rev-parse", "--git-dir")  # fails early when there is no repository
    dates = ((path, last_change_date(repo, path)) for path in content_files(repo))
    return [(path, date) for path, date in dates if date]


def collect_articles(articles_repo: Path) -> list[tuple[str, str]]:
    """The articles' dates from the history of their repository, keyed by the path the
    build shows: the clone's path as given, joined with the file's path in it."""
    git(articles_repo, "rev-parse", "--git-dir")
    shown = articles_repo.as_posix().rstrip("/")
    dates = (
        (path, last_change_date(articles_repo, path))
        for path in article_files(articles_repo)
    )
    return [(f"{shown}/{path}", date) for path, date in dates if date]


def render(entries: list[tuple[str, str]]) -> str:
    return "".join(f"{path}\t{date}\n" for path, date in entries)


def write(output: Path, text: str) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8", newline="\n")


def main(argv: list[str] | None = None) -> int:
    default_repo = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(
        description="Write the date of the last change of every page's Markdown file."
    )
    parser.add_argument("--repo", type=Path, default=default_repo)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument(
        "--articles-repo",
        type=Path,
        help="clone of the articles' repository, whose articles are dated too",
    )
    args = parser.parse_args(argv)

    try:
        entries = collect(args.repo)
        if args.articles_repo:
            entries += collect_articles(args.articles_repo)
        text = render(sorted(entries))
    except GitError as error:
        # Strict in the pipeline, where a missing date must stop the build;
        # tolerant on a laptop, where the history may be absent.
        if os.environ.get("CI"):
            print(f"error: {error}", file=sys.stderr)
            return 1
        print(f"warning: {error}; writing an empty dates file", file=sys.stderr)
        text = ""
    write(args.output, text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
