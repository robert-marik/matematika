# Police: zatizeni, ohybovy moment a pruhyb, spousti se v adresari integraly
import numpy as np
import matplotlib.pyplot as plt

L, q, EI = 800, 0.3, 2500*121500
x = np.linspace(0, L, 400)
M = q*x*(L-x)/2/1000
y = q*(x**4 - 2*L*x**3 + L**3*x)/(24*EI)

fig, ax = plt.subplots(3, 1, figsize=(6, 5.6), sharex=True, layout="constrained",
                       height_ratios=[1, 1.2, 1.2])
a = ax[0]
a.add_patch(plt.Rectangle((0, 0), L, 1, color="burlywood"))
for s in np.linspace(0, L, 17):
    a.annotate("", (s, 1), (s, 2.6), arrowprops=dict(arrowstyle="->", color="C3"))
for s in (0, L):
    a.annotate("", (s, 0), (s, -2), arrowprops=dict(arrowstyle="-|>", color="C0", lw=2))
a.text(L/2, 2.8, "zatížení $q$", ha="center", color="C3")
a.text(15, -1.7, "$qL/2$", color="C0")
a.text(L-15, -1.7, "$qL/2$", color="C0", ha="right")
a.set(ylim=(-2.2, 3.9), xlim=(-30, L+30))
a.axis("off")
ax[1].fill_between(x, M, color="C0", alpha=.3)
ax[1].plot(x, M, color="C0")
ax[1].set(ylabel="moment (N·m)", ylim=(0, 28))
ax[2].plot(x, y, color="C2", lw=2)
ax[2].axhline(0, color="gray", lw=1)
ax[2].set(ylabel="průhyb (mm)", xlabel="poloha $x$ (mm)", ylim=(6.2, -.6))
fig.savefig("police_moment.png", dpi=160)
