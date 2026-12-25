"""PV diagrams and thermodynamic processes.
Paths of 0.1 mol of an ideal gas on a pressure-volume diagram, with the work as the area under each path
and the first-law split Q = dU + W for the chosen process."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
PROCESS = "isothermal"   # "isothermal", "isobaric", "isochoric", "adiabatic"
GAS = "monatomic"        # "monatomic" (C_V = 3/2 R) or "diatomic" (C_V = 5/2 R)
T1 = 300.0               # start temperature in K (200 .. 600)
V1 = 2.5                 # start volume in litres (1 .. 10)
V2 = 5.0                 # end volume in litres (1 .. 10); ignored by the isochoric process
T2 = 600.0               # end temperature in K for the isochoric process (100 .. 900)

R = 8.314462618          # molar gas constant, J/(mol K) (CODATA 2022)
N = 0.1                  # amount of gas, mol
CV = (1.5 if GAS == "monatomic" else 2.5) * R
GAMMA = (CV + R) / CV


def path(kind, n=400):
    """Volume (m^3), pressure (Pa), temperature (K) and work done by the gas (J) along the path."""
    s = np.linspace(0, 1, n)
    v1 = V1 / 1000
    vol = v1 + s * (V2 / 1000 - v1)
    if kind == "isochoric":
        vol = np.full(n, v1)
        temp = T1 + s * (T2 - T1)
    elif kind == "isothermal":
        temp = np.full(n, T1)
    elif kind == "isobaric":
        temp = T1 * vol / v1
    else:                                      # adiabatic: T V^(gamma-1) stays constant
        temp = T1 * (v1 / vol) ** (GAMMA - 1)
    p = N * R * temp / vol
    # work = integral of p dV, by the trapezoid rule (exact formulas are printed below for comparison)
    work = np.concatenate([[0], np.cumsum(0.5 * (p[1:] + p[:-1]) * np.diff(vol))])
    return vol, p, temp, work


fig, ax = plt.subplots(figsize=(6.4, 4.2), layout="constrained")
colours = {"isothermal": "C0", "isobaric": "C1", "isochoric": "C4", "adiabatic": "C6"}
for kind, c in colours.items():
    vol, p, _, _ = path(kind)
    main = kind == PROCESS
    ax.plot(vol * 1000, p / 1000, c, lw=3 if main else 1.3, ls="-" if main else "--", label=kind)
vol, p, temp, work = path(PROCESS)
if PROCESS != "isochoric":
    ax.fill_between(vol * 1000, p / 1000, color="C2" if work[-1] >= 0 else "C3", alpha=0.3, label="work = area")
vv = np.linspace(0.3, 11, 300)
for t in sorted({T1, round(temp[-1], 1)}):
    ax.plot(vv, N * R * t / (vv / 1000) / 1000, ":", color="0.6", lw=1)
    ax.annotate(f"{t:.0f} K", (10.9, N * R * t / 0.0109 / 1000), ha="right", va="bottom", color="0.4", fontsize=9)
ax.plot(vol[0] * 1000, p[0] / 1000, "o", color="0.4")
ax.plot(vol[-1] * 1000, p[-1] / 1000, "o", color=colours[PROCESS], ms=8)
top = max(path(k)[1].max() for k in colours) / 1000
ax.set(xlabel="volume V (litres)", ylabel="pressure p (kPa)", xlim=(0, 11), ylim=(0, 1.15 * top))
ax.legend(fontsize=9)

dU = N * CV * (temp[-1] - T1)
W = work[-1]
Q = 0.0 if PROCESS == "adiabatic" else dU + W
exact = {"isothermal": N * R * T1 * np.log(V2 / V1), "isobaric": N * R * T1 / (V1 / 1000) * (V2 - V1) / 1000,
         "isochoric": 0.0, "adiabatic": -dU}[PROCESS]
print(f"process: {PROCESS}, gas: {GAS}, gamma = {GAMMA:.3f}")
print(f"start: p = {p[0] / 1000:.1f} kPa, V = {vol[0] * 1000:.2f} L, T = {T1:.1f} K")
print(f"end:   p = {p[-1] / 1000:.1f} kPa, V = {vol[-1] * 1000:.2f} L, T = {temp[-1]:.1f} K")
print(f"work by the gas W = {W:.1f} J (exact formula: {exact:.1f} J)")
print(f"change of internal energy dU = {dU:.1f} J")
print(f"heat in Q = {Q:.1f} J")
plt.show()
