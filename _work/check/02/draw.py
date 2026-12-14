# -*- coding: utf-8 -*-
"""
Rysowanie schematów (bramki, przerzutniki D, multipleksery, Toffoli) i przebiegów czasowych
— matplotlib, współrzędne w „kratkach”. Używane w notatkach (białe tło) i w animacji (ciemne tło).
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.path import Path
from matplotlib.patches import PathPatch, Circle, Rectangle, Polygon, FancyBboxPatch

FG = "black"
LW = 2.0
FS = 15


class Style:
    fg = "black"
    lw = 2.0
    fs = 15
    accent = "#1f5fbf"
    hi = "#d62728"
    ok = "#1a8a3a"


S = Style()


def set_dark():
    S.fg = "#eceef5"
    S.accent = "#78aafa"
    S.hi = "#f38096"
    S.ok = "#82d68c"


def set_light():
    S.fg = "black"
    S.accent = "#1f5fbf"
    S.hi = "#d62728"
    S.ok = "#1a8a3a"


# ------------------------------------------------------------------ podstawy
def wire(ax, pts, color=None, lw=None, ls="-", z=2):
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    ax.plot(xs, ys, color=color or S.fg, lw=lw or S.lw, ls=ls, solid_capstyle="round", zorder=z)


def dot(ax, x, y, r=0.09, color=None):
    ax.add_patch(Circle((x, y), r, color=color or S.fg, zorder=5))


def text(ax, x, y, s, size=None, ha="center", va="center", color=None, weight="bold", **kw):
    ax.text(x, y, s, fontsize=size or S.fs, ha=ha, va=va, color=color or S.fg, weight=weight, zorder=6, **kw)


def arrow(ax, x0, y0, x1, y1, color=None, lw=None):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle="-|>", color=color or S.fg, lw=lw or S.lw,
                                shrinkA=0, shrinkB=0, mutation_scale=16), zorder=4)


def bubble(ax, x, y, r=0.11, color=None):
    """kółko negacji; (x, y) = lewy punkt kółka; zwraca prawy punkt"""
    ax.add_patch(Circle((x + r, y), r, fill=True, fc="none", ec=color or S.fg, lw=S.lw, zorder=4))
    return (x + 2 * r, y)


# ------------------------------------------------------------------ bramki
def gate(ax, kind, x, y, n=2, h=None, L=1.2, color=None, label=None, inputs_y=None):
    """
    Bramka; (x, y) = środek lewej krawędzi. kind: and, or, nand, nor, xor, xnor, not, buf.
    Zwraca dict: in = lista punktów wejść (od góry), out = punkt wyjścia.
    Wejścia mają krótkie „nóżki” — punkt wejścia leży 0.3 na lewo od korpusu.
    """
    c = color or S.fg
    kind = kind.lower()
    if h is None:
        h = 1.0 if n <= 2 else 0.45 * n + 0.2
    if inputs_y is None:
        if kind in ("not", "buf"):
            inputs_y = [y]
        else:
            step = h / (n + 1) if n > 2 else h / 2.6
            inputs_y = [y + h / 2 - step * (i + 1) for i in range(n)] if n > 2 else [y + step / 1.2 * 0.9, y - step / 1.2 * 0.9]
    ins, out = [], None
    stub = 0.3
    if kind in ("and", "nand"):
        w = L - h / 2
        verts = [(x, y - h / 2), (x + w, y - h / 2)]
        codes = [Path.MOVETO, Path.LINETO]
        # półkole z beziera (2 ćwiartki)
        k = 0.5523 * h / 2
        cx, r = x + w, h / 2
        verts += [(cx + k, y - r), (cx + r, y - k), (cx + r, y),
                  (cx + r, y + k), (cx + k, y + r), (cx, y + r), (x, y + h / 2), (x, y - h / 2)]
        codes += [Path.CURVE4] * 6 + [Path.LINETO, Path.CLOSEPOLY]
        ax.add_patch(PathPatch(Path(verts, codes), fc="none", ec=c, lw=S.lw, zorder=3))
        for yi in inputs_y:
            wire(ax, [(x - stub, yi), (x, yi)], color=c)
            ins.append((x - stub, yi))
        out = (cx + r, y)
    elif kind in ("or", "nor", "xor", "xnor"):
        x0 = x + (0.22 if kind in ("xor", "xnor") else 0)
        cb = 0.28 * h    # wygięcie tyłu
        tip = (x0 + L, y)
        verts = [(x0, y + h / 2), (x0 + 0.55 * L, y + h / 2), (x0 + 0.85 * L, y + 0.25 * h), tip,
                 (x0 + 0.85 * L, y - 0.25 * h), (x0 + 0.55 * L, y - h / 2), (x0, y - h / 2),
                 (x0 + cb, y), (x0, y + h / 2)]
        codes = [Path.MOVETO, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CURVE4,
                 Path.CURVE3, Path.CURVE3]
        ax.add_patch(PathPatch(Path(verts, codes), fc="none", ec=c, lw=S.lw, zorder=3))
        if kind in ("xor", "xnor"):
            v2 = [(x, y + h / 2), (x + cb, y), (x, y - h / 2)]
            ax.add_patch(PathPatch(Path(v2, [Path.MOVETO, Path.CURVE3, Path.CURVE3]), fc="none", ec=c,
                                   lw=S.lw, zorder=3))

        def back_x(yi, xx):
            s = (y + h / 2 - yi) / h
            return xx + 2 * s * (1 - s) * cb

        for yi in inputs_y:
            xe = back_x(yi, x)
            wire(ax, [(x - stub, yi), (xe, yi)], color=c)
            ins.append((x - stub, yi))
        out = tip
    elif kind in ("not", "buf"):
        hh = 0.8 if h == 1.0 else h
        ax.add_patch(Polygon([(x, y + hh / 2), (x, y - hh / 2), (x + L * 0.75, y)], closed=True, fc="none",
                             ec=c, lw=S.lw, zorder=3))
        wire(ax, [(x - stub, y), (x, y)], color=c)
        ins.append((x - stub, y))
        out = (x + L * 0.75, y)
    else:
        raise ValueError(kind)
    if kind in ("nand", "nor", "not", "xnor"):
        out = bubble(ax, out[0], out[1], color=c)
    # nóżka wyjścia
    wire(ax, [out, (out[0] + stub, out[1])], color=c)
    out = (out[0] + stub, out[1])
    if label:
        text(ax, x + L * 0.42 + (0.1 if kind in ("or", "nor", "xor", "xnor") else 0), y, label,
             size=S.fs * 0.62, color=c, weight="normal")
    return {"in": ins, "out": out}


def not_up(ax, x, y, h=0.8, color=None):
    """Inwerter skierowany w górę; (x, y) = wejście (dół). Zwraca punkt wyjścia (góra)."""
    c = color or S.fg
    ax.add_patch(Polygon([(x - 0.35, y), (x + 0.35, y), (x, y + h)], closed=True, fc="none", ec=c, lw=S.lw,
                         zorder=3))
    r = 0.11
    ax.add_patch(Circle((x, y + h + r), r, fc="none", ec=c, lw=S.lw, zorder=4))
    return (x, y + h + 2 * r)


def not_down(ax, x, y, h=0.8, color=None):
    """Inwerter skierowany w dół; (x, y) = wejście (góra). Zwraca wyjście (dół)."""
    c = color or S.fg
    ax.add_patch(Polygon([(x - 0.35, y), (x + 0.35, y), (x, y - h)], closed=True, fc="none", ec=c, lw=S.lw,
                         zorder=3))
    r = 0.11
    ax.add_patch(Circle((x, y - h - r), r, fc="none", ec=c, lw=S.lw, zorder=4))
    return (x, y - h - 2 * r)


# ------------------------------------------------------------------ bloki
def dff(ax, x, y, w=1.8, h=1.9, name=None, color=None, edge=True, dlabel="D", qlabel="Q", cllabel="CL"):
    """Przerzutnik D; (x, y) = lewy-dolny róg. Zwraca dict pinów D, CL (lewe), Q (prawe)."""
    c = color or S.fg
    ax.add_patch(Rectangle((x, y), w, h, fc="none", ec=c, lw=S.lw, zorder=3))
    yD, yC, yQ = y + h * 0.72, y + h * 0.28, y + h * 0.72
    text(ax, x + 0.12, yD, dlabel, ha="left", size=S.fs * 0.95, color=c)
    text(ax, x + w - 0.12, yQ, qlabel, ha="right", size=S.fs * 0.95, color=c)
    if edge:
        ax.add_patch(Polygon([(x, yC + 0.2), (x + 0.25, yC), (x, yC - 0.2)], closed=False, fc="none", ec=c,
                             lw=S.lw * 0.9, zorder=4))
        text(ax, x + 0.3, yC, cllabel, ha="left", size=S.fs * 0.85, color=c)
    else:
        text(ax, x + 0.12, yC, cllabel, ha="left", size=S.fs * 0.85, color=c)
    if name:
        text(ax, x + w / 2, y - 0.3, name, size=S.fs * 0.75, color=c, weight="normal")
    return {"D": (x, yD), "CL": (x, yC), "Q": (x + w, yQ)}


def box(ax, x, y, w, h, title="", left=(), right=(), bottom=(), top=(), color=None, fs=None, tfs=None,
        fill="none"):
    """Prostokątny blok z nazwanymi pinami. left/right/bottom/top = listy nazw (od góry / od lewej).
    Zwraca dict nazwa -> punkt pinu (na krawędzi)."""
    c = color or S.fg
    fs = fs or S.fs * 0.85
    ax.add_patch(Rectangle((x, y), w, h, fc=fill, ec=c, lw=S.lw, zorder=3))
    if title:
        text(ax, x + w / 2, y + h / 2, title, size=tfs or S.fs * 1.05, color=c)
    pins = {}
    for i, n in enumerate(left):
        yy = y + h - (i + 1) * h / (len(left) + 1)
        pins[n] = (x, yy)
        if n and not n.startswith("_"):
            text(ax, x + 0.1, yy, n, ha="left", size=fs, color=c)
    for i, n in enumerate(right):
        yy = y + h - (i + 1) * h / (len(right) + 1)
        pins[n] = (x + w, yy)
        if n and not n.startswith("_"):
            text(ax, x + w - 0.1, yy, n, ha="right", size=fs, color=c)
    for i, n in enumerate(bottom):
        xx = x + (i + 1) * w / (len(bottom) + 1)
        pins[n] = (xx, y)
        if n and not n.startswith("_"):
            text(ax, xx, y + 0.25, n, size=fs, color=c)
    for i, n in enumerate(top):
        xx = x + (i + 1) * w / (len(top) + 1)
        pins[n] = (xx, y + h)
        if n and not n.startswith("_"):
            text(ax, xx, y + h - 0.25, n, size=fs, color=c)
    return pins


# ------------------------------------------------------------------ Toffoli / CNOT
def qlines(ax, ys, x0, x1, color=None):
    for y in ys:
        wire(ax, [(x0, y), (x1, y)], color=color)


def toffoli_gate(ax, x, controls, target, color=None, boxed=True, w=1.3):
    """controls: lista y linii sterujących, target: y linii z ⊕."""
    c = color or S.fg
    ys = list(controls) + [target]
    lo, hi = min(ys), max(ys)
    if boxed:
        ax.add_patch(Rectangle((x - w / 2, lo - 0.45), w, hi - lo + 0.9, fc="none", ec=c, lw=S.lw, zorder=3))
    wire(ax, [(x, lo), (x, hi)], color=c)
    for y in controls:
        ax.add_patch(Circle((x, y), 0.13, color=c, zorder=5))
    r = 0.24
    bg = "white" if c == "black" else "none"
    ax.add_patch(Circle((x, target), r, fc=bg, ec=c, lw=S.lw, zorder=5))
    wire(ax, [(x - r, target), (x + r, target)], color=c, z=6)
    wire(ax, [(x, target - r), (x, target + r)], color=c, z=6)


# ------------------------------------------------------------------ przebiegi czasowe
def timing(ax, rows, t0, t1, edges_of=None, tmark=None, tlabel="t", y_gap=1.6, amp=0.8, number_edges=True,
           hl_edge=None, value_rows=None, color=None, label_size=None, mark_edges=True, edge_max=None,
           extra_marks=None, row_colors=None, xs=1.0, done_edges=None):
    """
    rows: lista (nazwa, Wave) od góry.
    edges_of: nazwa przebiegu zegarowego — zaznacza zbocza narastające (przerywane linie + numery).
    tmark: chwila t (pionowa linia kropkowana).
    hl_edge: numer zbocza do podświetlenia (1..).
    value_rows: lista (nazwa, lista_wartości_po_zboczach, wartość_początkowa) — wiersze z cyframi
                (np. Y2) wpisanymi między zboczami.
    edge_max: zaznacz tylko zbocza <= tej chwili.
    """
    c = color or S.fg
    ls = label_size or S.fs
    n = len(rows)
    ytop = 0
    T = lambda t: t0 + (t - t0) * xs
    edges = []
    if edges_of is not None:
        w = dict(rows)[edges_of]
        edges = [t for t in w.rising() if (edge_max is None or t <= edge_max) and t0 <= t <= t1]
    for i, (name, w) in enumerate(rows):
        yb = ytop - i * y_gap
        v = w.value(t0)
        pts = [(T(t0), yb + amp * v)]
        for t in w.toggles:
            if t0 < t < t1:
                pts.append((T(t), yb + amp * v))
                v = 1 - v
                pts.append((T(t), yb + amp * v))
        pts.append((T(t1), yb + amp * v))
        col = (row_colors or {}).get(name, c)
        wire(ax, pts, color=col, lw=S.lw)
        text(ax, T(t0) - 0.15, yb + amp / 2, name, ha="right", size=ls, color=col)
    ybot = ytop - (n - 1) * y_gap
    extra = 0
    if value_rows:
        extra = len(value_rows) * 0.9
        for j, (name, vals, init) in enumerate(value_rows):
            yy = ybot - 0.9 - j * 0.9
            text(ax, T(t0) - 0.15, yy, name, ha="right", size=ls, color=S.accent)
            bounds = [t0] + edges + [t1]
            seq = [init] + list(vals)
            for k in range(len(bounds) - 1):
                if k < len(seq):
                    xm = (T(bounds[k]) + T(bounds[k + 1])) / 2
                    col = S.hi if (hl_edge is not None and k == hl_edge) else S.accent
                    text(ax, xm, yy, str(seq[k]), size=ls * 0.95, color=col)
    if mark_edges:
        for k, t in enumerate(edges, 1):
            if done_edges is not None and k > done_edges and k != hl_edge:
                col, lw = (S.accent, S.lw * 0.5)
            else:
                col = S.hi if hl_edge == k else S.accent
                lw = S.lw * (1.4 if hl_edge == k else 0.8)
            wire(ax, [(T(t), ybot - 0.35 - extra), (T(t), ytop + amp + 0.25)], color=col, lw=lw, ls="--", z=1)
            if number_edges:
                text(ax, T(t), ytop + amp + 0.55, str(k), size=ls * 0.9, color=col)
    if extra_marks:
        for (t, lab) in extra_marks:
            wire(ax, [(T(t), ybot - 0.35 - extra), (T(t), ytop + amp + 0.25)], color=S.ok, lw=S.lw * 0.8, ls="--",
                 z=1)
            text(ax, T(t), ybot - 0.75 - extra, lab, size=ls, color=S.ok)
    if tmark is not None:
        wire(ax, [(T(tmark), ybot - 0.35 - extra), (T(tmark), ytop + amp + 0.25)], color=c, lw=S.lw * 0.7, ls=":",
             z=1)
        text(ax, T(tmark), ybot - 0.8 - extra, tlabel, size=ls, color=c)
    ax.set_xlim(T(t0) - 1.0, T(t1) + 0.3)
    ax.set_ylim(ybot - 1.2 - extra, ytop + amp + 0.9)
    return edges


# ------------------------------------------------------------------ figury
def new(w, h, xlim=None, ylim=None, dark=False):
    if dark:
        set_dark()
    else:
        set_light()
    fig, ax = plt.subplots(figsize=(w, h), dpi=110)
    ax.set_aspect("equal")
    ax.axis("off")
    if xlim:
        ax.set_xlim(*xlim)
    if ylim:
        ax.set_ylim(*ylim)
    return fig, ax


def save(fig, path):
    fig.savefig(path, dpi=110, bbox_inches="tight", pad_inches=0.12, facecolor="white")
    plt.close(fig)


def vwire_hops(ax, x, y0, y1, hops=(), r=0.2, color=None):
    """Pionowy przewód od y0 do y1 z „mostkami” (półkolami w prawo) w miejscach skrzyżowań bez połączenia."""
    import numpy as np
    c = color or S.fg
    lo, hi = min(y0, y1), max(y0, y1)
    cur = lo
    for h in sorted(hops):
        wire(ax, [(x, cur), (x, h - r)], color=c)
        th = np.linspace(-np.pi / 2, np.pi / 2, 30)
        ax.plot(x + r * np.cos(th), h + r * np.sin(th), color=c, lw=S.lw, zorder=2)
        cur = h + r
    wire(ax, [(x, cur), (x, hi)], color=c)
