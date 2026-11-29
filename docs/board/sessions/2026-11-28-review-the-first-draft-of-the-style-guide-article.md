# Session 2026-11-28 — Review the first draft of the style guide article

**Participants:** the user (author); the agent (Claude Opus 5.5), with
one web-fetch sub-agent (its model not reported), which read an
article on martinfowler.com and tried a LinkedIn post.
**Goal:** review the author's first Italian draft of the article on the
style guide, card
[write an article on the style guide](../cards/write-an-article-on-the-style-guide.md).
The session ran from 2026-11-28 into 2026-11-29. Technical details,
facts and reasons are in the card.

## Decisions

Roles as in MADR: *decision-makers* decided, *consulted* gave input,
*informed* were told afterwards.

| # | Decision | Decision-makers | Consulted | Informed |
|---|---|---|---|---|
| 1 | The author reworks the draft first; correction and translation come after | user | agent | — |
| 2 | The core of the article is keeping control of the agent; the tests are the proof | user | agent | — |
| 3 | The card's outline plans the material, it is not the thesis: no change of thesis to record | user | agent | — |
| 4 | That correction kept in the agent's own memory, outside the repository | agent | — | user |
| 5 | The parts of classical rhetoric as a guide for the rewriting | user | agent | — |
| 6 | No classification of the period's approvals from the transcripts | user | agent | — |
| 7 | The card records the session's material; the two drafts stay out of the commits | user | agent | — |
| 8 | The debate on tests and agents goes in the article, between time and effort and what the style guide is | user | agent | — |
| 9 | The first mistake is placed on 2026-11-02, as the agent read it from ADR-004 | user | agent | — |
| 10 | The author's labels of the chronology, five levels of "procedi", are checked against the records in the next session | user | — | agent |

## Discussion

1. **The first evaluation.** The user asked for an evaluation of the
   draft. The agent found the subject of the title arriving late, a
   repeated point (the risk of delegating, said three times), the
   chronology written by the agent filling half the text, and
   technical faults: no front matter, a broken link, a code block that
   would show Markdown as code. The user chose to rework it before
   any correction. → decision 1
2. **What the article argues.** At the user's request the agent laid the
   draft out in the parts of classical rhetoric and named a tension:
   two theses lived together, the style guide as a constraint on the
   agent and as the answer to the growth of the tests. The user chose
   the first, with the tests as its proof. → decisions 2, 5
3. **Who the constraint is for.** The agent noted that the user had
   agreed each step that added tests, so the constraint might be for
   the author too. The user answered that every decision is a
   compromise: some approvals were given while disagreeing in part, to
   keep the focus, and the tests were tackled at the last responsible
   moment; but some approvals were given without seeing every
   implication, or just to understand by seeing. Asked whether the
   tests would have multiplied without the agent, the user said no:
   writing them by hand, time and effort would have been the limit.
   → decision 2
4. **The card's outline.** The agent offered to record in the card a
   change of thesis, since the outline started from the tests. The user
   rejected it: starting from the tests fits the thesis, and the card
   helps to plan, it is not the thesis. The agent kept the correction
   in its own memory and said so. → decisions 3, 4
5. **The debate on tests and agents.** The user brought an article by
   Matteo Vaccari and a former colleague's reply on LinkedIn, and asked
   whether linking them was an association of ideas. The agent read the
   article (the post could not be read until the user pasted it), and
   judged the link real, with a place for it in the structure. The
   author placed it at the end of the session. → decision 8
6. **Facts of the tests' story.** The user asked what the 13 tests of
   2026-10-29 were, whether the breakpoints came after the screens, and
   the pipeline's times around 220 tests; the agent checked them in
   the commits, the minutes and the pipeline's logs. The user then
   called keeping the twelve widths after the breakpoints the first
   mistake; the agent disagreed, citing ADR-004, which kept the
   header's twelve widths and removed only the repetition of checks
   that do not depend on the width, starting on 2026-11-02. The draft
   takes up the first part, and by the end of the session it names the
   mistake on 2026-11-02. In the same check the agent found its own error, nine
   screens where there were ten, copied into the draft, and said so.
   → decision 9
7. **The meanings of "procedi".** The user found the passage on the
   meanings of the word ("go ahead") unconvincing. The agent said it
   came as a reaction rather than from the thesis, repeated in the
   abstract what the narration had told, and described one meaning
   more strongly than the user had. The user rewrote it in four levels
   and asked to classify the period's approvals by them; the agent
   proposed a plan from the transcripts, saying the levels would be
   its own inference. The user dropped it, since the degree of
   agreement is not in the records. → decision 6
8. **Data on Google's AI Mode.** The user asked for data on the use of
   Google's AI Mode against ordinary search over time. The agent found
   only independent estimates for desktop in the United States
   (0.01% in May 2025 to 0.16% in March 2026) and Google's own figures
   (over one billion monthly users in May 2026), from search summaries
   without opening the sources. The purpose was not said. → open point
9. **Closing.** The agent offered, before the minute, to record the
   session in the card and to commit the drafts; the user took the
   first and left the drafts out. → decision 7
10. **The draft at the end of the session.** While reading the card
    and the minute, the user reported answers already in the draft:
    the first mistake named explicitly, on 2026-11-02; the meanings of
    "procedi" grown to five levels, with the moments of the chronology
    labelled from memory, to be checked against the records; the part
    on time and effort widened to the interface between people and
    machines, a claim the author wants to verify; and the place of the
    debate, between time and effort and what the style guide is. The
    agent read the saved draft and recorded them in the card.
    → decisions 8, 9, 10

## Outcome

- The card records the angle, the structure, the facts checked and the
  debate, and the questions that came up, one answered and two open
  (`024b0a0`).
- The agent's memory holds the correction of decision 3, outside the
  repository.
- The two drafts, `content/articles/a-style-guide-guardrail.md` and
  `content/articles/why-this-personal-blog.md`, stay uncommitted, as
  the user chose.
- No push: the session's commits stay local.

## Open points

- Whether the author's labels of the chronology match the records: a
  question in the card.
- Whether the claim on the interface between people and machines
  holds: a question in the card.
- What the data on Google's AI Mode are for; they come from search
  summaries and are to be checked at their sources before any use.

## Next steps

Actions that came out of this session; when they are done is up to the
plan.

- Check the author's labels of the chronology against the minutes,
  the cards and the transcripts; then the author writes the section on
  the debate, and the agent reviews the draft, corrects it and
  translates it: card
  [write an article on the style guide](../cards/write-an-article-on-the-style-guide.md).
- Give priority soon to where the content lives, so that drafts need
  not sit uncommitted in the repository (said by the user at the end of
  the session; both cards are needed): cards
  [find the articles in the content folder](../cards/find-articles-in-content-folder.md)
  and
  [take the content from several repositories](../cards/take-content-from-several-repositories.md).
