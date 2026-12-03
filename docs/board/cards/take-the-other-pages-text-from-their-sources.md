# Take the other pages' text from their sources

- **Created:** 2026-12-03
- **Status:** Open

## Why

Cut by the user on 2026-12-03 from the card
[take the site's content from several repositories](take-content-from-several-repositories.md),
which was narrowed to the articles. The rest of the site's text still
lives in this repository, and part of it is written elsewhere: the
curriculum's site version is copied by hand from its own repository,
and each copy can drift from its source with nothing to tell when it
has.

## What is known

- **What is left here:** the curriculum (`content/curriculum.md`), the
  about and licence pages (`content/about.md`, `content/licence.md`),
  the style guide's texts (`content/style-guide/`) and the page
  frame's text beside its code (`src/page_frame.md`).
- **The curriculum's source is private:** its repository is private,
  so fetching it during the build brings in credentials, unlike the
  articles, whose published versions go to a public repository.
- **Not all of it is written elsewhere:** the style guide's texts hold
  the cases the browser tests of the code block, of the table and of
  the text run on, and the page frame's text lives beside its code on
  purpose ([ADR-005](../../adr/ADR-005-explain-a-component-beside-its-code.md)).
  They may belong here; this is only supposed, not decided.

## Questions to answer

The ones known when the card was written; there may be more.

- **Which of these texts should leave this repository at all.**
- **How the build gets the curriculum** from a private repository, and
  with which credentials.
- **Who cleans the curriculum of personal and employer data** before
  it is published: its repository, or this build.

## Dependencies

- The card on the articles, named above: the path it builds for a
  public source is the first one, and may be reused.

## References

- [Take the site's content from several repositories](take-content-from-several-repositories.md):
  the card this one was cut from.
