"""Protons, neutrons, electrons and isotopes.
Builds an atom from Z protons, N neutrons and some electrons, compares the mass of its parts with the
measured mass of the atom (NIST), and computes an element's average atomic mass from a two-isotope mix."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
Z = 6             # protons (1 .. 36)
N = 6             # neutrons (0 .. 50)
ELECTRONS = 6     # electrons (0 .. 40)
MIX = "Cl"        # isotope mix: "H", "Li", "B", "C", "N", "Cl", "Cu", "Br"
SHARE = 24.24     # share of the heavier isotope in percent (0 .. 100); nature's value for chlorine is 24.24

# proton, neutron and electron mass in u (CODATA 2022)
MP, MN, ME = 1.0072764665789, 1.00866491606, 5.485799090441e-4
U_MEV = 931.49410372                                              # energy of 1 u in MeV (CODATA 2022)
# standard atomic weights (CIAAW, abridged)
WEIGHT = {"H": 1.008, "Li": 6.94, "B": 10.81, "C": 12.011, "N": 14.007,
          "Cl": 35.45, "Cu": 63.546, "Br": 79.904}
NAMES = [s.split(",") for s in (
    "hydrogen,H|helium,He|lithium,Li|beryllium,Be|boron,B|carbon,C|nitrogen,N|oxygen,O|fluorine,F|neo"
    "n,Ne|sodium,Na|magnesium,Mg|aluminium,Al|silicon,Si|phosphorus,P|sulfur,S|chlorine,Cl|argon,Ar|p"
    "otassium,K|calcium,Ca|scandium,Sc|titanium,Ti|vanadium,V|chromium,Cr|manganese,Mn|iron,Fe|cobalt"
    ",Co|nickel,Ni|copper,Cu|zinc,Zn|gallium,Ga|germanium,Ge|arsenic,As|selenium,Se|bromine,Br|krypto"
    "n,Kr"
).split("|")]
ISO_SRC = (   # natural isotopes (NIST): Z: mass number / relative atomic mass / abundance, ...
    "1:1/1.007825/0.999885,2/2.014102/0.000115|2:3/3.016029/1.34e-06,4/4.002603/0.99999866|3:6/6.015123/0"
    ".0759,7/7.016003/0.9241|4:9/9.012183/1.0|5:10/10.012937/0.199,11/11.009305/0.801|6:12/12.0/0.9893,13"
    "/13.003355/0.0107|7:14/14.003074/0.99636,15/15.000109/0.00364|8:16/15.994915/0.99757,17/16.999132/0."
    "00038,18/17.99916/0.00205|9:19/18.998403/1.0|10:20/19.99244/0.9048,21/20.993847/0.0027,22/21.991385/"
    "0.0925|11:23/22.989769/1.0|12:24/23.985042/0.7899,25/24.985837/0.1,26/25.982593/0.1101|13:27/26.9815"
    "39/1.0|14:28/27.976927/0.92223,29/28.976495/0.04685,30/29.97377/0.03092|15:31/30.973762/1.0|16:32/31"
    ".972071/0.9499,33/32.971459/0.0075,34/33.967867/0.0425,36/35.967081/0.0001|17:35/34.968853/0.7576,37"
    "/36.965903/0.2424|18:36/35.967545/0.003336,38/37.962732/0.000629,40/39.962383/0.996035|19:39/38.9637"
    "06/0.932581,40/39.963998/0.000117,41/40.961825/0.067302|20:40/39.962591/0.96941,42/41.958618/0.00647"
    ",43/42.958766/0.00135,44/43.955482/0.02086,46/45.953689/4e-05,48/47.952523/0.00187|21:45/44.955908/1"
    ".0|22:46/45.952628/0.0825,47/46.951759/0.0744,48/47.947942/0.7372,49/48.947866/0.0541,50/49.944787/0"
    ".0518|23:50/49.947156/0.0025,51/50.943957/0.9975|24:50/49.946042/0.04345,52/51.940506/0.83789,53/52."
    "940648/0.09501,54/53.938879/0.02365|25:55/54.938044/1.0|26:54/53.939609/0.05845,56/55.934936/0.91754"
    ",57/56.935393/0.02119,58/57.933274/0.00282|27:59/58.933194/1.0|28:58/57.935342/0.68077,60/59.930786/"
    "0.26223,61/60.931056/0.011399,62/61.928345/0.036346,64/63.927967/0.009255|29:63/62.929598/0.6915,65/"
    "64.92779/0.3085|30:64/63.929142/0.4917,66/65.926034/0.2773,67/66.927128/0.0404,68/67.924845/0.1845,7"
    "0/69.925319/0.0061|31:69/68.925573/0.60108,71/70.924703/0.39892|32:70/69.924249/0.2057,72/71.922076/"
    "0.2745,73/72.923459/0.0775,74/73.921178/0.365,76/75.921403/0.0773|33:75/74.921595/1.0|34:74/73.92247"
    "6/0.0089,76/75.919214/0.0937,77/76.919914/0.0763,78/77.917309/0.2377,80/79.916522/0.4961,82/81.91669"
    "9/0.0873|35:79/78.918338/0.5069,81/80.91629/0.4931|36:78/77.920365/0.00355,80/79.916378/0.02286,82/8"
    "1.913483/0.11593,83/82.914127/0.115,84/83.911498/0.56987,86/85.910611/0.17279"
)
ISO = {int(z): [tuple(float(v) for v in t.split("/")) for t in rest.split(",")]
       for z, rest in (b.split(":") for b in ISO_SRC.split("|"))}

# --- the atom ---
name, sym = NAMES[Z - 1]
A = Z + N
charge = Z - ELECTRONS
natural = {int(a): (m, x) for a, m, x in ISO[Z]}
parts = Z * MP + N * MN + ELECTRONS * ME
print(f"{name}-{A} ({sym}), Z = {Z}, N = {N}, A = {A}, charge {charge:+d}")
print(f"mass of the parts: {parts:.4f} u")
if A in natural:
    m, x = natural[A]
    defect = Z * MP + N * MN + Z * ME - m
    print(f"in nature: {100 * x:.4g} % of {name}; measured mass of the neutral atom {m:.4f} u")
    print(f"missing mass {defect:.4f} u = binding energy {defect * U_MEV:.1f} MeV")
else:
    print("not among the natural isotopes: radioactive if it can be made")

# --- the isotope mix ---
zmix = [i + 1 for i, (_, s) in enumerate(NAMES) if s == MIX][0]
(a1, m1, x1), (a2, m2, x2) = ISO[zmix][:2]
share = SHARE / 100
average = (1 - share) * m1 + share * m2
print(f"{MIX} mix: {100 * (1 - share):.2f} % {MIX}-{a1:.0f} ({m1:.4f} u) + "
      f"{SHARE:.2f} % {MIX}-{a2:.0f} ({m2:.4f} u)"
      f" -> average {average:.4f} u"
      f" (standard atomic weight {WEIGHT[MIX]}, nature's share {100 * x2:.4g} %)")

# --- figure: binding energy per nucleon of all natural isotopes, and the mass spectrum of the mix ---
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.2), layout="constrained")
for z, isos in ISO.items():
    for a, m, x in isos:
        b = (z * MP + (a - z) * MN + z * ME - m) * U_MEV / a
        ax1.plot(a, b, "o", color="C0", ms=3 + 4 * x, alpha=0.8)
if A in natural:
    b_now = (Z * MP + N * MN + Z * ME - natural[A][0]) * U_MEV / A
    ax1.plot(A, b_now, "o", ms=13, mfc="none", mec="C3", mew=2)
ax1.set(xlabel="mass number A", ylabel="binding energy per nucleon (MeV)",
        title="Natural isotopes of elements 1-36 (dot size = abundance)")
ax2.bar([m1, m2], [1 - share, share], width=0.3, color=["C0", "C1"])
ax2.axvline(average, color="C4", lw=2.4, label=f"average {average:.3f} u")
ax2.axvline(WEIGHT[MIX], color="0.6", ls="--", lw=1.2, label=f"standard atomic weight {WEIGHT[MIX]}")
ax2.set(xlabel="mass (u)", ylabel="share of atoms", ylim=(0, 1.1),
        title=f"Isotope mix of {NAMES[zmix - 1][0]}")
ax2.legend(loc="upper center")
plt.show()
