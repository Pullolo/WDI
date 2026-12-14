def p(x, n, a):
    if n==0: return a[0]
    else: return p(x, n-1, a)*x + a[n]
a= [2, -3, 0, 5]
print(p(2, 3, a))
print(p(2.0, 3, a))
