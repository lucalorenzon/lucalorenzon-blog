#!/usr/bin/env bash
# Single build entry point (local and CI): generates the static site in target/site.
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")/.."

TOOL="$(scripts/get-tailwind.sh)"

# The articles come from the public repository blog-published-content, not from this
# one: the pipeline passes the folder fetched by the gather-inputs job in
# ARTICLES_FOLDER; locally scripts/fetch-articles.sh fetches them here, into
# target/articles-repository (ARTICLES_REPOSITORY sets the address). The build program
# stops, here and in the pipeline alike, when the folder does not exist or holds no
# .md file (unlike the two inputs below, which a local build can do without).
ARTICLES_CLONE=""
if [[ -n "${ARTICLES_FOLDER:-}" ]]; then
    if [[ ! -d "$ARTICLES_FOLDER" ]]; then
        echo "error: ARTICLES_FOLDER does not point to an existing folder: ${ARTICLES_FOLDER}" >&2
        exit 1
    fi
else
    scripts/fetch-articles.sh
    ARTICLES_CLONE="target/articles-repository"
    ARTICLES_FOLDER="$ARTICLES_CLONE/articles"
fi
export ARTICLES_FOLDER

# The dates of the last change of each content file come from git history,
# which the build job's checkout does not have: the pipeline passes a file made
# by the gather-inputs job in CONTENT_DATES_FILE; locally it is made here, with the
# articles' dates from the history of the clone made above. The articles' dates are
# written under the path the build gives the articles (ARTICLES_FOLDER, as the clone's
# path joined with "articles"), which is how the sitemap looks them up. When
# ARTICLES_FOLDER was set by hand there is no clone to date, and the articles have no
# date.
if [[ -n "${CONTENT_DATES_FILE:-}" ]]; then
    if [[ ! -f "$CONTENT_DATES_FILE" ]]; then
        echo "error: CONTENT_DATES_FILE does not point to an existing file: ${CONTENT_DATES_FILE}" >&2
        exit 1
    fi
else
    CONTENT_DATES_FILE="target/generated/content-dates.tsv"
    dates_options=(--output "$CONTENT_DATES_FILE")
    if [[ -n "$ARTICLES_CLONE" ]]; then
        dates_options+=(--articles-repo "$ARTICLES_CLONE")
    fi
    python3 scripts/content-dates/content_dates.py "${dates_options[@]}"
fi
export CONTENT_DATES_FILE

# The names of the robots robots.txt blocks come from a list committed in
# scripts/robots-list/ai-robots-txt/ (no download): the pipeline passes the file made
# by the gather-inputs job in BLOCKED_ROBOTS_FILE; locally it is made here.
if [[ -n "${BLOCKED_ROBOTS_FILE:-}" ]]; then
    if [[ ! -f "$BLOCKED_ROBOTS_FILE" ]]; then
        echo "error: BLOCKED_ROBOTS_FILE does not point to an existing file: ${BLOCKED_ROBOTS_FILE}" >&2
        exit 1
    fi
else
    BLOCKED_ROBOTS_FILE="target/generated/blocked-robots.txt"
    python3 scripts/robots-list/robots_list.py --output "$BLOCKED_ROBOTS_FILE"
fi
export BLOCKED_ROBOTS_FILE

# Empty the site folder first, so a file the site no longer has does not stay
# from an earlier build. The path is written out in full, with no variable, and
# is relative to the repository's root, where the script moved above
# (docs/board/cards/empty-the-site-folder-before-the-build.md).
rm -rf target/site

# The site's full address can be set with the SITE_ADDRESS environment
# variable (https, with a host, ending with "/"); default: https://www.lucalorenzon.com/
cargo run --release -- target/site
"$TOOL" -i style/input.css -o target/site/style.css --minify
cp -r assets/. target/site/
