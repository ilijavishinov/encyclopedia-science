"""Travelling waves.
A 12 m rope (0.1 kg/m) is shaken at one end; the wave equation is stepped with the leapfrog scheme in 5 cm pieces and
1 ms steps, and the far end lets the wave pass out. We measure the wave speed, the wavelength and the hand's power."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
F_HAND = 2.0      # frequency of the hand in Hz (0.5 .. 4)
A = 0.10          # amplitude of the hand in m (0.02 .. 0.15)
TENSION = 10.0    # tension in N (2.5 .. 40)

MU, LENGTH, DX, DT = 0.1, 12.0, 0.05, 0.001   # kg/m, m, m, s
N = int(round(LENGTH / DX)) + 1
x = np.arange(N) * DX
v = np.sqrt(TENSION / MU)                 # wave speed
T_RUN = max(3.0, 9 / v + 1 / F_HAND + 0.2)   # long enough for the timing at 9 m
w = 2 * np.pi * F_HAND
C2 = (v * DT / DX) ** 2                   # squared Courant number (must stay below 1)
R = (v * DT - DX) / (v * DT + DX)         # coefficient of the open (Mur) far end
I1, I2, IM = int(round(3 / DX)), int(round(9 / DX)), int(round(6 / DX))

u_prev, u = np.zeros(N), np.zeros(N)
seen, t_cross = [False, False], [np.nan, np.nan]
work = t_work = 0.0
times, hand, bead = [0.0], [0.0], [0.0]
t = 0.0
for n in range(int(round(T_RUN / DT))):
    u_next = np.empty(N)
    u_next[1:-1] = 2 * u[1:-1] - u_prev[1:-1] + C2 * (u[2:] - 2 * u[1:-1] + u[:-2])
    t += DT
    u_next[0] = A * np.sin(w * t)                              # the hand
    u_next[-1] = u[-2] + R * (u_next[-2] - u[-1])              # far end: waves pass out
    for j, i in enumerate((I1, I2)):                           # first upward zero crossing after a trough
        seen[j] = seen[j] or u_next[i] < -0.2 * A
        if seen[j] and np.isnan(t_cross[j]) and u[i] < 0 <= u_next[i]:
            t_cross[j] = t - DT + DT * (-u[i]) / (u_next[i] - u[i])
    if t > 1 / F_HAND:                                         # power: hand force -T dy/dx times hand velocity
        slope = (-3 * u_next[0] + 4 * u_next[1] - u_next[2]) / (2 * DX)
        work += -TENSION * slope * A * w * np.cos(w * t) * DT
        t_work += DT
    u_prev, u = u, u_next
    if (n + 1) % 10 == 0:
        times.append(t); hand.append(u[0]); bead.append(u[IM])

front = min(LENGTH - 0.3, v * t)
down = np.where((u[:-1] > 0) & (u[1:] <= 0) & (x[:-1] > 0.3) & (x[1:] <= front))[0]
xc = x[down] + DX * u[down] / (u[down] - u[down + 1])        # where the rope crosses zero going down

fig, (ax, bx) = plt.subplots(2, 1, figsize=(7.5, 5.6), layout="constrained")
ax.plot(x, u, "C0", lw=2.2, label=f"rope at t = {t:.2f} s")
ax.plot(6, u[IM], "o", color="C3", ms=8, label="marked bead at 6 m")
ax.plot(x, np.where(x <= v * t, A * np.sin(w * (t - x / v)), 0), "k:", lw=1.2, label="A sin(2πf(t − x/v))")
ax.set(xlabel="position along the rope x (m)", ylabel="displacement y (m)", ylim=(-0.3, 0.3),
       title=f"T = {TENSION:g} N, μ = {MU:g} kg/m, f = {F_HAND:g} Hz")
ax.legend(loc="upper right", fontsize=8)
bx.plot(times, hand, "0.5", ls="--", label="hand")
bx.plot(times, bead, "C3", lw=2, label="marked bead at 6 m")
bx.set(xlabel="time t (s)", ylabel="displacement y (m)")
bx.legend(loc="upper right", fontsize=8)

print(f"wave speed sqrt(T/mu): {v:.2f} m/s, measured (3 m -> 9 m): {6 / (t_cross[1] - t_cross[0]):.2f} m/s")
lam_meas = f"{np.diff(xc).mean():.2f} m" if len(xc) >= 2 else "longer than the rope can show"
print(f"wavelength v/f: {v / F_HAND:.2f} m, measured: {lam_meas}")
print(f"power 1/2 sqrt(T mu) w^2 A^2: {0.5 * np.sqrt(TENSION * MU) * w**2 * A**2:.3f} W, measured: {work / t_work:.3f} W")
print(f"marked bead: farthest from home {np.abs(bead).max() * 100:.1f} cm")
plt.show()
