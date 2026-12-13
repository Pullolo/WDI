cases = [(5,), (2,6), (1,10,3), (10,0,-3), (5,5), (5,2), (0,-5,-1), (10,1,-2), (0,10,2), (1,11,2), (3,), (0,), (-3,3), (6,0,-2), (2,9,3), (9,2,-3), (1,2), (1,1), (10,-1,-5), (20,10,-1), (0,1,5), (7,3,1), (3,7,-1)]
for c in cases:
    r = list(range(*c))
    print("range%s" % (c,), "->", r, " len", len(r))
# value of loop var after loop
for i in range(5): pass
print("po for i in range(5): i =", i)
i = 0
while i < 5: i += 1
print("po while: i =", i)
# modifying loop var in body
out=[]
for i in range(4):
    out.append(i); i += 10
print("modyfikacja i w ciele:", out, "i po petli", i)
# empty range
j = 'nic'
for j in range(5,2): pass
print("pusty range, j =", j)
# Fib
def Fib(n):
    if n < 0: return -1
    F0, F1 = 1, 1
    for i in range(2, n+1):
        F2 = F0 + F1
        F0, F1 = F1, F2
    return F1
print([Fib(n) for n in range(0,10)])
# ++x in python
x = 5
print(++x, -(-x), +x)
