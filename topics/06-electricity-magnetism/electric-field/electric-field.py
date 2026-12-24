"""Electric field and field lines.
Adds up the fields of a few fixed point charges, traces field lines by following the arrows (RK4), and lets a
small test charge go to show that it does not run along the field line it starts on."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
ARRANGEMENT = "dipole"   # "one", "dipole", "like", "unequal", "four"
TEST_CHARGE = 0.5        # test charge in nC (-1 .. 1)
TEST_START = None        # (x, y) in cm, or None for the page's starting point
RELEASE_TIME = 3.0       # seconds of motion after letting go (the page stops at 3 s)

K = 8.9875517862e9       # Coulomb constant, N m^2/C^2 (CODATA 2022)
MASS = 1e-5              # mass of the test charge, kg (10 mg)
RB = 0.5                 # radius of the charged balls, cm
PRESETS = {              # (charge in nC, x in cm, y in cm)
    "one": [(4, 0, 0)], "dipole": [(4, -5, 0), (-4, 5, 0)], "like": [(4, -5, 0), (4, 5, 0)],
    "unequal": [(5, -2, 0), (-2, 2, 0)], "four": [(4, -4, 3), (-4, 4, 3), (4, 4, -3), (-4, -4, -3)]}
STARTS = {"one": (5, 0), "dipole": (0, 4), "like": (0, 0), "unequal": (0, 4), "four": (0, 5)}
charges = np.array(PRESETS[ARRANGEMENT], float)
start = np.array(TEST_START or STARTS[ARRANGEMENT], float)


def field(x, y):
    """Field in N/C at (x, y) in cm: the sum of k Q r / r^3 over all charges (superposition)."""
    ex = ey = 0.0
    for q, cx, cy in charges:
        dx, dy = (x - cx) / 100, (y - cy) / 100
        r3 = (dx * dx + dy * dy + 1e-12) ** 1.5
        ex, ey = ex + K * q * 1e-9 * dx / r3, ey + K * q * 1e-9 * dy / r3
    return ex, ey


def potential(x, y):
    return sum(K * q * 1e-9 / (np.hypot(x - cx, y - cy) / 100 + 1e-9) for q, cx, cy in charges)


def trace(x, y, sign=1, h=0.15, nmax=900):
    """Follow the field direction (sign=+1) or go against it (-1) in RK4 steps of h cm."""
    def u(a, b):
        ex, ey = field(a, b)
        n = np.hypot(ex, ey) or 1.0
        return np.array([sign * ex / n, sign * ey / n])
    p, pts = np.array([x, y]), [(x, y)]
    for _ in range(nmax):
        k1 = u(*p); k2 = u(*(p + h / 2 * k1)); k3 = u(*(p + h / 2 * k2)); k4 = u(*(p + h * k3))
        p = p + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        pts.append(tuple(p))
        if abs(p[0]) > 26 or abs(p[1]) > 20:
            break
        if any(q * sign < 0 and np.hypot(p[0] - cx, p[1] - cy) < 0.9 * RB for q, cx, cy in charges):
            break
    return np.array(pts)


def release(h=5e-5):
    """Velocity Verlet for the test charge (positions in cm, speeds in m/s), no gravity, no drag."""
    acc = lambda x, y: np.array(field(x, y)) * TEST_CHARGE * 1e-9 / MASS
    p, v, a = start.copy(), np.zeros(2), acc(*start)
    E0, path, drift, t, kmax = TEST_CHARGE * 1e-9 * potential(*start), [start.copy()], 0.0, 0.0, 0.0
    while t < RELEASE_TIME:
        p = p + 100 * (v * h + 0.5 * a * h * h)
        b = acc(*p); v = v + 0.5 * (a + b) * h; a = b; t += h
        path.append(p.copy())
        kin = 0.5 * MASS * v @ v
        kmax = max(kmax, kin)   # like the page: drift relative to the largest kinetic energy so far
        drift = max(drift, abs(kin + TEST_CHARGE * 1e-9 * potential(*p) - E0) / max(abs(E0), kmax, 1e-30))
        if any(np.hypot(p[0] - cx, p[1] - cy) < RB + 0.25 for _, cx, cy in charges) or abs(p[0]) > 13 or abs(p[1]) > 8:
            break
    return np.array(path), t, drift


# field lines: start on the kind of charge that dominates, three lines per nC
sign = 1 if charges[charges[:, 0] > 0, 0].sum() >= -charges[charges[:, 0] < 0, 0].sum() else -1
lines = []
for q, cx, cy in charges:
    if q * sign > 0:
        n = int(round(3 * abs(q)))
        lines += [trace(cx + RB * np.cos(a), cy + RB * np.sin(a), sign) for a in 2 * np.pi * (np.arange(n) + 0.5) / n]
E = np.hypot(*field(*start))
path, t_end, drift = release() if TEST_CHARGE != 0 else (start[None, :], 0.0, 0.0)

fig, (ax, bx) = plt.subplots(2, 1, figsize=(8, 7.5), height_ratios=[2, 1], layout="constrained")
for ln in lines:
    ax.plot(ln[:, 0], ln[:, 1], "C6", lw=1, alpha=0.8)
if E > 1:
    for s in (1, -1):
        fl = trace(*start, s)
        ax.plot(fl[:, 0], fl[:, 1], "C3", ls="--", lw=1.8, label="field line through the start" if s == 1 else None)
ax.plot(path[:, 0], path[:, 1], "C2", lw=2.5, label="path of the released test charge")
for q, cx, cy in charges:
    ax.plot(cx, cy, "o", ms=12, color="C7" if q > 0 else "C0")
    ax.annotate(f"{q:+g} nC", (cx, cy), xytext=(0, -18), textcoords="offset points", ha="center")
ax.plot(*start, "ko", ms=6)
ax.set(xlim=(-12, 12), ylim=(-7, 7), aspect="equal", xlabel="x (cm)", ylabel="y (cm)", title="field lines and a released charge")
ax.legend(loc="lower left", fontsize=8)

xs = np.linspace(-12, 12, 1201)
bx.semilogy(xs, [max(1.0, np.hypot(*field(x, start[1]))) for x in xs], "C6", lw=2, label="field strength")
bx.axhline(3e6, color="C7", ls="--", label="air breaks down")
bx.plot(start[0], E, "o", color="C2")
bx.set(xlim=(-12, 12), ylim=(1e2, 1e7), xlabel=f"x along the line y = {start[1]:g} cm (cm)", ylabel="field (N/C)")
bx.legend(fontsize=8)

print(f"field at the test charge: {E / 1e3:.2f} kN/C; force on it: {abs(TEST_CHARGE) * 1e-9 * E * 1e6:.2f} uN")
if TEST_CHARGE != 0 and len(path) > 1:
    d = np.min([np.hypot(*(path - c[1:]).T).min() for c in charges])
    print(f"released for {t_end:.3f} s: closest pass to a charge {d:.2f} cm (centre to centre), "
          f"ends at ({path[-1, 0]:.2f}, {path[-1, 1]:.2f}) cm; largest energy drift {drift:.1e}")
plt.show()
