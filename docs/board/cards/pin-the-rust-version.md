# Pin the Rust version

- **Created:** 2026-12-28
- **Status:** Closed
- **Closed:** 2026-12-28

## Why

`rust-toolchain.toml` says `channel = "stable"`, so it fixes no version
of Rust: each machine compiles with the stable Rust it happens to have.
On 2026-12-27 the machine of the user had Rust 1.101.0 and the pipeline
an older one, and clippy failed on the first and passed on the second
([follow-clippy-rule-on-from-str](follow-clippy-rule-on-from-str.md)).
A new version of Rust then reaches each machine on a different day,
without a change that says so, and the agent the user wants for
Dependabot's updates
([automate-dependabot-updates](automate-dependabot-updates.md)) has to
run the test suite with the same Rust used on the machine of the user.

## What is known

- `rustup` reads `rust-toolchain.toml` wherever it runs, on the machine
  of the user, in the pipeline and in an agent's environment, and
  installs the version written there. A version written without its
  patch number, such as `1.101`, stands for the latest patch of that
  version.
- The official stable Rust was 1.101.0 on 2026-12-28, released on
  2026-12-22. Which version the pipeline used could not be read in its
  logs; the step that installs Rust reported `using existing install
  for stable`, the one of GitHub's machine.
- Neither Dependabot nor the daily check for newer versions
  ([check-for-newer-versions-of-pinned-tools](check-for-newer-versions-of-pinned-tools.md))
  watches the version of Rust.

## Questions to answer

The ones known when the card was written; there may be more.

- **Which version to write, and when.**

  **Answered by the user on 2026-12-28.** `1.101`, without the patch
  number, after
  [follow-clippy-rule-on-from-str](follow-clippy-rule-on-from-str.md),
  since clippy of 1.101 fails on the code as it was: pinned first, it
  would turn the pipeline red. Security updates and patch versions are
  not pinned: they are always taken.

## Recap

Done on 2026-12-28, after
[follow-clippy-rule-on-from-str](follow-clippy-rule-on-from-str.md):

- `5860256`: the card taken into work, the daily check cut out.
- `ce37c40`: `rust-toolchain.toml` says `channel = "1.101"`, and
  `CLAUDE.md`, section "Stack", says why. Locally formatting and clippy
  find nothing and the 442 unit tests pass with Rust 1.101.0; the
  pipeline (run 52303078413) installed 1.101.0 from the file and passed,
  browser tests included. Closed by the user, satisfied, on the same
  day.

## Cautions

- A new minor version of Rust now arrives only by changing
  `rust-toolchain.toml`; until
  [watch-how-far-rust-is-behind-stable](watch-how-far-rust-is-behind-stable.md)
  is done, nothing says that the pin is falling behind.

## What it leaves

- How the project learns that the pinned version is behind the official
  stable, with a step in the daily workflow: goes to
  [watch-how-far-rust-is-behind-stable](watch-how-far-rust-is-behind-stable.md),
  with its two open questions.

## References

- [follow-clippy-rule-on-from-str](follow-clippy-rule-on-from-str.md):
  the card this one was cut from, which has to be done first.
- [automate-dependabot-updates](automate-dependabot-updates.md): the
  agent for Dependabot's updates, which runs the tests with the pinned
  Rust.
- [check-for-newer-versions-of-pinned-tools](check-for-newer-versions-of-pinned-tools.md):
  the daily check for newer versions, which does not watch Rust yet.
- [watch-how-far-rust-is-behind-stable](watch-how-far-rust-is-behind-stable.md):
  the daily step cut out of this card.
