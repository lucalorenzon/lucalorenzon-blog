# Align Cargo requirements with the lock file

- **Created:** 2026-12-07
- **Status:** Closed
- **Closed:** 2026-12-07

## Why

Dependabot moves a Rust dependency in `Cargo.lock` alone when the new
version already fits the requirement in `Cargo.toml`, so the two files
drift apart without warning. On 2026-12-07, while closing
[let-the-type-check-pass-with-lighthouse-13-7](let-the-type-check-pass-with-lighthouse-13-7.md),
the requirement of jiff in `Cargo.toml` still said 1.0.1, while the
lock file and `CLAUDE.md` said 1.1. The user asked to raise it, and to
check every other dependency at once.

## What is known

Checked by the agent on 2026-12-07, against `Cargo.lock`,
`end2end/package.json` with its lock file, and the section "Stack" of
`CLAUDE.md`.

- **Behind the lock file in `Cargo.toml`:** jiff (1.0.1, lock 1.1.0),
  Leptos (0.8.22, lock and `CLAUDE.md` 0.8.23) and serde (`1`, lock
  1.0.229; every other requirement names a full version).
- **Already in line:** pulldown-cmark 0.13.6, serde-saphyr 2.2.0,
  thiserror 2.0.21, icondata 0.7.0, unicode-segmentation 1.13.3.
- **`end2end/`:** every dependency is pinned to an exact version in
  `package.json`, which the lock file follows, so nothing drifts there.
- **`CLAUDE.md`, section "Stack":** every version it names matches the
  lock files after the closing commit of the card on Lighthouse 13.7;
  Tailwind is named as v4, and `scripts/get-tailwind.sh` pins 4.3.5.

## Questions to answer

The ones known when the card was written; there may be more.

- **Whether to raise serde's requirement from `1` to a full version.**
  `1` is the usual way to write it, but it is the only requirement in
  `Cargo.toml` that does not name the version the build uses.

  **Answered by the agent on 2026-12-07, under the user's request to
  align every dependency.** Raise it to 1.0.229, so every requirement
  names the version in the lock file.

## Acceptance tests

- Every direct dependency in `Cargo.toml` names the version in
  `Cargo.lock`.
- `cargo test --locked` passes without changing `Cargo.lock`, and so
  do `cargo fmt --check` and `cargo clippy --locked`, as in the
  pipeline.

## Recap

Done on 2026-12-07, in the commit that closes this card.

- **`Cargo.toml`**: Leptos raised from 0.8.22 to 0.8.23, serde from
  `1` to 1.0.229, jiff from 1.0.1 to 1.1.0. Every direct dependency now
  names the version in `Cargo.lock`.
- `cargo fmt --check`, `cargo clippy --locked --all-targets -- -D
  warnings` and `cargo test --locked` (442 unit tests) passed, and
  `Cargo.lock` did not change.

## Cautions

- **The drift comes back with every update Dependabot makes inside a
  requirement**, as the card on the versions Dependabot moved already
  noted. Comparing `Cargo.toml` with `Cargo.lock` after merging a Rust
  update from Dependabot keeps them in line.

## References

- [let-the-type-check-pass-with-lighthouse-13-7](let-the-type-check-pass-with-lighthouse-13-7.md):
  the card whose closing noticed the drift of jiff.
- [update-the-versions-dependabot-moved](update-the-versions-dependabot-moved.md):
  the same drift, for serde-saphyr, fixed the same way on 2026-11-22.
