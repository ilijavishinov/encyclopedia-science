# Interactive Science Atlas

**Physics and chemistry from the ground up, one idea per page, each with a live lab.**

From measuring a table to the quantum atom, and from the periodic table to batteries: physics and chemistry built up one idea at a time.

Every idea gets its own page: a plain-language lesson, the key formulas explained in words, a live lab you can play with, and a
step-by-step animation of how the thing works. No install, no build step, no internet connection needed: download it and open
`index.html`.

## What is on a page

- **The intuition:** the idea in plain language, and how it works step by step.
- **Watch it run:** an animation that plays the mechanism one step at a time.
- **The lesson:** history, formulas, and under every formula an explanation in words with each symbol defined.
- **The lab:** live graphics with sliders, menus and buttons, computed in your browser.
- **Try this:** experiments with the lab that show the point, and where the simple picture breaks down.
- **The Python code:** a short script that computes the same graphics with NumPy and Matplotlib, in the folder of the page.
- **Tooltips:** hover over an underlined term to see its definition.

## Start

```bash
git clone https://github.com/ilijavishinov/encyclopedia-science.git
cd encyclopedia-science
xdg-open index.html          # macOS: open index.html   Windows: start index.html
```

On the start page you can search all topics (press `/`), browse the timeline, or follow the learning path from
area to area. On a page, **Alt + ← / →** goes to the previous or next topic, and the **Theme** button switches between auto, light,
gray and dark. The **Wishlist** shows every planned topic, with the built ones marked.

## Topics

The site is being built area by area, following a researched curriculum (`research/curriculum.md`). The wishlist
(`checklist.html`) shows the whole plan and what is already built.

## Run the Python scripts

Every script stands alone. The knobs are the variables at the top: change one and run it again.

```bash
pip install -r requirements.txt          # NumPy, SciPy, Matplotlib
python topics/<area>/<slug>/<slug>.py
```

## How far you can trust it

The site is built with an AI assistant (Claude Code). Every page is tested automatically, and the claims in the "Try this" boxes are
checked by running the labs. Subject experts have **not** reviewed the texts. If you need a fact for your work, look it up in the
cited source. Labs are simplified models made to show the mechanism; each page says what is simplified. Corrections are welcome:
please open an issue.

## How pages are built

<details>
<summary>Project layout</summary>

```
index.html              start page: search, timeline, all topics by area
glossary.html           every term with its definition and page
checklist.html          the wishlist: every planned topic, with the built ones marked
topics/<area>/<slug>/   one folder per topic
assets/topics.js        site settings, areas and the register of all topics
assets/glossary.js      the terms behind the tooltips
assets/lib.js           shared library: math, random numbers, plots, controls, animation, the step-by-step player
assets/style.css        layout, light, gray and dark theme
assets/vendor/katex/    KaTeX, for the formulas
research/               the researched curriculum (curriculum.md) and the plan generated from it (plan.json)
tools/import_curriculum.py  turn the curriculum into areas, wishlist and plan
tools/newpage.py        create a page and register it
tools/add_glossary.py   add terms (edit_glossary.py changes them)
tools/build_python.py   run the Python scripts and put their figure and output on the pages
tools/smoke_test.py     open pages in headless Chrome and report errors
tools/probe.py          measure a lab without opening a browser window
tools/site.py           the state of the site, and the next topics to build
.claude/                the guide for writing a page, and the helper agents
```

</details>

<details>
<summary>Structure of a page, and the steps to add one</summary>

Every lesson follows the same structure:

```html
<div class="intuition"><b>The intuition</b><p>…plain language…</p>
  <div class="how-title">How it works, step by step</div><ol class="how"><li>…</li></ol></div>
<h2>…</h2> <p>…</p>
$$ formula $$
<span class="fx"><b>In words:</b> what it says… <span class="sym">$x$ — meaning</span></span>
<div class="callout try"><b>Try this</b><ul><li>…</li></ul></div>
<div class="refs">References: …</div>
```

1. `python3 tools/site.py next` lists the next planned topics, in priority order.
2. Write the page in the compact format of `tools/newpage.py` (described at the top of that file; a full example is
   `tools/example_page.txt`). It creates the folder, registers the topic and marks it in the wishlist.
3. Add new technical terms with `tools/add_glossary.py`.
4. Write `<slug>.py` in the same folder and publish it: `.venv/bin/python tools/build_python.py <slug>`.
5. Run the smoke test on the page.

The full guide, with the lesson structure and the lab rules, is `.claude/skills/science-page/SKILL.md`.

</details>

<details>
<summary>Tests</summary>

```bash
python3 tools/smoke_test.py                                  # every page
python3 tools/smoke_test.py some-slug --shots /tmp/shots     # some pages, with screenshots
python3 tools/smoke_test.py --autoplay                       # also press every ▶ button
python3 tools/selftest.py                                    # the engine, with a throwaway example page
```

Needs `google-chrome` or `chromium`. The tests run one browser at a time at low priority, so the computer stays usable.

</details>

## Credits

Formulas are drawn with [KaTeX](https://katex.org) (MIT License, included in `assets/vendor/katex/`).
