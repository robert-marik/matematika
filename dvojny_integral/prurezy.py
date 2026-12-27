# Prurezy z prednasky a jejich teziste, spousti se v adresari dvojny_integral
import matplotlib.pyplot as plt

P = [("T-průřez", [(-50, 100, 100, 20), (-10, 0, 20, 100)], 80),
     ("I-průřez", [(-42.5, 0, 85, 20), (-5, 20, 10, 60), (-42.5, 80, 85, 20)], 50),
     ("police s lištou", [(-125, 40, 250, 18), (-9, 0, 18, 40)], 45)]
fig, ax = plt.subplots(1, 3, figsize=(8, 2.4), layout="constrained", width_ratios=[115, 100, 265])
for a, (n, obd, t) in zip(ax, P):
    for x, y, b, h in obd:
        a.add_patch(plt.Rectangle((x, y), b, h, fc="burlywood", ec="saddlebrown"))
    m = max(b for _, _, b, _ in obd)/2+7
    a.axhline(t, color="C3", ls="--", lw=1)
    a.plot(0, t, "o", color="C3")
    a.set(title=n, xlim=(-m, m), ylim=(-5, 125), aspect="equal", yticks=[0, t], xticks=[])
    a.spines[["top", "right", "bottom"]].set_visible(False)
fig.supylabel("výška od spodní hrany (mm)", fontsize=9)
fig.savefig("prurezy.png", dpi=160)
