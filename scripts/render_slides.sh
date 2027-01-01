#!/usr/bin/env bash
# Render slide decks in slides/*.pptx to slides/*.pdf (same folder).
#
# Usage:
#   scripts/render_slides.sh                 # render every deck whose PPTX is newer than its PDF
#   scripts/render_slides.sh intro graphics  # render only these decks (by file name, no extension)
#   scripts/render_slides.sh --all           # re-render everything
#   ENGINE=powerpoint scripts/render_slides.sh intro   # use PowerPoint instead of LibreOffice
#
# ENGINE=libreoffice (default) runs headless and in parallel. Fonts and emoji can differ a little
# from PowerPoint. ENGINE=powerpoint drives Microsoft PowerPoint through AppleScript; it gives
# exact output but opens each deck in PowerPoint and may ask once for folder access.
# Hidden slides are left out by both engines.
#
# After rendering, run `quarto render` so the site picks up the new PDFs.

set -euo pipefail
cd "$(dirname "$0")/.."
SRC=slides
OUT=slides
ENGINE=${ENGINE:-libreoffice}
JOBS=${JOBS:-4}
mkdir -p "$OUT"

force=0
decks=()
for a in "$@"; do
  if [[ $a == --all ]]; then force=1; else decks+=("$a"); fi
done
if [[ ${#decks[@]} -eq 0 ]]; then
  for f in "$SRC"/*.pptx; do
    [[ $(basename "$f") == '~$'* ]] && continue   # skip PowerPoint lock files
    decks+=("$(basename "$f" .pptx)")
  done
  todo=()
  for d in "${decks[@]}"; do
    if [[ $force == 1 || ! -f $OUT/$d.pdf || $SRC/$d.pptx -nt $OUT/$d.pdf ]]; then todo+=("$d"); fi
  done
  decks=("${todo[@]+"${todo[@]}"}")
fi
if [[ ${#decks[@]} -eq 0 ]]; then echo "All PDFs are up to date."; exit 0; fi
echo "Rendering with $ENGINE: ${decks[*]}"

render_libreoffice() {
  local d=$1 profile
  profile=$(mktemp -d)   # each process needs its own LibreOffice profile to run in parallel
  soffice -env:UserInstallation=file://"$profile" --headless --convert-to pdf \
    --outdir "$OUT" "$SRC/$d.pptx" >/dev/null 2>&1 || { echo "FAILED $d"; rm -rf "$profile"; return 1; }
  rm -rf "$profile"
  echo "done   $d"
}

render_powerpoint() {
  local d=$1 in out
  in="$PWD/$SRC/$d.pptx"; out="$PWD/$OUT/$d.pdf"
  osascript <<EOF
tell application "Microsoft PowerPoint"
  open (POSIX file "$in")
  set p to active presentation
  save p in (POSIX file "$out") as save as PDF
  close p saving no
end tell
EOF
  echo "done   $d"
}

if [[ $ENGINE == powerpoint ]]; then
  for d in "${decks[@]}"; do render_powerpoint "$d"; done   # PowerPoint handles one deck at a time
else
  export -f render_libreoffice; export SRC OUT
  printf '%s\n' "${decks[@]}" | xargs -P "$JOBS" -I{} bash -c 'render_libreoffice "$@"' _ {}
fi
