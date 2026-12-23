#!/usr/bin/env python3
"""Check that the site's engine works, with a throwaway page that is removed again afterwards.

usage: python3 tools/selftest.py [--shots DIR] [--keep]
  1. backs up the shared files (assets/topics.js, glossary.js, python.js, tools/checklist.txt, checklist.html)
  2. adds a temporary area "selftest" and wishlist item, creates tools/example_page.txt with tools/newpage.py,
     adds a glossary term, and (on sites with Python companions, if a Python with NumPy and Matplotlib is found in
     .venv/bin/python or $KIT_PYTHON) publishes tools/example_page.py with tools/build_python.py
  3. runs the smoke test (with --autoplay) on the page and on index, glossary and checklist, with screenshots
     (default DIR /tmp/<site>-selftest), probes one "Try this" claim, renders every flow formula with KaTeX
     and screenshots the flow steps
  4. restores the backups byte for byte and deletes the page folder, so the site is exactly as before
     (--keep leaves the page in place for a look in the browser; run again without --keep to clean up)
Run it only when no other agent is writing pages: it holds no lock while the tools run.
Chrome runs one at a time under nice (tools/site.py).
"""
import importlib.util as _u, os, shutil, subprocess, sys
_s = _u.spec_from_file_location("sitekit", os.path.join(os.path.dirname(os.path.abspath(__file__)), "site.py"))
site = _u.module_from_spec(_s); _s.loader.exec_module(site)
ROOT, T = site.ROOT, os.path.join(site.ROOT, "tools")
SLUG, AREA, DIR = "kit-example-ohm", "selftest", "99-selftest"
FILES = ["assets/topics.js", "assets/glossary.js", "assets/python.js", "tools/checklist.txt", "checklist.html"]


def run(*cmd, env=None):
    print("$", " ".join(os.path.relpath(c, ROOT) if os.path.isabs(c) and c.startswith(ROOT) else c for c in cmd), flush=True)
    r = subprocess.run(list(cmd), cwd=ROOT, capture_output=True, text=True, env=env)
    out = (r.stdout + r.stderr).strip()
    if out: print("  " + out.replace("\n", "\n  "), flush=True)
    return r.returncode, out


def main(argv):
    keep = "--keep" in argv
    cfg = site.settings()
    shots = argv[argv.index("--shots") + 1] if "--shots" in argv else f"/tmp/{cfg.get('key', 'site')}-selftest"
    os.makedirs(shots, exist_ok=True)
    backup_dir = os.path.join(T, ".selftest-backup")
    if os.path.isdir(backup_dir):   # an earlier --keep run: restore that first
        restore(backup_dir); print("restored the state from before the earlier --keep run")
        if keep: pass
        else: return 0
    os.makedirs(backup_dir)
    for f in FILES:
        if os.path.exists(os.path.join(ROOT, f)): shutil.copy2(os.path.join(ROOT, f), os.path.join(backup_dir, f.replace("/", "__")))
    had_topics = os.path.isdir(os.path.join(ROOT, "topics"))
    open(os.path.join(backup_dir, "had_topics"), "w").write("1" if had_topics else "0")
    results = []
    try:
        with site.lock():
            src = open(site.REGISTRY, encoding="utf-8").read(); cats = site.read_block("CATS", src)
            cats[AREA] = {"name": "Kit self-test", "short": "Self-test", "dir": DIR, "color": "s3"}
            site.write_registry(site.write_block("CATS", cats, src))
            with open(os.path.join(T, "checklist.txt"), "a", encoding="utf-8") as fh:
                fh.write("\n## Kit self-test\nOhm's law | The kit's example page (removed after the test)\n")
        code, out = run(sys.executable, os.path.join(T, "newpage.py"), os.path.join(T, "example_page.txt"))
        lines = [l for l in out.splitlines() if l.startswith(SLUG)]
        results.append(("newpage", code == 0 and lines and "PROBLEMS" not in lines[0] and "WARN" not in out))
        p = subprocess.run([sys.executable, os.path.join(T, "add_glossary.py")], cwd=ROOT, capture_output=True, text=True,
                           input="Ohm's law | The current through a conductor is the voltage across it divided by its resistance. | " + SLUG + "\n")
        print("$ add_glossary.py\n  " + p.stdout.strip()); results.append(("glossary", "added 1" in p.stdout))
        if cfg.get("python", True) is not False:
            py = next((x for x in [os.path.join(ROOT, ".venv", "bin", "python"), os.environ.get("KIT_PYTHON", "")] if x and os.path.exists(x)), None)
            ok = py and subprocess.run([py, "-c", "import numpy, matplotlib"], capture_output=True).returncode == 0
            if ok:
                shutil.copy(os.path.join(T, "example_page.py"), os.path.join(site.folder(SLUG), SLUG + ".py"))
                code, out = run(py, os.path.join(T, "build_python.py"), SLUG)
                results.append(("build_python", code == 0 and "ok" in out))
            else:
                print("  (skipped the Python companion: no .venv/bin/python or $KIT_PYTHON with NumPy and Matplotlib)")
        code, out = run(sys.executable, os.path.join(T, "smoke_test.py"), SLUG, "index", "glossary", "checklist", "--autoplay", "--shots", shots)
        results.append(("smoke_test", code == 0))
        code, out = run(sys.executable, os.path.join(T, "probe.py"), SLUG, "init(); draw();",
                        'ui.set("V", 12, false); ui.set("R", 10, false); return { I: current(12, 10), P: +(12 * current(12, 10)).toFixed(2) };')
        results.append(("probe", '"I":1.2' in out and '"P":14.4' in out))
        code, out = run(sys.executable, os.path.join(T, "flowkatex.py"), SLUG)
        results.append(("flowkatex", code == 0))
        code, out = run(os.path.join(T, "flowshots.sh"), SLUG, "4", env={**os.environ, "SHOTS": shots})
        results.append(("flowshots", code == 0 and os.path.exists(os.path.join(shots, SLUG + "-flow.png"))))
        code, out = run(sys.executable, os.path.join(T, "shotgrid.py"), os.path.join(shots, "grid.png"), shots, SLUG, "index", "--full")
        results.append(("shotgrid", code == 0))
    finally:
        if keep:
            print(f"\nkept the page: {site.page(SLUG)}\n(run python3 tools/selftest.py again to restore the site)")
        else:
            restore(backup_dir)
    print("\n" + "\n".join(f"{'ok  ' if ok else 'FAIL'} {name}" for name, ok in results))
    print(f"screenshots: {shots}/index.png, {shots}/{SLUG}.png, {shots}/{SLUG}-flow.png, {shots}/grid.png")
    return 0 if all(ok for _, ok in results) else 1


def restore(backup_dir):
    for f in FILES:
        b = os.path.join(backup_dir, f.replace("/", "__"))
        if os.path.exists(b): shutil.copy2(b, os.path.join(ROOT, f))
        elif os.path.exists(os.path.join(ROOT, f)) and f == "assets/python.js": os.remove(os.path.join(ROOT, f))
    shutil.rmtree(os.path.join(ROOT, "topics", DIR), ignore_errors=True)
    if open(os.path.join(backup_dir, "had_topics")).read() == "0" and os.path.isdir(os.path.join(ROOT, "topics")) and not os.listdir(os.path.join(ROOT, "topics")):
        os.rmdir(os.path.join(ROOT, "topics"))
    shutil.rmtree(backup_dir)
    site.release(SLUG)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
