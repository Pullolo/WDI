MaxErr= 0.03
def SqR(a):
    X= a if a >= 1 else 1
    NewX= 0.5*(X + a/X)
    Err= (NewX - X)/NewX
    if Err < 0: Err= -Err
    while Err > MaxErr:
        X= NewX
        NewX= 0.5*(X + a/X)
        Err= (NewX - X)/NewX
        if Err < 0: Err= -Err
        print("*", end="")
    return NewX
print(SqR(4))
