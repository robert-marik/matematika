# Vlhkost v dilci: namerene hodnoty, lichobezniky a stredni hodnota, spousti se v adresari integraly2
import numpy as np
import matplotlib.pyplot as plt

x = np.array([0, 5, 10, 15, 20])
u = np.array([8, 12, 14, 12, 8])
mu = np.trapezoid(u, x)/20 if hasattr(np, "trapezoid") else np.trapz(u, x)/20

fig, ax = plt.subplots(figsize=(6, 3.6), layout="constrained")
ax.fill_between(x, u, color="C0", alpha=.25)
ax.vlines(x, 0, u, color="C0", lw=1)
ax.plot(x, u, "o-", color="C0", label="naměřené hodnoty")
ax.axhline(mu, color="C3", ls="--", label="střední hodnota 11,5 %")
ax.set(xlabel="hloubka (mm)", ylabel="vlhkost (%)", xlim=(0, 20), ylim=(0, 18), xticks=x)
ax.legend(frameon=False, ncols=2, loc="upper center")
fig.savefig("vlhkost.png", dpi=160)
