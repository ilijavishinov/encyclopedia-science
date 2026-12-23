"""The photoelectric effect.
Einstein's equation K_max = hf - phi for seven metals, and the current through a phototube against the retarding
voltage, for the page's light and metal (one electron per photon, energies spread evenly between 0 and K_max)."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
F14 = 7.5        # light frequency in units of 1e14 Hz (3 .. 15); 7.5 is violet, 400 nm
POWER_UW = 2.0   # light power on the plate in microwatts (0 .. 10)
METAL = "Na"     # "Cs", "K", "Na", "Ca", "Zn", "Cu" or "Pt"
V = 0.0          # retarding voltage in volts, collector negative (-1 .. 5)

H = 6.62607015e-34       # Planck constant, J s (exact)
E = 1.602176634e-19      # elementary charge, C (exact)
ME = 9.1093837139e-31    # electron mass, kg (CODATA 2022)
C = 299792458.0          # speed of light, m/s (exact)
METALS = {"Cs": 2.14, "K": 2.29, "Na": 2.36, "Ca": 2.87, "Zn": 4.3, "Cu": 4.7, "Pt": 5.6}   # typical work functions, eV


def k_max(f, phi):
    """Maximum kinetic energy in eV of electrons freed by light of frequency f (Hz); negative = none."""
    return H * f / E - phi


def current(v, f, phi, power):
    """Photocurrent in A: every photon frees one electron, energies uniform in 0..K_max."""
    n_photons = power / (H * f)
    k = k_max(f, phi)
    if k <= 0:
        return np.zeros_like(v)
    share = np.where(v <= 0, 1.0, np.clip(1 - v / k, 0, 1))
    return E * n_photons * share


f = F14 * 1e14
phi = METALS[METAL]
k = k_max(f, phi)
power = POWER_UW * 1e-6

fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4), layout="constrained")
fs = np.linspace(0, 16e14, 400)
for name, w in METALS.items():
    ks = k_max(fs, w)
    on = ks > 0
    ax.plot(fs[on] / 1e14, ks[on], "C0" if name == METAL else "0.6", lw=2.5 if name == METAL else 1,
            label=f"{name} (φ = {w} eV)" if name == METAL else None)
if k > 0:
    ax.plot(F14, k, "o", color="C1", ms=8, label="this light")
ax.axvline(phi / (H / E) / 1e14, color="C0", ls=":", lw=1)
ax.set(xlabel="light frequency f (× 10¹⁴ Hz)", ylabel="max kinetic energy (eV)", xlim=(0, 16), ylim=(0, 4.5),
       title="K_max = hf − φ: same slope h for every metal")
ax.legend(loc="upper left")

vs = np.linspace(-1, 5, 601)
bx.plot(vs, current(vs, f, phi, power) * 1e6, "C1", lw=2.5, label=f"{POWER_UW:g} μW")
bx.plot(vs, current(vs, f, phi, power / 2) * 1e6, "C2", ls="--", lw=1.8, label=f"{POWER_UW / 2:g} μW")
bx.plot(V, current(np.array(V), f, phi, power) * 1e6, "o", color="C1", ms=8)
if k > 0:
    bx.axvline(k, color="C7", ls=":", lw=1)
bx.set(xlabel="retarding voltage V (volts)", ylabel="current (μA)", title=f"{METAL} plate, {C / f * 1e9:.0f} nm light")
bx.legend()

print(f"photon energy hf = {H * f / E:.2f} eV, wavelength {C / f * 1e9:.0f} nm")
print(f"threshold of {METAL}: {phi / (H / E) / 1e14:.2f} × 10^14 Hz ({C * H / (phi * E) * 1e9:.0f} nm)")
if k > 0:
    v_max = np.sqrt(2 * k * E / ME)
    print(f"max kinetic energy = {k:.2f} eV, stopping voltage = {k:.2f} V, fastest electron {v_max / 1e3:.0f} km/s")
else:
    print("below threshold: no electrons, however bright the light")
print(f"photons per second = {power / (H * f):.2e}")
print(f"current at V = {V:g} V: {float(current(np.array(V), f, phi, power)) * 1e6:.3f} μA")
plt.show()
