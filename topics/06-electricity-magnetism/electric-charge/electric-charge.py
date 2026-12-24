"""Electric charge and static electricity.
Charges a balloon by rubbing it on a cloth (the cloth gets the opposite charge) and computes how hard a neutral
wall then pulls on it, using the mirror image of the charged patch."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad
from scipy.special import j1

# --- knobs (same as on the page) ---
RUBS = 20           # number of rubs (0 .. 30)
GAP = 0.0           # gap between balloon and wall in m (0 .. 0.15)
CLOTH = "wool"      # "wool", "hair", "cotton", "teflon", "balloon"
WALL = "plaster"    # "plaster", "glass", "metal"

E = 1.602176634e-19         # elementary charge, C (exact)
EPS0 = 8.8541878188e-12     # vacuum permittivity, F/m (CODATA 2022)
A = 0.05                    # radius of the rubbed patch, m
AREA = np.pi * A**2
MASS, MU, G0 = 2e-3, 1.0, 9.80665     # balloon mass (kg), friction coefficient, standard gravity
SIGMA = {"wool": -10, "hair": -12, "cotton": -5, "teflon": 8, "balloon": 0}   # final charge density, uC/m^2 (assumed)
EPS_R = {"plaster": 4, "glass": 6, "metal": np.inf}                           # relative permittivity (typical)


def charge(n):
    """Charge of the balloon in C after n rubs: it saturates."""
    return SIGMA[CLOTH] * 1e-6 * AREA * (1 - np.exp(-n / 5))


def image_factor():
    """Strength of the mirror image: (eps - 1)/(eps + 1), and 1 for a metal."""
    er = EPS_R[WALL]
    return 1.0 if np.isinf(er) else (er - 1) / (er + 1)


def pull(q, d):
    """Force between a uniformly charged disc and its mirror image 2d away (N)."""
    s = 2 * d / A
    g = 0.5 if s == 0 else quad(lambda x: j1(x) ** 2 / x * np.exp(-s * x), 0, min(200, 40 / s), limit=800)[0]
    return image_factor() * q**2 / (EPS0 * AREA) * g


q = charge(RUBS)
F, weight = pull(q, GAP), MASS * G0

fig, (ax, bx) = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
n = np.linspace(0, 30, 200)
ax.plot(n, charge(n) * 1e9, "C4", lw=2, label="balloon")
ax.plot(n, -charge(n) * 1e9, "C3", lw=2, label=f"cloth ({CLOTH})")
ax.axhline(0, color="0.6", ls="--", label="sum: always 0")
ax.plot([RUBS, RUBS], [q * 1e9, -q * 1e9], "ko", ms=5)
ax.set(xlabel="number of rubs", ylabel="charge (nC)", title="what one gains, the other loses")
ax.legend(loc="center right", bbox_to_anchor=(1, 0.3))

gaps = np.linspace(0, 0.15, 61)
bx.plot(gaps * 100, [pull(q, d) * 1e3 for d in gaps], "C2", lw=2, label="charged patch, 10 cm across")
far = gaps[4:]
bx.plot(far * 100, image_factor() * q**2 / (4 * np.pi * EPS0 * (2 * far) ** 2) * 1e3, "0.6", ls="--",
        label="same charge in one point")
bx.axhline(weight / MU * 1e3, color="C1", ls=":", label="needed to hold the balloon")
bx.plot(GAP * 100, F * 1e3, "ko", ms=6)
bx.set(xlabel="gap between balloon and wall (cm)", ylabel="pull of the wall (mN)", title=f"neutral {WALL} attracts",
       ylim=(0, max(25, pull(q, 0) * 1e3 * 1.12)))
bx.legend()

print(f"charge of the balloon: {q * 1e9:+.1f} nC, of the cloth: {-q * 1e9:+.1f} nC, sum: 0")
print(f"electrons moved: {abs(q) / E:.3g}")
print(f"pull of the {WALL}: {F * 1e3:.2f} mN; needed to hold the balloon: {weight / MU * 1e3:.1f} mN")
if GAP == 0:
    print("the balloon sticks" if MU * F >= weight else "the balloon slides down")
plt.show()
