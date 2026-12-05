# Check the articles' text in the build

- **Created:** 2026-11-08
- **Status:** Closed
- **Closed:** 2026-12-05

## Why

Opened by the user while reviewing the code of the card on the
articles' front matter
([card](read-article-fields-from-front-matter.md)).

With the articles' card, an article is built only from a file whose
front matter is valid, but its text, the Markdown after the front
matter, is a plain string that nothing checks:

- **an empty text** is not checked anywhere: an article with a valid
  front matter and no text would become an empty page;
- **HTML in the text** is checked only by unit tests on the real files
  (`src/markdown.rs`, `src/article_page.rs`). In the pipeline the tests
  run before the build, so a page with HTML cannot be published; on the
  author's machine the build writes the page anyway, and only running
  the tests shows the problem;
- **an empty header cell of a table** is not checked anywhere (added
  on 2026-11-09, by the user, in the card
  [check accessibility on every page with the net](check-accessibility-on-every-page-with-the-net.md)).
  Markdown allows a header row such as `| | Value |`; the build
  writes an empty header, and in the record viewer an empty label, so
  a screen reader hears a value without knowing what it is. Empty data
  cells stay allowed, as today (the viewer shows a dash). axe's rule
  for it, `empty-table-header`, is a best practice, run only by the
  on-demand check (`end2end/tools/check-axe-best-practices.mjs`), not
  by the tests: a rule in the build guarantees it for every article,
  so no browser test is needed.

The user wants all three checked in the build, with the same rule as a
missing or wrong field: on the author's machine the article is skipped
and listed, in the pipeline the build stops
([card](read-article-fields-from-front-matter.md), "What does
the build do when a field is missing or wrong?").

## What is known

- **Following "parse, don't validate",** as for the front matter's
  fields: a type for the text, built with `TryFrom`, which can hold
  only a text that is not empty and has no HTML; the article's error
  gains the text's errors next to the front matter's. A third rule
  joined them on 2026-12-05, decided by the user: the text does not
  start with a line `---`, which would be a second front matter (see
  the last question below).
- **The checks on the text were kept together,** in this card, rather
  than checking the empty text in the articles' card: the type for the
  text is born once, with all its rules.
- **The check on HTML concerns every page,** the curriculum, about and
  licence pages too, not only the articles: it is linked to the card on
  [the other pages' fields](read-page-fields-from-markdown.md). The
  other pages left this card with the cut (see "What it leaves").
- **The unit tests that check the real articles' content come here**
  (decided by the user on 2026-12-04, in the card
  [take the site's content from several repositories](take-content-from-several-repositories.md)):
  the other unit tests moved to articles of their own, while the checks
  on the real articles' content are taken into the build by this card.

## Questions to answer

The ones known when the card was written; there may be more.

Two questions known from the start, on the empty table headers and on
the other pages, left with the cut and are listed in "What it leaves".

- **What happens to the unit tests that check HTML today:** removed, or
  kept as a check on the real files.

  **Answered by the user on 2026-12-05, for the articles.** The only
  such test on the articles,
  `the_body_of_every_real_article_has_no_raw_html_and_no_front_matter`
  in `src/article_page.rs`, checks two things: that the text holds no
  HTML, and that it does not start with a line `---`. The agent noted
  that the second check was not in the card, so nobody would make it
  once the test left with the real articles: an article starting that
  way would show a horizontal line followed by its fields as text.
  Both checks go into the build, and the test is removed. The unit
  tests on the other pages' HTML go with them to their card.
- **What is done before the articles leave this repository.** Came up
  on 2026-12-05, when the card was taken into work: it held three
  checks over two kinds of page, with different urgency. The articles
  are about to come from another repository, and the card
  [fetch the articles in the build](fetch-the-articles-in-the-build.md)
  waits for this one; the other pages stay here, read with
  `include_str!`, so nothing can skip them, and unit tests that run
  before the build in the pipeline already keep their HTML off the
  site.

  **Answered by the user on 2026-12-05.** The articles first; the
  other pages can wait. Among the articles' checks, the empty text and
  the HTML now; the empty table header can wait. The agent had noted
  that the first two are decided on the whole text, while the third
  needs to say where the table is, an open question, and is a matter
  of accessibility rather than of HTML coming from outside. Corrected
  by the agent the same day: it had said the first two are named by
  the file alone, as a wrong field is, but a field the YAML reader
  finds wrong is named by its line and column; the empty text is
  named by the file, the HTML by its line (acceptance test 2).

## Dependencies

- **This card comes before the articles leave this repository**
  (decided by the user on 2026-12-04, in the card
  [take the site's content from several repositories](take-content-from-several-repositories.md)).
  The card [fetch the articles in the build](fetch-the-articles-in-the-build.md)
  waits for this one, since without it HTML in an article fetched from
  the public repository would go unchecked.

## Acceptance tests

Agreed with the user on 2026-12-05. The article's text is what
follows its front matter.

The rules on the text:

1. A text that is empty, or holds only spaces and blank lines, is an
   error of the article; the message names the file.
2. A text that holds HTML, as a block or inline, is an error of the
   article; the message names the file and the line, counted in the
   file's lines as for the front matter, and quotes the HTML found.
   When there is more than one, the first is enough.
3. What looks like HTML but is not is no error: a tag inside a code
   block or inline code, and an address between angle brackets such as
   `<https://example.org>`.
4. A text whose first line that is not blank is `---` is an error of
   the article, since it would be a second front matter; the message
   names the file and the line. Blank lines before it count, unlike the
   unit test it replaces, which looked at the first character only: a
   front matter pasted twice easily has a blank line before it.

What the build does, as for a wrong field:

5. On the author's machine an article with one of these errors is
   skipped and listed in the summary; in the pipeline the build stops.

The code and its tests:

6. The unit test
   `the_body_of_every_real_article_has_no_raw_html_and_no_front_matter`
   is removed; each rule has its unit tests on the test articles, in
   memory.
7. The site built is identical, byte for byte, to the one built
   before, since the real articles already follow every rule.
8. Every check of `build.yml` passes: formatting, clippy, unit tests,
   type check, browser tests.

## Recap

The card was taken into work and translated into the current format
(`41130a8`), cut (`32df0e1`) and given its acceptance tests
(`90abba9`), all on 2026-12-05.

### What the build checks now

Written by a sub-agent on Sonnet and reviewed by the agent (`7dfbfc5`).
An article's text is a type of its own, `ArticleText` in
`src/article_page.rs`, built with `TryFrom` and holding only a text
that follows the three rules: not empty, no HTML, no line `---` as its
first line that is not blank. An article's error is now either a
problem of its front matter or of its text, and a text's error follows
the same path as a wrong field. The HTML is looked for with the same
reader and options that write the page; the unit test it replaces used
a reader without tables. Nine unit tests on the test articles cover
the rules; the test on the real articles' text is removed. Two
descriptions of where HTML is checked were brought up to date, in
`CLAUDE.md` ("Stack") and in the comment of the other pages' test in
`src/markdown.rs`.

### How it was checked

Every acceptance test holds, checked again by the agent after the
sub-agent: formatting, clippy, 444 unit tests, the type check and 331
browser tests pass (one skipped, as before), and the site built is
identical, byte for byte, to a copy taken before the work. Test 5 was
also tried on a real build: a copy of the articles' folder with an
article holding `<b>bold</b>`, read through `ARTICLES_FOLDER`, was
skipped and listed by the local build, and stopped the build run as
the pipeline runs it (exit 1), both naming the file's line 7.

## Cautions

- **Only the first problem of an article is reported,** in this order:
  an empty text, a second front matter, HTML. As for the front matter,
  fixing one may show the next.
- **The HTML quoted is the first piece the reader gives:** the opening
  tag alone for inline HTML (`<b>` in `<b>bold</b>`), the first line
  for a block of several lines.
- **An article cannot open with a horizontal line:** a `---` as the
  first line that is not blank of its text is always taken for a second
  front matter.

## What it leaves

Cut on 2026-12-05, by the user:

- **The empty header cell of a table,** in the articles, with the
  question of how the error names the table and the column, so the
  author can find it in the Markdown: card
  [check empty table headers in the build](check-empty-table-headers-in-the-build.md).
- **The check on HTML in the other pages,** the curriculum, about,
  licence, style guide and frame pages, with the questions whether they
  get the same type for their text and what skipping one of them
  means: card
  [check the other pages' text in the build](check-the-other-pages-text-in-the-build.md).

## References

- [Read the article fields from the front matter](read-article-fields-from-front-matter.md):
  where the card was opened, and the rule for a wrong field that this
  card follows.
- [Check accessibility on every page with the net](check-accessibility-on-every-page-with-the-net.md):
  where the empty table header was added.
- [Read the other pages' title and description from the Markdown](read-page-fields-from-markdown.md):
  the other pages, which the check on HTML concerns too.
- [Take the site's content from several repositories](take-content-from-several-repositories.md):
  the decision on the unit tests and on the order.
- [Fetch the articles in the build](fetch-the-articles-in-the-build.md):
  waits for this card.
- [Check empty table headers in the build](check-empty-table-headers-in-the-build.md):
  cut from this card.
- [Check the other pages' text in the build](check-the-other-pages-text-in-the-build.md):
  cut from this card.
