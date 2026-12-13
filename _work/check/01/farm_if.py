H= int(input())
L= int(input())
g= 2*H - L//2
c= L//2 - H
if g == 1:
    print("1 goose")
else:
    print(g, "geese")
if c == 1:
    print("1 cow")
else:
    print(c, "cows ")
