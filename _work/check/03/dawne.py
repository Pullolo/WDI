# Zadania z dawnych testów (rozdz. 03) + przykłady z wykładu — sprawdzenie asm_sim
import sys, re, subprocess, io, contextlib
sys.path.insert(0, "/home/user/WDI/_work/tools")
sys.path.insert(0, "/home/user/WDI/_work/check/03/trening")
from asm_sim import run
from lib import trace, md_table
TAB = "--tables" in sys.argv
def show(src, init, regs):
    if TAB:
        print(md_table(trace(src, init)[2], regs)); print()

# 1) Test 2025-12-19 zad. 3  (oficjalnie: F, 2)
src = open("t25_z3.asm").read()
sols = [x for x in range(32000) if run(src, {"bx": x, "cx": 0x1234, "dx": 0x5678})[1]["ax"] == 0]
print("T2025 z3:", [f"{s:X}" for s in sols]); assert sols == [2, 15]
show(src, {"bx": 15, "cx": 0x1234, "dx": 0x5678}, ("ax", "bx", "cx", "dx"))
show(src, {"bx": 2, "cx": 0x1234, "dx": 0x5678}, ("ax", "bx", "cx", "dx"))
# wzór
assert [x for x in range(32000) if (x*x - 17*x + 30) % 65536 == 0] == [2, 15]

# 2) Test 2022-12-15 zad. 2 (oficjalnie ax = 0007, bx = 0007)
src = open("t22_z2.asm").read()
out, r = run(src, {"ax": 21, "bx": 28}); print("T2022 z2:", out); assert out == ["ax = 0007", "bx = 0007"]
assert r["sp"] == 0x0FEC, hex(r["sp"]); print("T2022 z2: SP na końcu = 0FEC (5 x call, bez ret)")
show(src, {"ax": 21, "bx": 28}, ("ax", "bx", "sp"))

# 3) Egz. popr. 2024-02-19 zad. 3a/3b (oficjalnie: dx, dx ; and ax, 1)
src = open("e24_z3a.asm").read()
for a in range(65536):
    o1, r1 = run(src, {"ax": a, "dx": 0xABCD, "cx": 0x1111})
    assert o1 == [f"ax = {a % 2:04X}"] and r1["cx"] == 0x1111 and r1["dx"] == 0xABCD
    assert run("and ax, 1", {"ax": a})[1]["ax"] == a % 2
print("E2024popr z3a/z3b OK")
# bez wyzerowania DX: błąd przepełnienia albo zły wynik
try:
    o, _ = run(open("e24_z3a_bez.asm").read(), {"ax": 7, "dx": 0xABCD}); print("  bez sub dx,dx:", o)
except Exception as e:
    print("  bez sub dx,dx dla DX=ABCD:", e)
o, _ = run(open("e24_z3a_bez.asm").read(), {"ax": 7, "dx": 1}); print("  bez sub dx,dx, DX=1, AX=7:", o)
show(src, {"ax": 7, "dx": 0xABCD, "cx": 0x1111}, ("ax", "cx", "dx"))

# 4) Egz. popr. 2024-02-19 zad. 5 (oficjalnie: xor 0x8000)
src = open("e24_z5.asm").read()
import struct
def f2dxax(x):
    b = struct.unpack("<I", struct.pack("<f", x))[0]; return b >> 16, b & 0xFFFF
for x in (-4.0, 4.0, 1.5, -0.15625, 1e10):
    dx, ax = f2dxax(x)
    out, r = run(src, {"dx": dx, "ax": ax})
    y = struct.unpack("<f", struct.pack("<I", (r["dx"] << 16) | r["ax"]))[0]
    assert y == -x, (x, y)
print("E2024popr z5 OK (DX:AX z -4.0 =", [f"{v:04X}" for v in f2dxax(-4.0)], "->", [f"{v:04X}" for v in f2dxax(4.0)], ")")
show(src, {"dx": 0xC080, "ax": 0}, ("ax", "bx", "dx"))

# 5) Egzamin 2024-02-07 zad. 5 (oficjalnie CX = 0004) — przekształcenie AWK + asm
awk = r'''/call/                  {next;}
NF > 2 && $NF ~/[^0-9]/ {$NF= "cx";
                         print $0;
                         next;}
                        {print $0;}'''
new = subprocess.run(["awk", awk, "e24_z2_src.asm"], capture_output=True, text=True).stdout
print("E2024 z5 — program po AWK:\n" + new)
sols = [c for c in range(65536) if run(new, {"cx": c})[1]["ax"] == 0x000C]
print("E2024 z5 CX:", sols); assert sols == [4]
show(new, {"cx": 4}, ("ax", "cx", "dx"))
# zad. 2 tego egzaminu (rozdz. 04): AX = 000E
o, _ = run(open("e24_z2_src.asm").read()); print("E2024 z2 (rozdz. 04):", o); assert o == ["ax = 000E"]

# 6) Test 2024-12-19 zad. 3 (oficjalnie AX = 0008): filtr re.search("[a-z]+[,]", line)
lines = open("t24_z2_src.asm").read().splitlines(keepends=True)
kept = "".join(l for l in lines if re.search("[a-z]+[,]", l))
print("T2024 z3 — linie po filtrze:\n" + kept)
o, r = run(kept + "printReg ax\n"); print("T2024 z3:", o); assert o == ["ax = 0008"]
o, _ = run(open("t24_z2_src.asm").read()); print("T2024 z2 (rozdz. 04):", o); assert o == ["ax = 0018"]
show(kept, None, ("ax", "bx", "dx", "sp"))

# ---- przykłady z wykładu
ex = [
 ("W3 s49 3*ax", "mov bx, ax\nadd ax, ax\nadd ax, ax\nsub ax, bx", {"ax": 3, "bx": 5}, {"ax": 9, "bx": 3}),
 ("W3 s52 3*ax krócej", "mov bx, ax\nadd ax, ax\nadd ax, bx", {"ax": 3, "bx": 5}, {"ax": 9, "bx": 3}),
 ("W3 s55 (ax*ax)%10", "mul ax\nmov bx, 10\ndiv bx\nmov bx, dx", {"ax": 7, "bx": 7, "dx": 7}, {"ax": 4, "bx": 9, "dx": 9}),
 ("W3 s56 dx=258", "mov dx, 258\nprintReg dx", {}, {"dx": 0x102}),
 ("W3 s58 (ax=2)", "mov ax, 2\nmov bx, ax\nadd ax, ax\nadd ax, bx", {}, {"ax": 6}),
 ("W3 s69 min(5,3)", "mov ax, bx\ncmp ax, cx\njng ok\nmov ax, cx\nok: return0", {"bx": 5, "cx": 3}, {"ax": 3}),
 ("W3 s80 gcd(9,6)", open("gcd.asm").read(), {"ax": 9, "bx": 6}, {"ax": 3, "bx": 3}),
 ("W4 s7 eax", open("question.asm").read(), {}, {"ax": 3}),
 ("W4 s12 symb. x=15", open("sym.asm").read(), {"ax": 15}, {"ax": 5, "dx": 1}),
 ("-17", "mov ax, -17", {}, {"ax": 0xFFEF}),
 ("-17*15", "mov ax, -17\nmov bx, 15\nmul bx", {}, {"ax": 0xFF01, "dx": 0x000E}),
 ("-17*2", "mov ax, -17\nmov bx, 2\nmul bx", {}, {"ax": 0xFFDE, "dx": 0x0001}),
 ("neg 5", "mov ax, 5\nneg ax", {}, {"ax": 0xFFFB}),
 ("FFFF+1", "mov ax, 0xFFFF\nadd ax, 1", {}, {"ax": 0}),
 ("7FFF+1", "mov ax, 0x7FFF\nadd ax, 1", {}, {"ax": 0x8000}),
 ("300*300", "mov ax, 300\nmov bx, 300\nmul bx", {}, {"ax": 0x5F90, "dx": 1}),
 ("inc/dec", "mov ax, 0xFFFF\ninc ax\nmov bx, 0\ndec bx", {}, {"ax": 0, "bx": 0xFFFF}),
 ("cmp ze znakiem", "mov ax, -1\nmov cx, 0\ncmp ax, 1\njg d\nmov cx, 1\nd: nop", {}, {"cx": 1}),
 ("sum 1..4 (cx)", "mov ax, 0\nmov cx, 4\np: add ax, cx\ndec cx\ncmp cx, 0\njg p", {}, {"ax": 10, "cx": 0}),
]
for name, s, init, exp in ex:
    _, r = run(s, init)
    bad = {k: hex(r[k]) for k, v in exp.items() if r[k] != v}
    print(("OK  " if not bad else "!!! ") + name, bad if bad else "")
    assert not bad
show(open("gcd.asm").read(), {"ax": 9, "bx": 6}, ("ax", "bx"))
show("mov ax, bx\ncmp ax, cx\njng ok\nmov ax, cx\nok: return0", {"bx": 5, "cx": 3}, ("ax", "bx", "cx"))
print("WSZYSTKO OK")
