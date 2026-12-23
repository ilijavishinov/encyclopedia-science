"""Projectile motion.
Integrates a throw without air resistance with SciPy's ODE solver, stops it when the ball reaches the ground,
and compares the range with the exact formula for every launch angle."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# --- knobs (same as on the page) ---
V0 = 20.0          # launch speed in m/s (1 .. 40)
ANGLE = 45.0       # launch angle in degrees (0 .. 90)
H = 0.0            # launch height in m (0 .. 50)
PLANET = "earth"   # "earth" (9.81 m/s^2), "mars" (3.71) or "moon" (1.62)

G = {"earth": 9.81, "mars": 3.71, "moon": 1.62}[PLANET]


def rhs(t, s):
    """State s = (x, y, vx, vy): no horizontal force, gravity straight down."""
    x, y, vx, vy = s
    return [vx, vy, 0.0, -G]


def hit_ground(t, s):
    return s[1]


hit_ground.terminal, hit_ground.direction = True, -1


def fly(angle_deg):
    """Numerical flight until y = 0; returns the solution object."""
    th = np.radians(angle_deg)
    s0 = [0.0, H, V0 * np.cos(th), V0 * np.sin(th)]
    if H == 0 and angle_deg == 0:
        return None   # launched flat from the ground: no flight at all
    return solve_ivp(rhs, (0, 1e4), s0, events=hit_ground, max_step=0.01, rtol=1e-10, atol=1e-10,
                     dense_output=True)


def exact_range(angle_deg):
    th = np.radians(angle_deg)
    vx, vy = V0 * np.cos(th), V0 * np.sin(th)
    return vx * (vy + np.sqrt(vy**2 + 2 * G * H)) / G


best = np.degrees(np.arctan(V0 / np.sqrt(V0**2 + 2 * G * H)))   # tan(theta*) = v0 / sqrt(v0^2 + 2gh)
sol = fly(ANGLE)
T = sol.t_events[0][0] if sol else 0.0
R = sol.y_events[0][0][0] if sol else 0.0

fig, (ax, bx) = plt.subplots(2, 1, figsize=(7, 7.5), layout="constrained",
                             gridspec_kw={"height_ratios": [1.3, 1]})
for a, style in [(ANGLE, "C1"), (best, "C6--")]:
    s = fly(a)
    if s:
        ts = np.linspace(0, s.t_events[0][0], 200)
        x, y = s.sol(ts)[:2]
        what = " (best angle)" if style.endswith("--") else " (this launch)"
        ax.plot(x, y, style, lw=1.5 if what == " (best angle)" else 2.5, label=f"θ = {a:.1f}°{what}")
if sol:   # equal-time dots: equal horizontal spacing
    xd, yd = sol.sol(np.linspace(0, T, 13))[:2]
    ax.plot(xd, yd, "o", color="C1", ms=4)
ax.axhline(0, color="0.6")
ax.set(xlabel="horizontal distance x (m)", ylabel="height y (m)", aspect="equal",
       title=f"{V0:g} m/s from {H:g} m, g = {G} m/s²")
ax.legend()

angles = np.linspace(0, 90, 181)
bx.plot(angles, exact_range(angles), "C1", lw=2, label="exact formula")
num = [(a, fly(a).y_events[0][0][0]) for a in range(5, 90, 10) if fly(a)]
bx.plot(*zip(*num), "ko", ms=4, label="numerical (solve_ivp)")
bx.axvline(best, color="C6", ls="--", label=f"best angle {best:.1f}°")
bx.set(xlabel="launch angle θ (degrees)", ylabel="range (m)", xlim=(0, 90))
bx.legend()

print(f"flight time T = {T:.2f} s")
print(f"range R = {R:.2f} m (exact formula {exact_range(ANGLE):.2f} m)")
print(f"highest point = {H + (V0 * np.sin(np.radians(ANGLE)))**2 / (2 * G):.2f} m")
print(f"best angle here = {best:.1f} deg -> {exact_range(best):.2f} m")
plt.show()
