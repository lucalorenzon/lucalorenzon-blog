# Audit the browser tests' dependencies

- **Created:** 2026-12-08
- **Status:** Open

## Why

`cargo audit` and `cargo deny` cover only the Rust dependencies
([audit-rust-dependencies-in-the-pipeline](audit-rust-dependencies-in-the-pipeline.md)).
The browser tests in `end2end/` have their own, from npm: Playwright,
Lighthouse, axe and TypeScript, with what they pull in. Dependabot
alerts did come for some of them in the past (`ws`, `minimatch`,
`glob`, all fixed), but on 2026-12-07 GitHub's advisory database
turned out to miss advisories that RustSec had, so it may miss npm
ones too.

## What is known

- **`npm audit`** checks `end2end/package-lock.json` against the npm
  registry's advisories; it comes with npm, so there is nothing to pin.
- **These dependencies never reach the reader**: they run only in the
  pipeline, to test the built site.

## Questions to answer

The ones known when the card was written; there may be more.

- **Whether the check is worth it**, for dependencies that run only in
  the pipeline.
- **When it runs and what makes it fail**, and whether the answers
  given for the Rust dependencies hold here too.

## References

- [audit-rust-dependencies-in-the-pipeline](audit-rust-dependencies-in-the-pipeline.md):
  the card whose questions raised this one.
- [audit-rust-dependencies-every-day](audit-rust-dependencies-every-day.md):
  the daily check of the Rust dependencies, which this one may join.
