L= [2, 3, 5, 7]
L[1]= 9
Midl= (L[1]+L[3])//2
print("Middle=", Midl)
L= [2, 3, 5, 7]
sum= 0
for i in range(4):
    sum+= L[i]
print(sum)
sum= 0
for i in range(len(L)):
    sum+= L[i]
print(sum)
sum= 0
for el in L:
    sum+= el
print(sum)
print(len(L), 5 in L, 4 in L, 4 not in L)
L= []
L.insert(0, 7); print(L)
L.insert(0, 5); print(L)
L.pop(0); print(L)
L=[]
L.append(7); print(L)
L.append(5); print(L)
L.append(3); print(L)
L=[]
L.insert(len(L),7); print(L)
L.insert(len(L),5); print(L)
L.insert(len(L),3); print(L)
print("--- dodatkowe")
L = [10, 20, 30, 40]
x = L.pop(0); print(x, L)
y = L.pop(); print(y, L)
L.insert(1, 99); print(L)
L.remove(99); print(L)
L.insert(100, 5); print(L)   # indeks za koncem -> na koniec
L.insert(-1, 7); print(L)    # przed ostatnim
print(L[-1], L[len(L)-1])
L = [3, 1, 3, 2]
L.remove(3); print(L)       # usuwa pierwsze wystapienie
try:
    L.remove(9)
except ValueError as e:
    print("ValueError:", e)
try:
    [].pop()
except IndexError as e:
    print("IndexError:", e)
# FIFO
Q=[]
for e in [1,2,3]: Q.append(e)
print(Q.pop(0), Q.pop(0), Q)
# LIFO
S=[]
for e in [1,2,3]: S.insert(0, e)
print(S, S.pop(0), S.pop(0), S)
