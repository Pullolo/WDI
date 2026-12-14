# Przeszukanie wartości początkowych dla zadań odwrotnych z asemblera (trening rozdz. 04)
import sys
sys.path.insert(0, "/home/user/WDI/_work/tools")
from asm_sim import run

def src(name):
    return open(name, encoding="utf-8").read()

# Zad. a11: AX = 000C, CX naturalna 1..100 (i dodatkowo 0..2000 oraz ujemne)
s = src("a11_odwr.asm")
hits = [cx for cx in range(0, 2001) if run(s, init={"cx": cx})[1]["ax"] == 0x0C]
neg = [cx for cx in range(0x8000, 0x10000, 97) if run(s, init={"cx": cx})[1]["ax"] == 0x0C]
print("a11: CX ->", hits, " (ujemne CX dające 000C:", neg, ")")

# Zad. a12: AX = 0023, BX < 1000 (oraz pełny zakres 0..FFFF)
s = src("a12_odwr.asm")
hits = [bx for bx in range(0, 0x10000) if run(s, init={"bx": bx})[1]["ax"] == 0x23]
print("a12: BX ->", hits)

# Zad. a16: program z testu 2023 A, mov cx, N; wypisano si = 0020; N w 0..99
base = src("a09_fib.asm")
hits = []
for n in range(0, 100):
    out, regs = run(base.replace("mov cx, 5", f"mov cx, {n}"))
    if out[0] == "si = 0020":
        hits.append(n)
print("a16: N ->", hits)
for n in (0, 1, 5, 7):
    out, regs = run(base.replace("mov cx, 5", f"mov cx, {n}"))
    print("   N =", n, out)
