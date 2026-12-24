"""Chemical bonds: ionic, covalent and metallic.
Place pairs of atoms on the van Arkel-Ketelaar triangle (average and difference of Pauling electronegativities),
colour its zones with the page's rough guide, and plot Pauling's estimate of ionic character."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
ATOM_A = "Na"     # any symbol in EN below
ATOM_B = "Cl"

# revised Pauling electronegativities (Allred 1961, as collected by WebElements)
EN = {"H": 2.20, "Li": 0.98, "Be": 1.57, "B": 2.04, "C": 2.55, "N": 3.04, "O": 3.44, "F": 3.98, "Na": 0.93,
      "Mg": 1.31, "Al": 1.61, "Si": 1.90, "P": 2.19, "S": 2.58, "Cl": 3.16, "K": 0.82, "Ca": 1.00, "Ga": 1.81,
      "Ge": 2.01, "As": 2.18, "Se": 2.55, "Br": 2.96, "Rb": 0.82, "Sr": 0.95, "Sn": 1.96, "I": 2.66, "Cs": 0.79,
      "Ba": 0.89}
XMIN, XMAX = 0.79, 3.98
REFS = [("Cs", "Cs"), ("Na", "Na"), ("Mg", "Al"), ("Si", "Si"), ("Ga", "As"), ("H", "H"), ("C", "C"), ("Cl", "Cl"),
        ("F", "F"), ("H", "Cl"), ("H", "O"), ("C", "O"), ("Al", "Cl"), ("Mg", "O"), ("Na", "Cl"), ("Li", "F"),
        ("Cs", "F")]
ZONES = ["metallic", "metalloids and semiconductors", "non-polar covalent", "polar covalent", "ionic"]


def ionic_character(d):
    return 1 - np.exp(-d**2 / 4)          # Pauling's empirical estimate


def zone(hi, d):                          # the page's rough guide (borders drawn by eye)
    return np.select([d > 1.8, hi < 1.85, hi < 2.2, d < 0.4], [4, 0, 1, 2], default=3)


def place(a, b):
    xa, xb = EN[a], EN[b]
    return (xa + xb) / 2, abs(xa - xb)


m, d = np.meshgrid(np.linspace(0.6, 4.2, 500), np.linspace(0, 3.4, 400))
inside = (d <= 2 * (m - XMIN)) & (d <= 2 * (XMAX - m))
z = np.where(inside, zone(m + d / 2, d), np.nan).astype(float)

fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4.6), layout="constrained", width_ratios=[1.4, 1])
colours = ["C0", "C6", "C2", "C3", "C7"]
for k, (name, c) in enumerate(zip(ZONES, colours)):
    ax.contourf(m, d, np.where(z == k, 1.0, np.nan), levels=[0.5, 1.5], colors=[c], alpha=0.25)
    ax.plot([], [], "s", color=c, alpha=0.5, label=name)
ax.plot([XMIN, XMAX, (XMIN + XMAX) / 2, XMIN], [0, 0, XMAX - XMIN, 0], color="0.4", lw=1.2)
for a, b in REFS:
    x, y = place(a, b)
    ax.plot(x, y, "o", color="0.4", ms=3.5)
    ax.annotate(a + b if a != b else a, (x, y), textcoords="offset points", xytext=(0, 5), ha="center", fontsize=7.5)
x0, y0 = place(ATOM_A, ATOM_B)
ax.plot(x0, y0, "o", color="C1", ms=10, label=f"{ATOM_A}–{ATOM_B}")
ax.set(xlabel="average electronegativity (χA + χB) / 2", ylabel="difference |χA − χB|", xlim=(0.6, 4.2),
       ylim=(-0.1, 3.4), title="the bonding triangle (van Arkel–Ketelaar)")
ax.legend(fontsize=8, loc="upper left")

ds = np.linspace(0, 3.3, 200)
bx.plot(ds, 100 * ionic_character(ds), "C0", lw=2, label="1 − exp(−Δχ²/4)")
for t in (0.4, 1.8):
    bx.axvline(t, color="0.6", ls="--", lw=1)
for a, b in [("H", "Cl"), ("H", "F"), ("Na", "Cl"), ("Cs", "F")]:
    dd = abs(EN[a] - EN[b])
    bx.plot(dd, 100 * ionic_character(dd), "o", color="C1")
    bx.annotate(f"{a}{b}", (dd, 100 * ionic_character(dd)), textcoords="offset points", xytext=(-6, 6), ha="right")
bx.set(xlabel="electronegativity difference Δχ", ylabel="ionic character (%)", ylim=(0, 100),
       title="Pauling's estimate of ionic character")
bx.legend(loc="lower right")

dd = abs(EN[ATOM_A] - EN[ATOM_B])
print(f"{ATOM_A}: chi = {EN[ATOM_A]:.2f}, {ATOM_B}: chi = {EN[ATOM_B]:.2f}")
print(f"difference {dd:.2f}, average {x0:.3f}, ionic character {100 * ionic_character(dd):.0f} %")
print("rough guide:", ZONES[int(zone(max(EN[ATOM_A], EN[ATOM_B]), dd))])
w = [(XMAX - max(EN[ATOM_A], EN[ATOM_B])), (min(EN[ATOM_A], EN[ATOM_B]) - XMIN), dd]
print("closeness to the corners metallic / covalent / ionic: "
      + " / ".join(f"{100 * v / (XMAX - XMIN):.0f} %" for v in w))
plt.show()
