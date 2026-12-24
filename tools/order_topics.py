#!/usr/bin/env python3
"""Put the pages of assets/topics.js into the order of the researched plan (research/plan.json), area by area.

tools/newpage.py appends new pages, so a page built late lands behind later topics in the learning path. This tool only
moves whole entries: no entry is changed, added or dropped. A page that is not in the plan stays right after the page
it follows now.

usage: python3 tools/order_topics.py [--check]     --check only reports (exit code 1 if the order differs)
"""
import importlib.util as _u, json, os, re, sys
_s = _u.spec_from_file_location("sitekit", os.path.join(os.path.dirname(os.path.abspath(__file__)), "site.py"))
site = _u.module_from_spec(_s); _s.loader.exec_module(site)

ENTRY = re.compile(r'(?m)^  \{ slug: "([^"]+)", cat: "([^"]+)"')


def ordered(src, plan, cats):
    """(new source, slugs that changed place)"""
    a = src.index("window.TOPICS"); a = src.index("[", a) + 1; b = src.index("\n];", a) + 1
    body = src[a:b]; hits = list(ENTRY.finditer(body))
    if not hits: return src, []
    head = body[:hits[0].start()]
    items = [(m[1], m[2], body[m.start():(hits[i + 1].start() if i + 1 < len(hits) else len(body))]) for i, m in enumerate(hits)]
    rank = {t["slug"]: i for i, t in enumerate(plan)}; keys = {}; last = {}
    for i, (slug, cat, _) in enumerate(items):
        if slug in rank: last[cat] = rank[slug]
        keys[slug] = (cats.index(cat), rank.get(slug, last.get(cat, -1)), slug not in rank, i)
    new = sorted(items, key=lambda x: keys[x[0]])
    assert sorted(x[2] for x in new) == sorted(x[2] for x in items) and len(keys) == len(items)
    before = sorted(items, key=lambda x: cats.index(x[1]))   # the page order the site shows now
    return src[:a] + head + "".join(x[2] for x in new) + src[b:], [n[0] for o, n in zip(before, new) if o[0] != n[0]]


def main():
    check = "--check" in sys.argv[1:]
    with site.lock():
        src = open(site.REGISTRY, encoding="utf-8").read()
        plan = json.load(open(site.PLAN, encoding="utf-8"))["topics"]
        new, moved = ordered(src, plan, list(site.read_block("CATS", src)))
        if new != src and not check: site.write_registry(new)
    print(f"{len(moved)} pages {'out of place' if check else 'moved'}" + (": " + " ".join(moved) if moved else ""))
    sys.exit(1 if check and moved else 0)


if __name__ == "__main__": main()
