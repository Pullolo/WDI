H= int(input())
L= int(input())
if H < 0:
    print("Error: H < 0")
    quit()
if L < 0:
    print("Error: L < 0")
    quit()
g= 2*H - L//2
c= L//2 - H
print(g, "geese")
print(c, "cows ")
