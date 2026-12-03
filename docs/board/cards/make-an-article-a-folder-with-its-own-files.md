# Make an article a folder with its own files

- **Created:** 2026-12-04
- **Status:** Open

## Why

Opened by the user on 2026-12-04, while the card
[find the articles in the content folder](find-articles-in-content-folder.md)
was being worked on. An article without even one image is hard to
read, and today an article is a single Markdown file: there is no place
for the files that belong to it, such as its images, and no way for the
build to publish them beside its page. The user kept this out of that
card, so as not to complicate it.

## What is known

- **What the build does today with a file that is not a `.md`** in the
  articles' folder: it warns and goes on (decided by the user on
  2026-12-04, in the card on finding the articles). That rule was
  chosen knowing that such files may one day be an article's own.
- **An article's address comes from its file's name** until the card
  [take the pages' addresses from a slug, with redirects](take-page-addresses-from-slug.md)
  (decided by the user on 2026-12-04). If an article becomes a folder,
  the address would come from something else, for example the folder's
  name; this is only supposed.
- **The articles will live in another repository,**
  `blog-published-content`, written only by a workflow of the private
  repository where they are written
  ([card](take-content-from-several-repositories.md)): the files of an
  article come from there too, and the early check made at publication
  in the private repository would have to know them.
- **Images bring rules the site does not have yet:** an alternative
  text for each image, for accessibility; their weight, for the
  [performance check](check-performance-in-the-build.md); how they
  adapt to the screen's width
  ([card](adapt-footer-and-articles-to-screen-width.md)).

## Questions to answer

The ones known when the card was written; there may be more.

- **How an article and its files are laid out:** a folder per article,
  with its Markdown and its files, or something else.
- **Which files an article may have:** images only, or others too, and
  of which formats.
- **Where an article's files are published,** and how its Markdown
  refers to them.
- **What the build checks of an article's files:** a file the Markdown
  never uses, an image the Markdown names but that is missing, an image
  without an alternative text.

## Dependencies

- The card [find the articles in the content folder](find-articles-in-content-folder.md),
  which decides how the build finds the articles today.

## References

- [Find the articles in the content folder](find-articles-in-content-folder.md):
  where this card was opened, and the rule for a file that is not a
  `.md`.
- [Take the pages' addresses from a slug, with redirects](take-page-addresses-from-slug.md):
  where an article's address will come from.
- [Take the site's content from several repositories](take-content-from-several-repositories.md):
  where the articles and their files will live.
- [Check performance in the build](check-performance-in-the-build.md):
  the weight images add.
- [Adapt the footer and the articles to screen width](adapt-footer-and-articles-to-screen-width.md):
  how an article's images adapt to the screen.
