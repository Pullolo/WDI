import itertools, math
def R1(n):
    c=0
    for i in range(n): c+=1
    return c
def R2(n):
    c=0
    for i in range(n):
        for j in range(n): c+=1
    return c
def R3(n):
    c=0; i=1
    while i<n: i*=2; c+=1
    return c
def T1(n):
    c=0
    for i in range(n):
        for j in range(i): c+=1
    return c
def T2(n):  # C: for(i=0;i<n;i++) for(j=1;j<n;j*=2) c++;
    c=0
    for i in range(n):
        j=1
        while j<n: c+=1; j*=2
    return c
def T3(n):
    c=0
    for i in range(n): c+=1
    for j in range(n*n): c+=1
    return c
def T4(n):
    c=0
    while n>0: n//=10; c+=1
    return c
cnt=0
def T5(n):
    global cnt; cnt+=1
    if n==0: return 1
    return T5(n-1)+T5(n-1)
def T6(n):
    global cnt; cnt+=1
    if n<=1: return
    T6(n//2)
def F(n):
    global cnt; cnt+=1
    if n<2: return 1
    return F(n-1)+F(n-2)
def bits(K): return len(bin(K))-2
def gcd_steps(a,b):
    c=0
    while a!=b:
        if a>b: a-=b
        else: b-=a
        c+=1
    return a,c
def min_heap_iters(Last):
    w=0; f=0; Left=1
    while Left*2<=Last: Left*=2; w+=1
    for i in range(Left,Last+1): f+=1
    return w,f
mul=0
def power(b,e):
    global mul
    if e==0: return 1
    mul+=1; return b*power(b,e-1)
def p(x,a):
    global mul
    s=0; n=len(a)-1
    for j in range(n+1):
        mul+=1; s+=a[j]*power(x,j)
    return s
def H1(n):
    c=0; i=n
    while i>0:
        for j in range(i): c+=1
        i//=2
    return c
def H2(n):
    c=0
    for i in range(n):
        for j in range(i,i+3): c+=1
    return c
hc=0
def H3(n):
    global hc
    if n==0: return
    for i in range(n): hc+=1
    H3(n-1)
def H5(b):
    k=2**b-1; c=0
    while k>0: k-=1; c+=1
    return c
print("R1 n=10:",R1(10)); print("R2 n=5:",R2(5)); print("R3 n=100:",R3(100), " n=64:",R3(64))
print("T1 n=10:",T1(10)); print("T2 n=16:",T2(16)," n=10:",T2(10)); print("T3 n=10:",T3(10))
print("T4 2026:",T4(2026)," 100000:",T4(100000))
cnt=0; T5(4); print("T5 calls n=4:",cnt)
cnt=0; T6(64); print("T6 calls n=64:",cnt); cnt=0; T6(100); print("T6 calls n=100:",cnt)
cnt=0; F(6); print("F(6) calls:",cnt, "value", F(6))
print("bits 1000:",bits(1000)," digits 1000:",len(str(1000)))
print("gcd(1,999):",gcd_steps(1,999)," gcd(12,18):",gcd_steps(12,18)," gcd(100,1):",gcd_steps(100,1)," gcd(99,99):",gcd_steps(99,99))
print("min Last=20:",min_heap_iters(20)," Last=11:",min_heap_iters(11))
mul=0; p(2,[1,2,3,4]); print("mnozen n=3:",mul); mul=0; p(2,[1,2,3]); print("mnozen n=2:",mul,"p(2)=",p(2,[1,2,3]))
print("H1 n=16:",H1(16)," n=100:",H1(100)); print("H2 n=10:",H2(10))
hc=0; H3(10); print("H3 n=10:",hc)
print("perm 5:",len(list(itertools.permutations(range(5)))))
print("H5 b=8:",H5(8))
