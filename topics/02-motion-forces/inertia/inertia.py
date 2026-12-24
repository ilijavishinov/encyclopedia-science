"""Newton's first law and inertia.
Two pucks of different mass get the same push on the same surface. Afterwards only friction can change their
speed; without friction they glide on for ever. The motion is stepped in time with the net force alone."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
MU = 0.02         # friction coefficient (0 .. 0.3); try 0
MASS_B = 4.0      # mass of puck B in kg (0.5 .. 10); puck A has 1 kg
PUSH = 4.0        # push on each puck in N (1 .. 10)
PUSH_TIME = 0.5   # how long the push lasts in s (0.1 .. 1)
G = 9.81          # m/s^2
DT = 1e-4         # time step in s

t = np.arange(0, 10 + DT / 2, DT)


def slide(mass):
    """Speed and position of a puck, step by step: net force -> change of speed -> change of position."""
    v, x = np.zeros_like(t), np.zeros_like(t)
    limit = MU * mass * G                                  # the most friction can supply
    for i in range(len(t) - 1):
        push = PUSH if t[i] < PUSH_TIME - DT / 2 else 0.0
        if v[i] == 0:
            net = max(0.0, push - limit)                   # at rest: friction cancels up to its limit
        else:
            net = push - limit
        v[i + 1] = max(0.0, v[i] + net / mass * DT)        # friction stops the puck but never reverses it
        x[i + 1] = x[i] + (v[i] + v[i + 1]) / 2 * DT
    return v, x


fig, (ax, bx) = plt.subplots(1, 2, figsize=(10, 4.2), layout="constrained")
mu_axis = np.linspace(0.002, 0.3, 400)
speeds = []
for mass, color, name in [(1.0, "C0", "A"), (MASS_B, "C1", "B")]:
    v, x = slide(mass)
    speeds.append(v[round(PUSH_TIME / DT)])
    ax.plot(t, v, color, lw=2.5, label=f"puck {name}, {mass:g} kg")
    bx.plot(mu_axis, speeds[-1] ** 2 / (2 * mu_axis * G), color, label=f"{name}, from {speeds[-1]:.2f} m/s")
    print(f"puck {name} ({mass:g} kg): {speeds[-1]:.2f} m/s when the push ends; after 10 s at {x[-1]:.2f} m, "
          f"moving at {v[-1]:.2f} m/s")
ax.axvspan(0, PUSH_TIME, color="C3", alpha=0.2, label="push")
ax.set(xlabel="time (s)", ylabel="speed (m/s)", title=f"same push, friction coefficient {MU:g}")
ax.legend()
bx.set(xlabel="friction coefficient", ylabel="slides on for (m)", title="less friction, longer slide, no limit",
       ylim=(0, 1.05 * max(speeds) ** 2 / (2 * 0.01 * G)))
bx.legend()
if speeds[1] > 0:
    print(f"speed ratio A : B = {speeds[0] / speeds[1]:.2f} (mass ratio {MASS_B:g})")
plt.show()
