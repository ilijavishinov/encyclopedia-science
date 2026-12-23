#!/usr/bin/env python3
"""Screenshot a page AFTER running some JS in it (e.g. run 3000 simulation steps), optionally in dark mode.
Headless screenshots only capture a few animation frames, so use this to see a lab's finished state.

usage: python3 tools/shot_after.py SLUG "ANCHOR" 'JS to run (e.g. for(let i=0;i<3000;i++) step(); draw();)' OUT.png [--dark] [--full]
The JS is injected after the LAST occurrence of ANCHOR (usually "init(); draw();"). Output is cropped to the lab half
unless --full is given. Needs Pillow for cropping. Chrome runs under nice, one at a time."""
import importlib.util as _u, os, sys, tempfile
_s = _u.spec_from_file_location("sitekit", os.path.join(os.path.dirname(os.path.abspath(__file__)), "site.py"))
site = _u.module_from_spec(_s); _s.loader.exec_module(site)
if len(sys.argv) < 5: sys.exit(__doc__)
slug, anchor, js, out = sys.argv[1:5]
s = open(site.page(slug), encoding="utf-8").read()
assert anchor in s, "anchor not found in page"
i = s.rfind(anchor) + len(anchor)
inj = "\nsetTimeout(()=>{ try {" + js + "} catch(e) { console.log('ERR '+e.message); } }, 50);"
fd, path = tempfile.mkstemp(prefix=f"_shot_{slug}_", suffix=".html", dir=site.folder(slug))
os.write(fd, (s[:i] + inj + s[i:]).encode()); os.close(fd)
try:
    args = ["--window-size=1400,1500", "--virtual-time-budget=5000", "--hide-scrollbars", f"--screenshot={os.path.abspath(out)}"]
    if "--dark" in sys.argv: args += ["--force-dark-mode", "--blink-settings=preferredColorScheme=0"]
    site.chrome(args + ["file://" + path], timeout=90)
finally:
    os.remove(path)
if "--full" not in sys.argv:
    from PIL import Image
    im = Image.open(out); im.crop((im.width // 2 - 30, 0, im.width, im.height)).save(out)
print(out)
