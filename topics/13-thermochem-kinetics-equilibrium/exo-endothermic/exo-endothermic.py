"""Exothermic and endothermic reactions.
Estimates a reaction's enthalpy change from average bond energies (bonds broken minus bonds formed), compares it
with the value from enthalpies of formation, and works out how much 500 g of water around the reaction warms."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
REACTION = "h2cl2"   # "h2cl2", "h2o2", "nh3", "ch4", "reform" or "split"
N = 0.05             # moles of reaction as written (0.01 .. 0.1)

M_WATER, C_WATER, T_START = 500.0, 4.18, 20.0   # g, J/(g K), deg C
# average bond energies in kJ/mol, OpenStax Chemistry 2e table 7.2
D = {"H-H": 436, "Cl-Cl": 243, "H-Cl": 432, "O=O": 498, "O-H": 464, "N#N": 946, "N-H": 390,
     "C-H": 415, "C=O": 741, "C#O": 1080}
# name, bonds broken, bonds formed, measured dH (kJ) from formation enthalpies at 25 C (OpenStax appendix G)
REACTIONS = {
    "h2cl2": ("H2 + Cl2 -> 2HCl", {"H-H": 1, "Cl-Cl": 1}, {"H-Cl": 2}, -184.61),
    "h2o2": ("2H2 + O2 -> 2H2O(g)", {"H-H": 2, "O=O": 1}, {"O-H": 4}, -483.64),
    "nh3": ("N2 + 3H2 -> 2NH3", {"N#N": 1, "H-H": 3}, {"N-H": 6}, -91.8),
    "ch4": ("CH4 + 2O2 -> CO2 + 2H2O(g)", {"C-H": 4, "O=O": 2}, {"C=O": 2, "O-H": 4}, -802.55),
    "reform": ("CH4 + H2O -> CO + 3H2", {"C-H": 4, "O-H": 2}, {"C#O": 1, "H-H": 3}, 205.90),
    "split": ("2H2O(g) -> 2H2 + O2", {"O-H": 4}, {"H-H": 2, "O=O": 1}, 483.64),
}


def bond_sum(bonds):
    """Total energy of a set of bonds, counting each as often as it occurs (kJ)."""
    return sum(k * D[b] for b, k in bonds.items())


def estimate(key):
    """Energy in (breaking), energy out (forming) and the estimate dH = in - out."""
    _, broken, formed, _ = REACTIONS[key]
    e_in, e_out = bond_sum(broken), bond_sum(formed)
    return e_in, e_out, e_in - e_out


name, _, _, dh_meas = REACTIONS[REACTION]
e_in, e_out, dh_est = estimate(REACTION)
d_temp = -N * dh_meas * 1000 / (M_WATER * C_WATER)   # the water takes up -n dH

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.2, 4.2), layout="constrained", width_ratios=[1.1, 1])
# energy-level diagram: reactants -> separate atoms -> products
ax1.hlines(0, 0, 1, "C4", lw=4)
ax1.hlines(e_in, 1.4, 2.4, "0.6", lw=3)
ax1.hlines(dh_est, 2.8, 3.8, "C2" if dh_est < 0 else "C3", lw=4)
ax1.hlines(dh_meas, 2.8, 3.8, "k", lw=1.5, ls="--", label=f"measured {dh_meas:+.1f} kJ")
ax1.annotate("", (1.2, e_in), (1.2, 0), arrowprops=dict(arrowstyle="->", color="C1", lw=2))
ax1.annotate("", (2.6, dh_est), (2.6, e_in), arrowprops=dict(arrowstyle="->", color="C0", lw=2))
ax1.text(1.15, e_in / 2, f"+{e_in} kJ\nbroken", ha="right", color="C1")
ax1.text(2.65, (e_in + dh_est) / 2, f"-{e_out} kJ\nformed", color="C0")
ax1.text(3.3, dh_est, f"dH = {dh_est:+d}", ha="center", va="bottom")
ax1.set(xticks=[0.5, 1.9, 3.3], xticklabels=["reactants", "atoms", "products"],
        ylabel="enthalpy relative to the reactants (kJ)", title=name)
ax1.legend(loc="upper right", fontsize=8)
# all reactions: estimate against measured value
keys = list(REACTIONS)
x = np.arange(len(keys))
ax2.bar(x - 0.2, [estimate(k)[2] for k in keys], 0.4, color="C0", label="from bond energies")
ax2.bar(x + 0.2, [REACTIONS[k][3] for k in keys], 0.4, color="C1", label="from formation enthalpies")
ax2.axhline(0, color="k", lw=0.8)
ax2.set_xticks(x, keys)
ax2.set(ylabel="dH (kJ per mole of reaction)", title="estimate vs measured")
ax2.legend(fontsize=8)

print(f"{name}: energy in {e_in} kJ, energy out {e_out} kJ")
print(f"dH from bond energies = {dh_est:+d} kJ, measured = {dh_meas:+.1f} kJ")
print("exothermic: heat out" if dh_meas < 0 else "endothermic: heat in")
print(f"heat into the water = {-N * dh_meas:+.2f} kJ; water {T_START:.1f} -> {T_START + d_temp:.1f} C")
plt.show()
