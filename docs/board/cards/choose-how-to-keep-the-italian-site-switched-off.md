# Choose how to keep the Italian site switched off

- **Created:** 2026-11-23
- **Status:** Open

## Why

The site will be offered in English and Italian, and the structure
that carries two languages is built now but published only when it is
complete
([ADR-007](../../adr/ADR-007-the-site-in-two-languages-behind-a-switch.md)).
Every version is published from a tagged commit of the main branch, so
something has to keep the second language out of the published build
while it grows in the code. Without it, the next version tagged for an
English article would publish the structure half built.

This card is a spike: what it delivers is a written finding, not
production code.

## What is known

- **Two ways were named** on 2026-11-22, neither tried:
  - a feature of the Rust build, declared in `Cargo.toml` and left off
    in the build for now, the user's idea;
  - a setting in `config/`, read by the build like the breakpoints and
    the fonts, the agent's proposal.
- **The user asked not to discuss them before the spike**, on
  2026-11-22: the spike tries them.
- **Every build goes through `scripts/build-site.sh`**, locally and in
  the pipeline, and the deploy workflow takes the snapshot of the
  tagged commit or rebuilds it (see `README.md`, "Publish a
  version").

## Questions to answer

The ones known when the card was written; there may be more.

- **Which of the two ways**, or another, keeps the Italian site out of
  the published build with the least to remember.
- **How the pipeline tests the site with the switch on**, so the
  structure does not grow untested while it stays off for the readers.
- **How the deploy is sure the switch is off**, and what turns it on
  when everything is ready.
- **How long the spike may take**: a time limit, set when it is taken
  into work.

## References

- [Set up the site in two languages, switched off](set-up-the-site-in-two-languages.md):
  the card that needs the switch.
