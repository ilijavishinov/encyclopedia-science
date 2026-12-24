"""Buoyancy and Archimedes' principle.
Drops a flat slab into a tank and follows it until it floats or lies on the floor. The push upwards is the weight of the
displaced fluid."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
RHO_BLOCK = 710.0   # density of the block in kg/m^3: cork 240, oak 710, ice 917, aluminium 2700, iron 7860
RHO_FLUID = 998.0   # sunflower oil 920, fresh water 998, seawater 1025, Dead Sea 1240, mercury 13546
VOLUME = 20.0       # volume of the block in litres (1 .. 50)

G = 9.81
TANK = 1.0          # floor area of the tank in m^2
LEVEL_0 = 0.7       # depth of the fluid before the block goes in, in m
DT = 0.001

vol = VOLUME / 1000
h = (vol / 4) ** (1 / 3)        # the slab is twice as wide and deep as it is tall
area = 4 * h**2
mass, weight = RHO_BLOCK * vol, RHO_BLOCK * vol * G


def submerged(y):
    """Height of the part under the surface when the bottom is at height y (the level rises with it)."""
    return np.clip((LEVEL_0 - y) / (1 - area / TANK), 0, h)


y, v, rows = LEVEL_0 + 0.1, 0.0, []
for k in range(round(12 / DT)):
    s = submerged(y)
    push = RHO_FLUID * G * area * s                             # weight of the displaced fluid
    rows.append([k * DT, y, LEVEL_0 + area * s / TANK, push])
    part = s / h
    moving = mass + 0.5 * RHO_FLUID * area * s                  # the block drags some fluid along
    quadratic = 0.5 * RHO_FLUID * 1.1 * area * part
    linear = 0.6 * np.sqrt(RHO_FLUID * G * area * mass) * part
    v = (v + DT * (push - weight) / moving) / (1 + DT * (quadratic * abs(v) + linear) / moving)
    y += v * DT
    if y <= 0:
        y, v = 0.0, 0.0
t, bottom, level, push = np.array(rows).T
sinks = bottom[-1] <= 0
fraction = submerged(bottom[-1]) / h

fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.5, 4), layout="constrained")
ax.fill_between(t, 0, level, color="C0", alpha=0.25, label="fluid")
ax.fill_between(t, bottom, bottom + h, color="C1", alpha=0.8, label="block")
ax.set(xlabel="time (s)", ylabel="height above the floor (m)", title="Dropping the block", xlim=(0, 6), ylim=(0, 1.05))
ax.legend(loc="upper right")
depth = np.linspace(0, max(0.45, 2 * h), 300)
bx.plot(depth, RHO_FLUID * G * area * np.minimum(depth, h), "C2", lw=2.5, label="buoyant force")
bx.axhline(weight, color="C7", label="weight of the block")
bx.axvline(h, color="0.6", ls="--", lw=1)
if RHO_BLOCK < RHO_FLUID:
    bx.plot(h * RHO_BLOCK / RHO_FLUID, weight, "ko", ms=8, mfc="none", label="floats here")
bx.set(xlabel="depth of the block's bottom (m)", ylabel="force (N)", title="Push against depth")
bx.legend()

print(f"block {200 * h:.0f} x {200 * h:.0f} x {100 * h:.0f} cm, mass {mass:.1f} kg, weight {weight:.1f} N")
print("it sinks to the floor" if sinks else "it floats")
print(f"part under the surface {fraction:.1%}, density ratio {RHO_BLOCK / RHO_FLUID:.1%}")
print(f"fluid displaced {1000 * area * h * fraction:.1f} litres, weighing {push[-1]:.1f} N")
if sinks:
    print(f"the floor carries the rest: {weight - push[-1]:.1f} N")
plt.show()
