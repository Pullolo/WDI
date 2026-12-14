a, b = 30, 72
k = 0
while a > 0 and b > 0:
    if a > b:
        a = a % b
    else:
        b = b % a
    k += 1
    print(k, a, b)
print(a + b, k)
