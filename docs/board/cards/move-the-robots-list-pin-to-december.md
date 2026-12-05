# Move the robots list's pin to its commit of 2026-12-04

- **Created:** 2026-12-05
- **Status:** Closed
- **Closed:** 2026-12-05

## Why

The daily check for newer versions of the pinned tools opened
[issue #44](https://github.com/lucalorenzon/lucalorenzon-blog/issues/44):
the community list of AI robots, which the site's `robots.txt` is built
from, has a commit (`3843f69`, 2026-12-04) that would change the robots
the site blocks, 124 instead of 122. Left as it is, the site keeps an
older list and the new robots that collect text are not blocked; closing
the issue without updating would skip this change for good.

## What is known

Checked by the agent on 2026-12-05:

- The file of the new commit has the checksum written in the issue
  (`ee273f78…`), and the list's licence did not change.
- From the pinned commit (`508985e`, 2026-11-05) to the new one, robots
  are only added: none is removed, and none of the existing ones changes
  its function.
- Eight robots are new. Six pass, because their function is one the
  filter allows: `GeneralRetrievalBot` ("AI Search Crawlers"),
  `Google-GeminiNotebook`, `Haiku-SearchBot`, `HatchFeed`, `Liner-User`
  ("AI Assistants") and `MiniMaxAgent` ("AI Agents"). `HatchFeed`, from
  Meta, declares that it does not respect `robots.txt`, so the file does
  not reach it either way.
- Two are blocked, because they have a description of their own instead
  of one of the known functions: `SofyaBot` and `Sofya-User`, of Sofya,
  Inc. The filter blocks such robots until someone looks at them, which
  is what this card does.

### What Sofya is

Read on 2026-12-05 on `sofya.co/bot`, `sofya.co`, `sofya.co/privacy` and
`sofya.co/terms` (the last two dated 2026-10-30):

- A paid service for AI agents of other companies: web search, reading
  of a page, extraction of its content, research. Sofya has no assistant
  of its own; it sells to developers.
- `SofyaBot` builds Sofya's own search index; `Sofya-User` reads one page
  when a customer asks for it. Both respect `robots.txt`, and Sofya
  publishes their network addresses.
- Sofya promises not to train models on its customers' queries and
  results. On the pages it collects it says nothing: it does not say it
  will not train on them, nor that it will not pass them on. Its search
  gives customers the extracted content of the pages, and its terms
  leave to the customer the responsibility for republishing, storing or
  training on it.
- Sofya says that `Sofya-User`, when it finds no group of its own in
  `robots.txt`, follows the group of `SofyaBot`. The site's `robots.txt`
  names only the robots it blocks, so blocking `SofyaBot` blocks
  `Sofya-User` too.
- The robots were added to the list by a contributor with no visible tie
  to Sofya; their description is taken almost word for word from
  Sofya's page.

### What General Retrieval is

`GeneralRetrievalBot` has the same business model as Sofya, a search
engine sold to the AI agents of others, so it was read too, on
`generalretrieval.com/bot` and `generalretrieval.com` on 2026-12-05:

- It is a brand of AxionOrbital Space Inc., San Francisco.
- It says explicitly that it does not use the pages it collects to train
  AI models.
- It gives agents links, titles and short excerpts, with the link to each
  page; it does not use the full text of a page more than 30 days after
  reading it.
- It respects `robots.txt` and many signals by which a site says what
  it allows, such as `nosnippet` and `ai-input=no`; it signs its requests
  and publishes its addresses.
- It publishes no terms for its customers, so what they may do with the
  excerpts is not said.
- It also has a robot that reads on request, `GeneralRetrieval-Fetcher`,
  which is not in the list yet; not named in `robots.txt`, it is let
  through.

## Questions to answer

The ones known when the card was written; there may be more.

- **Do `SofyaBot` and `Sofya-User` go among the exceptions, the robots
  that pass although the filter would block them?** By their own
  description they belong to the robots the site lets through, one reads
  on request and the other indexes for search
  ([card](add-robots-txt.md)). By their business model they look more
  like the data providers the site blocks: the text goes to other
  companies, with no limit on training.

  **Answered by the user on 2026-12-05.** No, both stay blocked. Sofya is
  not transparent: it is a way to take the site's text and resell it in
  another, unknown form, with no guarantee that the attribution the
  articles' licence (CC BY 4.0) asks for is respected.

- **Does `GeneralRetrievalBot` fall in the same case as Sofya?** It has
  the same business model, and the filter lets it through by its
  function; blocking it would need a list of robots blocked by choice,
  which the filter does not have.

  **Answered by the user on 2026-12-05.** No. The business model is the
  same, but the guarantees are not: it excludes training and gives the
  text short, always with its source. The rule that comes out of the two
  cases: a search service sold to the agents of others passes only if it
  declares it does not train and it gives the text together with its
  source. The filter already behaves this way for these two robots, so
  its code does not change.

## Acceptance tests

Agreed with the user on 2026-12-05:

- `scripts/robots-list/ai-robots-txt/robots.json` is the file of commit
  `3843f690112a89a1c20e2a76826103ec1351d831`, and `PINNED_COMMIT` and
  `PINNED_SHA256` in `scripts/robots-list/robots_list.py` name it.
- The unit tests of the robots list and of the version check pass, and
  the build writes the site.
- The built `robots.txt` blocks `SofyaBot` and `Sofya-User`, and does not
  name `GeneralRetrievalBot`, `Google-GeminiNotebook`, `Haiku-SearchBot`,
  `HatchFeed`, `Liner-User` or `MiniMaxAgent`.

## Recap

Done in the commit that closes this card, on 2026-12-05:

- `scripts/robots-list/ai-robots-txt/robots.json` is the list's file at
  commit `3843f69`, with the checksum written in the issue; its
  `LICENSE` did not change, so it stays as it was.
- `PINNED_COMMIT`, `PINNED_SHA256` and the date in the comment above them
  in `scripts/robots-list/robots_list.py` name the new commit. The
  filter's rules, `ALLOWED_FUNCTIONS` and `EXCEPTIONS`, did not change.
- Checked: the unit tests of the robots list (33) and of the version
  check (45) pass, `ruff` finds nothing, the build writes the site, the
  blocked list has 124 names, and the built `robots.txt` blocks
  `SofyaBot` and `Sofya-User` and names none of the six robots that
  pass. The browser tests were not run locally: the pipeline runs them
  on the next push.
- The commit message closes issue #44 when it reaches GitHub.

## Cautions

- The site's `robots.txt` cannot let `Sofya-User` through while it
  blocks `SofyaBot`: Sofya's own rule makes `Sofya-User` follow the
  group of `SofyaBot` when it has none of its own, and the build writes
  only groups that block. Allowing one of the two would need a change to
  the build.
- The rule agreed here for search services sold to the agents of others
  (they pass only if they declare they do not train and give the text
  with its source) is not in the filter's code: the filter knows only
  functions and exceptions. A service of this kind that the list files
  under an allowed function, as it does `GeneralRetrievalBot`, passes
  without anyone looking at it; it has to be caught when reading the
  issue of the version check.

## References

- [add-robots-txt](add-robots-txt.md): the choice of which robots the
  site blocks, and how the list is filtered.
- [check-for-newer-versions-of-pinned-tools](check-for-newer-versions-of-pinned-tools.md):
  the daily check that opened the issue.
