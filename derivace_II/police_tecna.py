# Pruhyb police a jeho linearni aproximace, spousti se v adresari derivace_II
import numpy as np
import matplotlib.pyplot as plt

w = lambda h: 30720/h**3
h0 = 18
tecna = lambda h: w(h0) - 3*30720/h0**4*(h-h0)

fig, ax = plt.subplots(figsize=(6, 3.8), layout="constrained")
h = np.linspace(14, 26, 300)
ax.plot(h, w(h), color="C0", lw=2, label="průhyb police")
ax.plot(h, tecna(h), "--", color="C3", label="lineární aproximace")
ax.plot(h0, w(h0), "o", color="C3")
ax.axhline(0, color="gray", lw=1)
ax.set(xlabel="tloušťka desky (mm)", ylabel="průhyb (mm)", xlim=(14, 26), ylim=(-2, 11.5))
ax.legend(frameon=False)
fig.savefig("police_tecna.png", dpi=160)
