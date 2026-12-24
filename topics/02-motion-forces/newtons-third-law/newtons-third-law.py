"""Newton's third law: two skaters push off.
While their hands touch, the same force acts on each skater in opposite directions; SciPy's ODE solver
integrates both motions, and the momenta come out equal and opposite."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# --- knobs (same as on the page) ---
M_A = 80.0          # kg, skater A (20 .. 120)
M_B = 40.0          # kg, skater B (20 .. 120)
PARTNER = "skater"  # "skater" or "wall" (the wall is fixed to the Earth)
F_PUSH = 200.0      # N, force while the hands touch (50 .. 400)
T_PUSH = 0.4        # s, how long the push lasts (0.1 .. 1)
T_END = 3.0         # s
M_EARTH = 5.972e24  # kg, NASA Earth fact sheet

m_b = M_EARTH if PARTNER == "wall" else M_B


def push(t):
    """Size of the interaction force: constant while the hands touch, zero afterwards."""
    return F_PUSH if t < T_PUSH else 0.0


def rhs(t, s):
    """State s = (xA, vA, xB, vB). The force on A is -F (to the left), the force on B is +F."""
    f = push(t)
    return [s[1], -f / M_A, s[3], f / m_b]


# integrate the push and the glide separately, so the solver never steps across the moment the hands part
tol = dict(rtol=1e-10, atol=[1e-12, 1e-12, 1e-12, 1e-30])
s1 = solve_ivp(rhs, (0, T_PUSH), [-0.35, 0.0, 0.35, 0.0], dense_output=True, **tol)
s2 = solve_ivp(rhs, (T_PUSH, T_END), s1.y[:, -1], dense_output=True, **tol)
ts = np.linspace(0, T_END, 301)
xa, va, xb, vb = np.where(ts < T_PUSH, s1.sol(np.minimum(ts, T_PUSH)), s2.sol(np.maximum(ts, T_PUSH)))
force_on_a = np.array([-push(t) for t in ts])
force_on_b = -force_on_a                          # the third law: same size, opposite direction

fig, (ax, bx) = plt.subplots(1, 2, figsize=(10, 4.2), layout="constrained")
ax.plot(ts, force_on_a, "C3", lw=2.5, label="force on A (by B)")
ax.plot(ts, force_on_b, "C4", lw=2.5, ls="--", label="force on B (by A)")
ax.axhline(0, color="0.6", lw=1)
ax.set(xlabel="time t (s)", ylabel="force (N)", title="an interaction pair: always equal and opposite")
ax.legend()
bx.plot(ts, va, "C0", lw=2.5, label=f"skater A, {M_A:g} kg")
bx.plot(ts, vb, "C1", lw=2.5, label="the Earth" if PARTNER == "wall" else f"skater B, {M_B:g} kg")
bx.axvspan(0, T_PUSH, color="C3", alpha=0.12, label="push")
bx.axhline(0, color="0.6", lw=1)
bx.set(xlabel="time t (s)", ylabel="velocity (m/s)", title="same force, different accelerations")
bx.legend()

p_a, p_b = M_A * va[-1], m_b * vb[-1]
other = "the wall" if PARTNER == "wall" else "B"
print(f"force on A = {F_PUSH:.0f} N to the left, force on {other} = {F_PUSH:.0f} N to the right")
print(f"acceleration of A = {F_PUSH / M_A:.2f} m/s^2, of {'the Earth' if PARTNER == 'wall' else 'B'} = {F_PUSH / m_b:.3g} m/s^2")
print(f"velocity after the push: A = {va[-1]:+.2f} m/s, partner = {vb[-1]:+.3g} m/s")
total = 0.0 if abs(p_a + p_b) < 1e-9 else p_a + p_b
print(f"momentum: A = {p_a:+.1f} kg m/s, partner = {p_b:+.1f} kg m/s, total = {total:.1f} kg m/s")
plt.show()
