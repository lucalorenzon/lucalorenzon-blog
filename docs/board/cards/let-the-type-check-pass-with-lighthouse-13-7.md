# Let the type check pass with Lighthouse 13.7

- **Created:** 2026-12-06
- **Status:** Closed
- **Closed:** 2026-12-07

## Why

Dependabot opened pull request 47 on 2026-12-06, moving Lighthouse
from 13.6.0 to 13.7.0 in `end2end/`. Its pipeline run fails at the
step "Check the browser test's types" (`npm run typecheck`, that is
`tsc -p .`), so the browser tests never run and the update cannot be
merged. Leaving it as it is keeps the site on an older Lighthouse and
blocks every later Dependabot update of it.

## What is known

Checked by the agent on 2026-12-06, in a copy of Dependabot's branch,
by comparing the type files of the two published packages.

- **The errors are all inside Lighthouse's own type files**, none in
  the project's code: `Cannot find namespace 'LH'` in
  `lighthouse/core/lib/i18n/i18n.d.ts` and
  `lighthouse/shared/localization/format.d.ts`, and in `format.d.ts` a
  relative import without its `.js` extension, which the project's
  module resolution (`NodeNext`) refuses.
- **Lighthouse is written in JavaScript**, with its types in JSDoc
  comments, and its `.d.ts` files are generated from them. Many
  internal files name their types through a global namespace `LH`,
  which only `types/internal/global.d.ts` declares; no public type
  file imports it, so for a project using Lighthouse from outside `LH`
  does not exist.
- **What changed in 13.7.0** is the public entry point,
  `core/index.d.ts`: it now imports and exports `i18n`
  (`import * as i18n from './lib/i18n/i18n.js'`), and `i18n.d.ts` now
  re-exports `registerLocaleData` from `format.js`. TypeScript reads
  only the type files it can reach from the entry point, so files that
  already used `LH` in 13.6.0 are now read, and fail.
- **Lighthouse has had the same defect before**, each time fixed in a
  later version: issues 15296 and 16503 in its repository.
- **`skipLibCheck` makes the check pass.** With it, `tsc` stops looking
  for errors inside the libraries' `.d.ts` files, but still checks the
  project's code against the types they declare. Checked on 2026-12-06
  by adding three wrong uses of Lighthouse's types to
  `tests/seo.spec.ts`: a string passed as the port, a property that
  does not exist on a report category, and an `await` outside a
  function; all three were reported.

## Questions to answer

The ones known when the card was written; there may be more.

- **Whether to skip the libraries' type check, or to hold Lighthouse at
  13.6.0** and have Dependabot ignore 13.7.0 until Lighthouse fixes its
  types. Skipping loses the check of the libraries' own declarations;
  holding keeps the full check but leaves the site one version behind,
  for a time nobody can tell.

  **Answered by the user on 2026-12-06.** Skip it with `skipLibCheck`,
  after the agent showed that the project's code is still checked
  against the libraries' types.

## Acceptance tests

- With Lighthouse 13.7.0, `npm run typecheck` in `end2end/` passes.
- With Lighthouse 13.7.0, the browser tests pass on the built site,
  the search-engine rules of Lighthouse included.
- A wrong use of a library's type in the project's code is still
  reported by `npm run typecheck`.
- The pipeline of pull request 47 passes once Dependabot's branch
  carries the change.

## Recap

- **`bef09de`**, on 2026-12-06: `"skipLibCheck": true` in
  `end2end/tsconfig.json`, with a comment that says what is skipped,
  what is still checked and points to this card. Before the commit,
  in a copy of Dependabot's branch with Lighthouse 13.7.0, the type
  check passed, the site built, and the browser tests passed (331
  passed, 1 skipped), the Lighthouse search-engine test included. On
  `main`, still with Lighthouse 13.6.0, the type check passed too.
- **Pull request 47**: on the user's go-ahead, the agent asked
  Dependabot to rebase it on `bef09de`; its pipeline then passed, and
  the user merged it as `8789e28` on 2026-12-07. The build on `main`
  for that commit passed, every job included.
- **The commit that closes this card**: the section "Stack" of
  `CLAUDE.md` names Lighthouse 13.7.0, and jiff 1.1, which Dependabot
  had moved in the lock file the same day (`5236177`), so the rules
  name the versions the build uses.

## Cautions

- **`skipLibCheck` hides defects in the libraries' declarations**, not
  in the project's code. When Lighthouse publishes type files that no
  longer use its internal namespace `LH`, the option can be weighed
  again: removing it and running `npm run typecheck` in `end2end/`
  tells whether the libraries' type files check clean.
- **The jiff requirement in `Cargo.toml` still says 1.0.1**, while the
  lock file and `CLAUDE.md` say 1.1. The requirement allows 1.1, so
  nothing breaks; whether to raise it, as was done for serde-saphyr in
  [update-the-versions-dependabot-moved](update-the-versions-dependabot-moved.md),
  was not discussed in this card.

## References

- [update-the-versions-dependabot-moved](update-the-versions-dependabot-moved.md):
  an earlier card on bringing the documents in line with versions
  Dependabot moved.
- [check-seo-with-lighthouse](check-seo-with-lighthouse.md): why the
  browser tests drive Lighthouse.
