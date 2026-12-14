import re
def two(name, L, p1, p2=None):
    c1 = sum(1 for w in L if re.search(p1, w))
    out = f"{name}: {p1!r} -> {c1}"
    if p2: out += f" | {p2!r} -> {sum(1 for w in L if re.search(p2, w))}"
    print(out)
    for w in L:
        m1 = re.search(p1, w); m2 = re.search(p2, w) if p2 else None
        print("   ", repr(w), "P1:", repr(m1.group(0)) if m1 else "-", " P2:", (repr(m2.group(0)) if m2 else "-") if p2 else "")
two("R2", ["ac","abc","abbbc","abd","xacx"], "ab*c", "ab+c")
two("R3", ["ala","kot","as","ma","a"], "^a", "a$")
two("R4", ["123","a1","12b","","007"], "[0-9]+", "^[0-9]+$")
two("R5", ["3.5","35","3,5","a.b","7.25"], "^[0-9].[0-9]$", r"^[0-9]\.[0-9]$")
two("T1", ["a1","1a","aa1","a","b22"], "^[a-z][0-9]+$", "[a-z]+[0-9]")
two("T2", ["x=5","y==3","z=","=7","ab=12"], "^[a-z]+=[0-9]", "=[0-9]*$")
two("T3", ["18","70","777","8","-9"], "^[0-7]+$", "[^0-7]")
two("T4", ["kot","kotek","pies","psy","kto"], "^(kot|pies)$", "ko|ps")
two("T5", ["a-b","a+b","ab","a--b","-"], "a[-+]b", "^[a-]+$")
two("T6", ["color","colour","colouur","colr","colours"], "^colou?r$", "u{1,2}r")
two("T12", ["1+1","11","+","1++1","+1"], r"^[0-9]+\+", "[+-]?[0-9]+$")
two("T13", ["a.c","abc","ac","a..c","a.cd"], "^a.c$", r"a\.c")
two("H1", ["abab","ab","aba","abba",""], "^(ab)+$", "^(ab)*$")
two("H2", ["xyz","123","",".","a"], "[0-9]*", "^[0-9]*$")
two("H6", ["abc","ab","abcd","a c","..."], "^.{3}$", r"^\.{3}$")
two("H7", ["Ala","ala","ALA","A1a","Ola"], "^[A-Z][^A-Z]+$", "^[^a-z]")
s="Informatyka"; print("R7", len(s), s[0], s[-1], s[2:5])
