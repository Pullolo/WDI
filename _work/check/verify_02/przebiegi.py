"""Recenzent: odczyt przebiegow z PNG (piksele) + wlasny symulator -> odpowiedzi zadan z wykresem czasowym."""
import sys; sys.path.insert(0, '.')
from wavimg import load, dark_mask, levels, trace, rising_edges
from events import events_from
from tmark import tmark
from sim import run, num
IMG = '/home/user/WDI/_work/notatki_src/img/'
C = lambda Q, i: i['C']
mux2 = lambda a, d0, d1: d1 if a else d0
SH = {'Y2': (lambda Q, i: i['X'], C), 'Y1': (lambda Q, i: Q['Y2'], C), 'Y0': (lambda Q, i: Q['Y1'], C)}
Z3 = {'Y2': 0, 'Y1': 0, 'Y0': 0}
def go(name, pairs, xt, ffs, Q0, order):
    ev = events_from(IMG + name, pairs, xt)
    Q, h = run(ffs, Q0, [e for x, e in ev])
    return num(Q, order)
print('z6  t1:', go('02-tr-r6.png', [('X', 57, 96), ('C', 135, 174)], 308.5, {'Q': (lambda Q, i: i['X'], C)}, {'Q': 0}, ['Q']),
      ' t2:', go('02-tr-r6.png', [('X', 57, 96), ('C', 135, 174)], 466.5, {'Q': (lambda Q, i: i['X'], C)}, {'Q': 0}, ['Q']))
print('z18:', go('02-tr-t11.png', [('X', 62, 106), ('C', 150, 193)], 569.5, SH, Z3, ['Y2', 'Y1', 'Y0']))
F21 = {'Y2': (lambda Q, i: i['X'], C), 'Y1': (lambda Q, i: Q['Y2'] & i['X'], C), 'Y0': (lambda Q, i: Q['Y1'] | Q['Y0'], C)}
print('z21:', go('02-tr-t14-przebiegi.png', [('X', 62, 106), ('C', 150, 193)], 565.5, F21, Z3, ['Y2', 'Y1', 'Y0']))
print('z22:', {k: go('02-tr-t15.png', [('X', h, l), ('C', 354, 393)], 486.5, SH, Z3, ['Y2', 'Y1', 'Y0'])
               for k, (h, l) in zip('abcd', [(57, 96), (131, 171), (205, 245), (280, 319)])})
CL = lambda Q, i: i['C'] & i['E']
print('z26:', go('02-tr-h4-przebiegi.png', [('X', 58, 98), ('C', 138, 178), ('E', 218, 258)], 366.5,
                 {'Y1': (lambda Q, i: i['X'], CL), 'Y0': (lambda Q, i: Q['Y1'], CL)}, {'Y1': 0, 'Y0': 0}, ['Y1', 'Y0']))
F27 = {'Y1': (lambda Q, i: mux2(i['X'], Q['Y1'], 1 - Q['Y0']), C), 'Y0': (lambda Q, i: mux2(i['X'], Q['Y0'], Q['Y1']), C)}
print('z27:', go('02-tr-h5-przebiegi.png', [('X', 62, 106), ('C', 150, 193)], 579.5, F27, {'Y1': 0, 'Y0': 0}, ['Y1', 'Y0']))
for f in ['02-tr-t12-C.png', '02-tr-t13-C.png', '02-tr-h2-C.png', '02-tr-h3-C.png']:
    im = load(IMG + f); m = dark_mask(im); lv = [l[0] for l in levels(m)]
    E = rising_edges(trace(m, lv[0], lv[1])); t = tmark(IMG + f, int(lv[1]) + 4, int(lv[1]) + 20)[0]
    print(f, 'zboczy przed t:', sum(e < t for e in E))
