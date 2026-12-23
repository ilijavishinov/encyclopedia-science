#!/bin/bash
# Screenshot every step of a page's mechanism flow (each at its final frame) and tile them into one image.
# usage: SHOTS=dir tools/flowshots.sh SLUG NSTEPS [dark]  -> $SHOTS/SLUG-flow.png (or SLUG-flow-dark.png)
# One Chrome at a time at the lowest priority (shares the machine-wide Chrome lock of tools/site.py). Needs Pillow.
[ $# -lt 2 ] && { sed -n 2,4p "$0"; exit 1; }
cd "$(dirname "$0")/.." || exit 1
S=${SHOTS:-/tmp/kit-flowshots}; C=$HOME/.cache/encyclopedia-test; export TMPDIR=$C; mkdir -p "$C" "$S/f"
CHROME=$(command -v google-chrome || command -v chromium || command -v chromium-browser)
f=$(ls "$PWD"/topics/*/"$1"/index.html 2>/dev/null | head -1); [ -z "$f" ] && { echo "no page $1"; exit 1; }
extra=""; [ "$3" = dark ] && extra="--force-dark-mode --blink-settings=preferredColorScheme=0"
for k in $(seq 1 "$2"); do
  P=$(mktemp -d -p "$C")
  flock "$C/chrome-0.lock" nice -n 19 timeout 60 "$CHROME" --headless=new --disable-gpu --no-sandbox --user-data-dir="$P" --hide-scrollbars \
    --window-size=800,760 $extra --virtual-time-budget=3000 --screenshot="$S/f/$1-$k.png" "file://$f#flow=$k&flowshot" >/dev/null 2>&1
  rm -rf "$P"
done
SHOTS="$S" python3 - "$1" "$2" $3 <<'PY'
import os, sys
from PIL import Image
s, n = sys.argv[1], int(sys.argv[2]); d = os.environ["SHOTS"]
ims = [Image.open(f"{d}/f/{s}-{k}.png").crop((0, 0, 800, 760)) for k in range(1, n + 1)]
c = min(4, n); r = (n + c - 1) // c; W = Image.new("RGB", (800 * c, 760 * r), "white")
for k, im in enumerate(ims): W.paste(im, ((k % c) * 800, (k // c) * 760))
o = f"{d}/{s}-flow" + ("-dark" if len(sys.argv) > 3 else "") + ".png"; W.resize((W.width * 5 // 8, W.height * 5 // 8)).save(o); print(o)
PY
