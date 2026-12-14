"""Wlasny symulator recenzenta: bramki + przerzutniki D wyzwalane zboczem narastajacym.
Model: uklad = slownik przerzutnikow {nazwa: (fD, fCL)}, gdzie fD, fCL to funkcje (stan Q, wejscia) -> bit.
Zdarzenie = zmiana wejsc. Najpierw bramki (z nowymi wejsciami i STARYMI Q) -> wykrycie CL 0->1 ->
wszystkie takie przerzutniki jednoczesnie Q:=D (D liczone ze starych Q, nowych wejsc) -> powtorka,
dopoki jakies CL ma nowe zbocze (kaskada, np. licznik asynchroniczny)."""

def step(ffs, Q, inp_old, inp_new):
    Q = dict(Q)
    cl_old = {n: ffs[n][1](Q, inp_old) for n in ffs}
    inp = inp_new
    for _ in range(50):
        cl_new = {n: ffs[n][1](Q, inp) for n in ffs}
        fire = [n for n in ffs if cl_old[n] == 0 and cl_new[n] == 1]
        if not fire:
            return Q
        D = {n: ffs[n][0](Q, inp) for n in fire}
        # po przelaczeniu Q nowe CL liczone z nowymi Q; stare CL = cl_new
        for n in fire:
            Q[n] = D[n]
        cl_old = cl_new
    raise RuntimeError('oscylacja')

def run(ffs, Q0, events):
    """events: lista slownikow wejsc w kolejnych chwilach (pierwszy = stan poczatkowy)"""
    Q = dict(Q0)
    hist = [dict(Q)]
    for a, b in zip(events, events[1:]):
        Q = step(ffs, Q, a, b)
        hist.append(dict(Q))
    return Q, hist

def num(Q, order):
    v = 0
    for n in order:
        v = 2 * v + Q[n]
    return v
