"""The periodic table.
The 118 elements placed in their periods and groups, coloured by their state at a chosen temperature (or by block or
density), and the melting and boiling points against atomic number, which rise and fall along every row."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

# --- knobs (same as on the page) ---
PROP = "state"   # "state" (at temperature T), "block" or "rho" (density)
T = 298          # temperature in K, at 1 atmosphere (0 .. 6000)
YEAR = 2025      # elements known by this year are drawn in full, later ones faded (1650 .. 2025)

# Z, symbol, standard atomic weight (CIAAW 2024), category, melting and boiling point (K), density (g/cm3),
# discovery year (0 = ancient); PubChem; "-" = no value
DATA = """
1 H 1.0080 nm 13.81 20.28 0.00008988 1766; 2 He 4.0026 ng 0.95 4.22 0.0001785 1868; 3 Li 6.94 am 453.65
1615 0.534 1817; 4 Be 9.0122 ae 1560 2744 1.85 1798; 5 B 10.81 md 2348 4273 2.37 1808; 6 C 12.011 nm
3823 4098 2.2670 0; 7 N 14.007 nm 63.15 77.36 0.0012506 1772; 8 O 15.999 nm 54.36 90.2 0.001429 1774; 9
F 18.998 ha 53.53 85.03 0.001696 1670; 10 Ne 20.180 ng 24.56 27.07 0.0008999 1898; 11 Na 22.990 am
370.95 1156 0.97 1807; 12 Mg 24.305 ae 923 1363 1.74 1808; 13 Al 26.982 pt 933.437 2792 2.70 1825; 14 Si
28.085 md 1687 3538 2.3296 1854; 15 P 30.974 nm 317.3 553.65 1.82 1669; 16 S 32.06 nm 388.36 717.75
2.067 0; 17 Cl 35.45 ha 171.65 239.11 0.003214 1774; 18 Ar 39.95 ng 83.8 87.3 0.0017837 1894; 19 K
39.098 am 336.53 1032 0.89 1807; 20 Ca 40.078 ae 1115 1757 1.54 1808; 21 Sc 44.956 tm 1814 3109 2.99
1879; 22 Ti 47.867 tm 1941 3560 4.5 1791; 23 V 50.942 tm 2183 3680 6.0 1801; 24 Cr 51.996 tm 2180 2944
7.15 1797; 25 Mn 54.938 tm 1519 2334 7.3 1774; 26 Fe 55.845 tm 1811 3134 7.874 0; 27 Co 58.933 tm 1768
3200 8.86 1735; 28 Ni 58.693 tm 1728 3186 8.912 1751; 29 Cu 63.546 tm 1357.77 2835 8.933 0; 30 Zn 65.38
tm 692.68 1180 7.134 1746; 31 Ga 69.723 pt 302.91 2477 5.91 1875; 32 Ge 72.630 md 1211.4 3106 5.323
1886; 33 As 74.922 md 1090 887 5.776 0; 34 Se 78.971 nm 493.65 958 4.809 1817; 35 Br 79.904 ha 265.95
331.95 3.11 1826; 36 Kr 83.798 ng 115.79 119.93 0.003733 1898; 37 Rb 85.468 am 312.46 961 1.53 1861; 38
Sr 87.62 ae 1050 1655 2.64 1790; 39 Y 88.906 tm 1795 3618 4.47 1794; 40 Zr 91.222 tm 2128 4682 6.52
1789; 41 Nb 92.906 tm 2750 5017 8.57 1801; 42 Mo 95.95 tm 2896 4912 10.2 1778; 43 Tc - tm 2430 4538 11
1937; 44 Ru 101.07 tm 2607 4423 12.1 1827; 45 Rh 102.91 tm 2237 3968 12.4 1803; 46 Pd 106.42 tm 1828.05
3236 12.0 1803; 47 Ag 107.87 tm 1234.93 2435 10.501 0; 48 Cd 112.41 tm 594.22 1040 8.69 1817; 49 In
114.82 pt 429.75 2345 7.31 1863; 50 Sn 118.71 pt 505.08 2875 7.287 0; 51 Sb 121.76 md 903.78 1860 6.685
0; 52 Te 127.60 md 722.66 1261 6.232 1782; 53 I 126.90 ha 386.85 457.55 4.93 1811; 54 Xe 131.29 ng
161.36 165.03 0.005887 1898; 55 Cs 132.91 am 301.59 944 1.93 1860; 56 Ba 137.33 ae 1000 2170 3.62 1808;
57 La 138.91 la 1191 3737 6.15 1839; 58 Ce 140.12 la 1071 3697 6.770 1803; 59 Pr 140.91 la 1204 3793
6.77 1885; 60 Nd 144.24 la 1294 3347 7.01 1885; 61 Pm - la 1315 3273 7.26 1945; 62 Sm 150.36 la 1347
2067 7.52 1879; 63 Eu 151.96 la 1095 1802 5.24 1901; 64 Gd 157.25 la 1586 3546 7.90 1880; 65 Tb 158.93
la 1629 3503 8.23 1843; 66 Dy 162.50 la 1685 2840 8.55 1886; 67 Ho 164.93 la 1747 2973 8.80 1878; 68 Er
167.26 la 1802 3141 9.07 1843; 69 Tm 168.93 la 1818 2223 9.32 1879; 70 Yb 173.05 la 1092 1469 6.90 1878;
71 Lu 174.97 la 1936 3675 9.84 1907; 72 Hf 178.49 tm 2506 4876 13.3 1923; 73 Ta 180.95 tm 3290 5731 16.4
1802; 74 W 183.84 tm 3695 5828 19.3 1783; 75 Re 186.21 tm 3459 5869 20.8 1925; 76 Os 190.23 tm 3306 5285
22.57 1803; 77 Ir 192.22 tm 2719 4701 22.42 1803; 78 Pt 195.08 tm 2041.55 4098 21.46 1735; 79 Au 196.97
tm 1337.33 3129 19.282 0; 80 Hg 200.59 tm 234.32 629.88 13.5336 0; 81 Tl 204.38 pt 577 1746 11.8 1861;
82 Pb 207.2 pt 600.61 2022 11.342 0; 83 Bi 208.98 pt 544.55 1837 9.807 1753; 84 Po - md 527 1235 9.32
1898; 85 At - ha 575 - 7 1940; 86 Rn - ng 202 211.45 0.00973 1900; 87 Fr - am 300 - - 1939; 88 Ra - ae
973 1413 5 1898; 89 Ac - ac 1324 3471 10.07 1899; 90 Th 232.04 ac 2023 5061 11.72 1828; 91 Pa 231.04 ac
1845 - 15.37 1913; 92 U 238.03 ac 1408 4404 18.95 1789; 93 Np - ac 917 4175 20.25 1940; 94 Pu - ac 913
3501 19.84 1940; 95 Am - ac 1449 2284 13.69 1944; 96 Cm - ac 1618 3400 13.51 1944; 97 Bk - ac 1323 - 14
1949; 98 Cf - ac 1173 - - 1950; 99 Es - ac 1133 - - 1952; 100 Fm - ac 1800 - - 1952; 101 Md - ac 1100 -
- 1955; 102 No - ac 1100 - - 1957; 103 Lr - ac 1900 - - 1961; 104 Rf - tm - - - 1964; 105 Db - tm - - -
1967; 106 Sg - tm - - - 1974; 107 Bh - tm - - - 1976; 108 Hs - tm - - - 1984; 109 Mt - tm - - - 1982;
110 Ds - tm - - - 1994; 111 Rg - tm - - - 1994; 112 Cn - tm - - - 1996; 113 Nh - pt - - - 2004; 114 Fl -
pt - - - 1998; 115 Mc - pt - - - 2003; 116 Lv - pt - - - 2000; 117 Ts - ha - - - 2010; 118 Og - ng - - -
2006
"""
EL = []
for item in " ".join(DATA.split()).split("; "):
    z, sym, aw, cat, mp, bp, rho, yr = item.split()
    val = lambda s: None if s == "-" else float(s)
    EL.append(dict(z=int(z), sym=sym, aw=aw, cat=cat, mp=val(mp), bp=val(bp), rho=val(rho), year=int(yr)))


def place(z):
    """(column 1..18, row); the lanthanides and actinides go to rows 8.6 and 9.6, drawn underneath."""
    if z <= 2:
        return (1 if z == 1 else 18), 1
    for start, end, row in ((3, 10, 2), (11, 18, 3)):
        if z <= end:
            return (z - start + 1 if z - start < 2 else z - start + 11), row
    if z <= 54:
        return (z - 18, 4) if z <= 36 else (z - 36, 5)
    base, row = (54, 6) if z <= 86 else (86, 7)
    k = z - base
    return (k, row) if k <= 2 else (k, row + 2.6) if k <= 17 else (k - 14, row)


def no_data(e):
    return e["z"] in (85, 87) or e["z"] >= 100        # values are estimates only


def state(e, temp):
    """'s', 'l', 'g' or '?' at 1 atmosphere; helium never freezes, carbon and arsenic sublime."""
    if no_data(e):
        return "?"
    if e["z"] in (6, 33):
        return "s" if temp < e["bp"] else "g"
    if e["z"] != 2:
        if e["mp"] is None:
            return "?"
        if temp < e["mp"]:
            return "s"
    if e["bp"] is None:
        return "?"
    return "l" if temp < e["bp"] else "g"


def block(e):
    c, r = place(e["z"])
    return "f" if r > 8 else "s" if c <= 2 or e["z"] == 2 else "d" if c <= 12 else "p"


fig, (ax, bx) = plt.subplots(2, 1, figsize=(9, 8.5), layout="constrained", height_ratios=[1.35, 1])
cmap = plt.get_cmap("Blues")
for e in EL:
    c, r = place(e["z"])
    if PROP == "state":
        face = {"s": "C0", "l": "C2", "g": "C1", "?": "0.85"}[state(e, T)]
    elif PROP == "block":
        face = {"s": "C7", "p": "C2", "d": "C3", "f": "C6"}[block(e)]
    else:
        face = "0.85" if e["rho"] is None or no_data(e) else cmap((np.log10(e["rho"] * 1000) + 1.2) / 5.6)
    known = e["year"] <= YEAR
    ax.add_patch(Rectangle((c - 0.47, -r - 0.47), 0.94, 0.94, facecolor=face, alpha=0.85 if known else 0.15,
                           edgecolor="k" if known else "0.6", lw=0.5, ls="-" if known else "--"))
    ax.text(c, -r - 0.08, e["sym"], ha="center", va="center", fontsize=8, fontweight="bold", alpha=1 if known else 0.3)
    ax.text(c, -r + 0.3, str(e["z"]), ha="center", va="center", fontsize=5, alpha=1 if known else 0.3)
ax.set(xlim=(0.4, 18.6), ylim=(-10.2, -0.4), aspect="equal", xticks=range(1, 19), yticks=[])
note = f" at {T} K: blue solid, green liquid, orange gas, grey no data" if PROP == "state" else ""
ax.set_title(f"coloured by {PROP}" + note)

zs = [e["z"] for e in EL if e["z"] <= 99]
mp = [np.nan if no_data(e) or e["z"] in (2, 6, 33) or e["mp"] is None else e["mp"] for e in EL[:99]]
bp = [np.nan if no_data(e) or e["bp"] is None else e["bp"] for e in EL[:99]]
bx.plot(zs, mp, "C0", lw=1.8, label="melting point")
bx.plot(zs, bp, "C1", lw=1.8, ls="--", label="boiling point")
bx.axhline(T, color="C3", lw=1.5, label=f"T = {T} K")
for z in (2, 10, 18, 36, 54, 86):
    bx.axvline(z, color="C4", ls=":", lw=1)
bx.set(xlabel="atomic number Z (dotted: noble gases)", ylabel="temperature (K)", xlim=(0, 104))
bx.legend(loc="upper left")

counts = {k: [e["sym"] for e in EL if state(e, T) == k] for k in "slg?"}
print(f"at {T} K: {len(counts['s'])} solid, {len(counts['l'])} liquid ({' '.join(counts['l'])}), "
      f"{len(counts['g'])} gas, {len(counts['?'])} without reliable data")
print(f"elements known by {YEAR}: {sum(e['year'] <= YEAR for e in EL)}")
densest = max((e for e in EL if e["rho"] and not no_data(e)), key=lambda e: e["rho"])
print(f"densest: {densest['sym']} {densest['rho'] * 1000:.0f} kg/m3")
plt.show()
