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
# The security headers firebase.json sets (scripts/headers.py) reach the reader.
heads=$(curl -fsSI --retry 3 "$base/index.html" | tr -d '\r')
for h in content-security-policy x-frame-options x-content-type-options referrer-policy; do
  grep -qi "^$h: " <<<"$heads" && echo "header  $h" || { echo "NO HEADER $h"; bad=1; }
done
# The deploy job's Google sign-in file sits in this folder while it runs (gha-creds-*.json, made by google-github-actions/auth)
# and was once uploaded with the site: it must not be served.
while IFS= read -r f; do
  code=$(curl -s -o /dev/null -w '%{http_code}' "$base/$(basename "$f")")
  if [ "$code" = 404 ]; then echo "not served  sign-in file"; else echo "SERVED OR UNKNOWN ($code)  sign-in file"; bad=1; fi
done < <(find . -maxdepth 1 -name 'gha-creds-*.json')
# The demo form's service answers through the rewrite (set by publish.yml's live job only: a preview built before the
# service is deployed would fail it).
if [ "${DEMO_CHECK:-}" = 1 ]; then
  body=$(curl -fsS --retry 3 "$base/matterseal/demo-challenge" || true)
  echo "$body" | python3 -c 'import json,sys; d=json.load(sys.stdin); assert d.get("token") and d.get("bits")==16' \
    && echo "ok      /matterseal/demo-challenge" || { echo "NO ANSWER /matterseal/demo-challenge: $body"; bad=1; }
fi
exit $bad
