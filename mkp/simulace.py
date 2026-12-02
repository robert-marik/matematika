"""Simulace k případové studii o metodě konečných prvků.

Skript vygeneruje všechny obrázky použité v textu (soubory obr_*.png
ve stejné složce) a vypíše čísla, která jsou v textu citována.

Spuštění:   python simulace.py

Potřebuje jen numpy a matplotlib. Všechny výpočty jsou obyčejné maticové
operace: sestavení matic Galerkinovy metody s po částech lineárními
funkcemi a řešení soustavy lineárních rovnic.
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
# 1D: prostě podepřený smrkový trám se spojitým zatížením
# ----------------------------------------------------------------------

L = 4.0                    # rozpětí [m]
B, H = 0.10, 0.20          # průřez [m]
E = 10e9                   # modul pružnosti smrku podél vláken [Pa]
I = B * H**3 / 12          # moment setrvačnosti průřezu [m^4]
EI = E * I
Q = 2000.0                 # spojité zatížení [N/m]


def w_presne(x):
    """Průhyb (kladný dolů) prostě podepřeného nosníku, konstantní q."""
    return Q * x * (L**3 - 2 * L * x**2 + x**3) / (24 * EI)


def M_presne(x):
    return Q * x * (L - x) / 2


def sestav_1d(n):
    """Matice K (derivace stříšek), G (součiny stříšek) a vektor zatížení f.

    K_ij = integrál phi_i' phi_j',  G_ij = integrál phi_i phi_j,  f_i = integrál q phi_i.
    Sestavují se z matic jednotlivých prvků délky h.
    """
    h = L / n
    Ke = np.array([[1, -1], [-1, 1]]) / h
    Ge = h / 6 * np.array([[2, 1], [1, 2]])
    fe = Q * h / 2 * np.array([1, 1])
    K = np.zeros((n + 1, n + 1))
    G = np.zeros((n + 1, n + 1))
    f = np.zeros(n + 1)
    for e in range(n):
        idx = slice(e, e + 2)                 # uzly e a e+1
        K[idx, idx] += Ke
        G[idx, idx] += Ge
        f[idx] += fe
    return K, G, f


def res_1d(n):
    """Moment a průhyb v uzlech a reakce v podporách.

    Krok 1: -M'' = q,     M(0) = M(L) = 0
    Krok 2: -w'' = M/EI,  w(0) = w(L) = 0
    """
    K, G, f = sestav_1d(n)
    vn = np.arange(1, n)                      # vnitřní uzly, v podporách je M = w = 0
    Kr = K[np.ix_(vn, vn)]
    m = np.zeros(n + 1)
    m[vn] = np.linalg.solve(Kr, f[vn])
    w = np.zeros(n + 1)
    w[vn] = np.linalg.solve(Kr, (G @ m)[vn] / EI)
    reakce = (K @ m - f)[[0, n]]              # vyškrtnuté rovnice: posouvající síla v podporách
    return m, w, reakce


def obr_nosnik():
    x = np.linspace(0, L, 200)
    fig, ax = plt.subplots(1, 3, figsize=(11, 2.6))
    a = ax[0]
    a.add_patch(plt.Rectangle((0, -0.1), L, 0.2, color="burlywood"))
    for xs in (0, L):
        a.add_patch(plt.Polygon([[xs, -0.1], [xs - 0.15, -0.4], [xs + 0.15, -0.4]], color="gray"))
    for xs in np.linspace(0, L, 11):
        a.annotate("", (xs, 0.1), (xs, 0.6), arrowprops=dict(arrowstyle="->", color="C3"))
    a.plot([0, L], [0.6, 0.6], color="C3")
    a.text(L / 2, 0.7, "q", color="C3", ha="center")
    a.set_xlim(-0.4, L + 0.4)
    a.set_ylim(-0.6, 1.0)
    a.set_aspect("equal")
    a.axis("off")
    a.set_title("trám 10 × 20 cm, rozpětí 4 m")
    ax[1].plot(x, 1000 * w_presne(x))
    ax[1].invert_yaxis()
    ax[1].set(title="průhyb w(x) [mm]", xlabel="x [m]")
    ax[2].plot(x, M_presne(x) / 1000, color="C1")
    ax[2].set(title="ohybový moment M(x) [kN·m]", xlabel="x [m]")
    for a in ax[1:]:
        a.grid(alpha=0.3)
    uloz(fig, "obr_nosnik.png")


def obr_strisky():
    n = 4
    uzly = np.linspace(0, L, n + 1)
    fig, ax = plt.subplots(1, 2, figsize=(10, 2.6))
    for i in range(n + 1):
        y = np.zeros(n + 1)
        y[i] = 1
        ax[0].plot(uzly, y, lw=2 if i == 2 else 1, color="C0" if i == 2 else "0.6")
    ax[0].text(uzly[2], 1.05, r"$\varphi_2$", ha="center", color="C0")
    ax[0].set(title="bázové funkce (stříšky)", xlabel="x [m]", ylim=(-0.1, 1.25), xticks=uzly)
    x = np.linspace(0, L, 200)
    ax[1].plot(x, M_presne(x) / 1000, "k", lw=3, alpha=0.3, label="M(x)")
    m = M_presne(uzly)
    for i in range(1, n):
        y = np.zeros(n + 1)
        y[i] = m[i] / 1000
        ax[1].plot(uzly, y, ":", color="0.5")
    ax[1].plot(uzly, m / 1000, "o-", color="C1", label=r"$\sum m_j\varphi_j(x)$")
    ax[1].set(title="po částech lineární funkce jako součet stříšek", xlabel="x [m]", xticks=uzly)
    ax[1].legend(fontsize=8)
    for a in ax:
        a.grid(alpha=0.3)
    uloz(fig, "obr_strisky.png")


def obr_reseni():
    x = np.linspace(0, L, 200)
    fig, ax = plt.subplots(1, 2, figsize=(10, 3))
    ax[0].plot(x, M_presne(x) / 1000, "k", lw=3, alpha=0.3, label="přesné řešení")
    ax[1].plot(x, 1000 * w_presne(x), "k", lw=3, alpha=0.3, label="přesné řešení")
    for n in (2, 4, 8):
        m, w, _ = res_1d(n)
        uzly = np.linspace(0, L, n + 1)
        ax[0].plot(uzly, m / 1000, "o-", ms=3, label=f"{n} prvky" if n < 5 else f"{n} prvků")
        ax[1].plot(uzly, 1000 * w, "o-", ms=3, label=f"{n} prvky" if n < 5 else f"{n} prvků")
    ax[0].set(title="ohybový moment [kN·m]", xlabel="x [m]")
    ax[1].invert_yaxis()
    ax[1].set(title="průhyb [mm]", xlabel="x [m]")
    for a in ax:
        a.legend(fontsize=8)
        a.grid(alpha=0.3)
    uloz(fig, "obr_reseni.png")


def tabulka_1d():
    print("\n1D: prvky | chyba M v uzlech | průhyb uprostřed [mm] | chyba průhybu [%]")
    for n in (2, 4, 8, 16, 32):
        m, w, R = res_1d(n)
        uzly = np.linspace(0, L, n + 1)
        chyba_M = np.max(np.abs(m - M_presne(uzly)))
        chyba_w = np.max(np.abs(w - w_presne(uzly))) / w_presne(L / 2)
        print(f"  {n:3d} | {chyba_M:.1e} | {1000 * w[n // 2]:.3f} | {100 * chyba_w:.2f} %")
        assert chyba_M < 1e-8, "moment v uzlech má vyjít přesně"
        assert np.allclose(R, -Q * L / 2), "každá podpora nese polovinu zatížení"
    assert chyba_w < 1e-3


# ----------------------------------------------------------------------
# 2D: konzola jako stěna z trojúhelníkových prvků (rovinná napjatost)
# ----------------------------------------------------------------------

L2, H2, B2 = 2.0, 0.20, 0.10   # délka, výška, tloušťka stěny [m]
NU = 0.3                       # Poissonovo číslo
F2 = 1000.0                    # síla na volném konci [N]
D2 = E / (1 - NU**2) * np.array([[1, NU, 0], [NU, 1, 0], [0, 0, (1 - NU) / 2]])


def sit(nx, ny):
    """Uzly a trojúhelníky; uzly číslujeme po sloupcích (úzký pás matice)."""
    xs, ys = np.meshgrid(np.linspace(0, L2, nx + 1), np.linspace(-H2 / 2, H2 / 2, ny + 1), indexing="ij")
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


def res_2d(nx, ny):
    uzly, troj = sit(nx, ny)
    N = 2 * len(uzly)
    K = np.zeros((N, N))
    for t in troj:
        Bm, A = B_matice(uzly[t])
        idx = np.ravel(np.column_stack([2 * t, 2 * t + 1]))
        K[np.ix_(idx, idx)] += B2 * A * Bm.T @ D2 @ Bm
    f = np.zeros(N)
    konec = np.where(np.isclose(uzly[:, 0], L2))[0]
    f[2 * konec + 1] = -F2 / len(konec)            # síla dolů rozložená do uzlů na konci
    vetknuti = np.where(np.isclose(uzly[:, 0], 0))[0]
    pevne = np.concatenate([2 * vetknuti, 2 * vetknuti + 1])
    volne = np.setdiff1d(np.arange(N), pevne)
    u = np.zeros(N)
    u[volne] = np.linalg.solve(K[np.ix_(volne, volne)], f[volne])
    sigma = np.array([(D2 @ B_matice(uzly[t])[0] @ u[np.ravel(np.column_stack([2 * t, 2 * t + 1]))])[0]
                      for t in troj])
    return uzly, troj, u, K, -u[2 * konec + 1].mean(), sigma


W_NOSNIK_2D = F2 * L2**3 / (3 * E * B2 * H2**3 / 12)


def obr_2d():
    print(f"\n2D: průhyb konce podle teorie nosníku {1000 * W_NOSNIK_2D:.3f} mm")
    print("  síť | neznámých | průhyb [mm] | podíl")
    sit_list = [(10, 1), (20, 2), (40, 4), (80, 8), (120, 12)]
    vysl = []
    for nx, ny in sit_list:
        uzly, troj, u, K, w, sigma = res_2d(nx, ny)
        n_nezn = 2 * len(uzly) - 2 * (ny + 1)
        vysl.append((n_nezn, w))
        print(f"  {nx}x{ny} | {n_nezn:5d} | {1000 * w:.3f} | {w / W_NOSNIK_2D:.3f}")
    assert abs(vysl[-1][1] / W_NOSNIK_2D - 1) < 0.1

    uzly, troj, u, K, w, sigma = res_2d(40, 4)
    meritko = 0.15 / w
    def_uzly = uzly + meritko * u.reshape(-1, 2)
    fig, ax = plt.subplots(2, 1, figsize=(10, 4.2), gridspec_kw={"height_ratios": [1.3, 1]})
    a = ax[0]
    a.add_collection(PolyCollection(uzly[troj], facecolor="none", edgecolor="0.8", lw=0.5))
    pc = PolyCollection(def_uzly[troj], array=sigma / 1e6, cmap="coolwarm", edgecolor="k", lw=0.3)
    pc.set_clim(-np.abs(sigma).max() / 1e6, np.abs(sigma).max() / 1e6)
    a.add_collection(pc)
    fig.colorbar(pc, ax=a, label=r"$\sigma_x$ [MPa]")
    a.set_xlim(-0.05, L2 + 0.05)
    a.set_ylim(-0.35, 0.15)
    a.set_aspect("equal")
    a.set_title(f"síť 40 × 4 × 2 trojúhelníky, deformace zvětšena {meritko:.0f}×")
    a = ax[1]
    n_n, ww = np.array(vysl).T
    a.semilogx(n_n, 1000 * ww, "o-", label="MKP, trojúhelníky")
    a.axhline(1000 * W_NOSNIK_2D, color="k", ls="--", label="teorie nosníku")
    a.set(xlabel="počet neznámých", ylabel="průhyb konce [mm]", ylim=(0, 4.5))
    a.legend(fontsize=8)
    a.grid(alpha=0.3)
    fig.tight_layout()
    uloz(fig, "obr_2d.png")


def obr_matice():
    K1, _, _ = sestav_1d(10)
    _, _, _, K2, _, _ = res_2d(20, 2)
    print(f"\nHodnost K (10 prvků, bez okrajových podmínek): "
          f"{np.linalg.matrix_rank(K1)} z {K1.shape[0]}")
    print(f"Matice 2D (síť 20x2): {K2.shape[0]}x{K2.shape[0]}, "
          f"nenulových {100 * np.count_nonzero(K2) / K2.size:.1f} %")
    fig, ax = plt.subplots(1, 2, figsize=(8, 3.8))
    ax[0].spy(K1, markersize=6)
    ax[0].set_title(f"nosník, 10 prvků ({K1.shape[0]}×{K1.shape[0]})")
    ax[1].spy(K2, markersize=1)
    ax[1].set_title(f"stěna, 80 trojúhelníků ({K2.shape[0]}×{K2.shape[0]})")
    uloz(fig, "obr_matice.png")


if __name__ == "__main__":
    print(f"EI = {EI:.4g} N m^2, max průhyb {1000 * w_presne(L / 2):.2f} mm, "
          f"max moment {M_presne(L / 2) / 1000:.1f} kN m")
    m, w, R = res_1d(2)
    print(f"2 prvky: M(L/2) = {m[1]:.1f} N m, w(L/2) = {1000 * w[1]:.3f} mm, reakce {R} N")
    obr_nosnik()
    obr_strisky()
    obr_reseni()
    tabulka_1d()
    obr_matice()
    obr_2d()
