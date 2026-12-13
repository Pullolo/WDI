import re
n = 0
for w in ["+12", "-0", "12-", "+", "007", " 5"]:
    if re.search("^[+-]?[0-9]+$", w):
        n += 1
        print("pasuje:", repr(w))
print(n)
