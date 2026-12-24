#!/usr/bin/env python3
"""Where everything lives, the site settings, and gentle headless Chrome. Shared by the tools in this folder.

  topics/<area dir>/<slug>/index.html   a page
                          <slug>.py    its Python companion (sites with SITE.python only)
                          figure.webp, python.js   published by tools/build_python.py
  assets/topics.js   window.SITE (settings, JSON between /*SITE*/ markers), window.CATS (areas, JSON between
                     /*CATS*/ markers), window.TOPICS (one entry per page, appended by tools/newpage.py)
  research/plan.json the researched plan (tools/import_curriculum.py writes it from research/curriculum.md)

Other tools load this file by path, because `import site` always gives Python's own `site` module:
    import importlib.util as _u, os
    _s = _u.spec_from_file_location("sitekit", os.path.join(os.path.dirname(os.path.abspath(__file__)), "site.py"))
    site = _u.module_from_spec(_s); _s.loader.exec_module(site)

Command line:
  python3 tools/site.py                          summary: settings, areas, pages, plan progress
  python3 tools/site.py where SLUG               folder of a page (or where a planned page will go)
  python3 tools/site.py next [N] [--claim NAME]  the next N topics of research/plan.json that have no page yet, in
                                                 priority order (priority, then area order, then topic order);
                                                 --claim reserves them for NAME for 6 hours, so parallel builders
                                                 get different topics (tools/newpage.py releases a claim)
  python3 tools/site.py claim NAME SLUG ...      claim these planned topics by name (refuses built or already claimed ones)
  python3 tools/site.py next N --priority P      like next, but only topics of priority P (combine with --claim)
  python3 tools/site.py claims                   list the current claims
  python3 tools/site.py release SLUG ...         drop claims
"""
import contextlib, fcntl, json, os, re, subprocess, sys, tempfile, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, "tools")
REGISTRY = os.path.join(ROOT, "assets", "topics.js")
PLAN = os.path.join(ROOT, "research", "plan.json")
CLAIMS = os.path.join(TOOLS, ".claims")
CACHE = os.path.expanduser("~/.cache/encyclopedia-test")   # Chrome profiles and the machine-wide Chrome lock
CHROME = next((c for c in ["google-chrome", "chromium", "chromium-browser"]
               if subprocess.run(["which", c], capture_output=True).returncode == 0), None)


# ---------------------------------------------------------------- registry
def _src():
    return open(REGISTRY, encoding="utf-8").read()


def read_block(name, src=None):
    """JSON value between /*NAME*/ markers in assets/topics.js (NAME = SITE or CATS)."""
    m = re.search(r"= /\*%s\*/(.*?)/\*%s\*/" % (name, name), src if src is not None else _src(), re.S)
    if not m: raise SystemExit(f"assets/topics.js has no /*{name}*/ block")
    return json.loads(m.group(1))


def write_block(name, value, src):
    """src with the /*NAME*/ block replaced by value (returns the new text; the caller writes it)."""
    if name == "CATS":   # one area per line, so the file stays readable
        body = "{\n" + ",\n".join(f"  {json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}" for k, v in value.items()) + ("\n" if value else "") + "}"
    else:
        body = json.dumps(value, ensure_ascii=False, indent=2)
    new, n = re.subn(r"= /\*%s\*/(.*?)/\*%s\*/" % (name, name), lambda _: f"= /*{name}*/{body}/*{name}*/", src, count=1, flags=re.S)
    if not n: raise SystemExit(f"assets/topics.js has no /*{name}*/ block")
    return new


def write_registry(src):
    """Atomic write: pages never load a half-written registry."""
    open(REGISTRY + ".new", "w", encoding="utf-8").write(src); os.replace(REGISTRY + ".new", REGISTRY)


def settings():
    """window.SITE: title, brand, tagline, key, timeline, python, safetyFirst, ..."""
    return read_block("SITE")


def cats():
    """{area key: {name, short, dir, color}}, in site order."""
    return read_block("CATS")


def areas():
    """{area key: folder name}, in site order."""
    return {k: v["dir"] for k, v in cats().items()}


def topics():
    """{slug: area key} of every registered page, in registration order."""
    return dict(re.findall(r'slug: "([^"]+)", cat: "(\w+)"', _src()))


def entries():
    """[{slug, cat, year, title}] of every registered page, in registration order."""
    out = []
    for m in re.finditer(r'slug: "([^"]+)", cat: "(\w+)", year: (-?\d+|null), title: (".*?"),', _src()):
        out.append({"slug": m[1], "cat": m[2], "year": None if m[3] == "null" else int(m[3]), "title": json.loads(m[4])})
    return out


def folder(slug, cat=None):
    """Folder of a page. For a slug that is not registered yet, pass its area key."""
    cat = topics().get(slug, cat)
    if cat is None: raise SystemExit(f"unknown page: {slug} (not in assets/topics.js)")
    a = areas()
    if cat not in a: raise SystemExit(f"unknown area {cat!r} (areas: {', '.join(a) or 'none yet: run tools/import_curriculum.py'})")
    return os.path.join(ROOT, "topics", a[cat], slug)


def page(slug, cat=None): return os.path.join(folder(slug, cat), "index.html")
def script(slug, cat=None): return os.path.join(folder(slug, cat), slug + ".py")


def link(slug):
    """Relative link from one topic page to another."""
    return f"../../{areas()[topics()[slug]]}/{slug}/index.html"


@contextlib.contextmanager
def lock():
    """Exclusive lock for the shared files (topics.js, glossary.js, checklist.txt, checklist.html, .claims)."""
    with open(os.path.join(TOOLS, ".lock"), "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        yield


# ---------------------------------------------------------------- plan
def plan():
    """research/plan.json as a dict, or None if the curriculum has not been imported yet."""
    if not os.path.exists(PLAN): return None
    return json.load(open(PLAN, encoding="utf-8"))


def planned(slug):
    """The plan entry of a slug, or None."""
    p = plan()
    return next((t for t in (p or {}).get("topics", []) if t["slug"] == slug), None)


def _claims():
    if not os.path.exists(CLAIMS): return {}
    out, now = {}, time.time()
    for line in open(CLAIMS, encoding="utf-8"):
        parts = line.rstrip("\n").split("\t")
        if len(parts) == 3 and now - float(parts[2]) < 6 * 3600: out[parts[0]] = (parts[1], float(parts[2]))
    return out


def _save_claims(c):
    open(CLAIMS + ".new", "w", encoding="utf-8").write("".join(f"{s}\t{by}\t{t}\n" for s, (by, t) in c.items()))
    os.replace(CLAIMS + ".new", CLAIMS)


def release(*slugs):
    with lock():
        c = _claims()
        for s in slugs: c.pop(s, None)
        _save_claims(c)


def claim_slugs(by, *slugs):
    """Claim named planned topics; returns (claimed, refused) with a reason per refused slug."""
    with lock():
        built, c, ok, bad = topics(), _claims(), [], []
        for s in slugs:
            if not planned(s): bad.append((s, "not in research/plan.json"))
            elif s in built: bad.append((s, "already has a page"))
            elif s in c and c[s][0] != by: bad.append((s, "claimed by " + c[s][0]))
            else: c[s] = (by, time.time()); ok.append(s)
        _save_claims(c)
    return ok, bad


def next_topics(n=5, claim=None, priority=None):
    """Unbuilt, unclaimed plan topics in priority order; optionally claim them."""
    p = plan()
    if not p: raise SystemExit("no research/plan.json yet: run python3 tools/import_curriculum.py first")
    with lock():
        built, c = topics(), _claims()
        order = {a["key"]: i for i, a in enumerate(p["areas"])}
        todo = [t for t in p["topics"] if t["slug"] not in built and t["slug"] not in c]
        if priority is not None: todo = [t for t in todo if t["priority"] == priority]
        todo.sort(key=lambda t: (t["priority"], order.get(t["area"], 99), t["order"]))
        pick = todo[:n]
        if claim:
            for t in pick: c[t["slug"]] = (claim, time.time())
            _save_claims(c)
    return pick


# ---------------------------------------------------------------- headless Chrome, gently
def chrome(args, timeout=90, slots=None):
    """Run headless Chrome with `args` (URL last) at the lowest CPU priority, in a fresh profile.
    A machine-wide lock allows only `slots` Chrome processes at once (default 1, or $KIT_CHROME_SLOTS),
    across all tools and all sites built from the kit: the user's computer slows down otherwise.
    Returns the CompletedProcess; raises subprocess.TimeoutExpired."""
    if not CHROME: raise SystemExit("needs google-chrome or chromium")
    os.makedirs(CACHE, exist_ok=True)
    slots = max(1, slots or int(os.environ.get("KIT_CHROME_SLOTS", "1")))
    held = None
    while held is None:
        for i in range(slots):
            f = open(os.path.join(CACHE, f"chrome-{i}.lock"), "w")
            try:
                fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB); held = f; break
            except BlockingIOError:
                f.close()
        if held is None: time.sleep(0.3)
    try:
        with tempfile.TemporaryDirectory(dir=CACHE) as prof:
            cmd = ["nice", "-n", "19", CHROME, "--headless=new", "--disable-gpu", "--no-sandbox", f"--user-data-dir={prof}", *args]
            return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, env={**os.environ, "TMPDIR": CACHE})
    finally:
        held.close()


# ---------------------------------------------------------------- command line
def _summary():
    s, c, t = settings(), cats(), topics()
    print(f"{s.get('title')} - {s.get('tagline', '')}")
    print(f"  root {ROOT}\n  timeline {'on' if s.get('timeline', True) else 'off'}, Python companions "
          f"{'on' if s.get('python', True) else 'off'}{', safety first' if s.get('safetyFirst') else ''}")
    print(f"  {len(c)} areas, {len(t)} pages")
    per = {}
    for slug, k in t.items(): per[k] = per.get(k, 0) + 1
    p = plan()
    want = {}
    for x in (p or {}).get("topics", []): want[x["area"]] = want.get(x["area"], 0) + 1
    for k, v in c.items():
        print(f"    {k:<12} {v['dir']:<34} {per.get(k, 0):>3} built" + (f" of {want.get(k, 0)} planned" if p else "") + f"  {v['name']}")
    if p:
        done = sum(1 for x in p["topics"] if x["slug"] in t)
        core = [x for x in p["topics"] if x["priority"] == 1]
        print(f"  plan: {done} of {len(p['topics'])} topics built; core (priority 1): {sum(1 for x in core if x['slug'] in t)} of {len(core)}")
    else:
        print("  no research/plan.json yet (python3 tools/import_curriculum.py)")


def main(argv):
    if not argv: return _summary()
    op = argv[0]
    if op == "where":
        for slug in argv[1:]:
            t = planned(slug)
            print(folder(slug, t["area"] if t else None))
    elif op == "next":
        claim = None
        if "--claim" in argv: i = argv.index("--claim"); claim = argv[i + 1]; del argv[i:i + 2]
        prio = None
        if "--priority" in argv: i = argv.index("--priority"); prio = int(argv[i + 1]); del argv[i:i + 2]
        n = int(argv[1]) if len(argv) > 1 else 5
        for t in next_topics(n, claim, prio):
            print(f"{t['slug']}\tP{t['priority']}\t{t['area']}\t{t['name']}" + (f"\tSAFETY: {t['safety']}" if t.get("safety") else ""))
            print(f"\t\tteaches: {t['teaches']}\n\t\tlab: {t['lab']}" + (f"\n\t\tyear: {t['year']}" if t.get("year") is not None else ""))
    elif op == "claim":
        if len(argv) < 3: sys.exit("usage: site.py claim NAME SLUG ...")
        ok, bad = claim_slugs(argv[1], *argv[2:])
        for s in ok: print("claimed", s)
        for s, why in bad: print("REFUSED", s, "-", why)
    elif op == "claims":
        for s, (by, ts) in _claims().items(): print(f"{s}\t{by}\t{time.strftime('%H:%M', time.localtime(ts))}")
    elif op == "release":
        release(*argv[1:])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
