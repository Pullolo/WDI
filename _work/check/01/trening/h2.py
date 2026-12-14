def k_of(n):
    k = 0
    while n > 1:
        n = n // 2 if n % 2 == 0 else n - 1
        k += 1
    return k
print([n for n in range(-50, 1000) if k_of(n) == 4])
