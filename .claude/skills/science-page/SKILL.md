---
name: science-page
description: Build, extend or fix topic pages of the Interactive Science Atlas in this repo (Physics and chemistry from the ground up, from units and motion to the quantum atom, from the periodic table to electrochemistry), one concept per page with an intuition box, formulas each explained "in words", hoverable glossary terms, a live canvas lab with knobs and a step-by-step mechanism flow. Use when adding or editing pages under topics/, working through research/plan.json or tools/checklist.txt, adding glossary terms, or verifying lab claims.
---

# Building a page of the Interactive Science Atlas

Static, dependency-free site: `index.html` (search, timeline, cards by area), `glossary.html`, `checklist.html`
(topic wishlist), shared JS in `assets/`. One folder per concept, grouped by area: `topics/<NN-area>/<slug>/index.html`
plus its Python companion `<slug>.py` and the published `figure.webp` + `python.js`. Areas (key, folder, colour) are the CATS block of
`assets/topics.js`, written from the researched curriculum by `tools/import_curriculum.py`; `research/plan.json` lists every planned
topic with its lesson goal, lab idea, slug, year, priority and safety note. `python3 tools/site.py` prints the state of the site.
Open files directly in a browser (no server needed).

**Never hand-edit the shared files** `assets/lib.js`, `assets/style.css`, `assets/vendor/`, `index.html`, `glossary.html` and the kit tools:
they come from the shared kit (../encyclopedia-kit) and are overwritten when the site is updated. If the library lacks something, write a
page-local helper in the page's script and report the need. Edit `assets/topics.js`, `assets/glossary.js`, `tools/checklist.txt` and
`checklist.html` only through the tools below: they take a file lock, so several authors can work in parallel. The shell's working
directory can reset between commands: always `cd REPO && …` in the same command.

## Science Atlas specifics

- Ground-up order: each page assumes only the pages before it; link to them. Calculus appears first on its own page and is always
  explained in words.
- Units: SI with a thin space (`$3.0\,\mathrm{m/s}$`); constants from NIST CODATA. Chemical formulas without mhchem (not bundled):
  `$\mathrm{CH_4 + 2O_2 \rightarrow CO_2 + 2H_2O}$` or HTML subscripts.
- Simulations: velocity Verlet or RK4 with a capped time step; show conserved quantities as readouts.

## Workflow (per page, or per batch of 3–6 pages)

1. **Pick the topics**: `python3 tools/site.py next 5 --claim <your-name>` lists (and reserves for 6 hours) the next unbuilt topics of
   the plan in priority order, with what each page teaches, its lab idea, year and safety note. Build the core (priority 1) first.
2. **Research the facts** before writing: textbooks, standards, manufacturer documentation, official agencies (WebSearch/WebFetch).
   Every number, date, name and rule on the page must come from a source you checked; put the key sources in the references.
3. **Write the page** with the generator (one heredoc can hold several pages):
   ```bash
   cd REPO && python3 tools/newpage.py <<'EOF'
   @@page my-slug
   cat: mech               # area key (python3 tools/site.py lists them)
   year: 1687              # year of the key idea, for the timeline (-250 = 250 BCE); leave out if no year is meaningful
   title: Newton's laws of motion
   who: Isaac Newton (1687)                 # optional
   paper: Philosophiae Naturalis Principia Mathematica (1687)   # optional
   blurb: One plain sentence shown on cards and the timeline.
   noterms: charge, field  # optional: glossary terms used here in another sense (no tooltip)
   css: .x{...}            # optional page CSS (one line)
   @@lesson
   ...lesson HTML...
   @@lab                   # optional; default = canvas#c + div#leg + div#ctl + div#ro
   ...aside HTML...
   @@script
   ...lab JS, then the flow IIFE, ending with init(); draw();
   @@end
   EOF
   ```
   It creates `topics/<NN-area>/<slug>/index.html`, registers the topic, tags its wishlist item (the plan's topic with the same slug;
   or name items with `item:` lines), rebuilds `checklist.html`, releases your claim, and prints `PROBLEMS:` if the lesson misses a
   required part. Re-running with the same slug and title
   overwrites your page; a different title on an existing slug is refused. Link to another topic with `<a href="other-slug.html">`.
4. **Glossary**: add every new technical term the lesson uses (matched case-insensitively; the first occurrence in each paragraph of a
   lesson gets a hover tooltip):
   ```bash
   python3 tools/add_glossary.py <<'EOF'
   torque|moment of force | The turning effect of a force: force times its distance from the pivot. | torque
   EOF
   ```
   Format: `name|alias | plain-language definition (1–2 sentences) | slug that explains it`. Existing names are skipped; re-point with
   `python3 tools/edit_glossary.py repoint "term" your-slug`, drop an over-matching alias with `drop-alias "entry first name" "alias"`, rename a generic one-word entry with `rename "entry first name" "longer name|alias"`, fix a definition with `define "term" "new text"`, or remove an entry with `delete "entry first name"`. Never hand-edit glossary.js.
   Never add generic one-word aliases ("load", "head", "stroke") that would underline everyday words.
5. **Test** (gently: the tools run one Chrome at a time under `nice -n 19`; never start several test commands in parallel):
   `python3 tools/smoke_test.py slug1 slug2 --autoplay --shots /tmp/<dir>` must print `ok` for each. Then
   `python3 tools/shotgrid.py /tmp/<dir>/grid.png /tmp/<dir> slug1 slug2 …` and **look at the image** (Read tool): labels overlapping?
   faint or invisible marks? empty plots? legend present for 2+ series? readouts sensible? Check dark mode with `--dark` on a few pages.
   Headless screenshots only catch the first frames: to see a finished run use
   `python3 tools/shot_after.py SLUG "init(); draw();" 'for(let i=0;i<3000;i++) step(); draw();' /tmp/x.png [--dark]`.
6. **Verify every quantitative claim** of "Try this" and the text by running the lab headlessly:
   `python3 tools/probe.py SLUG "init(); draw();" 'ui.set("k", 3, false); init(); for(let i=0;i<500;i++) step(); return {x: readNow()};'`
   (the JS runs after the LAST occurrence of the anchor and sees all page-level variables). Never claim a number you did not see.
   If the toy behaves differently from the textbook story, change the parameters or say so on the page.
7. **Flow**: `SHOTS=/tmp/<dir> tools/flowshots.sh SLUG NSTEPS` and look at the tiled image; `python3 tools/flowkatex.py SLUG` must print `ok`.
8. **Python companion**: see below.

## Lesson anatomy (required parts, in this order)

```html
<div class="intuition"><b>The intuition</b>
  <p>Plain-language picture of what it is and why it works; an everyday analogy; no symbols needed.</p>
  <div class="how-title">How it works, step by step</div>
  <ol class="how"><li>4–6 concrete steps, light math ok ($…$)</li></ol>
</div>
<h2>…</h2>
<p>Short history or context: who, what problem, what changed; how it is used today.</p>
$$ display formula $$
<span class="fx"><b>In words:</b> what the formula says and why it has this shape.<span class="sym">$x$ — meaning (unit); $y$ — meaning (unit)</span></span>
<!-- 0–4 formulas, EVERY $$…$$ followed by its .fx; more <h2> sections, <p>s, callouts between -->
<div class="callout try"><b>Try this</b><ul><li>3–4 concrete experiments with the lab and what you will see (verified!)</li></ul></div>
<div class="refs">References: Author, "Title" (publisher or venue, year); … (real, well-known sources only)</div>
```

- `<div class="callout safety">` (amber) for anything that can hurt people or property; `<div class="callout pro">` (red) when the work
  itself is for a licensed professional: then the page explains how it works and how to recognise problems, but gives no step-by-step
  instructions for the work. A topic whose plan entry has a safety note needs one of the two; `pro-only` topics need the red one.
- Write for a smart beginner who starts from zero: intuition before formalism; define every symbol and give its unit; one idea per
  paragraph; numbers with units (SI first, other common units in brackets where readers use them); mention pitfalls and common
  misconceptions; connect to neighbouring topics by name and link them.
- Use `&lt;` for `<` inside math and HTML text. **Never write a bare `$` in prose** (KaTeX reads it as the start of a formula): write
  "USD 5" or "5 dollars". **Never name a page-level variable `self`, `exports`, `module` or `define`**: it breaks KaTeX rendering.

## Lab rules

- At least one live canvas that changes with 2–5 controls (sliders/selects/checkboxes/buttons); click/drag where natural. It must show
  the mechanism or the relationship the page teaches, not decoration. Honest toy models: say what is simplified (`<p><b>About the
  model.</b> …</p>` just above "Try this").
- Everything is computed in the browser (no network, no images). Seeded randomness: `const R = L.Random(seed)`.
- Animations: `const loop = L.loop((dt) => { …; draw(); if (done) return false; });` and a button with `id: "play"` plus
  `L.playButton(ui.els.play, loop, ["▶ Run", "⏸ Pause"])` (the smoke test's `--autoplay` presses it).
- Colours only via `L.col("s1".."s8" | "neutral" | "ink" | "ink2" | "surface")`, `L.seq(t)`, `L.div(t)`, so all themes work; set
  `plot.ondraw = draw` so theme changes redraw. `L.col("neutral")` is a very light grey: use `ink2` for grey lines.
- Always a legend (`L.legend`) for 2+ series; readouts (`L.readout`) for the key numbers with units; axis labels with units.
- Keep a full redraw under ~30 ms; cap loops; cache expensive curves.
- End the script with the initial call, conventionally `init(); draw();` (the probe anchor).

## Mechanism flow (every page where something "runs")

Below the intuition box, a step-by-step animation of the mechanism itself running on a concrete example: what goes in, what happens,
what comes out, in order (a piston stroke, a reaction step, current through a circuit, water through a trap, load through a beam).
Not a chart of results: the lab does that. API in [lib-api.md](lib-api.md); a full example in `tools/example_page.txt`.
- 4–8 steps of 2.5–5 s; each `how` index points at the matching `<li>` of the intuition's how-list, and every how-step is covered.
- Concrete and honest: the real numbers of a small example, ideally the lab's own state. Show things moving (tokens along arrows,
  parts lighting up as they act); highlight what happens now, dim the rest. Iterative processes: show 2–3 cycles changing state.
- Readable at 560–720 px wide: font ≥ 10.5 px, nothing overlapping or running off boxes (use `max`, `g.wrap`). Plain captions.
- Only skip the flow if nothing on the topic "runs" (pure overviews); then say why in your report.

## Python companion: `topics/<NN-area>/<slug>/<slug>.py`

A short standalone script that computes the page's graphics, for a reader who wants to see and change the real code. The page shows it
in a panel below the lesson (code, figure, printed output). Example: `tools/example_page.py`.
- Structure: docstring (title line + 1–2 plain sentences) → imports → `# --- knobs (same as on the page) ---` with UPPER_CASE variables
  that have the page's default values and a comment listing the options → small functions → compute → draw (ONE figure,
  `layout="constrained"`) → `print` the page's main readouts (with units) → `plt.show()`.
- Implement the physics/method itself in readable NumPy (SciPy only for generic tools: ODE solvers, special functions, constants).
  Port the lab's model with the same constants. Seeded `np.random.default_rng(SEED)` if random. About 40–130 lines, lines ≤ 110
  chars, runs in under 10 s. No imports from this repo, no files read or written, no network.
- Colours: default cycle `"C0"`, `"C1"`, … (the build applies the site palette), `"k"`, `"0.6"`.
- Setup once: `uv venv .venv && uv pip install --python .venv/bin/python -r requirements.txt pillow`.
- Publish: `.venv/bin/python tools/build_python.py slug1 slug2` (failures and warnings from invalid maths are refused).
- Test the knobs: `.venv/bin/python tools/build_python.py --try slug 'KNOB="option"' 'A=1; B=2'` for every option and extreme values.
- Compare with the page: exact quantities must equal the lab's (`tools/probe.py`); a mismatch is a bug in one of the two: fix it.
- Look at the figures: `.venv/bin/python tools/build_python.py --grid /tmp/<dir>/py.png slug1 slug2 …`, then Read the image.

## Before you report

- `python3 tools/smoke_test.py <your slugs>` prints `ok` for each; `python3 tools/flowkatex.py <your slugs>` prints `ok`.
- You looked at the screenshots (light, and dark for some) and the flow tiles, and fixed what was wrong.
- Every "Try this" number was measured with `tools/probe.py`; every fact has a source you checked.
- No temporary files left in `topics/`. Don't run git unless your task says so: report the slugs and files changed.

Library reference: [lib-api.md](lib-api.md). Areas: `python3 tools/site.py`. Curriculum format: `tools/CURRICULUM_FORMAT.md`.
