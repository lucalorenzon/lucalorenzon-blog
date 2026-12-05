# Check the other pages' text in the build

- **Created:** 2026-12-05
- **Status:** Open

## Why

Cut on 2026-12-05 from the card
[check the articles' text in the build](check-page-bodies-in-the-build.md).

The author writes no HTML in the Markdown of any page. For the pages
other than the articles (the curriculum, about, licence, style guide
and page frame pages) this is checked only by unit tests on the real
files: `curriculum_contains_no_raw_html` in `src/markdown.rs` and
`the_text_holds_no_raw_html` in `src/style_guide/frame_page.rs`. In
the pipeline the tests run before the build, so a page with HTML
cannot be published; on the author's machine the build writes the
page anyway, and only running the tests shows the problem. The
articles get the check in the build with the card it was cut from;
these pages would keep the weaker one.

## What is known

- **It can wait** (decided by the user on 2026-12-05): these pages
  stay in this repository, read with `include_str!`, so nothing comes
  from outside, and the unit tests already keep their HTML off the
  published site.
- **It is linked to the card on
  [the other pages' fields](read-page-fields-from-markdown.md),**
  which reads their title and description from the Markdown, as the
  articles' front matter does.

## Questions to answer

The ones known when the card was written; there may be more.

- **Whether the other pages get the same type for their text** as the
  articles.
- **What skipping one of them means.** An article is one of a list
  that the build reads from a folder; these pages are fixed in the
  code, so the rule for a wrong article (skipped on the author's
  machine, the build stops in the pipeline) may not fit them.
- **What happens to the two unit tests that check their HTML today:**
  removed, or kept as a check on the real files.
- **Whether the empty text and the line `---` at the start** are
  checked for them too, as for the articles.

## Dependencies

- After the card
  [check the articles' text in the build](check-page-bodies-in-the-build.md),
  which makes the type for the articles' text.
- Probably together with, or after, the card on
  [the other pages' fields](read-page-fields-from-markdown.md).

## References

- [Check the articles' text in the build](check-page-bodies-in-the-build.md):
  the card it was cut from.
- [Read the other pages' title and description from the Markdown](read-page-fields-from-markdown.md):
  the same pages, their fields.
- [Check empty table headers in the build](check-empty-table-headers-in-the-build.md):
  the same kind of check, on the articles' tables.
