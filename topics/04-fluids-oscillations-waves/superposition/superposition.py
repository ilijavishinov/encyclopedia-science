"""Superposition and interference.
A rope is given the shape and speed of two waves at once; then the wave equation is stepped (leapfrog scheme).
The computed rope is compared with the plain sum of the two waves, each as if it were alone."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
MODE = "pulse"   # "pulse" = two pulses head-on; long waves: "same" direction or "opp" (head-on)
A1 = 0.10        # amplitude of wave 1 in m (0 .. 0.1)
A2 = 0.05        # amplitude of wave 2 in m (-0.1 .. 0.1; minus = downwards)
PHASE = 0.0      # phase of wave 2 in degrees, long waves only (0 .. 360)
LAMBDA2 = 2.0    # wavelength of wave 2 in m, long waves only (1.5 .. 4); wave 1 has 2 m

MU, TENSION, LENGTH, DX, DT = 0.1, 10.0, 12.0, 0.0125, 0.001   # kg/m, N, m, m, s
V = np.sqrt(TENSION / MU)                                      # wave speed (m/s)
x = np.arange(int(round(LENGTH / DX)) + 1) * DX
T_END = 0.6 if MODE == "pulse" else 2.6
X_MARK = 6.0                                                   # marked point (m)


def wave1(x, t):
    """Wave 1 alone (it runs to the right)."""
    if MODE == "pulse":
        return A1 * np.exp(-((x - 3 - V * t) / 0.5) ** 2)
    return A1 * np.sin(2 * np.pi / 2.0 * (x - V * t))


def wave2(x, t):
    """Wave 2 alone."""
    if MODE == "pulse":
        return A2 * np.exp(-((x - 9 + V * t) / 0.5) ** 2)
    direction = 1 if MODE == "same" else -1
    return A2 * np.sin(2 * np.pi / LAMBDA2 * (x - direction * V * t) - np.radians(PHASE))


def energies(y, y1, y2):
    """Energy of motion and of stretch (J) from the last three states of the rope."""
    speed = (3 * y - 4 * y1 + y2) / (2 * DT)
    slope = (y[2:] - y[:-2]) / (2 * DX)
    return 0.5 * MU * np.sum(speed[1:-1] ** 2) * DX, 0.5 * TENSION * np.sum(slope**2) * DX


C2 = (V * DT / DX) ** 2                                        # squared Courant number (must stay below 1)
before, now = wave1(x, -DT) + wave2(x, -DT), wave1(x, 0) + wave2(x, 0)
i_mark = int(round(X_MARK / DX))
times, mark, worst, shots = [0.0], [now[i_mark]], 0.0, {}
snaps = [0.0, 0.3, 0.6] if MODE == "pulse" else [0.0, 0.2, 0.6]
for n in range(int(round(T_END / DT)) + 1):
    t = n * DT
    total = wave1(x, t) + wave2(x, t)
    worst = max(worst, np.abs(now - total).max())
    for s in snaps:
        if abs(t - s) < DT / 2:
            shots[s] = (now.copy(), energies(now, before, older) if n else None)
    times.append(t)
    mark.append(now[i_mark])
    after = np.empty_like(now)
    after[1:-1] = 2 * now[1:-1] - before[1:-1] + C2 * (now[2:] - 2 * now[1:-1] + now[:-2])
    for end in (0, -1):                                        # the rope carries on beyond both ends
        after[end] = wave1(x[end], t + DT) + wave2(x[end], t + DT)
    older, before, now = before, now, after

fig, axes = plt.subplots(4, 1, figsize=(7.5, 7.5), layout="constrained")
for ax, s in zip(axes, snaps):
    ax.plot(x, shots[s][0] * 100, "C0", lw=2.6, label="rope (computed)")
    ax.plot(x, wave1(x, s) * 100, "C1--", lw=1.2, label="wave 1 alone")
    ax.plot(x, wave2(x, s) * 100, "C2--", lw=1.2, label="wave 2 alone")
    ax.set(ylim=(-22, 22), ylabel="rope (cm)", title=f"t = {s:.1f} s")
axes[0].legend(loc="lower right", fontsize=8, ncols=3)
axes[2].set_xlabel("position along the rope x (m)")
axes[3].plot(times, np.array(mark) * 100, "C3", lw=2)
axes[3].set(ylim=(-22, 22), xlabel="time t (s)", ylabel="point at 6 m (cm)")

print(f"largest difference between the rope and the sum: {worst * 1000:.2f} mm")
if MODE == "pulse":
    y, (kinetic, stretch) = shots[0.3]
    print(f"at 0.30 s the rope at 6 m stands at {y[i_mark] * 100:.2f} cm")
    print(f"energy of motion {kinetic * 1000:.0f} mJ, of stretch {stretch * 1000:.0f} mJ, "
          f"together {(kinetic + stretch) * 1000:.0f} mJ")
elif MODE == "same" and LAMBDA2 == 2.0:
    size = np.sqrt(max(0.0, A1**2 + A2**2 + 2 * A1 * A2 * np.cos(np.radians(PHASE))))
    print(f"amplitude of the sum: formula {size * 100:.2f} cm, "
          f"computed rope {np.abs(now).max() * 100:.2f} cm")
elif MODE == "same":
    print(f"beats: {abs(V / 2.0 - V / LAMBDA2):.2f} per second")
print(f"largest swing at 6 m: {np.abs(mark).max() * 100:.2f} cm")
plt.show()
