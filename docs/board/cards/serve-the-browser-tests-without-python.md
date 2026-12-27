# Serve the browser tests without Python

- **Created:** 2026-12-20
- **Status:** Closed
- **Closed:** 2026-12-27

## Why

Dependabot's pull request #57 moves `@playwright/test` from 1.65.2 to
1.66.0, and the browser tests on the freshly built site no longer start.
The version of Playwright in `end2end/package-lock.json` also picks the
container image the pipeline runs the tests in
(`scripts/playwright-version.sh`), and the image of 1.66.0 no longer
holds `python3`. The tests start their local web server with
`python3 -m http.server` (`end2end/playwright.config.ts`, `webServer`),
so the server fails with exit code 127 and no test runs. Until this is
solved the project stays on Playwright 1.65.2, and each later version of
Playwright will fail the same way.

## What is known

Checked by the agent on 2026-12-20, on the log of the failed job of
#57:

- The type check passes; the failure is the line
  `/bin/sh: 1: python3: not found`, from the `webServer` of the
  Playwright configuration.
- The browser tests on the live site, after a publication, start no
  server, so they are not touched; only the tests on the freshly built
  site are.
- Node.js is in the image, since Playwright runs on it.
- **Why Python is gone**, checked on 2026-12-20 in Playwright's
  repository, `utils/docker/Dockerfile.noble` at the tags `v1.65.2` and
  `v1.66.0`: up to 1.65.2 the image installed Node.js with the `nodejs`
  package of NodeSource's apt repository, which pulled `python3` in as
  one of its own dependencies; from 1.66.0 it installs Node.js from the
  archive of nodejs.org, and nothing installs Python any more. Python
  was never a feature of the image, only a side effect of how Node.js
  was installed, so there is no reason to expect it back.
- **What the server has to do** for the tests on the built site: serve
  the static files of `target/site` on `127.0.0.1:4173`. The answer to
  a missing address is checked only on the live site
  (`end2end/tests/not-found.spec.ts`), since only the host decides it,
  so the local server need not answer one with `404.html`.
- **Locally** the tests also run with `python3 -m http.server`, through
  the same `webServer`, and the machine of the user has Python; the
  pipeline is where it fails.
- Two cards of the backlog touch the choice:
  [audit-the-browser-tests-dependencies](audit-the-browser-tests-dependencies.md),
  since the npm dependencies of `end2end/` are not audited yet, and
  [port-python-scripts-to-rust-with-docker](port-python-scripts-to-rust-with-docker.md),
  the wish of the user to move the project's Python scripts to Rust.

## Questions to answer

The ones known when the card was written; there may be more.

- **How the tests serve the built site without Python.** Several ways
  exist, with different costs: something to install in the job, a new
  dependency to audit, or code of the project to keep. To be chosen with
  the user when the card is taken into work.

  **Answered by the user on 2026-12-20.** A script of the project's own,
  in Node.js with its standard library only, started by `npm run start`
  as Playwright's documentation shows for `webServer`. Node.js is
  already in the image and on the machine of the user, so the tests
  keep starting with one command, without `sudo` or containers, and no
  dependency is added. Weighed and set aside on the way: a web server
  in Rust such as actix, which is not among the dependencies since the
  restart and would have to be compiled for a job that has no Rust; an
  image of a web server in a container, which the job could run only as
  a service of GitHub Actions and the user could run locally only with
  `sudo`; `playwright-rs`, a library of bindings for Rust, which serves
  no files and would mean rewriting the tests.
- **Whether Playwright's release notes say why Python was removed.**
  They may point to the way Playwright expects a static site to be
  served.

  **Answered by the agent on 2026-12-20.** They do not: the notes of
  1.66 say nothing about Docker, Python or serving static files, and
  the breaking changes they list do not touch `webServer`. The reason
  is in the image's Dockerfile, see "What is known".

## Acceptance tests

Agreed with the user on 2026-12-20.

1. **The pipeline is green with Playwright 1.66.0.** Pull request #57
   passes on GitHub, browser tests included, and is merged.
2. **One command locally.** From `end2end/`, `npx playwright test`
   starts the server by itself, without Python, `sudo` or containers,
   and the same tests as before pass: 331 passed, 1 skipped.
3. **A folder answers with its index.** `/` and a sub-folder return
   their `index.html`.
4. **Each kind of file has the right content type.** The eight kinds of
   file in the site (`html`, `css`, `xml`, `txt`, `ico`, `webp`,
   `woff2`, `md`) are served with the type a browser expects.
5. **A missing file answers 404.**
6. **Nothing outside `target/site` is served.** An address that tries
   to climb out of it, also when encoded (`%2e%2e`), is refused.
7. **The server listens only on `127.0.0.1`.**

Tests 3 to 7 are checked by `end2end/tests/server.spec.ts`, skipped on
the live site, where the host is the server, and listed in
`end2end/README.md` as a guard.

## Recap

Done between 2026-12-20 and 2026-12-27:

- `5c1a97a`: the choice of a Node.js script and the acceptance tests,
  agreed with the user.
- `6e795f6`: `end2end/serve.mjs`, a static server made with Node.js's
  standard library only, started by `npm run start` from the
  `webServer` of `end2end/playwright.config.ts`; its guard tests in
  `end2end/tests/server.spec.ts`, listed in `end2end/README.md`.
- `32d3c9d`: pull request #57 merged on GitHub on 2026-12-21. By then
  Dependabot had moved it from 1.66.0 to 1.66.1; the pipeline passed on
  it, browser tests included, and passed again on `main` after the
  merge. Acceptance test 1 holds for 1.66.1, the version in use.
- Checked locally by the agent on 2026-12-27, on `32d3c9d`: the build
  writes the site, the type check passes, and from `end2end/` one
  `npx playwright test` starts the server by itself and gives 336
  passed and 1 skipped: the 331 of before plus the 5 tests of the
  server, which cover acceptance tests 3 to 7. The skipped one runs
  only on the live site.

## Cautions

- The local server does not answer a missing address with `404.html`,
  as the host of the live site does: that answer is checked only on the
  live site (`end2end/tests/not-found.spec.ts`).
- Python is not in Playwright's container image from 1.66.0 on, and is
  not expected back: nothing that runs in the browser-test job may rely
  on it.

## References

- [audit-the-browser-tests-dependencies](audit-the-browser-tests-dependencies.md):
  the npm dependencies of the browser tests are not audited yet.
- [port-python-scripts-to-rust-with-docker](port-python-scripts-to-rust-with-docker.md):
  the wish to move the project's Python scripts to Rust.

- [update-the-versions-dependabot-moved-on-2026-12-20](update-the-versions-dependabot-moved-on-2026-12-20.md):
  the update of the other versions of that day, which left this pull
  request out.
- [run-browser-tests-in-playwright-image](run-browser-tests-in-playwright-image.md):
  why the browser tests run in Playwright's container image.
