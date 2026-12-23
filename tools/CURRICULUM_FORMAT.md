# Curriculum file format (shared by the curriculum researchers and the site kit)

Each new site keeps its researched curriculum at `<site repo>/research/curriculum.md`:

```
# <Site title>: curriculum
> one paragraph: audience, scope, what "from the ground up" means here, sources consulted (with URLs)

## <Area title> | key=<short-key> | dir=<NN>-<kebab-area>
Topic name | what the page teaches (one line) | lab idea: what the reader changes and what they see | slug | year | priority | safety
...
```

- Areas: 8–16, in learning order. `key` is a short lowercase id (e.g. `mech`); `dir` is the folder name for that area's pages (`01-units-motion`).
- Topic lines: exactly 7 fields separated by ` | ` (keep a field empty rather than dropping it):
  1. **name**: short, as a page title would start;
  2. **teaches**: one plain sentence;
  3. **lab idea**: one sentence: the knobs (2–5) and the live picture; every topic must have a meaningful interactive lab;
  4. **slug**: short kebab-case, unique in the site;
  5. **year**: year of the key idea or invention if meaningful (for a timeline), else empty;
  6. **priority**: 1 = core (build first, about 25–35 per site), 2 = important, 3 = extra;
  7. **safety**: empty, or a one-line safety note; `pro-only:` at the start means the page explains how it works and how to recognise problems, but the work itself is for a licensed professional.
- Topics in each area are in learning order (prerequisites first). No duplicates across areas.
