# Fetch the articles in the build

- **Created:** 2026-12-04
- **Status:** In work

## Why

The articles are written in the private repository
`lucalorenzon-blog-content` and published, by its workflow only, in the
public repository `lucalorenzon/blog-published-content`. This site
still builds them from its own copy in `content/articles/`, so a new
article reaches it only if someone copies it here by hand, and the two
copies can drift apart.

The user wants this repository's sessions back to the site and its
publication only, and the site not to depend on which articles it
shows: the build fetches the articles itself.

Cut on 2026-12-04 by the user from the card
[take the site's content from several repositories](take-content-from-several-repositories.md),
where the decisions behind it were taken and stay written.

## What is known

- **Decided by the user in that card** (section "Questions to
  answer"), not repeated here:
  - a step of the build fetches the articles, locally and in the
    pipeline, without credentials, since the repository is public; the
    articles are not seen in this repository's working copy;
  - the build takes the latest state of `blog-published-content`, not
    a version fixed here;
  - the sitemap's date of an article comes from the history of
    `blog-published-content`; the two articles already online take,
    once, the date of their first commit there;
  - an article's technical checks run here, on its page, since to the
    site an article is an external source.
- **The build already reads the articles from a folder**, named by the
  variable `ARTICLES_FOLDER`
  ([card](find-articles-in-content-folder.md)), so the fetched
  articles can be handed to it without a list in the code.
- **What the move breaks**, checked by the agent on 2026-12-03 and
  written in the card it comes from:
  - `scripts/content-dates/content_dates.py` dates each page from this
    repository's history; the articles' dates need the other
    repository's history, so probably its whole history, not only its
    last commit (supposed, not checked);
  - the sitemap's unit test (`src/sitemap.rs`) wants every Markdown
    file under `content/` and `src/` to be the source of exactly one
    page, apart from two files listed twice, there and in the dates
    step;
  - the workflows check out this repository seven times, four in
    `build.yml` and three in `deploy.yml`; each one that builds or
    tests the site needs the articles too.
- **The unit tests stop depending on the real articles first,** with
  articles of their own: the work kept by the card it comes from. The
  three unit tests that check the real articles' content are not
  replaced (decided by the user on 2026-12-04, in that card): the
  checks of the text go into the build first, with the card
  [check the pages' text in the build](check-page-bodies-in-the-build.md),
  and the test on the folder, `the_real_articles_folder_has_articles`,
  leaves with the articles in this card, since a missing or empty
  folder already stops the build. The sitemap's test that checks this
  repository's Markdown files also keeps the real articles until this
  card: once they leave, it no longer needs them.
- **The acceptance tests** agreed with the user on 2026-12-03 and
  revised on 2026-12-04 in the card it comes from, with their numbers
  there; reviewed when this card was taken into work (section
  "Acceptance tests"):
  - 6. This repository's build fetches the latest state of
    `blog-published-content` in a step of its own, locally and in the
    pipeline, without credentials; the articles do not appear in this
    repository's working copy.
  - 7. The site built this way has the same pages as the one built
    from `content/articles/`, except the sitemap's dates.
  - 8. The articles' dates in the sitemap come from the history of
    `blog-published-content`.
  - 10. `content/articles/` no longer exists in this repository.

## Questions to answer

The ones known when the card was written; there may be more.

- **How the step fetches the articles:** a clone with git, which
  brings the history the dates need, or another way.

  **Answered by the user on 2026-12-05.** A clone with git, and the
  articles' dates are read from that clone's history, as the dates
  step reads this repository's today. The front matter's `date` cannot
  stand in for them: it is the publication date, shown to the reader,
  while the sitemap's date is the last significant change of the text
  ([card](add-sitemap.md)). Fetching and dating therefore go together:
  without a date for every article the build stops.
- **Whether the author's machine and the pipeline change in one step
  or in two.** In the pipeline the dates are gathered by one job and
  handed to the job that builds the site; changing the build on the
  author's machine alone would leave the pipeline without dates for
  the fetched articles, unless a temporary setting kept it on
  `content/articles/`. (Added by the agent on 2026-12-05, while
  cutting the card.)

  **Answered by the user on 2026-12-05.** In one step: both places
  fetch the articles and date them from the same change, and no
  temporary setting is needed.
- **Where the fetched articles are put,** outside the working copy's
  tracked files.

  **Answered by the agent on 2026-12-05, agreed by the user.** In a
  folder under `target/`, which git already ignores, so the articles
  never become files of this repository.
- **What the build does locally without a network,** or when GitHub
  cannot be reached.

  **Answered by the user on 2026-12-05.** The articles always come
  from a git repository, whose address is a setting: GitHub's address
  of `blog-published-content` by default, and on the author's machine
  a local one (`file://`) when wanted, so the build works without a
  network. Which git operation reads it is the implementation's
  choice. Reusing the articles fetched the last time was considered
  and set aside for the local address.
- **Whether the pipeline fetches the articles once,** for example in
  the `gather-inputs` job that already runs the dates step, and hands
  them to the other jobs, or each job fetches them.

  **Answered by the agent on 2026-12-05, agreed by the user.** Once,
  in the `gather-inputs` job, which hands the articles and their dates
  together to the job that builds the site. If each job fetched them,
  an article published in between would reach the build without a
  date, and the build would stop.

## Dependencies

- The card
  [take the site's content from several repositories](take-content-from-several-repositories.md),
  for the unit tests' own articles, done first.
- The card [check the pages' text in the build](check-page-bodies-in-the-build.md),
  done first too (decided by the user on 2026-12-04): otherwise HTML
  in an article's Markdown, checked today only by unit tests on the
  real articles, would go unchecked once the articles leave.
- **The hybris PK article in `blog-published-content`.** On 2026-12-05
  the public repository held only `articles/after-save-event.md`
  (checked by the agent with a clone). The user publishes the hybris
  PK article from the private repository before the site takes its
  articles from there (said by the user on 2026-12-05); otherwise it
  would leave the site, against acceptance test 7.

## Acceptance tests

Agreed with the user on 2026-12-05, when the card was taken into work.
Tests 6, 7, 8 and 10 come from the card
[take the site's content from several repositories](take-content-from-several-repositories.md)
and keep their numbers; 6 is reworded, 19 and 20 are new.

6. The build fetches the latest state of `blog-published-content`
   with git, in a step of its own, on the author's machine and in the
   pipeline, without credentials; the articles are not among this
   repository's tracked files.
7. The site built this way has the same pages as the one built from
   `content/articles/`, except the sitemap's dates. It can be checked
   only once the hybris PK article is published there (see
   "Dependencies").
8. The articles' dates in the sitemap come from the history of
   `blog-published-content`.
10. `content/articles/` no longer exists in this repository.
19. The address of the articles' repository is a setting. With a
    local address (`file://`) the build works without a network; with
    the default address and no network, the build stops and its
    message names the setting.
20. In the pipeline, the articles and their dates come from the same
    commit of `blog-published-content`.

## References

- [Take the site's content from several repositories](take-content-from-several-repositories.md):
  the card this one was cut from, with the decisions behind it.
- [Find the articles in the content folder](find-articles-in-content-folder.md):
  the build that reads the articles from a folder.
- [Publish new articles by themselves](publish-new-articles-by-themselves.md):
  the automatic publication, which needs this card's build.
- [Add a sitemap](add-sitemap.md): why the sitemap's dates come from
  git, and the step that gathers them.
- [Check the pages' text in the build](check-page-bodies-in-the-build.md):
  the checks of the articles' text, which this card waits for.
