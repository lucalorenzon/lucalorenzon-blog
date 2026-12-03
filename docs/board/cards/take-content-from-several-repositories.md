# Take the site's content from several repositories

- **Created:** 2026-10-31
- **Status:** In work

## Why

The site's content is written elsewhere: the curriculum in its own
repository, the articles in other repositories. For the first increment
the curriculum's site version is copied into this repository by hand,
because fetching it during the build would bring in permissions and
credentials (the curriculum's repository is private), too much for that
card.

As more sources arrive, copying by hand will not scale: each copy can
drift from its source, and nothing tells when it has.

Taken into work by the user on 2026-12-03, for the articles: while
they were written here, drafts sat uncommitted in the working copy
(the build turns every Markdown file of `content/` into a page, so a
draft cannot be committed there), and the working sessions mixed the
writing of the articles with the site's technical work. The user wants
the articles out of this repository, and its sessions back to the
site and its publication only.

## What is known

- **How the card changed.** Opened on 2026-10-31 by the user, while
  the card [put the curriculum on the home page](put-curriculum-on-home-page.md)
  was being worked on; in the plan's Later. Taken into work on
  2026-12-03, in place of the card
  [write an article on the style guide](write-an-article-on-the-style-guide.md),
  closed that day as cut. Translated into the current format of cards
  that day: its old list of questions is now "Questions to answer".
- **The scope: the articles only** (agreed by the user on 2026-12-03).
  The curriculum, the information pages and the style guide's texts
  stay in this repository for now (see "What it leaves").
- **The build reads the articles from another repository** (chosen by
  the user on 2026-12-03, over keeping a copy of each published article
  here, copied by hand as the curriculum is).
- **Two repositories, one private and one public** (decided by the
  user on 2026-12-03). Only the drafts need to stay private; the
  published articles are public anyway, under CC BY 4.0. So:
  - `lucalorenzon-blog-content`, private, created on 2026-08-23 by the
    attempt dropped on 2026-10-26, is the workshop of the articles:
    drafts, research notes, the cards of the articles being written;
  - a new public repository, not created yet, holds the published
    articles only, and the build reads it without credentials.
- **Nobody commits to the public repository by hand, the owner
  included** (decided by the user on 2026-12-03): only a workflow of
  the private repository does. So the public repository's first
  content, its README and its licences too, comes through that
  workflow, and everything public has its source in the private
  repository: a folder there, for example `published/`, copied as it
  is by the workflow, apart from the drafts' folder, which it never
  touches.
- **The one secret this brings:** the private workflow needs a
  credential that can write to the public repository. The narrowest
  known to the agent is a deploy key with write access, valid for that
  repository only, kept as a secret of the private repository, with a
  ruleset on the public repository's main branch that lets only that
  key through. The project already uses rulesets for its version tags
  ([card](separate-build-from-deploy.md)). Whether a deploy key can be
  a ruleset's only bypass is not checked yet.
- **Publishing an article takes two steps:** the private workflow
  brings it to the public repository; then, here, the version of the
  articles the build reads is moved, and a version tag publishes it. So
  the site still never publishes what was not tested. Linking the two
  steps automatically may come later.
- **What the build assumes today, which the move breaks** (checked by the agent
  on 2026-12-03):
  - `ARTICLE_FILES` in `src/article_page.rs` lists the articles and
    compiles them into the program with `include_str!` from
    `content/articles/`; this still works with another repository if
    its files sit at a fixed path when the program is compiled. Reading
    them when the build runs is a card of its own
    ([card](find-articles-in-content-folder.md)).
  - `scripts/content-dates/content_dates.py` dates each page from the
    last commit of its Markdown file in this repository's history; the
    articles' dates must come from the other repository's history, and
    an article moved there restarts its history on the day of the move,
    which would change its date in the sitemap with no change of text.
  - The sitemap's unit test (`src/sitemap.rs`) requires every Markdown
    file under `content/` and `src/` to be the source of exactly one
    page, except `content/README.md` and `content/LICENSE-MIT-0`, a
    list written twice, there and in the dates step.
  - The workflows check out this repository seven times, four in
    `build.yml` and three in `deploy.yml`; each one that builds or
    tests the site would need the articles too.
- **The first step, done on 2026-12-03:** the drafts and the research
  note moved to the private repository, whose README was rewritten
  (its commit `47e98d8`); here, nothing is left outside git.

## Questions to answer

The ones known when the card was written, with those that came up
when it was taken into work; there may be more.

- **How the build gets each source:** download, git submodule, a
  package, a release file? Which of them work with a private
  repository, and with which credentials?

  **Answered in part by the user on 2026-12-03.** For the articles,
  the source is a public repository, so no credentials. A git
  submodule or a reference written in a file, read by the build,
  is still to be chosen.
- **Who cleans a source of personal data before it is published:** the
  source repository, or this build?
- **How the site tells which version of each source it shows.**
- **How the home page's date of last change is found, for the
  sitemap.** Noted here by the user on 2026-11-06.

  **Moved by the user on 2026-11-07** to a card of its own,
  [give the home page a date in the sitemap](date-the-home-page-in-the-sitemap.md).
- **What the public repository is called.**
- **When the private workflow runs:** at every push to its main branch
  that touches the published folder, or only when the author starts it.
- **Whether a deploy key can be the only bypass** of the public
  repository's ruleset, so that the owner is blocked too.
- **What dates the two articles already published keep** in the
  sitemap once they move.

## Dependencies

- The private repository `lucalorenzon-blog-content`, where the
  workflow that writes to the public repository lives.

## What it leaves

- **The curriculum, the information pages and the style guide's
  texts:** the card
  [take the other pages' text from their sources](take-the-other-pages-text-from-their-sources.md).

## References

- [Put the curriculum on the home page](put-curriculum-on-home-page.md):
  where this card was opened.
- [Write an article on the style guide](write-an-article-on-the-style-guide.md):
  the card this one took the place of, closed as cut.
- [Find the articles in the content folder](find-articles-in-content-folder.md):
  reading the articles when the build runs, instead of a list in the
  code.
- [Give the home page a date in the sitemap](date-the-home-page-in-the-sitemap.md):
  the question moved out of this card.
- [Separate the build from the deploy, publish from a tag](separate-build-from-deploy.md): the
  rulesets on the version tags, and the rule that real articles would
  live in a separate repository.
- [Take the other pages' text from their sources](take-the-other-pages-text-from-their-sources.md):
  what the cut took out of this card.
