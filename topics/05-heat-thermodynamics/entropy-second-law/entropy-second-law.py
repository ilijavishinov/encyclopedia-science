"""Entropy and the second law.
Particles start in the left half of a box and wander through an opening in the partition; the entropy
S/k = ln C(N, n), the log of the number of ways to have n of the N particles on the left, rises to its maximum."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.special import gammaln

# --- knobs (same as on the page) ---
N = 200          # number of particles (4, 10, 40, 200 or 1000)
GAP = 0.2        # opening in the partition as a fraction of the box height (0.05 .. 1; 1 = no partition)
T_RUN = 60.0     # time to simulate (arbitrary units: the typical speed is one box height per unit)
SEED = 11

BW, BH, DT = 2.0, 1.0, 0.005
rng = np.random.default_rng(SEED)


def ln_ways(n_total, n_left):
    """ln of the binomial coefficient C(N, n): the number of ways to pick which particles are on the left."""
    return gammaln(n_total + 1) - gammaln(n_left + 1) - gammaln(n_total - n_left + 1)


x = 0.02 + 0.96 * rng.random(N)          # all start in the left half
y = rng.random(N)
vx, vy = rng.normal(0, np.sqrt(0.5), N), rng.normal(0, np.sqrt(0.5), N)
y0, y1 = (1 - GAP) / 2, (1 + GAP) / 2

steps = int(round(T_RUN / DT))
t = np.arange(steps + 1) * DT
n_left = np.empty(steps + 1, dtype=int)
n_left[0] = N
for k in range(1, steps + 1):
    x_old = x.copy()
    x += vx * DT
    y += vy * DT
    hy = (y < 0) | (y > BH)                                   # bounce off the floor and ceiling
    y = np.where(y < 0, -y, np.where(y > BH, 2 * BH - y, y))
    vy = np.where(hy, -vy, vy)
    hx = (x < 0) | (x > BW)                                   # bounce off the side walls
    x = np.where(x < 0, -x, np.where(x > BW, 2 * BW - x, x))
    vx = np.where(hx, -vx, vx)
    if GAP < 1:                                               # crossing the partition outside the opening: bounce
        hit = ((x_old - 1) * (x - 1) < 0) & ((y < y0) | (y > y1))
        x = np.where(hit, 2 - x, x)
        vx = np.where(hit, -vx, vx)
    n_left[k] = np.sum(x < 1)

S = ln_ways(N, n_left)
S_max = ln_ways(N, N // 2)

fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4), layout="constrained", gridspec_kw={"width_ratios": [1, 1.4]})
ax.scatter(x, y, s=10, c=np.where(x < 1, "C0", "C1"))
ax.add_patch(plt.Rectangle((0, 0), BW, BH, fill=False, color="k", lw=1.5))
if GAP < 1:
    ax.plot([1, 1], [0, y0], "k", lw=3)
    ax.plot([1, 1], [y1, 1], "k", lw=3)
ax.set(aspect="equal", xticks=[], yticks=[], title=f"t = {T_RUN:g}: {n_left[-1]} left, {N - n_left[-1]} right")
bx.plot(t, S, "C2", lw=1.8, label="S/k = ln C(N, n)")
bx.axhline(S_max, color="k", ls="--", lw=1.2, label=f"largest possible, {S_max:.2f}")
bx.axhline(N * np.log(2), color="C4", ls=":", lw=1.2, label=f"N ln 2 = {N * np.log(2):.2f}")
bx.set(xlabel="time (arbitrary units)", ylabel="entropy S / k", ylim=(0, 1.1 * N * np.log(2)))
bx.legend(fontsize=8, loc="lower right")

reached = np.where(S >= 0.95 * S_max)[0]
print(f"largest possible S/k = {S_max:.2f} (N ln 2 = {N * np.log(2):.2f})")
print(f"S/k at the end = {S[-1]:.2f}")
print("S/k reached 95 % of its maximum at t = " + (f"{t[reached[0]]:.1f}" if len(reached) else "never"))
print(f"chance of all {N} on the left: 2^-N = 10^{-N * np.log10(2):.1f}")
plt.show()
