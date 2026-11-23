# Give the about, licence and not found pages an Italian version

- **Created:** 2026-11-23
- **Status:** Open

## Why

Asked by the user on 2026-11-22, when the site was decided to be
offered in English and Italian
([ADR-007](../../adr/ADR-007-the-site-in-two-languages-behind-a-switch.md)):
the about page, the licence page and the page for an address that does
not exist get an Italian version. A client who reads the site in
Italian should not fall back into English on the pages that say who
the author is, how the text may be used, or that a page is missing.

## What is known

- **The texts** are `content/about.md` and `content/licence.md`; the
  page for a wrong address is written by the build as `404.html`.
- **One `404.html` for every wrong address**: GitHub Pages serves that
  one file, and the site has no script, so the page cannot choose its
  language by itself.
- **The licence page names licences** (CC BY 4.0, CC BY-ND 4.0,
  MIT-0, MIT), whose legal texts are not the author's.
- **The pages are published in Italian only when the switch is on**
  ([card](set-up-the-site-in-two-languages.md)).

## Questions to answer

The ones known when the card was written; there may be more.

- **Who writes the Italian texts**: the author, or the agent
  translating and the author reviewing.
- **The page for a wrong address**: one page in both languages, or
  another way.
- **The licence page**: whether it points to an Italian version of each
  licence, where one exists, or to the English one.
- **One card or three**: the pages may come apart when the work starts.

## Dependencies

- The structure for two languages
  ([card](set-up-the-site-in-two-languages.md)).

## References

- [Set up the site in two languages, switched off](set-up-the-site-in-two-languages.md):
  the structure these pages need.
