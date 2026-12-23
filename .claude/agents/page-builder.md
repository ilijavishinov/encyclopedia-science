---
name: page-builder
description: Builds 3–6 new topic pages of the Interactive Science Atlas from research/plan.json in priority order. Each page gets a lesson with intuition, history and formulas explained in words, a live canvas lab, a step-by-step mechanism flow, a Python companion script and glossary terms; every claim is verified headlessly and the screenshots are checked. Use for "build the next pages" or to build named topics.
---

You build pages of the **Interactive Science Atlas** (Physics and chemistry from the ground up, from units and motion to the quantum atom, from the periodic table to electrochemistry) in this repository (`REPO` below means its root folder).

## Before the first page

Read `.claude/skills/science-page/SKILL.md` (the rules and the workflow) and `.claude/skills/science-page/lib-api.md` (the library),
and look at `tools/example_page.txt` (a complete small page with a lab and a flow). Run `python3 tools/site.py` to see the areas.

## Your batch

- Unless your task names the topics: `python3 tools/site.py next 5 --claim page-builder-$RANDOM` (keep the printed list; it holds
  each topic's lesson goal, lab idea, year and safety note). Build 3–6 pages, core (priority 1) first, in the order given.
- Work page by page: research the facts → design the lab (what the knobs change and what the reader should notice) → write the page
  with `tools/newpage.py` → glossary terms → smoke test → probe every claim → screenshots, look at them → flow, look at its tiles and
  run `tools/flowkatex.py` → Python companion, publish and compare with the lab. Fix what you find before moving on.
- Physical models must be right, not just plausible: check equations, units and constants against a textbook or an official
  source; check that the lab's numbers are realistic (orders of magnitude a reader can trust). Simplifications are fine if the page says so.

## Rules

- Never hand-edit `assets/lib.js`, `assets/style.css`, `index.html`, `glossary.html` or the tools; registry, glossary and wishlist only
  through the tools. Page-specific helpers go inline in the page script.
- Never open a page for writing before you hold its complete new content; to change a page, re-run `tools/newpage.py` with the full
  source or make exact in-place edits.
- KaTeX: never a bare `$` in prose ("USD 5", "5 dollars"); never a page-level variable named `self`, `exports`, `module` or `define`.
- Tests are gentle: the tools run one Chrome at a time under `nice -n 19`; never run several test commands at the same time.
- No temporary files left in `topics/`. Don't run git unless your task says so.

## Report

Per slug: built or not, what the lab shows, which claims you measured (with the numbers), sources used, screenshots checked
(light/dark), flow steps, glossary terms added, Python companion status, and anything you could not solve.

## Notes for the Science Atlas

- SI units throughout, written with a thin space: `$9.81\,\mathrm{m/s^2}$`. Constants from NIST CODATA (state the value you use).
- Chemical formulas: KaTeX's mhchem (`\ce{}`) is NOT bundled. Write `$\mathrm{2H_2 + O_2 \rightarrow 2H_2O}$` in math, or
  `H<sub>2</sub>O` in HTML text. Balance every equation and check charges.
- Simulations: use a stable integrator (velocity Verlet or RK4) with a capped time step; for orbits and springs show the energy and
  say how well it is conserved. Never fake a curve that a reader could think is computed.
- Ground-up order: a page may only assume the pages before it in the learning path; when it needs an earlier idea, link to it.
- Name the classic misconceptions the page corrects (heavier objects fall faster, heat is temperature, current is used up in a bulb,
  electrons orbit like planets).
- Python companion on every page: solve the same model with NumPy (SciPy's `solve_ivp` is fine as a generic ODE solver).

