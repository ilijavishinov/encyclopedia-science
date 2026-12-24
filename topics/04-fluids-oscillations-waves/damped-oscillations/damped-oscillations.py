"""Damped oscillations.
A block on a spring with an oil damper (force -b v), released from rest at 10 cm and stepped with RK4.
We measure the swing time, how much of each peak survives, the settling time and the heat in the damper."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
B = 0.4          # damping in kg/s (0 .. 20)
M = 0.5          # mass in kg (0.1 .. 2)
K = 20.0         # spring constant in N/m (5 .. 80)

A = 0.10         # released from rest at this distance (m)
DT = 0.001       # time step (s)
T_RUN = 12.0     # simulated time (s)


def rates(y, b):
    """Time derivatives of position, velocity and heat."""
    x, v, _ = y
    return np.array([v, (-K * x - b * v) / M, b * v * v])


def simulate(b):
    """Classic fourth-order Runge-Kutta steps; columns of the result: position, velocity, heat."""
    n = int(round(T_RUN / DT))
    y = np.zeros((n + 1, 3))
    y[0, 0] = A
    for i in range(n):
        k1 = rates(y[i], b)
        k2 = rates(y[i] + 0.5 * DT * k1, b)
        k3 = rates(y[i] + 0.5 * DT * k2, b)
        k4 = rates(y[i] + DT * k3, b)
        y[i + 1] = y[i] + DT * (k1 + 2 * k2 + 2 * k3 + k4) / 6
    return y


t = np.arange(int(round(T_RUN / DT)) + 1) * DT
x, v, heat = simulate(B).T
b_crit = 2 * np.sqrt(K * M)
zeta = B / b_crit
gamma, w0 = B / (2 * M), np.sqrt(K / M)
energy = 0.5 * K * x**2 + 0.5 * M * v**2

up = np.where((x[:-1] < 0) & (x[1:] >= 0))[0]                 # passes the middle moving right
t_up = t[up] + DT * (-x[up]) / (x[up + 1] - x[up])
top = np.where((v[:-1] > 0) & (v[1:] <= 0) & (x[1:] > 0))[0]  # farthest points on the right
outside = np.where(np.abs(x) > 0.02 * A)[0]                   # not yet within 2 % of the start distance

fig, (ax, bx) = plt.subplots(2, 1, figsize=(7.5, 5.8), sharex=True, layout="constrained")
ax.plot(t, x * 100, "C0", lw=2, label=f"b = {B:g} kg/s")
if 0 < zeta < 1:
    envelope = A * w0 / np.sqrt(w0**2 - gamma**2) * np.exp(-gamma * t) * 100
    ax.plot(t, envelope, "C1--", lw=1.2, label="envelope ±C exp(−γt)")
    ax.plot(t, -envelope, "C1--", lw=1.2)
ax.plot(t, A * 100 * (1 + w0 * t) * np.exp(-w0 * t), "C2:", lw=1.8,
        label=f"critical damping, {b_crit:.2f} kg/s")
ax.set(ylabel="position x (cm)", ylim=(-11.5, 11.5),
       title=f"m = {M:g} kg, k = {K:g} N/m, damping ratio {zeta:.3f}")
ax.legend(fontsize=8)
bx.plot(t, energy * 1000, "C0", lw=2, label="energy left in the swing")
bx.plot(t, heat * 1000, "C1", lw=2, label="heat in the damper")
bx.plot(t, (energy + heat) * 1000, "k--", lw=1.2, label="sum")
bx.set(xlabel="time t (s)", ylabel="energy (mJ)")
bx.legend(fontsize=8)

print(f"damping ratio: {zeta:.3f}, critical damping: {b_crit:.2f} kg/s")
if len(t_up) >= 2 and zeta < 0.995:
    print(f"one swing: {np.diff(t_up).mean():.3f} s, without damping: {2 * np.pi / w0:.3f} s")
if len(top) and zeta < 0.995:
    print(f"each peak keeps {100 * max(x[top[0]], x[top[0] + 1]) / A:.1f} % of the last")
settled = t[outside[-1]]
done = settled < T_RUN - np.pi / w0
print("settled within 2 mm after " + (f"{settled:.2f} s" if done else f"more than {T_RUN:g} s"))
print(f"energy left: {energy[-1] * 1000:.1f} mJ, heat: {heat[-1] * 1000:.1f} mJ, "
      f"start: {energy[0] * 1000:.1f} mJ")
plt.show()
