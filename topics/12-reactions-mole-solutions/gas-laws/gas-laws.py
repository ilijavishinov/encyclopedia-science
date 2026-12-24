"""Gas laws and molar volume.
Computes the state of an ideal gas from pV = nRT, draws Boyle's, Charles's, Gay-Lussac's and Avogadro's laws as
the special cases with two quantities held fixed, and splits the pressure of a mixture into partial pressures."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
GAS = "n2"          # "n2" (nitrogen), "air" (dry air), "hen2" (half helium, half nitrogen)
N_MOL = 1.0         # amount of gas in mol (0.1 .. 2)
T = 273.15          # temperature in K (100 .. 600)
PISTON = "locked"   # "locked": you set V; "free": the outside presses with 1 bar
V = 22.71           # volume in L (2 .. 60), used when the piston is locked

R = 8.314462618     # molar gas constant, J/(mol K) (CODATA 2022, exact)
P_OUT, V_MAX = 100.0, 60.0          # outside pressure on a free piston (kPa); the piston's top stop (L)
MOLAR_MASS = {"N2": 28.014, "O2": 31.998, "Ar": 39.948, "CO2": 44.009, "He": 4.0026}   # g/mol
MIX = {"n2": {"N2": 1.0}, "air": {"N2": 0.7808, "O2": 0.2095, "Ar": 0.0093, "CO2": 0.0004},
       "hen2": {"He": 0.5, "N2": 0.5}}   # mole fractions


def pressure(n, temp, vol):
    """kPa from pV = nRT with V in litres (J/L = kPa)."""
    return n * R * temp / vol


vol = V if PISTON == "locked" else float(np.clip(N_MOL * R * T / P_OUT, 2, V_MAX))
p = pressure(N_MOL, T, vol)
mix = MIX[GAS]
mass = N_MOL * sum(x * MOLAR_MASS[g] for g, x in mix.items())
p_hold = P_OUT if PISTON == "free" else p      # the pressure held fixed for Charles's and Avogadro's laws

fig, axs = plt.subplots(2, 2, figsize=(9, 7), layout="constrained")
vs, ts, ns = np.linspace(2, 60, 300), np.linspace(0, 650, 300), np.linspace(0, 2.1, 300)
laws = [(axs[0, 0], vs, pressure(N_MOL, T, vs), (vol, p), "volume V (L)", "pressure p (kPa)", "Boyle: n, T fixed"),
        (axs[0, 1], ts, N_MOL * R * ts / p_hold, (T, vol), "absolute temperature T (K)", "volume V (L)", "Charles: n, p fixed"),
        (axs[1, 0], ts, pressure(N_MOL, ts, vol), (T, p), "absolute temperature T (K)", "pressure p (kPa)",
         "Gay-Lussac: n, V fixed"),
        (axs[1, 1], ns, ns * R * T / p_hold, (N_MOL, vol), "amount of gas n (mol)", "volume V (L)", "Avogadro: p, T fixed")]
for ax, x, y, now, xl, yl, title in laws:
    measured = x >= 100 if "temperature" in xl else np.ones_like(x, bool)
    ax.plot(x[measured], y[measured], "C6", lw=2, label="the law")
    if not measured.all():
        ax.plot(x[~measured], y[~measured], "C6", ls="--", lw=1.2, label="extended to 0 K")
    ax.plot(*now, "o", color="C2", ms=7, label="now")
    ax.set(xlabel=xl, ylabel=yl, title=title, xlim=(0, x[-1]), ylim=(0, min(y.max(), 6 * max(now[1], 1)) * 1.05))
    ax.legend(fontsize=8)

print(f"pressure: {p:.1f} kPa ({p / 101.325:.3f} atm); volume: {vol:.2f} L; temperature: {T:.2f} K")
print(f"molar volume V/n: {vol / N_MOL:.3f} L/mol; pV/(nT): {p * vol / (N_MOL * T):.3f} J/(mol K); mass: {mass:.2f} g")
print("partial pressures: " + ", ".join(f"{g} {x * p:.2f} kPa" for g, x in mix.items()))
for label, temp, pr in (("0 C, 1 bar", 273.15, 100), ("0 C, 1 atm", 273.15, 101.325), ("25 C, 1 bar", 298.15, 100)):
    print(f"molar volume at {label}: {R * temp / pr:.3f} L/mol")
plt.show()
