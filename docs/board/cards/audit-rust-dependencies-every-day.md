# Audit Rust dependencies every day

- **Created:** 2026-12-08
- **Status:** In work

## Why

A new advisory can be published for a version the lock file already
holds, with no change in the repository: that is how the three
vulnerabilities found on 2026-12-07 got in. The check on every push
([audit-rust-dependencies-in-the-pipeline](audit-rust-dependencies-in-the-pipeline.md))
does not run until someone pushes code, and the user pushes rarely and
in batches, so such an advisory can stay unseen for days.

## What is known

Decided by the user on 2026-12-07, in
[audit-rust-dependencies-in-the-pipeline](audit-rust-dependencies-in-the-pipeline.md),
before that card was cut.

- **The check runs once a day**, in `.github/workflows/daily.yml`,
  with the same tools and versions as the check on every push.
- **A finding reaches the user by email, through an issue**: one issue
  for each new finding, updated when it changes, as the job
  `check-pinned-versions` does with the label `version-check`
  (`scripts/version-check/version_check.py`). This holds for
  vulnerabilities and for warnings (crates no longer maintained or
  withdrawn, crates in two versions). The run stays green when it
  finds something, and fails, so GitHub mails, only when the check
  itself cannot run.
- **One warning would be there from the first run**: `paste`, no longer
  maintained, pulled in by Leptos, which no update can solve today.

## Questions to answer

The ones known when the card was written; there may be more.

- **Whether issues of this repository reach the user by email**, which
  depends on the user's notification settings on GitHub; the issues
  of `version-check` show whether they do.

  **Answered by the user on 2026-12-08.** They do: the user saw the
  notifications of the two issues the daily job had opened, number 33
  (Tailwind 4.3.5, 2026-11-08) and number 44 (the robots list,
  2026-12-05), in their email. The agent had checked that the user
  watches the repository with all its activity.
- **Which tools the daily check runs.** It was decided to run the same
  tools as the check on every push. But `cargo deny`, as the project
  uses it, checks only bans, licences, sources and crates in two
  versions, which depend on `Cargo.lock` and `deny.toml` alone: they
  change only with a push, which the build already checks. Run every
  day, it would repeat the last build's result. Only `cargo audit`
  reads something that changes without a push, the RustSec database.

  **Answered by the user on 2026-12-08.** `cargo audit` alone. The
  agent had noted that the warnings of `cargo deny`, the four crates
  in two versions, then reach the user by no issue.

  **Confirmed by the user on 2026-12-08.** A crate enters the project
  at a given version only with a change to the lock file, so the place
  to check it is the build, where `cargo deny` already runs; on a day
  without a build nothing it checks can change. Its warnings stay in
  the build's log.
- **Whether the issues come from `version_check.py`**, extended, or
  from a script of its own sharing its way of opening and updating
  issues.

  **Answered by the user on 2026-12-08.** A script of its own: the
  findings of `cargo audit` are another matter than the versions the
  build pins by hand, and the check complements Dependabot more than
  `version-check`. The agent had noted that the label `version-check`
  describes a newer version of something pinned by hand, and that its
  rule, a closed issue skips the version, would silence a vulnerable
  crate still in the lock file.
- **Whether a finding opens a pull request rather than an issue**, as
  Dependabot does; raised by the user on 2026-12-08. The agent noted
  three consequences: a pull request needs a corrected version that
  `Cargo.toml` allows, which `paste` has not; a pull request opened
  with the workflow's own token does not start `build.yml`, so it
  arrives untested unless a personal token or a GitHub App's is kept
  among the repository's secrets; and the daily job would need to
  write the repository's content, and the repository to let Actions
  open pull requests.

  **Answered in part by the user on 2026-12-08.** When no compatible
  update corrects a finding, the check opens an issue.

  **Answered by the user on 2026-12-09.** Cut the card: this one
  keeps the issues; the pull requests go to a card of their own (see
  "What it leaves"). The agent had noted that the two mechanisms share
  none of their open questions: the issues follow the pattern of
  `version-check`, the pull requests bring a token, a right to write
  the repository's content and a setting of the repository.

  **Confirmed by the user on 2026-12-09.** Until pull requests are
  built, every finding of `cargo audit` opens an issue, whether an
  allowed update corrects it or not.
- **What marks two findings as the same**, so the issue is updated and
  not opened again: the advisory's identifier, the crate, its version.

  **Answered by the user on 2026-12-09.** The advisory: one issue for
  each RustSec identifier, updated with the crate's versions when the
  lock file changes and the advisory still applies. The agent had
  noted that a key with the version would open a new issue at each
  update that leaves the crate vulnerable, and that one crate can be
  in the lock file at two versions hit by the same advisory.

  **Confirmed by the user on 2026-12-09.** A version withdrawn from
  crates.io has no RustSec identifier: its key is the crate with that
  version. Moving to another version ends it; another version
  withdrawn later is a new finding with an issue of its own.
- **What happens when a finding's issue is closed while the finding is
  still in the lock file**, and when the finding disappears while its
  issue is open. Raised by the agent on 2026-12-09.

  **Answered in part by the user on 2026-12-09**, for a closed issue.
  Closing means either accepted or corrected. An accepted finding is
  written, with its reason, in the list of advisories `cargo audit`
  ignores, a file of the repository, so `cargo audit` stops reporting
  it; a corrected one leaves the lock file. A closed issue whose
  finding is still reported is therefore neither: the check reopens it
  and updates its versions. The agent noted, and the user agreed, that
  the build reads the same list, so an accepted vulnerability stops
  failing the build too.

  **Answered by the user on 2026-12-09**, for a finding that
  disappears: the check closes its open issue, with a comment that
  says why. The agent had noted three ways it can disappear (corrected
  in the lock file, withdrawn by RustSec, written in the list to
  ignore) and that a closing by the check, without a comment, would
  not say which.

  **Confirmed by the user on 2026-12-09**, how the check finds the
  reason, since `cargo audit` reports what it finds and not why
  something is no longer there: accepted, if the advisory is in the
  list to ignore; corrected, if the crate's versions written in the
  issue are no longer in the lock file; otherwise "no longer reported
  by RustSec, probably withdrawn", a deduction and not something read
  from the database.
- **How a withdrawn version the user decides to keep is accepted.**
  The list to ignore takes RustSec identifiers only, and a version
  withdrawn from crates.io has none; `cargo audit` 0.23.0 can only
  stop checking withdrawn versions altogether (`--no-yanked`). Raised
  by the agent on 2026-12-09.

  **Answered by the user on 2026-12-09.** It is not kept: a withdrawn
  version is to be updated, so its closed issue is reopened every day
  while the version stays in the lock file.
- **What to do with `serde`, `serde_core` and `serde_derive` 1.0.229**,
  found withdrawn from crates.io on 2026-12-09 by the read-only run of
  the new check, after the build of 2026-12-08 had reported `paste`
  alone. The agent found that 1.0.230 of the three crates was
  published on 2026-12-08 and 1.0.229 withdrawn at the same time,
  with no stated reason; serde's issues 3141 and 3088, and its pull
  request 3140 in 1.0.230, point to inconsistent minimum Rust versions
  among the three crates, which broke builds on older compilers: not a
  security matter, and with no effect on this project, which builds
  with a recent Rust. 1.0.230 is allowed by `Cargo.toml`. The agent
  also noted that the three crates are one cause but give three
  issues, and that Dependabot, weekly for Cargo, will probably propose
  1.0.230 by itself, and that the requirement in `Cargo.toml`, today
  the withdrawn 1.0.229, is best raised with the update.

  **Answered by the user on 2026-12-09.** The first run opens the
  three issues, as a test of the check on a real case; acceptance
  test 11 changes accordingly.

## Dependencies

- [audit-rust-dependencies-in-the-pipeline](audit-rust-dependencies-in-the-pipeline.md):
  the script that fetches the pinned tools, and `deny.toml`.

## Acceptance tests

Agreed with the user on 2026-12-09, together with three choices the
agent proposed: the label `rust-audit`; a Python script with its unit
tests beside `version_check.py`'s, which by default prints what it
would do and acts only with `--apply`; `cargo audit` fetched by the
script that already fetches it for the build and checks its checksum.

1. With the lock file from before `8c38ee3`, the check opens one issue
   for each of the four advisories, three on `serde_json` and one on
   `url`, with the crate, its versions and a link to the advisory,
   besides the issues for `paste` and for the versions withdrawn from
   crates.io that lock file holds. Changed on 2026-12-09: the test
   named three advisories, two on `serde_json`; RustSec published a
   third one on `serde_json` (RUSTSEC-2026-0659) after it was agreed.
2. Run again on the same findings, the check opens and changes
   nothing.
3. When the crate's version changes and the advisory still applies,
   the existing issue is updated with the new versions.
4. When one crate is in the lock file at two versions hit by the same
   advisory, there is one issue, naming both.
5. A version withdrawn from crates.io opens an issue known by the
   crate and its version; a second withdrawn version of the same crate
   opens another.
6. A closed issue whose finding is still reported is reopened and
   updated, a withdrawn version's too.
7. An open issue whose finding disappears is closed with a comment
   giving the reason: "accepted" if the advisory is in the list to
   ignore; "corrected" if its versions are no longer in the lock file;
   "no longer reported by RustSec, probably withdrawn" otherwise.
8. An advisory written in the list to ignore opens no issue, and the
   build no longer reports it either.
9. The run stays green when it finds something, and fails, so GitHub
   mails the user, only when the check cannot run: `cargo audit` does
   not start, the advisory database cannot be fetched, or GitHub
   answers unexpectedly.
10. The daily job uses only `cargo audit` 0.23.0 with its pinned
    checksum, and is the only job besides `check-pinned-versions` that
    may write issues.
11. The first run on `main` opens four issues: one for `paste`
    (RUSTSEC-2024-0436), and one each for `serde`, `serde_core` and
    `serde_derive` 1.0.229, withdrawn from crates.io on 2026-12-08.
    Changed on 2026-12-09, when the agent found the three withdrawn
    versions: the test named `paste` alone.

## What it leaves

- Pull requests for the findings an allowed update corrects:
  [open-pull-requests-for-rust-advisories](open-pull-requests-for-rust-advisories.md).

## References

- [audit-rust-dependencies-in-the-pipeline](audit-rust-dependencies-in-the-pipeline.md):
  the card this one was cut from.
- [open-pull-requests-for-rust-advisories](open-pull-requests-for-rust-advisories.md):
  the card cut from this one.
