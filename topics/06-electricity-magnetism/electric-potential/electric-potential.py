"""Electric potential and voltage.
Adds up k Q / r from a few fixed charges to get the potential landscape, reads a voltmeter between two probes A
and B, checks that the field equals minus the slope of the potential, and lets a test charge roll downhill."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
CHARGES = "dipole"      # "one", "dipole", "like", "unequal"
TEST_CHARGE = 0.5       # test charge in nC (-1 .. 1), let go at rest at probe A
CONTOUR_STEP = 250      # volts between contour lines: 100, 250 or 500
RELEASE_TIME = 3.0      # seconds of motion (the page stops at 3 s)

K = 8.9875517862e9      # Coulomb constant, N m^2/C^2 (CODATA 2022)
MASS = 1e-5             # mass of the test charge, kg (10 mg)
RB = 0.5                # radius of the charged balls, cm (inside, the potential of the surface)
PRESETS = {"one": [(4, 0, 0)], "dipole": [(4, -5, 0), (-4, 5, 0)], "like": [(4, -5, 0), (4, 5, 0)],
           "unequal": [(5, -2, 0), (-2, 2, 0)]}                     # (nC, x cm, y cm)
PROBES = {"one": [(5, 0), (10, 0)], "dipole": [(0, 4), (3, 1)], "like": [(0, 0), (0, 5)],
          "unequal": [(0, 4), (2.762, 1.905)]}
charges = PRESETS[CHARGES]
A, B = (np.array(p, float) for p in PROBES[CHARGES])


def potential(x, y):
    """Volts at (x, y) in cm: the sum of k Q / r, with r no smaller than the ball radius."""
    return sum(K * q * 1e-9 / (np.maximum(np.hypot(x - cx, y - cy), RB) / 100) for q, cx, cy in charges)


def field(x, y):
    """V/m (the same as N/C); zero inside the balls."""
    ex = ey = 0.0
    for q, cx, cy in charges:
        dx, dy = (x - cx) / 100, (y - cy) / 100
        r = np.hypot(dx, dy)
        f = np.where(r < RB / 100, 0.0, K * q * 1e-9 / np.maximum(r, 1e-9) ** 3)
        ex, ey = ex + f * dx, ey + f * dy
    return ex, ey


def release(h=5e-5):
    """Velocity Verlet from rest at A; positions in cm, speeds in m/s. Returns the path and the fastest moment."""
    acc = lambda p: np.array(field(*p)) * TEST_CHARGE * 1e-9 / MASS
    p, v, a, t, V0, path, fast = A.copy(), np.zeros(2), acc(A), 0.0, potential(*A), [A.copy()], (0, 0, 0, 0)
    while t < RELEASE_TIME:
        p = p + 100 * (v * h + 0.5 * a * h * h)
        b = acc(p); v = v + 0.5 * (a + b) * h; a = b; t += h
        path.append(p.copy())
        if np.hypot(*v) > fast[1]:
            fast = (t, np.hypot(*v), V0 - potential(*p), p.copy())
        if any(np.hypot(p[0] - cx, p[1] - cy) < RB + 0.25 for _, cx, cy in charges) or abs(p[0]) > 13 or abs(p[1]) > 8:
            break
    return np.array(path), fast


x, y = np.meshgrid(np.linspace(-12, 12, 481), np.linspace(-7, 7, 281))
V = potential(x, y)
VA, VB = potential(*A), potential(*B)
length = np.hypot(*(B - A)); u = (B - A) / length
s = np.linspace(0, length, 241)
line = A + s[:, None] * u
v_line = potential(line[:, 0], line[:, 1])
ex, ey = field(line[:, 0], line[:, 1])
e_along = (ex * u[0] + ey * u[1]) / 1e3                     # kV/m
slope = -np.gradient(v_line, s / 100) / 1e3                # minus the slope of the potential, kV/m

fig, axd = plt.subplot_mosaic([["map", "map"], ["v", "e"]], figsize=(9, 8.5), height_ratios=[1.3, 1], layout="constrained")
ax, bx, cx_ = axd["map"], axd["v"], axd["e"]
ax.imshow(np.tanh(V / 1000), extent=(-12, 12, -7, 7), origin="lower", cmap="RdBu_r", vmin=-1.2, vmax=1.2)
levels = [lv for lv in np.arange(-8000, 8001, CONTOUR_STEP) if lv != 0]
ax.contour(x, y, V, levels=levels, colors="k", linewidths=0.6, alpha=0.5, linestyles="solid")
ax.contour(x, y, V, levels=[0], colors="k", linewidths=1.2, linestyles="--")
if TEST_CHARGE != 0:
    path, fast = release()
    ax.plot(path[:, 0], path[:, 1], "C2", lw=2.5, label="path of the released test charge")
for q, qx, qy in charges:
    ax.plot(qx, qy, "o", ms=11, color="C7" if q > 0 else "C0")
ax.plot(*np.array([A, B]).T, "k--", lw=1.2)
for p, name in ((A, "A"), (B, "B")):
    ax.annotate(name, p, ha="center", va="center", fontweight="bold", bbox=dict(boxstyle="circle", fc="w", ec="k"))
ax.set(xlim=(-12, 12), ylim=(-7, 7), aspect="equal", xlabel="x (cm)", ylabel="y (cm)",
       title=f"potential landscape, contour lines every {CONTOUR_STEP} V (dashed: 0 V)")
if TEST_CHARGE != 0:
    ax.legend(loc="lower left", fontsize=8)

bx.plot(s, v_line, "C6", lw=2)
bx.axhline(VA, color="C3", ls="--", lw=1, label="level of A"); bx.axhline(VB, color="C1", ls="--", lw=1, label="level of B")
bx.set(xlabel="distance from A towards B (cm)", ylabel="potential (V)", title="along the line A to B")
bx.legend(fontsize=8)
cx_.plot(s, e_along, "C2", lw=2, label="field from the charges")
cx_.plot(s[6::12], slope[6::12], "o", color="C1", ms=4, label="minus the slope of V")
cx_.set(xlabel="distance from A towards B (cm)", ylabel="field along the line (kV/m)", title="E = -dV/ds")
cx_.legend(fontsize=8)

print(f"potential at A: {VA:.0f} V, at B: {VB:.0f} V, voltmeter B minus A: {VB - VA:.0f} V")
print(f"field at A: {np.hypot(*field(*A)) / 1e3:.2f} kV/m")
print(f"largest gap between field and minus slope: {np.max(np.abs(e_along - slope)[1:-1]):.3f} kV/m")
if TEST_CHARGE != 0:
    t, v, dv, p = fast
    print(f"released at A: fastest {v * 100:.1f} cm/s after {t:.3f} s, having dropped {dv:.0f} V; "
          f"sqrt(2 q dV / m) = {100 * np.sqrt(max(0.0, 2 * TEST_CHARGE * 1e-9 * dv / MASS)):.1f} cm/s")
plt.show()
