# 10. Testy z lat ubiegłych — arkusze do samodzielnego rozwiązania

Tu są **wszystkie dawne testy** (zerówki 2022–2025 i dwa egzaminy) w takiej postaci, w jakiej je dostali studenci —
ale tylko zadania z tematów **1–9**, które obejmuje Twój test. Zadania z AWK, semaforów, SQL, gramatyk i drzew
decyzyjnych pominięto (były w programie innych lat).

> **Jak z tego korzystać.** Najpierw przerób rozdziały 01–09. Potem bierz **cały arkusz naraz**, rozwiązuj na
> kartce bez zaglądania do odpowiedzi (z notatkami obok, tak jak na teście) i dopiero na końcu rozwijaj
> „Odpowiedź”. Przy każdym zadaniu jest krótkie rozwiązanie i numer rozdziału, w którym to samo zadanie jest
> rozwiązane **krok po kroku**.

> **Na teście.** Ostatni test (2025-12-19) miał 7 zadań po 10 punktów. Każde zadanie ma jedną, krótką odpowiedź
> (liczba, kilka liczb, wartość rejestru w hex). Liczy się tylko wynik, więc **sprawdzaj rachunki** — jeden
> pominięty krok pętli i całe zadanie jest stracone.

Kolejność arkuszy: od najnowszego (najbardziej podobnego do Twojego testu) do najstarszego.

---

## Arkusz 1: Test 2025-12-19 (najnowszy — najważniejszy!)

### Zad. 1 (rekurencja, funkcja jako parametr — rozdział 05)

Jaki będzie wynik działania poniższego programu?

```python
def F(n):
    if n < 2: return 1
    else: return F(n-1) + F(n-2)
def Log(n, f):
    # n - number; f - function
    x=0
    while f(x+1) < n:
          x+= 1
    return x
print(Log(F(6), F))
```

<details><summary>Odpowiedź</summary>

**Odp.: 5**

`F` to ciąg Fibonacciego zaczynający się od jedynek: F(0)=1, F(1)=1, F(2)=2, F(3)=3, F(4)=5, F(5)=8, F(6)=13.
`Log(13, F)` zwiększa `x`, dopóki `F(x+1) < 13`: F(1)=1, F(2)=2, F(3)=3, F(4)=5, F(5)=8 są mniejsze od 13, więc `x`
dochodzi do 5. Dla `x=5` sprawdzamy F(6)=13 < 13 — fałsz, pętla się kończy, wynik 5.

</details>

### Zad. 2 (złożoność problemu — rozdział 07)

Problem podziału jednorodnego ciągu liczb jest zdefiniowany następująco: dany jest ciąg C, n takich samych liczb
naturalnych (na wejściu jest lista n liczb). Oto przykład danych wejściowych dla n=4: `33 33 33 33`.
Czy ciąg C można podzielić na dwie równe części, tzn. czy istnieją ciągi liczbowe A, B takie że:
- ciągi A, B są zbudowane z elementów ciągu C;
- łączna suma elementów w ciągach A, B jest równa sumie elementów w ciągu C;
- suma elementów ciągu A jest równa sumie elementów ciągu B?

Korzystając z notacji O() opisz pesymistyczną złożoność obliczeniową tego problemu.

<details><summary>Odpowiedź</summary>

**Odp.: O(n)**

Wszystkie liczby są takie same (np. c), więc podział jest możliwy dokładnie wtedy, gdy liczb jest parzyście
(albo c = 0). Wystarczy więc **przeczytać** wejście i policzyć elementy — to n kroków. Szybciej się nie da, bo
trzeba chociaż raz przejrzeć dane. Złożoność problemu = złożoność najlepszego algorytmu = O(n).
(Pułapka: ogólny problem podziału liczb jest trudny, ale tu liczby są **jednakowe**.)

</details>

### Zad. 3 (asembler 8086, `mul`, liczby ujemne — rozdział 03)

Dana jest następująca sekwencja instrukcji:

```asm
push dx
push cx
mov  ax, -17
mul  bx
push ax
mov  ax, bx
mul  bx
pop  cx
add  ax, cx
add  ax, 30
pop  cx
pop  dx
```

Przed jej wykonaniem w rejestrze BX była liczba naturalna mniejsza niż 32000, a po jej wykonaniu w rejestrze AX
było zero. Jaka mogła być początkowa wartość rejestru BX? Wszystkie możliwe wartości podaj w systemie
heksadecymalnym i oddziel je między sobą przecinkami. (Procesor 8086/80286; bierzemy pod uwagę wyłącznie
16-bitową zawartość AX; DX i flagi pomijamy.)

<details><summary>Odpowiedź</summary>

**Odp.: 2, F** (czyli 2 i 15 dziesiętnie)

Pierwsze `push dx`, `push cx` i ostatnie `pop cx`, `pop dx` tylko zachowują i odtwarzają rejestry. Środek liczy:
- `mov ax,-17`, `mul bx` → AX = −17·BX (młodsze 16 bitów), `push ax` odkłada to na stos;
- `mov ax,bx`, `mul bx` → AX = BX·BX;
- `pop cx` → CX = −17·BX; `add ax,cx` → AX = BX² − 17·BX; `add ax,30` → AX = BX² − 17·BX + 30.

AX = 0, gdy BX² − 17·BX + 30 = 0, czyli (BX − 2)(BX − 15) = 0 → BX = 2 albo BX = 15 = F szesnastkowo.
(Sprawdzone symulatorem dla wszystkich BX < 32000 — innych rozwiązań nie ma.)

</details>

### Zad. 4 (IEEE 754 i `union` — rozdział 08)

```c
#include <stdio.h>
int main(){
    union Real {
          float x;
          unsigned char y[4]; };
    union Real z;
    int K; scanf("%d", &K);
    z.x= 1.0/8 + 1.0/32 + 1.0/K;
    printf("%x, %x\n", z.y[2],z.y[3]);
    return 0; }
```

Po jego wykonaniu otrzymano poniższy wynik: `40, 3e`. Jaką liczbę podano na wejściu?

<details><summary>Odpowiedź</summary>

**Odp.: 32**

Bajty są w kolejności little-endian, więc `y[3]` to najstarszy bajt: liczba zaczyna się od `3e 40`, czyli bitów
`0 01111100 1000000…`. Znak 0 (plus), wykładnik 01111100₂ = 124 → 124 − 127 = −3, mantysa 1.1₂ = 1.5.
Wartość ≈ 1.5 · 2⁻³ = 0.1875. Ponieważ 1/8 + 1/32 = 0.15625, to 1/K ≈ 0.1875 − 0.15625 = 0.03125 = 1/32 → K = 32.
(Dla K = 31 wychodzi już `41, 3e`.)

</details>

### Zad. 5 (wskaźniki w C, dzielenie całkowite — rozdział 04)

Wynikiem wykonania poniższego programu była liczba 60. Jakie liczby mogły być na wejściu? Jeśli więcej niż jedna,
to oddziel je przecinkami.

```c
#include <stdio.h>
int main(){
    int A=3, B, *x=&A, *y=&B;
    scanf("%d", y);
    if (B/A == 2*A)
         B= 20;
    else *y= 1;
    printf("%d\n", (*x)*(*y));
    return 0; }
```

<details><summary>Odpowiedź</summary>

**Odp.: 18, 19, 20**

`x` wskazuje na A, `y` na B, więc `scanf("%d", y)` wpisuje liczbę do B, a `(*x)*(*y)` to A·B = 3·B.
Wynik 60 oznacza B = 20, a to się dzieje tylko w gałęzi `if` (w `else` B = 1 i wynik byłby 3).
Warunek: `B/3 == 6` w dzieleniu **całkowitym** — prawdziwy dla B = 18, 19, 20.

</details>

### Zad. 6 (wyrażenia regularne — rozdział 09)

Jaki będzie wynik działania poniższego programu?

```python
import sys
import re
count1, count2 = 0, 0
L= ["-37", "x1", ".5", "+1e1", "6+5"]
for w in L:
    if re.search("^[^0-7][0-7]+", w):
       count1 += 1
    if re.search("[+-][0-7]+$", w):
       count2 += 1
print(count1, ",", count2)
```

<details><summary>Odpowiedź</summary>

**Odp.: `4 , 2`**

Wzorzec 1: na początku znak **spoza** 0–7, a zaraz po nim co najmniej jedna cyfra 0–7.
`-37` tak, `x1` tak, `.5` tak, `+1e1` tak (`+1`), `6+5` nie (6 jest z zakresu 0–7) → 4.
Wzorzec 2: `+` albo `-`, potem cyfry 0–7 aż do końca napisu.
`-37` tak, `x1` nie, `.5` nie, `+1e1` nie (po `+1` jest `e`), `6+5` tak (`+5` na końcu) → 2.
`print` z przecinkami rozdziela argumenty spacjami: `4 , 2`.

</details>

### Zad. 7 (przerzutniki D i przebiegi czasowe — rozdział 02)

Dany jest układ cyfrowy jak poniżej. Jaka będzie wartość liczby 3-bitowej utworzonej przez wyjścia Y2, Y1, Y0
(Y2 jest bitem najbardziej znaczącym) w momencie t zaznaczonym na wykresie? Liczbę tę podaj dziesiętnie.
Przyjmij, że przerzutniki D są wyzwalane zboczem narastającym C, na początku Y2=Y1=Y0=0, a opóźnienia propagacji
pomijamy. Przebiegi sygnałów X i C są poniżej.

![Układ z trzema przerzutnikami D i przebiegi X, C (rysunek z testu)](img/10-t25_z7.png)

<details><summary>Odpowiedź</summary>

**Odp.: 5**

To rejestr przesuwający: przy każdym zboczu narastającym C bit X wchodzi do Y2, stary Y2 przechodzi do Y1, a stary
Y1 do Y0. Przed chwilą t jest 5 zboczy C; X w tych chwilach: 1, 1, 1, 0, 1.
Stany Y2Y1Y0: 100 → 110 → 111 → 011 → 101 = 5.

</details>

---

## Arkusz 2: Test 2024-12-19 (A)

### Zad. 1 (bramki Toffoli — rozdział 02)

Dla podanego układu bramek Toffoli (w wersji klasycznej) uzupełnij jego tabelę prawdy (kolumna Y dla
a, b = 00, 01, 10, 11).

![Dwie bramki Toffoli połączone szeregowo, trzecie wejście = 0 (rysunek z testu)](img/10-t24_z1.png)

<details><summary>Odpowiedź</summary>

**Odp.: Y = 0, 0, 0, 0** (zawsze 0)

Bramka Toffoli przepuszcza a i b bez zmian, a trzecią linię zamienia na `c XOR (a AND b)`. Po pierwszej bramce
linia dolna = 0 XOR ab = ab, po drugiej = ab XOR ab = 0. Dwa razy to samo XOR „kasuje się”.

</details>

### Zad. 2 (stos, `call`, SP — rozdział 04)

Jaka będzie heksadecymalna wartość rejestru AX po wykonaniu następującej sekwencji instrukcji:

```asm
   mov  dx, 8
   mov  bx, 4
   mov  ax, SP
   push ax
   call e
e: sub ax, SP
   mul bx
   add ax, dx
```

<details><summary>Odpowiedź</summary>

**Odp.: AX = 0018**

Niech na początku SP = v. `mov ax,SP` → AX = v. `push ax` zmniejsza SP o 2 (v−2), `call e` odkłada adres powrotu —
**4 bajty** (konwencja z wykładu) → SP = v−6. `sub ax,SP` → v − (v−6) = 6. `mul bx` → 6·4 = 24, DX = 0.
`add ax,dx` → 24 = 0018 szesnastkowo.

</details>

### Zad. 3 (regex na tekście programu — rozdział 09, wynik jak w rozdziale 04)

```python
import sys
import re
for line in sys.stdin:
    if re.search("[a-z]+[,]", line):
       print(line, end='')
```

Na wejście tego programu podano ciąg instrukcji asemblerowych z zad. 2 i otrzymano nowy ciąg instrukcji. Jaka
będzie heksadecymalna wartość rejestru AX po wykonaniu nowego ciągu instrukcji asemblerowych?

<details><summary>Odpowiedź</summary>

**Odp.: AX = 0008**

Program wypisuje tylko linie, w których są małe litery i zaraz po nich przecinek. Zostają: `mov dx, 8`, `mov bx, 4`,
`mov ax, SP`, `e: sub ax, SP`, `add ax, dx`. Znikają `push ax`, `call e`, `mul bx` (brak przecinka).
Teraz AX = SP, `sub ax,SP` → 0, `add ax,dx` → 8.

</details>

### Zad. 4 (schemat Hornera, zakres liczb double — rozdział 08)

Jaki będzie wynik działania poniższego programu?

```python
def p(x, n, a):
    if n==0: return a[0]
    else:
       return p(x, n-1, a)*x + a[n]
a=[1e300, 0, 0, 0, 0, 0, 0, 0, 0]
count= 0
while p(1e-50, 8, a) > 0:
      a[0]= a[0] / 1e150
      count+= 1
print(count)
```

<details><summary>Odpowiedź</summary>

**Odp.: 2**

`p` to schemat Hornera, więc p = a[0]·x⁸ = a[0]·10⁻⁴⁰⁰, liczone stopniowo (mnożenie przez 10⁻⁵⁰ osiem razy).
- a[0] = 10³⁰⁰ → wynik 10⁻¹⁰⁰ > 0 → a[0] = 10¹⁵⁰, count = 1;
- a[0] = 10¹⁵⁰ → wynik 10⁻²⁵⁰ > 0 → a[0] = 1, count = 2;
- a[0] = 1 → wynik powinien być 10⁻⁴⁰⁰, ale to mniej niż najmniejsza liczba typu double (ok. 5·10⁻³²⁴) →
  wychodzi **0** → pętla się kończy. Wynik 2.

</details>

### Zad. 5 (złożoność, kopiec max-heap — rozdział 07)

Sterta typu max-heap jest zaimplementowana za pomocą tablicy v, a zmienna Last wskazuje ostatni element (tak jak na
wykładzie). Funkcja znajduje minimalny element:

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

Opisz złożoność czasową tej funkcji za pomocą notacji duże O, przyjmując, że argumentem jest liczba elementów na
stercie określona wartością parametru Last.

<details><summary>Odpowiedź</summary>

**Odp.: O(Last)** (uznawano też O(Last/2), O(0.5·Last))

Pętla `while` podwaja Left, więc wykonuje się ok. log₂(Last) razy. Pętla `for` przegląda liście — od Left do Last,
czyli mniej więcej połowę elementów (ok. Last/2). Razem O(log Last + Last/2) = O(Last).

</details>

---

## Arkusz 3: Test 2023-12-21, grupa A

### Zad. 1 (IEEE 754 i `union` — rozdział 08)

```c
#include <stdio.h>
int main(){
    union Real {
          float x;
          unsigned char y[4]; };
    union Real z;
    scanf("%f", &z.x);
    z.x /= 2;
    printf("%x, %x, %x, %x\n",
           z.y[0],z.y[1],z.y[2],z.y[3]);}
```

Po jego wykonaniu otrzymano następujący wynik: `0, 0, 20, 3f`. Jaka liczba była na wejściu?

<details><summary>Odpowiedź</summary>

**Odp.: 1.25**

Od najstarszego bajtu: `3f 20 00 00` = `0 01111110 0100000…`. Wykładnik 126 − 127 = −1, mantysa 1.01₂ = 1.25.
Po dzieleniu było 1.25 · 2⁻¹ = 0.625, więc na wejściu 0.625 · 2 = 1.25.

</details>

### Zad. 2 (rekurencyjne `call`/`ret`, SP — rozdział 04)

Jaka będzie heksadecymalna wartość rejestru SI po wykonaniu następującej sekwencji instrukcji (wykonanie zaczyna się
od instrukcji o etykiecie `_start`)?

```asm
f:   cmp cx, 0
     jg  els
     sub si, sp
     ret
els: sub cx, 1
     call f
     mov dx, ax
     add dx, bx
     mov ax, bx
     mov bx, dx
     ret
_start:
     mov cx, 5
     mov ax, 1
     mov bx, 1
     mov si, sp
     call f
     printReg si
```

<details><summary>Odpowiedź</summary>

**Odp.: SI = 0018**

SI zapamiętuje początkowe SP. Funkcja `f` woła samą siebie, zmniejszając CX, aż CX = 0 — wtedy liczy `SI − SP`.
Aktywnych wywołań jest wtedy 6 (dla CX = 5, 4, 3, 2, 1, 0), każde `call` zajmuje 4 bajty stosu → SP = v − 24.
SI = v − (v − 24) = 24 = 18 szesnastkowo. Reszta funkcji (Fibonacci w AX, BX) nie zmienia SI.

</details>

### Zad. 3a (złożoność — rozdział 07)

Za pomocą notacji „duże O” opisz — w możliwie najprostszy sposób — liczbę cyfr dziesiętnych, n, potrzebnych do
zapisania liczby naturalnej K.

<details><summary>Odpowiedź</summary>

**Odp.: n jest O(log K)** — liczba cyfr to ⌊log₁₀ K⌋ + 1.

</details>

### Zad. 3b (złożoność algorytmu — rozdział 07)

```python
def GCD(a, b):
    while a != b:
       if a > b: a-= b
       else:     b-= a
    return a
```

Zakładając, że danymi wejściowymi są liczby naturalne dodatnie i każda z nich ma maksymalnie n cyfr dziesiętnych,
opisz złożoność czasową najgorszego przypadku funkcji GCD w zależności od n (notacja „duże O”).

<details><summary>Odpowiedź</summary>

**Odp.: O(10ⁿ)**

Najgorszy przypadek: a = 99…9 (n dziewiątek, ok. 10ⁿ), b = 1. Wtedy pętla odejmuje 1 prawie 10ⁿ razy.
Złożoność liczymy względem **liczby cyfr** n, a nie wartości liczby — dlatego wychodzi wykładniczo.

</details>

### Zad. 5 (przerzutniki D i bramki — rozdział 02)

Dany jest następujący układ cyfrowy. W momencie t₀ wartości sygnałów G, Q0, Q1, Q2 są równe zeru. Jaka będzie
wartość sygnałów Q0, Q1, Q2 w momencie t₂? Dla uproszczenia przyjmij, że czas propagacji sygnału dla przerzutnika
typu D (od zmiany na wejściu CL do zmiany na wyjściu Q) jest dłuższy niż czas propagacji sygnału dla sekwencji
bramek NOT-AND.

![Układ z trzema przerzutnikami D, przebieg G (rysunek z testu, grupa A)](img/10-t23a_z5.png)

<details><summary>Odpowiedź</summary>

**Odp.: Q0 = 0, Q1 = 1, Q2 = 1**

Pełna analiza (które zegary dostają zbocze i jakie są wtedy wejścia D) — rozdział 02.

</details>

### Zad. 6 (rekurencja, funkcja jako parametr — rozdział 05)

Jaki wynik da poniższy program?

```python
def f(n, k, g):
    if n > 2:
      return f(n-k, k, g) + f(n-g(1,1,g), k, g)
    else: return 2
print(f(5, 1, f))
```

<details><summary>Odpowiedź</summary>

**Odp.: 10**

`g` to sama funkcja `f`, a `g(1,1,g)` = f(1, 1, f) = 2 (bo 1 ≤ 2). Zatem dla n > 2: f(n) = f(n−1) + f(n−2),
a dla n ≤ 2: f(n) = 2. f(3) = 2 + 2 = 4, f(4) = 4 + 2 = 6, f(5) = 6 + 4 = 10.

</details>

---

## Arkusz 4: Test 2023-12-21, grupa B

Zadania 3a i 3b są takie same jak w grupie A (odpowiedzi: O(log K) oraz O(10ⁿ)).

### Zad. 1 (IEEE 754 — rozdział 08)

Program jak w grupie A (`scanf("%f")`, `z.x /= 2`, wypisanie `y[0]..y[3]`). Otrzymano wynik: `0, 0, 20, 40`.
Jaka liczba była na wejściu?

<details><summary>Odpowiedź</summary>

**Odp.: 5**

`40 20 00 00` = `0 10000000 0100000…` → wykładnik 128 − 127 = 1, mantysa 1.25 → 2.5. Przed dzieleniem: 5.

</details>

### Zad. 2 (rekurencyjne `call`/`ret` — rozdział 04)

Ta sama sekwencja co w grupie A, ale w `_start` jest `mov cx, 3`. Jaka będzie wartość SI?

<details><summary>Odpowiedź</summary>

**Odp.: SI = 0010**

Aktywnych wywołań przy CX = 0: 4 (CX = 3, 2, 1, 0) → 4 · 4 = 16 bajtów = 10 szesnastkowo.

</details>

### Zad. 5 (przerzutniki D — rozdział 02)

Inny układ niż w grupie A (te same założenia, ten sam przebieg G). Jaka będzie wartość Q0, Q1, Q2 w momencie t₂?

![Układ z przerzutnikami D, grupa B (rysunek z testu)](img/10-t23b_z5.png)

<details><summary>Odpowiedź</summary>

**Odp.: Q0 = 1, Q1 = 1, Q2 = 0** — pełna analiza w rozdziale 02.

</details>

### Zad. 6 (rekurencja — rozdział 05)

Jak w grupie A, ale w gałęzi `else` jest `return 3`.

<details><summary>Odpowiedź</summary>

**Odp.: 12**

Pułapka: teraz `g(1,1,g)` = 3, więc drugie wywołanie to f(n−3)! Dla n > 2: f(n) = f(n−1) + f(n−3), a dla
n ≤ 2: f(n) = 3 (także dla n = 0 i ujemnych). f(3) = f(2) + f(0) = 6, f(4) = f(3) + f(1) = 9,
f(5) = f(4) + f(2) = 12.

</details>

---

## Arkusz 5: Test 2022-12-15 (A)

### Zad. 1 (tablica prawdy układu — rozdział 02)

Uzupełnij tablicę prawdy (kolumna Z dla X, Y = 00, 01, 10, 11) dla podanego układu:

![Układ bramek AND/OR/NOT z wejściami X, Y i wyjściem Z (rysunek z testu)](img/10-t22_z1.png)

<details><summary>Odpowiedź</summary>

**Odp.: Z = 0, 0, 0, 1** (czyli Z = X AND Y). Analiza bramka po bramce — rozdział 02.

</details>

### Zad. 2 (asembler: skoki, `call` — rozdziały 03 i 04)

Początkowo AX = 21, BX = 28 (dziesiętnie). Jaki będzie wynik działania poniższej sekwencji instrukcji asemblera?
(Tekst po średniku to komentarz — procesor go pomija.)

```asm
whi: cmp ax, bx
     je  fin
     jle els
     sub ax, bx ; mov ax, 5
     call od
     mov ax, 2
     mov bx, 2
     jmp whi
els: sub bx, ax ; mov bx, 5
 od: call whi
     mov ax, 3
     mov bx, 3
     jmp whi
fin: printReg ax
     printReg bx
     return0
```

<details><summary>Odpowiedź</summary>

**Odp.: ax = 0007, bx = 0007**

To algorytm Euklidesa przez odejmowanie (NWD). `call od` i `call whi` tylko odkładają adresy powrotu na stos —
żadna instrukcja `ret` się nie wykona, więc linie `mov ax, 2`, `mov ax, 3` itd. **nigdy** nie są wykonywane.
Pary (AX, BX): (21, 28) → (21, 7) → (14, 7) → (7, 7) → równe, skok do `fin`. NWD(21, 28) = 7.

</details>

### Zad. 3 (rekurencja, funkcja jako parametr — rozdział 05)

Jaki będzie wynik działania poniższego programu?

```python
def f(x, d, a):
    if d <= x:
       c= 0
       while x % d == 0:
             c+= 1
             x //= d
       a(c, end="  ")
       f(x, d+1, a)
f(120, 2, print)
```

<details><summary>Odpowiedź</summary>

**Odp.: `3  1  0  1`**

`a` to funkcja `print`. Program dla kolejnych d liczy, ile razy d dzieli x (i dzieli). 120 = 2³ · 3 · 5:
d = 2 → 3 (x = 15), d = 3 → 1 (x = 5), d = 4 → 0, d = 5 → 1 (x = 1), d = 6 > 1 → koniec.

</details>

### Zad. 5 (tablice w C, `sizeof` — rozdział 01)

Jaki będzie wynik działania poniższego programu napisanego w języku C?

```c
#include <stdio.h>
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

<details><summary>Odpowiedź</summary>

**Odp.: 5**

adr = 0: r = −1 → r = 1, adr = 2. adr = 2: r = 2 (< 3), adr = 5. adr = 5: r = 3 ≥ 3 → `return 5`.
(Uwaga: `sizeof mem` to liczba **bajtów** = 14 · 4 = 56, a nie 14 elementów — tu nie ma to wpływu, bo funkcja kończy
się wcześniej.)

</details>

---

## Arkusz 6: Egzamin 2024-02-07

### Zad. 1 (IEEE 754 — rozdział 08)

```c
#include <stdio.h>
int main(){
    union Real {
          float x;
          unsigned char y[4]; };
    union Real z;
    scanf("%f", &z.x);
    z.x -= 3;
    printf("%x, %x, %x, %x\n",
           z.y[3],z.y[2],z.y[1],z.y[0]);}
```

Po jego wykonaniu otrzymano następujący wynik: `40, 80, 0, 0`. Jaka liczba była na wejściu?

<details><summary>Odpowiedź</summary>

**Odp.: 7**

Tu bajty wypisano **od najstarszego** (`y[3]` pierwszy): `40 80 00 00` = `0 10000001 0000000…` → wykładnik
129 − 127 = 2, mantysa 1.0 → 4.0. Przed odjęciem 3: 4 + 3 = 7.

</details>

### Zad. 2 (`call`/`ret`/`pop`, SP — rozdział 04)

Jaka będzie heksadecymalna wartość rejestru AX po wykonaniu następującej sekwencji instrukcji (wykonanie zaczyna się
od instrukcji o etykiecie `_start`)?

```asm
f: sub  ax, sp
   pop  bx
   pop  bx
   sub  ax, 1
   ret
   printReg ax
   return0
e:
   call f
   add  ax, 5
   ret
_start:
   mov  dx, 2
   mov  ax, sp
   call e
   mul  dx
   add  ax, dx
   printReg ax
   return0
```

<details><summary>Odpowiedź</summary>

**Odp.: AX = 000E** (14 dziesiętnie)

SP = v na początku, AX = v. `call e` → SP = v−4; `call f` → SP = v−8. `sub ax,sp` → AX = 8. Dwa `pop bx`
(po 2 bajty) zdejmują adres powrotu do `e` → SP = v−4. `sub ax,1` → 7. `ret` zdejmuje teraz adres powrotu do
`_start` — wracamy od razu za `call e`, a `add ax,5` w `e` **nigdy się nie wykona**. `mul dx` → 7·2 = 14, DX = 0;
`add ax,dx` → 14 = 000E.

</details>

### Zad. 4 (multipleksery i przerzutnik D — rozdział 02)

Poniższy układ cyfrowy zawiera dwa multipleksery. Każdy z nich ma po 2 wejścia danych D0 i D1 odpowiadające
wartościom 0 i 1 na linii adresowej. Początkowa wartość sygnału Y (z wyjścia przerzutnika typu D) jest równa zeru.
Jakie wartości mają mieć sygnały wejściowe A, B, C, aby wartością Y było 1?

![Dwa multipleksery 2→1 i przerzutnik D (rysunek z egzaminu)](img/10-e1_z4.png)

<details><summary>Odpowiedź</summary>

**Odp.: A = 1, B = 0, C = 1** — analiza w rozdziale 02.

</details>

### Zad. 6 (kopiec — rozdział 06)

Na wejście poniższego programu podano 16 pierwszych liczb Fibonacciego w kolejności od największej do najmniejszej.
Jaki będzie wynik działania tego programu?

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

<details><summary>Odpowiedź</summary>

**Odp.: 15**

Liczby przychodzą od największej, więc każda nowa jest ≤ od swojego ojca w kopcu: pętla wykonuje jeden obrót
(`Count += 1`), od razu `break`. Pierwszy element (son = 1) nie wchodzi do pętli wcale. 16 elementów → 15.

</details>

---

## Arkusz 7: Egzamin poprawkowy 2024-02-19

### Zad. 1 (multiplekser — rozdział 02)

Dany jest multiplekser jak na rysunku. Wpisz do tabelki
wartości Y w zależności od A1, A0 (A1A0 = 00, 01, 10, 11).

![Multiplekser 4→1 z wejściami D0–D3 połączonymi z A1 (rysunek z egzaminu)](img/10-ep_z1.png)

<details><summary>Odpowiedź</summary>

**Odp.: Y = 0, 0, 1, 1** (czyli Y = A1)

Multiplekser przepuszcza na Y wejście D o numerze A1A0. Na rysunku wejścia danych są połączone (linią z lewej strony)
z wejściem adresowym A1, więc cokolwiek multiplekser wybierze, dostaje wartość A1.

</details>

### Zad. 2 (tablice i `scanf` w C — rozdział 01)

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

<details><summary>Odpowiedź</summary>

**Odp.: 8**

F = 1, 1, 2, 3, 5, 8, 13, 21, 34, 55 (indeksy 0–9). Szukamy n, dla którego 3n + 10 = F[n]:
n = 8 → 3·8 + 10 = 34 = F[8]. Dla innych n z zakresu 0–9 równość nie zachodzi.

</details>

### Zad. 3a (asembler: `div` — rozdział 03)

Uzupełnij poniższą sekwencję instrukcji tak, by była równoważna instrukcji `ax %= 2` języka C (załóż, że wartością
ax są tylko liczby naturalne):

```asm
   push cx
   push dx
   mov  cx, 2
   sub  _________
   div  cx
   mov  ax, dx
   pop  dx
   pop  cx
```

<details><summary>Odpowiedź</summary>

**Odp.: `sub dx, dx`**

`div cx` dzieli 32-bitową liczbę DX:AX przez CX (iloraz → AX, reszta → DX). Żeby dzielić samo AX, trzeba
wyzerować DX — `sub dx, dx` (x − x = 0). Potem reszta z DX trafia do AX.

</details>

### Zad. 3b (asembler — rozdział 03)

Powyższe instrukcje można zastąpić jedną, która robi dokładnie to samo. Napisz ją.

<details><summary>Odpowiedź</summary>

**Odp.: `and ax, 1`**

Reszta z dzielenia przez 2 to ostatni bit liczby; `and ax, 1` zeruje wszystkie bity poza ostatnim.

</details>

### Zad. 5 (IEEE 754 w rejestrach, operacje bitowe — rozdział 08)

Para rejestrów DX:AX zawiera liczbę rzeczywistą reprezentowaną zgodnie ze standardem IEEE 754 (wykładnik jest
w rejestrze DX). Poniższa sekwencja instrukcji ma zmienić znak reprezentowanej liczby na przeciwny (np. −4.0 → 4.0):

```asm
   mov  bx, dx
   and  dx, 0x7FFF
   ???  bx, ******
   or   dx, bx
```

Jaką nazwę instrukcji należy wstawić w miejsce `???` i operand w miejsce `******`?

<details><summary>Odpowiedź</summary>

**Odp.: `xor bx, 0x8000`**

Bit znaku to najstarszy bit DX (0x8000). `and dx,0x7FFF` zeruje go w DX. `xor bx,0x8000` odwraca bit znaku w kopii
(BX), a pozostałe bity BX są takie same jak w DX. `or dx,bx` wstawia odwrócony znak, reszta się nie zmienia.

</details>
