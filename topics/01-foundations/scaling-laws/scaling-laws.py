"""Scaling laws: what happens to a person when every length is multiplied by k.
Lengths grow as k, areas as k squared, volumes as k cubed, so strength compared with weight falls as 1/k.
The exponents are also measured back from the computed curves, as slopes on a log-log graph."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
K = 10.0                 # scale factor of all lengths (0.0025 .. 10); ant size: 0.005 / 1.70
THICKEN = False          # True: thicken the bones so that they carry the same number of body weights

HEIGHT = 1.70            # m, the person at k = 1
MASS = 70.0              # kg
SKIN = 1.8               # m^2
BREAKING = 10.0          # a thigh bone breaks under about this many body weights (Haldane)
FALL_SPEED = 55.0        # m/s, terminal velocity of a person


def scaled(k, thicken=False):
    """Everything that changes when all lengths are multiplied by k (same shape, same material)."""
    k = np.asarray(k, float)
    area, volume = k**2, k**3
    thickness = k**1.5 if thicken else k            # bone cross-section must follow the weight, k^3
    return {
        "height": HEIGHT * k,
        "skin": SKIN * area,
        "mass": MASS * volume,
        "thickness": thickness,
        "capacity": BREAKING * thickness**2 / volume,   # strength ~ cross-section, load ~ weight
        "fall": FALL_SPEED * np.sqrt(volume / area),    # drag ~ area, weight ~ volume
    }


now = scaled(K, THICKEN)
k = np.geomspace(0.0025, 10, 200)
curves = {
    "length": (k, "C0", "-"),
    "area, strength": (scaled(k)["skin"] / SKIN, "C2", "-"),
    "volume, weight": (scaled(k)["mass"] / MASS, "C1", "-"),
    "strength ÷ weight": (scaled(k, THICKEN)["capacity"] / BREAKING, "C6", "--"),
}

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 4.2), layout="constrained", width_ratios=[1.5, 1])
slopes = {}
for name, (y, color, style) in curves.items():
    slopes[name] = np.polyfit(np.log10(k), np.log10(y), 1)[0]       # the exponent is the slope
    ax1.loglog(k, y, color=color, ls=style, lw=2, label=f"{name}: slope {slopes[name]:+.0f}")
ax1.axvline(K, color="0.6", ls=":")
ax1.set(xlabel="scale factor k", ylabel="times the original", title="Power laws are straight lines")
ax1.legend()

sizes = np.array([0.005, 0.09, 1.70, 3.40, 17.0]) / HEIGHT
labels = ["ant size\n5 mm", "mouse size\n9 cm", "person\n1.70 m", "×2\n3.40 m", "giant\n17 m"]
carry = scaled(sizes, THICKEN)["capacity"]
ax2.bar(labels, carry, color="C6")
ax2.bar_label(ax2.containers[0], [f"{c:.0f}" for c in carry], fontsize=8)
ax2.axhline(1, color="C7", lw=1.5)
ax2.set(yscale="log", ylim=(0.5, 1e4), ylabel="body weights the bones carry", title="Small is strong")
ax2.tick_params(axis="x", labelsize=7)

print(f"scale factor k = {K:g}" + ("  (bones thickened)" if THICKEN else ""))
print(f"height        {now['height']:.4g} m   (x {K:.3g})")
print(f"skin area     {now['skin']:.4g} m^2 (x {K**2:.3g})")
print(f"mass          {now['mass']:.4g} kg  (x {K**3:.3g})")
print(f"bone thickness x {now['thickness']:.3g}")
print(f"bones carry   {now['capacity']:.4g} body weights")
print(f"skin per kg   {now['skin'] / now['mass']:.3g} m^2/kg")
print(f"falling speed {now['fall']:.1f} m/s")
print("measured exponents: " + ", ".join(f"{n} {s:+.2f}" for n, s in slopes.items()))
print(f"inverse square: sunlight at Mars = 1361 / 1.524^2 = {1361 / 1.524**2:.0f} W/m^2")
plt.show()
