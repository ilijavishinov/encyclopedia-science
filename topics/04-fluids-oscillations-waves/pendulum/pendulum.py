"""The pendulum.
Follows a swinging bob with the exact equation (sin of the angle), measures its period and compares it with the
small-angle formula and with the exact theory."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
ANGLE = 60.0        # release angle in degrees (2 .. 175)
LENGTH = 1.0        # length in m (0.1 .. 5)
GRAVITY = 9.81      # m/s^2: Earth 9.81, Moon 1.62, Mars 3.73, Jupiter 25.92
MASS = 1.0          # mass of the bob in kg (0.1 .. 5): changes the energy, not the period

STEPS = 2000        # time steps per small-swing period
SWINGS = 5


def period_small():
    return 2 * np.pi * np.sqrt(LENGTH / GRAVITY)


def swing(angle_deg):
    """Velocity Verlet for theta'' = -(g / l) sin(theta), released from rest."""
    dt = period_small() / STEPS
    n = STEPS * SWINGS
    theta, omega = np.empty(n + 1), np.empty(n + 1)
    theta[0], omega[0] = np.radians(angle_deg), 0.0
    acc = -GRAVITY / LENGTH * np.sin(theta[0])
    for i in range(n):
        half = omega[i] + acc * dt / 2
        theta[i + 1] = theta[i] + half * dt
        acc = -GRAVITY / LENGTH * np.sin(theta[i + 1])
        omega[i + 1] = half + acc * dt / 2
    return dt * np.arange(n + 1), theta, omega


def measured_period(t, theta):
    """Time between the first two passages through the lowest point in the same direction."""
    k = np.flatnonzero((theta[:-1] > 0) & (theta[1:] <= 0))[:2]
    crossing = t[k] + (t[1] - t[0]) * theta[k] / (theta[k] - theta[k + 1])
    return crossing[1] - crossing[0]


def exact_ratio(angle_deg):
    """T / T0 from the elliptic integral, by the arithmetic-geometric mean."""
    a, b = np.ones_like(angle_deg, dtype=float), np.cos(np.radians(angle_deg) / 2)
    for _ in range(12):
        a, b = (a + b) / 2, np.sqrt(a * b)
    return 1 / a


t, theta, omega = swing(ANGLE)
t0, period = period_small(), measured_period(t, theta)
energy = MASS * (0.5 * (LENGTH * omega) ** 2 + GRAVITY * LENGTH * (1 - np.cos(theta)))

fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.5, 3.9), layout="constrained")
ax.plot(t, ANGLE * np.cos(2 * np.pi * t / t0), "C0--", label="small-angle formula")
ax.plot(t, np.degrees(theta), "C1", lw=2.2, label="real pendulum")
ax.set(xlabel="time (s)", ylabel="angle (degrees)", title="The real swing falls behind", ylim=(-1.15 * ANGLE, 1.45 * ANGLE))
ax.legend(loc="upper right", ncols=2)
angles = np.linspace(0, 176, 300)
bx.plot(angles, exact_ratio(angles), "k", label="exact theory")
bx.axhline(1, color="C0", ls="--", label="small-angle formula")
bx.plot(ANGLE, period / t0, "o", color="C1", ms=9, label="measured on this run")
bx.set(xlabel="release angle (degrees)", ylabel="period / small-swing period", title="Big swings run slow")
bx.legend()

print(f"small-swing formula  T0 = {t0:.3f} s")
print(f"measured period      T  = {period:.3f} s, longer by {period / t0 - 1:.2%}")
print(f"exact theory         T  = {t0 * exact_ratio(ANGLE):.3f} s")
print(f"top speed {np.abs(omega).max() * LENGTH:.2f} m/s, energy {energy[0]:.3f} J, "
      f"drift {np.abs(energy / energy[0] - 1).max():.1e}")
plt.show()
