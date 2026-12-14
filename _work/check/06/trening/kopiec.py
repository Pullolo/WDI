# sprawdzenie zadan treningowych z kopca (konwencja: V[0] nieuzywane, V[1..Last])
def ins(V, e):
    V.append(e); son=len(V)-1; cnt=0; sw=0
    while son>=2:
        cnt+=1; dad=son//2
        if V[son]<=V[dad]: break
        V[son],V[dad]=V[dad],V[son]; sw+=1; son=dad
    return cnt, sw
def build(seq):
    V=[0]; C=S=0
    for e in seq:
        c,s=ins(V,e); C+=c; S+=s
    return V, C, S
def take(V):
    top=V[1]; last=V.pop(); sw=0
    if len(V)>1:
        V[1]=last; d=1
        while 2*d<=len(V)-1:
            s=2*d
            if s+1<=len(V)-1 and V[s+1]>V[s]: s+=1
            if V[d]>=V[s]: break
            V[d],V[s]=V[s],V[d]; sw+=1; d=s
    return top, sw
def cnt_after(seq):  # wariant: Count+=1 dopiero po break (liczy zamiany)
    return build(seq)[2]
fib=[1,1,2,3,5,8,13,21,34,55,89,144,233,377,610,987]
print("R1 ojciec 11:",11//2,"synowie 5:",10,11)
print("R2", build([9,7,8,3,6])[0][1:], "+5 ->", end=" "); V=build([9,7,8,3,6])[0]; print(ins(V,5), V[1:])
V=[0,50,30,40,35,10,20]; print("R3 kopiec?", all(V[i//2]>=V[i] for i in range(2,len(V))), [(i,V[i]) for i in range(2,len(V)) if V[i//2]<V[i]])
for name,seq in [("T1 rosnaco 1..16",list(range(1,17))),("T2 fib rosnaco",fib),("T3 10x5",[5]*10),
                 ("T4 3 1 4 1 5 9 2 6",[3,1,4,1,5,9,2,6]),("T5 1..7",list(range(1,8))),
                 ("T6 5 3 8 1 9 2",[5,3,8,1,9,2]),("egz fib malejaco",fib[::-1]),("H1 1..31",list(range(1,32))),
                 ("T14a 4 3 2 1",[4,3,2,1]),("T14b 1 2 3 4",[1,2,3,4]),("T14c 2 1 4 3",[2,1,4,3]),("T14d 1 3 2 4",[1,3,2,4]),
                 ("T8 zamiany 1..16",list(range(1,17))),("H6 7 7 8 8 9 9",[7,7,8,8,9,9])]:
    V,C,S=build(seq); print(name,"Count=",C,"zamiany=",S,"tablica:",V[1:])
V=[0,300,250,90,160,120,40,60,130,18,22,70]
print("T7", take(V), V[1:], take(V), V[1:])
V,_,_=build([4,10,3,5,1]); out=[];sw=0
print("H2 kopiec:",V[1:])
while len(V)>1:
    t,s=take(V); out.append(t); sw+=s
print("H2 wyjscie",out,"zamiany w takeMax",sw)
# H3 Min z 2024 z5
def Min(v,Last):
    Left=1
    while Left*2<=Last: Left*=2
    m=v[Left]; n=0
    for i in range(Left,Last+1):
        n+=1
        if v[i]<m: m=v[i]
    return Left,m,n
V=[0,300,250,90,160,120,40,60,130,18,22,70]; print("H3 Min slajd:",Min(V,11))
V,_,_=build([5,3,8,1,9,2]); print("H3b Min po T6:",Min(V,len(V)-1))
print("Min kontrprzyklad [10,9,1,8]:", Min([0,10,9,1,8],4))
