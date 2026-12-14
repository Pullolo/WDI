def fact(n):
    if n==0: return 1
    return n*fact(n-1)
def Sigma(From, To, F):
    Sum=0; j=From
    while j<=To:
        Sum+=F(j); j+=1
    return Sum
print("Sigma", Sigma(1,4,fact), fact(5))
def F(n):
    if n < 2: return 1
    else: return F(n-1) + F(n-2)
def Log(n, f):
    x=0
    while f(x+1) < n:
          x+= 1
    return x
print("2025 z1:", Log(F(6), F))
def fA(n, k, g):
    if n > 2: return fA(n-k, k, g) + fA(n-g(1,1,g), k, g)
    else: return 2
def fB(n, k, g):
    if n > 2: return fB(n-k, k, g) + fB(n-g(1,1,g), k, g)
    else: return 3
print("2023A:", fA(5,1,fA), "2023B:", fB(5,1,fB))
def f(x, d, a):
    if d <= x:
       c= 0
       while x % d == 0:
             c+= 1
             x //= d
       a(c, end="  ")
       f(x, d+1, a)
print("2022 z3:", end=" "); f(120, 2, print); print()
