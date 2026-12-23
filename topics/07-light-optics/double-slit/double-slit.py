"""Young's double slit and interference.
Computes the brightness on a screen behind two slits (two-slit interference times single-slit diffraction),
the fringe spacing lambda L / d, and a snapshot of the two overlapping waves (with d/lambda shrunk 100-fold)."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
LAM = 532e-9      # wavelength in m (380e-9 .. 750e-9)
D = 0.25e-3       # distance between the slit centres in m (0.05e-3 .. 1e-3)
L = 2.0           # distance to the screen in m (0.5 .. 5)
A = 0.05e-3       # width of each slit in m (0.01e-3 .. 0.2e-3)
BOTH = True       # both slits open (True) or one slit only (False)


def intensity(y):
    """Brightness at height y on the screen, relative to the double slit's central peak (far-field formula)."""
    s = y / np.hypot(y, L)                       # sin(theta)
    envelope = np.sinc(A * s / LAM) ** 2         # np.sinc(x) = sin(pi x) / (pi x)
    if BOTH:
        return envelope * np.cos(np.pi * D * s / LAM) ** 2
    return 0.25 * envelope


A = min(A, 0.9 * D)   # as on the page: the slits may not overlap
dy = LAM * L / D
y_env = LAM * L / A
ymax = min(1.2 * y_env, 12 * dy)
y = np.linspace(-ymax, ymax, 4001)

# snapshot of the waves: plane wave from the left, two in-step point sources, wavelength = 1 unit
dv = max(0.6, D / LAM / 100)
gx, gy = np.meshgrid(np.linspace(0.05, 30, 500), np.linspace(-12, 12, 400))
psi = np.zeros_like(gx)
for sy in ([dv / 2, -dv / 2] if BOTH else [dv / 2]):
    r = np.hypot(gx, gy - sy)
    psi += np.cos(2 * np.pi * r) / np.sqrt(r + 0.5)

fig, (ax, bx) = plt.subplots(2, 1, figsize=(7.5, 7), layout="constrained")
ax.imshow(psi, extent=(0.05, 30, -12, 12), origin="lower", cmap="RdBu_r", vmin=-1.3, vmax=1.3, aspect="equal")
ax.set(xlabel="distance from the slits (wavelengths)", ylabel="height (wavelengths)",
       title=f"waves behind the slits (d/λ shrunk 100×: {D / LAM:.0f} → {dv:.1f})")
bx.plot(y * 1000, intensity(y), "C0", lw=1.8, label="brightness on the screen")
bx.plot(y * 1000, (1 if BOTH else 0.25) * np.sinc(A * (y / np.hypot(y, L)) / LAM) ** 2, "k--", lw=1,
        label="one slit's spreading")
bx.set(xlabel="position on the screen y (mm)", ylabel="brightness", xlim=(-ymax * 1000, ymax * 1000), ylim=(0, 1.1),
       title=f"λ = {LAM * 1e9:.0f} nm, d = {D * 1000:.2f} mm, L = {L:g} m, a = {A * 1000:.3f} mm")
bx.legend(loc="upper right", fontsize=8)

print(f"fringe spacing lambda L / d = {dy * 1000:.2f} mm")
print(f"first bright fringe at {np.arcsin(min(1, LAM / D)) * 1000:.2f} mrad")
print(f"first zero of the single-slit hump at {y_env * 1000:.1f} mm")
print(f"brightness halfway between the middle and the first bright fringe: {intensity(dy / 2):.3f}")
plt.show()
