# Enable code scanning

- **Created:** 2026-11-30
- **Status:** In work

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
- **What does the first analysis find?** Each alert is either a real
  problem, which gets a card of its own, or a false positive, which is
  dismissed with its reason.
- **Does the analysis slow the pull requests enough to matter?**

## References

- [Add a security policy](add-a-security-policy.md): the policy whose
  scope code scanning covers from the inside.
- [Revise the security policy](revise-the-security-policy.md): when
  the site gets scripts and forms, code scanning will cover them too.
