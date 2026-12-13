# kopiec max-heap w tablicy, indeksy od 1 (V[0] nieuzywane), Last = liczba elementow
def insert(V, e, log=True):
    V.append(e); son = len(V)-1; cmp = sw = 0
    while son >= 2:
        dad = son//2; cmp += 1
        if V[son] <= V[dad]: break
        V[son], V[dad] = V[dad], V[son]; sw += 1
        if log: print(f"   zamiana {V[dad]} <-> {V[son]}  (indeksy {son}, {dad}):", V[1:])
        son = dad
    return cmp, sw

def takeMax(V, log=True):
    top = V[1]; last = V.pop()
    sw = 0
    if len(V) > 1:
        V[1] = last; dad = 1
        if log: print("   ostatni na korzen:", V[1:])
        while 2*dad <= len(V)-1:
            son = 2*dad
            if son+1 <= len(V)-1 and V[son+1] > V[son]: son += 1
            if V[dad] >= V[son]: break
            V[dad], V[son] = V[son], V[dad]; sw += 1
            if log: print(f"   zamiana z wiekszym synem {V[dad]} (indeksy {dad}, {son}):", V[1:])
            dad = son
    return top, sw

V = [0, 300, 250, 90, 160, 120, 40, 60, 130, 18, 22, 70]
print("start:", V[1:])
print("Insert(150):", insert(V, 150))
print("po:", V[1:])
print("TakeMax():", takeMax(V))
print("po:", V[1:])
# sprawdz warunek kopca
def ok(V): return all(V[i//2] >= V[i] for i in range(2, len(V)))
print("ok:", ok(V))
print("liscie (Last=%d): indeksy %d..%d" % (len(V)-1, (len(V)-1)//2+1, len(V)-1))
