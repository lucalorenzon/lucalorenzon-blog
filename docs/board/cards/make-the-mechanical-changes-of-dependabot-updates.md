# Make the mechanical changes of Dependabot's updates

- **Created:** 2026-12-31
- **Status:** Closed
- **Closed:** 2027-01-01

## Why

Most updates of Dependabot need, besides the new versions, only
changes a find and replace can make, such as the versions named in
`CLAUDE.md`. Today each needs an interactive session. The user wants
the agent to make them in a pull request, run the whole suite and mark
it ready, so that the user only reads and merges it. Cut on 2026-12-31
from [automate-dependabot-updates](automate-dependabot-updates.md).

## What is known

- **A simple case** is one the user can read and judge alone, at a
  glance: every change in it is mechanical and simple. The suite
  passing is necessary, not enough (agreed with the user on 2026-12-27
  and 2026-12-28, in
  [automate-dependabot-updates](automate-dependabot-updates.md)).
- The agent gathers the updates in one pull request with the changes
  around them, runs the whole test suite, browser tests included, with
  the Rust pinned in `rust-toolchain.toml`, and marks the pull request
  as ready to merge; it never writes to `main`.
- **The files the agent may change are fixed by a deterministic
  check** (agreed with the user on 2026-12-31): a list of allowed files,
  such as the lock files, the manifests and the versions in
  `CLAUDE.md`. A change outside the list makes the case complex by
  rule, not by the model's opinion; so a change to the workflows or to
  the build's scripts is never simple.
- A difference between the Rust of the agent's environment and the one
  on the machine of the user is an alignment to make, in a card of its
  own.

## Questions to answer

The ones known when the card was written; there may be more.

- **Which files are on the list**, and how the check reads it.

  **Dropped with the card by the user on 2027-01-01**, when the
  automation of Dependabot's updates was given up.

- **Where the changes go**: on Dependabot's branch, or in a pull
  request of the agent that gathers Dependabot's.

  **Dropped with the card by the user on 2027-01-01**, when the
  automation of Dependabot's updates was given up.

- **Which model writes the changes**, given the project's routing.

  **Dropped with the card by the user on 2027-01-01**, when the
  automation of Dependabot's updates was given up.

## Dependencies

- [automate-dependabot-updates](automate-dependabot-updates.md): the
  spike on how the agent starts, runs the suite and which permissions
  it has.
- [comment-the-risk-of-dependabot-updates](comment-the-risk-of-dependabot-updates.md):
  the summary the user reads before merging.

## Recap

Not done. Closed, dropped, on 2027-01-01, together with
[automate-dependabot-updates](automate-dependabot-updates.md): the
user gave up the automation of Dependabot's updates, whose cost had
gone far beyond what an improvement was worth. The
reasons, and what the spike found, are in that card.

## References

- [automate-dependabot-updates](automate-dependabot-updates.md): the
  card it was cut from.
- [comment-the-risk-of-dependabot-updates](comment-the-risk-of-dependabot-updates.md):
  the comment with the facts and the judgement.
- [pin-the-rust-version](pin-the-rust-version.md): the Rust the suite
  runs with.
