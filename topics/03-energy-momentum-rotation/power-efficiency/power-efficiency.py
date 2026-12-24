"""Power and efficiency.
A motor lifts a load through gears. The power needed follows from the work and the time; the losses in the
motor and in the gears decide how much more the socket must supply."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
MASS = 100.0        # load in kg (10 .. 1000)
HEIGHT = 10.0       # height of the lift in m (2 .. 20)
TIME = 10.0         # time for the lift in s (5 .. 60)
EFF_MOTOR = 0.90    # efficiency of the motor (0.50 .. 0.98)
EFF_GEARS = 0.80    # efficiency of the gears and the rope (0.50 .. 0.98)

G = 9.81            # gravity (m/s^2)
HP = 745.7          # one mechanical horsepower (W)

work = MASS * G * HEIGHT                    # useful energy (J)
p_useful = work / TIME
p_in = p_useful / (EFF_MOTOR * EFF_GEARS)   # efficiencies in a chain multiply
loss_motor = p_in * (1 - EFF_MOTOR)
loss_gears = p_in * EFF_MOTOR * (1 - EFF_GEARS)

fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.5, 4.2), layout="constrained")
# where the power goes: each bar starts where the previous one ends
names = ["from the\nsocket", "heat in\nthe motor", "heat in\nthe gears", "useful:\nlifting"]
values = np.array([p_in, loss_motor, loss_gears, p_useful])
bottoms = np.array([0, p_in - loss_motor, p_useful, 0])
ax.bar(names, values, bottom=bottoms, color=["C0", "C3", "C1", "C2"])
for i, (val, low) in enumerate(zip(values, bottoms)):
    ax.text(i, low + val + 0.015 * p_in, f"{val:.0f} W\n{100 * val / p_in:.0f} %", ha="center", va="bottom")
ax.set(ylabel="power (W)", ylim=(0, 1.2 * p_in), title="Where the power goes")

# the same work done in different times: power = work / time
times = np.linspace(5, 60, 200)
bx.plot(times, work / times, "C2", lw=2.5, label="useful power")
bx.plot(times, work / times / (EFF_MOTOR * EFF_GEARS), "C0", lw=2, label="power from the socket")
bx.plot([TIME, TIME], [p_useful, p_in], "o", color="k", label=f"lift in {TIME:g} s")
bx.set(xlabel="time for the lift (s)", ylabel="power (W)", xlim=(5, 60), ylim=(0, None),
       title=f"{MASS:g} kg raised by {HEIGHT:g} m")
bx.legend()

print(f"useful work           = {work / 1000:.2f} kJ")
print(f"useful power          = {p_useful:.1f} W = {p_useful / HP:.2f} hp")
print(f"force x speed         = {MASS * G:.0f} N x {HEIGHT / TIME:.2f} m/s = {MASS * G * HEIGHT / TIME:.1f} W")
print(f"overall efficiency    = {100 * EFF_MOTOR * EFF_GEARS:.1f} %")
print(f"power from the socket = {p_in:.1f} W")
print(f"heat: motor {loss_motor:.1f} W, gears {loss_gears:.1f} W")
print(f"energy from the socket for the whole lift = {p_in * TIME / 1000:.2f} kJ")
plt.show()
