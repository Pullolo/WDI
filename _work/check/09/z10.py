import sys
import re
for line in sys.stdin:
    if re.search(r"[a-z]+\([^+]+[+]", line):
        print(line, end='')
