"""Blackbody radiation and the greenhouse effect.
Planck spectra on a log wavelength axis, and the one-layer greenhouse model: its balance surface temperature
for a CO2 level and an albedo, and how the surface settles over 40 years after the change (RK4)."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
T = 5772.0        # temperature of the glowing body in K (200 .. 8000)
CO2 = 278.0       # CO2 in ppm (180 .. 1120)
ALBEDO = 0.30     # share of sunlight reflected (0.1 .. 0.6)

H, C, K = 6.62607015e-34, 299792458.0, 1.380649e-23    # exact SI values
SIGMA, WIEN = 5.670374419e-8, 2.897771955e-3            # CODATA 2022
SUN, C0, TS0, F2X = 1361.0, 278.0, 287.0, 3.93          # W/m², ppm, K, W/m² per doubling (IPCC AR6)
CS, CA = 4.1e8, 1.0e7                                   # heat capacities, J/(m² K): 100 m of ocean, the air column
DT, YEAR = 2 * 86400.0, 365.25 * 86400.0
TE0 = (SUN * 0.7 / 4 / SIGMA) ** 0.25
EPS0 = 2 * (1 - (TE0 / TS0) ** 4)                       # layer absorptivity that gives 287 K at 278 ppm


def planck(lam, temp):
    """Spectral radiance B_lambda in W/(m² sr m)."""
    return 2 * H * C**2 / lam**5 / np.expm1(np.minimum(H * C / (lam * K * temp), 700))


def climate(co2, albedo):
    """Balance of the one-layer model: forcing, absorptivity, surface and layer temperatures."""
    forcing = F2X * np.log2(co2 / C0)
    eps = min(1.0, EPS0 + 2 * forcing / (SIGMA * TS0**4))
    absorbed = SUN * (1 - albedo) / 4
    ts = (absorbed / SIGMA) ** 0.25 * (2 / (2 - eps)) ** 0.25
    return forcing, eps, absorbed, ts, ts / 2**0.25


def rates(s, eps, absorbed):
    ts, ta = s
    up, layer = SIGMA * ts**4, eps * SIGMA * ta**4
    return np.array([(absorbed + layer - up) / CS, (eps * up - 2 * layer) / CA])


forcing, eps, absorbed, ts_eq, ta_eq = climate(CO2, ALBEDO)
_, _, _, ts_start, ta_start = climate(C0, 0.30)
s = np.array([ts_start, ta_start])
times, temps = [0.0], [ts_start]
for i in range(int(40 * YEAR / DT)):          # RK4, one step = 2 days
    k1 = rates(s, eps, absorbed)
    k2 = rates(s + DT / 2 * k1, eps, absorbed)
    k3 = rates(s + DT / 2 * k2, eps, absorbed)
    k4 = rates(s + DT * k3, eps, absorbed)
    s = s + DT / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    times.append((i + 1) * DT / YEAR)
    temps.append(s[0])
temps = np.array(temps)

lam = np.logspace(-7, -4, 600)                # 0.1 to 100 micrometres
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.6), layout="constrained")
a1.axvspan(0.38, 0.75, color="C3", alpha=0.18, label="visible")
a1.axvspan(13, 17, color="C7", alpha=0.15, label="CO2 band")
for temp, style, name in [(5772, "--", "Sun 5772 K"), (288, "--", "Earth 288 K"), (T, "-", f"{T:.0f} K")]:
    b = planck(lam, temp)
    a1.plot(lam * 1e6, b / b.max(), style, lw=2.5 if style == "-" else 1.2, label=name)
a1.set(xscale="log", xlabel="wavelength (μm)", ylabel="brightness (peak = 1)", ylim=(0, 1.12))
a1.legend(fontsize=8)
a2.plot(times, temps - 273.15, "C0", lw=2, label="model surface")
a2.axhline(ts_eq - 273.15, color="C1", ls="--", label="new balance")
a2.axhline(ts_start - 273.15, color="0.6", ls=":", label="start (278 ppm, albedo 0.30)")
a2.set(xlabel="years after the change", ylabel="surface (°C)")
a2.legend(fontsize=8)

vis = np.linspace(380e-9, 750e-9, 2001)
share = np.pi * np.trapezoid(planck(vis, T), vis) / (SIGMA * T**4)
half = times[int(np.argmax(np.abs(temps - ts_start) >= 0.5 * abs(ts_eq - ts_start)))] if ts_eq != ts_start else 0.0
print(f"peak wavelength b/T = {WIEN / T * 1e6:.3f} μm, emitted sigma T^4 = {SIGMA * T**4:.1f} W/m²")
print(f"visible share (380-750 nm) = {100 * share:.2g} %")
print(f"absorbed sunlight = {absorbed:.1f} W/m², CO2 forcing = {forcing:.2f} W/m², layer absorbs eps = {eps:.3f}")
print(f"surface in balance = {ts_eq:.2f} K ({ts_eq - 273.15:.1f} °C), warming {ts_eq - ts_start:+.2f} °C (no feedbacks)")
lo, hi = sorted([2.5 * np.log2(CO2 / C0), 4 * np.log2(CO2 / C0)])
print(f"IPCC AR6 estimate with feedbacks: {3 * np.log2(CO2 / C0):.1f} °C (likely {lo:.1f} to {hi:.1f})")
print(f"half of the change reached after {half:.1f} years")
plt.show()
