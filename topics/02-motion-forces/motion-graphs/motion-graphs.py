"""Motion graphs: x-t, v-t and a-t.
A cart with a piecewise-constant acceleration: the three graphs of one motion, with the area under v-t
(summed in thin strips) checked against the change in position."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
V0 = 0.0                 # start velocity in m/s (-4 .. 4)
ACCEL = [1.0, 0.0, -1.0]  # acceleration in each 4-second phase, m/s^2 (-2 .. 2 each)
PHASE = 4.0              # length of each phase in seconds
DT = 0.01                # strip width for the area sum, s


def state(t):
    """Exact position and velocity for constant acceleration within each phase."""
    x, v = 0.0, V0
    for k, a in enumerate(ACCEL):
        d = np.clip(t - k * PHASE, 0, PHASE)   # time spent in this phase so far
        x, v = x + v * d + 0.5 * a * d**2, v + a * d
    return x, v


def accel(t):
    return np.array(ACCEL)[np.minimum((t // PHASE).astype(int), len(ACCEL) - 1)]


t = np.arange(0, PHASE * len(ACCEL) + DT / 2, DT)
x, v = np.vectorize(state)(t)
a = accel(t)

area = np.trapezoid(v, t)                       # net area under v-t = displacement
distance = np.trapezoid(np.abs(v), t)           # all area counted positive = distance travelled
x_check = np.concatenate([[0], np.cumsum(0.5 * (v[1:] + v[:-1]) * DT)])   # running area under v-t

fig, (ax_a, ax_v, ax_x) = plt.subplots(3, 1, figsize=(7, 7), sharex=True, layout="constrained")
ax_a.plot(t, a, "C6", lw=2)
ax_a.set(ylabel="a (m/s²)", ylim=(-2.4, 2.4), title="One motion, three graphs")
ax_v.plot(t, v, "C0", lw=2)
ax_v.fill_between(t, v, 0, where=v >= 0, color="C2", alpha=0.3, label="area forward")
ax_v.fill_between(t, v, 0, where=v < 0, color="C4", alpha=0.35, label="area backward")
ax_v.axhline(0, color="0.6", lw=0.8)
ax_v.set(ylabel="v (m/s)")
ax_v.legend(fontsize=8)
ax_x.plot(t, x, "C1", lw=2, label="x (exact)")
ax_x.plot(t[::50], x_check[::50], "k.", ms=4, label="running area under v–t")
mid = len(ACCEL) * PHASE / 2                    # tangent line at the middle of the trip: slope = v
xm, vm = state(mid)
ax_x.plot([mid - 1.5, mid + 1.5], [xm - 1.5 * vm, xm + 1.5 * vm], "C2", lw=2,
          label=f"tangent at t = {mid:g} s")
ax_x.set(xlabel="time t (s)", ylabel="x (m)")
ax_x.legend(fontsize=8)

x_end, v_end = state(t[-1])
print(f"final position x = {x_end:.2f} m, final velocity v = {v_end:.2f} m/s")
print(f"largest velocity = {v.max():.2f} m/s")
print(f"area under v-t = {area:.2f} m (displacement)")
print(f"distance travelled = {distance:.2f} m")
print(f"slope of x-t at t = {mid:g} s: {vm:.2f} m/s")
plt.show()
