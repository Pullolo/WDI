def Power(b, k):
    res= 1.0
    for i in range(1, k+1):
        res*= b
    return res
def p1(x, n, a):          # wersja z Power: a[k] * x**k
    result= 0.0
    for k in range(0, n+1):
        result+= a[k]*Power(x, k)
    return result
def p2(x, n, a):          # schemat Hornera: a[0] * x**n + ...
    if n==0: return a[0]
    else: return p2(x, n-1, a)*x + a[n]
x= 1.0
c1= 0
while p1(x, 4, [0, 0, 0, 0, 1e100]) > 0:
    x= x / 1e50
    c1+= 1
x= 1.0
c2= 0
while p2(x, 4, [1e100, 0, 0, 0, 0]) > 0:
    x= x / 1e50
    c2+= 1
print(c1, c2)
