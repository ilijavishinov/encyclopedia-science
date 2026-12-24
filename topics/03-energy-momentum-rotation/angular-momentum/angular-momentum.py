"""Angular momentum and its conservation.
A spinning skater pulls in her arms and stretches them out again. Her angular momentum changes only through a torque from
outside; her spin and her energy follow from it."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
SPIN = 1.0          # spin at the start, arms out, in turns per second (0.5 .. 2)
HAND_WEIGHT = 0.0   # weight in each hand in kg (0 .. 5)
TORQUE = 0.0        # torque from outside in N m (-1.5 .. 1.5)

I_BODY = 0.6        # head, trunk and legs in kg m^2
M_ARM = 3.0         # mass of one arm in kg, treated as one point
R_OUT, R_IN = 0.55, 0.15    # distance of the arms from the axis in m
ARM_SPEED = 0.4     # m/s
T_MAX, DT = 10.0, 0.005


def inertia(r):
    return I_BODY + 2 * (M_ARM + HAND_WEIGHT) * r**2


steps = round(T_MAX / DT)
r, ang_mom, work = R_OUT, inertia(R_OUT) * 2 * np.pi * SPIN, 0.0
rows = []
for k in range(steps + 1):
    t = k * DT
    omega = ang_mom / inertia(r)
    rows.append([t, inertia(r), omega, ang_mom, 0.5 * inertia(r) * omega**2, work])
    target = R_IN if 2 <= t < 6.5 else R_OUT            # arms in at 2 s, out again at 6.5 s
    dr = np.clip(target - r, -ARM_SPEED * DT, ARM_SPEED * DT)
    middle = r + dr / 2
    pull = 2 * (M_ARM + HAND_WEIGHT) * (ang_mom / inertia(middle)) ** 2 * middle   # both arms, m omega^2 r
    work += -pull * dr                                  # moving in (dr < 0) costs work
    r += dr
    ang_mom = max(0.0, ang_mom + TORQUE * DT)           # only a torque from outside changes L
t, i, omega, big_l, energy, work = np.array(rows).T

fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.5, 4), layout="constrained")
ax.plot(t, i / i[0], label="moment of inertia I")
ax.plot(t, omega / omega[0], lw=5, alpha=0.7, label="angular velocity ω")
ax.plot(t, big_l / big_l[0], "--", lw=3, label="angular momentum L")
ax.plot(t, energy / energy[0], "C6:", lw=2, label="energy ½Iω²")
ax.set(xlabel="time (s)", ylabel="multiple of the start", title="Pulling the arms in and out")
ax.legend(fontsize=8)
bx.plot(t, energy - energy[0], "C6", lw=5, alpha=0.5, label="change of the energy")
bx.plot(t, work, "k--", label="work done by the arms")
bx.set(xlabel="time (s)", ylabel="energy (J)", title="Where the extra energy comes from")
bx.legend(fontsize=8)

for name, k in [("start", 0), ("t = 5 s", round(5 / DT)), ("end", steps)]:
    print(f"{name:8s} I = {i[k]:.3f} kg m^2,  spin {omega[k] / (2 * np.pi):.2f} turns/s,  L = {big_l[k]:.2f} kg m^2/s,  "
          f"energy {energy[k]:.1f} J,  work of the arms {abs(work[k]) if abs(work[k]) < 0.05 else work[k]:.1f} J")
plt.show()
