# Update the versions Dependabot moved on 2026-12-20

- **Created:** 2026-12-20
- **Status:** Closed
- **Closed:** 2026-12-20

## Why

Dependabot opened four pull requests on 2026-12-20. Three of them pass
the pipeline: `actions/upload-pages-artifact` from 5.0.0 to 5.0.1 (#60),
`@types/node` from 26.6.11 to 26.6.12 (#59) and Lighthouse from 13.8.0
to 13.9.0 (#58). Left open, they pile up with the next ones, and the
project stays on older versions with no reason. Once merged, the section
"Stack" of `CLAUDE.md` has to say the version of Lighthouse the browser
tests use, as agreed in
[update-the-versions-dependabot-moved](update-the-versions-dependabot-moved.md).

## What is known

Checked by the agent on 2026-12-20:

- **No security alert of Dependabot is open**; the four pull requests
  are updates of versions only.
- **`actions/upload-pages-artifact`** (#60) changes one line of
  `.github/workflows/deploy.yml`, the step that hands the site to
  GitHub Pages; it runs only when a version is published.
- **`@types/node`** (#59) and **Lighthouse** (#58) change only
  `end2end/package.json` and its lock file. `CLAUDE.md` still says
  Lighthouse 13.8.0.
- **The fourth pull request**, `@playwright/test` from 1.65.2 to 1.66.0
  (#57), fails the browser tests: the container image of Playwright
  1.66.0 no longer holds `python3`, which starts the local web server of
  the tests. It is not part of this card; see "What it leaves".

## Questions to answer

The ones known when the card was written; there may be more.

- **Whether the three pull requests are merged on GitHub or brought in
  locally.**

  **Answered by the user on 2026-12-20.** Merged on GitHub, then brought
  into the local `main` with a rebase, as on 2026-12-13.

## Recap

Done on 2026-12-20:

- Pull requests #60 (`9190e6d`), #59 (`101d8a2`) and #58 (`0d51d99`)
  merged on GitHub and brought into the local `main` with a rebase.
  #58 conflicted on `end2end/package-lock.json` once #59 was merged,
  since both change it; Dependabot rebased it by itself, the pipeline
  passed again, and it was merged after.
- `6f8bd30`: `CLAUDE.md`, section "Stack", says Lighthouse 13.9.0.
- Checked locally, as the pipeline does: formatting and clippy find
  nothing, 442 unit tests pass with the lock file unchanged, the
  dependency audit passes (with the known finding on `paste`), the
  build writes the site, the type check passes, and 331 browser tests
  pass; the one skipped runs only on the live site. The installed
  versions are Lighthouse 13.9.0 and `@types/node` 26.6.12.

## Cautions

- Two pull requests of Dependabot that change the same lock file
  conflict once the first is merged. Dependabot rebases the second by
  itself within a few minutes; its pipeline has to pass again before it
  is merged.

## What it leaves

- `@playwright/test` 1.66.0 (#57): goes to
  [serve-the-browser-tests-without-python](serve-the-browser-tests-without-python.md).

## References

- [update-the-versions-dependabot-moved](update-the-versions-dependabot-moved.md):
  the earlier update, which agreed to keep the versions named in
  `CLAUDE.md` in step with the ones in use.
- [update-the-versions-dependabot-moved-on-2026-12-13](update-the-versions-dependabot-moved-on-2026-12-13.md):
  the update before this one, done the same way.
- [serve-the-browser-tests-without-python](serve-the-browser-tests-without-python.md):
  the pull request left out of this card.
- [check-seo-with-lighthouse](check-seo-with-lighthouse.md): why
  Lighthouse is used.
