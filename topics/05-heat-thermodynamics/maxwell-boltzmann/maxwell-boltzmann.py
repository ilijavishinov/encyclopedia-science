"""The Maxwell–Boltzmann speed distribution.
Hard-sphere molecules in a periodic box all start at the same speed; elastic collisions spread the speeds out
until the histogram lies on the Maxwell–Boltzmann curve f(v) = 4 pi (m / 2 pi k T)^(3/2) v² exp(-m v² / 2 k T)."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial import cKDTree

# --- knobs (same as on the page) ---
GAS = "n2"       # "he", "ne", "n2", "ar" or "xe"
T = 300.0        # temperature in K (100 .. 1500)
SEED = 5

MASSES = {"he": 4.0026, "ne": 20.180, "n2": 28.014, "ar": 39.948, "xe": 131.29}   # u
KB = 0.00831446262                  # Boltzmann constant in u nm²/(ps² K); speeds in nm/ps (1 nm/ps = 1000 m/s)
N, BOX, DIAM, STEP, C_MAX, C_AVG = 1000, 10.5, 0.34, 0.01, 12, 6
m = MASSES[GAS]
rng = np.random.default_rng(SEED)

x = rng.random((N, 3)) * BOX
while True:                         # move overlapping molecules until none touch
    pairs = cKDTree(x, boxsize=BOX).query_pairs(DIAM, output_type="ndarray")
    if len(pairs) == 0:
        break
    x[pairs[:, 1]] = rng.random((len(pairs), 3)) * BOX
v0 = np.sqrt(3 * KB * T / m)        # every molecule at the rms speed, in a random direction
d = rng.normal(size=(N, 3))
v = v0 * d / np.linalg.norm(d, axis=1, keepdims=True)
dt = STEP / v0

collisions, n, ratio_trace, avg = 0, 0, [(0.0, 1.0)], []
v_p = 1000 * np.sqrt(2 * KB * T / m)
while 2 * collisions / N < C_MAX:
    x = (x + v * dt) % BOX
    for i, j in cKDTree(x, boxsize=BOX).query_pairs(DIAM, output_type="ndarray"):
        r = x[j] - x[i]
        r -= BOX * np.round(r / BOX)  # nearest copy across the periodic faces
        dot = r @ (v[j] - v[i])
        if dot < 0:                   # elastic, equal masses: swap the parts along the line of centres
            q = dot / (r @ r) * r
            v[i] += q
            v[j] -= q
            collisions += 1
    n += 1
    if n % 20 == 0:
        s = 1000 * np.linalg.norm(v, axis=1)
        ratio = np.mean(s**4) / np.mean(s**2) ** 2
        ratio_trace.append((2 * collisions / N, ratio))
        if 2 * collisions / N >= C_AVG:
            avg.append((s.mean(), ratio, np.mean(s > 2 * v_p)))

speed = 1000 * np.linalg.norm(v, axis=1)
u = np.linspace(0, 3.2 * v_p, 300)
a = m / (KB * T) * 1e-6               # m / kT in (s/m)²
mb = 4 * np.pi * (a / (2 * np.pi)) ** 1.5 * u**2 * np.exp(-0.5 * a * u**2)

fig, (ax, bx) = plt.subplots(1, 2, figsize=(12, 4), layout="constrained", gridspec_kw={"width_ratios": [1.5, 1]})
ax.hist(speed, bins=np.linspace(0, 3.2 * v_p, 33), density=True, color="C0", alpha=0.8, label="molecules at the end")
ax.plot(u, mb, color="C3", lw=2.2, label="Maxwell–Boltzmann")
for val, name in ((v_p, "v_p"), (v_p * np.sqrt(4 / np.pi), "<v>"), (v_p * np.sqrt(1.5), "v_rms")):
    ax.axvline(val, color="0.6", ls="--", lw=1)
ax.set(xlabel="speed (m/s)", ylabel="probability density (s/m)", title=f"{GAS}, {T:g} K, {N} molecules")
ax.legend(fontsize=8)
tr = np.array(ratio_trace)
bx.plot(tr[:, 0], tr[:, 1], color="C0", lw=1.8, label="measured")
bx.axhline(5 / 3, color="C3", ls="--", lw=1.4, label="Maxwell–Boltzmann 5/3")
bx.axhline(1, color="0.6", ls="--", lw=1, label="all speeds equal")
bx.set(xlabel="collisions per molecule", ylabel="<v⁴> / <v²>²")
bx.legend(fontsize=8)

mean_avg, ratio_avg, fast_avg = np.mean(avg, axis=0)
print(f"most probable sqrt(2kT/m) = {v_p:.0f} m/s, mean sqrt(8kT/pi m) = {v_p * np.sqrt(4 / np.pi):.0f} m/s, "
      f"rms sqrt(3kT/m) = {v_p * np.sqrt(1.5):.0f} m/s")
print(f"molecules at the end: mean {speed.mean():.1f} m/s, rms {np.sqrt(np.mean(speed**2)):.2f} m/s")
print(f"averages after {C_AVG} collisions per molecule: mean {mean_avg:.1f} m/s, <v^4>/<v^2>^2 = {ratio_avg:.3f}, "
      f"faster than 2 v_p {100 * fast_avg:.1f} % (formula 4.6 %)")
plt.show()
