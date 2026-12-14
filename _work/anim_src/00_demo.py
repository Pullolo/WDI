import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from mdanim import *

v = Video("00-demo", "Demo silnika")
s = v.scene("Śledzenie programu w asemblerze")
asm = """mov  ax, 5      ; ax = 5
mov  bx, 3
add  ax, bx
mul  bx         ; dx:ax = ax * bx
printReg ax"""
s.step("Śledzimy program linijka po linijce. Najpierw do rejestru A X wpisujemy pięć.",
       add=Code(asm, lang="asm", size=28, arrow=1, hl=1, notes={1: "ax = 5"}, width=900, id="c"))
s.step("Potem do B X trzy, a następnie dodajemy: A X równa się osiem.",
       update=("c", Code(asm, lang="asm", size=28, arrow=3, hl=3,
                         notes={1: "ax = 5", 2: "bx = 3", 3: "ax = [green]8[/]"}, width=900)))
s.step("Instrukcja mul mnoży A X przez B X. Wynik to dwadzieścia cztery, czyli osiemnaście szesnastkowo.",
       update=("c", Code(asm, lang="asm", size=28, arrow=4, hl=4,
                         notes={1: "ax = 5", 2: "bx = 3", 3: "ax = 8", 4: "ax = [green]24 = 0x18[/]"}, width=900)),
       add=Box("Wynik: [green]AX = 0018[/] (szesnastkowo)", kind="ok", id="b"))
s = v.scene("Python i C obok siebie")
py = """def F(n):
    if n < 2: return 1
    return F(n-1) + F(n-2)
print(F(4))   # 5"""
c = """#include <stdio.h>
int main(){
    int a = 7, *p = &a;
    printf("%d\\n", *p * 2);
}"""
s.step("Kod w Pythonie i w C, z kolorowaniem składni i numerami linii.",
       add=Row([Code(py, lang="python", size=24, numbers=True, title="fib.py", marks={2: "green"}),
                Code(c, lang="c", size=24, numbers=True, title="wsk.c", hl=3)], gap=30))
v.render()
