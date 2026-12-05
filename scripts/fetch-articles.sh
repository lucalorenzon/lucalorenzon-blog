#!/usr/bin/env bash
# Fetches the articles: clones the public repository blog-published-content into
# target/articles-repository, where the articles are in the folder "articles". The
# full history is cloned because the dates step needs it (the sitemap's dates come
# from that history). No credentials are used: the repository is public.
#
# ARTICLES_REPOSITORY sets the address of the repository; it is
# https://github.com/lucalorenzon/blog-published-content.git when not set. A local
# address (file:///some/path) works with no network.
#
# Every fetch starts clean: what an earlier fetch left is removed first, and when
# git cannot read the repository the script stops, on the author's machine too.
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")/.."

ARTICLES_REPOSITORY="${ARTICLES_REPOSITORY:-https://github.com/lucalorenzon/blog-published-content.git}"
CLONE="target/articles-repository"

rm -rf "$CLONE"
mkdir -p target

# Never ask for a user name or a password: a repository that wants them is a
# failure, not a question.
if ! GIT_TERMINAL_PROMPT=0 git clone --quiet "$ARTICLES_REPOSITORY" "$CLONE"; then
    echo "error: cannot fetch the articles from ${ARTICLES_REPOSITORY}; check the network, or set ARTICLES_REPOSITORY to the address of a repository git can read (https:// or file:///)" >&2
    exit 1
fi

echo "Articles fetched from ${ARTICLES_REPOSITORY} at commit $(git -C "$CLONE" rev-parse HEAD)"
