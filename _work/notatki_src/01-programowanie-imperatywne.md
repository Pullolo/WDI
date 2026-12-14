# 1. Programowanie imperatywne: C i Python od zera

Ten rozdział zakłada, że **nigdy nie programowałeś**. Poznasz najprostsze programy w dwóch językach z wykładu — **C** i **Pythonie** — i nauczysz się tego, co jest potrzebne na teście: czytać kod i **ręcznie go wykonywać**. Na teście prawie każde zadanie brzmi „co wypisze ten program?” albo „jaką liczbę trzeba podać na wejściu, żeby program wypisał X?”. Klucz do obu: **tabelka zmiennych** i znajomość kilku pułapek (dzielenie całkowite, `sizeof`, priorytety operatorów).

Z tego rozdziału były na testach m.in.: Test 2022-12-15 zad. 5 (tablica `mem`, `sizeof`) i Egzamin poprawkowy 2024-02-19 zad. 2 (tablica Fibonacciego + `scanf`). Te same umiejętności przydają się w każdym innym zadaniu z kodem.

@[video](01-programowanie-imperatywne.mp4)

## 1.1. Co to jest program imperatywny

> **Definicja.** **Programowanie imperatywne** (łac. *imperare* — rozkazywać) to pisanie programu jako **ciągu poleceń** dla komputera: „wczytaj liczbę”, „policz”, „zapisz wynik do zmiennej”, „wypisz”. Komputer wykonuje polecenia **po kolei, od góry do dołu** (chyba że `if` albo pętla każe inaczej).

> **Intuicja.** Program imperatywny to przepis kulinarny: „wbij jajka, dodaj mąkę, mieszaj, dopóki ciasto jest grudkowate”. Kolejność ma znaczenie.

Na wykładzie pokazano dwa sposoby uruchamiania programu:

- **kompilator** (ang. *compiler*) — najpierw tłumaczy cały program (np. w C) na wersję wykonywalną (plik z kodem maszynowym), potem ta wersja działa na danych wejściowych;
- **interpreter** — czyta program (np. w Pythonie) i od razu wykonuje go instrukcja po instrukcji.

Wykład wspomina też **architekturę potokową** (ang. *pipeline architecture*): wyniki programu 1 są danymi wejściowymi programu 2, ten przekazuje wyniki programowi 3 itd. — programy połączone jak rury.

Przeciwieństwem programowania imperatywnego jest **programowanie deklaratywne** (o nim na końcu rozdziału, p. 1.12): tam opisujemy *co* jest prawdą, a nie *jak* liczyć.

## 1.2. Najprostszy program: tylko wypisywanie

```c
#include <stdio.h>
int main(void){
    printf("I don't know.\n");
    return 0; }
```

```python
print("I don't know.")
```

Wynik obu: `I don't know.`

Co tu jest (C):

| fragment | znaczenie |
|---|---|
| `#include <stdio.h>` | „dołącz bibliotekę wejścia/wyjścia” (ang. *standard input/output*) — bez niej nie ma `printf` i `scanf` |
| `int main(void){ ... }` | **funkcja główna** — od niej zaczyna się wykonanie programu. `int` = zwraca liczbę całkowitą, `void` = nie ma parametrów |
| `printf("...")` | wypisz tekst na ekran (ang. *print formatted*) |
| `\n` | znak **nowej linii** (bez niego następny tekst pojawi się w tej samej linii) |
| `;` | koniec instrukcji — w C każda instrukcja kończy się średnikiem |
| `return 0;` | zakończ `main` i zwróć 0 („wszystko w porządku”) |
| `{ }` | klamry grupują instrukcje w blok |

W Pythonie nie ma `main`, `#include` ani średników — program to po prostu instrukcje od góry. `print` sam dodaje nową linię na końcu.

### Wypisywanie wyników obliczeń

```c
printf("%d\n", 1+2*3);
printf("1+2*3 = %d\n", 1+2*3);
```

```python
print(1+2*3)
print("1+2*3 =", 1+2*3)
```

Wynik: `7`, potem `1+2*3 = 7`.

> **Definicja.** W `printf` pierwszy argument to **wzorzec** (napis). Każde `%d` we wzorcu zostaje zastąpione kolejnym argumentem wypisanym jako liczba całkowita dziesiętna (*d* jak *decimal*). Reszta wzorca jest wypisywana dosłownie. Tekst `1+2*3 = ` w cudzysłowie **nie jest liczony** — to zwykłe znaki.

> **Uwaga!** Python w `print(a, b)` wstawia **spację** między argumentami. `print("Wynik:", 5)` wypisze `Wynik: 5`.

Dlaczego 7, a nie 9? To pytanie z wykładu — odpowiedź w 1.4 (priorytety).

## 1.3. Zmienne, typy, przypisanie

> **Definicja.** **Zmienna** to nazwany kawałek pamięci, w którym leży jedna wartość. Na wykładzie: „zmienna jak kawałek tablicy (szkolnej)” — wydzielone pole z nazwą, w którym można zapisać liczbę, zetrzeć ją i zapisać inną.

> **Intuicja.** Zmienna = szuflada z etykietą. `a = 3` znaczy: „włóż 3 do szuflady `a`” (poprzednia zawartość wypada). `c = a + b` znaczy: „zajrzyj do `a` i `b`, dodaj, wynik włóż do `c`”.

```c
int a, b, c;      // deklaracja: trzy zmienne typu int
a = 3;
b = 4;
c = a + b;
printf("%d\n", c);   // 7
```

```python
a = 3
b = 4
c = a + b
print(c)             # 7
```

- **Typ** mówi, jakie wartości może przechowywać zmienna. Na tym przedmiocie najważniejsze: `int` — liczba całkowita (w C 4 bajty), `float` — liczba rzeczywista (zmiennoprzecinkowa, szczegóły w rozdziale 08).
- W C zmienną trzeba **zadeklarować** (podać typ i nazwę) przed użyciem: `int a;`. W Pythonie zmienna powstaje przy pierwszym przypisaniu, a typ wynika z wartości.
- `//` w C i `#` w Pythonie zaczynają **komentarz** — tekst dla człowieka, komputer go pomija.

> **Definicja.** **Przypisanie** `zmienna = wyrażenie` działa w dwóch krokach: (1) **oblicz** prawą stronę, używając *obecnych* wartości; (2) **wpisz** wynik do zmiennej po lewej. Dlatego `x = -x` ma sens: weź obecne `x`, zmień znak, wpisz z powrotem. Znak `=` to **nie** równość z matematyki!

> **Uwaga!** Na wykładzie był przykład `int a; a = a + 4;` — zmienna `a` nie dostała wartości początkowej, więc w C zawiera **przypadkowe śmieci** i wynik jest nieprzewidywalny. W Pythonie `a = a + 4` bez wcześniejszego `a = ...` kończy się błędem (`NameError`).

### Skróty `+=`, `-=`, `*=` …

| skrót | znaczy to samo co |
|---|---|
| `a += 3` | `a = a + 3` |
| `a -= b` | `a = a - b` |
| `a *= 2` | `a = a * 2` |
| `a /= 10` (C), `a //= 10` (Python) | `a = a / 10` (C), `a = a // 10` (Python) |
| `a %= 2` | `a = a % 2` |
| `a++` (tylko C) | `a = a + 1` |

### Przykład z wykładu: farma (Olimpiada Informatyczna Juniorów)

Na farmie są gęsi i krowy. Razem $H$ głów i $L$ nóg. Ile gęsi ($g$), ile krów ($c$)? Z $H = g + c$ i $L = 2g + 4c$ wychodzi $g = 2H - L/2$ i $c = L/2 - H$.

```c
#include <stdio.h>
int main(void){
    int H, L, g, c;
    H= 4;
    L= 10;
    g= 2*H - L/2;
    c= L/2 - H;
    printf("%d geese\n", g);
    printf("%d cows \n", c);
    return 0; }
```

```python
H= 4
L= 10
g= 2*H - L//2
c= L//2 - H
print(g, "geese")
print(c, "cows ")
```

Wynik: `3 geese`, `1 cows`. Zwróć uwagę: w C `L/2`, a w Pythonie `L//2` — o tym zaraz (1.5).

## 1.4. Operatory arytmetyczne i ich priorytet

| działanie | C | Python |
|---|---|---|
| dodawanie | `+` | `+` |
| odejmowanie | `-` | `-` |
| mnożenie | `*` | `*` |
| dzielenie | `/` (na intach — całkowite!) | `/` (zawsze ułamkowe), `//` (całkowite) |
| reszta z dzielenia (modulo) | `%` | `%` |
| potęga | brak operatora | `**` |

> **Definicja.** **Priorytet** (pierwszeństwo) operatorów mówi, co liczymy najpierw. Od najwyższego:
> 1. nawiasy `( )`,
> 2. `**` (Python; liczone **od prawej**: `2**3**2 = 2**9 = 512`),
> 3. jednoargumentowy minus `-x`,
> 4. `*`, `/`, `//`, `%` — **ten sam poziom**, liczone **od lewej do prawej**,
> 5. `+`, `-` — ten sam poziom, od lewej do prawej.

Dlatego `1+2*3 = 1+6 = 7`, a nie 9. Żeby dostać 9, trzeba napisać `(1+2)*3`.

> **Uwaga!** `*`, `/`, `%` mają **równy** priorytet — nie ma „najpierw mnożenie, potem dzielenie”. Liczy się kolejność od lewej: `8 / 3 * 3` w C to `(8/3)*3 = 2*3 = 6`, a nie `8/(3*3)`. I `3 * 2 % 4 = (3*2) % 4 = 6 % 4 = 2`.

> **Uwaga!** W Pythonie `-2**2 = -4` (najpierw potęga, potem minus).

## 1.5. Dzielenie całkowite i reszta — NAJWAŻNIEJSZA PUŁAPKA

> **Definicja.** **Dzielenie całkowite** daje część całkowitą ilorazu, bez ułamka: 17 podzielone całkowicie przez 5 to 3 (bo 5 mieści się w 17 trzy razy). **Reszta** (modulo, `%`) to to, co zostaje: `17 % 5 = 2`, bo $17 = 3 \cdot 5 + 2$.

Zawsze zachodzi równość: **`a == (a/b)*b + a%b`** (w C) i **`a == (a//b)*b + a%b`** (w Pythonie).

| wyrażenie | C (`int`) | Python |
|---|---|---|
| `17 / 5` | `3` | `3.4` |
| `17 // 5` | (nie ma) | `3` |
| `17 % 5` | `2` | `2` |
| `10 / 2` | `5` | `5.0` (float!) |
| `1 / 2` | `0` | `0.5` |

> **Uwaga!** W C operator `/` na **dwóch liczbach całkowitych** daje wynik całkowity (obcina ułamek). `1/2` to `0`! Dopiero gdy któraś liczba jest typu `float`/`double`, np. `1.0/2`, wynik jest ułamkowy (`0.5`). W Pythonie `/` daje **zawsze** liczbę zmiennoprzecinkową (`10/2` to `5.0`), a dzielenie całkowite to `//`.

### Liczby ujemne: C obcina do zera, Python zaokrągla w dół

| wyrażenie | C | Python |
|---|---|---|
| `-7 / 2` (C), `-7 // 2` (Py) | `-3` | `-4` |
| `-7 % 2` | `-1` | `1` |
| `7 / -2` (C), `7 // -2` (Py) | `-3` | `-4` |
| `7 % -2` | `1` | `-1` |

Dokładny iloraz $-7/2 = -3{,}5$.

- **C** obcina w stronę zera (ang. *truncation*): $-3{,}5 \to -3$. Wtedy reszta $= -7 - (-3)\cdot 2 = -1$. **Reszta w C ma znak dzielnej** (liczby po lewej).
- **Python** zaokrągla w dół (podłoga, ang. *floor*): $-3{,}5 \to -4$. Reszta $= -7 - (-4)\cdot 2 = 1$. **Reszta w Pythonie ma znak dzielnika** (liczby po prawej), czyli dla dodatniego dzielnika jest zawsze w przedziale $0 \ldots b-1$.

Dla liczb dodatnich oba języki dają to samo.

> **Zapamiętaj.** C: `-7/2 = -3`, `-7%2 = -1`. Python: `-7//2 = -4`, `-7%2 = 1`. Sprawdzaj zawsze równością `a == q*b + r`.

> **Na teście.** Zadania typu „jakie wejście” z `/` i `%` mają często **kilka** odpowiedzi (różne reszty dają ten sam iloraz). Wypisz wszystkie! Patrz trening, zad. 10 i 12.

## 1.6. Wejście: `scanf` i `input`

```c
#include <stdio.h>
int main(void){
    int H, L, g, c;
    scanf("%d", &H);
    scanf("%d", &L);
    g= 2*H - L/2;
    c= L/2 - H;
    printf("%d geese\n", g);
    printf("%d cows \n", c);
    return 0; }
```

```python
H= int(input())
L= int(input())
g= 2*H - L//2
c= L//2 - H
print(g, "geese")
print(c, "cows ")
```

Dla wejścia `4` i `10` wynik: `3 geese`, `1 cows`.

- `scanf("%d", &H)` — wczytaj liczbę całkowitą (`%d`) i wpisz ją do zmiennej `H`. **Ampersand `&`** przed nazwą oznacza **adres** zmiennej: `scanf` musi wiedzieć, *gdzie* w pamięci ma wpisać liczbę (szczegóły: wskaźniki, rozdział 04).
- `input()` w Pythonie wczytuje jedną **linię tekstu** (napis!). `int(...)` zamienia napis `"10"` na liczbę `10`. Bez `int` byłby to tekst i `"4" + "4"` dałoby `"44"`.

> **Uwaga!** `scanf` też coś **zwraca** — liczbę poprawnie wczytanych wartości. To bywa wykorzystywane w pętlach `while (scanf(...) == 1)` — patrz rozdział 05.

## 1.7. Warunki: porównania, `&&`, `||`, `!`, `if/else`, `?:`

### Operatory porównania

`<`, `>`, `<=` (≤), `>=` (≥), `==` (równe — **dwa** znaki równości!), `!=` (różne). Takie same w C i Pythonie.

> **Uwaga!** `=` to przypisanie, `==` to porównanie. W C `if (x = 5)` **wpisuje** 5 do `x` i warunek jest zawsze prawdziwy — klasyczny błąd.

### Prawda i fałsz w C

> **Definicja.** W C nie ma osobnego typu „prawda/fałsz”: porównanie daje liczbę **1** (prawda) albo **0** (fałsz). W warunku (`if`, `while`) **każda liczba różna od zera** to prawda, a **0** to fałsz.

Dlatego `printf("%d", 5 > 3)` wypisze `1`, a `if (7)` jest zawsze spełnione. W Pythonie porównanie daje `True`/`False` (przy liczeniu to 1 i 0), a w warunku też `0` jest fałszem.

### Warunki złożone

| c1 | c2 | `c1 && c2` / `c1 and c2` | `c1 \|\| c2` / `c1 or c2` | `!c2` / `not c2` |
|---|---|---|---|---|
| fałsz | fałsz | fałsz | fałsz | prawda |
| fałsz | prawda | fałsz | prawda | fałsz |
| prawda | fałsz | fałsz | prawda | prawda |
| prawda | prawda | prawda | prawda | fałsz |

- **i** (`&&`, `and`) — prawda tylko gdy **oba** prawdziwe;
- **lub** (`||`, `or`) — prawda gdy **co najmniej jeden** prawdziwy;
- **nie** (`!`, `not`) — odwraca.

Priorytet (od najwyższego): arytmetyka → porównania `< > <= >=` → `== !=` → `!`/`not` (w C `!` ma bardzo wysoki priorytet, stoi tuż przy zmiennej) → `&&`/`and` → `||`/`or`. Czyli `a || b && c` znaczy `a || (b && c)`.

> **Uwaga!** **Skrócone obliczanie**: w `c1 && c2`, gdy `c1` jest fałszem, `c2` w ogóle **nie jest liczone** (i tak będzie fałsz). W `c1 || c2`, gdy `c1` jest prawdą, `c2` jest pomijane.

### Instrukcja warunkowa `if`

```c
if (g == 1)
    printf("1 goose\n");
else
    printf("%d geese\n", g);
```

```python
if g == 1:
    print("1 goose")
else:
    print(g, "geese")
```

- C: warunek w nawiasach `( )`; jeśli w gałęzi jest więcej instrukcji, trzeba je wziąć w klamry `{ }`.
- Python: dwukropek `:` i **wcięcie** (ang. *indentation*) — wszystkie linie wcięte pod `if` należą do niego. Wcięcia w Pythonie mają znaczenie!
- `else` jest opcjonalne. `else if` (C) = `elif` (Python).

Przykład z wykładu (trójkąt równoboczny): `if (a==b && b==c) printf("Equilateral\n"); else printf("Not equilateral\n");` — dla `3 3 3` wypisze `Equilateral`, dla `3 3 4` — `Not equilateral`.

Przykład z wykładu (wartość bezwzględna):

```c
int x;
scanf("%d", &x);
if (x < 0)
    x = -x;
printf("%d\n", x);     // dla -3 wypisze 3
```

### Wyrażenie warunkowe `?:`

> **Definicja.** W C: `warunek ? A : B` — jeśli warunek prawdziwy, wartością jest `A`, w przeciwnym razie `B`. W Pythonie to samo zapisuje się `A if warunek else B`.

```c
int x = 7;
int y = (x % 2 == 0) ? x / 2 : 3 * x + 1;   // x nieparzyste, więc y = 22
```

```python
x = 7
y = x // 2 if x % 2 == 0 else 3 * x + 1     # 22
```

## 1.8. Pętle: `while` i `for`

> **Definicja.** **Pętla `while`** (ang. *dopóki*): „dopóki warunek jest prawdziwy, wykonuj ciało”. Najpierw sprawdzenie warunku, potem ciało, potem znowu sprawdzenie… Jeśli warunek na starcie jest fałszywy, ciało nie wykona się **ani razu**.

```c
while (warunek) {
    instrukcje
}
```

```python
while warunek:
    instrukcje
```

### Algorytm Euklidesa (NWD) z wykładu

```python
a = int(input())
b = int(input())
while a != b:
    if a > b:
        a -= b
    else:
        b -= a
print(a)
```

Śledzenie dla wejścia `12` i `42` (każdy wiersz = stan **po** jednym obrocie pętli):

| obrót | warunek `a != b` | co się dzieje | a | b |
|---|---|---|---|---|
| start | — | wczytanie | 12 | 42 |
| 1 | 12≠42 prawda | a<b, więc b -= a | 12 | 30 |
| 2 | 12≠30 prawda | b -= a | 12 | 18 |
| 3 | 12≠18 prawda | b -= a | 12 | 6 |
| 4 | 12≠6 prawda | a>b, więc a -= b | 6 | 6 |
| — | 6≠6 fałsz | koniec pętli | 6 | 6 |

Wynik: `6` (NWD(12, 42) = 6), pętla wykonała się 4 razy. Na wykładzie była też szybsza wersja z resztą: `while a > 0 and b > 0: if a > b: a = a % b else: b = b % a`, a na końcu `print(a + b)` (jedna z liczb jest wtedy zerem).

### Pętla `for`

W C `for` to skrócony zapis `while`:

```c
for (int i = 1; i <= 10; i += 3) {
    s += i;
}
```

znaczy to samo co:

```c
int i = 1;              // 1. inicjalizacja (raz)
while (i <= 10) {       // 2. warunek (przed każdym obrotem)
    s += i;             //    ciało
    i += 3;             // 3. krok (po każdym obrocie)
}
```

`i` przyjmuje 1, 4, 7, 10 (13 już nie spełnia warunku) — 4 obroty.

W Pythonie `for i in range(a, b, k):` — `i` przebiega `a, a+k, a+2k, …` **bez** `b`. `range(2, 10)` to 2, 3, …, 9 (8 liczb). `range(5)` to 0, 1, 2, 3, 4.

> **Wskazówka.** „Ile razy wykona się pętla?” — wypisz kolejne wartości licznika aż do pierwszej, która **nie** spełnia warunku. Policz te, które spełniają. Pułapki: `<` czy `<=`, krok większy niż 1, licznik zmieniany też w ciele.

Więcej o pętlach (pętle zagnieżdżone, `break`, `scanf` w warunku pętli) — rozdział 05.

## 1.9. Proste tablice

> **Definicja.** **Tablica** (ang. *array*) to ciąg zmiennych tego samego typu pod wspólną nazwą, rozróżnianych **indeksem** (numerem). `Num[5]` to element o indeksie 5 tablicy `Num`.

> **Intuicja.** Tablica = rząd ponumerowanych szuflad. Numeracja **zawsze od 0**.

```c
int Val[4];                 // 4 elementy: Val[0], Val[1], Val[2], Val[3]
int t[] = {4, 1, 3, 0, 2};  // rozmiar wynika z listy: 5 elementów
t[2] = 9;                   // zapis
x = t[0];                   // odczyt: x = 4
```

```python
Val = [0]*4                 # lista 4 zer: [0, 0, 0, 0]
t = [4, 1, 3, 0, 2]
```

W Pythonie odpowiednikiem tablicy jest **lista**; zamiast deklaracji tworzymy ją: `[0]*4` = 4 elementy o wartości początkowej 0.

> **Uwaga!** Ostatni element tablicy `n`-elementowej ma indeks **`n-1`**. W C odwołanie poza tablicę (np. `Val[4]`) **nie zgłasza błędu** — czyta/psuje przypadkową pamięć. Python zgłasza `IndexError`. Ale w Pythonie **ujemny indeks jest legalny**: `t[-1]` to ostatni element, `t[-2]` przedostatni.

### `sizeof` — rozmiar w BAJTACH

> **Definicja.** W C `sizeof x` (albo `sizeof(x)`) to rozmiar zmiennej/tablicy **w bajtach**, a nie liczba elementów! `int` zajmuje (na naszych komputerach) **4 bajty**.

```c
int a[] = {1, 2, 3, 4, 5, 6};
sizeof a                    // 24  (6 elementów * 4 bajty)
sizeof a[0]                 // 4
sizeof a / sizeof a[0]      // 6   — tak liczy się liczbę elementów
```

> **Na teście.** W Teście 2022 pętla miała warunek `adr < sizeof mem` — czyli `adr < 56`, chociaż tablica ma tylko 14 elementów. To pułapka: trzeba pamiętać, że `sizeof` liczy bajty.

### Fibonacci w tablicy (z wykładu)

Ciąg Fibonacciego: $F_0 = 1$, $F_1 = 1$, $F_n = F_{n-1} + F_{n-2}$ dla $n \ge 2$ (tak na wykładzie — od 1, 1).

```c
#include <stdio.h>
int main(void) {
    int k, n, F[100];
    scanf("%d", &k);
    F[0]= 1;
    F[1]= 1;
    n= 2;
    while ( k >= n ){
        F[n]= F[n-1] + F[n-2];
        n+= 1; }
    printf("%d\n", F[k]);
    return 0; }
```

Dla `k = 6`: F = 1, 1, 2, 3, 5, 8, 13 → wypisze `13`. (Wersja w Pythonie na slajdzie: `F= [0]*max(2,k+1)` — lista musi mieć co najmniej 2 elementy, bo wpisujemy `F[0]` i `F[1]`.)

## 1.10. Proste funkcje

> **Definicja.** **Funkcja** to nazwany kawałek programu, który dostaje **parametry**, coś liczy i **zwraca** wynik instrukcją `return`. Jak w matematyce: $\sin(x)$, $\mathrm{power}(b, e) = b^e$.

```c
int GCD(int a, int b) {
    while (a != b)
        if (a > b)
            a -= b;
        else
            b -= a;
    return a; }

int main(void){
    int x, y;
    scanf("%d", &x);
    scanf("%d", &y);
    printf("%d\n", GCD(x, y));
    return 0; }
```

```python
def GCD(a, b):
    while a != b:
        if a > b:
            a -= b
        else:
            b -= a
    return a

x = int(input())
y = int(input())
print(GCD(x, y))
```

Schemat: C — `typWyniku nazwa(parametry){ deklaracje lokalne; instrukcje; return wyrażenie; }`; Python — `def nazwa(parametry):` + wcięte instrukcje z `return`.

Co się dzieje przy wywołaniu `GCD(x, y)` dla `x=12`, `y=42`: parametr `a` dostaje **kopię** wartości `x` (12), `b` — kopię `y` (42). Funkcja zmienia `a` i `b`, ale `x` i `y` w `main` **zostają bez zmian**. `return a` kończy funkcję i podstawia wynik (6) w miejsce wywołania. Więcej o przekazywaniu parametrów — rozdział 04, o rekurencji — rozdział 05.

> **Uwaga!** `return` kończy funkcję **natychmiast** — nawet w środku pętli. W Teście 2022 dzięki temu funkcja `f` wychodzi z pętli `while`, gdy znajdzie szukany element.

## 1.11. Przepisy

### Przepis A: jak śledzić program tabelką zmiennych („co wypisze?”)

1. Wypisz w nagłówku tabelki **wszystkie zmienne** (i ewentualnie kolumnę „warunek” oraz „wypisano”).
2. Pierwszy wiersz: wartości początkowe (z deklaracji, przypisań, wczytane z wejścia). Tablice zapisz osobno jako rząd komórek z indeksami 0, 1, 2…
3. Idź instrukcja po instrukcji. **Wiersz = jedna instrukcja** (w krótkich programach) albo **jeden obrót pętli** (w pętlach). Wpisuj tylko zmienione wartości.
4. Przy każdym `/` i `%` zatrzymaj się: czy to C czy Python? Czy liczby są ujemne?
5. Przy `while`/`if` wpisz wartość warunku (prawda/fałsz) — to ona decyduje, co dalej.
6. Zapisuj wszystko, co program wypisuje, w tej kolejności (pamiętaj o `\n` i spacjach w `print`).
7. Na koniec sprawdź: czy pętla zatrzymała się w dobrym momencie (`<` vs `<=`)?

### Przepis B: jak rozwiązać „jakie wejście dało wynik?”

1. Znajdź, **od czego zależy wynik**: zapisz go jako wyrażenie od wejścia `x` (np. `3*n+10 == F[n]`).
2. Jeśli wejście może być tylko z małego zbioru (indeks tablicy, cyfra) — **sprawdź wszystkie możliwości** po kolei w tabelce (tak jak prowadzący w Egzaminie popr. 2024).
3. Jeśli jest `/` i `%`: zapisz $x = q \cdot b + r$, gdzie $q$ = iloraz, $r$ = reszta; ustal, jakie reszty są możliwe (Python i dodatnie $b$: $0 \ldots b-1$; C: znak reszty taki jak $x$) i dla każdej reszty wylicz $q$, potem $x$.
4. **Sprawdź każdą kandydatkę, wykonując program w przód** (Przepis A). Odrzuć te, które nie pasują.
5. Podaj **wszystkie** pasujące odpowiedzi (albo jedyną). Uważaj na liczby ujemne i zero.

## 1.12. Programowanie deklaratywne (Prolog)

Na końcu wykładu prowadzący pokazał **Prolog** — język deklaratywny. Program to **fakty** (ang. *facts*), np. `father(elizabeth2, george6).` („ojcem Elżbiety II jest Jerzy VI”), **reguły wnioskowania** (ang. *inference rules*), np.

```text
parent(X,Y):- father(X,Y); mother(X,Y).
grandma(X,Y):- parent(X,Z), mother(Z,Y).
```

(„Y jest rodzicem X, jeśli jest jego ojcem **lub** (`;`) matką”; „Y jest babcią X, jeśli istnieje Z, które jest rodzicem X **i** (`,`) Y jest matką Z”), oraz **cel / pytanie** (ang. *goal*), np. `great2Grandma(elizabeth2, Y)` — „kto jest prapraprababcią Elżbiety II?”. Nie piszemy, *jak* szukać — Prolog sam przeszukuje fakty. To kontrast do programowania imperatywnego, gdzie każdy krok jest rozkazem. Na teście tego nie było — wystarczy wiedzieć, czym się różni.

## 1.13. Zadania z dawnych testów

### Test 2022-12-15, zad. 5 — tablica `mem` i `sizeof`

Jaki będzie wynik działania programu?

```c
int mem[]={-1, -1,
           2, 3, 4,
           3, 4, 5, 6,
           -4, 0, 0, 0, 0};
int f(int s){
    int adr= 0, r;
    while (adr < sizeof mem){
          r= mem[adr];
          if (r < 0)
               r= -r;
          else if (r >= s)
               return adr;
          adr+= r + 1; }
    return -1; }
int main(){
    printf("%d\n", f(3));}
```

**Rozwiązanie.** Najpierw tablica z indeksami:

| indeks | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `mem` | −1 | −1 | 2 | 3 | 4 | 3 | 4 | 5 | 6 | −4 | 0 | 0 | 0 | 0 |

`sizeof mem` = 14 elementów × 4 bajty = **56** (pułapka — to nie 14; tutaj akurat nie zmienia wyniku, bo funkcja kończy się wcześniej). Wywołanie `f(3)`, więc `s = 3`.

Idea: pamięć jest podzielona na „bloki”. Liczba na początku bloku to jego długość `r`; blok zajmuje `r + 1` komórek (nagłówek + `r` komórek). Ujemna liczba = blok zajęty (bierzemy `-r`), dodatnia = wolny. Szukamy pierwszego wolnego bloku o długości ≥ s.

| obrót | adr | `adr < 56`? | r = mem[adr] | r<0? | r ≥ 3? | nowe adr = adr + r + 1 |
|---|---|---|---|---|---|---|
| 1 | 0 | tak | −1 | tak → r = 1 | — | 0 + 1 + 1 = 2 |
| 2 | 2 | tak | 2 | nie | 2 ≥ 3 nie | 2 + 2 + 1 = 5 |
| 3 | 5 | tak | 3 | nie | 3 ≥ 3 **tak** → `return 5` | — |

Wypisze: **`5`** (zgodne z oficjalną odpowiedzią).

> **Uwaga!** Warunek `else if (r >= s)` jest sprawdzany tylko, gdy `r < 0` było fałszem. Dla ujemnego `r` funkcja nigdy nie zwraca — blok zajęty jest przeskakiwany.

### Egzamin poprawkowy 2024-02-19, zad. 2 — Fibonacci i `scanf`

Jaką liczbę trzeba podać na wejście, aby poniższy program wyświetlił komunikat „YES”?

```c
main(){
  int n, F[10];
  F[0]=1; F[1]=1;
  for (int i=2; i<10; i++)
      F[i]= F[i-1] + F[i-2];
  scanf("%d", &n);
  if (3*n+10 == F[n]) printf ("YES");
  }
```

**Rozwiązanie** (tak jak w uzasadnieniu prowadzącego). Pętla `for` wypełnia tablicę dla `i = 2, …, 9`. Potem wczytujemy `n` i porównujemy `w(n) = 3*n + 10` z `F[n]`. Tablica ma indeksy 0…9, więc sprawdzamy kolejne `n` (od lewej do prawej), aż `w(n) = F[n]`:

| n | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| F[n] | 1 | 1 | 2 | 3 | 5 | 8 | 13 | 21 | **34** | 55 |
| w(n) = 3n+10 | 10 | 13 | 16 | 19 | 22 | 25 | 28 | 31 | **34** | 37 |

`F[n]` rośnie szybciej niż `3n+10`: do `n = 7` jest mniejsze, dla `n = 8` równe, dla `n = 9` już większe. Odpowiedź: **`8`** (zgodne z oficjalną odpowiedzią; sprawdzone gcc — jedyne `n` od 0 do 9).

> **Uwaga!** `main(){` bez `int` i bez `#include` to stary styl C — kompilator tylko ostrzega. Na teście ignorujemy takie braki.

### Pytania z wykładu („quiz”)

- „Dlaczego `1+2*3` daje 7, a nie 9?” — bo `*` ma wyższy priorytet niż `+`.
- Farma: dla `H = 4`, `L = 10` program wypisuje `3 geese` i `1 cows`; dla `H = -4` wersja z kontrolą błędów wypisuje `Error: H <0` i kończy (`return 0;` w C, `quit()` w Pythonie).
- Wartość bezwzględna: dla `-3` wypisze `3`.

## 1.14. Typowe błędy i pułapki

1. **`/` w C na intach obcina ułamek**: `7/2 = 3`, `1/2 = 0`. W Pythonie `7/2 = 3.5`, a `7//2 = 3`.
2. **Ujemne**: C obcina do zera (`-7/2 = -3`, `-7%2 = -1`), Python w dół (`-7//2 = -4`, `-7%2 = 1`).
3. **Python `/` daje float**: `print(10/2)` wypisze `5.0`, nie `5`.
4. **Priorytet**: `*`, `/`, `%` przed `+`, `-`; równe priorytety — od lewej. `&&` przed `||`.
5. **`sizeof` liczy bajty**: `int t[10]` → `sizeof t = 40`.
6. **Indeksy od 0**: ostatni element to `t[n-1]`. W Pythonie `t[-1]` to ostatni element, nie błąd.
7. **`=` vs `==`**.
8. **Pętla `while` może nie wykonać się ani razu**; `for` z `<=` wykonuje się raz więcej niż z `<`.
9. **Brak `&` w `scanf`** (`scanf("%d", x)`) to błąd — `scanf` potrzebuje adresu.
10. **`print(a, b)` wstawia spację**, `printf` wypisuje dokładnie to, co we wzorcu.
11. **W C prawda to 1 (wynik porównania), w warunku każde niezero to prawda**.

## 1.15. Ściąga

| temat | C | Python |
|---|---|---|
| wypisz | `printf("x=%d\n", x);` | `print("x =", x)` |
| wczytaj liczbę | `scanf("%d", &x);` | `x = int(input())` |
| dzielenie całkowite | `a / b` (oba int) | `a // b` |
| dzielenie ułamkowe | `a / 2.0` | `a / b` |
| reszta | `a % b` (znak jak `a`) | `a % b` (znak jak `b`) |
| −7 przez 2 | `-3`, reszta `-1` | `-4`, reszta `1` |
| potęga | (brak) | `a ** b` |
| i / lub / nie | `&&` `\|\|` `!` | `and` `or` `not` |
| prawda | 1 (każde niezero) | `True` |
| warunek | `if (w) {...} else {...}` | `if w:` / `else:` + wcięcia |
| wyrażenie warunkowe | `w ? A : B` | `A if w else B` |
| pętla | `while (w) {...}`, `for (i=0; i<n; i++)` | `while w:`, `for i in range(n):` |
| tablica | `int t[5];` indeksy 0..4 | `t = [0]*5` |
| rozmiar | `sizeof t` = **bajty** (int: 4) | `len(t)` = liczba elementów |
| funkcja | `int f(int a){ return a; }` | `def f(a): return a` |

Priorytety (od najwyższego): `()` → `**` → `-x`, `!` → `* / // %` → `+ -` → `< > <= >=` → `== !=` → `&& and` → `|| or` → `?:`.

## 1.16. Trening

Wszystkie odpowiedzi sprawdzone uruchomieniem (gcc / python3); skrypty: `_work/check/01/trening/`. W zadaniach w C pomijamy `#include <stdio.h>` — zakładaj, że jest.

### Rozgrzewka

**Zadanie 1.** Co wypisze program w C?

```c
int main(void){ printf("%d %d %d\n", 17/5, 17%5, 2+3*4-6/4); return 0; }
```

<details><summary>Rozwiązanie</summary>

- `17/5` — oba int, dzielenie całkowite: 3 (bo 3·5 = 15 ≤ 17).
- `17%5` — reszta: 17 − 15 = 2.
- `2+3*4-6/4`: najpierw `3*4 = 12` i `6/4 = 1` (całkowite!), potem od lewej `2 + 12 - 1 = 13`.

Odp.: **`3 2 13`**

</details>

**Zadanie 2.** Co wypisze program w Pythonie?

```python
print(17//5, 17/5, 17%5, 2**3*2)
```

<details><summary>Rozwiązanie</summary>

- `17//5` = 3 (całkowite),
- `17/5` = 3.4 (w Pythonie `/` jest zawsze ułamkowe),
- `17%5` = 2,
- `2**3*2`: potęga pierwsza: 8, potem `8*2 = 16`.

`print` rozdziela spacjami. Odp.: **`3 3.4 2 16`**

</details>

**Zadanie 3.** Co wypisze program w C?

```c
int main(void){ printf("%d %d %d\n", -7/2, -7%2, 7/-2); return 0; }
```

<details><summary>Rozwiązanie</summary>

C obcina w stronę zera. −7/2 = −3,5 → **−3**. Reszta z równości −7 = (−3)·2 + r → r = **−1**. 7/(−2) = −3,5 → **−3**.

Odp.: **`-3 -1 -3`**

</details>

**Zadanie 4.** To samo w Pythonie:

```python
print(-7//2, -7%2, 7//-2)
```

<details><summary>Rozwiązanie</summary>

Python zaokrągla w dół (do mniejszej liczby). −3,5 → **−4**. Reszta: −7 = (−4)·2 + r → r = **1**. 7//(−2): −3,5 → **−4**.

Odp.: **`-4 1 -4`** (porównaj z zad. 3!)

</details>

**Zadanie 5.** Co wypisze program w C?

```c
int main(void){ int x=5; x+=3; x*=2; x-=x/3; printf("%d\n", x); return 0; }
```

<details><summary>Rozwiązanie</summary>

| instrukcja | x |
|---|---|
| `int x=5` | 5 |
| `x+=3` | 8 |
| `x*=2` | 16 |
| `x-=x/3` → `x = 16 - 16/3 = 16 - 5` | 11 |

Prawa strona `x/3` liczona jest z obecnym `x = 16`; 16/3 = 5 (całkowite). Odp.: **`11`**

</details>

**Zadanie 6.** Co wypisze program w C?

```c
int main(void){ int a=3, b=0; printf("%d %d %d %d\n", a&&b, a||b, !b, !a); return 0; }
```

<details><summary>Rozwiązanie</summary>

W C: 3 to prawda (niezero), 0 to fałsz. Wynik operatora logicznego to 1 albo 0.

- `a&&b`: prawda i fałsz → 0,
- `a||b`: prawda lub fałsz → 1,
- `!b`: nie fałsz → 1,
- `!a`: nie prawda → 0 (nie −3, nie 3!).

Odp.: **`0 1 1 0`**

</details>

**Zadanie 7.** Ile razy wykona się ciało pętli i co wypisze program?

```python
i = 0
n = 0
while i < 20:
    i += 3
    n += 1
print(n, i)
```

<details><summary>Rozwiązanie</summary>

`n` liczy obroty. Kolejne `i` po obrocie: 3, 6, 9, 12, 15, 18, 21. Po `i = 18` warunek 18 < 20 jest prawdziwy, więc jest jeszcze jeden obrót → 21; teraz 21 < 20 fałsz.

7 obrotów. Odp.: **`7 21`**

</details>

### Poziom testu

**Zadanie 8.** Co wypisze program?

```c
int main(void){
  int t[] = {4, 1, 3, 0, 2};
  int i = 0, k = 0;
  while (t[i] != 0){
    i = t[i];
    k++;
  }
  printf("%d %d\n", k, i);
  return 0; }
```

<details><summary>Rozwiązanie</summary>

Tablica: `t[0]=4, t[1]=1, t[2]=3, t[3]=0, t[4]=2`. Wartość w komórce to numer następnej komórki („skacz pod adres”).

| obrót | i przed | t[i] ≠ 0? | nowe i = t[i] | k |
|---|---|---|---|---|
| 1 | 0 | 4 ≠ 0 tak | 4 | 1 |
| 2 | 4 | 2 ≠ 0 tak | 2 | 2 |
| 3 | 2 | 3 ≠ 0 tak | 3 | 3 |
| — | 3 | 0 ≠ 0 nie | koniec | 3 |

Odp.: **`3 3`**

</details>

**Zadanie 9.** Co wypisze program?

```c
int main(void){
  int a[] = {1, 2, 3, 4, 5, 6};
  printf("%d %d %d\n", (int)sizeof a, (int)(sizeof a / sizeof a[0]), (int)sizeof a[0]);
  return 0; }
```

<details><summary>Rozwiązanie</summary>

(`(int)` to tylko zamiana typu wyniku `sizeof` na `int`, żeby pasował do `%d`.)

- `sizeof a` — cała tablica w bajtach: 6 × 4 = **24**,
- `sizeof a / sizeof a[0]` = 24 / 4 = **6** (liczba elementów),
- `sizeof a[0]` — jeden int = **4**.

Odp.: **`24 6 4`**

</details>

**Zadanie 10.** Jaką liczbę całkowitą trzeba podać, żeby program wypisał `OK`? Podaj wszystkie możliwości.

```c
int main(void){ int x; scanf("%d", &x);
  if (x/4 == 3 && x%4 != 0) printf("OK");
  return 0; }
```

<details><summary>Rozwiązanie</summary>

`x/4 == 3` w C (iloraz dodatni, więc `x` dodatnie): x = 4·3 + r, r ∈ {0, 1, 2, 3} → x ∈ {12, 13, 14, 15}. Drugi warunek `x%4 != 0` odrzuca 12 (reszta 0).

Odp.: **13, 14, 15** (brute force dla x od −1000 do 1000 to potwierdza).

</details>

**Zadanie 11.** Program w Pythonie wypisał `-2`. Jakie było wejście? Podaj wszystkie możliwości.

```python
x = int(input())
print(x//3 - x%3)
```

<details><summary>Rozwiązanie</summary>

Niech q = `x//3`, r = `x%3`. W Pythonie przy dzielniku 3 reszta r ∈ {0, 1, 2} (zawsze nieujemna!), a x = 3q + r. Warunek: q − r = −2, czyli q = r − 2.

| r | q = r − 2 | x = 3q + r | sprawdzenie |
|---|---|---|---|
| 0 | −2 | −6 | −6//3 = −2, −6%3 = 0 → −2 ✓ |
| 1 | −1 | −2 | −2//3 = −1, −2%3 = 1 → −2 ✓ |
| 2 | 0 | 2 | 2//3 = 0, 2%3 = 2 → −2 ✓ |

Odp.: **−6, −2, 2**

</details>

**Zadanie 12.** To samo w C — program wypisał `-2`. Jakie było wejście? Wszystkie możliwości.

```c
int main(void){ int x; scanf("%d", &x); printf("%d\n", x/3 - x%3); return 0; }
```

<details><summary>Rozwiązanie</summary>

W C reszta ma **znak x**: dla x ≥ 0 r ∈ {0, 1, 2}, dla x < 0 r ∈ {0, −1, −2}, a iloraz obcięty do zera. Warunek q − r = −2 → q = r − 2.

- x ≥ 0: q ≥ 0 wymaga r = 2, q = 0 → **x = 2** ✓.
- x < 0: r = 0 → q = −2 → x = −6 (−6/3 = −2, −6%3 = 0 ✓); r = −1 → q = −3 → x = 3·(−3) − 1 = −10 (−10/3 = −3, −10%3 = −1, −3 + 1 = −2 ✓); r = −2 → q = −4 → x = −14 (−14/3 = −4, −14%3 = −2, −4 + 2 = −2 ✓).
- x = −2 (dobre w Pythonie!) tu **nie** pasuje: −2/3 = 0, −2%3 = −2 → 0 + 2 = 2.

Odp.: **−14, −10, −6, 2**

</details>

**Zadanie 13.** Co wypisze program?

```c
int main(void){ printf("%d\n", 10 - 4 - 3 * 2 % 4 + 8 / 3 * 3); return 0; }
```

<details><summary>Rozwiązanie</summary>

Najpierw poziom `* / %`, od lewej w każdym kawałku:

- `3 * 2 % 4` = `(3*2) % 4` = 6 % 4 = **2**,
- `8 / 3 * 3` = `(8/3) * 3` = 2 · 3 = **6** (nie 8!).

Potem `+ -` od lewej: `10 - 4 - 2 + 6` = 6 − 2 + 6 = **10**.

Odp.: **`10`**

</details>

**Zadanie 14.** Co wypisze program w Pythonie?

```python
print(20 // 3 ** 2 * 5 % 4 + 7)
```

<details><summary>Rozwiązanie</summary>

1. `3 ** 2` = 9 (potęga najwyżej),
2. od lewej `20 // 9` = 2, `2 * 5` = 10, `10 % 4` = 2,
3. `2 + 7` = 9.

Odp.: **`9`**

</details>

**Zadanie 15.** Program NWD z wykładu dostał na wejściu `12` i `42`. Ile razy wykona się ciało pętli i co wypisze?

```python
a = int(input())
b = int(input())
while a != b:
    if a > b:
        a -= b
    else:
        b -= a
print(a)
```

<details><summary>Rozwiązanie</summary>

| obrót | a | b |
|---|---|---|
| start | 12 | 42 |
| 1 (b -= a) | 12 | 30 |
| 2 (b -= a) | 12 | 18 |
| 3 (b -= a) | 12 | 6 |
| 4 (a -= b) | 6 | 6 |

Warunek `6 != 6` fałsz. **4 obroty**, wypisze **`6`**.

</details>

**Zadanie 16.** Wersja „z resztą” z wykładu. Wejście: `30` i `72`. Ile obrotów pętli i co wypisze?

```python
a = int(input())
b = int(input())
while a > 0 and b > 0:
    if a > b:
        a = a % b
    else:
        b = b % a
print(a + b)
```

<details><summary>Rozwiązanie</summary>

| obrót | warunek | działanie | a | b |
|---|---|---|---|---|
| start | | | 30 | 72 |
| 1 | oba > 0 | 30 > 72? nie → b = 72 % 30 | 30 | 12 |
| 2 | oba > 0 | 30 > 12 → a = 30 % 12 | 6 | 12 |
| 3 | oba > 0 | 6 > 12? nie → b = 12 % 6 | 6 | 0 |
| — | b = 0 → fałsz | koniec | | |

`a + b` = 6 + 0. **3 obroty**, wypisze **`6`**.

</details>

**Zadanie 17.** Co wypisze program?

```c
int main(void){ int s = 0, k = 0;
  for (int i = 1; i <= 10; i += 3){ s += i; k++; }
  printf("%d %d\n", s, k); return 0; }
```

<details><summary>Rozwiązanie</summary>

i = 1, 4, 7, 10 (wszystkie ≤ 10), następne 13 już nie. s = 1 + 4 + 7 + 10 = 22, k = 4.

Odp.: **`22 4`**

</details>

**Zadanie 18.** Co wypisze program?

```c
int main(void){ int a=2, b=3, c=0;
  printf("%d %d %d\n", a>b || b>c && c, a<b && !c, a+b>4 == 1); return 0; }
```

<details><summary>Rozwiązanie</summary>

1. `a>b || b>c && c` — `&&` silniejsze niż `||`, więc `a>b || (b>c && c)`. `a>b` = 2>3 = 0. `b>c` = 1, `c` = 0 → `1 && 0` = 0. `0 || 0` = **0**.
2. `a<b && !c` = 1 && 1 = **1**.
3. `a+b>4 == 1` — kolejność: `+`, potem `>`, potem `==`: `(5 > 4) == 1` → `1 == 1` → **1**.

Odp.: **`0 1 1`**

</details>

**Zadanie 19.** Jaką liczbę całkowitą trzeba podać, żeby program wypisał `YES`? (Podaj wszystkie, przy których program nie kończy się błędem.)

```python
F = [0]*10
F[0] = 2
F[1] = 1
for i in range(2, 10):
    F[i] = F[i-1] + F[i-2]
n = int(input())
if F[n] == 3*n + 2:
    print("YES")
```

<details><summary>Rozwiązanie</summary>

`range(2, 10)` to i = 2…9. Tablica:

| n | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| F[n] | 2 | 1 | 3 | 4 | 7 | 11 | 18 | 29 | 47 | 76 |
| 3n+2 | **2** | 5 | 8 | 11 | 14 | 17 | 20 | 23 | 26 | 29 |

Równość tylko dla n = 0. Pułapki: F[7] = 29 i 3·9+2 = 29 — ale to **różne** n! W Pythonie działają też indeksy ujemne −10…−1 (np. F[−1] = 76), ale wtedy 3n + 2 < 0, a F jest dodatnie — nie pasuje. Dla n ≥ 10 lub n < −10 — `IndexError`.

Odp.: **`0`**

</details>

**Zadanie 20.** Co wypisze program?

```c
int f(int a, int b){
  while (b > 0){
    a = a*10 + b%10;
    b /= 10;
  }
  return a; }
int main(void){ printf("%d %d\n", f(0, 1230), f(5, 46)); return 0; }
```

<details><summary>Rozwiązanie</summary>

`b%10` to ostatnia cyfra `b`, `b /= 10` ją odcina. Cyfry są „doklejane” do `a` od końca.

f(0, 1230):

| obrót | b%10 | a | b |
|---|---|---|---|
| start | | 0 | 1230 |
| 1 | 0 | 0 | 123 |
| 2 | 3 | 3 | 12 |
| 3 | 2 | 32 | 1 |
| 4 | 1 | 321 | 0 |

f(5, 46): a = 5·10 + 6 = 56, b = 4; a = 560 + 4 = 564, b = 0.

Odp.: **`321 564`** (zero z 1230 „znika”, bo 0·10 + 0 = 0).

</details>

### Trudniejsze

**Zadanie 21.** (w stylu Testu 2022) Co wypisze program? Która z wypisanych liczb nie jest liczbą elementów tablicy?

```c
int mem[] = {2, 5, 1, -3, 7, 0, 4, -1, 9, 6};
int f(int s){
  int adr = 0, r;
  while (adr < sizeof mem){
    r = mem[adr];
    if (r < 0)
      r = -r;
    else if (r >= s)
      return adr;
    adr += r + 1; }
  return -1; }
int main(void){ printf("%d %d %d\n", f(4), f(3), (int)sizeof mem); return 0; }
```

<details><summary>Rozwiązanie</summary>

| indeks | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| mem | 2 | 5 | 1 | −3 | 7 | 0 | 4 | −1 | 9 | 6 |

f(4):

| adr | r | decyzja | nowe adr |
|---|---|---|---|
| 0 | 2 | 2 ≥ 4? nie | 0+2+1 = 3 |
| 3 | −3 → 3 | (ujemne, przeskok) | 3+3+1 = 7 |
| 7 | −1 → 1 | przeskok | 7+1+1 = 9 |
| 9 | 6 | 6 ≥ 4 tak | `return 9` |

f(3): identyczna droga (2 < 3), w adr 9: 6 ≥ 3 → **9**. Zauważ: komórki 1, 2, 4, 5, 6, 8 są „w środku bloków” i nigdy nie są czytane jako nagłówki.

`sizeof mem` = 10 · 4 = **40** — to liczba bajtów, nie elementów (elementów jest 10). Gdyby szukać `f(7)`, w adr 9 mamy 6 < 7, adr = 16, i warunek `16 < 40` przepuszcza czytanie **poza tablicą** — wynik nieprzewidywalny. Dlatego pytamy tylko o f(4) i f(3).

Odp.: **`9 9 40`**; 40 to bajty.

</details>

**Zadanie 22.** Dla jakich liczb całkowitych na wejściu program wypisze `4`? Podaj wszystkie.

```python
n = int(input())
k = 0
while n > 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = n - 1
    k += 1
print(k)
```

<details><summary>Rozwiązanie</summary>

Pracujemy **od końca**: pętla kończy się na n = 1 (dla n ≤ 1 pętla nie rusza: k = 0). Krok wstecz: do liczby m mogliśmy dojść z 2m (było parzyste i podzielone) albo z m + 1, ale tylko jeśli m + 1 jest **nieparzyste** (czyli m parzyste).

| k | liczby, które dochodzą do 1 w k krokach |
|---|---|
| 0 | 1 |
| 1 | 2 |
| 2 | 4, 3 |
| 3 | 8, 6, 5 |
| 4 | 16, 12, 10, 7, 9 |

(Z 4: 8 i 5; z 3: 6 (3+1 = 4 parzyste — nie); z 8: 16 i 9; z 6: 12 i 7; z 5: 10 (5+1 = 6 parzyste — nie).)

Odp.: **7, 9, 10, 12, 16** (brute force potwierdza; liczby ≤ 1 dają 0).

</details>

**Zadanie 23.** Co wypisze program w C? Co by się stało w Pythonie z `x //= 3` zamiast `x /= 3`?

```c
int main(void){ int x = -17, k = 0;
  while (x != 0){ x /= 3; k++; }
  printf("%d\n", k); return 0; }
```

<details><summary>Rozwiązanie</summary>

C (obcinanie do zera): −17/3 = −5,67 → −5; −5/3 → −1; −1/3 = −0,33 → 0. Trzy obroty, odp.: **`3`**.

Python: −17//3 = −6; −6//3 = −2; −2//3 = −1 (−0,67 w dół!); −1//3 = −1; −1//3 = −1… `x` nigdy nie będzie 0 — **pętla nieskończona**.

</details>

**Zadanie 24.** Co wypisze program?

```c
int t[6] = {3, 1, 4, 1, 5, 8};
int g(int i){ return t[i] % 2 == 0 ? t[i] / 2 : t[i] * 3; }
int main(void){ int s = 0;
  for (int i = 0; i < 6; i += 2) s += g(i) - g(i+1);
  printf("%d\n", s); return 0; }
```

<details><summary>Rozwiązanie</summary>

`g(i)`: parzysty element → połowa, nieparzysty → razy 3.

| i | g(i) | g(i+1) | s |
|---|---|---|---|
| 0 | t[0]=3 → 9 | t[1]=1 → 3 | 6 |
| 2 | t[2]=4 → 2 | t[3]=1 → 3 | 6 + (−1) = 5 |
| 4 | t[4]=5 → 15 | t[5]=8 → 4 | 5 + 11 = 16 |

i = 6 nie spełnia `i < 6`. Odp.: **`16`**

</details>

**Zadanie 25.** Program wczytał dwie cyfry `a` i `b` (od 1 do 9) i wypisał `21`. Jakie mogły być `a` i `b`? Wszystkie możliwości.

```c
int main(void){ int a, b; scanf("%d", &a); scanf("%d", &b);
  printf("%d\n", 10*(a/b) + a%b); return 0; }
```

<details><summary>Rozwiązanie</summary>

Reszta `a%b` < b ≤ 9, więc to jedna cyfra; `21` znaczy: `a/b = 2` i `a%b = 1`. Zatem a = 2b + 1 i reszta 1 < b, czyli b ≥ 2, a a ≤ 9 → b ≤ 4.

| b | a = 2b+1 | a/b | a%b |
|---|---|---|---|
| 2 | 5 | 2 | 1 ✓ |
| 3 | 7 | 2 | 1 ✓ |
| 4 | 9 | 2 | 1 ✓ |

(b = 1 odpada: a = 3 daje 3/1 = 3, 3%1 = 0 → 30.) Odp.: **(a, b) = (5, 2), (7, 3), (9, 4)**.

</details>
