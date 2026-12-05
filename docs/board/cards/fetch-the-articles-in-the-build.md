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
  there, to be reviewed when this card is taken into work:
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
- **Where the fetched articles are put,** outside the working copy's
  tracked files.
- **What the build does locally without a network,** or when GitHub
  cannot be reached.
- **Whether the pipeline fetches the articles once,** for example in
  the `gather-inputs` job that already runs the dates step, and hands
  them to the other jobs, or each job fetches them.

## Dependencies

- The card
  [take the site's content from several repositories](take-content-from-several-repositories.md),
  for the unit tests' own articles, done first.
- The card [check the pages' text in the build](check-page-bodies-in-the-build.md),
  done first too (decided by the user on 2026-12-04): otherwise HTML
  in an article's Markdown, checked today only by unit tests on the
  real articles, would go unchecked once the articles leave.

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
