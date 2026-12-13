def F(n):
    if n < 2: return 1
    else: return F(n-1) + F(n-2)
def Log(n, f):
    # n - number; f - function
    x=0
    while f(x+1) < n:
          x+= 1
    return x
print(Log(F(6), F))
print([F(i) for i in range(8)])
