"""Current, resistance and Ohm's law.
Computes a wire's resistance from its material, length, thickness and temperature, the current and the electrons'
drift speed, and the bent current-voltage curve of a 12 V / 21 W filament lamp from a simple heat balance."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import brentq

# --- knobs (same as on the page) ---
V = 1.5           # battery voltage in volts (0 .. 12)
MATERIAL = "cu"   # "ag" silver, "cu" copper, "al" aluminium, "fe" iron
LENGTH = 10.0     # length of the wire in m (0.5 .. 20)
AREA = 0.05       # cross-section in mm^2 (0.01 .. 1)
TEMP = 20.0       # temperature of the wire in deg C (-50 .. 200)

E = 1.602176634e-19   # elementary charge, C (exact)
# resistivity at 20 C (ohm m), temperature coefficient (1/K): Giancoli; free electrons per m^3: Ashcroft & Mermin
MATS = {"ag": ("silver", 1.59e-8, 0.0038, 5.86e28), "cu": ("copper", 1.68e-8, 0.00386, 8.47e28),
        "al": ("aluminium", 2.65e-8, 0.00429, 18.1e28), "fe": ("iron", 9.71e-8, 0.00651, 17.0e28)}


def resistance(mat, length, area_mm2, temp):
    name, rho20, alpha, n = MATS[mat]
    rho = rho20 * (1 + alpha * (temp - 20))
    return rho * length / (area_mm2 * 1e-6)


# lamp model: R grows as T^1.2; heat loss 90 % radiation (T^4), 10 % conduction (T); 2700 K at 12 V and 21 W
T0, TH = 293.0, 2700.0
RH = 12**2 / 21
RC = RH / (TH / T0) ** 1.2


def lamp_r(t):
    return RC * (t / T0) ** 1.2


def lamp_loss(t):
    return 21 * (0.9 * (t**4 - T0**4) / (TH**4 - T0**4) + 0.1 * (t - T0) / (TH - T0))


def lamp(v):
    """Filament temperature and current at voltage v: electrical power in = heat out."""
    if v == 0:
        return T0, 0.0
    t = brentq(lambda t: v**2 / lamp_r(t) - lamp_loss(t), T0, 4000.0)
    return t, v / lamp_r(t)


name, rho20, alpha, n = MATS[MATERIAL]
R = resistance(MATERIAL, LENGTH, AREA, TEMP)
I = V / R
vd = I / (n * E * AREA * 1e-6)

volts = np.linspace(0, 12, 241)
lamp_i = np.array([lamp(v)[1] for v in volts])
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4), layout="constrained")
ax.plot(volts, volts / R, "C0", lw=2.5, label=f"{LENGTH:g} m of {name}, {AREA:g} mm²: R = {R:.3g} Ω")
ax.plot(volts, lamp_i, "C1", lw=2.5, label="12 V / 21 W lamp (model)")
ax.plot(V, I, "o", color="C0", ms=8)
ax.plot(V, lamp(V)[1], "o", color="C1", ms=7)
ax.set(xlabel="voltage V (volts)", ylabel="current I (amperes)", xlim=(0, 12),
       ylim=(0, max(2.0, 1.12 * max(12 / R, 1.75))), title="current against voltage")
ax.legend(fontsize=8)

temps = np.linspace(-50, 200, 100)
for k, m in enumerate(MATS):
    bx.plot(temps, resistance(m, LENGTH, AREA, temps), f"C{k}", lw=2.5 if m == MATERIAL else 1.2, label=MATS[m][0])
bx.plot(TEMP, R, "o", color="k", ms=6)
bx.set(xlabel="temperature of the wire (°C)", ylabel="resistance R (Ω)", title=f"{LENGTH:g} m, {AREA:g} mm²")
bx.legend(fontsize=8)

t_lamp, i_lamp = lamp(V)
print(f"resistance R = {R:.3f} ohm, current I = V/R = {I:.3f} A ({I / E:.3g} electrons per second)")
print(f"drift speed {vd * 1000:.2f} mm/s: an electron needs {LENGTH / vd:.0f} s ({LENGTH / vd / 3600:.1f} h) to cross the wire" if vd > 0
      else "no current, no drift")
print(f"heat in the wire P = V I = {V * I:.2f} W")
print(f"lamp at {V:g} V: {i_lamp:.3f} A, filament at {t_lamp:.0f} K; cold resistance {RC:.3f} ohm, hot {RH:.2f} ohm")
plt.show()
