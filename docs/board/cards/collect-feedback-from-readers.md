# Collect feedback from readers

- **Created:** 2026-11-30
- **Status:** Open

## Why

The site publishes articles, but its readers have no way to answer
them on the site. Without feedback the author does not learn which
articles are useful, what is unclear or wrong, or what readers would
like to read next. The user said on 2026-11-30, while the security
policy was written, that forms will be needed for this reason.

## What is known

- **The site is static.** Its pages are written at build time and
  served as files by GitHub Pages; it has no server, no forms and no
  scripts (see `CLAUDE.md`, "Stack", and `SECURITY.md`). A form that
  sends something needs somewhere to receive it: an outside service, a
  server of the site's own, or a channel the reader already has, such
  as an email or a GitHub discussion. Which one is not chosen.
- **Feedback brings readers' data** onto the site for the first time:
  at least the text they write, often a name or an address. This
  touches consent and privacy, as the observation of visitors does
  ([card](observe-visitors-in-production.md)), and widens what the
  security policy has to cover
  ([card](revise-the-security-policy.md)).
- **Forms are only a supposed answer.** What is established is the
  need, feedback from readers; a form is how the user first described
  it.

## Questions to answer

The ones known when the card was written; there may be more.

- **What kind of feedback is wanted?** A message to the author only,
  public comments under each article, a quick reaction, or something
  else; each asks for a different tool and a different amount of
  moderation.
- **Where does the feedback arrive, and who keeps it?** An outside
  service, a server of the site's own, or an existing channel; what
  each costs, and where the readers' data lives.
- **What does the site have to tell readers** about the data they
  send, and does it need their consent?
- **How is spam kept out** without a script that tracks the reader?
- **When does it come:** before or after the observation of visitors,
  and before or after the launch on LinkedIn
  ([card](launch-the-site-on-linkedin.md))?

## Dependencies

- Probably a decision shared with
  [Observe the visitors in production](observe-visitors-in-production.md)
  on consent and on readers' data.

## References

- [Revise the security policy](revise-the-security-policy.md): the
  policy has to be revised when readers can send feedback.
- [Observe the visitors in production](observe-visitors-in-production.md):
  the other feature that brings readers' data and consent.
- [Launch the site on LinkedIn](launch-the-site-on-linkedin.md): the
  launch that will bring the readers whose feedback is wanted.
- [Add a security policy](add-a-security-policy.md): the card during
  which this need was noticed.
