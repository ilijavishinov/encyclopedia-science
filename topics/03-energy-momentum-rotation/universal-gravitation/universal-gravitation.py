"""Newton's law of universal gravitation.
Computes the pull between two lead spheres, lets them fall together in empty space with SciPy's ODE solver,
and gets the surface gravity of the Earth, Moon, Mars and Jupiter from the same law, F = G m1 m2 / r^2."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# --- knobs (same as on the page) ---
M1 = 158.0        # mass of the big lead sphere in kg (1 .. 200)
M2 = 0.73         # mass of the small lead sphere in kg (0.1 .. 20)
R = 0.23          # distance between the centres in m (0.1 .. 2)
PLANET = "earth"  # "earth", "moon", "mars" or "jupiter"
H = 0.0           # height above the planet's surface, in planet radii (0 .. 60)

G = 6.67430e-11   # m^3 kg^-1 s^-2, CODATA 2022
RHO = 11340.0     # density of lead, kg/m^3
PLANETS = {"earth": (5.9722e24, 6371.0e3), "moon": (7.346e22, 1737.4e3),          # NASA fact sheets:
           "mars": (6.4169e23, 3389.5e3), "jupiter": (1.89813e27, 69911e3)}       # mass (kg), mean radius (m)


def radius(m):
    return np.cbrt(3 * m / (4 * np.pi * RHO))


def force(m1, m2, r):
    return G * m1 * m2 / r**2


r_touch = radius(M1) + radius(M2)
r0 = max(R, r_touch)
F = force(M1, M2, r0)


def rhs(t, s):
    """s = (d, v): separation and its rate of change; each sphere is pulled towards the other."""
    d, v = s
    return [v, -G * (M1 + M2) / d**2]


def touch(t, s):
    return s[0] - r_touch


touch.terminal = True
sol = solve_ivp(rhs, (0, 1e7), [r0, 0.0], events=touch, rtol=1e-11, atol=1e-14, dense_output=True)
t_touch = sol.t_events[0][0] if sol.t_events[0].size else 0.0
v_touch = sol.y_events[0][0][1] if sol.t_events[0].size else 0.0

fig, (ax, bx, cx) = plt.subplots(1, 3, figsize=(12, 4), layout="constrained")
rs = np.linspace(r_touch, max(2.0, 3.2 * r0), 400)
ax.plot(rs, force(M1, M2, rs) * 1e9, "C3", lw=2, label="F = G m₁ m₂ / r²")
for k, mk in [(1, "o"), (2, "s"), (3, "^")]:
    ax.plot(k * r0, force(M1, M2, k * r0) * 1e9, mk, color="C3", ms=7, mfc="none" if k > 1 else "C3",
            label=f"r = {k * r0:.2f} m: F/{k * k}")
ax.axvline(r_touch, color="0.6", ls="--", lw=1)
ax.set(xlabel="distance between the centres r (m)", ylabel="force F (nN)", title=f"{M1:g} kg and {M2:g} kg of lead")
ax.legend(fontsize=8)

if t_touch > 0:
    ts = np.linspace(0, t_touch, 300)
    bx.plot(ts / 60, sol.sol(ts)[0], "C4", lw=2)
bx.axhline(r_touch, color="0.6", ls="--", lw=1, label="touching")
bx.set(xlabel="time after letting go (min)", ylabel="distance between the centres (m)", title="alone in empty space")
bx.legend()

hs = np.linspace(0, max(2.0, 1.4 * H), 400)
for i, (name, (m, rp)) in enumerate(PLANETS.items()):
    g0 = G * m / rp**2
    cx.plot(hs, g0 / (1 + hs) ** 2, f"C{i}", lw=2.5 if name == PLANET else 1.2, label=f"{name}: {g0:.2f} m/s² at the surface")
m, rp = PLANETS[PLANET]
g_here = G * m / (rp * (1 + H)) ** 2
cx.plot(H, g_here, "o", color="k", ms=6)
cx.set(xlabel="height above the surface (planet radii)", ylabel="g (m/s²)", yscale="log", title="g = G M / (R + h)²")
cx.legend(fontsize=8)

print(f"force on each sphere: {F:.4e} N")
print(f"accelerations: big sphere {F / M1:.2e} m/s^2, small sphere {F / M2:.2e} m/s^2")
print(f"alone in space they touch after {t_touch / 60:.2f} min, closing at {abs(v_touch) * 1000:.2f} mm/s")
print(f"g on {PLANET} at height {H:g} radii: {g_here:.3f} m/s^2; a 70 kg person weighs {70 * g_here:.1f} N")
plt.show()
