# Obrazek k optimu na kraji intervalu, spousti se v adresari derivace_II
import numpy as np
import matplotlib.pyplot as plt

h = np.linspace(0, 30, 200)
h0 = 16                      # ilustracni hodnota, neni v textu pouzita
fig, (ax, bx) = plt.subplots(2, 1, figsize=(6, 4.6), layout="constrained", sharex=True)
for o in (ax, bx):
    o.axvspan(0, h0, color="C3", alpha=.12, lw=0)
    o.axvline(h0, color="C3", ls="--", lw=1.2)
    o.set(xlim=(0, 30), yticks=[], xticks=[])
    o.spines[["top", "right"]].set_visible(False)
ax.plot(h[60:], (h0/h[60:])**3, color="C0", lw=2)
ax.axhline(1, color="gray", lw=1.2)
ax.text(29.8, 1.08, "největší dovolený průhyb", ha="right", va="bottom", color="gray")
ax.set(ylim=(0, 3), ylabel="průhyb")
ax.text(h0/2 - 2, 1.6, "nevyhovuje,\npříliš se prohýbá", ha="center", va="center", color="C3")
bx.plot(h, h, color="C0", lw=2)
bx.plot(h0, h0, "o", color="C3", ms=8)
bx.annotate("nejlehčí police,\nkterá vyhovuje", (h0, h0), xytext=(h0 + 2.5, 5), color="C3",
            arrowprops=dict(arrowstyle="->", color="C3"))
bx.set(ylim=(0, 32), ylabel="hmotnost", xlabel="tloušťka desky")
fig.savefig("optimum_na_kraji.png", dpi=160)
