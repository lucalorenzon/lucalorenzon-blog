# Session 2026-12-09 — Update serde, and separate the software from the data

**Participants:** the user (author); the agent (Claude Opus 5.5), with a
sub-agent Claude Haiku 5.5 (ran the pipeline's checks locally after the
update of serde).
**Goal:** start again from the plan; close the findings of the daily
audit, card
[update-serde-past-the-withdrawn-version](../cards/update-serde-past-the-withdrawn-version.md);
then take into work the card
[publish-new-articles-by-themselves](../cards/publish-new-articles-by-themselves.md),
which was cut, giving
[separate-the-stylesheet-from-the-articles](../cards/separate-the-stylesheet-from-the-articles.md).
Technical details and reasons are in the cards.

## Decisions

Roles as in MADR: *decision-makers* decided, *consulted* gave input,
*informed* were told afterwards.

| # | Decision | Decision-makers | Consulted | Informed |
|---|---|---|---|---|
| 1 | Close the serde issues by updating serde, not by closing them by hand | user | agent | — |
| 2 | Raise the requirement in `Cargo.toml` to 1.0.230 as well as the lock file | agent | — | user |
| 3 | Leave the `paste` issue open with a comment, not accepted in `.cargo/audit.toml` | user | agent | — |
| 4 | The text of the comment on the `paste` issue | user | agent | — |
| 5 | Push, then start the daily audit by hand to close the issues | user | agent | — |
| 6 | Take the automatic publication into work | user | agent | — |
| 7 | This repository becomes the generator's: its build packages the generator with each version; a separate workflow runs the package on the articles to make the GitHub Pages; the snapshot goes | user | agent | — |
| 8 | An output or a browser test goes to the pages workflow if it depends on the articles, otherwise it stays in this repository's build | user | agent | — |
| 9 | The code's wrap toggle follows the scroll state, as a progressive enhancement, and its generated classes leave the stylesheet's list | user | agent | — |
| 10 | Cut the stylesheet out into a card of its own; the publication card waits in work for it | user | agent | — |

## Discussion

1. **The audit's findings.** The user asked to close the four open
   issues. The agent pointed out that the daily audit reopens an
   issue closed by hand while its finding is still in `Cargo.lock`,
   and proposed updating serde, already at 1.0.230, and accepting
   `paste` with a reason. The user agreed to the update but preferred
   a comment on the `paste` issue, left open; the agent drafted it and
   the user approved it. After the push the agent started the daily
   audit by hand: it closed issues 49 to 51 as corrected, the first
   time it closed an issue by itself. → decisions 1 to 5
2. **How to publish a released version.** The agent found that a
   workflow on `main` cannot run the build of an earlier tag, so the
   version online today could never republish itself, and asked which
   part of the card to make work first. The user answered with a
   different shape: the build of the software and the build of the
   GitHub Pages are two things, today mixed through the snapshot. The
   user asked whether Codespaces prebuilds could help; the agent
   answered that they prepare a development environment and produce
   nothing a workflow can publish, and that the version's Release is
   the place for the package. → decision 7
3. **What goes into the package.** The agent listed what the
   generation uses besides the program. The user set the rule by the
   articles, for outputs and browser tests alike; applying it, the
   agent found the content dates mixed (to split) and the class list
   for Tailwind dependent on the articles. → decision 8
4. **Why the stylesheet depends on the articles.** The user questioned
   it, and reasoned that a longer line should need the wrap as a
   shorter one did. The agent explained that each block carries its
   own threshold, compared with a box that changes with the screen,
   and that the code font has a fixed advance. The user then asked how
   the matter is handled elsewhere and whether it defeats Tailwind's
   optimisation; the agent described the usual answers (no toggle, a
   small script, the scroll-state query) and said the cost is the
   dependence on data rather than the size. The user chose the scroll
   state. → decision 9
5. **The cut.** The agent named what decision 9 does not settle: the
   toggle hiding once checked (with its fix), the indent classes, the
   tables, whose threshold is about readability and would loop on the
   scroll state, and the screen reader check in Firefox. The user
   judged there was enough to cut the card. → decision 10

## Outcome

- serde, serde_core and serde_derive updated to 1.0.230 (`1da8ca5`);
  the pipeline passed on `main`, and the daily audit closed issues 49
  to 51. The card closed, with the plan updated (`0829ae5`).
- A comment on issue 48, `paste`, which stays open.
- The publication card in work with the user's answers, the stylesheet
  card opened in the backlog, and the plan's Now updated (`6cd24e9`).

## Open points

- The tables' threshold, the indents and the record viewer's classes:
  how they leave the stylesheet's list.
- Which articles this repository's build uses for its browser tests,
  once the articles belong to the pages workflow.
- What the package holds and in what form, and whether the inherited
  acceptance tests of the publication still hold.
- The agent proposed recording the separation of software and data as
  an architectural decision with the `adr` skill, once the package's
  shape is clearer; the user has not answered.
- `paste`, issue 48, until Leptos drops it.

## Next steps

Actions that came out of this session; when they are done is up to the
plan.

- Make the stylesheet independent of the articles, starting from the
  tables: card
  [separate-the-stylesheet-from-the-articles](../cards/separate-the-stylesheet-from-the-articles.md).
- Then resume the pages workflow: card
  [publish-new-articles-by-themselves](../cards/publish-new-articles-by-themselves.md).
