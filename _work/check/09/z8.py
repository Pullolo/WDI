import re
count1, count2 = 0, 0
L = ["ABC", "a1", "12", "x", "Ab"]
for w in L:
    if re.search("^[^a-z]+$", w):
        count1 += 1
    if re.search("[a-z]?[0-9]*$", w):
        count2 += 1
print(count1, ",", count2)
for w in L:
    m = re.search("[a-z]?[0-9]*$", w); print(repr(w), m.span(), repr(m.group(0)))
