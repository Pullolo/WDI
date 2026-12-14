def f(a, b):
    a = a + 1
    b.append(a)
x = 1; L = [1]
f(x, L); f(x, L)
print(x, L)
def g(t):
    t += [5]
    t = [0]
    t.append(9)
L = [1]
g(L)
print(L)
