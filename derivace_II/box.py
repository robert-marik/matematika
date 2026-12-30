# Obrazky k boxu s nejmensi spotrebou materialu, spousti se v adresari derivace_II
import numpy as np
import matplotlib.pyplot as plt

sipka = dict(arrowstyle="<->", color="black", shrinkA=0, shrinkB=0)

# Zadani: tri boxy se stejnym objemem 32 litru
fig, osy = plt.subplots(1, 3, figsize=(8, 3), layout="constrained", sharey=True)
k = .4
P = lambda X, Y, Z: (X + k*Y, k*Y + Z)
for ax, a in zip(osy, (2.5, 3.6, 6)):
    v = 32/a**2
    def stena(body, **kw):
        ax.fill(*zip(*[P(*b) for b in body]), ec="black", lw=1.2, **kw)
    stena([(0,0,0), (a,0,0), (a,a,0), (0,a,0)], fc="#cfe0f0")
    stena([(0,a,0), (a,a,0), (a,a,v), (0,a,v)], fc="#e4d2b4")
    stena([(0,0,0), (0,a,0), (0,a,v), (0,0,v)], fc="#d8c19b")
    stena([(a,0,0), (a,a,0), (a,a,v), (a,0,v)], fc="#d8c19b", alpha=.75)
    stena([(0,0,0), (a,0,0), (a,0,v), (0,0,v)], fc="tan", alpha=.75)
    ax.annotate("", (0, -.35), (a, -.35), arrowprops=sipka)
    ax.text(a/2, -.5, "$a$", ha="center", va="top", fontsize=12)
    ax.annotate("", (-.35, 0), (-.35, v), arrowprops=sipka)
    ax.text(-.5, v/2, "$v$", ha="right", va="center", fontsize=12)
    s = a*(1 + k)
    ax.set(xlim=(s/2 - 5, s/2 + 4.6), ylim=(-1.3, 6.5), aspect="equal")
    ax.axis("off")
fig.savefig("box_tvary.png", dpi=160)

# Reseni: graf spotreby
S = lambda a: a**2 + 128/a
fig, ax = plt.subplots(figsize=(6, 3.6), layout="constrained")
a = np.linspace(1.2, 8, 300)
ax.plot(a, a**2, ":", color="C2", lw=1.8)
ax.plot(a, 128/a, ":", color="C1", lw=1.8)
ax.plot(a, S(a), color="C0", lw=2)
ax.text(7.05, 41, "dno $a^2$", color="C2", ha="left", va="center")
ax.text(6.1, 25, "stěny $128/a$", color="C1", ha="left", va="center")
ax.plot([2.9, 5.1], [48, 48], "--", color="C3")
ax.plot(4, 48, "o", color="C3")
ax.annotate("minimum\n4 dm, 48 dm²", (4, 48), xytext=(3.4, 62), color="C3")
ax.set(xlabel="strana dna $a$ (dm)", ylabel="spotřeba desky (dm²)", xlim=(1, 8.6), ylim=(0, 100))
fig.savefig("box.png", dpi=160)
