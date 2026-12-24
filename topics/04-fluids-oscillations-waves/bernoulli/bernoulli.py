"""Fluid flow and Bernoulli's equation.
Water flows steadily through a 5 cm pipe with a throat and a raised outlet: continuity gives the speed, Bernoulli
the pressure along the pipe, and the venturi formula recovers the flow rate from the measured pressure drop."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
Q_LPS = 2.0        # flow rate in L/s (0.05 .. 6)
D2_CM = 2.5        # throat diameter in cm (1.5 .. 5)
DZ = 1.0           # outlet raised by, in m (0 .. 3)
P1_KPA = 30.0      # inlet gauge pressure in kPa (10 .. 60)

RHO, G, MU = 998.0, 9.81, 1.0016e-3      # water at 20 C: density (kg/m^3), viscosity (Pa s, IAPWS)
P_ATM, P_VAP, D1 = 101325.0, 2339.0, 0.05  # air pressure, vapour pressure of water at 20 C (Pa), pipe diameter (m)
KX = [0, 0.9, 1.3, 1.9, 2.3, 2.9, 4.0]    # inlet | contraction | throat | widening | | climb | outlet (m)


def smooth(u):
    return u * u * (3 - 2 * u)


def geometry(x):
    """Pipe diameter D (m) and centre height z (m) at position x (m), the same shape as on the page."""
    d2 = D2_CM / 100
    D = np.full_like(x, D1)
    m = (x > KX[1]) & (x < KX[2]); D[m] = D1 + (d2 - D1) * smooth((x[m] - KX[1]) / (KX[2] - KX[1]))
    m = (x >= KX[2]) & (x <= KX[3]); D[m] = d2
    m = (x > KX[3]) & (x < KX[4]); D[m] = d2 + (D1 - d2) * smooth((x[m] - KX[3]) / (KX[4] - KX[3]))
    z = np.where(x >= KX[5], DZ, np.where(x > KX[4], DZ * smooth(np.clip((x - KX[4]) / (KX[5] - KX[4]), 0, 1)), 0))
    return D, z


q = Q_LPS / 1000
x = np.linspace(0, 4, 801)
D, z = geometry(x)
A = np.pi * D**2 / 4
v = q / A                                           # continuity: Q = A v everywhere
v1 = v[0]
p = P1_KPA * 1000 + 0.5 * RHO * (v1**2 - v**2) - RHO * G * z   # Bernoulli from the inlet
Re = RHO * v * D / MU

fig, (ax, bx) = plt.subplots(2, 1, figsize=(8, 6.5), layout="constrained", sharex=True)
ax.plot(x, p / 1000, "C1", lw=2.5, label="gauge pressure p")
ax.plot(x, 0.5 * RHO * v**2 / 1000, "C2", lw=2, label="motion energy ½ρv²")
ax.plot(x, RHO * G * z / 1000, "C3", lw=2, label="height energy ρgz")
ax.plot(x, (p + 0.5 * RHO * v**2 + RHO * G * z) / 1000, "C6--", lw=1.5, label="sum (constant)")
ax.axhline(0, color="0.6", lw=1)
ax.set(ylabel="energy per m³ (kPa)", title=f"{Q_LPS:g} L/s, throat {D2_CM:g} cm, outlet {DZ:g} m up")
ax.legend(fontsize=8, ncol=2)
bx.plot(x, v, "C0", lw=2.5)
bx.set(xlabel="position along the pipe (m)", ylabel="flow speed v (m/s)")

i1, i2, i3 = np.searchsorted(x, [0.45, 1.6, 3.45])
for name, i in [("inlet", i1), ("throat", i2), ("outlet", i3)]:
    kind = "laminar" if Re[i] < 2300 else "transitional" if Re[i] < 4000 else "turbulent"
    print(f"{name}: v = {v[i]:.2f} m/s, gauge p = {p[i] / 1000:.1f} kPa, Re = {Re[i]:,.0f} ({kind})")
total = (p + 0.5 * RHO * v**2 + RHO * G * z) / 1000
print(f"total energy per m^3 everywhere: {total.min():.2f} .. {total.max():.2f} kPa")
dp = p[i1] - p[i2]
A1, A2 = np.pi * D1**2 / 4, np.pi * (D2_CM / 100) ** 2 / 4
if A2 < A1:
    print(f"venturi meter: from the pressure drop {dp / 1000:.2f} kPa, "
          f"Q = {A2 * np.sqrt(2 * dp / (RHO * (1 - (A2 / A1) ** 2))) * 1000:.3f} L/s")
else:
    print("no throat (it is as wide as the pipe): no pressure drop to measure the flow with")
if p[i2] + P_ATM < P_VAP:
    print("throat pressure below the vapour pressure of water: cavitation, the ideal model fails")
plt.show()
