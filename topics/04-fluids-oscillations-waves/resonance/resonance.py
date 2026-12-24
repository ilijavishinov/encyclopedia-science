"""Driven oscillations and resonance.
A block on a spring with a damper is pushed by a force F0 cos(2 pi f t). For many frequencies f we step
the motion with RK4 until its own rhythm has died away, and compare amplitude and lag with the formulas."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
F_PUSH = 1.0     # frequency of the push in Hz (0.2 .. 2.5)
F0 = 0.20        # strength of the push in N (0.05 .. 0.3)
B = 0.4          # damping in kg/s (0.2 .. 3)

M, K, DT = 0.5, 20.0, 0.002                  # kg, N/m, s
F_NAT = np.sqrt(K / M) / (2 * np.pi)         # natural frequency (Hz)


def amplitude(f):
    """Steady amplitude (m) from the formula."""
    w = 2 * np.pi * f
    return F0 / np.hypot(K - M * w**2, B * w)


def lag(f):
    """Steady lag of the block behind the push, in degrees (0 .. 180)."""
    w = 2 * np.pi * f
    return np.degrees(np.arctan2(B * w, K - M * w**2))


def simulate(f, t_run):
    """RK4 from rest. f may be an array: then all oscillators are stepped side by side."""
    w = 2 * np.pi * np.atleast_1d(f)
    n = int(round(t_run / DT))
    x, v = np.zeros((n + 1, len(w))), np.zeros((n + 1, len(w)))

    def acc(x, v, t):
        return (F0 * np.cos(w * t) - K * x - B * v) / M

    for i in range(n):
        t, x0, v0 = i * DT, x[i], v[i]
        a1 = acc(x0, v0, t)
        v2 = v0 + 0.5 * DT * a1
        a2 = acc(x0 + 0.5 * DT * v0, v2, t + 0.5 * DT)
        v3 = v0 + 0.5 * DT * a2
        a3 = acc(x0 + 0.5 * DT * v2, v3, t + 0.5 * DT)
        v4 = v0 + DT * a3
        a4 = acc(x0 + DT * v3, v4, t + DT)
        x[i + 1] = x0 + DT * (v0 + 2 * v2 + 2 * v3 + v4) / 6
        v[i + 1] = v0 + DT * (a1 + 2 * a2 + 2 * a3 + a4) / 6
    return np.arange(n + 1) * DT, x, v


def measure(t, x, f):
    """Amplitude and lag from the last whole cycle: compare x with cos and sin of the push."""
    last = t > t[-1] - 1 / f
    phase = 2 * np.pi * f * t[last]
    c, s = 2 * np.mean(x[last] * np.cos(phase)), 2 * np.mean(x[last] * np.sin(phase))
    return np.hypot(c, s), np.degrees(np.arctan2(s, c))


freqs = np.append(np.round(np.arange(0.2, 2.501, 0.1), 2), F_PUSH)
t, X, V = simulate(freqs, 9 * 2 * M / B + 2 / freqs.min())
A_meas, lag_meas = np.array([measure(t, X[:, j], f) for j, f in enumerate(freqs)]).T
x, v = X[:, -1], V[:, -1]
last = t > t[-1] - 1 / F_PUSH
power_in = np.mean(F0 * np.cos(2 * np.pi * F_PUSH * t[last]) * v[last])
power_out = np.mean(B * v[last] ** 2)

fig, axes = plt.subplot_mosaic([["a", "a"], ["b", "c"]], figsize=(8, 6), layout="constrained")
ax, bx, cx = axes["a"], axes["b"], axes["c"]
ax.plot(t, x * 100, "C0", lw=1.8, label="position")
ax.plot(t, F0 / K * 100 * np.cos(2 * np.pi * F_PUSH * t), "C1", lw=1, label="push, as F/k")
ax.set(xlim=(0, 14), xlabel="time t (s)", ylabel="position x (cm)",
       title=f"push of {F0:g} N at {F_PUSH:g} Hz, b = {B:g} kg/s")
ax.legend(loc="upper left", fontsize=8)
fs = np.linspace(0.01, 2.5, 600)
bx.plot(fs, amplitude(fs) * 100, "C0", label="formula")
bx.plot(freqs, A_meas * 100, "o", color="C1", ms=4, label="simulation")
bx.axvline(F_NAT, color="0.5", ls=":", lw=1)
bx.set(xlabel="frequency of the push (Hz)", ylabel="amplitude (cm)")
bx.legend(fontsize=8)
cx.plot(fs, lag(fs), "C0")
cx.plot(freqs, lag_meas, "o", color="C1", ms=4)
cx.axvline(F_NAT, color="0.5", ls=":", lw=1)
cx.set(xlabel="frequency of the push (Hz)", ylabel="lag (degrees)", yticks=[0, 90, 180])

print(f"natural frequency: {F_NAT:.3f} Hz, quality factor Q: {np.sqrt(K * M) / B:.2f}")
print(f"steady amplitude at {F_PUSH:g} Hz: formula {amplitude(F_PUSH) * 100:.2f} cm, "
      f"measured {A_meas[-1] * 100:.2f} cm")
print(f"that is {amplitude(F_PUSH) * K / F0:.2f} times the "
      f"{F0 / K * 100:.2f} cm shift F0/k of a steady force")
print(f"lag: formula {lag(F_PUSH):.1f} degrees, measured {lag_meas[-1]:.1f} degrees")
print(f"power from the push: {power_in * 1000:.1f} mW, lost in the damper: {power_out * 1000:.1f} mW")
plt.show()
