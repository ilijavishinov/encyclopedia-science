"""Work: force times distance.
Adds up force times distance over many short steps of a box's path, for the pull and for friction, and
checks the sum against W = F d cos(theta); then shows how the work depends on the angle of the pull."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
F = 50.0          # N, size of the pull (0 .. 100)
ANGLE = 30.0      # degrees above the direction of motion (0 .. 180)
D = 4.0           # m, distance moved (1 .. 8)
MASS = 10.0       # kg (2 .. 40)
FLOOR = "smooth"  # "smooth" (no friction) or "rough" (mu_k = 0.3)
MU = 0.3
G = 9.81


def works(angle_deg, rough):
    """Work of the pull and of friction over the distance D, summed over 1000 short steps."""
    th = np.radians(angle_deg)
    force = np.array([F * np.cos(th), F * np.sin(th)])          # the pull as a vector (N)
    normal = max(0.0, MASS * G - force[1])                      # the upward part lightens the load
    friction = np.array([-MU * normal if rough else 0.0, 0.0])  # points against the motion
    steps = np.tile([D / 1000, 0.0], (1000, 1))                 # 1000 short displacements along the floor
    w_pull = np.sum(steps @ force)                              # dot product: F_x dx + F_y dy, step by step
    w_fric = np.sum(steps @ friction)
    return w_pull, w_fric, force, normal


rough = FLOOR == "rough"
w_pull, w_fric, force, normal = works(ANGLE, rough)
angles = np.linspace(0, 180, 181)
table = np.array([works(a, True)[:2] for a in angles])

fig, (ax, bx) = plt.subplots(1, 2, figsize=(10, 4.2), layout="constrained")
ax.fill_between([0, D], 0, force[0], color="C2", alpha=0.3, label=f"pull along the path: {w_pull:.2f} J")
if rough:
    ax.fill_between([0, D], 0, -MU * normal, color="C3", alpha=0.3, label=f"friction: {w_fric:.2f} J")
ax.axhline(0, color="0.6", lw=1)
ax.set(xlabel="position x (m)", ylabel="force along the path (N)", xlim=(0, 8), ylim=(-1.15 * max(F, 10), 1.15 * max(F, 10)),
       title="work = area under the force-distance graph")
ax.legend()
bx.plot(angles, F * D * np.cos(np.radians(angles)), "C2", lw=2.5, label="work by the pull, F d cos θ")
bx.plot(angles, table[:, 0] + table[:, 1], "C4", lw=2, ls="--", label="net work on the rough floor")
bx.plot(ANGLE, w_pull, "o", color="C2", ms=8)
best = angles[np.argmax(table[:, 0] + table[:, 1])]
bx.axvline(best, color="0.6", ls=":")
bx.axhline(0, color="0.6", lw=1)
bx.set(xlabel="angle θ (degrees)", ylabel=f"work over {D:g} m (J)", title=f"best angle on the rough floor: {best:.0f}°")
bx.legend()

print(f"part along the motion = {force[0]:.2f} N, part across = {force[1]:.2f} N")
print(f"work by the pull = {w_pull:.2f} J (F d cos theta = {F * D * np.cos(np.radians(ANGLE)):.2f} J)")
print(f"work by friction = {w_fric:.2f} J, net work = {w_pull + w_fric:.2f} J, normal force = {normal:.2f} N")
plt.show()
