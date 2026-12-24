"""Uniform circular motion and centripetal force.
A car tries to follow a circular bend; tyre friction must supply the pull m v^2 / r towards the centre.
If it cannot, the car drifts wide. The path is stepped with RK4 from the sideways acceleration alone."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
RADIUS = 50.0    # radius of the bend in m (10 .. 200)
SPEED = 15.0     # speed in m/s (2 .. 40); try 25
MU = 0.7         # friction coefficient of the tyres (0.05 .. 1.2)
MASS = 1200.0    # mass of the car in kg (800 .. 3000)
BLACK_ICE = False  # True: no grip at all after a quarter turn
G = 9.81         # m/s^2

needed = SPEED**2 / RADIUS              # acceleration the lane asks for
available = MU * G                      # the most that friction can give
v_max = np.sqrt(MU * G * RADIUS)
lap = 2 * np.pi * RADIUS / SPEED


def rate(t, state):
    """x, y, vx, vy: friction pushes at right angles to the velocity, to the left."""
    _, _, vx, vy = state
    a = 0.0 if BLACK_ICE and t >= lap / 4 else min(needed, available)
    speed = np.hypot(vx, vy)
    return np.array([vx, vy, -a * vy / speed, a * vx / speed])


steps = 2000
dt = lap / steps
state = np.array([0.0, -RADIUS, SPEED, 0.0])
path = [state]
for i in range(steps):                  # classic fourth-order Runge-Kutta
    t = i * dt
    k1 = rate(t, state)
    k2 = rate(t + dt / 2, state + dt / 2 * k1)
    k3 = rate(t + dt / 2, state + dt / 2 * k2)
    k4 = rate(t + dt, state + dt * k3)
    state = state + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    path.append(state)
    if max(abs(state[0]), abs(state[1])) > 1.75 * RADIUS:
        break
path = np.array(path)

fig, (ax, bx) = plt.subplots(1, 2, figsize=(10, 4.4), layout="constrained")
angle = np.linspace(0, 2 * np.pi, 200)
ax.plot(RADIUS * np.cos(angle), RADIUS * np.sin(angle), "0.6", lw=6, alpha=0.5, label="lane")
ax.plot(path[:, 0], path[:, 1], "C1", lw=2.5, label="path of the car")
ax.set(xlabel="x (m)", ylabel="y (m)", aspect="equal", title=f"{SPEED:g} m/s on a {RADIUS:g} m bend, μ = {MU:g}")
ax.legend(loc="center")
v = np.linspace(0, 1.3 * max(v_max, SPEED), 200)
bx.plot(v, MASS * v**2 / RADIUS / 1000, "C3", lw=2.5, label="pull needed, mv²/r")
bx.axhline(MASS * available / 1000, color="C2", ls="--", label="most the friction can give, μmg")
bx.plot(SPEED, MASS * needed / 1000, "C3o", ms=9)
bx.set(xlabel="speed (m/s)", ylabel="force (kN)", title=f"highest speed {v_max:.2f} m/s")
bx.legend()

end_speed = np.hypot(*path[-1, 2:])
print(f"acceleration needed = {needed:.2f} m/s^2; pull needed = {MASS * needed / 1000:.2f} kN; "
      f"friction can give {MASS * available / 1000:.2f} kN")
print(f"highest speed = {v_max:.2f} m/s; one lap takes {lap:.1f} s")
print(f"largest distance from the centre = {np.hypot(path[:, 0], path[:, 1]).max():.1f} m; "
      f"speed at the end = {end_speed:.2f} m/s")
plt.show()
