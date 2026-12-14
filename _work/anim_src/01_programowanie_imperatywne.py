import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from mdanim import *
from matplotlib.patches import Rectangle

v = Video("01-programowanie-imperatywne", "Programowanie imperatywne: C i Python")


def szuflady(vals):
    def draw(fig, ax):
        ax.set_xlim(0, 10); ax.set_ylim(0, 3); ax.axis("off")
        for i, (name, val) in enumerate(vals):
            x = 0.6 + i * 3.2
            ax.add_patch(Rectangle((x, 0.6), 2.4, 1.6, fc="#23305a", ec="#78aaff", lw=3))
            ax.text(x + 1.2, 1.4, val, ha="center", va="center", fontsize=34, weight="bold", color="#f9d678")
            ax.text(x + 1.2, 2.5, name, ha="center", va="center", fontsize=26, color="white")
    return draw


# ---------------------------------------------------------------- 1. zmienna jako szuflada
s = v.scene("Zmienna = szuflada z etykietą")
s.step("Program imperatywny to ciąg poleceń dla komputera, wykonywanych po kolei, od góry do dołu.",
       add=Text("program = [yellow]ciąg poleceń[/], wykonywanych po kolei", size=32, align="center"))
s.step("Zmienna to kawałek pamięci z nazwą. Jak szuflada z etykietą, w której leży jedna liczba.",
       add=Figure(szuflady([("a", "3"), ("b", "4"), ("c", "?")]), w=8, h=2.4, id="sz"))
s.step("Przypisanie c równa się a plus b znaczy: zajrzyj do a i do b, dodaj, i włóż wynik do szuflady c.",
       update=("sz", Figure(szuflady([("a", "3"), ("b", "4"), ("c", "7")]), w=8, h=2.4)),
       add=Code("c = a + b", lang="python", size=30, id="pr"))
s.step("Uwaga: znak równości to nie równanie, tylko rozkaz. Najpierw liczymy prawą stronę, potem wpisujemy wynik do zmiennej po lewej.",
       add=Box("[yellow]x = x + 1[/]  →  weź stare x, dodaj 1, wpisz z powrotem", kind="warn", size=26))

# ---------------------------------------------------------------- 2. C i Python
FARM_C = """#include <stdio.h>
int main(void){
    int H, L, g, c;
    scanf("%d", &H);
    scanf("%d", &L);
    g = 2*H - L/2;
    c = L/2 - H;
    printf("%d geese\\n", g);
    return 0; }"""
FARM_PY = """H = int(input())
L = int(input())
g = 2*H - L//2
c = L//2 - H
print(g, "geese")"""
s = v.scene("Ten sam program w C i w Pythonie")
s.step("Oto ten sam program z wykładu w dwóch językach. Liczy, ile gęsi jest na farmie, gdy znamy liczbę głów H i nóg L.",
       add=Row([Code(FARM_C, lang="c", size=21, title="farma.c", id="c1"),
                Code(FARM_PY, lang="python", size=21, title="farma.py", id="p1")], gap=40, id="row"))
s.step("W C najpierw jest inklud, czyli dołączenie biblioteki wejścia i wyjścia, a program zaczyna się od funkcji mejn. "
       "Zmienne trzeba zadeklarować, na przykład jako int, czyli liczby całkowite.",
       sub="W C najpierw jest #include, czyli dołączenie biblioteki wejścia i wyjścia, a program zaczyna się od funkcji main. "
           "Zmienne trzeba zadeklarować, na przykład jako int, czyli liczby całkowite.",
       update=("row", Row([Code(FARM_C, lang="c", size=21, title="farma.c", hl=[1, 2, 3]),
                           Code(FARM_PY, lang="python", size=21, title="farma.py")], gap=40)))
s.step("Wczytanie liczby: w C skan ef z procentem d i ampersandem przed nazwą zmiennej, czyli jej adresem. "
       "W Pythonie input, zamienione na liczbę przez int.",
       sub="Wczytanie liczby: w C scanf z %d i ampersandem przed nazwą zmiennej, czyli jej adresem. "
           "W Pythonie input(), zamienione na liczbę przez int().",
       update=("row", Row([Code(FARM_C, lang="c", size=21, title="farma.c", hl=[4, 5]),
                           Code(FARM_PY, lang="python", size=21, title="farma.py", hl=[1, 2])], gap=40)))
s.step("Wypisanie: w C print ef, gdzie procent d zostaje zastąpione liczbą. W Pythonie print, który sam wstawia spacje. "
       "Dla czterech głów i dziesięciu nóg wynik to trzy gęsi.",
       sub="Wypisanie: w C printf, gdzie %d zostaje zastąpione liczbą. W Pythonie print, który sam wstawia spacje. "
           "Dla 4 głów i 10 nóg wynik to 3 gęsi.",
       update=("row", Row([Code(FARM_C, lang="c", size=21, title="farma.c", hl=8, notes={8: "[green]3 geese[/]"}),
                           Code(FARM_PY, lang="python", size=21, title="farma.py", hl=5)], gap=40)))
s.step("Zauważ: w C jest L przez dwa, a w Pythonie L, dwa ukośniki, dwa. To jest dzielenie całkowite. Zaraz zobaczysz, czemu to ważne.",
       sub="Zauważ: w C jest L/2, a w Pythonie L//2. To jest dzielenie całkowite. Zaraz zobaczysz, czemu to ważne.",
       update=("row", Row([Code(FARM_C, lang="c", size=21, title="farma.c", marks={6: "red", 7: "red"}),
                           Code(FARM_PY, lang="python", size=21, title="farma.py", marks={3: "red", 4: "red"})], gap=40)))

# ---------------------------------------------------------------- 3. dzielenie całkowite
s = v.scene("Pułapka: dzielenie całkowite")
s.step("W C ukośnik na dwóch liczbach całkowitych obcina ułamek. Siedemnaście przez pięć to trzy. Reszta, czyli modulo, to dwa.",
       sub="W C / na dwóch liczbach całkowitych obcina ułamek. 17/5 to 3. Reszta, czyli modulo (%), to 2.",
       add=Table([["wyrażenie", "C", "Python"],
                  ["17 / 5", "[yellow]3[/]", "3.4"],
                  ["17 // 5", "—", "3"],
                  ["17 % 5", "2", "2"]], size=28, id="t1"))
s.step("W Pythonie zwykły ukośnik daje zawsze ułamek, a dzielenie całkowite to dwa ukośniki. Jeden przez dwa w C to zero!",
       sub="W Pythonie / daje zawsze ułamek, a dzielenie całkowite to //. 1/2 w C to 0!",
       add=Box("C: [red]1/2 = 0[/]      Python: 1/2 = 0.5,  1//2 = 0", kind="warn", size=28))
s.step("Najgroźniejsze są liczby ujemne. Minus siedem przez dwa to minus trzy i pół.",
       clear=True,
       add=Tex(r"$-7\,/\,2 = -3.5$", size=46, id="tx"))
s.step("C obcina w stronę zera, więc wychodzi minus trzy, a reszta minus jeden. "
       "Python zaokrągla w dół, więc wychodzi minus cztery, a reszta plus jeden.",
       add=Table([["", "C", "Python"],
                  ["iloraz", "[yellow]-3[/]  (do zera)", "[yellow]-4[/]  (w dół)"],
                  ["reszta", "[red]-1[/]", "[green]1[/]"]], size=30, id="t2"))
s.step("Sprawdzaj zawsze równością: liczba równa się iloraz razy dzielnik plus reszta. "
       "Minus trzy razy dwa minus jeden daje minus siedem. Minus cztery razy dwa plus jeden też.",
       add=Box("a = (iloraz) · b + reszta        C: (−3)·2 + (−1) = −7     Py: (−4)·2 + 1 = −7",
               kind="ok", size=24))

# ---------------------------------------------------------------- 4. pętla śledzona tabelką
NWD = """a = int(input())
b = int(input())
while a != b:
    if a > b:
        a -= b
    else:
        b -= a
print(a)"""
WN = 560
rows0 = [["obrót", "a", "b"], ["start", "12", "42"]]
s = v.scene("Pętla while śledzona tabelką")
s.step("Pętla while wykonuje swoje ciało, dopóki warunek jest prawdziwy. Prześledźmy algorytm Euklidesa z wykładu dla dwunastu i czterdziestu dwóch.",
       sub="Pętla while wykonuje swoje ciało, dopóki warunek jest prawdziwy. Prześledźmy algorytm Euklidesa z wykładu dla 12 i 42.",
       add=Row([Code(NWD, lang="python", size=24, arrow=2, hl=[1, 2], width=WN, id="k"),
                Table(rows0, size=26, id="tab")], gap=50, id="r"))
trace = [("1", "12", "30", 7, "Dwanaście różne od czterdziestu dwóch. A nie jest większe, więc od b odejmujemy a. B równa się trzydzieści."),
         ("2", "12", "18", 7, "Znowu różne, b równa się osiemnaście."),
         ("3", "12", "6", 7, "I jeszcze raz: b równa się sześć."),
         ("4", "6", "6", 5, "Teraz a jest większe, więc od a odejmujemy b. A równa się sześć.")]
rows = list(rows0)
for ob, a, b, line, say in trace:
    rows = rows + [[ob, a, b]]
    s.step(say, update=("r", Row([Code(NWD, lang="python", size=24, arrow=line, hl=[3, line], width=WN),
                                 Table(rows, size=26)], gap=50)))
s.step("Sześć równa się sześć, warunek jest fałszywy, pętla się kończy. Cztery obroty, program wypisuje sześć. "
       "Jeden wiersz tabelki to jeden obrót pętli.",
       update=("r", Row([Code(NWD, lang="python", size=24, arrow=8, hl=8, notes={8: "[green]6[/]"}, width=WN),
                         Table(rows, size=26, colors={(5, 1): "green", (5, 2): "green"})], gap=50)))

# ---------------------------------------------------------------- 5. tablice i sizeof
s = v.scene("Tablice i sizeof")
s.step("Tablica to rząd ponumerowanych szuflad. Numeracja zawsze od zera, więc tablica o dziesięciu elementach ma indeksy od zera do dziewięciu.",
       add=Table([["indeks", "0", "1", "2", "3", "…", "9"], ["F", "1", "1", "2", "3", "…", "55"]], size=28))
s.step("Pułapka z testu: w C sajzof podaje rozmiar w bajtach, nie liczbę elementów. Liczba całkowita zajmuje cztery bajty.",
       sub="Pułapka z testu: w C sizeof podaje rozmiar w bajtach, nie liczbę elementów. Liczba int zajmuje 4 bajty.",
       add=Box("int t[10];    sizeof t = [red]40[/] bajtów,   elementów: 10", kind="warn", size=28))

# ---------------------------------------------------------------- 6. Egz. popr. 2024 zad. 2
EGZ = """main(){
  int n, F[10];
  F[0]=1; F[1]=1;
  for (int i=2; i<10; i++)
      F[i]= F[i-1] + F[i-2];
  scanf("%d", &n);
  if (3*n+10 == F[n]) printf ("YES");
  }"""
s = v.scene("Egzamin poprawkowy 2024, zadanie 2")
s.step("Zadanie z egzaminu: jaką liczbę trzeba podać na wejściu, żeby program wypisał YES?",
       sub="Zadanie z egzaminu: jaką liczbę trzeba podać na wejściu, żeby program wypisał „YES”?",
       add=Code(EGZ, lang="c", size=24, width=760, id="e"))
s.step("Najpierw pętla for wypełnia tablicę F dla i od dwóch do dziewięciu. Każdy element to suma dwóch poprzednich. To ciąg Fibonacciego.",
       update=("e", Code(EGZ, lang="c", size=24, width=760, arrow=5, hl=[3, 4, 5])))
s.step("Potem skan ef wczytuje n, a warunek porównuje trzy n plus dziesięć z elementem F o indeksie n.",
       sub="Potem scanf wczytuje n, a warunek porównuje 3·n+10 z F[n].",
       update=("e", Code(EGZ, lang="c", size=24, width=760, arrow=7, hl=[6, 7])))
row_n = ["n", "0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
row_F = ["F[n]", "1", "1", "2", "3", "5", "8", "13", "21", "34", "55"]
row_w = ["3n+10", "10", "13", "16", "19", "22", "25", "28", "31", "34", "37"]
s.step("Indeks może być tylko od zera do dziewięciu, więc po prostu sprawdzamy wszystkie. Wypisujemy tablicę F: jeden, jeden, dwa, trzy, pięć, osiem, trzynaście, dwadzieścia jeden, trzydzieści cztery, pięćdziesiąt pięć.",
       clear=True,
       add=Table([row_n, row_F], size=26, id="fib"))
s.step("Pod spodem trzy n plus dziesięć: dziesięć, trzynaście, szesnaście i tak dalej, co trzy.",
       update=("fib", Table([row_n, row_F, row_w], size=26)))
s.step("Szukamy kolumny, w której obie liczby są równe. Dla n równego osiem: F to trzydzieści cztery i trzy razy osiem plus dziesięć to też trzydzieści cztery.",
       update=("fib", Table([row_n, row_F, row_w], size=26,
                            colors={(0, 9): "green", (1, 9): "green", (2, 9): "green"})))
s.step("Dla mniejszych n Fibonacci jest za mały, dla dziewięciu już za duży. Odpowiedź: osiem.",
       add=Box("Odpowiedź: [green]n = 8[/]", kind="ok", size=34))

# ---------------------------------------------------------------- 7. podsumowanie
s = v.scene("Zapamiętaj")
s.step("Zapamiętaj trzy rzeczy. Pierwsza: dzielenie całkowite. W C ukośnik na liczbach całkowitych obcina do zera, Python z dwoma ukośnikami zaokrągla w dół.",
       sub="Zapamiętaj trzy rzeczy. Pierwsza: dzielenie całkowite. W C / na intach obcina do zera, Python z // zaokrągla w dół.",
       add=Text("1. C: [yellow]-7/2 = -3[/]     Python: [yellow]-7//2 = -4[/]", size=32))
s.step("Druga: sajzof to bajty, a indeksy tablicy zaczynają się od zera.",
       sub="Druga: sizeof to bajty, a indeksy tablicy zaczynają się od zera.",
       add=Text("2. [yellow]sizeof[/] = bajty,  indeksy od [yellow]0[/]", size=32))
s.step("Trzecia: każdy program śledź tabelką zmiennych, wiersz po wierszu. A gdy pytają o wejście, sprawdź wszystkie możliwości i podaj wszystkie pasujące.",
       add=Text("3. [green]tabelka zmiennych[/]: wiersz = instrukcja / obrót pętli", size=32))

v.render()
