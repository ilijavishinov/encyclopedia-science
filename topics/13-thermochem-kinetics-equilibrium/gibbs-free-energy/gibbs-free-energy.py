"""Entropy and Gibbs free energy.
Builds each reaction's dH and dS from standard formation enthalpies and entropies (products minus reactants),
then draws dG = dH - T dS against temperature, finds the switch-over temperature and the equilibrium constant."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
REACTION = "ice"   # "ice", "boil", "lime", "nh3", "cold", "diam"
T = 263.0          # temperature in K (1 .. 2000)

R = 8.314462618    # molar gas constant, J/(mol K), exact (CODATA 2018)
# standard formation enthalpy (kJ/mol) and entropy (J/(mol K)) at 25 C; OpenStax Chemistry 2e appendix G,
# calcite from the NBS tables (CRC Handbook)
DATA = {"H2O(l)": (-285.83, 70.0), "H2O(g)": (-241.82, 188.8), "CaCO3(s)": (-1207.6, 91.7),
        "CaO(s)": (-634.9, 38.1), "CO2(g)": (-393.51, 213.8), "N2(g)": (0.0, 191.6), "H2(g)": (0.0, 130.7),
        "NH3(g)": (-45.9, 192.8), "NH4NO3(s)": (-365.56, 151.08), "NH4+(aq)": (-132.5, 113.4),
        "NO3-(aq)": (-205.0, 146.4), "C(diamond)": (1.89, 2.38), "C(graphite)": (0.0, 5.740)}
REACTIONS = {   # name: ({reactant: coefficient}, {product: coefficient})
    "boil": ("water boiling", {"H2O(l)": 1}, {"H2O(g)": 1}),
    "lime": ("limestone to lime", {"CaCO3(s)": 1}, {"CaO(s)": 1, "CO2(g)": 1}),
    "nh3": ("ammonia synthesis", {"N2(g)": 1, "H2(g)": 3}, {"NH3(g)": 2}),
    "cold": ("cold pack (NH4NO3 dissolving)", {"NH4NO3(s)": 1}, {"NH4+(aq)": 1, "NO3-(aq)": 1}),
    "diam": ("diamond to graphite", {"C(diamond)": 1}, {"C(graphite)": 1}),
}


def dH_dS(key):
    """Products minus reactants (Hess's law for dH, the same bookkeeping for dS)."""
    if key == "ice":
        return "ice melting", 6.01, 22.0           # enthalpy of fusion 6.01 kJ/mol; dS = 6010 J / 273.15 K
    name, reac, prod = REACTIONS[key]
    h = sum(n * DATA[s][0] for s, n in prod.items()) - sum(n * DATA[s][0] for s, n in reac.items())
    s_ = sum(n * DATA[s][1] for s, n in prod.items()) - sum(n * DATA[s][1] for s, n in reac.items())
    return name, h, s_


def gibbs(dH, dS, temp):
    return dH - temp * dS / 1000              # kJ/mol


name, dH, dS = dH_dS(REACTION)
Ts = dH * 1000 / dS if dS != 0 and dH * 1000 / dS > 0 else np.nan
Tmax = max(T * 1.15, np.clip(2.2 * Ts, 400, 2000) if np.isfinite(Ts) and Ts < 2000 else 1500)
temps = np.linspace(0, Tmax, 400)

fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4.3), layout="constrained")
ax.plot(temps, gibbs(dH, dS, temps), "C0", lw=3, label="ΔG = ΔH − TΔS")
ax.axhline(dH, color="C1", ls="--", label="ΔH")
ax.plot(temps, -temps * dS / 1000, "C6:", label="−TΔS")
ax.axhline(0, color="0.6", lw=1)
ax.plot(T, gibbs(dH, dS, T), "o", color="C2" if gibbs(dH, dS, T) < 0 else "C7", ms=9)
if np.isfinite(Ts) and Ts <= Tmax:
    ax.axvline(Ts, color="0.6", ls=":", label=f"switch at {Ts:.1f} K")
ax.set(xlabel="temperature T (K)", ylabel="energy (kJ/mol)", title=name)
ax.legend(fontsize=8)

for key in ["ice"] + list(REACTIONS):         # all six reactions as ln K against 1/T (van 't Hoff lines)
    n, h, s_ = dH_dS(key)
    tt = np.linspace(200, 2000, 300)
    bx.plot(1000 / tt, -gibbs(h, s_, tt) * 1000 / (R * tt), lw=3 if key == REACTION else 1.2, label=n)
bx.axhline(0, color="0.6", lw=1)
bx.set(xlabel="1000 / T (1/K)", ylabel="ln K", ylim=(-60, 60), title="ln K = −ΔG°/RT")
bx.legend(fontsize=7)

g = gibbs(dH, dS, T)
s_surr = -dH * 1000 / T
print(f"{name}: dH = {dH:.2f} kJ/mol, dS = {dS:.2f} J/(mol K)")
print(f"at T = {T:g} K: dG = {g:+.2f} kJ/mol -> {'runs by itself' if g < 0 else 'does not run by itself'}")
print(f"entropy: chemicals {dS:+.2f}, surroundings {s_surr:+.2f}, total {dS + s_surr:+.2f} J/(mol K)")
print(f"equilibrium constant K = exp(-dG/RT) = {np.exp(-g * 1000 / (R * T)):.3g}")
print(f"switch temperature dH/dS = {Ts:.1f} K" if np.isfinite(Ts) else "no switch temperature (dH and dS have opposite signs)")
plt.show()
