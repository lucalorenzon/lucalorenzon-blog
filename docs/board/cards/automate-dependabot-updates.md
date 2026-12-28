# Automate Dependabot's updates

- **Created:** 2026-12-28
- **Status:** Open

## Why

Each week Dependabot opens a few pull requests, and each round takes an
interactive session: a card, the pull requests merged one by one, the
versions named in `CLAUDE.md` brought in step, the checks run locally,
the card closed. In the rounds of 2026-12-13, 2026-12-20 and 2026-12-27
the pull requests that passed the pipeline needed no decision; the only
work by hand was the version of Lighthouse in `CLAUDE.md`. The user
wants an agent that starts by itself when Dependabot opens a pull
request, handles the simple cases up to one pull request the user only
has to read and merge, and leaves to an interactive session only the
cases that change the architecture or the code in a significant way.

## What is known

Agreed with the user on 2026-12-27 and 2026-12-28:

- **On every pull request of Dependabot**, the agent writes a comment
  with the impacts and the risk of the update.
- **A simple case** is one the user can read and judge alone, at a
  glance: every change in it is mechanical and simple, so the
  coherence of the whole is clear. The suite passing is necessary, not
  enough. A case is complex when it changes the architecture of the
  code, or needs a change a find and replace cannot make; a jump of
  major version is judged by the same rule.
- **In a simple case**, the agent gathers the updates in one pull
  request with the changes around them (the versions named in
  `CLAUDE.md`, the card of the round, mechanical changes of the code),
  runs the whole test suite in its own environment, browser tests
  included, with the Rust pinned in `rust-toolchain.toml`
  ([pin-the-rust-version](pin-the-rust-version.md)), and marks the
  pull request as ready to merge. The user reads it, guided by a
  written summary, and merges it; the agent never writes to `main`.
- **In a complex case**, as on 2026-12-27: what can be closed is
  closed, and the complex question becomes a card for an interactive
  session.
- **Security updates** are handled at once, one by one, with the same
  comment on the risk; version updates are gathered once a week.
- **A difference** between the Rust of the agent's environment and the
  one on the machine of the user is an alignment to make, in a card of
  its own.

Checked or proposed by the agent, not yet agreed:

- A cloud scheduled task of Claude Code can be started by a GitHub
  event, such as a pull request opened by Dependabot, and runs on the
  user's subscription, with no key stored among Dependabot's secrets.
  Each pull request opened starts one run, which favours having
  Dependabot itself gather the version updates in one pull request
  (groups in `.github/dependabot.yml`, limited to version updates so
  security updates stay single).
- Release notes in a pull request of Dependabot are written by third
  parties and may hold hidden instructions. The agent proposed that the
  summary keep apart the facts, taken by a script and not by the model
  (files touched, lines changed per file, versions before and after,
  results of the tests), from the agent's judgement, so the user can
  check the second against the first.
- When the updated tool is itself a check (Playwright, Lighthouse, axe,
  TypeScript, `cargo audit`), a green suite may also mean a looser
  check; the agent proposed a line on it in the judgement.
- Dependabot's security updates are enabled on the repository
  (checked on 2026-12-28); the automatic merge of pull requests is off.

## Questions to answer

The ones known when the card was written; there may be more.

- **Which model the agent uses**, given the project's routing: judging
  the risk is analysis, a mechanical change of code is writing code.
- **Whether the agent also handles the pull requests of the daily Rust
  audit**, which
  [open-pull-requests-for-rust-advisories](open-pull-requests-for-rust-advisories.md)
  would open for advisories Dependabot does not know: they are security
  updates too, but their author is not Dependabot.
- **How the agent writes the card of a complex case**, and in which
  state.

## Dependencies

- [pin-the-rust-version](pin-the-rust-version.md): the agent runs the
  tests with the pinned Rust.

## References

- [pin-the-rust-version](pin-the-rust-version.md): the Rust the agent's
  environment uses.
- [open-pull-requests-for-rust-advisories](open-pull-requests-for-rust-advisories.md):
  the other source of security updates.
- [update-the-versions-dependabot-moved-on-2026-12-27](update-the-versions-dependabot-moved-on-2026-12-27.md):
  the last round done by hand, the model of a complex case.
- [follow-clippy-rule-on-from-str](follow-clippy-rule-on-from-str.md):
  a problem the pipeline did not see and the local check did.
