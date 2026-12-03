# Session 2026-12-03 — take the articles out of the repository

**Participants:** the user (author); the agent (Claude Opus 5.5), with a
sub-agent on Claude Sonnet 5.5 (wrote the publication workflow, its
script and the script's test, in the private repository).
**Goal:** take the writing of the articles out of this repository, so
that no draft sits uncommitted here and the sessions deal with the site
only; card
[take the site's content from several repositories](../cards/take-content-from-several-repositories.md).
Technical details and reasons are in the card.

## Decisions

Roles as in MADR: *decision-makers* decided, *consulted* gave input,
*informed* were told afterwards.

| # | Decision | Decision-makers | Consulted | Informed |
|---|---|---|---|---|
| 1 | The site's build reads the articles from another repository, rather than keeping here a copy of each published article, copied by hand | user | agent | — |
| 2 | Only the drafts stay private; the published articles may be public | user | agent | — |
| 3 | A new public repository holds the published articles; `lucalorenzon-blog-content` stays private, for the drafts and the writing | user | agent | — |
| 4 | Nobody commits to the public repository by hand, the owner included: only a workflow of the private repository does | user | agent | — |
| 5 | The cut of the work: the card on the style guide article closed as cut, its writing moved to the private repository; the card on the content taken into work, narrowed to the articles; a new card for the other pages; four slices | user | agent | — |
| 6 | The workflow writes with a GitHub App of the user's own, with tokens of one hour, rather than a deploy key or Octo STS | user | agent | — |
| 7 | The public repository is named `blog-published-content` | user | agent | — |
| 8 | The workflow runs at every push to the private main branch that touches `published/` | user | agent | — |
| 9 | In the public commits the user is the author and the App the committer | user | agent | — |
| 10 | The public commit's message names only the private commit's short hash | agent | — | user |
| 11 | The acceptance tests of the card, ten, for the whole card | user | agent | — |
| 12 | The rulesets cover every branch and every tag, not the main branch only | agent | — | user |

## Discussion

1. **What "out of this repository" means.** The user wanted the
   articles out, to stop having uncommitted drafts and to keep the
   sessions technical. The agent separated two readings: moving only
   the writing out, with a published copy kept here, or making the
   build read the articles from elsewhere, and proposed the first as
   the smaller. The user meant the second. → decision 1
2. **Private and public.** The agent asked what really needs to stay
   private; the user answered the drafts only. The agent proposed two
   ways to split the two repositories and preferred making the existing
   one public; the user chose the other way. → decisions 2, 3
3. **Who writes the public repository.** The user set that only the
   private repository's workflow commits there. The agent asked whether
   that blocks the owner too; the user confirmed. → decision 4
4. **How to cut the work.** The agent proposed four slices, the first
   moving the drafts and the research note to the private repository
   and closing the article's card as cut; the user approved and asked
   to start. → decision 5
5. **A credential that rotates by itself.** The agent had proposed a
   deploy key and found in GitHub's documentation that a ruleset can
   let deploy keys through, all of them together. The user asked for a
   credential that rotates by itself. The agent found two ways, an App
   of the user's own or Octo STS, and preferred the App; the user chose
   it. → decision 6
6. **Name, trigger, author.** Asked one at a time by the agent, answered
   by the user. The agent added that the message must not copy the
   private commits' messages, which may speak of drafts. → decisions 7,
   8, 9, 10
7. **Acceptance tests.** The agent proposed ten for the whole card; the
   user agreed. → decision 11
8. **Building the way.** The agent created the empty public repository
   and the rulesets, and chose to cover every branch and tag; the user
   created the App and stored its key and client identifier. The agent
   tried a push by hand before the first publication, while a mistake
   could still be undone without trace. → decision 12

## Outcome

- In the private repository: the README rewritten, the drafts, the
  research note and the card on rewriting the style guide article
  (`47e98d8`); the folder `published/`, the script, its test and the
  workflow (`9550d41`). The user added the private repository's board
  and the cards of further articles.
- Here: the article's card closed as cut, the content card taken into
  work, a new card for the other pages, the research note removed
  (`03d624d`); the second step and the acceptance tests recorded
  (`d6b47b0`); the plan (`405892b`).
- On GitHub: the public repository `lucalorenzon/blog-published-content`,
  its two rulesets, the App `lucalorenzon-blog-publisher`; the first
  publication, `9f5ff8d`, with After Save Event. Acceptance tests 2, 4
  and 5 hold, test 1 for an added file.

## Open points

- Acceptance test 1 for a changed and a removed file, and test 3, wait
  for the first real pushes that exercise them.
- Which dates the two articles already published keep in the sitemap
  once they move.
- The board check `~/.local/bin/card.sh check` took about 85 seconds on
  163 cards, since it compares every card with every link; the agent
  offered a card in `ll-dev-setup`, and the user has not answered yet.

## Next steps

Actions that came out of this session; when they are done is up to the
plan.

- This build reads the articles from the public repository, first
  question how the version is fixed (git submodule or a reference in a
  file): card
  [take the site's content from several repositories](../cards/take-content-from-several-repositories.md).
- The curriculum and the other pages: card
  [take the other pages' text from their sources](../cards/take-the-other-pages-text-from-their-sources.md).
