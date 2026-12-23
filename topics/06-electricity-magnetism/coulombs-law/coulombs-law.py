"""Coulomb's law.
Computes the force between two small charged balls, lets them fly apart (or together) in empty space with
SciPy's ODE solver, and compares the electric force with gravity for the same pair, F = k q1 q2 / r^2."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# --- knobs (same as on the page) ---
Q1 = 20e-9        # charge of ball 1 in coulombs (-30e-9 .. 30e-9)
Q2 = 20e-9        # charge of ball 2 in coulombs (-30e-9 .. 30e-9)
R = 0.05          # distance between the centres in m (0.02 .. 0.5)
PAIR = "balls"    # comparison with gravity: "balls", "pp" (two protons), "pe" (proton and electron), "ee"

K = 8.9875517862e9          # Coulomb constant 1/(4 pi eps0), N m^2 C^-2 (CODATA 2022)
G = 6.67430e-11             # gravitational constant, m^3 kg^-1 s^-2 (CODATA 2022)
E = 1.602176634e-19         # elementary charge, C (exact)
MP, ME = 1.67262192595e-27, 9.1093837139e-31   # proton and electron mass, kg (CODATA 2022)
MB, RB = 1e-3, 0.01         # each ball: mass 1 g, radius 1 cm
PAIRS = {"balls": ((Q1, Q2), (MB, MB)), "pp": ((E, E), (MP, MP)), "pe": ((E, -E), (MP, ME)), "ee": ((-E, -E), (ME, ME))}


def force(q1, q2, r):
    """Signed Coulomb force in N: positive = repulsion, negative = attraction."""
    return K * q1 * q2 / r**2


mu = MB / 2                 # reduced mass of two equal balls
c = K * Q1 * Q2


def rhs(t, s):
    d, v = s                # separation and its rate of change
    return [v, c / (mu * d**2)]


def stop(t, s):             # touching, or 50 cm apart (the edge of the page's picture)
    return (s[0] - 2 * RB) * (0.5 - s[0])


stop.terminal = True
sol = solve_ivp(rhs, (0, 1e4 if c != 0 else 1.0), [R, 0.0], events=stop, rtol=1e-11, atol=1e-14, dense_output=True)
t_end, (d_end, v_end) = sol.t[-1], sol.y[:, -1]
energy = 0.5 * mu * sol.y[1] ** 2 + c / sol.y[0]

fig, (ax, bx, cx) = plt.subplots(1, 3, figsize=(12, 4), layout="constrained")
rs = np.linspace(2 * RB, 0.5, 400)
F = abs(force(Q1, Q2, R))
ax.plot(rs, abs(force(Q1, Q2, rs)) * 1e3, "C7" if c > 0 else "C0", lw=2,
        label="repulsion" if c > 0 else "attraction")
for k, mk in [(1, "o"), (2, "s"), (3, "^")]:
    if k * R <= 0.5:
        ax.plot(k * R, F / k**2 * 1e3, mk, color="k", mfc="none" if k > 1 else "k", label=f"r = {k * R:.2f} m: F/{k * k}")
ax.axvline(2 * RB, color="0.6", ls="--", lw=1)
ax.set(xlabel="distance between the centres r (m)", ylabel="force F (mN)", ylim=(0, max(F * 1e3 / 0.6**2 * 1.05, 1e-3)),
       title=f"{Q1 * 1e9:+.0f} nC and {Q2 * 1e9:+.0f} nC")
ax.legend(fontsize=8)

bx.plot(sol.t, sol.y[0] * 100, "C2", lw=2)
bx.set(xlabel="time after letting go (s)", ylabel="distance between the centres (cm)", title="alone in empty space")

(qa, qb), (ma, mb) = PAIRS[PAIR]
fe, fg = abs(force(qa, qb, R)), G * ma * mb / R**2
cx.barh([1, 0], [np.log10(max(fe, 1e-72)) + 72, np.log10(fg) + 72], left=-72, color=["C7", "C0"])
cx.set_yticks([1, 0], ["electric", "gravitational"])
cx.set(xlim=(-72, 0), xlabel="force (N), as a power of ten", title=f"{PAIR}: ratio {fe / fg:.3g}")  # 0 if a charge is 0

print(f"force on each ball: {F * 1e3:.3f} mN ({'repulsion' if c > 0 else 'attraction'})")
print(f"weight of one ball: {MB * 9.80665 * 1e3:.2f} mN; gravity between the balls: {G * MB**2 / R**2:.3g} N")
print(f"after letting go: {t_end:.3f} s until r = {d_end * 100:.1f} cm, each ball at {abs(v_end) / 2 * 100:.1f} cm/s")
if c != 0:
    print(f"energy drift of the ODE solution: {np.ptp(energy) / abs(energy[0]):.1e}")
print(f"electric / gravity for {PAIR}: {fe / fg:.3e}")
plt.show()
