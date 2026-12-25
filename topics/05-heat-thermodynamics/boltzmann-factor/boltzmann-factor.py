"""The Boltzmann factor in an Einstein solid.
N quantum oscillators pass energy quanta around at random; the share of oscillators holding n quanta settles onto
the Boltzmann distribution (1 - x) x^n with x = exp(-eps/kT), a straight line on a log scale."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
N = 400            # number of oscillators: 100, 400, 1600 or 6400
QBAR = 1.0         # average quanta per oscillator q/N (0.2 .. 5)
START = "even"     # "even" (quanta shared equally) or "one" (all quanta in one oscillator)
ROUNDS = 300       # rounds of exchanges; one round = N attempted exchanges
SEED = 7

rng = np.random.default_rng(SEED)
q = round(N * QBAR)
n = np.zeros(N, dtype=int)
if START == "one":
    n[0] = q
else:
    n += q // N
    n[: q % N] += 1


def one_round(n):
    """N attempts: a random oscillator, if it holds a quantum, gives one to another random oscillator."""
    giver = rng.integers(0, N, size=N)
    taker = rng.integers(0, N - 1, size=N)
    taker += taker >= giver                       # never give to yourself
    for i, j in zip(giver, taker):
        if n[i] > 0:
            n[i] -= 1
            n[j] += 1


for _ in range(ROUNDS):
    one_round(n)

x = QBAR / (1 + QBAR)                 # Boltzmann factor per quantum, exp(-eps/kT)
kT = 1 / np.log(1 + 1 / QBAR)         # temperature in units of eps/k
nmax = int(max(6, min(40, np.ceil(np.log(0.004) / np.log(x)))))
counts = np.bincount(n, minlength=nmax + 1)[: nmax + 1]
k = np.arange(nmax + 1)
theory = (1 - x) * x ** k

# weighted straight-line fit of ln(fraction) against n, bins with at least 5 oscillators
ok = counts >= 5
w = counts[ok]
slope = np.polyfit(k[ok], np.log(counts[ok] / N), 1, w=np.sqrt(w))[0] if ok.sum() >= 2 else np.nan

fig, (a1, a2) = plt.subplots(1, 2, figsize=(8, 3.6), layout="constrained")
a1.bar(k, counts / N, 0.75, color="C0", label="oscillators holding n quanta")
a1.plot(k, theory, "o-", color="C1", label="Boltzmann (1 - x) x^n")
a1.set(xlabel="quanta n in one oscillator", ylabel="fraction of oscillators")
a1.legend(fontsize=9)
seen = counts > 0
a2.plot(k[seen], np.log(counts[seen] / N), "o", color="C0", label="measured")
a2.plot(k, np.log(theory), color="C1", label=f"slope -eps/kT = {np.log(x):.3f}")
a2.set(xlabel="quanta n in one oscillator", ylabel="ln(fraction)")
a2.legend(fontsize=9)

print(f"N = {N} oscillators, q = {q} quanta, {ROUNDS} rounds")
print("holding 0 / 1 / 2 quanta:", " / ".join(str(c) for c in counts[:3]))
print("theory 0 / 1 / 2:", " / ".join(f"{N * t:.0f}" for t in theory[:3]))
print(f"factor per quantum x = {x:.3f}, temperature kT/eps = {kT:.3f}")
print(f"kT/eps fitted from the log plot = {-1 / slope:.2f}")
print(f"richest oscillator: {n.max()} quanta")
plt.show()
