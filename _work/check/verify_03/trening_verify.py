import sys
sys.path.insert(0, '/home/user/WDI/_work/tools')
from asm_sim import run, AsmError
A = lambda f: open('trening/' + f).read()
H = lambda v: f'{v:04X}'
def R(f, **init):
    o, r = run(A(f), init=init)
    return o, {k: H(v) for k, v in r.items() if k in ('ax','bx','cx','dx')}
def count_exec(f, needle, **init):
    # run with trace and count executions of a line containing needle
    import io, contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        run(A(f), init=init, trace=True)
    return sum(1 for l in buf.getvalue().splitlines() if l.split('|')[0].strip().split(';')[0].strip().endswith(needle) or l.split('|')[0].strip().startswith(needle) or (needle in l.split('|')[0]))

print('z01', R('z01.asm'))
print('z02', R('z02.asm'))
print('z03', R('z03.asm'))
print('z04', R('z04.asm'))
print('z05', R('z05.asm'))
print('z06a', R('z06.asm'), 'z06b', R('z06b.asm'))
print('z07', R('z07.asm'))
# z08 toy von Neumann machine (own interpreter)
mem = {10+i: v for i, v in enumerate([4,0,5, 4,1,3, 0,0,1, 3,0,2])}
Rg = [0, 0]; ic = 10; ics = []
while ic in mem:
    op, a1, a2 = mem[ic], mem[ic+1], mem[ic+2]; ic += 3; ics.append(ic)
    if op == 0: Rg[a1] += Rg[a2]
    elif op == 1: Rg[a1] += a2
    elif op == 2: Rg[a1] -= Rg[a2]
    elif op == 3: Rg[a1] -= a2
    elif op == 4: Rg[a1] = a2
print('z08 IC after fetches', ics, 'R0,R1 =', Rg)
print('z09', R('z09.asm'), 'add executed', count_exec('z09.asm', 'add ax, cx'))
print('z10', R('z10.asm'))
print('z11', R('z11.asm', ax=36, bx=60), 'cmp executed', count_exec('z11.asm', 'cmp ax, bx', ax=36, bx=60))
print('z12a', R('z12a.asm'), 'z12b', R('z12b.asm'))
print('z13', R('z13.asm'))
s = [x for x in range(65536) if R('z14.asm', ax=x)[0] == ['ax = 0007', 'dx = 0002']]
print('z14 initial AX (0..FFFF):', [H(x) for x in s])
s = [x for x in range(1, 101) if R('z15.asm', ax=x)[0] == ['cx = 0005']]
print('z15 AX in 1..100:', [hex(x) for x in s])
def z15(x):
    cx = 0
    while True:
        cx += 1; x = (x - 3) & 0xFFFF
        sx = x - 65536 if x >= 32768 else x
        if not sx > 0: return cx
print('z15 AX in 0..FFFF (python model):', [hex(x) for x in range(65536) if z15(x) == 5])
s = [x for x in range(0, 100) if R('z16.asm', ax=x)[1]['ax'] == '0005']
print('z16 AX<100:', [hex(x) for x in s])
s2 = []
for x in range(65536):
    try:
        if R('z16.asm', ax=x)[1]['ax'] == '0005': s2.append(x)
    except AsmError: pass
print('z16 AX full range:', [hex(x) for x in s2])
print('z17', R('z17.asm'))
print('z18', R('z18.asm'))
s = [x for x in range(30000) if R('z19.asm', bx=x, cx=0x1234, dx=0x4321)[1]['ax'] == '0000']
print('z19 BX<30000:', [hex(x) for x in s])
o, r = run(A('z19.asm'), init={'bx': 5}, trace=False)
print('z20', R('z20.asm'), 'pętla obroty', count_exec('z20.asm', 'add ax, 3'))
try:
    run(A('z20_jne.asm'), max_steps=100000); print('z20 jne: terminated!?')
except AsmError as e: print('z20 jne:', e)
print('z21', R('z21.asm'))
print('z22', R('z22.asm', bx=5, cx=0xFFFE, dx=3))
print('z23', R('z23.asm'), 'dec dx executed', count_exec('z23.asm', 'dec dx'))
s = [x for x in range(40000) if R('z24.asm', bx=x, cx=7, dx=9)[1]['ax'] == '0000']
print('z24 BX<40000:', [hex(x) for x in s])
s = [x for x in range(65536) if R('z25.asm', ax=x)[0] == ['ax = 0006']]
print('z25 AX full:', [hex(x) for x in s])
ok = all(R('z26.asm', ax=a, cx=0x1357, dx=0x2468)[1]['ax'] == H(a & 15) for a in range(65536))
print('z26 equiv and ax,15:', ok, 'AX=1234h ->', R('z26.asm', ax=0x1234)[1]['ax'])
print('z27', R('z27.asm'))
o, r = run('mov ax, 300\nmul ax'); print('   z27 after mul DX', H(r['dx']))
s = [c for c in range(1000) if R('z29.asm', cx=c)[0] == ['ax = 0024']]
print('z29 CX<1000:', s)
# z28 Turing machine (own interpreter)
T = {('S0','0'):('0','R','S0'), ('S0','1'):('1','R','S0'), ('S0','b'):('b','L','S1'),
     ('S1','0'):('1','L','Kon'), ('S1','1'):('0','L','S1'), ('S1','b'):('1','L','Kon')}
tape = dict(enumerate('1011')); pos = 0; st = 'S0'; n = 0
while st != 'Kon':
    sym = tape.get(pos, 'b'); w, m, ns = T[(st, sym)]; tape[pos] = w; pos += 1 if m == 'R' else -1; st = ns; n += 1
print('z28 tape', ''.join(tape.get(i,'b') for i in range(min(tape), max(tape)+1)), 'steps', n)
# z28 edge: all ones 111 -> ?
tape = dict(enumerate('111')); pos = 0; st = 'S0'
while st != 'Kon':
    sym = tape.get(pos, 'b'); w, m, ns = T[(st, sym)]; tape[pos] = w; pos += 1 if m == 'R' else -1; st = ns
print('   z28 for 111:', ''.join(tape.get(i,'b') for i in range(min(tape), max(tape)+1)))
