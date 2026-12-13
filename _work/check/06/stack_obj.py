import sys
class Stack:
    def __init__(self, capac):
        self.MAX = capac
        self.Top = capac
        self.S = [0]*capac
    def push(self, e):
        self.Top -= 1
        self.S[self.Top] = e
    def pop(self):
        e = self.S[self.Top]
        self.Top += 1
        return e
    def empty(self):
        return self.Top == self.MAX
small= Stack(10)
big= Stack(1000)
for line in sys.stdin:
    for x in line.split():
        small.push(int(x))
        big.push(10*int(x))
while not small.empty():
    print( small.pop(), end=" ")
print()
print(small.Top, small.MAX, big.Top, len(big.S))
