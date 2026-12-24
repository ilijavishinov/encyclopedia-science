"""Heat transfer: conduction, convection and radiation.
Left: a cold wall warms up after the heating is switched on, until the same heat flows through every layer.
Right: a hot steel ball cools by convection and radiation, compared with Newton's law of cooling."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# --- knobs (same as on the page) ---
MATERIAL = "brick"   # brick, glass, wood, wool, steel, copper
THICKNESS = 0.22     # wall thickness in m (0.004 .. 0.40)
T_OUT = 0.0          # temperature outdoors in degrees C (-20 .. 15)
WIND = 4.0           # wind speed in m/s (0 .. 15)
T_BALL = 800.0       # starting temperature of the steel ball in degrees C (60 .. 1000)

SIGMA = 5.670374419e-8   # Stefan-Boltzmann constant, W/(m^2 K^4)
T_ROOM = 20.0            # degrees C
# conductivity W/(m K), density kg/m^3, specific heat J/(kg K)
MATERIALS = {"brick": (0.84, 1900, 840), "glass": (0.84, 2500, 840), "wood": (0.12, 500, 1700),
             "wool": (0.042, 25, 840), "steel": (14, 8000, 500), "copper": (390, 8960, 387)}

# --- the wall ---
k, rho, c = MATERIALS[MATERIAL]
h_in, h_out = 2.5 + 5.13, 4 + 4 * WIND + 4.6             # convection + radiation at the two faces
resistance = 1 / h_in + THICKNESS / k + 1 / h_out
flux = (T_ROOM - T_OUT) / resistance                     # steady state: the same W/m^2 through every layer

N = 41
dx = THICKNESS / (N - 1)
capacity = np.full(N, rho * c * dx)
capacity[[0, -1]] /= 2                                   # half cells at the two faces
K = np.zeros((N, N))                                     # heat leaving each cell per kelvin
for i in range(N - 1):
    K[i, i] += k / dx
    K[i + 1, i + 1] += k / dx
    K[i, i + 1] -= k / dx
    K[i + 1, i] -= k / dx
K[0, 0] += h_in
K[-1, -1] += h_out
source = np.zeros(N)
source[0], source[-1] = h_in * T_ROOM, h_out * T_OUT
r = THICKNESS / k / 4
tau_wall = rho * c * THICKNESS / (1 / (1 / h_in + r) + 1 / (1 / h_out + r))
dt = 10 * tau_wall / 240
A = np.diag(capacity / dt) + K                           # backward Euler: stable for any time step
wall = [np.full(N, float(T_OUT))]
for _ in range(240):
    wall.append(np.linalg.solve(A, capacity / dt * wall[-1] + source))

# --- the ball: 5 cm of blackened steel ---
radius, h, eps, c_steel = 0.025, 10.0, 0.9, 452.0
area, mass = 4 * np.pi * radius**2, 7870 * 4 / 3 * np.pi * radius**3
T0 = T_ROOM + 273.15


def radiation(T_c):
    return eps * SIGMA * area * ((T_c + 273.15) ** 4 - T0**4)


def convection(T_c):
    return h * area * (T_c - T_ROOM)


t = np.linspace(0, 5400, 541)
ball = solve_ivp(lambda _, T: -(radiation(T) + convection(T)) / (mass * c_steel), (0, 5400), [T_BALL],
                 t_eval=t, rtol=1e-8, atol=1e-8).y[0]
tau = mass * c_steel / ((h + 4 * eps * SIGMA * T0**3) * area)
newton = T_ROOM + (T_BALL - T_ROOM) * np.exp(-t / tau)

fig, (ax, bx) = plt.subplots(1, 2, figsize=(10, 4.2), layout="constrained")
x_cm = np.linspace(0, THICKNESS * 100, N)
for n, shade in [(0, "0.8"), (4, "0.65"), (12, "0.5"), (36, "0.35")]:
    ax.plot(x_cm, wall[n], color=shade, label=f"after {n * dt / 3600:.1f} h")
ax.plot(x_cm, wall[-1], "C1", lw=2.8, label="steady state")
ax.set(xlabel="position in the wall (cm)", ylabel="temperature (°C)", title=f"{MATERIAL}: {flux:.1f} W/m²")
ax.legend()
bx.plot(t / 60, ball, "C1", lw=2.8, label="ball with T⁴ radiation")
bx.plot(t / 60, newton, "C6", ls="--", label="Newton's law of cooling")
bx.set(xlabel="time (minutes)", ylabel="temperature (°C)", title="steel ball cooling in air")
bx.legend()

print(f"heat through the wall = {flux:.1f} W/m^2 (simulated: {h_out * (wall[-1][-1] - T_OUT):.1f})")
print(f"surfaces: inside {T_ROOM - flux / h_in:.1f} C, outside {T_OUT + flux / h_out:.1f} C")
print(f"ball at {T_BALL:g} C: radiates {radiation(T_BALL):.0f} W, convects {convection(T_BALL):.0f} W")
print(f"after 30 min: {np.interp(1800, t, ball):.0f} C (Newton's law: {np.interp(1800, t, newton):.0f} C)")
plt.show()
