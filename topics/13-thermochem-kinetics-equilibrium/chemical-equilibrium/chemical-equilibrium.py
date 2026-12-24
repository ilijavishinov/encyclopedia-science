"""Dynamic equilibrium and the equilibrium constant.
Gillespie's exact stochastic simulation of A <=> B (or A + B <=> C) with a few hundred molecules, next to the
rate equations solved with RK4: the amounts level off, the two directions keep running at equal rates, Q -> K."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
MODE = "iso"      # "iso": A <=> B, or "assoc": A + B <=> C
KF = 0.30         # forward rate constant: 1/s for A -> B, L/(mol s) for A + B -> C (0.05 .. 2)
KR = 0.10         # reverse rate constant, 1/s (0.05 .. 2)
A0 = 200          # molecules of A at the start (0 .. 200)
B0 = 0            # molecules of B at the start (0 .. 200)
T_END = 40.0      # seconds
SEED = 1

OMEGA = 100       # molecules per (mol/L): 100 molecules make 1.00 mol/L
assoc = MODE == "assoc"
rng = np.random.default_rng(SEED)


def propensities(n):     # events per second for the forward and the reverse reaction
    a, b, c = n
    return (KF * a * b / OMEGA, KR * c) if assoc else (KF * a, KR * b)


def change(fwd):
    if assoc:
        return np.array([-1, -1, 1]) if fwd else np.array([1, 1, -1])
    return np.array([-1, 1, 0]) if fwd else np.array([1, -1, 0])


n, t = np.array([A0, B0, 0]), 0.0
ts, ns, events = [0.0], [n.copy()], []
while True:                                     # Gillespie: wait an exponential time, then pick which event
    af, ar = propensities(n)
    total = af + ar
    if total == 0:
        break
    t += rng.exponential(1 / total)
    if t > T_END:
        break
    fwd = rng.random() * total < af
    n = n + change(fwd)
    ts.append(t)
    ns.append(n.copy())
    events.append((t, fwd))
ts, ns = np.array(ts), np.array(ns) / OMEGA


def rhs(c):
    f, r = (KF * c[0] * c[1], KR * c[2]) if assoc else (KF * c[0], KR * c[1])
    return np.array([r - f, r - f, f - r]) if assoc else np.array([r - f, f - r, 0])


h, c = 0.02, np.array([A0, B0, 0]) / OMEGA      # rate equations with RK4
grid, ode = np.arange(0, T_END + h / 2, h), []
for _ in grid:
    ode.append(c)
    k1 = rhs(c); k2 = rhs(c + h / 2 * k1); k3 = rhs(c + h / 2 * k2); k4 = rhs(c + h * k3)
    c = c + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
ode = np.array(ode)

K = KF / KR
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4.2), layout="constrained")
names = ["A", "B", "C"]
for i in range(3 if assoc else 2):
    ax.step(ts, ns[:, i], where="post", color=f"C{i}", lw=1.6, label=f"[{names[i]}] (molecules)")
    ax.plot(grid, ode[:, i], color=f"C{i}", ls="--", lw=1.2)
ax.set(xlabel="time (s)", ylabel="concentration (mol/L)", title="amounts level off (dashed: rate equations)")
ax.legend()
ev_t = np.array([e[0] for e in events])
ev_f = np.array([e[1] for e in events], bool)
edges = np.arange(0, T_END + 1, 1.0)
bx.step(edges[:-1], np.histogram(ev_t[ev_f], edges)[0] / OMEGA, where="post", color="C3", label="forward (counted)")
bx.step(edges[:-1], np.histogram(ev_t[~ev_f], edges)[0] / OMEGA, where="post", color="C7", label="reverse (counted)")
fw = KF * ode[:, 0] * ode[:, 1] if assoc else KF * ode[:, 0]
rv = KR * ode[:, 2] if assoc else KR * ode[:, 1]
bx.plot(grid, fw, "C3--", lw=1.2)
bx.plot(grid, rv, "C7--", lw=1.2)
bx.set(xlabel="time (s)", ylabel="reaction rate (mol/(L·s))", title="both directions keep running")
bx.legend()

late = (ts > T_END - 20) | (ts == ts[-1])       # states of the last 20 s (at least the final one)
dur = np.diff(np.append(ts, T_END))             # time spent in each state, for time averages
w = dur[late] / dur[late].sum()
avg = (ns[late] * w[:, None]).sum(axis=0)
den = avg[0] * avg[1] if assoc else avg[0]
q = (avg[2] if assoc else avg[1]) / den if den > 0 else np.nan
print(f"K = kf / kr = {K:.2f}{' L/mol' if assoc else ''}")
print("rate equations at the end: " + ", ".join(f"[{names[i]}] = {ode[-1, i]:.3f}" for i in range(3 if assoc else 2)) + " mol/L")
print("time-averaged amounts, last 20 s: " + ", ".join(f"[{names[i]}] = {avg[i]:.3f}" for i in range(3 if assoc else 2)))
print(f"Q from those averages = {q:.2f}" if np.isfinite(q) else "Q undefined (no reactant left)")
last10 = ev_t > T_END - 10
print(f"events per second in the last 10 s: forward {np.sum(ev_f & last10) / 10:.1f}, "
      f"reverse {np.sum(~ev_f & last10) / 10:.1f}")
plt.show()
