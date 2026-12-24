"""Rotational kinematics.
A wheel turns with constant angular acceleration. The angle is the area under the graph of angular velocity,
and the radius turns angular velocity into speed."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
OMEGA0 = 0.0        # angular velocity at the start in rad/s (-10 .. 10)
ALPHA = 1.5         # angular acceleration in rad/s^2 (-5 .. 5)
RADIUS = 0.5        # radius of the wheel in m (0.2 .. 1)
T = 4.0             # moment to look at, in s (0 .. 8)

T_MAX = 8.0


def omega(t):
    return OMEGA0 + ALPHA * t


def theta(t):
    return OMEGA0 * t + 0.5 * ALPHA * t**2


w, th = omega(T), theta(T)
steps = np.linspace(0, T, 100_001)          # check: add up thin slices of the area under omega(t)
area = np.sum(0.5 * (omega(steps[1:]) + omega(steps[:-1])) * np.diff(steps))

fig = plt.figure(figsize=(9.5, 4.6), layout="constrained")
grid = fig.add_gridspec(2, 2, width_ratios=[1.1, 1])
ax, bx, cx = fig.add_subplot(grid[:, 0]), fig.add_subplot(grid[0, 1]), fig.add_subplot(grid[1, 1])
circle = np.linspace(0, 2 * np.pi, 200)
ax.plot(RADIUS * np.cos(circle), RADIUS * np.sin(circle), color="0.6", lw=4)
fastest = RADIUS * max(abs(OMEGA0), abs(omega(T_MAX)), 1e-9)     # arrows are scaled to this speed
for i, part in enumerate([1, 2 / 3, 1 / 3]):
    r = part * RADIUS
    x, y = r * np.cos(th), r * np.sin(th)
    back = theta(np.linspace(max(0, T - 0.15), T, 50))           # the last 0.15 s of the path
    ax.plot(r * np.cos(back), r * np.sin(back), f"C{i}", lw=7, alpha=0.35)
    length = 0.75 * r * w / fastest
    ax.annotate("", (x - length * np.sin(th), y + length * np.cos(th)), (x, y),
                arrowprops=dict(arrowstyle="->", color=f"C{i}", lw=2.5))
    ax.plot(x, y, "o", color=f"C{i}", ms=8, label=f"r = {r:.2f} m: {r * abs(w):.2f} m/s")
ax.plot(0, 0, "ko")
lim = 1.1 * np.hypot(RADIUS, 0.75)
ax.set(xlabel="x (m)", ylabel="y (m)", aspect="equal", xlim=(-lim, lim), ylim=(-lim, 1.45 * lim),
       title=f"The wheel at t = {T:g} s")
ax.legend(loc="upper center")
t = np.linspace(0, T_MAX, 300)
bx.plot(t, omega(t), "k")
bx.fill_between(t[t <= T], omega(t[t <= T]), color="C3", alpha=0.3, label=f"area = {area:.2f} rad")
bx.plot(T, w, "o", color="C3")
bx.set(xlabel="time (s)", ylabel="angular velocity (rad/s)")
bx.legend()
cx.plot(t, theta(t), "k")
cx.plot(T, th, "o", color="C3")
cx.set(xlabel="time (s)", ylabel="angle (rad)")

print(f"angular velocity = {w:.2f} rad/s = {w * 60 / (2 * np.pi):.1f} rpm")
print(f"angle turned     = {th:.2f} rad = {th / (2 * np.pi):.2f} turns (area under the graph: {area:.2f})")
print(f"rim speed        = {RADIUS * w:.2f} m/s")
print(f"acceleration of the rim point: {RADIUS * ALPHA:.2f} m/s^2 along the rim, "
      f"{RADIUS * w**2:.2f} m/s^2 towards the axle")
plt.show()
