"""Wariant 2023 A/B z zatrzaskami D (Q = D gdy CL = 1), iteracja do stanu ustalonego."""
def settle(Q, G, eqs):
    for _ in range(20):
        new = dict(Q)
        for n, (fD, fCL) in eqs.items():
            if fCL(Q, G): new[n] = fD(Q, G)
        if new == Q: return Q
        Q = new
    raise RuntimeError('oscyluje')
A = {'Q2': (lambda Q, G: 1 - Q['Q0'], lambda Q, G: G), 'Q1': (lambda Q, G: Q['Q2'], lambda Q, G: Q['Q2'] & (1 - G)),
     'Q0': (lambda Q, G: Q['Q1'], lambda Q, G: Q['Q1'] & G)}
B = {'Q0': (lambda Q, G: 1 - Q['Q2'], lambda Q, G: G), 'Q1': (lambda Q, G: Q['Q0'], lambda Q, G: Q['Q0'] & (1 - G)),
     'Q2': (lambda Q, G: Q['Q1'], lambda Q, G: Q['Q1'] & G)}
for nm, eqs in (('A', A), ('B', B)):
    Q = {'Q0': 0, 'Q1': 0, 'Q2': 0}
    for G in (0, 1, 0):
        Q = settle(Q, G, eqs)
    print(nm, 'zatrzaski: Q0,Q1,Q2 =', Q['Q0'], Q['Q1'], Q['Q2'])
