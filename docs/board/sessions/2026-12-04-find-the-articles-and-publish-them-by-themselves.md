# Session 2026-12-04 — find the articles and publish them by themselves

**Participants:** the user (author); the agent (Claude Opus 5.5), with a
sub-agent on Claude Sonnet 5.5 (wrote the reading of the articles'
folder, its tests and its documentation, then one correction asked in
review).
**Goal:** go on with the card
[take the site's content from several repositories](../cards/take-content-from-several-repositories.md),
for the articles: how this build reads them from the public repository.
Along the way the card
[find the articles in the content folder](../cards/find-articles-in-content-folder.md)
was done first. Technical details and reasons are in the cards. The
session began on 2026-12-03 and ended on 2026-12-04.

## Decisions

Roles as in MADR: *decision-makers* decided, *consulted* gave input,
*informed* were told afterwards.

| # | Decision | Decision-makers | Consulted | Informed |
|---|---|---|---|---|
| 1 | A ticket in `ll-dev-setup` for the slow board check | user | agent | — |
| 2 | The sitemap's date of an article keeps coming from git, not from its front matter | user | agent | — |
| 3 | The two articles already online take, once, the date of their first commit in the public repository | user | agent | — |
| 4 | A step of the build fetches the articles; they are not seen in this repository's working copy | user | agent | — |
| 5 | The build takes the latest state of the public repository, not a version fixed here | user | agent | — |
| 6 | An article's technical checks run here, and its fast rules also when it is published in the private repository, using this site's checks | user | agent | — |
| 7 | Finding the articles in their folder is done first, as a card of its own; the content card waits in the backlog | user | agent | — |
| 8 | Only the articles are found in a folder; the other pages stay with the existing card on their sources | user | agent | — |
| 9 | An article's address comes from its file name, until the slug's card | user | agent | — |
| 10 | A missing or empty articles' folder stops the build everywhere; any other entry gets a warning | user | agent | — |
| 11 | An article's own files, such as images, get a card of their own | user | agent | — |
| 12 | The folder is named by `ARTICLES_FOLDER`, as the build's other inputs | user | agent | — |
| 13 | Six acceptance tests, done as one slice | user | agent | — |
| 14 | The leaked strings of `ArticleFile::new` stay, as temporary, until the card on separating the domain | user | agent | — |
| 15 | A path that is not a folder gets its own message | agent | — | user |
| 16 | A new article goes online by itself, on the last released version of the site, never from `main` | user | agent | — |
| 17 | A scheduled workflow starts that publication: a few minutes of delay, no credential | user | agent | — |
| 18 | The risk that GitHub disables the scheduled workflow after 60 days without activity is accepted | user | agent | — |
| 19 | The articles' state online is recorded in the current version's Release, which keeps only the current state | user | agent | — |

## Discussion

1. **What the last session left.** The agent found its minute
   uncommitted and the offer of a ticket on `card.sh check` unanswered;
   the user asked for both. → decision 1
2. **Dates in the sitemap.** The user asked why the dates need git
   rather than the front matter. The agent found in the sitemap's card
   that the front matter's date is the first publication, while the
   sitemap wants the last significant change, and asked who should tell
   a change is significant; the user answered the tool. The agent then
   named the jump the move gives the two articles; the user accepted
   it. → decisions 2, 3
3. **How the build gets the articles.** The agent's first question,
   submodule or a reference in a file, was not clear; reworded as what
   the user sees, the user said the build should fetch the articles and
   the site not depend on which articles it shows. The agent named the
   ambiguity between a fixed version and the latest state, which the
   acceptance tests had settled the other way; the user chose the
   latest state. → decisions 4, 5
4. **Where articles are checked.** The user held that every check
   happens before publication; the agent read the private workflow and
   showed it checks only its own script. The user set checks in both
   places; the agent named that the rules must stay written once, here,
   and asked how complete the early check is; the user chose the fast
   one. → decision 6
5. **The list of articles in the code.** The agent showed that with the
   latest state, a list in the code would keep new articles off the
   site; the user chose to do that card first. → decision 7
6. **Cutting the card on finding the articles.** One question at a
   time: the scope (the user confirmed an existing card for the other
   pages, after the agent found it), the address, the empty folder,
   other files (the user opened the card on an article's files), the
   variable (following the project's way, proposed by the agent), then
   the acceptance tests and the cut, proposed by the agent. →
   decisions 8 to 13
7. **Review of the sub-agent's work.** The agent ran every check again
   and found the site identical to the one before; it raised the leaked
   strings as a decision, preferring to keep them, and the user agreed
   as temporary. The agent had the message for a path that is not a
   folder corrected. → decisions 14, 15
8. **How a new article reaches the site.** The user wanted it online by
   itself; the agent read that it must build the last released version
   and the user confirmed. The agent set out a notice with a credential
   against a scheduled check without one; the user chose the second,
   and accepted the 60 days rule the daily workflow already lives with.
   → decisions 16, 17, 18
9. **Where the state online is recorded.** The agent's first wording was
   not clear; with an example, the user chose the version's Release
   notes. The agent named that a Release is a snapshot of what went
   online; the user chose to keep only the current state. →
   decision 19

## Outcome

- In `ll-dev-setup`: the ticket
  `docs/board/cards/make-the-board-check-fast-on-large-boards.md`,
  without a link (`418583b`, not pushed).
- The last session's minute committed (`68f86c8`).
- The card on finding the articles: taken into work, translated,
  cut, done and closed (`907d041`, `8609184`, `b93b199`, `7657ee9`,
  `a38d700`, `e88aa3f`, `f4bbf7b`); the code, its tests and
  documentation (`563d138`, written by the sub-agent, reviewed by the
  agent), pushed with every commit before it.
- A new card,
  [make an article a folder with its own files](../cards/make-an-article-a-folder-with-its-own-files.md)
  (`fa15d43`); notes in the cards on
  [separating the domain](../cards/separate-the-domain-from-the-adapters.md)
  and on [Tailwind](../cards/let-tailwind-read-only-the-presentation.md)
  (`563d138`).
- The content card: answers on dates, fetching, checks, automatic
  publication and the Release (`9dc59ae`, `48349fb`, `d895fc1`,
  `e474259`, `263f092`, `1188ea6`, `6972c83`); the plan (`5c9cd45`).

## Open points

- What the scheduled workflow does after a failed publication, so as
  not to fail again every few minutes.
- Acceptance tests 6 and 9 of the content card, to be revised for the
  latest state and the automatic publication, before the card is cut.
- The commit of the ticket in `ll-dev-setup` is not pushed.

## Next steps

Actions that came out of this session; when they are done is up to the
plan.

- The open points above, then the cut of the build that reads the
  articles: card
  [take the site's content from several repositories](../cards/take-content-from-several-repositories.md).
- An article's own files: card
  [make an article a folder with its own files](../cards/make-an-article-a-folder-with-its-own-files.md).
- The leaked strings: card
  [separate the domain from the adapters](../cards/separate-the-domain-from-the-adapters.md).
