"""Electron configuration and the Pauli principle.
Fill the subshells in the order of the n + l (Madelung) rule, at most 2(2l + 1) electrons each, put the
spins in with Hund's rule, and compare the rule with the measured ground states (NIST) of all atoms."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
Z = 26            # atomic number, 1 .. 118
MODE = "nist"     # "nist": measured ground state (Z <= 108), or "rule": Madelung rule only

LT = "spdf"
SUB = sorted([(n, l) for n in range(1, 8) for l in range(min(n, 4))], key=lambda s: (s[0] + s[1], s[0]))[:19]
CAP = [2 * (2 * l + 1) for n, l in SUB]          # Pauli: two spins per orbital, 2l + 1 orbitals
# measured ground states that differ from the rule (NIST Atomic Spectra Database): only the subshells that differ
EXC = {24: "4s1 3d5", 29: "4s1 3d10", 41: "5s1 4d4", 42: "5s1 4d5", 44: "5s1 4d7", 45: "5s1 4d8",
       46: "5s0 4d10", 47: "5s1 4d10", 57: "4f0 5d1", 58: "4f1 5d1", 64: "4f7 5d1", 78: "6s1 5d9",
       79: "6s1 5d10", 89: "5f0 6d1", 90: "5f0 6d2", 91: "5f2 6d1", 92: "5f3 6d1", 93: "5f4 6d1",
       96: "5f7 6d1", 103: "6d0 7p1"}
NOBLE = {2: "He", 10: "Ne", 18: "Ar", 36: "Kr", 54: "Xe", 86: "Rn"}


def madelung(z):
    counts, left = [], z
    for cap in CAP:
        counts.append(min(left, cap))
        left -= counts[-1]
    return np.array(counts)


def measured(z):
    c = madelung(z)
    for item in EXC.get(z, "").split():
        c[SUB.index((int(item[0]), LT.index(item[1])))] = int(item[2:])
    return c


def config(z, mode):
    return measured(z) if mode == "nist" and z <= 108 else madelung(z)


def unpaired(c):   # Hund: singly first, then pairs
    m = np.array([2 * l + 1 for n, l in SUB])
    return int(np.where(c <= m, c, 2 * m - c).sum())


def text(c, skip=None):
    skip = np.zeros(len(SUB), bool) if skip is None else skip
    return " ".join(f"{n}{LT[l]}{k}" for (n, l), k, s in zip(SUB, c, skip) if k > 0 and not s)


def shorthand(z, c):
    core = max([g for g in NOBLE if g < z], default=0)
    return text(c) if not core else f"[{NOBLE[core]}] " + text(c, madelung(core) > 0)


c = config(Z, MODE)
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 5.2), layout="constrained", width_ratios=[1, 1.3])
xs = {0: 0, 1: 1.5, 2: 5, 3: 10.5}               # column of each subshell type in the box diagram
for i, ((n, l), k) in enumerate(zip(SUB, c)):
    m = 2 * l + 1
    for j in range(m):
        x = xs[l] + j
        ax.add_patch(plt.Rectangle((x, i), 0.9, 0.8, fill=k > 0, color=f"C{[7, 2, 3, 6][l]}", alpha=0.3))
        ax.add_patch(plt.Rectangle((x, i), 0.9, 0.8, fill=False, color="0.4", lw=0.8))
        if j < min(k, m):                     # spin up first in every orbital, then spin down
            ax.text(x + 0.27, i + 0.38, "↑", ha="center", va="center", fontsize=9, fontweight="bold")
        if j < k - m:
            ax.text(x + 0.63, i + 0.38, "↓", ha="center", va="center", fontsize=9, fontweight="bold")
    ax.text(xs[l] - 0.2, i + 0.4, f"{n}{LT[l]}", ha="right", va="center", fontsize=9)
ax.set(xlim=(-1.2, 18), ylim=(-0.3, len(SUB)), xticks=[], yticks=[], ylabel="energy (filling order, not to scale)",
       title=f"Z = {Z}: {shorthand(Z, c)}")

zs = np.arange(1, 109)
rule_un = np.array([unpaired(madelung(z)) for z in zs])
real_un = np.array([unpaired(measured(z)) for z in zs])
bx.step(zs, rule_un, "C1", where="mid", lw=1.5, ls="--", label="Madelung rule + Hund")
bx.step(zs, real_un, "C0", where="mid", lw=1.8, label="measured configuration (NIST) + Hund")
exc = np.array(sorted(EXC))
bx.plot(exc, real_un[exc - 1], "o", color="C7", ms=5, label=f"the {len(exc)} exceptions")
for g in NOBLE:
    bx.axvline(g, color="0.6", ls=":", lw=1)
bx.plot([Z], [unpaired(c)], "s", color="k", ms=7, label=f"Z = {Z}")
bx.set(xlabel="atomic number Z", ylabel="unpaired electrons", xlim=(0, 109), ylim=(-0.3, 11),
       title="unpaired electrons, Z = 1 to 108")
bx.legend(fontsize=8.5, loc="upper left", ncol=2)

print(f"Z = {Z} ({MODE}): {text(c)}")
print(f"shorthand {shorthand(Z, c)}; unpaired electrons {unpaired(c)}")
if Z in EXC and MODE == "nist":
    print(f"exception: the rule predicts {shorthand(Z, madelung(Z))} ({unpaired(madelung(Z))} unpaired)")
print(f"subshells 1s..7p hold {sum(CAP)} electrons; exceptions among Z = 1..108: {len(EXC)}")
print("most unpaired electrons (measured):", ", ".join(str(z) for z in zs[real_un == real_un.max()]),
      f"with {real_un.max()}")
plt.show()
