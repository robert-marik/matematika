# Obrazek k polomeru krivosti: operadlo a ohnuta lamela, spousti se v adresari derivace_II
import numpy as np
import matplotlib.pyplot as plt

fig, (a, b) = plt.subplots(1, 2, figsize=(9, 4.6), layout="constrained", width_ratios=[1.15, 1])

# Operadlo y = x^2/1000 pri pohledu shora a oskulacni kruznice uprostred a na kraji
f = lambda x: x**2/1000
x = np.linspace(-200, 200, 401)
a.plot(x, f(x), color="saddlebrown", lw=6, solid_capstyle="butt", alpha=.7, zorder=1)
u = np.linspace(0, 2*np.pi, 721)
for x0, barva, popis, kam in ((0, "C0", "$R=500$ mm", (-12, 250)), (200, "C3", "$R\\approx 625$ mm", (150, 330))):
    d, dd = 2*x0/1000, 2/1000
    R = (1 + d**2)**1.5/dd
    sx, sy = x0 - d*(1 + d**2)/dd, f(x0) + (1 + d**2)/dd
    a.plot(sx + R*np.cos(u), sy + R*np.sin(u), "--", color=barva, lw=1.3)
    a.plot([sx, x0], [sy, f(x0)], color=barva, lw=1.3)
    a.plot(sx, sy, "o", color=barva, ms=4)
    a.plot(x0, f(x0), "o", color=barva)
    a.text(*kam, popis, color=barva, ha="right" if x0 == 0 else "left")
a.set(xlim=(-330, 400), ylim=(-40, 680), aspect="equal", xlabel="$x$ (mm)", ylabel="$y$ (mm)",
      title="opěradlo při pohledu shora")

# Ohnuta lamela (tloustka zvetsena)
R, h = 60, 16
t = np.radians(np.linspace(235, 305, 100))
kruh = lambda r: (r*np.cos(t), r*np.sin(t))
for r1, r2, barva in ((R - h/2, R, "C0"), (R, R + h/2, "C3")):
    (x1, y1), (x2, y2) = kruh(r1), kruh(r2)
    b.fill(np.r_[x1, x2[::-1]], np.r_[y1, y2[::-1]], color=barva, alpha=.3, lw=0)
b.plot(*kruh(R), "--", color="k", lw=1.3)
for r, barva in ((R - h/2, "C0"), (R + h/2, "C3")):
    b.plot(*kruh(r), color=barva, lw=2.5)
for k in (0, -1):
    b.plot([0, kruh(R + h/2)[0][k]], [0, kruh(R + h/2)[1][k]], color="gray", lw=1)
b.plot(0, 0, "o", color="gray", ms=4)
b.text(-23, -22, "$R$", ha="right")
b.text(0, -9, "$\\varphi$", ha="center", va="center")
b.text(0, -R + h/2 + 13, "vnitřní povrch\nse zkrátí", color="C0", ha="center")
b.text(0, -R - h/2 - 2, "vnější povrch se protáhne", color="C3", ha="center", va="top")
x1, y1 = kruh(R - h/2); x2, y2 = kruh(R + h/2)
n = np.array([-np.sin(t[-1]), np.cos(t[-1])])*3
b.annotate("", (x1[-1]+n[0], y1[-1]+n[1]), (x2[-1]+n[0], y2[-1]+n[1]), arrowprops=dict(arrowstyle="<->", shrinkA=0, shrinkB=0))
b.text((x1[-1]+x2[-1])/2 + 2.4*n[0], (y1[-1]+y2[-1])/2 + 2.4*n[1], "$h$", ha="center", va="center")
b.set(xlim=(-48, 54), ylim=(-76, 4), aspect="equal", title="ohnutá lamela (tloušťka zvětšena)")
b.axis("off")
fig.savefig("krivost.png", dpi=160)
