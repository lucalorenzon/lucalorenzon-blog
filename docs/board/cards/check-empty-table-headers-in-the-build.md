# Check empty table headers in the build

- **Created:** 2026-12-05
- **Status:** Open

## Why

Cut on 2026-12-05 from the card
[check the articles' text in the build](check-page-bodies-in-the-build.md),
where the user had added it on 2026-11-09.

Markdown allows a table whose header row has an empty cell, such as
`| | Value |`. The build writes an empty header, and in the record
viewer an empty label, so a screen reader hears a value without knowing
what it is. Nothing checks it today: axe's rule for it,
`empty-table-header`, is a best practice, run only by the on-demand
check (`end2end/tools/check-axe-best-practices.mjs`), not by the
tests. A rule in the build would guarantee it for every article, so no
browser test would be needed.

## What is known

- **The same rule as a wrong field:** on the author's machine the
  article is skipped and listed, in the pipeline the build stops, as
  for the front matter and, after the card it was cut from, for the
  article's text.
- **Empty data cells stay allowed,** as today: the record viewer shows
  a dash.
- **It waited for less than the other checks:** the user judged on
  2026-12-05 that, unlike HTML coming from another repository, it is a
  matter of accessibility, and can follow the articles' move.

## Questions to answer

The ones known when the card was written; there may be more.

- **How the error names the table and the column with the empty
  header,** so the author can find it in the Markdown.
- **Whether the other pages get the same check,** once the card
  [check the other pages' text in the build](check-the-other-pages-text-in-the-build.md)
  decides how their text is checked.

## Dependencies

- After the card
  [check the articles' text in the build](check-page-bodies-in-the-build.md),
  whose type for the article's text this check would join.

## References

- [Check the articles' text in the build](check-page-bodies-in-the-build.md):
  the card it was cut from.
- [Check accessibility on every page with the net](check-accessibility-on-every-page-with-the-net.md):
  where the empty table header was noticed.
- [Check the other pages' text in the build](check-the-other-pages-text-in-the-build.md):
  the same kind of check, on the other pages.
