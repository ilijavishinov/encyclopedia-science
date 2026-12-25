"""Phase changes and latent heat.
A steady heater warms ice, melts it, warms the water, boils it and warms the steam. The energy balance P t gives the
temperature at every moment: it rises while one phase warms and stays flat while the phase changes."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
POWER = 500.0    # heater power in W (50 .. 2000)
MASS_G = 100.0   # mass of ice in g (10 .. 1000)
T0 = -20.0       # start temperature of the ice in °C (-40 .. 0)

# water at normal air pressure (101.325 kPa)
C_ICE, C_WATER, C_STEAM = 2090.0, 4180.0, 2080.0   # specific heats in J/(kg K)
LF, LV = 333.55e3, 2256.4e3                         # latent heats of melting and boiling in J/kg
T_END = 120.0
m = MASS_G / 1000

# the five parts of the heating: (name, energy needed in J, start and end temperature in °C)
parts = [
    ("warm ice", m * C_ICE * (0 - T0), T0, 0.0),
    ("melt", m * LF, 0.0, 0.0),
    ("warm water", m * C_WATER * 100, 0.0, 100.0),
    ("boil", m * LV, 100.0, 100.0),
    ("warm steam", m * C_STEAM * (T_END - 100), 100.0, T_END),
]
Q = np.array([p[1] for p in parts])
E_corner = np.r_[0, np.cumsum(Q)]                   # energy at the start and end of each part
T_corner = np.array([T0, 0, 0, 100, 100, T_END])


def temperature(E):
    """Temperature after the heater has delivered energy E (J): linear inside each part."""
    return np.interp(E, E_corner, T_corner)


def fractions(E):
    """Fractions of ice and steam after energy E."""
    ice = 1 - np.clip((E - E_corner[1]) / Q[1], 0, 1)
    steam = np.clip((E - E_corner[3]) / Q[3], 0, 1)
    return ice, steam


t = np.linspace(0, E_corner[-1] / POWER, 2000)
E = POWER * t
T = temperature(E)
ice, steam = fractions(E)

fig, (ax, bx) = plt.subplots(1, 2, figsize=(12, 4), layout="constrained", gridspec_kw={"width_ratios": [1.6, 1]})
ax.plot(t, T, color="C3", lw=2.2)
ax.set(xlabel="time (s)", ylabel="temperature (°C)", title=f"{MASS_G:g} g of ice at {T0:g} °C, {POWER:g} W heater")
ax2 = ax.twinx()
ax2.plot(t, 100 * ice, color="C0", lw=1.2, ls="--", label="ice")
ax2.plot(t, 100 * (1 - ice - steam), color="C2", lw=1.2, ls="--", label="liquid water")
ax2.plot(t, 100 * steam, color="C1", lw=1.2, ls="--", label="steam")
ax2.set(ylabel="share of the mass (%)", ylim=(0, 110))
ax2.legend(fontsize=8, loc="center right")
colors = ["C4" if name in ("melt", "boil") else "C5" for name, *_ in parts]
bx.bar([p[0] for p in parts], Q / 1000, color=colors)
for k, q in enumerate(Q):
    bx.text(k, q / 1000, f"{q / 1000:.1f} kJ", ha="center", va="bottom", fontsize=8)
bx.set(ylabel="energy (kJ)", title="latent (phase change) and sensible (warming) heat")
bx.tick_params(axis="x", labelsize=8)

for (name, q, *_) in parts:
    print(f"{name:>10}: {q / 1000:7.2f} kJ, {q / POWER:7.1f} s")
print(f"boiling / melting = {Q[3] / Q[1]:.2f}; boiling / warming the water = {Q[3] / Q[2]:.2f}")
print(f"whole run {E_corner[-1] / POWER:.1f} s, {E_corner[-1] / 1000:.1f} kJ")
plt.show()
