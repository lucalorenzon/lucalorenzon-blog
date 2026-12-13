# lucalorenzon-blog

A personal blog that showcases the author's professional experience through
articles on a range of topics.

Status: growing in small increments from a minimal live site. Today it
has one page, the author's curriculum; the articles come next.

## Stack

Rust + [Leptos](https://github.com/leptos-rs/leptos), styled with
[Tailwind CSS](https://tailwindcss.com/), generated as a static site and
hosted on GitHub Pages. The text is written in Markdown (`content/`) and
converted to HTML at build time with
[pulldown-cmark](https://github.com/pulldown-cmark/pulldown-cmark).

## Build and test locally

Requirements: Rust (stable, installed automatically from
`rust-toolchain.toml`), Node.js 24, Python 3, Linux x64.

```sh
scripts/build-site.sh            # builds the site into target/site
cargo test                       # unit tests
cd end2end && npm ci && npx playwright install chromium
npm run typecheck                # checks the browser test's types
npx playwright test              # opens the built site in a browser
```

To audit the Rust dependencies (known vulnerabilities, licences, banned
crates and sources), run `scripts/audit-dependencies.sh` from the repository
root. It downloads the two pinned tools, `cargo audit` and `cargo deny`, on
first use, and needs the network to read the RustSec advisory database. A
finding it accepts is written, with its reason, in the `ignore` list of
`.cargo/audit.toml`, which both the build and the daily check below read.

A new advisory can be published for a version the lock file already holds, so
the workflow `.github/workflows/daily.yml` also runs `cargo audit` every day
(the same pinned program, got with `scripts/audit-dependencies.sh
--print-audit`) through `scripts/rust-audit/rust_audit.py`. It keeps one issue,
labelled `rust-audit`, for each advisory and for each version withdrawn from
crates.io: it opens it, updates it when the versions change, reopens it if it
was closed while the finding is still there, and closes it, with a comment
that says why, when the finding is gone. By hand it is read-only and prints
what it would do (the token is optional, but without it GitHub allows only 60
requests an hour):

```
GITHUB_TOKEN=$(gh auth token) python3 scripts/rust-audit/rust_audit.py
```

`--apply` (which needs a token that may write issues) does it, and is what the
daily workflow runs; `--project` takes another lock file, or a directory with
one, to check it instead. The run stays green when it finds something; it
fails only when the check itself cannot run. Its tests:
`python3 -m unittest discover -s scripts/rust-audit -p 'test_*.py'`.

On demand, after building, `node tools/check-axe-best-practices.mjs` (from
`end2end/`) runs all of axe's best-practice rules on every built page, at
three widths and in both colour themes, and prints how the site fares. It is
not part of the tests and never runs in the pipeline: axe's best practices
are not WCAG criteria and may change with axe's versions, so the tests
enable only three of them by name.

The build takes the site's full address from `SITE_ADDRESS`, by default
`https://www.lucalorenzon.com/`. Every page refers to its files by
relative paths; only `404.html` uses the address's path part, so it works
at any depth. Why: `docs/adr/ADR-002-relative-paths-and-site-address-at-build.md`.

The articles are not in this repository. They are written in a private
repository and published in the public repository
[`blog-published-content`](https://github.com/lucalorenzon/blog-published-content),
in its folder `articles/`; the build fetches them from there with git
(`scripts/fetch-articles.sh`), into `target/articles-repository`, starting
clean each time. `ARTICLES_REPOSITORY` sets the address, by default the
public repository on GitHub; a local one (`file:///path/to/a/clone`) lets
the build work without a network. If git cannot read the repository, the
build stops and says so. Why:
`docs/board/cards/fetch-the-articles-in-the-build.md`.

The build reads the fetched folder, named by `ARTICLES_FOLDER`, when it
runs, not a list in the code. A `.md` file in it is an article, and its
page is `articles/<file name without .md>.html`, so a new article needs no
change of code. Any other entry (a file with another extension, a
subfolder) gets a warning and is left out. Unlike the inputs below, the
folder is required everywhere: if it does not exist or holds no `.md`
file, the build stops, on the author's machine too.

The build also needs the date of the last change of each content file, read
from git (author date) by `scripts/content-dates/content_dates.py`: this
repository's history for its own files, and the history of the fetched
clone for the articles (option `--articles-repo`), all in one file. Locally
`scripts/build-site.sh` fetches the articles and runs it; in the pipeline the
`gather-inputs` job fetches the articles once, runs it on the full history,
and hands the articles and the dates file to the build, via
`ARTICLES_FOLDER` and `CONTENT_DATES_FILE`, so both come from the same
commit of the articles. Its tests:
`python3 -m unittest discover -s scripts/content-dates -p 'test_*.py'`.

It also needs the names of the robots the site's `robots.txt` blocks. A
second step, `scripts/robots-list/robots_list.py`, reads the community
list of AI robots (`ai-robots-txt/ai.robots.txt`) from a copy committed in
`scripts/robots-list/ai-robots-txt/` at a pinned commit, together with the
project's MIT licence, checks its SHA-256, and writes the names to block to a
file. The filter lets through the robots of some functions and a list of
exceptions, and blocks a list of robots by choice; all three are in
`robots_list.py`. It uses no network, so this step does not depend on
GitHub's servers.
Locally `scripts/build-site.sh` runs it; in the pipeline the
`gather-inputs` job does, and the build uses its file via
`BLOCKED_ROBOTS_FILE`. A wrong checksum stops the build.
Its tests:
`python3 -m unittest discover -s scripts/robots-list -p 'test_*.py'`.

To know whether the pin is worth moving, run (it needs the network):

```
python3 scripts/robots-list/robots_list.py --check-updates
```

It counts the commits that changed the list after the pinned one, shows
which robots would go from allowed to blocked and back, which new ones would
be blocked with a description of their own (candidates for an exception),
and prints the commit and checksum to pin, with the address of the new
`robots.json` to put in place of the committed copy. With `--json` it
prints the same as one JSON object, for the check below. It also reports a
robot blocked by choice that has left the list.

Two things the build pins by hand are not watched by Dependabot: Tailwind and
this robots list. `scripts/version-check/version_check.py` asks GitHub
whether either has something newer (a Tailwind release; a robots list whose
latest commit would change which robots are blocked) and prints what it
found. By hand it is read-only: it reads the existing issues and says, for
each finding, whether it would open an issue, update the open one or do
nothing because an issue already covers it, or prints "Nothing newer". The
token is optional for that, but without it GitHub allows only 60 requests an
hour:

```
GITHUB_TOKEN=$(gh auth token) python3 scripts/version-check/version_check.py
```

With `--apply` (which needs a token that may write issues) it does what it
said: it opens issues labelled `version-check`, or updates the open one for the
robots list. That is what the daily workflow runs. Closing an issue without
updating means that version is skipped. The run stays green when it finds
something; it fails only when the check itself cannot run.

Its tests:
`python3 -m unittest discover -s scripts/version-check -p 'test_*.py'`.

Every push to `main` and every pull request runs the same checks on
GitHub (workflow `.github/workflows/build.yml`). Nothing is published by
a push: the site goes live only when a version is published.

The pipeline keeps the pinned Tailwind tool in the GitHub Actions cache, keyed
on its version and checksum, and gets it in a step of its own ("Get Tailwind",
the local action `.github/actions/get-tailwind`), so it downloads the tool only
when the cache is empty and a failed download shows on that step. The key comes
from `scripts/get-tailwind.sh --cache-info`. GitHub removes a cache entry that
nobody restores for 7 days, so the workflow `.github/workflows/daily.yml` runs
every day, restores the entry and, if it is gone, creates it again.

### Screen reader check, on demand

Orca 51, GNOME's screen reader, reads the built site in Firefox inside a
Docker container; the command compares what it said with the reference
transcript and records the run. It needs Docker, and asks for the `sudo`
password if your user may not use Docker directly (only the Docker commands
use `sudo`). Nothing is heard and nothing takes your keyboard: the container
has a virtual screen and a sound output that is recorded instead of played.
It is run by hand, not by the pipeline.

```sh
python3 scripts/screen-reader/check.py
python3 -m unittest discover -s scripts/screen-reader -p 'test_*.py'   # its own tests
```

The results go to `docs/accessibility/`, to be committed afterwards. If the
transcript differs from the reference, the command shows the difference and
asks whether the change is intended.

What the voice said is kept in `target/screen-reader/reading.wav`,
overwritten on every run and never committed, for when a name or a text
needs hearing:

```sh
pw-play target/screen-reader/reading.wav   # or: xdg-open target/screen-reader/reading.wav
```

## Publish a version

A version is published from a tag, by hand. The meaning of the version
numbers and the rule on tag names are at the top of
[CHANGELOG.md](CHANGELOG.md).

1. In `CHANGELOG.md`, turn the `## [Unreleased]` heading into the
   version's own, for example `## [1.2.0] - 2026-11-03`, and add an empty
   `## [Unreleased]` above it.
2. Commit that change on `main` and push it. Wait for the build of that
   commit to pass: on `main`, a passed build saves the site it tested in
   the GitHub Release `snapshot`, and the deploy reuses it.
3. Tag that commit and push the tag:

   ```sh
   git tag v1.2.0
   git push origin v1.2.0
   ```

The tag starts the workflow `.github/workflows/deploy.yml`. It fails,
without publishing, if the tag is not of the form `vX.Y.Z`, if the commit
is not on `main`, or if `CHANGELOG.md` has no section for that version.
Otherwise it publishes the site saved in `snapshot`, if that site was
built from the tagged commit; if not (the tag came before the build
finished, or the commit changed only documentation), it builds and tests
the site from the tagged commit first. Right after publishing it creates
the GitHub Release `vX.Y.Z`, with that version's section of
`CHANGELOG.md` as its text and the zip of the published site attached;
at the same time it runs the browser test again on the public address.

## Documentation

| Document | Path | Description |
|---|---|---|
| Plan | [docs/board/plan.md](docs/board/plan.md) | What is being worked on now, next and later |
| Backlog | [docs/board/backlog/](docs/board/backlog/) | Things noticed but deliberately not done yet, with the reason |
| Work in progress | [docs/board/wip/](docs/board/wip/) | Backlog cards being worked on now |
| Done | [docs/board/done/](docs/board/done/) | Finished backlog cards, each link prefixed with the date they were finished |
| Session minutes | [docs/board/sessions/](docs/board/sessions/) | One record per working session: decisions and why |
| Working rules | [CLAUDE.md](CLAUDE.md) | How this project is developed |
| Security policy | [SECURITY.md](SECURITY.md) | How to report a vulnerability privately, and what is in scope |

## License

The site's code is under the [MIT](LICENSE) licence. The site's text in
`content/` has licences of its own: CC BY 4.0, except the curriculum,
under CC BY-ND 4.0 ([details](content/README.md)). The Markdown files in
`src/` that explain a component, shown as pages of the style guide, are
text of the site, not code: they are under CC BY 4.0 too. The articles
are not in this repository: their licences are in
[`blog-published-content`](https://github.com/lucalorenzon/blog-published-content). The fonts in
`assets/fonts/` keep their
authors' licences, beside each font.

The logo's images in `assets/logo/` and the favicon are under none of these
licences: all rights reserved ([details](assets/logo/README.md)).
