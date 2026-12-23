"""Acceleration and the constant-acceleration equations.
Steps a car forward with velocity Verlet at constant acceleration, takes strobe snapshots, and checks the four
equations against the "measured" run."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
U = 0.0          # initial velocity u in m/s (-10 .. 40)
A = 2.0          # constant acceleration a in m/s^2 (-8 .. 8)
T = 5.0          # duration t in s (1 .. 10)
SNAP = 1.0       # snapshot every SNAP seconds: 0.5, 1 or 2
DT = 1 / 240     # simulation time step in s


def clean(z):
    """Round away tiny rounding errors so that -0.00 prints as 0.00."""
    return np.round(z, 9) + 0.0


def drive(u, a, duration, dt):
    """Velocity Verlet for a constant acceleration (exact apart from rounding)."""
    n = round(duration / dt)
    t, x, v = np.arange(n + 1) * dt, np.zeros(n + 1), np.zeros(n + 1)
    v[0] = u
    for i in range(n):
        x[i + 1] = x[i] + v[i] * dt + 0.5 * a * dt**2
        v[i + 1] = v[i] + a * dt
    return t, x, v


t, x, v = drive(U, A, T, DT)
s, vT = x[-1], v[-1]
idx = np.round(np.arange(0, T + 1e-9, SNAP) / DT).astype(int)
gaps = np.diff(x[idx])

checks = {
    "1: v = u + at": (vT, U + A * T, "m/s"),
    "2: s = (u + v)/2 * t": (s, (U + vT) / 2 * T, "m"),
    "3: s = ut + at^2/2": (s, U * T + 0.5 * A * T**2, "m"),
    "4: v^2 = u^2 + 2as": (vT**2, U**2 + 2 * A * s, "m^2/s^2"),
}

fig, (ax, bx) = plt.subplots(2, 1, figsize=(7, 6), layout="constrained",
                             gridspec_kw={"height_ratios": [1, 2]})
ax.plot(x[idx], np.zeros_like(idx), "s", color="C1", ms=11, alpha=0.8)
for k, g in enumerate(gaps):
    ax.annotate(f"{g:.2f} m", ((x[idx[k]] + x[idx[k + 1]]) / 2, 0.3), ha="center", fontsize=8)
ax.set(yticks=[], ylim=(-0.6, 0.8), xlabel="position along the road (m)", title=f"Snapshots every {SNAP:g} s")

bx.plot(t, x, "C1", lw=2.5, label="s, measured (simulation)")
bx.plot(t, U * t, "C0--", label="ut part")
bx.plot(t, 0.5 * A * t**2, "C3--", label="½at² part")
bx.plot(t[idx], x[idx], "o", color="C1")
bx.set(xlabel="time t (s)", ylabel="displacement s (m)")
bx.legend()

for name, (measured, formula, unit) in checks.items():
    print(f"{name:22s} measured {clean(measured):9.2f}   formula {clean(formula):9.2f} {unit}")
print("gaps between snapshots (m):", ", ".join(f"{clean(g):.2f}" for g in gaps))
print(f"average velocity s/t = {clean(s / T):.2f} m/s")
plt.show()
