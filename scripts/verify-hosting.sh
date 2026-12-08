#!/usr/bin/env bash
# Fetches every served page and asset from a deployed URL and fails if any differs from this checkout.
# Usage: scripts/verify-hosting.sh https://site.web.app
set -euo pipefail
base="${1%/}"; bad=0
while IFS= read -r f; do
  f="${f#./}"
  got=$(curl -fsS --retry 3 "$base/$f" | sha256sum | cut -d' ' -f1) || { echo "MISSING $f"; bad=1; continue; }
  want=$(sha256sum "$f" | cut -d' ' -f1)
  [ "$got" = "$want" ] && echo "same    $f" || { echo "DIFFERS $f"; bad=1; }
done < <(find . -type f \( -name '*.html' -o -name '*.css' -o -name '*.png' -o -name '*.jpg' -o -name '*.mp4' \) -not -path './.git/*' -not -path './.github/*' | sort)
# A folder address without its slash must redirect to the slash, or the page's relative links break.
code=$(curl -s -o /dev/null -w '%{http_code} %{redirect_url}' "$base/matterseal")
echo "$code  /matterseal"
case "$code" in 301*"/matterseal/"|308*"/matterseal/") ;; *) echo "NO REDIRECT /matterseal"; bad=1;; esac
exit $bad
