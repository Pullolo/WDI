# -*- coding: utf-8 -*-
"""
Mały symulator układów cyfrowych do rozdziału 02 (WDI).

* bramki: NOT, AND, OR, NAND, NOR, XOR (wielowejściowe), Toffoli (CCNOT), CNOT
* multiplekser, dekoder, półsumator, sumator, sumator 4-bitowy
* tablice prawdy
* przebiegi czasowe (Wave) i symulacja przerzutników D wyzwalanych zboczem narastającym:
  - przy każdej zmianie sygnału wejściowego najpierw ustalają się bramki (sygnały CL),
    potem przerzutniki, u których CL zmieniło się 0 -> 1, JEDNOCZEŚNIE zapamiętują D
    (D liczone ze starych wartości Q) — tak jak w zadaniach prof. Nawrockiego
    („czas propagacji przerzutnika jest dłuższy niż bramek”, „opóźnienia pomijamy”);
  - jeśli zmiana Q zmienia jakiś sygnał CL (zegar z bramki), pętla powtarza się
    (cykle delta), aż nic się nie zmienia.
"""
from itertools import product


# ------------------------------------------------------------------ bramki
def NOT(a):
    return 1 - a


def AND(*x):
    return int(all(x))


def OR(*x):
    return int(any(x))


def NAND(*x):
    return 1 - AND(*x)


def NOR(*x):
    return 1 - OR(*x)


def XOR(*x):
    return sum(x) % 2


def toffoli(a, b, x):
    """CCNOT: (a, b, x) -> (a, b, (a*b + x) mod 2)"""
    return a, b, (a * b + x) % 2


def cnot(a, x):
    """CNOT: (a, x) -> (a, (a + x) mod 2)"""
    return a, (a + x) % 2


def mux(data, *addr):
    """data = [D0, D1, ...]; addr = (A1, A0) — najbardziej znaczący bit pierwszy."""
    idx = 0
    for a in addr:
        idx = idx * 2 + a
    return data[idx]


def decoder(*addr):
    """(A1, A0) -> [Y0, Y1, Y2, Y3] — dokładnie jedna jedynka."""
    idx = 0
    for a in addr:
        idx = idx * 2 + a
    return [int(i == idx) for i in range(2 ** len(addr))]


def half_adder(a, b):
    """-> (C, S)"""
    return AND(a, b), XOR(a, b)


def full_adder(a, b, c):
    """-> (C1, S)"""
    return OR(AND(a, b), AND(a, c), AND(b, c)), XOR(a, b, c)


def adder4(A, B):
    """A, B — liczby 0..15. Zwraca (bity S3..S0, przeniesienia [C0, C1, C2, C3], suma 5-bitowa)."""
    a = [(A >> i) & 1 for i in range(4)]
    b = [(B >> i) & 1 for i in range(4)]
    s, c = [0] * 4, [0] * 4
    c[0], s[0] = half_adder(a[0], b[0])
    for i in range(1, 4):
        c[i], s[i] = full_adder(a[i], b[i], c[i - 1])
    val = sum(s[i] << i for i in range(4)) + (c[3] << 4)
    return s[::-1], c, val


def truth_table(f, n):
    """f(*bits) -> wartość albo krotka. Zwraca listę (wejścia, wyjście)."""
    return [(bits, f(*bits)) for bits in product((0, 1), repeat=n)]


def bits(n, k=3):
    return "".join(str((n >> i) & 1) for i in range(k - 1, -1, -1))


# ------------------------------------------------------------------ przebiegi
class Wave:
    """Przebieg prostokątny: wartość początkowa + chwile przełączeń (zmiana 0<->1)."""

    def __init__(self, init, toggles):
        self.init = init
        self.toggles = sorted(toggles)

    def value(self, t):
        """wartość tuż PO chwili t (przełączenie w chwili t już nastąpiło)"""
        v = self.init
        for tt in self.toggles:
            if tt <= t:
                v = 1 - v
        return v

    def before(self, t):
        """wartość tuż PRZED chwilą t"""
        v = self.init
        for tt in self.toggles:
            if tt < t:
                v = 1 - v
        return v

    def rising(self):
        return [t for t in self.toggles if self.before(t) == 0]

    def falling(self):
        return [t for t in self.toggles if self.before(t) == 1]


def clock(first_edge, n, period=1.0, high=0.4, init=0):
    """Zegar: n impulsów, pierwsze zbocze narastające w first_edge."""
    tg = []
    for k in range(n):
        t = first_edge + k * period
        tg += [t, t + high]
    return Wave(init, tg)


def simulate(ffs, waves, q0, t_end=None, max_delta=50, verbose=False):
    """
    ffs:   dict nazwa -> (d_fn, cl_fn); d_fn(q, x), cl_fn(q, x), gdzie q = dict wyjść przerzutników,
           x = dict wartości sygnałów wejściowych (z waves) w danej chwili.
    waves: dict nazwa -> Wave
    q0:    dict początkowych Q
    Zwraca (q_końcowe, historia) — historia = lista (t, [przerzutniki, które się przełączyły], dict Q po).
    """
    q = dict(q0)
    times = sorted(set(t for w in waves.values() for t in w.toggles))
    # ostrzeżenie: jednoczesne przełączenia różnych sygnałów (niejednoznaczne)
    for t in times:
        who = [n for n, w in waves.items() if t in w.toggles]
        if len(who) > 1:
            print(f"  !! UWAGA: w chwili {t} zmieniają się jednocześnie: {who}")
    hist = []
    for t in times:
        if t_end is not None and t > t_end:
            break
        x_old = {n: w.before(t) for n, w in waves.items()}
        x_new = {n: w.value(t) for n, w in waves.items()}
        cl_old = {n: f[1](q, x_old) for n, f in ffs.items()}
        for _ in range(max_delta):
            cl_new = {n: f[1](q, x_new) for n, f in ffs.items()}
            rising = [n for n in ffs if cl_old[n] == 0 and cl_new[n] == 1]
            if not rising:
                break
            d = {n: ffs[n][0](q, x_new) for n in rising}   # D ze STARYCH Q
            q.update(d)                                    # wszystkie naraz
            hist.append((t, rising, dict(q)))
            if verbose:
                print(f"  t={t}: zbocze CL w {rising} -> {q}")
            cl_old = cl_new
        else:
            raise RuntimeError("układ oscyluje")
    return q, hist


def shift_table(ffs_order, waves, ffs, q0, t_end, x_name="X", clk_name="C"):
    """Pomocnicze: tabela Markdown 'zbocze | X | Q... po' dla układów ze wspólnym zegarem."""
    q, hist = simulate(ffs, waves, q0, t_end)
    rows = []
    for k, (t, who, qq) in enumerate(hist, 1):
        rows.append((k, t, waves[x_name].value(t) if x_name in waves else None, [qq[n] for n in ffs_order]))
    return q, rows


if __name__ == "__main__":
    # szybkie testy
    assert [r[1] for r in truth_table(lambda a, b: half_adder(a, b), 2)] == [(0, 0), (0, 1), (0, 1), (1, 0)]
    tt = [full_adder(*r) for r in product((0, 1), repeat=3)]
    assert tt == [(0, 0), (0, 1), (0, 1), (1, 0), (0, 1), (1, 0), (1, 0), (1, 1)], tt
    assert adder4(7, 3)[2] == 10 and adder4(7, 3)[0] == [1, 0, 1, 0]
    assert mux([0, 1, 2, 3], 1, 0) == 2
    assert decoder(1, 1) == [0, 0, 0, 1]
    for a, b, x in product((0, 1), repeat=3):
        assert toffoli(*toffoli(a, b, x)) == (a, b, x)   # odwracalność
    print("sim.py: testy OK")
