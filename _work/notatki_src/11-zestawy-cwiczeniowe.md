# 11. Zestawy ćwiczeniowe — próbne testy

Tu jest **6 próbnych testów** po 7 zadań. Każdy zestaw jest ułożony tak jak prawdziwy test z 19.12.2025:
jedno zadanie z układów cyfrowych, jedno z asemblera, jedno z liczb zmiennoprzecinkowych, jedno z rekurencji itd.
Wszystkie zadania są **nowe** (nie ma ich w rozdziałach 01–10), a każda odpowiedź została sprawdzona uruchomieniem
programu (gcc, python3, symulator asemblera).

> **Jak z tego korzystać.**
> 1. Weź jeden zestaw, nastaw minutnik na **45 minut**.
> 2. Rozwiązuj na kartce, **z notatkami obok** (tak jak na teście), ale bez komputera i bez rozwijania odpowiedzi.
> 3. Po czasie sprawdź wyniki w tabelce „Klucz” na końcu zestawu. Licz 10 pkt za w pełni poprawną odpowiedź.
> 4. Przy każdym błędzie rozwiń rozwiązanie zadania i wróć do rozdziału podanego w nawiasie („rozdz. NN”).
> 5. Następnego dnia zrób kolejny zestaw. Cel: co najmniej 60/70.

> **Na teście.** Liczy się tylko wynik. Najczęstsze straty punktów: pominięty krok pętli, dzielenie całkowite
> (`7/2` to `3`), kolejność bajtów little-endian, zapomniany `push`/`call` przy liczeniu SP, `^` i `$` w regexach.

Umowy obowiązujące we wszystkich zestawach (jak na wykładzie):
- asembler: procesor 8086, rejestry 16-bitowe, `push`/`pop` zmieniają SP o 2, `call`/`ret` o 4; `mul r`: DX:AX = AX·r;
  `div r`: AX = (DX:AX) / r, DX = reszta; wartości rejestrów podajemy w hex (4 cyfry);
- C: Linux x86-64, `int` 32 bity, `short` 16 bitów, `float` w IEEE 754, kolejność bajtów little-endian;
- przerzutniki D wyzwalane zboczem narastającym zegara, na początku wszystkie wyjścia = 0, opóźnienia pomijamy;
  liczba Y2Y1Y0 — Y2 to bit najstarszy.

---

## Zestaw 1

### Zadanie 1.1 (rekurencja, funkcja jako parametr — rozdz. 05)

Jaki będzie wynik działania programu?

```python
def G(n, f):
    if n == 0:
        return 0
    return f(n) + G(n - 1, f)
def H(x):
    return x * x % 5
def K(x):
    return G(x, H) - x
print(G(6, H), G(3, K))
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: 11 9**

`G(n, f)` = f(n) + f(n−1) + … + f(1). H(1..6) = 1, 4, 4 (9 % 5), 1 (16 % 5), 0, 1 → suma 11.
K(1) = G(1,H) − 1 = 1 − 1 = 0, K(2) = (1+4) − 2 = 3, K(3) = (1+4+4) − 3 = 6 → G(3, K) = 6 + 3 + 0 = 9.

</details>

### Zadanie 1.2 (ile razy wykona się pętla, O() — rozdz. 07)

Co wypisze program dla wejścia `100`? Jaka jest jego złożoność czasowa względem n?

```c
#include <stdio.h>
int main(){
    int n, i, j, x = 0;
    scanf("%d", &n);
    for (i = 1; i < n; i = i * 2)
        for (j = 0; j < i; j++)
            x = x + 1;
    printf("%d\n", x);
    return 0; }
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: 127**

`i` przyjmuje wartości 1, 2, 4, 8, 16, 32, 64 (128 już nie jest < 100). Pętla wewnętrzna wykonuje się `i` razy:
1 + 2 + 4 + … + 64 = 127. Ogólnie suma 1 + 2 + … + 2^k < 2n, więc złożoność to **O(n)** (a nie O(n log n)!).

</details>

### Zadanie 1.3 (asembler, stos, liczby ujemne — rozdz. 03, 04)

Na początku SP = `1000h`. Jakie będą wartości AX i SP po wykonaniu instrukcji?

```asm
push dx
mov  bx, 20h
push bx
mov  ax, 3
push ax
pop  bx
mul  bx
pop  cx
sub  ax, cx
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: AX = FFE9, SP = 0FFE**

| instrukcja | AX | BX | CX | SP |
|---|---|---|---|---|
| `push dx` | | | | 0FFE |
| `mov bx,20h`, `push bx` | | 0020 | | 0FFC |
| `mov ax,3`, `push ax` | 0003 | | | 0FFA |
| `pop bx` | | 0003 | | 0FFC |
| `mul bx` | 0009 | | | |
| `pop cx` | | | 0020 | 0FFE |
| `sub ax,cx` | 9 − 32 = −23 | | | |

−23 w U2 na 16 bitach: 65536 − 23 = 65513 = `FFE9`. Jeden `push dx` nie ma pary, więc SP = 1000h − 2 = `0FFE`.

</details>

### Zadanie 1.4 (IEEE 754, `union` — rozdz. 08)

Co wypisze program?

```c
#include <stdio.h>
int main(){
    union Real { float x; unsigned char y[4]; } z;
    z.x = -6.5;
    printf("%x, %x\n", z.y[3], z.y[2]);
    return 0; }
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: c0, d0**

6.5 = 110.1₂ = 1.101₂ · 2². Znak 1, cecha 2 + 127 = 129 = 10000001₂, mantysa (bez jedynki) 101000…
Bity: `1 10000001 1010000…` → `1100 0000 1101 0000 …` = `C0 D0 00 00`. `y[3]` to najstarszy bajt (little-endian):
`c0`, potem `y[2]` = `d0`.

</details>

### Zadanie 1.5 (wskaźniki, dzielenie całkowite, jakie wejście — rozdz. 04, 01)

Program wypisał `20`. Jaka liczba naturalna była na wejściu?

```c
#include <stdio.h>
int main(){
    int A, B = 4, *p = &A, *q = &B;
    scanf("%d", p);
    *q = *p % B + *p / B;
    if (*q > A) A = *q;
    printf("%d\n", A + B);
    return 0; }
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: 16**

`p` wskazuje na A, więc liczba trafia do A; `q` wskazuje na B. Nowe B = A%4 + A/4 (liczone jeszcze ze starym B = 4).
Dla A ≥ 0 zawsze A%4 + A/4 ≤ A, więc `if` nic nie zmienia. Wynik = A + A%4 + A/4.
Szukamy 20: A = 15 → 15+3+3 = 21, A = 16 → 16+0+4 = **20**, A = 14 → 14+2+3 = 19, A = 17 → 22, a dla A ≥ 18 wynik
przekracza 20 (sprawdzone brute-force dla 0…2000), więc tylko 16.

</details>

### Zadanie 1.6 (wyrażenia regularne — rozdz. 09)

Jaki będzie wynik działania programu?

```python
import re
L = ["ab12", "a1b2", "12ab", "b-1", "aab", "x9"]
c1, c2 = 0, 0
for w in L:
    if re.search("^a*b", w):
        c1 += 1
    if re.search("[^a-z][a-z]*$", w):
        c2 += 1
print(c1, c2)
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: 3 5**

Wzorzec 1: od początku zero lub więcej `a`, potem `b`. Pasują `ab12`, `b-1` (zero liter `a`), `aab`. Nie: `a1b2`
(po `a` jest `1`), `12ab`, `x9` → 3.
Wzorzec 2: znak **nie**będący małą literą, potem same małe litery (może zero) do końca. `ab12` (`2`), `a1b2` (`2`),
`12ab` (`2ab`), `b-1` (`1`), `x9` (`9`) pasują; `aab` — same litery, brak znaku spoza a–z → 5.

</details>

### Zadanie 1.7 (bramki logiczne — rozdz. 02)

Układ ma wejścia A, B, C i wyjście Y. Bramka NAND dostaje A i B, bramka OR dostaje B i C, a ich wyjścia wchodzą do
bramki XOR, której wyjściem jest Y:  Y = (A NAND B) XOR (B OR C).
Dla jakich kombinacji wejść Y = 1? Każdą kombinację podaj jako liczbę 3-bitową ABC (A — bit najstarszy) dziesiętnie.

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: 0, 4, 6, 7**

| ABC | A NAND B | B OR C | Y |
|---|---|---|---|
| 000 | 1 | 0 | **1** |
| 001 | 1 | 1 | 0 |
| 010 | 1 | 1 | 0 |
| 011 | 1 | 1 | 0 |
| 100 | 1 | 0 | **1** |
| 101 | 1 | 1 | 0 |
| 110 | 0 | 1 | **1** |
| 111 | 0 | 1 | **1** |

</details>

### Klucz — zestaw 1

<details><summary>Pokaż klucz</summary>

| zad. | odpowiedź | rozdz. |
|---|---|---|
| 1.1 | 11 9 | 05 |
| 1.2 | 127, O(n) | 07 |
| 1.3 | AX = FFE9, SP = 0FFE | 03, 04 |
| 1.4 | c0, d0 | 08 |
| 1.5 | 16 | 04 |
| 1.6 | 3 5 | 09 |
| 1.7 | 0, 4, 6, 7 | 02 |

</details>

---

## Zestaw 2

### Zadanie 2.1 (klasy, listy, referencje — rozdz. 06)

Jaki będzie wynik działania programu?

```python
class Licznik:
    def __init__(self, k):
        self.k = k
        self.L = []
    def dodaj(self, x):
        if len(self.L) == self.k:
            self.L.pop(0)
        self.L.append(x)
    def suma(self):
        s = 0
        for e in self.L:
            s += e
        return s
a = Licznik(3)
b = a
for i in range(1, 7):
    a.dodaj(i * i)
b.dodaj(1)
print(a.suma(), len(b.L))
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: 62 3**

Obiekt pamięta tylko 3 ostatnie elementy (`pop(0)` usuwa najstarszy). Po pętli: `[16, 25, 36]`.
`b = a` **nie kopiuje** obiektu — `b` i `a` to ten sam obiekt. `b.dodaj(1)` → `[25, 36, 1]`, suma 62, długość 3.

</details>

### Zadanie 2.2 (kopiec — rozdz. 06)

Jaki będzie wynik działania programu?

```python
V = [0]
def Insert(e):
    V.append(e)
    son = len(V) - 1
    while son > 1 and V[son] > V[son // 2]:
        V[son], V[son // 2] = V[son // 2], V[son]
        son = son // 2
for e in [20, 50, 30, 70, 10, 60]:
    Insert(e)
print(V[1:])
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: [70, 50, 60, 20, 10, 30]**

To max-kopiec w tablicy od indeksu 1 (ojciec(i) = i//2).
- 20 → `[20]`; 50 > 20 → zamiana → `[50, 20]`; 30 < 50 → `[50, 20, 30]`;
- 70 na indeksie 4: ojciec 2 (20) → zamiana; ojciec 1 (50) → zamiana → `[70, 50, 30, 20]`;
- 10 na indeksie 5: ojciec 2 (50) — stop → `[70, 50, 30, 20, 10]`;
- 60 na indeksie 6: ojciec 3 (30) → zamiana; ojciec 1 (70) — stop → `[70, 50, 60, 20, 10, 30]`.

</details>

### Zadanie 2.3 (call/ret i SP — rozdz. 04)

Na początku SP = `1000h`. Jaką wartość SP wypisze `printReg sp` i jaka będzie wartość AX po dojściu do `return0`?

```asm
_start:
    mov  ax, 2
    mov  bx, 3
    push ax
    call f
    pop  cx
    add  ax, cx
    return0
f:  push bx
    call g
    pop  bx
    ret
g:  mul  bx
    printReg sp
    ret
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: SP = 0FF4, AX = 0008**

Do chwili `printReg sp` „wiszą”: `push ax` (2), `call f` (4), `push bx` (2), `call g` (4) → 12 = `Ch` bajtów:
1000h − Ch = `0FF4`. W `g`: AX = 2·3 = 6. Po powrotach `pop cx` zdejmuje odłożone 2, AX = 6 + 2 = 8.

</details>

### Zadanie 2.4 (rekurencja w C, liczba wywołań — rozdz. 05)

Co wypisze program?

```c
#include <stdio.h>
int licz = 0;
int f(int n) {
    licz++;
    if (n <= 1) return n;
    return f(n / 2) + f(n / 3) + 1;
}
int main(){
    int w = f(12);
    printf("%d %d\n", w, licz);
    return 0; }
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: 11 13**

Od dołu: f(0)=0, f(1)=1, f(2)=f(1)+f(0)+1=2, f(3)=f(1)+f(1)+1=3, f(4)=f(2)+f(1)+1=4, f(6)=f(3)+f(2)+1=6,
f(12)=f(6)+f(4)+1=11. Wywołania (drzewko): f(12); f(6), f(4); z f(6): f(3), f(2); z f(3): f(1), f(1); z f(2): f(1),
f(0); z f(4): f(2), f(1); z tego f(2): f(1), f(0) → razem 13.

</details>

### Zadanie 2.5 (IEEE 754, jakie wejście — rozdz. 08)

Po wykonaniu programu otrzymano `41, 28`. Jaką liczbę naturalną podano na wejściu?

```c
#include <stdio.h>
int main(){
    union Real { float x; unsigned char y[4]; } z;
    int K; scanf("%d", &K);
    z.x = K / 4.0 + 0.5;
    printf("%x, %x\n", z.y[3], z.y[2]);
    return 0; }
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: 40**

Najstarsze bajty `41 28` → `0 10000010 0101000…`: znak +, cecha 130 − 127 = 3, mantysa 1.0101₂ = 1.3125.
Wartość 1.3125 · 8 = 10.5 (dalsze bity mantysy w bajtach `y[1]`, `y[0]` nieznane, ale `y[2]` = `28` daje przedział
[10.5, 10.5625)). K/4 + 0.5 = 10.5 → K = 40; K = 41 daje 10.75 = `41 2c`. Brute-force 1…1000: tylko 40.

</details>

### Zadanie 2.6 (getchar, ASCII — rozdz. 09)

Co wypisze program, gdy na wejściu jest wiersz `a1-2b3` (zakończony Enterem)?

```c
#include <stdio.h>
int main(){
    int c, n = 0;
    while ((c = getchar()) != EOF) {
        if (c >= '0' && c <= '9') n = n * 10 + (c - '0');
        else if (c == '-') n = -n;
        else if (c >= 'a' && c <= 'z') putchar(c);
    }
    printf("[%d]\n", n);
    return 0; }
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: ab[-77]**

| znak | akcja | n |
|---|---|---|
| `a` | wypisz `a` | 0 |
| `1` | 0·10 + 1 | 1 |
| `-` | n = −n | −1 |
| `2` | −1·10 + 2 | −8 |
| `b` | wypisz `b` | −8 |
| `3` | −8·10 + 3 | −77 |
| `\n` | nic | −77 |

`c - '0'` zamienia kod ASCII cyfry na jej wartość.

</details>

### Zadanie 2.7 (przerzutniki D — rozdz. 02)

Układ ma trzy przerzutniki D ze wspólnym zegarem C. Ich wejścia to: D0 = X, D1 = Y0 XOR Y1, D2 = Y1 AND (NOT Y2).
W chwilach kolejnych sześciu zboczy narastających zegara wejście X ma wartości: 1, 1, 0, 1, 0, 0.
Jaka jest liczba Y2Y1Y0 (dziesiętnie) tuż po szóstym zboczu?

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: 6**

Na każdym zboczu wszystkie przerzutniki biorą wartości D policzone ze **starych** wyjść.

| zbocze | X | Y2 Y1 Y0 po zboczu |
|---|---|---|
| start | | 0 0 0 |
| 1 | 1 | 0 0 1 |
| 2 | 1 | 0 1 1 |
| 3 | 0 | 1 0 0 |
| 4 | 1 | 0 0 1 |
| 5 | 0 | 0 1 0 |
| 6 | 0 | 1 1 0 |

Np. zbocze 3: D2 = Y1 AND NOT Y2 = 1 AND 1 = 1, D1 = 1 XOR 1 = 0, D0 = X = 0 → 100. Wynik 110₂ = 6.

</details>

### Klucz — zestaw 2

<details><summary>Pokaż klucz</summary>

| zad. | odpowiedź | rozdz. |
|---|---|---|
| 2.1 | 62 3 | 06 |
| 2.2 | [70, 50, 60, 20, 10, 30] | 06 |
| 2.3 | SP = 0FF4, AX = 0008 | 04 |
| 2.4 | 11 13 | 05 |
| 2.5 | 40 | 08 |
| 2.6 | ab[-77] | 09 |
| 2.7 | 6 | 02 |

</details>

---

## Zestaw 3

### Zadanie 3.1 (rekurencja na liście — rozdz. 05)

Jaki będzie wynik działania programu?

```python
def P(L):
    if len(L) == 0:
        return 0
    if L[0] % 2 == 0:
        return L[0] + P(L[1:])
    return P(L[1:]) * 2
print(P([1, 2, 3, 4, 5]))
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: 20**

Od końca: P([]) = 0, P([5]) = 0·2 = 0, P([4,5]) = 4 + 0 = 4, P([3,4,5]) = 4·2 = 8, P([2,3,4,5]) = 2 + 8 = 10,
P([1,…]) = 10·2 = 20.

</details>

### Zadanie 3.2 (NWD przez odejmowanie, liczba kroków — rozdz. 07, 01)

Co wypisze program dla wejścia `100 7`? Jaka jest pesymistyczna złożoność względem liczby cyfr d danych?

```c
#include <stdio.h>
int main(){
    int a, b, k = 0;
    scanf("%d %d", &a, &b);
    while (a != b) {
        if (a > b) a = a - b;
        else b = b - a;
        k++;
    }
    printf("%d %d\n", a, k);
    return 0; }
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: 1 18**

Odejmujemy 7 od 100 aż do 2 (100 = 14·7 + 2): 14 kroków, (2, 7). Dalej: (2,5), (2,3), (2,1) — 3 kroki,
potem (1,1) — 1 krok. Razem 14 + 3 + 1 = 18, NWD = 1.
Dla (N, 1) pętla wykona się N − 1 razy, a N ma d cyfr, czyli N ≈ 10^d → złożoność **O(10^d)** (wykładnicza).

</details>

### Zadanie 3.3 (asembler, `div` — rozdz. 03)

Przed wykonaniem BX = `0064h`. Jakie będą wartości AX i DX po wykonaniu instrukcji?

```asm
mov ax, bx
mov dx, 0
mov cx, 7
div cx
add ax, dx
mov cx, ax
mul cx
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: AX = 0100, DX = 0000**

BX = 64h = 100. `div cx`: 100 / 7 → AX = 14, DX = 2 (reszta). AX = 14 + 2 = 16 = 10h. `mul cx`: DX:AX = 16·16 = 256
= `0000:0100`.

</details>

### Zadanie 3.4 (rekordy `struct`, wskaźniki — rozdz. 05)

Co wypisze program?

```c
#include <stdio.h>
struct punkt { int x, y; };
int main(){
    struct punkt T[3] = {{1, 5}, {4, 2}, {3, 3}};
    struct punkt *p = &T[1];
    struct punkt q = T[0];
    q.x = 9;
    p->y = p->y + T[2].x;
    (p + 1)->x = q.x + T[0].x;
    printf("%d %d %d\n", T[0].x, T[1].y, T[2].x);
    return 0; }
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: 1 5 10**

`q` to **kopia** T[0] — zmiana `q.x` nie zmienia T[0] (T[0].x zostaje 1). `p` wskazuje na T[1]:
T[1].y = 2 + 3 = 5. `p + 1` wskazuje na T[2]: T[2].x = 9 + 1 = 10.

</details>

### Zadanie 3.5 (błędy zaokrągleń `float` — rozdz. 08)

Co wypisze program?

```c
#include <stdio.h>
int main(){
    float x = 0;
    int n = 0;
    while (x != 1.0f && n < 100) {
        x = x + 0.1f;
        n++;
    }
    printf("%d\n", n);
    return 0; }
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: 100**

0.1 nie ma skończonego rozwinięcia dwójkowego, więc `0.1f` jest przybliżeniem, a błędy się sumują. Po 10 dodaniach
x ≈ 1.0000001, a nie dokładnie 1, więc warunek `x != 1.0f` jest cały czas prawdziwy i pętla kończy się dopiero na
`n < 100`. Wniosek: liczb rzeczywistych nie porównuj przez `==`/`!=`.

</details>

### Zadanie 3.6 (jakie wejście — rozdz. 01)

Na wejściu była liczba dwucyfrowa (10…99), a program wypisał `14`. Jakie liczby mogły być na wejściu?

```c
#include <stdio.h>
int main(){
    int n;
    scanf("%d", &n);
    printf("%d\n", n / 10 * 3 + n % 10 / 2);
    return 0; }
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: 44, 45**

n/10 = a (cyfra dziesiątek), n%10 = b (jedności); wynik = 3a + b/2 (dzielenie całkowite, b/2 ∈ {0…4}).
3a + b/2 = 14: a = 4 → b/2 = 2 → b = 4 lub 5; a = 3 → b/2 = 5 — niemożliwe (max 4); a ≥ 5 → za dużo.
Zatem 44 i 45.

</details>

### Zadanie 3.7 (multiplekser — rozdz. 02)

Multiplekser 4→1 ma wejścia sterujące S1 = A, S0 = B (S1 starszy) i wejścia danych: I0 = C, I1 = NOT C, I2 = 0,
I3 = 1. Dla jakich kombinacji ABC wyjście Y = 1? Podaj je jako liczby 3-bitowe ABC dziesiętnie.

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: 1, 2, 6, 7**

Multiplekser przepuszcza wejście o numerze S1S0 = AB.
- AB = 00 → Y = C → 1 dla C = 1 → ABC = 001 = 1;
- AB = 01 → Y = NOT C → 1 dla C = 0 → 010 = 2;
- AB = 10 → Y = 0;
- AB = 11 → Y = 1 → 110 = 6 i 111 = 7.

</details>

### Klucz — zestaw 3

<details><summary>Pokaż klucz</summary>

| zad. | odpowiedź | rozdz. |
|---|---|---|
| 3.1 | 20 | 05 |
| 3.2 | 1 18, O(10^d) | 07 |
| 3.3 | AX = 0100, DX = 0000 | 03 |
| 3.4 | 1 5 10 | 05 |
| 3.5 | 100 | 08 |
| 3.6 | 44, 45 | 01 |
| 3.7 | 1, 2, 6, 7 | 02 |

</details>

---

## Zestaw 4

### Zadanie 4.1 (funkcje jako parametry — rozdz. 05)

Jaki będzie wynik działania programu?

```python
def Zloz(f, g, x):
    return f(g(x))
def Podw(x):
    return 2 * x
def Nast(x):
    return x + 1
def Rep(f, n, x):
    while n > 0:
        x = f(x)
        n -= 1
    return x
print(Zloz(Podw, Nast, 5), Rep(Podw, 3, Nast(1)), Zloz(Nast, Podw, Rep(Nast, 2, 0)))
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: 12 16 5**

- `Zloz(Podw, Nast, 5)` = Podw(Nast(5)) = 2·6 = 12 (najpierw działa **wewnętrzna** funkcja g);
- `Rep(Podw, 3, 2)` = 2 → 4 → 8 → 16;
- `Rep(Nast, 2, 0)` = 2, potem Nast(Podw(2)) = 5.

</details>

### Zadanie 4.2 (ile razy wykona się instrukcja — rozdz. 07)

Co wypisze program? Jaka jest złożoność w notacji O() względem n?

```python
n = 20
cnt = 0
for i in range(n):
    j = i
    while j > 0:
        j = j // 2
        cnt += 1
print(cnt)
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: 69**

Dla danego i pętla `while` wykona się tyle razy, ile cyfr ma i w zapisie dwójkowym: i = 0 → 0; 1 → 1; 2–3 → 2
(2 liczby); 4–7 → 3 (4 liczby); 8–15 → 4 (8 liczb); 16–19 → 5 (4 liczby).
Suma: 1 + 4 + 12 + 32 + 20 = 69. Złożoność: n razy ok. log₂ n → **O(n log n)**.

</details>

### Zadanie 4.3 (asembler, pętla — rozdz. 03)

Jakie będą wartości AX i CX po wykonaniu instrukcji?

```asm
    mov cx, 5
    mov ax, 1
petla:
    add ax, ax
    add ax, cx
    dec cx
    jnz petla
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: AX = 00A1, CX = 0000**

| CX przed | AX = 2·AX + CX |
|---|---|
| 5 | 2 + 5 = 7 |
| 4 | 14 + 4 = 18 |
| 3 | 36 + 3 = 39 |
| 2 | 78 + 2 = 80 |
| 1 | 160 + 1 = 161 |

`dec cx` z 1 daje 0, `jnz` nie skacze. 161 = A1h.

</details>

### Zadanie 4.4 (przekazywanie przez wartość i przez wskaźnik — rozdz. 04)

Co wypisze program?

```c
#include <stdio.h>
void zamien1(int a, int b) { int t = a; a = b; b = t; }
void zamien2(int *a, int *b) { int t = *a; *a = *b; *b = t; }
void dodaj(int *a, int b) { *a = *a + b; b = 0; }
int main(){
    int x = 3, y = 8;
    zamien1(x, y);
    dodaj(&y, x);
    zamien2(&x, &y);
    dodaj(&x, y);
    printf("%d %d\n", x, y);
    return 0; }
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: 14 3**

`zamien1` dostaje kopie — nic nie zmienia (x=3, y=8). `dodaj(&y, x)`: y = 8 + 3 = 11 (`b = 0` zmienia tylko kopię).
`zamien2` działa na oryginałach: x = 11, y = 3. `dodaj(&x, y)`: x = 14.

</details>

### Zadanie 4.5 (bajty → liczba IEEE 754 — rozdz. 08)

Co wypisze program?

```c
#include <stdio.h>
int main(){
    union Real { float x; unsigned char y[4]; } z;
    z.y[0] = 0; z.y[1] = 0; z.y[2] = 0x20; z.y[3] = 0xc1;
    printf("%g\n", z.x);
    return 0; }
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: -10**

Little-endian: liczba to `C1 20 00 00` = `1100 0001 0010 0000 …`. Znak 1 (minus), cecha 10000010₂ = 130 → 3,
mantysa 1.01₂ = 1.25. Wartość −1.25 · 2³ = −10.

</details>

### Zadanie 4.6 (wyrażenia regularne, kropka — rozdz. 09)

Jaki będzie wynik działania programu?

```python
import re
L = ["a.b", "acb", "ab", "a..b", "abb", "a.bc"]
c1, c2 = 0, 0
for w in L:
    if re.search("^a.b$", w):
        c1 += 1
    if re.search("a\\.?b", w):
        c2 += 1
print(c1, c2)
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: 3 4**

Wzorzec 1: dokładnie 3 znaki: `a`, **dowolny znak**, `b` → `a.b`, `acb`, `abb` (3).
Wzorzec 2 (`a\.?b` — po `a` opcjonalna **prawdziwa kropka**, potem `b`): `a.b` tak, `acb` nie, `ab` tak,
`a..b` nie (dwie kropki), `abb` tak, `a.bc` tak → 4.

</details>

### Zadanie 4.7 (bramki Toffoli i CNOT, jakie wejście — rozdz. 02)

Sygnały a, b, c przechodzą kolejno przez trzy bramki:
1. Toffoli: sterujące a, b; c := c XOR (a AND b);
2. CNOT: sterujące c; a := a XOR c;
3. Toffoli: sterujące a, c; b := b XOR (a AND c).

Na wyjściu otrzymano a = 1, b = 0, c = 1. Jakie były wartości wejściowe a, b, c?

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: a=0, b=1, c=1**

Bramki są odwracalne — każda jest swoją odwrotnością, więc przechodzimy od końca: (1,0,1) → bramka 3 (a AND c = 1)
→ b = 1: (1,1,1) → bramka 2 (c = 1) → a = 0: (0,1,1) → bramka 1 (a AND b = 0) → bez zmian: **(0,1,1)**.
Sprawdzenie w przód: (0,1,1) → (0,1,1) → (1,1,1) → (1,0,1). ✓

</details>

### Klucz — zestaw 4

<details><summary>Pokaż klucz</summary>

| zad. | odpowiedź | rozdz. |
|---|---|---|
| 4.1 | 12 16 5 | 05 |
| 4.2 | 69, O(n log n) | 07 |
| 4.3 | AX = 00A1, CX = 0000 | 03 |
| 4.4 | 14 3 | 04 |
| 4.5 | -10 | 08 |
| 4.6 | 3 4 | 09 |
| 4.7 | a=0, b=1, c=1 | 02 |

</details>

---

## Zestaw 5

### Zadanie 5.1 (dziedziczenie — rozdz. 06)

Jaki będzie wynik działania programu?

```python
class Zwierze:
    def __init__(self, imie):
        self.imie = imie
    def glos(self):
        return "..."
    def przedstaw(self):
        return self.imie + ":" + self.glos()
class Pies(Zwierze):
    def glos(self):
        return "hau"
class Szczeniak(Pies):
    def glos(self):
        return Pies.glos(self) * 2
L = [Zwierze("A"), Pies("B"), Szczeniak("C")]
w = ""
for z in L:
    w = w + z.przedstaw() + " "
print(w)
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: A:... B:hau C:hauhau**

`przedstaw` jest odziedziczona, ale woła `self.glos()` — czyli metodę **klasy obiektu** (Pies → `hau`,
Szczeniak → `Pies.glos` razy 2 = `hauhau`). Na końcu jest jeszcze niewidoczna spacja.

</details>

### Zadanie 5.2 (Horner a liczba mnożeń — rozdz. 08, 07)

Co wypisze program?

```c
#include <stdio.h>
int mn = 0;
double Power(double x, int k) {
    double w = 1; int i;
    for (i = 0; i < k; i++) { w = w * x; mn++; }
    return w; }
double Wiel(double a[], int n, double x) {
    double s = 0; int i;
    for (i = 0; i <= n; i++) { s = s + a[i] * Power(x, i); mn++; }
    return s; }
double Horner(double a[], int n, double x) {
    double s = a[n]; int i;
    for (i = n - 1; i >= 0; i--) { s = s * x + a[i]; mn++; }
    return s; }
int main(){
    double a[] = {1, 2, 0, 1, 3, 1};
    double w1 = Wiel(a, 5, 2);
    int m1 = mn;
    mn = 0;
    double w2 = Horner(a, 5, 2);
    printf("%g %d %g %d\n", w1, m1, w2, mn);
    return 0; }
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: 93 21 93 5**

Wielomian 1 + 2x + x³ + 3x⁴ + x⁵ dla x = 2: 1 + 4 + 0 + 8 + 48 + 32 = 93.
`Wiel`: Power(x, i) robi i mnożeń, plus 1 mnożenie przez a[i]: (0+1+2+3+4+5) + 6 = 21 (rośnie jak n²).
`Horner`: jedno mnożenie na każdy z n = 5 obrotów pętli (O(n)).

</details>

### Zadanie 5.3 (asembler, jakie wejście — rozdz. 03)

Przed wykonaniem w BX była liczba naturalna mniejsza niż 1000, a po wykonaniu AX = 0. Jaka była wartość BX (hex)?

```asm
mov ax, bx
add ax, ax
add ax, bx
mul bx
sub ax, 4Bh
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: 5**

AX = 2·BX + BX = 3·BX, potem `mul bx` → 3·BX², potem − 4Bh = − 75. 3·BX² = 75 → BX² = 25 → BX = 5.
(Dla dużych BX iloczyn nie mieści się w 16 bitach i liczy się tylko młodsza część, ale symulator sprawdził wszystkie BX < 1000 — jedyne rozwiązanie to 5.)

</details>

### Zadanie 5.4 (rekurencja, kolejność wypisywania — rozdz. 05)

Co wypisze program?

```c
#include <stdio.h>
void R(int n) {
    if (n <= 0) return;
    printf("%d ", n);
    R(n - 2);
    printf("%d ", n % 3);
}
int main(){
    R(5);
    printf("\n");
    return 0; }
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: 5 3 1 1 0 2**

„W drodze w dół” wypisują się 5, 3, 1; R(−1) nic nie robi. „W drodze powrotnej” (od najgłębszego) wypisują się
1%3 = 1, 3%3 = 0, 5%3 = 2.

</details>

### Zadanie 5.5 (U2, przepełnienie typów — rozdz. 03, 08)

Co wypisze program?

```c
#include <stdio.h>
int main(){
    short s = -300;
    unsigned char c = 250;
    c = c + 10;
    printf("%hx %d %d\n", (unsigned short)s, c, (short)(s * 200));
    return 0; }
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: fed4 4 5536**

- −300 w U2 16-bit: 65536 − 300 = 65236 = `FED4`;
- `unsigned char` ma 8 bitów: 260 mod 256 = 4;
- −300·200 = −60000; obcięte do 16 bitów: −60000 + 65536 = 5536 (mieści się w zakresie `short`, jest dodatnie).

</details>

### Zadanie 5.6 (jakie wejście — rozdz. 01)

Na wejściu była liczba dwucyfrowa (10…99), a program wypisał `18`. Jakie liczby mogły być na wejściu?

```c
#include <stdio.h>
int main(){
    int n, a, b;
    scanf("%d", &n);
    a = n / 10; b = n % 10;
    if (a > b) printf("%d\n", a * b);
    else printf("%d\n", a + b);
    return 0; }
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: 63, 92, 99**

a — cyfra dziesiątek, b — jedności. Gałąź a > b: a·b = 18 → (6,3), (9,2) — w obu a > b ✓ (a (3,6), (2,9) odpadają,
bo a < b). Gałąź a ≤ b: a + b = 18 → tylko (9,9). Zatem 63, 92, 99.

</details>

### Zadanie 5.7 (przerzutniki D, rejestr ze sprzężeniem — rozdz. 02)

Trzy przerzutniki D ze wspólnym zegarem: D0 = X XOR Y2, D1 = Y0, D2 = Y1. Przy kolejnych pięciu zboczach
narastających X = 1, 0, 0, 1, 1. Jaka jest liczba Y2Y1Y0 (dziesiętnie) po piątym zboczu?

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: 1**

To rejestr przesuwający (Y0 → Y1 → Y2) ze sprzężeniem z Y2 do wejścia.

| zbocze | X | D0 = X XOR Y2 (stare) | Y2 Y1 Y0 |
|---|---|---|---|
| 1 | 1 | 1 | 0 0 1 |
| 2 | 0 | 0 | 0 1 0 |
| 3 | 0 | 0 | 1 0 0 |
| 4 | 1 | 1 XOR 1 = 0 | 0 0 0 |
| 5 | 1 | 1 | 0 0 1 |

</details>

### Klucz — zestaw 5

<details><summary>Pokaż klucz</summary>

| zad. | odpowiedź | rozdz. |
|---|---|---|
| 5.1 | `A:... B:hau C:hauhau ` | 06 |
| 5.2 | 93 21 93 5 | 08, 07 |
| 5.3 | 5 | 03 |
| 5.4 | 5 3 1 1 0 2 | 05 |
| 5.5 | fed4 4 5536 | 03, 08 |
| 5.6 | 63, 92, 99 | 01 |
| 5.7 | 1 | 02 |

</details>

---

## Zestaw 6

### Zadanie 6.1 (rekurencja, liczba wywołań — rozdz. 05)

Jaki będzie wynik działania programu?

```python
ile = 0
def C(n, k):
    global ile
    ile += 1
    if k == 0 or k == n:
        return 1
    return C(n - 1, k - 1) + C(n - 1, k)
print(C(5, 2), ile)
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: 10 19**

C(n, k) to symbol Newtona: C(5,2) = 10. Każde wywołanie-liść zwraca 1, więc liści jest 10. Każde wywołanie
nie-liść ma dokładnie dwóch „synów”, więc wywołań wewnętrznych jest o 1 mniej niż liści: 9. Razem 19.
(`print` liczy argumenty po kolei, więc `ile` jest odczytane po obliczeniu C(5, 2).)

</details>

### Zadanie 6.2 (kopiec, usuwanie maksimum — rozdz. 06)

Jaki będzie wynik działania programu?

```python
V = [0, 90, 70, 80, 30, 60, 50, 40, 10]
def RemoveMax():
    top = V[1]
    V[1] = V[-1]
    V.pop()
    dad = 1
    while 2 * dad < len(V):
        son = 2 * dad
        if son + 1 < len(V) and V[son + 1] > V[son]:
            son = son + 1
        if V[dad] >= V[son]:
            break
        V[dad], V[son] = V[son], V[dad]
        dad = son
    return top
a = RemoveMax()
b = RemoveMax()
print(a, b, V[1:])
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: 90 80 [70, 60, 50, 30, 40, 10]**

1. Zdejmujemy 90, ostatni (10) idzie do korzenia: `[10, 70, 80, 30, 60, 50, 40]`. Większy syn 80 → zamiana;
   na indeksie 3 synowie 50, 40 → zamiana z 50: `[80, 70, 50, 30, 60, 10, 40]`.
2. Zdejmujemy 80, 40 do korzenia: `[40, 70, 50, 30, 60, 10]`. Większy syn 70 → zamiana; na indeksie 2 synowie
   30 i 60 → zamiana z 60: `[70, 60, 50, 30, 40, 10]`.

</details>

### Zadanie 6.3 (rekurencja w asemblerze, SP — rozdz. 04)

Na początku SP = `1000h`. Jaką wartość SP wypisze **pierwsze** wykonanie `printReg sp` i jaka będzie wartość AX
wypisana przez `printReg ax`?

```asm
_start:
    mov  cx, 3
    mov  ax, 0
    call s
    printReg ax
    return0
s:  add  ax, cx
    dec  cx
    jz   k
    push cx
    call s
    pop  cx
k:  printReg sp
    ret
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: SP = 0FF0, AX = 0006**

| wywołanie | CX na wejściu | AX po `add` | stos |
|---|---|---|---|
| `call s` z `_start` | 3 | 3 | −4 → 0FFC |
| `push cx`, `call s` | 2 | 5 | −2 −4 → 0FF6 |
| `push cx`, `call s` | 1 | 6 | −2 −4 → 0FF0 |

W trzecim wywołaniu `dec cx` daje 0 i `jz k` skacze od razu do `printReg sp` → `0FF0`. Potem powroty (wypisują
0FF6 i 0FFC), AX = 3 + 2 + 1 = 6.

</details>

### Zadanie 6.4 (IEEE 754, jakie wejście — rozdz. 08)

Po wykonaniu programu otrzymano `40, 3c`. Jakie liczby naturalne K (1 ≤ K ≤ 1000) mogły być na wejściu?

```c
#include <stdio.h>
int main(){
    union Real { float x; unsigned char y[4]; } z;
    int K; scanf("%d", &K);
    z.x = 3 - 1.0 / K;
    printf("%x, %x\n", z.y[3], z.y[2]);
    return 0; }
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: 16, 17, 18, 19, 20, 21**

`40 3c` → `0 10000000 0111100…`: cecha 128 − 127 = 1, mantysa zaczyna się od 1.0111100₂ = 1.46875 → x ≥ 2.9375.
Następna wartość bajtu `3d` to 1.4765625 · 2 = 2.953125. Zatem 2.9375 ≤ 3 − 1/K < 2.953125, czyli
0.046875 < 1/K ≤ 0.0625 → 16 ≤ K < 21.33 → K = 16…21. Uwaga: tu **nie** ma jednej odpowiedzi — dwa bajty to za mało,
żeby rozróżnić te K (sprawdzone brute-force).

</details>

### Zadanie 6.5 (tablice i arytmetyka wskaźników — rozdz. 04)

Co wypisze program?

```c
#include <stdio.h>
int main(){
    int t[6] = {4, 8, 15, 16, 23, 42};
    int *p = t + 2, *r = &t[5];
    *p = *(p + 1) - p[-1];
    r--;
    *r = r - p;
    printf("%d %d %d\n", t[2], t[4], *(r - 2) + *p);
    return 0; }
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: 8 2 16**

`p` wskazuje na t[2]: `*(p+1)` = t[3] = 16, `p[-1]` = t[1] = 8 → t[2] = 8. `r--` → r wskazuje na t[4].
`r - p` = różnica **indeksów** (4 − 2 = 2), nie bajtów → t[4] = 2. `*(r-2)` = t[2] = 8, plus `*p` = 8 → 16.

</details>

### Zadanie 6.6 (getchar, kody ASCII — rozdz. 09)

Co wypisze program dla wejścia `ala ma kota. i psa`?

```c
#include <stdio.h>
int main(){
    int c;
    while ((c = getchar()) != EOF && c != '.') {
        if (c >= 'a' && c <= 'z') putchar(c - 'a' + 'A' + 1);
        else if (c == ' ') putchar('_');
    }
    putchar('\n');
    return 0; }
```

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: BMB_NB_LPUB**

`c - 'a' + 'A'` zamienia małą literę na wielką, `+ 1` przesuwa o jedną literę dalej (a→B, l→M, m→N, k→L, o→P,
t→U). Spacja → `_`. Na kropce pętla się kończy, więc „ i psa” nie jest czytane.

</details>

### Zadanie 6.7 (bramki, jakie wejście — rozdz. 02)

Układ ma wejścia A, B, C i dwa wyjścia: Y1 = (A XOR B) AND C, Y0 = (NOT (A OR C)) OR (B AND C).
Otrzymano Y1 = 1, Y0 = 1. Jakie były wejścia?

<details><summary>Odpowiedź i rozwiązanie</summary>

**Odp.: A=0, B=1, C=1**

Y1 = 1 wymaga C = 1 i A ≠ B. Przy C = 1 człon NOT(A OR C) = 0, więc Y0 = B AND C = B; Y0 = 1 → B = 1, a wtedy
A = 0. Jedyne rozwiązanie: A = 0, B = 1, C = 1.

</details>

### Klucz — zestaw 6

<details><summary>Pokaż klucz</summary>

| zad. | odpowiedź | rozdz. |
|---|---|---|
| 6.1 | 10 19 | 05 |
| 6.2 | 90 80 [70, 60, 50, 30, 40, 10] | 06 |
| 6.3 | SP = 0FF0, AX = 0006 | 04 |
| 6.4 | 16, 17, 18, 19, 20, 21 | 08 |
| 6.5 | 8 2 16 | 04 |
| 6.6 | BMB_NB_LPUB | 09 |
| 6.7 | A=0, B=1, C=1 | 02 |

</details>
