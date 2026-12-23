"""Potential energy and conservation of energy.
A skater slides in a bowl y = 0.08 x^2; the motion along the track is stepped with RK4, and the potential,
kinetic and thermal energies are tracked. Their sum stays at m g h, with or without friction."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
H = 5.0          # start height in m (1 .. 8)
MASS = 60.0      # skater and board in kg (20 .. 100)
MU = 0.0         # friction coefficient (0 .. 0.1); friction force = MU * normal force
T_RUN = 12.0     # seconds to simulate (the page runs up to 120 s)

G, KQ, DT = 9.81, 0.08, 1e-3       # gravity (m/s^2), track shape y = KQ x^2, time step (s)


def deriv(x, v):
    """dx/dt, dv/dt and d(thermal energy per kg)/dt for a point on the track with speed v along it."""
    s = 2 * KQ * x                              # slope dy/dx
    q = np.sqrt(1 + s * s)
    kappa = 2 * KQ / q**3                       # curvature of the track (1/m)
    n = max(0.0, G / q + v * v * kappa)         # normal force per kg, including the push that bends the path
    fr = MU * n
    return np.array([v / q, -G * s / q - np.sign(v) * fr, fr * abs(v)])


state = np.array([-np.sqrt(H / KQ), 0.0, 0.0])  # x (m), v (m/s), thermal energy per kg (J/kg)
t, rows, turns = 0.0, [], []
while t < T_RUN - 1e-9:
    x, v, e = state
    rows.append((t, x, v, e))
    k1 = deriv(x, v)
    k2 = deriv(x + DT / 2 * k1[0], v + DT / 2 * k1[1])
    k3 = deriv(x + DT / 2 * k2[0], v + DT / 2 * k2[1])
    k4 = deriv(x + DT * k3[0], v + DT * k3[1])
    state = state + DT / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    t += DT
    if v * state[1] < 0:                        # the speed passed through zero: a turning point
        turns.append(KQ * state[0] ** 2)
    if MU > 0 and abs(state[1]) < 0.03 and abs(2 * KQ * state[0]) <= MU:   # friction holds the skater
        state[2] += 0.5 * state[1] ** 2
        state[1] = 0.0
        rows.append((t, *state))
        print(f"at rest after {t:.2f} s")
        break
rows.append((t, *state))

tt, x, v, e = np.array(rows).T
pe, ke, th = MASS * G * KQ * x**2, 0.5 * MASS * v**2, MASS * e
total, start = pe + ke + th, MASS * G * H

fig, (ax, bx) = plt.subplots(2, 1, figsize=(7.5, 7), layout="constrained", gridspec_kw={"height_ratios": [1, 1.1]})
xs = np.linspace(-10.4, 10.4, 300)
ax.plot(xs, KQ * xs**2, color="0.4", lw=3)
ax.axhline(H, color="C0", ls="--", lw=1, label="start height")
ax.plot(x[::50], KQ * x[::50] ** 2, ".", color="k", ms=3, label="skater every 0.05 s")
ax.set(xlabel="x (m)", ylabel="height (m)", aspect="equal", title=f"{MASS:g} kg from {H:g} m, friction {MU:g}")
ax.legend(loc="upper center")
bx.plot(tt, pe, "C0", label="potential m g h")
bx.plot(tt, ke, "C2", label="kinetic ½ m v²")
bx.plot(tt, th, "C3", label="thermal")
bx.plot(tt, total, "k--", lw=1.2, label="total")
bx.set(xlabel="time t (s)", ylabel="energy (J)", ylim=(0, 1.12 * start))
bx.legend(loc="upper right", ncols=2)

print(f"total energy m g h = {start:.1f} J")
print(f"fastest speed = {np.abs(v).max():.2f} m/s (sqrt(2 g h) = {np.sqrt(2 * G * H):.2f} m/s)")
print("turning heights (m):", ", ".join(f"{y:.2f}" for y in turns[:6]))
print(f"largest drift of the total: {np.abs(total - start).max() / start * 100:.1e} %")
plt.show()
