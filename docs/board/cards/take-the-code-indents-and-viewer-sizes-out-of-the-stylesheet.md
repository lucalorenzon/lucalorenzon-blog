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

  **Answered by the user on 2027-01-02, for the code indents.** The
  stylesheet holds from the start one rule for each indent from 0 to
  40 columns, and a line indented deeper takes the rule of 40. The
  stylesheet no longer changes with the articles, and the page keeps
  carrying only names of styles, as
  [ADR-001](../../adr/ADR-001-name-styles-by-visual-variant.md) asks.
  The deepest indent in the pages on that day is 16 columns, and an
  iPhone SE shows about 35 characters a line. Rejected: the number
  written in the page (`style="--indent: 4"`), as Expressive Code and
  Code Hike do, since it needs an exception to ADR-001; and giving up
  the alignment of wrapped lines, which makes them harder to read.
  Where a line breaks is another matter, which the grammar of the
  language should guide
  ([card](break-wrapped-code-by-grammar.md)).

  Still open for the record viewer's label width and record count.

## Dependencies

- None known. The card
  [publish-new-articles-by-themselves](publish-new-articles-by-themselves.md)
  waits for this one.

## References

- [break-wrapped-code-by-grammar](break-wrapped-code-by-grammar.md):
  where a wrapped line breaks, while this card deals with the column it
  continues from.
- [separate-the-stylesheet-from-the-articles](separate-the-stylesheet-from-the-articles.md):
  the card this one was cut from.
- [publish-new-articles-by-themselves](publish-new-articles-by-themselves.md):
  the card that waits for this one.
- [take-the-tables-threshold-out-of-the-stylesheet](take-the-tables-threshold-out-of-the-stylesheet.md):
  the tables' threshold, cut at the same time.
- [Making accessible, responsive code blocks](https://torstenknabe.com/posts/making-accessible-responsive-code-blocks/)
  (Torsten Knabe, 2021-10-31): found by the user on 2027-01-02 and kept
  as a source for the article on the style guide. It tells how code
  blocks were made to scroll sideways inside their box on a phone, to
  be reached with the keyboard (`tabindex="0"`), and to keep enough
  contrast in the syntax colours. It does not deal with wrapping long
  lines, this card's subject.
- [How to Create Responsive Code Blocks](https://robjohnson.dev/posts/responsive-code-blocks/)
  (robjohnson.dev, 2023-08-23): found by the user on 2027-01-02 and
  kept for the same article. It gives each code sample in two versions
  written by hand, a narrow one (lines of about 32 characters, indents
  of 2 spaces) and a wide one, and shows one of them by screen width.
  Its line breaks follow the grammar of the code, the subject of
  [break-wrapped-code-by-grammar](break-wrapped-code-by-grammar.md).
- [How to format code blocks for narrow screens](https://www.ctrl.blog/entry/mobile-code-blocks/)
  (Daniel Aleksandersen, 2019-12-26): found by the user on 2027-01-02
  and kept for the same article; the article above builds on it. It
  advises against relying on sideways scrolling, and counts at most 32
  characters a line on a screen 360 pixels wide. It says why plain
  wrapping in the stylesheet (`white-space: pre-wrap`) is not enough:
  it ignores the indentation, this card's subject, and breaks lines in
  the wrong places, the subject of
  [break-wrapped-code-by-grammar](break-wrapped-code-by-grammar.md),
  for which it suggests enclosing each piece of code that should stay
  whole in an `inline-block` element.
