"""Rate laws and reaction order.
Generates thirteen measurements of a reactant's concentration from the integrated rate law of order 0, 1 or 2,
plots [A], ln[A] and 1/[A] against time with straight-line fits, and picks the order from the straightest one."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
REACTION = "h2o2"   # "nh3" (order 0), "h2o2" or "c4h8" (order 1), "c4h6" (order 2), or "custom"
ORDER = 1           # used only for "custom": order 0, 1 or 2
K = 3.21e-5         # used only for "custom": rate constant in mol/L and seconds (1e-8 .. 1)
A0 = 1.0            # used only for "custom": starting concentration in mol/L (0.001 .. 2)
NOISE = 1.0         # relative measurement error in per cent (0 .. 5)

# OpenStax Chemistry 2e section 12.4 worked examples: (order, k, [A]0)
PRESETS = {"nh3": (0, 1.3e-6, 0.0028), "h2o2": (1, 3.21e-5, 1.0), "c4h8": (1, 9.2e-3, 0.1),
           "c4h6": (2, 0.0576 / 60, 0.2)}
EPS = np.array([0.50, -1.14, 0.65, 1.52, -0.23, -0.23, 1.58, 0.77, -0.47, 0.54, -0.46, -0.47, 0.24])  # as on the page
K_UNIT = ["mol/(L s)", "1/s", "L/(mol s)"]
n, k, a0 = PRESETS.get(REACTION, (ORDER, K, A0))


def conc(t):
    """Integrated rate law for -d[A]/dt = k [A]^n."""
    if n == 0:
        return np.maximum(0.0, a0 - k * t)
    if n == 1:
        return a0 * np.exp(-k * t)
    return a0 / (1 + k * a0 * t)


half = [a0 / (2 * k), np.log(2) / k, 1 / (k * a0)][n]
t_max = [1.8, np.log2(10), 9.0][n] * half              # measure until 90 % has reacted
t = np.linspace(0, t_max, 13)
data = conc(t) * (1 + NOISE / 100 * EPS)
scale, unit = (3600, "h") if t_max > 3 * 3600 else (60, "min") if t_max > 180 else (1, "s")

fig, axs = plt.subplot_mosaic([["top", "top", "top"], ["p0", "p1", "p2"]], figsize=(9.2, 6.0), layout="constrained")
top = axs["top"]
tt = np.linspace(0, t_max * 1.02, 300)
top.plot(tt / scale, conc(tt), "C0", lw=2, label="true concentration")
top.plot(t / scale, data, "o", color="C1", label="measurements")
top.set(xlabel=f"time ({unit})", ylabel="[A] (mol/L)", title=f"order {n}, k = {k:.3g} {K_UNIT[n]}")
top.legend(fontsize=8)
fits = []
for j, (f, label) in enumerate([(lambda c: c, "[A]"), (np.log, "ln[A]"), (lambda c: 1 / c, "1/[A]")]):
    y = f(data)
    slope, icpt = np.polyfit(t, y, 1)
    r2 = 1 - np.sum((y - icpt - slope * t) ** 2) / np.sum((y - y.mean()) ** 2)
    fits.append((r2, slope if j == 2 else -slope))
    ax = axs[f"p{j}"]
    ax.plot(t / scale, y, "o", color="C1", ms=4)
    ax.plot(t / scale, icpt + slope * t, "-" if j == n else "--", color="C2" if j == n else "C3")
    ax.set(title=f"{label}: R² = {r2:.4f}", xlabel=f"time ({unit})")
best = int(np.argmax([r for r, _ in fits]))

print(f"half-life (first) = {half / scale:.2f} {unit}")
print("R² of [A], ln[A], 1/[A]: " + ", ".join(f"{r:.4f}" for r, _ in fits))
print(f"straightest plot -> order {best}; k from its slope = {fits[best][1]:.3g} {K_UNIT[best]} (true {k:.3g})")
plt.show()
