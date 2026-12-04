# Publish new articles by themselves

- **Created:** 2026-12-04
- **Status:** Open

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
- **How the deploy of a new version writes the articles' commit** in
  its Release's notes, so that the scheduled workflow does not publish
  the same state again right after.

## Dependencies

- The card [fetch the articles in the build](fetch-the-articles-in-the-build.md):
  the build must fetch the latest state of the articles first.

## References

- [Take the site's content from several repositories](take-content-from-several-repositories.md):
  the card this one was cut from, with the decisions behind it.
- [Fetch the articles in the build](fetch-the-articles-in-the-build.md):
  the build this card needs.
- [Separate the build from the deploy, publish from a tag](separate-build-from-deploy.md):
  the deploy from a version tag, and the rulesets on the tags.
