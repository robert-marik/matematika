# Suseni dilce: smerove pole a Eulerova metoda, spousti se v adresari ode
import numpy as np
import matplotlib.pyplot as plt

k = np.log(2)/5
ur = 10
f = lambda u: -k*(u-ur)
u = lambda t, u0: ur + (u0-ur)*np.exp(-k*t)
t = np.linspace(0, 20, 300)

fig, ax = plt.subplots(figsize=(6, 3.8), layout="constrained")
T, U = np.meshgrid(np.arange(0.5, 20, 1), np.arange(3, 42, 2.4))
dx, dy = 1/20, f(U)/42*1.0          # smer v jednotkach os
n = np.hypot(dx*6, dy*3.8)
ax.quiver(T, U, dx*6/n, dy*3.8/n, angles="uv", pivot="mid", color="0.6",
          headwidth=0, headlength=0, headaxislength=0, scale=32, width=0.003)
for u0 in (4, 20, 40):
    ax.plot(t, u(t, u0), color="C0", lw=1.2)
ax.plot(t, u(t, 30), color="C0", lw=3)
ax.axhline(ur, color="C3", ls="--", lw=1.5)
ax.text(19.8, ur-0.8, "rovnovážná vlhkost", color="C3", ha="right", va="top",
        bbox=dict(fc="white", ec="none", pad=1))
ax.set(xlabel="čas (dny)", ylabel="vlhkost dílce (%)", xlim=(0, 20), ylim=(0, 42))
fig.savefig("suseni_pole.png", dpi=160)

fig, ax = plt.subplots(figsize=(6, 3.8), layout="constrained")
ax.plot(t, u(t, 30), color="C0", lw=2.5, label="přesné řešení")
for h, c, m in ((1, "C2", "o"), (5, "C3", "s")):
    x, y = [0], [30]
    while x[-1] < 20:
        y.append(y[-1]+h*f(y[-1])); x.append(x[-1]+h)
    ax.plot(x, y, color=c, marker=m, ms=4, lw=1.2, label="krok 1 den" if h == 1 else "krok 5 dní")
ax.axhline(ur, color="gray", ls="--", lw=1)
ax.set(xlabel="čas (dny)", ylabel="vlhkost dílce (%)", xlim=(0, 20), ylim=(8, 31))
ax.legend(frameon=False)
fig.savefig("suseni_euler.png", dpi=160)
