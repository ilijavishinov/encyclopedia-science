"""Heat, specific heat and calorimetry.
A hot metal block is dropped into water in an ideal insulated cup. Heat flows in proportion to the
temperature difference until both meet at the final temperature; the heat lost equals the heat gained."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# --- knobs (same as on the page) ---
METAL = "copper"     # "copper", "aluminium", "iron (steel)", "lead", "silver", "gold"
M_METAL = 0.200      # kg (0.02 .. 1)
T_METAL = 100.0      # deg C, start (0 .. 100)
M_WATER = 0.200      # kg (0.05 .. 1)
T_WATER = 20.0       # deg C, start (0 .. 90)
K = 4.0              # W/K, heat flow per kelvin of difference (toy value: sets only the timing)

# specific heats in J/(kg K) (OpenStax table 1.3) and molar masses in kg/mol (IUPAC)
METALS = {"copper": (387, 0.063546), "aluminium": (900, 0.026982), "iron (steel)": (452, 0.055845),
          "lead": (128, 0.2072), "silver": (235, 0.10787), "gold": (129, 0.19697)}
C_WATER = 4186.0     # J/(kg K), water at 15 deg C
R = 8.314462618      # J/(mol K), CODATA

c_m, molar_mass = METALS[METAL]
C_m, C_w = M_METAL * c_m, M_WATER * C_WATER        # heat capacities m c (J/K)


def rhs(t, T):
    """Heat flows from the hotter to the colder body at P = K (Tm - Tw); each body changes by P / (m c)."""
    p = K * (T[0] - T[1])
    return [-p / C_m, p / C_w]


tau = 1 / (K * (1 / C_m + 1 / C_w))
sol = solve_ivp(rhs, (0, 8 * tau), [T_METAL, T_WATER], rtol=1e-10, atol=1e-10, dense_output=True)
ts = np.linspace(0, 8 * tau, 300)
tm, tw = sol.sol(ts)
T_final = (C_m * T_METAL + C_w * T_WATER) / (C_m + C_w)   # heat lost = heat gained
q_lost, q_gained = C_m * (T_METAL - tm), C_w * (tw - T_WATER)

fig, (ax, bx) = plt.subplots(1, 2, figsize=(10, 4.2), layout="constrained")
ax.plot(ts, tm, "C1", lw=2.5, label=f"{METAL}, {M_METAL * 1000:g} g")
ax.plot(ts, tw, "C0", lw=2.5, label=f"water, {M_WATER * 1000:g} g")
ax.axhline(T_final, color="0.6", ls="--", label=f"final {T_final:.2f} °C")
ax.set(xlabel="time t (s)", ylabel="temperature (°C)", ylim=(0, 105), title="the temperatures meet")
ax.legend()
bx.plot(ts, q_lost / 1000, "C1", lw=2.5, label=f"heat lost by the {METAL}")
bx.plot(ts, q_gained / 1000, "C0", lw=2, ls="--", label="heat gained by the water")
bx.set(xlabel="time t (s)", ylabel="heat (kJ)", title="the energy books balance at every moment")
bx.legend()

print(f"final temperature = {T_final:.2f} °C (solver at the end: {tm[-1]:.2f} and {tw[-1]:.2f} °C)")
q = C_w * (T_final - T_WATER)
print(f"heat exchanged = {abs(q) / 1000:.2f} kJ ({METAL + ' -> water' if q >= 0 else 'water -> ' + METAL})")
print(f"change of the {METAL} = {T_final - T_METAL:+.2f} K, change of the water = {T_final - T_WATER:+.2f} K")
print(f"heat capacities: {METAL} {C_m:.1f} J/K, water {C_w:.1f} J/K")
print(f"molar heat capacity of {METAL} = {c_m * molar_mass:.1f} J/(mol K) (Dulong-Petit 3R = {3 * R:.1f})")
plt.show()
