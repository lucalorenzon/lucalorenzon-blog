# Session 2026-12-08 — Audit the Rust dependencies every day

**Participants:** the user (author); the agent (Claude Opus 5.5), with a
sub-agent Claude Sonnet 5.5 (the daily audit script, its tests, the
job in `daily.yml`, `.cargo/audit.toml` and the documentation).
**Goal:** check the pipeline after the user's push and close
[audit-rust-dependencies-in-the-pipeline](../cards/audit-rust-dependencies-in-the-pipeline.md);
then audit the Rust dependencies every day, card
[audit-rust-dependencies-every-day](../cards/audit-rust-dependencies-every-day.md).
Technical details and reasons are in the cards. The session ran from
the evening of 2026-12-08 into 2026-12-09.

## Decisions

Roles as in MADR: *decision-makers* decided, *consulted* gave input,
*informed* were told afterwards.

| # | Decision | Decision-makers | Consulted | Informed |
|---|---|---|---|---|
| 1 | Close the card on auditing in the pipeline, once its build on `main` passed | agent | user | — |
| 2 | Take the daily audit as the next card | user | agent | — |
| 3 | The daily check runs `cargo audit` alone; `cargo deny`'s warnings stay in the build's log | user | agent | — |
| 4 | A script of its own, apart from `version-check`: the check complements Dependabot | user | agent | — |
| 5 | A pull request where an allowed update corrects a finding, an issue otherwise | user | agent | — |
| 6 | Cut the card: issues now, pull requests in a card of their own | user | agent | — |
| 7 | Until pull requests exist, every finding opens an issue | user | agent | — |
| 8 | One issue per RustSec advisory, updated with the versions; per crate and version for a withdrawn version | user | agent | — |
| 9 | A closed issue whose finding is still reported is reopened: accepting means the list to ignore | user | agent | — |
| 10 | A finding that disappears closes its issue with the reason as a comment, deduced as the agent proposed | user | agent | — |
| 11 | A withdrawn version is not kept: its issue is reopened every day | user | agent | — |
| 12 | Label `rust-audit`, a Python script, `cargo audit` fetched by the build's script | agent | user | — |
| 13 | The eleven acceptance tests | user | agent | — |
| 14 | The issues' marker, the closing state and the option `--print-audit` | sub-agent | — | agent, user |
| 15 | The first run opens issues for the three withdrawn serde crates, as a test on a real case; acceptance tests 1 and 11 changed | user | agent | — |
| 16 | Start the daily workflow by hand after the user's push | user | agent | — |

## Discussion

1. **The pipeline after the push.** The user asked to check it. The
   agent watched the build of `f6ed465`: every job passed, the audit
   step logged the warning on `paste` and passed `cargo deny`, and the
   snapshot was kept. `git fetch` over SSH could not resolve GitHub
   from the agent's sandbox; the agent stopped and reported it, the
   user pulled by hand, and from then on the agent compared the remote
   `main` through GitHub's programming interface before each commit.
   → decision 1
2. **Which tools run every day.** The agent noted that what `cargo
   deny` checks changes only with a push, which the build already
   checks, while its warnings would then reach the user by no issue.
   The user chose `cargo audit` alone and confirmed that a crate's
   version enters only through the build. → decision 3
3. **Issues or pull requests.** Asked where the issues' code lives,
   the user chose a script of its own and proposed pull requests, as
   Dependabot opens. The agent laid out what a pull request needs: a
   correction `Cargo.toml` allows, a token other than the workflow's
   for the build to run, and the right to write the repository's
   content. The user kept issues for what has no correction, and,
   when the agent pointed out the two mechanisms shared no question,
   cut the card. → decisions 4, 5, 6, 7
4. **The issues' life.** The agent asked, one at a time, what makes
   two findings the same, what a closed issue means, and what happens
   when a finding disappears; it checked that `cargo audit` cannot
   ignore a withdrawn version by itself. The user answered each.
   → decisions 8, 9, 10, 11
5. **Acceptance tests and code.** The agent proposed eleven tests and
   three choices; the user accepted them. The sub-agent wrote the
   code, passed every check of the pipeline and of the user's editor,
   and ran the check read-only. → decisions 12, 13, 14
6. **serde withdrawn.** The read-only run found `serde`, `serde_core`
   and `serde_derive` 1.0.229 withdrawn on 2026-12-08, after the
   build of that afternoon. The user asked why and whether a new
   version existed; the agent found 1.0.230 and, in serde's issues, a
   reason with no security bearing, and noted that three crates make
   three issues and that Dependabot will probably propose the update.
   The user chose to let the first run open the three issues.
   → decision 15
7. **The first run.** After the user's push, the agent started the
   daily workflow by hand: it opened issues 48 to 51, and a read-only
   run after it found nothing to do. → decision 16

## Outcome

- The card on auditing in the pipeline closed (`c817244`).
- The daily audit card taken into work, answered, cut, given its
  acceptance tests and two of them changed (`6baa085`, `6c982cc`,
  `7f4385d`, `d1bb5a7`, `a863397`); a new card for pull requests:
  [open-pull-requests-for-rust-advisories](../cards/open-pull-requests-for-rust-advisories.md).
- The daily audit: `scripts/rust-audit/`, `.cargo/audit.toml`,
  `scripts/audit-dependencies.sh --print-audit`, the job in
  `daily.yml`, `README.md` and `CLAUDE.md` (`7ddc1f0`).
- The daily audit card closed, every acceptance test passed
  (`a62de14`).

## Open points

- `serde`, `serde_core` and `serde_derive` 1.0.229, issues 49 to 51,
  wait for their update to 1.0.230, probably from Dependabot's weekly
  run, with the requirement in `Cargo.toml` raised; no card carries
  it.
- `paste`, issue 48, has no correction: whether to accept it in
  `.cargo/audit.toml` is the user's call.

## Next steps

Actions that came out of this session; when they are done is up to the
plan.

- Pull requests for the findings an allowed update corrects: card
  [open-pull-requests-for-rust-advisories](../cards/open-pull-requests-for-rust-advisories.md).
- Watch the versions of `cargo audit` and `cargo deny`: card
  [watch-the-audit-tools-versions](../cards/watch-the-audit-tools-versions.md).
- `npm audit` for the browser tests' dependencies: card
  [audit-the-browser-tests-dependencies](../cards/audit-the-browser-tests-dependencies.md).
