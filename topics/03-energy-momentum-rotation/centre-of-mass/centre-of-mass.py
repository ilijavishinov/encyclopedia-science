"""Centre of mass.
A spinning hammer (two masses on a stiff rod) is thrown. Each mass is moved separately with RK4 under gravity
and the pull of the rod; their centre of mass then turns out to follow the parabola of a single point."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
SHARE = 0.75        # share of the mass in the head (0.50 .. 0.90)
SPIN = 1.5          # turns per second, anticlockwise positive (-3 .. 3)
SPEED = 11.0        # launch speed in m/s (7 .. 14)
ANGLE = 60.0        # launch angle in degrees (40 .. 80)

G, M, ROD, Y0, DT = 9.81, 4.0, 1.2, 1.6, 1e-3   # gravity, total mass (kg), rod (m), start height (m), step (s)
m1, m2 = M * SHARE, M * (1 - SHARE)
mu = m1 * m2 / M


def deriv(s):
    """s = [x1, y1, vx1, vy1, x2, y2, vx2, vy2]: velocities and accelerations of both masses."""
    d, u = s[4:6] - s[0:2], s[6:8] - s[2:4]     # from head to end; relative velocity
    length = np.hypot(*d)
    pull = mu * (u @ u) / length * d / length   # force of the rod on the head; the end feels the opposite
    g = np.array([0.0, -G])
    return np.concatenate([s[2:4], g + pull / m1, s[6:8], g - pull / m2])


a, w = np.radians(ANGLE), 2 * np.pi * SPIN
vx, vy = SPEED * np.cos(a), SPEED * np.sin(a)
r1, r2 = ROD * m2 / M, ROD * m1 / M             # distances of head and end from the centre of mass
s = np.array([0, Y0 + r1, vx - w * r1, vy, 0, Y0 - r2, vx + w * r2, vy])
rows = [s]
while True:
    k1 = deriv(s)
    k2 = deriv(s + DT / 2 * k1)
    k3 = deriv(s + DT / 2 * k2)
    k4 = deriv(s + DT * k3)
    s = s + DT / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    if min(s[1], s[5]) < 0.02:                  # a part touches the ground
        break
    rows.append(s)
S = np.array(rows)
t = DT * np.arange(len(S))
com = (m1 * S[:, 0:4] + m2 * S[:, 4:8]) / M     # position and velocity of the centre of mass
ideal = np.stack([vx * t, Y0 + vy * t - 0.5 * G * t**2], axis=1)
gap = np.hypot(*(com[:, :2] - ideal).T).max()

fig, (ax, bx) = plt.subplots(2, 1, figsize=(7.5, 7), layout="constrained", gridspec_kw={"height_ratios": [1.5, 1]})
for i in range(0, len(S), 200):
    ax.plot(S[i, [0, 4]], S[i, [1, 5]], color="0.6", lw=2)
ax.plot(S[:, 0], S[:, 1], "C0", lw=1.3, label=f"head, {m1:g} kg")
ax.plot(S[:, 4], S[:, 5], "C1", lw=1.3, label=f"handle end, {m2:g} kg")
ax.plot(com[:, 0], com[:, 1], "C2", lw=3, label="centre of mass")
ax.plot(ideal[:, 0], ideal[:, 1], "k--", lw=1, label="single thrown point")
ax.set(xlabel="distance (m)", ylabel="height (m)", aspect="equal", ylim=(0, None), title="A thrown hammer")
ax.legend(loc="lower center")
bx.axhline(0, color="0.6", lw=1)
bx.plot(t, S[:, 3], "C0", label="head")
bx.plot(t, S[:, 7], "C1", label="handle end")
bx.plot(t, com[:, 3], "C2", lw=3, label="centre of mass")
bx.set(xlabel="time (s)", ylabel="vertical speed (m/s)")
bx.legend(ncols=3)

print(f"centre of mass is {r1:.2f} m from the head")
print(f"flight until a part touches the ground: {t[-1]:.2f} s")
print(f"highest point of the centre of mass: {com[:, 1].max():.2f} m")
print(f"slope of its vertical speed: {np.polyfit(t, com[:, 3], 1)[0]:.2f} m/s^2")
print(f"largest gap to the parabola: {gap * 1000:.1e} mm")
plt.show()
