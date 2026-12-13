import sys
import re
for line in sys.stdin:
    if re.search("[a-z]+[,]", line):
       print(line, end='')
