# Objem krabice z archu 60 x 60 cm, spousti se v adresari derivace_III
import numpy as np
import matplotlib.pyplot as plt

V = lambda x: x*(60-2*x)**2/1000

fig, ax = plt.subplots(figsize=(6, 3.6), layout="constrained")
x = np.linspace(0, 30, 300)
ax.plot(x, V(x), color="C0", lw=2)
ax.plot([6, 14], [16, 16], "--", color="C3")
ax.plot(10, 16, "o", color="C3")
ax.annotate("maximum\n10 cm, 16 litrů", (10, 16), xytext=(15, 15), color="C3")
ax.set(xlabel="strana vystřiženého čtverce (cm)", ylabel="objem (litry)", xlim=(0, 30), ylim=(0, 18))
fig.savefig("krabice.png", dpi=160)
