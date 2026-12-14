# 5. Rekurencja, funkcje jako parametry, rekordy i pamięć

W tym rozdziale poznasz funkcje, które **wywołują same siebie** (rekurencja), funkcje **przekazywane do innych funkcji jako parametr**, a także więcej o pętlach, **rekordy** (`struct` w C, słowniki w Pythonie) i **dynamiczną alokację pamięci** (`malloc`/`free`).

Na teście prawie zawsze jest **jedno zadanie „co wypisze ten program w Pythonie?”**, w którym jest rekurencja i funkcja przekazana jako parametr (Test 2025 zad. 1, Test 2023 zad. 6, Test 2022 zad. 3). Takie zadanie rozwiązuje się mechanicznie: **podstawiasz nazwę funkcji za parametr** i liczysz wartości **tabelką od najmniejszego n w górę**. Wszystko poniżej ćwiczymy na zadaniach z testów i na 27 nowych zadaniach.

Jak działa stos przy wywołaniach (`call`/`ret`), przekazywanie przez wartość i wskaźniki w C — to jest w rozdziale 04. Tu z tego korzystamy, ale nie powtarzamy.

@[video](05-rekurencja-rekordy-pamiec.mp4)

## 5.1. Rekurencja

### Co to jest

> **Definicja.** **Rekurencja** (ang. *recursion*) — funkcja w swojej treści **wywołuje samą siebie**, ale dla „mniejszego” argumentu. Każda funkcja rekurencyjna ma:
> 1. **warunek końca** (ang. *base case*) — dla małych argumentów zwraca wynik od razu, bez wywoływania siebie;
> 2. **krok rekurencyjny** — dla większych argumentów liczy wynik z wyników dla mniejszych argumentów.

> **Intuicja.** Jak lalki matrioszki: żeby dojść do środka, otwierasz lalkę, w niej jest mniejsza lalka, w niej jeszcze mniejsza… aż trafisz na najmniejszą, której się nie da otworzyć (warunek końca). Bez warunku końca funkcja wywoływałaby się w nieskończoność (w Pythonie: błąd `RecursionError`, w asemblerze — przepełnienie stosu, bo każde `call` zajmuje 4 bajty; patrz rozdział 04).

### Silnia — przykład z wykładu

Silnia: $n! = 1 \cdot 2 \cdot \ldots \cdot n$, a $0! = 1$. Zauważ, że $n! = n \cdot (n-1)!$ — to jest gotowy przepis rekurencyjny.

```python
def fact(n):
    if n==0:
        return 1             # warunek końca
    return n*fact(n-1)       # krok rekurencyjny

print(fact(5))
```

Wynik: `120`. Jak to się liczy:

```text
fact(5) = 5 * fact(4)
              fact(4) = 4 * fact(3)
                            fact(3) = 3 * fact(2)
                                          fact(2) = 2 * fact(1)
                                                        fact(1) = 1 * fact(0)
                                                                      fact(0) = 1
```

Wywołania „schodzą w dół” aż do `fact(0)`, a potem wyniki **wracają w górę**: `fact(1)=1`, `fact(2)=2`, `fact(3)=6`, `fact(4)=24`, `fact(5)=120`.

To samo w C (słowo `int` przed nazwą = funkcja zwraca liczbę całkowitą):

```c
int fact(int n){
    if (n==0)
        return 1;
    return n*fact(n-1);}
```

### Fibonacci — dwa wywołania naraz

Na wykładzie ciąg Fibonacciego zaczyna się od **dwóch jedynek**: $F_0 = 1$, $F_1 = 1$, $F_n = F_{n-1} + F_{n-2}$ dla $n \ge 2$. Kolejne wyrazy: 1, 1, 2, 3, 5, 8, 13, 21…

```python
def F(n):
    if n < 2: return 1
    else: return F(n-1) + F(n-2)
```

> **Uwaga!** Tu `F(0) = 1` (nie 0, jak w niektórych książkach). Zawsze czytaj warunek końca w kodzie, a nie z pamięci!

Teraz funkcja wywołuje siebie **dwa razy**. Wywołania tworzą **drzewo wywołań** — każde wywołanie to węzeł, a jego „dzieci” to wywołania, które ono robi:

```text
                       F(4)
                 /            \
             F(3)               F(2)
           /      \            /    \
        F(2)      F(1)      F(1)    F(0)
       /    \
    F(1)    F(0)
```

Liście (dolne węzły) to warunki końca, każdy daje 1. `F(4)` = liczba liści = 5. Liczba **wywołań** = liczba wszystkich węzłów = 9.

![Drzewo wywołań F(4)](img/05-drzewo-fib.png)

### Tabelka zamiast drzewa — najszybsza metoda na teście

Drzewo szybko rośnie (`F(6)` to już 25 węzłów). Do policzenia **wartości** nie trzeba rysować drzewa — wystarczy tabelka **od najmniejszego n w górę**:

| n | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| F(n) | 1 | 1 | 1+1=2 | 2+1=3 | 3+2=5 | 5+3=8 | 8+5=13 |

Każdą kolejną wartość liczysz z dwóch poprzednich, które już masz w tabelce.

### Liczenie wywołań

Czasem pytają: **ile razy zostanie wywołana funkcja?** Też tabelka! Niech $W(n)$ = liczba wywołań przy obliczaniu `F(n)` (łącznie z pierwszym). Wtedy:

- dla `n < 2`: $W(n) = 1$ (tylko to jedno wywołanie);
- dla `n ≥ 2`: $W(n) = 1 + W(n-1) + W(n-2)$ (to wywołanie + wszystko, co zrobią dwa podwywołania).

| n | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| W(n) | 1 | 1 | 3 | 5 | 9 | 15 | 25 |

> **Zapamiętaj.** Liczba wywołań = 1 + suma wywołań dzieci. Wartość i liczba wywołań to **dwie różne tabelki**.

### NWD rekurencyjnie

Największy wspólny dzielnik (NWD, ang. *GCD*). Wersja z odejmowaniem (wykład) jest pętlą; wersja z resztą z dzielenia (algorytm Euklidesa) jest naturalnie rekurencyjna: $\mathrm{NWD}(a, b) = \mathrm{NWD}(b, a \bmod b)$, a $\mathrm{NWD}(a, 0) = a$.

```python
def gcd(a, b):
    if b == 0: return a
    return gcd(b, a % b)      # % to reszta z dzielenia

print(gcd(84, 36))
```

`gcd(84,36)` → `gcd(36,12)` (bo 84 % 36 = 12) → `gcd(12,0)` → `12`. Wynik: `12`, 3 wywołania.

### Kolejność wypisywania: przed czy po wywołaniu?

```python
def p(n):
    if n > 0:
        p(n-1)
        print(n, end=" ")      # PO wywołaniu

def q(n):
    if n > 0:
        print(n, end=" ")      # PRZED wywołaniem
        q(n-1)

p(3); print()
q(3)
```

Wynik:

```text
1 2 3 
3 2 1 
```

`q` wypisuje „w drodze w dół” (3, potem 2, potem 1). `p` najpierw schodzi aż do `p(0)` i wypisuje dopiero „w drodze w górę”, czyli od najmniejszego. (`print(n, end=" ")` — wypisz n i zamiast znaku nowej linii dopisz spację.)

## 5.2. Funkcja jako parametr

### Idea

W Pythonie (i w C) funkcję można **przekazać do innej funkcji jak zwykłą wartość**. Parametr, który dostał funkcję, można potem **wywołać** — z nawiasami.

> **Definicja.** Jeśli w wywołaniu `Sigma(1, 4, fact)` trzecim argumentem jest nazwa funkcji `fact` (**bez nawiasów!**), to wewnątrz `Sigma` parametr `F` **jest** funkcją `fact`, a zapis `F(j)` znaczy dokładnie `fact(j)`.

Przykład z wykładu — suma $\sum_{j=From}^{To} F(j)$ dla dowolnej funkcji `F`:

```python
def Sigma(From, To, F):
    Sum= 0
    j= From
    while j <= To:
        Sum+= F(j)
        j+= 1
    return Sum

def fact(n):
    if n==0:
        return 1
    return n*fact(n-1)

print(Sigma(1, 4, fact))
```

Wynik: `33`, bo 1! + 2! + 3! + 4! = 1 + 2 + 6 + 24 = 33.

W C robi się to samo, tylko typ parametru jest dziwny: `int (*F)(int n)` czyta się „F to (wskaźnik na) funkcję, która bierze `int` i zwraca `int`”:

```c
int Sigma(int From, int To, int (*F)(int n)){
    int j, Sum;
    Sum= 0;
    j= From;
    while (j<=To){
        Sum+= F(j);
        j+= 1; }
    return Sum; }
...
printf("%d\n", Sigma(1, 4, fact));     // 33
```

### `print` też jest funkcją!

W Pythonie `print` to zwykła funkcja, więc też można ją przekazać:

```python
def show(x, a):
    a(x, end="  ")      # a to teraz print

show(7, print)          # działa jak print(7, end="  ")
```

Wynik: `7  ` (siódemka i dwie spacje). Tak było w Teście 2022 (zad. 3 niżej).

### Funkcja przekazana… samej sobie

Najbardziej podchwytliwe: `print(f(5, 1, f))` — funkcja `f` dostaje **samą siebie** jako trzeci parametr `g`. Wtedy `g(1,1,g)` to po prostu `f(1,1,f)` — **zwykłe wywołanie f**, które trzeba policzyć! (Test 2023 zad. 6.)

> **Wskazówka.** Gdy widzisz parametr-funkcję, **przepisz kod w głowie z podstawioną nazwą**. Jeśli parametr jest przekazywany „w dół” bez zmian (`f(n-1, k, g)`), to przez całe obliczenie ma tę samą wartość — można go traktować jak stałą.

## 5.3. Przepisy: jak rozwiązać zadanie „co wypisze program”

### Przepis A — śledzenie rekurencji

1. Znajdź **warunek końca** (`if n < 2: return 1`). Zapisz, co zwraca dla małych n. Uważaj na `<` vs `<=`!
2. Uprość: **podstaw** stałe parametry (np. `k = 1`) i funkcje-parametry (np. `g = f`). Jeśli w kodzie jest wywołanie o stałych argumentach (`g(1,1,g)`), policz je **najpierw** — to jest liczba.
3. Zrób **tabelkę wartości od najmniejszego n w górę**: n = 0, 1, 2, … aż do potrzebnego. Każdą wartość licz z wcześniejszych kolumn.
4. Jeśli pytają o **liczbę wywołań** — druga tabelka: $W(n) = 1 + \text{suma } W \text{ dzieci}$, a dla warunku końca $W = 1$.
5. Jeśli funkcja **wypisuje** (`print`) — sprawdź, czy wypisuje **przed** wywołaniem rekurencyjnym (kolejność „w dół”), czy **po** (kolejność „w górę”). Tu narysuj małe drzewo i obchodź je po kolei.
6. Na końcu przeczytaj, **co dokładnie jest wypisywane** (cała wartość? `end="  "`? kilka liczb?).

### Przepis B — funkcja jako parametr

1. W wywołaniu (np. `Log(F(6), F)`) zobacz, **która nazwa** trafia do którego parametru. `F(6)` to **liczba** (wynik), `F` bez nawiasów to **funkcja**.
2. Policz najpierw argumenty-liczby (`F(6) = 13`).
3. W treści funkcji zamień nazwę parametru na prawdziwą nazwę (`f(x+1)` → `F(x+1)`).
4. Śledź pętlę/rekurencję tabelką (kolumny: zmienne, warunek, wynik warunku).

## 5.4. Więcej o pętlach (ang. *More on loops*)

### `for` w C

Pętla `for` w C to skrócony zapis pętli `while`:

```c
for(init; cond; next){          init;
    body;                ≡      while (cond){
}                                   body;
                                    next;
                                }
```

`init` — wykonywane raz na początku; `cond` — warunek sprawdzany **przed** każdym obrotem; `next` — wykonywane **po** każdym obrocie. Przykład (Fibonacci pętlą, z wykładu):

```c
#include <stdio.h>
int Fib(int n){
    int F0, F1, F2, i;
    if (n < 0) return -1;
    F0= F1= 1;
    for(i= 2; i < n+1; i+= 1){
        F2= F0 + F1;
        F0= F1;
        F1= F2; }
    return F1; }
int main(){
    printf("%d\n", Fib(5));
    return 0; }
```

Wynik: `8`. (`F0= F1= 1;` wpisuje 1 do obu zmiennych naraz.)

### `for` w Pythonie i `range`

W Pythonie `for zmienna in range(start, limit, krok):` przebiega liczby od `start` **do `limit`, ale bez niego**, co `krok`:

| zapis | start | krok | przykład | liczby |
|---|---|---|---|---|
| `range(b)` | 0 | 1 | `range(5)` | 0 1 2 3 4 |
| `range(a, b)` | a | 1 | `range(2, 6)` | 2 3 4 5 |
| `range(a, b, c)` | a | c | `range(1, 10, 3)` | 1 4 7 |
| krok ujemny | a | c < 0 | `range(10, 0, -3)` | 10 7 4 1 |
| pusty | | | `range(5, 2)` | (nic) |

> **Uwaga!** `limit` **nigdy** nie jest osiągany. Przy kroku dodatnim pętla idzie „dopóki `< limit`”, przy ujemnym „dopóki `> limit`”. `for i in range(2, n+1)` przebiega 2, 3, …, n.

Fibonacci w Pythonie (z wykładu) — `F0, F1 = F1, F2` to przypisanie dwóch zmiennych naraz:

```python
def Fib(n):
    if n < 0: return -1
    F0, F1 = 1, 1
    for i in range(2, n+1, 1):
        F2= F0 + F1
        F0, F1 = F1, F2
    return F1
print(Fib(5))           # 8
```

### `break`

`break` natychmiast **wychodzi z pętli** (najbliższej). Program idzie dalej za pętlą.

### Wczytywanie: znana liczba danych

Gdy na początku wejścia jest liczba danych `n` (slajd „What will the result be?”):

```c
scanf("%d", &n);
sum= 0;
i= 0;
while (i < n){
    scanf("%d", &x);
    sum+= x;
    i+= 1; }
printf("%d\n", sum);
```

Dla wejścia `3 1 2 3` (najpierw n = 3, potem trzy liczby) wynik: `6`.

### `scanf` zwraca liczbę wczytanych danych

> **Definicja.** `scanf` to **funkcja** — zwraca wartość: **liczbę poprawnie wczytanych pozycji** albo **`EOF`** (stała równa **−1**), gdy skończyło się wejście (ang. *end of file*). Można ją wywołać jak procedurę (wtedy wynik jest ignorowany) albo użyć wyniku w warunku.

Dzięki temu można czytać **nieznaną liczbę danych** — aż do końca wejścia:

```c
int x, sum;
sum= 0;
while (scanf("%d", &x) != EOF){     // dopóki nie koniec wejścia
    sum+= x;}
printf("%d\n", sum);
```

Wejście `1 2` `3` → wynik `6`. Bezpieczniejsza wersja (zatrzyma się też na „śmieciu”, np. literze):

```c
while (scanf("%d", &x) == 1){ ... }      // dopóki udało się wczytać 1 liczbę
```

> **Uwaga!** `scanf("%d %d", &a, &b)` może zwrócić 2 (obie wczytane), 1 (tylko pierwsza), 0 (nic, bo na wejściu np. litera) albo −1 (koniec wejścia). Wersja z `!= EOF` przy literze na wejściu **zapętli się**, bo `scanf` zwraca wtedy 0 (nie −1) i nie posuwa się dalej.

W Pythonie do końca wejścia czytamy tak:

```python
import sys
sum= 0
for line in sys.stdin:           # każda linia wejścia
    for x in line.split():       # każde słowo w linii
        sum+= int(x)
print(sum)
```

### Wyrażenie przypisania, `++` i `--` (C)

W C przypisanie **ma wartość** (wpisaną liczbę): `printf("%d", n+= 1)` zwiększa n i wypisuje nową wartość. Ponadto:

| zapis | co robi | wartość wyrażenia |
|---|---|---|
| `n++` | zwiększa n o 1 | **stara** wartość |
| `++n` | zwiększa n o 1 | **nowa** wartość |
| `n--`, `--n` | analogicznie zmniejsza | stara / nowa |

```c
int n= 2;
printf(":  %d\n", n++);    // :  2   (potem n = 3)
printf(":: %d\n", n);      // :: 3
printf(":::%d\n", ++n);    // :::4
```

## 5.5. Rekordy: `struct` w C

> **Definicja.** **Rekord** (ang. *record*) — jedna zmienna złożona z kilku **pól** (ang. *fields*), każde ze swoją nazwą (i typem). Pierwszy język z rekordami to COBOL. W C rekord to `struct`.

> **Intuicja.** Rekord to formularz: „Osoba: rok urodzenia ___, gotówka ___”. Jedna zmienna `Einstein` ma dwie „rubryki”.

```c
#include <stdio.h>
struct Person {int Born;
               int Cash;
              };                    // definicja typu: rekord z polami Born i Cash
int main(){
    struct Person Einstein;         // zmienna typu struct Person
    Einstein.Born= 1879;            // dostęp do pola: Zmienna.Pole
    printf("%d", Einstein.Born); }
```

Wynik: `1879`. Dostęp do pola zapisujemy **kropką**: `RecordVar.Field`.

### `typedef` — nowa nazwa typu

`typedef staryTyp nowaNazwa;` nadaje typowi drugą nazwę:

```c
typedef int Natural;
Natural x, y;                  // to po prostu int x, y;

typedef struct Person Men;
Men Einstein;                  // to samo co struct Person Einstein;
```

### Tablica rekordów — zadanie z wykładu („Test assignment”)

```c
#include <stdio.h>
struct Elem {int Id;
             int PLN;
             int Persn;};
typedef struct Elem Student;
int main(){
    int j;
    Student S[] = { 10, 4200, 7,
                    20, 3000, 3,
                    30, 3000, 2,
                    40, 2200, 2};
    for(j=0; !(S[j].PLN/S[j].Persn > 900); j++)
        ;
    printf("%d \n", S[j].Id);
    return 0; }
```

- Tablica `S` ma 4 rekordy; liczby wpisują się po kolei w pola: `S[0] = {Id 10, PLN 4200, Persn 7}` itd.
- Pętla `for` ma **puste ciało** (sam średnik `;`) — tylko zwiększa `j`, dopóki warunek jest prawdziwy. `!` to zaprzeczenie: pętla kręci się, **dopóki NIE** (dochód na osobę > 900). `/` na liczbach `int` to dzielenie całkowite.

| j | PLN / Persn | > 900? | pętla dalej? |
|---|---|---|---|
| 0 | 4200 / 7 = 600 | nie | tak (j++) |
| 1 | 3000 / 3 = 1000 | tak | **stop** |

Wynik: `20`.

> **Uwaga!** `int` + `/` = dzielenie całkowite (4200/7 = 600, 3000/2 = 1500, 2200/2 = 1100, 5/2 = 2). Patrz rozdział 01.

## 5.6. Słowniki w Pythonie

> **Definicja.** **Słownik** (ang. *dictionary*, typ `dict`) — zbiór par **klucz : wartość** w nawiasach klamrowych: `{ klucz : wartość, klucz : wartość }`. Do wartości dostajemy się przez klucz w nawiasach kwadratowych: `Słownik[Klucz]`. W Pythonie słownik pełni rolę rekordu (klucze = nazwy pól).

```python
Einstein= {"Born": 0,
           "Cash": 0}
Einstein["Born"]= 1879
print(Einstein["Born"])          # 1879
Einstein["Name"]= "Albert"       # nowy klucz — słownik się powiększa
print(len(Einstein), "Cash" in Einstein)    # 3 True
```

- przypisanie do **nowego** klucza dodaje parę; odczyt **nieistniejącego** klucza = błąd `KeyError`;
- `len(d)` — liczba par; `k in d` — czy jest taki klucz.

Zadanie „Test assignment” w Pythonie — lista słowników (`//` to dzielenie całkowite w Pythonie):

```python
S = [ {"Id": 10, "PLN": 4200, "Persn": 7},
      {"Id": 20, "PLN": 3000, "Persn": 3},
      {"Id": 30, "PLN": 3000, "Persn": 2},
      {"Id": 40, "PLN": 2200, "Persn": 2},
]
j= 0
while not (S[j]["PLN"] // S[j]["Persn"] > 900):
    j+= 1
print(S[j]["Id"])                 # 20
```

### Zagadka z wykładu: `[{...}]*10`

```python
data= [{"Id": 0}]*10
data[0]["Id"]= 1
print(data[0]["Id"])
data[1]["Id"]= 2
print(data[1]["Id"])
print(data[0]["Id"])
```

Wynik:

```text
1
2
2
```

**Niespodzianka:** `data[0]["Id"]` też jest 2! `[{"Id": 0}]*10` **nie robi 10 słowników** — tworzy listę 10 **odwołań (referencji) do jednego i tego samego** słownika. Zmiana przez `data[1]` zmienia ten jedyny słownik, więc widać ją przez każdy element. (Z liczbami `[0]*10` problemu nie ma, bo `data[1]= 1` **podmienia** element listy, a nie zmienia obiektu.) Poprawnie: `data= [{"Id": 0} for i in range(10)]` — 10 osobnych słowników. Podobnie `[[0]*3]*3` to 3 razy ta sama lista. Więcej o listach — rozdział 06.

## 5.7. Dynamiczna alokacja pamięci

> **Definicja.** **Dynamiczna alokacja pamięci** (ang. *dynamic storage allocation*, DSA) — program w trakcie działania **prosi o blok pamięci** potrzebnego rozmiaru i **oddaje go**, gdy już nie jest potrzebny. W C:
> - `pointer= malloc(size);` — przydziel blok `size` bajtów, zwróć jego adres (wskaźnik);
> - `free(pointer);` — zwolnij blok.

Na tym opierają się **dynamiczne struktury danych** (listy, drzewa) i **obiekty**. W Pythonie listy i słowniki są dynamiczne — rosną same (`append`, nowy klucz), a pamięcią zarządza interpreter.

### Strategia „pierwszy pasujący” (ang. *first-fit*)

Pamięć to ciąg komórek. Każdy blok zaczyna się od **nagłówka**:
- liczba **ujemna** `-n` = blok **zajęty**, n komórek danych za nagłówkiem;
- liczba **dodatnia** `n` = blok **wolny**, n komórek.

`free(p)` zmienia znak nagłówka na dodatni. `malloc(s)` szuka **od początku pierwszego** wolnego bloku o rozmiarze ≥ s; bierze z niego s komórek (nagłówek `-s`), a reszta (minus jedna komórka na nowy nagłówek) zostaje wolnym blokiem.

Przykład ze slajdu (nagłówki bloków po kolei):

| operacja | bloki |
|---|---|
| start | `-3`, `-4` (to wskazuje p), `-2`, `4` |
| `free(p);` | `-3`, **`4`**, `-2`, `4` |
| `r = malloc(2);` | `-3`, **`-2`**, **`1`**, `-2`, `4` |

Wolny blok 4 został podzielony: 2 komórki dla `r` + 1 nagłówek + 1 komórka wolna (nagłówek `1`).

> **Definicja.** **Fragmentacja pamięci** — nie ma wolnego bloku ≥ s, choć **suma** wolnych bloków ≥ s (np. wolne 1 i 4, a chcemy `malloc(5)`). Ratunek: **kompaktowanie** (ang. *compaction*) — przesunięcie zajętych bloków do siebie. Problem: trzeba poprawić wszystkie wskaźniki na przesunięte bloki (a może ich być wiele: `r2= r;`). Rozwiązanie: **adresy pośrednie** — wskaźnik pokazuje na komórkę z adresem bloku, więc przy przesunięciu poprawia się tylko jeden adres.

> **Definicja.** **Odśmiecanie** (ang. *garbage collection*) z **licznikiem odwołań** (ang. *reference counting*) — każdy blok ma licznik `Count` = ile zmiennych na niego wskazuje. Gdy `Count == 0`, blok jest zwalniany automatycznie. Tak robi Python (nie trzeba wołać `free`).

## 5.8. Klasy jako moduły programowe (wstęp)

**Klasa = rekord + funkcje** (ang. *encapsulation* — hermetyzacja; pomysł z języka Simula 67). Na wykładzie W5 klasa występuje najpierw jako **moduł programowy**: pakuje dane (np. tablicę stosu i jego szczyt `Top`) razem z funkcjami (`push`, `pop`, `empty`) i **ukrywa** szczegóły (ang. *information hiding*, D. Parnas) — reszta programu woła tylko `Stack::push(x)` / `Stack.push(x)`, nie dotyka tablicy.

```python
import sys
class Stack:
    MAX = 100
    Top = MAX
    S = [0]*MAX
    def push(e):
        Stack.Top -= 1
        Stack.S[Stack.Top] = e
    def pop():
        e = Stack.S[Stack.Top]
        Stack.Top += 1
        return e
    def empty():
        return Stack.Top == Stack.MAX

for line in sys.stdin:
    for x in line.split():
        Stack.push(int(x))
while not Stack.empty(): print(Stack.pop(), end="  ")
```

Dla wejścia `1 2 3` wynik: `3  2  1  ` (stos odwraca kolejność). Pominęliśmy tu kontrolę pełnego/pustego stosu ze slajdu. Klasy jako **szablony obiektów** i dziedziczenie — rozdział 06.

## 5.9. Zadania z dawnych testów

### Test 2025-12-19, zad. 1

> Jaki wynik da poniższy program?
>
> ```python
> def F(n):
>     if n < 2: return 1
>     else: return F(n-1) + F(n-2)
> def Log(n, f):
>     # n - number; f - function
>     x=0
>     while f(x+1) < n:
>           x+= 1
>     return x
> print(Log(F(6), F))
> ```

**Krok 1 — kto jest kim.** W `Log(F(6), F)` pierwszy argument `F(6)` to **liczba**, drugi `F` (bez nawiasów) to **funkcja**. W `Log` mamy więc `n = F(6)`, `f = F`.

**Krok 2 — policz `F(6)` tabelką** (warunek końca: `n < 2` → 1):

| n | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| F(n) | 1 | 1 | 2 | 3 | 5 | 8 | 13 |

Czyli `n = 13`.

**Krok 3 — śledź pętlę** `while F(x+1) < 13: x += 1`:

| x | F(x+1) | < 13? |
|---|---|---|
| 0 | F(1) = 1 | tak → x = 1 |
| 1 | F(2) = 2 | tak → x = 2 |
| 2 | F(3) = 3 | tak → x = 3 |
| 3 | F(4) = 5 | tak → x = 4 |
| 4 | F(5) = 8 | tak → x = 5 |
| 5 | F(6) = 13 | **nie** → koniec |

`Log` zwraca 5. **Odpowiedź: `5`** (zgodna z oficjalną).

> **Intuicja.** `Log(n, f)` szuka, „dla jakiego x funkcja f dochodzi do n” — jak logarytm, który odwraca potęgowanie. Tu odwraca Fibonacciego: F(6) = 13, a wynik to 5, bo pętla zatrzymuje się, gdy `f(x+1)` **osiąga** n (warunek `<`, nie `<=`).

### Test 2023-12-21 (grupa A), zad. 6

> Jaki wynik da poniższy program?
>
> ```python
> def f(n, k, g):
>     if n > 2:
>       return f(n-k, k, g) + f(n-g(1,1,g), k, g)
>     else: return 2
> print(f(5, 1, f))
> ```

**Krok 1 — podstaw parametry.** `print(f(5, 1, f))`: `k = 1`, `g = f`. Oba są przekazywane „w dół” bez zmian, więc w całym obliczeniu `k = 1` i `g = f`.

**Krok 2 — policz `g(1,1,g)`** = `f(1, 1, f)`. Ponieważ `1 > 2` jest fałszem → zwraca **2**. Czyli `n - g(1,1,g)` = `n - 2`.

**Krok 3 — uproszczona funkcja** (tak samo upraszcza prowadzący w uzasadnieniu):

```python
def f(n):
    if n > 2: return f(n-1) + f(n-2)
    else: return 2
```

**Krok 4 — tabelka:**

| n | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| f(n) | 2 | 2 | f(2)+f(1) = 4 | f(3)+f(2) = 6 | f(4)+f(3) = 10 |

**Odpowiedź: `10`** (zgodna z oficjalną).

### Test 2023-12-21 (grupa B), zad. 6 — pułapka

Ten sam kod, ale `else: return 3`.

**Pułapka:** teraz `g(1,1,g) = f(1,1,f) = 3` (bo `1 > 2` fałsz → zwraca 3), więc drugie wywołanie to `f(n-3)`, a **nie** `f(n-2)`! Kto przepisze rozwiązanie z grupy A, pomyli się.

Uproszczona funkcja: `f(n) = f(n-1) + f(n-3)` dla `n > 2`, inaczej 3. Uwaga: argument może zejść **do zera i poniżej** (np. `f(3)` woła `f(0)`) — też zwraca 3, bo `0 > 2` fałsz.

| n | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| f(n) | 3 | 3 | 3 | f(2)+f(0) = 6 | f(3)+f(1) = 9 | f(4)+f(2) = 12 |

**Odpowiedź: `12`** (zgodna z oficjalną).

### Test 2022-12-15 (grupa A), zad. 3

> Jaki będzie wynik działania poniższego programu?
>
> ```python
> def f(x, d, a):
>     if d <= x:
>        c= 0
>        while x % d == 0:
>              c+= 1
>              x //= d
>        a(c, end="  ")
>        f(x, d+1, a)
> f(120, 2, print)
> ```

**Krok 1 — podstaw funkcję.** `a = print`, więc `a(c, end="  ")` to `print(c, end="  ")` — wypisz `c` i dwie spacje (bez nowej linii).

**Krok 2 — co robi jedno wywołanie.** Pętla `while` dzieli `x` przez `d`, dopóki się dzieli bez reszty (`x % d == 0`), i liczy te dzielenia w `c`. Czyli `c` = ile razy `d` występuje w rozkładzie `x` na czynniki. Potem rekurencja z **nowym** (podzielonym) `x` i `d+1`. Koniec, gdy `d > x`.

**Krok 3 — tabelka wywołań:**

| wywołanie | d ≤ x? | dzielenia | c | wypisuje | nowe x |
|---|---|---|---|---|---|
| f(120, 2) | tak | 120→60→30→15 | 3 | `3  ` | 15 |
| f(15, 3) | tak | 15→5 | 1 | `1  ` | 5 |
| f(5, 4) | tak | (5 % 4 ≠ 0) | 0 | `0  ` | 5 |
| f(5, 5) | tak | 5→1 | 1 | `1  ` | 1 |
| f(1, 6) | **nie** (6 > 1) | — | — | nic | — |

**Odpowiedź: `3  1  0  1`** (zgodna z oficjalną). To rozkład 120 = 2³ · 3¹ · 4⁰ · 5¹.

> **Uwaga!** Pułapka: dla `d = 4` wypisuje się **0** (warunek `d <= x` jest spełniony, 4 ≤ 5), choć 4 nie jest liczbą pierwszą.

### Quiz z wykładu: „Test assignment” i zagadka `data`

Rozwiązane wyżej w 5.5 (wynik `20`) i 5.6 (wynik `1`, `2`, a `data[0]["Id"]` też `2`).

## 5.10. Typowe błędy i pułapki

- **Warunek końca czytaj dokładnie:** `n < 2` vs `n <= 2` vs `n > 2` w `if` z `else`. Sprawdź, co zwraca dla **n = 0 i ujemnych** (argument może „przeskoczyć” poniżej 1, np. `f(n-3)`).
- **`F` vs `F(6)`:** bez nawiasów = funkcja, z nawiasami = wynik (liczba).
- **`g(1,1,g)` to wywołanie** — policz je; wynik zależy od `return` w warunku końca (Test 2023: A → 2, B → 3).
- **Wartość ≠ liczba wywołań.** `F(6) = 13`, ale wywołań jest 25.
- **`print` przed czy po** wywołaniu rekurencyjnym — zmienia kolejność wypisywania.
- **`while f(x+1) < n`** — kończy się, gdy `f(x+1) >= n`; wynik to x, nie x+1.
- **`range(a, b)` nie zawiera b.** `range(10, 0, -3)` = 10 7 4 1.
- **`scanf`** zwraca liczbę wczytanych pozycji lub EOF = −1 (nie 0!).
- **`int / int` w C** i `//` w Pythonie = dzielenie całkowite.
- **`for(...);` ze średnikiem** = pusta pętla — ciało to sam średnik.
- **`[{...}]*10`** = 10 odwołań do **jednego** słownika.
- **Fibonacci z wykładu:** F(0) = F(1) = 1.

## 5.11. Ściąga

| temat | najważniejsze |
|---|---|
| rekurencja | warunek końca + wywołanie dla mniejszego argumentu |
| wartość | tabelka od najmniejszego n w górę |
| liczba wywołań | W = 1 dla warunku końca; W(n) = 1 + suma W dzieci |
| Fibonacci (wykład) | 1 1 2 3 5 8 13 21 34 (F(0)=F(1)=1); wywołania: 1 1 3 5 9 15 25 41 |
| funkcja jako parametr | `Sigma(1, 4, fact)` → w środku `F(j)` = `fact(j)`; C: `int (*F)(int)` |
| `print` jako parametr | `a(c, end="  ")` = `print(c, end="  ")` |
| `for` C | `for(init; cond; next) body` ≡ `init; while(cond){ body; next; }` |
| `range` | `range(b)`: 0..b−1; `range(a,b,c)`: od a co c, bez b |
| `scanf` | zwraca liczbę wczytanych / EOF (−1); `while (scanf("%d",&x)==1)` |
| `n++` / `++n` | stara / nowa wartość |
| `struct` | `struct P {int a; int b;};` `struct P t; t.a = 5;` |
| `typedef` | `typedef struct P Para;` → `Para t;` |
| słownik | `d = {"k": 1}`; `d["k"]`; nowy klucz = dodanie; `len(d)` |
| `malloc`/`free` | `p = malloc(size); free(p);` first-fit: pierwszy wolny blok ≥ s |
| nagłówki bloków | ujemny = zajęty, dodatni = wolny |
| fragmentacja | brak bloku ≥ s, choć suma wolnych ≥ s |
| GC | licznik odwołań, `Count == 0` → zwolnij |
| klasa | rekord + funkcje; moduł ukrywający szczegóły |

## 5.12. Trening

Odpowiedzi sprawdzone uruchomieniem: `_work/check/05/trening/t_py.py`, `t25.py`, `t27_firstfit.py` (Python) oraz `t5.c`, `t14.c`, `t15.c`, `t24.c`, `t26.c` (gcc).

### Rozgrzewka

**Zadanie 1.** Co wypisze program?

```python
def s(n):
    if n == 0: return 0
    return n + s(n-1)
print(s(4))
```

<details><summary>Rozwiązanie</summary>

Tabelka: s(0) = 0, s(1) = 1 + 0 = 1, s(2) = 2 + 1 = 3, s(3) = 3 + 3 = 6, s(4) = 4 + 6 = 10. Funkcja sumuje 1 + 2 + … + n.

**Odpowiedź: `10`**

</details>

**Zadanie 2.** Co wypiszą wywołania `p(3)` i `q(3)` (każde w osobnej linii)?

```python
def p(n):
    if n > 0:
        p(n-1)
        print(n, end=" ")
def q(n):
    if n > 0:
        print(n, end=" ")
        q(n-1)
```

<details><summary>Rozwiązanie</summary>

`q` wypisuje przed zejściem: q(3) wypisuje 3, woła q(2) → 2, q(1) → 1, q(0) nic. `p` najpierw schodzi do p(0), a wypisuje w drodze powrotnej: p(1) wypisuje 1, wraca do p(2) → 2, do p(3) → 3.

**Odpowiedź:** `p(3)` → `1 2 3`, `q(3)` → `3 2 1`

</details>

**Zadanie 3.** Co wypisze program?

```python
def twice(f, x): return f(f(x))
def inc(x): return x + 3
print(twice(inc, 1))
```

<details><summary>Rozwiązanie</summary>

Podstawiamy `f = inc`: `twice(inc, 1) = inc(inc(1)) = inc(4) = 7`.

**Odpowiedź: `7`**

</details>

**Zadanie 4.** Co wypisze program?

```python
for i in range(10, 0, -3): print(i, end=" ")
```

<details><summary>Rozwiązanie</summary>

Start 10, krok −3, dopóki `> 0`: 10, 7, 4, 1 (następne −2 już nie jest > 0).

**Odpowiedź: `10 7 4 1`**

</details>

**Zadanie 5.** Co wypisze program w C?

```c
#include <stdio.h>
struct P {int a; int b;};
typedef struct P Para;
int main(){ Para t = {3, 4}, u;
  t.a = t.a * t.b; u = t; u.b = u.a - t.b;
  printf("%d %d %d\n", t.a, t.b, u.b); return 0; }
```

<details><summary>Rozwiązanie</summary>

`t = {a: 3, b: 4}`. `t.a = 3 · 4 = 12`. `u = t` **kopiuje** cały rekord: `u = {12, 4}`. `u.b = 12 − 4 = 8` (zmienia tylko `u`, nie `t`).

**Odpowiedź: `12 4 8`**

</details>

**Zadanie 6.** Co wypisze program?

```python
d = {"a": 1, "b": 2}
d["a"] += d["b"]
d["c"] = d["a"] * 2
print(d["c"], len(d))
```

<details><summary>Rozwiązanie</summary>

`d["a"] = 1 + 2 = 3`. Nowy klucz `"c"` = 3 · 2 = 6. Słownik ma teraz 3 pary.

**Odpowiedź: `6 3`**

</details>

### Poziom testu

**Zadanie 7.** Co wypisze program? (funkcja `Log` jak w Teście 2025)

```python
def G(n):
    if n < 1: return 1
    return 2 * G(n-1)
def Log(n, f):
    x = 0
    while f(x+1) < n:
        x += 1
    return x
print(Log(G(5), G))
```

<details><summary>Rozwiązanie</summary>

G(0) = 1, G(1) = 2, G(2) = 4, G(3) = 8, G(4) = 16, G(5) = 32 (potęgi dwójki). `n = 32`, `f = G`.

| x | G(x+1) | < 32? |
|---|---|---|
| 0 | 2 | tak |
| 1 | 4 | tak |
| 2 | 8 | tak |
| 3 | 16 | tak |
| 4 | 32 | **nie** |

**Odpowiedź: `4`** (pułapka: nie 5 — pętla staje, gdy G(x+1) **osiąga** 32).

</details>

**Zadanie 8.** Co wypisze program?

```python
def f(n, k, g):
    if n > 3:
        return f(n-k, k, g) + f(n-g(2, 1, g), k, g)
    else: return 1
print(f(6, 1, f))
```

<details><summary>Rozwiązanie</summary>

`k = 1`, `g = f`. `g(2,1,g) = f(2,1,f)`: `2 > 3` fałsz → 1. Zatem f(n) = f(n−1) + f(n−1) dla n > 3, inaczej 1.

f(3) = 1, f(4) = 1 + 1 = 2, f(5) = 4, f(6) = 8.

**Odpowiedź: `8`**

</details>

**Zadanie 9.** Ile razy zostanie wywołana funkcja `F` (łącznie z pierwszym wywołaniem) podczas obliczania `F(5)`? Ile wynosi `F(5)`?

```python
def F(n):
    if n < 2: return 1
    else: return F(n-1) + F(n-2)
```

<details><summary>Rozwiązanie</summary>

| n | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| F(n) | 1 | 1 | 2 | 3 | 5 | 8 |
| W(n) = 1 + W(n−1) + W(n−2) | 1 | 1 | 3 | 5 | 9 | 15 |

**Odpowiedź: `F(5) = 8`, 15 wywołań.**

</details>

**Zadanie 10.** Co wypisze program? (wariant Testu 2022)

```python
def f(x, d, a):
    if d <= x:
        c = 0
        while x % d == 0:
            c += 1
            x //= d
        a(c, end="  ")
        f(x, d+1, a)
f(90, 2, print)
```

<details><summary>Rozwiązanie</summary>

| wywołanie | dzielenia | c | nowe x |
|---|---|---|---|
| f(90, 2) | 90→45 | 1 | 45 |
| f(45, 3) | 45→15→5 | 2 | 5 |
| f(5, 4) | — | 0 | 5 |
| f(5, 5) | 5→1 | 1 | 1 |
| f(1, 6) | 6 > 1 → koniec | | |

**Odpowiedź: `1  2  0  1`**

</details>

**Zadanie 11.** Co wypisze program?

```python
def Sigma(From, To, F):
    Sum = 0; j = From
    while j <= To:
        Sum += F(j); j += 1
    return Sum
def Fb(n):
    if n < 2: return 1
    return Fb(n-1) + Fb(n-2)
print(Sigma(2, 5, Fb))
```

<details><summary>Rozwiązanie</summary>

`F = Fb`; sumujemy Fb(2) + Fb(3) + Fb(4) + Fb(5) = 2 + 3 + 5 + 8 = 18 (ciąg 1, 1, 2, 3, 5, 8).

**Odpowiedź: `18`**

</details>

**Zadanie 12.** Co wypisze `print(gcd(84, 36))` i ile razy wywołano `gcd`?

```python
def gcd(a, b):
    if b == 0: return a
    return gcd(b, a % b)
```

<details><summary>Rozwiązanie</summary>

gcd(84, 36) → 84 % 36 = 12 → gcd(36, 12) → 36 % 12 = 0 → gcd(12, 0) → zwraca 12.

**Odpowiedź: `12`, 3 wywołania.**

</details>

**Zadanie 13.** Co wypisze program?

```python
def h(n, a):
    if n > 0:
        a(n, end="")
        h(n-2, a)
        a(n, end="")
h(5, print)
```

<details><summary>Rozwiązanie</summary>

`a = print`, `end=""` — bez odstępów. h(5): wypisz 5, h(3): wypisz 3, h(1): wypisz 1, h(−1): nic; powrót do h(1): wypisz 1; powrót do h(3): 3; do h(5): 5.

**Odpowiedź: `531135`**

</details>

**Zadanie 14.** Co wypisze program w C dla wejścia `3 5 -2 7`?

```c
#include <stdio.h>
int main(){ int x, sum = 0, cnt = 0;
  while (scanf("%d", &x) == 1){
    if (x < 0) break;
    sum += x; cnt++; }
  printf("%d %d\n", sum, cnt); return 0; }
```

<details><summary>Rozwiązanie</summary>

| x | x < 0? | sum | cnt |
|---|---|---|---|
| 3 | nie | 3 | 1 |
| 5 | nie | 8 | 2 |
| −2 | **tak → break** | 8 | 2 |

Liczba 7 nie jest już czytana.

**Odpowiedź: `8 2`**

</details>

**Zadanie 15.** Co wypisze program w C?

```c
#include <stdio.h>
struct Elem {int Id; int Pts; int Age;};
typedef struct Elem Gracz;
int main(){ int j;
  Gracz G[] = { 1, 50, 20,  2, 90, 30,  3, 80, 16,  4, 70, 14 };
  for (j = 0; !(G[j].Pts / G[j].Age >= 5); j++)
     ;
  printf("%d\n", G[j].Id); return 0; }
```

<details><summary>Rozwiązanie</summary>

| j | Pts / Age (całkowite) | ≥ 5? |
|---|---|---|
| 0 | 50 / 20 = 2 | nie → j++ |
| 1 | 90 / 30 = 3 | nie → j++ |
| 2 | 80 / 16 = 5 | **tak** → stop |

**Odpowiedź: `3`**

</details>

**Zadanie 16.** Co wypisze program?

```python
txt = "ala ma kota a kot ma ale ala".split()
c = {}
for w in txt:
    if w in c: c[w] += 1
    else: c[w] = 1
print(c["ala"], c["ma"], len(c))
```

<details><summary>Rozwiązanie</summary>

`split()` dzieli na słowa: ala, ma, kota, a, kot, ma, ale, ala. Słownik liczy wystąpienia: ala 2, ma 2, kota 1, a 1, kot 1, ale 1 — 6 różnych kluczy.

**Odpowiedź: `2 2 6`**

</details>

**Zadanie 17.** Program `print(F(n))` (F jak w Teście 2025, `F(0) = F(1) = 1`) wypisał `13`. Jakie było n?

<details><summary>Rozwiązanie</summary>

Tabelka: F = 1, 1, 2, 3, 5, 8, **13**, 21 dla n = 0…7. 13 jest dla n = 6 (i tylko dla niego).

**Odpowiedź: `n = 6`**

</details>

**Zadanie 18.** Co wypisze program? (funkcje przekazują sobie nawzajem)

```python
def A(n, f):
    if n <= 0: return 1
    return f(n-1, B)
def B(n, f):
    if n <= 0: return 2
    return 3 * f(n-1, A)
print(A(3, B))
```

<details><summary>Rozwiązanie</summary>

Pilnuj, **co jest w `f`** w każdym wywołaniu:

- A(3, f=B) → `f(2, B)` = B(2, B)
- B(2, f=B) → `3 * f(1, A)` = 3 · B(1, A)
- B(1, f=A) → `3 * f(0, A)` = 3 · A(0, A)
- A(0, …) → 1

B(1, A) = 3, B(2, B) = 9, A(3, B) = 9.

**Odpowiedź: `9`**

</details>

**Zadanie 19.** Co wypisze program?

```python
data = [[0]*2]*3
data[0][1] = 5
print(data[2][1], data[1][0])
```

<details><summary>Rozwiązanie</summary>

`[[0]*2]*3` to trzy odwołania do **tej samej** listy `[0, 0]`. Po `data[0][1] = 5` ta jedna lista to `[0, 5]`, widoczna jako `data[0]`, `data[1]` i `data[2]`.

**Odpowiedź: `5 0`**

</details>

**Zadanie 20.** Strategia first-fit (nagłówek ujemny = zajęty, dodatni = wolny). Bloki: `-3, 4, -2, 4`. Wykonano kolejno `malloc(2)`, `malloc(1)`, `malloc(2)`. Jakie są teraz nagłówki bloków?

<details><summary>Rozwiązanie</summary>

| operacja | pierwszy wolny ≥ s | bloki |
|---|---|---|
| start | | -3, 4, -2, 4 |
| malloc(2) | 4 (drugi blok): 2 + nagłówek + 1 | -3, **-2, 1**, -2, 4 |
| malloc(1) | 1 — pasuje dokładnie | -3, -2, **-1**, -2, 4 |
| malloc(2) | 4 (ostatni) | -3, -2, -1, -2, **-2, 1** |

**Odpowiedź: `-3, -2, -1, -2, -2, 1`**

</details>

### Trudniejsze

**Zadanie 21.** Co wypisze program i ile razy wywołano `r` (łącznie z pierwszym)?

```python
def r(n):
    if n < 3: return 1
    return r(n-1) + r(n-3)
print(r(6))
```

<details><summary>Rozwiązanie</summary>

Argument może spaść do 0 (r(3) woła r(0)). W(n) = 1 dla n < 3, inaczej 1 + W(n−1) + W(n−3).

| n | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| r(n) | 1 | 1 | 1 | 1+1 = 2 | 2+1 = 3 | 3+1 = 4 | 4+2 = 6 |
| W(n) | 1 | 1 | 1 | 3 | 5 | 7 | 1+7+3 = 11 |

**Odpowiedź: `6`, 11 wywołań.**

</details>

**Zadanie 22.** Ile ruchów (`moves`) wykona program (wieże Hanoi)?

```python
moves = 0
def hanoi(n, a, b, c):
    global moves
    if n == 0: return
    hanoi(n-1, a, c, b); moves += 1; hanoi(n-1, c, b, a)
hanoi(4, 1, 2, 3); print(moves)
```

<details><summary>Rozwiązanie</summary>

M(0) = 0, M(n) = M(n−1) + 1 + M(n−1). M(1) = 1, M(2) = 3, M(3) = 7, M(4) = 15 (= 2⁴ − 1). (`global moves` — funkcja zmienia zmienną globalną, nie lokalną.)

**Odpowiedź: `15`**

</details>

**Zadanie 23.** Co wypisze program? (`min` i `max` to wbudowane funkcje Pythona)

```python
def f3(n, k, g):
    if n > 2:
        return f3(n-k, k, g) + f3(n-g(k, 3), k, g)
    else: return n
print(f3(7, 2, min), f3(7, 2, max))
```

<details><summary>Rozwiązanie</summary>

Uwaga: warunek końca zwraca **n** (a nie stałą).

- `g = min`: `min(2, 3) = 2`, więc f(n) = f(n−2) + f(n−2) = 2·f(n−2). f(1) = 1, f(3) = 2, f(5) = 4, f(7) = 8.
- `g = max`: `max(2, 3) = 3`, więc f(n) = f(n−2) + f(n−3). f(0) = 0, f(1) = 1, f(2) = 2, f(3) = f(1) + f(0) = 1, f(4) = f(2) + f(1) = 3, f(5) = f(3) + f(2) = 3, f(7) = f(5) + f(4) = 6.

**Odpowiedź: `8 6`**

</details>

**Zadanie 24.** Co wypisze program? (`Log` jak w Teście 2025)

```python
def H(n):
    if n < 3: return n
    return H(n-1) + H(n-3)
print(Log(H(8), H))
```

<details><summary>Rozwiązanie</summary>

| n | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| H(n) | 0 | 1 | 2 | 2+0 = 2 | 2+1 = 3 | 3+2 = 5 | 5+2 = 7 | 7+3 = 10 | 10+5 = 15 |

`n = 15`. Pętla zwiększa x, dopóki H(x+1) < 15: H(1)…H(7) = 1, 2, 2, 3, 5, 7, 10 są < 15; H(8) = 15 nie. Kończy się przy x = 7.

**Odpowiedź: `7`**

</details>

**Zadanie 25.** Ile razy łącznie zostanie wywołana funkcja `F` w programie z Testu 2025 (`print(Log(F(6), F))`)?

<details><summary>Rozwiązanie</summary>

Liczby wywołań W(n) dla F: 1, 1, 3, 5, 9, 15, 25 (n = 0…6).

- obliczenie argumentu `F(6)`: 25;
- pętla w `Log` woła F(1), F(2), F(3), F(4), F(5), F(6) (ostatnie kończy pętlę): 1 + 3 + 5 + 9 + 15 + 25 = 58.

Razem 25 + 58 = 83.

**Odpowiedź: `83`** (a wypisany wynik to `5`).

</details>

**Zadanie 26.** Co wypisze program w C?

```c
#include <stdio.h>
int r(int n){ if (n == 0) return 0;
  printf("%d ", n); return 1 + r(n-1) + r(n-1); }
int main(){ int k = r(3); printf("| %d\n", k); return 0; }
```

<details><summary>Rozwiązanie</summary>

r(n) wypisuje n, potem dwa razy całe r(n−1). Wydruk r(1) = `1`, r(2) = `2 1 1`, r(3) = `3` + `2 1 1` + `2 1 1`. Wartość: r(0) = 0, r(1) = 1, r(2) = 1 + 1 + 1 = 3, r(3) = 1 + 3 + 3 = 7 (= liczba wypisanych liczb).

**Odpowiedź: `3 2 1 1 2 1 1 | 7`**

</details>

**Zadanie 27.** Co wypisze program w C dla wejścia a) `2 3 4 5 6`, b) `2 3 4 x 6`?

```c
#include <stdio.h>
int main(){ int a = 0, b = 0, n, s = 0;
  while ((n = scanf("%d %d", &a, &b)) == 2)
     s += a * b;
  printf("%d %d\n", s, n); return 0; }
```

<details><summary>Rozwiązanie</summary>

`n = scanf(...)` zapamiętuje, ile liczb wczytano (wyrażenie przypisania ma wartość).

a) para (2,3): s = 6; para (4,5): s = 26; potem wczytuje tylko 6, a dalej jest koniec → `scanf` zwraca 1, pętla staje. **`26 1`**.

b) para (2,3): s = 6; potem wczytuje 4, a `x` nie jest liczbą → zwraca 1. **`6 1`**.

(Gdyby na wejściu była parzysta liczba liczb, np. `2 3`, ostatni `scanf` zwróciłby EOF = −1 → wynik `6 -1`.)

</details>
