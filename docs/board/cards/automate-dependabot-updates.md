# Automate Dependabot's updates

- **Created:** 2026-12-28
- **Status:** In work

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

Cut on 2026-12-31: what stays in this card is a spike on the ground
every other part stands on, whether an agent starts by itself on a
pull request of Dependabot and can run the whole suite there, and with
which permissions. The four capacities the user wants went to cards of
their own (see "What it leaves").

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

- **Whether hidden instructions in the release notes are a problem.**
  The user first judged them a non-problem, since the agent's changes
  stay in a pull request and are never merged by it. The agent named
  three ways the risk goes around the merge: the summary that guides
  the user's reading, the pipeline that runs on every push to the pull
  request's branch, and what the agent can do with its credentials
  while it runs.

  **Answered by the user on 2026-12-31**, on the agent's suggestion: no
  investigation of its own, but two rules built into the automation,
  which cost the user no work. The facts of the comment are taken by a
  script and the model's judgement comes below them, so in the simple
  case the facts alone decide; and a deterministic check fixes the
  files the agent may change, so a change outside them, to the
  workflows or the build's scripts for example, is complex by rule.
  What the agent can do with its credentials is recorded by the spike.
- **Whether a Claude Code agent in the cloud starts by itself when
  Dependabot opens a pull request, runs the whole suite there with the
  pinned Rust and the browser tests, and with which permissions.** The
  question of the spike: the two uncertainties tried together, as the
  user asked on 2026-12-31, with the permissions noted along the way.

## Dependencies

- [pin-the-rust-version](pin-the-rust-version.md): the agent runs the
  tests with the pinned Rust.

## What it leaves

Cut on 2026-12-31, with the user:

- Dependabot's groups for version updates:
  [group-dependabot-version-updates](group-dependabot-version-updates.md).
- The comment on the risk, with the facts from a script; it takes the
  questions of which model the agent uses and whether it also handles
  the pull requests of the daily Rust audit:
  [comment-the-risk-of-dependabot-updates](comment-the-risk-of-dependabot-updates.md).
- The mechanical changes in a pull request ready to merge, within a
  fixed list of files:
  [make-the-mechanical-changes-of-dependabot-updates](make-the-mechanical-changes-of-dependabot-updates.md).
- The complex cases, and the question of how the agent reports them:
  [turn-complex-dependabot-updates-into-issues](turn-complex-dependabot-updates-into-issues.md).

## References

- [pin-the-rust-version](pin-the-rust-version.md): the Rust the agent's
  environment uses.
- [group-dependabot-version-updates](group-dependabot-version-updates.md),
  [comment-the-risk-of-dependabot-updates](comment-the-risk-of-dependabot-updates.md),
  [make-the-mechanical-changes-of-dependabot-updates](make-the-mechanical-changes-of-dependabot-updates.md)
  and
  [turn-complex-dependabot-updates-into-issues](turn-complex-dependabot-updates-into-issues.md):
  the cards cut from this one.
- [watch-how-far-rust-is-behind-stable](watch-how-far-rust-is-behind-stable.md):
  where the user decided that a workflow opens an issue and the user
  opens the card.
- [open-pull-requests-for-rust-advisories](open-pull-requests-for-rust-advisories.md):
  the other source of security updates.
- [update-the-versions-dependabot-moved-on-2026-12-27](update-the-versions-dependabot-moved-on-2026-12-27.md):
  the last round done by hand, the model of a complex case.
- [follow-clippy-rule-on-from-str](follow-clippy-rule-on-from-str.md):
  a problem the pipeline did not see and the local check did.
