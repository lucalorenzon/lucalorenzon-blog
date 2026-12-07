# Audit Rust dependencies in the pipeline

- **Created:** 2026-12-07
- **Status:** In work

## Why

On 2026-12-07, `cargo audit` run by hand on the lock file found three
known vulnerabilities, two in `serde_json` 1.0.154 and one in `url`
2.5.8, and a version withdrawn from crates.io, `pin-project-lite`
0.2.17. Nothing had reported them: GitHub had no open Dependabot alert
for them, and the pipeline does not run `cargo audit`. They were
removed by updating the lock file
([update-every-dependency-in-the-rust-lock-file](update-every-dependency-in-the-rust-lock-file.md)),
but only because the agent happened to look. Without a check, the next
vulnerability is found only by chance, or not at all.

## What is known

Checked by the agent on 2026-12-07.

- **`cargo audit`** compares `Cargo.lock` with the RustSec advisory
  database, a public git repository it downloads on each run. Version
  0.23.0 is installed locally. By default it fails on a vulnerability
  and only warns about crates no longer maintained or withdrawn.
- **One warning is there today and has no fix**: `paste` is no longer
  maintained (RUSTSEC-2024-0436); it comes in through Leptos.
- **The pipeline has two places a check can live.**
  `.github/workflows/build.yml` runs on every push and pull request
  that touches code; `.github/workflows/daily.yml` runs once a day on a
  schedule, and its job `check-pinned-versions` already turns findings
  into issues with the label `version-check` instead of failing.
- **Every action in the workflows is pinned by commit**, and the
  Tailwind tool by version and checksum: the project does not run
  third-party code at a moving version.
- **The dependencies of `end2end/`** (Playwright, Lighthouse, axe,
  TypeScript) are not covered by `cargo audit`; `npm audit` would cover
  them. The user asked for `cargo audit`.

## Questions to answer

The ones known when the card was written; there may be more.

- **When the check runs.** A vulnerability can enter in two ways: a
  change to the lock file, or a new advisory published for a version
  the lock file already holds, with no change in the repository. A
  check on push sees only the first; a scheduled check sees the
  second, but only after the change has landed.
- **What makes the check fail**: vulnerabilities only, or also
  warnings, such as `paste`, which no update can solve today.
- **How the pipeline gets `cargo audit`**, at a fixed version, like
  everything else it runs.
- **Whether `npm audit` for `end2end/` belongs here** or in a card of
  its own.
- **Acceptance tests**, to agree once the questions above are answered.

## References

- [update-every-dependency-in-the-rust-lock-file](update-every-dependency-in-the-rust-lock-file.md):
  the update that found the vulnerabilities by hand.
