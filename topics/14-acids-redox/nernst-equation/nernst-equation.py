"""The Nernst equation.
Cell voltage from E = E0 - (RT/nF) ln Q for a cell of two metals whose ions both carry 2+, then lets the cell
drive a 1 ohm load until Q reaches K (E = 0) or the cathode's ions are used up."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# --- knobs (same as on the page) ---
CELL = "dan"      # "dan" (Zn | Cu), "snpb" (Sn | Pb) or "conc" (Cu | Cu concentration cell)
C_LEFT = 1.0      # anode-side ion concentration in mol/L (0.001 .. 2)
C_RIGHT = 1.0     # cathode-side ion concentration in mol/L (0.001 .. 2)
T_CELSIUS = 25.0  # temperature in C (0 .. 100); E0 is kept at its 25 C value

F, R_GAS = 96485.33212, 8.314462618        # C/mol, J/(mol K) (CODATA 2022, exact)
VOLUME, R_LOAD, N = 0.1, 1.0, 2            # litres per half-cell, ohm, electrons per reaction
# E0 = cathode minus anode standard reduction potential (V, OpenStax Chemistry 2e appendix L)
CELLS = {"dan": ("Zn | Zn2+ || Cu2+ | Cu", 0.337 - (-0.7618)), "snpb": ("Sn | Sn2+ || Pb2+ | Pb", -0.1262 - (-0.1375)),
         "conc": ("Cu | Cu2+ || Cu2+ | Cu", 0.0)}
name, E0 = CELLS[CELL]
T = T_CELSIUS + 273.15
slope = R_GAS * T * np.log(10) / (N * F)   # volts per factor of ten in Q


def voltage(cl, cr):
    """Nernst equation with Q = [left ion] / [right ion]."""
    return E0 - slope * np.log10(cl / cr)


log_k = E0 / slope
x_eq = (10 ** log_k * C_RIGHT - C_LEFT) / (1 + 10 ** log_k)   # mol/L run when Q = K


def rhs(t, y):
    """dx/dt = I / (n F V) with I = E / R_load; x in mol/L, negative when the cell runs backwards."""
    x = y[0]
    return [voltage(C_LEFT + x, C_RIGHT - x) / (R_LOAD * N * F * VOLUME)]


def flat(t, y):                            # stop below 0.1 mV
    return abs(voltage(C_LEFT + y[0], C_RIGHT - y[0])) - 1e-4


def used_up(t, y):                         # or when one side's ions are down to a millionth
    return min(C_LEFT + y[0], C_RIGHT - y[0]) - 1e-6 * min(C_LEFT, C_RIGHT)


flat.terminal = used_up.terminal = True
sol = solve_ivp(rhs, (0, 2000 * 3600), [0.0], events=[flat, used_up], method="LSODA", rtol=1e-9, atol=1e-13,
                max_step=1800)
x = sol.y[0]
volts = voltage(C_LEFT + x, C_RIGHT - x)
log_q = np.log10((C_LEFT + x) / (C_RIGHT - x))

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.2, 3.9), layout="constrained")
q_axis = np.linspace(min(-4, log_q.min() - 1), max(4, log_q.max() + 1, min(8, log_k + 1)), 200)
ax1.plot(q_axis, E0 - slope * q_axis, "C0", lw=2, label="Nernst line")
ax1.plot(log_q, volts, "C1", lw=4, alpha=0.6, label="path of the run")
ax1.plot(log_q[0], volts[0], "o", color="C1")
ax1.axhline(0, color="k", lw=0.8)
if q_axis[0] <= log_k <= q_axis[-1]:
    ax1.axvline(log_k, color="C2", ls="--", label="Q = K")
ax1.set(xlabel="log10 Q", ylabel="cell voltage E (V)", title=name)
ax1.legend(fontsize=8)
ax2.plot(sol.t / 3600, volts, "C1", lw=2)
ax2.set(xlabel="time (hours) with a 1 ohm load", ylabel="E (V)", title="running down")

print(f"E0 = {E0 * 1000:.1f} mV, slope = {slope * 1000:.2f} mV per decade of Q, K = {10 ** log_k:.3g}")
print(f"start: Q = {C_LEFT / C_RIGHT:.3g}, E = {volts[0] * 1000:.1f} mV, dG = {-N * F * volts[0] / 1000:.2f} kJ/mol")
print(f"end after {sol.t[-1] / 3600:.2f} h: E = {volts[-1] * 1000:.1f} mV, Q = {10 ** log_q[-1]:.3g}, "
      f"left {C_LEFT + x[-1]:.4g} mol/L, right {C_RIGHT - x[-1]:.4g} mol/L")
plt.show()
