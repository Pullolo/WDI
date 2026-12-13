import re
L = ["123", "a1", "12a", "", "007"]
n1, n2 = 0, 0
for w in L:
    if re.search("[0-9]+", w):
        n1 += 1
    if re.search("^[0-9]+$", w):
        n2 += 1
print(n1, n2)
