# %%
# Posunuti (displacement, u) vs. deformace (strain, eps = du/dx), obrazky k prednasce o derivaci.
# 1) 1D tah prutu (LINK180), 2) zkusebni tyc "kost" v tahu (PLANE182). Vystup: PNG vedle skriptu.
# Vyzaduje ANSYS MAPDL a knihovnu ansys-mapdl-core.
import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.tri as mtri
from ansys.mapdl.core import launch_mapdl

here = os.path.dirname(os.path.abspath(__file__))
mapdl = launch_mapdl(transport_mode="insecure", nproc=1)              # pracovni soubory v docasne slozce

E, NU = 210e9, 0.3       # ocel
F = 10e3                 # tah v N

# %% 1D prut: vetknuty v x=0, sila F na konci x=L
L, A, NEL = 1.0, 1e-4, 10
mapdl.clear(); mapdl.prep7(); mapdl.units("SI")
mapdl.et(1, "LINK180"); mapdl.sectype(1, "LINK"); mapdl.secdata(A)
mapdl.mp("EX", 1, E); mapdl.mp("PRXY", 1, NU)
mapdl.k(1, 0, 0, 0); mapdl.k(2, L, 0, 0); mapdl.l(1, 2)
mapdl.lesize("ALL", ndiv=NEL); mapdl.lmesh("ALL")
mapdl.nsel("S", "LOC", "X", 0); mapdl.d("ALL", "ALL")
mapdl.nsel("S", "LOC", "X", L); mapdl.f("ALL", "FX", F)
mapdl.nsel("ALL"); mapdl.d("ALL", "UY"); mapdl.d("ALL", "UZ")
mapdl.slashsolu(); mapdl.antype("STATIC"); mapdl.solve(); mapdl.finish()

mapdl.post1(); mapdl.set("LAST")
x = mapdl.mesh.nodes[:, 0]
ux = mapdl.post_processing.nodal_displacement("X")
mapdl.etable("EPS", "LEPEL", 1)                       # osova pretvoreni prvku
eps = mapdl.get_array("ELEM", 1, "ETAB", "EPS")
order = np.argsort(x); x, ux = x[order], ux[order]
xe = np.linspace(0, L, NEL + 1)                       # hranice prvku (prvky jdou zleva doprava)

# kontrola proti analytice: u(L) = FL/EA, eps = F/EA
assert np.isclose(ux[-1], F * L / (E * A), rtol=1e-6)
assert np.allclose(eps, F / (E * A), rtol=1e-6)

# %% obrazek 1D
SC = 300                                              # zvetseni deformace pro kresleni
fig, ax = plt.subplots(3, 1, figsize=(9, 9), sharex=True,
                       gridspec_kw=dict(height_ratios=[1.3, 1, 1]))
cols = plt.cm.tab10(np.arange(NEL) % 10)
for i in range(NEL):                                  # nedeformovany (nahore) a deformovany (dole)
    ax[0].plot(xe[i:i + 2], [1, 1], lw=10, color=cols[i], solid_capstyle="butt")
    ax[0].plot(x[i:i + 2] + SC * ux[i:i + 2], [0, 0], lw=10, color=cols[i], solid_capstyle="butt")
for xi, ui in zip(x[2::2], ux[2::2]):
    ax[0].annotate("", (xi + SC * ui, 0.12), (xi, 0.88),
                   arrowprops=dict(arrowstyle="->", color="k", lw=1))
ax[0].annotate("F", (L + SC * ux[-1] + 0.12, 0), (L + SC * ux[-1] + 0.01, 0),
               arrowprops=dict(arrowstyle="-|>", color="red", lw=2), color="red", va="center")
ax[0].axvline(0, color="k", lw=4)
ax[0].set_yticks([0, 1], [f"deformovaný\n(posunutí ×{SC})", "nedeformovaný"])
ax[0].set_ylim(-0.5, 1.5)
ax[0].set_title("Každý prvek se prodlouží o stejný kus → stejné ε; posunutí se ale sčítá směrem od vetknutí")

ax[1].plot(x, ux * 1e3, "o-")
ax[1].set_ylabel("posunutí $u_x$ / mm")
ax[1].set_title("Posunutí $u(x)$ – kam se bod přesunul (roste od vetknutí)")
ax[1].grid(alpha=.3)

ax[2].stairs(eps * 1e6, xe, lw=2, color="C3", baseline=None)
ax[2].set_ylim(0, 1.3 * eps.max() * 1e6)
ax[2].set_ylabel(r"deformace $\varepsilon_x$ / $10^{-6}$")
ax[2].set_xlabel("$x$ / m")
ax[2].set_title(r"Deformace $\varepsilon = \mathrm{d}u/\mathrm{d}x = F/(EA)$ – o kolik se materiál lokálně natáhl (konstantní)")
ax[2].grid(alpha=.3)
fig.tight_layout()
fig.savefig(os.path.join(here, "obr_posun_prut.png"), dpi=150)

# %% zkusebni "kost" (dog-bone), 2D rovinna napjatost, tloustka T. Rozmery ~ ISO 527 v m
L, W, B, LG, R, T = 0.150, 0.020, 0.010, 0.060, 0.030, 0.004   # delka, sirka hlav, sirka zuzeni, delka zuzeni, radius, tloustka
F2 = 5e3
DY = (W - B) / 2; XA = LG / 2; XB = XA + np.sqrt(R**2 - (R - DY)**2)   # zacatek / konec zaobleni

def width(x):
    x = np.abs(x)
    return np.where(x <= XA, B, np.where(x >= XB, W, B + 2 * (R - np.sqrt(np.clip(R**2 - (x - XA)**2, 0, None)))))

mapdl.clear(); mapdl.prep7(); mapdl.units("SI")
mapdl.et(1, "PLANE182"); mapdl.keyopt(1, 3, 3); mapdl.r(1, T)         # plane stress s tloustkou
mapdl.mp("EX", 1, E); mapdl.mp("PRXY", 1, NU)
# prava polovina (x >= 0), pak zrcadleni
kp = [mapdl.k("", *p) for p in [(0, -B/2), (0, B/2), (XA, B/2), (XB, W/2), (L/2, W/2),
                                 (L/2, -W/2), (XB, -W/2), (XA, -B/2), (XA, B/2 + R), (XA, -B/2 - R)]]
ln = [mapdl.l(kp[0], kp[1]), mapdl.l(kp[1], kp[2]), mapdl.larc(kp[2], kp[3], kp[8], R),
      mapdl.l(kp[3], kp[4]), mapdl.l(kp[4], kp[5]), mapdl.l(kp[5], kp[6]),
      mapdl.larc(kp[6], kp[7], kp[9], R), mapdl.l(kp[7], kp[0])]
mapdl.al(*ln)
mapdl.arsym("X", "ALL"); mapdl.aglue("ALL")
mapdl.esize(0.001); mapdl.amesh("ALL")
mapdl.nsel("S", "LOC", "X", -L/2); mapdl.d("ALL", "UX")                  # levy konec: posuvne uchyceni
mapdl.allsel(); mapdl.d(mapdl.queries.node(-L/2, 0, 0), "UY")           # + jeden uzel proti posunu v y
mapdl.nsel("S", "LOC", "X", L/2); mapdl.sf("ALL", "PRES", -F2 / (W * T))  # pravy konec: tah F2
mapdl.allsel()
mapdl.slashsolu(); mapdl.antype("STATIC"); mapdl.solve(); mapdl.finish()

mapdl.post1(); mapdl.set("LAST")
grid = mapdl.mesh.grid
assert np.array_equal(grid["ansys_node_num"], mapdl.mesh.nnum)          # poradi bodu = poradi vysledku
pp = mapdl.post_processing
ux, uy = pp.nodal_displacement("X"), pp.nodal_displacement("Y")
ex = pp.nodal_elastic_component_strain("X")
tris = grid.triangulate().cells_dict[5]                                 # 5 = VTK_TRIANGLE
P = grid.points
tri = mtri.Triangulation(P[:, 0], P[:, 1], tris)

# podel osy y=0 + 1D teorie (prut s promennym prurezem A(x) = T*w(x))
xs = np.linspace(-L/2, L/2, 600)
u_fem = mtri.LinearTriInterpolator(tri, ux)(xs, 0 * xs)
e_fem = mtri.LinearTriInterpolator(tri, ex)(xs, 0 * xs)
e_1d = F2 / (E * T * width(xs))
u_1d = np.concatenate([[0], np.cumsum(0.5 * (e_1d[1:] + e_1d[:-1]) * np.diff(xs))])
assert np.isclose(e_fem[300], F2 / (E * B * T), rtol=0.02)              # stred zuzeni
assert np.isclose(e_fem[10], F2 / (E * W * T), rtol=0.02)               # hlava

# %% obrazek kosti
SC = 100
fig, ax = plt.subplots(4, 1, figsize=(11, 12), sharex=True)
outline_x = np.r_[xs, xs[::-1]]; outline_y = np.r_[width(xs) / 2, -width(xs[::-1]) / 2]
dtri = mtri.Triangulation(P[:, 0] + SC * ux, P[:, 1] + SC * uy, tris)
for a_, val, lab, title in [(ax[0], ux * 1e3, "$u_x$ / mm", "Posunutí $u_x$ – roste od uchycení vlevo"),
                            (ax[1], ex * 1e6, r"$\varepsilon_x$ / $10^{-6}$",
                             r"Deformace $\varepsilon_x$ – v zúžené části 2× větší (stejná síla, poloviční průřez)")]:
    a_.fill(outline_x, outline_y, color="0.85", zorder=0)               # nedeformovany tvar
    tpc = a_.tripcolor(dtri, val, shading="gouraud", cmap="turbo")
    fig.colorbar(tpc, cax=a_.inset_axes([1.01, 0, 0.015, 1]), label=lab)
    a_.set_aspect("equal", adjustable="datalim"); a_.set_title(title); a_.set_yticks([])
ax[0].annotate("F", (L/2 + SC * ux.max() + 0.015, 0), (L/2 + SC * ux.max() + 0.002, 0),
               arrowprops=dict(arrowstyle="-|>", color="red", lw=2), color="red", va="center")
ax[0].axvline(-L/2, color="k", lw=4)

ax[2].plot(xs, u_fem * 1e3, label="MAPDL (osa y=0)")
ax[2].plot(xs, u_1d * 1e3, "k--", lw=1, label="1D: $u=\\int \\varepsilon\\,dx$")
ax[2].set_ylabel("$u_x$ / mm"); ax[2].set_title("Posunutí podél osy – strmější v zúžení (sklon = deformace)")
ax[3].plot(xs, e_fem * 1e6, color="C3", label="MAPDL (osa y=0)")
ax[3].plot(xs, e_1d * 1e6, "k--", lw=1, label="1D: $\\varepsilon = F/(E\\,A(x))$")
ax[3].set_ylabel(r"$\varepsilon_x$ / $10^{-6}$"); ax[3].set_ylim(0, None); ax[3].set_xlabel("$x$ / m")
ax[3].set_title(r"Deformace podél osy – konstantní v měřené délce, tam se měří extenzometrem")
for a_ in ax[2:]:
    a_.axvspan(-XA, XA, color="0.92", zorder=0); a_.grid(alpha=.3); a_.legend(loc="upper left")
fig.suptitle(f"Zkušební tyč v tahu F = {F2/1e3:.0f} kN (ocel, posunutí zvětšena {SC}×, šedě nedeformovaný tvar)")
fig.tight_layout()
fig.savefig(os.path.join(here, "obr_posun_kost.png"), dpi=150)

mapdl.exit()
print("hotovo:", os.path.join(here, "obr_posun_prut.png"), os.path.join(here, "obr_posun_kost.png"))
