"""Oxidation states and redox reactions: a metal strip in a salt solution.
The reaction a M + b N(z+) -> a M(z+) + b N runs when E°(N) > E°(M); the electrons lost equal the electrons
gained, and the masses follow from the amounts of metal and ions (standard potentials at 25 °C)."""
from math import gcd
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
METAL = "Zn"      # metal strip: "Mg", "Zn", "Fe", "Cu", "Ag"
ION = "Cu"        # salt solution of this metal: Mg (sulfate), Zn (sulfate), Fe (iron(II) sulfate), Cu (copper(II)
                  # sulfate), Ag (silver nitrate)
CONC = 0.10       # salt concentration in mol/L (0.01 .. 1), in 100 mL
MASS = 1.00       # mass of the strip in g (0.2 .. 3)

# charge of the ion, standard reduction potential E° in V (OpenStax Chemistry 2e), molar mass in g/mol (CIAAW)
DATA = {"Mg": (2, -2.372, 24.305), "Zn": (2, -0.7618, 65.38), "Fe": (2, -0.447, 55.845),
        "Cu": (2, 0.337, 63.546), "Ag": (1, 0.7996, 107.87)}
VOLUME = 0.100            # litres of solution
FARADAY = 96485.33212     # C/mol (CODATA; exact from the SI defining constants)

zm, em, mm = DATA[METAL]
zn, en, mn = DATA[ION]
d_e = en - em                                   # voltage difference: positive = the reaction runs
n_e = zm * zn // gcd(zm, zn)                    # electrons per formula unit of the reaction
a, b = n_e // zm, n_e // zn                     # a M + b N(z+) -> a M(z+) + b N
n_metal, n_ion = MASS / mm, CONC * VOLUME
goes = METAL != ION and d_e > 0
xi_max = min(n_metal / a, n_ion / b) if goes else 0.0
xi = np.linspace(0, xi_max, 101)                # extent of reaction, mol

dissolved = a * xi * mm
plated = b * xi * mn
strip = MASS - dissolved + plated

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.2), layout="constrained", gridspec_kw={"width_ratios": [1, 2]})
for s, (z, e, _) in DATA.items():
    col = "C1" if s == METAL else "C0" if s == ION else "0.6"
    ax1.plot([0], [e], "o", color=col, ms=9 if col != "0.6" else 5)
    ax1.annotate(f"{s}{'+' if z == 1 else '2+'}/{s}  {e:+.3f} V", (0, e), xytext=(12, 0),
                 textcoords="offset points", va="center", color=col)
if METAL != ION:
    ax1.annotate("", xy=(-0.02, en), xytext=(-0.02, em),
                 arrowprops=dict(arrowstyle="->", lw=2, color="C3" if goes else "0.6", ls="-" if goes else "--"))
ax1.axhline(0, color="0.6", ls=":", lw=1)
ax1.set(xlim=(-0.08, 0.3), xticks=[], ylabel="standard reduction potential E° (V)",
        title="Electrons go up the ladder" if goes else "No reaction")

frac = xi / xi_max if xi_max > 0 else xi
ax2.plot(frac * 100, dissolved, "C1", lw=2, label=f"{METAL} dissolved")
ax2.plot(frac * 100, plated, "C0", lw=2, label=f"{ION} plated out")
ax2.plot(frac * 100, strip, "k", lw=2, ls="--", label="strip mass")
ax2.set(xlabel="progress of the reaction (%)", ylabel="mass (g)", title=f"{METAL} strip in {CONC:g} mol/L {ION} salt")
ax2.legend()

print(f"voltage difference E°({ION}) - E°({METAL}) = {d_e:+.3f} V")
if goes:
    print(f"reaction: {a if a > 1 else ''}{METAL} + {b if b > 1 else ''}{ION}{'+' if zn == 1 else '2+'} -> "
          f"{a if a > 1 else ''}{METAL}{'+' if zm == 1 else '2+'} + {b if b > 1 else ''}{ION}  ({n_e} electrons)")
    print("runs out first:", "the metal strip" if n_metal / a < n_ion / b else "the ions in solution")
else:
    print("reaction: none" + (" (same metal)" if METAL == ION else ""))
print(f"electrons transferred: {n_e * xi_max:.4f} mol = {n_e * xi_max * FARADAY:.0f} C")
print(f"{METAL} dissolved {dissolved[-1]:.3f} g, {ION} plated {plated[-1]:.3f} g, strip mass now {strip[-1]:.3f} g")
print(f"{ION} ions left: {(n_ion - b * xi_max) / VOLUME:.3f} mol/L; {METAL} ions made: {a * xi_max / VOLUME:.3f} mol/L")
plt.show()
