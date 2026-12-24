"""Torque and static equilibrium.
Three loads sit on a beam that rests on a pivot. The torques decide which side goes down; the beam's fall is
stepped with RK4. The balance point is the centre of mass of beam and loads."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
LOADS = [30.0, 20.0, 10.0]        # loads A, B, C in kg (0 .. 50)
POSITIONS = [-1.5, 1.5, 0.5]      # their positions in m from the middle of the beam (-2 .. 2)
BEAM = 10.0                       # mass of the beam in kg (0 .. 30)
PIVOT = 0.0                       # position of the pivot in m (-1.5 .. 1.5)

G, LENGTH, HEIGHT, DT = 9.81, 4.0, 0.9, 1e-3    # gravity, beam length (m), pivot height (m), time step (s)
m = np.array([*LOADS, BEAM])
x = np.array([*POSITIONS, 0.0])                 # the beam's own weight acts at its middle


def torques(pivot):
    """Torque of each weight about the pivot, beam level; anticlockwise is positive."""
    return -m * G * (x - pivot) + 0.0           # + 0.0 turns -0.0 into 0.0


tau = torques(PIVOT)
net = tau.sum()
balance = (m @ x) / m.sum()
inertia = m @ (x - PIVOT) ** 2 + BEAM * LENGTH**2 / 12
# tilt at which the left (+) or the right (-) end touches the ground
end_left = np.arcsin(min(1, HEIGHT / (LENGTH / 2 + PIVOT)))
end_right = -np.arcsin(min(1, HEIGHT / (LENGTH / 2 - PIVOT)))


def rate(s):
    return np.array([s[1], net * np.cos(s[0]) / inertia])


s, t = np.zeros(2), 0.0                         # tilt (rad) and its rate (rad/s)
if abs(net) > 1e-6:
    while end_right < s[0] < end_left:
        k1 = rate(s)
        k2 = rate(s + DT / 2 * k1)
        k3 = rate(s + DT / 2 * k2)
        k4 = rate(s + DT * k3)
        s = s + DT / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        t += DT

fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.5, 4.2), layout="constrained")
names, colors = ["A", "B", "C", "beam", "net"], ["C0", "C1", "C2", "C4", "k"]
bars = ax.bar(names, [*tau, net], color=colors)
ax.bar_label(bars, [f"{v:.1f}" for v in [*tau, net]], padding=3)
ax.axhline(0, color="0.6", lw=1)
ax.margins(y=0.15)
ax.set(ylabel="torque about the pivot (N m)", title="anticlockwise is positive")
p = np.linspace(-2, 2, 100)
bx.plot(p, [torques(q).sum() for q in p], "k")
bx.axhline(0, color="0.6", lw=1)
bx.axvline(balance, color="C2", ls="--", label=f"balance point {balance:.2f} m")
bx.plot(PIVOT, net, "o", color="C3", ms=8, label="pivot now")
bx.set(xlabel="position of the pivot (m)", ylabel="net torque (N m)", title="Where must the pivot be?")
bx.legend()

print("torques of A, B, C and the beam:", ", ".join(f"{v:.1f}" for v in tau), "N m")
print(f"net torque = {net:.1f} N m")
print(f"push of the pivot upwards = {m.sum() * G:.1f} N")
print(f"balance point = {balance:.2f} m from the middle of the beam")
if t > 0:
    print(f"the {'left' if net > 0 else 'right'} end touches the ground after {t:.2f} s")
else:
    print("balanced: the beam stays level")
plt.show()
