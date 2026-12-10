#!/bin/bash
# Krymper bilder på plats så att de går att committa: längsta sida 2000 px,
# JPEG/HEIC med kvalitet 80 och PNG via pngquant. Filnamn och format behålls,
# så länkar fortsätter att fungera. PDF:er och andra filer lämnas orörda.
# Kräver macOS (sips) och pngquant (brew install pngquant).
# Användning: krymp.sh <fil eller mapp> ...
set -euo pipefail
MAX=2000
krymp() {
  local f="$1" fmt fore efter tmp
  fmt=$(sips -g format "$f" 2>/dev/null | awk '/format:/{print $2}') || true
  case "$fmt" in
    jpeg|heic) fore=$(stat -f %z "$f")
      sips -Z "$MAX" -s format "$fmt" -s formatOptions 80 "$f" >/dev/null ;;
    png) fore=$(stat -f %z "$f")
      sips -Z "$MAX" "$f" >/dev/null
      tmp="$f.krymp.png"
      if pngquant --quality 65-90 --skip-if-larger --force --output "$tmp" "$f" 2>/dev/null; then mv "$tmp" "$f"; else rm -f "$tmp"; fi ;;
    *) echo "hoppar över (inte en bild): $f"; return ;;
  esac
  efter=$(stat -f %z "$f")
  printf "%6.1f MB -> %5.1f MB  %s\n" "$(echo "$fore/1000000" | bc -l)" "$(echo "$efter/1000000" | bc -l)" "$f"
}
for arg in "$@"; do
  if [ -d "$arg" ]; then
    while IFS= read -r -d '' f; do krymp "$f"; done < <(find "$arg" -type f ! -name '.*' -print0)
  else krymp "$arg"; fi
done
