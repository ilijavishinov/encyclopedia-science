"""Reflection and standing waves.
One end of a rope is shaken by 0.5 cm; the damped wave equation is stepped (leapfrog scheme)
until the swing is steady. We find the nodes and compare the largest swing with the exact formula."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
F_HAND = 6.0     # frequency of the hand in Hz (0.5 .. 10)
LENGTH = 2.5     # length of the rope in m (1.5 .. 5)
TENSION = 10.0   # tension in N (2.5 .. 22.5)
END = "fix"      # far end: "fix" = tied to a post, "free" = loose ring on a pole

MU, GAMMA, HAND, N = 0.1, 0.5, 0.005, 200    # kg/m, damping (1/s), movement of the hand (m), pieces
T_RUN = 14.0                                 # simulated time (s)
V = np.sqrt(TENSION / MU)                    # wave speed (m/s)
x = np.linspace(0, LENGTH, N + 1)
DT = 0.8 * (LENGTH / N) / V


def shake(f):
    """Largest displacement of every point in the last cycle of T_RUN seconds, and the final shape."""
    old, now, reach, g = np.zeros(N + 1), np.zeros(N + 1), np.zeros(N + 1), GAMMA * DT
    steps = int(round(T_RUN / DT))
    for n in range(1, steps + 1):
        new = np.zeros(N + 1)
        bend = now[2:] - 2 * now[1:-1] + now[:-2]
        new[1:-1] = (2 * now[1:-1] - (1 - g) * old[1:-1] + 0.64 * bend) / (1 + g)
        if END == "free":
            new[-1] = (2 * now[-1] - (1 - g) * old[-1] + 2 * 0.64 * (now[-2] - now[-1])) / (1 + g)
        new[0] = HAND * np.sin(2 * np.pi * f * n * DT)
        old, now = now, new
        if (steps - n) * DT < 1 / f:
            reach = np.maximum(reach, np.abs(now))
    return reach, now


def exact_max(f):
    """Largest steady swing (m): waves of complex wave number k, reflected at the far end."""
    w = 2 * np.pi * f
    k = np.sqrt(w**2 - 2j * GAMMA * w) / V
    shape = np.sin if END == "fix" else np.cos
    return HAND * np.max(np.abs(shape(k * (LENGTH - x)))) / abs(shape(k * LENGTH))


f1 = V / (2 * LENGTH) if END == "fix" else V / (4 * LENGTH)
multiples = [n for n in range(1, 60, 1 if END == "fix" else 2) if n * f1 <= 10]
reach, rope = shake(F_HAND)
top = reach.max()
inner = np.arange(4, N - 3)
low = [i for i in inner if reach[i] <= reach[i - 1] and reach[i] < reach[i + 1] and reach[i] < 0.4 * top]
nodes = np.array([x[i] + 0.5 * x[1] * (reach[i - 1] - reach[i + 1]) /    # bottom of a parabola
                  (reach[i - 1] - 2 * reach[i] + reach[i + 1]) for i in low])   # through three neighbours
tests = sorted({round(m * f1, 2) for m in multiples[:3]} | {round((m + 0.5) * f1, 2) for m in multiples[:3]})
tests = [f for f in tests if 0.5 <= f <= 10]

fig, (ax, bx) = plt.subplots(2, 1, figsize=(7.5, 5.8), layout="constrained")
ax.fill_between(x, -reach * 100, reach * 100, color="C0", alpha=0.18, label="reach in the last cycle")
ax.plot(x, rope * 100, "C0", lw=2.4, label=f"rope at {T_RUN:g} s")
ax.plot(nodes, 0 * nodes, "o", color="C3", label="nodes")
ax.set(xlabel="position along the rope x (m)", ylabel="displacement (cm)",
       title=f"{F_HAND:g} Hz, {LENGTH:g} m, {TENSION:g} N, far end {'fixed' if END == 'fix' else 'loose'}")
ax.legend(loc="upper right", fontsize=8)
fs = np.linspace(0.3, 10, 1200)
bx.plot(fs, [exact_max(f) * 100 for f in fs], "C0", label="formula")
bx.plot(tests, [shake(f)[0].max() * 100 for f in tests], "o", color="C1", label="simulation")
for m in multiples:
    bx.axvline(m * f1, color="0.6", ls=":", lw=1)
bx.set(xlabel="frequency of the hand (Hz)", ylabel="largest swing (cm)")
bx.legend(loc="upper right", fontsize=8)

print(f"wave speed: {V:.2f} m/s, lowest harmonic: {f1:.3f} Hz")
print("harmonics up to 10 Hz: " + ", ".join(f"{m * f1:.2f}" for m in multiples))
print(f"at {F_HAND:g} Hz: wavelength {V / F_HAND:.2f} m, largest swing {top * 100:.2f} cm "
      f"(formula {exact_max(F_HAND) * 100:.2f} cm)")
print("nodes inside the rope at: " + (", ".join(f"{q:.2f}" for q in nodes) + " m" if len(nodes) else "none"))
plt.show()
