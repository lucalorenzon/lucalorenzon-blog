# Separate the stylesheet from the articles

- **Created:** 2026-12-09
- **Status:** Closed
- **Closed:** 2026-12-13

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
  - Replaced by the user on 2026-12-11: the toggle shows always, on
    every block, with no query (see the last question below).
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

  **Answered by the user on 2026-12-10.** What is no longer needed
  goes. The agent had pointed out that `code_width_em` leaves with the
  threshold, while Hack's advance stays in `src/table_widths.rs` for
  the code inside tables, and that the browser test's two cases at the
  limit ("A line that just fits", "One character too many" on the
  style guide's code page) only checked that the computed threshold
  agreed with the width the browser draws: with the scroll state, the
  browser itself says whether the block scrolls.

  **Confirmed by the user on 2026-12-10**, on the agent's reading of
  what is no longer needed: the two cases at the limit, with their
  part of the browser test; `text-rendering: geometricPrecision` on the
  code blocks, added only so that Chromium's width agreed with the
  threshold; the tool `end2end/tools/make-code-font-page.mjs`, which
  measures Hack for the threshold; and the card
  [measure-the-code-font-on-macos](measure-the-code-font-on-macos.md),
  whose purpose was the toggle. All of them go in this card. The user
  wondered whether they would make sense in the build of the GitHub
  Pages instead, to be seen later.

- **What a reader gets in a browser without the scroll-state query,**
  added on 2026-12-10. The decision of 2026-12-09 left the toggle
  hidden there, so the code only scrolls. The agent pointed out that
  this hits Safari too, so every iPhone, where narrow screens make
  more blocks scroll, and checked on 2026-12-10 in the project's
  Playwright browsers that `CSS.supports('container-type',
  'scroll-state')` is true in Chromium 159 and false in Firefox 159
  and WebKit 27.2: a browser can tell whether it knows the query.

  **Answered by the user on 2026-12-10.** Where the query is not
  supported (`@supports not (container-type: scroll-state)`), the
  toggle shows on every block. On a block that fits it does nothing,
  which is noise; losing the wrap on every iPhone costs more. This
  replaces the part of the decision of 2026-12-09 that hid it.

- **What to do about the shift the toggle causes when it appears,**
  added on 2026-12-11. The first implementation showed the toggle
  through the scroll-state query, and Chromium evaluates it a frame
  after layout: on the first frame the blocks that scroll have no
  toggle, on the next it appears, about 36 pixels tall in the flow,
  and pushes down what follows. Measured by the agent on the built
  code page on 2026-12-11: a Cumulative Layout Shift of 0.05 at 375
  pixels wide and 0.023 at 1366 (Google counts up to 0.1 as good;
  before, 0). The focus is not lost when the toggle is unchecked.
  The agent proposed taking the toggle out of the flow, preferring a
  tab on the block's top right edge, in the margin of 2.25 times the
  text size that already sits above the block. The user asked why
  hide it at all, if the space is already there. The two reasons
  written for hiding it were the space (the user's rule in
  [hide-the-wrap-toggle-on-blocks-that-fit](hide-the-wrap-toggle-on-blocks-that-fit.md))
  and the noise of a control that changes nothing, for the eyes and
  for a screen reader (the code page of the style guide); the tab
  removes the first, and the second was already accepted on
  2026-12-10 for every reader of Safari and Firefox.

  **Corrected by the agent on 2026-12-11, after the decision below.**
  The shift measured above was not the toggle's: a build of the
  version before the change gives the same values (0.050 at 375,
  0.022 at 1366), and the shifts come at 50 to 70 milliseconds, when
  the web font replaces the fallback and the text moves. The agent
  had compared with a "before" it had not measured. What did come
  from the query was the delay of a frame, seen in the browser tests:
  the test of the themes failed now and then by exactly the toggle's
  height, and needed a wait.

  **Answered by the user on 2026-12-11.** The toggle shows always, on
  every block, as a tab in the margin above the block. The
  scroll-state query, the rule for browsers without it and the shift
  go; every browser behaves the same. This replaces the decision of
  2026-12-09 on the scroll state and the answer of 2026-12-10 on
  browsers without the query.

  **Revised by the user on 2026-12-11, after the screenshots of the
  tab.** The tab was ugly: it drew the eye away from the content, and
  its function was hard to grasp, an unusual pattern. Of the three
  alternatives the agent gave (the look from before, always shown;
  the look from before, hidden where the block fits, through the
  scroll-state query; a bar on top of each block, as on documentation
  sites), the user chose the first: the toggle shows always, inside
  the block, at its top left above the code, as before this card.
  Blocks that fit get the toggle's band too.

## Dependencies

- None known before it starts. The card
  [publish-new-articles-by-themselves](publish-new-articles-by-themselves.md)
  waits for this one and for the two cut from it.

## Acceptance tests

Agreed with the user on 2026-12-10, revised with the user on
2026-12-11 when the toggle came to show always, inside the block as
before.

Behaviour, in Chromium (the browser tests):

1. At every column width of the style guide's code page, every code
   block shows the toggle, inside the block at its top left, above
   the code, as the blocks that scrolled showed it before the change:
   it covers no line of code and is not cut. The two cases at the
   limit are gone.
2. The long line, the nested indentation and the tabs scroll sideways;
   checking the toggle wraps their lines and they no longer scroll,
   unchecking it brings the scroll back. The short block and the block
   with a blank line fit, with the toggle checked or not.
3. The toggle stays in view while the code scrolls sideways.
4. Every other browser test of the toggle passes: Tab and Space, the
   icon, the colours, forced colours, copying the code, the indent of
   wrapped lines, axe, the contrast, and the focus outline whole
   inside the scroller and the page.

Checked once by hand by the agent:

5. In Firefox and in WebKit the page behaves as in Chromium. In
   Chromium, the layout shift measured at load (Cumulative Layout
   Shift) is the same as before the change: the toggle adds none,
   since it is there from the first frame.
   Proposed by the agent on 2026-12-11 instead of "is zero", after the
   agent found that the shift at load comes from the web font; agreed
   by the user on 2026-12-12.

Independence from the articles:

6. The HTML of a code block carries no threshold class, and the list
   of classes written for Tailwind holds no `/code:wrap-shown` (unit
   tests of `src/markdown.rs`).

Clean-up:

7. Gone: the two cases at the limit from the code page, their part of
   the browser test, `text-rendering: geometricPrecision`,
   `code_width_em` with its constants, the tool
   `end2end/tools/make-code-font-page.mjs`, the scroll-state query,
   the rule for browsers without it, and the wait of two frames added
   to `end2end/tests/themes.spec.ts` if it is no longer needed. The
   browser tests' README and the stylesheet's comments describe the
   new behaviour, and `end2end/tests/readme.spec.ts` passes.
8. The note of 2026-11-04 in
   `docs/adr/ADR-001-name-styles-by-visual-variant.md` says that the
   exception now holds for the tables only; the cards
   [measure-the-code-font-on-macos](measure-the-code-font-on-macos.md)
   and
   [test-the-wrap-toggle-without-the-scroll-state-query](test-the-wrap-toggle-without-the-scroll-state-query.md)
   are closed as superseded.

Before the commit, the agent shows the user screenshots of the real
page, on a phone and on a laptop, beside those of the page before the
change.

## Recap

The code blocks no longer tie the stylesheet to the articles: the wrap
toggle shows always, on every block, inside it at its top left above
the code, in every browser, and the build no longer writes a
`@max-[Wem]/code:wrap-shown` class for each block (`2f6c800`). One
fixed rule of the stylesheet serves every block. The tables, the
indents and the record viewer still put classes in the list, and are
the two cards in "What it leaves".

The way there changed twice. The card started from a scroll-state
query, which hid the toggle where the block fits, with a fallback that
showed it everywhere in browsers without the query; it ended with no
query at all, after a tab outside the block was tried and rejected
(see the last question). The card was taken into work and cut in
`29485d7`, its acceptance tests were agreed in `3da06bf`, and the
toggle came to show always in `3fb419a`.

What existed only for the threshold left with it, in `2f6c800`:
`code_width_em` with its constants, the two cases at the limit on the
style guide's code page with their part of the browser test,
`text-rendering: geometricPrecision` on the code blocks, and the tool
`end2end/tools/make-code-font-page.mjs`. The card
[measure-the-code-font-on-macos](measure-the-code-font-on-macos.md)
was closed as superseded in the same commit, and
[test-the-wrap-toggle-without-the-scroll-state-query](test-the-wrap-toggle-without-the-scroll-state-query.md)
in `3fb419a`. The style guide's code page now says, in the author's
words, why the toggle shows on a block that fits. The note in
`docs/adr/ADR-001-name-styles-by-visual-variant.md` says that the
exception of 2026-11-04 holds for the tables only.

Every acceptance test passes. Tests 1 to 4 and 6 to 7 are checked by
the unit tests and the browser tests, run on 2026-12-13 before the
commit (442 unit tests, 331 browser tests passed and 1 skipped).
Test 5 was checked by hand on 2026-12-11 in Firefox and WebKit, and
by measuring the layout shift at load in Chromium, before and after
the change.

## Cautions

- The page still shifts at load: a Cumulative Layout Shift of about
  0.05 at 375 pixels wide and 0.02 at 1366, measured on the style
  guide's code page on 2026-12-11, before and after this card alike.
  It comes from the web font replacing the fallback, between 50 and 70
  milliseconds after load, not from the toggle.
- Blocks that fit now carry the toggle's band above the code, so they
  are taller than before by the toggle's height.
- Hack's advance is still written in `src/table_widths.rs`, for the
  code inside tables.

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
- **What the screen reader check does about the toggle,** which its
  browser, Firefox ESR, would not have shown with the scroll-state
  query, and which since 2026-12-11 it meets on every block, as every
  reader does. Went to
  [update-screen-reader-check-for-english-site](update-screen-reader-check-for-english-site.md),
  which already carries the toggle's acceptance test on the screen
  reader.
- **An automatic test of the toggle without the query,** in Firefox
  or WebKit. Went on 2026-12-10 to
  [test-the-wrap-toggle-without-the-scroll-state-query](test-the-wrap-toggle-without-the-scroll-state-query.md),
  closed as superseded on 2026-12-11, when the query left.

## References

- [publish-new-articles-by-themselves](publish-new-articles-by-themselves.md):
  the card this one was cut from, waiting for it.
- [take-the-tables-threshold-out-of-the-stylesheet](take-the-tables-threshold-out-of-the-stylesheet.md)
  and
  [take-the-code-indents-and-viewer-sizes-out-of-the-stylesheet](take-the-code-indents-and-viewer-sizes-out-of-the-stylesheet.md):
  the rest of the list, cut from this card.
- [test-the-wrap-toggle-without-the-scroll-state-query](test-the-wrap-toggle-without-the-scroll-state-query.md):
  opened for an automatic test without the query, superseded.
- [refresh-stylesheet-after-a-new-version](refresh-stylesheet-after-a-new-version.md):
  the readers' cache of a stylesheet that changes.
- [update-screen-reader-check-for-english-site](update-screen-reader-check-for-english-site.md):
  carries the toggle's acceptance test on the screen reader.
- [measure-the-code-font-on-macos](measure-the-code-font-on-macos.md):
  the measure of the code font, which the toggle may no longer need.
- [turn-the-code-wrap-toggle-into-an-icon](turn-the-code-wrap-toggle-into-an-icon.md):
  the toggle as it was before this card.
- [hide-the-wrap-toggle-on-blocks-that-fit](hide-the-wrap-toggle-on-blocks-that-fit.md):
  the rule that hid the toggle where the block fits, which this card
  dropped.
