"""Reaction rates and collision theory.
A flat (2-D) gas of hard disks A and B: an A-B collision reacts when the energy of the approach along the line
of centres is at least Ea and B hits A's reactive side. Compare the counts with exp(-Ea/RT) and the steric factor p."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
T = 400.0         # temperature in K (200 .. 1000)
N = 60            # molecules of A and of B, each (20 .. 150)
EA = 6.0          # activation energy in kJ/mol (0 .. 20)
SIDE = 180        # reactive side of A in degrees: 360, 180, 90 or 36 (p = SIDE / 360)
SEED = 3

# units: nm, ps, u; then 1 u nm^2/ps^2 is exactly 1 kJ/mol
KB = 0.00831446262                  # Boltzmann constant in u nm^2/(ps^2 K), = R in kJ/(mol K)
BW, BH, D, MASS, DT, TEND = 30.0, 18.0, 0.6, 30.0, 0.02, 400.0
MU, AREA = MASS / 2, BW * BH
rng = np.random.default_rng(SEED)

n = 2 * N
pos = np.empty((n, 2))
for i in range(n):                  # random start without overlaps
    while True:
        p = rng.uniform([D / 2, D / 2], [BW - D / 2, BH - D / 2])
        if i == 0 or np.min(np.sum((pos[:i] - p) ** 2, axis=1)) > 1.1 * D**2:
            pos[i] = p
            break
vel = rng.normal(0, np.sqrt(KB * T / MASS), (n, 2))
vel *= np.sqrt(n * KB * T / (0.5 * MASS * np.sum(vel**2)))     # kinetic energy exactly N k T (2-D)
kind = np.repeat([0, 1], N)         # 0 = A, 1 = B, 2 = C, 3 = D (products)
phi, omega = rng.uniform(0, 2 * np.pi, n), rng.normal(0, 1.5, n)
cos_half = np.cos(np.pi * SIDE / 360)
iu, ju = np.triu_indices(n, 1)

energies, ab, ab_hot, reactions, times, n_a = [], 0, 0, 0, [0.0], [N]
t = 0.0
while t < TEND - 1e-9:
    pos += vel * DT
    phi += omega * DT
    for k, top in ((0, BW), (1, BH)):                      # bounce off the walls
        low, high = pos[:, k] < D / 2, pos[:, k] > top - D / 2
        pos[low, k] = D - pos[low, k]
        pos[high, k] = 2 * (top - D / 2) - pos[high, k]
        vel[low | high, k] *= -1
    d = pos[ju] - pos[iu]
    close = np.nonzero(np.sum(d**2, axis=1) < D**2)[0]
    for c in close:
        i, j = iu[c], ju[c]
        dx, dv = pos[j] - pos[i], vel[j] - vel[i]
        dot = dx @ dv
        if dot >= 0:
            continue                                        # already moving apart
        vv = dv @ dv
        back = min(DT, (dot + np.sqrt(dot**2 + vv * (D**2 - dx @ dx))) / vv)   # time since contact
        cvec = dx - dv * back                               # line of centres at contact
        dotc = cvec @ dv
        if dotc >= 0:
            continue
        en = 0.5 * MU * dotc**2 / (cvec @ cvec)             # energy along the line of centres, kJ/mol
        energies.append(en)
        if kind[i] + kind[j] == 1:                          # an A meets a B
            ab += 1
            if en >= EA:
                ab_hot += 1
                a, b = (i, j) if kind[i] == 0 else (j, i)
                u = (pos[b] - pos[a]) - (vel[b] - vel[a]) * back
                u /= np.linalg.norm(u)
                if np.cos(phi[a]) * u[0] + np.sin(phi[a]) * u[1] >= cos_half - 1e-12:
                    kind[a], kind[b] = 2, 3
                    reactions += 1
        q = dotc / (cvec @ cvec) * cvec                     # elastic, equal masses: swap the normal components
        vel[i] += q
        vel[j] -= q
        pos[i] += q * back
        pos[j] -= q * back
    t += DT
    if t - times[-1] >= 1 - 1e-9:
        times.append(t)
        n_a.append(int(np.sum(kind == 0)))

energies = np.array(energies)
RT = KB * T
share_theory = np.exp(-EA / RT)
gmean = np.sqrt(np.pi * KB * T / (2 * MU))                  # mean approach speed in 2-D, nm/ps
k_theory = SIDE / 360 * share_theory * 2 * D * gmean        # ideal-gas collision theory, nm^2/ps

fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4.2), layout="constrained")
ts = np.linspace(0, TEND, 300)
ax.plot(times, n_a, "C0", lw=2, label="simulation")
ax.plot(ts, N / (1 + k_theory * N * ts / AREA), "k--", lw=1.2, label="ideal-gas collision theory")
ax.set(xlabel="time (ps)", ylabel="molecules of A left", ylim=(0, 1.05 * N), title=f"{N} A + {N} B at {T:g} K")
ax.legend()
emax = max(5 * RT, 1.5 * EA, 4)
bins = np.linspace(0, emax, 31)
h, _ = np.histogram(energies, bins=bins)
mid = 0.5 * (bins[1:] + bins[:-1])
bx.bar(mid, h / len(energies) / np.diff(bins), width=0.92 * np.diff(bins), color=np.where(mid >= EA, "C7", "C0"))
es = np.linspace(0, emax, 200)
bx.plot(es, np.exp(-es / RT) / RT, "C1", lw=2, label="theory exp(−E/RT)/RT")
bx.axvline(EA, color="C7", lw=2)
bx.set(xlabel="energy along the line of centres (kJ/mol)", ylabel="share per kJ/mol",
       title=f"{len(energies)} collisions, Ea = {EA:g} kJ/mol")
bx.legend()

print(f"share of all collisions with E >= Ea: {np.mean(energies >= EA):.4f} (theory exp(-Ea/RT) = {share_theory:.4f})")
print(f"mean collision energy along the line of centres: {energies.mean():.3f} kJ/mol (theory RT = {RT:.3f})")
print(f"A-B collisions {ab}, energetic {ab_hot}, reacted {reactions}"
      + (f"; right orientation {reactions / ab_hot:.3f} (theory p = {SIDE / 360:.3f})" if ab_hot else ""))
print(f"A left after {TEND:g} ps: {n_a[-1]} of {N}; ideal-theory half-life {AREA / (k_theory * N):.0f} ps")
plt.show()
