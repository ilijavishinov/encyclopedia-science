#!/usr/bin/env python3
"""Tile the right half (the lab) of page screenshots into one image for quick visual review.
usage: python3 tools/shotgrid.py OUT.png SHOTDIR slug1 slug2 ... [--full]   (screenshots from smoke_test.py --shots SHOTDIR)
--full tiles the whole screenshots instead of the lab half. Needs Pillow."""
import os, sys
from PIL import Image
full = "--full" in sys.argv
args = [a for a in sys.argv[1:] if a != "--full"]
if len(args) < 3: sys.exit(__doc__)
out, d, names = args[0], args[1], args[2:]
ims = [Image.open(os.path.join(d, n if n.endswith(".png") else n + ".png")) for n in names]
cr = [im.crop((0 if full else im.width // 2 - 20, 0, im.width, min(im.height, 1200))) for im in ims]
w, h = max(c.width for c in cr), max(c.height for c in cr); cols = min(4, len(cr)); rows = (len(cr) + cols - 1) // cols
img = Image.new("RGB", (w * cols, h * rows), "white")
for i, c in enumerate(cr): img.paste(c, ((i % cols) * w, (i // cols) * h))
img.resize((img.width // 2, img.height // 2)).save(out)
print(out)
