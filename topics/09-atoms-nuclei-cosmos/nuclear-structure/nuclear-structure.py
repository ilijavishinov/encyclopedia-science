"""The nucleus: protons, neutrons and the strong force.
Places a nuclide (Z protons, N neutrons) on the chart of nuclides, computes its binding energy with
Weizsaecker's liquid-drop formula (refitted here to the nuclides found in nature), decides whether it is
too neutron-rich or too proton-rich, and walks it down to a nuclide found in nature."""
import numpy as np
import matplotlib.pyplot as plt

# --- knobs (same as on the page) ---
Z = 27            # protons (1 .. 100)
N = 33            # neutrons (0 .. 160)

MH, MN = 1.00782503223, 1.00866491606   # hydrogen-1 atom and neutron mass in u (CODATA 2022 / AME)
U_MEV = 931.49410372                    # energy of 1 u in MeV (CODATA 2022)
NAMES = [s.split(",") for s in (
    "hydrogen,H|helium,He|lithium,Li|beryllium,Be|boron,B|carbon,C|nitrogen,N|oxygen,O|fluorine,F|neon,Ne"
    "|sodium,Na|magnesium,Mg|aluminium,Al|silicon,Si|phosphorus,P|sulfur,S|chlorine,Cl|argon,Ar|potassium"
    ",K|calcium,Ca|scandium,Sc|titanium,Ti|vanadium,V|chromium,Cr|manganese,Mn|iron,Fe|cobalt,Co|nickel,N"
    "i|copper,Cu|zinc,Zn|gallium,Ga|germanium,Ge|arsenic,As|selenium,Se|bromine,Br|krypton,Kr|rubidium,Rb"
    "|strontium,Sr|yttrium,Y|zirconium,Zr|niobium,Nb|molybdenum,Mo|technetium,Tc|ruthenium,Ru|rhodium,Rh|"
    "palladium,Pd|silver,Ag|cadmium,Cd|indium,In|tin,Sn|antimony,Sb|tellurium,Te|iodine,I|xenon,Xe|caesiu"
    "m,Cs|barium,Ba|lanthanum,La|cerium,Ce|praseodymium,Pr|neodymium,Nd|promethium,Pm|samarium,Sm|europiu"
    "m,Eu|gadolinium,Gd|terbium,Tb|dysprosium,Dy|holmium,Ho|erbium,Er|thulium,Tm|ytterbium,Yb|lutetium,Lu"
    "|hafnium,Hf|tantalum,Ta|tungsten,W|rhenium,Re|osmium,Os|iridium,Ir|platinum,Pt|gold,Au|mercury,Hg|th"
    "allium,Tl|lead,Pb|bismuth,Bi|polonium,Po|astatine,At|radon,Rn|francium,Fr|radium,Ra|actinium,Ac|thor"
    "ium,Th|protactinium,Pa|uranium,U|neptunium,Np|plutonium,Pu|americium,Am|curium,Cm|berkelium,Bk|calif"
    "ornium,Cf|einsteinium,Es|fermium,Fm"
).split("|")]
NAT_SRC = (   # nuclides found in nature (NIST): Z: mass number / relative atomic mass, ...
    "1:1/1.007825,2/2.014102|2:3/3.016029,4/4.002603|3:6/6.015123,7/7.016003|4:9/9.012183|5:10/10.012937,"
    "11/11.009305|6:12/12.,13/13.003355|7:14/14.003074,15/15.000109|8:16/15.994915,17/16.999132,18/17.999"
    "16|9:19/18.998403|10:20/19.99244,21/20.993847,22/21.991385|11:23/22.989769|12:24/23.985042,25/24.985"
    "837,26/25.982593|13:27/26.981539|14:28/27.976927,29/28.976495,30/29.97377|15:31/30.973762|16:32/31.9"
    "72071,33/32.971459,34/33.967867,36/35.967081|17:35/34.968853,37/36.965903|18:36/35.967545,38/37.9627"
    "32,40/39.962383|19:39/38.963706,40/39.963998,41/40.961825|20:40/39.962591,42/41.958618,43/42.958766,"
    "44/43.955482,46/45.953689,48/47.952523|21:45/44.955908|22:46/45.952628,47/46.951759,48/47.947942,49/"
    "48.947866,50/49.944787|23:50/49.947156,51/50.943957|24:50/49.946042,52/51.940506,53/52.940648,54/53."
    "938879|25:55/54.938044|26:54/53.939609,56/55.934936,57/56.935393,58/57.933274|27:59/58.933194|28:58/"
    "57.935342,60/59.930786,61/60.931056,62/61.928345,64/63.927967|29:63/62.929598,65/64.92779|30:64/63.9"
    "29142,66/65.926034,67/66.927128,68/67.924845,70/69.925319|31:69/68.925573,71/70.924703|32:70/69.9242"
    "49,72/71.922076,73/72.923459,74/73.921178,76/75.921403|33:75/74.921595|34:74/73.922476,76/75.919214,"
    "77/76.919914,78/77.917309,80/79.916522,82/81.916699|35:79/78.918338,81/80.91629|36:78/77.920365,80/7"
    "9.916378,82/81.913483,83/82.914127,84/83.911498,86/85.910611|37:85/84.91179,87/86.909181|38:84/83.91"
    "3419,86/85.909261,87/86.908878,88/87.905613|39:89/88.90584|40:90/89.904698,91/90.90564,92/91.905035,"
    "94/93.906311,96/95.908271|41:93/92.906373|42:92/91.906808,94/93.905085,95/94.905839,96/95.904676,97/"
    "96.906018,98/97.905405,100/99.907472|44:96/95.90759,98/97.905287,99/98.905934,100/99.904214,101/100."
    "905577,102/101.904344,104/103.905428|45:103/102.905498|46:102/101.905602,104/103.904031,105/104.9050"
    "8,106/105.90348,108/107.903892,110/109.905172|47:107/106.905092,109/108.904755|48:106/105.90646,108/"
    "107.904183,110/109.903007,111/110.904183,112/111.902763,113/112.904408,114/113.903365,116/115.904763"
    "|49:113/112.904062,115/114.903879|50:112/111.904824,114/113.902783,115/114.903345,116/115.901743,117"
    "/116.902954,118/117.901607,119/118.903311,120/119.902202,122/121.903444,124/123.905277|51:121/120.90"
    "3812,123/122.904213|52:120/119.904059,122/121.903043,123/122.90427,124/123.902817,125/124.90443,126/"
    "125.903311,128/127.904461,130/129.906223|53:127/126.904472|54:124/123.905892,126/125.904298,128/127."
    "903531,129/128.904781,130/129.903509,131/130.905084,132/131.904155,134/133.905395,136/135.907214|55:"
    "133/132.905452|56:130/129.906321,132/131.905061,134/133.904508,135/134.905688,136/135.904576,137/136"
    ".905827,138/137.905247|57:138/137.907115,139/138.906356|58:136/135.907129,138/137.905991,140/139.905"
    "443,142/141.90925|59:141/140.907658|60:142/141.907729,143/142.90982,144/143.910093,145/144.912579,14"
    "6/145.913123,148/147.916899,150/149.920902|62:144/143.912006,147/146.914904,148/147.914829,149/148.9"
    "17192,150/149.917283,152/151.91974,154/153.922217|63:151/150.919858,153/152.921238|64:152/151.9198,1"
    "54/153.920874,155/154.92263,156/155.922131,157/156.923969,158/157.924112,160/159.927062|65:159/158.9"
    "25355|66:156/155.924285,158/157.924416,160/159.925205,161/160.926941,162/161.926806,163/162.928738,1"
    "64/163.929182|67:165/164.930329|68:162/161.928788,164/163.929209,166/165.930299,167/166.932055,168/1"
    "67.932377,170/169.93547|69:169/168.934218|70:168/167.93389,170/169.934766,171/170.93633,172/171.9363"
    "86,173/172.938215,174/173.938866,176/175.942576|71:175/174.940775,176/175.94269|72:174/173.940046,17"
    "6/175.941408,177/176.943228,178/177.943706,179/178.945823,180/179.946557|73:180/179.947465,181/180.9"
    "47996|74:180/179.946711,182/181.948204,183/182.950223,184/183.950931,186/185.954363|75:185/184.95295"
    "5,187/186.95575|76:184/183.952488,186/185.953835,187/186.955747,188/187.955835,189/188.958144,190/18"
    "9.958444,192/191.961477|77:191/190.960589,193/192.962922|78:190/189.95993,192/191.961039,194/193.962"
    "681,195/194.964792,196/195.964952,198/197.967895|79:197/196.966569|80:196/195.965833,198/197.966769,"
    "199/198.968281,200/199.968327,201/200.970303,202/201.970643,204/203.973494|81:203/202.972345,205/204"
    ".974428|82:204/203.973044,206/205.974466,207/206.975897,208/207.976653|83:209/208.980399|90:232/232."
    "038056|91:231/231.035884|92:234/234.040952,235/235.04393,238/238.050788"
)
NAT = {}
for block in NAT_SRC.split("|"):
    z, rest = block.split(":")
    for t in rest.split(","):
        a, m = t.split("/")
        NAT[(int(z), int(a) - int(z))] = float(m)


def b_measured(z, n):
    return (z * MH + n * MN - NAT[(z, n)]) * U_MEV


# --- fit the liquid-drop formula to the natural nuclides with A >= 16 ---
def term_columns(z, n):
    a = z + n
    pair = 1 if z % 2 == 0 and n % 2 == 0 else -1 if z % 2 == 1 and n % 2 == 1 else 0
    return [a, -a ** (2 / 3), -z * (z - 1) / a ** (1 / 3), -(n - z) ** 2 / a, pair / np.sqrt(a)]


fit = [(z, n) for (z, n) in NAT if z + n >= 16]
X = np.array([term_columns(z, n) for z, n in fit])
y = np.array([b_measured(z, n) for z, n in fit])
coef = np.linalg.lstsq(X, y, rcond=None)[0]
rms = np.sqrt(np.mean((X @ coef - y) ** 2))
print("fitted to", len(fit), "natural nuclides: aV, aS, aC, aA, aP =", np.round(coef, 4), f"MeV, rms {rms:.2f} MeV")
aV, aS, aC, aA, aP = 15.8539, 18.4262, 0.7231, 22.8354, 13.5751   # the page's values (same fit)


def terms(z, n):
    return np.array([aV, aS, aC, aA, aP]) * np.array(term_columns(z, n))


def b_model(z, n, pairing=True):
    if z + n < 2:
        return 0.0
    t = terms(z, n)
    return t.sum() if pairing else t[:4].sum()


def mass_mev(z, n, pairing=True):
    return (z * MH + n * MN) * U_MEV - b_model(z, n, pairing)


# smooth valley and drip lines (formula without pairing)
VALLEY = {a: min(range(1, min(a, 111)), key=lambda z: mass_mev(z, a - z, False)) for a in range(2, 271)}
NDRIP, PDRIP = {}, {}
for z in range(2, 101):
    n = 1
    while n < 300 and b_model(z, n + 1, False) - b_model(z, n, False) > 0:
        n += 1
    NDRIP[z] = n
    m = 0
    while m < 300 and b_model(z, m, False) - b_model(z - 1, m, False) <= 0:
        m += 1
    PDRIP[z] = m
NAT_A = {}
for (z, n) in NAT:
    NAT_A.setdefault(z + n, []).append(z)


def nm(z, a):
    return f"{NAMES[z - 1][0]}-{a}"


def status(z, n):
    """(kind, text): compare with nature's nuclei of the same mass number, else with the model's valley"""
    a = z + n
    if (z, n) in NAT:
        return "nat", "found in nature" + (", but radioactive with a very long half-life" if z > 83 else "")
    if a in (5, 8):
        return "none", f"no nucleus with {a} nucleons holds together"
    if (z == 1 and n > 2) or (z >= 2 and n > NDRIP[z]):
        return "ndrip", "beyond the neutron drip line" + (" (model)" if z > 1 else "") + ": a neutron falls off"
    if z >= 2 and n < PDRIP[z]:
        return "pdrip", "beyond the proton drip line (model): a proton falls off"
    if a in NAT_A:
        lo, hi = min(NAT_A[a]), max(NAT_A[a])
        if z < lo:
            return "nrich", f"too neutron-rich: beta-minus decay (nature's nucleus with {a} nucleons: {nm(lo, a)})"
        if z > hi:
            return "prich", f"too proton-rich: beta-plus decay or electron capture ({nm(hi, a)} is natural)"
        minus = mass_mev(z, n) - mass_mev(z + 1, n - 1) > mass_mev(z, n) - mass_mev(z - 1, n + 1)
        return ("nrich" if minus else "prich"), f"between {nm(lo, a)} and {nm(hi, a)}: radioactive"
    z0, w = VALLEY[min(270, a)], (2 if a > 209 else 0)
    if z < z0 - w:
        return "nrich", "too neutron-rich (model valley): beta-minus decay"
    if z > z0 + w:
        return "prich", "too proton-rich (model valley): beta-plus decay or electron capture"
    return "alpha", "too heavy for any stable form: alpha decay (rough rule)"


STEP = {"ndrip": (0, -1, "n"), "pdrip": (-1, 0, "p"), "nrich": (1, -1, "beta-"), "prich": (-1, 1, "beta+"),
        "alpha": (-2, -2, "alpha")}

# --- this nuclide ---
A = Z + N
kind, text = status(Z, N)
print(f"\n{nm(Z, A)}: {Z} protons, {N} neutrons, N/Z = {N / Z:.2f}, radius 1.2 fm * A^(1/3) = {1.2 * A ** (1 / 3):.2f} fm")
print("status:", text)
if A >= 2:
    print("liquid-drop terms per nucleon (MeV):",
          ", ".join(f"{k} {v / A:+.2f}" for k, v in zip(["volume", "surface", "Coulomb", "asymmetry", "pairing"], terms(Z, N))))
    print(f"binding energy per nucleon: model {b_model(Z, N) / A:.3f} MeV" +
          (f", measured {b_measured(Z, N) / A:.3f} MeV" if (Z, N) in NAT else ""))
path, z, n = [(Z, N)], Z, N
while len(path) < 200:
    k = status(z, n)[0]
    if k not in STEP:
        break
    dz, dn, label = STEP[k]
    z, n = z + dz, n + dn
    if not (1 <= z <= 100 and 0 <= n <= 160):
        break
    path.append((z, n))
    print(f"  {label:6s} -> {nm(z, z + n)}  ({status(z, n)[1]})")

# --- figure: the chart of nuclides and the liquid-drop terms ---
fig, (ax, bx) = plt.subplots(1, 2, figsize=(12, 5), gridspec_kw={"width_ratios": [1.5, 1]})
nz = np.array(list(NAT))
ax.scatter(nz[:, 1], nz[:, 0], s=4, marker="s", color="0.4", label="found in nature")
va = [a for a in VALLEY if VALLEY[a] <= 100]
ax.plot([a - VALLEY[a] for a in va], [VALLEY[a] for a in va], "--", color="tab:green", lw=1.2, label="valley (model)")
zs = range(2, 101)
ax.plot([NDRIP[z] for z in zs], zs, color="tab:blue", lw=1, label="neutron drip line (model)")
ax.plot([PDRIP[z] for z in zs], zs, color="tab:red", lw=1, label="proton drip line (model)")
ax.plot([0, 100], [0, 100], ":", color="0.5", lw=1, label="N = Z")
pz, pn = zip(*path)
ax.plot(pn, pz, "-o", color="tab:orange", ms=3, lw=1.5, label="decay steps")
ax.plot(N, Z, "o", mfc="none", mec="k", ms=10)
ax.set(xlim=(0, 160), ylim=(0, 100), xlabel="neutrons N", ylabel="protons Z", title=f"{nm(Z, A)}: {text.split(':')[0]}")
ax.legend(fontsize=8, loc="upper left")
if A >= 2:
    names = ["volume", "surface", "Coulomb", "asymmetry", "pairing", "total B/A"]
    vals = list(terms(Z, N) / A) + [b_model(Z, N) / A]
    bx.barh(names[::-1], vals[::-1], color=["0.2", "tab:purple", "tab:blue", "tab:red", "tab:orange", "tab:green"])
    bx.axvline(0, color="k", lw=0.8)
    bx.set(xlabel="MeV per nucleon", title="liquid-drop terms")
plt.tight_layout()
plt.show()
