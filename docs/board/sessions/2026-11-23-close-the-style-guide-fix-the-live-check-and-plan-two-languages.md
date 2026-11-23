# Session 2026-11-23 — Close the style guide, fix the live check, plan two languages

**Participants:** the user (author); the agent (Claude Opus 5.5), with no
sub-agents. The session started on 2026-11-22 and ended on 2026-11-23.
**Goal:** resume from the plan after version 0.12.0: close what it left,
fix the live check that stopped at that publication, then take up the
next card. The cards
[build a design system](../cards/build-a-design-system.md),
[fix the shell of the live check's sitemap step](../cards/fix-the-live-check-shell.md)
and [write an article on the style guide](../cards/write-an-article-on-the-style-guide.md)
hold the technical details and the reasons.

## Decisions

Roles as in MADR: *decision-makers* decided, *consulted* gave input,
*informed* were told afterwards.

| # | Decision | Decision-makers | Consulted | Informed |
|---|---|---|---|---|
| 1 | Resume from the plan: first close the design system card, then the live check's card | user | agent | — |
| 2 | The design system card is closed; the article is the work of its own card | user | agent | — |
| 3 | The closed card has no acceptance tests section: its condition for publishing, met, is stated in the recap; a caution on cases and articles is added | user | agent | — |
| 4 | The live check's step gets `shell: bash`, that step only | user | agent | — |
| 5 | The fix is proved by running the step in the job's image with Docker, before and after, run by the user | user | agent | — |
| 6 | The card is the fix's record, since the repository keeps no `docs/fixes/` folder | agent | — | user |
| 7 | The live check's card is closed; whether actionlint would have caught the error goes to the actionlint card | user | agent | — |
| 8 | Take the menu card; then, after the agent's account of what the site lacks for it, put it back and take the article on the style guide | user | agent | — |
| 9 | The menu card keeps its translation into the current format and the facts checked that day | agent | — | user |
| 10 | The author writes the article in Italian, in `content/articles/`; the agent corrects and translates it; then it is published | user | agent | — |
| 11 | The article card's claim that search engines reached the style guide since 2026-11-10 is corrected: the published site carries it only since 0.12.0 | user | — | agent |
| 12 | The agent prepares an outline before the author writes; the outline is recorded in the card | user | agent | — |
| 13 | The whole site is to be offered in English and Italian, gradually; the choice of 2026-11-01, English only, is judged a mistake | user | agent | — |
| 14 | The bilingual site is published only when its structure is complete; until then the published site is English only, and the style guide's article comes out in English first | user | agent | — |
| 15 | A switch keeps the second language out of the published build; whether a Cargo feature or a setting in `config/` is left to a spike | user | agent | — |
| 16 | Cards for the spike, the structure, the about, licence and not found pages, and each of the two existing articles; the curriculum and Italian voice cards revised; ADR-007 written | user | agent | — |
| 17 | The two-language cards go at the top of Next, after the article; the curriculum card moves there from Later | user | agent | — |
| 18 | The author's two article drafts in `content/articles/` stay out of every commit | user | — | agent |
| 19 | The session closes with this minute | user | — | agent |

## Discussion

1. **Where to start.** The user asked to resume from the plan. The agent
   found Now holding only finished work, the design system card still in
   work with all its pages done, and the live check's card first in
   Next; it proposed closing the one and taking the other. The user
   agreed. → decisions 1, 2
2. **Closing the design system card.** The card was in the earlier
   format; the agent translated it and named two choices for the user to
   confirm: no acceptance tests made up after the fact, and a sentence of
   its own in the cautions. The user accepted both. → decision 3
3. **The live check's shell.** The agent set out the ways out: drop
   `pipefail`, a shell for the step, or a default shell for the job. The
   user chose the step only. → decision 4
4. **How to prove the fix.** The agent found that its own machine's dash
   accepts `pipefail`, so a local run would prove nothing, and offered
   Docker, waiting for a publication, or actionlint. The user chose
   Docker; the step failed before the fix with the publication's error
   and passed after it. The agent used the card as the fix's record,
   since the repository has no folder for fix records, and said so.
   → decisions 5, 6, 7
5. **The menu.** The user took the menu card. The agent translated it and
   listed what each wished entry needs that the site lacks: a script, a
   feed, categories in the articles. The user changed their mind and took
   the article on the style guide instead. → decisions 8, 9
6. **Who writes the article.** The agent read the card as the author
   writing and the agent outlining and checking. The user confirmed
   writing it in Italian, to be corrected and translated, and corrected
   the agent on the search engines. The agent noted that its outline was
   missing from the user's answer; the user asked for it, and accepted
   it. → decisions 10, 11, 12
7. **Two languages.** The user asked why the Italian should be lost
   after translation. The agent found that the choice of English only,
   made on 2026-11-01, recorded no reason, and asked which reader the
   Italian was for: the author's clients in Italy. The agent proposed
   Italian only where a client decides; the user chose the whole site,
   gradually, and now, since the change gets more expensive with time.
   → decision 13
8. **Publishing while the structure grows.** The user wanted the
   bilingual site published only when complete. The agent pointed out
   that every version is a tag on the main branch, so the next English
   article would carry a half-built structure. The user chose a switch;
   the agent proposed a setting in `config/`, the user a Cargo feature,
   and asked for a spike instead of a discussion. → decisions 14, 15
9. **The cards and the record.** The agent proposed the cards, notes on
   two existing ones and an ADR; the user accepted them, added a card for
   each existing article, and said a second article in writing would
   make the style guide's one leaner. → decisions 16, 17, 18
10. **Closing.** The user asked to close the session once the cards were
    written. While linking them, the agent found the board's check
    taking over a minute: it grows with the square of the cards.
    → decision 19, and an open point

## Outcome

- The design system card closed, the plan's Now emptied of finished
  work (`0577171`).
- The live check's sitemap step run with bash, proved in the job's
  image; its card closed, and a question added to the actionlint card
  (`b989812`).
- The article card taken into work with its outline; the menu card
  translated and back in the backlog (`783ddbb`).
- ADR-007, five new cards in the backlog, the curriculum, Italian voice
  and article cards revised, the plan's Next reordered (`b0c960a`).
- Nothing pushed: seven commits wait on the local branch, besides this
  minute.

## Open points

- **The board's check is slow.** `~/.local/bin/card.sh check` took
  68 seconds on 158 cards, since for each card it walks every link and
  starts small processes each time. The script belongs to
  `ll-dev-setup`; no ticket was written there in this session.
- The spike's questions: which switch, how the pipeline tests with it
  on, how the deploy is sure it is off.

## Next steps

Actions that came out of this session; when they are done is up to the
plan.

- The author writes the article on the style guide in Italian, and a
  second one beside it; the agent corrects and translates them:
  card [write an article on the style guide](../cards/write-an-article-on-the-style-guide.md).
- At the next publication, read the job `verify-live`, the first run of
  the fixed step: card
  [fix the shell of the live check's sitemap step](../cards/fix-the-live-check-shell.md),
  "Cautions".
- Choose the switch for the Italian site: card
  [choose how to keep the Italian site switched off](../cards/choose-how-to-keep-the-italian-site-switched-off.md).
- Build the structure for two languages: card
  [set up the site in two languages, switched off](../cards/set-up-the-site-in-two-languages.md).
