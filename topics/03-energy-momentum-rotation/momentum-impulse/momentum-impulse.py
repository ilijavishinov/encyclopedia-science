"""Momentum and impulse.
An egg lands on a springy surface. The motion is stepped in time from the contact force alone; the area under the
force-time curve (the impulse) comes out equal to the change of momentum, whatever the stiffness."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
SPEED = 4.0         # impact speed in m/s (0.4 .. 8)
STIFFNESS = 1000.0  # stiffness of the surface in N/m (100 = very soft .. 200000 = bare floor)
BOUNCE = 0.0        # the egg leaves at this fraction of its speed (0 .. 0.9)
MASS = 0.06         # mass of the egg in kg (0.04 .. 0.08)
CRACK = 40.0        # N, typical force that cracks a hen's egg


def land(k, steps=20000):
    """Velocity Verlet: F = k x while squeezing; a stiffer spring k / BOUNCE^2 on the way back."""
    quarter = np.pi / 2 * np.sqrt(MASS / k)      # time to stop
    dt = quarter * (1 + BOUNCE) * 1.01 / steps
    x, v, x_max, squeezing = 0.0, SPEED, 0.0, True

    def push(x):
        if squeezing:
            return k * x
        if BOUNCE == 0:
            return 0.0                           # the cushion is crushed and stays so
        return max(0.0, k * x_max - k / BOUNCE**2 * (x_max - x))

    F = push(x)
    t, force, speed = [0.0], [F], [v]
    for i in range(steps):
        x += v * dt - F / MASS * dt**2 / 2
        if squeezing and v - F / MASS * dt <= 0:
            squeezing, x_max = False, x
            if BOUNCE == 0:
                v = 0.0
        F_new = push(x)
        if v != 0:
            v -= (F + F_new) / 2 / MASS * dt
        F = F_new
        t.append((i + 1) * dt)
        force.append(F)
        speed.append(v)
        if not squeezing and F == 0:
            break
    return np.array(t), np.array(force), np.array(speed), x_max


fig, (ax, bx) = plt.subplots(1, 2, figsize=(10, 4.2), layout="constrained")
for factor, style, name in [(0.25, "C2--", "4 times softer"), (4, "C6--", "4 times harder"), (1, "C1", "this surface")]:
    t, F, v, squeeze = land(factor * STIFFNESS)
    ax.plot(t * 1000, F, style, lw=2.8 if factor == 1 else 1.6, label=name)
ax.fill_between(t * 1000, F, color="C1", alpha=0.3)
ax.axhline(CRACK, color="C3", ls=":", label="egg cracks")
ax.set(xlabel="time since contact (ms)", ylabel="force on the egg (N)", title="same area, different peaks")
ax.legend()
k_axis = np.logspace(2, 5.3, 100)
bx.loglog(k_axis / 1000, SPEED * np.sqrt(k_axis * MASS), "C1", lw=2.5, label="peak force, v √(k m)")
bx.loglog(STIFFNESS / 1000, F.max(), "C1o", ms=9)
bx.axhline(CRACK, color="C3", ls=":", label="egg cracks")
bx.set(xlabel="stiffness k (kN/m)", ylabel="peak force (N)", title=f"landing at {SPEED:g} m/s")
bx.legend()

impulse = np.sum((F[1:] + F[:-1]) / 2 * np.diff(t))
print(f"momentum before = {MASS * SPEED:.3f} kg m/s")
print(f"impulse (area) = {impulse:.3f} N s; change of momentum = {MASS * (SPEED - v[-1]):.3f} kg m/s")
print(f"peak force = {F.max():.1f} N; contact time = {t[-1] * 1000:.2f} ms; squeezed by {squeeze * 1000:.1f} mm")
print("the egg", "cracks" if F.max() > CRACK else "survives")
plt.show()
