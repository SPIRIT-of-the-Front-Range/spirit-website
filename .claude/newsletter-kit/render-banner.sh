#!/bin/bash
# Render a newsletter banner JPG from banner.html with headless Chrome.
# Usage: render-banner.sh OUT.jpg WIDTHxHEIGHT "img=/abs/photo.jpg&eyebrow=...&title=...&italic=...&pos=center 40%&dim=.35"
# WIDTHxHEIGHT is the 2x pixel size (email shows it at half: 1200x640 -> 600x320).
set -euo pipefail
OUT="$1"; SIZE="$2"; QUERY="$3"
DIR="$(cd "$(dirname "$0")" && pwd)"
W="${SIZE%x*}"; H="${SIZE#*x}"
ENC=$(python3 -c 'import sys,urllib.parse as u; print("&".join(k+"="+u.quote(v) for k,v in u.parse_qsl(sys.argv[1])))' "$QUERY")
TMP="$(mktemp -d)/b.png"
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars \
  --allow-file-access-from-files --window-size="$W,$H" --force-device-scale-factor=1 \
  --virtual-time-budget=8000 --screenshot="$TMP" "file://$DIR/banner.html?$ENC" >/dev/null 2>&1
python3 -c 'import sys; from PIL import Image; Image.open(sys.argv[1]).convert("RGB").save(sys.argv[2],quality=84,optimize=True,progressive=True)' "$TMP" "$OUT"
echo "wrote $OUT"
