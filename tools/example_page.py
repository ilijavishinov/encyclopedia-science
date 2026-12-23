"""Ohm's law (kit example companion script).
Current against voltage for three resistances, and the operating point of the page's default circuit."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
V = 12.0      # battery voltage in volts (0 .. 24)
R = 10.0      # resistance in ohms (2 .. 40)


def current(v, r):
    """Ohm's law: I = V / R."""
    return v / r


volts = np.linspace(0, 24, 100)
fig, ax = plt.subplots(figsize=(6.4, 4), layout="constrained")
for k, r in enumerate([R / 2, R, 2 * R]):
    ax.plot(volts, current(volts, r), f"C{k}", lw=2.5 if r == R else 1.5, ls="-" if r == R else "--", label=f"R = {r:g} Ω")
ax.plot([V], [current(V, R)], "o", color="C1", ms=8, label="now")
ax.set(xlabel="voltage V (volts)", ylabel="current I (amperes)", xlim=(0, 24), ylim=(0, 3))
ax.legend()
print(f"current I = {current(V, R):.2f} A")
print(f"power P = {V * current(V, R):.1f} W")
plt.show()
