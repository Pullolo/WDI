"""Weryfikacja rozdz. 11: wyciąga kod z zadań w Markdown, uruchamia (gcc/python3/asm_sim) i porównuje z **Odp.:**"""
import re, sys, os, subprocess, struct, itertools, tempfile
sys.path.insert(0, '/home/user/WDI/_work/tools'); from asm_sim import run
MD = '/home/user/WDI/_work/notatki_src/11-zestawy-cwiczeniowe.md'
TMP = tempfile.mkdtemp()
txt = open(MD, encoding='utf-8').read()
tasks = {}
for m in re.finditer(r'### Zadanie (\d\.\d).*?\n(.*?)(?=\n### |\Z)', txt, re.S):
    body = m.group(2); stmt = body.split('<details>')[0]
    codes = re.findall(r'```\w+\n(.*?)```', stmt, re.S)
    ans = re.search(r'\*\*Odp\.: (.*?)\*\*', body).group(1)
    tasks[m.group(1)] = (codes, ans)
def py(code): return subprocess.run(['python3', '-c', code], capture_output=True, text=True).stdout
def cbin(code):
    f = os.path.join(TMP, 'p.c'); open(f, 'w').write(code); b = os.path.join(TMP, 'p%d' % hash(code))
    subprocess.run(['gcc', '-w', '-o', b, f, '-lm'], check=True); return b
def c(code, inp=''): return subprocess.run([cbin(code)], input=inp, capture_output=True, text=True).stdout
def cinv(code, rng, target):
    b = cbin(code)
    return ', '.join(str(k) for k in rng if subprocess.run([b], input=str(k), capture_output=True, text=True).stdout.strip() == target)
H = lambda v: '%04X' % (v & 0xffff)
def regs(code, names, init=None):
    out, r = run(code, init=init or {}); return ', '.join('%s = %s' % (n.upper(), H(r[n])) for n in names)
def printed(code):
    out, r = run(code); d = {}
    for l in out:
        k, v = l.split(' = '); d.setdefault(k, v)
    return d
def combos(f): return ', '.join(str(4*a+2*b+cc) for a, b, cc in itertools.product([0, 1], repeat=3) if f(a, b, cc))
def dff(next_, xs):
    y = (0, 0, 0)
    for x in xs: y = next_(x, *y)
    return y[0]*4 + y[1]*2 + y[2]          # y = (Y2, Y1, Y0)
def asm_inv(code, rng):
    return ', '.join('%X' % b for b in rng if run(code, init={'bx': b})[1]['ax'] & 0xffff == 0)
def tof(a, b, cc):
    cc ^= a & b; a ^= cc; b ^= a & cc; return a, b, cc
nand = lambda a, b: 1 - (a & b)
CHK = {
 '1.1': lambda C: py(C[0]), '1.2': lambda C: c(C[0], '100'),
 '1.3': lambda C: '%s, SP = %s' % (regs(C[0], ['ax']), H(run(C[0])[1]['sp'])),
 '1.4': lambda C: c(C[0]), '1.5': lambda C: cinv(C[0], range(0, 2001), '20'),
 '1.6': lambda C: py(C[0]), '1.7': lambda C: combos(lambda a, b, cc: nand(a, b) ^ (b | cc)),
 '2.1': lambda C: py(C[0]), '2.2': lambda C: py(C[0]),
 '2.3': lambda C: 'SP = %s, AX = %s' % (printed(C[0])['sp'], H(run(C[0])[1]['ax'])),
 '2.4': lambda C: c(C[0]), '2.5': lambda C: cinv(C[0], range(1, 1001), '41, 28'),
 '2.6': lambda C: c(C[0], 'a1-2b3\n'),
 '2.7': lambda C: str(dff(lambda x, y2, y1, y0: (y1 & (1-y2), y0 ^ y1, x), [1, 1, 0, 1, 0, 0])),
 '3.1': lambda C: py(C[0]), '3.2': lambda C: c(C[0], '100 7'),
 '3.3': lambda C: regs(C[0], ['ax', 'dx'], {'bx': 0x64}), '3.4': lambda C: c(C[0]), '3.5': lambda C: c(C[0]),
 '3.6': lambda C: cinv(C[0], range(10, 100), '14'),
 '3.7': lambda C: combos(lambda a, b, cc: [cc, 1-cc, 0, 1][2*a+b]),
 '4.1': lambda C: py(C[0]), '4.2': lambda C: py(C[0]), '4.3': lambda C: regs(C[0], ['ax', 'cx']),
 '4.4': lambda C: c(C[0]), '4.5': lambda C: c(C[0]), '4.6': lambda C: py(C[0]),
 '4.7': lambda C: '; '.join('a=%d, b=%d, c=%d' % i for i in itertools.product([0, 1], repeat=3) if tof(*i) == (1, 0, 1)),
 '5.1': lambda C: py(C[0]), '5.2': lambda C: c(C[0]), '5.3': lambda C: asm_inv(C[0], range(1000)),
 '5.4': lambda C: c(C[0]), '5.5': lambda C: c(C[0]), '5.6': lambda C: cinv(C[0], range(10, 100), '18'),
 '5.7': lambda C: str(dff(lambda x, y2, y1, y0: (y1, y0, x ^ y2), [1, 0, 0, 1, 1])),
 '6.1': lambda C: py(C[0]), '6.2': lambda C: py(C[0]),
 '6.3': lambda C: 'SP = %s, AX = %s' % (printed(C[0])['sp'], printed(C[0])['ax']),
 '6.4': lambda C: cinv(C[0], range(1, 1001), '40, 3c'), '6.5': lambda C: c(C[0]),
 '6.6': lambda C: c(C[0], 'ala ma kota. i psa\n'),
 '6.7': lambda C: '; '.join('A=%d, B=%d, C=%d' % (a, b, cc) for a, b, cc in itertools.product([0, 1], repeat=3)
                             if ((a ^ b) & cc, (1 - (a | cc)) | (b & cc)) == (1, 1)),
}
norm = lambda s: ' '.join(s.split())
ok = 0
for k in sorted(tasks):
    got = norm(CHK[k](tasks[k][0])); exp = norm(tasks[k][1]); good = got == exp; ok += good
    print('%s %-4s oczekiwane: %-32s obliczone: %s' % ('OK ' if good else 'BŁĄD', k, exp, got))
print('Zgodnych: %d / %d (zadań w pliku: %d)' % (ok, len(CHK), len(tasks)))
