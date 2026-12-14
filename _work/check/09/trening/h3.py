import sys
import re
n = 0
for line in sys.stdin:
    x = line.split()
    if re.search("^[A-Z]", x[0]) and not re.search("s+", line):
        n += 1
        print(x[-1])
print(n)
