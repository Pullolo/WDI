def f(n, k, g):
    if n > 2:
      return f(n-k, k, g) + f(n-g(1,1,g), k, g)
    else: return 2
print("A:", f(5, 1, f))
def f(n, k, g):
    if n > 2:
      return f(n-k, k, g) + f(n-g(1,1,g), k, g)
    else: return 3
print("B:", f(5, 1, f))
