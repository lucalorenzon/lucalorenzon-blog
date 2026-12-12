# Measure the code font on macOS

- **Created:** 2026-11-17
- **Status:** Closed
- **Closed:** 2026-12-10

## Why

The user opened this card on 2026-11-17, while working on the card
[hide the wrap toggle on blocks that fit](hide-the-wrap-toggle-on-blocks-that-fit.md),
and put it in Later: the check matters less than the fix.

The wrap toggle of the code blocks shows from a threshold the build
computes from Hack's advance, 1233/2048 of an em. Whether the toggle
is right depends on how wide the browser really draws Hack, and that
was measured on Linux only. Readers on macOS, with Safari or Chrome,
may see the toggle on a block that fits, or a block that overflows
without it, and nothing would show it.

## What is known

- **On Linux**, measured on 2026-11-17 (details in the card above):
  Chromium rounds each character to whole pixels, in both directions,
  unless the code has `text-rendering: geometricPrecision`; Firefox
  and WebKit draw the true width.
- **Playwright's WebKit on Linux is not Safari.** It draws fonts with
  Linux's tools; it is close to Epiphany, GNOME's browser, which uses
  the same port, and says nothing certain of Safari on macOS.
- **Docker on a Mac does not help.** It runs a Linux machine, so the
  browsers inside it draw as on Linux.
- **A page that measures in any browser** is written, on demand, by
  `end2end/tools/make-code-font-page.mjs` (run from `end2end/`), to
  `target/code-font-page.html`: one HTML file with the code font of
  the configuration embedded, which draws a line of 100 characters at
  every size from 10 to 30 pixels, in tenths, with and without
  `geometricPrecision`, compares it with the advance the build uses
  (read from `src/markdown.rs`), and prints a summary and the full
  result as text to copy back. Checked on 2026-11-17: in Chromium and
  WebKit on Linux it gives the same numbers as the measures on the
  built site.

## Questions to answer

The two questions written when the card was opened, how Safari and
Chrome on macOS draw Hack, with and without `text-rendering:
geometricPrecision`, and where to measure it (a Mac at hand, or a
service of remote browsers such as BrowserStack), lost their purpose on
2026-12-10 and were taken out: see "Recap".

## Recap

Closed as superseded by the user on 2026-12-10, without any
measure. The card
[separate the stylesheet from the articles](separate-the-stylesheet-from-the-articles.md)
made the wrap toggle show always, on every block. No threshold is computed from Hack's
advance any more, so how wide a browser draws Hack cannot put the
toggle wrong; the page that measured it
(`end2end/tools/make-code-font-page.mjs`) was removed with it.

## Cautions

- Hack's advance is still used by `src/table_widths.rs`, for the code
  inside tables, when it estimates the width below which a table's
  columns are no longer readable. That is an estimate of readability,
  not a fit to the pixel, so a small difference between browsers
  matters little there; the card
  [take-the-tables-threshold-out-of-the-stylesheet](take-the-tables-threshold-out-of-the-stylesheet.md)
  may change it anyway.
- The user wondered, on 2026-12-10, whether measures of this kind could
  make sense in the build of the GitHub Pages instead, to be seen when
  there are more elements.

## References

- [Hide the wrap toggle on blocks that fit](hide-the-wrap-toggle-on-blocks-that-fit.md):
  the card whose measures this one completes.
- [Separate the stylesheet from the articles](separate-the-stylesheet-from-the-articles.md):
  the card that made this one superseded.
- [Take the tables' threshold out of the stylesheet](take-the-tables-threshold-out-of-the-stylesheet.md):
  where Hack's advance is still used.
