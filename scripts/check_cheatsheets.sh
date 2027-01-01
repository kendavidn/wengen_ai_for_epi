#!/bin/bash
# Print each cheat sheet to PDF with headless Chrome and report the page count
# and how much of the A4 page the content fills. Each sheet should be 1 page.
cd "$(dirname "$0")/.."
OUT=$(mktemp -d)
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
for f in cheatsheets/*.html; do
  k=$(basename "$f" .html)
  "$CHROME" --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=4000 \
    --print-to-pdf="$OUT/$k.pdf" "file://$PWD/$f" >/dev/null 2>&1
  pages=$(pdfinfo "$OUT/$k.pdf" | awk '/^Pages/{print $2}')
  pdftoppm -png -r 40 -f 1 -l 1 "$OUT/$k.pdf" "$OUT/$k" >/dev/null
  fill=$(python3 -c "
from PIL import Image; import glob,sys
im=Image.open(glob.glob('$OUT/$k*.png')[0]).convert('L'); w,h=im.size; px=im.load()
last=max([y for y in range(h) if any(px[x,y]<200 for x in range(0,w,2))] or [0])
print(round(100*last/h))")
  echo "$k: $pages page(s), content reaches ${fill}% of page 1"
done
echo "PDFs in $OUT"
