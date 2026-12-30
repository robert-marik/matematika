# Obrazek k prikladu o hladkem napojeni hrany, spousti se v adresari derivace_I
import numpy as np
import matplotlib.pyplot as plt

fig, osy = plt.subplots(1, 2, figsize=(8, 3.1), sharey=True, layout="constrained")

zlom = lambda x: np.where(x < 10, 0, 10 - x)
oblouk = lambda x: np.where(x < 0, 0, np.where(x < 20, -x**2/40, 10 - x))

x = np.linspace(-20, 30, 1001)
for ax, f, popis in zip(osy, (zlom, oblouk), ("rovné sražení, zlom", "oblouk, bez zlomu")):
    ax.fill_between(x, f(x), -24, color="tan", alpha=0.5, lw=0)
    ax.plot(x, f(x), color="C0", lw=2)
    ax.set(title=popis, xlabel="$x$ (mm)", xlim=(-20, 30), ylim=(-24, 8), aspect="equal")
osy[0].set_ylabel("$y$ (mm)")

osy[0].plot(10, 0, "o", color="C3")
osy[0].annotate("sklon skočí z 0 na −1", (10, 0), xytext=(0, 8), textcoords="offset points", ha="center")
for x0, sklon, popis, kam in ((0, 0, "sklon 0", (0, 8)), (20, -1, "sklon −1", (28, 6))):
    s = np.array([x0 - 7, x0 + 7])
    osy[1].plot(s, oblouk(x0) + sklon*(s - x0), "--", color="C3")
    osy[1].plot(x0, oblouk(x0), "o", color="C3")
    osy[1].annotate(popis, (x0, oblouk(x0)), xytext=kam, textcoords="offset points", ha="center")
fig.savefig("napojeni.png", dpi=160)
