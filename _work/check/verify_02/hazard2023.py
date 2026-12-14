"""Symulacja z opoznieniami (zdarzeniowa) ukladu z testu 2023 A, zeby sprawdzic,
ktorego hazardu dotyczy zalozenie 'przerzutnik wolniejszy niz NOT-AND'.
Sygnaly: G (wejscie), nG = NOT G (opozn. dn), CL1 = AND(Q2, nG) (da), CL0 = AND(Q1, G) (da),
CL2 = G (bez opoznienia), nQ0 = NOT Q0 (dn) = D2. Przerzutniki D: na zboczu 0->1 CL po czasie dff Q := D."""
import heapq

def simulate(dn, da, dff, G_events, tend=100):
    s = dict(G=0, nG=1, Q0=0, Q1=0, Q2=0, nQ0=1, CL0=0, CL1=0, CL2=0)
    ev = []  # (czas, kolejnosc, sygnal, wartosc)
    cnt = [0]
    def sched(t, sig, val):
        cnt[0] += 1; heapq.heappush(ev, (t, cnt[0], sig, val))
    for t, v in G_events: sched(t, 'G', v)
    log = []
    while ev:
        t, _, sig, val = heapq.heappop(ev)
        if t > tend: break
        if s[sig] == val: continue
        old = s[sig]; s[sig] = val
        log.append((t, sig, val))
        # propagacja
        if sig == 'G':
            sched(t + dn, 'nG', 1 - val); sched(t + da, 'CL0', s['Q1'] & val); sched(t, 'CL2', val)
        if sig == 'nG': sched(t + da, 'CL1', s['Q2'] & val)
        if sig == 'Q2': sched(t + da, 'CL1', val & s['nG'])
        if sig == 'Q1': sched(t + da, 'CL0', val & s['G'])
        if sig == 'Q0': sched(t + dn, 'nQ0', 1 - val)
        # przerzutniki: zbocze narastajace CL -> po dff Q := D (D probkowane w chwili zbocza)
        if sig == 'CL2' and old == 0 and val == 1: sched(t + dff, 'Q2', s['nQ0'])
        if sig == 'CL1' and old == 0 and val == 1: sched(t + dff, 'Q1', s['Q2'])
        if sig == 'CL0' and old == 0 and val == 1: sched(t + dff, 'Q0', s['Q1'])
    return s, log

for dn, da, dff in [(1, 1, 5), (3, 1, 1), (1, 1, 1)]:
    s, log = simulate(dn, da, dff, [(10, 1), (40, 0)])
    print(f'dNOT={dn} dAND={da} dFF={dff}: Q0,Q1,Q2 =', s['Q0'], s['Q1'], s['Q2'])
    print('   CL1/CL0 zdarzenia:', [(t, sg, v) for t, sg, v in log if sg in ('CL1', 'CL0')])
