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
- **What marks two findings as the same**, so the issue is updated and
  not opened again: the advisory's identifier, the crate, its version.

## Dependencies

- [audit-rust-dependencies-in-the-pipeline](audit-rust-dependencies-in-the-pipeline.md):
  the script that fetches the pinned tools, and `deny.toml`.

## What it leaves

- Pull requests for the findings an allowed update corrects:
  [open-pull-requests-for-rust-advisories](open-pull-requests-for-rust-advisories.md).

## References

- [audit-rust-dependencies-in-the-pipeline](audit-rust-dependencies-in-the-pipeline.md):
  the card this one was cut from.
- [open-pull-requests-for-rust-advisories](open-pull-requests-for-rust-advisories.md):
  the card cut from this one.
