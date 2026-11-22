# Add a menu for the site

- **Created:** 2026-10-29
- **Status:** Open

## Why

As articles and other pages arrive, the reader needs an easy way to
move around the site: a tool that offers the actions available to
them. The user wants this card to state the need, not a form for it.

The header already leaves room for it: on every width it holds the
site's identity on the left and keeps space for this tool on the right
([card](adapt-header-to-screen-width.md)).

On 2026-11-06 the user chose to publish the articles first with what
the site already has: the logo leading to the home page, the list of
articles there, the footer's link to the about page
([card](list-articles-on-home-page.md)). This card
brings the visible tool, and the actions beyond finding and reading
the articles.

## What is known

- **How the card changed.** Raised by the user on 2026-10-29 as the
  card on site navigation, while the card on adapting the header to
  the screen width was being discussed
  ([card](adapt-header-to-screen-width.md)). Split by the user on
  2026-11-06: the list of articles on the home page went to a card of
  its own ([card](list-articles-on-home-page.md)). In Next. Taken
  into work on 2026-11-22 and put back in the backlog the same day by
  the user, who took the article on the style guide first
  ([card](write-an-article-on-the-style-guide.md)); the card was
  translated into the current format that day, and "What the site has
  today" was added.
- **The entries the user has in mind.** Listed by the user on
  2026-10-31, when doing the menu before the articles was considered
  and then dropped. They are a starting point for the first question
  below, not a decision:
  - Search.
  - About me, leading to the author's curriculum.
  - Categories: Product Development, Architecture, AI, E-Commerce.
  - Subscribe.
  - Settings: dark or light theme; menu on the right or on the left.
    The light theme and the menu position would each get a card of
    their own.
- **An entry that does not work yet can be shown disabled**, to say
  the feature is coming: screen readers announce a disabled control as
  unavailable, so it does not mislead.
- **What the site has today** (checked by the agent on 2026-11-22):
  - no script of any kind: every page is static HTML and a stylesheet;
  - the colour scheme follows the reader's system setting, through
    `prefers-color-scheme`, with no choice on the site;
  - two articles, with no category in their front matter;
  - pages a menu could lead to: the home page with the list of
    articles, the curriculum, the about page and the licence page;
    the style guide too, which the readers are meant to reach through
    its article
    ([card](write-an-article-on-the-style-guide.md));
  - no feed, no subscription and no search.

## Questions to answer

The ones known when the card was written; there may be more.

- **Which actions the reader needs, and which come first.**
- **How the tool looks and behaves on large and small screens.**

## Dependencies

- **After the version that publishes the list of articles on the home
  page** ([card](list-articles-on-home-page.md)). Met: that card was
  closed on 2026-11-06 and its work is published.

## References

- [Adapt the header to screen width](adapt-header-to-screen-width.md):
  the room the header keeps on the right for this tool.
- [List the articles on the home page](list-articles-on-home-page.md):
  the part of navigation split from this card and done first.
- [Write an article on the style guide](write-an-article-on-the-style-guide.md):
  the readers' way into the style guide, which a menu could also lead
  to.
