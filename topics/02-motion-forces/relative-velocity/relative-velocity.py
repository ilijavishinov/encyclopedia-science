"""Relative velocity: a boat crossing a river, seen from the bank and from the water.
The boat is stepped forward in the water's frame; adding the current's displacement gives the view from the
bank. The result is compared with the formulas, and the heading that lands straight across is worked out."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
U = 2.0              # speed of the boat through the water, m/s (0.5 .. 4)
C = 1.0              # speed of the current, m/s (0 .. 3)
HEADING = 0.0        # degrees upstream from straight across (-70 .. 80)

WIDTH = 100.0        # width of the river, m
DT = 0.01            # time step, s
LIGHT = 299_792_458  # speed of light, m/s (exact)


def boat_velocity(u, heading):
    """Velocity relative to the water: x along the river (downstream), y across."""
    phi = np.radians(heading)
    return np.array([-u * np.sin(phi), u * np.cos(phi)])


def cross(u, c, heading):
    """Positions in both frames until the boat reaches the other bank."""
    v_water = boat_velocity(u, heading)
    n = int(np.ceil(WIDTH / v_water[1] / DT))
    t = np.arange(n + 1) * DT
    t[-1] = WIDTH / v_water[1]                       # stop exactly at the bank
    in_water = v_water * t[:, None]                  # path in the frame of the water
    in_bank = in_water + np.array([c, 0]) * t[:, None]     # add how far the water itself has moved
    return t, in_water, in_bank


def best_heading(u, c):
    """Heading that lands straight across, or with the least drift if the current is too strong."""
    return np.degrees(np.arcsin(c / u if c < u else u / c))


t, in_water, in_bank = cross(U, C, HEADING)
v_bank = boat_velocity(U, HEADING) + np.array([C, 0])     # the rule: add the two arrows
aim = best_heading(U, C)
t2, _, aimed = cross(U, C, aim)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 4), sharey=True, layout="constrained")
for ax, path, title in ((ax1, in_bank, "Seen from the bank"), (ax2, in_water, "Seen from the water")):
    ax.axhspan(0, WIDTH, color="C0", alpha=0.08)
    ax.axhline(0, color="C5", lw=2)
    ax.axhline(WIDTH, color="C5", lw=2)
    ax.plot(path[:, 0], path[:, 1], "C0", lw=2.5, label=f"heading {HEADING:g}°")
    ax.set(xlabel="along the river (m)", title=title)
    ax.set_aspect("equal", adjustable="datalim")
ax1.plot(aimed[:, 0], aimed[:, 1], "C6--", lw=2, label=f"heading {aim:.1f}°")
ax1.plot(0, WIDTH, "C2o", label="straight across")
ax1.set(ylabel="across the river (m)")
drift_of_bank = -C * t
ax2.plot(drift_of_bank, 0 * t, "k", lw=2.5, label="starting point slides away")
ax2.plot(0, 0, "C3s", label="floating log")
ax1.legend(fontsize=7.5, loc="center right")
ax2.legend(fontsize=7.5, loc="center left")

print(f"boat {U:g} m/s, current {C:g} m/s, heading {HEADING:g}° upstream")
print(f"  crossing time      {t[-1]:.1f} s")
print(f"  lands downstream   {in_bank[-1, 0]:.1f} m")
print(f"  speed over ground  {np.hypot(*v_bank):.2f} m/s, "
      f"{np.degrees(np.arctan2(v_bank[0], v_bank[1])):.1f}° downstream of straight across")
print(f"heading {'to land straight across' if C < U else 'with the least drift'}: {aim:.1f}°")
print(f"  crossing time {t2[-1]:.1f} s, drift {abs(aimed[-1, 0]):.1f} m")
print(f"walking 1 m/s in a train at 30 m/s: 31 m/s, relativistic correction {30 * 1 / LIGHT**2:.1e}")
plt.show()
