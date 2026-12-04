#!/usr/bin/env bash
# Build the site and publish it to the gh-pages branch (GitHub Pages serves that branch's root).
#   site/scripts/deploy.sh            build + commit + push
#   site/scripts/deploy.sh --dry-run  build + commit locally, no push
# The kLLM sample page lives at /kllm/ and is owned by another publisher. Whatever else sits
# on the branch (kllm/, brand/, ...) is kept. If that publisher has written its page over the root index.html
# again, the page is moved to kllm/index.html before the site is laid down.
set -euo pipefail
SITE="$(cd "$(dirname "$0")/.." && pwd)"; REPO="$(cd "$SITE/.." && pwd)"; WT="$REPO/.gh-pages"
cd "$SITE"
[ -f public/media/weixi/weixi-v3-web.mp4 ] || { echo "public/media is missing the video files: run site/scripts/build_media.py first" >&2; exit 1; }
npm run build
git -C "$REPO" fetch -q origin gh-pages
[ -d "$WT" ] || git -C "$REPO" worktree add -q -B gh-pages "$WT" origin/gh-pages
git -C "$WT" checkout -q gh-pages
git -C "$WT" reset -q --hard origin/gh-pages
if [ -f "$WT/index.html" ] && grep -q "<title>kLLM" "$WT/index.html"; then
  mkdir -p "$WT/kllm"; mv "$WT/index.html" "$WT/kllm/index.html"; echo "moved the kLLM page from / to /kllm/"
fi
# Other publishers share this branch (kllm/, brand/, ...). Only the site's own top-level entries are replaced;
# brand/ holds another publisher's page next to the two logo files the site uses, so it is overlaid, never cleared.
for e in dist/* dist/.nojekyll; do n="$(basename "$e")"; [ "$n" = brand ] || rm -rf "${WT:?}/$n"; done
cp -a dist/. "$WT/"
git -C "$WT" add -A
if git -C "$WT" diff --cached --quiet; then echo "nothing to publish"; exit 0; fi
git -C "$WT" commit -q -m "Site: publish $(git -C "$REPO" rev-parse --short HEAD)"
git -C "$WT" show --stat --oneline HEAD | tail -3
if [ "${1:-}" = "--dry-run" ]; then echo "dry run: not pushed"; exit 0; fi
# GIT_AUTH_HEADER="Authorization: Basic ..." lets a token-only environment push without a credential helper
git -C "$WT" ${GIT_AUTH_HEADER:+-c "http.extraheader=$GIT_AUTH_HEADER"} push origin gh-pages
