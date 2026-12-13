def p(x, n, a):
    if n==0: return a[0]
    else:
       return p(x, n-1, a)*x + a[n]
a=[1e300, 0, 0, 0, 0, 0, 0, 0, 0]
count= 0
while p(1e-50, 8, a) > 0:
      print("a0 =", a[0], " p =", p(1e-50, 8, a))
      a[0]= a[0] / 1e150
      count+= 1
print("a0 =", a[0], " p =", p(1e-50, 8, a))
print(count)
# kroki Hornera dla a0=1
v=1.0
for i in range(8):
    v=v*1e-50; print(i+1, v)
