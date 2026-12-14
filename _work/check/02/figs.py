# -*- coding: utf-8 -*-
"""Rysunki do teorii i do zadań z dawnych testów (rozdział 02). Uruchom: python3 figs.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draw import *
from sim import *

OUT = "/home/user/WDI/_work/notatki_src/img/"


def p(name):
    return os.path.join(OUT, name)


# ------------------------------------------------------------------ bramki
def fig_bramki():
    fig, ax = new(10, 5.2)
    items = [("not", "NOT  (negacja)", r"$Y=\overline{A}$"),
             ("and", "AND  (i)", r"$Y=A\cdot B$"),
             ("or", "OR  (lub)", r"$Y=A+B$"),
             ("nand", "NAND  (nie-i)", r"$Y=\overline{A\cdot B}$"),
             ("nor", "NOR  (nie-lub)", r"$Y=\overline{A+B}$"),
             ("xor", "XOR  (albo)", r"$Y=A\oplus B$")]
    for i, (k, name, f) in enumerate(items):
        col, row = i % 3, i // 3
        x, y = col * 6.2, -row * 4.2
        g = gate(ax, k, x + 1.5, y, n=1 if k == "not" else 2, L=1.6 if k != "not" else 1.4, h=1.3)
        for j, pin in enumerate(g["in"]):
            wire(ax, [(pin[0] - 0.6, pin[1]), pin])
            text(ax, pin[0] - 0.85, pin[1], "AB"[j] if k != "not" else "A", size=15)
        wire(ax, [g["out"], (g["out"][0] + 0.5, g["out"][1])])
        text(ax, g["out"][0] + 0.85, g["out"][1], "Y", size=15)
        text(ax, x + 2.2, y + 1.35, name, size=14, color=S.accent)
        ax.text(x + 2.2, y - 1.45, f, fontsize=17, ha="center", va="center", color=S.fg)
    ax.set_xlim(-0.5, 18.2)
    ax.set_ylim(-6.2, 2.0)
    save(fig, p("02-bramki.png"))


def fig_furtki():
    fig, ax = new(10, 2.4)
    cases = [("and", "0", "0", "AND z 0 → zawsze 0\n(furtka zamknięta)", S.hi),
             ("and", "1", "A", "AND z 1 → przepuszcza A\n(furtka otwarta)", S.ok),
             ("or", "1", "1", "OR z 1 → zawsze 1", S.hi),
             ("or", "0", "A", "OR z 0 → przepuszcza A", S.ok)]
    for i, (k, v, out, cap, col) in enumerate(cases):
        x = i * 4.6
        g = gate(ax, k, x + 1, 0, n=2, L=1.4, h=1.2)
        wire(ax, [(g["in"][0][0] - 0.4, g["in"][0][1]), g["in"][0]])
        text(ax, g["in"][0][0] - 0.65, g["in"][0][1], "A", size=14)
        wire(ax, [(g["in"][1][0] - 0.4, g["in"][1][1]), g["in"][1]], color=col)
        text(ax, g["in"][1][0] - 0.65, g["in"][1][1], v, size=15, color=col)
        wire(ax, [g["out"], (g["out"][0] + 0.4, g["out"][1])])
        text(ax, g["out"][0] + 0.7, g["out"][1], out, size=15, color=col)
        text(ax, x + 1.8, -1.5, cap, size=11, weight="normal")
    ax.set_xlim(-0.5, 18.3)
    ax.set_ylim(-2.3, 1.0)
    save(fig, p("02-furtki.png"))


def fig_przyklad():
    """Przykładowy układ: P = NAND(A,B), R = OR(B,C), Z = AND(P,R)"""
    fig, ax = new(8, 3.6)
    yA, yB, yC = 2.0, 1.0, -0.6
    g1 = gate(ax, "nand", 3.0, 1.5, inputs_y=[1.75, 1.25], L=1.4)
    g2 = gate(ax, "or", 3.0, -0.35, inputs_y=[-0.1, -0.6], L=1.4)
    # A
    wire(ax, [(0, 1.75), g1["in"][0]])
    text(ax, -0.35, 1.75, "A")
    # B: rozgałęzienie
    wire(ax, [(0, 0.9), (1.6, 0.9)])
    text(ax, -0.35, 0.9, "B")
    wire(ax, [(1.6, 0.9), (1.6, 1.25), g1["in"][1]])
    wire(ax, [(1.6, 0.9), (1.6, -0.1), g2["in"][0]])
    dot(ax, 1.6, 0.9)
    # C
    wire(ax, [(0, -0.6), g2["in"][1]])
    text(ax, -0.35, -0.6, "C")
    g3 = gate(ax, "and", 6.6, 0.6, inputs_y=[0.85, 0.35], L=1.4)
    wire(ax, [g1["out"], (5.8, g1["out"][1]), (5.8, 0.85), g3["in"][0]])
    wire(ax, [g2["out"], (5.8, g2["out"][1]), (5.8, 0.35), g3["in"][1]])
    wire(ax, [g3["out"], (g3["out"][0] + 0.5, 0.6)])
    text(ax, g3["out"][0] + 0.8, 0.6, "Z")
    text(ax, 5.2, 1.85, "P", color=S.hi)
    text(ax, 5.2, -0.05, "R", color=S.hi)
    text(ax, 3.7, 2.45, "NAND", size=11, weight="normal", color=S.accent)
    text(ax, 3.7, 0.35, "OR", size=11, weight="normal", color=S.accent)
    text(ax, 7.3, 1.3, "AND", size=11, weight="normal", color=S.accent)
    ax.set_xlim(-0.8, 9.6)
    ax.set_ylim(-1.3, 2.8)
    save(fig, p("02-przyklad.png"))


def fig_polsumator():
    fig, ax = new(8, 5)
    xa, xb = 0.6, 1.4
    top = 6.0
    text(ax, xa, top + 0.35, "A0")
    text(ax, xb, top + 0.35, "B0")
    # bramki
    g1 = gate(ax, "and", 4.0, 5.0, inputs_y=[5.25, 4.75], L=1.4)
    g2 = gate(ax, "and", 4.0, 3.4, inputs_y=[3.65, 3.15], L=1.4)
    g3 = gate(ax, "and", 4.0, 1.0, inputs_y=[1.25, 0.75], L=1.4)
    n1 = gate(ax, "not", 2.3, 5.25, n=1, L=0.9, h=0.6)
    n2 = gate(ax, "not", 2.3, 3.15, n=1, L=0.9, h=0.6)
    wire(ax, [n1["out"], g1["in"][0]])
    wire(ax, [n2["out"], g2["in"][1]])
    # magistrale
    wire(ax, [(xa, top), (xa, 1.25)])
    wire(ax, [(xb, top), (xb, 0.75)])
    wire(ax, [(xa, 5.25), n1["in"][0]]); dot(ax, xa, 5.25)
    wire(ax, [(xb, 4.75), g1["in"][1]]); dot(ax, xb, 4.75)
    wire(ax, [(xa, 3.65), g2["in"][0]]); dot(ax, xa, 3.65)
    wire(ax, [(xb, 3.15), n2["in"][0]]); dot(ax, xb, 3.15)
    wire(ax, [(xa, 1.25), g3["in"][0]])
    wire(ax, [(xb, 0.75), g3["in"][1]])
    go = gate(ax, "or", 7.2, 4.2, inputs_y=[4.45, 3.95], L=1.4)
    wire(ax, [g1["out"], (6.6, g1["out"][1]), (6.6, 4.45), go["in"][0]])
    wire(ax, [g2["out"], (6.6, g2["out"][1]), (6.6, 3.95), go["in"][1]])
    wire(ax, [go["out"], (go["out"][0] + 0.5, 4.2)])
    text(ax, go["out"][0] + 0.9, 4.2, "S0", color=S.hi)
    wire(ax, [g3["out"], (go["out"][0] + 0.5, 1.0)])
    text(ax, go["out"][0] + 0.9, 1.0, "C0", color=S.hi)
    ax.text(4.7, 5.85, r"$\overline{A_0}\cdot B_0$", fontsize=13, ha="center", color=S.accent)
    ax.text(4.7, 2.45, r"$A_0\cdot\overline{B_0}$", fontsize=13, ha="center", color=S.accent)
    ax.text(4.7, 1.75, r"$A_0\cdot B_0$", fontsize=13, ha="center", color=S.accent)
    ax.set_xlim(-0.2, 10.6)
    ax.set_ylim(0.2, 6.7)
    save(fig, p("02-polsumator.png"))


def adder_chain(ax, A=None, B=None, show_vals=True, w=2.2, h=1.4, gap=1.4, fs_v=13):
    """Sumator 4-bitowy: 3 × sumator (pełny) + półsumator. Zwraca nic."""
    xs = [i * (w + gap) for i in range(4)]       # od lewej: bit 3, 2, 1, 0
    names = ["sumator", "sumator", "sumator", "półsumator"]
    s, c, val = adder4(A, B) if A is not None else (None, None, None)
    for i, x in enumerate(xs):
        bit = 3 - i
        box(ax, x, 0, w, h, names[i], tfs=12, fill="#d9e6fa")
        # wejścia A, B
        for j, (nm, xx) in enumerate([("A", x + 0.55), ("B", x + 1.05)]):
            arrow(ax, xx, h + 1.0, xx, h)
            text(ax, xx, h + 1.3, f"{nm}{bit}", size=12)
            if A is not None and show_vals:
                v = (A >> bit) & 1 if nm == "A" else (B >> bit) & 1
                text(ax, xx + 0.22, h + 0.55, str(v), size=fs_v, color=S.accent)
        # wyjście S
        arrow(ax, x + w / 2, 0, x + w / 2, -0.9)
        text(ax, x + w / 2, -1.25, f"S{bit}", size=12)
        if A is not None and show_vals:
            text(ax, x + w / 2 + 0.3, -0.5, str(s[i]), size=fs_v, color=S.hi)
        # przeniesienie z bitu `bit` do bitu bit+1 (w lewo)
        if bit <= 2:
            xr = x + w - 0.3
            xl = x - gap + 0.3
            wire(ax, [(x, 0.35), (x - gap / 2, 0.35)], color=S.hi)
            # strzałka do sąsiada z lewej, na wejście z boku u góry
            wire(ax, [(x - gap / 2, 0.35), (x - gap / 2, h - 0.35)], color=S.hi)
            arrow(ax, x - gap / 2, h - 0.35, x - gap, h - 0.35, color=S.hi)
            text(ax, x - gap / 2 + 0.05, h + 0.05 - 0.05, f"C{bit}", size=11, color=S.hi)
            if A is not None and show_vals:
                text(ax, x - gap / 2 + 0.3, 0.7, str(c[bit]), size=fs_v, color=S.hi)
    # przeniesienie z najstarszego bitu
    arrow(ax, 0, 0.35, -1.0, 0.35, color=S.hi)
    text(ax, -0.55, 0.75, "C3", size=11, color=S.hi)
    if A is not None and show_vals:
        text(ax, -1.3, 0.35, str(c[3]), size=fs_v, color=S.hi)
    ax.set_xlim(-1.7, xs[-1] + w + 0.3)
    ax.set_ylim(-1.7, h + 1.7)


def fig_sumator4():
    fig, ax = new(10, 3.3)
    adder_chain(ax, 7, 3)
    save(fig, p("02-sumator4.png"))
    fig, ax = new(10, 3.3)
    adder_chain(ax, None, None)
    save(fig, p("02-sumator4-pusty.png"))


def fig_toffoli():
    fig, ax = new(10, 3.0)
    # CNOT
    qlines(ax, [1.0, 0.0], 0, 2.6)
    toffoli_gate(ax, 1.3, [1.0], 0.0)
    text(ax, -0.3, 1.0, "a"); text(ax, -0.3, 0.0, "x")
    text(ax, 2.9, 1.0, "a", ha="left")
    ax.text(2.9, 0.0, r"$(a+x)\ \mathrm{mod}\ 2$", fontsize=15, va="center", color=S.fg)
    text(ax, 1.3, -1.0, "CNOT", color=S.accent)
    # CCNOT
    x0 = 8.0
    qlines(ax, [1.6, 0.8, 0.0], x0, x0 + 2.6)
    toffoli_gate(ax, x0 + 1.3, [1.6, 0.8], 0.0)
    for y, n in [(1.6, "a"), (0.8, "b"), (0.0, "x")]:
        text(ax, x0 - 0.3, y, n)
    text(ax, x0 + 2.9, 1.6, "a", ha="left")
    text(ax, x0 + 2.9, 0.8, "b", ha="left")
    ax.text(x0 + 2.9, 0.0, r"$(a\cdot b+x)\ \mathrm{mod}\ 2$", fontsize=15, va="center", color=S.fg)
    text(ax, x0 + 1.3, -1.0, "bramka Toffoli (CCNOT)", color=S.accent)
    ax.set_xlim(-0.8, x0 + 6.6)
    ax.set_ylim(-1.5, 2.3)
    save(fig, p("02-toffoli.png"))


def mux4(ax, x, y, w=2.6, h=3.0, title="MUX", data=("D0", "D1", "D2", "D3"), addr=("A1", "A0"), out="Y",
         fill="#d9e6fa"):
    pins = box(ax, x, y, w, h, "", left=list(data), right=[out], bottom=list(addr), fill=fill, tfs=15)
    text(ax, x + w / 2 + 0.2, y + h - 0.35, title, size=15)
    return pins


def fig_mux():
    fig, ax = new(10, 4)
    pins = mux4(ax, 1.5, 0, title="MUX")
    for d in ["D0", "D1", "D2", "D3"]:
        x, y = pins[d]
        wire(ax, [(x - 0.8, y), (x, y)])
    xY, yY = pins["Y"]
    wire(ax, [(xY, yY), (xY + 0.8, yY)])
    for a in ["A1", "A0"]:
        x, y = pins[a]
        wire(ax, [(x, y - 0.8), (x, y)])
    text(ax, pins["A1"][0], -1.1, "adres", size=11, color=S.accent, weight="normal")
    text(ax, 0.2, 1.5, "dane", size=11, color=S.accent, weight="normal", rotation=90)
    # przykład A1A0 = 10
    x0 = 7.8
    pins = mux4(ax, x0, 0, title="MUX")
    for d, v in zip(["D0", "D1", "D2", "D3"], ["0", "1", "1", "0"]):
        x, y = pins[d]
        col = S.hi if d == "D2" else S.fg
        wire(ax, [(x - 0.8, y), (x, y)], color=col)
        text(ax, x - 1.05, y, v, color=col)
    xY, yY = pins["Y"]
    wire(ax, [(xY, yY), (xY + 0.8, yY)], color=S.hi)
    text(ax, xY + 1.7, yY, "Y = D2 = 1", color=S.hi, size=13)
    for a, v in zip(["A1", "A0"], ["1", "0"]):
        x, y = pins[a]
        wire(ax, [(x, y - 0.8), (x, y)], color=S.hi)
        text(ax, x, y - 1.1, v, color=S.hi)
    wire(ax, [(x0 + 0.62, pins["D2"][1]), (x0 + 1.4, pins["D2"][1]), (x0 + 2.0, pins["Y"][1]),
              (x0 + 2.3, pins["Y"][1])], color=S.hi, ls="--", z=4)
    text(ax, x0 + 1.3, -1.6, "adres 10₂ = 2 → wybrane D2", size=11, color=S.hi, weight="normal")
    ax.set_xlim(-0.3, x0 + 4.6)
    ax.set_ylim(-2.0, 3.4)
    save(fig, p("02-mux.png"))


def fig_mux2():
    fig, ax = new(5, 3)
    pins = box(ax, 1, 0, 2.4, 2.4, "", left=["D0", "D1"], right=["Y"], bottom=["A"], fill="#d9e6fa")
    text(ax, 2.6, 2.0, "M", size=15)
    for d in ["D0", "D1"]:
        x, y = pins[d]
        wire(ax, [(x - 0.8, y), (x, y)])
    wire(ax, [pins["Y"], (pins["Y"][0] + 0.8, pins["Y"][1])])
    wire(ax, [(pins["A"][0], -0.8), pins["A"]])
    text(ax, 5.2, 1.6, "A = 0 → Y = D0", ha="left", size=13, weight="normal")
    text(ax, 5.2, 0.8, "A = 1 → Y = D1", ha="left", size=13, weight="normal")
    ax.set_xlim(-0.2, 9.4)
    ax.set_ylim(-1.1, 2.7)
    save(fig, p("02-mux2.png"))


def fig_mux_budowa():
    """Multiplekser zbudowany z dekodera, 4 bramek AND i bramki OR."""
    fig, ax = new(9, 5.6)
    pins = box(ax, 0, 0, 1.6, 6.0, "", right=["Y0", "Y1", "Y2", "Y3"], bottom=["A1", "A0"], fill="#d9e6fa")
    text(ax, 0.45, 3.0, "dekoder", rotation=90, size=13)
    for a in ["A1", "A0"]:
        wire(ax, [(pins[a][0], -0.8), pins[a]])
    ands = []
    for i in range(4):
        yy = pins[f"Y{i}"][1]
        g = gate(ax, "and", 4.6, yy - 0.25, inputs_y=[yy, yy - 0.5], L=1.3)
        wire(ax, [pins[f"Y{i}"], g["in"][0]])
        xd = 2.0 + i * 0.6
        wire(ax, [(xd, 6.6), (xd, yy - 0.5), g["in"][1]])
        text(ax, xd, 6.9, f"D{i}", size=12)
        ands.append(g)
    oy = [3.2, 2.9, 2.6, 2.3]
    go = gate(ax, "or", 7.6, 2.75, inputs_y=oy, h=1.8, L=1.5)
    for i, g in enumerate(ands):
        xv = 6.9 if i in (0, 3) else 6.6
        wire(ax, [g["out"], (xv, g["out"][1]), (xv, go["in"][i][1]), go["in"][i]])
    wire(ax, [go["out"], (go["out"][0] + 0.6, 2.75)])
    text(ax, go["out"][0] + 0.9, 2.75, "Y")
    ax.set_xlim(-0.5, 10.6)
    ax.set_ylim(-1.2, 7.2)
    save(fig, p("02-mux-budowa.png"))


def fig_rs():
    fig, ax = new(8, 3.2)
    g1 = gate(ax, "nand", 2.0, 1.0, inputs_y=[1.25, 0.75], L=1.4)
    g2 = gate(ax, "nand", 5.0, 1.25, inputs_y=[1.5, 1.0], L=1.4)
    wire(ax, [(0.6, 1.25), g1["in"][0]])
    ax.text(0.3, 1.25, r"$\overline{R}$", fontsize=17, ha="center", va="center", color=S.fg)
    wire(ax, [(3.8, 2.3), (3.8, 1.5), g2["in"][0]])
    ax.text(3.8, 2.6, r"$\overline{S}$", fontsize=17, ha="center", va="center", color=S.fg)
    wire(ax, [g1["out"], (4.2, g1["out"][1]), (4.2, 1.0), g2["in"][1]])
    q = (g2["out"][0] + 0.5, 1.25)
    wire(ax, [g2["out"], q, (q[0] + 0.7, 1.25)])
    dot(ax, *q)
    text(ax, q[0] + 1.0, 1.25, "Q")
    wire(ax, [q, (q[0], -0.2), (1.3, -0.2), (1.3, 0.75), g1["in"][1]])
    ax.set_xlim(-0.3, 9.2)
    ax.set_ylim(-0.6, 3.0)
    save(fig, p("02-rs.png"))


def fig_zatrzask_zbocze():
    """Porównanie: zatrzask D (poziom CL) i przerzutnik D (zbocze narastające)."""
    CL = clock(2.0, 3, 2.0, 1.0)
    D = Wave(1, [1.0, 2.4, 2.7, 4.5, 6.4])  # zmiany D także przy CL = 1
    # przerzutnik D (zbocze)
    q, h = simulate({"Q": (lambda q, x: x["D"], lambda q, x: x["CL"])}, {"D": D, "CL": CL}, {"Q": 0})
    Qe = Wave(0, [t for (t, who, qq), prev in zip(h, [0] + [hh[2]["Q"] for hh in h]) if qq["Q"] != prev])
    # zatrzask: Q = D, gdy CL = 1 — liczymy na gęstej siatce
    import numpy as np
    ts = sorted(set([0] + D.toggles + CL.toggles + [9.0]))
    ql = 0
    tg = []
    for t in ts:
        if CL.value(t) == 1 and D.value(t) != ql:
            ql = D.value(t)
            tg.append(t)
    Ql = Wave(0, tg)
    fig, ax = new(10, 4.6)
    timing(ax, [("CL", CL), ("D", D), ("Q (zatrzask)", Ql), ("Q (przerzutnik ⌐)", Qe)], 0, 9.0,
           edges_of="CL", label_size=13, row_colors={"Q (zatrzask)": "#8a5a00", "Q (przerzutnik ⌐)": S.hi})
    # zamieniam etykietę (⌐ to tylko znacznik)
    for t in ax.texts:
        if t.get_text() == "Q (przerzutnik ⌐)":
            t.set_text("Q (przerzutnik D)")
    save(fig, p("02-zatrzask-zbocze.png"))


def fig_dff_symbol():
    fig, ax = new(7, 2.6)
    pins = dff(ax, 0.8, 0, edge=False)
    wire(ax, [(0.2, pins["D"][1]), pins["D"]]); wire(ax, [(0.2, pins["CL"][1]), pins["CL"]])
    wire(ax, [pins["Q"], (pins["Q"][0] + 0.6, pins["Q"][1])])
    text(ax, 1.7, -0.5, "zatrzask D", size=12, color=S.accent)
    pins = dff(ax, 5.0, 0, edge=True)
    wire(ax, [(4.4, pins["D"][1]), pins["D"]]); wire(ax, [(4.4, pins["CL"][1]), pins["CL"]])
    wire(ax, [pins["Q"], (pins["Q"][0] + 0.6, pins["Q"][1])])
    text(ax, 5.9, -0.5, "przerzutnik D wyzwalany\nzboczem narastającym", size=12, color=S.accent)
    text(ax, 7.4, pins["CL"][1], "◀ trójkącik przy CL\n   = wyzwalanie zboczem", size=11, color=S.hi,
         ha="left", weight="normal")
    ax.set_xlim(0, 10.8)
    ax.set_ylim(-1.3, 2.2)
    save(fig, p("02-dff-symbol.png"))


def fig_rejestr():
    fig, ax = new(10, 3.6)
    for i in range(4):
        x = 1.2 + i * 3.0
        pins = dff(ax, x, 0)
        bit = 3 - i
        # wejście D od dołu
        xd = x - 0.45
        wire(ax, [(xd, -1.3), (xd, pins["D"][1]), pins["D"]])
        text(ax, xd, -1.6, f"D{bit}", size=12)
        # Q w górę
        wire(ax, [pins["Q"], (pins["Q"][0] + 0.35, pins["Q"][1])])
        arrow(ax, pins["Q"][0] + 0.35, pins["Q"][1], pins["Q"][0] + 0.35, 2.7)
        text(ax, pins["Q"][0] + 0.35, 3.0, f"Q{bit}", size=12)
        # zapis
        wire(ax, [(x - 0.2, -0.6), (x - 0.2, pins["CL"][1]), pins["CL"]])
        dot(ax, x - 0.2, -0.6)
    wire(ax, [(-0.4, -0.6), (1.2 + 3 * 3.0 - 0.2, -0.6)])
    text(ax, -0.55, -0.6, "zapis", size=12, ha="right", color=S.accent)
    text(ax, 6.0, -2.2, "bity do zapamiętania", size=12, color=S.accent, weight="normal")
    text(ax, 6.0, 3.55, "zapamiętane bity", size=12, color=S.accent, weight="normal")
    ax.set_xlim(-1.8, 13.2)
    ax.set_ylim(-2.5, 3.9)
    save(fig, p("02-rejestr.png"))


# ------------------------------------------------------------------ rejestr przesuwny 3 x D (test 2025)
def shift3(ax, names=("Y2", "Y1", "Y0"), din="X", clk="C", invert_fb=False, fb=False, dx=3.2, color=None,
           box_w=1.8):
    """Trzy przerzutniki D w szeregu, wspólny zegar. Zwraca listę pinów."""
    allp = []
    yC = -0.9
    for i in range(3):
        x = 1.0 + i * dx
        pins = dff(ax, x, 0, w=box_w)
        allp.append(pins)
        wire(ax, [(x - 0.35, yC), (x - 0.35, pins["CL"][1]), pins["CL"]])
        if i < 2:
            dot(ax, x - 0.35, yC)
    wire(ax, [(0.0, yC), (allp[2]["CL"][0] - 0.35, yC)])
    text(ax, -0.3, yC, clk)
    # wejście
    if not fb:
        wire(ax, [(0.0, allp[0]["D"][1]), allp[0]["D"]])
        text(ax, -0.3, allp[0]["D"][1], din)
    for i in range(3):
        q = allp[i]["Q"]
        xo = q[0] + 0.45
        if i < 2:
            wire(ax, [q, allp[i + 1]["D"]])
            dot(ax, xo, q[1])
        else:
            wire(ax, [q, (xo, q[1])])
        arrow(ax, xo, q[1], xo, q[1] + 1.1)
        text(ax, xo + 0.35, q[1] + 1.15, names[i], size=14)
    return allp


def fig_t2025():
    # schemat (przerysowany)
    fig, ax = new(9, 3.0)
    shift3(ax)
    ax.set_xlim(-0.7, 11.3)
    ax.set_ylim(-1.3, 3.0)
    save(fig, p("02-t2025-z7-uklad.png"))
    # rozwiązanie: przebiegi z ponumerowanymi zboczami i wartościami
    C = clock(1.0, 5, 1.0, 0.35)
    X = Wave(0, [0.65, 3.65, 4.65, 5.65])
    ffs = {"Y2": (lambda q, x: x["X"], lambda q, x: x["C"]),
           "Y1": (lambda q, x: q["Y2"], lambda q, x: x["C"]),
           "Y0": (lambda q, x: q["Y1"], lambda q, x: x["C"])}
    q, h = simulate(ffs, {"X": X, "C": C}, {"Y2": 0, "Y1": 0, "Y0": 0}, t_end=6.15)
    vals = {n: [hh[2][n] for hh in h] for n in ("Y2", "Y1", "Y0")}
    fig, ax = new(10, 4.2)
    timing(ax, [("X", X), ("C", C)], 0, 6.4, edges_of="C", tmark=6.15, xs=2.0,
           value_rows=[("Y2", vals["Y2"], 0), ("Y1", vals["Y1"], 0), ("Y0", vals["Y0"], 0)])
    save(fig, p("02-t2025-z7-rozw.png"))
    return q


def fig_t2022():
    """Test 2022 zad. 1 — przerysowany z nazwami sygnałów pośrednich."""
    fig, ax = new(8, 6.5)
    draw_dekoder_gates(ax, labels=True)
    # prawa część
    P = ax._dek_out
    ga = gate(ax, "and", 7.2, 7.8, inputs_y=[8.05, 7.55], L=1.3)
    gb = gate(ax, "and", 7.2, 6.2, inputs_y=[6.45, 5.95], L=1.3)
    xv = 6.6
    wire(ax, [P[0], (xv, P[0][1]), (xv, 8.05), ga["in"][0]])
    wire(ax, [P[1], (xv, P[1][1])])
    dot(ax, xv, P[1][1])
    wire(ax, [(xv, 7.55), (xv, 6.45)])
    wire(ax, [(xv, 7.55), ga["in"][1]])
    wire(ax, [(xv, 6.45), gb["in"][0]])
    wire(ax, [P[2], (xv, P[2][1]), (xv, 5.95), gb["in"][1]])
    go = gate(ax, "or", 9.8, 6.6, inputs_y=[7.0, 6.6, 6.2], h=1.4, L=1.6)
    wire(ax, [ga["out"], (9.2, ga["out"][1]), (9.2, 7.0), go["in"][0]])
    wire(ax, [gb["out"], (9.0, gb["out"][1]), (9.0, 6.6), go["in"][1]])
    wire(ax, [P[3], (9.3, P[3][1]), (9.3, 6.2), go["in"][2]])
    wire(ax, [go["out"], (go["out"][0] + 0.6, 6.6)])
    text(ax, go["out"][0] + 0.9, 6.6, "Z")
    text(ax, 8.95, 8.15, "P0·P1", size=11, color=S.hi, weight="normal", ha="left")
    text(ax, 7.5, 5.42, "P1·P2", size=11, color=S.hi, weight="normal", ha="left")
    ax.set_xlim(-0.3, 12.4)
    ax.set_ylim(-0.9, 9.4)
    save(fig, p("02-t2022-z1-rozw.png"))


def draw_dekoder_gates(ax, labels=True, X="X", Y="Y", grey=True):
    """Lewa część układu z testu 2022: dekoder z 2 inwerterów i 4 bramek AND. Wyjścia P0..P3
    (P0 = ¬X·¬Y, P1 = ¬X·Y, P2 = X·¬Y, P3 = X·Y). Zapisuje punkty wyjść w ax._dek_out."""
    if grey:
        ax.add_patch(Rectangle((0.2, -0.2), 5.4, 9.3, fc="#e6e6e6", ec="#b0b0b0", lw=1.5, zorder=0))
    xX, xnX, xY, xnY = 0.8, 1.5, 2.4, 3.1
    ys = [8.5, 7.0, 5.5, 4.0]
    gx = 4.0
    gs = [gate(ax, "and", gx, y, inputs_y=[y + 0.25, y - 0.25], L=1.2) for y in ys]
    # wejścia od dołu
    wire(ax, [(xnX, -0.7), (xnX, 0.6)])
    wire(ax, [(xnY, -0.7), (xnY, 0.6)])
    text(ax, xnX, -0.95 + 0.0, X, size=15)
    text(ax, xnY, -0.95, Y, size=15)
    dot(ax, xnX, 0.6); dot(ax, xnY, 0.6)
    wire(ax, [(xnX, 0.6), (xX, 0.6), (xX, ys[2] + 0.25)])          # X bezpośrednio
    wire(ax, [(xnY, 0.6), (xY, 0.6), (xY, ys[1] - 0.25)])          # Y bezpośrednio
    o1 = not_up(ax, xnX, 0.6, h=0.7)
    o2 = not_up(ax, xnY, 0.6, h=0.7)
    wire(ax, [o1, (xnX, ys[0] + 0.25)])                            # ¬X
    wire(ax, [o2, (xnY, ys[0] - 0.25)])                            # ¬Y
    conn = [(xnX, xnY), (xnX, xY), (xX, xnY), (xX, xY)]
    for k, (g, (a, b)) in enumerate(zip(gs, conn)):
        ya, yb = g["in"][0][1], g["in"][1][1]
        wire(ax, [(a, ya), g["in"][0]])
        wire(ax, [(b, yb), g["in"][1]])
        if not (k == 0) and not (a == xX and k == 2):
            dot(ax, a, ya)
        if not (k == 0) and not (b == xY and k == 1):
            dot(ax, b, yb)
    if labels:
        text(ax, xX + 0.2, 2.0, X, size=11, color=S.accent, weight="normal")
        ax.text(xnX + 0.22, 2.6, r"$\overline{%s}$" % X, fontsize=12, color=S.accent, ha="center")
        text(ax, xY + 0.2, 2.0, Y, size=11, color=S.accent, weight="normal")
        ax.text(xnY + 0.22, 2.6, r"$\overline{%s}$" % Y, fontsize=12, color=S.accent, ha="center")
        for k, g in enumerate(gs):
            text(ax, g["out"][0] + 0.35, g["out"][1] + 0.3, f"P{k}", size=12, color=S.hi)
    ax._dek_out = [g["out"] for g in gs]


def wave_segments(bounds, values):
    """bounds = [t0, t1, ..., tn], values = wartości na odcinkach -> Wave"""
    tg = []
    for i in range(1, len(values)):
        if values[i] != values[i - 1]:
            tg.append(bounds[i])
    return Wave(values[0], tg)


def fig_t2023(variant="A"):
    """Przebiegi wszystkich sygnałów (jak w uzasadnieniu prowadzącego)."""
    G = Wave(0, [1.0, 2.0])
    if variant == "A":
        f, m, l = "Q2", "Q1", "Q0"
    else:
        f, m, l = "Q0", "Q1", "Q2"
    ffs = {f: (lambda q, x: NOT(q[l]), lambda q, x: x["G"]),
           m: (lambda q, x: q[f], lambda q, x: AND(q[f], NOT(x["G"]))),
           l: (lambda q, x: q[m], lambda q, x: AND(q[m], x["G"]))}
    # wartości w przedziałach t0 / t1 / t2
    states = []
    for t in (0.5, 1.5, 2.5):
        q, _ = simulate(ffs, {"G": Wave(0, [tt for tt in G.toggles if tt <= t])}, {"Q0": 0, "Q1": 0, "Q2": 0})
        x = {"G": G.value(t)}
        states.append((q, {n: ffs[n][1](q, x) for n in ffs}, {n: ffs[n][0](q, x) for n in ffs}))
    return states


def fig_t2023_rozw():
    """Przebiegi wszystkich sygnałów w zad. 5 (2023, gr. A) — jak w uzasadnieniu prowadzącego.
    Opóźnienie przerzutnika (CL -> Q) zaznaczone jako mały odstęp 0.15."""
    d = 0.15
    G = Wave(0, [1.0, 2.0])
    rows = [("G", G),
            ("CL2 = G", Wave(0, [1.0, 2.0])),
            ("Q2 = D1", Wave(0, [1.0 + d])),
            ("CL1 = Q2·¬G", Wave(0, [2.0])),
            ("Q1 = D0", Wave(0, [2.0 + d])),
            ("CL0 = Q1·G", Wave(0, [])),
            ("Q0", Wave(0, []))]
    fig, ax = new(10, 5.6)
    timing(ax, rows, 0, 3.0, xs=2.6, mark_edges=False, label_size=13, y_gap=1.25, amp=0.7,
           extra_marks=[(0.4, "t₀"), (2.6, "t₂")],
           row_colors={"CL2 = G": S.accent, "CL1 = Q2·¬G": S.accent, "CL0 = Q1·G": S.accent})
    for t, lab in ((1.0, "G: 0→1\nzbocze CL2"), (2.0, "G: 1→0\nzbocze CL1")):
        text(ax, t * 2.6, 1.55, lab, size=11, color=S.hi, weight="normal")
    ax.set_xlim(-3.2, 8.4)
    ax.set_ylim(-8.4, 2.3)
    save(fig, p("02-t2023a-z5-rozw.png"))


def fig_zatrzask_bramki():
    """Zatrzask D z bramek (jak na slajdzie W2 s16_3): ¬S = NAND(D, CL), ¬R = NAND(¬D, CL) + przerzutnik RS."""
    fig, ax = new(9, 3.6)
    n1 = gate(ax, "nand", 2.8, 3.0, inputs_y=[3.25, 2.75], L=1.4)
    n2 = gate(ax, "nand", 2.8, 1.5, inputs_y=[1.75, 1.25], L=1.4)
    # D i jego negacja
    wire(ax, [(0, 3.25), n1["in"][0]]); text(ax, -0.3, 3.25, "D")
    dot(ax, 0.5, 3.25)
    wire(ax, [(0.5, 3.25), (0.5, 3.0)])
    out = not_down(ax, 0.5, 3.0, h=0.7)
    wire(ax, [out, (0.5, 1.25), n2["in"][1]])
    # CL
    wire(ax, [(1.55, 2.25), (2.1, 2.25)]); text(ax, 1.2, 2.25, "CL")
    dot(ax, 2.1, 2.25)
    wire(ax, [(2.1, 2.25), (2.1, 2.75), n1["in"][1]])
    wire(ax, [(2.1, 2.25), (2.1, 1.75), n2["in"][0]])
    # przerzutnik RS (jak 02-rs.png)
    g3 = gate(ax, "nand", 5.7, 1.25, inputs_y=[1.5, 1.0], L=1.4)
    g4 = gate(ax, "nand", 8.6, 2.6, inputs_y=[2.85, 2.35], L=1.4)
    wire(ax, [n2["out"], (5.0, n2["out"][1]), (5.0, 1.5), g3["in"][0]])
    wire(ax, [n1["out"], (7.8, n1["out"][1]), (7.8, 2.85), g4["in"][0]])
    wire(ax, [g3["out"], (8.05, g3["out"][1]), (8.05, 2.35), g4["in"][1]])
    q = (g4["out"][0] + 0.4, 2.6)
    wire(ax, [g4["out"], q, (q[0] + 0.6, 2.6)]); dot(ax, *q)
    text(ax, q[0] + 0.9, 2.6, "Q")
    wire(ax, [q, (q[0], 0.35), (5.2, 0.35), (5.2, 1.0), g3["in"][1]])
    ax.text(6.2, 3.35, r"$\overline{S}$", fontsize=16, ha="center", va="center", color=S.fg)
    ax.text(4.75, 1.85, r"$\overline{R}$", fontsize=16, ha="center", va="center", color=S.fg)
    text(ax, 3.5, 3.85, "NAND(D, CL)", size=11, color=S.accent, weight="normal")
    text(ax, 3.5, 0.75, "NAND(¬D, CL)", size=11, color=S.accent, weight="normal")
    text(ax, 8.2, 0.0, "przerzutnik RS", size=11, color=S.accent, weight="normal")
    ax.set_xlim(-0.6, 11.4)
    ax.set_ylim(-0.3, 4.2)
    save(fig, p("02-zatrzask-bramki.png"))
    # kontrola działania (iteracja do ustalenia się pętli RS)
    from sim import NAND, NOT
    for CL, D, q0, expect in ((0, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 1), (1, 1, 0, 1), (1, 0, 1, 0)):
        s_, r_ = NAND(D, CL), NAND(NOT(D), CL)
        q = q0
        for _ in range(4):
            qb = NAND(r_, q)
            q = NAND(s_, qb)
        assert q == expect, (CL, D, q0, q)


if __name__ == "__main__":
    fig_bramki()
    fig_furtki()
    fig_przyklad()
    fig_polsumator()
    fig_sumator4()
    fig_toffoli()
    fig_mux()
    fig_mux2()
    fig_mux_budowa()
    fig_rs()
    fig_zatrzask_zbocze()
    fig_dff_symbol()
    fig_rejestr()
    print("2025:", fig_t2025())
    fig_t2022()
    for v in "AB":
        for k, (q, cl, d) in enumerate(fig_t2023(v)):
            print(v, "t%d" % k, "Q:", q, "CL:", cl, "D:", d)
    print("OK")
    fig_t2023_rozw()
    fig_zatrzask_bramki()
