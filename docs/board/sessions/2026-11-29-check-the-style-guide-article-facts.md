# Session 2026-11-29 — Check the facts of the style guide article

**Participants:** the user (author); the agent (Claude Opus 5.5), with
three web-fetch sub-agents (their model not reported), which read a
page on the last responsible moment and tried James Coplien's essay on
unit tests.
**Goal:** check against the records the author's account of the browser
tests' growth in the draft of the style guide article, card
[write an article on the style guide](../cards/write-an-article-on-the-style-guide.md).
The session ran from 2026-11-29 to 2026-12-01. Technical details, facts
and sources are in the card and in its
[research note](../../research/who-tests-the-code.md).

## Decisions

Roles as in MADR: *decision-makers* decided, *consulted* gave input,
*informed* were told afterwards.

| # | Decision | Decision-makers | Consulted | Informed |
|---|---|---|---|---|
| 1 | The tests' delay is not told as the last responsible moment: it was a deliberate choice to protect the focus of the work in progress, then a decision taken shortly after | user | agent | — |
| 2 | The author's labels of "procedi" are not checked against the records; the facts the draft states are | user | agent | — |
| 3 | Coplien's source to cite is his talk at GOTO 2017, not the page that reports it | agent | — | user |
| 4 | "Spec driven development" means writing all the specifications first and letting the agent work; no contradiction with the site's method; the subject is left to another article | user | agent | — |
| 5 | The card's count of the cards between the SEO check and the tests is corrected, eight with their reasons, by amending the local commit | user | agent | — |
| 6 | The comparison of acceptance tests and browser tests stays in the conversation, not in the card | user | agent | — |
| 7 | The sources on who tests the code are kept in a research note in the repository, linked from the card | user | agent | — |
| 8 | The repository map lists the new folder `docs/research/` | agent | — | user |

## Discussion

1. **Resuming.** The agent proposed to check the author's labels of the
   chronology, as the previous minute planned, and noted a possible
   tension in the label of 3 and 4 November. The user explained it: the
   missing rule had not been thought of, but the tests going off the
   rails was known. → decision 2
2. **The last responsible moment.** The user withdrew the phrase used in
   the previous session, agreeing with Coplien's criticism of it, and
   brought a page by Ian Vellosa. The agent read it: it cites Coplien's
   talk without quoting his words on the term. The user then set out
   the facts as the author sees them, including that not raising the
   tests at once was premeditated; the agent named the tension with
   "not a strategic deferral" and proposed reading it as a deferral of
   the subject, not of the decision. → decisions 1, 3
3. **Whether the check is worth it.** The user said that reconstructing
   facts afterwards builds a story whose meaning depends on the reader,
   and asked the agent's advice. The agent advised dropping the labels,
   an interpretation the records cannot confirm, and checking only the
   stated facts. → decision 2
4. **Spec driven development.** The agent saw a possible contradiction
   with the project's own acceptance tests; the user explained the
   meaning intended, and the agent agreed there was none, suggesting
   half a sentence in the article if the phrase is used. → decision 4
5. **The facts.** The agent checked them in git, the cards, the minutes
   and the author's rules: the heading limit, the design system card's
   day, the skill on tests of the time, the day between the SEO check
   and the tests, and the card of 5 November in which the user had
   named the tests' tie to the articles. The user asked whether the
   cards in between were on the same subject; the agent found its own
   count wrong (seven, counting a publication as a card) and the
   reasons missing, and brought the fix. On line 32 of the draft, the
   agent narrowed its earlier remark to a matter of wording. → decision 5
6. **The FitNesse-shaped table.** The user remembered a rule producing
   tables per test; the agent found it is the browser tests' README of
   2026-11-09, a project rule and not a skill. Asked what applying the
   skill `acceptance-tests` would have changed, the agent judged the
   growth smaller and visible earlier, but not gone: the light theme
   doubled every table at once, and the sum across cards needed a
   single list. → decision 6
7. **Who tests the code.** The user asked for old papers on testing by a
   separate team, then for a documented account of the move to
   test-driven development, then for a check on Coplien. The agent
   searched and reported, marking what was cited from memory and what
   was read only second hand; Coplien's essay could not be read because
   its site did not resolve. → decision 7
8. **Another session.** During this one, another session on the same
   repository pushed the ten local commits of the earlier sessions,
   rewritten with new identifiers, with its own on a security policy and
   code scanning; nothing of it touched the article. The agent reported
   it.

## Outcome

- The card records the facts checked, the user's account of the tests'
  delay, the meaning of the second "procedi", the answer on spec driven
  development and the answer on the labels (`1dfd631`).
- A research note on who tests the code, with its sources, linked from
  the card; the repository map lists its folder (`a0eb303`).
- The two drafts, `content/articles/a-style-guide-guardrail.md` and
  `content/articles/why-this-personal-blog.md`, stay uncommitted.
- No push: the session's commits stay local.

## Open points

- What Coplien says in his talk at GOTO 2017 and in "Why Most Unit
  Testing is Waste": both known only second hand.
- Whether the claim on the interface between people and machines holds:
  a question in the card, not touched in this session.

## Next steps

Actions that came out of this session; when they are done is up to the
plan.

- The author revises the passages of the draft the check touched and
  writes the section on the debate; then the agent reviews, corrects
  and translates the draft: card
  [write an article on the style guide](../cards/write-an-article-on-the-style-guide.md).
