# Smer vlaken, pokles teploty a tok tepla v sikmo rezanem dilci, spousti se v adresari anizotropie
import numpy as np
import matplotlib.pyplot as plt

t = np.radians(30)
R = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
K = R @ np.diag([0.30, 0.15]) @ R.T
q = K @ np.array([1, 0])

fig, ax = plt.subplots(figsize=(6, 3.9), layout="constrained")
W, H = 6, 3.6
ax.set_facecolor("#f7ecd9")
for c in np.arange(-4, 4, 0.3):
    ax.plot([0, W], [c, c + W*np.tan(t)], color="#d9b98a", lw=1, zorder=1)
for x in (1, 2, 3, 4, 5):
    ax.plot([x, x], [0, H], ":", color="0.45", lw=1.2, zorder=2)
O = np.array([1.0, 1.25])
box = dict(facecolor="white", edgecolor="none", alpha=0.9, pad=2)
def sipka(v, barva):
    ax.annotate("", O + v, O, arrowprops=dict(arrowstyle="-|>", color=barva, lw=3, shrinkA=0, shrinkB=0, mutation_scale=22), zorder=4)
sipka(np.array([3.4, 0]), "C3")
sipka(3.4*q/np.linalg.norm(q), "C0")
ax.text(4.5, 1.02, "pokles teploty", color="C3", ha="left", va="center", bbox=box, zorder=5)
ax.text(4.42, 2.1, "tok tepla", color="C0", ha="left", va="center", bbox=box, zorder=5)
f = np.array([np.cos(t), np.sin(t)])
ax.annotate("", O + 2.5*f, O, arrowprops=dict(arrowstyle="-|>", color="#8a5a1e", lw=2, shrinkA=0, shrinkB=0, mutation_scale=16), zorder=3)
ax.text(2.95, 2.75, "směr vláken", color="#8a5a1e", ha="right", va="center", bbox=box, zorder=5)
ax.text(0.08, 3.4, "teplejší hrana", ha="left", va="center", bbox=box, zorder=5)
ax.text(5.92, 3.4, "chladnější hrana", ha="right", va="center", bbox=box, zorder=5)
ax.set(xlim=(0, W), ylim=(0, H), xticks=[], yticks=[], aspect="equal")
fig.savefig("vlakna_tok.png", dpi=160)
