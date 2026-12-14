# -*- coding: utf-8 -*-
"""
Zadania treningowe rozdziału 02: rysunki (img/02-tr-*.png) + odpowiedzi liczone symulatorem (sim.py).
Uruchom:  python3 gen.py   -> rysunki + plik wyniki.txt (tabele krok po kroku do notatek)
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from itertools import product
from draw import *
from sim import *
import figs
from figs import mux4, shift3, draw_dekoder_gates

OUT = "/home/user/WDI/_work/notatki_src/img/"
LOG = []


def log(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    LOG.append(s)


def P(name):
    return os.path.join(OUT, "02-tr-" + name + ".png")


def tt_md(names_in, names_out, rows):
    """rows: lista (wejścia, wyjścia) -> tabela Markdown"""
    h = "| " + " | ".join(names_in + names_out) + " |"
    sep = "|" + "---|" * (len(names_in) + len(names_out))
    out = [h, sep]
    for i, o in rows:
        out.append("| " + " | ".join(str(v) for v in list(i) + list(o)) + " |")
    return "\n".join(out)


def lbl_in(ax, pt, name, dx=0.7, color=None):
    wire(ax, [(pt[0] - dx, pt[1]), pt], color=color)
    text(ax, pt[0] - dx - 0.3, pt[1], name, color=color)


def out_lbl(ax, pt, name, dx=0.6, color=None):
    wire(ax, [pt, (pt[0] + dx, pt[1])], color=color)
    text(ax, pt[0] + dx + 0.35, pt[1], name, color=color)


# ====================================================================== KOMBINACYJNE
def r3():
    """Z = OR(NAND(A,B), C)"""
    fig, ax = new(6, 2.6)
    g1 = gate(ax, "nand", 1.5, 1.0, inputs_y=[1.25, 0.75], L=1.4)
    g2 = gate(ax, "or", 4.4, 0.45, inputs_y=[0.7, 0.2], L=1.4)
    lbl_in(ax, g1["in"][0], "A", 1.0)
    lbl_in(ax, g1["in"][1], "B", 1.0)
    wire(ax, [g1["out"], (3.8, g1["out"][1]), (3.8, 0.7), g2["in"][0]])
    wire(ax, [(0.2, -0.4), (3.6, -0.4), (3.6, 0.2), g2["in"][1]])
    text(ax, -0.1, -0.4, "C")
    out_lbl(ax, g2["out"], "Z")
    ax.set_xlim(-0.5, 7.8); ax.set_ylim(-0.9, 1.8)
    save(fig, P("r3"))
    f = lambda A, B, C: OR(NAND(A, B), C)
    log("R3: (1,1,0) ->", f(1, 1, 0), " (0,1,0) ->", f(0, 1, 0), " (1,1,1) ->", f(1, 1, 1))


def r5():
    fig, ax = new(6, 3.4)
    pins = mux4(ax, 1.5, 0)
    for d, v in zip(["D0", "D1", "D2", "D3"], "0110"):
        x, y = pins[d]
        wire(ax, [(x - 0.8, y), (x, y)]); text(ax, x - 1.05, y, v)
    out_lbl(ax, pins["Y"], "Y")
    for a in ["A1", "A0"]:
        x, y = pins[a]
        wire(ax, [(x, y - 0.8), (x, y)]); text(ax, x, y - 1.1, a, size=13)
    ax.set_xlim(-0.2, 6.0); ax.set_ylim(-1.5, 3.3)
    save(fig, P("r5"))
    rows = [((a1, a0), (mux([0, 1, 1, 0], a1, a0),)) for a1, a0 in product((0, 1), repeat=2)]
    log("R5:\n" + tt_md(["A1", "A0"], ["Y"], rows))


def t1():
    """XOR z bramek NOT/AND/OR"""
    fig, ax = new(7, 4)
    xa, xb = 0.6, 1.4
    text(ax, xa, 4.75, "A"); text(ax, xb, 4.75, "B")
    g1 = gate(ax, "and", 4.0, 3.6, inputs_y=[3.85, 3.35], L=1.4)
    g2 = gate(ax, "and", 4.0, 1.6, inputs_y=[1.85, 1.35], L=1.4)
    n1 = gate(ax, "not", 2.3, 3.85, n=1, L=0.9, h=0.6)
    n2 = gate(ax, "not", 2.3, 1.35, n=1, L=0.9, h=0.6)
    wire(ax, [n1["out"], g1["in"][0]]); wire(ax, [n2["out"], g2["in"][1]])
    wire(ax, [(xa, 4.45), (xa, 1.85)]); wire(ax, [(xb, 4.45), (xb, 1.35)])
    wire(ax, [(xa, 3.85), n1["in"][0]]); dot(ax, xa, 3.85)
    wire(ax, [(xb, 3.35), g1["in"][1]]); dot(ax, xb, 3.35)
    wire(ax, [(xa, 1.85), g2["in"][0]])
    wire(ax, [(xb, 1.35), n2["in"][0]])
    go = gate(ax, "or", 7.0, 2.6, inputs_y=[2.85, 2.35], L=1.4)
    wire(ax, [g1["out"], (6.4, g1["out"][1]), (6.4, 2.85), go["in"][0]])
    wire(ax, [g2["out"], (6.4, g2["out"][1]), (6.4, 2.35), go["in"][1]])
    out_lbl(ax, go["out"], "Z")
    ax.set_xlim(0, 10.2); ax.set_ylim(0.8, 5.1)
    save(fig, P("t1"))
    rows = []
    for A, B in product((0, 1), repeat=2):
        P1 = AND(NOT(A), B); P2 = AND(A, NOT(B))
        rows.append(((A, B), (NOT(A), NOT(B), P1, P2, OR(P1, P2))))
    log("T1:\n" + tt_md(["A", "B"], ["¬A", "¬B", "P=¬A·B", "R=A·¬B", "Z"], rows))


def t2():
    """P = AND(A, NOT C), R = NOR(C, B), Z = OR(P, R)"""
    fig, ax = new(7, 3.4)
    g1 = gate(ax, "and", 3.0, 2.2, inputs_y=[2.45, 1.95], L=1.4)
    g2 = gate(ax, "nor", 3.0, 0.2, inputs_y=[0.45, -0.05], L=1.4)
    nC = gate(ax, "not", 1.6, 1.95, n=1, L=0.8, h=0.55)
    wire(ax, [nC["out"], g1["in"][1]])
    lbl_in(ax, g1["in"][0], "A", 2.7)
    wire(ax, [(0.0, 1.95), nC["in"][0]]); text(ax, -0.3, 1.95, "C")
    wire(ax, [(0.9, 1.95), (0.9, 0.45), g2["in"][0]]); dot(ax, 0.9, 1.95)
    wire(ax, [(0.0, -0.05), g2["in"][1]]); text(ax, -0.3, -0.05, "B")
    go = gate(ax, "or", 6.6, 1.2, inputs_y=[1.45, 0.95], L=1.4)
    wire(ax, [g1["out"], (6.0, g1["out"][1]), (6.0, 1.45), go["in"][0]])
    wire(ax, [g2["out"], (6.0, g2["out"][1]), (6.0, 0.95), go["in"][1]])
    out_lbl(ax, go["out"], "Z")
    text(ax, 5.3, 2.55, "P", color=S.hi); text(ax, 5.5, 0.55, "R", color=S.hi)
    ax.set_xlim(-0.6, 9.8); ax.set_ylim(-0.6, 3.0)
    save(fig, P("t2"))
    rows = []
    for A, B, C in product((0, 1), repeat=3):
        Pv = AND(A, NOT(C)); R = NOR(C, B)
        rows.append(((A, B, C), (NOT(C), Pv, R, OR(Pv, R))))
    log("T2:\n" + tt_md(["A", "B", "C"], ["¬C", "P", "R", "Z"], rows))


def t3():
    """P = NOR(A,B), R = AND(A,B), Z = NOR(P,R)"""
    fig, ax = new(7, 3.0)
    g1 = gate(ax, "nor", 2.5, 1.8, inputs_y=[2.05, 1.55], L=1.4)
    g2 = gate(ax, "and", 2.5, 0.0, inputs_y=[0.25, -0.25], L=1.4)
    wire(ax, [(0, 2.05), g1["in"][0]]); text(ax, -0.3, 2.05, "A")
    wire(ax, [(0, 1.0), (1.2, 1.0)]); text(ax, -0.3, 1.0, "B")
    wire(ax, [(0.7, 2.05), (0.7, 0.25), g2["in"][0]]); dot(ax, 0.7, 2.05)
    wire(ax, [(1.2, 1.0), (1.2, 1.55), g1["in"][1]])
    wire(ax, [(1.2, 1.0), (1.2, -0.25), g2["in"][1]]); dot(ax, 1.2, 1.0)
    go = gate(ax, "nor", 6.0, 0.9, inputs_y=[1.15, 0.65], L=1.4)
    wire(ax, [g1["out"], (5.4, g1["out"][1]), (5.4, 1.15), go["in"][0]])
    wire(ax, [g2["out"], (5.4, g2["out"][1]), (5.4, 0.65), go["in"][1]])
    out_lbl(ax, go["out"], "Z")
    text(ax, 4.9, 2.15, "P", color=S.hi); text(ax, 4.9, 0.35, "R", color=S.hi)
    ax.set_xlim(-0.6, 9.4); ax.set_ylim(-0.7, 2.6)
    save(fig, P("t3"))
    rows = []
    for A, B in product((0, 1), repeat=2):
        Pv = NOR(A, B); R = AND(A, B)
        rows.append(((A, B), (Pv, R, NOR(Pv, R))))
    log("T3:\n" + tt_md(["A", "B"], ["P", "R", "Z"], rows))


def t4():
    fig, ax = new(7, 6.5)
    draw_dekoder_gates(ax, labels=False)
    Pp = ax._dek_out
    go = gate(ax, "or", 8.2, 6.25, inputs_y=[6.5, 6.0], L=1.4)
    wire(ax, [Pp[0], (7.4, Pp[0][1]), (7.4, 6.5), go["in"][0]])
    wire(ax, [Pp[3], (7.6, Pp[3][1]), (7.6, 6.0), go["in"][1]])
    for k in (1, 2):
        wire(ax, [Pp[k], (Pp[k][0] + 0.3, Pp[k][1])])
    out_lbl(ax, go["out"], "Z")
    ax.set_xlim(-0.3, 11.2); ax.set_ylim(-1.2, 9.3)
    save(fig, P("t4"))
    rows = []
    for X, Y in product((0, 1), repeat=2):
        p0, p1, p2, p3 = decoder(X, Y)
        rows.append(((X, Y), (p0, p3, OR(p0, p3))))
    log("T4:\n" + tt_md(["X", "Y"], ["górna AND", "dolna AND", "Z"], rows))


def t5():
    fig, ax = new(5, 2.4)
    qlines(ax, [1.6, 0.8, 0.0], 0, 2.6)
    toffoli_gate(ax, 1.3, [1.6, 0.8], 0.0)
    for y, n in [(1.6, "a"), (0.8, "b"), (0.0, "1")]:
        text(ax, -0.3, y, n)
    text(ax, 2.9, 1.6, "a"); text(ax, 2.9, 0.8, "b"); text(ax, 2.9, 0.0, "Y")
    ax.set_xlim(-0.7, 3.4); ax.set_ylim(-0.7, 2.2)
    save(fig, P("t5"))
    rows = [((a, b), (toffoli(a, b, 1)[2],)) for a, b in product((0, 1), repeat=2)]
    log("T5:\n" + tt_md(["a", "b"], ["Y"], rows))


def t6():
    fig, ax = new(6, 2.6)
    ya, yb, yc = 1.6, 0.8, 0.0
    qlines(ax, [ya, yb, yc], 0, 4.4)
    toffoli_gate(ax, 1.3, [ya, yb], yc)
    toffoli_gate(ax, 3.1, [ya, yc], yb)
    text(ax, -0.3, ya, "a"); text(ax, -0.3, yb, "b"); text(ax, -0.3, yc, "0")
    text(ax, 4.75, ya, "a"); text(ax, 4.75, yb, "Y1"); text(ax, 4.75, yc, "Y2")
    text(ax, 1.3, -0.85, "bramka 1", size=11, weight="normal", color=S.accent)
    text(ax, 3.1, -0.85, "bramka 2", size=11, weight="normal", color=S.accent)
    ax.set_xlim(-0.7, 5.3); ax.set_ylim(-1.2, 2.2)
    save(fig, P("t6"))
    rows = []
    for a, b in product((0, 1), repeat=2):
        a1, b1, c1 = toffoli(a, b, 0)          # bramka 1: sterują a, b; celem linia 3
        a2, c2, b2 = toffoli(a1, c1, b1)       # bramka 2: sterują a i linia 3; celem linia 2
        rows.append(((a, b), (c1, b2, c2)))
    log("T6:\n" + tt_md(["a", "b"], ["linia 3 po bramce 1", "Y1", "Y2"], rows))


def t7():
    fig, ax = new(6, 2.2)
    ya, yb = 0.9, 0.0
    qlines(ax, [ya, yb], 0, 5.6)
    toffoli_gate(ax, 1.2, [ya], yb, w=1.0)
    toffoli_gate(ax, 2.8, [yb], ya, w=1.0)
    toffoli_gate(ax, 4.4, [ya], yb, w=1.0)
    text(ax, -0.3, ya, "a"); text(ax, -0.3, yb, "b")
    text(ax, 5.9, ya, "P"); text(ax, 5.9, yb, "Q")
    ax.set_xlim(-0.7, 6.3); ax.set_ylim(-0.7, 1.6)
    save(fig, P("t7"))
    rows = []
    for a, b in product((0, 1), repeat=2):
        a1, b1 = cnot(a, b)        # steruje a, cel b
        b2, a2 = cnot(b1, a1)      # steruje b, cel a
        a3, b3 = cnot(a2, b2)      # steruje a, cel b
        rows.append(((a, b), (a1, b1, a2, b2, a3, b3)))
    log("T7:\n" + tt_md(["a", "b"], ["a po 1", "b po 1", "a po 2", "b po 2", "P", "Q"], rows))


def t8():
    fig, ax = new(7, 4.2)
    pins = mux4(ax, 3.5, 0)
    x0 = pins["D0"][0]
    # D0 = C, D1 = 0, D2 = 1, D3 = NOT C
    wire(ax, [(0.0, pins["D0"][1]), pins["D0"]]); text(ax, -0.3, pins["D0"][1], "C")
    wire(ax, [(x0 - 0.8, pins["D1"][1]), pins["D1"]]); text(ax, x0 - 1.05, pins["D1"][1], "0")
    wire(ax, [(x0 - 0.8, pins["D2"][1]), pins["D2"]]); text(ax, x0 - 1.05, pins["D2"][1], "1")
    ng = gate(ax, "not", 1.6, pins["D3"][1], n=1, L=0.8, h=0.55)
    wire(ax, [ng["out"], pins["D3"]])
    wire(ax, [(0.9, pins["D0"][1]), (0.9, pins["D3"][1]), ng["in"][0]]); dot(ax, 0.9, pins["D0"][1])
    out_lbl(ax, pins["Y"], "Y")
    wire(ax, [(pins["A1"][0], -0.8), pins["A1"]]); text(ax, pins["A1"][0], -1.1, "A")
    wire(ax, [(pins["A0"][0], -0.8), pins["A0"]]); text(ax, pins["A0"][0], -1.1, "B")
    ax.set_xlim(-0.7, 8.2); ax.set_ylim(-1.5, 3.3)
    save(fig, P("t8"))
    rows = []
    for A, B, C in product((0, 1), repeat=3):
        rows.append(((A, B, C), ("D%d" % (2 * A + B), mux([C, 0, 1, NOT(C)], A, B))))
    log("T8:\n" + tt_md(["A", "B", "C"], ["wybrane wejście", "Y"], rows))


def mux2(ax, x, y, w=1.6, h=1.6, title="M"):
    pins = box(ax, x, y, w, h, "", left=["D0", "D1"], right=["_Y"], bottom=["_A"], fill="#d9e6fa")
    text(ax, x + w - 0.4, y + h - 0.35, title, size=14)
    return pins


def t9():
    fig, ax = new(8, 4.4)
    m1 = mux2(ax, 3.0, 2.2)
    m2 = mux2(ax, 3.0, -0.6)
    ff = dff(ax, 7.0, 0.6)
    # A -> D0 górnego, NOT A -> D1
    wire(ax, [(0, m1["D0"][1]), m1["D0"]]); text(ax, -0.3, m1["D0"][1], "A")
    ng = gate(ax, "not", 1.8, m1["D1"][1], n=1, L=0.7, h=0.5)
    wire(ax, [ng["out"], m1["D1"]])
    wire(ax, [(1.0, m1["D0"][1]), (1.0, m1["D1"][1]), ng["in"][0]]); dot(ax, 1.0, m1["D0"][1])
    # dolny: D0 = 0, D1 = C
    wire(ax, [(2.2, m2["D0"][1]), m2["D0"]]); text(ax, 1.95, m2["D0"][1], "0")
    wire(ax, [(0, m2["D1"][1]), m2["D1"]]); text(ax, -0.3, m2["D1"][1], "C")
    # B -> adresy obu
    xb = m1["_A"][0]
    wire(ax, [(0, -1.4), (xb + 1.5, -1.4)]); text(ax, -0.3, -1.4, "B")
    wire(ax, [(xb, -1.4), m2["_A"]]); dot(ax, xb, -1.4)
    vwire_hops(ax, xb + 1.5, -1.4, 1.6, hops=[m2["_Y"][1]])
    wire(ax, [(xb + 1.5, 1.6), (xb, 1.6), m1["_A"]])
    # wyjścia
    wire(ax, [m1["_Y"], (6.3, m1["_Y"][1]), (6.3, ff["D"][1]), ff["D"]])
    wire(ax, [m2["_Y"], (6.5, m2["_Y"][1]), (6.5, ff["CL"][1]), ff["CL"]])
    out_lbl(ax, ff["Q"], "Y")
    ax.set_xlim(-0.7, 10.6); ax.set_ylim(-1.8, 4.0)
    save(fig, P("t9"))
    sol = []
    for A, B, C in product((0, 1), repeat=3):
        D = mux([A, NOT(A)], B)
        CL = mux([0, C], B)
        q, h = simulate({"Y": (lambda q, x: x["D"], lambda q, x: x["CL"])},
                        {"D": Wave(0, [1.0] if D else []), "CL": Wave(0, [1.5] if CL else [])}, {"Y": 0})
        log(f"T9: A={A} B={B} C={C}: D={D} CL={CL} Y={q['Y']}")
        if q["Y"]:
            sol.append((A, B, C))
    log("T9 rozwiązania:", sol)


def h6():
    """Pełny sumator z bramek"""
    fig, ax = new(8, 4.4)
    yA, yB, yC = 3.4, 2.9, 1.2
    x1 = gate(ax, "xor", 2.6, 3.15, inputs_y=[3.4, 2.9], L=1.4)
    a1 = gate(ax, "and", 2.6, 0.0, inputs_y=[0.25, -0.25], L=1.4)
    wire(ax, [(0, 3.4), x1["in"][0]]); text(ax, -0.3, 3.4, "A")
    wire(ax, [(0, 2.9), x1["in"][1]]); text(ax, -0.3, 2.9, "B")
    wire(ax, [(0.8, 3.4), (0.8, 0.25), a1["in"][0]]); dot(ax, 0.8, 3.4)
    wire(ax, [(1.3, 2.9), (1.3, -0.25), a1["in"][1]]); dot(ax, 1.3, 2.9)
    x2 = gate(ax, "xor", 6.2, 2.9, inputs_y=[3.15, 2.65], L=1.4)
    a2 = gate(ax, "and", 6.2, 1.2, inputs_y=[1.45, 0.95], L=1.4)
    wire(ax, [x1["out"], (5.2, x1["out"][1]), (5.2, 3.15), x2["in"][0]])
    wire(ax, [(5.2, 3.15), (5.2, 1.45), a2["in"][0]]); dot(ax, 5.2, 3.15)
    wire(ax, [(0, 1.9), (4.6, 1.9), (4.6, 2.65), x2["in"][1]]); text(ax, -0.4, 1.9, "Cin")
    wire(ax, [(4.6, 1.9), (4.6, 0.95), a2["in"][0][0] and (a2["in"][1])]); dot(ax, 4.6, 1.9)
    og = gate(ax, "or", 9.4, 0.6, inputs_y=[0.85, 0.35], L=1.4)
    wire(ax, [a2["out"], (8.8, a2["out"][1]), (8.8, 0.85), og["in"][0]])
    wire(ax, [a1["out"], (8.8, a1["out"][1]), (8.8, 0.35), og["in"][1]])
    out_lbl(ax, x2["out"], "S", dx=2.6)
    wire(ax, [og["out"], (og["out"][0] + 0.5, og["out"][1])])
    text(ax, og["out"][0] + 0.6, og["out"][1], "Cout", ha="left")
    text(ax, 4.6, 3.55, "P", color=S.hi)
    text(ax, 4.4, 0.4, "R", color=S.hi)
    text(ax, 8.2, 1.6, "T", color=S.hi)
    ax.set_xlim(-0.9, 12.4); ax.set_ylim(-0.8, 3.9)
    save(fig, P("h6"))
    rows = []
    for A, B, C in product((0, 1), repeat=3):
        Pv = XOR(A, B); S_ = XOR(Pv, C); R = AND(A, B); T = AND(Pv, C); Co = OR(T, R)
        assert (Co, S_) == full_adder(A, B, C)
        rows.append(((A, B, C), (Pv, R, T, S_, Co)))
    log("H6:\n" + tt_md(["A", "B", "Cin"], ["P=A⊕B", "R=A·B", "T=P·Cin", "S", "Cout"], rows))


# ====================================================================== SEKWENCYJNE
def edge_table(order, ffs, waves, q0, t_end, inputs=("X",), clk="C"):
    """Dla układów ze wspólnym zegarem C: tabela zbocze po zboczu (D liczone ze starych Q).
    Sprawdza zgodność z simulate()."""
    q = dict(q0)
    rows = []
    edges = [t for t in waves[clk].rising() if t <= t_end]
    for k, t in enumerate(edges, 1):
        x = {n: w.value(t) for n, w in waves.items()}
        d = {n: ffs[n][0](q, x) for n in order}
        q = dict(d)
        rows.append((k, t, [x[i] for i in inputs if i in x], [d[n] for n in order]))
    qs, _ = simulate(ffs, waves, q0, t_end)
    assert qs == q, (qs, q)
    return q, rows


def edge_md(order, rows, inputs=("X",), q0=None):
    h = "| zbocze | " + " | ".join(list(inputs)) + (" | " if inputs else "") + " | ".join(
        "%s po" % n for n in order) + " | liczba |"
    h = h.replace("|  |", "|")
    out = [h, "|" + "---|" * (2 + len(inputs) + len(order))]
    if q0 is not None:
        out.append("| start | " + " | ".join("–" for _ in inputs) + (" | " if inputs else "") +
                   " | ".join(str(q0[n]) for n in order) + " | %d |" % int("".join(str(q0[n]) for n in order), 2))
    for k, t, xs, qs in rows:
        num = int("".join(str(v) for v in qs), 2)
        out.append(f"| {k} | " + " | ".join(str(v) for v in xs) + (" | " if inputs else "") +
                   " | ".join(str(v) for v in qs) + f" | {num} |")
    return "\n".join(l.replace("|  |", "|") for l in out)


def r6():
    fig, ax = new(4, 2.0)
    pins = dff(ax, 1.0, 0)
    lbl_in(ax, pins["D"], "X", 0.8); lbl_in(ax, pins["CL"], "C", 0.8)
    out_lbl(ax, pins["Q"], "Q")
    ax.set_xlim(-0.5, 4.4); ax.set_ylim(-0.3, 2.2)
    save(fig, P("r6-uklad"))
    C = clock(1.0, 4, 1.0, 0.35)
    X = Wave(0, [0.6, 1.6, 2.6])
    fig, ax = new(9, 2.6)
    timing(ax, [("X", X), ("C", C)], 0, 4.8, edges_of="C", xs=1.8, mark_edges=False,
           extra_marks=[(2.8, "t₁"), (4.6, "t₂")])
    save(fig, P("r6"))
    ffs = {"Q": (lambda q, x: x["X"], lambda q, x: x["C"])}
    for tt in (2.8, 4.6):
        q, h = simulate(ffs, {"X": X, "C": C}, {"Q": 0}, t_end=tt)
        log(f"R6: Q(t={tt}) = {q['Q']}; X(t)={X.value(tt)}")
    q, rows = edge_table(["Q"], ffs, {"X": X, "C": C}, {"Q": 0}, 4.6)
    log("R6:\n" + edge_md(["Q"], rows))
    return X, C


def shift_ffs():
    return {"Y2": (lambda q, x: x["X"], lambda q, x: x["C"]),
            "Y1": (lambda q, x: q["Y2"], lambda q, x: x["C"]),
            "Y0": (lambda q, x: q["Y1"], lambda q, x: x["C"])}


def t11():
    C = clock(1.0, 6, 1.0, 0.35)
    X = Wave(0, [0.6, 1.6, 2.6, 4.6, 5.55])
    tmark = 5.75
    fig, ax = new(10, 2.9)
    timing(ax, [("X", X), ("C", C)], 0, 6.6, tmark=tmark, xs=1.6, edges_of="C", mark_edges=False)
    save(fig, P("t11"))
    fig, ax = new(10, 3.6)
    q, rows = edge_table(["Y2", "Y1", "Y0"], shift_ffs(), {"X": X, "C": C}, {"Y2": 0, "Y1": 0, "Y0": 0}, tmark)
    timing(ax, [("X", X), ("C", C)], 0, 6.6, tmark=tmark, xs=1.6, edges_of="C", edge_max=tmark)
    save(fig, P("t11-rozw"))
    log("T11: X(t) =", X.value(tmark), "\n" + edge_md(["Y2", "Y1", "Y0"], rows, q0={"Y2": 0, "Y1": 0, "Y0": 0}))


def t12():
    """licznik Johnsona: D2 = NOT Y0"""
    fig, ax = new(9, 3.6)
    allp = shift3(ax, fb=True)
    # sprzężenie: Y0 -> NOT -> D2
    q0 = allp[2]["Q"]
    xo = q0[0] + 0.45
    dot(ax, xo, q0[1] + 0.0)
    wire(ax, [(xo, q0[1]), (xo + 1.0, q0[1]), (xo + 1.0, 3.2), (-0.4, 3.2), (-0.4, allp[0]["D"][1])])
    ng = gate(ax, "not", 0.0, allp[0]["D"][1], n=1, L=0.6, h=0.5)
    wire(ax, [(-0.4, allp[0]["D"][1]), ng["in"][0]])
    wire(ax, [ng["out"], allp[0]["D"]])
    ax.set_xlim(-1.0, 12.2); ax.set_ylim(-1.3, 3.6)
    save(fig, P("t12"))
    ffs = {"Y2": (lambda q, x: NOT(q["Y0"]), lambda q, x: x["C"]),
           "Y1": (lambda q, x: q["Y2"], lambda q, x: x["C"]),
           "Y0": (lambda q, x: q["Y1"], lambda q, x: x["C"])}
    C = clock(1.0, 5, 1.0, 0.35)
    tmark = 5.7
    fig, ax = new(9, 1.6)
    timing(ax, [("C", C)], 0, 6.0, tmark=tmark, xs=1.6, edges_of="C", mark_edges=False)
    save(fig, P("t12-C"))
    q, rows = edge_table(["Y2", "Y1", "Y0"], ffs, {"C": C}, {"Y2": 0, "Y1": 0, "Y0": 0}, tmark, inputs=())
    log("T12:\n" + edge_md(["Y2", "Y1", "Y0"], rows, inputs=(), q0={"Y2": 0, "Y1": 0, "Y0": 0}))


def t13():
    """licznik 2-bitowy: D0 = NOT Q0, D1 = Q1 XOR Q0"""
    fig, ax = new(9, 4.0)
    f0 = dff(ax, 2.0, 0)
    f1 = dff(ax, 8.0, 0)
    yD = f0["D"][1]
    # zegar
    yC = -0.9
    wire(ax, [(0.0, yC), (7.65, yC)]); text(ax, -0.3, yC, "C")
    wire(ax, [(1.65, yC), (1.65, f0["CL"][1]), f0["CL"]]); dot(ax, 1.65, yC)
    wire(ax, [(7.65, yC), (7.65, f1["CL"][1]), f1["CL"]])
    # Q0
    xq0 = f0["Q"][0] + 0.6
    wire(ax, [f0["Q"], (xq0, yD)]); dot(ax, xq0, yD)
    wire(ax, [(xq0, yD), (xq0, 3.0), (0.4, 3.0), (0.4, yD)])
    ng = gate(ax, "not", 0.8, yD, n=1, L=0.6, h=0.5)
    wire(ax, [(0.4, yD), ng["in"][0]]); wire(ax, [ng["out"], f0["D"]])
    xg = gate(ax, "xor", 5.6, yD, inputs_y=[yD + 0.25, yD - 0.25], L=1.2)
    wire(ax, [(xq0, yD), (xq0, yD - 0.25), xg["in"][1]])
    wire(ax, [xg["out"], f1["D"]])
    xq1 = f1["Q"][0] + 0.6
    wire(ax, [f1["Q"], (xq1 + 0.4, yD)]); dot(ax, xq1, yD)
    wire(ax, [(xq1, yD), (xq1, 3.6), (5.0, 3.6), (5.0, yD + 0.25), xg["in"][0]])
    text(ax, xq0 - 0.15, 2.35, "Q0", color=S.accent, ha="right")
    text(ax, xq1 + 0.75, yD + 0.35, "Q1", color=S.accent)
    ax.set_xlim(-0.6, 11.6); ax.set_ylim(-1.3, 4.0)
    save(fig, P("t13"))
    ffs = {"Q1": (lambda q, x: XOR(q["Q1"], q["Q0"]), lambda q, x: x["C"]),
           "Q0": (lambda q, x: NOT(q["Q0"]), lambda q, x: x["C"])}
    C = clock(1.0, 6, 1.0, 0.35)
    tmark = 6.7
    fig, ax = new(9, 1.6)
    timing(ax, [("C", C)], 0, 7.0, tmark=tmark, xs=1.4, edges_of="C", mark_edges=False)
    save(fig, P("t13-C"))
    q, rows = edge_table(["Q1", "Q0"], ffs, {"C": C}, {"Q1": 0, "Q0": 0}, tmark, inputs=())
    log("T13:\n" + edge_md(["Q1", "Q0"], rows, inputs=(), q0={"Q1": 0, "Q0": 0}))


def t14():
    """D2 = X, D1 = Y2 AND X, D0 = Y1 OR Y0"""
    fig, ax = new(10, 3.8)
    yD = 1.9 * 0.72
    f2 = dff(ax, 1.5, 0); f1 = dff(ax, 6.6, 0); f0 = dff(ax, 11.4, 0)
    yC = -0.9
    wire(ax, [(0.0, yC), (11.05, yC)]); text(ax, -0.3, yC, "C")
    for f, last in ((f2, False), (f1, False), (f0, True)):
        xc = f["CL"][0] - 0.35
        wire(ax, [(xc, yC), (xc, f["CL"][1]), f["CL"]])
        if not last:
            dot(ax, xc, yC)
    # X
    wire(ax, [(0.0, yD), f2["D"]]); text(ax, -0.3, yD, "X")
    dot(ax, 0.6, yD)
    ga = gate(ax, "and", 4.8, yD, inputs_y=[yD + 0.25, yD - 0.25], L=1.2)
    wire(ax, [(0.6, yD), (0.6, 3.4), (4.2, 3.4), (4.2, yD + 0.25), ga["in"][0]])
    xq2 = f2["Q"][0] + 0.4
    wire(ax, [f2["Q"], (xq2, yD)]); dot(ax, xq2, yD)
    arrow(ax, xq2, yD, xq2, 2.6); text(ax, xq2 - 0.15, 2.75, "Y2", ha="right")
    wire(ax, [(xq2, yD), (xq2, yD - 0.25), ga["in"][1]])
    wire(ax, [ga["out"], f1["D"]])
    go = gate(ax, "or", 9.6, yD, inputs_y=[yD + 0.25, yD - 0.25], L=1.2)
    xq1 = f1["Q"][0] + 0.4
    wire(ax, [f1["Q"], (xq1, yD)]); dot(ax, xq1, yD)
    arrow(ax, xq1, yD, xq1, 2.6); text(ax, xq1 - 0.15, 2.75, "Y1", ha="right")
    wire(ax, [(xq1, yD), (xq1, yD - 0.25), go["in"][1]])
    wire(ax, [go["out"], f0["D"]])
    xq0 = f0["Q"][0] + 0.4
    wire(ax, [f0["Q"], (xq0 + 0.5, yD)]); dot(ax, xq0, yD)
    text(ax, xq0 + 0.9, yD, "Y0")
    wire(ax, [(xq0, yD), (xq0, 3.0), (9.15, 3.0), (9.15, yD + 0.25), go["in"][0]])
    ax.set_xlim(-0.6, 15.0); ax.set_ylim(-1.3, 3.8)
    save(fig, P("t14"))
    ffs = {"Y2": (lambda q, x: x["X"], lambda q, x: x["C"]),
           "Y1": (lambda q, x: AND(q["Y2"], x["X"]), lambda q, x: x["C"]),
           "Y0": (lambda q, x: OR(q["Y1"], q["Y0"]), lambda q, x: x["C"])}
    C = clock(1.0, 5, 1.0, 0.35)
    X = Wave(0, [0.6, 2.6, 3.6])
    tmark = 5.7
    fig, ax = new(10, 2.9)
    timing(ax, [("X", X), ("C", C)], 0, 6.0, tmark=tmark, xs=1.6, edges_of="C", mark_edges=False)
    save(fig, P("t14-przebiegi"))
    q, rows = edge_table(["Y2", "Y1", "Y0"], ffs, {"X": X, "C": C}, {"Y2": 0, "Y1": 0, "Y0": 0}, tmark)
    log("T14:\n" + edge_md(["Y2", "Y1", "Y0"], rows, q0={"Y2": 0, "Y1": 0, "Y0": 0}))


def t15():
    C = clock(1.0, 4, 1.0, 0.35)
    tmark = 4.75
    cands = {
        "a)": Wave(0, [1.6, 3.6]),            # próbki 0,1,1,0
        "b)": Wave(1, [1.55, 2.6]),           # próbki 1,0,1,1
        "c)": Wave(0, [1.6, 2.6, 3.6]),       # próbki 0,1,0,1
        "d)": Wave(1, [3.6, 4.5]),            # próbki 1,1,1,0, potem X=1 przed t
    }
    rows = [("X " + k, w) for k, w in cands.items()] + [("C", C)]
    fig, ax = new(10, 5.2)
    timing(ax, rows, 0, 5.0, tmark=tmark, xs=1.8, edges_of="C", mark_edges=False, y_gap=1.5, label_size=14)
    save(fig, P("t15"))
    for k, w in cands.items():
        q, r = edge_table(["Y2", "Y1", "Y0"], shift_ffs(), {"X": w, "C": C}, {"Y2": 0, "Y1": 0, "Y0": 0}, tmark)
        samples = [w.value(t) for t in C.rising()]
        log(f"T15 {k}: próbki X na zboczach {samples} -> Y2Y1Y0 = {q['Y2']}{q['Y1']}{q['Y0']} = "
            f"{q['Y2'] * 4 + q['Y1'] * 2 + q['Y0']}")


def ff_2023(ax, names=("Q2", "Q1", "Q0")):
    """Przerysowany układ z testu 2023 (A): D2 = ¬Q0, CL2 = G; D1 = Q2, CL1 = Q2·¬G; D0 = Q1, CL0 = Q1·G"""
    n2, n1, n0 = (n[1:] for n in names)
    f2 = dff(ax, 1.5, 0, dlabel="D" + n2, qlabel="Q" + n2, cllabel="CL" + n2)
    f1 = dff(ax, 6.0, 0, dlabel="D" + n1, qlabel="Q" + n1, cllabel="CL" + n1)
    f0 = dff(ax, 10.5, 0, dlabel="D" + n0, qlabel="Q" + n0, cllabel="CL" + n0)
    yD, yC = f2["D"][1], f2["CL"][1]
    yG = -1.2
    wire(ax, [(0.0, yG), (8.5, yG)]); text(ax, -0.3, yG, "G")
    wire(ax, [(1.0, yG), (1.0, yC), f2["CL"]]); dot(ax, 1.0, yG)
    xq2 = f2["Q"][0] + 0.5
    wire(ax, [f2["Q"], f1["D"]]); dot(ax, xq2, yD)
    arrow(ax, xq2, yD, xq2, 3.2); text(ax, xq2 + 0.45, 3.1, names[0])
    ga = gate(ax, "and", 4.6, yC, inputs_y=[yC + 0.22, yC - 0.22], L=1.0, h=0.8)
    wire(ax, [(xq2, yD), (xq2, yC + 0.22), ga["in"][0]])
    nG = not_up(ax, 4.0, yG, h=0.55)
    wire(ax, [nG, (4.0, yC - 0.22), ga["in"][1]]); dot(ax, 4.0, yG)
    wire(ax, [ga["out"], f1["CL"]])
    xq1 = f1["Q"][0] + 0.5
    wire(ax, [f1["Q"], f0["D"]]); dot(ax, xq1, yD)
    arrow(ax, xq1, yD, xq1, 3.2); text(ax, xq1 + 0.45, 3.1, names[1])
    gb = gate(ax, "and", 9.1, yC, inputs_y=[yC + 0.22, yC - 0.22], L=1.0, h=0.8)
    wire(ax, [(xq1, yD), (xq1, yC + 0.22), gb["in"][0]])
    wire(ax, [(8.5, yG), (8.5, yC - 0.22), gb["in"][1]])
    wire(ax, [gb["out"], f0["CL"]])
    xq0 = f0["Q"][0] + 0.4
    wire(ax, [f0["Q"], (xq0, yD), (xq0, 2.7)]); dot(ax, xq0, 2.7)
    arrow(ax, xq0, 2.7, xq0, 3.2); text(ax, xq0 + 0.45, 3.1, names[2])
    wire(ax, [(xq0, 2.7), (0.6, 2.7), (0.6, 2.3)])
    nq = not_down(ax, 0.6, 2.3, h=0.5)
    wire(ax, [nq, (0.6, yD), f2["D"]])


def h1():
    fig, ax = new(10, 4.2)
    ff_2023(ax)
    ax.set_xlim(-0.6, 13.6); ax.set_ylim(-1.6, 3.6)
    save(fig, P("h1"))
    G = Wave(0, [1.0, 2.0, 3.0, 4.0, 5.0, 6.0])
    fig, ax = new(8, 1.8)
    timing(ax, [("G", G)], 0, 7.0, xs=1.2, extra_marks=[(0.5, "t₀"), (6.6, "t")], mark_edges=False)
    save(fig, P("h1-G"))
    ffs = {"Q2": (lambda q, x: NOT(q["Q0"]), lambda q, x: x["G"]),
           "Q1": (lambda q, x: q["Q2"], lambda q, x: AND(q["Q2"], NOT(x["G"]))),
           "Q0": (lambda q, x: q["Q1"], lambda q, x: AND(q["Q1"], x["G"]))}
    q, h = simulate(ffs, {"G": G}, {"Q0": 0, "Q1": 0, "Q2": 0}, verbose=True)
    for t, who, qq in h:
        log(f"H1: t={t} zbocze CL w {who} -> Q2Q1Q0 = {qq['Q2']}{qq['Q1']}{qq['Q0']}")
    log("H1 wynik:", q)


def h2():
    """licznik asynchroniczny: Di = NOT Qi, CL0 = C, CL1 = NOT Q0, CL2 = NOT Q1"""
    fig, ax = new(10, 3.8)
    xs = [1.5, 6.3, 11.1]
    fs = [dff(ax, x, 0) for x in xs]
    yD, yC = fs[0]["D"][1], fs[0]["CL"][1]
    wire(ax, [(0.0, yC), fs[0]["CL"]]); text(ax, -0.3, yC, "C")
    names = ["Q0", "Q1", "Q2"]
    for i, f in enumerate(fs):
        xq = f["Q"][0] + 0.5
        wire(ax, [f["Q"], (xq, yD)]); dot(ax, xq, yD)
        # sprzężenie przez NOT do D
        xl = f["D"][0] - 1.3
        wire(ax, [(xq, yD), (xq, 2.9), (xl, 2.9), (xl, yD)])
        ng = gate(ax, "not", xl + 0.3, yD, n=1, L=0.6, h=0.45)
        wire(ax, [(xl, yD), ng["in"][0]]); wire(ax, [ng["out"], f["D"]])
        arrow(ax, xq, 2.9, xq, 3.5); text(ax, xq + 0.45, 3.45, names[i])
        dot(ax, xq, 2.9)
        if i < 2:
            # ¬Q do zegara następnego
            nx = fs[i + 1]["CL"][0] - 1.15
            wire(ax, [(xq, yD), (xq, yC), (nx - 0.3, yC)]) if False else None
            wire(ax, [(xq, yD), (xq, -0.6), (nx - 0.5, -0.6), (nx - 0.5, yC)])
            ng2 = gate(ax, "not", nx, yC, n=1, L=0.6, h=0.45)
            wire(ax, [(nx - 0.5, yC), ng2["in"][0]]); wire(ax, [ng2["out"], fs[i + 1]["CL"]])
    ax.set_xlim(-0.6, 14.2); ax.set_ylim(-1.0, 3.9)
    save(fig, P("h2"))
    ffs = {"Q0": (lambda q, x: NOT(q["Q0"]), lambda q, x: x["C"]),
           "Q1": (lambda q, x: NOT(q["Q1"]), lambda q, x: NOT(q["Q0"])),
           "Q2": (lambda q, x: NOT(q["Q2"]), lambda q, x: NOT(q["Q1"]))}
    C = clock(1.0, 6, 1.0, 0.35)
    tmark = 6.7
    fig, ax = new(9, 1.6)
    timing(ax, [("C", C)], 0, 7.0, tmark=tmark, xs=1.4, edges_of="C", mark_edges=False)
    save(fig, P("h2-C"))
    q, h = simulate(ffs, {"C": C}, {"Q0": 0, "Q1": 0, "Q2": 0})
    for t, who, qq in h:
        log(f"H2: t={t}: przełączają się {who} -> Q2Q1Q0 = {qq['Q2']}{qq['Q1']}{qq['Q0']}")
    log("H2 wynik:", q, "=", q["Q2"] * 4 + q["Q1"] * 2 + q["Q0"])


def h3():
    """LFSR: D2 = Y1 XOR Y0, D1 = Y2, D0 = Y1; start 001"""
    fig, ax = new(10, 3.9)
    xs_ = [2.7, 5.9, 9.1]
    ffp = [dff(ax, x, 0) for x in xs_]
    yD = ffp[0]["D"][1]
    yC_ = -0.9
    for i, p in enumerate(ffp):
        xc = p["CL"][0] - 0.35
        wire(ax, [(xc, yC_), (xc, p["CL"][1]), p["CL"]])
        if i < 2:
            dot(ax, xc, yC_)
    wire(ax, [(0.0, yC_), (ffp[2]["CL"][0] - 0.35, yC_)]); text(ax, -0.3, yC_, "C")
    xg = gate(ax, "xor", 1.0, yD, inputs_y=[yD + 0.25, yD - 0.25], L=1.0)
    wire(ax, [xg["out"], ffp[0]["D"]])
    xo = [p["Q"][0] + 0.45 for p in ffp]
    wire(ax, [ffp[0]["Q"], ffp[1]["D"]]); dot(ax, xo[0], yD)
    wire(ax, [ffp[1]["Q"], ffp[2]["D"]]); dot(ax, xo[1], yD)
    wire(ax, [ffp[2]["Q"], (xo[2], yD)]); dot(ax, xo[2], yD)
    # Y2: krótka strzałka w górę
    arrow(ax, xo[0], yD, xo[0], 2.2); text(ax, xo[0] + 0.4, 2.15, "Y2")
    # Y1: w górę do 2.6 i w lewo do górnego wejścia XOR
    wire(ax, [(xo[1], yD), (xo[1], 2.6), (0.35, 2.6), (0.35, yD + 0.25), xg["in"][0]])
    text(ax, xo[1] + 0.4, 2.15, "Y1")
    # Y0: strzałka w prawo + w górę do 3.1 i w lewo do dolnego wejścia XOR
    arrow(ax, xo[2], yD, xo[2] + 0.9, yD); text(ax, xo[2] + 1.3, yD, "Y0")
    wire(ax, [(xo[2], yD), (xo[2], 3.1), (-0.1, 3.1), (-0.1, yD - 0.25), xg["in"][1]])
    ax.set_xlim(-0.7, 12.9); ax.set_ylim(-1.3, 3.4)
    save(fig, P("h3"))
    ffs = {"Y2": (lambda q, x: XOR(q["Y1"], q["Y0"]), lambda q, x: x["C"]),
           "Y1": (lambda q, x: q["Y2"], lambda q, x: x["C"]),
           "Y0": (lambda q, x: q["Y1"], lambda q, x: x["C"])}
    C = clock(1.0, 5, 1.0, 0.35)
    tmark = 5.7
    fig, ax = new(9, 1.6)
    timing(ax, [("C", C)], 0, 6.0, tmark=tmark, xs=1.6, edges_of="C", mark_edges=False)
    save(fig, P("h3-C"))
    q0 = {"Y2": 0, "Y1": 0, "Y0": 1}
    q, rows = edge_table(["Y2", "Y1", "Y0"], ffs, {"C": C}, q0, tmark, inputs=())
    log("H3:\n" + edge_md(["Y2", "Y1", "Y0"], rows, inputs=(), q0=q0))


def h4():
    """bramkowany zegar: CL = C AND E; D1 = X, D0 = Y1"""
    fig, ax = new(9, 3.6)
    f1 = dff(ax, 3.6, 0); f0 = dff(ax, 7.6, 0)
    yD, yC = f1["D"][1], f1["CL"][1]
    wire(ax, [(0, yD), f1["D"]]); text(ax, -0.3, yD, "X")
    ga = gate(ax, "and", 1.0, -0.9, inputs_y=[-0.65, -1.15], L=1.1)
    wire(ax, [(0, -0.65), ga["in"][0]]); text(ax, -0.3, -0.65, "C")
    wire(ax, [(0, -1.15), ga["in"][1]]); text(ax, -0.3, -1.15, "E")
    xb = 3.2
    wire(ax, [ga["out"], (xb, -0.9), (7.2, -0.9)])
    wire(ax, [(xb, -0.9), (xb, yC), f1["CL"]]); dot(ax, xb, -0.9)
    wire(ax, [(7.2, -0.9), (7.2, yC), f0["CL"]])
    xq1 = f1["Q"][0] + 0.5
    wire(ax, [f1["Q"], f0["D"]]); dot(ax, xq1, yD)
    arrow(ax, xq1, yD, xq1, 2.7); text(ax, xq1 + 0.45, 2.7, "Y1")
    xq0 = f0["Q"][0] + 0.4
    wire(ax, [f0["Q"], (xq0, yD)]); arrow(ax, xq0, yD, xq0, 2.7); text(ax, xq0 + 0.45, 2.7, "Y0")
    text(ax, 2.6, -0.55, "CL", size=11, color=S.accent, weight="normal")
    ax.set_xlim(-0.6, 10.8); ax.set_ylim(-1.6, 3.1)
    save(fig, P("h4"))
    C = clock(1.0, 5, 1.0, 0.5)
    E = Wave(1, [1.7, 3.25])         # E = 0 na zboczach 2 i 3; E wraca do 1 w 3.25, gdy C = 1
    X = Wave(0, [0.6, 1.6, 2.75])    # X: 1 na zboczu 1, 0 na zboczu 2, 1 od 2.75 (w połowie niskiego stanu C)
    tmark = 3.8
    fig, ax = new(10, 3.6)
    timing(ax, [("X", X), ("C", C), ("E", E)], 0, 6.1, tmark=tmark, xs=1.6, edges_of="C", mark_edges=False)
    save(fig, P("h4-przebiegi"))
    ffs = {"Y1": (lambda q, x: x["X"], lambda q, x: AND(x["C"], x["E"])),
           "Y0": (lambda q, x: q["Y1"], lambda q, x: AND(x["C"], x["E"]))}
    q, h = simulate(ffs, {"X": X, "C": C, "E": E}, {"Y1": 0, "Y0": 0}, t_end=tmark)
    for t, who, qq in h:
        log(f"H4: t={t}: X={X.value(t)} C={C.value(t)} E={E.value(t)} -> Y1Y0 = {qq['Y1']}{qq['Y0']}")
    log("H4 wynik:", q, "=", q["Y1"] * 2 + q["Y0"])
    # dla porównania: bez bramkowania (zbocza samego C)
    q2, h2_ = simulate({"Y1": (lambda q, x: x["X"], lambda q, x: x["C"]),
                        "Y0": (lambda q, x: q["Y1"], lambda q, x: x["C"])}, {"X": X, "C": C}, {"Y1": 0, "Y0": 0},
                       t_end=tmark)
    log("H4 (gdyby CL = C):", q2)
    # gdyby ktoś uznał, że E tylko blokuje zbocza C (bez zbocza od E)
    q3 = {"Y1": 0, "Y0": 0}
    for t in C.rising():
        if t <= tmark and E.value(t) == 1:
            q3 = {"Y1": X.value(t), "Y0": q3["Y1"]}
    log("H4 (gdyby liczyć tylko zbocza C przy E=1):", q3)


def h5():
    """2 przerzutniki z multiplekserami: X=1 -> licznik Johnsona (D1 = ¬Y0, D0 = Y1), X=0 -> pamiętaj"""
    fig, ax = new(10, 4.2)
    m1 = mux2(ax, 2.2, 0.25 + 0.72 * 1.9 - 0.8, w=1.5, h=1.6)
    m0 = mux2(ax, 7.6, 0.25 + 0.72 * 1.9 - 0.8, w=1.5, h=1.6)
    f1 = dff(ax, 4.6, 0.25)
    f0 = dff(ax, 10.0, 0.25)
    # wyjście mux -> D (z dopasowaniem wysokości)
    for m, f in ((m1, f1), (m0, f0)):
        wire(ax, [m["_Y"], f["D"]])
    # zegar
    yC = -0.9
    wire(ax, [(0, yC), (9.7, yC)]); text(ax, -0.3, yC, "C")
    wire(ax, [(4.3, yC), (4.3, f1["CL"][1]), f1["CL"]]); dot(ax, 4.3, yC)
    wire(ax, [(9.7, yC), (9.7, f0["CL"][1]), f0["CL"]])
    # X -> adresy
    yX = -0.35
    wire(ax, [(0, yX), (m0["_A"][0], yX), m0["_A"]]); text(ax, -0.3, yX, "X")
    wire(ax, [(m1["_A"][0], yX), m1["_A"]]); dot(ax, m1["_A"][0], yX)
    # Y1
    xq1 = f1["Q"][0] + 0.4
    yq = f1["Q"][1]
    wire(ax, [f1["Q"], (xq1, yq)]); dot(ax, xq1, yq)
    wire(ax, [(xq1, yq), (xq1, 3.0), (1.7, 3.0), (1.7, m1["D0"][1]), m1["D0"]])       # pamiętaj
    wire(ax, [(xq1, yq), (7.0, yq), (7.0, m0["D1"][1]), m0["D1"]])                    # przesuń
    dot(ax, xq1, 3.0); arrow(ax, xq1, 3.0, xq1, 3.6); text(ax, xq1 + 0.45, 3.55, "Y1")
    # Y0
    xq0 = f0["Q"][0] + 0.4
    wire(ax, [f0["Q"], (xq0, yq)]); dot(ax, xq0, yq)
    wire(ax, [(xq0, yq), (xq0, 2.6), (7.2, 2.6), (7.2, m0["D0"][1]), m0["D0"]])
    dot(ax, xq0, 2.6)
    wire(ax, [(xq0, 2.6), (xq0, 3.9), (0.4, 3.9), (0.4, m1["D1"][1])])
    ng = gate(ax, "not", 0.9, m1["D1"][1], n=1, L=0.55, h=0.42)
    wire(ax, [(0.4, m1["D1"][1]), ng["in"][0]]); wire(ax, [ng["out"], m1["D1"]])
    text(ax, xq0 + 0.45, 1.75, "Y0")
    ax.set_xlim(-0.6, 13.2); ax.set_ylim(-1.3, 4.2)
    save(fig, P("h5"))
    ffs = {"Y1": (lambda q, x: mux([q["Y1"], NOT(q["Y0"])], x["X"]), lambda q, x: x["C"]),
           "Y0": (lambda q, x: mux([q["Y0"], q["Y1"]], x["X"]), lambda q, x: x["C"])}
    C = clock(1.0, 6, 1.0, 0.35)
    X = Wave(1, [2.6, 3.6, 4.6])      # X na zboczach: 1,1,0,1,0,0
    tmark = 6.7
    fig, ax = new(10, 2.9)
    timing(ax, [("X", X), ("C", C)], 0, 7.0, tmark=tmark, xs=1.4, edges_of="C", mark_edges=False)
    save(fig, P("h5-przebiegi"))
    q, rows = edge_table(["Y1", "Y0"], ffs, {"X": X, "C": C}, {"Y1": 0, "Y0": 0}, tmark)
    log("H5:\n" + edge_md(["Y1", "Y0"], rows, q0={"Y1": 0, "Y0": 0}))


def t10():
    for A, B in ((5, 6), (9, 8), (6, 7), (11, 6)):
        s, c, val = adder4(A, B)
        log(f"T10: A={A}={bits(A, 4)} B={B}={bits(B, 4)}: przeniesienia C0..C3={c}, S3..S0={''.join(map(str, s))}"
            f" (={int(''.join(map(str, s)), 2)}), C3={c[3]}, suma 5-bitowa={val}")


def r1():
    for b in ("110", "011", "101", "1010", "1111"):
        log(f"R1: {b} -> {int(b, 2)}")
    for n in (7, 12, 5):
        log(f"R1: {n} -> {bin(n)[2:]}")


def r2():
    for A, B in ((1, 0), (1, 1), (0, 0)):
        log(f"R2: A={A} B={B}: NOT A={NOT(A)} AND={AND(A, B)} OR={OR(A, B)} NAND={NAND(A, B)} NOR={NOR(A, B)} "
            f"XOR={XOR(A, B)}")


def r4():
    log("R4: półsumator(1,1) -> (C0,S0) =", half_adder(1, 1), " półsumator(0,1) ->", half_adder(0, 1))
    for a, b, c in ((1, 0, 1), (1, 1, 1), (0, 1, 0)):
        log(f"R4: sumator({a},{b},{c}) -> (C1,S) =", full_adder(a, b, c))


def r7():
    for a, b, x in ((1, 1, 0), (1, 0, 1), (1, 1, 1), (0, 1, 1)):
        log(f"R7: Toffoli{(a, b, x)} -> {toffoli(a, b, x)}")


if __name__ == "__main__":
    r1(); r2(); r3(); r4(); r5(); r6(); r7()
    t1(); t2(); t3(); t4(); t5(); t6(); t7(); t8(); t9(); t10(); t11(); t12(); t13(); t14(); t15()
    h1(); h2(); h3(); h4(); h5(); h6()
    with open(os.path.join(HERE, "wyniki.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(LOG) + "\n")
    print("OK")
