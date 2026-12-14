MaxErr= 0.03
def SqR(a):
    X= a if a >= 1 else 1
    NewX= 0.5*(X + a/X)
    Err= (NewX - X)/NewX
    if Err < 0: Err= -Err
    n = 0
    print("   start X=", X, "NewX=", NewX, "Err=", Err)
    while Err > MaxErr:
        X= NewX
        NewX= 0.5*(X + a/X)
        Err= (NewX - X)/NewX
        if Err < 0: Err= -Err
        n += 1
        print("   obrot", n, "X=", X, "NewX=", NewX, "Err=", Err)
    return NewX
print("Square root of 2 = ", SqR(2))
print("Square root of 9 = ", SqR(9))
print("Square root of 0.25 = ", SqR(0.25))
print("Square root of 16 = ", SqR(16))
x=2.0
for k in range(5):
    print(k+1, x); x = 0.5*(x+2/x)
