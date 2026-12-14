import sys, struct
sys.path.insert(0, '/home/user/WDI/_work/tools')
from asm_sim import run, AsmError
A = lambda f: open('asm/' + f).read()

# 2025 z3: brute force BX 0..31999 (natural numbers < 32000), CX/DX arbitrary
src = A('t2025.asm')
sol = [b for b in range(0, 32000) if run(src, init={'bx': b, 'cx': 0x1234, 'dx': 0x5678})[1]['ax'] == 0]
print('2025 z3 BX:', [hex(b) for b in sol])
# independent check w/o simulator
sol2 = [x for x in range(32000) if ((-17 * x) + x * x + 30) % 65536 == 0]
print('2025 z3 (pure math):', sol2)
# CX, DX restored?
o, r = run(src, init={'bx': 15, 'cx': 0x1234, 'dx': 0x5678})
print('  x=15 final', {k: hex(v) for k, v in r.items()})

# 2022 z2
o, r = run(A('t2022.asm'), init={'ax': 21, 'bx': 28})
print('2022 z2:', o, 'SP', hex(r['sp']))

# Egz popr 3a: compare with ax%2 for all AX, random cx/dx
src = A('e24p_3a.asm')
ok = all(run(src, init={'ax': a, 'cx': 0x1111, 'dx': 0xABCD})[1]['ax'] == a % 2 for a in range(65536))
print('Egz popr 3a sub dx,dx == ax%2 for all:', ok)
o, r = run(src, init={'ax': 7, 'cx': 0x1111, 'dx': 0xABCD}, trace=False)
print('  trace end', {k: hex(v) for k, v in r.items()})
ok = all(run('and ax, 1', init={'ax': a})[1]['ax'] == a % 2 for a in range(65536))
print('Egz popr 3b and ax,1:', ok)
# what happens without zeroing DX
try:
    print(run(src.replace('sub  dx, dx', 'nop'), init={'ax': 7, 'cx': 0x1111, 'dx': 0xABCD}))
except AsmError as e:
    print('  bez zerowania DX:', e)

# Egz popr 5
src = A('e24p_5.asm')
ok = all(run(src, init={'dx': d})[1]['dx'] == d ^ 0x8000 for d in range(65536))
print('Egz popr 5 xor bx,0x8000 flips sign for all DX:', ok)
for f in (-4.0, 4.0):
    w = struct.unpack('<I', struct.pack('<f', f))[0]
    o, r = run(src, init={'dx': w >> 16, 'ax': w & 0xFFFF})
    nw = (r['dx'] << 16) | r['ax']
    print('  ', f, hex(w), '->', struct.unpack('<f', struct.pack('<I', nw))[0])

# Egz 1 z2 (for reference) and z5 (after real AWK)
o, r = run(A('e24_2.asm'))
print('Egz1 z2:', o)
src = A('e24_5_awk_out.asm')
sol = [c for c in range(65536) if run(src, init={'cx': c})[1]['ax'] == 12]
print('Egz1 z5 CX:', [hex(c) for c in sol])

# 2024 z2/z3
o, r = run(A('t2024_2.asm')); print('2024 z2 AX', hex(r['ax']))
for sp in (0x1000, 0xFFFE, 0x0100):
    o, r = run(A('t2024_3_out.asm'), sp=sp); print('2024 z3 AX (sp=%x)' % sp, hex(r['ax']))
