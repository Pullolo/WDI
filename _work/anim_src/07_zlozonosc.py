import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from mdanim import *
import numpy as np, math

v = Video("07-zlozonosc", "Złożoność obliczeniowa")

# ------------------------------------------------------------ 1. liczenie kroków
s = v.scene("Liczymy kroki, nie sekundy")
REV = ("while (scanf(\"%d\", &x) != EOF){\n    Stack[--Top] = x;\n}\n"
       "while (Top < MAX){\n    printf(\"%d \", Stack[Top++]);\n}\nprintf(\"\\n\");")
s.step("Jak szybki jest program? Sekundy zależą od komputera. Dlatego liczymy kroki, czyli instrukcje i obroty pętli, "
       "jako funkcję rozmiaru danych n.",
       add=Box("czas → [yellow]liczba kroków[/] jako funkcja rozmiaru danych [yellow]n[/]", kind="def", size=30, id="d"))
s.step("Przykład z wykładu: program wczytuje n liczb i wypisuje je od końca. Pierwsza pętla obraca się n razy.",
       add=Code(REV, lang="c", size=26, width=900, marks={1: "green", 2: "green"}, notes={1: "[green]n razy[/]"}, id="c"))
s.step("Druga pętla też n razy. Do tego jedno printf na końcu. Razem dwa n plus jeden kroków.",
       sub="Druga pętla też n razy. Do tego jeden printf na końcu. Razem 2n + 1 kroków.",
       update=("c", Code(REV, lang="c", size=26, width=900, marks={1: "green", 4: "green", 7: "green"},
                         notes={1: "[green]n razy[/]", 4: "[green]n razy[/]", 7: "[green]1 raz[/]"}, id="c")))
s.step("Czy to ważne, czy to jest n, dwa n, czy dwa n plus jeden? Nie! Ważne, że kroków przybywa proporcjonalnie do n. "
       "Zapisujemy to: o od en.",
       sub="Czy ważne, czy to n, 2n, czy 2n+1? Nie! Ważne, że kroków przybywa proporcjonalnie do n. Zapisujemy: O(n).",
       add=Text("n,  2n,  2n+1   →   [green]O(n)[/]", size=40, align="center", id="t"))

# ------------------------------------------------------------ 2. wykres wzrostu
s = v.scene("Jak rosną funkcje")


def wykres(fig, ax):
    n = np.linspace(1, 20, 300)
    for y, l, c in [(np.ones_like(n), "1", "#aaaaaa"), (np.log2(n), "log n", "#7fd1ff"), (n, "n", "#8fe08f"),
                    (n * np.log2(n), "n log n", "#ffe066"), (n ** 2, "n²", "#ffa94d"), (2 ** n, "2ⁿ", "#ff6b6b"),
                    ([math.gamma(x + 1) for x in n], "n!", "#d0a0ff")]:
        ax.plot(n, y, label=l, lw=3, color=c)
    ax.set_ylim(0, 400); ax.set_xlim(1, 20)
    ax.set_xlabel("n"); ax.set_ylabel("kroki")
    ax.legend(loc="upper left", fontsize=13)


s.step("Zobaczmy, jak rosną różne funkcje. Logarytm prawie stoi w miejscu. Liniowa rośnie spokojnie. "
       "Kwadrat szybciej, a dwa do potęgi n i silnia wystrzeliwują w górę.",
       add=Figure(wykres, w=9, h=4.6, id="f"))
s.step("Zapamiętaj kolejność: jeden, logarytm, n, n logarytm n, n kwadrat, dwa do n, dziesięć do n, n silnia.",
       sub="Kolejność: 1, log n, n, n log n, n², 2ⁿ, 10ⁿ, n!",
       add=Tex(r"$1 < \log n < n < n\log n < n^2 < 2^n < 10^n < n!$", size=34, color="#ffe066", id="h"))

# ------------------------------------------------------------ 3. O() przez pomijanie
s = v.scene("Notacja duże O")
s.step("Definicja: f jest o od g, gdy pomijając stałe współczynniki, f rośnie nie szybciej niż g.",
       sub="Definicja: f jest O(g), gdy — pomijając stałe współczynniki — f rośnie nie szybciej niż g.",
       add=Box("f jest [yellow]O(g)[/] ⇔ istnieje stała C:  f(x) ≤ C·g(x) dla prawie wszystkich x", kind="def", size=28, id="d"))
s.step("Formalnie: istnieje stała C, że f od x jest nie większe niż C razy g od x, dla wszystkich x poza skończenie wieloma.",
       sub="Formalnie: istnieje stała C, że f(x) ≤ C·g(x) dla wszystkich x poza skończenie wieloma.")
s.step("W praktyce: weź najszybciej rosnący składnik i wyrzuć stałą przed nim.",
       add=Box("1) zostaw najszybciej rosnący składnik   2) usuń stały współczynnik", kind="info", size=28, id="r"))
s.step("Dwa n kwadrat plus trzy n plus jeden to o od en kwadrat.",
       sub="2n² + 3n + 1 to O(n²).",
       add=Tex(r"$2n^2 + 3n + 1 \;\rightarrow\; O(n^2)$", size=40, id="e1"))
s.step("Dwa n to o od en. A piętnaście, czyli stała liczba kroków, to o od jeden.",
       sub="2n to O(n). A 15 — stała liczba kroków — to O(1).",
       add=Tex(r"$2n \;\rightarrow\; O(n) \qquad 15 \;\rightarrow\; O(1)$", size=40, id="e2"))

s = v.scene("Typowe pętle")
s.step("Dwie pętle zagnieżdżone, każda do n: instrukcja wykona się n razy n. To o od en kwadrat.",
       sub="Dwie pętle zagnieżdżone do n: n·n razy, czyli O(n²).",
       add=Code("for i in range(n):\n    for j in range(n):\n        c += 1", size=26, width=760,
                notes={3: "[orange]n · n  →  O(n²)[/]"}, id="c1"))
s.step("Pętla, która podwaja i: jeden, dwa, cztery, osiem. Dla n równego sto obraca się siedem razy. "
       "To logarytm, czyli o od logarytmu n.",
       sub="Pętla podwajająca i: 1, 2, 4, 8… Dla n = 100 — 7 obrotów. To O(log n).",
       add=Code("i = 1\nwhile i < n:\n    i *= 2", size=26, width=760, notes={3: "[blue]1,2,4,…,128: 7 razy → O(log n)[/]"}, id="c2"))
s.step("Rekurencja z dwoma wywołaniami, jak Fibonacci, tworzy drzewo, które z poziomu na poziom się podwaja. "
       "To o od dwa do potęgi n.",
       sub="Rekurencja z dwoma wywołaniami (Fibonacci) — drzewo podwaja się z poziomu na poziom: O(2ⁿ).",
       add=Code("def F(n):\n    if n < 2: return 1\n    return F(n-1) + F(n-2)", size=26, width=760,
                notes={3: "[red]O(2ⁿ)[/]"}, id="c3"))

s = v.scene("Kopiec: wstawianie i usuwanie")
s.step("Kopiec to zrównoważone drzewo binarne. Wstawiony element wędruje w górę, najwyżej tyle kroków, ile wynosi wysokość drzewa.",
       add=Table([["węzłów n", "2…3", "4…7", "8…15", "2ʰ … 2ʰ⁺¹−1"], ["wysokość h", "1", "2", "3", "h"]], size=30, id="t"))
s.step("Wysokość to logarytm z n. Dlatego wstawianie i zabieranie maksimum to o od logarytmu n, "
       "a sortowanie przez kopcowanie to o od n logarytm n.",
       sub="Wysokość h = O(log n). Insert i TakeMax: O(log n). Heapsort: O(n log n).",
       add=Box("Insert, TakeMax: [green]O(log n)[/]      heapsort: [green]O(n log n)[/]", kind="ok", size=30, id="b"))

# ------------------------------------------------------------ 4. złożoność problemu — Test 2025 z2
s = v.scene("Złożoność problemu")
s.step("Złożoność problemu to złożoność najlepszego algorytmu, który go rozwiązuje. Nie analizujemy byle jakiego programu, "
       "tylko pytamy, jak szybko w ogóle się da.",
       add=Box("złożoność [yellow]problemu[/] = złożoność [yellow]najlepszego[/] algorytmu", kind="def", size=30, id="d"))
s.step("Jest też granica od dołu. Jeśli odpowiedź zależy od wszystkich danych, trzeba je przeczytać. Szybciej niż o od en się nie da.",
       sub="Granica od dołu: jeśli odpowiedź zależy od wszystkich danych, trzeba je przeczytać — szybciej niż O(n) się nie da.",
       add=Box("trzeba przeczytać n danych  →  co najmniej n kroków", kind="info", size=28, id="b"))

s = v.scene("Test 2025, zadanie 2")
s.step("Test z dwa tysiące dwudziestego piątego roku. Dany jest ciąg n takich samych liczb naturalnych, na przykład cztery razy trzydzieści trzy. "
       "Czy można go podzielić na dwie części o równych sumach? Podaj pesymistyczną złożoność tego problemu.",
       sub="Test 2025. Dany jest ciąg n takich samych liczb, np. 33 33 33 33. Czy można go podzielić na dwie części o równych sumach? Podaj złożoność problemu.",
       add=Text("C = [yellow]33  33  33  33[/]   (n = 4)\nCzy C = A + B, gdzie suma(A) = suma(B)?", size=32, align="center", id="t"))
s.step("Pułapka! To wygląda jak trudny problem podziału z wykładu, dla którego nie znamy szybkiego algorytmu. "
       "Ale tu wszystkie liczby są równe.",
       add=Box("[red]pułapka:[/] ogólny problem podziału jest trudny — ale tu liczby są [yellow]równe[/]!", kind="warn", size=28, id="w"))
s.step("Jeśli A ma k liczb, a B ma n minus k, to sumy są równe tylko wtedy, gdy k równa się n minus k. "
       "Czyli wtedy, gdy n jest parzyste.",
       sub="Jeśli A ma k liczb, a B ma n − k, to sumy są równe ⇔ k = n − k ⇔ n jest parzyste.",
       add=Tex(r"$k\cdot x = (n-k)\cdot x \;\Leftrightarrow\; n = 2k$", size=38, id="e"))
s.step("Algorytm: przeczytaj listę, policz elementy, sprawdź parzystość. Liczenie to jeden krok na element.",
       clear=True,
       add=Code("n = len(C)          # trzeba przejść całą listę\nprint(n % 2 == 0)", size=28, width=900,
                notes={1: "[green]n kroków[/]"}, id="c"))
s.step("A szybciej się nie da, bo żeby poznać n, trzeba przeczytać wszystkie liczby. Odpowiedź: o od en.",
       sub="Szybciej się nie da — żeby poznać n, trzeba przeczytać wszystkie liczby. Odpowiedź: O(n).",
       add=Text("Odpowiedź: [green]O(n)[/]     (nie O(2ⁿ), nie O(1))", size=40, align="center", id="o"))

# ------------------------------------------------------------ 5. NWD i 10^n
s = v.scene("Rozmiar danych = liczba cyfr")
s.step("Gdy danymi jest jedna liczba K, jej rozmiar to liczba cyfr. Liczba n-cyfrowa leży między dziesięć do n minus jeden a dziesięć do n.",
       sub="Gdy danymi jest liczba K, rozmiar = liczba cyfr. Liczba n-cyfrowa: 10ⁿ⁻¹ ≤ K < 10ⁿ.",
       add=Tex(r"$10^{n-1} \leq K < 10^n$", size=44, id="e"))
s.step("Stąd dwa fakty z testu z dwa tysiące dwudziestego trzeciego. Liczba cyfr liczby K to o od logarytmu K. "
       "A wartość liczby n-cyfrowej to o od dziesięć do n.",
       sub="Test 2023 zad. 3a: liczba cyfr K to O(log K). Wartość liczby n-cyfrowej to O(10ⁿ).",
       add=Box("cyfr: [green]O(log K)[/]          wartość: [yellow]O(10ⁿ)[/]", kind="ok", size=32, id="b"))

GCD = "def GCD(a, b):\n    while a != b:\n        if a > b: a -= b\n        else:     b -= a\n    return a"
s = v.scene("Test 2023, zadanie 3b — NWD")
s.step("Funkcja liczy największy wspólny dzielnik przez odejmowanie. Każda liczba ma najwyżej n cyfr. Jaka jest złożoność najgorszego przypadku?",
       add=Code(GCD, size=28, width=820, id="c"))
s.step("Dla dwunastu i osiemnastu: osiemnaście minus dwanaście to sześć, dwanaście minus sześć to sześć. Tylko dwa obroty.",
       update=("c", Code(GCD, size=28, width=820, hl=2, notes={2: "(12,18) → (12,6) → (6,6): 2 obroty"}, id="c")))
s.step("Najgorzej, gdy jeden argument to jeden. Wtedy odejmujemy po jednym. Dla jeden i dziewięćset dziewięćdziesiąt dziewięć jest dziewięćset dziewięćdziesiąt osiem obrotów.",
       sub="Najgorzej, gdy jeden argument to 1. Wtedy odejmujemy po 1. GCD(1, 999): 998 obrotów.",
       update=("c", Code(GCD, size=28, width=820, hl=4, marks={4: "red"}, notes={4: "[red]GCD(1, 999): 998 obrotów[/]"}, id="c")))
s.step("Liczba obrotów jest rzędu wartości liczby, a wartość liczby n-cyfrowej to dziesięć do n. Odpowiedź: o od dziesięć do potęgi n.",
       sub="Liczba obrotów ≈ wartość liczby, a ta jest rzędu 10ⁿ. Odpowiedź: O(10ⁿ).",
       add=Text("Odpowiedź: [green]O(10ⁿ)[/]  — wykładnicza względem liczby cyfr!", size=36, align="center", id="o"))
s.step("Pułapka: o od a plus b to prawda, ale pytano o zależność od liczby cyfr n.",
       sub="Pułapka: O(a+b) to prawda, ale pytano o zależność od liczby cyfr n.",
       add=Box("[red]O(a+b)[/] — nie odpowiada na pytanie „w zależności od n”", kind="warn", size=28, id="w"))

# ------------------------------------------------------------ 6. podsumowanie
s = v.scene("Zapamiętaj")
s.step("Zliczaj obroty pętli jako funkcję n i zostaw najszybciej rosnący składnik, bez stałych.",
       add=Box("1) obroty pętli jako funkcja n   2) najszybszy składnik, bez stałych", kind="ok", size=28, id="a"))
s.step("Sprawdź, względem czego liczysz: liczby elementów czy liczby cyfr. Przy problemie szukaj najlepszego algorytmu, "
       "ale pamiętaj, że dane trzeba przeczytać.",
       add=Box("względem czego? elementy / [yellow]cyfry[/]     problem = [yellow]najlepszy[/] algorytm", kind="info", size=28, id="b"))
s.step("I na koniec: problem stopu jest nierozstrzygalny. Nie da się napisać programu, który o każdym programie powie, czy się zatrzyma.",
       add=Box("problem stopu: [red]nierozstrzygalny[/] (Turing, 1936)", kind="warn", size=28, id="c"))

v.render()
