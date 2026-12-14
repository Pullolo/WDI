from wavimg import analyze, value_at, colored_vertical, load
def events_from(path, pairs, xt, xmin=0, step=1):
    res = analyze(path, pairs, xmin=xmin)
    names = [p[0] for p in pairs]
    xs = sorted(set(a for s in res.values() for a, b, v in s) | set(b for s in res.values() for a, b, v in s))
    x0 = min(s[0][0] for s in res.values())
    ev = []
    last = None
    for x in range(int(x0) + 1, int(xt) + 1, step):
        cur = {n: value_at(res[n], x) for n in names}
        if None in cur.values():
            continue
        if cur != last:
            ev.append((x, cur))
            last = cur
    return ev
