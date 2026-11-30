# Security policy

This repository builds and publishes a personal blog,
<https://www.lucalorenzon.com/>. The site is static: its pages are
written when the site is built and served as files by GitHub Pages. It
has no server of its own, no forms, no scripts and no cookies, and it
collects nothing from its readers.

## Reporting a vulnerability

Please do not open a public issue: anyone could read it before the
problem is fixed.

Report it privately instead, through GitHub's private vulnerability
reporting: open the repository's **Security** tab and choose **Report a
vulnerability**, or go straight to
<https://github.com/lucalorenzon/lucalorenzon-blog/security/advisories/new>.
A GitHub account is needed; there is no other channel.

A useful report says what the problem is, where it is, how to
reproduce it and what an attacker could do with it.

## What to expect

- A first answer within a week.
- Updates on the report until the problem is fixed.
- The fix is published as a new patch version of the site, and
  [`CHANGELOG.md`](CHANGELOG.md) says what was fixed in that version's
  "Security" section. If you wish, you are named there for the report.
- This is a personal project: there is no reward for reports.

## Supported versions

Only the version live on the site. Every publication replaces the
previous one, so no older version is maintained.

## Scope

In scope:

- the GitHub Actions workflows in `.github/`, which build, test and
  publish the site;
- the tools the build downloads, such as the Tailwind CSS command-line
  tool, pinned by version and checksum in `scripts/get-tailwind.sh`;
- the dependencies, in the way the site or its build uses them;
- the published pages, for example a script, a link or a file that
  should not be there.

Out of scope:

- what this project does not control, such as GitHub Pages' own
  configuration and the HTTP headers it sends: please report those to
  GitHub;
- a flaw in a dependency, in a part the site and its build do not use;
- mistakes in the content, such as a typo or a wrong date: they are
  not about security, so please open an ordinary issue.
