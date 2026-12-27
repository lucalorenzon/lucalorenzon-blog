# Update the versions Dependabot moved on 2026-12-27

- **Created:** 2026-12-27
- **Status:** In work

## Why

Dependabot opened three pull requests on 2026-12-27, and all three pass
the pipeline: `thiserror` from 2.0.21 to 2.0.24 (#63), Lighthouse from
13.9.0 to 13.9.1 (#62) and TypeScript from 7.0.2 to 7.1.2 (#61). Left
open, they pile up with the next ones, and the project stays on older
versions with no reason. Once merged, the section "Stack" of
`CLAUDE.md` has to say the version of Lighthouse the browser tests use,
as agreed in
[update-the-versions-dependabot-moved](update-the-versions-dependabot-moved.md).

## What is known

Checked by the agent on 2026-12-27:

- **No security alert of Dependabot is open**; the three pull requests
  are updates of versions only, and GitHub reports each as mergeable
  without conflicts.
- **`thiserror`** (#63) changes only `Cargo.lock`; it is not named in
  `CLAUDE.md`.
- **Lighthouse** (#62) and **TypeScript** (#61) change only
  `end2end/package.json` and its lock file, so the second one merged
  conflicts until Dependabot rebases it, as on 2026-12-20. `CLAUDE.md`
  says Lighthouse 13.9.0 and does not name TypeScript.
- **TypeScript** moves by a minor version, which can bring new type
  errors; the type check of the pipeline passes on #61.

## Questions to answer

The ones known when the card was written; there may be more.

- **Whether the pull requests are merged on GitHub or brought in
  locally.**

  **Answered by the user on 2026-12-27.** Merged on GitHub, then
  brought into the local `main` with a rebase, as on 2026-12-13 and
  2026-12-20.

## References

- [update-the-versions-dependabot-moved](update-the-versions-dependabot-moved.md):
  the earlier update, which agreed to keep the versions named in
  `CLAUDE.md` in step with the ones in use.
- [update-the-versions-dependabot-moved-on-2026-12-20](update-the-versions-dependabot-moved-on-2026-12-20.md):
  the update before this one, done the same way.
- [check-seo-with-lighthouse](check-seo-with-lighthouse.md): why
  Lighthouse is used.
