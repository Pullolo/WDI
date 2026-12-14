# 4. Stos, podprogramy i wskaźniki

Ten rozdział jest dalszym ciągiem asemblera z rozdziału 3 (rejestry, `mov/add/sub/mul`, skoki — tam znajdziesz podstawy; tutaj ich nie powtarzamy). Dochodzą trzy rzeczy: **stos** i rejestr **SP**, **podprogramy** (`call` i `ret`) oraz **przekazywanie parametrów** — przez wartość i przez referencję, czyli **wskaźniki w C** (`*`, `&`).

Na teście są z tego zwykle **dwa zadania**: asembler „jaka będzie wartość rejestru?”, w którym trzeba liczyć, o ile zmienia się SP przy `push`, `pop`, `call` i `ret` (testy 2023, 2024, egzamin 2024), oraz program w C ze wskaźnikami „jakie liczby mogły być na wejściu?” (test 2025).

@[video](04-stos-i-podprogramy.mp4)

## 4.1. Stos — co to jest

> **Definicja.** **Stos** (ang. *stack*) to struktura danych, do której wkładamy i z której wyjmujemy elementy **tylko z jednej strony — ze szczytu** (ang. *top*). Ostatni włożony element wychodzi pierwszy: **LIFO** (ang. *last in, first out*).
> - **push** (połóż) — dodaj element na szczyt,
> - **pop** (zdejmij) — zabierz element ze szczytu.

> **Intuicja.** Stos książek albo talerzy. Kładziesz na górę, zdejmujesz z góry. Żeby dostać się do dolnej książki, musisz najpierw zdjąć wszystkie, które leżą na niej.

### Stos w tablicy (jak na wykładzie)

Na wykładzie stos zrobiono z tablicy `Stack[100]` i zmiennej `Top` (indeks szczytu). Ważny szczegół: **stos rośnie w stronę mniejszych indeksów**. Pusty stos ma `Top` „za końcem” tablicy, a każdy `push` najpierw **zmniejsza** `Top`, potem wpisuje element:

```c
int Top = 100, Stack[100];     /* pusty stos: Top za ostatnim elementem */

void push(int e){ Top -= 1; Stack[Top] = e; }   /* najpierw w dół, potem wpis */
int  pop(void)  { int e = Stack[Top]; Top += 1; return e; }  /* odczyt, potem w górę */
```

(Na slajdzie jest `Top=99` — wtedy element `Stack[99]` po prostu nigdy nie jest używany; działa tak samo.)

> **Przykład.** `push(5); push(8); x = pop(); y = pop();` → `x = 8`, `y = 5`. Ostatnio włożona 8 wychodzi pierwsza. Gdy kolejno odkładamy liczby i potem je zdejmujemy, wychodzą **w odwrotnej kolejności**.

## 4.2. Stos sprzętowy procesora i rejestr SP

Procesor 8086 ma stos „wbudowany”: to fragment zwykłej pamięci RAM, a jego szczyt wskazuje rejestr **SP** (ang. *stack pointer* — wskaźnik stosu). SP zawiera **adres** (numer komórki pamięci) szczytu stosu. Każda komórka pamięci ma **1 bajt**.

> **Zapamiętaj — stos rośnie w dół!** Gdy coś odkładamy, SP **maleje**; gdy zdejmujemy, SP **rośnie**. (Dokładnie jak `Top` w tablicy z 4.1.)

| instrukcja | co robi | zmiana SP |
|---|---|---|
| `push r` (np. `push ax`) | SP = SP − 2, potem zapisz 2 bajty rejestru `r` pod adres SP | **−2** |
| `pop r` | odczytaj 2 bajty spod adresu SP do `r`, potem SP = SP + 2 | **+2** |
| `call etykieta` | odłóż **adres powrotu** (4 bajty), skocz do etykiety | **−4** |
| `ret` | zdejmij 4 bajty (adres powrotu) i skocz pod ten adres | **+4** |

Dlaczego 2 i 4? Rejestry AX, BX… mają 16 bitów = **2 bajty**. Adres powrotu na wykładzie (i w odpowiedziach prowadzącego) ma **4 bajty**. Slajd prowadzącego: *„PUSH/POP with AX, BX, etc., manipulates 2-byte data. CALL/RET store/retrieve 4-byte addresses.”*

> **Uwaga!** Wartości SP **nie znasz** (zależy od systemu). Dlatego w zadaniach oznaczamy ją literą, np. **x** albo **v**, i liczymy przesunięcia: x − 2, x − 6… Zadania są tak ułożone, że x zawsze się skraca, np. w `sub ax, sp`.

### Pierwszy quiz z wykładu

```asm
mov  ax, 3
mov  bx, 7
push ax
push bx
pop  ax
pop  bx
```

Jaka jest wartość AX? `pop ax` zdejmuje **ostatnio** położoną wartość, czyli 7. **AX = 7, BX = 3** — rejestry zamieniły się miejscami (patrz też 3.8).

### Jak rysować stos — tabelka śledzenia

Rysujemy tabelkę z kolumnami: **instrukcja | rejestry | SP | stos**. Stos zapisujemy jak prowadzący: `s=[a, b]` — **szczyt po prawej**. Obok można dopisać, pod jakim adresem leży każdy element.

Quiz z wykładu (W4): jaką wartość wypisze program?

```asm
mov  ax, sp
mov  bx, 1
push bx
sub  ax, sp
printReg ax
```

| instrukcja | rejestry | SP | stos |
|---|---|---|---|
| (start) | | x | `s=[]` |
| `mov ax, sp` | AX = x | x | `s=[]` |
| `mov bx, 1` | AX = x, BX = 1 | x | `s=[]` |
| `push bx` | AX = x, BX = 1 | x − 2 | `s=[1]` (adres x − 2) |
| `sub ax, sp` | AX = x − (x − 2) = **2** | x − 2 | `s=[1]` |

Wynik: `ax = 0002`. Sztuczka `mov ax, sp` … `sub ax, sp` mierzy, **o ile bajtów urósł stos** w międzyczasie.

Rysunek tego samego stosu w pamięci (adresy maleją w dół, tak jak rośnie stos):

| adres | zawartość | |
|---|---|---|
| x | (coś starego — nie nasze) | ← SP na początku |
| x − 1, x − 2 | `0001` (wartość BX) | ← SP po `push bx` |
| x − 3, x − 4 | (wolne) | |

## 4.3. Podprogramy: call i ret

**Podprogram** (procedura, funkcja; ang. *subroutine*) to kawałek kodu, który można „wywołać” z wielu miejsc i który potem **wraca** tam, skąd go wywołano. Żeby wiedzieć, gdzie wrócić, procesor zapisuje na stosie **adres powrotu** — adres instrukcji stojącej zaraz po `call`.

> **Definicja (slajd z wykładu).**
> - `call etykieta` ≡ `push* L1` + `jmp etykieta`, gdzie `L1` to adres instrukcji **za** `call`.
> - `ret` ≡ `pop* reg` + `jmp reg` — zdejmij adres ze szczytu stosu i skocz tam.
>
> Gwiazdka przy `push*`/`pop*` oznacza „wersję 4-bajtową”: `call` zmniejsza SP o **4**, `ret` zwiększa SP o **4**.

> **Intuicja.** `call` to jak włożenie zakładki do książki przed zajrzeniem do przypisu. `ret` to powrót do zakładki. Gdy w przypisie jest kolejny przypis — wkładasz drugą zakładkę na pierwszą (stos!). Wracasz zawsze do **ostatniej** zakładki.

### Przykład z wykładu: podprogram `leng` (ile cyfr ma liczba)

Funkcja Pythona `length(n, b)` liczy cyfry liczby n w systemie o podstawie b. Prowadzący przetłumaczył ją na asembler. **Parametry przekazuje się w rejestrach**: AX = n, BX = b, a wynik L wraca w CX.

```asm
leng: push dx    ; tmp   – ochrona rejestrów, które podprogram psuje
      push si    ; tmp
      push ax    ; param n
      push bx    ; param b
      mov  cx, 1 ; L= 1
loop: mov  si, bx
      sub  si, 1
      cmp  ax, si
      jng  pool  ; while n > b-1:
      mov  dx, 0
      div  bx    ;    n //= b
      add  cx, 1 ;    L += 1
      jmp  loop
pool: pop  bx    ; param b     – zdejmujemy w ODWROTNEJ kolejności
      pop  ax    ; param n
      pop  si    ; tmp
      pop  dx    ; tmp
      ret
_start:
      mov  ax, 65
      mov  bx, 10
      call leng
      printReg cx      ; cx = 0002   (65 ma 2 cyfry dziesiętne)
      mov  bx, 8
      call leng
      printReg cx      ; cx = 0003   (65 = 101 ósemkowo)
```

Na co patrzeć:

1. Podprogram na początku robi `push` rejestrów, które będzie psuł, a na końcu `pop` w **odwrotnej** kolejności. Dzięki temu po powrocie AX, BX, SI, DX mają stare wartości (dlatego drugie wywołanie może użyć tego samego AX = 65).
2. Na slajdzie „What's missing?” najpierw było `jmp leng` — i program nie umiał wrócić. Poprawka to `call leng` + `ret` na końcu podprogramu.
3. **Bilans stosu**: w podprogramie 4 × `push` i 4 × `pop` — więc w chwili `ret` na szczycie stosu leży znów adres powrotu. **`ret` zdejmuje to, co jest na szczycie** — jeśli podprogram zostawi tam coś innego, `ret` skoczy „w maliny” (patrz pułapki).

### Stos podczas wywołania `leng` (SP na starcie = x)

| moment | SP | stos (szczyt po prawej) |
|---|---|---|
| przed `call leng` | x | `[]` |
| po `call leng` | x − 4 | `[adr]` |
| po 4 × `push` | x − 12 | `[adr, dx, si, ax, bx]` |
| po 4 × `pop` | x − 4 | `[adr]` |
| po `ret` | x | `[]` |

### Zagnieżdżone i rekurencyjne wywołania

Podprogram może wywołać inny podprogram (albo **sam siebie** — to rekurencja). Każde `call` dokłada 4 bajty, każde `ret` je zdejmuje. W **najgłębszym** miejscu stos jest najwyższy:

> **Wzór.** Jeśli w chwili wykonania jakiejś instrukcji „wisi” k niezakończonych wywołań (`call` bez jeszcze wykonanego `ret`) i p niezdjętych `push`, to SP = x − 4k − 2p.

To jest klucz do zadań z testów 2023 i 2024: nie trzeba śledzić wszystkich rejestrów — wystarczy **policzyć `call` i `push`** przed interesującą instrukcją.

### Sztuczki z testów

1. **`mov ax, sp` … `sub ax, sp`** — wynik to liczba bajtów dołożonych na stos pomiędzy (bo x − (x − d) = d).
2. **`pop` w podprogramie zdejmuje adres powrotu.** Po `call` na szczycie leżą 4 bajty adresu. Dwa razy `pop bx` (po 2 bajty) zdejmują cały adres — i wtedy `ret` w tym podprogramie zdejmie **adres powrotu z wcześniejszego `call`** (wróci „o poziom wyżej”). Tak działa egzamin 2024 (4.6).
3. **`call` bez `ret`** działa jak `jmp`, tylko SP maleje o 4 (rozdz. 3, test 2022).
4. **`call` na etykietę stojącą zaraz za nim** (`call e` / `e: …`) — skok „donikąd”: wykonanie idzie dalej normalnie, ale SP zmalał o 4 (test 2024).
5. Instrukcje z rejestrami innymi niż ten, o który pytają, często można **pominąć** (prowadzący sam tak upraszcza w uzasadnieniu 2023).

## 4.4. Parametry podprogramów: przez wartość i przez referencję

**Parametr** to wartość, którą przekazujemy podprogramowi. W asemblerze z wykładu parametry są w **rejestrach** (`leng`: AX = n, BX = b). W językach wysokiego poziomu są dwa sposoby:

> **Definicja.**
> - **Przekazywanie przez wartość** (ang. *by value*) — podprogram dostaje **kopię** wartości. Zmiana parametru w podprogramie **nie zmienia** zmiennej wywołującego.
> - **Przekazywanie przez referencję** (ang. *by reference*) — podprogram dostaje **adres** zmiennej. Zmiany robione „pod tym adresem” zmieniają **oryginał**.

> **Intuicja.** Przez wartość = dajesz komuś **kserówkę** kartki — może po niej pisać, Twoja kartka się nie zmieni. Przez referencję = mówisz mu, **w której szufladzie** leży Twoja kartka — on pisze na oryginale.

### Przykład z wykładu: swap przez wartość (nie działa)

```c
#include <stdio.h>
void swap1(int a, int b){
    int tmp;
    tmp= a;
    a= b;
    b= tmp;
    return; }
int main(void){
    int X, Y;
    X= 1;  Y= 2;
    printf("%d %d\n", X, Y);
    swap1(X, Y);
    printf("%d %d\n", X, Y);}
```

Wynik:

```text
1 2
1 2
```

`swap1` zamienił miejscami swoje **kopie** `a` i `b`; `X` i `Y` są nietknięte. W Pythonie z liczbami całkowitymi jest tak samo (`swap1(X, Y)` nic nie zmienia). W Pythonie zamianę robi się zwracając wynik: `X, Y = Y, X` albo `X, Y = swap2(X, Y)`, gdzie `swap2` robi `return b, a`.

### Swap przez referencję — wskaźniki w C

```c
#include <stdio.h>
void swap1(int *a, int *b){
    int tmp;
    tmp= *a;
    *a= *b;
    *b= tmp;
    return; }
int main(void){
    int X, Y;
    X= 1;  Y= 2;
    printf("%d %d\n", X, Y);
    swap1(&X, &Y);
    printf("%d %d\n", X, Y);}
```

Wynik:

```text
1 2
2 1
```

Teraz `swap1` dostaje **adresy** `&X` i `&Y` i zmienia to, co pod nimi leży. Szczegóły zapisu w 4.5.

### C++: referencja `&` w nagłówku funkcji

W C++ można napisać to samo prościej — znak `&` **w deklaracji parametru** oznacza „przekaż przez referencję”:

```cpp
#include <stdio.h>
void swap1(int &a, int &b){   // a, b to „inne nazwy” X i Y
    int tmp;
    tmp= a;
    a= b;
    b= tmp; }
int main(void){
    int X= 1, Y= 2;
    swap1(X, Y);              // bez & przy wywołaniu!
    printf("%d %d\n", X, Y);} // 2 1
```

> **Uwaga!** Znak `&` ma dwa różne znaczenia: w C++ w **nagłówku funkcji** (`int &a`) — „parametr przez referencję”; w wyrażeniu (`&X`) — „adres zmiennej X”.

### Python: lista a liczba

W Pythonie wszystko jest przekazywane jako odwołanie do obiektu, ale skutek zależy od tego, czy obiekt da się zmienić:

- **liczba** (`int`) — nie da się jej zmienić „w miejscu”; `a = a + 1` w funkcji tworzy nową liczbę lokalnie → oryginał bez zmian (jak przez wartość),
- **lista** — `a[0] = …`, `a.append(…)`, `a += […]` zmieniają **tę samą** listę → oryginał się zmienia (jak przez referencję). Ale `a = [0]` (przypisanie nowej listy) tylko przestawia lokalną nazwę — oryginału nie rusza.

### Tablice jako parametry (zawsze „przez referencję”)

```c
#include <stdio.h>
void swap(int a[]){
    int tmp;
    tmp = a[0];
    a[0]= a[1];
    a[1]= tmp;
    return; }
int main(void){
    int X[3];
    X[0]= 1;  X[1]= 2;
    printf("%d %d\n", X[0],X[1]);   /* 1 2 */
    swap(X);
    printf("%d %d\n", X[0],X[1]);}  /* 2 1 */
```

W C nazwa tablicy `X` to **adres jej pierwszego elementu**, więc funkcja dostaje adres i zmienia oryginał. W Pythonie z listą `X` jest tak samo (wynik też `1 2`, potem `2 1`).

## 4.5. Wskaźniki w C: `&` i `*`

> **Definicja.**
> - `&A` — **adres** zmiennej A („ampersand A”; gdzie w pamięci leży A).
> - `int *p;` — deklaracja **wskaźnika**: zmiennej, która przechowuje adres zmiennej typu `int`.
> - `*p` — **wartość wskazywana** przez p („gwiazdka p”, „to, co leży pod adresem p”). `*p` można czytać i można do niego przypisywać.

> **Intuicja.** Zmienna to szuflada z numerem. `&A` = numer szuflady A. Wskaźnik `p` = karteczka z zapisanym numerem szuflady. `*p` = zawartość szuflady, której numer jest na karteczce. Jeśli `p = &A`, to `*p` i `A` to **ta sama szuflada** — zmiana jednego to zmiana drugiego.

### Przykład z wykładu

```c
#include <stdio.h>
int main(void){
    int A, B, *Adr;
    A=3;
    B=4;
    Adr= &A;      // *Adr == A
    B= B + *Adr;  // B = 4 + 3
    printf("%d %d\n", A, B);}
```

Wynik: `3 7`.

### Zapis w deklaracji: `int A=3, B, *x=&A, *y=&B;`

W jednej linii deklarujemy: `A` (int, = 3), `B` (int, wartość nieznana), `x` — wskaźnik ustawiony na adres A, `y` — wskaźnik na B. **Gwiazdka w deklaracji** mówi tylko „to jest wskaźnik”; `*x=&A` w deklaracji znaczy „x = &A” (a **nie** „wpisz adres do *x”).

Od tej chwili możesz w myślach **podmieniać**: `*x` → `A`, `*y` → `B`.

### `scanf` i wskaźniki

`scanf("%d", &A);` potrzebuje **adresu**, żeby wiedzieć, gdzie wpisać liczbę. Jeśli `y = &B`, to `scanf("%d", y);` jest dokładnie tym samym co `scanf("%d", &B);` — **bez** `&` przy `y`, bo `y` już jest adresem. Wczytana liczba trafia do **B**.

### Dwa wskaźniki na tę samą zmienną

`int A=2, *x=&A, *y=x;` — `y = x`, czyli `y` też wskazuje na A. Teraz `*x`, `*y` i `A` to **ta sama** zmienna.

### `*p += 1` a `p++` (wskaźniki na tablicę)

| zapis | co się zmienia |
|---|---|
| `*p += 1` lub `(*p)++` | **wartość** wskazywana (element tablicy) rośnie o 1 |
| `p++` lub `p += 1` | **wskaźnik** przesuwa się na następny element; wartości bez zmian |
| `*p++` | najpierw `*p` (odczyt, wynik wyrzucony), potem `p++` — czyli przesuwa wskaźnik! (`++` wiąże mocniej niż `*`) |
| `p = q` | p wskazuje teraz tam, gdzie q (żadna wartość się nie zmienia) |
| `*p = *q` | do zmiennej wskazywanej przez p wpisz wartość wskazywaną przez q |

### Dzielenie całkowite w C (przypomnienie)

Dla `int`: `/` daje wynik **obcięty do zera** (`20/3 = 6`, `-7/2 = -3`), `%` — resztę (`20 % 3 = 2`). To podstawa zadań „jakie liczby mogły być na wejściu” — zwykle **kilka** wejść daje ten sam wynik dzielenia.

## 4.6. Przepisy krok po kroku

### Przepis A — asembler ze stosem: „jaka będzie wartość rejestru?”

1. Ustal, **gdzie zaczyna się wykonanie** (`_start:`, a jeśli go nie ma — pierwsza linia).
2. Oznacz początkowe SP literą **x**. Zrób tabelkę: instrukcja | rejestry | SP | stos (`s=[...]`, szczyt po prawej).
3. Przy `call` zapisz **adres powrotu** (nazwij go literą, np. etykietą instrukcji za `call` albo `r1`, `r2`) i zmniejsz SP o 4. Przy `push` — o 2.
4. Przy `ret` zdejmij **to, co leży na szczycie** (4 bajty) i skocz tam. Przy `pop` zdejmij 2 bajty.
5. Gdy rejestr dostaje wartość SP (`mov ax, sp`, `sub ax, sp`), wpisz wyrażenie z x — **x się skróci**.
6. Na końcu zamień wynik na hex (24 → `0018`).

> **Skrót.** Gdy pytają o `sub si, sp` / `sub ax, sp` w głębi rekurencji — policz tylko liczbę `call` (×4) i `push` (×2) wiszących w tej chwili.

### Przepis B — „jakie wejście?” w C ze wskaźnikami

1. Zapisz, na co wskazuje każdy wskaźnik (`x → A`, `y → B`), i **podmień** wszystkie `*x`, `*y` na nazwy zmiennych.
2. Ustal, **do której zmiennej** trafia `scanf` (patrz argument: `&A`, albo wskaźnik `y` → B).
3. Rozpisz **każdą gałąź** `if/else` osobno: jaki wynik wypisze program w tej gałęzi?
4. Dla każdej gałęzi znajdź wejścia, które dają podany wynik **i** naprawdę prowadzą do tej gałęzi (sprawdź warunek!).
5. Pamiętaj o dzieleniu całkowitym: `B/3 == 6` spełnia **każde** B od 18 do 20. Podaj wszystkie liczby.

### Przepis C — „co wypisze?” z przekazywaniem parametrów

1. Przy każdym wywołaniu sprawdź nagłówek funkcji: `int a` → kopia; `int *a` lub `int a[]` → adres (zmiany przez `*a`/`a[i]` widać na zewnątrz); C++ `int &a` → oryginał.
2. Zmiana samego wskaźnika (`a = b;` gdy a, b to wskaźniki) **nie zmienia** wartości w main.
3. Python: zmiany listy „w miejscu” (`append`, `t[i]=`, `+=`) widać; przypisanie `t = ...` i działania na liczbach — nie.

## 4.7. Zadania z dawnych testów

### Test 2024-12-19, zad. 2 — push, call i `sub ax, SP`

> **Treść.** Jaka będzie heksadecymalna wartość rejestru AX po wykonaniu podanej sekwencji instrukcji?

```asm
   mov  dx, 8
   mov  bx, 4
   mov  ax, SP
   push ax
   call e
e: sub ax, SP
   mul bx
   add ax, dx
   printReg ax
```

> **Odpowiedź oficjalna:** AX = `0018`.

Nie ma `_start`, więc zaczynamy od pierwszej linii. SP na początku = x.

| instrukcja | rejestry | SP | stos |
|---|---|---|---|
| `mov dx, 8` | DX = 8 | x | `s=[]` |
| `mov bx, 4` | BX = 4 | x | `s=[]` |
| `mov ax, SP` | AX = x | x | `s=[]` |
| `push ax` | — | x − 2 | `s=[x]` |
| `call e` | — (skok do `e`, czyli do następnej linii) | x − 6 | `s=[x, adr_e]` |
| `e: sub ax, SP` | AX = x − (x − 6) = 6 | x − 6 | |
| `mul bx` | DX:AX = 6 · 4 = 24 → AX = 24, **DX = 0** | x − 6 | |
| `add ax, dx` | AX = 24 + 0 = 24 | | |

24 = 1·16 + 8 → **AX = `0018`**. Zgodne z oficjalną odpowiedzią (sprawdzone symulatorem).

Pułapki: `call e` skacze do linii, która i tak byłaby następna — ale **SP maleje o 4**. `mul bx` **nadpisuje DX** zerem, więc `add ax, dx` nic nie dodaje (osoba, która pamięta DX = 8, poda błędnie 24 + 8 = 32 = `0020`).

### Test 2023-12-21 (grupa A), zad. 2 — rekurencja i SI

> **Treść.** Jaka będzie heksadecymalna wartość rejestru SI po wykonaniu następującej sekwencji instrukcji (wykonanie zaczyna się od instrukcji o etykiecie `_start`)?

```asm
(01)  f:   cmp cx, 0
(02)       jg  els
(03)       sub si, sp
(04)       ret
(05)  els: sub cx, 1
(06)       call f
(07)       mov dx, ax
(08)       add dx, bx
(09)       mov ax, bx
(10)       mov bx, dx
(11)       ret
(12)  _start:
(13)       mov cx, 5
(14)       mov ax, 1
(15)       mov bx, 1
(16)       mov si, sp
(17)       call f
(18)       printReg si
```

> **Odpowiedź oficjalna:** SI = `0018`.

**Sposób prowadzącego (skrót).** SI występuje tylko w (16) i (03). Rejestry AX, BX, DX nie wpływają na SI — linie (07)–(10) można pominąć. W (16) SI = x. Ile `call` wisi w chwili wykonania (03)? Jedno `call` z (17) i po jednym `call` z (06) za każdym razem, gdy CX > 0, czyli dla CX = 5, 4, 3, 2, 1 → **5 razy**. Razem 6 wywołań, SP = x − 6·4 = x − 24.

SI = x − (x − 24) = 24 = **`0018`**.

**Tabelka (CX, SP, SI przed instrukcją):**

| instrukcja | CX | SP | SI |
|---|---|---|---|
| 17 `call f` | 5 | x | x |
| 01 (1. raz w f) | 5 | x − 4 | x |
| 06 `call f` | 4 | x − 4 | x |
| 01 | 4 | x − 8 | x |
| 06 | 3 | x − 8 | x |
| 01 | 3 | x − 12 | x |
| … | … | … | … |
| 01 | 0 | x − 24 | x |
| 03 `sub si, sp` | 0 | x − 24 | x − (x − 24) = 24 |

Potem już tylko kolejne `ret` (SP wraca do x), SI się nie zmienia. Zgodne z oficjalną odpowiedzią (symulator: `si = 0018`).

### Test 2023-12-21 (grupa B), zad. 2

Ten sam program, ale w linii (13) jest `mov cx, 3`.

> **Odpowiedź oficjalna:** SI = `0010`.

Wywołania: (17) raz + (06) dla CX = 3, 2, 1 → razem **4** `call`. SI = 4 · 4 = 16 = **`0010`**. Zgodne (symulator: `si = 0010`).

> **Wzór dla tego programu:** SI = 4 · (CX + 1) dla CX ≥ 0.

### Egzamin 2024-02-07, zad. 2 — `pop` zdejmuje adres powrotu

> **Treść.** Jaka będzie heksadecymalna wartość rejestru AX po wykonaniu podanej sekwencji instrukcji (wykonanie zaczyna się od instrukcji o etykiecie `_start`)?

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

> **Odpowiedź oficjalna:** AX = `000E` (= 14 dziesiętnie).

Oznaczmy SP na starcie = v, adres instrukcji za `call e` (czyli `mul dx`) = **b**, adres za `call f` (czyli `add ax, 5`) = **c** — tak jak w uzasadnieniu prowadzącego.

| instrukcja | rejestry | SP | stos |
|---|---|---|---|
| `mov dx, 2` | DX = 2 | v | `s=[]` |
| `mov ax, sp` | AX = v | v | `s=[]` |
| `call e` | | v − 4 | `s=[b]` |
| `call f` | | v − 8 | `s=[b, c]` |
| `sub ax, sp` | AX = v − (v − 8) = 8 | v − 8 | `s=[b, c]` |
| `pop bx` | BX = pół adresu c | v − 6 | |
| `pop bx` | BX = druga połowa c | v − 4 | `s=[b]` — adres c zniknął! |
| `sub ax, 1` | AX = 7 | v − 4 | `s=[b]` |
| `ret` | skok do **b** (nie do c!) | v | `s=[]` |
| `mul dx` | DX:AX = 7 · 2 = 14 → AX = 14, DX = 0 | v | |
| `add ax, dx` | AX = 14 | | |

**AX = 14 = `000E`**. Zgodne z oficjalną (symulator: `ax = 000E`).

Pułapki: (1) dwa `pop bx` po 2 bajty zdejmują cały 4-bajtowy adres `c`, więc `ret` w `f` wraca od razu do `_start` — **`add ax, 5` nigdy się nie wykona**; (2) `printReg ax` w `f` stoi po `ret` — też się nie wykona; (3) `mul dx` zeruje DX, więc `add ax, dx` nic nie dodaje.

### Test 2022-12-15, zad. 2 — tylko część o stosie

Pełne rozwiązanie jest w rozdziale 3 (3.12; odpowiedź `ax = 0007`, `bx = 0007`). Tu tylko uwaga o stosie: w tym programie są `call`, ale **nie ma ani jednego `ret`**, więc `call` działa jak `jmp`. Każde wykonane `call` zostawia jednak na stosie 4 bajty. Przy AX = 21, BX = 28 wykonuje się 5 instrukcji `call` (symulator), więc na końcu SP = x − 20 (x − `14` hex) — stos „zaśmiecony” adresami, do których nikt nie wróci. Na wynik AX i BX nie ma to wpływu.

### Test 2025-12-19, zad. 5 — wskaźniki i dzielenie całkowite

> **Treść.** Wynikiem wykonania poniższego programu była liczba 60. Jakie liczby mogły być na wejściu? Jeśli więcej niż jedna, to oddziel je przecinkami.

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

> **Odpowiedź oficjalna:** 18, 19, 20.

Krok po kroku (przepis B):

1. Wskaźniki: `x → A`, `y → B`. Podmieniamy: `*x` = A, `*y` = B.
2. `scanf("%d", y)` — `y` to adres B, więc liczba z wejścia trafia do **B**. A = 3 cały czas.
3. Warunek: `B/A == 2*A` to `B/3 == 6` (dzielenie całkowite!).
4. Gałąź „tak”: B = 20, wypisze A · B = 3 · 20 = **60** ✔.
   Gałąź „nie”: `*y = 1`, czyli B = 1, wypisze 3 · 1 = 3 ✘ (nigdy 60).
5. Zatem wejście musi spełniać `B/3 == 6`: B/3 = 6 dla B = 18, 19, 20 (21/3 = 7, 17/3 = 5).

Odpowiedź: **18, 19, 20**. Zgodne z oficjalną (sprawdzone gcc: dla wejść od −100 do 100 wynik 60 dają dokładnie 18, 19, 20).

### Quizy ze slajdów (W5)

**Quiz 1.** Jaka będzie wartość AX?

```asm
      mov  ax, sp
      mov  bx, 1
      push bx
      call lab
lab:  sub  ax, sp
      printReg ax
```

`push` −2, `call` −4 → AX = x − (x − 6) = 6 → **`0006`** (symulator).

**Quiz 2.** Wynikiem było 81. Jaka liczba była na wejściu?

```c
#include <stdio.h>
int main(){
    int A=2, *x=&A, *y= x;
    scanf("%d", &A);
    (*x)*= *y;
    printf("%d\n", A*(*y));
    return 0; }
```

`x` i `y` wskazują **oba na A**. Niech wejście = n. `(*x) *= *y` to `A = A · A` = n². `A*(*y)` = A · A = n⁴ = 81 → n = **3** (n = −3 też daje 81, bo (−3)⁴ = 81; sprawdzone gcc). Pułapka: kto nie zauważy, że `y = x`, liczy z A = 2.

## 4.8. Typowe błędy i pułapki

1. **Stos rośnie w dół**: `push`/`call` **zmniejszają** SP, `pop`/`ret` **zwiększają**.
2. **2 bajty vs 4 bajty**: `push`/`pop` rejestru = 2, `call`/`ret` = 4. Najczęstszy błąd: liczenie `call` jako 2.
3. **Wynik szesnastkowo**: 24 bajty to `0018`, a nie `0024`.
4. **`call` na następną linię** też zmniejsza SP o 4 (test 2024).
5. **`ret` zdejmuje to, co leży na szczycie**, a nie „swój” adres. Jeśli podprogram zrobi `pop` (albo zostawi niezdjęty `push`), `ret` wróci w inne miejsce.
6. **`call` bez `ret`** = skok; instrukcje za `call` się nie wykonają, a stos rośnie.
7. **`mul` zeruje/ustawia DX** — `add ax, dx` po `mul` małych liczb dodaje 0 (testy 2024 i egzamin 2024).
8. **`pop` w odwrotnej kolejności** niż `push`; gdy kolejność jest „zła”, rejestry się zamieniają.
9. **Gwiazdka w deklaracji ≠ gwiazdka w wyrażeniu**: `int *x=&A;` to „x = &A”; `*x = 5;` to „A = 5”.
10. **`scanf("%d", y)` bez `&`**, gdy `y` jest wskaźnikiem — liczba trafia do zmiennej, na którą wskazuje `y`.
11. **Dwa wskaźniki na tę samą zmienną** (`*y = x`) — zmiana przez jeden jest widoczna przez drugi.
12. **Dzielenie całkowite**: `B/3 == 6` ma **trzy** rozwiązania. W C dzielenie liczb ujemnych obcina do zera (`-13/3 = -4`).
13. **Sprawdź obie gałęzie `if`** — czasem wynik może dać też gałąź „else”.
14. **Przez wartość** — zmiana parametru w funkcji nie zmienia oryginału; **zmiana wskaźnika** (`a = b`) też nie. Zmienia tylko `*a = …`, `a[i] = …` (C) albo referencja C++ `int &a`.
15. **`*p++` przesuwa wskaźnik**, a `(*p)++` zwiększa wartość.

## 4.9. Ściąga

| instrukcja | co robi | SP |
|---|---|---|
| `push r` | SP −= 2; zapisz r na szczycie | −2 |
| `pop r` | r = szczyt; SP += 2 | +2 |
| `call e` | odłóż adres następnej instrukcji (4 B), skocz do e | −4 |
| `ret` | zdejmij 4 B ze szczytu i skocz tam | +4 |

- Stos: LIFO, **rośnie w dół**, zapis `s=[a, b]` (szczyt po prawej). SP na starcie = x.
- `mov ax, sp` … `sub ax, sp` = liczba dołożonych bajtów = 4·(wiszące `call`) + 2·(wiszące `push`).
- Rekurencja „schodzi” k razy → w najgłębszym punkcie k + 1 wiszących `call` (licząc pierwsze).
- Dwa `pop` (2 + 2 B) zdejmują jeden adres powrotu (4 B). `call` bez `ret` = `jmp` (SP −4).
- Po `mul` DX = starsza część wyniku (dla małych liczb 0).
- Hex: 4 → 4, 8 → 8, 12 → `C`, 16 → `10`, 20 → `14`, 24 → `18`, 28 → `1C`, 32 → `20`.

| C | znaczenie |
|---|---|
| `&A` | adres zmiennej A |
| `int *p = &A;` | p wskazuje na A (`*p` ≡ A) |
| `*p = 5;` | A = 5 |
| `int *y = x;` | y wskazuje tam co x |
| `scanf("%d", p);` | wczytaj do zmiennej wskazywanej przez p |
| `void f(int *a)` + `f(&X)` | przez referencję (wskaźnik) — zmiany `*a` widać w main |
| `void f(int a)` + `f(X)` | przez wartość — kopia |
| C++ `void f(int &a)` + `f(X)` | przez referencję — `a` to X |
| `void f(int a[])` | tablica — zawsze adres, zmiany widać |
| `(*p)++` / `p++` / `*p++` | wartość +1 / wskaźnik dalej / wskaźnik dalej |

Python: liczby — jak przez wartość; listy — zmiany w miejscu (`append`, `t[i]=`, `+=`) widać na zewnątrz, `t = nowa` — nie.

## 4.10. Trening

Asembler sprawdzono symulatorem 8086 (push/pop = 2 B, call/ret = 4 B), zadania odwrotne — przeszukaniem wszystkich wartości; programy w C — gcc/g++, zadania „jakie wejście” — uruchomieniem dla wszystkich wejść z szerokiego zakresu; Python — python3. Rejestry, o których nic nie mówimy, mają na początku wartość 0; SP na początku oznaczamy x. Wynik asemblera podajemy szesnastkowo (zera z przodu można pominąć).

### Rozgrzewka

**Zadanie 1.** Jakie wartości wypisze program? (SP na początku = `1000`.)

```asm
mov ax, 5
mov bx, 9
push ax
push bx
pop cx
pop dx
push cx
printReg cx
printReg dx
printReg sp
```

<details><summary>Rozwiązanie</summary>

| instrukcja | rejestry | SP | stos |
|---|---|---|---|
| `mov ax, 5`, `mov bx, 9` | AX = 5, BX = 9 | `1000` | `s=[]` |
| `push ax` | | `0FFE` | `s=[5]` |
| `push bx` | | `0FFC` | `s=[5, 9]` |
| `pop cx` | CX = 9 | `0FFE` | `s=[5]` |
| `pop dx` | DX = 5 | `1000` | `s=[]` |
| `push cx` | | `0FFE` | `s=[9]` |

Wynik: `cx = 0009`, `dx = 0005`, `sp = 0FFE` (`1000` − 2 = `0FFE` — pożyczka w hex: `1000` − `0002`).

</details>

**Zadanie 2.** Jaka będzie wartość AX?

```asm
mov ax, sp
push ax
push ax
pop bx
sub ax, sp
printReg ax
```

<details><summary>Rozwiązanie</summary>

| instrukcja | AX | SP | stos |
|---|---|---|---|
| `mov ax, sp` | x | x | `[]` |
| `push ax` | x | x − 2 | `[x]` |
| `push ax` | x | x − 4 | `[x, x]` |
| `pop bx` | x (BX = x) | x − 2 | `[x]` |
| `sub ax, sp` | x − (x − 2) = 2 | | |

**AX = `0002`**. Liczy się tylko to, co **w tej chwili** leży na stosie: 2 × push − 1 × pop = 1 element = 2 bajty.

</details>

**Zadanie 3.** Jaka będzie wartość AX?

```asm
d:  add ax, ax
    ret
_start:
    mov ax, 3
    call d
    call d
    printReg ax
    return0
```

<details><summary>Rozwiązanie</summary>

Wykonanie zaczyna się od `_start`. Podprogram `d` podwaja AX i wraca.

| instrukcja | AX | SP | stos |
|---|---|---|---|
| `mov ax, 3` | 3 | x | `[]` |
| `call d` | | x − 4 | `[r1]` |
| `add ax, ax` | 6 | x − 4 | |
| `ret` | | x | `[]` — powrót do drugiego `call` |
| `call d` | | x − 4 | `[r2]` |
| `add ax, ax` | 12 | | |
| `ret` | | x | `[]` — powrót do `printReg` |

12 = `C` → **AX = `000C`**.

</details>

**Zadanie 4.** Co wypisze program (napisz wynik dokładnie)?

```c
#include <stdio.h>
int main(){ int A=5, *p=&A; *p = *p + 2; printf("%d\n", A); return 0; }
```

<details><summary>Rozwiązanie</summary>

`p = &A`, więc `*p` to A. `*p = *p + 2` to `A = A + 2 = 7`. Wypisze **`7`**.

</details>

**Zadanie 5.** Co wypisze program?

```c
#include <stdio.h>
int main(){ int a=1, b=2, *p=&a, *q=&b; *p = *q; *q = 3; printf("%d %d\n", a, b); return 0; }
```

<details><summary>Rozwiązanie</summary>

`p → a`, `q → b`. `*p = *q` → `a = b = 2`. `*q = 3` → `b = 3`. Wypisze **`2 3`**.

</details>

**Zadanie 6.** Co wypisze program? (Porównaj z zadaniem 5.)

```c
#include <stdio.h>
int main(){ int a=1, b=2, *p=&a, *q=&b; p = q; *p = 5; printf("%d %d\n", a, b); return 0; }
```

<details><summary>Rozwiązanie</summary>

`p = q` kopiuje **adres** — teraz p też wskazuje na b (a się nie zmienia). `*p = 5` → `b = 5`. Wypisze **`1 5`**.

</details>

**Zadanie 7.** Co wypisze program w Pythonie?

```python
def f(a, b):
    a = a + 1
    b.append(a)
x = 1; L = [1]
f(x, L); f(x, L)
print(x, L)
```

<details><summary>Rozwiązanie</summary>

`a` to liczba — `a = a + 1` zmienia tylko lokalne `a` (= 2); `x` zostaje 1. `b` to **ta sama lista** co L — `append(2)` ją zmienia. Drugie wywołanie znów dostaje x = 1, więc znów dokłada 2. Wypisze **`1 [1, 2, 2]`**.

</details>

### Poziom testu

**Zadanie 8.** Jaka będzie wartość SI?

```asm
a:  call b
    ret
b:  call c
    ret
c:  mov si, ax
    sub si, sp
    ret
_start:
    mov ax, sp
    call a
    printReg si
    return0
```

<details><summary>Rozwiązanie</summary>

AX = x. Wywołania: `_start` → `call a` (x − 4) → `call b` (x − 8) → `call c` (x − 12). W `c`: SI = AX − SP = x − (x − 12) = 12. Potem trzy `ret` wracają po kolei (c → b → a → `_start`), SP = x.

| instrukcja | SP | stos |
|---|---|---|
| `call a` | x − 4 | `[r_start]` |
| `call b` | x − 8 | `[r_start, r_a]` |
| `call c` | x − 12 | `[r_start, r_a, r_b]` |
| `sub si, sp` | x − 12 | SI = 12 |

12 = `C` → **SI = `000C`**.

</details>

**Zadanie 9.** Jaka będzie wartość SI i CX?

```asm
f:   cmp cx, 0
     jg  els
     mov si, di
     sub si, sp
     ret
els: push cx
     sub cx, 1
     call f
     pop cx
     ret
_start:
     mov cx, 4
     mov di, sp
     call f
     printReg si
     printReg cx
     return0
```

<details><summary>Rozwiązanie</summary>

DI = x. Każde „zejście” przy CX > 0 dokłada `push cx` (2 B) + `call f` (4 B) = 6 B. Zejść jest 4 (CX = 4, 3, 2, 1), plus pierwsze `call f` z `_start` (4 B).

W chwili `sub si, sp` (CX = 0): SP = x − 4 − 4·6 = x − 28 → SI = 28 = **`001C`**.

CX: każdy poziom zdejmuje swoje `pop cx` przed `ret` — odtwarza wartość, którą miał przed `sub cx, 1`. Najwyższy poziom odtwarza CX = 4 → **CX = `0004`**.

| moment | CX | SP | stos |
|---|---|---|---|
| po `call f` z `_start` | 4 | x − 4 | `[r0]` |
| po `push cx`, `call f` | 3 | x − 10 | `[r0, 4, r]` |
| … | 2 | x − 16 | `[r0, 4, r, 3, r]` |
| … | 1 | x − 22 | … |
| … | 0 | x − 28 | `[r0, 4, r, 3, r, 2, r, 1, r]` |

</details>

**Zadanie 10.** Jaka będzie wartość AX?

```asm
f:  pop bx
    sub ax, sp
    printReg ax
    return0
_start:
    mov ax, sp
    call f
    add ax, 100
    printReg ax
    return0
```

<details><summary>Rozwiązanie</summary>

AX = x. `call f`: SP = x − 4, na stosie 4-bajtowy adres powrotu. `pop bx` zdejmuje **2 bajty** (połowę adresu): SP = x − 2. AX = x − (x − 2) = 2. Program kończy się w `f` (`return0`), więc `add ax, 100` nigdy się nie wykona. Wypisze **`ax = 0002`** (jeden raz).

</details>

**Zadanie 11.** Jaka będzie wartość AX?

```asm
    mov cx, 3
    mov ax, sp
l:  call m
m:  sub cx, 1
    jg  l
    sub ax, sp
    printReg ax
```

<details><summary>Rozwiązanie</summary>

Nie ma `ret` — `call m` działa jak skok do następnej linii, ale za każdym razem SP maleje o 4.

| przebieg | `call m` → SP | CX po `sub` | `jg l`? |
|---|---|---|---|
| 1 | x − 4 | 2 | tak |
| 2 | x − 8 | 1 | tak |
| 3 | x − 12 | 0 | nie |

AX = x − (x − 12) = 12 → **AX = `000C`**.

</details>

**Zadanie 12.** Podprogram `leng` z wykładu (4.3) wywołano tak:

```asm
_start:
      mov  ax, 200
      mov  bx, 3
      call leng
      printReg cx
      printReg ax
      return0
```

Co wypisze program?

<details><summary>Rozwiązanie</summary>

`leng` liczy cyfry n = 200 w systemie trójkowym. Pętla (warunek `n > b − 1`, czyli n > 2):

| n | L (CX) |
|---|---|
| 200 | 1 |
| 66 | 2 |
| 22 | 3 |
| 7 | 4 |
| 2 | 5 — koniec (2 > 2 to fałsz) |

CX = 5. AX podprogram zachował (`push ax` na początku, `pop ax` na końcu), więc AX = 200 = `C8`. Wypisze **`cx = 0005`**, **`ax = 00C8`**. (Sprawdzenie: 200 = 21102 trójkowo — 5 cyfr.)

</details>

**Zadanie 13.** Jakie wartości AX i CX wypisze program?

```asm
s:   push ax
     push bx
     mov  ax, 1
     mov  bx, 1
     add  cx, ax
     pop  ax
     pop  bx
     ret
_start:
     mov  ax, 3
     mov  bx, 8
     mov  cx, 0
     call s
     sub  ax, bx
     printReg ax
     printReg cx
     return0
```

<details><summary>Rozwiązanie</summary>

W `s`: stos `[r, 3, 8]` (AX = 3 odłożone pierwsze, BX = 8 drugie). CX = 0 + 1 = 1. `pop ax` zdejmuje **ostatnio** położone 8 → AX = 8; `pop bx` → BX = 3. Pary push/pop są w złej kolejności, więc AX i BX się zamieniły! Stos znów `[r]` — `ret` wraca poprawnie.

`sub ax, bx` → 8 − 3 = 5. Wypisze **`ax = 0005`**, **`cx = 0001`**.

</details>

**Zadanie 14.** Co wypisze program?

```c
#include <stdio.h>
void f(int a, int *b){ a = a + 1; *b = *b + a; }
int main(){ int x=1, y=10; f(x, &y); printf("%d %d\n", x, y); return 0; }
```

<details><summary>Rozwiązanie</summary>

`a` dostaje **kopię** x (1), `b` — **adres** y. W f: a = 2 (lokalnie), `*b = *b + a` → y = 10 + 2 = 12. x się nie zmienia. Wypisze **`1 12`**.

</details>

**Zadanie 15.** Wynikiem programu była liczba 26. Jakie liczby mogły być na wejściu? (Podaj wszystkie.)

```c
#include <stdio.h>
int main(){
    int A=4, B, *x=&A, *y=&B;
    scanf("%d", y);
    if (B/A == 3) *x = B;
    else A = 0;
    printf("%d\n", *x + *y);
    return 0; }
```

<details><summary>Rozwiązanie</summary>

`x → A`, `y → B`; `scanf` wczytuje do **B**. Wypisuje A + B.

- Gałąź „tak” (`B/4 == 3`, czyli B = 12, 13, 14, 15): A = B → wypisze 2B. 2B = 26 → B = 13 ✔ (13/4 = 3).
- Gałąź „nie”: A = 0 → wypisze B. B = 26, a 26/4 = 6 ≠ 3, więc naprawdę idziemy do „nie” ✔.

Odpowiedź: **13, 26**. Pułapka: łatwo zapomnieć o gałęzi `else`.

</details>

**Zadanie 16.** Wynikiem programu była liczba 16. Jakie **dodatnie** liczby mogły być na wejściu?

```c
#include <stdio.h>
int main(){
    int A, *x=&A, *y=x;
    scanf("%d", &A);
    *y = *x / 3;
    printf("%d\n", A * (*x));
    return 0; }
```

<details><summary>Rozwiązanie</summary>

`x` i `y` wskazują oba na A. `*y = *x / 3` to `A = A / 3` (całkowicie). Wypisuje A · A = 16 → A = 4 (po dzieleniu). Wejście n z n/3 = 4: **12, 13, 14**. (Bez warunku „dodatnie” pasowałyby też −12, −13, −14, bo w C −13/3 = −4.)

</details>

**Zadanie 17.** Co wypisze program?

```c
#include <stdio.h>
int main(){ int t[3]={10,20,30}, *p=t; *p += 1; p++; *p += 5; printf("%d %d %d\n", t[0], t[1], t[2]); return 0; }
```

<details><summary>Rozwiązanie</summary>

`p = t` — p wskazuje na t[0]. `*p += 1` → t[0] = 11. `p++` → p wskazuje na t[1] (wartości bez zmian). `*p += 5` → t[1] = 25. Wypisze **`11 25 30`**.

</details>

**Zadanie 18.** Co wypisze program?

```c
#include <stdio.h>
void g(int a[], int n){ a[0] = n; n = 0; }
int main(){ int t[2]={1,2}, n=5; g(t, n); printf("%d %d %d\n", t[0], t[1], n); return 0; }
```

<details><summary>Rozwiązanie</summary>

Tablica przekazywana jest jako adres — `a[0] = 5` zmienia t[0]. `n` to kopia — `n = 0` nie zmienia n w main. Wypisze **`5 2 5`**.

</details>

**Zadanie 19.** Co wypisze program w C++?

```cpp
#include <stdio.h>
void f(int &a, int b){ a = a + b; b = 0; }
int main(){ int x=3, y=4; f(x, y); f(x, y); printf("%d %d\n", x, y); return 0; }
```

<details><summary>Rozwiązanie</summary>

`a` to referencja do x, `b` — kopia y. Po pierwszym wywołaniu x = 3 + 4 = 7, po drugim x = 7 + 4 = 11. `b = 0` nie zmienia y. Wypisze **`11 4`**.

</details>

**Zadanie 20.** Co wypisze program w Pythonie?

```python
def g(t):
    t += [5]
    t = [0]
    t.append(9)
L = [1]
g(L)
print(L)
```

<details><summary>Rozwiązanie</summary>

`t += [5]` zmienia **tę samą** listę co L → L = [1, 5]. `t = [0]` tylko przestawia lokalną nazwę t na nową listę — L już się nie zmienia; `append(9)` dodaje do nowej listy. Wypisze **`[1, 5]`**.

</details>

### Trudniejsze

**Zadanie 21.** Po wykonaniu programu wypisano `si = 0014`. Jaka była początkowa wartość CX, jeśli wiadomo, że 0 ≤ CX < 100?

```asm
f:   cmp cx, 0
     jng k
     sub cx, 1
     call f
     ret
k:   sub si, sp
     ret
_start:
     mov si, sp
     call f
     printReg si
     return0
```

<details><summary>Rozwiązanie</summary>

SI = x. Do `k` dochodzimy po jednym `call` z `_start` i po jednym `call f` dla każdej wartości CX > 0. Dla CX = n jest więc n + 1 wywołań: SI = 4(n + 1). `0014` = 20 → n + 1 = 5 → **CX = 4** (hex `0004`). Sprawdzenie przeszukaniem CX = 0…99: pasuje tylko 4.

</details>

**Zadanie 22.** Po wykonaniu wypisano `ax = 0028`. Jaka mogła być początkowa wartość BX, jeśli BX < `8000` (hex)? Podaj wszystkie (hex).

```asm
mov  ax, sp
push bx
push bx
call f
f:  sub ax, sp
    mul bx
    printReg ax
```

<details><summary>Rozwiązanie</summary>

Na stosie: 2 + 2 + 4 = 8 bajtów → po `sub` AX = 8. `mul bx` → AX = (8 · BX) mod 65536. Ma być `28` = 40.

8 · BX = 40 + 65536·k → BX = 5 + 8192·k (8192 = `2000` hex). Dla BX < `8000`: k = 0, 1, 2, 3 → **BX = 5, 2005, 4005, 6005** (hex). Sprawdzone przeszukaniem wszystkich 65536 wartości (bez ograniczenia doszłyby jeszcze `8005`, `A005`, `C005`, `E005`). Pułapka: AX liczy się modulo 65536 — rozwiązań jest więcej niż jedno (patrz 3.9).

</details>

**Zadanie 23.** Program z testu 2023 (4.7) uruchomiono z `mov cx, 4` w linii (13), a na końcu dopisano `printReg ax`. Co wypisze?

<details><summary>Rozwiązanie</summary>

**SI**: wywołań `call` jest 4 + 1 = 5 → SI = 20 = **`0014`**.

**AX**: linie (07)–(10) wykonują się przy powrotach z rekurencji (po każdym `call f` z linii 06), czyli 4 razy. To krok Fibonacciego: (AX, BX) → (BX, AX + BX).

| powrót | AX | BX |
|---|---|---|
| start | 1 | 1 |
| 1 | 1 | 2 |
| 2 | 2 | 3 |
| 3 | 3 | 5 |
| 4 | 5 | 8 |

Wypisze **`si = 0014`**, **`ax = 0005`** (symulator).

</details>

**Zadanie 24.** Wynikiem programu była liczba 12. Jakie liczby (całkowite, także ujemne) mogły być na wejściu?

```c
#include <stdio.h>
int main(){
    int A=2, B, *x=&B, *y=&A;
    scanf("%d", x);
    *y = *x / *y;
    B = B - A;
    printf("%d\n", (*x) * (*y));
    return 0; }
```

<details><summary>Rozwiązanie</summary>

Uwaga: tu **x → B**, **y → A** (odwrotnie niż zwykle!). Wejście n trafia do B.

- `*y = *x / *y` → A = n / 2 (całkowicie).
- `B = B − A` → B = n − n/2.
- Wypisuje B · A = (n − n/2) · (n/2).

Dla n ≥ 0 i n parzystego: (n/2)² = 12 — brak rozwiązania. Dla n nieparzystego n = 2k + 1: A = k, B = k + 1, k(k + 1) = 12 → k = 3 → **n = 7**. Dla ujemnych: C obcina do zera, n = −7 → A = −3, B = −7 − (−3) = −4, iloczyn = 12 → **n = −7**.

Odpowiedź: **7, −7** (gcc, wejścia −200…200).

</details>

**Zadanie 25.** Co wypisze program? (Dwie pułapki.)

```c
#include <stdio.h>
void swap(int *a, int *b){ int *t; t = a; a = b; b = t; }
int main(){
    int X=1, Y=2;
    swap(&X, &Y);
    printf("%d %d\n", X, Y);
    int t[3]={4,8,15}, *p=t;
    (*p)++;
    *p++;
    printf("%d %d %d %d\n", t[0], t[1], t[2], *p);
    return 0; }
```

<details><summary>Rozwiązanie</summary>

1. `swap` zamienia miejscami **wskaźniki** `a` i `b` (lokalne kopie adresów), a nie wartości `*a`, `*b`. X i Y bez zmian → **`1 2`**.
2. `(*p)++` → t[0] = 5. `*p++` → `++` dotyczy p (wiąże mocniej niż `*`): p przesuwa się na t[1], wartość nie zmienia się. `*p` = t[1] = 8 → **`5 8 15 8`**.

Wynik:

```text
1 2
5 8 15 8
```

</details>
