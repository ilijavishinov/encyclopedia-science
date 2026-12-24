"""The pH scale and water's self-ionisation.
Solves [H3O+][OH-] = Kw together with the charge balance for a strong acid or base in water, with Kw(T) from
the IAPWS formula (Bandura and Lvov 2006) and water's density from Kell (1975), at 0.1 MPa."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
KIND = "acid"     # "water" (nothing added), "acid" (strong acid, HCl) or "base" (strong base, NaOH)
LOG_C = -3.0      # concentration added, log10 of mol/L (-10 .. 0)
T_C = 25.0        # temperature in degrees Celsius (0 .. 100)


def water_density(t):
    """Density of liquid water at 1 atm in kg/m^3 (Kell 1975), t in degrees Celsius."""
    num = (999.83952 + 16.945176 * t - 7.9870401e-3 * t**2 - 46.170461e-6 * t**3
           + 105.56302e-9 * t**4 - 280.54253e-12 * t**5)
    return num / (1 + 16.879850e-3 * t)


def pkw(t):
    """-log10 of the ionic product of water (Bandura and Lvov 2006, model II)."""
    T, D, n = t + 273.15, water_density(t) / 1000, 6          # density in g/cm^3
    Z = D * np.exp(-0.864671 + 8659.19 / T - 22786.2 / T**2 * D ** (2 / 3))
    p_gas = 0.61415 + 48251.33 / T - 67707.93 / T**2 + 10102100 / T**3
    return (-2 * n * (np.log10(1 + Z) - Z / (Z + 1) * D * (0.642044 - 56.8534 / T - 0.375754 * D))
            + p_gas + 2 * np.log10(18.015268 / 1000))


def solve(kind, c, t):
    """[H3O+] and [OH-] in mol/L: charge balance [H3O+] - [OH-] = c_acid - c_base, and [H3O+][OH-] = Kw."""
    kw = 10.0 ** -pkw(t)
    d = c if kind == "acid" else -c if kind == "base" else 0.0 * c
    d = np.asarray(d, dtype=float)
    root = np.sqrt(d * d / 4 + kw)
    h = np.where(d >= 0, d / 2 + root, kw / (-d / 2 + root))  # the form without cancellation in each case
    return h, kw / h, kw


c = 10.0**LOG_C
h, oh, kw = solve(KIND, c, T_C)
ph = -np.log10(h)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.2), layout="constrained")
logc = np.linspace(-10, 0, 401)
for kind, col, lab in (("acid", "C1", "strong acid"), ("base", "C0", "strong base")):
    ax1.plot(logc, -np.log10(solve(kind, 10.0**logc, T_C)[0]), col, lw=2, label=lab)
ax1.axhline(pkw(T_C) / 2, color="0.6", ls="--", lw=1.2, label="neutral (pKw / 2)")
ax1.plot(LOG_C if KIND != "water" else -10, ph, "o", color="C3", ms=8, label="this solution")
ax1.set(xlabel="concentration added, log10 (mol/L)", ylabel="pH", ylim=(-0.5, 14.5),
        title=f"pH against concentration at {T_C:g} °C")
ax1.legend(loc="center left")

ts = np.linspace(0, 100, 201)
ax2.plot(ts, pkw(ts) / 2, color="0.6", ls="--", lw=1.6, label="neutral pH of pure water")
if KIND != "water":
    ax2.plot(ts, -np.log10(solve(KIND, c, ts)[0]), "C4", lw=2.2, label="this solution")
ax2.plot(T_C, ph, "o", color="C3", ms=8, label="now")
ax2.set(xlabel="temperature (°C)", ylabel="pH", ylim=(0, 14), title="Changing the temperature")
ax2.legend()

water = water_density(T_C) / 18.015268                  # mol of water molecules per litre
print(f"{KIND}, c = {c:.2e} mol/L, T = {T_C:g} °C")
print(f"Kw = {kw:.3e} (pKw = {pkw(T_C):.3f}); neutral pH = {pkw(T_C) / 2:.2f}")
print(f"[H3O+] = {float(h):.3e} mol/L, [OH-] = {float(oh):.3e} mol/L")
print(f"pH = {round(float(ph), 2) + 0.0:.2f}, pOH = {round(-np.log10(float(oh)), 2) + 0.0:.2f}")
print(f"H3O+ ions per billion water molecules: {float(h) / water * 1e9:.3g}")
plt.show()
