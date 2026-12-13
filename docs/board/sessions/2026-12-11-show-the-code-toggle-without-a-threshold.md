# Session 2026-12-11 — show the code toggle without a threshold

**Participants:** the user (author); the agent (Claude Opus 5.5), with
two sub-agents: one on Claude Sonnet 5.5 (wrote the code and the tests
in three rounds, ran the checks, the checks by hand in Firefox and
WebKit and the screenshots), one on Claude Haiku 5.5 (ran the checks
again before the commit). The session ran from 2026-12-09 to
2026-12-13; its conversation was cleared on 2026-12-11, and the agent
resumed from this minute, still a draft then, and from the card.
**Goal:** make the code blocks' wrap toggle independent of the
articles, the first part of the card
[separate-the-stylesheet-from-the-articles](../cards/separate-the-stylesheet-from-the-articles.md).
Technical details and reasons are in the card.

## Decisions

Roles as in MADR: *decision-makers* decided, *consulted* gave input,
*informed* were told afterwards.

| # | Decision | Decision-makers | Consulted | Informed |
|---|---|---|---|---|
| 1 | The card keeps only the code toggle; the tables' threshold, and the indents with the record viewer's sizes, go to two new cards | user | agent | — |
| 2 | The question on the screen reader check goes to the existing card on that check, not to a new card | agent | — | user |
| 3 | What existed only for the computed threshold goes: the two cases at the limit and their test, `geometricPrecision`, the code font page tool; the card on macOS is closed as superseded | user | agent | — |
| 4 | Where the scroll-state query is not supported, the toggle shows on every block | user | agent | — |
| 5 | The fallback is checked once by hand; an automatic test goes to a backlog card | user | agent | — |
| 6 | The toggle shows always, on every block, with no query | user | agent | — |
| 7 | The toggle sits inside the block at its top left, as before, not as a tab outside it | user | agent | — |
| 8 | The backlog card of decision 5 is closed as superseded | user | agent | — |
| 9 | Acceptance test 5 says the layout shift at load is the same as before, no longer zero | user | agent | — |
| 10 | The screenshots are approved, and the code is committed | user | agent | — |
| 11 | The code page's section "A block that always fits" says, in the author's words, why the toggle shows on a block that fits; the agent translated the user's Italian text, reading "searching for the use of scripts" as "avoiding scripts" | user | agent | — |
| 12 | The date of the note in `ADR-001` is corrected from 2026-12-10 to 2026-12-11, the day of the decision it describes | agent | — | user |
| 13 | No ticket is filed in `ll-dev-setup` on the slow board check: a card already carries it | user | — | — |
| 14 | The session closes, leaving open the card on the web font's shift and the record of the separation of software and data | user | — | — |

## Discussion

1. **The cut.** The agent proposed keeping in the card only the part
   already decided, the code toggle, and sending the rest to new cards;
   the user agreed. The agent then put the screen reader question in
   the existing card instead of a new one, and said so. → decisions 1, 2
2. **What the threshold leaves behind.** The agent pointed out that
   Hack's measure, the two cases at the limit and their test only
   served the threshold; the user answered that what is no longer
   needed goes, and confirmed the agent's longer list. The user
   wondered whether such measures could make sense in the build of the
   GitHub Pages; it was left for later. → decision 3
3. **Browsers without the query.** The user asked why Firefox would
   never show the toggle. The agent checked that Firefox and WebKit
   lack the query, pointed out that this hits every iPhone, and
   proposed showing the toggle everywhere the query is missing; the
   user agreed, and accepted a check by hand plus a backlog card.
   → decisions 4, 5
4. **The shift at load.** After the first implementation the agent
   reported a shift of the page at load and attributed it to the
   toggle, appearing a frame late, and proposed a tab in the margin
   above the block. The user asked why hide the toggle at all if the
   space is there; the agent recalled the two reasons for hiding it
   (space, noise) and leaned towards showing it always; the user
   decided so. → decisions 6, 8
5. **The tab.** The user saw the tab's screenshots and found it ugly,
   distracting and unclear. The agent gave three familiar
   alternatives and preferred going back to the query; the user chose
   the look from before, always shown. → decision 7
6. **The agent's wrong measure.** The sub-agent found that the shift
   at load is the same before the change: it comes from the web font,
   not from the toggle. The agent had compared with a "before" it had
   not measured. It said so, corrected the card and reworded
   acceptance test 5, which the user accepted when the session
   resumed. → decision 9
7. **The board check.** `~/.local/bin/card.sh check` takes about a
   minute and a half with 184 cards, a time that grows with the square
   of their number. The agent offered to file a ticket in
   `ll-dev-setup`; when asked again, the user answered that a card
   there already exists (`make-the-board-check-fast-on-large-boards`). → decision 13
8. **The code page's text.** After the user approved the screenshots,
   the agent showed the section that was no longer true and the reason
   recorded in the card, without proposing a text. The user wrote the
   paragraph in Italian; the agent translated it, flagged a word it had
   read as its opposite, and the user confirmed the reading.
   → decisions 10, 11
9. **The commit.** The agent proposed the checks again, a commit for
   the code and one for closing the card; the user agreed. The agent
   found the note in `ADR-001` dated the day before the decision it
   describes, corrected it and said so. → decision 12
10. **The close.** To the agent's question on the board check, the
    user answered with a "commit" the agent could not place, since
    everything but the minute was committed; asked which of two
    readings was meant, the user said the card in `ll-dev-setup`
    exists and asked to close the session. → decisions 13, 14

## Outcome

- Card taken into work and cut, two new cards in the backlog
  (`29485d7`).
- Acceptance tests agreed, backlog card for the automatic test
  (`3da06bf`).
- Toggle shown always, inside the block; the backlog card closed as
  superseded (`3fb419a`).
- The toggle shown on every block, the clean-up of what served only
  the threshold, the code page's new text, the note in `ADR-001` and
  the card on macOS closed as superseded (`2f6c800`). Before the
  commit every check passed, by the Haiku sub-agent's report: 442 unit
  tests, 331 browser tests passed and 1 skipped, which the report did
  not name.
- The card closed, with its recap and cautions, and the plan updated
  (`56ad58a`).

## Open points

- A card on the shift at load caused by the web font (a Cumulative
  Layout Shift of about 0.05 on a phone): offered, not answered. The
  shift is recorded in the card's cautions.
- From the session before, still unanswered: recording the separation
  of software and data with the `adr` skill.

## Next steps

Actions that came out of this session; when they are done is up to the
plan.

- Take the tables' threshold out of the stylesheet:
  [take-the-tables-threshold-out-of-the-stylesheet](../cards/take-the-tables-threshold-out-of-the-stylesheet.md).
- Take the indents and the viewer's sizes out of the stylesheet:
  [take-the-code-indents-and-viewer-sizes-out-of-the-stylesheet](../cards/take-the-code-indents-and-viewer-sizes-out-of-the-stylesheet.md).
- Then resume the pages workflow:
  [publish-new-articles-by-themselves](../cards/publish-new-articles-by-themselves.md).
