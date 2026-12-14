# Sprawdzenie WSZYSTKICH zadań treningowych z rozdziału 03 (asm_sim + brute force).
# Uruchom:  python3 check_trening.py            -> same asercje
#           python3 check_trening.py --tables   -> dodatkowo tabelki śledzenia (Markdown)
import sys
from lib import run, trace, md_table, check, s16

TAB = "--tables" in sys.argv
T = {}   # nazwa -> (src, init, regs do tabeli)

def task(name, src, init=None, regs=("ax", "bx"), **kw):
    T[name] = (src, init, regs)
    out, r = check(name, src, init, **kw)
    if TAB:
        _, _, rows = trace(src, init)
        print(md_table(rows, regs)); print()
    return out, r

# ---------------- ROZGRZEWKA ----------------
task("R1", """mov ax, 7
mov bx, ax
add ax, ax
add ax, bx
sub ax, 1
printReg ax""", expect_out=["ax = 0014"])

task("R2", """mov dx, 300
printReg dx
mov cx, 1000
printReg cx""", regs=("cx", "dx"), expect_out=["dx = 012C", "cx = 03E8"])

task("R3", """mov ax, 5
sub ax, 8
mov cx, 0
dec cx
printReg ax
printReg cx""", regs=("ax", "cx"), expect_out=["ax = FFFD", "cx = FFFF"])

task("R4", """mov ax, 0x100
mov bx, 0x100
mul bx
printReg dx
printReg ax""", regs=("ax", "bx", "dx"), expect_out=["dx = 0001", "ax = 0000"])

task("R5", """mov ax, 100
mov dx, 0
mov bx, 7
div bx
printReg ax
printReg dx""", regs=("ax", "bx", "dx"), expect_out=["ax = 000E", "dx = 0002"])

R6 = """mov ax, {a}
mov bx, 9
cmp ax, bx
jg wieksze
mov cx, 1
jmp koniec
wieksze: mov cx, 2
koniec: printReg cx"""
task("R6a", R6.format(a=5), regs=("ax", "bx", "cx"), expect_out=["cx = 0001"])
task("R6b", R6.format(a=12), regs=("ax", "bx", "cx"), expect_out=["cx = 0002"])

task("R7", """mov ax, 1
mov bx, 2
push ax
push bx
pop ax
pop bx
printReg ax
printReg bx""", expect_out=["ax = 0002", "bx = 0001"])

# R8: maszyna z przykładowymi kodami operacji ze slajdu (0..4)
def vn(mem, start, R):
    ic = start
    log = []
    while ic in mem:
        op, a, b = mem[ic], mem[ic + 1], mem[ic + 2]
        ic += 3                      # 2. next instruction
        if op == 0: R[a] = R[a] + R[b]
        elif op == 1: R[a] = R[a] + b
        elif op == 2: R[a] = R[a] - R[b]
        elif op == 3: R[a] = R[a] - b
        elif op == 4: R[a] = b
        log.append((op, a, b, dict(R), ic))
    return R, log
prog = [4, 0, 5, 4, 1, 3, 0, 0, 1, 3, 0, 2]
mem = {10 + i: v for i, v in enumerate(prog)}
R, log = vn(mem, 10, {0: 0, 1: 0})
print("R8:", R, log)
assert R == {0: 6, 1: 3}
# slajd W3 s06/s07: 10: 1 0 1 ; R0=3, R1=5 -> R0 = 4
R2_, _ = vn({10: 1, 11: 0, 12: 1}, 10, {0: 3, 1: 5}); assert R2_[0] == 4
print("OK  R8 (R0=6, R1=3; IC po pobraniu pierwszej instrukcji = 13)")

# ---------------- POZIOM TESTU ----------------
_, _ = task("P1", """mov ax, 0
mov cx, 5
pet: add ax, cx
dec cx
cmp cx, 0
jg pet
printReg ax""", regs=("ax", "cx"), expect_out=["ax = 000F"])
_, _, rows = trace(T["P1"][0]); print("   P1: add wykonane", sum(1 for i, _ in rows if i.startswith("pet:")), "razy")

task("P2", """mov ax, 1
mov cx, 0
pet: add ax, ax
inc cx
cmp ax, 1000
jl pet
printReg ax
printReg cx""", regs=("ax", "cx"), expect_out=["ax = 0400", "cx = 000A"])

GCD = """whi: cmp ax, bx
     je  fin
     jle els
     sub ax, bx
     jmp od
els: sub bx, ax
 od: jmp whi
fin: printReg ax"""
task("P3", GCD, {"ax": 36, "bx": 60}, expect_out=["ax = 000C"])
_, _, rows = trace(GCD, {"ax": 36, "bx": 60})
print("   P3: cmp wykonane", sum(1 for i, _ in rows if "cmp" in i), "razy; sub:", sum(1 for i, _ in rows if "sub" in i))

task("P4", """mov ax, 1000
mov bx, 1000
mul bx
printReg dx
printReg ax""", regs=("ax", "bx", "dx"), expect_out=["dx = 000F", "ax = 4240"])
assert 1000 * 1000 == 0x000F4240

task("P5", """mov ax, -1
mov bx, -1
mul bx
printReg dx
printReg ax""", regs=("ax", "bx", "dx"), expect_out=["dx = FFFE", "ax = 0001"])
assert 0xFFFF * 0xFFFF == 0xFFFE0001

task("P6", """mov ax, 17
mov dx, 1
mov bx, 4
div bx
printReg ax
printReg dx""", regs=("ax", "bx", "dx"), expect_out=["ax = 4004", "dx = 0001"])
assert divmod(0x10011, 4) == (0x4004, 1)

P7 = """add ax, 3
mov bx, 5
mov dx, 0
div bx
printReg ax
printReg dx"""
sol = [x for x in range(65536) if run(P7, {"ax": x})[0] == ["ax = 0007", "dx = 0002"]]
print("P7 rozwiązania (0..FFFF):", [hex(s) for s in sol]); assert sol == [0x22]
task("P7", P7, {"ax": 0x22}, regs=("ax", "bx", "dx"), expect_out=["ax = 0007", "dx = 0002"])

P8 = """mov cx, 0
pet: add cx, 1
sub ax, 3
cmp ax, 0
jg pet
printReg cx"""
sol = [x for x in range(1, 101) if run(P8, {"ax": x})[0] == ["cx = 0005"]]
print("P8 rozwiązania (1..100):", [hex(s) for s in sol]); assert sol == [13, 14, 15]
task("P8", P8, {"ax": 13}, regs=("ax", "cx"), expect_out=["cx = 0005"])

P9 = """mov bx, 7
mov dx, 0
div bx
add ax, dx
printReg ax"""
sol = [x for x in range(0, 100) if run(P9, {"ax": x})[0] == ["ax = 0005"]]
print("P9 rozwiązania (<100):", [f"{s:X}" for s in sol]); assert sol == [5, 11, 17, 23, 29, 35]
task("P9", P9, {"ax": 23}, regs=("ax", "bx", "dx"), expect_out=["ax = 0005"])

task("P10", """mov ax, 100
mov cx, 0
pet: cmp ax, 7
jl kon
sub ax, 7
inc cx
jmp pet
kon: printReg cx
printReg ax""", regs=("ax", "cx"), expect_out=["cx = 000E", "ax = 0002"])

task("P11", """mov ax, 1
mov bx, 2
mov cx, 3
push ax
push bx
push cx
pop ax
pop cx
pop bx
printReg ax
printReg bx
printReg cx""", regs=("ax", "bx", "cx"), expect_out=["ax = 0003", "bx = 0001", "cx = 0002"])

P12 = """push dx
push cx
mov ax, -9
mul bx
push ax
mov ax, bx
mul bx
pop cx
add ax, cx
add ax, 20
pop cx
pop dx"""
sol = []
for x in range(30000):
    o, r = run(P12, {"bx": x, "cx": 0x1111, "dx": 0x2222})
    assert r["cx"] == 0x1111 and r["dx"] == 0x2222
    if r["ax"] == 0: sol.append(x)
print("P12 rozwiązania (<30000):", [f"{s:X}" for s in sol]); assert sol == [4, 5]
task("P12", P12, {"bx": 5, "cx": 0x1111, "dx": 0x2222}, regs=("ax", "bx", "cx", "dx"), expect_regs={"ax": 0})

task("P13", """mov cx, 9
mov ax, 0
pet: add ax, 3
sub cx, 2
cmp cx, 0
jg pet
printReg ax
printReg cx""", regs=("ax", "cx"), expect_out=["ax = 000F", "cx = FFFF"])

task("P14", """mov ax, 1234
mov bx, 10
mov cx, 0
pet: mov dx, 0
div bx
add cx, dx
cmp ax, 0
jne pet
printReg cx""", regs=("ax", "cx", "dx"), expect_out=["cx = 000A"])

MAX3 = """mov ax, bx
cmp ax, cx
jnl d1
mov ax, cx
d1: cmp ax, dx
jnl d2
mov ax, dx
d2: printReg ax"""
task("P15", MAX3, {"bx": 5, "cx": 0xFFFE, "dx": 3}, regs=("ax", "bx", "cx", "dx"), expect_out=["ax = 0005"])

P16 = """mov ax, 0
mov cx, 3
zew: mov dx, 4
wew: inc ax
dec dx
cmp dx, 0
jg wew
dec cx
cmp cx, 0
jg zew
printReg ax"""
task("P16", P16, regs=("ax", "cx", "dx"), expect_out=["ax = 000C"])
_, _, rows = trace(P16); print("   P16: dec dx wykonane", sum(1 for i, _ in rows if i == "dec dx"), "razy")

# P17 (zad. 24 w notatkach): pułapki z 2022 (komentarz po średniku, call bez ret) + neg + jng
P17 = """     mov ax, 7
     mov cx, 0
pet: neg ax          ; ax = -ax
     inc cx ; inc cx
     cmp ax, 0
     jng pet
     call kon
     mov ax, 1
     mov cx, 1
kon: printReg ax
     printReg cx
     return0"""
out, r = task("P17", P17, regs=("ax", "cx", "sp"), expect_out=["ax = 0007", "cx = 0002"])
assert r["sp"] == 0x0FFC, hex(r["sp"])
_, _, rows = trace(P17)
assert rows[2][1]["ax"] == 0xFFF9           # po pierwszym neg: -7
# warianty błędne: wykonany komentarz -> CX = 0004
assert run(P17.replace("inc cx ; inc cx", "inc cx\n     inc cx"))[0] == ["ax = 0007", "cx = 0004"]
print("   P17: SP = 0FFC, po neg AX = FFF9, wariant z wykonanym komentarzem -> cx = 0004")

# ---------------- TRUDNIEJSZE ----------------
H1 = """push dx
push cx
mov ax, -10
mul bx
push ax
mov ax, bx
mul bx
pop cx
add ax, cx
add ax, 16
pop cx
pop dx"""
sol = [x for x in range(40000) if run(H1, {"bx": x})[1]["ax"] == 0]
print("H1 rozwiązania (<40000):", [f"{s:X}" for s in sol]); assert sol == [2, 8, 0x8002, 0x8008]
sol_all = [x for x in range(65536) if (x * x - 10 * x + 16) % 65536 == 0]
print("   H1 wszystkie mod 65536:", [f"{s:X}" for s in sol_all])
task("H1", H1, {"bx": 0x8008}, regs=("ax", "bx", "cx", "dx"), expect_regs={"ax": 0})

H2 = """mov cx, ax
mul ax
add ax, cx
printReg ax"""
sol = [x for x in range(65536) if run(H2, {"ax": x})[0] == ["ax = 0006"]]
print("H2 rozwiązania (0..FFFF):", [f"{s:X}" for s in sol]); assert sol == [2, 0xFFFD]
task("H2", H2, {"ax": 0xFFFD}, regs=("ax", "cx", "dx"), expect_out=["ax = 0006"])

H3 = """push cx
push dx
mov cx, 16
mov dx, 0
div cx
mov ax, dx
pop dx
pop cx"""
for a in range(65536):
    _, r1 = run(H3, {"ax": a, "cx": 0x1357, "dx": 0x2468})
    _, r2 = run("and ax, 15", {"ax": a, "cx": 0x1357, "dx": 0x2468})
    assert r1["ax"] == a % 16 == r2["ax"] and r1["cx"] == 0x1357 and r1["dx"] == 0x2468
print("OK  H3: sekwencja == ax %= 16 == and ax, 15 dla wszystkich AX")

task("H4", """mov ax, 300
mul ax
mov bx, 10
div bx
printReg ax
printReg dx""", regs=("ax", "bx", "dx"), expect_out=["ax = 2328", "dx = 0000"])
assert 300 * 300 == 0x15F90 and 90000 // 10 == 0x2328

# H5: maszyna Turinga „dodaj 1”
def tm(tape, table, state="S0", pos=0, final=("Kon",)):
    tape = list(tape); steps = 0
    while state not in final:
        if pos >= len(tape): tape.append("b")
        assert pos >= 0
        w, m, s = table[(state, tape[pos])]
        tape[pos] = w; pos += 1 if m == "R" else -1; state = s; steps += 1
    return "".join(tape).rstrip("b"), steps, state
INC = {("S0", "0"): ("0", "R", "S0"), ("S0", "1"): ("1", "R", "S0"), ("S0", "b"): ("b", "L", "S1"),
       ("S1", "0"): ("1", "L", "Kon"), ("S1", "1"): ("0", "L", "S1"), ("S1", "b"): ("1", "L", "Kon")}
res = tm("1011", INC); print("H5:", res); assert res[:2] == ("1100", 8)
PAR = {("S0", "0"): ("0", "R", "S0"), ("S0", "1"): ("1", "R", "S0"), ("S0", "b"): ("b", "L", "S1"),
       ("S1", "0"): ("0", "R", "Even"), ("S1", "1"): ("1", "R", "Odd")}
print("parzystość 101:", tm("101", PAR, final=("Even", "Odd")), " 110:", tm("110", PAR, final=("Even", "Odd")))
assert tm("101", PAR, final=("Even", "Odd"))[2] == "Odd" and tm("110", PAR, final=("Even", "Odd"))[1:] == (5, "Even")

H6 = """mov ax, 0
pet: add ax, cx
dec cx
cmp cx, 0
jg pet
printReg ax"""
sol = [x for x in range(1000) if run(H6, {"cx": x})[0] == ["ax = 0024"]]
print("H6 rozwiązania (<1000):", sol); assert sol == [8]
# dodatkowo: wzór n(n+1)/2 dla n=1..999 (niezależnie od symulatora)
assert [n for n in range(1, 1000) if (n * (n + 1) // 2) % 65536 == 36] == [8]
task("H6", H6, {"cx": 8}, regs=("ax", "cx"), expect_out=["ax = 0024"])
print("\nWSZYSTKO OK")

# Kontrprzykłady recenzenta: „licz ze znakiem, na końcu mod 65536” NIE działa dla div i DX po mul
assert run("mov ax, -6\nmov dx, 0\nmov bx, 2\ndiv bx\nprintReg ax")[0] == ["ax = 7FFD"]
assert run("mov ax, -6\nmov bx, 2\nmul bx\nprintReg ax\nprintReg dx")[0] == ["ax = FFF4", "dx = 0001"]
# (ax*ax)%10 z wykładu: działa do 809, dla 810 div się przepełnia
assert run("mov ax, 809\nmul ax\nmov bx, 10\ndiv bx\nmov bx, dx\nprintReg bx")[0] == ["bx = 0001"]
try:
    run("mov ax, 810\nmul ax\nmov bx, 10\ndiv bx"); raise SystemExit("!!! oczekiwano przepełnienia div")
except Exception as e:
    print("OK  810*810/10:", e)
# zad. 28: gdyby wyzerować DX przed div, wyszłoby 098E zamiast 2328
assert run("mov ax, 300\nmul ax\nmov bx, 10\nmov dx, 0\ndiv bx\nprintReg ax")[0] == ["ax = 098E"]
print("OK  kontrprzykłady: div(-6)/2 = 7FFD, DX po mul(-6*2) = 0001, zad. 28 z mov dx,0 -> 098E")

# Zad. 20 — wariant z jne zamiast jg: pętla nieskończona (CX zawsze nieparzyste)
try:
    run("""mov cx, 9
mov ax, 0
pet: add ax, 3
sub cx, 2
cmp cx, 0
jne pet""", max_steps=500000)
    raise SystemExit("!!! oczekiwano pętli nieskończonej")
except Exception as e:
    print("OK  zad.20 wariant jne:", e)
# Zad. 15: brzegi
assert run(P8, {"ax": 12})[0] == ["cx = 0004"] and run(P8, {"ax": 16})[0] == ["cx = 0006"]
print("OK  zad.15 brzegi (12 -> 4 obroty, 16 -> 6)")
