"""Activation energy and the Arrhenius equation.
Computes k = A exp(-Ea/RT), how much faster a reaction runs 10 K warmer or with a catalyst, and fits a straight
Arrhenius plot (ln k against 1/T) to simulated or measured rate constants to recover the activation energy."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
DATA = "model"     # "model" (simulated from the knobs) or "hi" (measured: 2HI -> H2 + I2)
EA = 53.0          # activation energy in kJ/mol (10 .. 250)
T = 298.0          # temperature in K (250 .. 1000)
LOG_A = 13.0       # log10 of the pre-exponential factor, A in 1/s (6 .. 16)
CATALYST = 0.0     # how much a catalyst lowers Ea, kJ/mol (0 .. 60)
NOISE = 5.0        # relative noise of the simulated measurements in per cent (0 .. 20)

R = 8.314462618    # J/(mol K), exact
EPS = np.array([0.50, -1.14, 0.65, 1.52, -0.23, -0.23])   # the page's fixed pseudo-random errors
HI_T = np.array([555, 575, 645, 700, 781.0])               # OpenStax Chemistry 2e, example 12.13
HI_K = np.array([3.52e-7, 1.22e-6, 8.59e-5, 1.16e-3, 3.95e-2])   # L/(mol s)


def rate_constant(ea_kj, log_a, temp):
    """Arrhenius equation k = A exp(-Ea / RT)."""
    return 10 ** log_a * np.exp(-ea_kj * 1000 / (R * temp))


if DATA == "hi":
    temps, ks, unit = HI_T, HI_K, "L/(mol s)"
else:
    temps = T + np.array([-50, -30, -10, 10, 30, 50.0])
    ks, unit = rate_constant(EA, LOG_A, temps) * (1 + NOISE / 100 * EPS), "1/s"
slope, intercept = np.polyfit(1 / temps, np.log(ks), 1)
ea_fit, log_a_fit = -slope * R / 1000, intercept / np.log(10)

k_now = rate_constant(EA, LOG_A, T)
k_cat = rate_constant(EA - CATALYST, LOG_A, T)
ratio10 = rate_constant(EA, LOG_A, T + 10) / k_now

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.2, 3.9), layout="constrained")
energy = np.linspace(0, max(60, 1.3 * EA), 200)
for temp, style in [(T, "C0"), (T + 10, "C1--")]:
    ax1.semilogy(energy, np.exp(-energy * 1000 / (R * temp)), style, label=f"T = {temp:.0f} K")
ax1.axvline(EA, color="C3", label="Ea")
if CATALYST > 0:
    ax1.axvline(EA - CATALYST, color="C2", ls="--", label="Ea with catalyst")
ax1.set(xlabel="collision energy E (kJ/mol)", ylabel="share of collisions with energy >= E",
        title="the Boltzmann tail")
ax1.legend(fontsize=8)
x = 1000 / temps
ax2.plot(x, np.log(ks), "o", color="C1", label="measured k")
xx = np.linspace(x.min() * 0.98, x.max() * 1.02, 50)
ax2.plot(xx, intercept + slope * xx / 1000, "C2", label=f"fit: Ea = {ea_fit:.1f} kJ/mol")
ax2.set(xlabel="1000 / T (1/K)", ylabel="ln k", title="Arrhenius plot")
ax2.legend(fontsize=8)

print(f"k at {T:.0f} K = {k_now:.3g} 1/s; k(T + 10 K) / k(T) = {ratio10:.2f}")
print(f"share of collisions with E >= Ea = {np.exp(-EA * 1000 / (R * T)):.3g}")
print(f"first-order half-life = {np.log(2) / k_now:.3g} s")
if CATALYST > 0:
    print(f"catalyst: {k_cat / k_now:.0f} times faster, half-life {np.log(2) / k_cat:.3g} s")
print(f"fit ({DATA}): Ea = {ea_fit:.1f} kJ/mol, A = {10 ** log_a_fit:.3g} {unit} (log10 A = {log_a_fit:.2f})")
plt.show()
