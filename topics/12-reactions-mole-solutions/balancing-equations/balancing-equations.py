"""Chemical equations and balancing.
Counts the atoms of every element (and the charge) on both sides of a reaction, and finds the smallest whole
coefficients that balance it by solving the element-count equations with linear algebra."""
import re
from fractions import Fraction
from math import lcm
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
REACTION = "methane"   # "methane", "hydrogen", "ammonia", "rust", "propane", "ethanol", "photo", "acid", "silver"
COEFFS = [1, 1, 1, 1]  # your coefficients, reactants first (one per species); None = use the balanced answer

MASS = {"H": 1.008, "C": 12.011, "N": 14.007, "O": 15.999, "Al": 26.982, "Cl": 35.45, "Fe": 55.845,
        "Cu": 63.546, "Ag": 107.87}            # IUPAC standard atomic weights (abridged), g/mol
REACTIONS = {
    "methane": (["CH4", "O2"], ["CO2", "H2O"]), "hydrogen": (["H2", "O2"], ["H2O"]),
    "ammonia": (["N2", "H2"], ["NH3"]), "rust": (["Fe", "O2"], ["Fe2O3"]),
    "propane": (["C3H8", "O2"], ["CO2", "H2O"]), "ethanol": (["C2H5OH", "O2"], ["CO2", "H2O"]),
    "photo": (["CO2", "H2O"], ["C6H12O6", "O2"]), "acid": (["Al", "HCl"], ["AlCl3", "H2"]),
    "silver": (["Cu", "Ag+"], ["Cu2+", "Ag"])}


def parse(formula):
    """'Cu2+' -> ({'Cu': 1}, 2): atom counts and charge of one formula."""
    charge, m = 0, re.search(r"(\d*)([+-])$", formula)
    if m:
        charge = (1 if m[2] == "+" else -1) * int(m[1] or 1)
        formula = formula[: m.start()]
    count = {}
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        count[el] = count.get(el, 0) + int(n or 1)
    return count, charge


left, right = REACTIONS[REACTION]
species = [parse(f) for f in left + right]
elements = sorted({e for c, _ in species for e in c}, key=lambda e: (e == "H", e == "O", e))
rows = elements + (["charge"] if any(q for _, q in species) else [])
# one row per element (and charge): atoms per formula, products counted negative, so A @ coefficients = 0
A = np.array([[(c.get(r, 0) if r != "charge" else q) * (1 if k < len(left) else -1) for k, (c, q) in enumerate(species)]
              for r in rows], float)


def smallest_whole_solution(A):
    """The null space of A holds the balanced coefficients; scale its vector to the smallest whole numbers."""
    _, s, vt = np.linalg.svd(A)
    v = vt[-1] / vt[-1][np.argmax(np.abs(vt[-1]))]
    fr = [Fraction(x).limit_denominator(100) for x in v]
    scale = lcm(*[f.denominator for f in fr])
    w = np.array([int(f * scale) for f in fr])
    return w // np.gcd.reduce(w) * np.sign(w[0])


best = smallest_whole_solution(A)
nu = np.array(best if COEFFS is None else COEFFS[: len(species)])
counts_in = {r: sum(nu[k] * ((c.get(r, 0)) if r != "charge" else q) for k, (c, q) in enumerate(species[: len(left)]))
             for r in rows}
counts_out = {r: sum(nu[len(left) + k] * ((c.get(r, 0)) if r != "charge" else q)
                     for k, (c, q) in enumerate(species[len(left):])) for r in rows}
mass = [sum(MASS[e] * n for e, n in c.items()) for c, _ in species]
m_in, m_out = (sum(nu[k] * mass[k] for k in ks) for ks in (range(len(left)), range(len(left), len(species))))
ok = all(counts_in[r] == counts_out[r] for r in rows)

fig, (ax, bx) = plt.subplots(1, 2, figsize=(10, 3.8), width_ratios=[2, 1], layout="constrained")
y = np.arange(len(rows))[::-1]
colours = ["C2" if counts_in[r] == counts_out[r] else "C7" for r in rows]
ax.barh(y, [-counts_in[r] for r in rows], color=colours, alpha=0.6)
ax.barh(y, [counts_out[r] for r in rows], color=colours, alpha=0.6)
for yi, r in zip(y, rows):
    ax.text(-counts_in[r] - 0.2, yi, str(counts_in[r]), ha="right", va="center")
    ax.text(counts_out[r] + 0.2, yi, str(counts_out[r]), ha="left", va="center")
ax.axvline(0, color="k", lw=1)
top = max(4, *counts_in.values(), *counts_out.values()) * 1.3
ax.set(yticks=y, yticklabels=rows, xlim=(-top, top), xlabel="atoms in the reactants  |  atoms in the products",
       title="balanced" if ok else "not balanced yet")
ax.set_xticks(ax.get_xticks(), [f"{abs(t):g}" for t in ax.get_xticks()])
bx.bar(["in", "out"], [m_in, m_out], color=["C0", "C1"])
bx.set(ylabel="mass (g), coefficients read as moles", title="mass in and out")

def side(fs, cs):
    return " + ".join((f"{c} " if c > 1 else "") + f for f, c in zip(fs, cs))


print("your equation:    ", side(left, nu[: len(left)]), "->", side(right, nu[len(left):]), "(balanced)" if ok else "")
print("balanced answer:  ", side(left, best[: len(left)]), "->", side(right, best[len(left):]))
print("atoms in / out:   ", ", ".join(f"{r} {counts_in[r]}/{counts_out[r]}" for r in rows))
print(f"mass in: {m_in:.2f} g, mass out: {m_out:.2f} g; molecules in -> out: {nu[:len(left)].sum()} -> {nu[len(left):].sum()}")
plt.show()
