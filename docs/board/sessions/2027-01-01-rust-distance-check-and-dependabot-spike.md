# Session 2026-12-28 to 2027-01-01 — Rust's distance from stable and the Dependabot spike

**Participants:** the user (author); the agent (Claude Opus 5.5), with
sub-agents Claude Sonnet 5.5 (wrote the check on Rust's distance and its
tests) and a web reader (read Claude Code's documentation on cloud
sessions and GitHub); a cloud scheduled task on Claude Haiku 5.5 ran the
spike's checks.
**Goal:** resume from the plan, in the order of the user's priorities:
first [watch-how-far-rust-is-behind-stable](../cards/watch-how-far-rust-is-behind-stable.md),
then [automate-dependabot-updates](../cards/automate-dependabot-updates.md).
Technical details and reasons are in the cards.

## Decisions

Roles as in MADR: *decision-makers* decided, *consulted* gave input,
*informed* were told afterwards.

| # | Decision | Decision-makers | Consulted | Informed |
|---|---|---|---|---|
| 1 | The first entries of "Next" in this order: Rust's distance, the automation of Dependabot, the code indents and the viewer's sizes, the tables' threshold | user | agent | — |
| 2 | Twelve weeks, two minor versions, is the deadline to move Rust; the signal comes at six weeks, with the first newer minor version | user | agent | — |
| 3 | The daily workflow opens an issue, not a card; the user opens the card | user | agent | — |
| 4 | Past the deadline the issue says so and the run stays green | user | agent | — |
| 5 | The seven acceptance tests of the Rust check, including that the check never closes an issue | user | agent | — |
| 6 | The check on Rust joins the existing version check, with the robots list's rule of one open issue updated | agent | — | user |
| 7 | The Dependabot card is cut to a spike on the trigger, the environment and the permissions; the groups, the comment on the risk, the mechanical changes and the complex cases go to four new cards | user | agent | — |
| 8 | Hidden instructions in release notes are answered by two rules built into the automation: facts from a script above the model's judgement, and a fixed list of files the agent may change | user | agent | — |
| 9 | GitHub is connected from the browser, with the Claude GitHub App installed on this repository only, not through `/web-setup` | user | agent | — |
| 10 | The spike's task runs on Haiku, with no connectors and a yearly schedule that never matters | agent | — | user |

## Discussion

1. **Priorities.** The agent proposed starting with the tables'
   threshold, which unblocks the publication; the user set the reverse
   order of the four first entries of "Next". → decision 1
2. **Which distance counts.** The agent noted that "more than a minor
   version" never happens read literally, and that only the latest
   stable gets fixes. The user set twelve weeks; asked whether it is a
   deadline or the moment of the signal, the user chose the deadline,
   with the signal at six weeks. → decision 2
3. **How a workflow opens a card.** The agent named the tension with
   who writes on `main` and who decides a card's state. The user chose
   an issue, with the card opened by the user; this replaced the card
   in work asked for in the card's "Why". → decision 3
4. **The deadline passed.** The agent noted that a red run would be the
   first exception to the daily check's rule of staying green; the user
   kept the issue only. → decision 4
5. **Acceptance tests and code.** The agent proposed seven tests and
   flagged the doubt on never closing an issue; the user approved them
   as they were. A sub-agent wrote the code; the agent checked it and
   found, through it, that the card gave the commit date of Rust 1.101.0
   instead of its release date, and corrected it. → decisions 5 and 6
6. **Cutting the Dependabot card.** The agent described four
   capacities and three untried uncertainties, without proposing a cut.
   The user chose to try the first two uncertainties together and
   judged the third, hidden instructions, a non-problem since nothing is
   merged by the agent. The agent named three ways the risk goes around
   the merge; the user asked for advice, and the agent proposed the two
   rules and a five-step path, with the spike first; the user accepted.
   → decisions 7 and 8
7. **Connecting GitHub.** The agent stopped when the cloud setup said
   GitHub was not connected. The user asked whether access could be
   limited to public repositories; the agent read the documentation and
   advised the browser connection with the App on this repository only,
   and explained the steps; the user did it. → decision 9
8. **The run by hand.** The agent created the task, ran it once and
   attached the trigger. The checks and the build passed; the browser
   tests passed only with the Chromium already in the environment; the
   session acts with the user's administrator permissions, which the
   rules on `main` let bypass them. Three questions came up and are in
   the card. → decision 10, open points

## Outcome

- "Next" ordered by the user's priorities (`2bd5a41`).
- The Rust check: card taken into work (`31934ce`), questions answered
  and acceptance tests agreed (`8b04e71`), the check in
  `scripts/version-check/` with its tests (`31d771b`), card closed
  (`cf538e4`).
- The Dependabot card cut to a spike, four new cards in the backlog
  (`36a0c05`); the documentation read and the run by hand recorded
  (`c32f886`); the plan brought up to date (`b6963f3`).
- Outside the repository: a cloud scheduled task,
  `trig_01MR3QumkDUxesqY8BQHaTrZ`
  (https://claude.ai/code/routines/trig_01MR3QumkDUxesqY8BQHaTrZ), with
  a GitHub trigger on pull requests opened by `dependabot[bot]` on
  `main`; the Claude GitHub App installed by the user on this repository
  only.

## Open points

- Ten commits are on the local `main`, not pushed; the check on Rust
  runs on GitHub only after a push.
- The three questions the run by hand raised, in the Dependabot card:
  Rustfmt and Clippy as components of `rust-toolchain.toml`, the
  Chromium for the browser tests in the cloud, and the administrator's
  bypass of the rules on `main`.

## Next steps

Actions that came out of this session; when they are done is up to the
plan. All are carried by the card
[automate-dependabot-updates](../cards/automate-dependabot-updates.md).

1. After Dependabot's round of Sunday 2027-01-03: list the runs of the
   task `trig_01MR3QumkDUxesqY8BQHaTrZ`, read the log of the one started
   by the pull request, and check the comment on that pull request. If
   no run appears, check the task itself, since a fire refused before
   it starts leaves no run.
2. Write the spike's finding in the card: whether the trigger works,
   the environment, the permissions.
3. Answer with the user the three questions that came up.
4. Close the spike: disable the task; the GitHub trigger comes off only
   from the task's page on claude.ai, by the user, if it is not kept
   for the next cards.
5. Then the plan's "Next", starting with the cards cut from the
   automation:
   [group-dependabot-version-updates](../cards/group-dependabot-version-updates.md),
   [comment-the-risk-of-dependabot-updates](../cards/comment-the-risk-of-dependabot-updates.md),
   [make-the-mechanical-changes-of-dependabot-updates](../cards/make-the-mechanical-changes-of-dependabot-updates.md),
   [turn-complex-dependabot-updates-into-issues](../cards/turn-complex-dependabot-updates-into-issues.md).
