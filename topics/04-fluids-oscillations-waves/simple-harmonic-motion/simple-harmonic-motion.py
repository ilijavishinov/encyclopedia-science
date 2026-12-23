"""Simple harmonic motion.
A block on a spring, released from rest at x = A, integrated with velocity Verlet in 1 ms steps; the period is
measured from the times the block passes the middle moving right and compared with 2 pi sqrt(m / k)."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
M = 0.5          # mass in kg (0.1 .. 2)
K = 20.0         # spring constant in N/m (5 .. 80)
A = 0.10         # amplitude in m (0.02 .. 0.15)
LAW = "lin"      # "lin" = ideal spring (Hooke's law), "stiff" = stiffening spring F = -k x (1 + x²/b²)

B = 0.10         # length scale of the stiffening spring (m)
DT = 0.001       # time step (s)
T_RUN = 5.0      # simulated time (s)


def force(x):
    """Spring force on the block (N)."""
    return -K * x * (1 + x**2 / B**2) if LAW == "stiff" else -K * x


def spring_energy(x):
    """Energy stored in the spring (J): the work needed to stretch it from 0 to x."""
    return 0.5 * K * x**2 + (K * x**4 / (4 * B**2) if LAW == "stiff" else 0.0)


def simulate():
    """Velocity Verlet: update the position with the old acceleration, then the velocity with the average."""
    n = int(round(T_RUN / DT))
    t, x, v = np.arange(n + 1) * DT, np.zeros(n + 1), np.zeros(n + 1)
    x[0], a = A, force(A) / M
    for i in range(n):
        x[i + 1] = x[i] + v[i] * DT + 0.5 * a * DT**2
        a_new = force(x[i + 1]) / M
        v[i + 1] = v[i] + 0.5 * (a + a_new) * DT
        a = a_new
    return t, x, v


t, x, v = simulate()
up = np.where((x[:-1] < 0) & (x[1:] >= 0))[0]              # passes the middle moving right
t_up = t[up] + DT * (-x[up]) / (x[up + 1] - x[up])        # linear interpolation inside the step
T_meas = np.diff(t_up)[-1] if len(t_up) >= 2 else np.nan
T_hooke = 2 * np.pi * np.sqrt(M / K)
E_spring, E_kin = spring_energy(x), 0.5 * M * v**2
E0 = spring_energy(A)

fig, (ax, bx) = plt.subplots(2, 1, figsize=(7, 5.6), sharex=True, layout="constrained")
ax.plot(t, x * 100, "C0", lw=2, label="position x (cm)")
ax.plot(t, A * 100 * np.cos(np.sqrt(K / M) * t), "k:", lw=1.2, label="A cos(ωt), ω = √(k/m)")
for tu in t_up:
    ax.axvline(tu, color="0.6", lw=0.8, ls="--")
kind = "ideal" if LAW == "lin" else "stiffening"
ax.set(ylabel="position x (cm)", title=f"m = {M:g} kg, k = {K:g} N/m, A = {A * 100:g} cm, {kind} spring")
ax.legend(loc="upper right", fontsize=8, framealpha=0.9)
bx.plot(t, E_spring, "C0", lw=2, label="spring energy")
bx.plot(t, E_kin, "C2", lw=2, label="kinetic energy ½mv²")
bx.plot(t, E_spring + E_kin, "k--", lw=1.2, label="total")
bx.set(xlabel="time t (s)", ylabel="energy (J)", ylim=(0, 1.2 * E0))
bx.legend(loc="upper right", fontsize=8, framealpha=0.9)

print(f"period, measured: {T_meas:.3f} s")
print(f"Hooke's-law period 2 pi sqrt(m/k): {T_hooke:.3f} s")
print(f"top speed: {np.abs(v).max():.3f} m/s")
print(f"total energy: {E0:.4f} J, largest drift {np.abs(E_spring + E_kin - E0).max() / E0 * 100:.4f} %")
plt.show()
