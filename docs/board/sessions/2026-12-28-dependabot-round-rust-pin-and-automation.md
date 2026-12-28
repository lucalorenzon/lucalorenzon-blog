# Session 2026-12-28 — Dependabot's round, the pin of Rust and the automation of updates

**Participants:** the user (author); the agent (Claude Opus 5.5), with
sub-agents Claude Haiku 5.5 (ran the build, the unit tests, the browser
tests and the other local checks, and built the reference site before
the change of code) and Claude Sonnet 5.5 (wrote the change to
`FromStr`).
**Goal:** follow Dependabot's pull requests of 2026-12-27, card
[update-the-versions-dependabot-moved-on-2026-12-27](../cards/update-the-versions-dependabot-moved-on-2026-12-27.md),
and design an automation for the next rounds, card
[automate-dependabot-updates](../cards/automate-dependabot-updates.md).
The session started on 2026-12-27 and ended on 2026-12-28. Technical
details and reasons are in the cards.

## Decisions

Roles as in MADR: *decision-makers* decided, *consulted* gave input,
*informed* were told afterwards.

| # | Decision | Decision-makers | Consulted | Informed |
|---|---|---|---|---|
| 1 | Close the card on serving the browser tests without Python before the round, since pull request #57 was already merged | user | agent | — |
| 2 | Merge the three pull requests of 2026-12-27 on GitHub and bring them in with a rebase, as in the earlier rounds | user | agent | — |
| 3 | Merge #63 and #62 with a merge commit, by mistake, instead of a squash; keep the two merge commits rather than rewrite `main` | agent | — | user |
| 4 | Put clippy's failure with Rust 1.101 in a card of its own instead of fixing it in the card of the round | user | agent | — |
| 5 | Implement `FromStr` in place of `TryFrom<&str>` on the four text types, so the code says it in the way most natural to Rust | user | agent | — |
| 6 | Call `X::from_str` everywhere, since Leptos's `view!` does not accept `parse::<X>()` in an attribute | sub-agent (Sonnet) | — | agent, user |
| 7 | The five acceptance tests of the change to `FromStr`, among them a site identical byte for byte before and after | user | agent | — |
| 8 | Pin Rust to `1.101`, without the patch number, after the change to `FromStr`; security updates and patch versions are always taken | user | agent | — |
| 9 | Measure in the daily workflow how far the pinned Rust is behind stable, in a card of its own | user | agent | — |
| 10 | What the automation of Dependabot's updates does, recorded in its card: a comment on the risk on every pull request, simple cases gathered in one pull request the user reads and merges, complex cases to a card, security updates at once and one by one, the whole suite run in the agent's environment with the pinned Rust | user | agent | — |
| 11 | A simple case is one the user can judge alone at a glance, with mechanical and simple changes only; a green suite is necessary, not enough | user | agent | — |

## Discussion

1. **The round of 2026-12-27.** The user asked to follow Dependabot's
   notifications. The agent proposed the steps of the earlier rounds,
   and the user asked first to close the card of #57. The agent merged
   #63 and #62 with a merge commit instead of a squash, said so, and
   merged #61 with a squash. → decisions 1, 2, 3
2. **Clippy with Rust 1.101.** The local checks found four errors of a
   new clippy rule; the pipeline passed only because it used an older
   Rust. The agent proposed a card of its own rather than a fix inside
   the round, and the user agreed. Asked whether fewer changes or
   natural Rust mattered more, the user chose natural Rust. The
   sub-agent found that one form of call fails inside `view!`. →
   decisions 4, 5, 6, 7
3. **The pin of Rust.** The user asked that the agent of the automation
   run with the Rust used on the machine of the user, and proposed the
   pin and a daily measure of the distance from stable. The agent
   pointed out that pinning 1.101 first would turn the pipeline red;
   the user set the order, and asked not to pin patch versions. →
   decisions 8, 9
4. **The automation.** The user asked for an agent that starts when
   Dependabot's notifications arrive. Question by question, the agent
   raised the risk of hidden instructions in third parties' release
   notes, the boundary between simple and complex cases, security
   updates, and where the suite runs; it also corrected one of its own
   claims (a Claude Code cloud scheduled task can be started by a
   GitHub event). The agent misread one answer as "a green suite makes
   a major jump simple"; the user corrected it. Proposals of the agent
   not yet agreed are kept apart in the card: Dependabot's groups, a
   summary that keeps facts taken by a script apart from the agent's
   judgement, a line of judgement when the updated tool is itself a
   check. → decisions 10, 11

## Outcome

- The card on serving the browser tests without Python closed
  (`126c5c5`).
- The round of 2026-12-27: #63 (`c295b89`), #62 (`f61118b`) and #61
  (`8e1bc54`) merged; `CLAUDE.md` says Lighthouse 13.9.1 (`c83f0f5`);
  card taken into work and closed (`837ad76`, `9033252`).
- Clippy's rule: card opened and taken into work (`90009d5`,
  `f3a966a`), the four types moved to `FromStr` (`0c6e8ba`), the card
  closed with its five acceptance tests passed (`0e5a085`).
- The pin of Rust: card taken into work with the daily check cut out
  (`5860256`), `rust-toolchain.toml` says `1.101` and the pipeline
  installed 1.101.0 and passed (`ce37c40`), card closed by the user
  (`6921053`).
- The automation's card and the daily check's card opened in the
  backlog (`f3a966a`, `5860256`); the plan brought up to date
  (`02b798e`).

## Open points

- In the automation: which model the agent uses; whether it also
  handles the pull requests of the daily Rust audit; how it writes the
  card of a complex case; and the agent's proposals not yet agreed.
- In the daily check of Rust: which distance from stable counts, and
  how a workflow opens a card.

## Next steps

Actions that came out of this session; when they are done is up to the
plan.

- Measure how far the pinned Rust is behind stable: card
  [watch-how-far-rust-is-behind-stable](../cards/watch-how-far-rust-is-behind-stable.md).
- Build the automation of Dependabot's updates, after cutting its
  card: card
  [automate-dependabot-updates](../cards/automate-dependabot-updates.md).
