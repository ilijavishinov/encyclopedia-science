"""SI units and prefixes.
Typical sizes from a proton to the observable universe on one logarithmic ruler, the window of sizes
the page's view shows at the chosen zoom, and an exact prefix conversion."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
ZOOM = -5.0          # view width is 10**ZOOM metres (-15 .. 27)
NUMBER = 2.5         # converter: the number (0.5 .. 1000)
UNIT = "m"           # converter: "m", "g", "s", "J", "W" or "Hz"
FROM = "k"           # prefix to convert from: "T", "G", "M", "k", "h", "da", "", "d", "c", "m", "µ", "n", "p"
TO = "m"             # prefix to convert to (same options)

PREFIX = {"T": 12, "G": 9, "M": 6, "k": 3, "h": 2, "da": 1, "": 0,
          "d": -1, "c": -2, "m": -3, "µ": -6, "n": -9, "p": -12}
SYMBOL_OF = {-30: "q", -27: "r", -24: "y", -21: "z", -18: "a", -15: "f", -12: "p", -9: "n", -6: "µ", -3: "m",
             0: "",
             3: "k", 6: "M", 9: "G", 12: "T", 15: "P", 18: "E", 21: "Z", 24: "Y", 27: "R", 30: "Q"}
WINDOW = 3           # the view lists things between 10**(ZOOM-3) m and 10**ZOOM m

# typical sizes in metres (rounded)
OBJECTS = {
    "proton": 1.7e-15, "uranium nucleus": 1.5e-14, "hydrogen atom": 1.06e-10, "water molecule": 2.8e-10,
    "DNA helix (width)": 2e-9, "flu virus": 1e-7, "green light (wavelength)": 5.5e-7,
    "E. coli bacterium": 2e-6,
    "red blood cell": 7.5e-6, "human hair (width)": 7e-5, "sand grain": 5e-4, "1-euro coin": 2.3e-2,
    "person": 1.7, "Eiffel Tower": 330, "Mount Everest (height)": 8849, "Earth (diameter)": 1.2756e7,
    "Earth-Moon distance": 3.844e8, "Sun (diameter)": 1.3927e9, "Earth-Sun distance (1 au)": 1.496e11,
    "1 light-year": 9.461e15, "to Proxima Centauri": 4.01e16, "Milky Way (diameter)": 9.5e20,
    "to the Andromeda galaxy": 2.4e22, "observable universe (diameter)": 8.8e26,
}


def with_prefix(value, unit):
    """7.5e-6, 'm' -> '7.5 µm': pick the prefix that leaves a number between 1 and 1000."""
    p = int(3 * np.floor(round(np.log10(value), 9) / 3))
    p = min(30, max(-30, p))
    m = float(f"{value / 10.0**p:.3g}")
    if m >= 1000 and p < 30:
        p += 3
        m = float(f"{value / 10.0**p:.3g}")
    return f"{m:g} {SYMBOL_OF[p]}{unit}"


def convert(n1, from_prefix, to_prefix):
    """n1 * 10**p1 units = n2 * 10**p2 units  ->  n2 = n1 * 10**(p1 - p2)."""
    k = PREFIX[from_prefix] - PREFIX[to_prefix]
    return n1 * 10.0**k, k


names = list(OBJECTS)
logs = np.log10([OBJECTS[n] for n in names])
in_view = [n for n, e in zip(names, logs) if ZOOM - WINDOW < e <= ZOOM + 1e-9]

fig, ax = plt.subplots(figsize=(7.5, 6), layout="constrained")
ax.axvspan(ZOOM - WINDOW, ZOOM, color="C1", alpha=0.2, label="range shown in the page's view")
for i, (n, e) in enumerate(zip(names, logs)):
    shown = n in in_view
    ax.plot(e, i, "o", color="C1" if shown else "C0", ms=6)
    ax.text(e + 0.4, i, f"{n}  ({with_prefix(OBJECTS[n], 'm')})", va="center", fontsize=8,
            fontweight="bold" if shown else "normal")
ax.set_xticks(range(-15, 28, 3), [f"1 {SYMBOL_OF[e]}m" for e in range(-15, 28, 3)], fontsize=8)
ax.set(xlim=(-15.5, 33), ylim=(-1, len(names)), yticks=[], xlabel="size (logarithmic: each tick is ×1000)",
       title="From a proton to the observable universe")
ax.legend(loc="lower right")

n2, k = convert(NUMBER, FROM, TO)
print(f"view width: {with_prefix(10.0**ZOOM, 'm')} (10^{ZOOM:.1f} m)")
print("things in view:", len(in_view), "->", ", ".join(in_view) if in_view else "none")
print(f"conversion: {NUMBER:g} {FROM}{UNIT} = {n2:,.10g} {TO}{UNIT}".replace(",", " "))
print(f"factor: 10^{k}")
print(f"orders of magnitude from proton to universe: {np.log10(8.8e26 / 1.7e-15):.1f}")
plt.show()
