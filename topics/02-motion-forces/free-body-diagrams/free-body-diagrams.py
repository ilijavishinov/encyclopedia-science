"""Weight, normal force and tension: a block on a smooth ramp tied over a pulley to a hanging block.
Writes Newton's second law for each block's free-body diagram, solves the two equations for the
acceleration and the tension, and shows how the forces change with the ramp angle."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
ANGLE = 30.0   # ramp angle in degrees (0 .. 60)
M1 = 4.0       # kg, block on the ramp (0.5 .. 10)
M2 = 3.0       # kg, hanging block (0 .. 10)
ROPE = True    # False: no rope, block 1 slides down on its own
G = 9.81       # m/s^2


def forces(angle_deg, m1=M1, m2=M2, rope=ROPE):
    """Solve the two free-body equations as a linear system for (a, T).
    block 1 along the ramp:  T - m1 g sin(theta) = m1 a      (a > 0: block 1 moves up the ramp)
    block 2 vertically:      m2 g - T            = m2 a"""
    th = np.radians(angle_deg)
    normal = m1 * G * np.cos(th)                 # balances the weight's part across the ramp
    if not rope:
        return -G * np.sin(th), 0.0, normal
    A = np.array([[m1, -1.0], [m2, 1.0]])
    b = np.array([-m1 * G * np.sin(th), m2 * G])
    a, T = np.linalg.solve(A, b)
    return a, T, normal


a, T, N = forces(ANGLE)
angles = np.linspace(0, 60, 121)
table = np.array([forces(x) for x in angles])

fig, (ax, bx) = plt.subplots(1, 2, figsize=(10, 4.2), layout="constrained")
ax.plot(angles, table[:, 2], "C4", lw=2.5, label="normal force N on block 1")
ax.plot(angles, M1 * G * np.sin(np.radians(angles)), "C5", lw=2, ls="--", label="down-slope pull m₁g sinθ")
if ROPE:
    ax.plot(angles, table[:, 1], "C2", lw=2.5, label="tension T")
    ax.axhline(M2 * G, color="C3", lw=1.5, ls=":", label="hanging weight m₂g")
ax.axhline(M1 * G, color="0.6", lw=1.5, ls=":", label="weight m₁g")
ax.axvline(ANGLE, color="k", lw=1, ls="--")
ax.set(xlabel="ramp angle θ (degrees)", ylabel="force (N)", title=f"{M1:g} kg on the ramp, {M2:g} kg hanging")
ax.legend(fontsize=8.5)
bx.plot(angles, table[:, 0], "C0", lw=2.5)
bx.axhline(0, color="0.6", lw=1)
bx.plot(ANGLE, a, "o", color="C0", ms=8)
bx.set(xlabel="ramp angle θ (degrees)", ylabel="acceleration a (m/s²)",
       title="a > 0: hanging block falls; a < 0: block 1 slides down")

print(f"weight W1 = {M1 * G:.2f} N, normal force N = {N:.2f} N, down-slope pull = {M1 * G * np.sin(np.radians(ANGLE)):.2f} N")
if ROPE:
    print(f"tension T = {T:.2f} N, hanging weight W2 = {M2 * G:.2f} N")
way = "block 1 up the ramp" if a > 1e-9 else "block 1 down the ramp" if a < -1e-9 else "balanced"
print(f"acceleration a = {abs(a):.2f} m/s^2 ({way})")
plt.show()
