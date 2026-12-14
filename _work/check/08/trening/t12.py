x= 1e300
n= 0
while x > 0:
    x= x / 1e100
    n+= 1
print(n, x)
