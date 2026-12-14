# Rysunki do notatek rozdzialu 08 -> _work/notatki_src/img/08-*.png
import os, struct
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch
plt.rcParams["font.family"] = "DejaVu Sans"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "notatki_src", "img")
OUT = os.path.abspath(OUT)
C_S, C_E, C_M = "#cdeffd", "#b9efb4", "#fbc4c4"
E_S, E_E, E_M = "#2b8fc9", "#2f9e44", "#d6336c"


def bits_of(x):
    v = struct.unpack('>I', struct.pack('>f', x))[0]
    return format(v, '032b')


def ieee(x=0.15625, name="08-ieee754.png"):
    b = bits_of(x)
    fig, ax = plt.subplots(figsize=(13, 4.6), dpi=130)
    ax.set_xlim(-0.5, 33.5); ax.set_ylim(-3.9, 3.2); ax.axis("off")
    for i, ch in enumerate(b):
        fc = C_S if i == 0 else (C_E if i <= 8 else C_M)
        ax.add_patch(Rectangle((i, 0), 1, 1, fc=fc, ec="#555", lw=0.8))
        ax.text(i + 0.5, 0.5, ch, ha="center", va="center", fontsize=15, family="DejaVu Sans Mono", weight="bold")
    # granice pol
    ax.plot([1, 1], [-0.1, 1.1], color="k", lw=3); ax.plot([9, 9], [-0.1, 1.1], color="k", lw=3)
    # opisy pol
    ax.annotate("", xy=(0.05, 1.35), xytext=(0.95, 1.35), arrowprops=dict(arrowstyle="-", color=E_S, lw=2))
    ax.text(0.5, 1.55, "znak s\n1 bit", ha="center", va="bottom", fontsize=12, color=E_S, weight="bold")
    ax.plot([1.05, 8.95], [1.35, 1.35], color=E_E, lw=3)
    ax.text(5, 1.55, "cecha: e + 127\n8 bitów", ha="center", va="bottom", fontsize=12, color=E_E, weight="bold")
    ax.plot([9.05, 31.95], [1.35, 1.35], color=E_M, lw=3)
    ax.text(20.5, 1.55, "mantysa bez ukrytej jedynki (to, co po „1,”)\n23 bity", ha="center", va="bottom",
            fontsize=12, color=E_M, weight="bold")
    ax.text(0.5, 2.75, "bit 31", ha="center", fontsize=9, color="#666")
    ax.text(31.5, 2.75, "bit 0", ha="center", fontsize=9, color="#666")
    # czworki bitow -> cyfry hex
    h = struct.pack('>f', x).hex().upper()
    for k in range(8):
        x0 = 4 * k
        ax.plot([x0 + 0.1, x0 + 3.9], [-0.25, -0.25], color="#7048e8", lw=2)
        ax.text(x0 + 2, -0.75, h[k], ha="center", va="center", fontsize=20, color="#7048e8", weight="bold")
    # bajty
    names = ["y[3]", "y[2]", "y[1]", "y[0]"]
    for k in range(4):
        x0 = 8 * k
        ax.plot([x0 + 0.15, x0 + 7.85], [-1.35, -1.35], color="#e8590c", lw=3)
        val = struct.pack('>f', x)[k]
        ax.text(x0 + 4, -1.85, f"bajt {names[k]} = {val:x}", ha="center", va="center", fontsize=14,
                color="#e8590c", weight="bold")
    ax.text(16, -2.75, f"{x} = 1.01₂ · 2⁻³    →    s = 0,   cecha = 127 + (−3) = 124 = 01111100₂,"
            "   mantysa = 01000…0", ha="center", fontsize=13)
    ax.text(16, -3.5, "najstarszy bajt (y[3]) jest po lewej; printf(y[0], y[1], y[2], y[3]) wypisze: 0,0,20,3e",
            ha="center", fontsize=13, color="#333")
    fig.savefig(os.path.join(OUT, name), bbox_inches="tight", facecolor="white")
    plt.close(fig)


def union_fig(name="08-union.png"):
    fig, ax = plt.subplots(figsize=(11, 4.4), dpi=130)
    ax.set_xlim(0, 11); ax.set_ylim(-1.2, 3.6); ax.axis("off")
    vals = ["00", "00", "20", "3e"]
    for i in range(4):
        x0 = 1 + 2.2 * i
        ax.add_patch(Rectangle((x0, 0.6), 2.0, 1.0, fc="#fff3bf", ec="#555", lw=1.2))
        ax.text(x0 + 1.0, 1.1, vals[i], ha="center", va="center", fontsize=22, family="DejaVu Sans Mono", weight="bold")
        ax.text(x0 + 1.0, 0.3, f"y[{i}]", ha="center", va="center", fontsize=15, color="#e8590c", weight="bold")
        ax.text(x0 + 1.0, 1.85, "adres a" + ("" if i == 0 else f"+{i}"), ha="center", fontsize=11, color="#666")
    ax.plot([1.0, 9.6], [2.35, 2.35], color="#1971c2", lw=3)
    ax.text(5.3, 2.55, "z.x  (float, te same 4 bajty)", ha="center", fontsize=15, color="#1971c2", weight="bold")
    ax.text(0.95, 3.25, "rosnące adresy  →", fontsize=12, color="#666")
    arr = FancyArrowPatch((9.6, -0.25), (1.0, -0.25), arrowstyle="-|>", mutation_scale=22, color="#2f9e44", lw=2.5)
    ax.add_patch(arr)
    ax.text(5.3, -0.75, "liczbę czytamy od y[3] do y[0]:   3E 20 00 00  =  0.15625",
            ha="center", fontsize=15, color="#2f9e44", weight="bold")
    ax.text(9.85, 1.1, "← najstarszy\n    bajt", fontsize=11, color="#333", va="center")
    fig.savefig(os.path.join(OUT, name), bbox_inches="tight", facecolor="white")
    plt.close(fig)


def zakres(name="08-zakres.png"):
    fig, ax = plt.subplots(figsize=(12, 3.4), dpi=130)
    ax.set_xlim(0, 12); ax.set_ylim(-1.6, 2.2); ax.axis("off")
    segs = [(0.3, 2.6, "#ffc9c9", "wynik = 0\n(niedomiar)"),
            (2.6, 4.4, "#ffe8cc", "liczby\nsubnormalne"),
            (4.4, 9.6, "#d3f9d8", "zwykłe liczby double"),
            (9.6, 11.7, "#ffc9c9", "wynik = inf\n(nadmiar)")]
    for a, b, c, t in segs:
        ax.add_patch(Rectangle((a, 0), b - a, 0.8, fc=c, ec="#555"))
        ax.text((a + b) / 2, 0.4, t, ha="center", va="center", fontsize=12, weight="bold")
    for xx, lab in [(2.6, "≈ 4.9·10⁻³²⁴"), (4.4, "≈ 2.2·10⁻³⁰⁸"), (7.0, "1"), (9.6, "≈ 1.8·10³⁰⁸")]:
        ax.plot([xx, xx], [-0.15, 0.95], color="k", lw=2)
        ax.text(xx, -0.45, lab, ha="center", fontsize=13)
    ax.text(0.3, 1.3, "|x| (skala logarytmiczna, tylko schemat)  →", fontsize=12, color="#555")
    ax.text(6, -1.3, "float: zwykłe od ≈1.2·10⁻³⁸ do ≈3.4·10³⁸, subnormalne do ≈1.4·10⁻⁴⁵", ha="center",
            fontsize=12, color="#333")
    fig.savefig(os.path.join(OUT, name), bbox_inches="tight", facecolor="white")
    plt.close(fig)


def newton(name="08-newton.png"):
    import numpy as np
    a = 2.0
    fig, ax = plt.subplots(figsize=(9, 5), dpi=130)
    xs = np.linspace(0.9, 2.3, 300)
    ax.plot(xs, xs ** 2 - a, color="#1971c2", lw=2.5, label="f(x) = x² − 2")
    ax.axhline(0, color="k", lw=1)
    xk = 2.0
    cols = ["#e8590c", "#2f9e44"]
    for it in range(2):
        fx = xk ** 2 - a
        xn = 0.5 * (xk + a / xk)
        tx = np.linspace(xn - 0.08, xk + 0.1, 50)
        ax.plot(tx, fx + 2 * xk * (tx - xk), color=cols[it], lw=1.8, ls="--",
                label=f"styczna w x{it + 1} = {xk:.4g}")
        ax.plot([xk, xk], [0, fx], color=cols[it], lw=1, ls=":")
        ax.plot(xk, fx, "o", color=cols[it])
        ax.plot(xn, 0, "o", color=cols[it], ms=8)
        xk = xn
    ax.text(2.0, -0.25, "x1 = 2", ha="center", va="top", fontsize=12)
    ax.text(1.53, -0.12, "x2 = 1.5", ha="left", va="top", fontsize=12, color=cols[0])
    ax.annotate("x3 ≈ 1.4167", (1.4167, 0), xytext=(1.05, 0.9), fontsize=12, color=cols[1],
                arrowprops=dict(arrowstyle="->", color=cols[1]))
    ax.annotate("√2 ≈ 1.41421", (2 ** 0.5, 0), xytext=(1.0, -0.8), fontsize=12,
                arrowprops=dict(arrowstyle="->"))
    ax.set_xlim(0.9, 2.3); ax.set_ylim(-1.2, 2.8)
    ax.legend(loc="upper left", fontsize=11)
    ax.grid(alpha=0.3)
    ax.set_title("Metoda Newtona: styczna w punkcie xₖ przecina oś OX w xₖ₊₁", fontsize=13)
    fig.savefig(os.path.join(OUT, name), bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    ieee(); union_fig(); zakres(); newton()
    print("OK", OUT)
