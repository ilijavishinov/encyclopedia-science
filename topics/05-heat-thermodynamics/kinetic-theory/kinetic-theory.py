"""Kinetic theory of gases.
Argon-like hard spheres fly and collide in a box; the kicks on the six walls, added up over time and divided by the
wall area, give the pressure, which we compare with the ideal gas law p = N k T / V."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial import cKDTree

# --- knobs (same as on the page) ---
N = 200          # number of atoms (50 .. 400)
T = 300.0        # temperature in K (100 .. 600)
W = 10.0         # box width in nm (5 .. 20); height and depth are 10 nm
SEED = 1

# units: nm, ps, u (atomic mass unit)
KB = 0.00831446262         # Boltzmann constant in u nm²/(ps² K)  (= 1.380649e-23 J/K divided by 1 u)
PA = 1.66053906892e6       # 1 u/(nm ps²) in pascals (1 u = 1.66053906892e-27 kg, CODATA 2022)
MASS, DIAM, DT, T_RUN = 39.95, 0.34, 0.02, 300.0
dims = np.array([W, 10.0, 10.0])
rng = np.random.default_rng(SEED)

x = np.empty((N, 3))       # random positions without overlaps
for i in range(N):
    while True:
        x[i] = rng.random(3) * dims
        if i == 0 or np.min(np.sum((x[:i] - x[i]) ** 2, axis=1)) > DIAM**2:
            break
v = rng.normal(0, np.sqrt(KB * T / MASS), (N, 3))
v *= np.sqrt(1.5 * N * KB * T / (0.5 * MASS * np.sum(v**2)))   # mean kinetic energy exactly (3/2) k T

area = 2 * (dims[0] * dims[1] + dims[0] * dims[2] + dims[1] * dims[2])
impulse, hits, collisions, t = 0.0, 0, 0, 0.0
trace_t, trace_p = [], []
for n in range(int(round(T_RUN / DT))):
    x += v * DT
    low, high = x < 0, x > dims                    # bounce off the walls; each bounce kicks the wall with 2 m |v|
    out = low | high
    impulse += 2 * MASS * np.abs(v[out]).sum()
    hits += out.sum()
    x = np.where(low, -x, np.where(high, 2 * dims - x, x))
    v = np.where(out, -v, v)
    pairs = cKDTree(x).query_pairs(DIAM, output_type="ndarray")   # atoms that touch
    for i, j in pairs:                              # one pair after another, as on the page (few per step)
        d, dv = x[j] - x[i], v[j] - v[i]
        dot = d @ dv
        if dot < 0:                                 # only pairs moving towards each other
            q = dot / (d @ d) * d                   # elastic, equal masses: swap the parts along the line of centres
            v[i] += q
            v[j] -= q
            collisions += 1
    t += DT
    if (n + 1) % 250 == 0:
        trace_t.append(t)
        trace_p.append(impulse / t / area * PA / 1e5)

p_ideal = N * KB * T / np.prod(dims) * PA / 1e5
p_meas = impulse / t / area * PA / 1e5
speed = np.linalg.norm(v, axis=1) * 1000          # m/s

fig, (ax, bx, cx) = plt.subplots(1, 3, figsize=(12, 4), layout="constrained", gridspec_kw={"width_ratios": [1, 1.2, 1.2]})
ax.scatter(x[:, 0], x[:, 1], s=14, c=speed, cmap="viridis")
ax.add_patch(plt.Rectangle((0, 0), dims[0], dims[1], fill=False, color="k", lw=1.5))
ax.set(xlabel="x (nm)", ylabel="y (nm)", aspect="equal", title=f"{N} atoms, {T:g} K, front view")
bx.plot(trace_t, trace_p, "C1", lw=2, label="measured (running average)")
bx.axhline(p_ideal, color="k", ls="--", lw=1.2, label=f"N k T / V = {p_ideal:.2f} bar")
bx.set(xlabel="time (ps)", ylabel="pressure (bar)", ylim=(0, 1.5 * p_ideal))
bx.legend(fontsize=8)
s = np.linspace(0, 3 * speed.max() / 2, 200)
mb = 4 * np.pi * s**2 * (MASS * 1.66053906892e-27 / (2 * np.pi * 1.380649e-23 * T)) ** 1.5 \
    * np.exp(-MASS * 1.66053906892e-27 * s**2 / (2 * 1.380649e-23 * T))
cx.hist(speed, bins=20, density=True, color="C0", alpha=0.7, label="atoms at the end")
cx.plot(s, mb, "k", lw=1.5, label="Maxwell–Boltzmann")
cx.set(xlabel="speed (m/s)", ylabel="probability density (s/m)")
cx.legend(fontsize=8)

print(f"N k T / V = {p_ideal:.2f} bar")
print(f"measured wall pressure after {t:.0f} ps = {p_meas:.2f} bar ({p_meas / p_ideal * 100:.1f} % of ideal)")
print(f"hard-sphere estimate 1 + (2 pi/3) n d^3 = {1 + 2 * np.pi / 3 * N / np.prod(dims) * DIAM**3:.4f}")
print(f"rms speed {np.sqrt(np.mean(speed**2)):.0f} m/s (sqrt(3kT/m) = {np.sqrt(3 * KB * T / MASS) * 1000:.0f} m/s)")
print(f"wall hits {hits}, atom-atom collisions {collisions}")
plt.show()
