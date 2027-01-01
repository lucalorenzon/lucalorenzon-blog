# Turn complex Dependabot updates into issues

- **Created:** 2026-12-31
- **Status:** Closed
- **Closed:** 2027-01-01

## Why

Some updates change the architecture of the code, or need a change a
find and replace cannot make, as on 2026-12-27. They need an
interactive session, and the user wants to find them waiting, without
having to look for them among the pull requests. Cut on 2026-12-31
from [automate-dependabot-updates](automate-dependabot-updates.md).

## What is known

- **A complex case** changes the architecture of the code, or needs a
  change a find and replace cannot make; a jump of major version is
  judged by the same rule. What can be closed is closed, and the
  complex question goes to an interactive session (agreed with the
  user on 2026-12-27 and 2026-12-28, in
  [automate-dependabot-updates](automate-dependabot-updates.md)).
- For the daily check of Rust the user decided on 2026-12-30 that a
  workflow opens an issue on GitHub and the user opens the card
  ([watch-how-far-rust-is-behind-stable](watch-how-far-rust-is-behind-stable.md));
  whether the same holds here is the question below.

## Questions to answer

The ones known when the card was written; there may be more.

- **How the agent reports a complex case**: an issue, as for the daily
  check of Rust, or a card, and in which state.

  **Dropped with the card by the user on 2027-01-01**, when the
  automation of Dependabot's updates was given up.

## Dependencies

- [make-the-mechanical-changes-of-dependabot-updates](make-the-mechanical-changes-of-dependabot-updates.md):
  the rule that tells a simple case from a complex one.

## Recap

Not done. Closed, dropped, on 2027-01-01, together with
[automate-dependabot-updates](automate-dependabot-updates.md): the
user gave up the automation of Dependabot's updates, whose cost had
gone far beyond what an improvement was worth. The
reasons, and what the spike found, are in that card.

## References

- [automate-dependabot-updates](automate-dependabot-updates.md): the
  card it was cut from.
- [watch-how-far-rust-is-behind-stable](watch-how-far-rust-is-behind-stable.md):
  the decision on issues and cards.
- [make-the-mechanical-changes-of-dependabot-updates](make-the-mechanical-changes-of-dependabot-updates.md):
  the simple cases.
- [update-the-versions-dependabot-moved-on-2026-12-27](update-the-versions-dependabot-moved-on-2026-12-27.md):
  the last round done by hand, the model of a complex case.
