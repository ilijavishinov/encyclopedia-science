"""Unit conversion and dimensional analysis.
Tests a guessed pendulum formula T = C L^a m^b g^c: checks its dimensions, calibrates C on one reference
pendulum, and compares its predictions with periods simulated from the full equation of motion."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# --- knobs (same as on the page) ---
A = 1.0                       # power of length (-2 .. 2 in steps of 0.5); the right one is 0.5
B = 0.0                       # power of mass (-2 .. 2); the right one is 0
C_POW = 0.0                   # power of gravity (-2 .. 2); the right one is -0.5
LENGTH = 1.0                  # m (0.1 .. 10)
MASS = 1.0                    # kg (0.1 .. 20)
PLANET = "earth"              # "earth" (9.81), "moon" (1.62), "mars" (3.71) or "jupiter" (24.8 m/s^2)
THETA0_DEG = 10.0             # starting angle in degrees (2 .. 160)

G = {"earth": 9.81, "moon": 1.62, "mars": 3.71, "jupiter": 24.8}[PLANET]
LENGTHS = np.array([0.1, 0.2, 0.5, 1, 2, 5, 10])


def period(length, g, theta0):
    """Integrate theta'' = -(g/L) sin(theta) from rest and time the first quarter swing (theta reaches 0)."""
    def rhs(t, y):
        return [y[1], -g / length * np.sin(y[0])]

    def crossing(t, y):
        return y[0]
    crossing.terminal, crossing.direction = True, -1
    t_max = 10 * np.sqrt(length / g)
    sol = solve_ivp(rhs, (0, t_max), [theta0, 0.0], events=crossing, rtol=1e-11, atol=1e-12)
    return 4 * sol.t_events[0][0]


def period_exact(length, g, theta0):
    """Closed form for comparison: T = 2 pi sqrt(L/g) / AGM(1, cos(theta0/2))."""
    a, b = 1.0, np.cos(theta0 / 2)
    for _ in range(30):
        a, b = (a + b) / 2, np.sqrt(a * b)
    return 2 * np.pi * np.sqrt(length / g) / a


theta0 = np.radians(THETA0_DEG)
# dimensions of L^a m^b g^c, with [g] = L T^-2 (+ 0.0 turns -0.0 into 0.0)
dims = {"M": B + 0.0, "L": A + C_POW + 0.0, "T": -2 * C_POW + 0.0}
is_time = dims == {"M": 0, "L": 0, "T": 1}
C = period(1.0, 9.81, theta0) / (1.0**A * 1.0**B * 9.81**C_POW)   # calibrated once: 1 m, 1 kg, Earth


def predict(length, mass, g):
    return C * length**A * mass**B * g**C_POW


t_sim = np.array([period(L, G, theta0) for L in LENGTHS])
fig, ax = plt.subplots(figsize=(6.4, 4.2), layout="constrained")
ls = np.logspace(-1, 1, 100)
ax.loglog(ls, predict(ls, MASS, G), color="C2" if is_time else "C7", lw=2.2,
          label=f"T = {C:.3f} L^{A:g} m^{B:g} g^{C_POW:g}" + (" (a time)" if is_time else " (not a time)"))
ax.loglog(LENGTHS, t_sim, "o", color="C0", ms=7, label=f"simulated, m = {MASS:g} kg, g = {G} m/s²")
ax.loglog([LENGTH], [period(LENGTH, G, theta0)], "o", mfc="none", mec="k", ms=14, label="current length")
ax.set(xlabel="length L (m)", ylabel="period T (s)",
       title=f"dimensions: M^{dims['M']:g} L^{dims['L']:g} T^{dims['T']:g}")
ax.legend(fontsize=8)

ts, tp = period(LENGTH, G, theta0), predict(LENGTH, MASS, G)
print(f"dimensions of the guess: M^{dims['M']:g} L^{dims['L']:g} T^{dims['T']:g} ->",
      "a time" if is_time else "not a time")
print(f"calibrated number C = {C:.3f} (2 pi = {2 * np.pi:.3f})")
print(f"simulated period {ts:.3f} s (closed form {period_exact(LENGTH, G, theta0):.3f} s)")
print(f"predicted period {tp:.4g} s; prediction / simulation = {tp / ts:.3f}")
plt.show()
