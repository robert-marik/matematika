# Poradi transformaci a Bezierova krivka, spousti se v adresari matice
import numpy as np
import matplotlib.pyplot as plt

R = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1]])
P = np.array([[1, 0, 2], [0, 1, 0], [0, 0, 1]])
L = np.array([[0, 0], [1, 0], [1, .35], [.35, .35], [.35, 1.6], [0, 1.6]]).T   # dilec tvaru L
L = np.vstack([L, np.ones(L.shape[1])])
bod = np.array([1, 0, 1])

fig, axs = plt.subplots(1, 2, figsize=(7.5, 3.9), layout="constrained", sharey=True)
for ax, prvni, druha, nadpis in ((axs[0], R, P, "nejprve otočení"), (axs[1], P, R, "nejprve posunutí")):
    for M, c, popis in ((np.eye(3), "0.55", "výchozí poloha"), (prvni, "C1", "po prvním kroku"), (druha@prvni, "C0", "výsledek")):
        x, y, _ = M@L
        ax.fill(x, y, fc=c, ec=c, alpha=.35)
        ax.fill(x, y, fc="none", ec=c, lw=1.5, label=popis)
        ax.plot(*(M@bod)[:2], "o", color=c, ms=7)
    ax.axhline(0, color="k", lw=.7); ax.axvline(0, color="k", lw=.7)
    ax.set(title=nadpis, aspect="equal", xlim=(-2, 3.4), ylim=(-.4, 3.5), xticks=range(-2, 4))
axs[0].legend(frameon=False, fontsize=9, loc="upper right")
fig.savefig("poradi.png", dpi=160)

B = np.array([[0, 0], [1, 2], [3, 0]])
krivka = lambda t: np.outer((1-t)**2, B[0])+np.outer(2*t*(1-t), B[1])+np.outer(t**2, B[2])
fig, ax = plt.subplots(figsize=(6, 3.8), layout="constrained")
ax.plot(*B.T, "--", color="C3", lw=1.2)
ax.plot(*krivka(np.linspace(0, 1, 200)).T, color="C0", lw=3)
ax.plot(*B.T, "o", color="C3", ms=8)
for b, s, d in zip(B, ("$P_0$", "$P_1$", "$P_2$"), ((-18, 4), (0, 10), (10, 4))):
    ax.annotate(s, b, xytext=d, textcoords="offset points", fontsize=13, color="C3", ha="center")
s = krivka(np.array([.5]))[0]
ax.plot(*s, "o", color="C0", ms=8)
ax.annotate(r"$t=\frac{1}{2}$", s, xytext=(0, -24), textcoords="offset points", fontsize=13, color="C0", ha="center")
ax.set(aspect="equal", xlim=(-.4, 3.5), ylim=(-.25, 2.4), xlabel="$x$", ylabel="$y$")
fig.savefig("bezier.png", dpi=160)
