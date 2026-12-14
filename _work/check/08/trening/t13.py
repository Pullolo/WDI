x= 1.0
n= 0
while x * 1e100 > x:
    x= x * 1e100
    n+= 1
print(n, x)
