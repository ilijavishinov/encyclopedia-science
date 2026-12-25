"""Doppler effect and shock waves.
A point source moves along a straight line and sends a crest every period; each crest is a circle growing at the
wave speed. We draw the circles at one moment and compute the pitch a listener 4 m from the path hears."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
V = 171.5        # source speed in m/s (0 .. 700); try 30, 343, 686
C = 343.0        # wave speed in m/s (100 .. 1500); air at 20 °C is 343, water 1481
F = 440.0        # frequency of the source in Hz (100 .. 1000)
T_SNAP = 0.075   # moment of the picture in s

X0, LX, LY, XEND, TCAP = -10.0, 0.0, -4.0, 30.0, 0.6   # start of the source, listener position, end of the run (m, s)
T = 1 / F
t_max = min(TCAP, (XEND - X0) / V) if V > 0 else TCAP
M = V / C


def source_x(te):
    return X0 + V * te


def heard(te):
    """Arrival time at the listener of the crest sent at te, and the pitch heard f / |1 - (v/c) cos(alpha)|."""
    dx = LX - source_x(te)
    r = np.hypot(dx, LY)
    return te + r / C, F / np.abs(1 - M * dx / r)


te = np.arange(int(t_max / T) + 1) * T            # emission times of the crests
arrive, _ = heard(te)
t_mid = (arrive[1:] + arrive[:-1]) / 2
f_meas = 1 / np.abs(np.diff(arrive))               # measured: one over the time between two crests
t_line, f_line = heard(np.linspace(0, t_max, 1601))

fig, (ax, bx) = plt.subplots(1, 2, figsize=(12, 4.2), layout="constrained")
sent = te[te <= T_SNAP]
for t0 in sent:                                    # crest circles at T_SNAP
    r = C * (T_SNAP - t0)
    if r < 45:
        ax.add_patch(plt.Circle((source_x(t0), 0), r, fill=False, color="C0", lw=0.9))
ax.plot(source_x(T_SNAP), 0, "o", color="C1", ms=8, label="source")
ax.plot(LX, LY, "o", color="C2", ms=7, label="listener")
if M > 1:                                           # Mach cone: half-angle asin(1/M)
    th, D = np.arcsin(1 / M), T_SNAP * np.sqrt(V**2 - C**2)
    xs = source_x(T_SNAP)
    for s in (1, -1):
        ax.plot([xs, xs - D * np.cos(th)], [0, s * D * np.sin(th)], "--", color="C7", lw=1.8)
ax.set(xlim=(-12, 12), ylim=(-6, 6), aspect="equal", xlabel="x (m)", ylabel="y (m)",
       title=f"crests at t = {T_SNAP * 1000:.0f} ms, Mach {M:.2f}")
ax.legend(fontsize=8, loc="upper left")

ok = f_line < 4 * F * 3
bx.plot(t_line[ok], f_line[ok], color="C0", lw=1.6, label="formula f / |1 - (v/c) cos α|")
bx.plot(t_mid, f_meas, ".", color="C2", ms=3, label="measured from crest arrivals")
bx.axhline(F, color="k", ls="--", lw=1, label="source frequency")
top = max(1.6 * F, 1.25 * F / (1 - M)) if M < 0.97 else 3.2 * F
bx.set(xlim=(0, t_max), ylim=(0, top), xlabel="time (s)", ylabel="pitch heard (Hz)",
       title="listener 4 m from the path")
bx.legend(fontsize=8)

print(f"Mach number v/c = {M:.3f}")
if M < 1:
    print(f"spacing ahead (c - v)/f = {(C - V) / F:.3f} m, pitch ahead f c/(c - v) = {F * C / (C - V):.1f} Hz")
else:
    print(f"Mach cone half-angle asin(1/M) = {np.degrees(np.arcsin(1 / M)):.1f} degrees")
print(f"spacing behind (c + v)/f = {(C + V) / F:.3f} m, pitch behind f c/(c + v) = {F * C / (C + V):.1f} Hz")
print(f"first sound reaches the listener at {arrive.min():.4f} s; first measured pitch {f_meas[0]:.1f} Hz")
plt.show()
