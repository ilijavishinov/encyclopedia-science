"""Orbits, Kepler's laws and escape velocity.
Launches a body 1 AU from a star, follows it with the inverse-square law, and checks Kepler's laws on the computed path."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# --- knobs (same as on the page) ---
SPEED = 36.0        # launch speed in km/s (8 .. 60); circular 29.785, escape 42.122 for 1 Sun
DIRECTION = 0.0     # 0 = straight sideways, positive = away from the star, in degrees (-60 .. 60)
STAR_MASS = 1.0     # mass of the star in Suns (0.2 .. 3)

AU, YEAR = 1.495979e8, 3.15576e7            # in km and s
GM = 1.32712e11 * STAR_MASS * YEAR**2 / AU**3   # in AU^3/year^2 (GM of the Sun: 1.32712e11 km^3/s^2)
KMS = AU / YEAR                             # 1 AU/year in km/s
SLICES = 12


def acceleration(t, s):
    x, y, vx, vy = s
    r3 = np.hypot(x, y) ** 3
    return [vx, vy, -GM * x / r3, -GM * y / r3]


def one_turn(t, s):                         # crosses zero when the body is back on the launch line
    return s[1] if t > 0 else 1.0


def far_away(t, s):
    return np.hypot(s[0], s[1]) - 12.0


one_turn.terminal, one_turn.direction, far_away.terminal = True, 1, True

v0, phi = SPEED / KMS, np.radians(DIRECTION)
energy = v0**2 / 2 - GM                     # per kilogram, at r = 1 AU
bound = energy < -1e-9 * GM
a = -GM / (2 * energy) if bound else np.inf
kepler_period = 2 * np.pi * np.sqrt(a**3 / GM) if bound else np.inf
ecc = np.sqrt(max(0, 1 + 2 * energy * (v0 * np.cos(phi)) ** 2 / GM**2))

start = [1.0, 0.0, v0 * np.sin(phi), v0 * np.cos(phi)]
path = solve_ivp(acceleration, (0, 1.5 * kepler_period if bound else 50), start, rtol=1e-11, atol=1e-12,
                 dense_output=True, events=one_turn if bound else far_away)
t_end = path.t[-1]
t = np.linspace(0, t_end, SLICES * 2000 + 1)
x, y, vx, vy = path.sol(t)
r, v = np.hypot(x, y), np.hypot(vx, vy)
total = v**2 / 2 - GM / r
thin = 0.5 * (x[:-1] * y[1:] - y[:-1] * x[1:])      # thin triangles star - path
areas = thin.reshape(SLICES, -1).sum(axis=1)

fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.5, 4.3), layout="constrained")
for k in range(SLICES):
    part = slice(k * 2000, (k + 1) * 2000 + 1)
    ax.fill(np.r_[0, x[part]], np.r_[0, y[part]], color=["C3", "C0"][k % 2], alpha=0.3)
ax.plot(x, y, "k")
ax.plot(0, 0, "o", color="C3", ms=12)
ax.plot(1, 0, "o", color="C1")
kind = "ellipse" if bound and ecc > 5e-4 else "circle" if bound else "it escapes"
ax.set(aspect="equal", xlabel="x (AU)", ylabel="y (AU)", title=f"{kind}, e = {ecc:.3f}: slices of equal time")
bx.plot(t, v**2 / 2 * KMS**2, "C1", label="kinetic")
bx.plot(t, -GM / r * KMS**2, "C0", label="potential")
bx.plot(t, total * KMS**2, "C2", lw=3, label="total")
bx.axhline(0, color="0.6", lw=1)
bx.set(xlabel="time (years)", ylabel="energy (MJ per kg)", title="Energy along the path")
bx.legend()

print(f"circular speed {KMS * np.sqrt(GM):.2f} km/s, escape speed {KMS * np.sqrt(2 * GM):.2f} km/s")
print(f"eccentricity {ecc:.3f}, closest {r.min():.3f} AU, fastest {v.max() * KMS:.1f} km/s, "
      f"slowest {v.min() * KMS:.1f} km/s")
if bound:
    print(f"a = {a:.3f} AU, farthest {r.max():.3f} AU")
    print(f"period on the computed path {t_end:.3f} years, from Kepler's third law {kepler_period:.3f} years")
print(f"area of each slice {areas.mean():.4f} AU^2, largest difference {areas.max() / areas.min() - 1:.1e}")
print(f"energy drift {np.max(np.abs(total - total[0])) / max(abs(energy), 1e-3 * GM):.1e}")
plt.show()
