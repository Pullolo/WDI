print("== 2025 zad1")
def F(n):
    if n < 2: return 1
    else: return F(n-1) + F(n-2)
def Log(n, f):
    # n - number; f - function
    x=0
    while f(x+1) < n:
          x+= 1
    return x
print(Log(F(6), F))
print([F(i) for i in range(8)])

print("== 2022 zad3")
def f(x, d, a):
    if d <= x:
       c= 0
       while x % d == 0:
             c+= 1
             x //= d
       a(c, end="  ")
       f(x, d+1, a)
f(120, 2, print)
print()

print("== 2023 zad6 A")
def f(n, k, g):
    if n > 2:
      return f(n-k, k, g) + f(n-g(1,1,g), k, g)
    else: return 2
print(f(5, 1, f))
print("== 2023 zad6 B")
def f(n, k, g):
    if n > 2:
      return f(n-k, k, g) + f(n-g(1,1,g), k, g)
    else: return 3
print(f(5, 1, f))

print("== Sigma")
def Sigma(From, To, F):
    Sum= 0
    j= From
    while j <= To:
        Sum+= F(j)
        j+= 1
    return Sum
def fact(n):
    if n==0:
        return 1
    return n*fact(n-1)
print(Sigma(1, 4, fact))

print("== stack")
Top= 99
Stack= [0]*100
def push(e):
    global Top
    Top -= 1
    Stack[Top] = e
    return
def pop():
    global Top
    e= Stack[Top]
    Top += 1
    return e
x, y = 5, 8
push(x)
push(y)
print(pop())
print(pop())

print("== length")
def length(n, b):
    # number of digits of n in base b
    # n, b are natural numbers; b > 1
    L= 1
    while n > b-1:
        n //= b
        L+= 1
    return L
digits= length(65, 10)
print(digits)
digits= length(65,  8)
print(digits)

print("== swap1")
def swap1(a, b):
    tmp= a
    a= b
    b= tmp
    return
X= 1
Y= 2
print(X, Y)
swap1(X, Y)
print(X, Y)
print("== swap2")
def swap2(a, b):
    return b, a
X= 1
Y= 2
print(X, Y)
X, Y = swap2(X, Y)
print(X, Y)
X, Y = Y, X
print(X, Y)

print("== arrays")
def swap(a):
    tmp = a[0]
    a[0]= a[1]
    a[1]= tmp
    return
X= [0]*3
X[0]= 1
X[1]= 2
print(X[0],X[1])
swap (X)
print(X[0],X[1])

print("== dict")
Einstein= {"Born": 0,
           "Cash": 0}
Einstein["Born"]= 1879
print(Einstein["Born"])

print("== puzzle")
data= [{"Id": 0}]*10
data[0]["Id"]= 1
print(data[0]["Id"])
data[1]["Id"]= 2
print(data[0]["Id"])
print(data[1]["Id"])
print(data[9]["Id"], id(data[0]) == id(data[9]))
data= [{"Id": 0} for i in range(10)]
data[0]["Id"]= 1
data[1]["Id"]= 2
print("fixed:", data[0]["Id"], data[1]["Id"])
a = {"Id": 0}
b = a
b["Id"] = 5
print("alias:", a["Id"])
c = dict(a)
c["Id"] = 7
print("copy:", a["Id"], c["Id"])
L = [1,2,3]
M = L
M.append(4)
print(L)
