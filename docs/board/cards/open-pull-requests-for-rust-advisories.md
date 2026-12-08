# Open pull requests for Rust advisories

- **Created:** 2026-12-09
- **Status:** Open

## Why

The daily audit of the Rust dependencies
([audit-rust-dependencies-every-day](audit-rust-dependencies-every-day.md))
opens an issue for each finding of `cargo audit`. When an update the
project's `Cargo.toml` allows corrects the finding, an issue leaves the
user to make that update by hand. Dependabot would open a pull request
instead, but it reads GitHub's advisory database, which on 2026-12-07
lacked advisories RustSec had: this check complements Dependabot, so
for a finding with a correction it should behave like it.

## What is known

Noted by the agent on 2026-12-08, when the user proposed pull requests
in [audit-rust-dependencies-every-day](audit-rust-dependencies-every-day.md),
before that card was cut.

- **A pull request needs a correction.** It changes the lock file,
  moving the crate to a corrected version, which works only when that
  version exists and `Cargo.toml` allows it. `paste`, no longer
  maintained, has none; a vulnerability just published, or corrected
  only in a major version, has none either. Those findings keep their
  issue, as the user decided on 2026-12-08.
- **A pull request opened with the workflow's own token does not start
  `build.yml`.** GitHub starts no workflow for events made with that
  token, so the pull request would arrive untested. A personal token
  or a GitHub App's, kept among the repository's secrets, would start
  it.
- **The daily job would need to write the repository's content**, to
  push the branch of the pull request; today the only job that writes,
  `check-pinned-versions`, may write issues and nothing else. The
  repository's settings must also let Actions open pull requests.

## Questions to answer

The ones known when the card was written; there may be more.

- **Which token opens the pull request**, so that the build runs on
  it: a personal token, a GitHub App, or none, with the build started
  another way.
- **Which job, with which permissions**, pushes the branch, keeping
  the right to write the repository's content as narrow as possible.
- **How the corrected version is found** and checked to be allowed by
  `Cargo.toml`.
- **What happens to the finding's issue** when its pull request is
  opened, merged or closed.

## Dependencies

- [audit-rust-dependencies-every-day](audit-rust-dependencies-every-day.md):
  the daily check and its issues, which this card builds on.

## References

- [audit-rust-dependencies-every-day](audit-rust-dependencies-every-day.md):
  the card this one was cut from.
- [audit-rust-dependencies-in-the-pipeline](audit-rust-dependencies-in-the-pipeline.md):
  the check on every push, and why Dependabot was not enough.
