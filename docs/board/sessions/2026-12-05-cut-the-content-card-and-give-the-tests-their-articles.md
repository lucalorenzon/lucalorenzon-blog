# Session 2026-12-05 — cut the content card and give the tests their articles

**Participants:** the user (author); the agent (Claude Opus 5.5), with a
sub-agent on Claude Sonnet 5.5 (wrote the unit tests' own articles, then
one correction asked in review) and a sub-agent that read GitHub's
documentation on artifacts (its model was not shown).
**Goal:** go on with the card
[take the site's content from several repositories](../cards/take-content-from-several-repositories.md),
for the articles: answer what the last session left open, revise the
acceptance tests, cut the card and do the part cut first. Technical
details and reasons are in the cards. The session began on 2026-12-04
and ended on 2026-12-05.

## Decisions

Roles as in MADR: *decision-makers* decided, *consulted* gave input,
*informed* were told afterwards.

| # | Decision | Decision-makers | Consulted | Informed |
|---|---|---|---|---|
| 1 | After a failed automatic publication nothing is published, the site online stays, and GitHub's email tells the user | user | agent | — |
| 2 | The scheduled workflow stops after the third failure on the same state of the articles; the user restarts it by hand from the Actions tab | user | agent | — |
| 3 | Only the workflow needs to know the count of failures | user | agent | — |
| 4 | The count is kept as one artifact per attempt, named after the site's version and the articles' commit, kept 90 days | user | agent | — |
| 5 | Acceptance tests 6, 7 and 9 rewritten for the latest state and the automatic publication; tests 11 and 12 added for failures | user | agent | — |
| 6 | The unit tests' own articles are done first | user | agent | — |
| 7 | The content card keeps the way to the public repository and the test articles; the build that fetches the articles and their automatic publication go to two new cards | user | agent | — |
| 8 | The checks on the real articles' content go into the build with the existing card on the pages' text, which comes before the articles leave and moves to Now | user | agent | — |
| 9 | The test articles live in memory, composed from predefined components mixed together | user | agent | — |
| 10 | Acceptance tests 13 to 18 for the test articles | user | agent | — |
| 11 | Test 13 also spares the sitemap's test of the repository's Markdown files, missed when it was agreed | agent | — | user |
| 12 | The check of the code block looks for the component, not only its text | agent | — | user |
| 13 | The sitemap's test on the pages' source files no longer looks at the articles | user | agent, sub-agent | — |
| 14 | The unpushed commit in `ll-dev-setup` is pushed by the user, in that repository | user | agent | — |

## Discussion

1. **A failed publication.** The agent named the risk that, with
   nothing recorded, the scheduled workflow would fail again every few
   minutes. The user cared only that nothing is published after a
   failure; the agent named that GitHub sends one email per failed run,
   and the user set a stop after three failures. The agent named that a
   passing cause would then block a valid article; the user chose to
   restart by hand. → decisions 1, 2
2. **Where the count lives.** The agent named that the Release records
   only what is online; the user said only the workflow needs the
   count. The agent proposed artifacts or a hidden counter in the
   Release, preferring the first; the user chose it and asked to check
   the details, which the agent did in the documentation and on this
   repository's artifacts. → decisions 3, 4
3. **The acceptance tests.** The agent proposed the rewritten and new
   tests from the answers given; the user accepted them. → decision 5
4. **The cut.** The agent showed the card's three blocks and that the
   build fetching the articles alone touches four parts in different
   ways; the user chose the test articles first. The agent read the cut
   rule as keeping that part in the card, unlike the day before, and
   the user confirmed. → decisions 6, 7
5. **The tests that check the content.** Reading the tests, the agent
   found that three check the real articles rather than using them as
   material, and that HTML in the Markdown is checked only there; the
   user sent those checks into the build with the existing card. The
   agent read the consequence on the order and the user confirmed. →
   decision 8
6. **Where the test articles live.** The agent named that Markdown files
   under `content/` or `src/` would break the sitemap's test. The user
   chose memory and added fictitious articles with mixed components;
   the agent asked whether that meant the browser tests' net, and,
   after a recap the user asked for, the user said the unit tests. The
   agent proposed tests 13 to 18 and the user accepted them. →
   decisions 9, 10
7. **Development and review.** Before the brief, the agent found its own
   miss in test 13 and corrected it. The sub-agent wrote the work; the
   agent ran every check again, found the site identical byte for byte,
   had the code block's check strengthened, and raised the sub-agent's
   change to the sitemap's source test, which the user accepted with
   the commit. → decisions 11, 12, 13
8. **Before the minute.** The agent offered to push the commit left in
   `ll-dev-setup`; the user will do it there. → decision 14

## Outcome

- The content card: answers on failures and their count (`3857966`,
  `efbfc0b`), the acceptance tests revised (`97abfe5`), the cut
  (`6a77642`), the content checks sent into the build (`37a3b94`), the
  test articles' tests agreed and corrected (`1496463`, `eb3ee47`).
- Two new cards in the backlog,
  [fetch the articles in the build](../cards/fetch-the-articles-in-the-build.md)
  and
  [publish new articles by themselves](../cards/publish-new-articles-by-themselves.md)
  (`6a77642`); a note in the card
  [check the pages' text in the build](../cards/check-page-bodies-in-the-build.md)
  (`37a3b94`).
- The unit tests' own articles, written by the sub-agent and reviewed
  by the agent (`1300a51`).
- The plan (`975427e`, `0b207a6`, `0f0ee30`).
- Another session, working in parallel on the robots list and the
  screen reader's scripts, committed on top of this session's commits
  and pushed them with its own.

## Open points

- Acceptance tests 1 and 3 of the content card wait for real events in
  the private repository: a changed or removed file in `published/`,
  and a push that does not touch it.
- The content card's question on who cleans a source of personal data
  before it is published has no answer yet.

## Next steps

Actions that came out of this session; when they are done is up to the
plan.

- The checks of the pages' text in the build, translated into the
  current format and cut first: card
  [check the pages' text in the build](../cards/check-page-bodies-in-the-build.md).
- The build that fetches the articles: card
  [fetch the articles in the build](../cards/fetch-the-articles-in-the-build.md).
- The automatic publication of new articles: card
  [publish new articles by themselves](../cards/publish-new-articles-by-themselves.md).
- The two real events, then the close: card
  [take the site's content from several repositories](../cards/take-content-from-several-repositories.md).
