"""Sound waves and the speed of sound.
A loudspeaker moves the gas at one end of a 4 m tube; the wave equation for its displacement is stepped
(leapfrog scheme). Two microphones time the sound; the speed is compared with sqrt(gamma R T / M)."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
F_TONE = 340.0   # frequency of the tone in Hz (100 .. 1000)
T_CELSIUS = 20.0 # temperature in degrees Celsius (-30 .. 40)
GAS = "air"      # "air", "he" (helium) or "co2" (carbon dioxide)

# gas: gamma, molar mass (kg/mol)
GASES = {"air": (1.4, 0.0289647), "he": (5 / 3, 0.0040026), "co2": (1.3, 0.0440095)}
R, P_ATM, P0 = 8.314462618, 101325.0, 1.0    # gas constant (J/(mol K)), pressure, swing of the tone (Pa)
DX, LENGTH, T_RUN = 0.01, 4.0, 0.03          # m, m, s
MIC_A, MIC_B, MARK = 1.0, 2.75, 2.0          # microphones and the marked bit of gas (m)

gamma, molar = GASES[GAS]
kelvin = T_CELSIUS + 273.15
speed = np.sqrt(gamma * R * kelvin / molar)
density = P_ATM * molar / (R * kelvin)
omega = 2 * np.pi * F_TONE
s0 = P0 / (density * speed * omega)          # largest displacement of the gas (m)
DT = 0.8 * DX / speed
x = np.arange(int(round(LENGTH / DX)) + 1) * DX
iA, iB, iM = (int(round(q / DX)) for q in (MIC_A, MIC_B, MARK))


def cone(t):
    """Position of the loudspeaker cone (m); the tone swells up during its first cycle."""
    swell = np.sin(0.5 * np.pi * min(t * F_TONE, 1.0)) ** 2
    return s0 * swell * np.sin(omega * t)


def pressure(s, i):
    """Extra pressure (Pa) at grid point i: minus the bulk modulus gamma*p times the stretch ds/dx."""
    return -gamma * P_ATM * (s[i + 1] - s[i - 1]) / (2 * DX)


def arrival(t, p):
    """Time of the first upward zero crossing after the first clear low."""
    low = np.argmax(p < -0.5)
    i = low + np.argmax((p[low:-1] < 0) & (p[low + 1:] >= 0))
    return t[i] - p[i] * (t[i + 1] - t[i]) / (p[i + 1] - p[i])


old, now = np.zeros_like(x), np.zeros_like(x)
r = (0.8 - 1) / (0.8 + 1)                    # open far end (Mur boundary)
times, at_A, at_B, marked = [0.0], [0.0], [0.0], [0.0]
for n in range(1, int(T_RUN / DT) + 2):
    new = np.empty_like(now)
    new[1:-1] = 2 * now[1:-1] - old[1:-1] + 0.64 * (now[2:] - 2 * now[1:-1] + now[:-2])
    new[0] = cone(n * DT)
    new[-1] = now[-2] + r * (new[-2] - now[-1])
    old, now = now, new
    times.append(n * DT)
    at_A.append(pressure(now, iA))
    at_B.append(pressure(now, iB))
    marked.append(now[iM])
times, at_A, at_B = np.array(times), np.array(at_A), np.array(at_B)
delay = arrival(times, at_B) - arrival(times, at_A)

fig, (ax, bx) = plt.subplots(2, 1, figsize=(7.5, 5.8), layout="constrained")
inner = np.arange(1, len(x) - 1)
ax.plot(x[inner], pressure(now, inner), "C0", lw=2.2, label="extra pressure (Pa)")
ax.plot(x, now / s0, "C4--", lw=1.4, label=f"displacement / {s0 * 1e6:.2f} µm")
ax.plot([MIC_A, MIC_B], [at_A[-1], at_B[-1]], "ko", ms=5, label="microphones A and B")
ax.set(xlabel="position x (m)", ylabel="pressure, displacement", ylim=(-1.4, 1.9),
       title=f"{F_TONE:g} Hz, {T_CELSIUS:g} °C, {GAS}, t = {times[-1] * 1000:.0f} ms")
ax.legend(loc="upper right", fontsize=8, ncols=3)
bx.plot(times * 1000, at_A, "C1", label=f"microphone A ({MIC_A:g} m)")
bx.plot(times * 1000, at_B, "C2", label=f"microphone B ({MIC_B:g} m)")
bx.set(xlabel="time t (ms)", ylabel="extra pressure (Pa)", ylim=(-1.4, 1.9))
bx.legend(loc="upper right", fontsize=8, ncols=2)

print(f"speed of sound: formula {speed:.1f} m/s, measured {(MIC_B - MIC_A) / delay:.1f} m/s "
      f"({delay * 1000:.2f} ms from A to B)")
print(f"wavelength: {speed / F_TONE:.3f} m, density: {density:.3f} kg/m³")
print(f"marked gas: farthest from home {np.abs(marked).max() * 1e6:.2f} µm, "
      f"top speed {omega * s0 * 1000:.2f} mm/s")
print(f"time for 1 km: {1000 / speed:.2f} s")
plt.show()
