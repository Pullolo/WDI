import sys
import re
count1, count2 = 0, 0
L= ["-37", "x1", ".5", "+1e1", "6+5"]
for w in L:
    if re.search("^[^0-7][0-7]+", w):
       count1 += 1
    if re.search("[+-][0-7]+$", w):
       count2 += 1
print(count1, ",", count2)
# szczegoly
for w in L:
    m1 = re.search("^[^0-7][0-7]+", w)
    m2 = re.search("[+-][0-7]+$", w)
    print(repr(w), "P1:", m1.group(0) if m1 else None, m1.span() if m1 else "", "| P2:", m2.group(0) if m2 else None, m2.span() if m2 else "")
