import sys; sys.path.insert(0, r"E:/BigProjects/learning-wdi/_work/tools")
from asm_sim import run
src = open("t25_z3.asm", encoding="utf-8").read()
sols = []
for x in range(0, 32000):
    out, regs = run(src, init={"bx": x, "cx": 0x1234, "dx": 0x5678})
    if regs["ax"] == 0:
        sols.append(x)
    assert regs["cx"] == 0x1234 and regs["dx"] == 0x5678
print("rozwiazania (asm_sim):", sols, [hex(s) for s in sols])
# niezaleznie: wzor
sols2 = [x for x in range(65536) if (x*x - 17*x + 30) % 65536 == 0]
print("x^2-17x+30 = 0 mod 65536 dla x w 0..65535:", sols2)
# sprawdzenie posrednich wartosci dla x=15
x=15
print(hex((65536-17)*x), hex(((65536-17)*x) % 65536), hex((-17*x) % 65536))
