#!/usr/bin/env bash
# Reprint assets/documents/cv.pdf from cv.html (A4, print stylesheet).
# Site-relative links are rewritten to https://nskyllas.github.io/ so the
# PDF never contains file:// links. Needs Chrome/Chromium or chrome-headless-shell:
#   CHROME=/path/to/chrome tools/print_cv.sh
set -euo pipefail
cd "$(dirname "$0")/.."
CHROME="${CHROME:-$(command -v chrome-headless-shell || command -v google-chrome || command -v chromium)}"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
root="$PWD"
sed -E \
  -e "s#href=\"(assets/css/[^\"]*)\"#href=\"file://$root/\1\"#" \
  -e 's#href="((projects/|assets/documents/)[^"]*|[a-z]+\.html)"#href="https://nskyllas.github.io/\1"#g' \
  cv.html > "$tmp/cv.html"
"$CHROME" --headless --no-sandbox --disable-gpu --no-pdf-header-footer \
  --print-to-pdf="$root/assets/documents/cv.pdf" "file://$tmp/cv.html" 2>/dev/null
echo "Wrote assets/documents/cv.pdf"
