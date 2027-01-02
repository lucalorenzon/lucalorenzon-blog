# Take the code indents and the viewer's sizes out of the stylesheet

- **Created:** 2026-12-09
- **Status:** In work

## Why

Cut on 2026-12-09 from the card
[separate-the-stylesheet-from-the-articles](separate-the-stylesheet-from-the-articles.md),
for the same reason: this repository becomes the site's generator,
packaged with each version, and a separate workflow runs the package on
the articles ([card](publish-new-articles-by-themselves.md)). The
stylesheet cannot go into the package while it changes with each
article.

Three kinds of class in the list Tailwind reads carry a number met in
the articles, so a new value in an article adds a rule to the
stylesheet:

- `code-line-indent-N`, for each indent depth met in code;
- `viewer-label-width-N`, the width of the record viewer's label
  column, in tenths of em;
- `viewer-record-count-N`, the number of records of a table.

## What is known

Checked by the agent on 2026-12-09 in `src/markdown.rs` and
`style/input.css`.

- **They are numbers, not conditions.** Unlike the thresholds of the
  code blocks and of the tables, each of these rules only turns its
  number into a property: the indent into a padding and a text indent,
  the label width into `--label-w`, the record count into
  `--record-count`.
- **The site writes no `style` attribute in its pages today**, and
  has no content security policy.

## Questions to answer

The ones known when the card was written; there may be more.

- **How these numbers reach the stylesheet without a rule for each
  value.**

## Dependencies

- None known. The card
  [publish-new-articles-by-themselves](publish-new-articles-by-themselves.md)
  waits for this one.

## References

- [separate-the-stylesheet-from-the-articles](separate-the-stylesheet-from-the-articles.md):
  the card this one was cut from.
- [publish-new-articles-by-themselves](publish-new-articles-by-themselves.md):
  the card that waits for this one.
- [take-the-tables-threshold-out-of-the-stylesheet](take-the-tables-threshold-out-of-the-stylesheet.md):
  the tables' threshold, cut at the same time.
