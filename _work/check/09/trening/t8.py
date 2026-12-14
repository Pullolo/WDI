import sys
import re
for line in sys.stdin:
    x = line.split()
    if re.search("[0-9]$", x[1]):
        print(x[0])
