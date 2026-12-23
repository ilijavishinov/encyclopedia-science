"""Newton's second law: F = ma.
Adds three forces on a puck as vectors, divides the net force by the mass and integrates the motion
with SciPy's ODE solver; the path is compared with the exact constant-acceleration formula."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# --- knobs (same as on the page) ---
MASS = 2.0                                  # kg (0.5 .. 10)
FORCES = [(10, 0), (6, 90), (0, 180)]       # (size in N 0 .. 20, direction in degrees -180 .. 180; 0 = right, 90 = up)
PUSH = False                                # True: the puck starts with 4 m/s upwards
T_RUN = 3.0                                 # s

# net force: add the components of every force
ang = np.radians([d for _, d in FORCES])
size = np.array([f for f, _ in FORCES], dtype=float)
F_net = np.array([np.sum(size * np.cos(ang)), np.sum(size * np.sin(ang))])
F_net[np.abs(F_net) < 1e-9] = 0.0
a = F_net / MASS                            # Newton's second law, one component at a time
v0 = np.array([0.0, 4.0 if PUSH else 0.0])


def rhs(t, s):
    """State s = (x, y, vx, vy): the velocity changes by a every second."""
    return [s[2], s[3], a[0], a[1]]


sol = solve_ivp(rhs, (0, T_RUN), [0, 0, *v0], dense_output=True, rtol=1e-10, atol=1e-10)
ts = np.linspace(0, T_RUN, 200)
x, y, vx, vy = sol.sol(ts)
exact = lambda t: v0[:, None] * t + 0.5 * a[:, None] * t**2   # x = v0 t + a t^2 / 2
err = np.max(np.abs(np.vstack([x, y]) - exact(ts)))

fig, (ax, bx) = plt.subplots(1, 2, figsize=(10, 4.6), layout="constrained", gridspec_kw={"width_ratios": [1.3, 1]})
ax.plot(x, y, "k", lw=2, label="path")
dots = sol.sol(np.arange(0, T_RUN + 1e-9, 0.5))
ax.plot(dots[0], dots[1], "o", color="0.6", ms=5, label="every 0.5 s")
xe, ye = x[-1], y[-1]
span = max(np.ptp(x), np.ptp(y), 4)
k = 0.28 * span / max(1.0, np.hypot(*F_net), size.max())           # metres of arrow per newton
for i, (f, d) in enumerate(FORCES):
    if f > 0:
        ax.annotate("", (xe + k * f * np.cos(np.radians(d)), ye + k * f * np.sin(np.radians(d))), (xe, ye),
                    arrowprops=dict(arrowstyle="-|>", color=f"C{i}", lw=2))
if np.hypot(*F_net) > 0:
    ax.annotate("", (xe + k * F_net[0], ye + k * F_net[1]), (xe, ye),
                arrowprops=dict(arrowstyle="-|>", color="C3", lw=3.5))
ax.plot([], [], "C3", lw=3, label="net force")
ax.set(xlabel="x (m)", ylabel="y (m)", aspect="equal", title=f"{MASS:g} kg puck, net force {np.hypot(*F_net):.2f} N")
ax.margins(0.32)
ax.legend(loc="upper left")

masses = np.linspace(0.5, 10, 200)
bx.plot(masses, np.hypot(*F_net) / masses, "C3", lw=2, label="a = F_net / m")
bx.plot(MASS, np.hypot(*a), "o", color="C3", ms=8, label="this puck")
bx.set(xlabel="mass m (kg)", ylabel="acceleration a (m/s²)", title="same net force, different masses")
bx.legend()

print(f"net force = {np.hypot(*F_net):.2f} N at {np.degrees(np.arctan2(F_net[1], F_net[0])):.1f} deg")
print(f"acceleration a = F/m = {np.hypot(*a):.2f} m/s^2")
print(f"after {T_RUN:g} s: speed {np.hypot(vx[-1], vy[-1]):.2f} m/s, distance {np.hypot(xe, ye):.2f} m "
      f"(x = {xe:.2f} m, y = {ye:.2f} m)")
print(f"largest difference between solver and exact formula: {err:.1e} m")
plt.show()
