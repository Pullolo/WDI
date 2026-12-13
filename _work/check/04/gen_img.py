# -*- coding: utf-8 -*-
"""Rysunki do rozdziału 4 (podprogramy, stos). Wynik: _work/notatki_src/img/04-*.png"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch

plt.rcParams["font.family"] = "DejaVu Sans"
OUT = r"E:/BigProjects/learning-wdi/_work/notatki_src/img"
os.makedirs(OUT, exist_ok=True)

C_PUSH = "#9fd3ff"   # dane 2-bajtowe
C_CALL = "#ffc98a"   # adres powrotu 4 bajty
C_HOT = "#ff9aa8"
C_EMPTY = "#ffffff"
C_FADE = "#eeeeee"


def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=120, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("zapisano", name)


# ------------------------------------------------------------------ stos sprzętowy (wiersze po 2 bajty)
def stack_panel(ax, blocks, sp_off, title, nrows=6, sym="x", base=100, note=None, faded=()):
    """blocks: lista (rozmiar_bajtów, tekst, kolor) w kolejności wkładania (pierwszy = najgłębiej).
    sp_off: o ile SP jest mniejsze od adresu początkowego. faded: bloki już zdjęte (blady kolor),
    podane jako (offset_bajtów, rozmiar, tekst)."""
    ax.set_xlim(-2.2, 3.6)
    ax.set_ylim(-1.2, nrows + 1.0)
    ax.axis("off")
    ax.set_title(title, fontsize=11.5, fontweight="bold", pad=4)
    # puste wiersze
    for i in range(nrows):
        ax.add_patch(Rectangle((0, i), 2, 1, facecolor=C_EMPTY, edgecolor="#888888", lw=1))
        off = 2 * (i + 1)
        lab = f"{sym}−{off}" if sym else f"{base - off}"
        ax.text(-0.15, i + 0.5, lab, ha="right", va="center", fontsize=9.5, color="#444444")
    # bloki zdjęte (dane zostają w pamięci, ale nie są już na stosie)
    for off, size, txt in faded:
        r0 = off // 2
        h = size // 2
        ax.add_patch(Rectangle((0, r0), 2, h, facecolor=C_FADE, edgecolor="#bbbbbb", lw=1.2, ls="--"))
        ax.text(1, r0 + h / 2, txt, ha="center", va="center", fontsize=9, color="#aaaaaa")
    off = 0
    for size, txt, col in blocks:
        r0 = off // 2
        h = size // 2
        ax.add_patch(Rectangle((0, r0), 2, h, facecolor=col, edgecolor="#333333", lw=1.6))
        ax.text(1, r0 + h / 2, txt, ha="center", va="center", fontsize=10)
        off += size
    # podstawa stosu
    ax.plot([-0.3, 2.3], [0, 0], color="#333333", lw=2.5)
    lab0 = f"{sym}" if sym else f"{base}"
    ax.text(-0.15, -0.35, lab0, ha="right", va="center", fontsize=9.5, color="#444444")
    # SP
    y = sp_off / 2   # SP wskazuje dolną krawędź... -> górę zajętej części
    y_row = (sp_off // 2) - 1   # wiersz o adresie SP
    yy = y_row + 0.5 if sp_off > 0 else -0.35
    ax.annotate("", xy=(2.05, yy), xytext=(2.75, yy),
                arrowprops=dict(arrowstyle="-|>", color="#c0392b", lw=2))
    sp_lab = (f"SP={sym}−{sp_off}" if sp_off else f"SP={sym}") if sym else f"SP={base - sp_off}"
    ax.text(2.8, yy, sp_lab, ha="left", va="center", fontsize=10, color="#c0392b", fontweight="bold")
    if note:
        ax.text(1, -0.95, note, ha="center", va="center", fontsize=9.5, color="#1a5276")


def fig_panels(n, w=2.55, h=4.0):
    fig, axs = plt.subplots(1, n, figsize=(w * n, h))
    return fig, axs


# 1. stos jako tablica (Top = 99)
def img_tablica():
    fig, axs = plt.subplots(1, 4, figsize=(12, 4.2))
    states = [
        ("Start: Top = 99", 99, {}),
        ("push(7)", 98, {98: "7"}),
        ("push(5)", 97, {98: "7", 97: "5"}),
        ("e = pop()  →  e = 5", 98, {98: "7", 97: "5"}),
    ]
    for ax, (title, top, vals) in zip(axs, states):
        ax.set_xlim(-2.4, 3.2)
        ax.set_ylim(-0.6, 6.4)
        ax.axis("off")
        ax.set_title(title, fontsize=12, fontweight="bold")
        idx = [94, 95, 96, 97, 98, 99]
        for j, k in enumerate(idx):
            y = 5 - j   # mniejszy indeks wyżej
            v = vals.get(k, "?")
            col = C_PUSH if (k >= top and k in vals) else "#ffffff"
            tc = "#000000" if col != "#ffffff" else "#aaaaaa"
            if k == 99:
                v, col, tc = "?", "#f2f2f2", "#aaaaaa"
            ax.add_patch(Rectangle((0, y), 1.6, 1, facecolor=col, edgecolor="#777777"))
            ax.text(0.8, y + 0.5, v, ha="center", va="center", fontsize=13, color=tc)
            ax.text(1.75, y + 0.5, str(k), ha="left", va="center", fontsize=10, color="#2e7d32")
        ytop = 5 - idx.index(top) + 0.5
        ax.annotate("", xy=(-0.05, ytop), xytext=(-1.0, ytop),
                    arrowprops=dict(arrowstyle="-|>", color="#c0392b", lw=2))
        ax.text(-1.1, ytop, f"Top\n{top}", ha="right", va="center", fontsize=11, color="#c0392b",
                fontweight="bold")
    axs[3].text(0.8, -0.4, "5 zostaje w tablicy,\nale nie jest już na stosie", ha="center", va="top",
                fontsize=9, color="#555555")
    save(fig, "04-stos-tablica.png")


# 2. push/pop — quiz ze slajdu (zamiana AX i BX)
def img_pushpop():
    fig, axs = fig_panels(5, 2.6, 3.9)
    stack_panel(axs[0], [], 0, "start\nAX=3, BX=7", nrows=4)
    stack_panel(axs[1], [(2, "3 (z AX)", C_PUSH)], 2, "push ax", nrows=4)
    stack_panel(axs[2], [(2, "3 (z AX)", C_PUSH), (2, "7 (z BX)", C_PUSH)], 4, "push bx", nrows=4)
    stack_panel(axs[3], [(2, "3 (z AX)", C_PUSH)], 2, "pop ax  →  AX=7", nrows=4, faded=[(2, 2, "7")])
    stack_panel(axs[4], [], 0, "pop bx  →  BX=3", nrows=4, faded=[(0, 2, "3"), (2, 2, "7")])
    save(fig, "04-push-pop.png")


# 3. CALL / RET dla podprogramu leng
def img_callret():
    fig, axs = fig_panels(4, 2.9, 4.6)
    ra = (4, "adres powrotu\n(4 bajty)", C_CALL)
    stack_panel(axs[0], [], 0, "przed  call leng", nrows=8)
    stack_panel(axs[1], [ra], 4, "po  call leng", nrows=8)
    stack_panel(axs[2], [ra, (2, "dx", C_PUSH), (2, "si", C_PUSH), (2, "ax (n)", C_PUSH),
                         (2, "bx (b)", C_PUSH)], 12, "po 4 × push", nrows=8)
    stack_panel(axs[3], [ra], 4, "po 4 × pop\n(tuż przed ret)", nrows=8,
                faded=[(4, 2, "dx"), (6, 2, "si"), (8, 2, "ax"), (10, 2, "bx")])
    save(fig, "04-call-ret.png")


# 4. Test 2024-12-19 zad. 2
def img_t2024():
    fig, axs = fig_panels(3, 3.0, 3.9)
    stack_panel(axs[0], [], 0, "mov ax, SP\nAX = x", nrows=4)
    stack_panel(axs[1], [(2, "x (kopia AX)", C_PUSH)], 2, "push ax", nrows=4)
    stack_panel(axs[2], [(2, "x (kopia AX)", C_PUSH), (4, "adres powrotu\n= adres e", C_CALL)], 6,
                "call e", nrows=4, note="AX − SP = x − (x−6) = 6")
    save(fig, "04-test2024.png")


# 5. Egzamin 2024-02-07 zad. 2
def img_egz2024():
    fig, axs = fig_panels(5, 2.65, 4.0)
    b = (4, "adres b\n(mul dx)", C_CALL)
    c = (4, "adres c\n(add ax,5)", C_CALL)
    stack_panel(axs[0], [], 0, "mov ax, sp\nAX = v", nrows=4, sym="v")
    stack_panel(axs[1], [b], 4, "call e", nrows=4, sym="v")
    stack_panel(axs[2], [b, c], 8, "call f\nsub ax,sp → AX=8", nrows=4, sym="v")
    stack_panel(axs[3], [b], 4, "pop bx; pop bx\n(zjadają adres c!)", nrows=4, sym="v",
                faded=[(4, 4, "c")])
    stack_panel(axs[4], [], 0, "ret → skok do b\n(nie do c!)", nrows=4, sym="v",
                faded=[(0, 4, "b"), (4, 4, "c")])
    save(fig, "04-egz2024.png")


# 6. Test 2023-12-21 zad. 2 (najgłębszy moment)
def img_t2023():
    fig, axs = fig_panels(2, 3.6, 6.4)
    stack_panel(axs[0], [], 0, "mov si, sp\nSI = x", nrows=12)
    blocks = [(4, "powrót do (18)", C_CALL)] + [(4, f"powrót do (07)", C_CALL) for _ in range(5)]
    stack_panel(axs[1], blocks, 24, "6 × call, potem (03)\nsub si, sp", nrows=12,
                note="SI = x − (x−24) = 24 = 18h")
    save(fig, "04-test2023.png")


# 7. Ramki rekurencji fact(4)
def img_fact():
    fig, ax = plt.subplots(figsize=(10, 4.6))
    ax.set_xlim(0, 10)
    ax.set_ylim(-0.3, 6.2)
    ax.axis("off")
    frames = [("fact(4)", "n = 4", "4 · fact(3) = 4 · 6 = 24"),
              ("fact(3)", "n = 3", "3 · fact(2) = 3 · 2 = 6"),
              ("fact(2)", "n = 2", "2 · fact(1) = 2 · 1 = 2"),
              ("fact(1)", "n = 1", "1 · fact(0) = 1 · 1 = 1"),
              ("fact(0)", "n = 0", "n == 0  →  return 1")]
    for i, (name, n, ret) in enumerate(frames):
        y = i * 1.15
        col = "#d6eaf8" if i < 4 else "#d5f5e3"
        ax.add_patch(FancyBboxPatch((0.4, y), 3.6, 0.9, boxstyle="round,pad=0.03", facecolor=col,
                                    edgecolor="#2c3e50"))
        ax.text(0.6, y + 0.45, name, va="center", fontsize=13, fontweight="bold")
        ax.text(2.4, y + 0.45, n, va="center", fontsize=12, color="#1a5276")
        ax.text(4.5, y + 0.45, ret, va="center", fontsize=12, color="#145a32")
    ax.annotate("", xy=(0.2, 4.9), xytext=(0.2, 0.2), arrowprops=dict(arrowstyle="-|>", lw=2, color="#c0392b"))
    ax.text(0.05, 2.5, "kolejne wywołania\n(stos rośnie)", rotation=90, ha="right", va="center",
            fontsize=10, color="#c0392b")
    ax.annotate("", xy=(9.6, 0.2), xytext=(9.6, 4.9), arrowprops=dict(arrowstyle="-|>", lw=2, color="#145a32"))
    ax.text(9.75, 2.5, "powroty z wynikami\n(stos maleje)", rotation=90, ha="left", va="center",
            fontsize=10, color="#145a32")
    ax.text(5, 6.0, "Każde wywołanie ma własną ramkę na stosie (własne n i własny adres powrotu)",
            ha="center", fontsize=11)
    save(fig, "04-fact-ramki.png")


# 8. Drzewo wywołań f(5) z testu 2023-12-21 zad. 6 A (po uproszczeniu f(n)=f(n-1)+f(n-2), f(n<=2)=2)
def img_drzewo():
    fig, ax = plt.subplots(figsize=(10, 4.4))
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(-0.5, 4.3)

    def val(n):
        return 2 if n <= 2 else val(n - 1) + val(n - 2)

    def node(n, x, y, dx):
        v = val(n)
        leaf = n <= 2
        ax.add_patch(FancyBboxPatch((x - 0.55, y - 0.22), 1.1, 0.44, boxstyle="round,pad=0.04",
                                    facecolor="#d5f5e3" if leaf else "#d6eaf8", edgecolor="#2c3e50"))
        ax.text(x, y, f"f({n})={v}", ha="center", va="center", fontsize=10.5)
        if not leaf:
            for nn, xx in ((n - 1, x - dx), (n - 2, x + dx)):
                ax.plot([x, xx], [y - 0.24, y - 1.0 + 0.24], color="#555555", lw=1.2)
                node(nn, xx, y - 1.0, dx / 2)

    node(5, 5, 3.8, 2.5)
    ax.text(0.1, -0.35, "liście (n ≤ 2) zwracają 2;   f(5) = f(4) + f(3) = 6 + 4 = 10",
            fontsize=11, color="#145a32")
    save(fig, "04-drzewo-f.png")


# 9. Wskaźniki: pamięć jako ponumerowane szuflady
def img_wskazniki():
    fig, ax = plt.subplots(figsize=(10, 3.4))
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 3.4)
    cells = [("A", "1000", "3", 1.0), ("B", "1004", "4 → 7", 4.0), ("Adr", "1008", "1000", 7.0)]
    for name, addr, v, x in cells:
        ax.add_patch(Rectangle((x, 1.0), 2.0, 1.0, facecolor="#fef9e7", edgecolor="#7d6608", lw=2))
        ax.text(x + 1.0, 1.5, v, ha="center", va="center", fontsize=16, fontweight="bold")
        ax.text(x + 1.0, 2.25, f"zmienna {name}", ha="center", fontsize=12)
        ax.text(x + 1.0, 0.65, f"adres {addr}", ha="center", fontsize=11, color="#1a5276")
    ax.add_patch(FancyArrowPatch((8.0, 1.0), (2.0, 1.0), connectionstyle="arc3,rad=0.35",
                                 arrowstyle="-|>", mutation_scale=22, lw=2.2, color="#c0392b"))
    ax.text(5.0, 0.05, "Adr = &A  (Adr przechowuje adres A),   *Adr = wartość pod tym adresem = 3",
            ha="center", fontsize=11.5, color="#c0392b")
    save(fig, "04-wskazniki.png")


# 10. Przekazywanie przez wartość i przez referencję
def img_swap():
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
    for ax in axs:
        ax.axis("off")
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 6)

    def box(ax, x, y, t, v, col):
        ax.add_patch(Rectangle((x, y), 2.0, 0.9, facecolor=col, edgecolor="#2c3e50", lw=1.5))
        ax.text(x + 1.0, y + 0.45, v, ha="center", va="center", fontsize=13, fontweight="bold")
        ax.text(x + 1.0, y + 1.05, t, ha="center", fontsize=11)

    ax = axs[0]
    ax.set_title("przez wartość: swap1(X, Y)", fontsize=13, fontweight="bold")
    box(ax, 1.5, 4.3, "X", "1", "#fef9e7")
    box(ax, 6.0, 4.3, "Y", "2", "#fef9e7")
    ax.add_patch(Rectangle((0.6, 0.3), 8.8, 2.6, facecolor="#eaf2f8", edgecolor="#2471a3"))
    ax.text(5.0, 0.55, "wnętrze swap1 — własne kopie", ha="center", fontsize=10, color="#2471a3")
    box(ax, 1.5, 1.0, "a (kopia X)", "1 → 2", "#ffffff")
    box(ax, 6.0, 1.0, "b (kopia Y)", "2 → 1", "#ffffff")
    for x in (2.5, 7.0):
        ax.annotate("", xy=(x, 2.25), xytext=(x, 4.25), arrowprops=dict(arrowstyle="-|>", ls="--", lw=1.8))
    ax.text(5.0, 3.55, "kopiowanie wartości", ha="center", fontsize=10)
    ax.text(5.0, 5.75, "po powrocie: X=1, Y=2 (bez zmian)", ha="center", fontsize=11, color="#c0392b")

    ax = axs[1]
    ax.set_title("przez referencję: swap1(&X, &Y)", fontsize=13, fontweight="bold")
    box(ax, 1.5, 4.3, "X", "1 → 2", "#fef9e7")
    box(ax, 6.0, 4.3, "Y", "2 → 1", "#fef9e7")
    ax.add_patch(Rectangle((0.6, 0.3), 8.8, 2.6, facecolor="#eaf2f8", edgecolor="#2471a3"))
    ax.text(5.0, 0.55, "wnętrze swap1 — a i b to ADRESY", ha="center", fontsize=10, color="#2471a3")
    box(ax, 1.5, 1.0, "a = &X", "adres X", "#ffffff")
    box(ax, 6.0, 1.0, "b = &Y", "adres Y", "#ffffff")
    for x in (2.5, 7.0):
        ax.annotate("", xy=(x, 4.25), xytext=(x, 2.0), arrowprops=dict(arrowstyle="-|>", lw=2.2,
                                                                       color="#c0392b"))
    ax.text(5.0, 3.55, "*a, *b działają na X, Y", ha="center", fontsize=10, color="#c0392b")
    ax.text(5.0, 5.75, "po powrocie: X=2, Y=1 (zamienione)", ha="center", fontsize=11, color="#145a32")
    save(fig, "04-swap.png")


# 11. Aliasing: [{"Id": 0}]*10
def img_alias():
    fig, axs = plt.subplots(1, 2, figsize=(12, 3.9))
    for ax in axs:
        ax.axis("off")
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 5)
    ax = axs[0]
    ax.set_title('data = [{"Id": 0}] * 10', fontsize=13, fontweight="bold", family="DejaVu Sans Mono")
    for i in range(10):
        ax.add_patch(Rectangle((0.3 + i * 0.9, 3.6), 0.9, 0.8, facecolor="#fef9e7", edgecolor="#7d6608"))
        ax.text(0.75 + i * 0.9, 4.55, str(i), ha="center", fontsize=9, color="#555555")
        ax.annotate("", xy=(5.0, 1.7), xytext=(0.75 + i * 0.9, 3.75),
                    arrowprops=dict(arrowstyle="-|>", lw=1.2, color="#c0392b"))
    ax.add_patch(FancyBboxPatch((3.4, 0.7), 3.2, 1.0, boxstyle="round,pad=0.05", facecolor="#fdedec",
                                edgecolor="#c0392b", lw=2))
    ax.text(5.0, 1.2, '{"Id": 2}', ha="center", va="center", fontsize=14, family="DejaVu Sans Mono")
    ax.text(5.0, 0.15, "JEDEN słownik, 10 odwołań do niego", ha="center", fontsize=11, color="#c0392b")
    ax = axs[1]
    ax.set_title("osobne słowniki (np. pętla z append)", fontsize=13, fontweight="bold")
    for i in range(10):
        x = 0.3 + i * 0.9
        ax.add_patch(Rectangle((x, 3.6), 0.9, 0.8, facecolor="#fef9e7", edgecolor="#7d6608"))
        ax.text(x + 0.45, 4.55, str(i), ha="center", fontsize=9, color="#555555")
        ax.annotate("", xy=(x + 0.45, 2.05), xytext=(x + 0.45, 3.75),
                    arrowprops=dict(arrowstyle="-|>", lw=1.2, color="#145a32"))
        v = {0: "1", 1: "2"}.get(i, "0")
        ax.add_patch(Rectangle((x + 0.05, 1.25), 0.8, 0.8, facecolor="#e9f7ef", edgecolor="#145a32"))
        ax.text(x + 0.45, 1.65, v, ha="center", va="center", fontsize=11)
    ax.text(5.0, 0.6, '10 różnych słowników {"Id": …}', ha="center", fontsize=11, color="#145a32")
    save(fig, "04-aliasing.png")


if __name__ == "__main__":
    img_tablica()
    img_pushpop()
    img_callret()
    img_t2024()
    img_egz2024()
    img_t2023()
    img_fact()
    img_drzewo()
    img_wskazniki()
    img_swap()
    img_alias()
