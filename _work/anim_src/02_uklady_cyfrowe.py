# -*- coding: utf-8 -*-
"""Animacja do rozdziału 02 — Układy cyfrowe: bramki → przerzutnik D → zadanie z testu 2025 zbocze po zboczu."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from mdanim import *
from matplotlib.path import Path
from matplotlib.patches import PathPatch, Circle, Rectangle, Polygon

# ====================================================================== rysowanie (ciemny motyw)
FG = "#eceef5"
BLUE = "#78aafa"
RED = "#f38096"
GREEN = "#82d68c"
YEL = "#f9d678"
GRAY = "#9aa0b8"
LW = 2.2
FS = 17


def wire(ax, pts, color=FG, lw=LW, ls="-", z=2):
    ax.plot([p[0] for p in pts], [p[1] for p in pts], color=color, lw=lw, ls=ls, solid_capstyle="round", zorder=z)


def dot(ax, x, y, color=FG, r=0.09):
    ax.add_patch(Circle((x, y), r, color=color, zorder=5))


def txt(ax, x, y, s, size=FS, color=FG, ha="center", va="center", weight="bold"):
    ax.text(x, y, s, fontsize=size, color=color, ha=ha, va=va, weight=weight, zorder=6)


def arrow(ax, x0, y0, x1, y1, color=FG):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=LW, shrinkA=0, shrinkB=0, mutation_scale=16),
                zorder=4)


def gate(ax, kind, x, y, L=1.3, h=1.0, inputs_y=None, color=FG):
    """(x, y) = środek lewej krawędzi korpusu. Zwraca {'in': [...], 'out': (x, y)}."""
    stub = 0.3
    if inputs_y is None:
        inputs_y = [y] if kind == "not" else [y + 0.27, y - 0.27]
    ins = []
    if kind in ("and", "nand"):
        w = L - h / 2
        k, r, cx = 0.5523 * h / 2, h / 2, x + w
        verts = [(x, y - r), (cx, y - r), (cx + k, y - r), (cx + r, y - k), (cx + r, y),
                 (cx + r, y + k), (cx + k, y + r), (cx, y + r), (x, y + r), (x, y - r)]
        codes = [Path.MOVETO, Path.LINETO] + [Path.CURVE4] * 6 + [Path.LINETO, Path.CLOSEPOLY]
        ax.add_patch(PathPatch(Path(verts, codes), fc="none", ec=color, lw=LW, zorder=3))
        for yi in inputs_y:
            wire(ax, [(x - stub, yi), (x, yi)], color)
            ins.append((x - stub, yi))
        out = (cx + r, y)
    elif kind in ("or", "nor", "xor"):
        x0 = x + (0.22 if kind == "xor" else 0)
        cb = 0.28 * h
        verts = [(x0, y + h / 2), (x0 + 0.55 * L, y + h / 2), (x0 + 0.85 * L, y + 0.25 * h), (x0 + L, y),
                 (x0 + 0.85 * L, y - 0.25 * h), (x0 + 0.55 * L, y - h / 2), (x0, y - h / 2), (x0 + cb, y),
                 (x0, y + h / 2)]
        codes = [Path.MOVETO] + [Path.CURVE4] * 6 + [Path.CURVE3, Path.CURVE3]
        ax.add_patch(PathPatch(Path(verts, codes), fc="none", ec=color, lw=LW, zorder=3))
        if kind == "xor":
            ax.add_patch(PathPatch(Path([(x, y + h / 2), (x + cb, y), (x, y - h / 2)],
                                        [Path.MOVETO, Path.CURVE3, Path.CURVE3]), fc="none", ec=color, lw=LW,
                                   zorder=3))
        for yi in inputs_y:
            s = (y + h / 2 - yi) / h
            wire(ax, [(x - stub, yi), (x + 2 * s * (1 - s) * cb, yi)], color)
            ins.append((x - stub, yi))
        out = (x0 + L, y)
    else:  # not
        ax.add_patch(Polygon([(x, y + 0.4), (x, y - 0.4), (x + L * 0.75, y)], closed=True, fc="none", ec=color,
                             lw=LW, zorder=3))
        wire(ax, [(x - stub, y), (x, y)], color)
        ins.append((x - stub, y))
        out = (x + L * 0.75, y)
    if kind in ("nand", "nor", "not"):
        ax.add_patch(Circle((out[0] + 0.11, out[1]), 0.11, fc="none", ec=color, lw=LW, zorder=4))
        out = (out[0] + 0.22, out[1])
    wire(ax, [out, (out[0] + stub, out[1])], color)
    return {"in": ins, "out": (out[0] + stub, out[1])}


def dff(ax, x, y, w=1.8, h=1.9, color=FG):
    ax.add_patch(Rectangle((x, y), w, h, fc="none", ec=color, lw=LW, zorder=3))
    yD, yC = y + h * 0.72, y + h * 0.28
    txt(ax, x + 0.12, yD, "D", ha="left", color=color)
    txt(ax, x + w - 0.12, yD, "Q", ha="right", color=color)
    ax.add_patch(Polygon([(x, yC + 0.2), (x + 0.25, yC), (x, yC - 0.2)], closed=False, fc="none", ec=color,
                         lw=LW * 0.9, zorder=4))
    txt(ax, x + 0.3, yC, "CL", ha="left", size=FS * 0.85, color=color)
    return {"D": (x, yD), "CL": (x, yC), "Q": (x + w, yD)}


class Wave:
    def __init__(self, init, toggles):
        self.init, self.toggles = init, sorted(toggles)

    def value(self, t):
        v = self.init
        for tt in self.toggles:
            if tt <= t:
                v = 1 - v
        return v

    def rising(self):
        out, v = [], self.init
        for tt in self.toggles:
            if v == 0:
                out.append(tt)
            v = 1 - v
        return out


def clock(first, n, period=1.0, high=0.35):
    tg = []
    for k in range(n):
        tg += [first + k * period, first + k * period + high]
    return Wave(0, tg)


def timing(ax, rows, t0, t1, xs=1.0, edges=(), hl=None, done=None, tmark=None, numbers=True, y_gap=1.5,
           amp=0.8, colors=None, label_size=FS):
    """rows: (nazwa, Wave) od góry; edges: chwile zboczy do zaznaczenia; hl: numer zbocza podświetlonego;
    done: zbocza <= done rysowane normalnie, późniejsze blado."""
    T = lambda t: (t - t0) * xs
    for i, (name, w) in enumerate(rows):
        yb = -i * y_gap
        v = w.value(t0)
        pts = [(T(t0), yb + amp * v)]
        for tt in w.toggles:
            if t0 < tt < t1:
                pts.append((T(tt), yb + amp * v))
                v = 1 - v
                pts.append((T(tt), yb + amp * v))
        pts.append((T(t1), yb + amp * v))
        col = (colors or {}).get(name, FG)
        wire(ax, pts, col, lw=LW)
        txt(ax, T(t0) - 0.25, yb + amp / 2, name, ha="right", size=label_size, color=col)
    ybot = -(len(rows) - 1) * y_gap
    for k, t in enumerate(edges, 1):
        if hl == k:
            col, lw = YEL, LW * 1.3
        elif done is not None and k > done:
            col, lw = "#4a5070", LW * 0.6
        else:
            col, lw = BLUE, LW * 0.7
        wire(ax, [(T(t), ybot - 0.35), (T(t), amp + 0.25)], col, lw=lw, ls="--", z=1)
        if numbers:
            txt(ax, T(t), amp + 0.6, str(k), size=label_size * 0.95, color=col)
    if tmark is not None:
        wire(ax, [(T(tmark), ybot - 0.45), (T(tmark), amp + 0.25)], GRAY, lw=1.4, ls=":", z=1)
        txt(ax, T(tmark), ybot - 0.85, "t", size=label_size, color=FG)


def frame(ax, xlim, ylim):
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)


# ---------------------------------------------------------------------- rysunki
def gates_basic(fig, ax):
    for i, (kind, name, f) in enumerate([("and", "AND", "A·B"), ("or", "OR", "A+B"), ("not", "NOT", "¬A")]):
        x = i * 4.2
        g = gate(ax, kind, x + 0.8, 0)
        for (px, py), lab in zip(g["in"], ["A", "B"] if kind != "not" else ["A"]):
            wire(ax, [(px - 0.5, py), (px, py)])
            txt(ax, px - 0.75, py, lab, size=15)
        txt(ax, g["out"][0] + 0.3, 0, "Y", size=15)
        txt(ax, x + 1.5, 1.0, name, size=19, color=BLUE)
        txt(ax, x + 1.5, -1.0, "Y = " + f, size=16, color=YEL, weight="normal")
    frame(ax, (-0.3, 12.2), (-1.4, 1.4))


def gates_neg(fig, ax):
    for i, (kind, name, f) in enumerate([("nand", "NAND", "¬(A·B)"), ("nor", "NOR", "¬(A+B)"),
                                          ("xor", "XOR", "1, gdy różne")]):
        x = i * 4.4
        g = gate(ax, kind, x + 0.8, 0)
        for (px, py), lab in zip(g["in"], ["A", "B"]):
            wire(ax, [(px - 0.5, py), (px, py)])
            txt(ax, px - 0.75, py, lab, size=15)
        txt(ax, g["out"][0] + 0.3, 0, "Y", size=15)
        txt(ax, x + 1.6, 1.0, name, size=19, color=BLUE)
        txt(ax, x + 1.6, -1.0, f, size=16, color=YEL, weight="normal")
    frame(ax, (-0.3, 12.9), (-1.4, 1.4))


def furtki_fig(fig, ax):
    cases = [("and", "0", "0", RED, "AND z 0 → zawsze 0"), ("and", "1", "A", GREEN, "AND z 1 → przepuszcza A"),
             ("or", "1", "1", RED, "OR z 1 → zawsze 1"), ("or", "0", "A", GREEN, "OR z 0 → przepuszcza A")]
    for i, (kind, ctrl, out, col, lab) in enumerate(cases):
        x = (i % 2) * 8.0
        y = -(i // 2) * 2.4
        g = gate(ax, kind, x + 1.2, y)
        wire(ax, [(g["in"][0][0] - 0.5, g["in"][0][1]), g["in"][0]])
        txt(ax, g["in"][0][0] - 0.75, g["in"][0][1], "A", size=16)
        wire(ax, [(g["in"][1][0] - 0.5, g["in"][1][1]), g["in"][1]], col)
        txt(ax, g["in"][1][0] - 0.75, g["in"][1][1], ctrl, size=17, color=col)
        txt(ax, g["out"][0] + 0.35, y, out, size=19, color=col)
        txt(ax, g["out"][0] + 0.9, y, lab, size=15, color=FG, weight="normal", ha="left")
    frame(ax, (-0.3, 15.6), (-3.2, 0.8))


def circuit(stage):
    """P = NAND(A,B), R = OR(B,C), Z = AND(P,R); wejścia A=1, B=1, C=0; stage = ile przewodów już policzono."""
    def draw(fig, ax):
        g1 = gate(ax, "nand", 3.0, 3.0, L=1.4, inputs_y=[3.3, 2.7])
        g2 = gate(ax, "or", 3.0, 1.0, L=1.4, inputs_y=[1.3, 0.7])
        g3 = gate(ax, "and", 7.0, 2.0, L=1.4, inputs_y=[2.3, 1.7])
        wire(ax, [(0.6, 3.3), g1["in"][0]])
        wire(ax, [(0.6, 2.4), (1.8, 2.4), (1.8, 2.7), g1["in"][1]])
        wire(ax, [(1.8, 2.4), (1.8, 1.3), g2["in"][0]]); dot(ax, 1.8, 2.4)
        wire(ax, [(0.6, 0.7), g2["in"][1]])
        for y, n, v in ((3.3, "A", 1), (2.4, "B", 1), (0.7, "C", 0)):
            txt(ax, 0.3, y, n)
            txt(ax, -0.4, y, str(v), color=YEL, size=19)
        wire(ax, [g1["out"], (5.6, 3.0), (5.6, 2.3), g3["in"][0]])
        wire(ax, [g2["out"], (5.6, 1.0), (5.6, 1.7), g3["in"][1]])
        wire(ax, [g3["out"], (9.4, 2.0)])
        txt(ax, 3.7, 3.85, "NAND", size=13, color=BLUE, weight="normal")
        txt(ax, 3.7, 1.85, "OR", size=13, color=BLUE, weight="normal")
        txt(ax, 7.7, 2.85, "AND", size=13, color=BLUE, weight="normal")
        txt(ax, 9.7, 2.0, "Z")
        txt(ax, 5.15, 3.3, "P" + (" = 0" if stage >= 1 else ""), color=GREEN if stage >= 1 else RED, size=17)
        txt(ax, 5.15, 0.65, "R" + (" = 1" if stage >= 2 else ""), color=GREEN if stage >= 2 else RED, size=17)
        if stage >= 3:
            txt(ax, 10.6, 2.0, "= 0", color=GREEN, size=19)
        frame(ax, (-0.8, 11.4), (0.2, 4.1))
    return draw


def dff_symbol(fig, ax):
    p = dff(ax, 2.0, 0)
    wire(ax, [(0.8, p["D"][1]), p["D"]]); txt(ax, 0.2, p["D"][1], "dane", size=14, color=BLUE, weight="normal")
    wire(ax, [(0.8, p["CL"][1]), p["CL"]]); txt(ax, 0.2, p["CL"][1], "zegar", size=14, color=BLUE,
                                                 weight="normal")
    wire(ax, [p["Q"], (4.8, p["Q"][1])]); txt(ax, 5.6, p["Q"][1], "wyjście", size=14, color=BLUE, weight="normal")
    txt(ax, 2.9, -0.5, "trójkącik przy CL = reaguje na zbocze", size=14, color=YEL, weight="normal")
    frame(ax, (-0.8, 6.8), (-0.9, 2.2))


def clock_fig(fig, ax):
    C = clock(1.0, 4, 1.4, 0.7)
    timing(ax, [("C", C)], 0, 6.4, xs=1.4, edges=C.rising(), numbers=False)
    for t in C.rising():
        arrow(ax, t * 1.4, 0.15, t * 1.4, 0.65, GREEN)
    txt(ax, 1.4 * 2.4 + 0.5, 1.35, "zbocza narastające: 0 → 1", size=14, color=GREEN, weight="normal")
    frame(ax, (-1.2, 9.4), (-0.6, 1.7))


CLd = clock(1.0, 3, 1.0, 0.5)
Dd = Wave(1, [0.8, 1.2, 1.35, 2.25, 3.2])
Qd = Wave(0, [3.0])


def dff_timing(upto):
    def draw(fig, ax):
        q_now = Wave(0, [3.0]) if upto >= 3 else Wave(0, [])
        rows = [("CL", CLd), ("D", Dd)]
        timing(ax, rows, 0, 3.9, xs=2.2, edges=CLd.rising(), hl=upto, done=upto, y_gap=1.5)
        # Q rysujemy tylko do ostatniego przetworzonego zbocza
        tend = [1.0, 2.0, 3.0][upto - 1] + 0.45
        yb = -3.0
        v = 0
        pts = [(0, yb)]
        for tt in q_now.toggles:
            if tt < tend:
                pts += [(tt * 2.2, yb + 0.8 * v), (tt * 2.2, yb + 0.8 * (1 - v))]
                v = 1 - v
        pts.append((tend * 2.2, yb + 0.8 * v))
        wire(ax, pts, GREEN)
        txt(ax, -0.25, yb + 0.4, "Q", ha="right", color=GREEN)
        for k, t in enumerate([1.0, 2.0, 3.0], 1):
            if k <= upto:
                txt(ax, t * 2.2 + 0.45, -1.95 + 0.0, "D=" + str(Dd.value(t - 0.01)), size=13, color=YEL,
                    weight="normal")
        frame(ax, (-1.2, 8.9), (-3.7, 1.6))
    return draw


def shift_circuit(fig, ax):
    yC = -0.9
    ps = []
    for i in range(3):
        x = 1.0 + i * 3.2
        p = dff(ax, x, 0)
        ps.append(p)
        wire(ax, [(x - 0.35, yC), (x - 0.35, p["CL"][1]), p["CL"]])
        if i < 2:
            dot(ax, x - 0.35, yC)
    wire(ax, [(0, yC), (ps[2]["CL"][0] - 0.35, yC)]); txt(ax, -0.3, yC, "C")
    wire(ax, [(0, ps[0]["D"][1]), ps[0]["D"]]); txt(ax, -0.3, ps[0]["D"][1], "X")
    for i, n in enumerate(["Y2", "Y1", "Y0"]):
        q = ps[i]["Q"]
        xo = q[0] + 0.45
        if i < 2:
            wire(ax, [q, ps[i + 1]["D"]]); dot(ax, xo, q[1])
        else:
            wire(ax, [q, (xo, q[1])])
        arrow(ax, xo, q[1], xo, q[1] + 1.0)
        txt(ax, xo + 0.4, q[1] + 1.05, n, color=YEL)
    frame(ax, (-0.7, 11.3), (-1.3, 2.7))


C25 = clock(1.0, 5, 1.0, 0.35)
X25 = Wave(0, [0.65, 3.65, 4.65, 5.65])
T25 = 6.15


def timing25(hl=None, done=None, edges=True):
    def draw(fig, ax):
        timing(ax, [("X", X25), ("C", C25)], 0, 6.4, xs=1.45, edges=C25.rising() if edges else (), hl=hl,
               done=done, tmark=T25, y_gap=1.6)
        frame(ax, (-1.0, 9.6), (-2.7, 1.7))
    return draw


# stany po kolejnych zboczach (policzone symulatorem w _work/check/02/testy.py)
STANY = [("1", "1", "100"), ("2", "1", "110"), ("3", "1", "111"), ("4", "0", "011"), ("5", "1", "101")]


def tabela(k):
    rows = [["zbocze", "X", "Y2", "Y1", "Y0", "liczba"], ["start", "–", "0", "0", "0", "0"]]
    colors = {}
    for i in range(k):
        z, x, s = STANY[i]
        rows.append([z, x, s[0], s[1], s[2], str(int(s, 2))])
        if i == k - 1:
            for c in range(6):
                colors[(i + 2, c)] = "yellow"
    return Table(rows, size=24, colors=colors, id="tab")


def opis(k):
    if k == 0:
        return Text("start:  Y2 Y1 Y0 = 000", size=27, align="center", id="opis")
    prev = "000" if k == 1 else STANY[k - 2][2]
    z, x, cur = STANY[k - 1]
    return Text(f"zbocze {z}:  Y2 := X = [yellow]{x}[/],   Y1 := stare Y2 = [yellow]{prev[0]}[/],   "
                f"Y0 := stare Y1 = [yellow]{prev[1]}[/]", size=26, align="center", id="opis")


def wiersz(k):
    return Row([Figure(timing25(hl=k if k else None, done=k if k else None), w=7.6, h=3.6, id="tim"), tabela(k)], gap=30,
               valign="top", id="row")


# ====================================================================== film
v = Video("02-uklady-cyfrowe", "Układy cyfrowe")

# ---------------------------------------------------------------- 1. bramki
s = v.scene("Bit i bramki logiczne")
s.step("Komputer w środku liczy tylko na zerach i jedynkach. Jeden przewód niesie jeden bit: zero albo jeden.",
       add=Text("**Bit** = [yellow]0[/] albo [yellow]1[/]   —   niskie albo wysokie napięcie na przewodzie",
                size=28, align="center", id="bit"))
s.step("Bramka logiczna liczy z bitów na wejściach jeden bit na wyjściu. Trzy podstawowe bramki to end, or i not.",
       sub="Bramka logiczna liczy z bitów na wejściach jeden bit na wyjściu. Trzy podstawowe bramki to AND, OR i NOT.",
       add=Figure(gates_basic, w=11, h=2.6, id="g1"))
T1 = [["A", "B", "AND", "OR", "NOT A"], ["0", "0", "0", "0", "1"], ["0", "1", "0", "1", "1"],
      ["1", "0", "0", "1", "0"], ["1", "1", "1", "1", "0"]]
s.step("Bramka end daje jedynkę tylko wtedy, gdy oba wejścia są jedynkami. Bramka or daje jedynkę, "
       "gdy choć jedno wejście jest jedynką. Uwaga: jeden or jeden to też jeden.",
       sub="Bramka AND daje jedynkę tylko wtedy, gdy oba wejścia są jedynkami. Bramka OR daje jedynkę, "
           "gdy choć jedno wejście jest jedynką. Uwaga: 1 OR 1 to też 1.",
       add=Table(T1, size=24, colors={(4, 2): "green", (4, 3): "green"}, id="t1"))
s.step("Bramka not odwraca bit: z zera robi jedynkę, a z jedynki zero. Kółeczko na rysunku bramki zawsze "
       "oznacza właśnie negację.",
       sub="Bramka NOT odwraca bit: z zera robi jedynkę, a z jedynki zero. Kółeczko na rysunku bramki zawsze "
           "oznacza właśnie negację.",
       update=("t1", Table(T1, size=24, colors={(r, 4): "yellow" for r in range(1, 5)}, id="t1")))
T2 = [["A", "B", "NAND", "NOR", "XOR"], ["0", "0", "1", "1", "0"], ["0", "1", "1", "0", "1"],
      ["1", "0", "1", "0", "1"], ["1", "1", "0", "0", "0"]]
s.step("Z kółeczkiem powstają kolejne bramki. Nend to zanegowany end, a nor to zanegowany or. "
       "Iks or daje jedynkę wtedy, gdy wejścia są różne.",
       sub="Z kółeczkiem powstają kolejne bramki. NAND to zanegowany AND, a NOR to zanegowany OR. "
           "XOR daje jedynkę wtedy, gdy wejścia są różne.",
       clear=True,
       add=[Figure(gates_neg, w=11, h=2.6, id="g2"),
            Table(T2, size=24, colors={(2, 4): "green", (3, 4): "green"}, id="t2")])
s.step("Przydaje się sztuczka z furtką. End z zerem zawsze daje zero, a end z jedynką przepuszcza drugi sygnał. "
       "Or z jedynką zawsze daje jedynkę, a or z zerem przepuszcza drugi sygnał.",
       sub="Przydaje się sztuczka z furtką. AND z zerem zawsze daje zero, a AND z jedynką przepuszcza drugi sygnał. "
           "OR z jedynką zawsze daje jedynkę, a OR z zerem przepuszcza drugi sygnał.",
       clear=True,
       add=[Figure(furtki_fig, w=11.2, h=3.4, id="furtki"),
            Box("Na jednym wejściu AND widzisz 0? Wynik to 0 — reszty nie trzeba liczyć.", kind="info", size=26,
                id="furtkibox")])

# ---------------------------------------------------------------- 2. układ
s = v.scene("Jak policzyć wyjście układu")
s.step("Weźmy układ z trzech bramek. Wejście a równe jeden, wejście be równe jeden, wejście ce równe zero. "
       "Najpierw nazywamy przewody w środku układu: pe i er.",
       sub="Weźmy układ z trzech bramek. Wejście A równe 1, wejście B równe 1, wejście C równe 0. "
           "Najpierw nazywamy przewody w środku układu: P i R.",
       add=[Figure(circuit(0), w=10, h=3.6, id="circ"),
            Text("Przepis: nazwij przewody → licz od wejść do wyjścia, bramka po bramce", size=26,
                 align="center", id="przepis")])
s.step("Pe to wyjście bramki nend z wejść a i be. Jeden i jeden daje w bramce end jedynkę, więc nend daje zero.",
       sub="P to wyjście bramki NAND z wejść A i B. 1 i 1 daje w bramce AND jedynkę, więc NAND daje zero.",
       update=("circ", Figure(circuit(1), w=10, h=3.6, id="circ")))
s.step("Er to bramka or z wejść be i ce. Wejście be jest jedynką, więc er równa się jeden.",
       sub="R to bramka OR z wejść B i C. Wejście B jest jedynką, więc R = 1.",
       update=("circ", Figure(circuit(2), w=10, h=3.6, id="circ")))
s.step("Na końcu zet to end z pe i er. Zero i jeden daje zero. Tablica prawdy to ten sam rachunek "
       "powtórzony dla każdej kombinacji wejść.",
       sub="Na końcu Z to AND z P i R. 0 i 1 daje 0. Tablica prawdy to ten sam rachunek "
           "powtórzony dla każdej kombinacji wejść.",
       update=[("circ", Figure(circuit(3), w=10, h=3.6, id="circ")),
               ("przepis", Box("Z = 0.  Tablica prawdy: to samo dla wejść 000, 001, 010, …, 111", kind="ok",
                               size=26, id="przepis"))])

# ---------------------------------------------------------------- 3. przerzutnik D
s = v.scene("Przerzutnik D — pamięć na jeden bit")
s.step("Bramki niczego nie pamiętają. Do zapamiętania bitu służy przerzutnik de. Ma wejście danych de, "
       "wejście zegarowe ce el i wyjście ku.",
       sub="Bramki niczego nie pamiętają. Do zapamiętania bitu służy przerzutnik D. Ma wejście danych D, "
           "wejście zegarowe CL i wyjście Q.",
       add=Figure(dff_symbol, w=10, h=2.3, id="sym"))
s.step("Zegar to sygnał, który ciągle zmienia się z zera na jeden i z powrotem. Chwila zmiany z zera na jeden "
       "to zbocze narastające. Trójkącik przy wejściu ce el mówi, że przerzutnik reaguje właśnie na nie.",
       sub="Zegar to sygnał, który ciągle zmienia się z zera na jeden i z powrotem. Chwila zmiany z zera na jeden "
           "to zbocze narastające. Trójkącik przy wejściu CL mówi, że przerzutnik reaguje właśnie na nie.",
       add=Figure(clock_fig, w=9, h=2.0, id="clk"))
s.step("Zasada jest jedna. W chwili zbocza narastającego przerzutnik zapisuje: ku staje się równe de. "
       "Przez resztę czasu ku stoi w miejscu, cokolwiek dzieje się z de.",
       sub="Zasada jest jedna. W chwili zbocza narastającego przerzutnik zapisuje: Q staje się równe D. "
           "Przez resztę czasu Q stoi w miejscu, cokolwiek dzieje się z D.",
       add=Box("Na zboczu narastającym CL:   [yellow]Q := D[/]\nPoza tym Q się [yellow]nie zmienia[/]",
               kind="def", size=28, id="zasada"))
s.step("Zobaczmy to na wykresie. Na zboczu pierwszym de równa się zero, więc ku zostaje zerem. "
       "Krótki impuls de tuż po zboczu niczego nie zmienia.",
       sub="Zobaczmy to na wykresie. Na zboczu pierwszym D = 0, więc Q zostaje zerem. "
           "Krótki impuls D tuż po zboczu niczego nie zmienia.",
       clear=True,
       add=[Figure(dff_timing(1), w=9.5, h=4.2, id="dt"),
            Text("zbocze 1: D = 0  →  Q = 0", size=28, align="center", id="dtxt")])
s.step("Na zboczu drugim de też jest zerem, choć zaraz potem rośnie. Ku nadal równa się zero.",
       sub="Na zboczu drugim D też jest zerem, choć zaraz potem rośnie. Q nadal równa się zero.",
       update=[("dt", Figure(dff_timing(2), w=9.5, h=4.2, id="dt")),
               ("dtxt", Text("zbocze 2: D = 0  →  Q = 0", size=28, align="center", id="dtxt"))])
s.step("Na zboczu trzecim de równa się jeden, więc ku zmienia się na jeden i trzyma tę wartość, "
       "nawet gdy de potem spada.",
       sub="Na zboczu trzecim D = 1, więc Q zmienia się na jeden i trzyma tę wartość, "
           "nawet gdy D potem spada.",
       update=[("dt", Figure(dff_timing(3), w=9.5, h=4.2, id="dt")),
               ("dtxt", Text("zbocze 3: D = [green]1[/]  →  Q = [green]1[/]", size=28, align="center",
                             id="dtxt"))])
s.step("Gdy przerzutników jest kilka ze wspólnym zegarem, wszystkie przełączają się naraz, "
       "a każdy bierze stare wartości, sprzed zbocza.",
       add=Box("Wspólny zegar: wszystkie przerzutniki naraz, ze [yellow]starych[/] wartości", kind="warn",
               size=27, id="naraz"))

# ---------------------------------------------------------------- 4. zadanie z testu 2025
s = v.scene("Zadanie z testu 2025 — zbocze po zboczu")
s.step("Teraz prawdziwe zadanie z testu z grudnia dwa tysiące dwudziestego piątego roku. Trzy przerzutniki de "
       "mają wspólny zegar ce. Jaka liczba igrek dwa, igrek jeden, igrek zero będzie w chwili te?",
       sub="Teraz prawdziwe zadanie z testu z grudnia 2025 roku. Trzy przerzutniki D "
           "mają wspólny zegar C. Jaka liczba Y2 Y1 Y0 będzie w chwili t?",
       add=[Figure(shift_circuit, w=9.0, h=2.9, id="sch"),
            Figure(timing25(edges=False), w=8.0, h=2.5, id="tim0")])
s.step("Krok pierwszy: równania. Pierwszy przerzutnik dostaje iks, drugi wyjście pierwszego, "
       "a trzeci wyjście drugiego. Na początku wszystkie wyjścia są zerami.",
       sub="Krok pierwszy: równania. Pierwszy przerzutnik dostaje X, drugi wyjście pierwszego, "
           "a trzeci wyjście drugiego. Na początku wszystkie wyjścia są zerami.",
       update=("tim0", Box("D2 = X,   D1 = Y2,   D0 = Y1     start: Y2 Y1 Y0 = 000", kind="info", size=27,
                           id="tim0")))
s.step("Krok drugi: na przebiegu ce zaznaczamy zbocza narastające przed chwilą te i numerujemy je. "
       "Jest ich pięć.",
       sub="Krok drugi: na przebiegu C zaznaczamy zbocza narastające przed chwilą t i numerujemy je. "
           "Jest ich pięć.",
       clear=True,
       add=[Text("D2 = X,   D1 = Y2,   D0 = Y1", size=26, align="center", id="rown2"),
            opis(0), wiersz(0)])
mow = [
    ("Zbocze pierwsze. Iks równa się jeden. Igrek dwa przyjmuje iks, czyli jeden. Igrek jeden i igrek zero "
     "przyjmują stare wartości, czyli zera. Stan jeden zero zero.",
     "Zbocze 1. X = 1. Y2 przyjmuje X, czyli 1. Y1 i Y0 przyjmują stare wartości, czyli zera. Stan 100."),
    ("Zbocze drugie. Iks nadal równa się jeden. Igrek dwa to jeden, igrek jeden dostaje stare igrek dwa, "
     "czyli jeden, a igrek zero stare igrek jeden, czyli zero. Stan jeden jeden zero.",
     "Zbocze 2. X nadal równe 1. Y2 = 1, Y1 dostaje stare Y2, czyli 1, a Y0 stare Y1, czyli 0. Stan 110."),
    ("Zbocze trzecie. Iks równa się jeden. Jedynki przesuwają się dalej w prawo. Stan jeden jeden jeden.",
     "Zbocze 3. X = 1. Jedynki przesuwają się dalej w prawo. Stan 111."),
    ("Zbocze czwarte. Teraz iks równa się zero. Igrek dwa dostaje zero, a jedynki przesuwają się w prawo. "
     "Stan zero jeden jeden.",
     "Zbocze 4. Teraz X = 0. Y2 dostaje zero, a jedynki przesuwają się w prawo. Stan 011."),
    ("Zbocze piąte. Iks znowu równa się jeden. Igrek dwa to jeden, igrek jeden dostaje stare zero, "
     "a igrek zero starą jedynkę. Stan jeden zero jeden.",
     "Zbocze 5. X znowu równe 1. Y2 = 1, Y1 dostaje stare 0, a Y0 starą jedynkę. Stan 101."),
]
for k in range(1, 6):
    say, sub = mow[k - 1]
    s.step(say, sub=sub,
           update=[("row", wiersz(k)), ("opis", opis(k))])
s.step("Uwaga na pułapkę. Tuż przed chwilą te iks spada do zera, ale po piątym zboczu nie ma już zbocza, "
       "które by to zapisało. Liczą się tylko wartości iks na zboczach.",
       sub="Uwaga na pułapkę. Tuż przed chwilą t X spada do zera, ale po piątym zboczu nie ma już zbocza, "
           "które by to zapisało. Liczą się tylko wartości X na zboczach.",
       add=Box("X w chwili t [red]nie ma znaczenia[/] — liczy się X na zboczach", kind="warn", size=26,
               id="pulapka"))
s.step("Odpowiedź: igrek dwa, igrek jeden, igrek zero to jeden, zero, jeden. Dziesiętnie cztery plus jeden, "
       "czyli pięć. Dokładnie taka jest odpowiedź oficjalna.",
       sub="Odpowiedź: Y2 Y1 Y0 = 101. Dziesiętnie 4 + 1, czyli 5. Dokładnie taka jest odpowiedź oficjalna.",
       update=("pulapka", Box("Odpowiedź:  Y2 Y1 Y0 = [green]101[/] = 4 + 1 = [green]5[/]", kind="ok", size=28,
                              id="pulapka")))

# ---------------------------------------------------------------- 5. przepis
s = v.scene("Przepis na wykres czasowy")
s.step("Podsumujmy przepis. Wypisz równania de dla każdego przerzutnika. Zaznacz i ponumeruj zbocza "
       "narastające przed chwilą te. Na każdym zboczu odczytaj iks.",
       sub="Podsumujmy przepis. Wypisz równania D dla każdego przerzutnika. Zaznacz i ponumeruj zbocza "
           "narastające przed chwilą t. Na każdym zboczu odczytaj X.",
       add=Text("[yellow]1.[/] Równania: D każdego przerzutnika = ?\n"
                "[yellow]2.[/] Zbocza narastające przed t — ponumeruj\n"
                "[yellow]3.[/] Na każdym zboczu odczytaj X", size=29, id="p1"))
s.step("Zrób tabelkę: jeden wiersz to jedno zbocze, a nowe wartości liczysz ze starych, z poprzedniego wiersza. "
       "Na końcu zamień wynik na liczbę: cztery razy igrek dwa, plus dwa razy igrek jeden, plus igrek zero.",
       sub="Zrób tabelkę: jeden wiersz to jedno zbocze, a nowe wartości liczysz ze starych, z poprzedniego wiersza. "
           "Na końcu zamień wynik na liczbę: 4·Y2 + 2·Y1 + Y0.",
       add=Text("[yellow]4.[/] Tabelka: wiersz = zbocze, nowe wartości ze [yellow]starych[/]\n"
                "[yellow]5.[/] Liczba = 4·Y2 + 2·Y1 + Y0", size=29, id="p2"))
s.step("I trzy pułapki. Zbocza opadające się nie liczą. Zbocza po chwili te się nie liczą. "
       "A wartość iks w samej chwili te nie ma znaczenia. Powodzenia na teście!",
       sub="I trzy pułapki. Zbocza opadające się nie liczą. Zbocza po chwili t się nie liczą. "
           "A wartość X w samej chwili t nie ma znaczenia. Powodzenia na teście!",
       add=[Box("Nie liczą się: zbocza opadające  •  zbocza po t  •  X w chwili t", kind="warn", size=27,
                id="p3"),
            Figure(timing25(), w=7.0, h=2.6, id="p4")])

v.render()
