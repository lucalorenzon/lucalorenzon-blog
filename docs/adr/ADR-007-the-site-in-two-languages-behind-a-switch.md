# ADR-007: The site in two languages, built behind a switch

- **Date:** 2026-11-23
- **Status:** Accepted. Reverses the choice "the site is in English;
  Italian is removed", made on 2026-11-01 in the card
  [put the curriculum on the home page](../board/cards/put-curriculum-on-home-page.md).
- **Cards:** decided while taking into work
  [write an article on the style guide](../board/cards/write-an-article-on-the-style-guide.md);
  carried out by
  [choose how to keep the Italian site switched off](../board/cards/choose-how-to-keep-the-italian-site-switched-off.md),
  [set up the site in two languages, switched off](../board/cards/set-up-the-site-in-two-languages.md)
  and the cards that give each page its Italian version

## Context

The site is the author's way to show their professional experience to
someone deciding whether to engage them. On 2026-11-01 the site moved
from Italian to English and the Italian was removed, to keep the site
simple. The card that made the choice does not record a reason beyond
that.

On 2026-11-22 the author, about to write a new article in Italian to
have it translated into English, asked why the Italian should be lost.
The answer: the author's clients in Italy prefer to read in their own
language. The author judged the earlier choice a mistake, and saw that
it gets more expensive to correct as the site grows: every page written
in one language only is a page to translate later, and the structure of
the site (its addresses, the language each page declares, the links
search engines follow between versions) is harder to change once more
pages depend on it.

## Decision

The whole site is offered in two languages, English and Italian, and
gets there gradually, page by page.

The structure that carries two languages is built now, before the
content grows further, but it is not published until it is complete: a
switch keeps it out of the site that goes live, and until the switch is
turned on the published site stays in English only. Articles keep
coming out in English in the meantime, as the one on the style guide
will.

Why a switch, rather than publishing the structure as it grows: half a
second language would show the readers pages that lead nowhere, and the
structure touches what a reader sees on every page, so it cannot hide
the way the style guide did, as new pages nobody links to. Why now,
rather than after more articles: each article written in one language
only adds to the work of the change.

How the switch is made, a feature of the Rust build or a setting in
`config/`, is left to a spike.

## Consequences

**Positive:**
- The author's Italian clients can read the site in their language.
- The author's texts written in Italian are kept, and become the
  Italian pages instead of being thrown away after translation.
- The structure is settled while the site has few pages.

**Negative / Risks:**
- Every page, and every later change of a page, exists twice and has to
  be kept in step in both languages.
- The curriculum's licence, CC BY-ND 4.0, lets no one else share a
  translation, so every version of it is the author's own work.
- The structure grows without readers for a while: unless the pipeline
  also tests the site with the switch on, it grows untested.
- GitHub Pages serves one `404.html` for every wrong address, and the
  site has no script, so the page for an address that does not exist
  cannot choose its language by itself.
- The premise of the card on an Italian voice for the screen reader
  check, the Italian visitors, holds again.

## Alternatives Considered

| Alternative | Why rejected |
|---|---|
| Keep the site in English only, as decided on 2026-11-01 | Leaves out the clients who prefer Italian, and the change gets more expensive with every page. |
| Italian only where a client decides: curriculum, about and home page, and the articles only when written in Italian anyway | Proposed by the agent as cheaper; the author chose the whole site, gradually, so the site has one rule. |
| Publish the structure as it grows | A reader would meet a second language that covers part of the site only. |

## Technical Notes

Open points, each in a card: how the switch is made and how the
pipeline tests with it on; the addresses of each language; the language
each page declares; the alternate links in the sitemap; where the
reader changes language; which pages must exist in Italian before the
switch is turned on.

## References

- Cards: [put the curriculum on the home page](../board/cards/put-curriculum-on-home-page.md),
  [publish the curriculum in more languages](../board/cards/publish-curriculum-in-more-languages.md),
  [give the screen reader container an Italian voice](../board/cards/give-the-screen-reader-container-an-italian-voice.md)
- Related ADRs: none
