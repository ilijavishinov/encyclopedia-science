"""The Schrödinger equation and particle in a box.
Energy levels and wavefunctions of an electron in a box with hard or finite walls (found by matching the wave at the
walls), checked by an independent finite-difference solution, and the sloshing of a mix of levels n and n + 1."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
WELL = "inf"     # "inf" (hard walls) or "fin" (walls of height V0)
L_NM = 1.0       # box width in nm (0.3 .. 3)
V0 = 5.0         # wall height in eV, finite walls only (0.5 .. 20)
N = 1            # level n (1 .. 8); the superposition mixes n and n + 1

HBAR = 1.054571817e-34   # J s
ME = 9.1093837139e-31    # electron mass, kg (CODATA 2022)
EV = 1.602176634e-19     # J per eV
K2 = HBAR**2 / (2 * ME) / EV * 1e18   # hbar^2 / 2m in eV nm^2 (0.0381)
H_EVFS = 4.135667696     # Planck constant in eV fs


def levels(width, v0, well):
    """List of (E in eV, k in 1/nm, kappa in 1/nm, even?) of all trapped levels."""
    if well == "inf":
        return [(K2 * (n * np.pi / width) ** 2, n * np.pi / width, np.inf, n % 2 == 1) for n in range(1, 10)]
    z0 = width / 2 * np.sqrt(v0 / K2)
    out, n = [], 1
    while (n - 1) * np.pi / 2 < z0:
        even = n % 2 == 1
        a, b = (n - 1) * np.pi / 2 + 1e-12, min(n * np.pi / 2 - 1e-12, z0)
        f = (lambda z: z * np.tan(z)) if even else (lambda z: -z / np.tan(z))
        for _ in range(80):                       # bisection on the matching condition at the wall
            m = (a + b) / 2
            a, b = (a, m) if f(m) - np.sqrt(max(0.0, z0**2 - m**2)) > 0 else (m, b)
        k = 2 * (a + b) / 2 / width
        e = K2 * k**2
        out.append((e, k, np.sqrt(max(1e-12, v0 - e) / K2), even))
        n += 1
    return out


def norm(width, lv):
    """Amplitude inside and the probability of being outside the well, from the exact integrals."""
    e, k, kap, even = lv
    inside = width / 2 + (1 if even else -1) * np.sin(k * width) / (2 * k)
    outside = 0.0 if np.isinf(kap) else (np.cos(k * width / 2) if even else np.sin(k * width / 2)) ** 2 / kap
    return 1 / np.sqrt(inside + outside), outside / (inside + outside)


def psi(x, width, lv):
    """Normalised wavefunction: cos or sin inside, decaying exponential in the walls."""
    e, k, kap, even = lv
    h = width / 2
    inside = np.cos(k * x) if even else np.sin(k * x)
    edge = np.cos(k * h) if even else np.sin(k * h) * np.sign(x)
    outside = 0 * x if np.isinf(kap) else edge * np.exp(-kap * (np.abs(x) - h))
    return norm(width, lv)[0] * np.where(np.abs(x) <= h, inside, outside)


lv = levels(L_NM, V0, WELL)
n = min(N, len(lv))
x = np.linspace(-1.9 * L_NM / 2, 1.9 * L_NM / 2, 4001)
waves = [psi(x, L_NM, l) for l in lv]

# independent check: finite differences, H = -K2 d2/dx2 + V on a wide grid
if WELL == "inf":                                  # psi = 0 exactly at the walls
    xg = np.linspace(-L_NM / 2, L_NM / 2, 3002)[1:-1]
else:                                              # wide enough for the slowly fading tails
    xg = np.linspace(-1.5 * L_NM - 3, 1.5 * L_NM + 3, 4000)
hg = xg[1] - xg[0]
V = np.where(np.abs(xg) <= L_NM / 2, 0.0, V0)
Hm = np.diag(V + 2 * K2 / hg**2) - np.diag(np.full(len(xg) - 1, K2 / hg**2), 1) - np.diag(np.full(len(xg) - 1, K2 / hg**2), -1)
e_fd = np.linalg.eigvalsh(Hm)[: len(lv)]

fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4.2), layout="constrained")
top = V0 * 1.18 if WELL == "fin" else lv[max(3, min(len(lv), n + 1)) - 1][0] * 1.12
for i, (l, w) in enumerate(zip(lv, waves)):
    if l[0] > top:
        break
    prev = l[0] - lv[i - 1][0] if i else np.inf                     # same scaling as the page
    nxt = lv[i + 1][0] - l[0] if i + 1 < len(lv) and lv[i + 1][0] <= top else np.inf
    amp = min(0.45 * min(prev, nxt), 0.85 * (top - l[0]), 1.35 * l[0]) / np.max(np.abs(w))
    ax.plot(x, l[0] + amp * w, "C0" if i + 1 == n else "0.6", lw=2.4 if i + 1 == n else 1)
    ax.axhline(l[0], color="0.6", ls=":", lw=0.8)
    ax.text(x[-1], l[0], f"n = {i + 1}: {l[0]:.3f} eV", ha="right", va="bottom", fontsize=8)
wall = np.where(np.abs(x) <= L_NM / 2, 0, V0 if WELL == "fin" else top)
ax.plot(x, wall, "k", lw=2)
ax.set(xlabel="position x (nm)", ylabel="energy (eV)", ylim=(-0.04 * top, top), title="levels with their waves")

if n < len(lv):
    T = H_EVFS / (lv[n][0] - lv[n - 1][0])
    for j, frac in enumerate([0, 0.25, 0.5]):
        rho = 0.5 * (waves[n - 1] ** 2 + waves[n] ** 2 + 2 * waves[n - 1] * waves[n] * np.cos(2 * np.pi * frac))
        bx.plot(x, rho, f"C{j}", lw=2, label=f"t = {frac * T:.2f} fs")
    bx.set(title=f"mix of levels {n} and {n + 1}: period {T:.3f} fs")
else:
    bx.plot(x, waves[n - 1] ** 2, "C0", lw=2, label=f"level {n}")
for s in (-1, 1):
    bx.axvline(s * L_NM / 2, color="k", lw=1)
bx.set(xlabel="position x (nm)", ylabel="probability density (1/nm)")
bx.legend()

out = norm(L_NM, lv[n - 1])[1]
print("levels (eV):", ", ".join(f"{l[0]:.4f}" for l in lv))
print("finite-difference check (eV):", ", ".join(f"{e:.4f}" for e in e_fd))
print(f"levels trapped: {len(lv)}" + (" (hard walls: all; 9 listed)" if WELL == "inf" else ""))
print(f"level {n}: E = {lv[n - 1][0]:.3f} eV, wavelength inside {2 * np.pi / lv[n - 1][1]:.3f} nm, "
      f"chance outside the well {100 * out:.1f} %")
if n < len(lv):
    dE = lv[n][0] - lv[n - 1][0]
    print(f"jump {n + 1} -> {n}: photon {1239.84198 / dE:.0f} nm ({dE:.3f} eV); slosh period {H_EVFS / dE:.3f} fs")
plt.show()
