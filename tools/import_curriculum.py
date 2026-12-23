#!/usr/bin/env python3
"""Import the researched curriculum: research/curriculum.md -> the site's areas, wishlist and plan.

usage: python3 tools/import_curriculum.py [--check] [--input PATH]
  --check        only validate and print the summary; nothing is written
  --input PATH   another curriculum file (default research/curriculum.md)

Format: CURRICULUM_FORMAT.md of the encyclopedia kit (summary):
  # <Site title>: curriculum
  > one paragraph: audience, scope, sources
  ## <Area title> | key=<short-key> | dir=<NN>-<kebab-area>        (optional extra fields: short=<label>, color=s1..s8)
  Topic name | teaches | lab idea | slug | year | priority | safety   (7 fields separated by " | ")

Writes (under the shared lock):
  assets/topics.js   the CATS block: key -> {name, short, dir, color}, in curriculum order. Areas that already have
                     pages but are missing from the curriculum are kept at the end (with a warning).
  tools/checklist.txt  "## Area" headings and "Name | teaches" lines; the slug of an item that already has a page
                     is kept (third field), so the wishlist keeps showing what is built.
  research/plan.json machine-readable plan: areas, and per topic its area, name, teaches, lab, slug, year,
                     priority, safety, pro (safety starts with "pro-only:") and order.
  checklist.html     rebuilt.
Topic lines with the wrong number of fields, duplicate slugs and bad keys are reported; the import stops on errors.
"""
import datetime, importlib.util as _u, json, os, re, subprocess, sys
_s = _u.spec_from_file_location("sitekit", os.path.join(os.path.dirname(os.path.abspath(__file__)), "site.py"))
site = _u.module_from_spec(_s); _s.loader.exec_module(site)
ROOT = site.ROOT
KEBAB = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
COLORS = [f"s{i}" for i in range(1, 9)]


def parse_year(raw, where, warn):
    """'1687', '-250', '250 BCE', 'c. 1600', '1600s', '1900-1910' -> int; '' -> None."""
    y = raw.strip()
    if not y or y.lower() in ("-", "—", "–", "n/a", "none"): return None
    m = re.fullmatch(r"(?:c\.?\s*|ca\.?\s*|about\s+)?(-?\d{1,4})s?(?:\s*[-–—]\s*\d{1,4})?\s*(BCE|BC|CE|AD)?", y, re.I)
    if not m:
        warn.append(f"{where}: year {raw!r} is not a number: left empty"); return None
    v = int(m[1])
    return -abs(v) if (m[2] or "").upper() in ("BCE", "BC") else v


def short_name(title):
    if len(title) <= 18: return title
    for sep in (" & ", ", ", ": ", " and ", " – ", " — "):
        head = title.split(sep)[0]
        if 3 <= len(head) <= 18: return head
    words = title.split()
    out = words[0]
    for w in words[1:]:
        if len(out) + 1 + len(w) > 18: break
        out += " " + w
    return out


def parse(text):
    errors, warn = [], []
    title, about, areas, topics, slugs = "", [], [], [], {}
    area = None
    for n, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("<!--"): continue
        if line.startswith("# ") and not title:
            title = re.sub(r":\s*curriculum\s*$", "", line[2:].strip(), flags=re.I); continue
        if line.startswith(">"):
            if area is None: about.append(line.lstrip("> ").strip())
            continue
        if line.startswith("## "):
            parts = [p.strip() for p in line[3:].split("|")]
            fields = dict(p.split("=", 1) for p in parts[1:] if "=" in p)
            fields = {k.strip().lower(): v.strip() for k, v in fields.items()}
            name, key, d = parts[0], fields.get("key", ""), fields.get("dir", "")
            if not re.fullmatch(r"[a-z][a-z0-9]{0,15}", key): errors.append(f"line {n}: area {name!r}: key={key!r} must be a short lowercase id")
            if not re.fullmatch(r"\d{2}-[a-z0-9]+(?:-[a-z0-9]+)*", d): errors.append(f"line {n}: area {name!r}: dir={d!r} must look like 01-units-motion")
            if any(a["key"] == key for a in areas): errors.append(f"line {n}: area key {key!r} is used twice")
            if any(a["dir"] == d for a in areas): errors.append(f"line {n}: area dir {d!r} is used twice")
            color = fields.get("color", "")
            if color and color not in COLORS: warn.append(f"line {n}: color={color!r} is not s1..s8: ignored"); color = ""
            area = {"key": key, "dir": d, "title": name, "short": fields.get("short") or short_name(name), "color": color, "line": n}
            areas.append(area); continue
        if line.startswith("#"): continue
        if " | " not in line and not line.endswith(" |"):
            warn.append(f"line {n}: not a topic line (no ' | '): ignored: {line[:70]}"); continue
        if area is None:
            errors.append(f"line {n}: topic before the first '## Area' heading"); continue
        # " | " separates the fields; a line may end in " |" when the last field (safety) is empty
        f = [x.strip() for x in re.split(r"\s\|(?=\s|$)", line.lstrip("-* "))]
        if len(f) != 7:
            errors.append(f"line {n}: {len(f)} fields instead of 7 (name | teaches | lab idea | slug | year | priority | safety): {line[:90]}"); continue
        name, teaches, lab, slug, year, prio, safety = f
        lab = re.sub(r"^lab(?: idea)?\s*:\s*", "", lab, flags=re.I)
        if not KEBAB.fullmatch(slug): errors.append(f"line {n}: slug {slug!r} is not kebab-case"); continue
        if slug in slugs: errors.append(f"line {n}: slug {slug!r} already used on line {slugs[slug]}"); continue
        slugs[slug] = n
        try:
            p = int(prio)
            if p not in (1, 2, 3): raise ValueError
        except ValueError:
            warn.append(f"line {n}: priority {prio!r} is not 1, 2 or 3: using 2"); p = 2
        if not name or not teaches: errors.append(f"line {n}: empty name or 'teaches' field")
        if not lab: warn.append(f"line {n}: {slug}: no lab idea (every topic needs a meaningful interactive lab)")
        topics.append({"area": area["key"], "dir": area["dir"], "name": name, "teaches": teaches, "lab": lab, "slug": slug,
                       "year": parse_year(year, f"line {n}", warn), "priority": p, "safety": safety,
                       "pro": safety.lower().startswith("pro-only"), "order": len(topics)})
    names = {}
    for t in topics:
        k = t["name"].lower()
        if k in names: warn.append(f"topic name {t['name']!r} appears twice ({names[k]}, {t['slug']}): the wishlist tags both")
        names[k] = t["slug"]
    if not 8 <= len(areas) <= 16: warn.append(f"{len(areas)} areas (the format asks for 8-16)")
    for a in areas:
        if not any(t["area"] == a["key"] for t in topics): warn.append(f"area {a['key']!r} has no topics")
    return {"title": title, "about": " ".join(about), "areas": areas, "topics": topics}, errors, warn


def main(argv):
    check = "--check" in argv
    src = os.path.join(ROOT, "research", "curriculum.md")
    if "--input" in argv: src = os.path.abspath(argv[argv.index("--input") + 1])
    if not os.path.exists(src): sys.exit(f"no curriculum at {src}")
    cur, errors, warn = parse(open(src, encoding="utf-8").read())
    for w in warn: print("  warn:", w)
    for e in errors: print("  ERROR:", e)
    n1 = sum(t["priority"] == 1 for t in cur["topics"])
    print(f"{os.path.relpath(src, ROOT)}: {len(cur['areas'])} areas, {len(cur['topics'])} topics "
          f"(priority 1: {n1}, 2: {sum(t['priority'] == 2 for t in cur['topics'])}, 3: {sum(t['priority'] == 3 for t in cur['topics'])}); "
          f"{sum(t['year'] is not None for t in cur['topics'])} with a year, {sum(bool(t['safety']) for t in cur['topics'])} with a safety note "
          f"({sum(t['pro'] for t in cur['topics'])} pro-only)")
    if not 25 <= n1 <= 35: print(f"  note: {n1} core topics (the format suggests about 25-35)")
    if errors: sys.exit(f"{len(errors)} errors: nothing written")
    if check: return
    with site.lock():
        # ---- areas
        reg = open(site.REGISTRY, encoding="utf-8").read()
        old, built = site.read_block("CATS", reg), site.topics()
        cats = {}
        for i, a in enumerate(cur["areas"]):
            color = a["color"] or (old.get(a["key"], {}).get("color")) or COLORS[i % len(COLORS)]
            cats[a["key"]] = {"name": a["title"], "short": a["short"], "dir": a["dir"], "color": color}
        for k, v in old.items():
            if k not in cats and k in built.values():
                print(f"  warn: area {k!r} has pages but is not in the curriculum: kept at the end"); cats[k] = v
            elif k in cats and v["dir"] != cats[k]["dir"] and k in built.values():
                print(f"  warn: area {k!r} has pages in topics/{v['dir']}: keeping that folder (the curriculum says {cats[k]['dir']})")
                cats[k]["dir"] = v["dir"]
        site.write_registry(site.write_block("CATS", cats, reg))
        # ---- checklist (keeps the slugs of built pages)
        path = os.path.join(ROOT, "tools", "checklist.txt")
        tags, used = {}, set()
        for line in open(path, encoding="utf-8") if os.path.exists(path) else []:
            parts = [x.strip() for x in line.split("|")]
            if not line.startswith("#") and len(parts) >= 3 and parts[2]: tags[parts[0].lower()] = (parts[0], parts[2])
        out = ["# Topic wishlist: \"## Area\" headings, then \"Name | description | slug\" lines (slug = the page, once built).",
               "# Written by tools/import_curriculum.py from research/curriculum.md; tools/newpage.py fills in the slugs.", ""]
        for a in cur["areas"]:
            out.append(f"## {a['title']}")
            for t in (t for t in cur["topics"] if t["area"] == a["key"]):
                tag = tags.get(t["name"].lower(), ("", ""))[1] or (t["slug"] if t["slug"] in built else "")
                if tag: used.add(tag)
                out.append(f"{t['name']} | {t['teaches']}" + (f" | {tag}" if tag else ""))
            out.append("")
        orphans = [(n, s) for n, s in tags.values() if s not in used and s in built]
        if orphans:
            out.append("## Other built pages")
            out += [f"{n} | (not in the current curriculum) | {s}" for n, s in orphans] + [""]
        open(path + ".new", "w", encoding="utf-8").write("\n".join(out)); os.replace(path + ".new", path)
        # ---- plan
        plan = {"title": cur["title"], "about": cur["about"], "source": os.path.relpath(src, ROOT),
                "imported": datetime.date.today().isoformat(),
                "areas": [{k: a[k] for k in ("key", "dir", "title", "short")} | {"color": cats[a["key"]]["color"]} for a in cur["areas"]],
                "topics": cur["topics"]}
        os.makedirs(os.path.dirname(site.PLAN), exist_ok=True)
        open(site.PLAN + ".new", "w", encoding="utf-8").write(json.dumps(plan, ensure_ascii=False, indent=1) + "\n")
        os.replace(site.PLAN + ".new", site.PLAN)
        subprocess.run([sys.executable, os.path.join(ROOT, "tools", "build_checklist.py")], check=True)
    print(f"wrote the areas (assets/topics.js), tools/checklist.txt and research/plan.json")


if __name__ == "__main__":
    main(sys.argv[1:])
