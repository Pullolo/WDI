# 2025 z1
def F(n):
    if n < 2: return 1
    else: return F(n-1) + F(n-2)
def Log(n, f):
    x=0
    while f(x+1) < n: x+= 1
    return x
print("2025z1", Log(F(6), F))
# 2025 z6
import re
count1, count2 = 0, 0
for w in ["-37", "x1", ".5", "+1e1", "6+5"]:
    if re.search("^[^0-7][0-7]+", w): count1 += 1
    if re.search("[+-][0-7]+$", w): count2 += 1
print("2025z6", count1, ",", count2)
# 2022 z3
import io, contextlib
def f(x, d, a):
    if d <= x:
        c= 0
        while x % d == 0:
            c+= 1; x //= d
        a(c, end="  ")
        f(x, d+1, a)
buf=io.StringIO()
with contextlib.redirect_stdout(buf): f(120, 2, print)
print("2022z3", repr(buf.getvalue()))
# 2023 z6 A/B
for base,name in ((2,"A"),(3,"B")):
    def g(n, k, h, base=base):
        if n > 2: return g(n-k, k, h) + g(n-h(1,1,h), k, h)
        else: return base
    print("2023z6"+name, g(5,1,g))
# 2024 z4
def p(x, n, a):
    if n==0: return a[0]
    else: return p(x, n-1, a)*x + a[n]
a=[1e300, 0, 0, 0, 0, 0, 0, 0, 0]; count=0
while p(1e-50, 8, a) > 0:
    a[0]= a[0]/1e150; count+=1
print("2024z4", count)
# 2024 z3: regex na liniach asm
lines=["   mov  dx, 8","   mov  bx, 4","   mov  ax, SP","   push ax","   call e","e: sub ax, SP","   mul bx","   add ax, dx"]
print("2024z3 kept:", [l for l in lines if re.search("[a-z]+[,]", l)])
# Egz1 z6 heap
H=[0]; Count=0
def insert(e):
    global Count
    H.append(e); son=len(H)-1
    while son>=2:
        Count+=1; dad=son//2
        if H[son] <= H[dad]: break
        H[son],H[dad]=H[dad],H[son]; son=dad
fib=[1,1]
while len(fib)<16: fib.append(fib[-1]+fib[-2])
for x in reversed(fib): insert(x)
print("Egz1z6 (fib od 1,1)", Count)
H=[0]; Count=0
fib=[0,1]
while len(fib)<16: fib.append(fib[-1]+fib[-2])
for x in reversed(fib): insert(x)
print("Egz1z6 (fib od 0,1)", Count)
