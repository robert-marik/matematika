# Obrazky ke krabici z archu 60 x 60 cm, spousti se v adresari derivace_II
import numpy as np
import matplotlib.pyplot as plt

sipka = dict(arrowstyle="<->", color="black", shrinkA=0, shrinkB=0)

# Zadani: arch s vyznacenymi vyrezy a ohyby, vedle slozena krabice
fig, (ax, bx) = plt.subplots(1, 2, figsize=(8, 3.6), layout="constrained")
L, x = 60, 12
ax.fill([0, L, L, 0], [0, 0, L, L], color="tan", alpha=.55, lw=0)
for i in (0, L - x):
    for j in (0, L - x):
        ax.add_patch(plt.Rectangle((i, j), x, x, fc="white", ec="C3", hatch="///", lw=1.5))
ax.plot([0, L, L, 0, 0], [0, 0, L, L, 0], color="black", lw=1.2)
ax.plot([x, L-x, L-x, x, x], [x, x, L-x, L-x, x], "--", color="C0", lw=1.8)
ax.text(L/2, L/2, "dno", ha="center", va="center", color="C0", fontsize=12)
ax.annotate("", (0, -4), (x, -4), arrowprops=sipka)
ax.text(x/2, -6, "$x$", ha="center", va="top", fontsize=12)
ax.annotate("", (x, -4), (L - x, -4), arrowprops=sipka)
ax.text(L/2, -6, "$60-2x$", ha="center", va="top", fontsize=12)
ax.annotate("", (0, L + 4), (L, L + 4), arrowprops=sipka)
ax.text(L/2, L + 6, "60 cm", ha="center", va="bottom", fontsize=12)
ax.set(xlim=(-4, 64), ylim=(-15, 74), aspect="equal")
ax.axis("off")

# krabice v kosouhlem promitani
a, k = L - 2*x, .42
P = lambda X, Y, Z: (X + k*Y, k*Y + Z)
def stena(body, **kw):
    bx.fill(*zip(*[P(*b) for b in body]), ec="black", lw=1.2, **kw)
stena([(0,0,0), (a,0,0), (a,a,0), (0,a,0)], fc="#cfe0f0")
stena([(0,a,0), (a,a,0), (a,a,x), (0,a,x)], fc="#e4d2b4")
stena([(0,0,0), (0,a,0), (0,a,x), (0,0,x)], fc="#d8c19b")
stena([(a,0,0), (a,a,0), (a,a,x), (a,0,x)], fc="#d8c19b", alpha=.75)
stena([(0,0,0), (a,0,0), (a,0,x), (0,0,x)], fc="tan", alpha=.75)
bx.annotate("", (0, -3), (a, -3), arrowprops=sipka)
bx.text(a/2, -5, "$60-2x$", ha="center", va="top", fontsize=12)
bx.annotate("", (-3, 0), (-3, x), arrowprops=sipka)
bx.text(-5, x/2, "$x$", ha="right", va="center", fontsize=12)
bx.set(xlim=(-10, 56), ylim=(-26, 48), aspect="equal")
bx.axis("off")
fig.savefig("krabice_arch.png", dpi=160)

# Reseni: graf objemu
V = lambda x: x*(60-2*x)**2/1000
fig, ax = plt.subplots(figsize=(6, 3.6), layout="constrained")
x = np.linspace(0, 30, 300)
ax.plot(x, V(x), color="C0", lw=2)
ax.plot([6, 14], [16, 16], "--", color="C3")
ax.plot(10, 16, "o", color="C3")
ax.annotate("maximum\n10 cm, 16 litrů", (10, 16), xytext=(15, 15), color="C3")
ax.set(xlabel="strana vystřiženého čtverce (cm)", ylabel="objem (litry)", xlim=(0, 30), ylim=(0, 18))
fig.savefig("krabice.png", dpi=160)
