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
- **Whether the issues come from `version_check.py`**, extended, or
  from a script of its own sharing its way of opening and updating
  issues.
- **What marks two findings as the same**, so the issue is updated and
  not opened again: the advisory's identifier, the crate, its version.

## Dependencies

- [audit-rust-dependencies-in-the-pipeline](audit-rust-dependencies-in-the-pipeline.md):
  the script that fetches the pinned tools, and `deny.toml`.

## References

- [audit-rust-dependencies-in-the-pipeline](audit-rust-dependencies-in-the-pipeline.md):
  the card this one was cut from.
