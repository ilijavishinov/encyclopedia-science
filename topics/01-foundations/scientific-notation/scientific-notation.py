"""Scientific notation and orders of magnitude.
Puts one kind of quantity on a logarithmic ruler, writes two of them as a × 10^n, and divides them the way
the page does: divide the mantissas, subtract the exponents, then tidy up."""
import math
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
KIND = "lengths"     # "lengths" (m), "masses" (kg), "times" (s) or "energies" (J)
A = "red blood cell"  # quantity A: any name of the chosen kind below
B = "person"          # quantity B

CATALOGUE = {   # typical rounded values in SI units
    "lengths": ("m", {"proton (diameter)": 1.7e-15, "hydrogen atom": 1.06e-10, "flu virus": 1e-7,
                      "red blood cell": 7.5e-6, "human hair (width)": 7e-5, "person": 1.7,
                      "Mount Everest (height)": 8849, "Earth (diameter)": 1.2756e7,
                      "Earth-Sun distance": 1.496e11, "1 light-year": 9.461e15,
                      "Milky Way (diameter)": 9.5e20, "observable universe": 8.8e26}),
    "masses": ("kg", {"electron": 9.109e-31, "proton": 1.673e-27, "water molecule": 2.991e-26,
                      "E. coli bacterium": 1e-15, "sand grain": 1.7e-7, "raindrop (2 mm)": 4.2e-6,
                      "person": 70,
                      "car": 1500, "Moon": 7.346e22, "Earth": 5.972e24, "Sun": 1.989e30}),
    "times": ("s", {"one cycle of green light": 1.8e-15, "one tick of a 3 GHz chip": 3.3e-10,
                    "blink of an eye": 0.3, "heartbeat": 0.8, "one day": 86400, "one year": 3.156e7,
                    "human lifetime (80 years)": 2.52e9, "age of the Earth": 1.43e17,
                    "age of the universe": 4.35e17}),
    "energies": ("J", {"photon of green light": 3.6e-19, "food kilocalorie": 4184, "AA battery": 1e4,
                       "daily food (2000 kcal)": 8.4e6, "litre of petrol": 3.4e7, "lightning flash": 1e9,
                       "Hiroshima bomb": 6.3e13, "world energy use, one year": 6.2e20,
                       "Sun's output in one second": 3.828e26}),
}


def sci(x, digits=3):
    """Normalised scientific notation: x = a * 10**n with 1 <= a < 10 (a rounded to `digits` figures)."""
    n = math.floor(math.log10(x))
    a = float(f"{x / 10**n:.{digits}g}")
    if a >= 10:
        a, n = a / 10, n + 1
    return a, n


unit, items = CATALOGUE[KIND]
va, vb = items[A], items[B]
(a, m), (b, n) = sci(va), sci(vb)
raw = b / a                       # divide the mantissas ...
expo = n - m                      # ... and subtract the exponents
ratio = vb / va
r_a, r_n = sci(ratio)

names = list(items)
logs = np.log10([items[k] for k in names])
fig, ax = plt.subplots(figsize=(7.2, 3.6), layout="constrained")
ax.axhline(0, color="0.6", lw=1.5, zorder=0)
ax.plot(logs, np.zeros_like(logs), "o", color="0.6", ms=5)
for name, x in zip(names, logs):
    ax.annotate(name, (x, 0), xytext=(-2, -8), textcoords="offset points", rotation=-40,
                ha="left", va="top", fontsize=7, color="0.35", rotation_mode="anchor")
xa, xb = math.log10(va), math.log10(vb)
ax.plot([xa], [0], "o", color="C0", ms=10, label=f"A: {A} = {a:g} × 10^{m} {unit}")
ax.plot([xb], [0], "o", color="C1", ms=10, label=f"B: {B} = {b:g} × 10^{n} {unit}")
# one small arc per factor of ten between A and B
step = 1 if xb >= xa else -1
jumps = math.floor(abs(xb - xa) + 1e-9)
t = np.linspace(0, 1, 30)
for j in range(jumps):
    x0 = xa + step * j
    ax.plot(x0 + step * t, 0.35 * 4 * t * (1 - t) + 0.05, color="C2", lw=1.5)
ax.set(xlabel=f"log10 of the value in {unit} (each whole step is a factor of ten)",
       ylim=(-1.3, 1.0), yticks=[],
       title=f"{KIND}: B/A = {raw:.3g} × 10^{expo} = {r_a:g} × 10^{r_n}")
lo, hi = math.floor(logs.min()) - 1, math.ceil(logs.max()) + 1
ax.set_xticks(range(lo, hi + 1, 2 if hi - lo > 24 else 1))
ax.legend(loc="upper left", fontsize=8)

print(f"A = {a:g} × 10^{m} {unit}")
print(f"B = {b:g} × 10^{n} {unit}")
print(f"B/A = {b:g}/{a:g} × 10^({n} - ({m})) = {raw:.3g} × 10^{expo} = {r_a:g} × 10^{r_n}")
rest = ratio / 10**(step * jumps)   # the factor left after the whole jumps
print(f"orders of magnitude apart: {math.log10(ratio):.2f} ({jumps} jumps of ×10, then ×{rest:.3g})")
plt.show()
