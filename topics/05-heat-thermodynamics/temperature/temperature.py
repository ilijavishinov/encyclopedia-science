"""Temperature and thermal equilibrium.
Two blocks of argon-like hard discs in a flat world touch along a line that no atom can cross; collisions across
the line pass energy from the hot block to the cold one until both have the same temperature, T = <E_kin> / k."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial import cKDTree

# --- knobs (same as on the page) ---
T1 = 500.0      # left block: start temperature in K (50 .. 600)
N1 = 200        # left block: number of atoms (20 .. 200)
T2 = 100.0      # right block: start temperature in K
N2 = 200        # right block: number of atoms
T_RUN = 600.0           # simulated time in ps (the page runs up to 1500 ps)
SEED = 1

# units: nm, ps, u (atomic mass unit)
KB = 0.00831446262      # Boltzmann constant in u nm²/(ps² K)
MASS, DIAM, BW, BH, GAP, DT = 39.95, 0.34, 5.0, 10.0, 0.05, 0.05
rng = np.random.default_rng(SEED)
N = N1 + N2
side = np.r_[np.zeros(N1, int), np.ones(N2, int)]
lo = np.where(side == 0, DIAM / 2, BW + GAP)          # each atom stays on its own side of the line x = BW
hi = np.where(side == 0, BW - GAP, 2 * BW - DIAM / 2)

x = np.empty((N, 2))
for i in range(N):                                     # random positions without overlaps
    while True:
        p = np.array([lo[i] + rng.random() * (hi[i] - lo[i]), DIAM / 2 + rng.random() * (BH - DIAM)])
        if i == 0 or np.min(np.sum((x[:i] - p) ** 2, axis=1)) > DIAM**2:
            x[i] = p
            break
v = rng.normal(0, 1, (N, 2))
for s, T in ((0, T1), (1, T2)):                        # mean kinetic energy exactly k T (two directions of motion)
    m = side == s
    v[m] *= np.sqrt(m.sum() * KB * T / (0.5 * MASS * np.sum(v[m] ** 2)))


def temps():
    e = 0.5 * MASS * np.sum(v**2, axis=1)
    return [e[side == s].sum() / ((side == s).sum() * KB) for s in (0, 1)]


ylo, yhi = DIAM / 2, BH - DIAM / 2
t_hist, T_hist, t = [0.0], [temps()], 0.0
for n in range(int(round(T_RUN / DT))):
    x += v * DT
    for a, low, high in ((0, lo, hi), (1, ylo, yhi)):  # bounce off the walls and the dividing line
        b = x[:, a] < low
        x[b, a] = 2 * (low[b] if a == 0 else low) - x[b, a]
        v[b, a] *= -1
        b = x[:, a] > high
        x[b, a] = 2 * (high[b] if a == 0 else high) - x[b, a]
        v[b, a] *= -1
    for i, j in cKDTree(x).query_pairs(DIAM, output_type="ndarray"):
        d, dv = x[j] - x[i], v[j] - v[i]
        dot = d @ dv
        if dot < 0:                                    # elastic, equal masses: swap the parts along the line of centres
            q = dot / (d @ d) * d
            v[i] += q
            v[j] -= q
    t += DT
    if (n + 1) % 10 == 0:
        t_hist.append(t)
        T_hist.append(temps())

t_hist, T_hist = np.array(t_hist), np.array(T_hist)
T_final = (N1 * T1 + N2 * T2) / (N1 + N2)
smooth = np.array([np.convolve(T_hist[:, s], np.ones(40) / 40, mode="valid") for s in (0, 1)])   # 20 ps averages
half = t_hist >= t / 2

fig, (ax, bx) = plt.subplots(1, 2, figsize=(12, 4), layout="constrained", gridspec_kw={"width_ratios": [1.6, 1]})
for s, c, name in ((0, "C1", "left block"), (1, "C0", "right block")):
    ax.plot(t_hist, T_hist[:, s], color=c, lw=0.6, alpha=0.35)
    ax.plot(t_hist[39:], smooth[s], color=c, lw=2, label=name)
ax.axhline(T_final, color="k", ls="--", lw=1.2, label=f"expected final {T_final:.0f} K")
ax.set(xlabel="time (ps)", ylabel="temperature (K)", ylim=(0, 1.25 * max(T1, T2)))
ax.legend(fontsize=8)
speed = np.linalg.norm(v, axis=1) * 1000               # m/s
u = np.linspace(0, 1200, 300)
a = MASS / (KB * T_final) * 1e-6                       # flat-world Maxwell–Boltzmann: (m/kT) u exp(-m u²/2kT)
bins = np.linspace(0, 1200, 25)
for s, c in ((0, "C1"), (1, "C0")):
    bx.hist(speed[side == s], bins=bins, density=True, histtype="step", color=c, lw=2)
bx.plot(u, a * u * np.exp(-0.5 * a * u**2), "k--", lw=1.4, label="Maxwell–Boltzmann at T_final")
bx.set(xlabel="speed (m/s)", ylabel="probability density (s/m)", title=f"speeds at {t:.0f} ps")
bx.legend(fontsize=8)

h1, h2 = T_hist[half, 0].mean(), T_hist[half, 1].mean()
print(f"expected final temperature (N1 T1 + N2 T2)/(N1 + N2) = {T_final:.1f} K")
print(f"averages over the second half of the run: left {h1:.1f} K, right {h2:.1f} K")
print(f"heat passed left -> right N1 k (T1 - <T_left>) = {N1 * 1.380649e-23 * (T1 - h1):.3e} J "
      f"(expected {N1 * 1.380649e-23 * (T1 - T_final):.3e} J)")
plt.show()
