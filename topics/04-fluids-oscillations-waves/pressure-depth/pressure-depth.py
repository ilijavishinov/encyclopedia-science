"""Density, pressure and hydraulics.
Builds the pressure in a liquid layer by layer (each thin layer adds its weight per area), compares it with
p = p0 + rho g h for four liquids, and works out a hydraulic lift with Pascal's principle."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
LIQUID = "water"   # "water" (998 kg/m^3), "sea" (1025), "oil" (920) or "hg" (mercury, 13 546)
DEPTH = 5.0        # gauge depth h in m (0 .. 10)
D1_CM = 3.0        # small piston diameter in cm (1 .. 10)
D2_CM = 30.0       # large piston diameter in cm (10 .. 50)
F1 = 150.0         # push on the small piston in N (10 .. 1000)

G, P0, CAR = 9.81, 101325.0, 1500.0          # m/s^2, standard atmosphere in Pa, car mass in kg
LIQ = {"water": ("fresh water", 998.0), "sea": ("seawater", 1025.0), "oil": ("sunflower oil", 920.0),
       "hg": ("mercury", 13546.0)}


def layered_pressure(rho, depth, n=1000):
    """Stack n thin layers from the surface down: each adds (its weight) / (its area) = rho g dh."""
    dh = depth / n
    h = np.linspace(0, depth, n + 1)
    p = P0 + np.concatenate([[0.0], np.cumsum(np.full(n, rho * G * dh))])
    return h, p


fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.5, 4.3), layout="constrained")
for i, (key, (name, rho)) in enumerate(LIQ.items()):
    h, p = layered_pressure(rho, 10.0)
    ax.plot(h, p / 1000, f"C{i}", lw=3 if key == LIQUID else 1.2, label=f"{name}, {rho:g} kg/m³")
name, rho = LIQ[LIQUID]
p_here = P0 + rho * G * DEPTH
ax.plot(DEPTH, p_here / 1000, "o", color="C1", ms=8)
ax.axhline(P0 / 1000, color="0.6", ls=":", label="air pressure p₀")
ax.set(xlabel="depth h (m)", ylabel="absolute pressure (kPa)", ylim=(0, (P0 + rho * G * 10) / 1000 * 1.06),
       title="pressure grows linearly with depth")
ax.legend(fontsize=8)

# hydraulic lift: the same pressure acts on both pistons
A1, A2 = np.pi * (D1_CM / 200) ** 2, np.pi * (D2_CM / 200) ** 2
p_push = F1 / A1
F2 = p_push * A2
d1 = np.linspace(0, 0.20, 50)                   # the small piston goes down 20 cm
d2 = d1 * A1 / A2                               # the liquid it pushes out raises the large piston
bx.plot(d1 * 100, d2 * 1000, "C2", lw=2.5)
bx.set(xlabel="small piston pushed down (cm)", ylabel="large piston raised (mm)",
       title=f"A₂/A₁ = {A2 / A1:.0f}: force ×{A2 / A1:.0f}, distance ÷{A2 / A1:.0f}")

lifts = F2 >= CAR * G
print(f"{name} at {DEPTH:g} m: absolute {p_here / 1000:.1f} kPa, gauge {(p_here - P0) / 1000:.1f} kPa, "
      f"{p_here / P0:.3f} atm")
print(f"depth of {name} that adds one atmosphere: {P0 / (rho * G):.3f} m")
print(f"push adds {p_push / 1000:.1f} kPa; force on the large piston {F2 / 1000:.2f} kN "
      f"({'lifts' if lifts else 'too weak for'} the {CAR:g} kg car, which needs {CAR * G / 1000:.2f} kN)")
print(f"push needed for the car: {CAR * G * A1 / A2:.0f} N")
print(f"work: {F1:g} N x 0.20 m = {F1 * 0.2:.1f} J in; {F2:.0f} N x {d2[-1] * 1000:.2f} mm = {F2 * d2[-1]:.1f} J out")
plt.show()
