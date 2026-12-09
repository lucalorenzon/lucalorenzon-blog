# Separate the stylesheet from the articles

- **Created:** 2026-12-09
- **Status:** In work

## Why

On 2026-12-09 the user decided that this repository becomes the
repository of the site's generator, the software, and that the
articles are data: a version of the generator is built and packaged
here, and a separate workflow runs the package of the last version on
the articles of `blog-published-content` to make the GitHub Pages
([card](publish-new-articles-by-themselves.md)). Everything that
depends on the articles moves to that workflow; everything else is an
output of the software build and goes into the package.

The stylesheet is the obstacle: today Tailwind reads a list of classes
the build writes while it converts the Markdown of every page,
articles included, so the stylesheet changes whenever an article
changes. As long as it does, the pages workflow has to run Tailwind
and read the generator's Rust sources, and the package cannot be just
the generator and its outputs. Besides the separation, a stylesheet
that changes with each article also changes what the readers' cache
holds ([card](refresh-stylesheet-after-a-new-version.md)).

Cut by the user on 2026-12-09, when the card was taken into work: it
holds the code blocks' wrap toggle, whose way out of the list is
already decided; the tables, the indents and the record viewer's
classes went to cards of their own (see "What it leaves").

## What is known

Checked by the agent on 2026-12-09 in `src/markdown.rs` and
`style/input.css`.

- **Where the dependency is.** `style/input.css` reads two sources
  only: the Rust sources (`src/**/*.rs`) and
  `target/generated/code-classes.txt`. Its imports (colours, fonts,
  breakpoints, icons) are written by the build from `config/` and the
  code, not from the articles. The list holds every class the
  Markdown conversion generated, from every page:
  - for each code block, `@max-[Wem]/code:wrap-shown`, W being its
    longest line, so the "wrap" toggle shows only when the line does
    not fit the box;
  - for each indent depth met in code, `code-line-indent-N`;
  - for each table, `@max-[Tem]/table:viewer-shown`, T being the width
    below which its columns are no longer readable, estimated from
    Literata's character widths (`src/table_widths.rs`), and the
    record viewer's `viewer-label-width-N` and
    `viewer-record-count-N`.
- **Why it is built this way.** The site has no script. Without one, a
  threshold that differs for each block can only be a rule for each
  value: the condition of a container query cannot read a value
  written on the element. Tailwind expects whole class names in its
  sources, so the build lists them for it.
- **Decided by the user on 2026-12-09 for code blocks:** the "wrap"
  toggle shows when the block scrolls sideways, through a container
  scroll-state query (`@container scroll-state(scrollable: inline)`),
  as a progressive enhancement, and the classes `@max-[Wem]/code` leave
  the list. One fixed rule then serves every block.
  - Supported by Chrome and Edge from version 133; not by Firefox nor
    Safari on 2026-12-09, where both have an open, unshipped
    implementation ([caniuse](https://caniuse.com/mdn-css_at-rules_container_scroll-state_queries)).
    There the toggle never shows and the code scrolls sideways, which
    is what a reader of those browsers would get anyway when a rule
    is missing.
  - Once the lines wrap, the block no longer scrolls, so the toggle
    would hide and the reader could not undo the wrap: it must also
    show while it is checked (`:has(input:checked)`, already in use in
    the stylesheet).
- **What the decision touches elsewhere.**
  - The screen reader check runs in Firefox ESR, which will never show
    the toggle; the card
    [update-screen-reader-check-for-english-site](update-screen-reader-check-for-english-site.md)
    carries the toggle's acceptance test on the screen reader.
  - The card
    [measure-the-code-font-on-macos](measure-the-code-font-on-macos.md)
    loses its Safari part, and perhaps more: with the scroll state the
    toggle no longer depends on Hack's measured advance.
  - The browser tests run in Chromium, which supports the query.

## Questions to answer

The ones known when the card was written; there may be more.

- **What becomes of the wrap toggle's measures**: Hack's advance in
  the code (`code_width_em` in `src/markdown.rs`), the browser tests
  of the threshold and the card on macOS, once the toggle follows the
  scroll state instead of a computed threshold.

## Dependencies

- None known before it starts. The card
  [publish-new-articles-by-themselves](publish-new-articles-by-themselves.md)
  waits for this one and for the two cut from it.

## What it leaves

Taken out by the cut on 2026-12-09.

- **How the tables are treated.** Their threshold is not "the table
  does not fit" but "its columns are no longer readable", so the
  scroll state cannot express it, and even as an overflow rule it
  would loop. Went to
  [take-the-tables-threshold-out-of-the-stylesheet](take-the-tables-threshold-out-of-the-stylesheet.md).
- **How the indents, the record viewer's label width and its record
  count leave the list,** since each value met in an article is a
  class of its own today. Went to
  [take-the-code-indents-and-viewer-sizes-out-of-the-stylesheet](take-the-code-indents-and-viewer-sizes-out-of-the-stylesheet.md).
- **What the screen reader check does about the toggle,** now that
  its browser will not show it. Went to
  [update-screen-reader-check-for-english-site](update-screen-reader-check-for-english-site.md),
  which already carries the toggle's acceptance test on the screen
  reader.

## References

- [publish-new-articles-by-themselves](publish-new-articles-by-themselves.md):
  the card this one was cut from, waiting for it.
- [take-the-tables-threshold-out-of-the-stylesheet](take-the-tables-threshold-out-of-the-stylesheet.md)
  and
  [take-the-code-indents-and-viewer-sizes-out-of-the-stylesheet](take-the-code-indents-and-viewer-sizes-out-of-the-stylesheet.md):
  the rest of the list, cut from this card.
- [refresh-stylesheet-after-a-new-version](refresh-stylesheet-after-a-new-version.md):
  the readers' cache of a stylesheet that changes.
- [update-screen-reader-check-for-english-site](update-screen-reader-check-for-english-site.md):
  carries the toggle's acceptance test on the screen reader.
- [measure-the-code-font-on-macos](measure-the-code-font-on-macos.md):
  the measure of the code font, which the toggle may no longer need.
- [turn-the-code-wrap-toggle-into-an-icon](turn-the-code-wrap-toggle-into-an-icon.md):
  the toggle as it is today.
