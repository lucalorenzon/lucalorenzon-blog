# Revise the security policy

- **Created:** 2026-11-30
- **Status:** Open

## Why

The security policy, `SECURITY.md`, was written on 2026-11-30 for the
site as it was then: static, with no server, no forms, no scripts and
no cookies, collecting nothing from its readers. Several planned
features will change that, and with them what can be attacked and what
the policy has to say. Left as it is, the policy would describe a
smaller site than the real one, and its scope would leave out the
parts most worth reporting.

## What is known

- **What the policy says today**, and why: see
  [Add a security policy](add-a-security-policy.md).
- **The features that will widen what can be attacked**, as known when
  this card was written:
  - forms for the readers' feedback, which the user wants so as to
    hear from readers; they bring readers' data, and probably an
    outside service or a server
    ([card](collect-feedback-from-readers.md));
  - the observation of visitors, with the consent and the cookie
    policy it brings
    ([card](observe-visitors-in-production.md));
  - the site's first scripts, such as a copy button on code blocks
    ([card](add-a-copy-button-to-code-blocks.md)) and the visual
    effects planned after a number of articles: parallax, a sticky
    header, a settings menu
    ([card](add-site-menu.md)).
- **The policy's introduction states the absence of each of these**,
  so it becomes false with the first one that is published.

## Questions to answer

The ones known when the card was written; there may be more.

- **When is the policy revised:** with each of these features, in the
  same card that brings it, or once, when the first one is published?
- **What enters the scope** with forms, an outside service and
  scripts, and what stays out, such as the outside service's own
  flaws?
- **Does a policy for readers' data belong in the same document**, or
  in a privacy notice of its own?

## Dependencies

- The first of the features above to be published.

## References

- [Add a security policy](add-a-security-policy.md): wrote the policy
  this card revises.
- [Collect feedback from readers](collect-feedback-from-readers.md):
  brings forms and readers' data.
- [Observe the visitors in production](observe-visitors-in-production.md):
  brings consent, cookies and data about visitors.
- [Add a copy button to code blocks](add-a-copy-button-to-code-blocks.md):
  the site's first script.
- [Add a menu for the site](add-site-menu.md): the settings menu.
