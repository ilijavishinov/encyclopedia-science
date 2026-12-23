"""Half-life and exponential decay.
A random experiment: at every time step each remaining nucleus decays with chance p. The counted curve scatters
around N0 * 2^(-t / T), inside the expected +-2 standard deviation band of the binomial distribution."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
N0 = 400          # sample size, nuclei (50 .. 2500)
T_HALF = 5.0      # half-life in s (1 .. 20)
DT = 0.5          # time step in s (0.1 .. 5)
RULE = "exact"    # "exact": p = 1 - 2^(-dt/T), or "approx": p = lambda * dt
SEED = 1          # random run (the numbers differ from the page's run: another random generator)

lam = np.log(2) / T_HALF                      # decay constant, 1/s
p = 1 - 2 ** (-DT / T_HALF) if RULE == "exact" else min(1.0, lam * DT)
t_end = 6 * T_HALF
rng = np.random.default_rng(SEED)

alive = np.ones(N0, dtype=bool)
times, counts = [0.0], [N0]
t = 0.0
while t < t_end - 1e-9 and alive.any():
    alive &= rng.random(N0) >= p              # every remaining nucleus flips its own coin
    t += DT
    times.append(t)
    counts.append(int(alive.sum()))
times, counts = np.array(times), np.array(counts)
below = np.nonzero(counts <= N0 / 2)[0]
t_half_measured = times[below[0]] if below.size else np.nan

ts = np.linspace(0, t_end, 400)
q = 2 ** (-ts / T_HALF)
expected = N0 * q
sd = np.sqrt(N0 * q * (1 - q))

fig, ax = plt.subplots(figsize=(7.5, 4.2), layout="constrained")
ax.fill_between(ts, np.maximum(0, expected - 2 * sd), expected + 2 * sd, color="0.6", alpha=0.25,
                label="expected scatter (±2 sd)")
ax.plot(ts, expected, "C1", ls="--", lw=2, label="expected N₀·2^(−t/T½)")
ax.step(times, counts, "C0", where="post", lw=2, label="counted in this run")
for k in range(1, 6):
    ax.axvline(k * T_HALF, color="0.6", ls=":", lw=1)
for f in (0.5, 0.25, 0.125):
    ax.axhline(N0 * f, color="0.6", ls=":", lw=1)
ax.set(xlabel="time t (s)", ylabel="nuclei left N", xlim=(0, t_end), ylim=(0, 1.08 * N0),
       title=f"{N0} nuclei, half-life {T_HALF:g} s, steps of {DT:g} s ({RULE}: p = {p:.4f})")
ax.legend()

print(f"chance per step p = {p:.4f}; decay constant lambda = {lam:.4f} per s; mean lifetime {1 / lam:.2f} s")
for k in (1, 2, 3):
    i = np.argmin(np.abs(times - k * T_HALF))
    if abs(times[i] - k * T_HALF) < 1e-6:
        print(f"after {k * T_HALF:g} s: expected {N0 / 2**k:.1f}, counted {counts[i]}")
print(f"count first <= N0/2 at {t_half_measured:.1f} s" if np.isfinite(t_half_measured) else "count never fell to N0/2")
print(f"largest gap between the run and the curve: {np.max(np.abs(counts - N0 * 2 ** (-times / T_HALF))):.1f} nuclei")
plt.show()
