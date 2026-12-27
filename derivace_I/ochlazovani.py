# Obrazek k prikladu o chladnuti dilce, spousti se v adresari derivace_I
import numpy as np
import matplotlib.pyplot as plt

k = np.log(2)/5
T = lambda t: 20 + 60*np.exp(-k*t)
dT = lambda t: -60*k*np.exp(-k*t)

fig, ax = plt.subplots(figsize=(6, 3.8), layout="constrained")
t = np.linspace(0, 25, 300)
ax.plot(t, T(t), color="C0", lw=2)
for t0 in (0, 5, 10):
    s = np.array([t0, t0+5])
    ax.plot(s, T(t0) + dT(t0)*(s-t0), "--", color="C3")
    ax.plot(t0, T(t0), "o", color="C3")
    popis = f"{dT(t0):.1f}".replace(".", ",").replace("-", "−")
    ax.annotate(popis + " °C/min", (t0, T(t0)), xytext=(10, 4), textcoords="offset points")
ax.axhline(20, color="gray", lw=1)
ax.text(25, 18.5, "teplota okolí", ha="right", va="top", color="gray")
ax.set(xlabel="čas (min)", ylabel="teplota (°C)", xlim=(-0.5, 25.5), ylim=(10, 88))
fig.savefig("ochlazovani.png", dpi=160)
