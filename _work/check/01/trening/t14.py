F = [0]*10
F[0] = 2
F[1] = 1
for i in range(2, 10):
    F[i] = F[i-1] + F[i-2]
print(F)
ok = []
for n in range(-10, 10):
    if F[n] == 3*n + 2: ok.append(n)
print(ok)
