import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from mdanim import *
from matplotlib.patches import Rectangle, FancyBboxPatch

v = Video("03-asembler", "Komputer i asembler 8086")


# ------------------------------------------------------------------ rysunek: komputer von Neumanna
def komputer(fig, ax):
    ax.set_xlim(0, 10); ax.set_ylim(0, 4.3); ax.axis("off")
    ax.add_patch(FancyBboxPatch((0.1, 0.5), 3.9, 3.4, boxstyle="round,pad=0,rounding_size=0.12",
                                fc="#23305a", ec="#78aaff", lw=2))
    ax.text(2.05, 3.55, "Mikroprocesor", ha="center", fontsize=17, weight="bold", color="white")
    ax.add_patch(Rectangle((0.35, 2.35), 3.4, 0.75, fc="#5a4a10", ec="#f9d678", lw=2))
    ax.text(2.05, 2.72, "licznik rozkazów = 10", ha="center", va="center", fontsize=15, color="#f9d678")
    ax.add_patch(Rectangle((0.35, 1.3), 1.55, 0.75, fc="#2a4a2a", ec="#82d68c", lw=2))
    ax.text(1.12, 1.67, "rejestry", ha="center", va="center", fontsize=14, color="#82d68c")
    ax.add_patch(Rectangle((2.2, 1.3), 1.55, 0.75, fc="#3a2a55", ec="#c8a0f5", lw=2))
    ax.text(2.97, 1.67, "ALU  + − ×", ha="center", va="center", fontsize=14, color="#c8a0f5")
    ax.text(2.05, 0.8, "jednostka sterująca, flagi…", ha="center", fontsize=12, color="#aab")
    ax.plot([4.6, 4.6], [0.2, 4.1], color="#78aaff", lw=5)
    ax.text(4.75, 0.25, "magistrala", rotation=90, fontsize=12, color="#78aaff", va="bottom")
    ax.plot([4.0, 4.6], [2.2, 2.2], color="#78aaff", lw=4)
    ax.plot([4.6, 6.2], [2.2, 2.2], color="#78aaff", lw=4)
    ax.text(6.95, 4.05, "Pamięć", ha="center", fontsize=17, weight="bold", color="white")
    vals = ["4", "1", "1", "0", "0", "1"]
    for i, val in enumerate(vals):
        y = 3.35 - i * 0.55
        ax.add_patch(Rectangle((6.4, y), 1.1, 0.5, fc="#5a4a10" if i < 3 else "#1f4a2a",
                               ec="#f9d678" if i < 3 else "#82d68c", lw=1.5))
        ax.text(6.95, y + 0.25, val, ha="center", va="center", fontsize=17, weight="bold", color="white")
        ax.text(6.25, y + 0.25, str(10 + i), ha="right", va="center", fontsize=14, color="#f9d678")
    ax.text(7.7, 2.95, "R1 ← 1", fontsize=16, color="#f9d678", weight="bold", va="center")
    ax.text(7.7, 1.3, "R0 ← R0 + R1", fontsize=16, color="#82d68c", weight="bold", va="center")
    ax.text(7.7, 2.45, "kod 4 = „wpisz stałą”", fontsize=12, color="#ccc", va="center")
    ax.text(7.7, 0.8, "kod 0 = „dodaj rejestr”", fontsize=12, color="#ccc", va="center")


s = v.scene("Komputer według von Neumanna")
s.step("Jak działa komputer? Według pomysłu von Nojmana każda operacja ma swój numer, czyli kod operacji. "
       "Program to ciąg takich liczb w pamięci.",
       sub="Jak działa komputer? Według pomysłu von Neumanna każda operacja ma swój numer, czyli kod operacji. "
           "Program to ciąg takich liczb w pamięci.",
       add=Figure(komputer, w=9.6, h=4.1, id="fig"))
s.step("Procesor w kółko powtarza cztery kroki: pobiera instrukcję spod adresu z licznika rozkazów, "
       "przesuwa licznik dalej, dekoduje ją i wykonuje.",
       add=Text("[yellow]1.[/] pobranie  →  [yellow]2.[/] następna instrukcja  →  [yellow]3.[/] dekodowanie  →  "
                "[yellow]4.[/] wykonanie", size=25, align="center", id="cykl"))
s.step("Skok to po prostu wpisanie nowego adresu do licznika rozkazów. Dzięki skokom da się zrobić warunki i pętle.",
       add=Box("[yellow]jmp adr[/]  =  wpisz [yellow]adr[/] do licznika rozkazów", kind="info", size=26, id="skok"))

# ------------------------------------------------------------------ rejestry
s = v.scene("Rejestry procesora 8086")
s.step("Procesor osiem zero osiem sześć ma szesnastobitowe rejestry: A X, B X, C X, D X, S I oraz D I. "
       "To jak zmienne całkowite w języku C.",
       sub="Procesor 8086 ma 16-bitowe rejestry: AX, BX, CX, DX, SI oraz DI. "
           "To jak zmienne całkowite w języku C.",
       add=Row([Table([["rejestr", "16 bitów"], ["AX", "0003"], ["BX", "0000"], ["CX", "0007"],
                       ["DX", "0001"], ["SI", "0008"], ["DI", "0002"]], size=26, id="tr"),
                Text("[gray]w C:[/]\n[yellow]int ax, bx, cx,[/]\n[yellow]    dx, si, di;[/]", size=30)], gap=90, id="rej"))
s.step("Print reg wypisuje rejestr szesnastkowo, czterema cyframi. Dwieście pięćdziesiąt osiem to zero jeden "
       "zero dwa, bo jeden razy dwieście pięćdziesiąt sześć plus dwa.",
       sub="printReg wypisuje rejestr szesnastkowo, czterema cyframi. 258 to 0102, bo 1·256 + 2.",
       add=Row([Code("mov dx, 258\nprintReg dx", lang="asm", size=26),
                Text("→  [green]dx = 0102[/]", size=30)], gap=30, id="hex"))

# ------------------------------------------------------------------ mov add sub
s = v.scene("Instrukcje mov, add, sub")
s.step("Instrukcja muw kopiuje, ed dodaje, a sab odejmuje. Zawsze najpierw piszemy rejestr, który się zmienia, "
       "tak jak w przypisaniu w języku C.",
       sub="Instrukcja mov kopiuje, add dodaje, a sub odejmuje. Zawsze najpierw piszemy rejestr, który się zmienia, "
           "tak jak w przypisaniu w języku C.",
       add=Table([["asembler", "w C"], ["mov d, s", "d = s;"], ["add d, s", "d = d + s;"],
                  ["sub d, s", "d = d - s;"]], size=26, id="tab"))
p3 = "mov bx, ax\nadd ax, ax\nadd ax, ax\nsub ax, bx"
W3 = 620
s.step("Śledźmy przykład z wykładu. Na początku A X równa się trzy, a B X pięć. Muw B X, A X kopiuje trójkę do B X.",
       sub="Śledźmy przykład z wykładu. Na początku AX = 3, a BX = 5. mov bx, ax kopiuje trójkę do BX.",
       clear=True,
       add=[Text("start: [yellow]AX = 3, BX = 5[/]", size=28, id="st"),
            Code(p3, lang="asm", size=30, arrow=1, hl=1, notes={1: "bx = 3"}, width=W3, id="c")])
s.step("Ed A X, A X podwaja A X: sześć. Drugi raz: dwanaście.",
       sub="add ax, ax podwaja AX: 6. Drugi raz: 12.",
       update=("c", Code(p3, lang="asm", size=30, arrow=3, hl=[2, 3],
                         notes={1: "bx = 3", 2: "ax = 6", 3: "ax = 12"}, width=W3)))
s.step("Sab A X, B X: dwanaście minus trzy daje dziewięć. Ten kod liczy trzy razy A X.",
       sub="sub ax, bx: 12 − 3 = 9. Ten kod liczy 3·AX.",
       update=("c", Code(p3, lang="asm", size=30, arrow=4, hl=4,
                         notes={1: "bx = 3", 2: "ax = 6", 3: "ax = 12", 4: "ax = [green]9[/]"}, width=W3)),
       add=Box("wynik:  [green]ax = 3 · ax[/]", kind="ok", size=28, id="b"))

# ------------------------------------------------------------------ arytmetyka 16-bitowa
s = v.scene("Arytmetyka 16-bitowa i liczby ujemne")
s.step("Rejestr ma szesnaście bitów i liczy jak licznik kilometrów: po ef ef ef ef jest zero. "
       "Wszystko liczymy modulo sześćdziesiąt pięć tysięcy pięćset trzydzieści sześć.",
       sub="Rejestr ma 16 bitów i liczy jak licznik kilometrów: po FFFF jest 0000. "
           "Wszystko liczymy modulo 65536.",
       add=Table([["działanie", "wynik w rejestrze"], ["FFFF + 1", "[yellow]0000[/]"], ["0000 − 1", "[yellow]FFFF[/]"],
                  ["5 − 8", "[yellow]FFFD[/]  (= −3)"]], size=28, id="t1"))
s.step("Liczbę ujemną minus iks zapisujemy jako sześćdziesiąt pięć tysięcy pięćset trzydzieści sześć minus iks. "
       "Na przykład minus siedemnaście to ef ef e ef szesnastkowo.",
       sub="Liczbę ujemną −x zapisujemy jako 65536 − x. Na przykład −17 to FFEF szesnastkowo.",
       add=Tex(r"$-17 \;\rightarrow\; 65536-17 = 65519 = \mathtt{FFEF}$", size=36, color="yellow", id="u2"))
s.step("Dla ed, sab, ink, dek, neg i dla A X po mal możesz liczyć zwykłymi liczbami, także ujemnymi, "
       "i dopiero na końcu wziąć modulo. Ale przed diw, oraz gdy pytają o D X po mal, zamień liczbę ujemną "
       "na sześćdziesiąt pięć tysięcy pięćset trzydzieści sześć minus iks.",
       sub="Dla add, sub, inc, dec, neg i dla AX po mul możesz liczyć zwykłymi liczbami, także ujemnymi, "
           "i dopiero na końcu wziąć modulo. Ale przed div, oraz gdy pytają o DX po mul, zamień liczbę ujemną "
           "na 65536 − x.",
       add=Box("[green]add, sub, inc, dec, neg, AX po mul:[/]  licz z minusem, na końcu mod 65536\n"
               "[red]div oraz DX po mul:[/]  najpierw  −x → 65536 − x", kind="def", size=24, id="b"))

# ------------------------------------------------------------------ mul / div
s = v.scene("Mnożenie i dzielenie: para DX:AX")
s.step("Mal ma jeden argument i mnoży przez niego A X. Wynik ma trzydzieści dwa bity: "
       "starsza połowa trafia do D X, a młodsza do A X.",
       sub="mul ma jeden argument i mnoży przez niego AX. Wynik ma 32 bity: "
           "starsza połowa trafia do DX, a młodsza do AX.",
       add=Table([["instrukcja", "działanie"], ["mul z", "[yellow]DX:AX = AX · z[/]"],
                  ["div z", "[yellow]AX = DX:AX / z[/]   (iloraz)"], ["", "[yellow]DX = DX:AX % z[/]   (reszta)"]],
                 size=27, id="md"))
s.step("Diw dzieli całą parę D X, A X. Iloraz trafia do A X, a reszta do D X. "
       "Zawsze sprawdź, co jest w D X. Zwykle program zeruje D X przed dzieleniem.",
       sub="div dzieli całą parę DX:AX. Iloraz trafia do AX, a reszta do DX. "
           "Zawsze sprawdź, co jest w DX. Zwykle program zeruje DX przed dzieleniem.",
       add=Box("[yellow]div[/] dzieli całą parę DX:AX  →  sprawdź, co jest w DX\n"
               "(zwykle program robi wcześniej [yellow]mov dx, 0[/])", kind="warn", size=25, id="w"))
s.step("Na przykład trzysta razy trzysta to dziewięćdziesiąt tysięcy. To za dużo na szesnaście bitów: "
       "w D X jest jeden, a w A X pięć ef dziewięć zero szesnastkowo.",
       sub="Na przykład 300 · 300 = 90000. To za dużo na 16 bitów: w DX jest 0001, a w AX 5F90 szesnastkowo.",
       add=Row([Code("mov ax, 300\nmov bx, 300\nmul bx", lang="asm", size=26),
                Text("→  [red]DX = 0001[/]   [green]AX = 5F90[/]\n[gray]90000 = 1·65536 + 24464[/]", size=28)],
               gap=30, id="ex"))

# ------------------------------------------------------------------ cmp i skoki
s = v.scene("Porównania i skoki")
s.step("Ce em pe porównuje dwie liczby i ustawia flagi, ale nie zmienia rejestrów. "
       "Zaraz po nim stoi skok warunkowy.",
       sub="cmp porównuje dwie liczby i ustawia flagi, ale nie zmienia rejestrów. "
           "Zaraz po nim stoi skok warunkowy.",
       add=Table([["po cmp a, b", "skacze, gdy", "po cmp a, b", "skacze, gdy"],
                  ["je", "a == b", "jne", "a != b"],
                  ["jg", "a > b", "jng  (= jle)", "a <= b"],
                  ["jl", "a < b", "jnl  (= jge)", "a >= b"],
                  ["jmp", "[green]zawsze[/]", "", ""]], size=26, id="sk"))
s.step("Jot e to równe, jot ge większe, jot el mniejsze, a litera en znaczy nie. Dżamp skacze zawsze.",
       sub="je to „równe”, jg „większe”, jl „mniejsze”, a litera n znaczy „nie”. jmp skacze zawsze.",
       highlight="sk")
s.step("Uwaga: jot ge, jot el, jot en ge i jot en el porównują liczby ze znakiem. "
       "Ef ef ef ef to dla nich minus jeden, czyli mniej niż jeden.",
       sub="Uwaga: jg, jl, jng i jnl porównują liczby ze znakiem. FFFF to dla nich −1, czyli mniej niż 1.",
       add=Box("jg, jl, jng, jnl: liczby [red]ze znakiem[/]:  FFFF = −1 < 1", kind="warn", size=26, id="w"))
loop = "     mov ax, 0\n     mov cx, 4\npet: add ax, cx\n     dec cx\n     cmp cx, 0\n     jg  pet"
WL = 560
s.step("Pętla to skok wstecz. Ten program dodaje do A X kolejne wartości C X. Dek zmniejsza C X o jeden.",
       sub="Pętla to skok wstecz. Ten program dodaje do AX kolejne wartości CX. dec zmniejsza CX o jeden.",
       clear=True,
       add=[Row([Code(loop, lang="asm", size=26, arrow=3, hl=3, width=WL, id="lc"),
                 Table([["obrót", "AX", "CX", "jg?"], ["start", "0", "4", "–"]], size=24, id="lt")],
                gap=40, align="center", valign="top", id="lrow")])
s.step("Dopóki C X jest dodatnie, jot ge wraca do etykiety pet. Po czterech obrotach C X to zero "
       "i pętla się kończy. A X równa się dziesięć.",
       sub="Dopóki CX > 0, jg wraca do etykiety pet. Po czterech obrotach CX = 0 "
           "i pętla się kończy. AX = 10.",
       update=("lrow", Row([Code(loop, lang="asm", size=26, arrow=6, hl=6, width=WL),
                            Table([["obrót", "AX", "CX", "jg?"], ["start", "0", "4", "–"], ["1", "4", "3", "[green]tak[/]"],
                                   ["2", "7", "2", "[green]tak[/]"], ["3", "9", "1", "[green]tak[/]"],
                                   ["4", "10", "0", "[red]nie[/]"]], size=24)], gap=40, align="center", valign="top")),
       add=Box("4 obroty,  [green]AX = 000A[/]  (4 + 3 + 2 + 1)", kind="ok", size=26, id="lb"))

# ------------------------------------------------------------------ push / pop
s = v.scene("push i pop: przechowanie rejestrów")
pp = "push dx\npush cx\n...       ; psujemy CX, DX\npop  cx\npop  dx"
s.step("Pusz kładzie kopię rejestru na stos, a pop zdejmuje wartość ze szczytu. Jak ze stosem talerzy, "
       "więc instrukcje pop piszemy w odwrotnej kolejności.",
       sub="push kładzie kopię rejestru na stos, a pop zdejmuje wartość ze szczytu. Jak ze stosem talerzy, "
           "więc instrukcje pop piszemy w odwrotnej kolejności.",
       add=Row([Code(pp, lang="asm", size=26, marks={1: "blue", 2: "blue", 4: "green", 5: "green"}),
                Table([["stos"], ["[yellow]cx[/]   ← szczyt"], ["dx"]], size=26)], gap=60, id="pp"))
s.step("Pop nie musi trafić do tego samego rejestru. Pusz A X, a potem pop C X kopiuje dawną wartość A X do C X.",
       sub="pop nie musi trafić do tego samego rejestru. push ax, a potem pop cx kopiuje dawną wartość AX do CX.",
       add=Box("[yellow]push ax[/] … [yellow]pop cx[/]   →   CX = dawne AX", kind="info", size=27, id="kop"))

# ------------------------------------------------------------------ zadanie z testu 2025
s = v.scene("Test 2025-12-19, zad. 3")
t25 = ("push dx\npush cx\nmov  ax, -17\nmul  bx\npush ax\nmov  ax, bx\nmul  bx\npop  cx\n"
       "add  ax, cx\nadd  ax, 30\npop  cx\npop  dx")
WC = 700
SX, SY = 860, 200


def stos(items):
    if not items:
        rows = [["stos"], ["[gray]pusty[/]"]]
    else:
        top = list(reversed(items))
        rows = [["stos"], [top[0] + "   [gray]← szczyt[/]"]] + [[it] for it in top[1:]]
    return Table(rows, size=22, col_w=230, at=(SX, SY), id="st")


notes = {}
def code(arrow, hl, extra):
    notes.update(extra)
    return Code(t25, lang="asm", size=23, arrow=arrow, hl=hl, notes=dict(notes), width=WC, align="left")


s.step("Teraz zadanie z testu z dwa tysiące dwudziestego piątego roku. W B X była liczba naturalna mniejsza niż "
       "trzydzieści dwa tysiące, a na końcu A X równa się zero. Jakie mogło być B X? Podaj wszystkie możliwości.",
       sub="Teraz zadanie z testu z 2025 roku. W BX była liczba naturalna mniejsza niż 32000, "
           "a na końcu AX = 0. Jakie mogło być BX? Podaj wszystkie możliwości.",
       add=[Text("BX = [yellow]x[/] < 32000,  na końcu [yellow]AX = 0[/].  Jakie x?  (hex)", size=26, id="tt"),
            Code(t25, lang="asm", size=23, width=WC, align="left", id="c")])
s.step("Oznaczmy początkowe B X literą iks. Dwie pierwsze instrukcje pusz tylko zapamiętują D X i C X. "
       "Dwie ostatnie instrukcje pop je przywrócą, więc na A X nie wpływają.",
       sub="Oznaczmy początkowe BX literą x. Dwie pierwsze instrukcje push tylko zapamiętują DX i CX. "
           "Dwie ostatnie instrukcje pop je przywrócą, więc na AX nie wpływają.",
       update=("c", code(2, [1, 2], {1: "[gray]zapamiętaj DX[/]", 2: "[gray]zapamiętaj CX[/]"})),
       add=stos(["dx", "cx"]))
s.step("Do A X wpisujemy minus siedemnaście, czyli ef ef e ef. Mal B X mnoży to przez iks. "
       "Liczy się tylko młodsza połowa wyniku: w A X jest minus siedemnaście iks.",
       sub="Do AX wpisujemy −17, czyli FFEF. mul bx mnoży to przez x. "
           "Liczy się tylko młodsza połowa wyniku: w AX jest −17x.",
       update=("c", code(4, [3, 4], {3: "ax = −17  (FFEF)", 4: "ax = [yellow]−17x[/]"})))
s.step("Pusz A X odkłada minus siedemnaście iks na stos.",
       sub="push ax odkłada −17x na stos.",
       update=[("c", code(5, 5, {5: "na stos: −17x"})), ("st", stos(["dx", "cx", "[yellow]−17x[/]"]))])
s.step("Potem kopiujemy iks do A X i mnożymy przez iks. W A X jest iks kwadrat.",
       sub="Potem kopiujemy x do AX i mnożymy przez x. W AX jest x².",
       update=("c", code(7, [6, 7], {6: "ax = x", 7: "ax = [yellow]x²[/]"})))
s.step("Pop C X zdejmuje ze szczytu stosu minus siedemnaście iks i wpisuje do C X.",
       sub="pop cx zdejmuje ze szczytu stosu −17x i wpisuje do CX.",
       update=[("c", code(8, 8, {8: "cx = [yellow]−17x[/]"})), ("st", stos(["dx", "cx"]))])
s.step("Dodajemy C X i trzydzieści. W A X jest iks kwadrat minus siedemnaście iks plus trzydzieści.",
       sub="Dodajemy CX i 30. W AX jest x² − 17x + 30.",
       update=("c", code(10, [9, 10], {9: "ax = x² − 17x", 10: "ax = [green]x² − 17x + 30[/]"})))
s.step("Dwie ostatnie instrukcje pop przywracają C X i D X. A X już się nie zmienia.",
       sub="Dwie ostatnie instrukcje pop przywracają CX i DX. AX już się nie zmienia.",
       update=[("c", code(12, [11, 12], {11: "[gray]CX przywrócone[/]", 12: "[gray]DX przywrócone[/]"})),
               ("st", stos([]))])
s.step("Dostajemy równanie modulo sześćdziesiąt pięć tysięcy pięćset trzydzieści sześć. "
       "Lewa strona to iks minus dwa, razy iks minus piętnaście.",
       sub="Dostajemy równanie modulo 65536. Lewa strona to (x − 2)(x − 15).",
       clear=True,
       add=[Tex(r"$x^2 - 17x + 30 \equiv 0 \quad (\mathrm{mod}\ 65536)$", size=40, id="r1"),
            Tex(r"$(x-2)\,(x-15) \equiv 0 \quad (\mathrm{mod}\ 2^{16})$", size=40, color="yellow", id="r2")])
s.step("Czynniki różnią się o trzynaście, więc jeden jest nieparzysty i wszystkie dwójki siedzą w drugim. "
       "Dla iks mniejszego niż trzydzieści dwa tysiące zostaje iks równe dwa albo piętnaście.",
       sub="Czynniki różnią się o 13, więc jeden jest nieparzysty i wszystkie dwójki siedzą w drugim. "
           "Dla x < 32000 zostaje x = 2 albo x = 15.",
       add=Text("różnica 13 jest nieparzysta → jeden czynnik nieparzysty\n→ drugi dzieli się przez 65536 → "
                "[green]x = 2[/]  albo  [green]x = 15[/]", size=27, align="center", id="arg"))
s.step("Sprawdźmy piętnaście: minus dwieście pięćdziesiąt pięć plus dwieście dwadzieścia pięć "
       "plus trzydzieści daje zero.",
       sub="Sprawdźmy 15: −255 + 225 + 30 = 0.",
       add=Table([["", "x = 15", "hex"], ["−17x", "−255", "FF01"], ["x²", "225", "00E1"],
                  ["suma + 30", "−30 + 30 = [green]0[/]", "[green]0000[/]"]], size=25, id="spr"))
s.step("Odpowiedź szesnastkowo: ef oraz dwa. Dokładnie tak brzmi oficjalna odpowiedź.",
       sub="Odpowiedź szesnastkowo: F oraz 2. Dokładnie tak brzmi oficjalna odpowiedź.",
       add=Box("Odpowiedź:  [green]BX = F, 2[/]", kind="ok", size=30, id="odp"))

# ------------------------------------------------------------------ podsumowanie
s = v.scene("Zapamiętaj")
s.step("Zapamiętaj. Wynik podawaj szesnastkowo. Mal zapisuje wynik w D X i A X, a diw dzieli całą parę, "
       "więc sprawdź D X i zamień liczby ujemne na liczby bez znaku.",
       sub="Zapamiętaj. Wynik podawaj szesnastkowo. mul zapisuje wynik w DX i AX, a div dzieli całą parę, "
           "więc sprawdź DX i zamień liczby ujemne na liczby bez znaku.",
       add=[Text("• tabelka: [yellow]jeden wiersz = jedna instrukcja[/];  wynik: [yellow]hex[/], nie dziesiętnie", size=28, id="z1"),
            Text("• [yellow]mul[/] → DX:AX;   [yellow]div[/] dzieli całą parę DX:AX → sprawdź DX", size=28, id="z2"),
            Text("• przed [yellow]div[/] i dla DX po [yellow]mul[/]:  −x → 65536 − x", size=28, id="z2b")])
s.step("Jot ge, jot el, jot en ge i jot en el liczą ze znakiem. W zadaniu odwrotnym podaj wszystkie rozwiązania.",
       sub="jg, jl, jng i jnl liczą ze znakiem. W zadaniu odwrotnym podaj wszystkie rozwiązania.",
       add=[Text("• jg, jl, jng, jnl porównują ze znakiem (FFFF = −1)", size=28, id="z3"),
            Text("• zadanie odwrotne: [yellow]x[/] → równanie mod 65536 → [green]wszystkie[/] rozwiązania", size=28, id="z4")])

v.render()
