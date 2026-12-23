"""Scalars and vectors.
Adds two vectors tip to tail and by components, and shows how the length of the sum changes as B turns once
around: it always stays between |A| - |B| and |A| + |B|."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
A = np.array([4.0, 1.0])     # vector A (x, y); drag range on the page about -10 .. 10 by -6 .. 6
B = np.array([1.0, 3.0])     # vector B (x, y)
MODE = "sum"                 # "sum" for A + B, "diff" for A - B


def magnitude(v):
    """Pythagoras: |v| = sqrt(vx^2 + vy^2)."""
    return np.sqrt(v[0] ** 2 + v[1] ** 2)


def angle_deg(v):
    """Angle from the +x axis, counter-clockwise, 0..360 degrees (atan2 picks the right quarter)."""
    return np.degrees(np.arctan2(v[1], v[0])) % 360


def rotate(v, deg):
    t = np.radians(deg)
    return np.array([v[0] * np.cos(t) - v[1] * np.sin(t), v[0] * np.sin(t) + v[1] * np.cos(t)])


R = A + B if MODE == "sum" else A - B          # add (or subtract) the components separately
Bmoved = B if MODE == "sum" else -B             # the arrow that is put at the tip of A

# turn B once around and record |A + B| (or |A - B|)
turns = np.linspace(0, 360, 721)
lengths = np.array([magnitude(A + rotate(B, d) if MODE == "sum" else A - rotate(B, d)) for d in turns])

fig, (ax, bx) = plt.subplots(1, 2, figsize=(10, 4.4), layout="constrained",
                             gridspec_kw={"width_ratios": [1, 1.15]})
arrow = dict(angles="xy", scale_units="xy", scale=1, width=0.012)
for v, o, c, lab in [(A, (0, 0), "C0", "A"), (B, (0, 0), "C1", "B"), (Bmoved, A, "C1", None)]:
    ax.quiver(*o, *v, color=c, alpha=1 if lab else 0.55, label=lab, **arrow)
ax.plot([0, R[0], R[0]], [0, 0, R[1]], "--", color="C2", lw=1, label="components of the result")
ax.quiver(0, 0, *R, color="C2", label="A + B" if MODE == "sum" else "A - B", **arrow)
lim = max(7, np.abs(np.concatenate([A, B, R])).max() + 1)
ax.set(xlim=(-lim, lim), ylim=(-lim, lim), aspect="equal", xlabel="x", ylabel="y", title="Tip to tail")
ax.axhline(0, color="0.6", lw=0.8)
ax.axvline(0, color="0.6", lw=0.8)
ax.legend(loc="lower left", fontsize=8)

bx.plot(turns, lengths, "C2", lw=2, label="length of the result")
bx.axhline(magnitude(A) + magnitude(B), color="C0", ls="--", label="|A| + |B|")
bx.axhline(abs(magnitude(A) - magnitude(B)), color="C1", ls="--", label="| |A| - |B| |")
bx.set(xlabel="extra turn of B (degrees)", ylabel="length (grid units)", xlim=(0, 360), ylim=(0, None),
       title="Rotate B once around")
bx.legend(fontsize=8)

print(f"A = ({A[0]:g}, {A[1]:g}), |A| = {magnitude(A):.2f}, angle {angle_deg(A):.1f} deg")
print(f"B = ({B[0]:g}, {B[1]:g}), |B| = {magnitude(B):.2f}, angle {angle_deg(B):.1f} deg")
name = "A + B" if MODE == "sum" else "A - B"
print(f"{name} = ({R[0]:g}, {R[1]:g}), length {magnitude(R):.2f}, angle {angle_deg(R):.1f} deg")
print(f"|A| + |B| = {magnitude(A) + magnitude(B):.2f}")
print(f"while rotating B: smallest {lengths.min():.2f}, largest {lengths.max():.2f}")
plt.show()
