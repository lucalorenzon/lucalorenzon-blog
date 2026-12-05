# Check the articles' text in the build

- **Created:** 2026-11-08
- **Status:** In work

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
- **The two checks were kept together,** in this card, rather than
  checking the empty text in the articles' card: the type for the text
  is born once, with both rules.
- **The check on HTML concerns every page,** the curriculum, about and
  licence pages too, not only the articles: it is linked to the card on
  [the other pages' fields](read-page-fields-from-markdown.md).
- **The unit tests that check the real articles' content come here**
  (decided by the user on 2026-12-04, in the card
  [take the site's content from several repositories](take-content-from-several-repositories.md)):
  the other unit tests moved to articles of their own, while the checks
  on the real articles' content are taken into the build by this card.

## Questions to answer

The ones known when the card was written; there may be more.

- **How the error names the table and the column with the empty
  header,** so the author can find it in the Markdown.

  Left to the card
  [check empty table headers in the build](check-empty-table-headers-in-the-build.md),
  with the check itself (see "What it leaves").
- **Whether the other pages get the same type,** and what skipping one
  of them means.

  Left to the card
  [check the other pages' text in the build](check-the-other-pages-text-in-the-build.md),
  with the check itself (see "What it leaves").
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
  that the first two are decided on the whole text and named by the
  file alone, as a wrong field is, while the third needs to say where
  the table is, an open question, and is a matter of accessibility
  rather than of HTML coming from outside.

## Dependencies

- **This card comes before the articles leave this repository**
  (decided by the user on 2026-12-04, in the card
  [take the site's content from several repositories](take-content-from-several-repositories.md)).
  The card [fetch the articles in the build](fetch-the-articles-in-the-build.md)
  waits for this one, since without it HTML in an article fetched from
  the public repository would go unchecked.

## What it leaves

Cut on 2026-12-05, by the user:

- **The empty header cell of a table,** in the articles: card
  [check empty table headers in the build](check-empty-table-headers-in-the-build.md).
- **The check on HTML in the other pages,** the curriculum, about,
  licence, style guide and frame pages: card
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
