"""Conservation of momentum and collisions.
Two gliders on an air track collide; the velocities afterwards follow from conservation of momentum and the
coefficient of restitution e. The position-time diagram shows both gliders and their centre of mass."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
M1 = 0.5              # mass of glider 1 in kg (0.1 .. 2)
V1 = 0.6              # velocity of glider 1 in m/s (-1 .. 1; right is positive)
M2 = 0.5              # mass of glider 2 in kg (0.1 .. 2)
V2 = 0.0              # velocity of glider 2 in m/s (-1 .. 1)
E = 1.0               # coefficient of restitution (0 = stick together .. 1 = perfectly elastic)

GW, X1, X2 = 0.2, 0.35, 1.25   # glider length and starting centres (m)


def collide(m1, v1, m2, v2, e):
    """Velocities after a head-on collision: momentum is conserved and v2' - v1' = e (v1 - v2)."""
    p, c = m1 * v1 + m2 * v2, v1 - v2
    return (p - m2 * e * c) / (m1 + m2), (p + m1 * e * c) / (m1 + m2)


closing = V1 - V2
tc = (X2 - X1 - GW) / closing if closing > 1e-12 else np.inf   # time when the gliders touch
hit = tc < 30
U1, U2 = collide(M1, V1, M2, V2, E) if hit else (V1, V2)
T_RUN = max(3.0, tc + 1.5) if hit else 3.0

t = np.linspace(0, T_RUN, 400)
th = tc if hit else T_RUN          # time of the hit (no hit: the "before" motion lasts the whole run)
x1 = np.where(t <= th, X1 + V1 * t, X1 + V1 * th + U1 * (t - th))
x2 = np.where(t <= th, X2 + V2 * t, X2 + V2 * th + U2 * (t - th))
xcm = (M1 * x1 + M2 * x2) / (M1 + M2)

p0, p1 = np.array([M1 * V1, M2 * V2]), np.array([M1 * U1, M2 * U2])
k0, k1 = 0.5 * np.array([M1 * V1**2, M2 * V2**2]), 0.5 * np.array([M1 * U1**2, M2 * U2**2])

fig, (ax, bx, cx) = plt.subplots(1, 3, figsize=(11, 4.2), layout="constrained", gridspec_kw={"width_ratios": [1.4, 1, 1]})
ax.plot(x1, t, "C0", lw=2.5, label=f"glider 1 ({M1:g} kg)")
ax.plot(x2, t, "C1", lw=2.5, label=f"glider 2 ({M2:g} kg)")
ax.plot(xcm, t, "k--", lw=1.2, label="centre of mass")
if hit:
    ax.axhline(tc, color="0.6", lw=0.8)
ax.set(xlabel="position x (m)", ylabel="time t (s)", title="position–time diagram (time runs upwards)", xlim=(0, 2.6))
ax.legend(loc="upper left", fontsize=8)

pos = np.array([0, 1, 2, 4, 5, 6])
for axis, b, a, unit in [(bx, p0, p1, "momentum (kg m/s)"), (cx, k0, k1, "kinetic energy (J)")]:
    vals = [b[0], b[1], b.sum(), a[0], a[1], a.sum()]
    axis.bar(pos, vals, 0.8, color=["C0", "C1", "0.5"] * 2)
    for x, v in zip(pos, vals):
        axis.text(x, v, f"{v:.3f}", ha="center", va="bottom" if v >= 0 else "top", fontsize=8)
    axis.axhline(0, color="0.4", lw=0.8)
    axis.set_xticks([1, 5], ["before", "after"])
    axis.set(ylabel=unit)
    axis.margins(y=0.2)

print(f"after: glider 1 {U1:.2f} m/s, glider 2 {U2:.2f} m/s" + ("" if hit else " (they never meet)"))
print(f"total momentum {p0.sum():.3f} -> {p1.sum():.3f} kg m/s")
print(f"kinetic energy {k0.sum():.3f} -> {k1.sum():.3f} J")
print(f"centre of mass speed {p0.sum() / (M1 + M2):.3f} m/s")
plt.show()
