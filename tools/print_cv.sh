#!/usr/bin/env bash
# Reprint the CV PDFs (A4, print stylesheet):
#   cv.html    -> assets/documents/cv.pdf
#   nl/cv.html -> assets/documents/cv-nl.pdf
# Site-relative links are rewritten to https://nskyllas.nl/ so the PDFs never
# contain file:// links. Needs Chrome/Chromium or chrome-headless-shell:
#   CHROME=/path/to/chrome tools/print_cv.sh        # both
#   CHROME=/path/to/chrome tools/print_cv.sh nl     # only the Dutch one
set -euo pipefail
cd "$(dirname "$0")/.."
CHROME="${CHROME:-$(command -v chrome-headless-shell || command -v google-chrome || command -v chromium)}"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
root="$PWD"

print() { # $1 = source page, $2 = its URL folder on the site, $3 = output PDF
  sed -E \
    -e "s#href=\"(\.\./)?(assets/css/[^\"]*)\"#href=\"file://$root/\2\"#" \
    -e 's#href="\.\./([^"]*)"#href="https://nskyllas.nl/\1"#g' \
    -e "s#href=\"((projects/|assets/documents/)[^\"]*|[a-z]+\.html)\"#href=\"https://nskyllas.nl/$2\1\"#g" \
    "$1" > "$tmp/cv.html"
  "$CHROME" --headless --no-sandbox --disable-gpu --no-pdf-header-footer \
    --print-to-pdf="$root/$3" "file://$tmp/cv.html" 2>/dev/null
  echo "Wrote $3"
}

case "${1:-all}" in
  en)  print cv.html "" assets/documents/cv.pdf ;;
  nl)  print nl/cv.html nl/ assets/documents/cv-nl.pdf ;;
  all) print cv.html "" assets/documents/cv.pdf
       print nl/cv.html nl/ assets/documents/cv-nl.pdf ;;
  *)   echo "usage: $0 [en|nl|all]" >&2; exit 1 ;;
esac
