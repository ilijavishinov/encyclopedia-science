"""Galvanic cells and electrode potentials.
Builds a cell from two metal half-cells, finds the anode and the voltage from standard reduction potentials
and the Nernst equation at 25 °C, and lets it discharge through a 10 ohm load until the cathode's ions are
used up."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# --- knobs (same as on the page) ---
LEFT = "Zn"        # left half-cell metal: "Mg", "Zn", "Fe", "Ni", "Pb", "Cu" or "Ag"
RIGHT = "Cu"       # right half-cell metal (same options)
C_LEFT = 1.0       # left ion concentration in mol/L (0.001 .. 2)
C_RIGHT = 1.0      # right ion concentration in mol/L (0.001 .. 2)
BRIDGE = True      # salt bridge in place?

F, R_GAS, T = 96485.332, 8.314462618, 298.15     # C/mol (CODATA 2022), J/(mol K), K
VOLUME, R_LOAD = 0.1, 10.0                       # litres per half-cell, ohm
# standard reduction potential (V, OpenStax Chemistry 2e appendix L) and ion charge
METALS = {"Mg": (-2.372, 2), "Zn": (-0.7618, 2), "Fe": (-0.447, 2), "Ni": (-0.257, 2),
          "Pb": (-0.1262, 2), "Cu": (0.337, 2), "Ag": (0.7996, 1)}


def electrode(metal, c):
    """Nernst equation for M^z+ + z e- -> M: E = E0 + (RT/zF) ln c."""
    e0, z = METALS[metal]
    return e0 + R_GAS * T / (z * F) * np.log(c)


def cell(cl, cr):
    """Voltage and which side is the anode (lower electrode potential)."""
    el, er = electrode(LEFT, cl), electrode(RIGHT, cr)
    return abs(er - el), ("left" if el <= er else "right")


e_cell, anode_side = cell(C_LEFT, C_RIGHT)
anode, cathode = (LEFT, RIGHT) if anode_side == "left" else (RIGHT, LEFT)
z_a, z_c = METALS[anode][1], METALS[cathode][1]
n = z_a * z_c // np.gcd(z_a, z_c)                   # electrons per formula of reaction
e0_cell = METALS[cathode][0] - METALS[anode][0]
dG0 = -n * F * e0_cell / 1000 + 0.0                 # kJ per mole of reaction


def rhs(t, y):
    """y = [left concentration, right concentration, charge delivered]."""
    cl, cr, _ = y
    e, side = cell(max(cl, 1e-15), max(cr, 1e-15))
    current = e / R_LOAD
    mol_e = current / F                                # mol of electrons per second
    dl = mol_e / VOLUME * (1 / z_a if side == "left" else -1 / z_c)
    dr = mol_e / VOLUME * (1 / z_a if side == "right" else -1 / z_c)
    return [dl, dr, current]


c_cat0 = C_RIGHT if anode_side == "left" else C_LEFT
idx = 1 if anode_side == "left" else 0


def flat(t, y):                                     # stop when the cathode ions are down to 0.1 %
    return y[idx] - 1e-3 * c_cat0


def dead(t, y):                                     # or when the voltage is down to 0.1 mV (ends at 1000 h)
    return cell(max(y[0], 1e-15), max(y[1], 1e-15))[0] - 1e-4


flat.terminal = dead.terminal = True

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.4, 5.2), layout="constrained", sharex=True)
if BRIDGE and e_cell > 1e-12:
    sol = solve_ivp(rhs, (0, 1000 * 3600), [C_LEFT, C_RIGHT, 0.0], events=[flat, dead], max_step=600,
                    rtol=1e-8)
    hours = sol.t / 3600
    volts = np.array([cell(a, b)[0] for a, b in zip(sol.y[0], sol.y[1])])
    ax1.plot(hours, volts, "C0", lw=2)
    ax2.semilogy(hours, sol.y[0], "C1", lw=2, label=f"left: {LEFT} ions")
    ax2.semilogy(hours, sol.y[1], "C2", lw=2, label=f"right: {RIGHT} ions")
    ax2.legend(fontsize=8)
    q_mah = sol.y[2, -1] / 3.6
    t_end = hours[-1]
else:
    ax1.text(0.5, 0.5, "no current: " + ("no salt bridge" if not BRIDGE else "identical half-cells"),
             ha="center", transform=ax1.transAxes)
    q_mah, t_end = 0.0, 0.0
ax1.set(ylabel="cell voltage E (V)", title=f"{LEFT} | {RIGHT}: anode {anode}, cathode {cathode}")
ax2.set(xlabel="cell time (hours) with a 10 ohm load", ylabel="ion concentration (mol/L)")

print(f"anode (-): {anode}, cathode (+): {cathode}, n = {n}")
print(f"standard cell voltage E0 = {e0_cell:.3f} V; cell voltage E = {e_cell:.3f} V")
print(f"meter reads {e_cell if BRIDGE else 0.0:.3f} V" + ("" if BRIDGE else " (open circuit)"))
print(f"dG0 = -nFE0 = {dG0:.0f} kJ/mol")
print(f"flat after {t_end:.1f} h, {q_mah:.0f} mAh delivered")
plt.show()
