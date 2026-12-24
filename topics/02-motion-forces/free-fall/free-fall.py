"""Free fall.
Drops two objects from rest with SciPy's ODE solver, with or without quadratic air drag, and compares
the result with the exact formulas: without air both fall together, with air the light one lags."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# --- knobs (same as on the page) ---
PAIR = "apollo"    # "apollo" (hammer and feather), "balls" (bowling and tennis ball), "steel" (10 kg and 1 kg)
WHERE = "earth"    # "earth" (9.81 m/s^2), "moon" (1.62, no air) or "mars" (3.73, thin air)
AIR = False        # drag on or off
H = 10.0           # drop height in m (0.5 .. 50)

G = {"earth": 9.81, "moon": 1.62, "mars": 3.73}[WHERE]
RHO = {"earth": 1.225, "moon": 0.0, "mars": 0.016}[WHERE] if AIR else 0.0   # air density, kg/m^3


def ball(name, m, d, cd):
    return name, m, cd * np.pi * d**2 / 4          # name, mass (kg), drag area Cd*A (m^2)


PAIRS = {"apollo": [("hammer", 1.32, 0.01), ("feather", 0.001, 0.025)],
         "balls": [ball("bowling ball", 7.0, 0.218, 0.47), ball("tennis ball", 0.057, 0.067, 0.55)],
         "steel": [ball("10 kg steel ball", 10, 0.1345, 0.47), ball("1 kg steel ball", 1, 0.0624, 0.47)]}[PAIR]


def drop(m, cda):
    """Integrate y'' = -g + (rho Cd A / 2m) v^2 (drag points up while falling) until y = 0."""
    k = RHO * cda / (2 * m)

    def rhs(t, s):
        y, v = s                       # height (m), vertical velocity (m/s, negative = down)
        return [v, -G + k * v * v]

    def ground(t, s):
        return s[0]
    ground.terminal, ground.direction = True, -1
    return solve_ivp(rhs, (0, 1e4), [H, 0.0], events=ground, max_step=0.01, rtol=1e-10, atol=1e-10,
                     dense_output=True)


t_vac = np.sqrt(2 * H / G)
fig, (ax, bx) = plt.subplots(1, 2, figsize=(10, 4.5), layout="constrained")
for i, (name, m, cda) in enumerate(PAIRS):
    sol = drop(m, cda)
    T = sol.t_events[0][0]
    ts = np.linspace(0, T, 300)
    y, v = sol.sol(ts)
    ax.plot(ts, y, f"C{i}", lw=2.5, label=name)
    strobe = np.arange(0, T, t_vac / 10)            # strobe images every tenth of the airless fall time
    ax.plot(strobe, sol.sol(strobe)[0], "o", color=f"C{i}", ms=3.5)
    bx.plot(ts, -v, f"C{i}", lw=2.5, label=name)
    vt = np.sqrt(2 * m * G / (RHO * cda)) if RHO > 0 else np.inf
    print(f"{name}: falls {H:g} m in {T:.2f} s, hits at {-v[-1]:.2f} m/s"
          + (f", terminal speed {vt:.2f} m/s" if np.isfinite(vt) else ""))
tv = np.linspace(0, t_vac, 50)
ax.plot(tv, H - 0.5 * G * tv**2, "k--", lw=1, label="no air: h - g t²/2")
bx.plot(tv, G * tv, "k--", lw=1, label="no air: v = g t")
ax.set(xlabel="time t (s)", ylabel="height above the ground (m)", ylim=(0, H * 1.05),
       title=f"{WHERE}, air {'on' if RHO > 0 else 'off'}")
bx.set(xlabel="time t (s)", ylabel="speed (m/s)")
ax.legend(); bx.legend()

print(f"airless fall time sqrt(2h/g) = {t_vac:.2f} s, impact speed sqrt(2gh) = {np.sqrt(2 * G * H):.2f} m/s")
d = np.diff(0.5 * G * np.arange(5)**2)
print("distances in equal time steps (no air), relative to the first:", np.round(d / d[0], 3))
plt.show()
