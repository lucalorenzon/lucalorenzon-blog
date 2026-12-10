# Test the wrap toggle without the scroll-state query

- **Created:** 2026-12-10
- **Status:** Open

## Why

Opened on 2026-12-10 from the card
[separate-the-stylesheet-from-the-articles](separate-the-stylesheet-from-the-articles.md).
The code blocks' wrap toggle shows when the block scrolls sideways,
through a container scroll-state query; where the browser does not
support the query, the toggle shows on every block. On 2026-12-10
neither Firefox nor Safari supports it, so the second behaviour is the
one every reader of Safari gets, every iPhone included.

The browser tests run in Chromium only, which supports the query, so
nothing checks the second behaviour after the one check by hand that
the card above makes. A change of the stylesheet could break it
unnoticed.

## What is known

- **The project's Playwright has Firefox and WebKit installed**, next
  to Chromium; checked by the agent on 2026-12-10, when
  `CSS.supports('container-type', 'scroll-state')` gave true in
  Chromium 159 and false in Firefox 159 and WebKit 27.2.
- **The browser projects in `end2end/playwright.config.ts`** are
  Chromium only (dark, light, and Lighthouse's).
- **Playwright's WebKit on Linux is not Safari**, as the card
  [measure-the-code-font-on-macos](measure-the-code-font-on-macos.md)
  recorded; for this test what counts is that it lacks the query.
- **The day Firefox or Safari ships the query**, a test that expects
  the toggle on every block in that browser fails: it would then have
  to check the scroll-state behaviour there instead.

## Questions to answer

The ones known when the card was written; there may be more.

- **Which browser runs the test**, Firefox, WebKit or both, and how
  much it adds to each build.
- **What the test does when the browser supports the query.**

## References

- [separate-the-stylesheet-from-the-articles](separate-the-stylesheet-from-the-articles.md):
  the card that made the behaviour, with its check by hand.
- [measure-the-code-font-on-macos](measure-the-code-font-on-macos.md):
  what Playwright's WebKit on Linux is.
