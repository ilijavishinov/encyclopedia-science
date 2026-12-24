"""Fermi estimation: how the errors of rough guesses combine.
How many piano tuners work in Chicago? Multiply four guesses, each with its own "within a factor of u",
and compare the spread of the product with a single guess and with the worst case."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
QUESTION = "tuners"      # "tuners", "petrol", "blood" or "equal"
RHO = 0.0                # do the errors lean the same way? 0 = independent .. 1 = all together
N = 200_000              # random versions of the estimate
SEED = 1945

# (name, best guess, 95 % range as a factor, +1 multiply / -1 divide)
QUESTIONS = {
    "tuners": ("piano tuners in Chicago", 51, [
        ("people", 3e6, 1.3, 1), ("pianos per person", 0.02, 3, 1),
        ("tunings per piano per year", 1, 2, 1), ("tunings per tuner per year", 1000, 2, -1)]),
    "petrol": ("litres of petrol burnt by US cars per year", 136.53e9 * 3.785411784, [
        ("people", 3.3e8, 1.1, 1), ("cars per person", 0.8, 1.5, 1),
        ("km per car per year", 2e4, 1.5, 1), ("litres per km", 0.1, 1.5, 1)]),
    "blood": ("red blood cells in a person", 2.5e13, [
        ("litres of blood", 5, 1.3, 1), ("share of red cells", 0.4, 1.5, 1),
        ("litres per cell", 1e-13, 2, -1)]),
    "equal": ("practice: five equal guesses", None, [(f"guess {k}", 10, 3, 1) for k in range(1, 6)]),
}
Z95 = 1.959964           # 95 % of a bell curve lies within 1.96 standard deviations

title, reference, factors = QUESTIONS[QUESTION]
names, guess, u, power = zip(*factors)
guess, u, power = np.array(guess, float), np.array(u, float), np.array(power)

best = np.prod(guess**power)
sigma = np.log(u) / Z95                                   # standard deviation of each ln(factor)

rng = np.random.default_rng(SEED)
shared = rng.standard_normal((N, 1))                      # a bias that pushes every guess the same way
own = rng.standard_normal((N, len(u)))                    # each guess's own error
errors = sigma * (np.sqrt(RHO) * shared + np.sqrt(1 - RHO) * own)
product = best * np.exp(errors.sum(axis=1))

lo, hi = np.quantile(product, [0.025, 0.975])
log_u = np.log(u)
u_formula = np.exp(np.sqrt((1 - RHO) * (log_u**2).sum() + RHO * log_u.sum()**2))
u_worst = np.prod(u)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7, 6), layout="constrained")
rows = np.arange(len(u))
ax1.hlines(rows, 1 / u, u, color="C0", lw=6, alpha=0.6, label="one guess (95 %)")
ax1.hlines(len(u), 1 / u_worst, u_worst, color="0.6", lw=2, label="worst case")
ax1.hlines(len(u), 1 / u_formula, u_formula, color="C1", lw=6, label="product (95 %)")
ax1.plot(np.ones(len(u) + 1), np.arange(len(u) + 1), "k.", ms=8)
ax1.set(xscale="log", yticks=np.arange(len(u) + 1), yticklabels=[*names, "product"], ylim=(len(u) + 0.6, -0.6),
        xlabel="how far off: times the best guess", title="Fermi estimate: " + title)
ax1.legend()

bins = np.geomspace(best / 300, best * 300, 80)
ax2.hist(product, bins=bins, color="C1", alpha=0.8, label="random versions")
ax2.axvspan(lo, hi, color="C1", alpha=0.12)
ax2.axvline(best, color="k", label="best guess")
if reference:
    ax2.axvline(reference, color="C2", ls="--", lw=2, label="reference")
ax2.set(xscale="log", xlabel="answer", ylabel="count")
ax2.legend()

print(f"best guess: {best:.3g}" + (f"   (reference: {reference:.3g})" if reference else ""))
print(f"95 % range: {lo:.2g} to {hi:.2g}")
print(f"range factor, simulated: x/÷ {np.sqrt(hi / lo):.2f}")
print(f"range factor, formula:   x/÷ {u_formula:.2f}")
print(f"worst case:              x/÷ {u_worst:.1f}")
print(f"within a factor of 10 of the best guess: {np.mean(np.abs(np.log10(product / best)) <= 1):.1%}")
plt.show()
