import sys; sys.path.insert(0, r"E:/BigProjects/learning-wdi/_work/tools")
from asm_sim import run
def chk(name, src, init=None, expect=None):
    out, regs = run(src, init=init or {})
    ok = (expect is None) or (out == expect)
    print(("OK " if ok else "!! ") + name, out, "" if ok else f"oczekiwano {expect}")
    return out, regs
chk("mov dx,258", "mov dx, 258\nprintReg dx\nreturn0", expect=["dx = 0102"])
chk("3*ax (slajd 58 poprawiony)", "mov ax, 2\nmov bx, ax\nadd ax, ax\nadd ax, bx\nprintReg ax\nprintReg dx\nreturn0", expect=["ax = 0006", "dx = 0000"])
chk("3*ax smelly", "mov bx, ax\nadd ax, ax\nadd ax, ax\nsub ax, bx\nprintReg ax", {"ax":3}, ["ax = 0009"])
chk("eax", "mov eax, 0x12345678\nprintReg ax\nprintReg eax", expect=["ax = 5678", "eax = 12345678"])
chk("mul/div slajd 55", "mul ax\nmov bx, 10\ndiv bx\nmov bx, dx\nprintReg ax\nprintReg bx\nprintReg dx", {"ax":7,"dx":7,"bx":7}, ["ax = 0004","bx = 0009","dx = 0009"])
chk("-17", "mov ax, -17\nprintReg ax", expect=["ax = FFEF"])
chk("neg", "mov ax, 5\nneg ax\nprintReg ax\nneg ax\nprintReg ax", expect=["ax = FFFB","ax = 0005"])
chk("FFFF+1", "mov ax, 0xFFFF\nadd ax, 1\nprintReg ax", expect=["ax = 0000"])
chk("7FFF+1", "mov ax, 32767\nadd ax, 1\nprintReg ax", expect=["ax = 8000"])
chk("0-1", "mov ax, 0\nsub ax, 1\nprintReg ax", expect=["ax = FFFF"])
chk("-17*3", "mov ax, -17\nmov bx, 3\nmul bx\nprintReg ax\nprintReg dx", expect=["ax = FFCD","dx = 0002"])
print("   -51 mod 65536 =", hex((-51) % 65536))
chk("300*300", "mov ax, 300\nmov bx, 300\nmul bx\nprintReg dx\nprintReg ax", expect=["dx = 0001","ax = 5F90"])
print("   90000 =", hex(90000))
chk("min", "mov ax, bx\ncmp ax, cx\njng ok\nmov ax, cx\nok: printReg ax\nreturn0", {"bx":5,"cx":3}, ["ax = 0003"])
chk("min2", "mov ax, bx\ncmp ax, cx\njng ok\nmov ax, cx\nok: printReg ax\nreturn0", {"bx":2,"cx":3}, ["ax = 0002"])
chk("and1", "mov ax, 13\nand ax, 1\nprintReg ax", expect=["ax = 0001"])
chk("and F", "mov ax, 0x1234\nand ax, 0x000F\nprintReg ax", expect=["ax = 0004"])
chk("or", "mov ax, 0x1230\nor ax, 0x0005\nprintReg ax", expect=["ax = 1235"])
chk("xor", "mov ax, 0x1234\nxor ax, 0x8000\nprintReg ax\nxor ax, 0x8000\nprintReg ax", expect=["ax = 9234","ax = 1234"])
chk("xor ax,ax", "mov ax, 0x1234\nxor ax, ax\nprintReg ax", expect=["ax = 0000"])
chk("signed cmp", "mov ax, -1\ncmp ax, 1\njg duza\nmov bx, 1\njmp kon\nduza: mov bx, 2\nkon: printReg bx", expect=["bx = 0001"])
# and ax,1 == ax%2 dla wszystkich
src3a = open("e24_z3a.asm", encoding="utf-8").read()
for a in range(0, 65536, 1):
    o1,_ = run(src3a, init={"ax":a, "dx":0xABCD})
    o2,_ = run("and ax, 1\nprintReg ax", init={"ax":a})
    assert o1 == o2 == [f"ax = {a%2:04X}"], a
print("OK zad 3a/3b: and ax,1 == ax%2 dla wszystkich 0..65535")
# zad 5: dla wszystkich dx
for d in range(65536):
    _, r = run(open("e24_z5.asm").read(), init={"dx": d, "ax": 0x1111})
    assert r["dx"] == d ^ 0x8000 and r["ax"] == 0x1111
print("OK zad 5: xor bx,0x8000 neguje najstarszy bit DX dla wszystkich DX")
# add bx, 0x8000 tez dziala?
for d in range(65536):
    _, r = run("mov bx, dx\nand dx, 0x7FFF\nadd bx, 0x8000\nor dx, bx", init={"dx": d})
    assert r["dx"] == d ^ 0x8000
print("OK ciekawostka: add bx,0x8000 tez dziala")
# not bx nie dziala
bad = [d for d in range(65536) if run("mov bx, dx\nand dx, 0x7FFF\nnot bx\nor dx, bx", init={"dx": d})[1]["dx"] != d ^ 0x8000]
print("not bx: zle dla", len(bad), "wartosci")
# symboliczne: jedyne x
src = open("sym.asm").read()
print("symb: x z ax=5,dx=1:", [x for x in range(65536) if run(src, init={"ax":x})[0] == ["ax = 0005","dx = 0001"]])
