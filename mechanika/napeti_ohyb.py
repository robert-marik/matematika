# Rozlozeni napeti po tloustce police, spousti se v adresari mechanika
import matplotlib.pyplot as plt

L, b, h, q = 800, 250, 18, 0.3                           # mm, N/mm
M, I = q*L**2/8, b*h**3/12
s = M*(h/2)/I
print("M", M, "I", I, "sigma", s)

fig, ax = plt.subplots(figsize=(6, 3.4), layout="constrained")
ax.fill_betweenx([h/2, 0], [-s, 0], color="C0", alpha=0.35, lw=0)
ax.fill_betweenx([0, -h/2], [0, s], color="C3", alpha=0.35, lw=0)
ax.plot([-s, s], [h/2, -h/2], color="k")
ax.axhline(0, color="gray", ls="--", lw=1); ax.axvline(0, color="k", lw=1)
ax.text(-1.7, 1.2, "tlak", color="C0"); ax.text(1.35, -2.2, "tah", color="C3")
ax.text(1.05, 0.5, "neutrální vrstva", color="gray")
ax.set(xlabel="napětí σ (MPa)", ylabel="vzdálenost od středu (mm)", xlim=(-2.1, 2.1), ylim=(-10, 10))
ax.set_yticks([-9, -4.5, 0, 4.5, 9], ["−9", "−4,5", "0", "4,5", "9"])
ax.set_xticks([-2, -1, 0, 1, 2], ["−2", "−1", "0", "1", "2"])
fig.savefig("napeti_ohyb.png", dpi=160)
