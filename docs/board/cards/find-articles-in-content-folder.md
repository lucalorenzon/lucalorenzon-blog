# Find the articles in the content folder

- **Created:** 2026-11-08
- **Status:** Closed
- **Closed:** 2026-12-04

## Why

With the articles' card, an article's title, description and date come
from its Markdown file, but the list of articles is still written in
the code: `ARTICLE_FILES` in `src/article_page.rs` names each file, its
address, and reads it with `include_str!`. A new article means editing
the code.

The user wants the build to find the articles by reading
`content/articles/` when it runs, instead of a list wired into the
code. It is a step towards the model the user aims at (2026-11-07,
while making the [sitemap](add-sitemap.md)): the
build goes through every `.md` file under `content/`, reads its front
matter and its date of last change, and writes both the page and its
sitemap entry.

Taken into work by the user on 2026-12-04, before the card
[take the site's content from several repositories](take-content-from-several-repositories.md):
that card's build takes the latest state of a public repository of
the articles, so while the list stays in the code, a new article
published there would not reach the site without a change of code
here. The site should not depend on which articles it shows.

## What is known

- **How the card changed.** Opened on 2026-11-08 by the user, while
  reviewing the code of the card on the articles' front matter
  ([card](read-article-fields-from-front-matter.md)); in the plan's
  Next. Taken into work on 2026-12-04, and translated into the current
  format of cards that day: its old "Known from the start" is now
  "What is known", its old "Questions" are now "Questions to answer".
- **Kept apart from the slug,** by the user: finding the files and
  taking the address from a slug are two decisions
  ([card](take-page-addresses-from-slug.md)). Until that card, the
  address has to come from somewhere else, for example the file's name.
- **The text is read when the build runs, not when it is compiled:**
  today `include_str!` puts it in the program, so a missing file is a
  compile error; read from the folder, it becomes an error of the
  build, which needs a rule of its own, and the build needs to know
  where `content/` is.
- **Files in `content/` that are not pages,** `README.md` and
  `LICENSE-MIT-0`, are on an exclusion list, written twice today: in
  `src/sitemap.rs`'s tests and in `scripts/content-dates/content_dates.py`.
- **The articles' rule for a missing or wrong field** applies to every
  file found ([card](read-article-fields-from-front-matter.md)).

## Questions to answer

The ones known when the card was written; there may be more.

- Where the address comes from until the slug's card: the file's name,
  or something else.

  **Answered by the user on 2026-12-04.** The file's name, until the
  slug's card: `after-save-event.md` gives `articles/after-save-event.html`,
  as the two addresses written by hand today already do, so no page
  online changes. Accepted risk: once the articles live in another
  repository, renaming a file there changes the public address and
  breaks the links already shared, and the build here sees only an
  article gone and a new one.
- What the build does with a file in `content/articles/` that is not an
  article, or a folder with no articles at all.

  **Answered in part by the user on 2026-12-04.** A folder that is
  empty or missing is an error, and the build stops, on the author's
  machine too. The agent noted that the two rules for a wrong article
  (skipped on the author's machine, a stop in the pipeline) keep the
  rest of the site visible while an article is written, which an empty
  folder does not need. Why it is an error: once the build takes the
  latest state of the public repository, a wrong publication could
  empty the folder, and a site with no articles would be built and
  published with nothing to tell. A `.md` file with a wrong front
  matter keeps the rule of the
  [front matter's card](read-article-fields-from-front-matter.md).

  **Answered by the user on 2026-12-04.** A file that is not a `.md`
  is reported with a warning, and the build goes on: by mistake it may
  be a misspelt article, but one day it may be an article's own file,
  such as an image. Articles with files of their own, an article
  becoming a folder, are the card
  [make an article a folder with its own files](make-an-article-a-folder-with-its-own-files.md),
  kept out of this one.
- Whether only the articles are found this way, or the other pages
  too.

  **Answered by the user on 2026-12-04.** The articles only. Moving
  the other pages (the curriculum, the information pages, the style
  guide's texts) is the card
  [take the other pages' text from their sources](take-the-other-pages-text-from-their-sources.md),
  in the plan's Later; no new card is needed.
- **Where the build learns the articles' folder.** Came up on
  2026-12-04: after the card on the content's sources, the articles
  will not be in `content/articles/` but where a step of the build puts
  them. The agent's reading, not agreed yet: the build receives the
  folder from outside, as it already receives the dates' file
  (`CONTENT_DATES_FILE`), instead of `content/articles/` written in the
  code.

  **Answered by the user on 2026-12-04.** As the build already
  receives its two files from outside: an environment variable names
  the folder (for example `ARTICLES_FOLDER`), set by
  `scripts/build-site.sh` to `content/articles/` when it is not set,
  until the card on the content's sources sets it to the folder its
  step fetches. One difference from the other two: a missing dates'
  file is a warning on the author's machine, a missing articles'
  folder stops the build everywhere.

## Acceptance tests

Agreed with the user on 2026-12-04, for the whole card, done as one
slice.

1. The site built has the same pages and the same sitemap as before,
   and no list of articles is written in the code.
2. A valid `.md` file added to the folder gives its page at
   `articles/<name>.html` and its sitemap entry, with no change of
   code.
3. When the variable is not set, the build stops and names the
   variable, everywhere.
4. When the folder does not exist or holds no `.md` file, the build
   stops and names the folder, everywhere. A folder holding only files
   that are not `.md` counts as empty.
5. A file or a subfolder that is not a `.md` is reported with a warning
   naming it, and the build goes on with the same pages. A subfolder,
   which may one day be an article made a folder, gets the same warning
   as a file.
6. A `.md` with a wrong front matter keeps its rule: skipped with a
   warning on the author's machine, a stop in the pipeline.

## Recap

Done in one slice, commit `563d138`: the code written by a sub-agent on
Claude Sonnet 5.5, reviewed by the agent, who ran every check again.

### What the build does now

- `src/articles_folder.rs` reads the folder named by `ARTICLES_FOLDER`:
  every `.md` file is an article, its page is
  `articles/<name without .md>.html`, its source the folder as named
  followed by the file's name, so with `content/articles` the sitemap's
  dates are found as before. The entries are sorted by name, and no
  subfolder is entered.
- It stops the build, everywhere, when the variable is not set, the
  folder does not exist, the path is not a folder, or the folder holds
  no `.md` file; every other entry gets the warning "… is not a `.md`
  file; it is left out of the site". The message for a path that is
  not a folder was separated from the missing folder's during the
  review.
- `scripts/build-site.sh` sets `ARTICLES_FOLDER` to `content/articles`
  when it is not set, and stops when it names no existing folder.
- `ARTICLE_FILES` and its `include_str!` are gone; the unit tests read
  the real articles from `content/articles/` through the same function
  (`real_article_files()` in `src/article_page.rs`).

### How the acceptance tests were checked

1. The site was built before the change and after it: `diff -r` found
   no difference, sitemap included. No article's name is left in the
   code outside the tests.
2. A unit test, and one build by hand on a folder with a third article:
   its page and its sitemap entry were written.
3. to 6. Unit tests on temporary folders, and one run of the built
   program for each message.

All the pipeline's checks passed on the agent's machine: formatting,
Clippy, 446 unit tests, the build, the browser tests' types, 331
browser tests (one skipped, as before).

## Cautions

- **The articles' addresses and sources are leaked** with `Box::leak`
  in `ArticleFile::new`, because pages, sitemap and errors hold
  `&'static str`. Accepted by the user on 2026-12-04 as temporary; the
  card [separate the domain from the adapters](separate-the-domain-from-the-adapters.md)
  records it, to be removed there. It would matter if the build ever
  ran in a process that stays alive.
- **A file's name is the public address:** renaming an article's file
  changes its address, and a name with spaces or unusual characters
  goes into the address as it is, until the card
  [take the pages' addresses from a slug, with redirects](take-page-addresses-from-slug.md).
- **A word in a comment of `src/` can change the stylesheet:** during
  the work, "absolute path" in a comment added an `.absolute` rule. The
  card [let Tailwind read only the presentation](let-tailwind-read-only-the-presentation.md)
  records it.

## What it leaves

- **An article's own files,** such as its images: the card
  [make an article a folder with its own files](make-an-article-a-folder-with-its-own-files.md).
- **The leak above:** the card
  [separate the domain from the adapters](separate-the-domain-from-the-adapters.md).

## References

- [Add a sitemap](add-sitemap.md): where the user described the model
  this card is a step towards.
- [Read the articles' title, description and date from the front matter](read-article-fields-from-front-matter.md):
  where this card was opened, and the rule for a wrong field.
- [Take the pages' addresses from a slug, with redirects](take-page-addresses-from-slug.md):
  the decision kept apart from this one.
- [Take the site's content from several repositories](take-content-from-several-repositories.md):
  the card that waits for this one.
- [Take the other pages' text from their sources](take-the-other-pages-text-from-their-sources.md):
  the other pages, left out of this card.
- [Make an article a folder with its own files](make-an-article-a-folder-with-its-own-files.md):
  the files of an article, left out of this card.
- [Separate the domain from the adapters](separate-the-domain-from-the-adapters.md):
  where the leaked strings are to be removed.
- [Let Tailwind read only the presentation](let-tailwind-read-only-the-presentation.md):
  the comment that added a rule to the stylesheet.
