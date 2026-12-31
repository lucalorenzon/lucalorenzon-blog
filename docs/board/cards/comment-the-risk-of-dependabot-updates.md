# Comment the risk of Dependabot's updates

- **Created:** 2026-12-31
- **Status:** Open

## Why

The user wants to judge an update of Dependabot at a glance, without
opening an interactive session. On every pull request of Dependabot an
agent writes a comment with the impacts and the risk of the update.
Cut on 2026-12-31 from
[automate-dependabot-updates](automate-dependabot-updates.md).

## What is known

- **Facts from a script, judgement apart** (agreed with the user on
  2026-12-31, in
  [automate-dependabot-updates](automate-dependabot-updates.md)): the
  top of the comment holds the facts, taken by a script and not by the
  model: the files touched, the lines changed per file, the versions
  before and after, the results of the tests. The model's judgement
  comes below, so the user can check it against the facts. Release
  notes are written by third parties and may hold hidden instructions,
  and in the simple case the facts alone are enough to decide.
- When the updated tool is itself a check (Playwright, Lighthouse, axe,
  TypeScript, `cargo audit`), a green suite may also mean a looser
  check; the agent proposed a line on it in the judgement (not yet
  agreed).
- How the agent is started, in which environment and with which
  permissions is the finding of the spike in
  [automate-dependabot-updates](automate-dependabot-updates.md).

## Questions to answer

The ones known when the card was written; there may be more.

- **Which model the agent uses**, given the project's routing: judging
  the risk is analysis, a mechanical change of code is writing code.
- **Whether the agent also handles the pull requests of the daily Rust
  audit**, which
  [open-pull-requests-for-rust-advisories](open-pull-requests-for-rust-advisories.md)
  would open for advisories Dependabot does not know: they are security
  updates too, but their author is not Dependabot.

## Dependencies

- [automate-dependabot-updates](automate-dependabot-updates.md): the
  spike on how the agent starts and runs.

## References

- [automate-dependabot-updates](automate-dependabot-updates.md): the
  card it was cut from, and its spike.
- [open-pull-requests-for-rust-advisories](open-pull-requests-for-rust-advisories.md):
  the other source of security updates.
