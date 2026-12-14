import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from mdanim import *
import math

v = Video("06-klasy-listy-kopiec", "Klasy, listy i kopiec")


def tree_fn(V, hl=(), red=(), arrows=()):
    def draw(fig, ax):
        n = len(V) - 1; H = int(math.log2(n)) if n else 0
        pos = {}
        for i in range(1, n + 1):
            d = int(math.log2(i)); k = i - 2 ** d
            pos[i] = ((k + 0.5) / 2 ** d, -d)
        for i in range(2, n + 1):
            (x1, y1), (x2, y2) = pos[i // 2], pos[i]
            ax.plot([x1, x2], [y1, y2], color="#4a90d9", lw=2, zorder=1)
        w = 0.05 if n > 12 else 0.07
        for i in range(1, n + 1):
            x, y = pos[i]
            c = "#ffd54f" if i in hl else ("#ef5350" if i in red else "#1e3a5f")
            ax.add_patch(__import__("matplotlib").patches.Rectangle((x - w / 2, y - 0.2), w, 0.4, fc=c, ec="#7fb3ff", lw=2, zorder=2))
            ax.text(x, y, str(V[i]), ha="center", va="center", fontsize=13 if n <= 12 else 11, weight="bold",
                    color="black" if (i in hl or i in red) else "white", zorder=3)
            ax.text(x, y - 0.36, f"[{i}]", ha="center", va="center", fontsize=9, color="#aaaaaa", zorder=3)
        ax.set_xlim(-0.02, 1.02); ax.set_ylim(-max(H, 3) - 0.5, 0.35); ax.axis("off")
    return draw


def arr(V, hl=(), size=24):
    row1 = [str(i) for i in range(1, len(V))]
    row2 = [str(x) for x in V[1:]]
    cols = {(1, i - 1): "orange" for i in hl}
    return Table([row1, row2], header=True, size=size, colors=cols, id="arr")


# ---------------------------------------------------------------- 1. klasa
s = v.scene("Klasa i obiekt")
CLS = ("class Stack:\n"
       "    def __init__(self, capac):\n"
       "        self.Top = capac\n"
       "        self.S = [0]*capac\n"
       "    def push(self, e):\n"
       "        self.Top -= 1\n"
       "        self.S[self.Top] = e\n\n"
       "small = Stack(10)\n"
       "small.push(7)")
s.step("Klasa to rekord razem z funkcjami. Dane w klasie to pola, a funkcje to metody.",
       add=Box("[yellow]klasa[/] = pola (dane) + metody (funkcje)   •   klasa = foremka, [yellow]obiekt[/] = ciastko", kind="def", size=26, id="d"))
s.step("Oto stos z wykładu w Pythonie. Specjalna metoda init to konstruktor. Python wywołuje ją sam, gdy tworzymy obiekt.",
       sub="Oto stos z wykładu w Pythonie. Specjalna metoda __init__ to konstruktor. Python wywołuje ją sam, gdy tworzymy obiekt.",
       add=Code(CLS, lang="python", size=24, width=760, marks={2: "yellow"}, id="c"))
s.step("Pierwszy parametr każdej metody to self, czyli obiekt, na którym metodę wywołano. Self kropka Top to pole tego właśnie obiektu.",
       sub="Pierwszy parametr każdej metody to self — obiekt, na którym metodę wywołano. self.Top to pole tego właśnie obiektu.",
       update=("c", Code(CLS, lang="python", size=24, width=760, marks={3: "yellow", 4: "yellow"}, id="c")))
s.step("Stack od dziesięciu tworzy obiekt small. A small kropka push od siedmiu to to samo, co Stack kropka push od small i siedmiu.",
       sub="Stack(10) tworzy obiekt small. A small.push(7) to to samo, co Stack.push(small, 7).",
       update=("c", Code(CLS, lang="python", size=24, width=760, marks={9: "green", 10: "green"},
                         notes={10: "[green]= Stack.push(small, 7)[/]"}, id="c")))
s.step("Dziedziczenie: klasa syn, zapisana z nazwą ojca w nawiasie, dostaje wszystkie jego pola i metody, może dodać nowe albo nadpisać stare. "
       "Super kropka init wywołuje konstruktor ojca.",
       sub="Dziedziczenie: class Syn(Ojciec) dostaje wszystkie pola i metody ojca, może dodać nowe albo nadpisać stare. super().__init__() wywołuje konstruktor ojca.",
       add=Box("class WindowStack(Stack):   →   super().__init__()", kind="info", size=26, id="inh"))


# ---------------------------------------------------------------- 1b. listy
s = v.scene("Listy w Pythonie")
LST = "L = [10, 20, 30]\nL.append(40)\nx = L.pop(0)\nb = L\nb.append(50)\nprint(x, L)"
s.step("Lista w Pythonie to ciąg elementów numerowanych od zera. Append dopisuje na koniec, a pop od zera zabiera pierwszy element i go zwraca.",
       sub="Lista w Pythonie to ciąg elementów numerowanych od zera. append dopisuje na koniec, a pop(0) zabiera pierwszy element i go zwraca.",
       add=Code(LST, lang="python", size=28, width=700, marks={2: "yellow", 3: "yellow"},
                notes={2: "[yellow][10, 20, 30, 40][/]", 3: "[yellow]x = 10[/]"}, id="c"))
s.step("Pułapka: b równa się L nie robi kopii. To druga nazwa tej samej listy, czyli alias. Dopisanie do b zmienia też L. Program wypisze dziesięć i listę dwadzieścia, trzydzieści, czterdzieści, pięćdziesiąt.",
       sub="Pułapka: b = L nie robi kopii — to druga nazwa tej samej listy (alias). Dopisanie do b zmienia też L. Wynik: 10 [20, 30, 40, 50].",
       update=("c", Code(LST, lang="python", size=28, width=700, marks={4: "red", 5: "red", 6: "green"},
                         notes={4: "[red]alias, nie kopia![/]", 6: "[green]10 [20, 30, 40, 50][/]"}, id="c")),
       add=Box("kopia:  b = L[:]", kind="warn", size=28, id="k"))

# ---------------------------------------------------------------- 2. kopiec
S0 = [0, 300, 250, 90, 160, 120, 40, 60, 130, 18, 22, 70]
s = v.scene("Kopiec (sterta) max-heap")
s.step("Kolejka priorytetowa ma dwie operacje: wstaw element i zabierz największy. Buduje się ją na kopcu.",
       sub="Kolejka priorytetowa ma dwie operacje: Insert(e) i TakeMax(). Buduje się ją na kopcu.",
       add=Box("kolejka priorytetowa:  [yellow]Insert(e)[/],  [yellow]TakeMax()[/]", kind="def", size=28, id="d"))
s.step("Max-kopiec to zrównoważone drzewo binarne, w którym każdy ojciec jest większy lub równy od swoich synów. "
       "Dlatego największy element siedzi w korzeniu.",
       sub="Max-kopiec to zrównoważone drzewo binarne, w którym ojciec ≥ syn. Dlatego największy element siedzi w korzeniu.",
       add=Figure(tree_fn(S0), w=11, h=3.4, id="t"))
s.step("Drzewo trzymamy w zwykłej tablicy, poziomami od lewej do prawej, od indeksu jeden.",
       sub="Drzewo trzymamy w zwykłej tablicy V, poziomami od lewej do prawej, od indeksu 1.",
       add=arr(S0))
s.step("Ojciec elementu o indeksie x ma indeks x podzielone całkowicie przez dwa. Synowie mają indeksy dwa x oraz dwa x plus jeden. "
       "Na przykład ojcem elementu numer osiem jest element numer cztery: sto sześćdziesiąt, więcej niż sto trzydzieści.",
       sub="Ojciec(x) = x // 2, synowie: 2x i 2x+1. Na przykład ojcem V[8] jest V[4]: 160 ≥ 130.",
       update=[("t", Figure(tree_fn(S0, hl=(4, 8)), w=11, h=3.4, id="t")), ("arr", arr(S0, hl=(4, 8)))])

# ---------------------------------------------------------------- 3. insert 150
s = v.scene("Insert(150): przesiewanie w górę")
A1 = S0 + [150]
A2 = [0, 300, 250, 90, 160, 120, 150, 60, 130, 18, 22, 70, 40]
A3 = [0, 300, 250, 150, 160, 120, 90, 60, 130, 18, 22, 70, 40]
s.step("Wstawiamy sto pięćdziesiąt. Krok pierwszy: dopisujemy je na koniec tablicy, na pozycję dwanaście.",
       sub="Wstawiamy 150. Krok 1: dopisujemy na koniec tablicy, V[12].",
       add=[Figure(tree_fn(A1, hl=(12,)), w=11, h=3.4, id="t"), arr(A1, hl=(12,))])
s.step("Ojcem dwunastki jest szóstka, a tam jest czterdzieści. Sto pięćdziesiąt jest większe, więc zamieniamy.",
       sub="Ojciec(12) = 6, a V[6] = 40. 150 > 40, więc zamieniamy.",
       update=[("t", Figure(tree_fn(A1, hl=(12,), red=(6,)), w=11, h=3.4, id="t"))])
s.step("Teraz sto pięćdziesiąt jest na pozycji sześć. Jej ojciec to trójka, tam jest dziewięćdziesiąt. Znowu większe, znowu zamiana.",
       sub="Teraz 150 jest w V[6]. Ojciec(6) = 3, V[3] = 90. 150 > 90 — zamiana.",
       update=[("t", Figure(tree_fn(A2, hl=(6,), red=(3,)), w=11, h=3.4, id="t")), ("arr", arr(A2, hl=(6,)))])
s.step("Pozycja trzy, ojciec to korzeń, trzysta. Sto pięćdziesiąt nie jest większe, więc koniec. Były trzy porównania i dwie zamiany.",
       sub="V[3], ojciec = V[1] = 300. 150 ≤ 300 — stop. 3 porównania, 2 zamiany.",
       update=[("t", Figure(tree_fn(A3, hl=(3,)), w=11, h=3.4, id="t")), ("arr", arr(A3, hl=(3,)))])
s.step("Zabieranie maksimum działa odwrotnie: bierzemy korzeń, na jego miejsce wstawiamy ostatni element "
       "i przesuwamy go w dół, zamieniając zawsze z większym z synów.",
       sub="TakeMax działa odwrotnie: bierzemy korzeń, na jego miejsce ostatni element i przesuwamy go w dół, zamieniając z większym synem.",
       add=Box("TakeMax: wynik V[1]; ostatni → korzeń; w dół z [yellow]większym[/] synem", kind="info", size=26, id="tm"))

T1 = [0, 250, 160, 150, 130, 120, 90, 60, 40, 18, 22, 70]
s.step("Na naszym kopcu: zwracamy trzysta, ostatnie czterdzieści idzie do korzenia i schodzi: zamiana z dwieście pięćdziesiąt, potem ze sto sześćdziesiąt, potem ze sto trzydzieści.",
       sub="Na naszym kopcu: zwracamy 300, ostatnie 40 idzie do korzenia i schodzi: zamiana z 250, potem ze 160, potem ze 130.",
       clear=True, add=[Figure(tree_fn(T1, hl=(8,)), w=11, h=3.4, id="t"), arr(T1, hl=(1, 2, 4, 8))])

# ---------------------------------------------------------------- 4. egzamin
s = v.scene("Egzamin 2024-02-07, zadanie 6")
CODE = ("H= [0]\nCount= 0\ndef insert(e):\n    global Count\n    H.append(e)\n    son= len(H) - 1\n"
        "    while son >= 2:\n       Count+= 1\n       dad= son//2\n       if H[son] <= H[dad]:\n          break\n"
        "       tmp= H[son]\n       H[son]= H[dad]\n       H[dad]= tmp\n       son= dad")
W = 640
s.step("Zadanie z egzaminu. Na wejście podano szesnaście liczb Fibonacciego od największej do najmniejszej. "
       "Każda trafia do funkcji insert. Co wypisze program, czyli ile wynosi Count?",
       sub="Na wejście podano 16 liczb Fibonacciego od największej do najmniejszej. Każda trafia do insert. Ile wynosi Count?",
       add=Row([Code(CODE, lang="python", size=20, width=W, id="c"),
                Text("wejście:\n987 610 377 233\n144 89 55 34\n21 13 8 5\n3 2 1 1", size=24, id="in")], gap=30, id="r"))
s.step("To jest dokładnie wstawianie do kopca: dopisz na koniec, porównuj z ojcem, zamieniaj. "
       "Ważne, gdzie stoi Count plus równa się jeden: przed instrukcją break. Liczy więc każde porównanie z ojcem.",
       sub="To jest wstawianie do kopca. Ważne, gdzie stoi Count += 1: przed break. Liczy więc każde porównanie z ojcem.",
       update=("r", Row([Code(CODE, lang="python", size=20, width=W, marks={8: "yellow", 11: "red"}, id="c"),
                         Text("wejście:\n987 610 377 233\n144 89 55 34\n21 13 8 5\n3 2 1 1", size=24, id="in")], gap=30, id="r")))
s.step("Pierwsza liczba, dziewięćset osiemdziesiąt siedem, trafia na pozycję jeden. Warunek son większe równe dwa jest fałszywy, pętla nie rusza. Count zero.",
       sub="Pierwsza liczba, 987, trafia do H[1]. Warunek son >= 2 fałszywy — pętla nie rusza. Count = 0.",
       update=("r", Row([Code(CODE, lang="python", size=20, width=W, arrow=7, notes={7: "[red]son=1: fałsz[/]"}, id="c"),
                         Text("Count = [yellow]0[/]", size=30, id="in")], gap=30, id="r")))
s.step("Druga liczba, sześćset dziesięć, na pozycję dwa. Count rośnie do jednego. Jest mniejsza od ojca, więc break.",
       sub="Druga, 610, trafia do H[2]. Count = 1. 610 ≤ 987, więc break.",
       update=("r", Row([Code(CODE, lang="python", size=20, width=W, arrow=11, marks={8: "green"},
                              notes={8: "[green]Count = 1[/]", 10: "[yellow]610 <= 987[/]"}, id="c"),
                         Text("Count = [yellow]1[/]", size=30, id="in")], gap=30, id="r")))
s.step("I tak samo każda następna: ciąg jest malejący, więc nowa liczba nigdy nie jest większa od ojca. "
       "Jeden obrót pętli, jedno zwiększenie Count i break. Nawet ostatnia jedynka, bo jej ojciec to trzydzieści cztery.",
       sub="Tak samo każda następna: ciąg malejący, nowa liczba nigdy nie jest większa od ojca. Jeden obrót, Count += 1, break.",
       update=("r", Row([Code(CODE, lang="python", size=20, width=W, arrow=11, marks={8: "green"},
                              notes={8: "[green]+1 dla każdej[/]"}, id="c"),
                         Text("liczby 2..16:\n15 × 1", size=30, id="in")], gap=30, id="r")))
F = [0, 987, 610, 377, 233, 144, 89, 55, 34, 21, 13, 8, 5, 3, 2, 1, 1]
s.step("Kopiec po wszystkich wstawieniach to po prostu tablica w kolejności wejścia. Zero zamian, piętnaście porównań. "
       "Odpowiedź: piętnaście.",
       sub="Kopiec po wszystkich wstawieniach = tablica w kolejności wejścia. 0 zamian, 15 porównań. Odpowiedź: 15.",
       clear=True,
       add=[Figure(tree_fn(F), w=11, h=3.6, id="t"),
            Text("Count = 15 liczb − 1 = [green]15[/]", size=36, align="center", id="w")])

# ---------------------------------------------------------------- 5. podsumowanie
s = v.scene("Zapamiętaj")
s.step("Gdyby te same liczby podać rosnąco, każda nowa wędrowałaby aż do korzenia i Count wyniósłby trzydzieści osiem.",
       sub="Gdyby te same liczby podać rosnąco, każda wędrowałaby do korzenia i Count wyniósłby 38.",
       add=Box("malejąco / równe: Count = n − 1    •    rosnąco (n = 16): Count = 38", kind="warn", size=28, id="a"))
s.step("Uwaga na wariant: gdyby Count plus równa się jeden stało za instrukcją if z break, liczyłoby tylko zamiany. Dla ciągu malejącego wyszłoby wtedy zero.",
       sub="Uwaga na wariant: gdyby Count += 1 stało za if … break, liczyłoby tylko zamiany. Dla ciągu malejącego wyszłoby wtedy 0.",
       add=Box("Count przed break = [yellow]porównania[/]   •   po break = [yellow]zamiany[/]", kind="info", size=28, id="c2"))
s.step("Zapamiętaj: ojciec to indeks podzielony całkowicie przez dwa. Wstawiamy na koniec i zamieniamy z ojcem, póki jest mniejszy. "
       "I zawsze sprawdź, czy licznik stoi przed break, czy po nim.",
       sub="Zapamiętaj: ojciec = x // 2. Wstawiamy na koniec i zamieniamy z ojcem, póki ojciec mniejszy. Sprawdź, czy licznik stoi przed break, czy po nim.",
       add=Box("ojciec = [yellow]x // 2[/]  •  w górę, póki [yellow]większy[/] od ojca  •  [red]Count przed czy po break?[/]", kind="ok", size=28, id="b"))
v.render()
