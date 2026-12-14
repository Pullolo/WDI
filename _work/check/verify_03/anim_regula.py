import sys
sys.path.insert(0, '/home/user/WDI/_work/tools')
from asm_sim import run
# Animation rule "licz zwykłymi liczbami (także ujemnymi), na końcu modulo 65536":
o, r = run("mov ax, -6\nmov dx, 0\nmov bx, 2\ndiv bx")
print('div: -6/2 ->', f"{r['ax']:04X}", ' "zwykłe liczby" dałyby', f"{(-3) % 65536:04X}")
o, r = run("mov ax, -6\nmov bx, 2\nmul bx")
print('mul: DX =', f"{r['dx']:04X}", ' "zwykłe liczby" (-12 -> DX:AX=FFFFFFF4) dałyby DX = FFFF')
# Animation: "Przed div zawsze mov dx, 0" vs lecture slide 55 (mul ax / mov bx,10 / div bx, no zeroing) and notes zad. 27
o, r = run("mov ax, 300\nmul ax\nmov bx, 10\ndiv bx"); print('zad27 (bez zerowania DX):', f"AX={r['ax']:04X} DX={r['dx']:04X}")
o, r = run("mov ax, 300\nmul ax\nmov bx, 10\nmov dx, 0\ndiv bx"); print('zad27 z "mov dx,0" (rada z filmu):', f"AX={r['ax']:04X} DX={r['dx']:04X}", '(=24464/10 -> zly iloraz)')
