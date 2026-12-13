import re
w = "abc123"
print(re.search("[0-9]+", w) is not None, re.match("[0-9]+", w) is not None, re.fullmatch("[a-z]+[0-9]+", w) is not None)
m = re.search("[0-9]+", w); print(m.group(0), m.start(), m.end(), m.span())
print(re.search("x", w))
print(re.match("[a-z]+", w).group(0))
