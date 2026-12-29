# Watch how far Rust is behind stable

- **Created:** 2026-12-28
- **Status:** In work

## Why

Once `rust-toolchain.toml` names a version of Rust
([pin-the-rust-version](pin-the-rust-version.md)), a new stable Rust no
longer reaches the project by itself: nothing says that the pinned
version is falling behind. The user wants a step in the daily workflow
that measures how far the pinned version is behind the official
stable, and opens a card in work, to be dealt with, when the distance
is large.

## What is known

- The official stable Rust is published by the Rust project at
  `https://static.rust-lang.org/dist/channel-rust-stable.toml`; on
  2026-12-28 it said 1.101.0, released on 2026-12-22.
- A minor version of Rust comes out every six weeks, and every version
  starts with 1; a patch version comes out only when needed.
- The pin names a minor version without its patch, so patch versions
  are taken by themselves (answered by the user on 2026-12-28, in
  [pin-the-rust-version](pin-the-rust-version.md)).
- The daily workflow (`.github/workflows/daily.yml`) already runs a
  check for newer versions of what is pinned by hand
  (`scripts/version-check/`), which turns a newer version into an issue
  on GitHub with the label `version-check`
  ([check-for-newer-versions-of-pinned-tools](check-for-newer-versions-of-pinned-tools.md)).

## Questions to answer

The ones known when the card was written; there may be more.

- **Which distance counts.** The user said that a jump of more than a
  minor version has to open a card; read literally it never happens,
  since every version of Rust starts with 1. How many minor versions
  behind, or how many weeks, is the threshold?
- **How a workflow opens a card.** Today the daily check opens issues
  on GitHub. A card is a file in the repository, so the workflow would
  have to write there: on `main`, where today only the user writes and
  the rule "Require CI on main" applies, or through a pull request.
  And a card in work is today a choice of whoever works on the board.

## References

- [pin-the-rust-version](pin-the-rust-version.md): the pin this card
  watches, and the card it was cut from.
- [check-for-newer-versions-of-pinned-tools](check-for-newer-versions-of-pinned-tools.md):
  the daily check for newer versions, which this step may join.
- [automate-dependabot-updates](automate-dependabot-updates.md): the
  agent that runs the tests with the pinned Rust.
