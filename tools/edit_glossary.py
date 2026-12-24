#!/usr/bin/env python3
"""Edit existing glossary entries (under the shared lock).
usage:
  python3 tools/edit_glossary.py repoint "term" new-slug      # entry containing this name (any alias) links to new-slug
  python3 tools/edit_glossary.py drop-alias "entry first name" "alias"   # remove an over-matching alias
      (the alias may be the first name itself: the next name then becomes the title)
  python3 tools/edit_glossary.py rename "entry first name" "new name|alias"   # replace all names (e.g. a generic one-word entry)
  python3 tools/edit_glossary.py define "term" "new definition"            # replace the definition of the entry with this name
  python3 tools/edit_glossary.py delete "entry first name"                 # remove the entry completely
Several operations can be chained: repoint "A" a-slug repoint "B" b-slug ..."""
import fcntl, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(ROOT, "assets", "glossary.js")
lk = open(os.path.join(ROOT, "tools", ".lock"), "w"); fcntl.flock(lk, fcntl.LOCK_EX)
s = open(p, encoding="utf-8").read()
ENTRY = re.compile(r'G\("([^"]+)",(\s*"(?:[^"\\]|\\.)*",\s*)"([\w-]*)"\)')
args = sys.argv[1:]
if not args or args[0] in ("-h", "--help"): sys.exit(__doc__)
while args:
    op = args.pop(0)
    if op == "repoint":
        name, slug = args.pop(0), args.pop(0); n = 0
        def f(m):
            global n
            if name.lower() in [x.strip().lower() for x in m.group(1).split("|")]:
                n += 1; return f'G("{m.group(1)}",{m.group(2)}{json.dumps(slug)})'
            return m.group(0)
        s = ENTRY.sub(f, s); print(f"repoint {name!r} -> {slug}: {n} entr{'y' if n == 1 else 'ies'}")
    elif op == "drop-alias":
        first, alias = args.pop(0), args.pop(0); n = 0
        def g(m):
            global n
            names = m.group(1).split("|")
            if len(names) > 1 and names[0].lower() == first.lower() and alias.lower() in [x.lower() for x in names]:
                n += 1; names = [x for x in names if x.lower() != alias.lower()]
                return f'G("{"|".join(names)}",{m.group(2)}"{m.group(3)}")'
            return m.group(0)
        s = ENTRY.sub(g, s); print(f"drop-alias {alias!r} from {first!r}: {n}")
    elif op in ("rename", "define", "delete"):
        key = args.pop(0); val = args.pop(0) if op != "delete" else None; n = 0
        def h(m):
            global n
            names = [x.strip() for x in m.group(1).split("|")]
            hit = names[0].lower() == key.lower() if op != "define" else key.lower() in [x.lower() for x in names]
            if not hit: return m.group(0)
            n += 1
            if op == "delete": return "\x00"
            if op == "rename": return f'G({json.dumps(val)},{m.group(2)}"{m.group(3)}")'
            return f'G("{m.group(1)}", {json.dumps(val, ensure_ascii=False)}, "{m.group(3)}")'
        s = ENTRY.sub(h, s)
        if op == "delete": s = re.sub(r"^[ \t]*\x00;?[ \t]*\n", "", s, flags=re.M).replace("\x00", "")
        print(f"{op} {key!r}: {n} entr{'y' if n == 1 else 'ies'}")
    else:
        sys.exit("unknown op " + op)
open(p + ".new", "w", encoding="utf-8").write(s); os.replace(p + ".new", p)
