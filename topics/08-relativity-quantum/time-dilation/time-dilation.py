"""Time dilation and length contraction.
Computes the Lorentz factor, the trip times on Earth's and the ship's clocks, the contracted distance, and how many
of 563 muons survive a fall at the chosen speed, with and without time dilation (random decays, seeded)."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
BETA = 0.9        # speed as a fraction of the speed of light (0 .. 0.999)
D = 4.25          # trip distance in light years, Earth frame (0.1 .. 50); Proxima Centauri is 4.25 ly away
H = 1900.0        # muons' starting height above the detector in m (200 .. 15000)
SEED = 11

C = 299792458.0         # speed of light, m/s (exact)
TAU = 2.1969811e-6      # muon mean lifetime at rest, s (Particle Data Group)
N0 = 563                # muons per hour at the top of Mount Washington (Frisch and Smith)
SHIP = 100.0            # ship length at rest, m


def gamma(beta):
    return 1 / np.sqrt(1 - beta**2)


b = max(BETA, 1e-6)
g = gamma(BETA)
t_earth = D / b                 # years: distance in light years / speed in c
t_ship = t_earth / g
t_fall = H / (b * C)            # s, Earth frame

rng = np.random.default_rng(SEED)
t_decay = rng.exponential(TAU, N0)          # each muon's decay time on its own clock
arrive_rel = np.sum(t_decay * g >= t_fall)  # moving clocks run slow: decays happen at gamma * t in Earth time
arrive_newton = np.sum(t_decay >= t_fall)

fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4), layout="constrained")
betas = np.linspace(0, 0.9995, 500)
ax.plot(betas, gamma(betas), "C6", lw=2, label="γ = 1/√(1 − v²/c²)")
ax.plot(BETA, g, "o", color="C6", ms=8)
ax.axhline(1, color="0.6", ls="--", lw=1)
ax.set(xlabel="speed v / c", ylabel="Lorentz factor γ", ylim=(0, max(12, 1.1 * g)),
       title=f"{D:g} ly at {BETA:g}c: Earth {t_earth:.2f} yr, ship {t_ship:.2f} yr")
ax.legend(loc="upper left")

heights = np.linspace(0, H, 200)
t_at = (H - heights) / (b * C)
bx.plot(heights, N0 * np.exp(-t_at / (g * TAU)), "C2", lw=2.5, label="with time dilation")
bx.plot(heights, N0 * np.exp(-t_at / TAU), "C7", lw=2.5, label="without (Newton)")
bx.plot([0, 0], [arrive_rel, arrive_newton], "ko", ms=6, label="one random run")
bx.invert_xaxis()
bx.set(xlabel="height above the detector (m)", ylabel="muons still alive", ylim=(0, N0 * 1.05),
       title=f"{N0} muons falling from {H:g} m at {BETA:g}c")
bx.legend()

print(f"Lorentz factor gamma = {g:.4f}")
print(f"trip: Earth clock {t_earth:.2f} years, ship clock {t_ship:.2f} years; distance for the crew {D / g:.2f} ly")
print(f"ship length seen from Earth: {SHIP / g:.1f} m")
print(f"muons' fall: {t_fall * 1e6:.2f} us on Earth clocks, {t_fall / g * 1e6:.2f} us on the muons' clocks")
print(f"expected arrivals: {N0 * np.exp(-t_fall / (g * TAU)):.0f} with time dilation, {N0 * np.exp(-t_fall / TAU):.1f} without")
print(f"this random run: {arrive_rel} with, {arrive_newton} without")
plt.show()
