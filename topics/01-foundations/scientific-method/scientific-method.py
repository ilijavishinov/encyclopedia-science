"""What science is: models, predictions and tests.
A ball falls under hidden "true" physics (quadratic air drag). Each of three models fits its one number to
the first half of the noisy readings, predicts the second half, and is tested with a chi-squared that
includes the fit's own uncertainty."""
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
from scipy.optimize import minimize_scalar

# --- knobs (same as on the page) ---
OBJECT = "tennis"   # hidden truth: "steel" (vt 60 m/s), "tennis" (22 m/s) or "shuttle" (6.7 m/s)
MODEL = "acc"       # model to test: "lin" (constant speed), "acc" (constant acceleration) or "drag"
HEIGHT = 20.0       # drop height in m (5 .. 50)
SIGMA = 0.05        # measurement scatter in m (0.01 .. 2)
SEED = 7            # random seed (the page uses its own generator, so the readings differ)

G, DT = 9.81, 0.1   # m/s^2; seconds between readings
VT = {"steel": 60.0, "tennis": 22.0, "shuttle": 6.7}[OBJECT]


def truth(t, vt):
    """Distance fallen from rest with quadratic drag: (vt^2/g) ln cosh(g t / vt)."""
    return vt**2 / G * np.log(np.cosh(G * t / vt))


MODELS = {"lin": lambda t, q: q * t, "acc": lambda t, q: 0.5 * q * t**2, "drag": truth}
NAMES = {"lin": "constant speed", "acc": "constant acceleration", "drag": "with drag"}


def fit(m, t, y):
    """Least-squares value of the model's one number on the calibration readings."""
    if m == "lin":
        return np.sum(y * t) / np.sum(t**2)
    if m == "acc":
        return np.sum(y * t**2 / 2) / np.sum(t**4 / 4)
    res = minimize_scalar(lambda lv: np.sum((y - truth(t, np.exp(lv)))**2),
                          bounds=(np.log(0.5), np.log(1000)), method="bounded", options={"xatol": 1e-10})
    return np.exp(res.x)


def sensitivity(m, q, t):
    """How the prediction moves with the fitted number (for drag: with k = 1/vt^2, nearly linear)."""
    if m == "drag":
        k, dk = 1 / q**2, 1e-3 / q**2
        return (truth(t, 1 / np.sqrt(k + dk)) - truth(t, 1 / np.sqrt(k - dk))) / (2 * dk)
    return (MODELS[m](t, q * 1.0001) - MODELS[m](t, q * 0.9999)) / (2e-4 * q)


t_land = 0.0
while truth(t_land + 1e-3, VT) < HEIGHT:
    t_land += 1e-3
t = np.arange(1, int(t_land / DT + 1e-9) + 1) * DT
rng = np.random.default_rng(SEED)
y = truth(t, VT) + SIGMA * rng.standard_normal(len(t))
n_cal = max(2, int(len(t) / 2 + 0.5))   # round half up, as on the page
tc, yc, tt, yt = t[:n_cal], y[:n_cal], t[n_cal:], y[n_cal:]

fig, (ax, axr) = plt.subplots(2, 1, figsize=(6.4, 5.6), layout="constrained", height_ratios=[2, 1],
                              sharex=True)
ax.axvspan(0, tc[-1], color="0.9")
ts = np.linspace(0, t[-1] + 0.2, 200)
results = {}
for k, m in enumerate(MODELS):
    q = fit(m, tc, yc)
    var_q = SIGMA**2 / np.sum(sensitivity(m, q, tc)**2)
    r, j = yt - MODELS[m](tt, q), sensitivity(m, q, tt)
    chi2 = (r @ r - var_q * (j @ r)**2 / (SIGMA**2 + var_q * j @ j)) / SIGMA**2
    inside = np.sum(np.abs(r) <= 2 * np.sqrt(SIGMA**2 + var_q * j**2))
    results[m] = (q, chi2, inside, stats.chi2.sf(chi2, len(tt)), var_q)
    ax.plot(ts, MODELS[m](ts, q), f"C{[6, 0, 2][k]}", lw=2.5 if m == MODEL else 1.2,
            ls="-" if m == MODEL else "--", label=NAMES[m])
q, chi2, inside, p, var_q = results[MODEL]
band = 2 * np.sqrt(SIGMA**2 + var_q * sensitivity(MODEL, q, ts)**2)
ax.fill_between(ts, MODELS[MODEL](ts, q) - band, MODELS[MODEL](ts, q) + band, color="C1", alpha=0.2,
                label="prediction ± 2 error bars")
ax.errorbar(t, y, yerr=SIGMA, fmt="o", color="k", ms=3, label="readings")
ax.axhline(HEIGHT, color="0.6", ls=":")
ax.set(ylabel="distance fallen y (m)", ylim=(0, HEIGHT * 1.15), title=f"{OBJECT}: testing '{NAMES[MODEL]}'")
ax.legend(fontsize=8, loc="upper left")
z = (y - MODELS[MODEL](t, q)) / np.sqrt(SIGMA**2 + var_q * sensitivity(MODEL, q, t)**2)
axr.axhspan(-2, 2, color="C2", alpha=0.15)
axr.plot(t, np.clip(z, -5.8, 5.8), "o", color="C1", ms=4)
axr.axhline(0, color="0.6")
axr.set(xlabel="time since release t (s)", ylabel="miss / error", ylim=(-6, 6))

unit = {"lin": "m/s", "acc": "m/s^2", "drag": "m/s"}[MODEL]
print(f"lands after {t_land:.2f} s; fitted on {n_cal} readings up to {tc[-1]:.1f} s, tested on {len(tt)}")
print(f"fitted number: {q:.3f} {unit}")
print(f"test points inside the band: {inside} of {len(tt)}; chi2/N = {chi2 / len(tt):.2f}; p = {p:.3g}")
print("verdict:", "refuted" if p < 0.01 else "survives")
plt.show()
