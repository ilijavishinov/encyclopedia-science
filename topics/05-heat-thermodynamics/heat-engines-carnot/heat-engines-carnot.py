"""Heat engines, refrigerators and the Carnot limit.
One cycle of 0.1 mol of helium between a hot and a cold reservoir on a pressure-volume diagram, with the heat in,
the heat out, the net work (the enclosed area) and the efficiency compared with the Carnot limit 1 - Tc/Th."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
CYCLE = "carnot"   # "carnot", "stirling" (no regenerator), "otto", "reversed" (Carnot as heat pump / fridge)
TH = 600.0         # hot reservoir in K (250 .. 1200)
TC = 300.0         # cold reservoir in K (200 .. 400)
RATIO = 2.0        # volume ratio (Otto: compression ratio) (1.2 .. 6)

R = 8.314462618    # molar gas constant, J/(mol K) (CODATA 2022)
N = 0.1            # mol of helium
CV = 1.5 * R       # monatomic ideal gas
GAM = 5 / 3
VA = 1.0           # every cycle starts at 1 litre
TH = max(TH, TC + 10)


def stroke(kind, va, ta, vb, tb, n=2001):
    """Points (V in L, p in kPa), heat into the gas and work by the gas (J) for one quasi-static stroke."""
    u = np.linspace(0, 1, n)
    if kind == "cho":
        v, t = np.full(n, va), ta + (tb - ta) * u
    else:
        v = va + (vb - va) * u
        t = np.full(n, ta) if kind == "iso" else ta * (va / v) ** (GAM - 1)
    p = N * R * t / (v / 1000) / 1000
    work = np.trapezoid(p * 1000, v / 1000)          # integral of p dV
    heat = N * CV * (t[-1] - t[0]) + work if kind != "adi" else 0.0
    return v, p, heat, work


k = (TH / TC) ** (1 / (GAM - 1))     # volume factor of an adiabat from TH down to TC
r = RATIO
if CYCLE in ("carnot", "reversed"):
    A, B, C, D = (VA, TH), (VA * r, TH), (VA * r * k, TC), (VA * k, TC)
    plan = [("iso", A, B), ("adi", B, C), ("iso", C, D), ("adi", D, A)]
    if CYCLE == "reversed":
        plan = [("adi", A, D), ("iso", D, C), ("adi", C, B), ("iso", B, A)]
elif CYCLE == "stirling":
    A, B, C, D = (VA, TH), (VA * r, TH), (VA * r, TC), (VA, TC)
    plan = [("iso", A, B), ("cho", B, C), ("iso", C, D), ("cho", D, A)]
else:
    r = min(r, np.floor(0.95 * (TH / TC) ** (1 / (GAM - 1)) * 10) / 10)   # compressed gas must stay below TH
    A, B, C, D = (VA * r, TC), (VA, TC * r ** (GAM - 1)), (VA, TH), (VA * r, TH * r ** (1 - GAM))
    plan = [("adi", A, B), ("cho", B, C), ("adi", C, D), ("cho", D, A)]

strokes = [stroke(kind, *a, *b) for kind, a, b in plan]
q_in = sum(max(0, s[2]) for s in strokes)
q_out = -sum(min(0, s[2]) for s in strokes)
W = sum(s[3] for s in strokes)
rev = CYCLE == "reversed"
QH, QC = (q_out, q_in) if rev else (q_in, q_out)

fig, ax = plt.subplots(figsize=(6.4, 4.2), layout="constrained")
vv = np.concatenate([s[0] for s in strokes])
pp = np.concatenate([s[1] for s in strokes])
ax.fill(vv, pp, color="C2", alpha=0.25, label=f"net work = {abs(W):.1f} J")
for (kind, a, b), (v, p, q, w) in zip(plan, strokes):
    hot = (q > 1e-9) != rev
    colour = "C6" if abs(q) < 1e-9 else ("C1" if hot else "C0")
    ax.plot(v, p, colour, lw=2.5)
for name, (v, t) in zip("ABCD", (A, B, C, D)):
    ax.plot(v, N * R * t / v, "ko", ms=4)
    ax.annotate(f"{name} {t:.0f} K", (v, N * R * t / v), xytext=(6, 6), textcoords="offset points", fontsize=9)
ax.plot([], [], "C1", label="heat with the hot side")
ax.plot([], [], "C0", label="heat with the cold side")
ax.plot([], [], "C6", label="adiabatic: no heat")
ax.set(xlabel="volume V (litres)", ylabel="pressure p (kPa)", xlim=(0, None), ylim=(0, None),
       title=f"{CYCLE} cycle between {TH:.0f} K and {TC:.0f} K")
ax.legend(fontsize=9)

print(f"heat {'given to' if rev else 'from'} the hot side Q_h = {QH:.1f} J")
print(f"heat {'taken from' if rev else 'to'} the cold side Q_c = {QC:.1f} J")
print(f"net work W = {abs(W):.1f} J")
if rev:
    print(f"COP heat pump = {QH / -W:.2f} (Carnot limit {TH / (TH - TC):.2f})")
    print(f"COP refrigerator = {QC / -W:.2f} (Carnot limit {TC / (TH - TC):.2f})")
    print(f"entropy change of the reservoirs = {QH / TH - QC / TC:.3f} J/K")
else:
    print(f"efficiency = {100 * W / QH:.1f} % (Carnot limit {100 * (1 - TC / TH):.1f} %)")
    print(f"entropy change of the reservoirs = {QC / TC - QH / TH:.3f} J/K")
plt.show()
