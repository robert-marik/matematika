# Normalove a smykove napeti v sikmem lepenem spoji pri jednotkovem tahu, spousti se v adresari cviceni
import numpy as np
import matplotlib.pyplot as plt

d = np.linspace(-90, 90, 361); t = np.radians(d)
fig, ax = plt.subplots(figsize=(6, 3.4), layout="constrained")
ax.plot(d, np.cos(t)**2, lw=2, label=r"kolmo na spoj, $\cos^2\theta$")
ax.plot(d, np.sin(t)**2, lw=2, label=r"podél spoje, $\sin^2\theta$")
ax.plot(d, -np.sin(t)*np.cos(t), lw=2, label=r"smyk, $-\sin\theta\cos\theta$")
ax.axhline(0, color="0.7", lw=.8, zorder=0)
ax.set(xlabel=r"úhel $\theta$ (stupně)", ylabel="napětí", xticks=range(-90, 91, 45), ylim=(-.6, 1.55))
ax.legend(loc="upper center", ncols=2, fontsize=9)
fig.savefig("namahani.png", dpi=160)
