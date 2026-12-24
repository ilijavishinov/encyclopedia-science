"""Springs and elastic potential energy.
A stretched spring launches a block. The motion is stepped with velocity Verlet, and the speed it gives
is compared with the one from energy conservation, x * sqrt(k / m)."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
K = 200.0            # spring constant of each spring in N/m (50 .. 500)
STRETCH = 0.10       # how far the spring is pulled back, in m (0.01 .. 0.20)
MASS = 0.5           # mass of the block in kg (0.1 .. 2)
ARRANGEMENT = "one"  # "one", "side by side" or "end to end" (two equal springs)

N = 2000             # time steps while the spring pulls


def combined(k, arrangement):
    """Spring constant of one spring, or of two equal ones together."""
    return {"one": k, "side by side": k + k, "end to end": 1 / (1 / k + 1 / k)}[arrangement]


def launch(k, x0, m):
    """Release at stretch x0; return times, stretches and speeds until the spring is at its natural length."""
    h = np.pi / 2 * np.sqrt(m / k) / N
    p, v, t = -x0, 0.0, 0.0                 # p: position, 0 = natural length
    rows = [(t, -p, v)]
    while p < 0:
        a = -k * p / m
        p += v * h + 0.5 * a * h * h
        a_new = -k * p / m if p < 0 else 0.0
        v += 0.5 * (a + a_new) * h
        t += h
        rows.append((t, max(0.0, -p), v))
    return np.array(rows).T


k = combined(K, ARRANGEMENT)
t, x, v = launch(k, STRETCH, MASS)
stored, kinetic = 0.5 * k * x**2, 0.5 * MASS * v**2
e0 = 0.5 * k * STRETCH**2

fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.5, 4.2), layout="constrained")
xs = np.linspace(0, 0.20, 100)
ax.plot(100 * xs, k * xs, "C0", lw=2.5, label="force F = k x")
if ARRANGEMENT != "one":
    ax.plot(100 * xs, K * xs, "--", color="0.6", label="one spring alone")
part = np.linspace(0, STRETCH, 50)
ax.fill_between(100 * part, k * part, color="C1", alpha=0.35, label=f"area = stored energy, {e0:.2f} J")
ax.plot(100 * STRETCH, k * STRETCH, "o", color="C1")
ax.set(xlabel="stretch x (cm)", ylabel="force (N)", xlim=(0, 20), ylim=(0, None), title="Hooke's law")
ax.legend(loc="upper left")
bx.plot(1000 * t, stored, "C1", label="stored in the spring")
bx.plot(1000 * t, kinetic, "C2", label="kinetic energy of the block")
bx.plot(1000 * t, stored + kinetic, "k--", lw=1.2, label="total")
bx.set(xlabel="time since letting go (ms)", ylabel="energy (J)", ylim=(0, 1.35 * e0), title="The launch")
bx.legend(loc="upper center", ncols=2)

print(f"combined spring constant = {k:.0f} N/m")
print(f"force at full stretch    = {k * STRETCH:.1f} N")
print(f"stored energy            = {e0:.2f} J")
print(f"launch speed, simulated  = {v[-1]:.2f} m/s after {1000 * t[-1]:.0f} ms")
print(f"launch speed x sqrt(k/m) = {STRETCH * np.sqrt(k / MASS):.2f} m/s")
print(f"largest drift of the total energy: {np.abs(stored + kinetic - e0).max() / e0:.1e} (fraction)")
plt.show()
