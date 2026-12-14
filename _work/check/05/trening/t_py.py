import sys
def T(n): print(f"\n== T{n}")
T(1)
def s(n):
    if n == 0: return 0
    return n + s(n-1)
print(s(4))
T(2)
def p(n):
    if n > 0:
        p(n-1)
        print(n, end=" ")
p(3); print()
def q(n):
    if n > 0:
        print(n, end=" ")
        q(n-1)
q(3); print()
T(3)
def twice(f, x): return f(f(x))
def inc(x): return x + 3
print(twice(inc, 1))
T(4)
for i in range(10, 0, -3): print(i, end=" ")
print()
T(6)
d = {"a": 1, "b": 2}
d["a"] += d["b"]
d["c"] = d["a"] * 2
print(d["c"], len(d))
T(7)
def G(n):
    if n < 1: return 1
    return 2 * G(n-1)
def Log(n, f):
    x = 0
    while f(x+1) < n:
        x += 1
    return x
print(Log(G(5), G))
T(8)
def f(n, k, g):
    if n > 3:
        return f(n-k, k, g) + f(n-g(2, 1, g), k, g)
    else: return 1
print(f(6, 1, f))
T(9)
cnt = 0
def F(n):
    global cnt; cnt += 1
    if n < 2: return 1
    else: return F(n-1) + F(n-2)
print(F(5), cnt)
T(10)
def f2(x, d, a):
    if d <= x:
        c = 0
        while x % d == 0:
            c += 1
            x //= d
        a(c, end="  ")
        f2(x, d+1, a)
f2(90, 2, print); print()
T(11)
def Sigma(From, To, F):
    Sum = 0; j = From
    while j <= To:
        Sum += F(j); j += 1
    return Sum
def Fb(n):
    if n < 2: return 1
    return Fb(n-1) + Fb(n-2)
print(Sigma(2, 5, Fb))
T(12)
cnt = 0
def gcd(a, b):
    global cnt; cnt += 1
    if b == 0: return a
    return gcd(b, a % b)
print(gcd(84, 36), cnt)
T(13)
def h(n, a):
    if n > 0:
        a(n, end="")
        h(n-2, a)
        a(n, end="")
h(5, print); print()
T(16)
txt = "ala ma kota a kot ma ale ala".split()
c = {}
for w in txt:
    if w in c: c[w] += 1
    else: c[w] = 1
print(c["ala"], c["ma"], len(c))
T(17)
print([F(n) for n in range(8)])
T(18)
def A(n, f):
    if n <= 0: return 1
    return f(n-1, B)
def B(n, f):
    if n <= 0: return 2
    return 3 * f(n-1, A)
print(A(3, B))
T(19)
data = [[0]*2]*3
data[0][1] = 5
print(data[2][1], data[1][0])
T(20)
cnt = 0
def r(n):
    global cnt; cnt += 1
    if n < 3: return 1
    return r(n-1) + r(n-3)
print(r(6), cnt)
T(21)
moves = 0
def hanoi(n, a, b, c):
    global moves
    if n == 0: return
    hanoi(n-1, a, c, b); moves += 1; hanoi(n-1, c, b, a)
hanoi(4, 1, 2, 3); print(moves)
T(22)
def f3(n, k, g):
    if n > 2:
        return f3(n-k, k, g) + f3(n-g(k, 3), k, g)
    else: return n
print(f3(7, 2, min), f3(7, 2, max))
T(23)
def H(n):
    if n < 3: return n
    return H(n-1) + H(n-3)
print([H(i) for i in range(10)], Log(H(8), H))
T(24)
def m(x, f, g):
    if x <= 1: return f(x)
    return g(m(x-1, g, f), x)
def neg(x): return -x
def add(a, b): return a + b
def sub(a, b): return a - b
print(m(4, neg, add) if False else "")
