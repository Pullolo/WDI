import sys
import re
for line in sys.stdin:
    if re.search("ax, [0-9]+$", line):
        print(line, end='')
