# Update serde past the withdrawn version

- **Created:** 2026-12-09
- **Status:** In work

## Why

The first run of the daily audit of the Rust dependencies, on
2026-12-08, found `serde`, `serde_core` and `serde_derive` 1.0.229
withdrawn from crates.io, and opened issues 49, 50 and 51 for them. A
withdrawn version can no longer be chosen by a new resolution of the
dependencies, and its authors withdrew it for a reason: keeping it
leaves the site built on a version its own authors no longer offer.
The session that opened them expected Dependabot to update the three
crates; on 2026-12-09 version 1.0.230 was out on crates.io and no pull
request had come yet, so the user asked to update them now.

## What is known

- Checked by the agent on 2026-12-09: `cargo search serde` gives
  1.0.230 as the latest version, and `Cargo.toml` asks for
  `serde = "1.0.229"`, the version the lock file holds.
- `serde_core` and `serde_derive` are not named in `Cargo.toml`: they
  come with `serde`, which asks for the exact same version of both, so
  they move with it.
- The daily audit closes an issue whose finding is no longer reported
  in `Cargo.lock` on `main`, with the comment "corrected"
  ([card](audit-rust-dependencies-every-day.md)). Closing the three
  issues by hand would not last: the next run would reopen them while
  the lock file still holds 1.0.229.
- Issue 48, `paste` no longer maintained (RUSTSEC-2024-0436), stays
  out of this card: no correction exists, and on 2026-12-09 the user
  chose to leave it open with a comment rather than accept it in
  `.cargo/audit.toml`.

## Questions to answer

The ones known when the card was written; there may be more.

- **Is raising the requirement in `Cargo.toml` needed, or only the
  lock file?** `1.0.229` already allows 1.0.230, so `cargo update`
  alone would do.

  **Answered by the agent on 2026-12-09.** Both: the requirement is
  raised to `1.0.230` too, so that no resolution of the dependencies
  can go back to the withdrawn version.

## Acceptance tests

- `cargo audit` on the updated `Cargo.lock` no longer reports `serde`,
  `serde_core` or `serde_derive` as withdrawn.
- The pipeline's checks pass locally: format, clippy, unit tests,
  dependency audit, site build, typecheck and browser tests.
- After the change reaches `main`, the daily audit closes issues 49,
  50 and 51 as corrected.

## References

- [audit-rust-dependencies-every-day](audit-rust-dependencies-every-day.md):
  the daily audit that opened the issues and closes them.
- [update-the-versions-dependabot-moved](update-the-versions-dependabot-moved.md):
  the last update of dependencies, done after Dependabot.
