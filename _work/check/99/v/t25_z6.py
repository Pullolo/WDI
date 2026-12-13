import sys
import re
count1, count2 = 0, 0
L= ["-37", "x1", ".5", "+1e1", "6+5"]
for w in L:
    a = re.search("^[^0-7][0-7]+", w); b = re.search("[+-][0-7]+$", w)
    print(repr(w), a and a.group(), b and b.group())
    if re.search("^[^0-7][0-7]+", w):
       count1 += 1
    if re.search("[+-][0-7]+$", w):
       count2 += 1
print(count1, ",", count2)
