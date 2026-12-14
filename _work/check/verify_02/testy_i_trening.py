"""Recenzent: niezalezne sprawdzenie zadan z rozdzialu 02 wlasnym symulatorem (sim.py)."""
import itertools, sys
sys.path.insert(0, '.')
from sim import run, num

def tt(f, n):
    return [f(*bits) for bits in itertools.product((0, 1), repeat=n)]

NOT = lambda a: 1 - a
AND = lambda *a: int(all(a))
OR = lambda *a: int(any(a))
NAND = lambda *a: 1 - AND(*a)
NOR = lambda *a: 1 - OR(*a)
XOR = lambda a, b: a ^ b

def toffoli(lines, c1, c2, t):
    l = list(lines)
    if l[c1] and l[c2]:
        l[t] ^= 1
    return l

def cnot(lines, c, t):
    l = list(lines)
    if l[c]:
        l[t] ^= 1
    return l

print('== TESTY ==')
# 2023 A: D2=~Q0 CL2=G; D1=Q2 CL1=Q2&~G; D0=Q1 CL0=Q1&G
A = {'Q2': (lambda Q, i: 1 - Q['Q0'], lambda Q, i: i['G']),
     'Q1': (lambda Q, i: Q['Q2'], lambda Q, i: Q['Q2'] & (1 - i['G'])),
     'Q0': (lambda Q, i: Q['Q1'], lambda Q, i: Q['Q1'] & i['G'])}
Q, h = run(A, {'Q0': 0, 'Q1': 0, 'Q2': 0}, [{'G': 0}, {'G': 1}, {'G': 0}])
print('2023A z5:', h, '-> Q0,Q1,Q2 =', Q['Q0'], Q['Q1'], Q['Q2'], '(oficjalnie 0,1,1)')
B = {'Q0': (lambda Q, i: 1 - Q['Q2'], lambda Q, i: i['G']),
     'Q1': (lambda Q, i: Q['Q0'], lambda Q, i: Q['Q0'] & (1 - i['G'])),
     'Q2': (lambda Q, i: Q['Q1'], lambda Q, i: Q['Q1'] & i['G'])}
Q, h = run(B, {'Q0': 0, 'Q1': 0, 'Q2': 0}, [{'G': 0}, {'G': 1}, {'G': 0}])
print('2023B z5: Q0,Q1,Q2 =', Q['Q0'], Q['Q1'], Q['Q2'], '(oficjalnie 1,1,0)')
# 2024 Toffoli x2
print('2024 z1:', [toffoli(toffoli([a, b, 0], 0, 1, 2), 0, 1, 2)[2] for a, b in itertools.product((0, 1), repeat=2)], '(oficjalnie 0,0,0,0)')
# 2022 decoder
def z2022(X, Y):
    P0, P1, P2, P3 = AND(NOT(X), NOT(Y)), AND(NOT(X), Y), AND(X, NOT(Y)), AND(X, Y)
    return OR(AND(P0, P1), AND(P1, P2), P3)
print('2022 z1:', tt(z2022, 2), '(oficjalnie 0,0,0,1)')
# Egz 2024-02-07 z4: upper mux addr C, D0=D1=alpha; lower mux addr C, D0=B, D1=C
def mux2(a, d0, d1): return d1 if a else d0
sols = []
for a, b, c in itertools.product((0, 1), repeat=3):
    ff = {'Y': (lambda Q, i: mux2(i['C'], AND(i['A'], NOT(i['B'])), AND(i['A'], NOT(i['B']))),
                lambda Q, i: mux2(i['C'], i['B'], i['C']))}
    Q, _ = run(ff, {'Y': 0}, [{'A': 0, 'B': 0, 'C': 0}, {'A': a, 'B': b, 'C': c}])
    if Q['Y'] == 1: sols.append((a, b, c))
print('Egz 2024-02-07 z4 (start A=B=C=0):', sols, '(oficjalnie A=1,B=0,C=1)')
# Egz popr z1
def mux4(a1, a0, d): return d[2 * a1 + a0]
print('Egz popr z1:', [mux4(a1, a0, [a1] * 4) for a1, a0 in itertools.product((0, 1), repeat=2)], '(oficjalnie 0,0,1,1)')

print('== TRENING ==')
print('z1:', [int(s, 2) for s in ['110', '011', '101', '1010', '1111']], [bin(v) for v in (7, 12, 5)])
for a, b in [(1, 0), (1, 1), (0, 0)]:
    print('z2', a, b, NOT(a), AND(a, b), OR(a, b), NAND(a, b), NOR(a, b), XOR(a, b))
print('z3:', [OR(NAND(a, b), c) for a, b, c in [(1, 1, 0), (0, 1, 0), (1, 1, 1)]])
print('z4a:', [(a & b, a ^ b) for a, b in [(1, 1), (0, 1)]], 'z4b:', [((a + b + c) // 2, (a + b + c) % 2) for a, b, c in [(1, 0, 1), (1, 1, 1), (0, 1, 0)]])
print('z5:', [mux4(a1, a0, [0, 1, 1, 0]) for a1, a0 in itertools.product((0, 1), repeat=2)])
print('z7:', [toffoli(l, 0, 1, 2) for l in [(1, 1, 0), (1, 0, 1), (1, 1, 1), (0, 1, 1)]])
print('z8:', tt(lambda A, B: OR(AND(NOT(A), B), AND(A, NOT(B))), 2))
print('z9:', tt(lambda A, B, C: OR(AND(A, NOT(C)), NOR(C, B)), 3))
print('z10:', tt(lambda A, B: NOR(NOR(A, B), AND(A, B)), 2))
print('z11:', tt(lambda X, Y: OR(AND(NOT(X), NOT(Y)), AND(X, Y)), 2))
print('z12:', [toffoli([a, b, 1], 0, 1, 2)[2] for a, b in itertools.product((0, 1), repeat=2)])
r13 = [toffoli(toffoli([a, b, 0], 0, 1, 2), 0, 2, 1) for a, b in itertools.product((0, 1), repeat=2)]
print('z13: Y1 =', [r[1] for r in r13], 'Y2 =', [r[2] for r in r13])
r14 = [cnot(cnot(cnot([a, b], 0, 1), 1, 0), 0, 1) for a, b in itertools.product((0, 1), repeat=2)]
print('z14: (P,Q) =', r14)
print('z15:', tt(lambda A, B, C: mux4(A, B, [C, 0, 1, NOT(C)]), 3))
sols = []
for a, b, c in itertools.product((0, 1), repeat=3):
    ff = {'Y': (lambda Q, i: mux2(i['B'], i['A'], NOT(i['A'])), lambda Q, i: mux2(i['B'], 0, i['C']))}
    Q, _ = run(ff, {'Y': 0}, [{'A': 0, 'B': 0, 'C': 0}, {'A': a, 'B': b, 'C': c}])
    if Q['Y']: sols.append((a, b, c))
print('z16 rozwiazania:', sols)
def add4(a, b):
    c = 0; cs = []; s = 0
    for k in range(4):
        x, y = (a >> k) & 1, (b >> k) & 1
        t = x + y + c
        s |= (t & 1) << k; c = t >> 1; cs.append(c)
    return cs, format(s, '04b'), s + 16 * c
for a, b in [(5, 6), (9, 8), (6, 7), (11, 6)]:
    print('z17', a, b, add4(a, b))

def clocked(ffs, Q0, n, order, extra=None):
    ev = [{'C': 0}]
    for _ in range(n): ev += [{'C': 1}, {'C': 0}]
    Q, h = run(ffs, Q0, ev)
    return [num(q, order) for q in h[::2]]
C = lambda Q, i: i['C']
J = {'Y2': (lambda Q, i: 1 - Q['Y0'], C), 'Y1': (lambda Q, i: Q['Y2'], C), 'Y0': (lambda Q, i: Q['Y1'], C)}
print('z19 (5 zboczy):', clocked(J, {'Y2': 0, 'Y1': 0, 'Y0': 0}, 5, ['Y2', 'Y1', 'Y0']))
K = {'Q0': (lambda Q, i: 1 - Q['Q0'], C), 'Q1': (lambda Q, i: Q['Q1'] ^ Q['Q0'], C)}
print('z20 (6 zboczy):', clocked(K, {'Q0': 0, 'Q1': 0}, 6, ['Q1', 'Q0']))
G = {'Q2': (lambda Q, i: i['G'] * 0 + (1 - Q['Q0']), lambda Q, i: i['G']),
     'Q1': (lambda Q, i: Q['Q2'], lambda Q, i: Q['Q2'] & (1 - i['G'])),
     'Q0': (lambda Q, i: Q['Q1'], lambda Q, i: Q['Q1'] & i['G'])}
Q, h = run(G, {'Q0': 0, 'Q1': 0, 'Q2': 0}, [{'G': g} for g in (0, 1, 0, 1, 0, 1, 0)])
print('z23:', [(q['Q2'], q['Q1'], q['Q0']) for q in h])
R = {'Q0': (lambda Q, i: 1 - Q['Q0'], C), 'Q1': (lambda Q, i: 1 - Q['Q1'], lambda Q, i: 1 - Q['Q0']),
     'Q2': (lambda Q, i: 1 - Q['Q2'], lambda Q, i: 1 - Q['Q1'])}
print('z24 (6 impulsow):', clocked(R, {'Q0': 0, 'Q1': 0, 'Q2': 0}, 6, ['Q2', 'Q1', 'Q0']))
L = {'Y2': (lambda Q, i: Q['Y1'] ^ Q['Y0'], C), 'Y1': (lambda Q, i: Q['Y2'], C), 'Y0': (lambda Q, i: Q['Y1'], C)}
print('z25 (5 zboczy, start 001):', clocked(L, {'Y2': 0, 'Y1': 0, 'Y0': 1}, 5, ['Y2', 'Y1', 'Y0']))
def fa(A, B, Cin):
    P = XOR(A, B); R = AND(A, B); T = AND(P, Cin)
    return XOR(P, Cin), OR(T, R)
print('z28:', [fa(*b) for b in itertools.product((0, 1), repeat=3)], 'pelny sumator:', [((a + b + c) % 2, (a + b + c) // 2) for a, b, c in itertools.product((0, 1), repeat=3)])
