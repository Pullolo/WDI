import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from mdanim import *

v = Video("05-rekurencja-rekordy-pamiec", "Rekurencja i funkcje jako parametry")

# ------------------------------------------------------------------ 1. idea
s = v.scene("Rekurencja — funkcja wywołuje samą siebie")
FACT = "def fact(n):\n    if n == 0:\n        return 1\n    return n * fact(n-1)\n\nprint(fact(4))"
s.step("Rekurencja to sytuacja, w której funkcja wywołuje samą siebie, ale dla mniejszego argumentu.",
       add=Box("[yellow]Rekurencja[/]: funkcja wywołuje samą siebie dla mniejszego argumentu", kind="def", size=28, id="d"))
s.step("Każda taka funkcja potrzebuje warunku końca. Dla małego argumentu zwraca wynik od razu, bez wywoływania siebie.",
       add=Code(FACT, size=26, marks={2: "green", 3: "green"}, notes={3: "[green]warunek końca[/]",
                4: "[yellow]krok rekurencyjny[/]"}, width=760, id="c"))
s.step("Przykład to silnia. Silnia z czterech to cztery razy silnia z trzech. "
       "Silnia z trzech to trzy razy silnia z dwóch, i tak dalej, aż do silni z zera, która wynosi jeden.",
       add=Text("fact(4) = 4·fact(3) = 4·3·fact(2) = 4·3·2·fact(1) = 4·3·2·1·fact(0)", size=26, id="t"))
s.step("Wywołania schodzą w dół, a potem wyniki wracają w górę: jeden, jeden, dwa, sześć, dwadzieścia cztery.",
       add=Text("wyniki w górę:  1 → 1 → 2 → 6 → [green]24[/]", size=30, align="center", id="t2"))

# ------------------------------------------------------------------ 2. Fibonacci
s = v.scene("Fibonacci — drzewo wywołań")
FIB = "def F(n):\n    if n < 2: return 1\n    else: return F(n-1) + F(n-2)"
s.step("Ciąg Fibonacciego z wykładu zaczyna się od dwóch jedynek. Każdy następny wyraz to suma dwóch poprzednich.",
       add=Code(FIB, size=26, width=760, id="c"))
s.step("Uwaga: tutaj F od zera równa się jeden, a nie zero. Zawsze czytaj warunek końca z kodu.",
       update=("c", Code(FIB, size=26, width=760, marks={2: "red"}, notes={2: "[red]F(0) = F(1) = 1[/]"}, id="c")))


def drzewo(fig, ax):
    nodes = []; edges = []
    def build(n, x, y, dx):
        i = len(nodes); nodes.append((n, x, y))
        if n >= 2:
            for m, xx in ((n - 1, x - dx), (n - 2, x + dx)):
                j = build(m, xx, y - 1, dx / 2); edges.append((i, j))
        return i
    build(4, 0, 0, 4)
    for i, j in edges:
        ax.plot([nodes[i][1], nodes[j][1]], [nodes[i][2], nodes[j][2]], color="white", zorder=1)
    for n, x, y in nodes:
        leaf = n < 2
        ax.text(x, y, f"F({n})", ha="center", va="center", fontsize=15, color="black",
                bbox=dict(boxstyle="round", fc="#8fe08f" if leaf else "#9cc3ff"), zorder=2)
    ax.set_xlim(-7, 7); ax.set_ylim(-3.5, 0.5); ax.axis("off")


s.step("F od czterech wywołuje F od trzech i F od dwóch. Każde z nich znowu wywołuje dwie funkcje. Powstaje drzewo wywołań.",
       add=Figure(drzewo, w=9, h=3.6, id="f"))
s.step("Zielone liście to warunki końca, każdy daje jeden. Liści jest pięć, więc F od czterech równa się pięć. "
       "Wszystkich węzłów jest dziewięć, czyli było dziewięć wywołań.",
       add=Text("wartość F(4) = [green]5[/] (liście)     wywołań = [yellow]9[/] (węzły)", size=28, align="center", id="t"))
s.step("Na teście nie rysuj dużego drzewa. Wartości licz tabelką, od najmniejszego n w górę. Każdą liczbę dodajesz z dwóch poprzednich.",
       clear=True,
       add=Table([["n", "0", "1", "2", "3", "4", "5", "6"],
                  ["F(n)", "1", "1", "2", "3", "5", "8", "[green]13[/]"],
                  ["wywołań", "1", "1", "3", "5", "9", "15", "25"]], size=30, id="tab"))
s.step("Liczbę wywołań liczysz podobnie: jeden plus wywołania obu dzieci. Wartość i liczba wywołań to dwie różne tabelki.",
       add=Box("wywołania W(n) = 1 + W(n−1) + W(n−2),   dla warunku końca W = 1", kind="info", size=28, id="b"))

# ------------------------------------------------------------------ 3. funkcja jako parametr
s = v.scene("Funkcja jako parametr")
SIG = ("def Sigma(From, To, F):\n    Sum = 0\n    j = From\n    while j <= To:\n        Sum += F(j)\n"
       "        j += 1\n    return Sum\n\nprint(Sigma(1, 4, fact))")
s.step("Funkcję można przekazać do innej funkcji jak zwykłą wartość. Piszemy wtedy samą nazwę, bez nawiasów.",
       add=Code(SIG, size=24, width=760, marks={9: "yellow"}, id="c"))
s.step("Wewnątrz Sigmy parametr F jest teraz funkcją silnia. Zapis F od jot znaczy po prostu fact od jot.",
       sub="Wewnątrz Sigma parametr F jest teraz funkcją silnia. Zapis F(j) znaczy po prostu fact(j).",
       update=("c", Code(SIG, size=24, width=760, marks={9: "yellow"}, hl=5,
                         notes={5: "[yellow]F(j) = fact(j)[/]"}, id="c")))
s.step("Wynik to jeden plus dwa plus sześć plus dwadzieścia cztery, czyli trzydzieści trzy.",
       add=Text("1! + 2! + 3! + 4! = 1 + 2 + 6 + 24 = [green]33[/]", size=30, align="center", id="t"))
s.step("Przepis: najpierw sprawdź, która nazwa trafia do którego parametru. Potem w głowie podstaw prawdziwą nazwę funkcji.",
       clear=True,
       add=Box("[yellow]F[/] bez nawiasów = funkcja\n[yellow]F(6)[/] z nawiasami = liczba (wynik)\n"
               "→ podstaw nazwę funkcji za parametr", kind="warn", size=30, id="b"))
s.step("Nawet print jest funkcją. Gdy parametr a dostanie print, to a od c wypisuje c.",
       sub="Nawet print jest funkcją. Gdy parametr a dostanie print, to a(c) wypisuje c.",
       add=Code("def show(x, a):\n    a(x, end=\"  \")\n\nshow(7, print)   # jak print(7, end=\"  \")",
                size=26, width=760, id="c2"))

# ------------------------------------------------------------------ 4. Test 2025 zad. 1
s = v.scene("Test 2025, zadanie 1")
T25 = ("def F(n):\n    if n < 2: return 1\n    else: return F(n-1) + F(n-2)\n"
       "def Log(n, f):\n    x = 0\n    while f(x+1) < n:\n        x += 1\n    return x\n"
       "print(Log(F(6), F))")
W = 800
s.step("Oto zadanie z testu z dwa tysiące dwudziestego piątego roku. Jaki wynik wypisze ten program?",
       add=Code(T25, size=25, width=W, id="c"))
s.step("Zaczynamy od ostatniej linii. Pierwszy argument F od sześciu to liczba. Drugi argument, samo F, to funkcja.",
       sub="Zaczynamy od ostatniej linii. Pierwszy argument F(6) to liczba. Drugi argument, samo F, to funkcja.",
       update=("c", Code(T25, size=25, width=W, arrow=9, notes={9: "[yellow]n = F(6),  f = F[/]"}, id="c")))
s.step("Liczymy F od sześciu tabelką: jeden, jeden, dwa, trzy, pięć, osiem, trzynaście. Czyli n równa się trzynaście.",
       sub="Liczymy F(6) tabelką: 1, 1, 2, 3, 5, 8, 13. Czyli n = 13.",
       add=Table([["n", "0", "1", "2", "3", "4", "5", "6"],
                  ["F(n)", "1", "1", "2", "3", "5", "8", "[yellow]13[/]"]], size=26, id="tab"))
s.step("Teraz funkcja Log. Mała litera f to nasze F. Pętla zwiększa iks, dopóki F od iks plus jeden jest mniejsze od trzynastu.",
       sub="Teraz funkcja Log. Mała litera f to nasze F. Pętla zwiększa x, dopóki F(x+1) jest mniejsze od 13.",
       clear=True,
       add=Code(T25, size=25, width=W, arrow=6, notes={6: "[yellow]F(x+1) < 13 ?[/]"}, id="c"))
rows = [["x", "F(x+1)", "< 13?"]]
data = [(0, 1), (1, 2), (2, 3), (3, 5), (4, 8)]
for x, fx in data:
    rows.append([str(x), str(fx), "[green]tak[/]"])
s.step("Iks równe zero: F od jednego to jeden, mniejsze. Iks równe jeden: dwa, mniejsze. Potem trzy, pięć i osiem. Wszystkie mniejsze od trzynastu.",
       sub="x = 0: F(1) = 1, mniejsze. x = 1: 2, mniejsze. Potem 3, 5 i 8. Wszystkie mniejsze od 13.",
       clear=True,
       add=Table(rows, size=26, id="tab"))
rows2 = rows + [["5", "13", "[red]nie[/]"]]
s.step("Dla iks równego pięć mamy F od sześciu, czyli trzynaście. Trzynaście nie jest mniejsze od trzynastu, więc pętla się kończy.",
       sub="Dla x = 5 mamy F(6), czyli 13. 13 nie jest mniejsze od 13, więc pętla się kończy.",
       update=("tab", Table(rows2, size=26, colors={(6, 0): "red"}, id="tab")))
s.step("Funkcja zwraca iks równe pięć. Odpowiedź to pięć.",
       sub="Funkcja zwraca x = 5. Odpowiedź to 5.",
       add=Box("Odpowiedź: [green]5[/]", kind="ok", size=34, id="b"))

# ------------------------------------------------------------------ 5. Test 2023 A zad. 6
s = v.scene("Test 2023 A, zadanie 6 — funkcja dostaje samą siebie")
T23 = ("def f(n, k, g):\n    if n > 2:\n      return f(n-k, k, g) + f(n-g(1,1,g), k, g)\n"
       "    else: return 2\nprint(f(5, 1, f))")
s.step("Tu funkcja f dostaje jako parametr samą siebie. Ka równa się jeden, a gie to f.",
       sub="Tu funkcja f dostaje jako parametr samą siebie. k = 1, a g to f.",
       add=Code(T23, size=24, width=880, arrow=5, notes={5: "[yellow]k = 1, g = f[/]"}, id="c"))
s.step("Gie od jeden, jeden, gie to po prostu f od jednego. Jeden nie jest większe od dwóch, więc wynik to dwa.",
       sub="g(1,1,g) to po prostu f(1,1,f). 1 nie jest większe od 2, więc wynik to 2.",
       update=("c", Code(T23, size=24, width=880, hl=3, notes={3: "[yellow]g(1,1,g) = 2[/]"}, id="c")))
s.step("Funkcja upraszcza się do: f od n równa się f od n minus jeden plus f od n minus dwa, a dla małych n dwa.",
       sub="Funkcja upraszcza się do: f(n) = f(n-1) + f(n-2), a dla n ≤ 2 wynik 2.",
       add=Text("f(n) = f(n−1) + f(n−2),  dla n ≤ 2:  f(n) = 2", size=30, align="center", id="t"))
s.step("Tabelka: dwa, dwa, potem cztery, sześć i dziesięć. Odpowiedź to dziesięć.",
       sub="Tabelka: 2, 2, potem 4, 6 i 10. Odpowiedź to 10.",
       add=Table([["n", "1", "2", "3", "4", "5"], ["f(n)", "2", "2", "4", "6", "[green]10[/]"]], size=28, id="tab"))
s.step("Pułapka z grupy B: tam warunek końca zwraca trzy. Wtedy gie od jeden, jeden, gie to trzy i odejmujemy trzy, a nie dwa. Wynik to dwanaście.",
       sub="Pułapka z grupy B: tam warunek końca zwraca 3. Wtedy g(1,1,g) = 3 i odejmujemy 3, a nie 2. Wynik to 12.",
       add=Box("grupa B: return 3  →  g(1,1,g) = [red]3[/]  →  f(n−1) + f(n−3)  →  [green]12[/]", kind="warn", size=26, id="b"))

# ------------------------------------------------------------------ 6. podsumowanie
s = v.scene("Zapamiętaj")
s.step("Zapamiętaj. Podstaw nazwę funkcji za parametr. Wywołania ze stałymi argumentami policz najpierw. "
       "Potem zrób tabelkę wartości od najmniejszego n w górę.",
       add=Box("1. podstaw funkcję za parametr\n2. policz stałe wywołania, np. g(1,1,g)\n"
               "3. tabelka od najmniejszego n w górę\n4. liczba wywołań = osobna tabelka", kind="ok", size=30, id="b"))
v.render()
