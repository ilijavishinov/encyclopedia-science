#!/usr/bin/env python3
"""Measure a lab's behaviour headlessly, to verify the numbers a page claims.

usage: python3 tools/probe.py SLUG "ANCHOR" 'JS body that returns a JSON-able value'
Copies the page to a temporary file next to it, injects the JS right after the LAST occurrence
of ANCHOR (usually the final init call, e.g. "init(); draw();"), runs headless Chrome (nice, one at a time) and
prints the returned value as JSON. The JS sees all page-level variables (ui, functions, state).
It runs before KaTeX and the glossary have rendered: check rendered math with smoke_test.py instead.
Example: python3 tools/probe.py ohms-law "init(); draw();" 'ui.set("V", 12); return current();'"""
import importlib.util as _u, os, re, sys, tempfile
_s = _u.spec_from_file_location("sitekit", os.path.join(os.path.dirname(os.path.abspath(__file__)), "site.py"))
site = _u.module_from_spec(_s); _s.loader.exec_module(site)
if len(sys.argv) != 4: sys.exit(__doc__)
slug, anchor, js = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(site.page(slug), encoding="utf-8").read()
assert anchor in s, "anchor not found in page"
i = s.rfind(anchor) + len(anchor)
inj = '\nsetTimeout(()=>{ try { const __o=(()=>{' + js + '})(); console.log("PRB:"+JSON.stringify(__o)); } catch(e) { console.log("PRB:ERR "+e.message+" "+e.stack); } },10);'
fd, path = tempfile.mkstemp(prefix=f"_probe_{slug}_", suffix=".html", dir=site.folder(slug))
os.write(fd, (s[:i] + inj + s[i:]).encode()); os.close(fd)
try:
    r = site.chrome(["--enable-logging=stderr", "--v=0", "--virtual-time-budget=4000", "--dump-dom", "file://" + path], timeout=500)
    m = re.findall(r'PRB:(.*?)", source', r.stderr)
    print(m[0][:4000] if m else "NO OUTPUT\n" + r.stderr[-1500:])
finally:
    os.remove(path)
