#!/usr/bin/env python3
"""Check every formula in every flow step's caption with KaTeX (throwOnError), plus any .katex-error on the page.
One page at a time at low priority (the user's computer slows down under parallel Chrome runs).

usage: python3 tools/flowkatex.py SLUG...      prints "ok  slug" or "BAD slug" + the problems; exit 1 if any BAD
"""
import glob, html, importlib.util as _u, json, os, re, sys
_s = _u.spec_from_file_location("sitekit", os.path.join(os.path.dirname(os.path.abspath(__file__)), "site.py"))
site = _u.module_from_spec(_s); _s.loader.exec_module(site)
ROOT = site.ROOT
PROBE = r'''<script>
addEventListener("load", () => setTimeout(() => {
  let n = 0; const out = [], warn = [], flows = (window.L && L.flow && L.flow.all) || [];
  const re = /\$\$([\s\S]+?)\$\$|\\\[([\s\S]+?)\\\]|\\\(([\s\S]+?)\\\)|\$([^$]+?)\$/g;
  flows.forEach((f, fi) => f.steps.forEach((s, k) => {
    const d = document.createElement("div"); d.innerHTML = s.text || ""; const t = d.textContent;
    for (const m of t.matchAll(re)) {
      const tex = m[1] || m[2] || m[3] || m[4];
      n++; try { katex.renderToString(tex, { throwOnError: true, displayMode: !!(m[1] || m[2]) }); }
      catch (e) { out.push(`flow ${fi + 1} step ${k + 1}: ${tex.slice(0, 90)}  ->  ${String(e.message).slice(0, 140)}`); }
    }
    const rest = t.replace(re, ""); if (rest.includes("$")) warn.push(`flow ${fi + 1} step ${k + 1}: lone $ in "${rest.slice(0, 90)}"`);
  }));
  document.querySelectorAll(".katex-error").forEach((e) => out.push("page: " + e.textContent.slice(0, 120)));
  const p = document.createElement("pre"); p.id = "PROBE";
  p.textContent = JSON.stringify({ flows: flows.length, checked: n, errors: out, warnings: warn }); document.body.append(p);
}, 400));
</script></body>'''


def check(slug):
    hits = glob.glob(os.path.join(ROOT, "topics", "*", slug, "index.html"))
    if not hits: return {"errors": [f"no page {slug}"], "warnings": [], "flows": 0}
    page = hits[0]; probe = os.path.join(os.path.dirname(page), "_probe_katex.html")
    src = open(page, encoding="utf-8").read()
    i = src.rfind("</body>")
    open(probe, "w", encoding="utf-8").write(src[:i] + PROBE + src[i + len("</body>"):])
    try:
        r = site.chrome(["--virtual-time-budget=5000", "--dump-dom", "file://" + probe], timeout=120)
        m = re.search(r'<pre id="PROBE">(.*?)</pre>', r.stdout, re.S)
        if not m: return {"errors": ["probe did not run (page error or timeout)"], "warnings": [], "flows": 0}
        return json.loads(html.unescape(m[1]))
    finally:
        os.remove(probe)


if __name__ == "__main__":
    bad = 0
    for s in sys.argv[1:]:
        res = check(s)
        if res["errors"] or not res["flows"]:
            bad += 1; print(f"BAD {s}" + ("  (no flow found)" if not res["flows"] else ""), flush=True)
            for e in res["errors"]: print("     ", e)
        else:
            print(f"ok  {s}  ({res.get('checked', 0)} formulas in flow captions)", flush=True)
        for w in res["warnings"]: print("      warn:", w)
    sys.exit(1 if bad else 0)
