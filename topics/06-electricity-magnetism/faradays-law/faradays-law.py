"""Electromagnetic induction: Faraday's and Lenz's laws.
A small magnet (a point dipole) is pushed at constant speed along the axis of a short coil; the script computes the
flux through the coil, the induced voltage -N dPhi/dt, the current, the braking force and the heat."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
M = 0.75          # magnetic moment of the magnet in A m^2 (0.1 .. 2)
N = 200           # number of turns (10 .. 1000)
SPEED = 1.0       # speed of the magnet in m/s (0.05 .. 3)
CLOSED = True     # circuit closed (current flows) or open

MU0 = 1.25663706127e-6                                    # vacuum permeability, N/A^2 (CODATA 2022)
A = 0.02                                                  # coil radius, m
ZS = 0.15                                                 # the magnet starts 15 cm before the coil and ends 15 cm after
R_TURN = 1.68e-8 * 2 * np.pi * A / (np.pi * 1e-4**2)      # ohm per turn: copper wire 0.2 mm thick
R = N * R_TURN


def flux1(z):
    """Flux through one circular turn from a point dipole on the axis, a distance z from the turn's centre."""
    return MU0 * M * A**2 / (2 * (A**2 + z**2) ** 1.5)


def dflux1_dz(z):
    """Slope of the flux curve: how fast the flux through one turn changes per metre of travel."""
    return -3 * MU0 * M * A**2 * z / (2 * (A**2 + z**2) ** 2.5)


t = np.linspace(0, 2 * ZS / SPEED, 1201)
z = -ZS + SPEED * t
linkage = N * flux1(z)                  # N Phi, Wb
emf = -N * dflux1_dz(z) * SPEED         # Faraday: -N dPhi/dt, with dPhi/dt = (dPhi/dz)(dz/dt)
current = emf / R if CLOSED else np.zeros_like(emf)
force = emf * current / SPEED           # braking force: power in the coil = force x speed
heat = np.trapezoid(emf * current, t)
first = z <= 0
area = np.trapezoid(emf[first], t[first])

fig, (ax, bx) = plt.subplots(2, 1, figsize=(7.5, 5.5), layout="constrained", sharex=True)
ax.plot(t * 1000, linkage * 1000, "C6", lw=2.5, label="flux through all turns, NΦ")
ax.set(ylabel="NΦ (mWb)", title=f"magnet {M:g} A·m², {N} turns, {SPEED:g} m/s")
ax.legend(loc="upper left")
bx.plot(t * 1000, emf, "C1", lw=2.5, label="induced voltage = −N dΦ/dt")
bx.axhline(0, color="0.6", lw=1)
bx.set(xlabel="time (ms)", ylabel="voltage (V)")
if CLOSED:
    b2 = bx.twinx()
    b2.plot(t * 1000, force * 1000, "C7", lw=1.2, ls="--", label="braking force on the magnet")
    b2.set_ylabel("braking force (mN)")
    b2.legend(loc="lower right")
bx.legend(loc="upper left")

k = np.argmax(np.abs(emf))
print(f"peak voltage {abs(emf[k]):.3f} V, with the magnet at {z[k] * 100:+.1f} cm")
print(f"area of the first pulse {abs(area) * 1000:.2f} mWb (N Phi_max = {N * flux1(0) * 1000:.2f} mWb)")
print(f"coil resistance {R:.1f} ohm")
if CLOSED:
    print(f"peak current {np.max(np.abs(current)) * 1000:.1f} mA, peak braking force {np.max(force) * 1000:.2f} mN")
    print(f"heat from the whole pass {heat * 1000:.3f} mJ")
plt.show()
