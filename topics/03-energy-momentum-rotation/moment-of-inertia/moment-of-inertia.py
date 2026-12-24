"""Moment of inertia and rotational dynamics.
Adds up m r^2 for a hoop, a disc and a ball, races them down a ramp, and spins up a rod with two sliding weights."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
ANGLE = 10.0        # angle of the ramp in degrees (2 .. 20)
MASS = 1.0          # mass of the rolling objects in kg (0.5 .. 10): try it, the times do not change
RADIUS = 0.1        # their radius in m (0.05 .. 0.2): the times do not change either
TORQUE = 1.0        # torque on the rod in N m (0.2 .. 2)
WEIGHT = 1.0        # each sliding weight in kg (0 .. 3)
DISTANCE = 0.5      # distance of the weights from the axis in m (0.05 .. 0.6)

G = 9.81
RAMP = 2.0                          # length of the ramp in m
ROD_LENGTH, ROD_MASS = 1.2, 1.0     # the rod turns about its middle
T_ROD = 4.0


def sum_m_r2(shape, n=20_000):
    """Cut the object into n thin shells around the axis and add up mass times distance squared."""
    r = (np.arange(n) + 0.5) / n * RADIUS                    # distance of each shell from the axis
    if shape == "hoop":
        weight = np.where(np.arange(n) == n - 1, 1.0, 0.0)   # everything at the rim
    elif shape == "disc":
        weight = r                                           # circumference of the shell
    else:
        weight = r * np.sqrt(RADIUS**2 - r**2)               # ball: circumference times height of the shell
    piece = MASS * weight / weight.sum()
    return np.sum(piece * r**2)


fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.5, 4.2), layout="constrained")
t = np.linspace(0, 1, 200)
for i, shape in enumerate(["hoop", "disc", "ball"]):
    inertia = sum_m_r2(shape)
    c = inertia / (MASS * RADIUS**2)
    a = G * np.sin(np.radians(ANGLE)) / (1 + c)
    finish = np.sqrt(2 * RAMP / a)
    ax.plot(t * finish, 0.5 * a * (t * finish) ** 2, f"C{i}", label=f"{shape}: I = {c:.2f} m R²")
    ax.plot(finish, RAMP, "o", color=f"C{i}")
    print(f"{shape:5s} I = {inertia:.5f} kg m^2 = {c:.3f} m R^2,  a = {a:.3f} m/s^2,  time {finish:.3f} s,  "
          f"speed {a * finish:.3f} m/s,  share of energy in the spin {c / (1 + c):.1%}")
ax.set(xlabel="time (s)", ylabel="distance rolled (m)", title=f"Race down a {ANGLE:g}° ramp")
ax.legend()

i_rod = ROD_MASS * ROD_LENGTH**2 / 12
time = np.array([0, T_ROD])
for r, style in [(0.25, "0.6"), (0.6, "0.6"), (DISTANCE, "C1")]:
    alpha = TORQUE / (i_rod + 2 * WEIGHT * r**2)
    main = style == "C1"
    bx.plot(time, alpha * time, style, ls="-" if main else "--", lw=2.5 if main else 1.3, label=f"weights at {r:g} m")
bx.set(xlabel="time (s)", ylabel="angular velocity (rad/s)", title=f"Rod under a steady {TORQUE:g} N m")
bx.legend()

i_total = i_rod + 2 * WEIGHT * DISTANCE**2
print(f"rod: I = {i_rod:.3f} (rod) + {2 * WEIGHT * DISTANCE**2:.3f} (weights) = {i_total:.3f} kg m^2")
print(f"rod: alpha = {TORQUE / i_total:.3f} rad/s^2, after {T_ROD:g} s omega = {TORQUE / i_total * T_ROD:.2f} rad/s")
plt.show()
