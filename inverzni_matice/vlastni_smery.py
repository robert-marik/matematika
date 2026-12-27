# Jednotkova kruznice a jeji obraz pri zobrazeni matici [[5,2],[2,2]], spousti se v adresari inverzni_matice
import numpy as np
import matplotlib.pyplot as plt

A = np.array([[5, 2], [2, 2]])
fi = np.linspace(0, 2*np.pi, 400)
k = np.array([np.cos(fi), np.sin(fi)])
v1, v2 = np.array([2, 1])/5**.5, np.array([-1, 2])/5**.5
w = np.array([0, 1.])

fig, axs = plt.subplots(1, 2, figsize=(8, 3.6), layout="constrained", width_ratios=[1, 1.5])
for ax, M, m, nadpis in ((axs[0], np.eye(2), 1.25, "vzor"), (axs[1], A, 6.3, "obraz")):
    ax.plot(*(M @ k), color="0.6")
    for v, c in ((v1, "C3"), (v2, "C0"), (w, "0.35")):
        ax.annotate("", M @ v, (0, 0), arrowprops=dict(arrowstyle="-|>", color=c, lw=2.2, shrinkA=0, shrinkB=0, mutation_scale=15))
    ax.set(aspect="equal", title=nadpis)
    ax.axhline(0, color="0.85", lw=.8, zorder=0); ax.axvline(0, color="0.85", lw=.8, zorder=0)
axs[0].set(xlim=(-1.25, 1.25), ylim=(-1.25, 1.25), xticks=[-1, 0, 1], yticks=[-1, 0, 1])
axs[1].set(xlim=(-6.3, 6.3), ylim=(-3.8, 3.8))
fig.savefig("vlastni_smery.png", dpi=160)
