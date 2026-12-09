# Publish new articles by themselves

- **Created:** 2026-12-04
- **Status:** In work

## Why

Once the build fetches the latest state of the public repository
`lucalorenzon/blog-published-content`, a new article published there
still reaches the site only with the next version of the site, tagged
by hand. The user wants a new article online by itself, right after
its publication in the public repository, with no act in this
repository: the articles travel on their own, and versions keep
describing the site's changes.

Cut on 2026-12-04 by the user from the card
[take the site's content from several repositories](take-content-from-several-repositories.md),
where the decisions behind it were taken and stay written.

## What is known

- **Decided by the user in that card** (section "Questions to
  answer"), not repeated here in full:
  - the automatic publication builds the last released version of the
    site, its last tag `vX.Y.Z`, never `main`, with the latest state of
    the articles, runs every test and publishes exactly what it tested;
  - a scheduled workflow of this repository looks at intervals whether
    the public repository changed: a delay of a few minutes is fine,
    and no credential is wanted; the risk that GitHub disables it after
    60 days without activity in this repository is accepted;
  - the notes of the current version's Release name the commit of the
    articles online, and only the current state is kept: each
    publication updates that Release and replaces its zip;
  - after a failure nothing is published; the workflow stops trying
    after the third failure on the same state of the articles and the
    same version of the site, counted by the artifacts each attempt
    uploads, kept 90 days; the user restarts it by hand from the
    Actions tab.
- **The acceptance tests** agreed with the user on 2026-12-03 and
  revised on 2026-12-04 in the card it comes from, with their numbers
  there, to be reviewed when this card is taken into work:
  - 9. A new state of `blog-published-content` goes online by itself,
    with no act in this repository: the scheduled workflow builds the
    last released version of the site (its last tag `vX.Y.Z`), never
    `main`, runs every test, publishes exactly what it tested, and the
    notes of the current version's Release name the commit of the
    articles now online.
  - 11. When the automatic publication fails, nothing is published: the
    site online and the Release's notes stay as they were.
  - 12. After three failures on the same state of
    `blog-published-content` and the same version of the site, the
    scheduled workflow tries no more; a run started by hand from the
    Actions tab tries again.

## Questions to answer

The ones known when the card was written; there may be more.

- **How often the scheduled workflow looks,** within the few minutes
  accepted.
- **How it builds and publishes a released version,** reusing what
  `.github/workflows/deploy.yml` does for a tag or not.

  **Answered by the user on 2026-12-09, in part.** Neither the build
  nor the deploy as they are: both are revised, and the software is
  separated from the data.
  - This repository becomes the repository of the site's generator.
    Its build is the build of the software: it checks and tests the
    generator, and on a version tag it packages it and attaches the
    package to the version's Release. It no longer makes the GitHub
    Pages, and the release `snapshot` goes.
  - A separate workflow makes the GitHub Pages: it takes the package
    of the last version, runs it on the articles of
    `blog-published-content`, tests the result and publishes it. This
    is the workflow to automate.
  - The rule for every output: what does not depend on the articles is
    an output of the software build and goes into the package (the
    blocked robots' list, the dates of this repository's texts, the
    colours, fonts, breakpoints and icons written for the
    stylesheet); what depends on them moves to the pages workflow (the
    dates of the articles, the site itself with its home page and
    sitemap).
  - The same rule for the browser tests: those that do not depend on
    the articles' content run in this repository's build, and so do
    those on the pages whose text is in this repository, while those
    pages stay here; those that depend on the articles move to the
    pages workflow.
  - This reverses the decision of the card
    [separate-build-from-deploy](separate-build-from-deploy.md) to
    publish the site the build already tested, with no second build:
    in the new shape the pages workflow tests what it publishes.

  Checked by the agent on 2026-12-09: a workflow can run a version's
  build only through that version's own workflow files (the reference
  of a reusable workflow is fixed text, and inside `build.yml` every
  checkout takes the caller's commit), so the version 0.12.0 online
  today cannot take part; the package removes the problem, since the
  pages workflow runs the package and not the build.
- **How the deploy of a new version writes the articles' commit** in
  its Release's notes, so that the scheduled workflow does not publish
  the same state again right after. In the new shape, perhaps the
  pages workflow writes it, every time.
- **The stylesheet depends on the articles.** Raised by the agent on
  2026-12-09: Tailwind reads a list of classes the build writes from
  every page, articles included, and its own Rust sources.

  **Answered by the user on 2026-12-09.** Cut to the card
  [separate-the-stylesheet-from-the-articles](separate-the-stylesheet-from-the-articles.md),
  which this card waits for.
- **Which articles this repository's build uses** to make a site its
  browser tests can run on, once the articles are the pages
  workflow's. Raised by the agent on 2026-12-09, not discussed yet.
- **What the package holds and in what form,** and how the pages
  workflow gets the tests of the same version.
- **Whether the acceptance tests below still hold** as worded, now
  that the pages workflow runs a package instead of building a tag.

## Dependencies

- The card [fetch the articles in the build](fetch-the-articles-in-the-build.md):
  the build must fetch the latest state of the articles first. Done.
- The card
  [separate the stylesheet from the articles](separate-the-stylesheet-from-the-articles.md):
  the package cannot hold the stylesheet while it changes with the
  articles. The card waits in work for it, and for the two cards cut
  from it on 2026-12-09:
  [take-the-tables-threshold-out-of-the-stylesheet](take-the-tables-threshold-out-of-the-stylesheet.md)
  and
  [take-the-code-indents-and-viewer-sizes-out-of-the-stylesheet](take-the-code-indents-and-viewer-sizes-out-of-the-stylesheet.md).

## What it leaves

- Making the stylesheet independent of the articles, to
  [separate-the-stylesheet-from-the-articles](separate-the-stylesheet-from-the-articles.md).

## References

- [Take the site's content from several repositories](take-content-from-several-repositories.md):
  the card this one was cut from, with the decisions behind it.
- [Fetch the articles in the build](fetch-the-articles-in-the-build.md):
  the build this card needs.
- [Separate the build from the deploy, publish from a tag](separate-build-from-deploy.md):
  the deploy from a version tag, and the rulesets on the tags; its
  snapshot is reversed by this card.
- [Separate the stylesheet from the articles](separate-the-stylesheet-from-the-articles.md):
  cut from this card, which waits for it.
- [Take the tables' threshold out of the stylesheet](take-the-tables-threshold-out-of-the-stylesheet.md)
  and
  [take the code indents and the viewer's sizes out of the stylesheet](take-the-code-indents-and-viewer-sizes-out-of-the-stylesheet.md):
  cut from the card above, this card waits for them too.
