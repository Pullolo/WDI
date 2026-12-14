# 6. Klasy, listy i kopiec

W tym rozdziale poznasz **programowanie obiektowe** (klasy, obiekty, dziedziczenie), **listy** w Pythonie i w C oraz **kolejkę priorytetową** zbudowaną na **kopcu** (stercie, ang. *heap*). Na teście z tego tematu pojawia się przede wszystkim **kopiec**: dostajesz program w Pythonie, który wstawia liczby do kopca i coś liczy (np. licznik `Count`), i masz podać wynik. Klasy i listy w Pythonie są potrzebne, żeby takie programy w ogóle czytać — a zadania „co wypisze ten kod z klasą/listą” to dobry trening śledzenia programu.

Złożoność operacji na kopcu ($O(\log n)$) oraz zadanie z funkcją `Min` (Test 2024-12-19, zad. 5) omawia rozdział 07 (§7.5) — tu skupiamy się na tym, **jak kopiec działa**. Rekordy (`struct`), `typedef` i `malloc` są w rozdziale 05.

@[video](06-klasy-listy-kopiec.mp4)

## 6.1. Klasy i obiekty

### Klasa = rekord + funkcje

> **Definicja.** **Klasa** (ang. *class*) to „rekord z funkcjami”: zbiera w jednym miejscu **dane** (pola, ang. *attributes*) i **funkcje, które na nich działają** (metody, ang. *methods*). Ukrywanie danych w środku klasy to **hermetyzacja** (ang. *encapsulation*); idea „ukrywania tajemnic” modułu (ang. *information hiding*) pochodzi od Davida Parnasa. Programowanie obiektowe zaczęło się od języka Simula 67 (Nygaard i Dahl).

> **Intuicja.** Klasa to **foremka do ciastek**, obiekt to **ciastko**. Z jednej foremki (klasy `Stack`) możesz zrobić wiele ciastek (stosów `small`, `big`) — każde ma własne pola.

Wykład pokazuje klasę na dwa sposoby:

1. **Klasa jako moduł** (ang. *class as a module*) — jest tylko jeden egzemplarz danych, wszystkie pola i metody są „statyczne” (wspólne). Wywołanie: `Stack.push(5)` (Python) / `Stack::push(5)` (C++).
2. **Klasa jako szablon obiektów / typ** (ang. *class as an object template*) — każdy obiekt ma własne pola. Wywołanie: `small.push(5)`.

### Klasa w Pythonie: `class`, `__init__`, `self`

Stos z wykładu (W6, slajd 47) — przypomnienie: stos (ang. *stack*) to struktura LIFO, z której zdejmujemy ostatnio położony element (rozdział 04). Tablica `S` jest zapełniana **od końca**: `Top` zaczyna od `capac` i maleje.

```python
class Stack:
    def __init__(self, capac):      # konstruktor: wywoływany przy tworzeniu obiektu
        self.MAX = capac            # self.X = pole TEGO obiektu
        self.Top = capac
        self.S = [0]*capac          # lista capac zer
    def push(self, e):
        self.Top -= 1
        self.S[self.Top] = e
    def pop(self):
        e = self.S[self.Top]
        self.Top += 1
        return e
    def empty(self):
        return self.Top == self.MAX

small = Stack(10)                   # tworzymy obiekt: wywoła się __init__(small, 10)
for x in [1, 2, 3]:
    small.push(x)                   # to samo co Stack.push(small, x)
while not small.empty():
    print(small.pop(), end=" ")     # 3 2 1
```

Wynik: `3 2 1 ` (sprawdzone).

Słowniczek:

- `class Stack:` — definicja klasy o nazwie `Stack`; wszystko wcięte pod spodem należy do klasy.
- `def __init__(self, ...)` — **konstruktor** (ang. *constructor*): specjalna metoda (dwa podkreślenia z każdej strony, czyt. „init”), którą Python wywołuje **automatycznie** przy tworzeniu obiektu `Stack(10)`. Tu nadajemy polom wartości początkowe.
- `self` — **pierwszy parametr każdej metody** = obiekt, na którym metodę wywołano. `small.push(7)` Python zamienia na `Stack.push(small, 7)`, więc wewnątrz `self` to `small`.
- `self.Top` — pole obiektu (każdy obiekt ma swoje). Samo `Top` (bez `self.`) byłoby zwykłą zmienną lokalną metody!
- `obiekt.metoda(...)` — wywołanie metody; `obiekt.pole` — odczyt pola.

> **Uwaga!** Dwa obiekty tej samej klasy mają **osobne** pola: po `a = Stack(10); b = Stack(10); a.push(1)` stos `b` dalej jest pusty.

### Pole klasy a pole obiektu

Zmienna przypisana **w ciele klasy** (poza metodami) to **pole klasy** — jedno, wspólne dla wszystkich obiektów (tak działa „klasa jako moduł” z wykładu: `Stack.Top`, `Stack.S`, metody z `@staticmethod` bez `self`). Zmienna przypisana przez `self.x = ...` to **pole obiektu**.

```python
class A:
    n = 0                    # pole KLASY (wspólne)
    def __init__(self, x):
        self.x = x           # pole OBIEKTU
        A.n += 1             # zwiększamy pole klasy: liczymy utworzone obiekty
a = A(1); b = A(2)
print(A.n, a.x, b.x)         # 2 1 2
```

> **Uwaga!** Pułapka: `self.n += 1` (zamiast `A.n += 1`) **nie zmienia** pola klasy — odczytuje `A.n` (0), dodaje 1 i tworzy **nowe pole obiektu** `self.n = 1`. Natomiast `self.L.append(x)`, gdy `L` jest listą-polem klasy, **zmienia wspólną listę** (bo `append` nie przypisuje, tylko modyfikuje istniejącą listę). Oba przypadki ćwiczymy w treningu.

### Klasa w C++: `public`/`private`, konstruktor, destruktor

Ta sama idea w C++ (W6, slajdy 42–46):

```cpp
class Stack{
    int MAX, Top, *S;                  // domyślnie private: niewidoczne z zewnątrz
public:                                // od tego miejsca: dostępne dla wszystkich
    void push(int e){ S[--Top]= e; }
    int  pop()      { return S[Top++]; }
    bool empty()    { return Top == MAX; }
    Stack(int max){ Top= MAX= max;     // konstruktor: nazwa jak klasa, bez typu
                    S= new int[max]; } // new = przydział pamięci (jak malloc)
    ~Stack(){ delete[] S; }            // destruktor: sprzątanie (jak free)
};
int main(void){
    Stack small(10);                   // obiekt w zmiennej
    Stack *big = new Stack(1000);      // obiekt na stercie pamięci, big = wskaźnik
    small.push(5);
    big->push(7);                      // big->push(7)  ≡  (*big).push(7)
}
```

- **Specyfikatory dostępu** (ang. *access specifiers*): `public` (wszyscy), `private` (tylko metody tej klasy), `protected` (ta klasa i jej podklasy). W Pythonie jest tylko **umowa nazw**: `name` — publiczne, `_name` — „chronione”, `__name` — „prywatne”. Na diagramie klas (UML): `+` public, `−` private, `#` protected.
- Życie obiektu: **konstrukcja → użycie → destrukcja** (ang. *construction → use → destruction*). W Pythonie destrukcją zajmuje się automatycznie śmieciarka pamięci, dlatego na slajdzie jest „(Destruction)” w nawiasie.
- „Klasa jako moduł” w C++ to pola i metody `static`, wywoływane `Stack::push(x)`.

## 6.2. Dziedziczenie

> **Definicja.** **Dziedziczenie** (ang. *inheritance*): klasa dziedzicząca (**podklasa**, „syn”) **rozszerza** klasę dziedziczoną („ojca”, nadklasę). Podklasa ma wszystkie pola i metody ojca i może dodać nowe albo **nadpisać** (ang. *override*) istniejące.

Przykład z wykładu (W6, slajdy 55–60): `WindowStack` = stos z „okienkiem”, przez które można podglądać elementy bez zdejmowania.

```python
import sys
MAX = 100
class Stack:
    def __init__(self):
        self.S= [0]*MAX
        self.Top= MAX
    def Push(self, e):
        self.Top-= 1
        self.S[self.Top]= e
    def Pop(self):
        e= self.S[self.Top]
        self.Top += 1
        return e
    def Empty(self):
        return self.Top == MAX

class WindowStack(Stack):          # WindowStack dziedziczy po Stack
    def __init__(self):
        super().__init__()         # najpierw konstruktor ojca (tworzy S i Top)
        self.Window= 0             # potem nowe pole
    def Start(self):
        self.Window= self.Top      # okienko na wierzchołek stosu
    def LookUp(self):
        TMP= self.S[self.Window]   # podejrzyj element pod okienkiem
        self.Window += 1           # i przesuń okienko w głąb
        return TMP
    def Bottom(self):
        return self.Window == MAX

s= WindowStack()
for line in sys.stdin:
    for x in line.split():
        s.Push(x)
s.Start()
print(s.LookUp())
print(s.LookUp())
while not s.Empty():
    print(s.Pop()," ",end="")
```

Dla wejścia `1 2 3 4` wynik (sprawdzone):

```text
4
3
4  3  2  1
```

`LookUp` tylko **podgląda** — dlatego po dwóch `LookUp` stos jest dalej pełny i `Pop` zwraca wszystkie 4 elementy.

- `class WindowStack(Stack):` — w nawiasie nazwa ojca. W C++: `class WindowStack: public Stack{ ... }`.
- `super().__init__()` — wywołanie metody **ojca** (tu konstruktora). Bez tego `WindowStack` nie miałby pól `S` i `Top` (bo jego własny `__init__` zasłania `__init__` ojca) i `Push` skończyłby się błędem.
- **Nadpisywanie**: jeśli podklasa definiuje metodę o tej samej nazwie co ojciec, to dla obiektów podklasy wywołuje się **wersja podklasy** — także wtedy, gdy wywołuje ją metoda odziedziczona po ojcu (`self.glos()` w metodzie ojca wywoła `glos` syna, jeśli obiekt jest synem). `super().metoda()` pozwala sięgnąć do wersji ojca.

```python
class Zwierze:
    def __init__(self, imie): self.imie = imie
    def glos(self): return "..."
    def przedstaw(self): return self.imie + ": " + self.glos()
class Pies(Zwierze):
    def glos(self): return "hau"            # nadpisanie
print(Zwierze("Kot").przedstaw(), "|", Pies("Reks").przedstaw())
```

Wynik: `Kot: ... | Reks: hau`.

## 6.3. Listy w Pythonie

> **Definicja.** **Lista** (ang. *list*) w Pythonie to ciąg elementów w nawiasach kwadratowych, `L = [2, 3, 5, 7]`. Elementy numerujemy **od 0**: `L[0]` to 2, `L[3]` to 7. `L[-1]` to ostatni element. `len(L)` to długość (liczba elementów).

Przykład z wykładu (W6, slajdy 68–71):

```python
L= [2, 3, 5, 7]
L[1]= 9                      # L = [2, 9, 5, 7]
Midl= (L[1]+L[3])//2         # (9+7)//2 = 8   (// = dzielenie całkowite)
print("Middle=", Midl)       # Middle= 8
```

Sumowanie na trzy sposoby (wszystkie dają 17): `for i in range(4): sum += L[i]`, `for i in range(len(L)): ...`, `for el in L: sum += el`. Operator `in`: `5 in L` → `True`, `4 in L` → `False`.

**Listy dynamiczne** (zmieniają długość):

| operacja | działanie | przykład (start `L=[10,20,30]`) |
|---|---|---|
| `L.append(e)` | dopisz `e` na koniec | `[10,20,30,e]` |
| `L.insert(i, e)` | wstaw `e` **przed** pozycją `i` (`i` ≥ `len(L)` → na koniec) | `L.insert(0,5)` → `[5,10,20,30]` |
| `L.pop(i)` | usuń element nr `i` i **zwróć** go | `L.pop(0)` zwraca 10, `L=[20,30]` |
| `L.pop()` | usuń i zwróć **ostatni** | zwraca 30 |
| `[]` | pusta lista | |

`L.append(e)` to to samo co `L.insert(len(L), e)`.

### Kolejki z listy

- **Kolejka FIFO** (ang. *First In First Out*, „kto pierwszy przyszedł…”): wstawianie `append(e)`, zabieranie `pop(0)`.
- **Kolejka LIFO** (ang. *Last In First Out* = stos): wstawianie `insert(0, e)`, zabieranie `pop(0)`.
- **Kolejka priorytetowa** (ang. *priority queue*): `insert(e)` oraz `takeMax()` — zabiera zawsze **największy** element (najwyższy priorytet), niezależnie od kolejności wstawiania. Realizuje się ją kopcem (§6.5).

### Aliasy: `b = a` to NIE kopia

> **Uwaga!** Zmienna w Pythonie przechowuje **odwołanie** do listy (coś jak wskaźnik w C). `b = a` nie kopiuje listy — obie nazwy wskazują **tę samą** listę (b jest **aliasem** a). Kopię robi `a[:]`, `list(a)` lub `a.copy()`.

```python
a = [1, 2]
b = a           # alias
c = a[:]        # kopia
b.append(3)
c.append(4)
print(a, b, c)  # [1, 2, 3] [1, 2, 3] [1, 2, 4]
```

To samo dotyczy obiektów i przekazywania do funkcji: funkcja dostaje odwołanie, więc `k.metoda()` / `L.append()` wewnątrz funkcji zmienia obiekt na zewnątrz, ale **przypisanie** `k = nowy` wewnątrz funkcji zmienia tylko lokalną nazwę.

**Lista list** (tablica dwuwymiarowa): `T[i][j]` to element w wierszu `i`, kolumnie `j`. Bezpiecznie tworzy się ją `[[0]*3 for i in range(3)]`. Zapis `[[0]*3]*3` tworzy **trzy odwołania do tego samego wiersza** — zmiana `T[0][1]` zmienia wszystkie wiersze (pułapka!).

## 6.4. Listy w C (lista wskaźnikowa)

W C lista „rosnąca” to **lista jednokierunkowa**: każdy element to rekord z wartością `val` i wskaźnikiem `nxt` na następny (rekordy, `typedef`, `malloc`/`free` i `->` — rozdział 05). Wykład (W6, slajdy 80–87) używa elementu-strażnika `head`, który sam nie przechowuje danych; lista kończy się wskaźnikiem `NULL`.

```c
typedef struct Ele item;
struct Ele {int   val;
            item *nxt;  };
#define itemSize sizeof(item)
item head= {0, NULL};

void insert(int indx, int v){              /* jak L.insert(indx, v) */
    item *elemAdr, *ptr, *tmp;
    elemAdr= malloc(itemSize);             /* nowy element */
    elemAdr->val= v;
    ptr= &head;
    while(indx > 0 && (*ptr).nxt != NULL){ /* idź indx kroków (albo do końca) */
        ptr= (*ptr).nxt;
        indx-= 1; }
    tmp= (*ptr).nxt;                       /* wepnij nowy element za ptr */
    (*ptr).nxt= elemAdr;
    (*elemAdr).nxt= tmp;
    return; }
```

Wstawienie = przepięcie dwóch wskaźników: nowy element wskazuje na następnika `ptr`, a `ptr` wskazuje na nowy element. `pop(indx)` działa odwrotnie: znajduje element, „przepina” poprzednika na jego następnika (`prev->nxt = elemAdr->nxt`), zwalnia pamięć `free` i zwraca wartość. Przykład: `insert(0,7); insert(0,5); insert(5,3); insert(1,9);` daje listę `[5, 9, 7, 3]` (indeks 5 jest za końcem, więc 3 trafia na koniec) — sprawdzone gcc.

## 6.5. Kopiec (sterta, ang. *heap*)

### Drzewa — słowniczek

Kilka pojęć z wykładu (W6, slajdy 97–111):

- **drzewo** (ang. *tree*): graf, w którym między dowolnymi dwoma wierzchołkami jest **dokładnie jedna ścieżka**;
- **korzeń** (ang. *root*) — wierzchołek na samej górze; **liść** (ang. *leaf*) — wierzchołek bez dzieci; **ojciec** (ang. *father*) i **synowie/dzieci** (ang. *children*);
- **wysokość drzewa** — długość (liczba krawędzi) najdłuższej ścieżki od korzenia do liścia;
- **drzewo binarne** — każdy ojciec ma najwyżej 2 synów; **zrównoważone** — poziomy wypełnione do końca, tylko ostatni (wypełniany od lewej) może być niepełny.

### Max-kopiec

> **Definicja.** **Max-kopiec** (ang. *max-heap*) to zrównoważone drzewo binarne, w którym **wartość(ojciec) ≥ wartość(syn)** dla każdej krawędzi. Zatem **największy element jest w korzeniu**. Nic nie mówi się o kolejności między braćmi (lewy może być mniejszy lub większy od prawego).

> **Intuicja.** Hierarchia w firmie: każdy szef „waży” co najmniej tyle, co jego podwładni. Prezes (korzeń) waży najwięcej. Ale dwóch kierowników obok siebie może być w dowolnej kolejności.

### Kopiec w tablicy (bez wskaźników)

Drzewo zapisujemy w tablicy `V[1..Last]` **poziomami, od lewej do prawej** (`V[0]` nieużywane; `Last` = liczba elementów). Wtedy:

> **Wzór.** ojciec elementu `x` to `x // 2` (Python; w C `x/2` na liczbach całkowitych), synowie elementu `x` to `2x` i `2x+1`.

Np. ojciec(6) = ojciec(7) = 3, ojciec(10) = ojciec(11) = 5.

![Max-kopiec z wykładu jako drzewo i tablica](img/06-kopiec-slajd.png)

Kopiec z wykładu: `V = [300, 250, 90, 160, 120, 40, 60, 130, 18, 22, 70]` (indeksy 1..11). Sprawdź: ojcem `V[8]=130` jest `V[4]=160` ≥ 130. Liście to indeksy `Last//2 + 1 … Last` = 6..11.

### Wstawianie `Insert(e)` — przesiewanie w górę

1. Dopisz `e` na **koniec** tablicy (`V[++Last] = e`; w Pythonie `H.append(e)`) — w drzewie to nowy liść na najniższym poziomie, najbardziej na prawo.
2. Porównaj go z **ojcem** (indeks `son//2`). Jeśli jest **większy** — zamień ich miejscami i kontynuuj wyżej z tego nowego miejsca.
3. Zatrzymaj się, gdy nowy element jest **≤ ojca** albo dotarł do korzenia (indeks 1).

Przykład z wykładu: `Insert(150)`.

![Insert(150): dopisanie na koniec](img/06-insert150-a.png)

| krok | `son` | `dad = son//2` | porównanie | akcja |
|---|---|---|---|---|
| 1 | 12 | 6 | `V[12]=150 > V[6]=40` | zamiana |
| 2 | 6 | 3 | `V[6]=150 > V[3]=90` | zamiana |
| 3 | 3 | 1 | `V[3]=150 ≤ V[1]=300` | stop |

![Insert(150): wynik](img/06-insert150-b.png)

Po: `V = [300, 250, 150, 160, 120, 90, 60, 130, 18, 22, 70, 40]` — **3 porównania, 2 zamiany** (sprawdzone `_work/check/06/heap.py`).

### Usuwanie maksimum `TakeMax()` — przesiewanie w dół

1. Zapamiętaj korzeń `V[1]` (to wynik — maksimum).
2. **Ostatni** element `V[Last]` przenieś do korzenia, `Last -= 1`.
3. Porównaj go z **większym z synów** (`2x` i `2x+1`, o ile istnieją). Jeśli syn jest większy — zamień i kontynuuj w dół z nowego miejsca.
4. Stop, gdy element ≥ obu synów albo jest liściem.

Na kopcu po `Insert(150)`: zwracamy 300, ostatni element 40 idzie do korzenia i schodzi: zamiana z 250 (`V[2]`), potem z 160 (`V[4]`), potem z 130 (`V[8]`) → `V = [250, 160, 150, 130, 120, 90, 60, 40, 18, 22, 70]` (tak samo jak na slajdzie 126).

![TakeMax](img/06-takemax.png)

> **Uwaga!** W dół zamieniamy zawsze z **większym** synem — gdybyśmy zamienili z mniejszym, ten mniejszy stałby się ojcem większego i warunek kopca by się zepsuł.

Każda operacja robi najwyżej tyle zamian, ile wynosi wysokość drzewa, czyli $O(\log n)$ — szczegóły w rozdziale 07, §7.5.

### Kopiec w Pythonie (z egzaminu)

Tak wygląda `insert` w stylu egzaminu (tablica `H`, `H[0]` nieużywane):

```python
H= [0]       # H jak Heap
Count= 0
def insert(e):
    global Count          # global: zmieniamy zmienną Count spoza funkcji
    H.append(e)           # 1. dopisz na koniec
    son= len(H) - 1       # indeks nowego elementu (= Last)
    while son >= 2:       # dopóki nie jesteśmy w korzeniu (indeks 1)
       Count+= 1          # licznik: OBRÓT pętli = jedno porównanie
       dad= son//2
       if H[son] <= H[dad]:
          break           # 3. nie większy od ojca → koniec
       tmp= H[son]        # 2. zamiana z ojcem
       H[son]= H[dad]
       H[dad]= tmp
       son= dad
```

> **Zapamiętaj.** `Count += 1` stoi **przed** `if ... break`, więc liczy **porównania** (obroty pętli, także ten ostatni, zakończony `break`). Gdyby stał **po** `if ... break` (np. tuż przed `tmp=`), liczyłby tylko **zamiany**.

### Budowa kopca z ciągu — przykład

Wstawiamy kolejno `3 1 4 1 5 9 2 6` (sprawdzone `_work/check/06/trening/trace.py`):

| wstawiamy | porównania (ojciec) | zamiany | `H[1..]` po |
|---|---|---|---|
| 3 | — (korzeń) | 0 | `[3]` |
| 1 | 1≤3 stop | 0 | `[3, 1]` |
| 4 | 4>3 zam. | 1 | `[4, 1, 3]` |
| 1 | 1≤1 stop | 0 | `[4, 1, 3, 1]` |
| 5 | 5>1 zam., 5>4 zam. | 2 | `[5, 4, 3, 1, 1]` |
| 9 | 9>3 zam., 9>5 zam. | 2 | `[9, 4, 5, 1, 1, 3]` |
| 2 | 2≤5 stop | 0 | `[9, 4, 5, 1, 1, 3, 2]` |
| 6 | 6>1 zam., 6>4 zam., 6≤9 stop | 2 | `[9, 6, 5, 4, 1, 3, 2, 1]` |

Porównań (`Count`): 0+1+1+1+2+2+1+3 = **11**, zamian: **7**.

## 6.6. Przepisy

### Przepis A: ręczne wstawianie do kopca

1. Narysuj tablicę z indeksami od 1 (i — pomocniczo — drzewo: poziom 1 = `[1]`, poziom 2 = `[2] [3]`, poziom 3 = `[4]…[7]`, poziom 4 = `[8]…[15]`).
2. Dopisz nowy element na pierwszą wolną pozycję `Last+1`.
3. Ojciec = indeks `// 2`. Porównaj. Większy od ojca → zamień, przejdź na indeks ojca, powtórz. Nie większy (**≤**, także **równy**!) → stop.
4. Dojście do indeksu 1 kończy pętlę bez porównania (warunek `son >= 2` fałszywy).
5. Przy każdym wstawieniu zapisz liczbę porównań i zamian — o nie pytają zadania.

### Przepis B: ile wynosi `Count` (licznik w pętli `insert`)

1. Ustal, **co liczy** licznik: jeśli `Count += 1` jest przed `if ... break` → liczy porównania; jeśli za nim → zamiany.
2. Pierwszy element (do pustego kopca) — pętla się nie wykona: **0**.
3. Każdy kolejny element: porównania = liczba zamian + 1 (to ostatnie, z `break`), **chyba że** element doszedł aż do korzenia — wtedy porównania = liczba zamian (pętla skończyła się warunkiem `son >= 2`, nie `break`).
4. Skróty dla całych ciągów długości $n$:
   - **nierosnący** (malejący, także z powtórzeniami): nikt się nie zamienia, każdy element od 2. daje 1 porównanie → `Count` = $n-1$ (porównania), 0 zamian;
   - **wszystkie równe**: jak wyżej ($\le$ kończy pętlę) → $n-1$;
   - **ściśle rosnący**: każdy nowy jest maksimum i wędruje do korzenia → element nr $i$ robi $\lfloor\log_2 i\rfloor$ porównań i tyle samo zamian. Suma dla $n=16$: $0+1+1+2\cdot4+3\cdot8+4 = 38$; dla $n=7$: 10; dla $n=31$: 98;
   - **mieszany**: tabelka jak w §6.5.
5. Uważaj na **równe** wartości: `<=` zatrzymuje, więc równy ojcu element się nie zamienia.

### Przepis C: `TakeMax`

1. Wynik = `V[1]`. 2. `V[1] = V[Last]`, `Last -= 1`. 3. Porównuj z **większym** synem (`2x`, `2x+1` ≤ `Last`), zamieniaj, dopóki syn większy.

## 6.7. Zadania z dawnych testów

### Egzamin 2024-02-07, zad. 6 (10 pkt)

> Na wejście poniższego programu podano 16 pierwszych liczb Fibonacciego w kolejności od największej do najmniejszej. Jaki będzie wynik działania tego programu?

```python
import sys
H= [0]       # H jak Heap
Count= 0
def insert(e):
    global Count
    H.append(e)
    son= len(H) - 1
    while son >= 2:
       Count+= 1
       dad= son//2
       if H[son] <= H[dad]:
          break
       tmp= H[son]
       H[son]= H[dad]
       H[dad]= tmp
       son= dad
for line in sys.stdin:
    for x in line.split():
        insert(int(x))
print(Count)
```

**Rozwiązanie.**

1. Co robi program: czyta liczby z wejścia (`for line in sys.stdin` — każda linia, `line.split()` — dzieli na słowa, `int(x)` — zamienia na liczbę) i każdą wstawia do max-kopca `H`. Na końcu wypisuje `Count`.
2. Co liczy `Count`: zwiększa się na początku każdego obrotu pętli `while`, **przed** `break` → liczy porównania z ojcem.
3. Wejście: `987 610 377 233 144 89 55 34 21 13 8 5 3 2 1 1` (16 liczb, malejąco; dwie jedynki są równe — to nie szkodzi).
4. Pierwsza liczba (987): `son = 1`, warunek `son >= 2` fałszywy → 0 obrotów.
5. Każda następna liczba jest **≤** od wszystkich już wstawionych, więc także od swojego ojca. Pętla robi jeden obrót: `Count += 1`, porównanie `H[son] <= H[dad]` prawdziwe → `break`. (Ostatnia 1 ma ojca `H[8] = 34`; równość 1 = 1 też dałaby `break`.)
6. Razem: 15 liczb × 1 = **15**.

![Kopiec po wstawieniu](img/06-egz-fib.png)

**Odpowiedź: 15** (zgodna z oficjalną; sprawdzone `_work/check/06/egz2024_z6.py` dla obu wersji ciągu: od 987 do 1 i od 610 do 0 — w obu wypadkach 15).

> **Na teście.** Prowadzący w uzasadnieniu zauważa, że skoro warunek `H[son] <= H[dad]` jest zawsze spełniony, `insert` „upraszcza się” do `if len(H) >= 3: Count += 1`. Szukaj takich skrótów: przy ciągu malejącym kopiec się nie „naprawia”.

Dla porównania: gdyby te same liczby podać **rosnąco**, `Count` wyniósłby **38** (każda nowa liczba wędruje do korzenia; jedynie druga jedynka zatrzymuje się po 1 porównaniu, bo 1 ≤ 1) — zob. trening T2.

### Test 2024-12-19, zad. 5 — funkcja `Min` na max-kopcu

> Sterta typu max-heap jest zaimplementowana za pomocą tablicy `v`, a zmienna `Last` wskazuje ostatni element. Funkcja w C znajduje minimalny element:

```c
int Min(int v[], int Last){
    int i, min, Left= 1;
    while (Left*2 <= Last) Left*= 2;
    /* Left= lewy liść */
    min= v[Left];
    for (i= Left; i<= Last; i+= 1){
        if (v[i] < min)
           min= v[i];}
    return min;}
```

Pytanie dotyczyło **złożoności** (odpowiedź: $O(\text{Last})$ — pełne uzasadnienie w rozdziale 07). Tu zobaczmy, **jak działa**:

1. Minimum max-kopca jest zawsze w **liściu** (gdyby było ojcem, jego syn byłby od niego ≤, więc też minimalny… a w końcu dochodzimy do liścia).
2. Pętla `while` mnoży `Left` przez 2, póki `Left*2 <= Last`: idzie po lewych synach (1, 2, 4, 8, …) aż do **najbardziej lewego wierzchołka ostatniego poziomu**.
3. `for` przegląda `v[Left..Last]` i szuka minimum.

Na kopcu z wykładu (`Last = 11`): `Left`: 1 → 2 → 4 → 8 (16 > 11 stop). Przegląda `v[8..11] = 130, 18, 22, 70` → `Min = 18` (sprawdzone `trening/kopiec.py`). Uwaga: funkcja przegląda tylko **ostatni poziom** — liście z przedostatniego poziomu (tu `v[6]=40`, `v[7]=60`) pomija. Tu to nie szkodzi, bo 18 < 40, ale ogólnie poprawne minimum może leżeć na przedostatnim poziomie (np. kopiec `[10, 9, 1, 8]`: `Left = 4`, funkcja zwróci 8, a minimum to 1). Na teście pytano jednak tylko o złożoność: `for` wykonuje się do około `Last/2` razy → $O(\text{Last})$.

## 6.8. Typowe błędy i pułapki

- **Indeksy kopca od 1**, nie od 0 (`H[0]` to atrapa). Ojciec = `son // 2` — dzielenie **całkowite**.
- **Równy ojcu nie wędruje w górę**: warunek to `<=` → `break`.
- `Count += 1` **przed** `break` liczy też ostatnie, „nieudane” porównanie; element, który doszedł do korzenia, nie ma tego ostatniego porównania.
- Pierwszy element nie daje porównań (`son = 1`).
- `TakeMax`: zamiana z **większym** synem; do korzenia idzie **ostatni** element, nie większy syn.
- Kopiec **nie jest posortowaną tablicą**: `[9, 6, 5, 4, 1, 3, 2, 1]` to poprawny kopiec.
- `b = a` → alias, nie kopia; `[[0]*3]*3` → trzy razy ten sam wiersz.
- `self.n += 1` przy polu klasy tworzy pole obiektu; `self.L.append(x)` przy liście-polu klasy zmienia listę wspólną.
- Zapomniane `super().__init__()` w podklasie → brak pól ojca.
- `insert(i, e)` wstawia **przed** pozycją `i`; `pop()` bez argumentu zabiera **ostatni**, `pop(0)` — pierwszy.
- Stos z wykładu zapełnia tablicę **od końca** (`S[--Top] = e`), a `pop` zwraca elementy w odwrotnej kolejności.

## 6.9. Ściąga

| pojęcie | zapis / reguła |
|---|---|
| klasa w Pythonie | `class K:` … `def __init__(self, ...)`; obiekt `o = K(...)`; `o.metoda()` = `K.metoda(o)` |
| pole obiektu / klasy | `self.x = ...` / `x = ...` w ciele klasy (wspólne), `K.x` |
| dziedziczenie | `class Syn(Ojciec):`, `super().__init__()`, metoda o tej samej nazwie = nadpisanie |
| C++ | `public`/`private`/`protected`; konstruktor `K(...)`, destruktor `~K()`; `p->f()` ≡ `(*p).f()` |
| lista | `L[0]` pierwszy, `L[-1]` ostatni, `len(L)`, `append`, `insert(i,e)`, `pop(i)`, `pop()` |
| FIFO / LIFO | `append` + `pop(0)` / `insert(0,e)` + `pop(0)` |
| alias / kopia | `b = a` / `b = a[:]` |
| kopiec max | ojciec ≥ syn, max w `V[1]`; ojciec(x) = `x//2`, synowie `2x`, `2x+1`; liście `Last//2+1 … Last` |
| `Insert` | na koniec, w górę: zamieniaj, póki **większy** od ojca |
| `TakeMax` | wynik `V[1]`; ostatni do korzenia; w dół z **większym** synem |
| `Count` (przed `break`) | malejący / równe: $n-1$; ściśle rosnący: $\sum_{i=2}^{n}\lfloor\log_2 i\rfloor$ (16 → 38) |
| złożoność | `Insert`, `TakeMax` $O(\log n)$ → rozdział 07 |

## 6.10. Trening

Skrypty sprawdzające: `_work/check/06/trening/kopiec.py` (kopiec, `Count`, `TakeMax`, `Min`), `trace.py` (śledzenie wstawień), `klasy.py` (klasy i listy), `clist_t.c` (lista w C), `../winstack.py`. We wszystkich zadaniach z kopcem obowiązuje funkcja `insert` z egzaminu (§6.5): `H[0]` nieużywane, `Count += 1` przed `break`.

### Rozgrzewka

**R1.** Kopiec jest w tablicy `V[1..Last]`. Jaki indeks ma ojciec elementu `V[11]`? Jakie indeksy mają synowie `V[5]`?

<details><summary>Rozwiązanie</summary>

Ojciec: `11 // 2 = 5`. Synowie `V[5]`: `2·5 = 10` i `2·5+1 = 11`. (Zgadza się: 11 jest synem 5, a 5 ojcem 11.)

**Odp.: ojciec 5; synowie 10 i 11.**
</details>

**R2.** Max-kopiec `H[1..] = [9, 7, 8, 3, 6]`. Wstawiamy 5. Ile porównań, ile zamian, jaka tablica po?

<details><summary>Rozwiązanie</summary>

5 ląduje w `H[6]`. Ojciec `6//2 = 3`, `H[3] = 8`. 5 ≤ 8 → `break`. 1 porównanie, 0 zamian.

**Odp.: `[9, 7, 8, 3, 6, 5]`, 1 porównanie, 0 zamian.**
</details>

**R3.** Czy tablica `[50, 30, 40, 35, 10, 20]` (indeksy od 1) jest max-kopcem?

<details><summary>Rozwiązanie</summary>

Sprawdzamy każdego syna z ojcem `i//2`: `V[2]=30 ≤ 50`, `V[3]=40 ≤ 50`, `V[4]=35` ma ojca `V[2]=30` — **35 > 30**. Warunek złamany.

**Odp.: nie (para `V[4]=35`, `V[2]=30`).**
</details>

**R4.** Co wypisze?

```python
L=[4,8,15]; L.append(16); L.insert(0,1); x=L.pop(); print(L, x)
```

<details><summary>Rozwiązanie</summary>

`append(16)` → `[4,8,15,16]`; `insert(0,1)` → `[1,4,8,15,16]`; `pop()` zabiera ostatni: `x=16`, `L=[1,4,8,15]`.

**Odp.: `[1, 4, 8, 15] 16`**
</details>

**R5.** Co wypisze?

```python
class Licznik:
    def __init__(self, start):
        self.n = start
    def krok(self):
        self.n += 2
        return self.n
a = Licznik(5)
b = Licznik(10)
a.krok(); a.krok(); b.krok()
print(a.n, b.n)
```

<details><summary>Rozwiązanie</summary>

Każdy obiekt ma własne `n`. `a.n`: 5 → 7 → 9. `b.n`: 10 → 12.

**Odp.: `9 12`**
</details>

**R6.** Co wypisze?

```python
Q=[]
for e in [10,20,30]: Q.append(e)
x=Q.pop(0); Q.append(40); y=Q.pop(0)
S=[]
for e in [10,20,30]: S.insert(0,e)
z=S.pop(0)
print(x, y, Q, z, S)
```

<details><summary>Rozwiązanie</summary>

FIFO: `Q=[10,20,30]`; `x=10`, `Q=[20,30]`; `Q=[20,30,40]`; `y=20`, `Q=[30,40]`.
LIFO: `S` po wstawieniach na początek: `[30,20,10]`; `z=30`, `S=[20,10]`.

**Odp.: `10 20 [30, 40] 30 [20, 10]`**
</details>

### Poziom testu

**T1.** Na wejście programu z Egzaminu 2024 (zad. 6) podano liczby `1 2 3 … 16` (rosnąco). Jaki będzie wynik?

<details><summary>Rozwiązanie</summary>

Każda nowa liczba jest większa od wszystkich w kopcu, więc wędruje aż do korzenia. Element wstawiany jako `i`-ty startuje z indeksu `i` i robi tyle zamian (i porównań — ostatnie porównanie nie występuje, bo pętla kończy się na `son = 1`), ile razy można podzielić `i` przez 2, zanim dojdzie do 1: $\lfloor\log_2 i\rfloor$.

| `i` | 1 | 2–3 | 4–7 | 8–15 | 16 |
|---|---|---|---|---|---|
| porównań każdy | 0 | 1 | 2 | 3 | 4 |
| razem | 0 | 2 | 8 | 24 | 4 |

Suma: 2 + 8 + 24 + 4 = **38**.

**Odp.: 38**
</details>

**T2.** To samo, ale wejście to 16 pierwszych liczb Fibonacciego **rosnąco**: `1 1 2 3 5 8 … 987`. Wynik? Ile byłoby zamian?

<details><summary>Rozwiązanie</summary>

Jak w T1, z jednym wyjątkiem: druga jedynka (`i = 2`) jest **równa** ojcu: 1 porównanie, `1 <= 1` → `break`, 0 zamian. Ale porównań nadal 1 — tyle samo, co w T1. Każda dalsza liczba (2, 3, 5, …) jest ściśle większa od wszystkich poprzednich → do korzenia.

`Count` = 38, zamian = 38 − 1 = 37.

**Odp.: 38 (zamian 37).**
</details>

**T3.** Wejście: dziesięć razy liczba 5. Wynik?

<details><summary>Rozwiązanie</summary>

Pierwsza 5: 0 porównań. Każda następna: ojciec też 5, `5 <= 5` → `break` po 1 porównaniu. 9 × 1.

**Odp.: 9**
</details>

**T4.** Wejście: `3 1 4 1 5 9 2 6`. Wynik?

<details><summary>Rozwiązanie</summary>

Tabelka z §6.5: porównania 0, 1, 1, 1, 2, 2, 1, 3. Np. przy 6: ląduje w `H[8]`, ojciec `H[4]=1` → zamiana; `H[4]` ojciec `H[2]=4` → zamiana; `H[2]` ojciec `H[1]=9`, 6 ≤ 9 → break (3 porównania).

**Odp.: 11**
</details>

**T5.** Jaki stan tablicy `H[1..7]` po wstawieniu `1 2 3 4 5 6 7`? Ile wynosi `Count`?

<details><summary>Rozwiązanie</summary>

| wstawiamy | po |
|---|---|
| 1 | `[1]` |
| 2 | 2>1 zam. → `[2, 1]` |
| 3 | 3>2 zam. → `[3, 1, 2]` |
| 4 | `H[4]`: 4>1 zam., 4>3 zam. → `[4, 3, 2, 1]` |
| 5 | `H[5]`: 5>3 zam., 5>4 zam. → `[5, 4, 2, 1, 3]` |
| 6 | `H[6]`: 6>2 zam., 6>5 zam. → `[6, 4, 5, 1, 3, 2]` |
| 7 | `H[7]`: 7>5 zam., 7>6 zam. → `[7, 4, 6, 1, 3, 2, 5]` |

`Count` = 0+1+1+2+2+2+2 = 10.

![Kopiec po 1..7](img/06-rosnaco7.png)

**Odp.: `[7, 4, 6, 1, 3, 2, 5]`, Count = 10.**
</details>

**T6.** Wstawiamy `5 3 8 1 9 2`. Jaka jest tablica? `Count`? Ile zamian?

<details><summary>Rozwiązanie</summary>

| wstawiamy | porównania | po |
|---|---|---|
| 5 | 0 | `[5]` |
| 3 | 3≤5 (1) | `[5, 3]` |
| 8 | 8>5 zam. (1) | `[8, 3, 5]` |
| 1 | 1≤3 (1) | `[8, 3, 5, 1]` |
| 9 | `H[5]`: 9>3 zam., 9>8 zam. (2) | `[9, 8, 5, 1, 3]` |
| 2 | `H[6]`: 2≤5 (1) | `[9, 8, 5, 1, 3, 2]` |

**Odp.: `[9, 8, 5, 1, 3, 2]`, Count = 6, zamiany = 3.**
</details>

**T7.** Na kopcu z wykładu `[300, 250, 90, 160, 120, 40, 60, 130, 18, 22, 70]` wykonujemy dwa razy `TakeMax()`. Co zwracają i jaka jest tablica na końcu?

<details><summary>Rozwiązanie</summary>

1. `TakeMax` → 300. Ostatni (70) do korzenia: `[70, 250, 90, 160, 120, 40, 60, 130, 18, 22]`. Synowie 250, 90 → większy 250 > 70, zamiana. W `V[2]`: synowie `V[4]=160`, `V[5]=120` → 160 > 70, zamiana. W `V[4]`: synowie `V[8]=130`, `V[9]=18` → 130 > 70, zamiana. `V[8]` liść. → `[250, 160, 90, 130, 120, 40, 60, 70, 18, 22]`.
2. `TakeMax` → 250. Ostatni (22) do korzenia; większy syn 160 → zamiana; w `V[2]` synowie 130, 120 → 130, zamiana; w `V[4]` synowie `V[8]=70`, `V[9]=18` → 70, zamiana. → `[160, 130, 90, 70, 120, 40, 60, 22, 18]`.

**Odp.: 300, 250; `[160, 130, 90, 70, 120, 40, 60, 22, 18]`.**
</details>

**T8.** W programie z egzaminu przenosimy `Count+= 1` tak, by stał **po** `if ... break` (tuż przed `tmp= H[son]`). Wejście `3 1 4 1 5 9 2 6`. Wynik?

<details><summary>Rozwiązanie</summary>

Teraz `Count` liczy **zamiany** (obrót zakończony `break` nie dolicza się). Z tabelki w §6.5 kolumna „zamiany”: 0+0+1+0+2+2+0+2 = 7. Porównań było 11 (T4) — różnica 4 to cztery wstawienia zakończone `break` (1, 1, 2 i 6); 4, 5 i 9 doszły do korzenia bez `break`, a pierwsza 3 nie weszła do pętli.

**Odp.: 7**
</details>

**T9.** Co wypisze?

```python
class A:
    n = 0
    def __init__(self, x):
        self.x = x
        A.n += 1
a = A(1)
b = A(2)
b.x = 5
c = A(b.x + a.x)
print(A.n, a.x, b.x, c.x)
```

<details><summary>Rozwiązanie</summary>

Trzy obiekty → `A.n = 3` (pole klasy, zwiększane przez `A.n`). `a.x=1`, `b.x` nadpisane na 5, `c.x = 5+1 = 6`.

**Odp.: `3 1 5 6`**
</details>

**T10.** Co wypisze?

```python
class Zwierze:
    def __init__(self, imie):
        self.imie = imie
    def glos(self):
        return "..."
    def przedstaw(self):
        return self.imie + ": " + self.glos()
class Pies(Zwierze):
    def glos(self):
        return "hau"
class Szczeniak(Pies):
    def __init__(self, imie):
        super().__init__(imie + " junior")
    def glos(self):
        return super().glos() + "!"
for z in [Zwierze("Kot"), Pies("Reks"), Szczeniak("Reks")]:
    print(z.przedstaw())
```

<details><summary>Rozwiązanie</summary>

- `Zwierze("Kot")`: `glos` ojca → `Kot: ...`
- `Pies("Reks")`: konstruktor odziedziczony; `przedstaw` (z `Zwierze`) wywołuje `self.glos()` — a `self` to pies, więc **nadpisane** `glos` → `Reks: hau`
- `Szczeniak("Reks")`: własny konstruktor przekazuje ojcu `"Reks junior"`; `glos` = `super().glos()` (czyli `Pies.glos` = `"hau"`) + `"!"` → `Reks junior: hau!`

**Odp.:**
```text
Kot: ...
Reks: hau
Reks junior: hau!
```
</details>

**T11.** Co wypisze?

```python
a = [1, 2]
b = a
c = a[:]
b.append(3)
c.append(4)
a[0] = 9
print(a, b, c)
```

<details><summary>Rozwiązanie</summary>

`a` i `b` to ta sama lista: po `b.append(3)` i `a[0]=9` → `[9, 2, 3]`. `c` to kopia zrobiona przed zmianami: `[1, 2]` + 4.

**Odp.: `[9, 2, 3] [9, 2, 3] [1, 2, 4]`**
</details>

**T12.** Co wypisze?

```python
T = [[0]*3]*3
T[0][1] = 5
U = [[0]*3 for i in range(3)]
U[0][1] = 5
print(T)
print(U)
```

<details><summary>Rozwiązanie</summary>

`[[0]*3]*3` to trzy odwołania do **jednego** wiersza → zmiana widoczna „we wszystkich”. W `U` każdy wiersz jest osobną listą.

**Odp.:**
```text
[[0, 5, 0], [0, 5, 0], [0, 5, 0]]
[[0, 5, 0], [0, 0, 0], [0, 0, 0]]
```
</details>

**T13.** Program `WindowStack` z §6.2 dostaje wejście `1 2 3 4`. Co wypisze?

<details><summary>Rozwiązanie</summary>

`Push` kładzie elementy od końca tablicy: `S[99]=1, S[98]=2, S[97]=3, S[96]=4`, `Top = 96`. `Start`: `Window = 96`. `LookUp` → `S[96] = 4`, `Window = 97`; `LookUp` → 3. Stos nienaruszony, więc `Pop` zdejmuje 4, 3, 2, 1.

**Odp.:**
```text
4
3
4  3  2  1
```
</details>

**T14.** Które wejście da w programie z egzaminu wynik `3`? a) `4 3 2 1`, b) `1 2 3 4`, c) `2 1 4 3`, d) `1 3 2 4`.

<details><summary>Rozwiązanie</summary>

- a) malejący: 0+1+1+1 = **3**.
- b) rosnący: 0+1+1+2 = 4.
- c) 2; 1≤2 (1); 4>2 zam. do korzenia (1); 3 w `H[4]`, ojciec 1 → zam., ojciec 4 → stop (2) → 4.
- d) 1; 3>1 zam. (1); 2≤3 (1); 4 w `H[4]`: >1 zam., >3 zam. (2) → 4.

**Odp.: a)**
</details>

**T15.** Co wypisze?

```python
class Konto:
    def __init__(self, saldo):
        self.saldo = saldo
    def wplac(self, x):
        self.saldo += x
def zmien(k):
    k.wplac(100)
    k = Konto(0)
    k.wplac(5)
k1 = Konto(50)
k2 = k1
zmien(k2)
k2.wplac(1)
print(k1.saldo, k2.saldo)
```

<details><summary>Rozwiązanie</summary>

`k2` to alias `k1` (jeden obiekt). W `zmien` parametr `k` wskazuje ten sam obiekt: `wplac(100)` → 150. Potem `k = Konto(0)` zmienia tylko lokalną nazwę `k` — wpłata 5 idzie na nowe, zaraz zapomniane konto. Na zewnątrz `k2.wplac(1)` → 151; `k1` i `k2` to wciąż ten sam obiekt.

**Odp.: `151 151`**
</details>

**T16.** Funkcja `insert` z wykładu (lista w C, §6.4) zostaje wywołana: `insert(0, 7); insert(0, 5); insert(5, 3); insert(1, 9);`. Jaka jest lista (od `head.nxt`)?

<details><summary>Rozwiązanie</summary>

- `insert(0,7)`: `ptr=&head`, pętla nie rusza → `[7]`.
- `insert(0,5)`: wpięte za `head` → `[5, 7]`.
- `insert(5,3)`: pętla idzie, dopóki `indx>0` **i** jest następnik: head → 5 → 7 (`indx` 5→4→3), 7 nie ma następnika → stop, wpinamy za 7 → `[5, 7, 3]`.
- `insert(1,9)`: jeden krok (head → 5), wpinamy za 5 → `[5, 9, 7, 3]`.

**Odp.: `[5, 9, 7, 3]`** (sprawdzone gcc).
</details>

### Trudniejsze

**H1.** Program z egzaminu, wejście `1 2 3 … 31`. Wynik?

<details><summary>Rozwiązanie</summary>

Ściśle rosnący → element `i` robi $\lfloor\log_2 i\rfloor$ porównań. Grupy: `i=2..3` (2×1), `4..7` (4×2), `8..15` (8×3), `16..31` (16×4): 2 + 8 + 24 + 64 = 98.

**Odp.: 98**
</details>

**H2.** Kolejka priorytetowa: wstawiamy `4 10 3 5 1` (`insert` z egzaminu), potem pięć razy `TakeMax()`. Jaki jest kopiec po wstawieniach, w jakiej kolejności wychodzą elementy i ile zamian wykonają łącznie wszystkie `TakeMax`?

<details><summary>Rozwiązanie</summary>

Wstawianie: 4 → `[4]`; 10>4 zam. → `[10,4]`; 3 → `[10,4,3]`; 5 w `H[4]`: 5>4 zam., 5≤10 → `[10,5,3,4]`; 1 → `[10,5,3,4,1]`.

`TakeMax`:
1. → 10; 1 do korzenia `[1,5,3,4]`; większy syn 5: zam. `[5,1,3,4]`; syn `V[4]=4`: zam. `[5,4,3,1]` (2 zamiany).
2. → 5; 1 do korzenia `[1,4,3]`; większy syn 4: zam. `[4,1,3]` (1).
3. → 4; 3 do korzenia `[3,1]`; 3 ≥ 1 stop (0).
4. → 3; `[1]` (0). 5. → 1.

Elementy wychodzą malejąco — to jest **sortowanie przez kopcowanie** (heapsort).

**Odp.: kopiec `[10, 5, 3, 4, 1]`; kolejność 10 5 4 3 1; 3 zamiany.**
</details>

**H3.** Funkcja `Min` z Testu 2024-12-19 (§6.7) dostaje kopiec z zadania T6, `[9, 8, 5, 1, 3, 2]`, `Last = 6`. Ile wynosi `Left`, ile obrotów robi pętla `for`, co zwraca funkcja?

<details><summary>Rozwiązanie</summary>

`Left`: 1 → 2 → 4 (`8 > 6` stop). Pętla `for i = 4..6`: 3 obroty, `v[4..6] = 1, 3, 2` → min 1.

**Odp.: Left = 4, 3 obroty, wynik 1.**
</details>

**H4.** Wejście programu z egzaminu: `7 7 8 8 9 9`. Wynik? Jaka tablica?

<details><summary>Rozwiązanie</summary>

| wstawiamy | porównania | po |
|---|---|---|
| 7 | 0 | `[7]` |
| 7 | 7≤7 stop (1) | `[7, 7]` |
| 8 | 8>7 zam. (1, do korzenia) | `[8, 7, 7]` |
| 8 | `H[4]`: 8>7 zam.; `H[2]`: 8≤8 stop (2) | `[8, 8, 7, 7]` |
| 9 | `H[5]`: 9>8 zam.; `H[2]`: 9>8 zam. (2) | `[9, 8, 7, 7, 8]` |
| 9 | `H[6]`: 9>7 zam.; `H[3]`: 9≤9 stop (2) | `[9, 8, 9, 7, 8, 7]` |

Count = 0+1+1+2+2+2 = 8 (zamian 5).

**Odp.: 8; `[9, 8, 9, 7, 8, 7]`.**
</details>

**H5.** Co wypisze?

```python
class K:
    L = []
    def __init__(self):
        self.M = []
    def dodaj(self, x):
        self.L.append(x)
        self.M.append(x)
p = K(); q = K()
p.dodaj(1); q.dodaj(2); p.dodaj(3)
print(p.L, q.L, p.M, q.M)
```

<details><summary>Rozwiązanie</summary>

`L` to pole **klasy** — jedna lista dla wszystkich; `self.L.append` jej nie zastępuje, tylko dopisuje. `M` to pole **obiektu** (każdy ma swoje z `__init__`). `L = [1,2,3]` (widziana przez `p` i `q`), `p.M = [1,3]`, `q.M = [2]`.

**Odp.: `[1, 2, 3] [1, 2, 3] [1, 3] [2]`**
</details>

**H6.** Co wypisze?

```python
class B:
    ile = 0
    def __init__(self):
        self.ile += 1
x=B(); y=B()
print(B.ile, x.ile, y.ile)
```

<details><summary>Rozwiązanie</summary>

`self.ile += 1` to `self.ile = self.ile + 1`: odczyt znajduje pole klasy (0), a **przypisanie** tworzy nowe pole obiektu = 1. Pole klasy zostaje 0.

**Odp.: `0 1 1`**
</details>
