"""Measurement uncertainty, accuracy and precision.
Simulates N caliper readings of a 100.00 mm rod (true value + systematic offset + random scatter, rounded
to the instrument's resolution), quotes mean ± expanded uncertainty, and checks in 1000 repeats how often
that covers the truth."""
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# --- knobs (same as on the page) ---
SIGMA = 0.5        # random scatter of one reading in mm (0 .. 2)
OFFSET = 0.0       # systematic offset in mm (-1.5 .. 1.5)
N = 10             # number of readings (2 .. 100)
RESOLUTION = 0.1   # instrument step in mm: 1 (ruler), 0.1 (caliper) or 0.01 (micrometer)
SEED = 3           # random seed (the page uses its own generator, so single readings differ)

TRUE = 100.0       # mm


def readings(rng, n):
    """True value + offset + normal scatter, rounded to the instrument's step."""
    raw = TRUE + OFFSET + SIGMA * rng.standard_normal(n)
    return np.round(raw / RESOLUTION) * RESOLUTION


def result(x):
    """Mean, spread, Type A and Type B uncertainties, Student coverage factor, expanded uncertainty."""
    n = len(x)
    m, s = x.mean(), x.std(ddof=1)
    u_a, u_b = s / np.sqrt(n), RESOLUTION / np.sqrt(12)
    u_c = np.hypot(u_a, u_b)
    k = stats.t.ppf(0.975, n - 1)
    return m, s, u_a, u_b, k, k * u_c


rng = np.random.default_rng(SEED)
x = readings(rng, N)
m, s, u_a, u_b, k, U = result(x)

# coverage: repeat the whole experiment 1000 times
hits = 0
for _ in range(1000):
    mm, *_, UU = result(readings(rng, N))
    hits += abs(mm - TRUE) <= UU + 1e-12

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.4, 5.4), layout="constrained", height_ratios=[1.2, 1])
span = max(1.5, 3 * SIGMA + abs(OFFSET) + 0.6, 3 * RESOLUTION)
width = max(RESOLUTION, 2 * span / 60)
bins = np.arange(TRUE - span - width / 2, TRUE + span + width, width)   # readings sit in the middle of a bin
ax1.hist(x, bins=bins, color="C0", alpha=0.8, label="readings")
ax1.axvline(TRUE, color="C2", lw=2, label="true value")
ax1.yaxis.get_major_locator().set_params(integer=True)
ax1.set_ylim(0, ax1.get_ylim()[1] * 1.25)
top = ax1.get_ylim()[1]
ax1.errorbar([m], [top * 0.9], xerr=[U], fmt="o", color="C1", capsize=5, lw=2.5, label="mean ± U")
ax1.plot([m - s, m + s], [top * 0.97] * 2, "--", color="0.6", label="± s (one reading)")
ax1.set(xlabel="reading (mm)", ylabel="count", xlim=(TRUE - span, TRUE + span))
ax1.legend(fontsize=8, loc="upper left")

n_so_far = np.arange(2, N + 1)
run = np.array([result(x[:j]) for j in n_so_far])
ax2.fill_between(n_so_far, run[:, 0] - run[:, 5], run[:, 0] + run[:, 5], color="C1", alpha=0.25)
ax2.plot(n_so_far, run[:, 0], color="C1", lw=2, label="running mean ± U")
ax2.axhline(TRUE, color="C2", lw=2, label="true value")
if OFFSET:
    ax2.axhline(TRUE + OFFSET, color="C7", ls="--", label="true value + offset")
ax2.set(xlabel="readings so far", ylabel="mean (mm)", ylim=(TRUE - span, TRUE + span), xlim=(0, N + 1))
ax2.legend(fontsize=8)

dp = max(0, 1 - int(np.floor(np.log10(U))))
print(f"mean = {m:.3f} mm, spread s = {s:.3f} mm")
print(f"u_A = s/sqrt(N) = {u_a:.3f} mm, u_B = resolution/sqrt(12) = {u_b:.3f} mm")
print(f"U = k * u_c = {k:.2f} * {np.hypot(u_a, u_b):.3f} = {U:.3f} mm")
print(f"result: {m:.{dp}f} ± {U:.{dp}f} mm; covers the true value: {abs(m - TRUE) <= U}")
print(f"coverage in 1000 repeats: {hits / 10:.1f} %")
plt.show()
