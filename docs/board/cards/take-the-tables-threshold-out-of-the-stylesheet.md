# Take the tables' threshold out of the stylesheet

- **Created:** 2026-12-09
- **Status:** Open

## Why

Cut on 2026-12-09 from the card
[separate-the-stylesheet-from-the-articles](separate-the-stylesheet-from-the-articles.md),
for the same reason: this repository becomes the site's generator,
packaged with each version, and a separate workflow runs the package on
the articles ([card](publish-new-articles-by-themselves.md)). The
stylesheet cannot go into the package while it changes with each
article.

Each table of an article adds a class of its own to the list Tailwind
reads, `@max-[Tem]/table:viewer-shown`, T being the width below which
the table gives way to its record viewer. As long as it does, an
article changes the stylesheet.

## What is known

Checked by the agent on 2026-12-09 in `src/markdown.rs` and
`style/input.css`.

- **What the threshold means.** It is not "the table does not fit" but
  "its columns are no longer readable", estimated by the build from
  Literata's character widths (`src/table_widths.rs`).
- **Why the scroll state does not serve here**, unlike the code
  blocks: it can only say that the table overflows, which is not the
  threshold. Even as an overflow rule it would loop: the viewer fits,
  the scrolling stops, the table comes back and overflows again.
- **Why it is a class for each table.** The site has no script, and
  the condition of a container query cannot read a value written on
  the element, so a threshold that differs for each table can only be
  a rule for each value.

## Questions to answer

The ones known when the card was written; there may be more.

- **How the table's threshold reaches the stylesheet without a rule
  for each value,** or what takes its place.

## Dependencies

- None known. The card
  [publish-new-articles-by-themselves](publish-new-articles-by-themselves.md)
  waits for this one.

## References

- [separate-the-stylesheet-from-the-articles](separate-the-stylesheet-from-the-articles.md):
  the card this one was cut from.
- [publish-new-articles-by-themselves](publish-new-articles-by-themselves.md):
  the card that waits for this one.
- [take-the-code-indents-and-viewer-sizes-out-of-the-stylesheet](take-the-code-indents-and-viewer-sizes-out-of-the-stylesheet.md):
  the other classes of the list, cut at the same time.
- [check-table-widths-against-chromium-rounding](check-table-widths-against-chromium-rounding.md)
  and [handle-long-tables](handle-long-tables.md): other open cards on
  the tables.
