#!/usr/bin/env bash
# Zip each download folder (downloads/<name>/) into downloads/<name>.zip. Run after editing one.
set -euo pipefail
cd "$(dirname "$0")/../downloads"
for d in fig2_starter vaers_participants; do
  out=$d.zip; [[ $d == vaers_participants ]] && out=wengen_vaers_participants.zip
  rm -f "$out"; zip -qrX "$out" "$d" -x '*.DS_Store'
done
ls -la *.zip
