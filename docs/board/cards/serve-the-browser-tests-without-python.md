# Serve the browser tests without Python

- **Created:** 2026-12-20
- **Status:** In work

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
- **Whether Playwright's release notes say why Python was removed.**
  They may point to the way Playwright expects a static site to be
  served.

  **Answered by the agent on 2026-12-20.** They do not: the notes of
  1.66 say nothing about Docker, Python or serving static files, and
  the breaking changes they list do not touch `webServer`. The reason
  is in the image's Dockerfile, see "What is known".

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
