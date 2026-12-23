"""Atomic spectra and the Bohr model.
Bohr's energy levels of hydrogen, E_n = -13.598 eV / n^2, the photon of a chosen jump, the Lyman, Balmer and Paschen
series on a wavelength axis, and what a photon of a chosen energy does to an atom on the lower level."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
NI = 3          # upper level, start of the jump (2 .. 8)
NF = 2          # lower level, end of the jump and start for absorption (1 .. 7)
E_PHOTON = 1.89  # energy of a photon sent in, eV (0.3 .. 15)

RY = 13.605693122990     # Rydberg energy, eV (CODATA 2022)
MP_ME = 1836.152673426   # proton-electron mass ratio (CODATA 2022)
EH = RY / (1 + 1 / MP_ME)  # hydrogen: the proton is not infinitely heavy -> 13.598 eV
HC = 1239.841984         # h c in eV nm
A0 = 0.0529177210544     # Bohr radius, nm (CODATA 2022)
NAMES = {1: "Lyman", 2: "Balmer", 3: "Paschen", 4: "Brackett", 5: "Pfund", 6: "Humphreys", 7: "series ending on 7"}


def energy(n):
    return -EH / n**2


def wavelength(ni, nf):
    """Vacuum wavelength in nm of the photon from the jump ni -> nf."""
    return HC / (energy(ni) - energy(nf))


def absorb(n0, e, tol=0.02):
    """What a photon of energy e (eV) does to an atom on level n0 (the lab's loose 0.02 eV tolerance)."""
    if e >= -energy(n0):
        return f"ionises, the electron leaves with {e + energy(n0):.2f} eV"
    for m in range(n0 + 1, 41):
        if abs(energy(m) - energy(n0) - e) <= tol:
            return f"absorbed, the atom goes to level {m}"
    return "passes through"


fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4.2), layout="constrained", width_ratios=[1, 1.5])
for n in range(1, 9):
    ax.axhline(energy(n), color="C0" if n == NI else "0.6", lw=1.5 if n <= 3 else 0.8)
    if n <= 3:
        ax.text(1.0, energy(n), f"n = {n}: {energy(n):.2f} eV", ha="right", va="bottom" if n == 1 else "top",
                fontsize=8, transform=ax.get_yaxis_transform())
ax.axhline(0, color="0.6", ls="--", lw=0.8)
for k, nf in enumerate([1, 2, 3]):
    for j, ni in enumerate(range(nf + 1, 9)):
        ax.annotate("", (0.08 + 0.25 * k + 0.025 * j, energy(nf)), (0.08 + 0.25 * k + 0.025 * j, energy(ni)),
                    arrowprops=dict(arrowstyle="->", color=f"C{k + 4}", lw=1))
    ax.text(0.08 + 0.25 * k, -14.4, NAMES[nf], fontsize=8)
ax.annotate("", (0.88, energy(NF)), (0.88, energy(NI)), arrowprops=dict(arrowstyle="->", color="k", lw=2.5))
ax.set(xlim=(0, 1), ylim=(-14.6, 1.0), xticks=[], ylabel="energy (eV)", title="levels and jumps")

for k, nf in enumerate([1, 2, 3]):
    lams = [wavelength(ni, nf) for ni in range(nf + 1, 21)]
    bx.vlines(lams, 0, 1, color=f"C{k + 4}", lw=1.5, label=f"{NAMES[nf]} (to n = {nf})")
    bx.axvline(HC / EH * nf**2, color=f"C{k + 4}", ls=":", lw=1)
bx.axvspan(380, 750, color="0.6", alpha=0.15, label="visible")
bx.vlines([wavelength(NI, NF)], 0, 1.15, color="k", lw=2.5, label=f"{NI} → {NF}")
bx.set(xscale="log", xlim=(80, max(2200, 1.3 * wavelength(NI, NF))), ylim=(0, 1.25), yticks=[],
       xlabel="wavelength (nm, vacuum, log scale)", title="hydrogen's line spectrum (dotted: series limits)")
bx.legend(loc="upper right", fontsize=8)

dE = energy(NI) - energy(NF)
lam = wavelength(NI, NF)
print(f"jump {NI} -> {NF}: {dE:.3f} eV, wavelength {lam:.1f} nm (vacuum), series: {NAMES[NF]}")
print(f"orbit radii (Bohr): {NI**2 * A0:.3f} nm -> {NF**2 * A0:.3f} nm")
print("Balmer lines (nm):", ", ".join(f"{wavelength(m, 2):.1f}" for m in range(3, 9)), f"; limit {HC / EH * 4:.1f}")
print(f"ionisation energy from level {NF}: {-energy(NF):.3f} eV")
print(f"photon of {E_PHOTON:.2f} eV on level {NF}: {absorb(NF, E_PHOTON)}")
plt.show()
