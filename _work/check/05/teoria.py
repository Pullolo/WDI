import sys
class Stack:
    MAX = 100
    Top = MAX
    S = [0]*MAX
    def push(e):
        Stack.Top -= 1
        Stack.S[Stack.Top] = e
    def pop():
        e = Stack.S[Stack.Top]
        Stack.Top += 1
        return e
    def empty():
        return Stack.Top == Stack.MAX
for x in "1 2 3".split(): Stack.push(int(x))
while not Stack.empty(): print(Stack.pop(), end="  ")
print("|")
W={0:1,1:1}
for n in range(2,8): W[n]=1+W[n-1]+W[n-2]
print(W)
Einstein={"Born":0,"Cash":0}; Einstein["Name"]="A"; print(len(Einstein), "Cash" in Einstein)
