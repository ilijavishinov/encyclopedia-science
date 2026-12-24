"""Drag and terminal velocity.
Integrates a throw with quadratic air drag (F = 1/2 rho Cd A v^2) using SciPy's ODE solver, compares it with
the drag-free parabola, finds the best launch angle, and shows a drop from rest approaching terminal velocity."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar

# --- knobs (same as on the page) ---
OBJECT = "baseball"   # "baseball", "pingpong", "shot", "shuttle", "rain" or "diver"
MASS_FACTOR = 1.0     # mass relative to the real object (0.125 .. 8)
CD = None             # drag coefficient; None = the object's typical value
V0 = 40.0             # launch speed in m/s (1 .. 60)
ANGLE = 45.0          # launch angle in degrees (5 .. 85)

G, RHO = 9.81, 1.225   # gravity (m/s^2) and sea-level air density (kg/m^3)
#        mass (kg), diameter (m), frontal area (m^2, None = circle of that diameter), Cd
OBJECTS = {"baseball": (0.145, 0.074, None, 0.35), "pingpong": (0.0027, 0.040, None, 0.50),
           "shot": (7.26, 0.120, None, 0.47), "shuttle": (0.0051, 0.068, None, 0.50),
           "rain": (1000 * np.pi / 6 * 0.002**3, 0.002, None, 0.51), "diver": (80.0, 0.5, 0.6, 0.70)}
m0, d, A, cd0 = OBJECTS[OBJECT]
M = m0 * MASS_FACTOR
A = A if A else np.pi * d**2 / 4
CD = CD if CD else cd0
K = 0.5 * RHO * CD * A / M        # drag acceleration = K * speed^2
VT = np.sqrt(G / K)               # terminal velocity, from m g = 1/2 rho Cd A vt^2


def fly(angle_deg, k=K):
    """Throw from the ground; state (x, y, vx, vy); drag acceleration -k |v| v."""
    def rhs(t, s):
        sp = np.hypot(s[2], s[3])
        return [s[2], s[3], -k * sp * s[2], -G - k * sp * s[3]]

    def ground(t, s):
        return s[1]
    ground.terminal, ground.direction = True, -1
    th = np.radians(angle_deg)
    return solve_ivp(rhs, (0, 1e3), [0, 0, V0 * np.cos(th), V0 * np.sin(th)], events=ground,
                     rtol=1e-9, atol=1e-9, max_step=0.01, dense_output=True)


def rng(angle_deg, k=K):
    return fly(angle_deg, k).y_events[0][0][0]


best = minimize_scalar(lambda a: -rng(a), bounds=(1, 89), method="bounded", options={"xatol": 1e-3}).x
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4.5), layout="constrained")
for ang, k, style, lab in [(ANGLE, K, "C0", "with drag"), (ANGLE, 0.0, "k--", "no air (parabola)"),
                           (best, K, "C6:", f"best angle with drag, {best:.1f}°")]:
    s = fly(ang, k)
    ts = np.linspace(0, s.t_events[0][0], 400)
    x, y = s.sol(ts)[:2]
    ax.plot(x, y, style, lw=2.5 if lab == "with drag" else 1.5, label=lab)
ax.set(xlabel="horizontal distance x (m)", ylabel="height y (m)", aspect="equal", title=f"{OBJECT}, {V0:g} m/s at {ANGLE:g}°")
ax.legend()

t = np.linspace(0, 3 * VT / G, 300)
bx.plot(t, VT * np.tanh(G * t / VT), "C0", lw=2.5, label="dropped from rest: v_t tanh(g t / v_t)")
bx.plot(t[G * t < 1.3 * VT], G * t[G * t < 1.3 * VT], "k--", lw=1, label="no air: v = g t")
bx.axhline(VT, color="C1", ls="--", label=f"terminal velocity {VT:.2f} m/s")
bx.set(xlabel="time t (s)", ylabel="speed (m/s)", ylim=(0, 1.3 * VT))
bx.legend()

s = fly(ANGLE)
vx, vy = s.y_events[0][0][2:]
t95 = VT / G * np.arctanh(0.95)
print(f"range with drag {rng(ANGLE):.2f} m, without air {rng(ANGLE, 0.0):.2f} m, flight time {s.t_events[0][0]:.2f} s")
print(f"landing speed {np.hypot(vx, vy):.1f} m/s at {np.degrees(np.arctan2(-vy, vx)):.0f} deg below the horizontal")
print(f"best angle with drag {best:.1f} deg -> {rng(best):.2f} m")
print(f"terminal velocity {VT:.2f} m/s ({VT * 3.6:.0f} km/h); 95 % of it after {t95:.2f} s and "
      f"{VT**2 / G * np.log(np.cosh(G * t95 / VT)):.0f} m of fall")
print(f"drag / weight at launch {(V0 / VT)**2:.2f}; Reynolds number at launch {RHO * V0 * d / 1.81e-5:.1e}")
plt.show()
