# Set up the site in two languages, switched off

- **Created:** 2026-11-23
- **Status:** Open

## Why

The author's clients in Italy prefer to read in their own language, so
the whole site is to be offered in English and Italian, gradually
([ADR-007](../../adr/ADR-007-the-site-in-two-languages-behind-a-switch.md)).
The structure that carries two languages is built first, now, because
every page added in one language only makes it more expensive later.
It stays switched off in the published site until it is complete.

## What is known

- **The published site stays in English only** until the switch is
  turned on; the articles keep coming out in English meanwhile.
  Decided by the user on 2026-11-22.
- **The thinnest first slice**, proposed by the agent on 2026-11-22
  and accepted by the user with the list of cards: the switch, and one
  page in Italian reachable from its English version, visible only with
  the switch on.
- **Every page declares English today**: the frame writes
  `<html lang="en">` (`src/page_frame.rs`).
- **The header keeps room on the right** for a tool such as the menu
  ([card](add-site-menu.md)); where the reader changes language is not
  decided.
- **The page for a wrong address is one file**, `404.html`, which
  GitHub Pages serves for every address that does not exist; the site
  has no script, so that page cannot choose its language by itself.

## Questions to answer

The ones known when the card was written; there may be more.

- **Which page comes first in Italian**, for the first slice.
- **The addresses of each language**: where the Italian pages live,
  and whether the English ones move.
- **How each page declares its language**, and the links between the
  two versions of a page, in the page and in the sitemap, which search
  engines use to choose the version to show.
- **Where and how the reader changes language.**
- **The home page in Italian**, with its list of articles, so an
  Italian reader does not enter through the English side.
- **Which pages must exist in Italian before the switch is turned
  on**: the condition for publishing, as the style guide had one.
- **How the browser tests cover both languages**, and the net's pages
  taken from the sitemap.

## Dependencies

- The switch, chosen by a spike
  ([card](choose-how-to-keep-the-italian-site-switched-off.md)).

## References

- [Choose how to keep the Italian site switched off](choose-how-to-keep-the-italian-site-switched-off.md):
  the spike this card waits for.
- [Add a menu for the site](add-site-menu.md): the room in the header,
  and a possible place for the change of language.
- [Give the about, licence and not found pages an Italian version](give-the-information-pages-an-italian-version.md),
  [Publish the curriculum in more languages](publish-curriculum-in-more-languages.md),
  [Give the After Save Event article an Italian version](give-after-save-event-an-italian-version.md),
  [Give the hybris PK article an Italian version](give-the-hybris-pk-article-an-italian-version.md):
  the pages that come after the structure.
- [Give the screen reader container an Italian voice](give-the-screen-reader-container-an-italian-voice.md):
  the check of an Italian page by ear.
