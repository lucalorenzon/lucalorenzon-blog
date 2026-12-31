# Group Dependabot's version updates

- **Created:** 2026-12-31
- **Status:** Open

## Why

Each week Dependabot opens one pull request for every dependency it
moves, five or six on a usual week, and each one is a notification for
the user, often away from the computer. Gathering the version updates
in one pull request per ecosystem brings them to three at most, and
fewer runs of the agent that will handle them. Cut on 2026-12-31 from
[automate-dependabot-updates](automate-dependabot-updates.md).

## What is known

- Dependabot can gather updates in groups, written in
  `.github/dependabot.yml`; a group can be limited to version updates,
  so security updates stay one pull request each and are handled at
  once (agreed with the user on 2026-12-27 and 2026-12-28, in
  [automate-dependabot-updates](automate-dependabot-updates.md)).
- The three ecosystems are `cargo`, `github-actions` and `npm`
  (`end2end/`), each updated weekly.
- It depends on no uncertainty of the automation and can be done at
  any moment, also before the agent exists.

## Questions to answer

The ones known when the card was written; there may be more.

- **Whether a jump of major version belongs in the group**, or stays a
  pull request of its own, since it is judged by the rule of the
  complex cases.

## References

- [automate-dependabot-updates](automate-dependabot-updates.md): the
  card it was cut from.
