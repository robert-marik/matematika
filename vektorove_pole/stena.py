# Teplotni profil steny drevo + izolace, spousti se v adresari vektorove_pole
import matplotlib.pyplot as plt

d, lam, T1, T2 = [20, 100], [0.15, 0.04], 20, 0          # mm, W/(m K), stupne Celsia
R = [a/1000/l for a, l in zip(d, lam)]
q = (T1 - T2)/sum(R)
Tr = T1 - q*R[0]
print("R", R, sum(R), "q", q, "rozhrani", Tr)

fig, ax = plt.subplots(figsize=(6, 3.6), layout="constrained")
ax.axvspan(0, 20, color="#d9a35b", alpha=0.6, lw=0)
ax.axvspan(20, 120, color="#f3e3a0", alpha=0.6, lw=0)
ax.plot([-15, 0, 20, 120, 135], [T1, T1, Tr, T2, T2], color="C3", lw=2)
ax.text(10, 3, "dřevo", rotation=90, ha="center", va="bottom")
ax.text(70, 3, "izolace", ha="center")
ax.annotate("rozhraní 19,0 °C", (20, Tr), xytext=(45, 18), va="center", arrowprops=dict(arrowstyle="->"))
ax.set(xlabel="poloha (mm)", ylabel="teplota (°C)", xlim=(-15, 135), ylim=(-1, 22))
fig.savefig("stena.png", dpi=160)
