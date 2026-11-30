# Enable code scanning

- **Created:** 2026-11-30
- **Status:** Closed
- **Closed:** 2026-11-30

## Why

The repository's Security tab shows "Code scanning alerts" as not set
up. Code scanning is GitHub's static analysis, CodeQL: it looks for
vulnerabilities in the code and in the workflows, on every push and
pull request to `main` and once a week. Without it, a flaw in the
code or in a workflow is found only by someone who reads them, and the
security policy written the same day (`SECURITY.md`) relies only on
outside reports. It also adds to the signs that the repository is
cared for, which is why the user wanted the security policy.

## What is known

- **Default setup adds no file to the repository** and costs nothing
  on a public repository; the advanced setup adds a workflow file to
  maintain, which is not needed here. From GitHub's documentation,
  read by the agent on 2026-11-30.
- **The languages of the repository are covered.** CodeQL analyses
  Rust, generally available since October 2025, without a full build;
  Python, for the scripts in `scripts/`; and TypeScript, for the
  browser tests in `end2end/`. It also has a language for GitHub
  Actions workflows, the most exposed part of a static site; whether
  default setup picks it up on its own was not confirmed.
- **The alerts stay private.** Only people with write access see the
  full list of alerts; anyone who can read the repository sees the
  annotations on pull requests.
- **The expected costs:** one more analysis on every pull request,
  Dependabot's included, and some false positives to triage, most
  likely in the Python scripts and in `end2end/tools/`.
- **The user enables it**, from the repository's settings, in default
  setup.

## Questions to answer

The ones known when the card was written; there may be more.

- **Does default setup analyse the GitHub Actions workflows?** The
  setup page lists the languages it detected; if Actions is missing,
  it has to be added there, or the advanced setup weighed.

  **Answered by the user on 2026-11-30.** Yes: the setup page
  detected `actions`, `javascript-typescript`, `python` and `rust`,
  and the user enabled default setup with all four.
- **What does the first analysis find?** Each alert is either a real
  problem, which gets a card of its own, or a false positive, which is
  dismissed with its reason.

  **Answered on 2026-11-30.** One alert in all. The agent read the
  results of the first analysis through GitHub's API: Actions 17
  rules and no alert, JavaScript and TypeScript 87 rules and no
  alert, Rust 27 rules and no alert, Python 43 rules and one alert,
  `py/incomplete-url-substring-sanitization`, of high severity, in
  `scripts/robots-list/test_robots_list.py`, in the test double
  `fake_download`. The double looks for `api.github.com` inside a URL
  only to choose which canned answer to return, and protects nothing.
  The real code, `request_headers` in
  `scripts/robots-list/robots_list.py`, sends the token only when the
  URL's host name is exactly `api.github.com`, and the test
  `test_token_never_goes_to_another_host` checks it. The user decided
  to dismiss the alert as "used in tests", without changing the code;
  the agent dismissed it through the API, with that reason written in
  the alert.
- **Does the analysis slow the pull requests enough to matter?**

  **Answered on 2026-11-30.** No. The first analysis took about three
  and a half minutes and runs beside the build, which takes about
  seven, so a pull request waits no longer than before. Measured by
  the agent from the runs listed by GitHub.

## Recap

- The user enabled code scanning in default setup, with the four
  languages detected: `actions`, `javascript-typescript`, `python`
  and `rust`. Nothing was added to the repository.
- The first analysis, on 2026-11-30, raised one alert, a false
  positive in a test double, which the agent dismissed as "used in
  tests" at the user's request.
- This card was taken in commit `799dd1a` and closed in the commit
  that follows it.

## Cautions

- New alerts arrive on pushes and pull requests to `main` and in the
  weekly scan; they are seen in the Security tab by people with write
  access only. A real one gets a card of its own; a false positive is
  dismissed with its reason written in the alert.
- The setup is not in the repository: it lives in GitHub's settings,
  so this card is its only record here.

## References

- [Add a security policy](add-a-security-policy.md): the policy whose
  scope code scanning covers from the inside.
- [Revise the security policy](revise-the-security-policy.md): when
  the site gets scripts and forms, code scanning will cover them too.
