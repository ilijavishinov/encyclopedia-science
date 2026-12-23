#!/usr/bin/env python3
"""Smoke-test pages in headless Chrome: report JS console errors, missing files, broken formulas; save screenshots.

usage: python3 tools/smoke_test.py [slug | index | glossary | checklist ...] [--shots DIR] [--autoplay] [--jobs N] [--dark]
  (no slugs = every page)
  --autoplay  open pages with #autoplay so every ▶ button starts running (exercises animations and flows)
  --dark      screenshots in the dark theme
  --jobs N    pages tested side by side (default 1). Chrome always runs under `nice -n 19`, and a machine-wide
              lock lets only N Chrome processes run at once across all tools and agents: the user's computer
              slows down under parallel Chrome runs, so keep the default unless the user says otherwise.
"""
import importlib.util as _u, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
_s = _u.spec_from_file_location("sitekit", os.path.join(os.path.dirname(os.path.abspath(__file__)), "site.py"))
site = _u.module_from_spec(_s); _s.loader.exec_module(site)
ROOT = site.ROOT

TOP = {"index": "index.html", "glossary": "glossary.html", "checklist": "checklist.html"}


def missing_files(path):
    """Local files the page refers to (links, scripts, styles, its figure) that do not exist."""
    html, here = open(path, encoding="utf-8").read(), os.path.dirname(path)
    refs = re.findall(r'\b(?:href|src)="([^"#$]+)"', re.sub(r"<script>.*?</script>", "", html, flags=re.S))
    if os.path.exists(os.path.join(here, "python.js")): refs.append("figure.webp")
    return [f"missing file: {r}" for r in refs if not re.match(r"[a-z]+:", r) and not os.path.exists(os.path.join(here, r.split("#")[0].split("?")[0]))]


def broken_formulas(path):
    """Formulas with a bare "<" before a letter: the browser reads it as an HTML tag and drops text. Write &lt; instead."""
    html = re.sub(r"<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->", "", open(path, encoding="utf-8").read(), flags=re.S)
    tag = re.compile(r"</?(?:b|i|em|strong|span|code|li|p|div|td|th|tr|ul|ol|a|h\d|br|label|sub|sup|table|option)\b[^<]*>")
    return [f"unescaped < in a formula (write &lt;): {f[max(0, m.start() - 20):m.start() + 30]!r}"
            for a, b in re.findall(r"\$\$(.+?)\$\$|\$([^$\n]+?)\$", html, flags=re.S) for f in [a or b]
            for m in re.finditer(r"<(?=[A-Za-z/!?])", f) if not tag.match(f, m.start())]


def run(path, shot=None, width=1400, height=1100, autoplay=False, dark=False, slots=1):
    url = "file://" + path + ("#autoplay" if autoplay else "")
    args = ["--enable-logging=stderr", "--v=0", f"--window-size={width},{height}",
            f"--virtual-time-budget={12000 if autoplay else 4000}", "--hide-scrollbars"]
    if dark: args += ["--force-dark-mode", "--blink-settings=preferredColorScheme=0"]
    args += [f"--screenshot={shot}"] if shot else ["--dump-dom"]
    try:
        p = site.chrome(args + [url], timeout=90, slots=slots)
    except subprocess.TimeoutExpired:
        return ["TIMEOUT: page did not finish within 90 s"]
    errs = [l for l in p.stderr.splitlines() if "CONSOLE" in l and ("Error" in l or "error" in l or "Uncaught" in l)]
    if not shot and 'class="katex-error"' in p.stdout: errs.append("KaTeX could not render a formula (.katex-error on the page)")
    return errs


def main():
    argv, known = sys.argv[1:], site.topics()
    shots = None
    autoplay = "--autoplay" in argv
    if autoplay: argv.remove("--autoplay")
    dark = "--dark" in argv
    if dark: argv.remove("--dark")
    if "--shots" in argv:
        i = argv.index("--shots"); shots = argv[i + 1]; del argv[i:i + 2]
        os.makedirs(shots, exist_ok=True)
    jobs = 1
    if "--jobs" in argv:
        i = argv.index("--jobs"); jobs = max(1, int(argv[i + 1])); del argv[i:i + 2]
    targets = argv or [*TOP, *known]
    bad = 0

    def check(s):
        path = os.path.join(ROOT, TOP[s]) if s in TOP else site.page(s) if s in known else ""
        if not os.path.exists(path):
            return None
        shot = os.path.join(shots, s + ("-dark" if dark else "") + ".png") if shots else None   # one Chrome run per page
        return missing_files(path) + broken_formulas(path) + run(path, shot, autoplay=autoplay, dark=dark, slots=jobs)

    with ThreadPoolExecutor(jobs) as pool:
        for s, errs in zip(targets, pool.map(check, targets)):
            if errs is None:
                print(f"MISSING  {s}", flush=True); bad += 1; continue
            print(("FAIL " if errs else "ok   ") + s, flush=True)
            for e in dict.fromkeys(errs):
                print("      ", e[:400]); bad += 1
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
