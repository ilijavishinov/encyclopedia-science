"""The mole and molar mass.
Convert a weighed mass to moles, particles and atoms with the molar mass and the Avogadro constant, and show
how many particles fit in a cube of growing size, from one particle spacing to the whole sample."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
SUBSTANCE = "water"   # "water", "ethanol", "sugar", "salt", "carbon", "aluminium", "iron", "gold"
MASS_G = 18.015       # mass of the sample in grams (0.001 .. 1000)

NA = 6.02214076e23    # Avogadro constant, per mol (exact since 2019)
AW = {"H": 1.0080, "C": 12.011, "O": 15.999, "Na": 22.990, "Cl": 35.45, "Al": 26.982, "Fe": 55.845, "Au": 196.97}
SUBS = {   # formula as (element, count), density in g/cm3, what one particle is
    "water": ([("H", 2), ("O", 1)], 0.997, "molecule"), "ethanol": ([("C", 2), ("H", 6), ("O", 1)], 0.789, "molecule"),
    "sugar": ([("C", 12), ("H", 22), ("O", 11)], 1.58, "molecule"), "salt": ([("Na", 1), ("Cl", 1)], 2.17, "formula unit"),
    "carbon": ([("C", 1)], 2.267, "atom"), "aluminium": ([("Al", 1)], 2.70, "atom"), "iron": ([("Fe", 1)], 7.874, "atom"),
    "gold": ([("Au", 1)], 19.282, "atom"),
}


def molar_mass(parts):
    return sum(k * AW[e] for e, k in parts)       # g/mol: standard atomic weights read as grams per mole


def spacing_m(name):   # mean distance between neighbouring particles (ions counted singly for salt)
    parts, rho, ent = SUBS[name]
    per = 2 if name == "salt" else 1
    return (molar_mass(parts) / (rho * NA) / per) ** (1 / 3) / 100


parts, rho, ent = SUBS[SUBSTANCE]
M = molar_mass(parts)
n = MASS_G / M                    # amount, mol
N = n * NA                        # particles
atoms = N * sum(k for e, k in parts)
V = MASS_G / rho                  # cm3
side = V ** (1 / 3) / 100         # m

fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4.4), layout="constrained", width_ratios=[1.3, 1])
L = np.logspace(-10, -1, 300)     # cube edge in m
for i, name in enumerate(SUBS):
    s = spacing_m(name)
    count = (L / s) ** 3 / (2 if name == "salt" else 1)    # particles (formula units for salt) in a cube of edge L
    ax.loglog(L, np.maximum(count, 1e-3), color=f"C{i}", lw=2.2 if name == SUBSTANCE else 1, label=name)
ax.axhline(NA, color="0.4", ls="--", lw=1)
ax.text(1e-7, NA * 5, "one mole = 6.022e23 particles", fontsize=9, color="0.3")
ax.plot(side, N, "o", color="k", ms=7, label=f"your sample ({MASS_G:g} g)")
ax.set(xlabel="edge of a cube of the substance (m)", ylabel="particles in the cube", ylim=(1e-1, 1e27),
       title="from one particle to a spoonful")
ax.legend(fontsize=8, ncol=2, loc="lower right")

names = list(SUBS)
mass_mol = [molar_mass(SUBS[k][0]) for k in names]
vol_mol = [m / SUBS[k][1] for k, m in zip(names, mass_mol)]
y = np.arange(len(names))
bx.barh(y - 0.2, mass_mol, 0.4, color="C1", label="mass of one mole (g)")
bx.barh(y + 0.2, vol_mol, 0.4, color="C0", label="volume of one mole (cm³)")
bx.set(yticks=y, yticklabels=names, xscale="log", xlabel="grams or cubic centimetres (log scale)",
       title="one mole of each substance")
bx.invert_yaxis()
bx.legend(fontsize=8, loc="lower right")

print(f"{SUBSTANCE}: molar mass M = {M:.3f} g/mol")
print(f"mass {MASS_G:g} g -> amount n = m / M = {n:.4g} mol")
print(f"{ent}s N = n * NA = {N:.4g}; {'ions' if SUBSTANCE == 'salt' else 'atoms'}: "
      f"{2 * N if SUBSTANCE == 'salt' else atoms:.4g}")
print(f"mass of one {ent}: {M / NA:.4g} g; volume {V:.4g} cm3, a cube {100 * side:.3g} cm on a side")
print(f"particle spacing (M / rho NA)^(1/3) = {1e9 * spacing_m(SUBSTANCE):.3f} nm")
plt.show()
