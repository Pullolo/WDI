import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from mdanim import *

v = Video("04-stos-i-podprogramy", "Stos, podprogramy i wskaźniki")

SX, SY = 800, 190


def stos(items, sp, x=SX, y=SY):
    """items: lista (adres, zawartość) od dna do szczytu."""
    rows = [["adres", "zawartość"], ["x", "[gray]stare dane[/]"]]
    for adr, val in items:
        rows.append([adr, val])
    rows.append(["", "[gray]wolne[/]"])
    rows.append(["[yellow]SP[/]", f"[yellow]{sp}[/]"])
    return Table(rows, size=23, col_w=150, at=(x, y), id="st")


# ------------------------------------------------------------------ 1. idea stosu
s = v.scene("Stos — ostatni włożony, pierwszy wyjęty")
s.step("Stos to jak stos książek. Kładziemy na górę i zdejmujemy z góry. "
       "Ostatnia położona książka wychodzi pierwsza.",
       add=Box("[yellow]Stos[/] (ang. stack): wkładamy i wyjmujemy tylko ze [yellow]szczytu[/]\n"
               "LIFO — last in, first out", kind="def", size=28, id="d"))
s.step("Położenie na stos to instrukcja pusz, zdjęcie ze stosu to pop.",
       sub="Położenie na stos to instrukcja push, zdjęcie ze stosu to pop.",
       add=Row([Table([["stos"], ["[yellow]8[/]  ← szczyt"], ["5"]], size=28, col_w=220),
                Text("push 5,  push 8\npop  →  [green]8[/]\npop  →  [green]5[/]", size=30)], gap=90, id="r"))
s.step("Liczby wychodzą w odwrotnej kolejności niż weszły. Dlatego popy piszemy w odwrotnej kolejności niż pusze.",
       sub="Liczby wychodzą w odwrotnej kolejności niż weszły. Dlatego pop piszemy w odwrotnej kolejności niż push.",
       add=Text("[orange]odwrotna kolejność![/]", size=30, align="center", id="o"))

# ------------------------------------------------------------------ 2. stos sprzętowy
s = v.scene("Stos procesora i rejestr SP")
s.step("Procesor ma stos w zwykłej pamięci. Rejestr S P przechowuje adres szczytu stosu. "
       "Każda komórka pamięci to jeden bajt.",
       sub="Procesor ma stos w zwykłej pamięci. Rejestr SP przechowuje adres szczytu stosu. "
           "Każda komórka pamięci to jeden bajt.",
       add=Text("[yellow]SP[/] (stack pointer) = adres szczytu stosu", size=30, id="t"))
s.step("Najważniejsza rzecz: stos rośnie w dół. Gdy coś odkładamy, S P maleje. Gdy zdejmujemy, S P rośnie.",
       sub="Najważniejsza rzecz: stos rośnie w dół. Gdy coś odkładamy, SP maleje. Gdy zdejmujemy, SP rośnie.",
       add=Box("stos rośnie [yellow]w dół[/]:  odkładanie → SP [red]maleje[/],  zdejmowanie → SP [green]rośnie[/]",
               kind="warn", size=27, id="b"))
s.step("Pusz i pop rejestru przenoszą dwa bajty. Kol i ret przenoszą adres powrotu, który ma cztery bajty.",
       sub="push i pop rejestru przenoszą 2 bajty. call i ret przenoszą adres powrotu, który ma 4 bajty.",
       add=Table([["instrukcja", "co robi", "SP"],
                  ["push ax", "odłóż AX (2 bajty)", "[red]− 2[/]"],
                  ["pop bx", "zdejmij 2 bajty do BX", "[green]+ 2[/]"],
                  ["call e", "odłóż adres powrotu (4 bajty), skocz do e", "[red]− 4[/]"],
                  ["ret", "zdejmij adres (4 bajty), skocz tam", "[green]+ 4[/]"]],
                 size=25, id="tab"))
s.step("Początkowej wartości S P nie znamy, więc nazywamy ją iks i liczymy tylko przesunięcia.",
       sub="Początkowej wartości SP nie znamy, więc nazywamy ją x i liczymy tylko przesunięcia.",
       add=Text("SP na starcie = [yellow]x[/]  →  potem x − 2, x − 6, …", size=28, align="center", id="x"))

# ------------------------------------------------------------------ 3. call i ret
s = v.scene("Podprogramy: call i ret")
pc = "d:  add ax, ax\n    ret\n_start:\n    mov ax, 3\n    call d\n    printReg ax"
s.step("Podprogram to kawałek kodu, który wywołujemy instrukcją kol. Kol zapisuje na stosie adres następnej "
       "instrukcji i skacze do podprogramu.",
       sub="Podprogram to kawałek kodu, który wywołujemy instrukcją call. call zapisuje na stosie adres następnej "
           "instrukcji i skacze do podprogramu.",
       add=[Code(pc, lang="asm", size=27, arrow=5, hl=5, notes={5: "SP = x − 4, stos: [adres printReg]"},
                 width=900, id="c")])
s.step("Podprogram podwaja A X. Instrukcja ret zdejmuje adres ze szczytu stosu i tam wraca. "
       "Wypisze A X równe sześć.",
       sub="Podprogram podwaja AX. Instrukcja ret zdejmuje adres ze szczytu stosu i tam wraca. "
           "Wypisze AX = 6.",
       update=("c", Code(pc, lang="asm", size=27, arrow=2, hl=[1, 2],
                         notes={1: "ax = 6", 2: "SP = x, wracamy do printReg"}, width=900, id="c")))
s.step("Uwaga: ret zdejmuje to, co akurat leży na szczycie. Kol bez reta działa jak zwykły skok, "
       "ale S P i tak maleje o cztery.",
       sub="Uwaga: ret zdejmuje to, co akurat leży na szczycie. call bez ret działa jak zwykły skok, "
           "ale SP i tak maleje o 4.",
       add=Box("[red]ret[/] zdejmuje to, co jest [red]na szczycie[/]\n"
               "[red]call[/] bez ret = skok, ale SP − 4", kind="warn", size=27, id="w"))

# ------------------------------------------------------------------ 4. Test 2024 zad. 2
p24 = "   mov  dx, 8\n   mov  bx, 4\n   mov  ax, SP\n   push ax\n   call e\ne: sub ax, SP\n   mul bx\n   add ax, dx\n   printReg ax"
WC = 680
notes = {}


def code(arrow, hl, extra):
    notes.update(extra)
    return Code(p24, lang="asm", size=24, arrow=arrow, hl=hl, notes=dict(notes), width=WC, align="left", id="c")


s = v.scene("Test 2024, zadanie 2: jaka wartość AX?")
s.step("Teraz pełne zadanie z testu z dwa tysiące dwudziestego czwartego roku. "
       "Jaka będzie szesnastkowa wartość rejestru A X?",
       sub="Teraz pełne zadanie z testu z 2024 roku. Jaka będzie szesnastkowa wartość rejestru AX?",
       add=[Code(p24, lang="asm", size=24, width=WC, align="left", id="c"), stos([], "x")])
s.step("Najpierw D X równa się osiem, a B X równa się cztery.",
       sub="Najpierw DX = 8, a BX = 4.",
       update=("c", code(2, [1, 2], {1: "dx = 8", 2: "bx = 4"})))
s.step("Mow A X, S P. Do A X trafia początkowa wartość S P, czyli iks.",
       sub="mov ax, SP. Do AX trafia początkowa wartość SP, czyli x.",
       update=("c", code(3, 3, {3: "ax = [yellow]x[/]"})))
s.step("Pusz A X odkłada dwa bajty. S P maleje o dwa, do iks minus dwa.",
       sub="push ax odkłada 2 bajty. SP maleje o 2, do x − 2.",
       update=[("c", code(4, 4, {4: "SP = x − 2"})),
               ("st", stos([("x − 2", "x  [gray](AX)[/]")], "x − 2"))])
s.step("Kol e. Etykieta e stoi zaraz w następnej linii, więc skok niczego nie omija. "
       "Ale kol odkłada czterobajtowy adres powrotu. S P maleje do iks minus sześć.",
       sub="call e. Etykieta e stoi zaraz w następnej linii, więc skok niczego nie omija. "
           "Ale call odkłada 4-bajtowy adres powrotu. SP maleje do x − 6.",
       update=[("c", code(5, 5, {5: "SP = [yellow]x − 6[/]"})),
               ("st", stos([("x − 2", "x  [gray](AX)[/]"), ("x − 6", "[orange]adres powrotu[/]")], "x − 6"))])
s.step("Sab A X, S P. A X równa się iks minus, iks minus sześć, czyli sześć. Iks się skraca.",
       sub="sub ax, SP. AX = x − (x − 6) = 6. x się skraca.",
       update=("c", code(6, 6, {6: "ax = x − (x − 6) = [yellow]6[/]"})))
s.step("Mal B X mnoży A X przez cztery. Wynik dwadzieścia cztery trafia do A X, a do D X trafia starsza część, "
       "czyli zero. Pułapka: D X już nie jest osiem!",
       sub="mul bx mnoży AX przez 4. Wynik 24 trafia do AX, a do DX trafia starsza część, "
           "czyli 0. Pułapka: DX już nie jest 8!",
       update=("c", code(7, 7, {7: "ax = 24,  [red]dx = 0[/]"})))
s.step("Ad A X, D X dodaje zero. A X równa się dwadzieścia cztery dziesiętnie, "
       "czyli jeden osiem szesnastkowo.",
       sub="add ax, dx dodaje 0. AX = 24 dziesiętnie, czyli 18 szesnastkowo.",
       update=("c", code(9, [8, 9], {8: "ax = 24 + 0", 9: "[green]ax = 0018[/]"})))
s.step("Odpowiedź: A X równa się zero zero jeden osiem. Tak brzmi oficjalna odpowiedź.",
       sub="Odpowiedź: AX = 0018. Tak brzmi oficjalna odpowiedź.",
       add=Box("[green]AX = 0018[/]   (24 = 1·16 + 8)", kind="ok", size=28, at=(760, 560), id="odp"))

# ------------------------------------------------------------------ 5. skrót: liczenie call i push
s = v.scene("Skrót: policz call i push")
s.step("W zadaniach z rekurencją nie śledź wszystkiego. Policz, ile kol i ile puszy wisi na stosie "
       "w danej chwili. Każdy kol to cztery bajty, każdy pusz to dwa.",
       sub="W zadaniach z rekurencją nie śledź wszystkiego. Policz, ile call i ile push wisi na stosie "
           "w danej chwili. Każdy call to 4 bajty, każdy push to 2.",
       add=Tex(r"$SP = x - 4\cdot k - 2\cdot p$", size=44, id="w"))
s.step("Test dwa tysiące dwadzieścia trzy: sześć wywołań, czyli dwadzieścia cztery bajty, "
       "więc S I równa się jeden osiem szesnastkowo.",
       sub="Test 2023: sześć wywołań, czyli 24 bajty, więc SI = 18 szesnastkowo.",
       add=Text("Test 2023 A:  6 × call = 24 B  →  [green]SI = 0018[/]", size=30, align="center", id="t23"))
s.step("A na egzaminie dwa pope zdjęły cały adres powrotu. Wtedy ret wraca o poziom wyżej.",
       sub="A na egzaminie dwa pop zdjęły cały adres powrotu. Wtedy ret wraca o poziom wyżej.",
       add=Text("Egzamin 2024:  pop + pop = 4 B = [orange]cały adres powrotu[/]", size=30, align="center", id="egz"))

# ------------------------------------------------------------------ 6. wskaźniki
s = v.scene("Wskaźniki w C")
s.step("Teraz język C. Ampersand A, czyli adres zmiennej A. Wskaźnik to zmienna, która przechowuje adres.",
       sub="Teraz język C. &A, czyli adres zmiennej A. Wskaźnik to zmienna, która przechowuje adres.",
       add=Table([["zapis", "znaczenie"], ["[yellow]&A[/]", "adres zmiennej A"],
                  ["[yellow]int *x = &A;[/]", "x wskazuje na A"],
                  ["[yellow]*x[/]", "wartość wskazywana przez x, czyli A"]], size=27, id="tw"))
s.step("Gwiazdka x, czyli wartość wskazywana przez x. Jeśli x wskazuje na A, "
       "to gwiazdka x i A to ta sama zmienna. Podmieniaj w myślach.",
       sub="*x, czyli wartość wskazywana przez x. Jeśli x wskazuje na A, "
           "to *x i A to ta sama zmienna. Podmieniaj w myślach.",
       add=Box("x = &A   ⇒   [yellow]*x ≡ A[/]", kind="info", size=30, id="pod"))

p25 = ('int A=3, B, *x=&A, *y=&B;\nscanf("%d", y);\nif (B/A == 2*A)\n     B= 20;\nelse *y= 1;\n'
       'printf("%d\\n", (*x)*(*y));')
WP = 760
s = v.scene("Test 2025, zad. 5: wynik 60 — jakie wejście?")
s.step("Zadanie z testu z dwa tysiące dwudziestego piątego roku. Program wypisał sześćdziesiąt. "
       "Jakie liczby mogły być na wejściu?",
       sub="Zadanie z testu z 2025 roku. Program wypisał 60. Jakie liczby mogły być na wejściu?",
       add=Code(p25, lang="c", size=25, width=WP, id="c"))
s.step("x wskazuje na A, y wskazuje na B. Skan ef z argumentem y wczytuje więc liczbę do B. A cały czas jest trzy.",
       sub="x wskazuje na A, y wskazuje na B. scanf z argumentem y wczytuje więc liczbę do B. A cały czas jest 3.",
       update=("c", Code(p25, lang="c", size=25, width=WP, arrow=2, hl=[1, 2],
                         notes={1: "x → A,  y → B", 2: "wczytaj do [yellow]B[/]"}, id="c")))
s.step("Jeśli warunek jest fałszywy, to B równa się jeden i program wypisze trzy razy jeden, czyli trzy. "
       "Nigdy sześćdziesiąt.",
       sub="Jeśli warunek jest fałszywy, to B = 1 i program wypisze 3 · 1 = 3. Nigdy 60.",
       update=("c", Code(p25, lang="c", size=25, width=WP, arrow=5, hl=5,
                         notes={1: "x → A,  y → B", 2: "wczytaj do [yellow]B[/]", 5: "[red]B = 1 → 3[/]"}, id="c")))
s.step("Jeśli warunek jest prawdziwy, to B równa się dwadzieścia i wypisze trzy razy dwadzieścia, "
       "czyli sześćdziesiąt. Zgadza się!",
       sub="Jeśli warunek jest prawdziwy, to B = 20 i wypisze 3 · 20 = 60. Zgadza się!",
       update=("c", Code(p25, lang="c", size=25, width=WP, arrow=4, hl=[3, 4],
                         notes={1: "x → A,  y → B", 2: "wczytaj do [yellow]B[/]", 4: "[green]B = 20 → 60[/]",
                                5: "[red]B = 1 → 3[/]"}, id="c")))
s.step("Warunek to B dzielone całkowicie przez trzy równa się sześć. Spełniają go trzy liczby: "
       "osiemnaście, dziewiętnaście i dwadzieścia.",
       sub="Warunek to B / 3 == 6 (dzielenie całkowite). Spełniają go trzy liczby: 18, 19 i 20.",
       add=Text("B / 3 == 6  ⇒  B ∈ {18, 19, 20}    [gray](17/3 = 5,  21/3 = 7)[/]", size=28, align="center", id="w"))
s.step("Odpowiedź: osiemnaście, dziewiętnaście, dwadzieścia. Dokładnie jak w oficjalnych odpowiedziach.",
       sub="Odpowiedź: 18, 19, 20. Dokładnie jak w oficjalnych odpowiedziach.",
       add=Box("[green]18, 19, 20[/]", kind="ok", size=32, id="odp"))

# ------------------------------------------------------------------ 7. podsumowanie
s = v.scene("Zapamiętaj")
s.step("Zapamiętaj. Stos rośnie w dół. Pusz i pop to dwa bajty, kol i ret to cztery bajty. "
       "Wynik podawaj szesnastkowo.",
       sub="Zapamiętaj. Stos rośnie w dół. push i pop to 2 bajty, call i ret to 4 bajty. "
           "Wynik podawaj szesnastkowo.",
       add=[Text("• stos rośnie [yellow]w dół[/]: push/call → SP maleje", size=28, id="z1"),
            Text("• push/pop = [yellow]2[/] B,  call/ret = [yellow]4[/] B;  wynik w [yellow]hex[/]", size=28, id="z2")])
s.step("W C podmieniaj gwiazdkę x na zmienną, na którą wskazuje x, sprawdź obie gałęzie ifa "
       "i pamiętaj o dzieleniu całkowitym.",
       sub="W C podmieniaj *x na zmienną, na którą wskazuje x, sprawdź obie gałęzie if "
           "i pamiętaj o dzieleniu całkowitym.",
       add=[Text("• [yellow]*x[/] → zmienna wskazywana;  obie gałęzie if;  dzielenie całkowite", size=28, id="z3")])

v.render()
