from wavimg import load
import numpy as np
def tmark(path, y0, y1, thr=200):
    im = load(path)
    g = im[y0:y1].mean(axis=2)
    cols = (g < thr).sum(axis=0)
    xs = [x for x in range(len(cols)) if cols[x] >= (y1 - y0) * 0.25]
    groups = []
    for x in xs:
        if groups and x - groups[-1][-1] <= 2: groups[-1].append(x)
        else: groups.append([x])
    return [(g[0] + g[-1]) / 2 for g in groups]
