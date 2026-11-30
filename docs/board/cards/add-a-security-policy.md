# Add a security policy

- **Created:** 2026-11-30
- **Status:** Closed
- **Closed:** 2026-11-30

## Why

The repository is public and has no security policy. Someone who finds
a vulnerability has no written guidance, so the most likely thing they
do is open an ordinary issue, which anyone can read before the problem
is fixed. A policy asks them to report it privately, says where, says
what counts as a security problem for this site and what to expect
after a report. When the file exists, GitHub also links it from the
page where a new issue is opened, which is where such a person arrives
first.

## What is known

- **Private vulnerability reporting is already on.** GitHub's API
  answered `{"enabled": true}` for the repository; the repository
  reports no security policy (`isSecurityPolicyEnabled: false`).
  Checked by the agent on 2026-11-30.
- **The site is static.** It has no server, no forms and collects no
  data from its visitors; the pages are written at build time and
  served by GitHub Pages (see `CLAUDE.md`, "Stack"). What can be
  attacked is mostly around the site: the GitHub Actions workflows,
  the tools the build downloads (Tailwind, pinned by version and
  checksum), the dependencies, and what ends up in the published
  pages.
- **Dependencies are already watched.** Dependabot checks the Rust
  dependencies, the browser tests' npm dependencies and the GitHub
  Actions every week (`.github/dependabot.yml`); the daily workflow
  checks for newer versions of what is pinned by hand.
- **Only one version of the site is live.** Every publication replaces
  the previous one, so there are no older versions to support.
- **GitHub finds the file in the repository's root**, as well as in
  `.github/` or `docs/`.

## Questions to answer

The ones known when the card was written; there may be more.

- **Through which channel do reports arrive?** GitHub's private
  reporting keeps every contact of the author private but needs a
  GitHub account; an email address reaches those without one but makes
  an address public.

  **Answered by the user on 2026-11-30.** GitHub's private
  vulnerability reporting only.
- **Write the policy now, or wait for the features that widen what
  can be attacked?** Forms for the readers' feedback and the
  observation of visitors, both planned, will bring readers' data and
  probably an outside service or a server; the visual effects planned
  after a number of articles (parallax, sticky header, a settings
  menu) will bring scripts. A policy written today describes a
  smaller site than the one to come.

  **Answered by the user on 2026-11-30.** Write it now, short, about
  the project as it is today: the reason for it, a site that looks
  cared for, and a private channel for reports, holds already. A card
  in the backlog will revise the policy when those features arrive.
- **What is in scope, and what is not?** The site itself, the build
  and the pipeline, the dependencies; what is left out has to be named
  too, so reports that are not about security go elsewhere.

  **Answered by the user on 2026-11-30.** In scope: the GitHub
  Actions workflows that build and publish the site, the tools the
  build downloads, the dependencies, and the published pages. Out of
  scope: what the author does not control, such as GitHub Pages' own
  configuration or a flaw in a dependency in a part the site does not
  use, and mistakes in the content, which are not about security and
  go to an ordinary issue.
- **What does the author commit to after a report?** A personal
  project cannot promise much; the policy should say what a reporter
  can count on.

  **Answered by the user on 2026-11-30.** A first answer within a
  week, then updates to the reporter until the problem is fixed.
- **How is a fixed vulnerability disclosed, and is the reporter
  credited?** GitHub's private reporting opens a draft security
  advisory, which can be published with credits and an identifier;
  for a static blog that may be more than needed.

  **Answered by the user on 2026-11-30.** A line in `CHANGELOG.md`,
  in the version that brings the fix, not a published advisory. The
  reporter is named there if they wish. Credit means only being
  named: there is no reward, and the policy says so, as the agent
  proposed.
- **Does the README point to the policy?**

  **Answered by the user on 2026-11-30.** Yes, with a row in its
  "Documentation" table, where someone opening the repository looks
  for the documents.

## Recap

Done in the commit that closes this card, on 2026-11-30.

### What the policy says

`SECURITY.md`, in the repository's root, where GitHub shows it in the
Security tab and links it from the page where an issue is opened:

- the site is static, with no server, no forms, no scripts and no
  cookies, and collects nothing from its readers; the agent checked
  that the pages built locally hold no script and that the code sets
  no cookie;
- reports go through GitHub's private vulnerability reporting only,
  never through a public issue;
- a first answer within a week, updates until the fix, the fix
  published as a patch version with a line in the "Security" section
  of `CHANGELOG.md`, the reporter named if they wish, no reward;
- only the version live on the site is supported;
- the scope, in and out, as answered above.

The "Security" section already belongs to the Keep a Changelog format
that `CHANGELOG.md` follows, and its rules for versions already make a
security fix a patch: the policy adds no new rule there.

### Where it is pointed to

A row in the "Documentation" table of `README.md`, and a row in the
repository map of `CLAUDE.md`.

## Cautions

- The policy's introduction states that the site has no forms, no
  scripts and no cookies. The first feature that brings one of them
  makes it false, and the policy has to be revised with it.
- The commitment of a first answer within a week holds only if
  GitHub's notifications for security advisories reach the author.

## What it leaves

- Revising the policy when the site gets forms, scripts or the
  observation of visitors:
  [Revise the security policy](revise-the-security-policy.md).

## References

- [Put the working skeleton live](put-working-skeleton-live.md): the
  choices of stack and hosting the policy's scope is drawn from.
- [Revise the security policy](revise-the-security-policy.md):
  revises the policy when the site gets forms, scripts or the
  observation of visitors.
