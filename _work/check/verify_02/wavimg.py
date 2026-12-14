"""Niezalezny odczyt przebiegow czasowych z obrazka PNG (recenzent).
Uzycie: python3 wave.py plik.png
Wypisuje: poziomy (pary high/low), dla kazdego sygnalu odcinki (x0,x1,wartosc),
pionowe kolorowe linie (znaczniki t)."""
import sys
from PIL import Image
import numpy as np

def load(path):
    im = np.asarray(Image.open(path).convert('RGB')).astype(int)
    return im

def dark_mask(im):
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    gray = (r + g + b) / 3
    sat = np.max(im, axis=2) - np.min(im, axis=2)
    return (gray < 110) & (sat < 40)

def colored_vertical(im):
    sat = np.max(im, axis=2) - np.min(im, axis=2)
    m = sat > 80
    cols = m.sum(axis=0)
    H = im.shape[0]
    xs = [x for x in range(im.shape[1]) if cols[x] > H * 0.25]
    # group
    groups = []
    for x in xs:
        if groups and x - groups[-1][-1] <= 2:
            groups[-1].append(x)
        else:
            groups.append([x])
    return [(g[0] + g[-1]) / 2 for g in groups]

def hmask(m, run=7):
    out = np.zeros_like(m)
    H, W = m.shape
    for y in range(H):
        row = m[y]
        x = 0
        while x < W:
            if row[x]:
                x2 = x
                while x2 < W and row[x2]:
                    x2 += 1
                if x2 - x >= run:
                    out[y, x:x2] = True
                x = x2
            else:
                x += 1
    return out

def levels(m, minfrac=0.04):
    rows = hmask(m).sum(axis=1)
    W = m.shape[1]
    ys = [y for y in range(m.shape[0]) if rows[y] > W * minfrac]
    groups = []
    for y in ys:
        if groups and y - groups[-1][-1] <= 2:
            groups[-1].append(y)
        else:
            groups.append([y])
    return [((g[0] + g[-1]) / 2, int(rows[g].sum())) for g in groups]

def trace(m, yhi, ylo, x0=0, x1=None, tol=2):
    if x1 is None:
        x1 = m.shape[1]
    vals = []
    for x in range(x0, x1):
        hi = m[int(yhi) - tol:int(yhi) + tol + 1, x].any()
        lo = m[int(ylo) - tol:int(ylo) + tol + 1, x].any()
        if hi and not lo:
            vals.append((x, 1))
        elif lo and not hi:
            vals.append((x, 0))
        else:
            vals.append((x, None))
    # segments
    segs = []
    for x, v in vals:
        if v is None:
            continue
        if segs and segs[-1][2] == v and x - segs[-1][1] <= 6:
            segs[-1][1] = x
        else:
            segs.append([x, x, v])
    return segs

if __name__ == '__main__':
    im = load(sys.argv[1])
    m = dark_mask(im)
    print('size', im.shape[1], im.shape[0])
    print('levels', levels(m))
    print('colored verticals', colored_vertical(im))

def analyze(path, pairs, clk_index=None, xmin=0, verbose=True):
    """pairs: lista (nazwa, y_high, y_low). Zwraca slownik nazwa->funkcja wartosci f(x)
    oraz liste zboczy narastajacych kazdego sygnalu."""
    im = load(path)
    m = dark_mask(im)
    res = {}
    for name, yh, yl in pairs:
        segs = trace(m, yh, yl, xmin)
        res[name] = segs
        if verbose:
            print(name, [(a, b, v) for a, b, v in segs if b - a >= 3])
    return res

def value_at(segs, x):
    best = None
    for a, b, v in segs:
        if a <= x <= b:
            return v
    # nearest segment to the left
    for a, b, v in segs:
        if b < x:
            best = v
    return best

def rising_edges(segs, minlen=3):
    segs = [s for s in segs if s[1] - s[0] >= minlen]
    e = []
    for (a0, b0, v0), (a1, b1, v1) in zip(segs, segs[1:]):
        if v0 == 0 and v1 == 1:
            e.append((b0 + a1) / 2)
    return e

def dotted_vertical(path, y0, y1):
    im = load(path); m = dark_mask(im)
    sat = np.max(im, axis=2) - np.min(im, axis=2)
    mm = m | (sat > 80)
    cols = mm[y0:y1].sum(axis=0)
    xs = [x for x in range(len(cols)) if cols[x] >= max(3, (y1 - y0) * 0.2)]
    groups = []
    for x in xs:
        if groups and x - groups[-1][-1] <= 2:
            groups[-1].append(x)
        else:
            groups.append([x])
    return [(g[0] + g[-1]) / 2 for g in groups]
