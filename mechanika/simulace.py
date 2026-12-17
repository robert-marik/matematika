"""Simulace k přednášce o mechanice kontinua.

Skript vygeneruje všechny obrázky použité v textu (soubory obr_*.png
ve stejné složce, obrázky k tahu prutu obr_tah_*.png do ../derivace_I)
a vypíše čísla, která jsou v textu citována.

Spuštění:   python simulace.py

Potřebuje jen numpy a matplotlib. Metoda konečných prvků je stejná jako
v případové studii ../mkp/simulace.py (lineární trojúhelníky, rovinná
napjatost), jen materiálová matice D je zde argumentem, aby bylo možné
počítat s ortotropním dřevem a s pootočenými vlákny.
"""

import os

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection

SLOZKA = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({"font.size": 9, "figure.dpi": 110, "savefig.bbox": "tight"})


def uloz(fig, jmeno):
    fig.savefig(os.path.join(SLOZKA, jmeno))
    plt.close(fig)


# ----------------------------------------------------------------------
# 1D: kmen stromu (válec) stlačovaný vlastní tíhou
# ----------------------------------------------------------------------

RHO, G_TIH = 800.0, 9.81       # hustota čerstvého smrkového dřeva v kg/m^3, tíhové zrychlení v m/s^2
E_L = 10e9                     # modul pružnosti podél vláken v Pa
L1, A1 = 30.0, 0.1             # výška kmene v m, průřez v m^2 (na výsledku nezávisí)
F1 = 0.0                       # síla na horním konci (tíha koruny) v N, zde zanedbaná


def sloup(x):
    """Posunutí, deformace a napětí kmene vetknutého dole (osa x nahoru).

    Rovnováha  -(E A u')' = -rho g A,  u(0) = 0,  E A u'(L) = -F.
    """
    N = -F1 - RHO * G_TIH * A1 * (L1 - x)          # normálová síla (záporná = tlak)
    sigma = N / A1
    eps = sigma / E_L
    u = (-F1 * x - RHO * G_TIH * A1 * (L1 * x - x**2 / 2)) / (E_L * A1)
    return u, eps, sigma


def obr_prut():
    x = np.linspace(0, L1, 200)
    u, eps, sigma = sloup(x)
    # kontrola: deformace je derivací posunutí
    assert np.allclose(np.gradient(u, x, edge_order=2), eps)
    fig, ax = plt.subplots(1, 3, figsize=(10, 3.2), sharey=True)
    ax[0].plot(1e3 * u, x)
    ax[0].set(title="posunutí u(x) / mm", ylabel="výška x / m")
    ax[1].plot(1e6 * eps, x, color="C1")
    ax[1].set(title=r"deformace $\varepsilon(x)=u'(x)$ / $10^{-6}$")
    ax[2].plot(sigma / 1e6, x, color="C3")
    ax[2].set(title=r"napětí $\sigma(x)=E\,\varepsilon(x)$ / MPa")
    for a in ax:
        a.grid(alpha=0.3)
    uloz(fig, "obr_prut.png")
    print(f"1D kmen: zkrácení {1e3 * -u[-1]:.3f} mm, "
          f"napětí dole {sigma[0] / 1e6:.3f} MPa, nahoře {sigma[-1] / 1e6:.3f} MPa, "
          f"deformace dole {eps[0]:.3e}")


# ----------------------------------------------------------------------
# Geometrický význam derivací posunutí: protažení, zkos, otočení
# ----------------------------------------------------------------------

def obr_deformace():
    ctverec = np.array([[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]], float)
    pripady = [
        ("protažení ve směru x", [[0.3, 0], [0, 0]]),
        ("zkos", [[0, 0.25], [0.25, 0]]),
        ("otočení", [[0, -0.25], [0.25, 0]]),
        ("obecná deformace", [[0.2, 0.3], [0.05, -0.1]]),
    ]
    fig, ax = plt.subplots(1, 4, figsize=(11, 3))
    for a, (nadpis, J) in zip(ax, pripady):
        J = np.array(J)
        nove = ctverec + ctverec @ J.T              # x + (grad u) x
        eps = (J + J.T) / 2
        a.fill(*ctverec.T, color="0.9", ec="0.6")
        a.fill(*nove.T, color="burlywood", alpha=0.6, ec="k")
        a.set_title(nadpis)
        a.text(0.5, -0.45, r"$\nabla\vec u=$" + f"({J[0, 0]:g}, {J[0, 1]:g}; {J[1, 0]:g}, {J[1, 1]:g})"
               + "\n" + r"$\varepsilon=$" + f"({eps[0, 0]:g}, {eps[0, 1]:g}; {eps[1, 0]:g}, {eps[1, 1]:g})",
               ha="center", fontsize=8)
        a.set_xlim(-0.5, 1.6)
        a.set_ylim(-0.6, 1.5)
        a.set_aspect("equal")
        a.axis("off")
    uloz(fig, "obr_deformace.png")


def obr_element():
    fig, ax = plt.subplots(figsize=(4.2, 3.6))
    ax.add_patch(plt.Rectangle((0, 0), 1, 1, color="burlywood", alpha=0.6, ec="k"))
    sipka = dict(arrowstyle="->", lw=1.5)
    # normálová napětí
    ax.annotate("", (1.45, 0.5), (1.0, 0.5), arrowprops=dict(sipka, color="C3"))
    ax.annotate("", (-0.45, 0.5), (0.0, 0.5), arrowprops=dict(sipka, color="C3"))
    ax.annotate("", (0.5, 1.45), (0.5, 1.0), arrowprops=dict(sipka, color="C0"))
    ax.annotate("", (0.5, -0.45), (0.5, 0.0), arrowprops=dict(sipka, color="C0"))
    # smyková napětí
    ax.annotate("", (1.08, 0.85), (1.08, 0.15), arrowprops=dict(sipka, color="C2"))
    ax.annotate("", (-0.08, 0.15), (-0.08, 0.85), arrowprops=dict(sipka, color="C2"))
    ax.annotate("", (0.85, 1.08), (0.15, 1.08), arrowprops=dict(sipka, color="C2"))
    ax.annotate("", (0.15, -0.08), (0.85, -0.08), arrowprops=dict(sipka, color="C2"))
    ax.text(1.47, 0.53, r"$\sigma_x(x+\Delta x,y)$", color="C3")
    ax.text(-0.47, 0.53, r"$\sigma_x(x,y)$", color="C3", ha="right")
    ax.text(0.53, 1.47, r"$\sigma_y(x,y+\Delta y)$", color="C0")
    ax.text(0.53, -0.55, r"$\sigma_y(x,y)$", color="C0")
    ax.text(1.12, 0.25, r"$\tau_{xy}$", color="C2")
    ax.text(0.2, 1.13, r"$\tau_{xy}$", color="C2")
    ax.text(0.5, 0.5, r"$\vec f\,\Delta x\Delta y$", ha="center", va="center")
    ax.text(0.5, 0.06, r"$\Delta x$", ha="center", fontsize=8)
    ax.text(0.06, 0.75, r"$\Delta y$", fontsize=8)
    ax.set_xlim(-1.3, 2.4)
    ax.set_ylim(-0.7, 1.7)
    ax.set_aspect("equal")
    ax.axis("off")
    uloz(fig, "obr_element.png")


# ----------------------------------------------------------------------
# Hookův zákon pro rovinnou napjatost: izotropní a ortotropní materiál
# ----------------------------------------------------------------------

# smrk, rovina podélný (L) - radiální (R) směr
E_R, G_LR, NU_LR = 0.8e9, 0.6e9, 0.4
NU_ISO = 0.3


def D_iso(E, nu):
    return E / (1 - nu**2) * np.array([[1, nu, 0], [nu, 1, 0], [0, 0, (1 - nu) / 2]])


def T_eps(alfa):
    """Transformace (eps_x, eps_y, gamma_xy) do os pootočených o úhel alfa."""
    c, s = np.cos(alfa), np.sin(alfa)
    return np.array([[c * c, s * s, c * s],
                     [s * s, c * c, -c * s],
                     [-2 * c * s, 2 * c * s, c * c - s * s]])


def D_orto(alfa=0.0, EL=E_L, ER=E_R, GLR=G_LR, nuLR=NU_LR):
    """Matice tuhosti dřeva, vlákna svírají s osou x úhel alfa."""
    S = np.array([[1 / EL, -nuLR / EL, 0],
                  [-nuLR / EL, 1 / ER, 0],
                  [0, 0, 1 / GLR]])                  # matice poddajnosti
    T = T_eps(alfa)
    return T.T @ np.linalg.inv(S) @ T


def kontrola_D():
    assert np.allclose(T_eps(0), np.eye(3))
    for D in (D_iso(E_L, NU_ISO), D_orto(), D_orto(np.radians(30))):
        assert np.allclose(D, D.T)
        assert np.all(np.linalg.eigvalsh(D) > 0)
    # otočení o 90 stupňů prohodí směry L a R
    assert np.isclose(D_orto(np.pi / 2)[1, 1], D_orto()[0, 0])
    print("\nMatice D pro smrk v GPa:\n", np.round(D_orto() / 1e9, 3))
    print("Matice D, vlákna 30° v GPa:\n", np.round(D_orto(np.radians(30)) / 1e9, 3))
    # modul pružnosti ve směru osy x: převrácená hodnota prvku S_11 matice poddajnosti
    Ex = {al: 1 / np.linalg.inv(D_orto(np.radians(al)))[0, 0] for al in (0, 5.71, 30)}
    print("Modul pružnosti ve směru x v GPa: " + ", ".join(f"{al}°: {e / 1e9:.2f}" for al, e in Ex.items()))
    assert np.isclose(Ex[0], E_L)


# ----------------------------------------------------------------------
# MKP: prostě podepřený nosník, síla uprostřed, lineární trojúhelníky
# ----------------------------------------------------------------------

B_NOS, H_NOS = 0.10, 0.20       # tloušťka (šířka průřezu) a výška v m
F_NOS = 5e3                     # síla uprostřed rozpětí v N
I_NOS = B_NOS * H_NOS**3 / 12
A_NOS = B_NOS * H_NOS


def sit(L, nx, ny, h=H_NOS):
    """Uzly a trojúhelníky; uzly číslujeme po sloupcích (úzký pás matice)."""
    xs, ys = np.meshgrid(np.linspace(0, L, nx + 1), np.linspace(-h / 2, h / 2, ny + 1), indexing="ij")
    uzly = np.column_stack([xs.ravel(), ys.ravel()])
    c = lambda i, j: i * (ny + 1) + j
    troj = []
    for i in range(nx):
        for j in range(ny):
            troj += [[c(i, j), c(i + 1, j), c(i + 1, j + 1)], [c(i, j), c(i + 1, j + 1), c(i, j + 1)]]
    return uzly, np.array(troj)


def B_matice(p):
    """Matice derivací pro lineární trojúhelník; vrací B (3x6) a plochu."""
    (x1, y1), (x2, y2), (x3, y3) = p
    A2 = (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)
    b = np.array([y2 - y3, y3 - y1, y1 - y2]) / A2
    c = np.array([x3 - x2, x1 - x3, x2 - x1]) / A2
    Bm = np.zeros((3, 6))
    Bm[0, 0::2] = b
    Bm[1, 1::2] = c
    Bm[2, 0::2] = c
    Bm[2, 1::2] = b
    return Bm, A2 / 2


def res_mkp(uzly, troj, D, f, pevne, tloustka=B_NOS):
    """Sestaví a vyřeší K u = f s nulovými posuny v indexech pevne.

    Vrací posuny u a deformace (eps_x, eps_y, gamma_xy) v trojúhelnících.
    """
    N = 2 * len(uzly)
    K = np.zeros((N, N))
    idx_t = [np.ravel(np.column_stack([2 * t, 2 * t + 1])) for t in troj]
    Bs = [B_matice(uzly[t]) for t in troj]
    for idx, (Bm, A) in zip(idx_t, Bs):
        K[np.ix_(idx, idx)] += tloustka * A * Bm.T @ D @ Bm
    volne = np.setdiff1d(np.arange(N), pevne)
    u = np.zeros(N)
    u[volne] = np.linalg.solve(K[np.ix_(volne, volne)], f[volne])
    eps = np.array([Bm @ u[idx] for idx, (Bm, A) in zip(idx_t, Bs)])
    return u, eps


def res_nosnik(L, nx, ny, D):
    """Posuny, průhyb uprostřed a napětí (sigma_x, sigma_y, tau_xy) v trojúhelnících.

    Podpory: na obou koncích je nulový svislý posun, vodorovný posun je
    zachycen jen v jednom bodě (střed levého konce). Síla F působí
    uprostřed rozpětí rovnoměrně rozložená do uzlů po výšce průřezu.
    """
    assert nx % 2 == 0
    uzly, troj = sit(L, nx, ny)
    f = np.zeros(2 * len(uzly))
    stred = np.where(np.isclose(uzly[:, 0], L / 2))[0]
    f[2 * stred + 1] = -F_NOS / len(stred)
    konce = np.where(np.isclose(uzly[:, 0], 0) | np.isclose(uzly[:, 0], L))[0]
    bod = np.where(np.isclose(uzly[:, 0], 0) & np.isclose(uzly[:, 1], 0))[0]
    pevne = np.concatenate([2 * konce + 1, 2 * bod])
    u, eps = res_mkp(uzly, troj, D, f, pevne)
    return uzly, troj, u, -u[2 * stred + 1].mean(), eps @ D.T


def w_teorie(L, E, G, smyk=True):
    """Průhyb uprostřed: ohyb (Bernoulli) + vliv smyku (Timošenko, kappa = 5/6)."""
    w = F_NOS * L**3 / (48 * E * I_NOS)
    if smyk:
        w += F_NOS * L / (4 * 5 / 6 * G * A_NOS)
    return w


VARIANTY = [
    ("izotropní, E = 10 GPa, ν = 0,3", D_iso(E_L, NU_ISO), E_L / (2 * (1 + NU_ISO))),
    ("smrk, vlákna podél osy", D_orto(), G_LR),
    ("smrk, vlákna skloněná o 30°", D_orto(np.radians(30)), None),
]

ROZPETI = [(4.0, 200, 10), (1.0, 100, 20)]      # (L, nx, ny), prvky 2 x 2 cm a 1 x 1 cm


def tabulka_nosnik():
    print("\nNosník 10 x 20 cm, F = 5 kN uprostřed. Průhyb uprostřed v mm")
    print("  rozpětí | materiál | MKP | Bernoulli | Timošenko | MKP/Timošenko")
    vysl = {}
    for L, nx, ny in ROZPETI:
        for nazev, D, G in VARIANTY:
            *_, w, _ = res_nosnik(L, nx, ny, D)
            vysl[L, nazev] = w
            if G is None:
                print(f"  {L:.0f} m | {nazev} | {1000 * w:.3f} | - | - | -")
                continue
            wb, wt = w_teorie(L, E_L, G, False), w_teorie(L, E_L, G)
            print(f"  {L:.0f} m | {nazev} | {1000 * w:.3f} | {1000 * wb:.3f} | {1000 * wt:.3f} | {w / wt:.3f}")
            assert abs(w / wt - 1) < 0.08, "MKP se má blížit Timošenkově teorii"
    for L, *_ in ROZPETI:
        w_iso, w_orto, w_30 = (vysl[L, v[0]] for v in VARIANTY)
        assert w_iso < w_orto < w_30
    return vysl


def obr_nosnik():
    L, nx, ny = 1.0, 50, 10
    fig, ax = plt.subplots(3, 1, figsize=(9, 6.5))
    w_max = max(res_nosnik(L, nx, ny, D)[3] for _, D, _ in VARIANTY)
    meritko = 0.08 / w_max
    smax = 4.0                                       # MPa, společná barevná škála
    for a, (nazev, D, _) in zip(ax, VARIANTY):
        uzly, troj, u, w, sigma = res_nosnik(L, nx, ny, D)
        def_uzly = uzly + meritko * u.reshape(-1, 2)
        a.add_collection(PolyCollection(uzly[troj], facecolor="none", edgecolor="0.8", lw=0.4))
        pc = PolyCollection(def_uzly[troj], array=sigma[:, 0] / 1e6, cmap="coolwarm", edgecolor="k", lw=0.15)
        pc.set_clim(-smax, smax)
        a.add_collection(pc)
        a.set_xlim(-0.02, L + 0.02)
        a.set_ylim(-0.2, 0.12)
        a.set_aspect("equal")
        a.set_title(f"{nazev}: průhyb {1000 * w:.2f} mm".replace(".", ","))
        a.axis("off")
    fig.colorbar(pc, ax=ax, label=r"$\sigma_x$ / MPa", shrink=0.7)
    fig.suptitle(f"nosník rozpětí 1 m, síla 5 kN uprostřed, deformace zvětšena {meritko:.0f}×")
    uloz(fig, "obr_nosnik.png")


def obr_pruhyby(vysl):
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.4))
    a = ax[0]
    sirka = 0.25
    for k, (L, *_) in enumerate(ROZPETI):
        wb = w_teorie(L, E_L, 0, False)
        hodnoty = [vysl[L, v[0]] / wb for v in VARIANTY]
        for i, h in enumerate(hodnoty):
            a.bar(k + (i - 1) * sirka, h, sirka, color=f"C{i}", label=VARIANTY[i][0] if k == 0 else None)
    a.axhline(1, color="k", ls="--", lw=1)
    a.set_xticks([0, 1], [f"rozpětí {L:.0f} m" for L, *_ in ROZPETI])
    a.set(ylabel="průhyb / průhyb podle Bernoulliho", ylim=(0, 6.5))
    a.legend(fontsize=7, loc="upper left")
    a.grid(alpha=0.3, axis="y")
    a = ax[1]
    uhly = np.arange(0, 91, 15)
    L, nx, ny = 1.0, 50, 10
    w = [res_nosnik(L, nx, ny, D_orto(np.radians(al)))[3] for al in uhly]
    print("\nKrátký nosník (síť 50 x 10), průhyb v mm podle sklonu vláken:")
    print("  " + ", ".join(f"{al}°: {1000 * x:.2f}" for al, x in zip(uhly, w)))
    a.plot(uhly, 1000 * np.array(w), "o-")
    a.set(xlabel="sklon vláken vůči ose nosníku / °", ylabel="průhyb uprostřed / mm",
          title="nosník rozpětí 1 m", xticks=uhly)
    a.grid(alpha=0.3)
    fig.tight_layout()
    uloz(fig, "obr_pruhyby.png")


# ----------------------------------------------------------------------
# MKP: tah a tlak prutu, posunutí versus deformace
# (obrázky do přednášky o derivaci, ukládají se do ../derivace_I)
# ----------------------------------------------------------------------

SLOZKA_DER = os.path.join("..", "derivace_I")


def res_prut(L, h, F, nx, ny, zuzeni=0.0):
    """Smrkový prut L x h x h (vlákna podél osy x) namáhaný osovou silou.

    Konec x = 0 je uchycen (nulový posun ve směru osy, příčně se může
    volně stahovat), na konec x = L působí síla F (kladná = tah)
    rovnoměrně rozložená po výšce průřezu. Je-li zuzeni > 0, výška
    průřezu se uprostřed plynule zmenší na (1 - zuzeni) h.
    Vrací uzly, trojúhelníky, posuny uzlů (n x 2) a deformace v trojúhelnících.
    """
    uzly, troj = sit(L, nx, ny, h)
    uzly[:, 1] *= 1 - zuzeni * np.exp(-((uzly[:, 0] - L / 2) / (0.1 * L)) ** 2)
    vlevo = np.where(np.isclose(uzly[:, 0], 0))[0]
    vpravo = np.where(np.isclose(uzly[:, 0], L))[0]
    stred = vlevo[np.isclose(uzly[vlevo, 1], 0)]
    vahy = np.ones(ny + 1)
    vahy[[0, -1]] = 0.5                              # krajní uzly nesou polovinu
    f = np.zeros(2 * len(uzly))
    f[2 * vpravo] = F * vahy / vahy.sum()
    u, eps = res_mkp(uzly, troj, D_orto(), f, np.concatenate([2 * vlevo, 2 * stred + 1]), tloustka=h)
    return uzly, troj, u.reshape(-1, 2), eps


def kresli_sit(a, body, troj, hodnoty, clim, cmap="viridis", lw=0.1):
    pc = PolyCollection(body[troj], array=hodnoty, cmap=cmap, edgecolor="k", lw=lw)
    pc.set_clim(*clim)
    a.add_collection(pc)
    return pc


def obr_tah_sloupky():
    """Dva smrkové sloupky 10 x 10 cm, 1 m a 3 m, tlačené silou 20 kN."""
    F, h, meritko = -20e3, 0.1, 500
    fig, ax = plt.subplots(1, 2, figsize=(6.5, 4.6))
    for a, co in zip(ax, ["u", "eps"]):
        for posun, (L, nx) in zip([0.0, 0.5], [(1.0, 40), (3.0, 120)]):
            uzly, troj, u, eps = res_prut(L, h, F, nx, 4)
            assert np.allclose(eps[:, 0], F / (h * h * E_L))         # všude -2e-4
            assert np.isclose(u[:, 0].min(), F * L / (h * h * E_L))  # vrchol: -0,2 mm a -0,6 mm
            # osa prutu x je svislá: kreslíme (y, x)
            puvodni = np.column_stack([uzly[:, 1] + posun, uzly[:, 0]])
            nove = puvodni + meritko * u[:, ::-1]
            a.fill(*puvodni[[0, nx * 5, nx * 5 + 4, 4]].T, fc="none", ec="0.6", ls="--", lw=0.8)
            if co == "u":
                pc = kresli_sit(a, nove, troj, 1e3 * u[troj, 0].mean(axis=1), (-0.6, 0), lw=0.05)
            else:
                pc = kresli_sit(a, nove, troj, 1e4 * eps[:, 0], (-4, 0), cmap="magma", lw=0.05)
            a.text(posun, -0.15, f"{L:.0f} m".replace(".", ","), ha="center")
        a.set_xlim(-0.15, 0.65)
        a.set_ylim(-0.25, 3.15)
        a.set_aspect("equal")
        a.axis("off")
        if co == "u":
            fig.colorbar(pc, ax=a, label="posunutí $u$ / mm")
            a.set_title("posunutí: závisí na délce sloupku")
        else:
            fig.colorbar(pc, ax=a, label=r"deformace $\varepsilon=u'$ / $10^{-4}$")
            a.set_title("deformace: v obou sloupcích stejná")
    fig.suptitle(f"smrkové sloupky 10 × 10 cm, tlak 20 kN, posunutí zvětšena {meritko}×")
    uloz(fig, os.path.join(SLOZKA_DER, "obr_tah_sloupky.png"))


def obr_tah_zuzeni():
    """Smrkový prut se zúžením uprostřed tažený silou 20 kN."""
    L, h, F, nx, ny, zuzeni, meritko = 1.0, 0.1, 20e3, 100, 10, 0.5, 200
    uzly, troj, u, eps = res_prut(L, h, F, nx, ny, zuzeni)
    xt = uzly[troj, 0].mean(axis=1)
    # nejvíce se posune tažený konec, největší deformace je v zúžení
    assert np.isclose(uzly[u[:, 0].argmax(), 0], L)
    assert abs(xt[eps[:, 0].argmax()] - L / 2) < 0.05
    osa = np.isclose(uzly[:, 1], 0)
    x, ux = uzly[osa, 0], u[osa, 0]
    eps_osa = np.gradient(ux, x)
    # průměr deformace přes nejužší průřez odpovídá 1D teorii F / (E A); na povrchu je
    # deformace vyšší, na ose nižší (soustředění napětí v zúžení)
    eps_1d = F / (E_L * h * h * (1 - zuzeni))
    eps_stred = eps[np.abs(xt - L / 2) < L / nx / 2, 0]
    assert abs(eps_stred.mean() / eps_1d - 1) < 0.05
    print(f"\nPrut se zúžením: posunutí konce {1e3 * ux[-1]:.3f} mm, deformace v zúžení: "
          f"průměr {eps_stred.mean():.2e} (1D teorie {eps_1d:.2e}), na ose {eps_osa.max():.2e}, "
          f"na povrchu {eps_stred.max():.2e}; deformace mimo zúžení {eps_osa[0]:.2e}")

    fig = plt.figure(figsize=(9, 6.2))
    gs = fig.add_gridspec(3, 1, height_ratios=[1, 1, 1.3])
    nove = uzly + meritko * u
    for i, (hodnoty, clim, cmap, popis) in enumerate([
            (1e3 * u[troj, 0].mean(axis=1), (0, 1e3 * ux[-1]), "viridis", "posunutí $u$ / mm"),
            (1e4 * eps[:, 0], (0, 1e4 * eps[:, 0].max()), "magma", r"deformace $\varepsilon$ / $10^{-4}$")]):
        a = fig.add_subplot(gs[i])
        a.fill(*uzly[[0, nx * (ny + 1), nx * (ny + 1) + ny, ny]].T, fc="none", ec="0.6", ls="--", lw=0.8)
        pc = kresli_sit(a, nove, troj, hodnoty, clim, cmap)
        a.set_xlim(-0.02, L + 0.06)
        a.set_ylim(-0.07, 0.07)
        a.set_aspect("equal")
        a.axis("off")
        fig.colorbar(pc, ax=a, label=popis, fraction=0.03)
    a = fig.add_subplot(gs[2])
    a.plot(x, 1e3 * ux, color="C0")
    a.set(xlabel="poloha $x$ / m", ylabel="posunutí $u(x)$ / mm")
    a.tick_params(axis="y", colors="C0")
    a.yaxis.label.set_color("C0")
    a2 = a.twinx()
    a2.plot(x, 1e4 * eps_osa, color="C3")
    a2.set_ylim(0, None)
    a.set_ylim(0, None)
    a2.set_ylabel(r"deformace $\varepsilon(x)=u'(x)$ / $10^{-4}$", color="C3")
    a2.tick_params(axis="y", colors="C3")
    a.grid(alpha=0.3)
    fig.suptitle(f"smrkový prut se zúžením, tah 20 kN, posunutí zvětšena {meritko}×")
    uloz(fig, os.path.join(SLOZKA_DER, "obr_tah_zuzeni.png"))


if __name__ == "__main__":
    obr_prut()
    obr_deformace()
    obr_element()
    kontrola_D()
    vysl = tabulka_nosnik()
    obr_nosnik()
    obr_pruhyby(vysl)
    obr_tah_sloupky()
    obr_tah_zuzeni()
