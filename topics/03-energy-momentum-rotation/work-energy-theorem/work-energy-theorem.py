"""Kinetic energy and the work-energy theorem.
A force pushes a cart along a track. The motion comes from Newton's second law, the work from force times distance;
the work turns out to equal the change of kinetic energy at every point of the way."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
MASS = 20.0         # mass of the cart in kg (5 .. 100)
FORCE = 40.0        # force in N, negative = against the motion (-100 .. 100)
DISTANCE = 5.0      # distance in m (1 .. 20)
START_SPEED = 0.0   # speed at the start in m/s (0 .. 8)
SHAPE = "constant"  # constant, fade (to zero, like a spring), half (forwards, then equally hard backwards)
STEPS = 20000


def force(x):
    if SHAPE == "fade":
        return FORCE * max(0.0, 1 - x / DISTANCE)
    if SHAPE == "half":
        return FORCE if x < DISTANCE / 2 else -FORCE
    return FORCE


top_speed = np.sqrt(START_SPEED**2 + 2 * abs(FORCE) * DISTANCE / MASS)
dt = 4 * DISTANCE / max(top_speed, 1e-9) / STEPS
x, v, work = 0.0, START_SPEED, 0.0
xs, vs, works = [x], [v], [work]
while x < DISTANCE and (v > 0 or force(x) > 0):
    middle = x + v * dt / 2                       # midpoint method: use the force half a step ahead
    a = force(middle) / MASS
    dx = v * dt + a * dt**2 / 2
    if v + a * dt < 0:                            # the cart comes to rest within this step
        dx, v = -v**2 / (2 * a), 0.0
    else:
        v += a * dt
    if x + dx > DISTANCE:                         # shorten the last step to end exactly at the finish
        share = (DISTANCE - x) / dx
        v -= a * dt * (1 - share)
        dx *= share
    work += force(middle) * dx                    # force times distance, added up
    x += dx
    xs.append(x)
    vs.append(v)
    works.append(work)
    if v == 0:
        break
xs, vs, works = np.array(xs), np.array(vs), np.array(works)
kinetic = MASS * vs**2 / 2

fig, (ax, bx) = plt.subplots(1, 2, figsize=(10, 4.2), layout="constrained")
f = np.array([force(min(u, DISTANCE * 0.999999)) for u in xs])
ax.plot(xs, f, "k", lw=2.2, label="force along the way")
ax.fill_between(xs, f, 0, where=f >= 0, color="C0", alpha=0.35, label="work put in")
ax.fill_between(xs, f, 0, where=f < 0, color="C3", alpha=0.35, label="work taken out")
ax.set(xlabel="distance (m)", ylabel="force (N)", title=f"area = {works[-1]:.1f} J")
ax.legend(loc="lower center")
bx.plot(xs, kinetic, "C1", lw=5, label="½mv² from the speed")
bx.plot(xs, kinetic[0] + works, "k--", lw=1.6, label="start energy + work")
bx.set(xlabel="distance (m)", ylabel="energy (J)", title=f"speed at the end: {vs[-1]:.2f} m/s")
bx.legend()

print(f"work done = {works[-1]:.1f} J over {xs[-1]:.2f} m")
print(f"kinetic energy: {kinetic[0]:.1f} J -> {kinetic[-1]:.1f} J, change {kinetic[-1] - kinetic[0]:.1f} J")
print(f"speed at the end = {vs[-1]:.2f} m/s")
print(f"largest gap between the two curves = {np.abs(kinetic - kinetic[0] - works).max():.2g} J")
plt.show()
