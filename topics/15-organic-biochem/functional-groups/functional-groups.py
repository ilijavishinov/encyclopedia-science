"""Functional groups: the same carbon chain with different working ends.
Measured boiling points and water solubilities (HSDB via PubChem) of six homologous series, the molar masses from
the formulas, and the page's toy partial charges from Pauling electronegativity differences."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
GROUP = "oh"      # "none" (alkane), "oh" (alcohol), "cho" (aldehyde), "co" (ketone, n >= 3), "cooh" (acid), "nh2" (amine)
N = 2             # carbon atoms (1 .. 6)

NAN, MIS = np.nan, 1000.0     # missing; "miscible" or "very soluble" is drawn at 1000 g/L, as on the page
# name ending, boiling points in °C for n = 1..6, solubility in g/L, formula (C, H, O, N) as a function of n
FAM = {
    "none": ("alkane", [-161.5, -88.6, -42.1, -0.5, 36.06, 68.73], [0.022, 0.0602, 0.0624, 0.0612, 0.038, 0.0095],
             lambda n: (n, 2 * n + 2, 0, 0)),
    "oh": ("alcohol", [64.7, 78.24, 97.2, 117.6, 137.5, 157], [MIS, MIS, MIS, 68, 22, 5.9], lambda n: (n, 2 * n + 2, 1, 0)),
    "cho": ("aldehyde", [-19.5, 20.8, 48, 74.8, 103, 129.6], [MIS, MIS, 306, 71, 11.7, 5.64], lambda n: (n, 2 * n, 1, 0)),
    "co": ("ketone", [NAN, NAN, 56.08, 79.59, 102.26, 127.2], [NAN, NAN, MIS, 223, 43, 17.2], lambda n: (n, 2 * n, 1, 0)),
    "cooh": ("carboxylic acid", [101, 117.9, 141.1, 163.5, 186.5, 205.8], [MIS, MIS, MIS, 60, 24, 10.3],
             lambda n: (n, 2 * n, 2, 0)),
    "nh2": ("amine", [-6.4, 16.6, 48.5, 78, 104, 132], [MIS, MIS, MIS, MIS, MIS, 12], lambda n: (n, 2 * n + 3, 0, 1)),
}
AW = np.array([12.011, 1.008, 15.999, 14.007])          # C, H, O, N (CIAAW)
CHI = {"C": 2.55, "H": 2.20, "O": 3.44, "N": 3.04}       # Pauling electronegativity

# the functional group's bonds: (atom, atom, bond order); "C" is the carbon carrying the group, "Cx" its chain neighbour
GROUP_BONDS = {
    "none": [],
    "oh": [("C", "O", 1), ("O", "H", 1)],
    "cho": [("C", "O", 2), ("C", "H", 1)],
    "co": [("C", "O", 2)],
    "cooh": [("C", "O", 2), ("C", "O2", 1), ("O2", "H", 1)],
    "nh2": [("C", "N", 1), ("N", "H", 1), ("N", "H2", 1)],
}


def partial_charges(group, k=0.3):
    """Toy charges: k x (chi of neighbour - chi of self) per bond; CH2 and CH3 groups count as neutral units."""
    q = {}
    for a, b, order in GROUP_BONDS[group]:
        d = k * order * (CHI[b.rstrip("2")] - CHI[a.rstrip("2")])
        q[a] = q.get(a, 0) + d
        q[b] = q.get(b, 0) - d
    return q


n = max(3, N) if GROUP == "co" else N
cls, bp, sol, formula = FAM[GROUP]
counts = np.array(formula(n))
molar_mass = counts @ AW

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.2), layout="constrained")
ns = np.arange(1, 7)
for i, (key, (name, b, s, _)) in enumerate(FAM.items()):
    on = key == GROUP
    ax1.plot(ns, b, "o-", color=f"C{i}", lw=2.6 if on else 1.2, ms=5 if on else 3, alpha=1 if on else 0.6, label=name)
    ax2.semilogy(ns, s, "o-", color=f"C{i}", lw=2.6 if on else 1.2, ms=5 if on else 3, alpha=1 if on else 0.6)
ax1.plot(n, bp[n - 1], "o", ms=14, mfc="none", mec="k")
ax2.plot(n, sol[n - 1], "o", ms=14, mfc="none", mec="k")
ax1.axhline(100, color="0.6", ls=":", lw=1)
ax1.set(xlabel="carbon atoms n", ylabel="boiling point (°C)", title="Boiling points of six families")
ax1.legend(fontsize=8)
ax2.set(xlabel="carbon atoms n", ylabel="solubility in water (g/L)", ylim=(0.005, 2000),
        title="Solubility (1000 = miscible)")

same_mass = [("none", 4), ("cho", 3), ("nh2", 3), ("co", 3), ("oh", 3), ("cooh", 2)]
fmt = "".join(el + (str(k) if k > 1 else "") for el, k in zip("CHON", counts) if k)
print(f"{cls} with {n} carbon atom{'s' if n > 1 else ''}: formula {fmt}, molar mass {molar_mass:.2f} g/mol")
s = sol[n - 1]
print(f"boiling point {bp[n - 1]:g} °C, solubility " + ("miscible" if s == MIS else f"{s:g} g/L"))
print("toy partial charges:", {a: round(v, 2) for a, v in partial_charges(GROUP).items()} or "none (alkane)")
print("about 58-60 g/mol, six families:")
for key, m in same_mass:
    mm = np.array(FAM[key][3](m)) @ AW
    print(f"  {FAM[key][0]:16s} n={m}  M = {mm:6.2f} g/mol  bp = {FAM[key][1][m - 1]:7.2f} °C")
plt.show()
