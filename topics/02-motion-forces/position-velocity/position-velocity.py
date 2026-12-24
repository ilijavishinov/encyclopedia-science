"""Position, displacement and velocity of a walker on a straight track.
From a table of positions the script works out displacement, distance walked, average velocity, average
speed and the velocity at one moment, and draws the position-time graph with its slopes."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
MOTION = "trip"      # "trip" (there and back) or "constant" (constant velocity)
X0 = -5.0            # start position for constant velocity, m (-5 .. 5)
V = 1.0              # constant velocity, m/s (-1.5 .. 1.5)
T_NOW = 10.0         # the moment to read off, s (0.1 .. 10)

T_END = 10.0
DT = 0.02            # time between two recorded positions, s
TRIP_T = [0, 4, 6, 10]     # corner points of the trip: times in s ...
TRIP_X = [2, 10, 10, 4]    # ... and positions in m

t = np.linspace(0, T_END, round(T_END / DT) + 1)
x = np.interp(t, TRIP_T, TRIP_X) if MOTION == "trip" else X0 + V * t

steps = np.diff(x)                                     # small displacements, with sign
distance = np.concatenate([[0], np.cumsum(np.abs(steps))])   # every step counted as positive
velocity = steps / np.diff(t)                          # rise over run of each short piece

i = max(1, round(T_NOW / DT))                          # index of the chosen moment
dx = x[i] - x[0]                                       # displacement: new minus old
v_now = velocity[i - 1]                                # the short piece that ends now
v_mean = dx / t[i]
speed_mean = distance[i] / t[i]

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7, 6), sharex=True, layout="constrained", height_ratios=[1.5, 1])
ax1.plot(t, x, "C1", lw=2.5, label="position x")
ax1.plot([0, t[i]], [x[0], x[i]], "C6--", label=f"average velocity: slope {v_mean:+.2f} m/s")
near = np.array([t[i] - 1.3, min(T_END, t[i] + 1.3)])
ax1.plot(near, x[i] + v_now * (near - t[i]), "C2", lw=3, label=f"velocity now: slope {v_now:+.2f} m/s")
ax1.annotate("", (t[i], x[i]), (t[i], x[0]), arrowprops=dict(arrowstyle="->", color="C0", lw=2))
ax1.plot(t[i], x[i], "C1o")
ax1.axhline(x[0], color="0.6", lw=0.8, ls=":")
ax1.set(ylabel="position x (m)", title="Position, displacement and velocity")
ax1.legend()
ax2.plot(t, distance, "C3", lw=2, label="distance walked")
ax2.plot(t, x - x[0], "C0", lw=2, label="displacement")
ax2.axhline(0, color="0.6", lw=0.8)
ax2.set(xlabel="time t (s)", ylabel="metres since the start")
ax2.legend()

print(f"time             {t[i]:6.2f} s")
print(f"position         {x[i]:6.2f} m")
print(f"displacement     {dx:6.2f} m")
print(f"distance walked  {distance[i]:6.2f} m")
print(f"velocity now     {v_now:6.2f} m/s")
print(f"average velocity {v_mean:6.2f} m/s")
print(f"average speed    {speed_mean:6.2f} m/s")
print(f"30 km at 60 km/h and 30 km at 30 km/h: average {60 / (30 / 60 + 30 / 30):.0f} km/h")
plt.show()
