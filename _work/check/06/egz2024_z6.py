import sys
H= [0]       # H jak Heap
Count= 0
def insert(e):
    global Count
    H.append(e)
    son= len(H) - 1
    while son >= 2:
       Count+= 1
       dad= son//2
       if H[son] <= H[dad]:
          break
       tmp= H[son]
       H[son]= H[dad]
       H[dad]= tmp
       son= dad
for line in sys.stdin:
    for x in line.split():
        insert(int(x))
print(Count)
