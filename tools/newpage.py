#!/usr/bin/env python3
"""Create topic pages from a compact source on stdin (or files given as arguments).

@@page <slug>
cat: mech                          (area key: see python3 tools/site.py)
year: 1687                         (optional: year of the key idea, places the page on the timeline; -250 = 250 BCE)
title: Page title
who: People (year)                 (optional)
paper: Key work (year)             (optional)
blurb: One-line summary for cards and the timeline.
item: Checklist item name          (optional, repeatable: tags tools/checklist.txt with the slug; by default the
                                    topic of the same slug in research/plan.json is tagged)
libs: extra                        (optional extra assets/<name>.js files)
css: .x{...}                       (optional page-specific CSS)
noterms: charge, field             (optional: glossary terms this page uses in another sense, no tooltip)
@@lesson
...lesson HTML (intuition, how, history, $$formulas$$ + .fx, try, refs)...
@@lab                               (optional; default = one canvas #c + legend #leg + controls #ctl + readout #ro)
...aside HTML...
@@script
...lab JavaScript (ends with the initial call, e.g. init(); draw();)...
@@end

For each page it writes topics/<area folder>/<slug>/index.html (overwriting), registers the topic in
assets/topics.js (unless the slug exists), tags checklist items, checks the lesson structure (prints PROBLEMS:),
releases a claim made with `tools/site.py next --claim`, and finally rebuilds checklist.html.
Links to other topics: write href="slug.html"; they are turned into the right relative path."""
import importlib.util as _u, glob, json, os, re, subprocess, sys
_s = _u.spec_from_file_location("sitekit", os.path.join(os.path.dirname(os.path.abspath(__file__)), "site.py"))
site = _u.module_from_spec(_s); _s.loader.exec_module(site)
ROOT = site.ROOT

DEFAULT_LAB = '''  <div class="viz"><canvas id="c"></canvas><div id="leg"></div></div>
  <div class="controls" id="ctl"></div>
  <div id="ro"></div>'''


def parse(text):
    """Sections @@lesson / @@lab / @@script may come in any order after the metadata lines."""
    pages = []
    for chunk in re.split(r"^@@page\s+", text, flags=re.M)[1:]:
        slug, rest = chunk.split("\n", 1)
        rest = rest.split("\n@@end", 1)[0]
        parts = re.split(r"^@@(lesson|lab|script)[ \t]*\n", rest, flags=re.M)
        head, sec = parts[0], dict(zip(parts[1::2], parts[2::2]))
        meta = {"item": []}
        for line in head.splitlines():
            if ":" in line and not line.lstrip().startswith("#"):
                k, v = line.split(":", 1)
                k, v = k.strip(), re.sub(r"\s+#\s.*$", "", v).strip()   # "year: 1687   # comment"
                if k == "item": meta["item"].append(v)
                else: meta[k] = v
        assert "lesson" in sec and "script" in sec, f"{slug}: needs @@lesson and @@script sections"
        for need in ("cat", "title", "blurb"):
            assert meta.get(need), f"{slug}: needs a '{need}:' line"
        pages.append(dict(slug=slug.strip(), lesson=sec["lesson"].rstrip(), lab=sec.get("lab"), script=sec["script"].rstrip(), **meta))
    return pages


def year_of(p):
    y = (p.get("year") or "").strip()
    if not y: return None
    m = re.fullmatch(r"(-?\d+)\s*(BCE|BC)?", y, re.I)
    if not m: raise SystemExit(f"{p['slug']}: year must be a number like 1687 or -250 (or '250 BCE'), got {y!r}")
    return -abs(int(m[1])) if m[2] else int(m[1])


def write_page(p):
    libs = "".join(f'<script src="../../../assets/{l}.js"></script>\n' for l in p.get("libs", "").split())
    css = f"<style>{p['css']}</style>\n" if p.get("css") else ""
    noterms = ' data-noterms="%s"' % p["noterms"].replace('"', "&quot;") if p.get("noterms") else ""
    title = p["title"].replace("&", "&amp;").replace("<", "&lt;")
    html = f'''<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="../../../assets/vendor/katex/katex.min.css">
<link rel="stylesheet" href="../../../assets/style.css">
<script defer src="../../../assets/vendor/katex/katex.min.js"></script>
<script defer src="../../../assets/vendor/katex/auto-render.min.js"></script>
<script src="../../../assets/topics.js"></script>
<script src="../../../assets/lib.js"></script>
{libs}{css}</head>
<body data-topic="{p['slug']}"{noterms}>
<div class="layout">
<article class="lesson">
{p['lesson']}
</article>
<aside class="lab">
{(p['lab'] or DEFAULT_LAB).rstrip()}
</aside>
</div>
<script>
{p['script']}
</script>
</body></html>
'''
    known = site.topics()
    def to(m):
        if m.group(1) in known: return f'href="{site.link(m.group(1))}"'
        print(f"  WARN {p['slug']}: link to {m.group(1)}, which is not a page yet"); return m.group(0)
    html = re.sub(r'href="([a-z0-9-]+)\.html"', to, html)
    path = site.page(p["slug"], p["cat"])
    if known.get(p["slug"], p["cat"]) != p["cat"]: print(f"  NOTE {p['slug']} stays in area {known[p['slug']]!r}, where it is registered")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path + ".new", "w", encoding="utf-8").write(html); os.replace(path + ".new", path)


def register(p):
    s = open(site.REGISTRY, encoding="utf-8").read()
    if re.search(r'slug: "%s"' % re.escape(p["slug"]), s):
        return False
    cats = site.read_block("CATS", s)
    assert p["cat"] in cats, f"unknown cat {p['cat']} (areas: {', '.join(cats) or 'none yet: run tools/import_curriculum.py'})"
    j = lambda x: json.dumps(x, ensure_ascii=False)
    y = year_of(p)
    entry = (f'  {{ slug: {j(p["slug"])}, cat: {j(p["cat"])}, year: {"null" if y is None else y}, title: {j(p["title"])},\n'
             f'    who: {j(p.get("who", ""))}, paper: {j(p.get("paper", ""))},\n    blurb: {j(p["blurb"])} }},\n')
    end = s.index("];", s.index("window.TOPICS"))
    site.write_registry(s[:end] + entry + s[end:])
    return True


def tag_items(p):
    path = os.path.join(ROOT, "tools", "checklist.txt")
    names = p["item"]
    if not names:   # default: the topic of the same slug in the researched plan
        t = site.planned(p["slug"])
        names = [t["name"]] if t else []
    if not names: return
    lines = open(path, encoding="utf-8").read().split("\n")
    for name in names:
        hit = False
        for i, line in enumerate(lines):
            parts = [x.strip() for x in line.split("|")]
            if line.startswith("#") or parts[0] != name: continue
            parts = (parts + ["", ""])[:3]; parts[2] = p["slug"]
            lines[i] = " | ".join(parts); hit = True
        if not hit: print(f"  WARN checklist item not found: {name!r}")
    open(path + ".new", "w", encoding="utf-8").write("\n".join(lines)); os.replace(path + ".new", path)


def check(p, cfg):
    les, probs = p["lesson"], []
    n_disp = len(re.findall(r"\$\$.*?\$\$", les, re.S))
    for need, msg in [('class="intuition"', "intuition"), ('class="how"', "how-steps"), ("callout try", "try"), ('class="refs"', "refs")]:
        if need not in les: probs.append("no " + msg)
    if les.count('class="fx"') < n_disp: probs.append(f"fx {les.count('class=\"fx\"')} < {n_disp} formulas")
    # KaTeX pitfalls: a bare dollar sign in prose opens a formula; page-level self/exports/module/define break KaTeX
    prose = re.sub(r"\$\$.*?\$\$", "", re.sub(r"<script\b.*?</script>|<!--.*?-->", "", les, flags=re.S), flags=re.S)
    if prose.count("$") % 2: probs.append("odd number of $ signs (a bare dollar sign in prose? write 'USD 5' or '5 dollars')")
    bad = re.findall(r"(?:^|[;{}\s(])(?:const|let|var|function|class)\s+(self|exports|module|define|CATS|TOPICS|GLOSSARY|PYTHON|SITE|L)\b", p["script"])
    if bad: probs.append(f"page-level variable named {', '.join(sorted(set(bad)))} breaks KaTeX or the shared site scripts (CATS, TOPICS, GLOSSARY, PYTHON, SITE, L are taken): rename it")
    if p.get("lab") and re.search(r"<aside\b", p["lab"]):
        probs.append("@@lab holds only the lab's inner content: remove the <aside> wrapper (the tool adds it; two nest the panels)")
    tex = sorted({m.group(1) for m in re.finditer(r"(?<!\\)\\([A-Za-z]{2,})", p["script"]) if m.group(1) in TEX_WORDS})
    if tex: probs.append("single backslash before " + ", ".join("\\" + w for w in tex) + " in the script: inside JS strings write two (\\\\" + tex[0] + ")")
    t = site.planned(p["slug"])
    first = re.sub(r"^\s*(<!--.*?-->\s*)*", "", les, flags=re.S)
    if cfg.get("safetyFirst"):
        if not first.startswith('<div class="callout safety"'): probs.append('lesson must start with <div class="callout safety">')
        if "professional" not in les.lower(): probs.append("no word on when to call a professional")
    if t and (t.get("pro") and 'class="callout pro"' not in les):
        probs.append('plan marks this topic pro-only: add a <div class="callout pro"> (explain, do not instruct the work)')
    elif t and t.get("safety") and not re.search(r'class="callout (safety|pro)"', les):
        probs.append(f"plan has a safety note ({t['safety'][:60]}): add a <div class=\"callout safety\">")
    notes = ["no year: the page is not on the timeline (fine if no year is meaningful)"] if cfg.get("timeline", True) is not False and year_of(p) is None else []
    return probs, notes


# TeX commands that a single backslash inside a JS string silently breaks
TEX_WORDS = set('frac times cdot sqrt sum int alpha beta gamma delta Delta theta lambda mu sigma omega Omega pi rho tau phi varphi epsilon varepsilon partial nabla mathrm text left right approx le ge leq geq infty propto vec hat bar dot ddot overline mathbf boldsymbol quad qquad to rightarrow pm circ log ln exp sin cos tan operatorname displaystyle tfrac dfrac eta kappa chi psi Psi Phi Sigma Lambda Gamma Theta xi zeta nu ell hbar neq sim equiv'.split())


def relink(slugs):
    """Repair links that older pages wrote to these slugs before the pages existed (href="slug.html")."""
    pat = re.compile(r'href="(%s)\.html"' % "|".join(map(re.escape, slugs)))
    for path in glob.glob(os.path.join(ROOT, "topics", "*", "*", "index.html")):
        html = open(path, encoding="utf-8").read()
        new, n = pat.subn(lambda m: f'href="{site.link(m.group(1))}"', html)
        if n:
            open(path + ".new", "w", encoding="utf-8").write(new); os.replace(path + ".new", path)
            print(f"  relinked {n} waiting link(s) in {os.path.basename(os.path.dirname(path))}")


def main():
    text = "".join(open(f, encoding="utf-8").read() for f in sys.argv[1:]) if sys.argv[1:] else sys.stdin.read()
    cfg = site.settings()
    # shared files (topics.js, checklist.txt, checklist.html) are edited under an exclusive lock,
    # so several authors (or agents) can run this tool at the same time
    with site.lock():
        for p in parse(text):
            ts = open(site.REGISTRY, encoding="utf-8").read()
            m = re.search(r'slug: "%s", cat: "\w+", year: (?:-?\d+|null), title: (".*?"),' % re.escape(p["slug"]), ts)
            if m and json.loads(m.group(1)) != p["title"]:
                print(f"{p['slug']}: REFUSED - slug already used by another page titled {m.group(1)}; pick a different slug")
                continue
            new = register(p)
            write_page(p)
            tag_items(p)
            probs, notes = check(p, cfg)
            print(f"{p['slug']}: written{', registered' if new else ''}{'; PROBLEMS: ' + '; '.join(probs) if probs else ''}"
                  f"{'; NOTE: ' + '; '.join(notes) if notes else ''}")
        built = [p["slug"] for p in parse(text) if p["slug"] in site.topics()]
        if built: relink(built)
        subprocess.run([sys.executable, os.path.join(ROOT, "tools", "build_checklist.py")], check=True)
    for p in parse(text):
        if p["slug"] in site._claims(): site.release(p["slug"])


if __name__ == "__main__":
    main()
