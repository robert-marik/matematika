# Obrazek k prikladu o skladacim stolku, spousti se v adresari derivace_I
import numpy as np
import matplotlib.pyplot as plt

fig, osy = plt.subplots(1, 2, figsize=(8, 2.7), sharey=True, layout="constrained")
sipka = dict(arrowstyle="<->", color="black", shrinkA=0, shrinkB=0)

for ax, b in zip(osy, (60, 95)):
    h = np.sqrt(100**2 - b**2)
    # podlaha, deska, nohy
    ax.axhline(0, color="gray", lw=1)
    ax.fill_between([b/2 - 60, b/2 + 60], h, h + 4, color="tan", lw=0)
    ax.plot([b, 0], [0, h], color="tan", lw=5, solid_capstyle="round")
    ax.plot([0, b], [0, h], color="C0", lw=5, solid_capstyle="round")
    # pravouhly trojuhelnik
    ax.plot([b, b], [0, h], "--", color="C3")
    ax.annotate("", (0, -7), (b, -7), arrowprops=sipka)
    ax.text(b/2, -10, f"$b={b}$ cm", ha="center", va="top")
    popis = f"{h:.1f}".replace(".0", "").replace(".", "{,}")
    ax.text(b + 3, h/2, f"$h={popis}$ cm", va="center", color="C3")
    ax.text(0.22*b, 0.22*h + 7, "100 cm", ha="right", va="center", color="C0")
    ax.set(xlim=(b/2 - 78, b/2 + 88), ylim=(-22, 88), aspect="equal")
    ax.axis("off")
fig.savefig("stolek.png", dpi=160)
