print("--R4")
L=[4,8,15]; L.append(16); L.insert(0,1); x=L.pop(); print(L, x)
print("--R5")
class Licznik:
    def __init__(self, start):
        self.n = start
    def krok(self):
        self.n += 2
        return self.n
a = Licznik(5)
b = Licznik(10)
a.krok(); a.krok(); b.krok()
print(a.n, b.n)
print("--R6")
Q=[]
for e in [10,20,30]: Q.append(e)
x=Q.pop(0); Q.append(40); y=Q.pop(0)
S=[]
for e in [10,20,30]: S.insert(0,e)
z=S.pop(0)
print(x, y, Q, z, S)
print("--T9")
class A:
    n = 0
    def __init__(self, x):
        self.x = x
        A.n += 1
a = A(1)
b = A(2)
b.x = 5
c = A(b.x + a.x)
print(A.n, a.x, b.x, c.x)
print("--T10")
class Zwierze:
    def __init__(self, imie):
        self.imie = imie
    def glos(self):
        return "..."
    def przedstaw(self):
        return self.imie + ": " + self.glos()
class Pies(Zwierze):
    def glos(self):
        return "hau"
class Szczeniak(Pies):
    def __init__(self, imie):
        super().__init__(imie + " junior")
    def glos(self):
        return super().glos() + "!"
for z in [Zwierze("Kot"), Pies("Reks"), Szczeniak("Reks")]:
    print(z.przedstaw())
print("--T11")
a = [1, 2]
b = a
c = a[:]
b.append(3)
c.append(4)
a[0] = 9
print(a, b, c)
print("--T12")
T = [[0]*3]*3
T[0][1] = 5
U = [[0]*3 for i in range(3)]
U[0][1] = 5
print(T)
print(U)
print("--H5")
class K:
    L = []
    def __init__(self):
        self.M = []
    def dodaj(self, x):
        self.L.append(x)
        self.M.append(x)
p = K(); q = K()
p.dodaj(1); q.dodaj(2); p.dodaj(3)
print(p.L, q.L, p.M, q.M)
print("--T15")
class Konto:
    def __init__(self, saldo):
        self.saldo = saldo
    def wplac(self, x):
        self.saldo += x
def zmien(k):
    k.wplac(100)
    k = Konto(0)
    k.wplac(5)
k1 = Konto(50)
k2 = k1
zmien(k2)
k2.wplac(1)
print(k1.saldo, k2.saldo)
print("--H7 licznik klasy przez self")
class B:
    ile = 0
    def __init__(self):
        self.ile += 1
x=B(); y=B()
print(B.ile, x.ile, y.ile)
