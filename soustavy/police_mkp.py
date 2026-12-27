# Police jako stena v rovinne napjatosti, linearni trojuhelniky. Spousti se v adresari soustavy
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve

L, b, h, E, nu, q = 800., 250., 18., 2500., 0.3, 0.3      # mm, MPa, N/mm
D = E/(1 - nu**2)*np.array([[1, nu, 0], [nu, 1, 0], [0, 0, (1 - nu)/2]])

def police(nx, ny, podpora="prosta"):
    """nx x ny obdelniku, kazdy rozdeleny na dva trojuhelniky"""
    X, Y = np.meshgrid(np.linspace(0, L, nx + 1), np.linspace(0, h, ny + 1), indexing="ij")
    uzly = np.column_stack([X.ravel(), Y.ravel()])
    c = lambda i, j: i*(ny + 1) + j
    troj = []
    for i in range(nx):
        for j in range(ny):
            a, B_, C, d = c(i, j), c(i+1, j), c(i+1, j+1), c(i, j+1)
            # smer uhlopricky je v leve a prave polovine zrcadlove obraceny
            troj += [[a, B_, C], [a, C, d]] if i < nx/2 else [[a, B_, d], [B_, C, d]]
    troj = np.array(troj)
    r, s, v, mat = [], [], [], []
    for t in troj:
        (x1, y1), (x2, y2), (x3, y3) = uzly[t]
        A2 = (x2 - x1)*(y3 - y1) - (x3 - x1)*(y2 - y1)
        bb = np.array([y2 - y3, y3 - y1, y1 - y2])/A2
        cc = np.array([x3 - x2, x1 - x3, x2 - x1])/A2
        B = np.zeros((3, 6))
        B[0, 0::2], B[1, 1::2], B[2, 0::2], B[2, 1::2] = bb, cc, cc, bb
        idx = np.ravel(np.column_stack([2*t, 2*t + 1]))
        I, J = np.meshgrid(idx, idx, indexing="ij")
        r.append(I.ravel()); s.append(J.ravel()); v.append((b*A2/2*B.T @ D @ B).ravel())
        mat.append((B, idx))
    n = 2*len(uzly)
    K = coo_matrix((np.concatenate(v), (np.concatenate(r), np.concatenate(s))), shape=(n, n)).tocsr()
    f = np.zeros(n)
    for i in range(nx):                                    # zatizeni na horni hrane
        for k in (i, i + 1):
            f[2*c(k, ny) + 1] -= q*L/nx/2
    stred = c(nx//2, ny//2)
    if podpora == "prosta":                                # svisle oba konce, vodorovne jediny uzel
        pevne = [2*c(0, 0) + 1, 2*c(nx, 0) + 1, 2*c(0, 0)]
    elif podpora == "bez posuvu":                          # spodni hrany obou koncu drzi i vodorovne
        pevne = [2*c(0, 0) + 1, 2*c(nx, 0) + 1, 2*c(0, 0), 2*c(nx, 0)]
    else:                                                  # vetknuti obou celnich ploch
        pevne = [2*c(i, j) + k for i in (0, nx) for j in range(ny + 1) for k in (0, 1)]
    volne = np.setdiff1d(np.arange(n), pevne)
    u = np.zeros(n)
    u[volne] = spsolve(K[volne][:, volne], f[volne])
    sigma = np.array([D @ B @ u[idx] for B, idx in mat])
    return uzly, troj, u, sigma, -u[2*stred + 1]

if __name__ == "__main__":
    I = b*h**3/12
    w0 = 5*q*L**4/(384*E*I)
    print("rucne", w0, " vetknuta", q*L**4/(384*E*I), " sigma", q*L**2/8/(b*h**2/6))
    for nx, ny in [(20, 1), (40, 2), (80, 4), (160, 8), (320, 16), (640, 32)]:
        uz, tr, u, sg, w = police(nx, ny)
        print(nx, ny, "trojuhelniku", len(tr), "neznamych", len(u) - 3, "w=%.3f" % w,
              "%.1f %%" % (100*(w/w0 - 1)), "sigma max %.3f" % sg[:, 0].max())
    for p in ("bez posuvu", "vetknuta"):
        for m in ((160, 8), (320, 16)): print(p, m, police(*m, p)[-1])
    import matplotlib.pyplot as plt
    from matplotlib.tri import Triangulation
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(7, 5.4), layout="constrained", height_ratios=[1, 1.5])
    uz, tr, u, sg, w = police(160, 8)
    zv = 15                                                # zvetseni deformace
    p = uz + zv*u.reshape(-1, 2)
    m = a1.tripcolor(Triangulation(p[:, 0], p[:, 1], tr), sg[:, 0], cmap="coolwarm", vmin=-1.8, vmax=1.8)
    a1.plot([0, L, L, 0, 0], [0, 0, h, h, 0], color="gray", lw=0.8)
    a1.set(xlabel="mm", ylabel="mm", title="napětí ve směru délky, průhyb 15× zvětšený")
    fig.colorbar(m, ax=a1, label="MPa", ticks=[-1.5, 0, 1.5]).ax.set_yticklabels(["−1,5", "0", "1,5"])
    vr = [1, 2, 4, 8, 16, 32]
    a2.plot(range(6), [police(20*k, k)[-1] for k in vr], "o-", color="C0", label="metoda konečných prvků")
    a2.axhline(w0, color="C3", ls="--", label="ruční výpočet 5,27 mm")
    a2.set_xticks(range(6), vr)
    a2.set(xlabel="počet vrstev prvků přes tloušťku desky", ylabel="průhyb (mm)", ylim=(0, 6))
    a2.legend(loc="lower right")
    fig.savefig("police_mkp.png", dpi=160)
