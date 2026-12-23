"""Find single backslashes before letters inside mechanism-flow code (JS turns \t, \b, \f, \n, \r, \v into control
characters and drops the backslash of unknown escapes, so a TeX command written with one backslash breaks silently)."""
import glob, re, sys
bad = 0
for p in sorted(glob.glob("topics/*/*/index.html")):
    s = open(p, encoding="utf-8").read(); i = s.find("mechanism flow")
    if i < 0: continue
    for m in re.finditer(r"(?<!\\)\\(u[0-9a-fA-F]{4}|u\{[0-9a-fA-F]+\}|x[0-9a-fA-F]{2}|[A-Za-z]+)", s[i:]):
        w = m.group(1)
        if w == "n" or re.fullmatch(r"(u[0-9a-fA-F]{4}|u\{[0-9a-fA-F]+\}|x[0-9a-fA-F]{2})", w) or w in ("d", "s", "w", "D", "S", "W", "b", "B"):
            continue                                  # newline, unicode escape, or a regex class
        line = s[:i + m.start()].count("\n") + 1
        print(f"{p}:{line}: \\{w}"); bad += 1
print("total", bad); sys.exit(1 if bad else 0)
