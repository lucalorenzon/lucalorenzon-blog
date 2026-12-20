# Serve the browser tests without Python

- **Created:** 2026-12-20
- **Status:** Open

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

Only supposed, not checked: that the image dropped Python on purpose and
will not bring it back.

## Questions to answer

The ones known when the card was written; there may be more.

- **How the tests serve the built site without Python.** Several ways
  exist, with different costs: something to install in the job, a new
  dependency to audit, or code of the project to keep. To be chosen with
  the user when the card is taken into work.
- **Whether Playwright's release notes say why Python was removed.**
  They may point to the way Playwright expects a static site to be
  served.

## References

- [update-the-versions-dependabot-moved-on-2026-12-20](update-the-versions-dependabot-moved-on-2026-12-20.md):
  the update of the other versions of that day, which left this pull
  request out.
- [run-browser-tests-in-playwright-image](run-browser-tests-in-playwright-image.md):
  why the browser tests run in Playwright's container image.
