# Build a design system

- **Created:** 2026-11-08
- **Status:** Closed
- **Closed:** 2026-11-22

## Why

Three reasons, one older and two newer.

- **The look of the site.** When the curriculum went on the home page,
  the card
  [put the curriculum on the home page](put-curriculum-on-home-page.md)
  left a note: at the third article, the look is tied to a design
  system. The site now has two articles.
- **The tests.** The browser tests used to repeat the same checks on
  every page, and a new article added about 200 of them. ADR-004 split
  them into components, checked once, and a net of checks written once
  and run on every page; 913 tests became 227. A design system finishes
  the job: what makes a component right (the contrast of its text on
  its background, its roles, the logo) is the same wherever it appears,
  so it is tested once, like a unit test.
- **Two articles have become test pages.** Until a catalogue exists,
  the components are checked on the real article that stresses them
  most, so the tests depend on the content, which ADR-004 meant to
  avoid (see "What is known"). Editing one of these articles for
  editorial reasons can stop the build. The user's view, which this
  card adopts: the design system separates the components from the
  pages for good. Each component lives in the catalogue and is tested
  there, on cases written for the purpose; the pages, articles
  included, are left to the integration checks of the net.

Why the test pages are not built by hand first, as ADR-004 first
decided: they were meant to stop the suite growing with every article,
and the net already did that. What is left is a question of method and
two small gaps, which can wait for the catalogue rather than be built
twice. The price: until then, the two articles stay test pages.

## What is known

- **How the card changed.**
  - Opened on 2026-11-08 by the user, while classifying the browser
    tests in the card on making them check behaviour, not articles,
    since split
    ([ADR-004](../../adr/ADR-004-test-components-once-and-pages-with-a-net.md));
    in Next.
  - Merged on 2026-11-09 by the user: the components' test pages of
    ADR-004, which had no card yet, are built by this card's catalogue
    instead of by hand before it. Moved to Now, after a round of the
    refactors left waiting.
  - Changed on 2026-11-10 by the user: the catalogue is a style guide
    of our own, built with Leptos and published for the readers,
    instead of Holt or Storybook (see "Recap", "Which catalogue"); the
    spike on Holt is no longer needed. Worked on since that day.
  - Changed on 2026-11-12 by the user: the style guide is published
    only when it is complete, and the readers reach it through an
    article (see below).
- **Where the tests depended on an article** (2026-11-09):
  - `end2end/tests/support.ts`, `WORST_CASE`: the After Save Event
    article, for the text checks of `readability.spec.ts` and
    `content-layout.spec.ts`, with a guard
    (`expectWorstCaseStillWorst`) that stops the build if the article
    loses one of the kinds of element those checks look at; since
    2026-11-16 on the style guide's text page instead, and both gone
    ([card](show-the-text-elements-in-the-style-guide.md));
  - `end2end/tests/content-layout.spec.ts`: the numbered list and the
    list markers, on the After Save Event article by name; since
    2026-11-16 on the style guide's text page instead
    ([card](show-the-text-elements-in-the-style-guide.md));
  - `end2end/tests/code-blocks.spec.ts`: the wrap toggle, on both
    articles by name (`ARTICLES`), and axe on the code blocks of the
    hybris article (`AXE_ARTICLE`), with a guard of its own; since
    2026-11-15 on the style guide's code block page instead
    ([card](show-the-code-block-in-the-style-guide.md));
  - `end2end/tests/table-forms.spec.ts`: the six-column table of the
    hybris article at the width where it turns into a record viewer,
    and axe on its tables (`AXE_PAGE`); since 2026-11-15 on the style
    guide's tables page instead
    ([card](show-the-table-in-the-style-guide.md)).
- **A gap of the worst case:** level-4 headings are only in the
  curriculum, so the text checks do not see them
  ([card](check-the-layout-on-every-page-with-the-net.md)).
  Corrected on 2026-11-16: this line used to say they enter the
  overlap check of the net, but the net has no overlap check; the
  overlap check runs on the worst case only, which has no level-4
  heading, so they are checked nowhere. Closed on 2026-11-16 by the
  text elements' page, which checks the level-4 heading's underline
  ([card](show-the-text-elements-in-the-style-guide.md)).
- **A component check still run on every page:**
  `end2end/tests/tables.spec.ts` (single-value cells on one line) runs
  on every page of the built site at the four phone widths, 28 runs,
  20 of them on the five pages with no table, although ADR-004's
  census classes it as a component check; since 2026-11-15 on the
  style guide's tables page only, at the same four widths.
- **The catalogue is published** (since 2026-11-10; until then it was
  meant to stay out of the site): its pages go in the sitemap, pass the
  SEO check and are covered by the net on the live site too, like every
  other page.
- **Published when complete** (decided by the user on 2026-11-12):
  no version tag until the style guide has, besides the colours, a
  page for each of these:
  - the code block, with its wrap toggle;
  - the table, with its record viewer on narrow screens;
  - the typography: the fonts, and the elements of the text (headings
    down to level 4, paragraphs, numbered and bulleted lists), so the
    text checks leave the After Save Event article too; cut in two
    pages by the user on 2026-11-15, the elements of the text first,
    done ([card](show-the-text-elements-in-the-style-guide.md)), then the
    fonts, done
    ([card](show-the-fonts-in-the-style-guide.md)),
    and their link to the build, cut in four: the three roles in the
    stylesheet, done
    ([card](give-the-fonts-three-roles-in-the-stylesheet.md)),
    the build, done
    ([card](link-the-fonts-to-the-build.md)), the
    fonts page, done
    ([card](build-the-fonts-page-from-the-configuration.md)),
    and the measures, guarded by two cases at the limit on the code
    page, done
    ([card](measure-the-fonts-again-when-they-change.md));
  - the breakpoints, cut in two by the user on 2026-11-18: their
    values read from `config/`
    ([card](read-the-breakpoints-from-the-configuration.md)), then the
    page, with the changes whose components have no page yet
    declared as pages to come
    ([card](show-the-breakpoints-in-the-style-guide.md)).
    The page was superseded on 2026-11-21 by the finding of a spike
    ([card](try-a-breakpoint-declaration-on-the-text-column.md)):
    each component's page shows what changes in it. Its place is
    taken by two pages of components, the text column
    ([card](show-the-text-column-in-the-style-guide.md)) and the page
    frame
    ([card](show-the-page-frame-in-the-style-guide.md)),
    each after its text is made to grow within ranges the site
    injects.

  Why: the site's whole look is shown at once, and the article on it
  ([card](write-an-article-on-the-style-guide.md)) tells a
  finished work. The commits are pushed meanwhile, without a tag.
- **The readers reach it through an article** (decided by the user on
  2026-11-12): the article on the style guide is the site's third
  article, listed on the home page like the others, and leads into
  `/style-guide/`. The style guide stays a section of its own, with
  its cases written for the tests: if its pages were the article
  itself, an edit made for the text could stop the build again, as
  the two articles used as test pages did.

## Questions to answer

The ones known when the card was written, with those that came up
during the work.

- **Is a spike on Holt needed before choosing the catalogue?** Its four
  questions were about adopting Holt: licence, maturity, static HTML
  and islands, how the browser tests reach the catalogue, and
  `tailwind_fuse` against
  [ADR-001](../../adr/ADR-001-name-styles-by-visual-variant.md).

  **Answered by the user on 2026-11-10.** No: the catalogue is a style
  guide of our own. Licence and maturity are answered in "Which
  catalogue"; static HTML and islands, and how the browser tests reach
  the catalogue, are the same as for any other page of the site;
  `tailwind_fuse` does not arise without Holt.
- **Which component comes first?**

  **Answered by the user on 2026-11-10.** The colours, with the light
  and the dark scheme
  ([card](show-the-colours-in-the-style-guide.md)); done on
  2026-11-12, published in 0.12.0.
- **How does the reader reach the style guide, while the site has no
  menu yet?**

  **Answered by the user on 2026-11-12.** Through the article on it
  (see "What is known").
- **When is the style guide published?** A question that came up
  during the work.

  **Answered by the user on 2026-11-12.** Only when it is complete,
  with a page for each component listed in "What is known"; published
  in version 0.12.0 on 2026-11-22.
- **Which cases does each component need, written for the purpose, so
  that the two articles stop being test pages and their guards go
  away?**

  **Answered component by component**, for the code block, the table
  and the elements of the text, in their cards; since 2026-11-16 no
  browser test uses an article as a test page
  ([card](show-the-text-elements-in-the-style-guide.md)).
- **Does `tables.spec.ts` become a check of the table component, run
  once on its cases?**

  **Answered by the user on 2026-11-15.** Yes
  ([card](show-the-table-in-the-style-guide.md)).
- **Do the breakpoints get a page of their own?** A question that came
  up during the work.

  **Answered by a spike on 2026-11-21**
  ([card](try-a-breakpoint-declaration-on-the-text-column.md)). No:
  a component's page shows what changes in it, and nothing is
  declared; the breakpoints' page was superseded
  ([card](show-the-breakpoints-in-the-style-guide.md)).
- **Does the card stay open until the article on the style guide is
  published?** A question that came up when the style guide was
  published.

  **Answered by the user on 2026-11-22.** No: the card is closed, and
  the article is the work of its own card
  ([card](write-an-article-on-the-style-guide.md)).

## Recap

The style guide is built with Leptos in the same build as the site and
published under `/style-guide/`: an index, and one page each for the
colours, the code block, the tables, the elements of the text, the
fonts and the page frame, which shows the text column too. Each page
links to the index and back to its top. The first page was committed in
`f4125cd`, the author's texts in place of the placeholders in
`6c45eb9`, and the whole was published in version 0.12.0 (`a2e3cf9`,
tag `v0.12.0`) on 2026-11-22. Each page's own commits are in its card.

What the card was opened for is reached: since 2026-11-16 no browser
test uses an article as a test page, so the articles are content again,
and each component is tested once, on cases written for it. The
condition the user set for publishing, a page for each component listed
in "What is known", was met, with the breakpoints' page replaced by
the page frame's.

The work was done in these cards, in order:

- the colours
  ([card](show-the-colours-in-the-style-guide.md)), defined once in
  the build, which writes the stylesheet's values and checks every
  allowed pair's contrast;
- the links between the pages and the index
  ([card](link-the-style-guide-pages-to-its-index.md));
- the code block
  ([card](show-the-code-block-in-the-style-guide.md)), with its wrap
  toggle turned into an icon
  ([card](turn-the-code-wrap-toggle-into-an-icon.md)) and hidden on
  blocks that fit
  ([card](hide-the-wrap-toggle-on-blocks-that-fit.md));
- the table with its record viewer
  ([card](show-the-table-in-the-style-guide.md));
- the elements of the text
  ([card](show-the-text-elements-in-the-style-guide.md)), with the
  accessibility check made to scroll the page before measuring
  ([card](scroll-before-the-accessibility-check.md));
- the fonts, as three roles in the stylesheet
  ([card](give-the-fonts-three-roles-in-the-stylesheet.md)), written
  by the build from a configuration file
  ([card](link-the-fonts-to-the-build.md)), shown on their page
  ([card](show-the-fonts-in-the-style-guide.md)), built from the
  configuration
  ([card](build-the-fonts-page-from-the-configuration.md)), with the
  cases that stop the build when a code font moves the wrap toggle's
  threshold
  ([card](measure-the-fonts-again-when-they-change.md));
- the breakpoints read from `config/`
  ([card](read-the-breakpoints-from-the-configuration.md)), and the
  spike that replaced their page
  ([card](try-a-breakpoint-declaration-on-the-text-column.md));
- the text column, made a component
  ([card](make-the-text-column-a-component.md)) and put back into the
  page frame
  ([card](decide-whether-to-cut-the-text-column-again.md)), so its
  page joined the frame's
  ([card](show-the-text-column-in-the-style-guide.md));
- the column's text and the frame's text made to grow within injected
  ranges
  ([card](let-the-column-text-grow-within-an-injected-range.md),
  [card](let-the-frame-text-grow-within-the-injected-ranges.md));
- the page frame's page
  ([card](show-the-page-frame-in-the-style-guide.md)), with the
  frame's tests moved onto it from the home page
  ([card](move-the-frame-tests-to-its-page.md)) and the column's from
  the text page
  ([card](move-the-column-tests-to-the-frame-page.md));
- the index listing only the pages that exist
  ([card](declare-the-pages-to-come-in-the-style-guide-index.md));
- the author's texts in place of the placeholders
  ([card](write-the-style-guide-placeholder-texts.md)).

### Which catalogue

- **Chosen: a style guide of our own.** Built with Leptos in the same
  build as the site, and published under `/style-guide`, with the title
  "Style guide", for the readers like the articles. One page per
  component, each about one aspect, without frills, on made-up texts
  that show the result. Why: each component gets tests aimed at it, on
  cases written for the purpose, rendered by the same code and the same
  stylesheet as the real pages; and a change of style, one day, is made
  in one place. The card keeps the name "design system" for the work
  behind the pages: the components set apart from the pages and tested
  once.
- **Rejected: [Holt](https://holt.rs/),** the user's first choice, a
  component library (Holt Kit) and a catalogue (Holt Book) for Leptos
  0.8 and later. The licence fits: Apache 2.0 or MIT, at the user's
  choice, the same in the workspace's `Cargo.toml`, the README, the
  licence files and on crates.io. The maturity does not (checked on
  2026-11-10):
  - Holt Kit is not published: it is a reference to copy into one's own
    project, as shadcn does
    ([architecture](https://github.com/aonyx-ai/holt/blob/main/docs/docs/explanation/architecture.md)).
    The only dependency left would be Holt Book, the catalogue.
  - Versions 0.1.0 (2026-02-16), 0.2.0 and 0.2.1 (2026-03-11), none
    since ([changelog](https://github.com/aonyx-ai/holt/blob/main/CHANGELOG.md)).
  - One maintainer: 93 of the 103 commits written by people are by one
    person, and the second stopped in July 2025. The last commit by a
    person is of 2026-03-19; since then only bots updating the
    dependencies. The project is not abandoned: its author opened an
    issue on 2026-10-29.
  - 2 stars, no fork, 67 open issues
    ([repository](https://github.com/aonyx-ai/holt)); Holt Book
    downloaded about 1,100 times
    ([crates.io](https://crates.io/crates/holt-book)).
  - The crate named `holt` on crates.io is another project; Holt's
    crates are `holt-book`, `holt-cli` and `holt-macros`.
- **Rejected: Storybook,** the fall-back, which the user has used at
  work. It does not know Leptos, so it would need a bridge to show the
  HTML the site's components produce; a catalogue of our own renders
  them directly.
- **Rejected: the name "Design system" for the readers:** too big a
  name for a site of this size. "Style guide" says the same with a
  sense of proportion.

## Cautions

- **Cases written for the tests, pages written for the readers:** a
  case that stresses a component (a very long word, a six-column table
  on a narrow screen) can look odd next to the articles. Each case says
  what it puts to the test, so an extreme case reads as one. Editing a
  case of the style guide can stop the build, which is what it is for;
  editing an article should not, and a test that starts to depend on
  an article again undoes this card.

## What it leaves

- The article on the style guide, the readers' way into it
  ([card](write-an-article-on-the-style-guide.md)).
- The style guide's texts moved beside their code, as the page frame's
  already is
  ([card](move-the-style-guide-texts-beside-their-code.md)).
- Whether the logo is a component of its own, with a page
  ([card](decide-whether-the-logo-is-a-component.md)).

## References

- [Put the curriculum on the home page](put-curriculum-on-home-page.md):
  the note that tied the look to a design system at the third article.
- [Check the layout on every page with the net](check-the-layout-on-every-page-with-the-net.md):
  the gap of the level-4 headings.
- [Show the colours in the style guide](show-the-colours-in-the-style-guide.md):
  the first page.
- [Link the style guide pages to its index](link-the-style-guide-pages-to-its-index.md):
  the links between the pages.
- [Show the code block in the style guide](show-the-code-block-in-the-style-guide.md):
  the code block's page.
- [Turn the code wrap toggle into an icon](turn-the-code-wrap-toggle-into-an-icon.md):
  the wrap toggle's icon.
- [Hide the wrap toggle on blocks that fit](hide-the-wrap-toggle-on-blocks-that-fit.md):
  the wrap toggle's threshold.
- [Show the table in the style guide](show-the-table-in-the-style-guide.md):
  the table's page.
- [Show the text elements in the style guide](show-the-text-elements-in-the-style-guide.md):
  the text page, which freed the last article from the tests.
- [Scroll before the accessibility check](scroll-before-the-accessibility-check.md):
  a fix the text page brought up.
- [Show the fonts in the style guide](show-the-fonts-in-the-style-guide.md):
  the fonts' page.
- [Give the fonts three roles in the stylesheet](give-the-fonts-three-roles-in-the-stylesheet.md),
  [Link the fonts to the build](link-the-fonts-to-the-build.md),
  [Build the fonts page from the configuration](build-the-fonts-page-from-the-configuration.md),
  [Measure the fonts again when they change](measure-the-fonts-again-when-they-change.md):
  the fonts' link to the build.
- [Read the breakpoints from the configuration](read-the-breakpoints-from-the-configuration.md):
  the breakpoints' values.
- [Show the breakpoints in the style guide](show-the-breakpoints-in-the-style-guide.md):
  the page that was superseded.
- [Try a breakpoint declaration on the text column](try-a-breakpoint-declaration-on-the-text-column.md):
  the spike that superseded it.
- [Make the text column a component](make-the-text-column-a-component.md),
  [Decide whether to cut the text column again](decide-whether-to-cut-the-text-column-again.md),
  [Show the text column in the style guide](show-the-text-column-in-the-style-guide.md):
  the text column.
- [Let the column text grow within an injected range](let-the-column-text-grow-within-an-injected-range.md),
  [Let the frame text grow within the injected ranges](let-the-frame-text-grow-within-the-injected-ranges.md):
  the text that grows.
- [Show the page frame in the style guide](show-the-page-frame-in-the-style-guide.md),
  [Move the frame tests to its page](move-the-frame-tests-to-its-page.md),
  [Move the column tests to the frame page](move-the-column-tests-to-the-frame-page.md):
  the page frame's page and its tests.
- [Declare the pages to come in the style guide index](declare-the-pages-to-come-in-the-style-guide-index.md):
  the index.
- [Write the style guide placeholder texts](write-the-style-guide-placeholder-texts.md):
  the author's texts.
- [Write an article on the style guide](write-an-article-on-the-style-guide.md):
  the readers' way into the style guide, left to its own card.
- [Move the style guide's texts beside their code](move-the-style-guide-texts-beside-their-code.md):
  left to its own card.
- [Decide whether the logo is a component](decide-whether-the-logo-is-a-component.md):
  left to its own card.
