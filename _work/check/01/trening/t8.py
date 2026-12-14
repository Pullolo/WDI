a, b = 12, 42
k = 0
while a != b:
    if a > b:
        a -= b
    else:
        b -= a
    k += 1
    print(k, a, b)
print(a, k)
