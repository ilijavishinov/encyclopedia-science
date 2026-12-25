"""Capacitors and dielectrics.
A parallel-plate capacitor: capacitance, charge, field and stored energy, and what happens while an insulator
slides into the gap with the battery connected (voltage fixed) or disconnected (charge fixed)."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
AREA_CM2 = 100.0     # plate area in cm² (10 .. 1000)
GAP_MM = 1.0         # gap in mm (0.2 .. 10)
MATERIAL = "paper"   # "vacuum", "air", "teflon", "polystyrene", "paper", "pyrex", "mica", "water"
VOLTS = 12.0         # battery voltage in V (0 .. 1000)
DISCONNECTED = False  # True: the battery is disconnected before the insulator goes in (the charge stays trapped)

EPS0 = 8.8541878188e-12          # vacuum permittivity, F/m (CODATA 2022)
KAPPA = {"vacuum": 1.0, "air": 1.00054, "teflon": 2.1, "polystyrene": 2.6, "paper": 3.5, "pyrex": 4.7,
         "mica": 5.4, "water": 80.4}[MATERIAL]       # dielectric constants (Halliday, Resnick and Walker)
A, d = AREA_CM2 * 1e-4, GAP_MM * 1e-3


def capacitance(f):
    """Insulator covering a fraction f of the area: two capacitors side by side."""
    return EPS0 * A / d * (1 + (KAPPA - 1) * f)


f = np.linspace(0, 1, 201)
C = capacitance(f)
c_vac = capacitance(0)
Q = np.full_like(f, c_vac * VOLTS) if DISCONNECTED else C * VOLTS
V = Q / C
U = 0.5 * Q * V
E = V / d

fig, (a1, a2) = plt.subplots(1, 2, figsize=(8.5, 3.6), layout="constrained")
a1.plot(100 * f, Q * 1e9, "C0", lw=2, label="charge Q (nC)")
a1.plot(100 * f, U * 1e9, "C1", lw=2, label="stored energy U (nJ)")
a1.plot(100 * f, V, "C2", lw=2, ls="--", label="voltage V (V)")
a1.set(xlabel="insulator slid in (%)", title="battery " + ("disconnected" if DISCONNECTED else "connected"))
a1.legend(fontsize=9)
q_end, v_end = Q[-1], V[-1]
qq = np.linspace(0, 1.25 * max(q_end, c_vac * VOLTS), 50)
a2.fill_between([0, q_end * 1e9], [0, v_end], color="C2", alpha=0.3, label=f"U = area = {U[-1] * 1e9:.3g} nJ")
a2.plot(qq * 1e9, qq / C[-1], "C1", lw=2.5, label="with the insulator: V = Q/C")
a2.plot(qq * 1e9, qq / c_vac, "--", color="0.5", label="vacuum")
a2.plot(q_end * 1e9, v_end, "o", color="C1", ms=8)
a2.set(xlabel="charge Q (nC)", ylabel="voltage V (V)", xlim=(0, None), ylim=(0, 1.25 * max(VOLTS, v_end)))
a2.legend(fontsize=9)

print(f"capacitance: vacuum {c_vac * 1e12:.1f} pF, with {MATERIAL} {C[-1] * 1e12:.1f} pF")
print(f"charge Q = {q_end * 1e9:.3g} nC ({q_end / 1.602176634e-19:.3g} electrons)")
print(f"voltage V = {v_end:.3g} V, field E = {E[-1] / 1000:.3g} kV/m")
print(f"stored energy U: before {U[0] * 1e9:.3g} nJ, after {U[-1] * 1e9:.3g} nJ")
if E[-1] > 3e6 and MATERIAL in ("air", "vacuum"):
    print("field above 3 MV/m: air would break down and spark")
plt.show()
