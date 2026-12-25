"""Diffusion, random walks and Brownian motion.
Grains in water make random steps with a spread set by Einstein's relation D = kT / (6 pi eta r); their mean square
displacement grows as 4 D t, and fitting it gives back Boltzmann's constant, as Jean Perrin did."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
T_C = 20.0         # temperature in °C (0 .. 90)
R_UM = 0.5         # grain radius in µm (0.1 .. 2)
ETA = 1.002        # viscosity of the liquid in mPa s (0.3 .. 5); water at 20 °C: 1.002
WATER = False      # True: use the viscosity of water at T_C instead of ETA
SEED = 1905

KB, RGAS = 1.380649e-23, 8.314462618          # J/K (exact), J/(mol K)
NG, DT, T_MAX = 200, 0.05, 60.0               # grains, time step (s), duration (s)
water_t = np.array([0, 10, 20, 30, 40, 50, 60, 70, 80, 90])
water_eta = np.array([1.792, 1.306, 1.002, 0.797, 0.653, 0.547, 0.466, 0.404, 0.354, 0.314])   # mPa s

T = T_C + 273.15
eta = np.interp(T_C, water_t, water_eta) if WATER else ETA
D = KB * T / (6 * np.pi * eta * 1e-3 * R_UM * 1e-6) * 1e12   # Einstein's relation, in µm²/s

rng = np.random.default_rng(SEED)
n = int(round(T_MAX / DT))
steps = rng.normal(0, np.sqrt(2 * D * DT), size=(NG, n, 2))  # independent steps along x and y
pos = np.concatenate([np.zeros((NG, 1, 2)), np.cumsum(steps, axis=1)], axis=1)
t = np.arange(n + 1) * DT
msd = np.mean(np.sum(pos**2, axis=2), axis=0)                # mean square displacement from the start
D_fit = np.sum(t * msd) / np.sum(t * t) / 4                   # straight line through the origin: <r²> = 4 D t
k_fit = 6 * np.pi * eta * 1e-3 * R_UM * 1e-6 * D_fit * 1e-12 / T

fig, (ax, bx) = plt.subplots(1, 2, figsize=(12, 4.4), layout="constrained")
ax.plot(pos[1:, -1, 0], pos[1:, -1, 1], "o", color="C0", ms=3, label=f"{NG - 1} grains at {T_MAX:g} s")
ax.plot(pos[0, :, 0], pos[0, :, 1], color="C1", lw=1, label="one grain's path")
phi = np.linspace(0, 2 * np.pi, 200)
ax.plot(np.sqrt(msd[-1]) * np.cos(phi), np.sqrt(msd[-1]) * np.sin(phi), color="C2", lw=2, label="measured rms spread")
r_th = np.sqrt(4 * D * T_MAX)
ax.plot(r_th * np.cos(phi), r_th * np.sin(phi), "k--", lw=1.2, label="sqrt(4 D t)")
ax.set(aspect="equal", xlabel="x (µm)", ylabel="y (µm)", title="seen through the microscope")
ax.legend(fontsize=8, loc="upper right")
bx.plot(t[::10], msd[::10], "o", color="C2", ms=3, label="measured <r²>")
bx.plot(t, 4 * D * t, "k--", lw=1.2, label="4 D t, Einstein")
bx.plot(t, 4 * D_fit * t, color="C3", lw=1.4, label="straight-line fit")
bx.set(xlabel="time t (s)", ylabel="<r²> (µm²)")
bx.legend(fontsize=8)

print(f"viscosity {eta:.3f} mPa s; D = kT/(6 pi eta r) = {D:.3f} µm²/s; fitted D = {D_fit:.3f} µm²/s")
print(f"rms spread after {T_MAX:g} s: {np.sqrt(msd[-1]):.2f} µm (sqrt(4Dt) = {r_th:.2f} µm)")
print(f"Boltzmann constant from the fit: {k_fit:.3e} J/K; Avogadro R/k = {RGAS / k_fit:.3e} per mol")
plt.show()
