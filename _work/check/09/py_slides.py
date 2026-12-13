# -*- coding: utf-8 -*-
import re, io, sys
lim = open("limerick.txt", encoding="utf-8").read().splitlines(keepends=True)
def run(pat, field=None):
    out = []
    for line in lim:
        if field is None:
            if re.search(pat, line): out.append(line.rstrip("\n"))
        else:
            x = line.split()
            if re.search(pat, x[field]): out.append(line.rstrip("\n"))
    return out
for pat in ["n", "ne", "new|9", "s+", "as+", "(a| )s+", "as*"]:
    print("== re.search(%r, line)" % pat)
    for l in run(pat): print("   ", l)
print("== split x[1]")
for line in lim: print("   ", line.split()[1])
for pat, f in [("^I$", 0), ("^I", 0), ("e$", 2), ("e", 2)]:
    print("== re.search(%r, x[%d])" % (pat, f))
    for l in run(pat, f): print("   ", l)
# slajd 60
x= 'A'
p= ord(x)
print(p)
x= chr(p)
print(x)
# slajd 63/65
for line in ["Ali Baba and the Forty Thieves\n"]:
    for x in line:
        if 'A' <= x and x <= 'Z':
            ch= ord(x) + ord('a') - ord('A')
            print(chr(ch), end='')
        else:
            print(x, end='')
# slajd 64
x= 'B'
ch= ord(x) + ord('a') - ord('A')
print(chr(ch), ord('a') - ord('A'))
# slajd 68/69
Text= "I like PUT"
print(len(Text), [ord(c) for c in Text])
# slajd 73
Text= "Go"
print(len(Text))
# zagadka
A = "22*3"; B = "2+3"
tests = ["3", "23", "223", "2223", "22", "2", "", "22*3", "2+3", "233"]
for t in tests:
    print(repr(t), bool(re.fullmatch(A, t)), bool(re.fullmatch(B, t)))
print(re.search("22*3", "22*3"), re.search("2+3", "2+3"))
