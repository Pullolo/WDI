import sys
sum= 0
for line in sys.stdin:
    for x in line.split():
        sum+= int(x)
print(sum)
