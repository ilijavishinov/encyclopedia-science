"""Graphs, slopes and areas: reading the flow into a bath.
The slope of the flow graph from two points that move together, the volume from strips that get thinner,
and a check that the slope of the volume graph gives the flow back."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
CURVE = "tap"        # "tap", "steady", "closing", "hump" or "wave"
T_POINT = 6.0        # the point where slope and area are read, in minutes (0.1 .. 10)
GAP = 2.0            # gap h of the secant, in minutes (0.01 .. 4)
STRIPS = 6           # number of strips n (1 .. 100)
RULE = "left"        # height of each strip taken at its "left" end, "right" end or "mid" point

T_END = 10.0
W = 2 * np.pi / T_END
# flow q(t) in L/min, its exact slope, and the exact volume collected since t = 0
CURVES = {
    "tap": (lambda t: 0.1 * t**2, lambda t: 0.2 * t, lambda t: 0.1 * t**3 / 3),
    "steady": (lambda t: 6 + 0 * t, lambda t: 0 * t, lambda t: 6 * t),
    "closing": (lambda t: 10 - t, lambda t: -1 + 0 * t, lambda t: 10 * t - t**2 / 2),
    "hump": (lambda t: 0.4 * t * (10 - t), lambda t: 0.4 * (10 - 2 * t), lambda t: 0.4 * (5 * t**2 - t**3 / 3)),
    "wave": (lambda t: 10 * np.sin(W * t), lambda t: 10 * W * np.cos(W * t), lambda t: 10 / W * (1 - np.cos(W * t))),
}
flow, exact_slope, exact_volume = CURVES[CURVE]


def secant_slope(q, t, h):
    """Rise over run between t and t + h (looking backwards near the right edge)."""
    b = t + h if t + h <= T_END + 1e-9 else t - h
    return (q(b) - q(t)) / (b - t)


def strip_sum(q, t, n, rule):
    """Add up n rectangles of equal width between 0 and t."""
    width = t / n
    shift = {"left": 0.0, "mid": 0.5, "right": 1.0}[rule]
    heights = q((np.arange(n) + shift) * width)
    return width, heights, np.sum(heights * width)


slope = secant_slope(flow, T_POINT, GAP)
width, heights, area = strip_sum(flow, T_POINT, STRIPS, RULE)
q0, v0 = flow(T_POINT), exact_volume(T_POINT)

t = np.linspace(0, T_END, 1001)
dt = t[1] - t[0]
volume = np.concatenate([[0], np.cumsum(0.5 * (flow(t[1:]) + flow(t[:-1])) * dt)])   # area so far
back = np.gradient(volume, dt)                                                      # its slope

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7, 6.4), sharex=True, layout="constrained")
ax1.bar(np.arange(STRIPS) * width, heights, width, align="edge", color="C1", alpha=0.3, edgecolor="C1",
        label=f"{STRIPS} strips")
ax1.plot(t, flow(t), "C0", lw=2.2, label="flow q")
near = np.array([max(0, T_POINT - 2), min(T_END, T_POINT + 2)])
ax1.plot(near, q0 + exact_slope(T_POINT) * (near - T_POINT), "C2", lw=2.5, label="tangent")
ax1.plot(near, q0 + slope * (near - T_POINT), "C6--", lw=1.6, label=f"secant, gap {GAP:g} min")
ax1.plot(T_POINT, q0, "C0o")
ax1.set(ylabel="flow q (L/min)", title="Slope and area of one graph")
ax1.legend()
ax2.plot(t, volume, "C1", lw=2.2, label="volume V: area so far")
ax2.plot(near, v0 + q0 * (near - T_POINT), "C0", lw=2.5, label="tangent: slope = flow")
ax2.plot(T_POINT, v0, "C1o")
ax2.set(xlabel="time t (min)", ylabel="volume V (L)")
ax2.legend()

print(f"at t = {T_POINT:g} min the flow is {q0:.2f} L/min")
for h in (GAP, GAP / 2, GAP / 4, 0.01):
    print(f"  slope over a gap of {h:5.2f} min: {secant_slope(flow, T_POINT, h):6.2f} (L/min)/min")
print(f"  slope of the tangent:           {exact_slope(T_POINT):6.2f} (L/min)/min")
for n in (STRIPS, 100):
    sums = [strip_sum(flow, T_POINT, n, r)[2] for r in ("left", "mid", "right")]
    print(f"  {n:3d} strips, left / mid / right: " + " / ".join(f"{s:.2f}" for s in sums) + " L")
print(f"  exact area (volume):            {v0:6.2f} L")
print(f"largest difference between the slope of V and q: {np.abs(back - flow(t))[1:-1].max():.1e} L/min")
plt.show()
