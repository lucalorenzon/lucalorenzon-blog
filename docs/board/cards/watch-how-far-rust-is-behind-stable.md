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
  2026-12-28 it said 1.101.0, released on 2026-12-24. The release date
  is the file's `date`; the date beside the version, 2026-12-22 for
  1.101.0, is the day of its last commit (corrected on 2026-12-30,
  when the check was written: the card said 2026-12-22).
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

  **Answered by the user on 2026-12-30.** Twelve weeks, two minor
  versions, is the deadline: by then the move to a newer Rust must be
  done, because it cannot be put off any longer. The card opens at the
  sixth week, when the first newer minor version comes out, so the
  work has six weeks to be done, the new warnings of Clippy included.
  Counted from the release of the pinned version, six and twelve weeks
  are the days the first and the second newer minor versions come
  out.
- **How a workflow opens a card.** Today the daily check opens issues
  on GitHub. A card is a file in the repository, so the workflow would
  have to write there: on `main`, where today only the user writes and
  the rule "Require CI on main" applies, or through a pull request.
  And a card in work is today a choice of whoever works on the board.

  **Answered by the user on 2026-12-30.** The workflow opens an issue
  on GitHub, as the daily check already does for the other pinned
  tools, and the user opens the card. This replaces the card in work
  that "Why" asks for: the workflow does not write in the repository,
  and the state of the board stays the choice of whoever works on it.
- **What the check does at the deadline.** Whether, after twelve
  weeks with the pinned version still behind, the daily workflow only
  says so again, or does something louder, such as failing so that
  GitHub mails the user.

  **Answered by the user on 2026-12-30.** The issue says so, and the
  run stays green, as the daily check already does when it finds
  something: a red run every day until the move is done would only be
  noise.

## Acceptance tests

Agreed with the user on 2026-12-30. Rust is pinned to 1.101 in each
case.

1. When the latest stable is 1.101 or one of its patch versions, such
   as 1.101.1, the check finds nothing and opens no issue.
2. When 1.102.0 comes out, an issue is opened with the label
   `version-check`; its title names the pinned version and the stable
   one, and its body gives the deadline: the release date of 1.102
   plus six weeks.
3. On the following days, with the stable still at 1.102, the check
   does nothing, whether the issue is open or closed.
4. When 1.103.0 comes out and the issue is still open, the same issue
   is updated: its title and body say that the deadline has passed.
   No second issue is opened, and the run stays green.
5. When the issue was closed without moving the pin, the next minor
   version opens a new issue.
6. The check never closes an issue by itself: when the pin reaches the
   stable, the user closes it together with the card.
7. The check fails, so that GitHub mails the user, only when it cannot
   run: the channel file cannot be reached or has an unexpected form,
   or `rust-toolchain.toml` does not name a version of the form `1.N`.

## References

- [pin-the-rust-version](pin-the-rust-version.md): the pin this card
  watches, and the card it was cut from.
- [check-for-newer-versions-of-pinned-tools](check-for-newer-versions-of-pinned-tools.md):
  the daily check for newer versions, which this step may join.
- [automate-dependabot-updates](automate-dependabot-updates.md): the
  agent that runs the tests with the pinned Rust.
