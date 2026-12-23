"""Internal energy, heat and work: the first law.
Heat Q goes slowly into 0.1 mol of an ideal gas under a loaded piston; the first law Q = ΔU + W splits it into a
rise of internal energy and the work p ΔV done lifting the load and pushing back the air."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
Q = 100.0        # heat put in, J (-150 .. 300; negative = taken out)
LOAD = 20.0      # mass on the piston, kg (0 .. 50)
GAS = "mono"     # "mono" (helium, argon: C_V = 3/2 R) or "di" (nitrogen, air: C_V = 5/2 R)
LOCK = False     # True = piston locked (constant volume)

R = 8.314462618          # molar gas constant, J/(mol K) (CODATA)
N_MOL, AREA, G, P_ATM, T0 = 0.1, 0.01, 9.81, 101325.0, 300.0   # mol, m², m/s², Pa, K
CV = (1.5 if GAS == "mono" else 2.5) * R
GAS_NAME = "monatomic" if GAS == "mono" else "diatomic"


def state(q):
    """The gas after heat q has gone in slowly: temperature, volume, pressure, work and change of internal energy."""
    p0 = P_ATM + LOAD * G / AREA
    v0 = N_MOL * R * T0 / p0
    dT = q / (N_MOL * CV) if LOCK else q / (N_MOL * (CV + R))     # constant volume or constant pressure
    T = T0 + dT
    V = v0 if LOCK else N_MOL * R * T / p0
    p = p0 * T / T0 if LOCK else p0
    W = 0.0 if LOCK else p0 * (V - v0)                              # W = p ΔV
    return dict(T=T, V=V, p=p, W=W, dU=N_MOL * CV * dT, v0=v0, p0=p0)


s = state(Q)
qs = np.linspace(0, Q, 60)
path = [state(q) for q in qs]

fig, (ax, bx) = plt.subplots(1, 2, figsize=(10, 4.2), layout="constrained", gridspec_kw={"width_ratios": [1.4, 1]})
Vs = np.array([e["V"] for e in path]) * 1000
ps = np.array([e["p"] for e in path]) / 1000
ax.plot(Vs, ps, "k", lw=2.5, label="path of the gas")
if not LOCK:
    ax.fill_between(Vs, 0, ps, color="C2", alpha=0.3, label=f"work W = area = {s['W']:.1f} J")
vv = np.linspace(0.5 * min(Vs.min(), s["v0"] * 1000), 1.3 * Vs.max(), 200)
for T, ls in [(T0, ":"), (s["T"], "--")]:
    ax.plot(vv, N_MOL * R * T / (vv / 1000) / 1000, color="0.5", ls=ls, lw=1, label=f"isotherm {T:.1f} K")
ax.plot(Vs[0], ps[0], "o", color="0.4")
ax.plot(Vs[-1], ps[-1], "o", color="C1", ms=8)
ax.set(xlabel="volume V (litres)", ylabel="pressure p (kPa)", ylim=(0, 1.4 * max(ps.max(), s["p0"] / 1000)),
       xlim=(vv[0], vv[-1]), title=f"{'locked' if LOCK else 'free'} piston, {GAS_NAME} gas, {LOAD:g} kg load")
ax.legend(fontsize=8)
vals = [Q, s["dU"], s["W"]]
bx.bar(["Q", "ΔU", "W"], vals, color=["C1", "C0", "C2"])
for k, v in enumerate(vals):
    bx.text(k, v, f"{v:.1f} J", ha="center", va="bottom" if v >= 0 else "top")
bx.axhline(0, color="0.4", lw=0.8)
bx.set(ylabel="energy (J)", title="Q = ΔU + W")
bx.margins(y=0.15)

dh = (s["V"] - s["v0"]) / AREA
print(f"temperature {T0:.0f} -> {s['T']:.1f} K, pressure {s['p'] / 1000:.1f} kPa, volume {s['V'] * 1000:.3f} L")
print(f"Q = {Q:.2f} J, dU = {s['dU']:.2f} J, W = {s['W']:.2f} J, Q - dU - W = {Q - s['dU'] - s['W']:.1e} J")
lift, air = LOAD * G * dh + 0.0, P_ATM * dh * AREA + 0.0      # + 0.0 turns -0.0 into 0.0
print(f"piston moved {dh * 100:.2f} cm: {lift:.2f} J lifting the load, {air:.2f} J pushing the air")
plt.show()
