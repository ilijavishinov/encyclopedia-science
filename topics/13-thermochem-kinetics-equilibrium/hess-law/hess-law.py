"""Enthalpy, calorimetry and Hess's law.
Simulates a coffee-cup calorimeter that leaks heat to the room, reads the thermometer to 0.1 C, corrects the
temperature rise by extending the cooling line back to the mixing time, and checks a Hess cycle."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
PROCESS = "neut"   # "neut", "naoh", "direct", "nh4" or "cacl2"
N = 0.05           # moles reacting (0.005 .. 0.1)
MASS = 100.0       # mass of solution in g (50 .. 250)
LEAK = 0.02        # heat leak of the cup, per minute (0 .. 0.2)
CYCLE = "naoh"     # Hess cycle: "naoh", "carbon" or "methane"

C_SOL, T_ROOM, T_MIX, T_END, DT = 4.18, 22.0, 60.0, 600.0, 0.5   # J/(g K), C, s, s, s
# table dH (kJ/mol) and time constant of the heat release (s); CRC enthalpies of solution, OpenStax appendix G
PROCESSES = {"neut": ("HCl(aq) + NaOH(aq)", -55.8, 8), "naoh": ("dissolve NaOH(s)", -44.5, 25),
             "direct": ("NaOH(s) + HCl(aq)", -100.3, 25), "nh4": ("dissolve NH4NO3(s)", 25.7, 25),
             "cacl2": ("dissolve CaCl2(s)", -81.3, 25)}
CYCLES = {"naoh": [("dissolve NaOH(s)", -44.5), ("neutralise", -55.8), ("direct", -100.3)],
          "carbon": [("C + 1/2 O2 -> CO", -110.5), ("CO + 1/2 O2 -> CO2", -393.5 + 110.5), ("direct", -393.5)],
          "methane": [("CH4 -> elements", 74.6), ("elements -> CO2 + 2H2O(l)", -393.51 - 2 * 285.83),
                      ("direct", -890.6)]}


def simulate():
    """RK4 for dT/dt = (dq/dt)/C - k (T - T_room), with q(t) = Q (1 - exp(-(t - t_mix)/tau))."""
    _, dh, tau = PROCESSES[PROCESS]
    heat_cap, q_tot, k = MASS * C_SOL, -N * dh * 1000, LEAK / 60

    def f(t, temp):
        source = q_tot / tau * np.exp(-(t - T_MIX) / tau) / heat_cap if t >= T_MIX else 0.0
        return source - k * (temp - T_ROOM)

    ts = np.arange(0, T_END + DT / 2, DT)
    temps = np.empty_like(ts)
    temps[0] = T_ROOM
    for i in range(len(ts) - 1):
        t, y = ts[i], temps[i]
        a = f(t, y)
        b = f(t + DT / 2, y + DT / 2 * a)
        c = f(t + DT / 2, y + DT / 2 * b)
        d = f(t + DT, y + DT * c)
        temps[i + 1] = y + DT / 6 * (a + 2 * b + 2 * c + d)
    return ts, temps, heat_cap, q_tot


ts, temps, heat_cap, q_tot = simulate()
t_read = np.arange(0, T_END + 1, 10.0)
# the page rounds half-way values up (Math.round); add a tiny offset so NumPy's half-to-even agrees
reading = np.floor(temps[np.rint(t_read / DT).astype(int)] * 10 + 0.5) / 10
t_start = reading[t_read < T_MIX].mean()
late = t_read >= T_MIX + 120
slope, intercept = np.polyfit(t_read[late], reading[late], 1)
t_extrap = intercept + slope * T_MIX
post = reading[t_read > T_MIX]
peak = post.max() if q_tot >= 0 else post.min()
dt_extrap, dt_peak, dt_ideal = t_extrap - t_start, peak - t_start, q_tot / heat_cap
dh_meas = -heat_cap * dt_extrap / N / 1000

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.2, 4.0), layout="constrained", width_ratios=[1.4, 1])
ax1.plot(ts / 60, temps, "C0", lw=2, label="solution temperature")
ax1.plot(t_read / 60, reading, "o", color="C1", ms=3, label="thermometer readings")
ax1.plot([T_MIX / 60, T_END / 60], [t_extrap, intercept + slope * T_END], "--", color="C2", label="cooling line")
ax1.axvline(T_MIX / 60, color="0.6", ls=":")
ax1.set(xlabel="time (minutes)", ylabel="temperature (C)", title=PROCESSES[PROCESS][0])
ax1.legend(fontsize=8)
steps = CYCLES[CYCLE]
ax2.bar([0, 1], [steps[0][1], steps[1][1]], color="C1", width=0.6, label="steps")
ax2.bar([2], [steps[0][1] + steps[1][1]], color="C1", alpha=0.5, width=0.6, label="sum of the steps")
ax2.bar([3], [steps[2][1]], color="C0", width=0.6, label="direct route")
ax2.axhline(0, color="k", lw=0.8)
ax2.set_xticks([0, 1, 2, 3], ["step 1", "step 2", "1 + 2", "direct"])
ax2.set(ylabel="dH (kJ/mol)", title=f"Hess cycle: {CYCLE}")
ax2.legend(fontsize=8)

print(f"ideal rise (no leak) = {dt_ideal:+.2f} K, peak reading - start = {dt_peak:+.1f} K")
print(f"extrapolated rise dT = {dt_extrap:+.2f} K, heat q = m c dT = {heat_cap * dt_extrap / 1000:+.3f} kJ")
print(f"dH measured = {dh_meas:+.1f} kJ/mol (from the peak {-heat_cap * dt_peak / N / 1000:+.1f}), "
      f"table {PROCESSES[PROCESS][1]:+.1f}")
print(f"Hess: {steps[0][1]:+.1f} + ({steps[1][1]:+.1f}) = {steps[0][1] + steps[1][1]:+.1f} kJ/mol, "
      f"direct {steps[2][1]:+.1f}")
plt.show()
