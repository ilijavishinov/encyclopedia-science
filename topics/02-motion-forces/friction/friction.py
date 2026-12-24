"""Friction: static and kinetic.
A crate on a level floor is pulled with a force that grows steadily. Static friction matches the pull up to
mu_s N; then the crate slips and the smaller kinetic friction mu_k N acts. Stepped in time with a simple loop."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
MU_S = 0.5      # static coefficient (wood on wood 0.5, rubber on dry concrete 1.0, shoes on ice 0.1, Teflon 0.04)
MU_K = 0.3      # kinetic coefficient (0.3, 0.7, 0.05, 0.04); capped at MU_S
MASS = 20.0     # kg (5 .. 100)
RATE = 20.0     # N/s, how fast the pull grows (5 .. 100)
G = 9.81        # m/s^2
STEPS = 200_000  # time steps of the run

mu_k = min(MU_K, MU_S)
N = MASS * G                        # normal force on a level floor
f_s_max, f_k = MU_S * N, mu_k * N
t_end = 1.5 * f_s_max / RATE
DT = t_end / STEPS

ts = np.arange(0, t_end + DT / 2, DT)
pull = RATE * ts
friction, speed = np.zeros_like(ts), np.zeros_like(ts)
v, stuck = 0.0, True
for i, F in enumerate(pull):
    if stuck and F > f_s_max:       # the pull beats the static limit: the crate slips
        stuck, t_slip = False, ts[i]
    if stuck:
        friction[i] = F             # static friction is exactly as large as needed
    else:
        friction[i] = f_k
        v += (F - f_k) / MASS * DT  # Newton's second law with the kinetic friction
    speed[i] = v

fig, (ax, bx) = plt.subplots(1, 2, figsize=(10, 4.2), layout="constrained")
ax.plot(pull, friction, "k", lw=2.5, label="friction on the crate")
ax.axhline(f_s_max, color="C2", ls="--", label=f"static limit μs N = {f_s_max:.2f} N")
ax.axhline(f_k, color="C3", ls="--", label=f"kinetic μk N = {f_k:.2f} N")
ax.set(xlabel="applied pull F (N)", ylabel="friction force (N)", ylim=(0, 1.25 * f_s_max),
       title=f"{MASS:g} kg crate, μs = {MU_S:g}, μk = {mu_k:g}")
ax.legend()
bx.plot(ts, speed, "C0", lw=2.5)
bx.axvline(t_slip, color="0.6", ls="--")
bx.text(t_slip, 0.95 * speed.max(), "  slip", color="0.4")
bx.set(xlabel="time t (s)", ylabel="speed (m/s)", title="stuck, then sliding")

i_after = np.searchsorted(ts, t_slip) + 1
print(f"normal force N = {N:.2f} N; max static friction = {f_s_max:.2f} N; kinetic friction = {f_k:.2f} N")
print(f"slips at t = {t_slip:.2f} s (pull {RATE * t_slip:.2f} N); "
      f"acceleration just after = {(pull[i_after] - f_k) / MASS:.2f} m/s^2")
print(f"at the end (pull {pull[-1]:.2f} N): speed = {speed[-1]:.2f} m/s")
plt.show()
