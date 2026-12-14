# 9. Przetwarzanie tekstu i wyrażenia regularne

Ostatni temat wykładu: jak komputer przechowuje **tekst**. Tekst to ciąg znaków, a każdy znak to w środku liczba (kod ASCII). Poznasz znaki i napisy w C i w Pythonie, funkcje `getchar`/`putchar`, konwersje typów, a na koniec **wyrażenia regularne** (ang. *regular expressions*) — krótkie wzorce, którymi sprawdzamy, czy napis „wygląda tak, jak chcemy”.

Na teście jest zwykle **jedno zadanie z wyrażeń regularnych w Pythonie** (`re.search`): dostajesz listę napisów albo linie tekstu i jeden–dwa wzorce, a masz policzyć, ile napisów pasuje (Test 2025, zad. 6) albo podać, które linie wypisze program (Test 2024, zad. 3). To zadanie da się rozwiązać w 100% mechanicznie — przepis jest w podrozdziale 9.6.

@[video](09-przetwarzanie-tekstu.mp4)

## 9.1. Znak i tekst

> **Definicja.** **Znak** (ang. *character*) to jedna litera, cyfra, spacja, znak interpunkcyjny itp. **Tekst** (napis, ang. *string*) to **ciąg znaków**.

W języku C to dwa różne typy:

| zapis w C | co to jest | typ |
|---|---|---|
| `'A'` (apostrofy) | **jeden znak** | `char` |
| `"A"` (cudzysłów) | **tekst** złożony z jednego znaku | tablica znaków |

W Pythonie **nie ma osobnego typu „znak”**. `'A'` i `"A"` to dokładnie to samo: tekst długości 1. Apostrofy i cudzysłowy są w Pythonie zamienne (`'Python is OK'` i `"C is OK"` to teksty).

> **Zapamiętaj.** W C: apostrofy = jeden znak, cudzysłów = napis. W Pythonie: wszystko to napisy, znak = napis długości 1.

### Znak w C: `char`, `printf("%c")`, `scanf("%c")`

```c
#include <stdio.h>
int main(void) {
  char c1;            /* deklaracja zmiennej znakowej */
  c1 = 'A';           /* przypisanie stałej znakowej */
  printf("%c\n", c1); /* %c = wypisz jako znak */
  return 0; }
```

Wynik: `A`. Specyfikator formatu (ang. *format specifier*) `%c` mówi „wypisz jeden znak”. Wczytanie jednego znaku: `scanf("%c", &c1);` — wczytuje **tylko pierwszy znak** wejścia. Dla wejścia `Hello world!` program z `scanf("%c", &c1); printf("%c\n", c1);` wypisze `H`. W Pythonie to samo: `c1 = input()` wczytuje całą linię, a `print(c1[0])` wypisuje jej pierwszy znak `H`.

## 9.2. ASCII — znaki to liczby

> **Definicja.** **ASCII** (ang. *American Standard Code for Information Interchange*) to tabela, która każdemu znakowi przypisuje liczbę 0–127 — jego **kod**. Komputer przechowuje znak jako ten kod (1 bajt). Nowocześniejszy standard **Unicode** (kodowanie UTF-8) obejmuje też polskie litery itd., ale dla pierwszych 128 znaków kody są takie same jak w ASCII.

Kodów nie trzeba znać na pamięć — wystarczy kilka kotwic i zasada, że **cyfry, wielkie litery i małe litery leżą w ASCII po kolei**:

| znak | kod (dziesiętnie) | kod (hex) |
|---|---|---|
| spacja `' '` | 32 | 20 |
| `'0'` … `'9'` | 48 … 57 | 30 … 39 |
| `'A'` … `'Z'` | 65 … 90 | 41 … 5A |
| `'a'` … `'z'` | 97 … 122 | 61 … 7A |
| znak nowej linii `'\n'` | 10 | 0A |
| koniec napisu `'\0'` | 0 | 00 |

Z tego wynikają trzy sztuczki, które pojawiają się w kodzie bardzo często:

- **cyfra-znak → liczba:** `'7' - '0'` = 55 − 48 = **7**;
- **wielka → mała litera:** dodaj `'a' - 'A'` = 97 − 65 = **32** (np. `'C' + 32` = `'c'`);
- **czy znak to wielka litera:** `'A' <= x && x <= 'Z'` (porównujemy kody).

> **Uwaga!** Znak `'7'` (kod 55) to **nie** liczba 7. Liczbę dostajesz dopiero po odjęciu `'0'`.

### `ord()` i `chr()` w Pythonie

W Pythonie zamianę znak ↔ kod robią funkcje:

- `ord(znak)` → kod (liczba całkowita), np. `ord('A')` = 65,
- `chr(kod)` → znak, np. `chr(97)` = `'a'`.

```python
x = 'A'
p = ord(x)
print(p)      # 65
x = chr(p)
print(x)      # A
```

W C nie potrzeba funkcji: `char` **jest** liczbą. To samo w C:

```c
char x = 'A';
int  p = x;           /* p dostaje kod 65 */
printf("%d\n", p);    /* %d: wypisz jako liczbę -> 65 */
x = p;
printf("%c\n", x);    /* %c: wypisz jako znak  -> A  */
```

Wynik obu programów: `65`, potem `A`. Ta sama wartość wypisana przez `%d` daje liczbę, przez `%c` — znak.

## 9.3. Konwersje typów

> **Definicja.** **Konwersja typu** zamienia wartość jednego typu na odpowiadającą jej wartość innego typu.
> - **Jawna** (ang. *explicit*) — piszemy ją sami: specjalną funkcją (Python: `int("12")` → 12, `str(5)` → `"5"`, `ord`, `chr`) albo **rzutowaniem** (ang. *type casting*) w C: `(char)t` — nowy typ w nawiasie przed wartością.
> - **Niejawna** (ang. *implicit*, *type coercion*) — kompilator robi ją sam, np. `last = t;` gdy `t` jest `int`, a `last` jest `char`: nowy typ „wynika” z typu zmiennej po lewej.

```python
X = int(input())   # tekst "41" -> liczba 41
print(X + 1)       # 42
```

Bez `int(...)` byłoby `"41" + 1` — błąd, bo nie można dodać liczby do tekstu.

## 9.4. `getchar`, `putchar` i EOF

Dwie funkcje wejścia–wyjścia z `stdio.h`:

- `int getchar(void)` — czyta **jeden znak** ze standardowego wejścia i zwraca jego kod. Gdy wejście się skończyło, zwraca specjalną wartość **EOF** (ang. *end of file*, „koniec pliku”; w praktyce −1).
- `int putchar(int)` — wypisuje jeden znak (zwraca go albo EOF przy błędzie).

> **Uwaga!** Wynik `getchar()` zapisujemy do zmiennej typu **`int`**, a nie `char` — bo EOF (−1) musi dać się odróżnić od każdego prawdziwego znaku.

Klasyczna pętla „czytaj znak po znaku do końca wejścia”:

```c
#include <stdio.h>
int main(){
  int t;
  char last;
  while ((t = getchar()) != EOF)   /* wczytaj znak do t; dopóki to nie koniec... */
    last = (char)t;                /* ...zapamiętaj go (rzutowanie int -> char) */
  putchar(last);
  putchar('\n'); }
```

Zapis `(t = getchar()) != EOF` robi dwie rzeczy naraz: przypisuje do `t` wczytany znak i porównuje go z EOF. Pętla przechodzi przez całe wejście, więc po niej w `last` jest **ostatni znak wejścia**.

Wejście ze slajdu (bez znaku nowej linii na końcu):

```text
Begin with the end in mind
(-) Stephen Covey
```

Wynik: `y` — ostatnia litera słowa „Covey”. Wersja z `last = t;` (bez rzutowania) działa identycznie: to konwersja niejawna.

> **Uwaga!** Gdyby wejście kończyło się znakiem nowej linii (Enter po „Covey”), ostatnim znakiem byłby `'\n'` i program wypisałby dwie puste linie. Na slajdzie wynik `y` zakłada brak Entera na końcu. (Sprawdzone: z Enterem wynik to dwa znaki `\n`.)

To samo w Pythonie:

```python
import sys
for line in sys.stdin:     # każda linia wejścia (razem z '\n' na końcu, jeśli jest)
    for ch in line:        # każdy znak linii
        last = ch
print(last)
```

Wynik: `y` (z tym samym zastrzeżeniem co do Entera na końcu).

### Przykład: zamiana wielkich liter na małe

```python
import sys
for line in sys.stdin:
    for x in line:
        if 'A' <= x and x <= 'Z':
            ch = ord(x) + ord('a') - ord('A')   # kod + 32
            print(chr(ch), end='')
        else:
            print(x, end='')
```

`print(..., end='')` wypisuje bez przechodzenia do nowej linii. Wejście `Ali Baba and the Forty Thieves` → wynik `ali baba and the forty thieves`. Wersja w C:

```c
#include <stdio.h>
int main(){
  char x, ch;
  while (scanf("%c", &x) != EOF){       /* scanf też zwraca EOF na końcu wejścia */
    if ('A' <= x && x <= 'Z'){
      ch = x + ('a' - 'A');
      printf("%c", ch); }
    else
      printf("%c", x);
  }
}
```

## 9.5. Napisy (teksty)

### Napis w C = tablica znaków zakończona `'\0'`

```c
char Text[] = "I like PUT";
```

| indeks | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| znak | `I` | spacja | `l` | `i` | `k` | `e` | spacja | `P` | `U` | `T` | `\0` |
| kod | 73 | 32 | 108 | 105 | 107 | 101 | 32 | 80 | 85 | 84 | 0 |

> **Definicja.** W C napis to **tablica znaków**, a jego koniec oznacza **znacznik końca** (ang. *end marker*) — znak `'\0'` o kodzie 0. Długość napisu = liczba znaków **przed** `'\0'`.

- `strlen(Text)` (z `string.h`) = długość napisu, **bez** `'\0'`;
- `sizeof Text` = rozmiar tablicy w bajtach, **z** `'\0'`.

```c
char Text[] = "Go";
printf("%d\n", strlen(Text));   /* 2 */
printf("%d\n", sizeof Text);    /* 3  ('G', 'o', '\0') */
```

Wczytywanie i wypisywanie napisu: `scanf("%s", Text)` i `printf("%s", Text)`. **`scanf("%s")` czyta tylko do pierwszej spacji**: dla wejścia `Hello world!` w tablicy będzie `Hello`. Całą linię czyta `fgets(msg, 100, stdin)`.

> **Uwaga!** Napisów w C **nie porównuje się** przez `==` — porównałoby to adresy tablic, więc `Expected == Provided` daje fałsz nawet dla takich samych tekstów (program ze slajdu wypisuje `Wrong!`). Poprawnie: `strcmp(a, b)` zwraca 0, gdy napisy są równe, więc `if (!strcmp(Expected, Provided))` → `OK`. W Pythonie `==` porównuje treść i działa od razu.

### Napis w Pythonie

```python
s = "Informatyka"
print(len(s))     # 11  — długość (Python nie ma '\0')
print(s[0])       # I   — indeksy od 0
print(s[-1])      # a   — indeks ujemny liczy od końca
print(s[2:5])     # for — wycinek: znaki 2, 3, 4 (bez 5!)
```

Funkcja `split()` dzieli linię na słowa (po spacjach) i daje listę:

```python
import sys
for line in sys.stdin:
    x = line.split()
    print(x[1])        # drugie słowo każdej linii
```

Dla limeryku ze slajdu (niżej) wypisze: `a`, `new`, `would`, `it's`, `3`.

## 9.6. Wyrażenia regularne

> **Definicja.** **Wyrażenie regularne** (ang. *regular expression*, w skrócie *regex*) to wzorzec opisujący **zbiór napisów**. Wyrażenie arytmetyczne `2·3+3` ma wartość 9 (liczbę), a wyrażenie regularne `Ala|Ola` ma wartość {„Ala”, „Ola”} (zbiór napisów). Pojęcie wprowadził Stephen Kleene.

W Pythonie:

```python
import re
res = re.search(wzorzec, tekst)
```

> **Definicja.** `re.search(wzorzec, tekst)` szuka **gdziekolwiek w tekście** fragmentu pasującego do wzorca. Zwraca obiekt dopasowania (traktowany w `if` jako prawda) albo `None` (fałsz). Wystarczy **jeden** pasujący fragment — reszta napisu może być dowolna.

To najważniejsza rzecz w tym rozdziale: `re.search("n", line)` jest prawdą dla każdej linii, która **zawiera** literę n, a nie tylko dla linii „n”. Żeby wymusić dopasowanie **całego** napisu, używamy kotwic `^` i `$` (niżej).

Przykłady ze slajdów działają na limeryku (Terry Walsh):

```text
It’s a favourite project of mine,
A new value of Pi to assign.
I  would fix it at 3,
For it's simpler, you see,
Than 3 point 1 4 1 5 9
```

i programie-filtrze, który wypisuje linie pasujące do wzorca:

```python
import sys
import re
for line in sys.stdin:
    if re.search("n", line):
        print(line, end='')
```

### Elementy wzorców — tabela

| element | znaczenie | przykład | pasuje do (fragmentu) |
|---|---|---|---|
| zwykły znak, np. `n` | ten znak | `n` | „mi**n**e” |
| sklejenie (konkatenacja) | najpierw jedno, potem drugie | `ne` | „mi**ne**” |
| `r1\|r2` | alternatywa: r1 **albo** r2 | `new\|9` | „**new**”, „**9**” |
| `r+` (plus Kleene’a) | r **jeden lub więcej** razy | `s+` | „s”, „ss”, „sss”… |
| `r*` (gwiazdka Kleene’a) | r **zero lub więcej** razy | `as*` | „a”, „as”, „ass”… |
| `r?` | r **zero lub jeden** raz (opcjonalne) | `colou?r` | „color”, „colour” |
| `r{n,m}` | r od n do m razy (`{n}` — dokładnie n) | `[0-9]{2,3}` | 2 lub 3 cyfry |
| `( )` | grupa — operator działa na całość | `(ab)+` | „ab”, „abab”… |
| `.` (kropka) | **dowolny jeden znak** (oprócz `\n`) | `a.c` | „abc”, „a c”, „a.c” |
| `[abc]` | **jeden** znak ze zbioru | `[,;]` | „,” albo „;” |
| `[a-z]` | jeden znak z zakresu | `[0-9]` | jedna cyfra |
| `[^abc]` | **jeden** znak **spoza** zbioru (dopełnienie) | `[^0-7]` | „8”, „x”, „-”… |
| `^` (poza nawiasem) | **początek** napisu | `^I` | napis zaczyna się od I |
| `$` | **koniec** napisu | `e$` | napis kończy się na e |
| `\` (ukośnik wsteczny) | ucieczka: następny znak specjalny staje się zwykłym | `\.` `\+` | kropka, plus |

(W tabeli `\|` to po prostu znak `|` — kreska pionowa.)

Kotwice ze slajdu:

| wzorzec | znaczenie |
|---|---|
| `^r$` | **cały** napis pasuje do r (dokładne dopasowanie) |
| `^r` | napis **zaczyna się** od czegoś pasującego do r |
| `r$` | napis **kończy się** czymś pasującym do r |
| `r` | gdzieś **w środku** jest coś pasującego do r |

Przydatne kombinacje ze slajdów: `[0123456789]+` = `[0-9]+` = liczba naturalna (ciąg cyfr); `.` = dowolny znak; `^.$` = napis z **dokładnie jednego** znaku.

### Przykłady ze slajdów (filtr na limeryku) — sprawdzone uruchomieniem

| wzorzec | wypisane linie | dlaczego |
|---|---|---|
| `n` | 1, 2, 5 | „mi**n**e”, „**n**ew”, „Tha**n**”; linie 3 i 4 nie mają litery n |
| `ne` | 1, 2 | „mi**ne**”, „**ne**w”; w linii 5 „Than 3” — po n jest spacja |
| `new\|9` | 2, 5 | „**new**” albo cyfra **9** |
| `s+` | 1, 2, 4 | „It’**s**”, „a**ss**ign”, „it'**s**” |
| `as+` | 2 | tylko „**ass**ign” ma a, a zaraz po nim s |
| `(a\| )s+` | 2, 4 | „**ass**ign” oraz „simpler” poprzedzone spacją: „** s**impler” |
| `as*` | 1, 2, 3, 5 | `s*` może być **zero** razy, więc wystarczy dowolne **a**; nie ma go tylko linia 4 |

Ostatni wiersz to klasyczna pułapka: `as*` znaczy „a, potem ewentualnie s-y”, czyli w praktyce „zawiera a”.

Ze slajdów o kotwicach (wzorzec sprawdzany na jednym słowie `x[k]` z `line.split()`):

- `re.search("^I$", x[0])` — pierwsze słowo to **dokładnie** „I” → tylko linia „I  would fix it at 3,”.
- `re.search("^I", x[0])` — pierwsze słowo **zaczyna się** od I → „It’s…” i „I  would…”.
- `re.search("e$", x[2])` — trzecie słowo **kończy się** na e → „favourite”, „value” (linie 1, 2).
- `re.search("e", x[2])` — trzecie słowo **zawiera** e → linie 1, 2 i 4 („simpler,”).

### Własności `+` i `*` ze slajdów

$$r^+ = r \mid rr \mid rrr \mid \dots \qquad r^* = \varepsilon \mid r \mid rr \mid rrr \mid \dots$$

gdzie $\varepsilon$ to **napis pusty**. Stąd `r+` = `rr*` = `r*r`. Zagadka z wykładu „czy `22*3` równa się `2+3`?” — jako wyrażenia regularne **tak**: `22*` = „2, potem zero lub więcej dwójek” = „co najmniej jedna 2” = `2+`. Oba opisują napisy 23, 223, 2223…

### Znaki specjalne i ucieczka `\`

Znaki `. ^ $ * + ? { } [ ] \ | ( )` mają specjalne znaczenie. Żeby szukać ich dosłownie, poprzedzamy je ukośnikiem: `\.` = kropka, `\+` = plus, `\$` = dolar. Wewnątrz nawiasu kwadratowego większość z nich traci moc: `[+.]` to po prostu „plus albo kropka”.

Szczegóły nawiasu kwadratowego `[...]`:

- zawsze oznacza **dokładnie jeden** znak;
- `-` **między** dwoma znakami tworzy zakres (`[a-z]`, `[0-7]`), a **na początku lub końcu** nawiasu jest zwykłym minusem: `[+-]` = plus albo minus, `[-+]` — to samo;
- `^` **na początku** nawiasu oznacza dopełnienie: `[^0-7]` = jeden znak, który **nie** jest cyfrą 0–7 (może to być 8, 9, litera, kropka, minus…).

> **Uwaga!** `^` ma dwa zupełnie różne znaczenia: **poza** nawiasem = początek napisu; **na początku nawiasu** = „nie te znaki”. We wzorcu `^[^0-7]` pierwszy daszek to kotwica, drugi — dopełnienie.

### `$` i znak nowej linii

Linie czytane przez `for line in sys.stdin` kończą się znakiem `'\n'`. W Pythonie `$` pasuje na samym końcu napisu **albo tuż przed końcowym `'\n'`**, więc `re.search("e,$", "mine,\n")` jest prawdą. Nie musisz się więc przejmować Enterem na końcu linii.

## 9.7. Przepis: czy napis pasuje do wzorca?

1. **Rozbierz wzorzec na elementy** i każdemu nadaj słowny opis. Element = jeden znak / nawias `[...]` / kropka / grupa `( )`, **razem z operatorem za nim** (`+ * ? {n,m}`). Np. `^[^0-7][0-7]+` = „początek; jeden znak nie-0–7; jedna lub więcej cyfr 0–7”.
2. **Sprawdź kotwice.**
   - Jest `^` → dopasowanie musi startować od **pierwszego** znaku napisu.
   - Jest `$` → dopasowanie musi kończyć się na **ostatnim** znaku.
   - Obie → wzorzec musi opisać **cały** napis.
   - Brak kotwicy → wystarczy **dowolny fragment**; resztę napisu ignorujesz.
3. **Szukaj dopasowania**: bez `^` próbuj zaczynać od każdej pozycji (0, 1, 2, …). Z każdej pozycji idź po elementach wzorca, dopasowując znak po znaku. `+` musi zjeść ≥ 1 znak, `*` i `?` mogą zjeść 0.
4. Jeśli udało się przejść **cały wzorzec** (i spełnić kotwice) — napis **pasuje**. Zapisz, **który fragment** pasuje (to najlepsze sprawdzenie).
5. Zrób **tabelkę**: napis | pasuje? | dlaczego (który fragment). Na koniec policz „tak”.
6. Uważaj na wynik `print`: `print(a, ",", b)` wypisuje elementy rozdzielone spacjami → `4 , 2`.

> **Wskazówka.** Przy „nie pasuje” wskaż konkretny powód: „brak znaku spełniającego element X”, „pierwszy znak jest cyfrą 0–7, a `^[^0-7]` tego zabrania”, „po dopasowaniu zostaje znak przed końcem, a jest `$`”.

## 9.8. Zadania z dawnych testów

### Test 2025-12-19, zad. 6

Jaki będzie wynik działania programu?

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

**Krok 1 — wzorzec 1:** `^[^0-7][0-7]+`

- `^` — od początku napisu,
- `[^0-7]` — **jeden** znak, który **nie** jest cyfrą 0–7,
- `[0-7]+` — **co najmniej jedna** cyfra 0–7,
- brak `$` → za tym może być cokolwiek.

Czyli: „napis zaczyna się od znaku spoza 0–7, a zaraz po nim jest cyfra 0–7”.

| napis | pasuje? | dlaczego (który fragment) |
|---|---|---|
| `-37` | tak | „-” nie jest cyfrą 0–7, potem „37” → fragment `-37` |
| `x1` | tak | „x”, potem „1” → `x1` |
| `.5` | tak | „.” (tu kropka w napisie to zwykły znak), potem „5” → `.5` |
| `+1e1` | tak | „+”, potem „1” → `+1`; reszta „e1” nie przeszkadza (brak `$`) |
| `6+5` | nie | pierwszy znak „6” **jest** cyfrą 0–7, a `^[^0-7]` tego zabrania |

`count1 = 4`.

**Krok 2 — wzorzec 2:** `[+-][0-7]+$`

- `[+-]` — jeden znak: plus albo minus,
- `[0-7]+` — co najmniej jedna cyfra 0–7,
- `$` — i to musi być **koniec** napisu,
- brak `^` → fragment może zaczynać się gdziekolwiek.

Czyli: „napis kończy się znakiem plus/minus i samymi cyframi 0–7”.

| napis | pasuje? | dlaczego (który fragment) |
|---|---|---|
| `-37` | tak | `-37` aż do końca |
| `x1` | nie | nie ma ani plusa, ani minusa |
| `.5` | nie | nie ma ani plusa, ani minusa (kropka to nie plus) |
| `+1e1` | nie | jedyny znak „+” stoi na początku; po nim „1”, potem „e” — litera przerywa cyfry przed końcem |
| `6+5` | tak | fragment `+5` na końcu |

`count2 = 2`.

**Krok 3 — wynik:** `print(count1, ",", count2)` wypisuje trzy rzeczy oddzielone spacjami:

```text
4 , 2
```

Zgodne z oficjalną odpowiedzią **4 , 2** (sprawdzone: `_work/check/09/t2025_z6.py`).

### Test 2024-12-19, zad. 3

```python
import sys
import re
for line in sys.stdin:
    if re.search("[a-z]+[,]", line):
       print(line, end='')
```

Na wejście podano ciąg instrukcji asemblera z zad. 2 i otrzymano nowy ciąg instrukcji. Jaka będzie szesnastkowa wartość rejestru AX po wykonaniu nowego ciągu instrukcji?

Instrukcje z zad. 2:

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

**Krok 1 — wzorzec:** `[a-z]+[,]` = „jedna lub więcej małych liter, a zaraz po nich przecinek” (`[,]` to po prostu przecinek). Brak kotwic — wystarczy, że gdzieś w linii jest np. „dx,”. W praktyce: **zostają linie z przecinkiem stojącym tuż po małej literze**, czyli instrukcje z dwoma argumentami.

| linia | pasuje? | dlaczego (który fragment) |
|---|---|---|
| `mov  dx, 8` | tak | `dx,` |
| `mov  bx, 4` | tak | `bx,` |
| `mov  ax, SP` | tak | `ax,` |
| `push ax` | nie | brak przecinka |
| `call e` | nie | brak przecinka |
| `e: sub ax, SP` | tak | `ax,` (dwukropek nie przeszkadza) |
| `mul bx` | nie | brak przecinka |
| `add ax, dx` | tak | `ax,` |

**Krok 2 — nowy program** (wypisane linie):

```asm
   mov  dx, 8
   mov  bx, 4
   mov  ax, SP
e: sub ax, SP
   add ax, dx
```

**Krok 3 — wykonanie** (szczegóły instrukcji: rozdziały 03 i 04). Nie ma już `push` ani `call`, więc nic nie zmienia SP:

| instrukcja | AX | DX |
|---|---|---|
| `mov dx, 8` | ? | 0008 |
| `mov ax, SP` | SP | 0008 |
| `sub ax, SP` | SP − SP = 0000 | 0008 |
| `add ax, dx` | 0008 | 0008 |

Odpowiedź: **AX = 0008** — zgodna z oficjalną (sprawdzone: filtr `_work/check/09/t2024_z3.py` + symulator `asm_sim.py` na `t2024_new.asm`).

> **Na teście.** W takich zadaniach regex jest tylko „sitem” — najpierw ustal starannie, które linie przechodzą, a dopiero potem licz program.

## 9.9. Typowe błędy i pułapki

1. **`re.search` szuka gdziekolwiek.** `[0-9]+` pasuje do „a1” — wystarczy jedna cyfra w środku. Całość wymuszają dopiero `^...$`.
2. **`^` w nawiasie i poza nim.** `^[0-7]` = „zaczyna się cyfrą 0–7”; `[^0-7]` = „jeden znak, który nie jest cyfrą 0–7”.
3. **`[^0-7]` to dokładnie jeden znak** — i to dowolny inny: litera, kropka, minus, a także cyfra **8 lub 9**.
4. **Cyfry 8 i 9 nie należą do `[0-7]`!** `^[0-7]+$` nie pasuje do „18”.
5. **`+` vs `*`.** `a+` wymaga co najmniej jednego a; `a*` może nie dopasować niczego. Wzorzec `[0-9]*` (bez kotwic) pasuje do **każdego** napisu — nawet „xyz” i pustego (pasuje napis pusty).
6. **`.` vs `\.`.** Kropka we wzorcu = dowolny znak; `\.` = kropka. Za to **kropka w badanym napisie** to zwykły znak (np. „.5” w Teście 2025).
7. **`-` w nawiasie.** Między znakami = zakres; na brzegu (`[+-]`, `[-a]`) = zwykły minus.
8. **Operator działa na element przed nim**: `ab+` = a, potem b-y; `(ab)+` = powtórzone „ab”.
9. **Alternatywa `|` ma najniższy priorytet**: `^kot|pies$` = „zaczyna się od kot” **albo** „kończy się na pies”. Grupa: `^(kot|pies)$`.
10. **`print(a, ",", b)`** → `4 , 2` (ze spacjami).
11. **C:** `'A'` ≠ `"A"`; napisy porównuje `strcmp`, nie `==`; `strlen` bez `'\0'`, `sizeof` z `'\0'`; `scanf("%s")` czyta do spacji.
12. **getchar:** ostatnim znakiem wejścia bywa `'\n'`; wynik `getchar` trzymaj w `int`.

## 9.10. Ściąga

| temat | fakt |
|---|---|
| C: `'A'` / `"A"` | znak (`char`) / napis (tablica `{'A','\0'}`) |
| ASCII | `'0'`=48, `'A'`=65, `'a'`=97, spacja=32, `'\n'`=10, `'\0'`=0 |
| sztuczki | `c - '0'` = wartość cyfry; `'a' - 'A'` = 32 |
| Python | `ord('A')`=65, `chr(97)`=`'a'`, `len`, `s[i]`, `s[-1]`, `s[a:b]` (bez b), `split()` |
| C wejście | `getchar()` → kod albo EOF; `putchar(c)`; `scanf("%c")`, `scanf("%s")` (do spacji) |
| konwersje | jawna: `int()`, `(char)t`; niejawna: `last = t;` |
| `re.search(w, s)` | szuka fragmentu **gdziekolwiek**; obiekt albo `None` |
| `^` / `$` | początek / koniec napisu (`$` także przed końcowym `\n`) |
| `.` / `\.` | dowolny znak / kropka |
| `[abc]` `[a-z]` `[^abc]` | jeden znak ze zbioru / z zakresu / spoza zbioru |
| `*` `+` `?` `{n,m}` | 0+, 1+, 0 lub 1, od n do m razy |
| `r1\|r2`, `( )` | alternatywa, grupa |

## 9.11. Trening

Wszystkie odpowiedzi sprawdzone uruchomieniem (`_work/check/09/trening/`: `regex_tasks.py`, `t7.py`, `t8.py`, `h3.py`, `h5.py` + pliki `in_*.txt`, programy C `r6.c`, `t10.c`, `t11.c`, `h4.c`, `h8.c`). W zadaniach z listą `L` program ma zawsze postać jak w Teście 2025:

```python
import re
count1, count2 = 0, 0
for w in L:
    if re.search(P1, w): count1 += 1
    if re.search(P2, w): count2 += 1
print(count1, ",", count2)
```

Podaję tylko `L`, `P1` i `P2`.

### Rozgrzewka

**Zadanie R1.** Co wypisze program?

```python
print(ord('a') - ord('A'), chr(ord('C') + 2), ord('7') - ord('0'))
```

<details><summary>Rozwiązanie</summary>

- `ord('a') - ord('A')` = 97 − 65 = 32,
- `ord('C')` = 67, +2 = 69 → `chr(69)` = `E` (litery idą po kolei: C, D, E),
- `ord('7') - ord('0')` = 55 − 48 = 7.

Wynik: `32 E 7`.
</details>

**Zadanie R2.** `L = ["ac", "abc", "abbbc", "abd", "xacx"]`, `P1 = "ab*c"`, `P2 = "ab+c"`.

<details><summary>Rozwiązanie</summary>

`ab*c` = a, zero lub więcej b, c. `ab+c` = a, co najmniej jedno b, c.

| napis | P1 | P2 |
|---|---|---|
| `ac` | tak (`ac`, zero b) | nie (brak b) |
| `abc` | tak | tak |
| `abbbc` | tak | tak |
| `abd` | nie (po b jest d, nie c) | nie |
| `xacx` | tak (fragment `ac` w środku) | nie |

Wynik: `4 , 2`.
</details>

**Zadanie R3.** `L = ["ala", "kot", "as", "ma", "a"]`, `P1 = "^a"`, `P2 = "a$"`.

<details><summary>Rozwiązanie</summary>

`^a` = zaczyna się od a; `a$` = kończy się na a.

| napis | P1 | P2 |
|---|---|---|
| `ala` | tak | tak |
| `kot` | nie | nie |
| `as` | tak | nie (kończy się na s) |
| `ma` | nie | tak |
| `a` | tak | tak |

Wynik: `3 , 3`.
</details>

**Zadanie R4.** `L = ["123", "a1", "12b", "", "007"]`, `P1 = "[0-9]+"`, `P2 = "^[0-9]+$"`.

<details><summary>Rozwiązanie</summary>

P1 = „gdzieś jest co najmniej jedna cyfra”; P2 = „cały napis to same cyfry (co najmniej jedna)”.

| napis | P1 | P2 |
|---|---|---|
| `123` | tak | tak |
| `a1` | tak (`1`) | nie (litera a) |
| `12b` | tak (`12`) | nie (b przed końcem) |
| `""` (pusty) | nie (brak cyfry) | nie (`+` wymaga cyfry) |
| `007` | tak | tak |

Wynik: `4 , 2`.
</details>

**Zadanie R5 (kropka).** `L = ["3.5", "35", "3,5", "a.b", "7.25"]`, `P1 = "^[0-9].[0-9]$"`, `P2 = "^[0-9]\.[0-9]$"`.

<details><summary>Rozwiązanie</summary>

Oba wzorce opisują napis **dokładnie trzyznakowy**: cyfra, coś, cyfra. W P1 środkowy znak jest dowolny (`.`), w P2 musi być kropką (`\.`).

| napis | P1 | P2 |
|---|---|---|
| `3.5` | tak | tak |
| `35` | nie (tylko 2 znaki) | nie |
| `3,5` | tak (przecinek to „dowolny znak”) | nie (przecinek to nie kropka) |
| `a.b` | nie (a nie jest cyfrą) | nie |
| `7.25` | nie (4 znaki, a jest `$`) | nie |

Wynik: `2 , 1`.
</details>

**Zadanie R6.** Co wypisze program w C?

```c
#include <stdio.h>
int main(){
  char c = 'A' + 2;
  int d = '9' - '0';
  printf("%c %d %d\n", c, c, d);
  return 0; }
```

<details><summary>Rozwiązanie</summary>

- `'A' + 2` = 65 + 2 = 67 → `c` ma kod 67, czyli `'C'`.
- `%c` wypisze `C`, `%d` tej samej wartości — `67`.
- `'9' - '0'` = 57 − 48 = 9.

Wynik: `C 67 9`.
</details>

**Zadanie R7.** Co wypisze program?

```python
s = "Informatyka"
print(len(s), s[0], s[-1], s[2:5])
```

<details><summary>Rozwiązanie</summary>

Indeksy: I0 n1 f2 o3 r4 m5 a6 t7 y8 k9 a10. `len` = 11; `s[0]` = `I`; `s[-1]` = ostatni = `a`; `s[2:5]` = znaki 2, 3, 4 = `for`.

Wynik: `11 I a for`.
</details>

### Poziom testu

**Zadanie T1.** `L = ["a1", "1a", "aa1", "a", "b22"]`, `P1 = "^[a-z][0-9]+$"`, `P2 = "[a-z]+[0-9]"`.

<details><summary>Rozwiązanie</summary>

P1 = cały napis: **jedna** mała litera, potem same cyfry (≥ 1). P2 = gdzieś: litery (≥ 1) i zaraz po nich cyfra.

| napis | P1 | P2 |
|---|---|---|
| `a1` | tak | tak (`a1`) |
| `1a` | nie (zaczyna się cyfrą) | nie (po literze a nie ma już nic) |
| `aa1` | nie (dwie litery, a `[a-z]` to jedna) | tak (`aa1`) |
| `a` | nie (brak cyfry) | nie |
| `b22` | tak | tak (`b2`) |

Wynik: `2 , 3`.
</details>

**Zadanie T2.** `L = ["x=5", "y==3", "z=", "=7", "ab=12"]`, `P1 = "^[a-z]+=[0-9]"`, `P2 = "=[0-9]*$"`.

<details><summary>Rozwiązanie</summary>

P1 = od początku: litery (≥ 1), znak `=`, cyfra. P2 = na końcu: `=` i zero lub więcej cyfr.

| napis | P1 | P2 |
|---|---|---|
| `x=5` | tak | tak (`=5`) |
| `y==3` | nie (po `y=` jest drugie `=`, a nie cyfra) | tak (`=3`, drugi znak `=`) |
| `z=` | nie (brak cyfry) | tak (`=` i zero cyfr — `*`!) |
| `=7` | nie (nie zaczyna się literą) | tak |
| `ab=12` | tak (`ab=1`) | tak (`=12`) |

Wynik: `2 , 5`. Pułapka: przez `*` wzorzec P2 pasuje nawet do „z=”.
</details>

**Zadanie T3 (cyfry 8–9).** `L = ["18", "70", "777", "8", "-9"]`, `P1 = "^[0-7]+$"`, `P2 = "[^0-7]"`.

<details><summary>Rozwiązanie</summary>

P1 = cały napis z cyfr 0–7 (cyfr ósemkowych). P2 = gdzieś jest znak, który nie jest cyfrą 0–7.

| napis | P1 | P2 |
|---|---|---|
| `18` | nie (8 to nie 0–7) | tak (`8`) |
| `70` | tak | nie |
| `777` | tak | nie |
| `8` | nie | tak |
| `-9` | nie | tak (`-`) |

Wynik: `2 , 3`. Zauważ: P2 pasuje dokładnie tam, gdzie P1 nie pasuje (dla niepustych napisów).
</details>

**Zadanie T4 (alternatywa).** `L = ["kot", "kotek", "pies", "psy", "kto"]`, `P1 = "^(kot|pies)$"`, `P2 = "ko|ps"`.

<details><summary>Rozwiązanie</summary>

P1 = cały napis to „kot” albo „pies”. P2 = gdzieś jest „ko” albo „ps”.

| napis | P1 | P2 |
|---|---|---|
| `kot` | tak | tak (`ko`) |
| `kotek` | nie (za „kot” jest jeszcze „ek”) | tak (`ko`) |
| `pies` | tak | nie (jest „pi”, nie „ps”) |
| `psy` | nie | tak (`ps`) |
| `kto` | nie | nie („kt”, „to” — nie ma „ko”) |

Wynik: `2 , 3`.
</details>

**Zadanie T5 (minus w nawiasie).** `L = ["a-b", "a+b", "ab", "a--b", "-"]`, `P1 = "a[-+]b"`, `P2 = "^[a-]+$"`.

<details><summary>Rozwiązanie</summary>

`[-+]` = minus albo plus (minus na brzegu nawiasu to zwykły znak). P1 = a, jeden znak minus/plus, b. `[a-]` = litera a albo minus; P2 = cały napis z liter a i minusów.

| napis | P1 | P2 |
|---|---|---|
| `a-b` | tak | nie (jest b) |
| `a+b` | tak | nie |
| `ab` | nie (między a i b musi być znak) | nie |
| `a--b` | nie (dwa minusy, a nawias to jeden znak) | nie (b) |
| `-` | nie | tak |

Wynik: `2 , 1`.
</details>

**Zadanie T6 (`?` i `{n,m}`).** `L = ["color", "colour", "colouur", "colr", "colours"]`, `P1 = "^colou?r$"`, `P2 = "u{1,2}r"`.

<details><summary>Rozwiązanie</summary>

P1 = cały napis: „colo”, opcjonalne u, „r”. P2 = gdzieś: 1 lub 2 litery u, a po nich r.

| napis | P1 | P2 |
|---|---|---|
| `color` | tak (bez u) | nie (brak u) |
| `colour` | tak | tak (`ur`) |
| `colouur` | nie (dwa u, `?` pozwala na max. jedno) | tak (`uur`) |
| `colr` | nie (brak drugiego o) | nie |
| `colours` | nie (s po r, a jest `$`) | tak (`ur`) |

Wynik: `2 , 3`.
</details>

**Zadanie T7 (filtr linii).** Co wypisze program dla podanego wejścia?

```python
import sys
import re
for line in sys.stdin:
    if re.search("^[a-z]+:", line):
        print(line, end='')
```

```text
start: mov ax, 1
   mov bx, 2
petla: add ax, bx
   dec cx
   jnz petla
koniec: ret
```

<details><summary>Rozwiązanie</summary>

Wzorzec: od **początku** linii małe litery (≥ 1) i dwukropek — czyli linie z etykietą.

| linia | pasuje? | dlaczego |
|---|---|---|
| `start: mov ax, 1` | tak | `start:` |
| `   mov bx, 2` | nie | zaczyna się spacją, a `^[a-z]` wymaga litery |
| `petla: add ax, bx` | tak | `petla:` |
| `   dec cx` | nie | spacja na początku, brak dwukropka |
| `   jnz petla` | nie | „petla” jest, ale bez dwukropka i nie na początku |
| `koniec: ret` | tak | `koniec:` |

Wynik: linie `start: mov ax, 1`, `petla: add ax, bx`, `koniec: ret`.
</details>

**Zadanie T8 (split).** Co wypisze program?

```python
import sys
import re
for line in sys.stdin:
    x = line.split()
    if re.search("[0-9]$", x[1]):
        print(x[0])
```

```text
Ala 12 kotow
Ola k2 psy
Ewa 3a ryby
Jan 7 x
Iza 1.0 y
```

<details><summary>Rozwiązanie</summary>

`x[1]` = drugie słowo. Wzorzec: słowo **kończy się** cyfrą.

| linia | `x[1]` | pasuje? | wypisze |
|---|---|---|---|
| `Ala 12 kotow` | `12` | tak (kończy się na 2) | `Ala` |
| `Ola k2 psy` | `k2` | tak | `Ola` |
| `Ewa 3a ryby` | `3a` | nie (kończy się literą) | — |
| `Jan 7 x` | `7` | tak | `Jan` |
| `Iza 1.0 y` | `1.0` | tak (kończy się na 0) | `Iza` |

Wynik: `Ala`, `Ola`, `Jan`, `Iza` (każde w osobnej linii).
</details>

**Zadanie T9 (getchar).** Co wypisze program dla wejścia `Ala ma Kota`?

```c
#include <stdio.h>
int main(){
  int t, n = 0;
  while ((t = getchar()) != EOF)
    if ('A' <= t && t <= 'Z') n++;
  printf("%d\n", n);
  return 0; }
```

<details><summary>Rozwiązanie</summary>

Program liczy wielkie litery (kody 65–90). W „Ala ma Kota” są to `A` i `K`. Wynik: `2`.
</details>

**Zadanie T10 (cyfry ze znaków).** Co wypisze program dla wejścia `a1b2c39`?

```c
#include <stdio.h>
int main(){
  int t, s = 0;
  while ((t = getchar()) != EOF)
    if (t >= '0' && t <= '9') s = s + (t - '0');
  printf("%d\n", s);
  return 0; }
```

<details><summary>Rozwiązanie</summary>

Dla każdej cyfry dodaje jej wartość (`t - '0'`): 1 + 2 + 3 + 9 = 15. Litery (i ewentualny `'\n'`) są pomijane. Wynik: `15`. Pułapka: bez `- '0'` dodawalibyśmy kody (49 + 50 + 51 + 57).
</details>

**Zadanie T11 (plus dosłowny).** `L = ["1+1", "11", "+", "1++1", "+1"]`, `P1 = "^[0-9]+\+"`, `P2 = "[+-]?[0-9]+$"`.

<details><summary>Rozwiązanie</summary>

P1 = od początku: cyfry (≥ 1) i znak plus (`\+` = dosłowny plus). P2 = na końcu: opcjonalny znak, potem cyfry (≥ 1) — czyli „kończy się cyfrą”.

| napis | P1 | P2 |
|---|---|---|
| `1+1` | tak (`1+`) | tak (`+1`) |
| `11` | nie (brak plusa) | tak |
| `+` | nie (nie zaczyna się cyfrą) | nie (brak cyfry) |
| `1++1` | tak (`1+`) | tak (`+1`) |
| `+1` | nie | tak |

Wynik: `2 , 4`.
</details>

**Zadanie T12 (`.` i `\.`).** `L = ["a.c", "abc", "ac", "a..c", "a.cd"]`, `P1 = "^a.c$"`, `P2 = "a\.c"`.

<details><summary>Rozwiązanie</summary>

P1 = cały napis: a, dowolny znak, c (dokładnie 3 znaki). P2 = gdzieś: „a.c” z prawdziwą kropką.

| napis | P1 | P2 |
|---|---|---|
| `a.c` | tak | tak |
| `abc` | tak (b to „dowolny znak”) | nie |
| `ac` | nie (brak środkowego znaku) | nie |
| `a..c` | nie (4 znaki) | nie (po „a.” jest kropka, nie c) |
| `a.cd` | nie (d przed końcem) | tak (fragment `a.c`) |

Wynik: `2 , 2`.
</details>

**Zadanie T13 (wielkie litery).** `L = ["Ala", "ala", "ALA", "A1a", "Ola"]`, `P1 = "^[A-Z][^A-Z]+$"`, `P2 = "^[^a-z]"`.

<details><summary>Rozwiązanie</summary>

P1 = cały napis: jedna wielka litera, potem znaki (≥ 1), z których **żaden** nie jest wielką literą. P2 = pierwszy znak **nie** jest małą literą.

| napis | P1 | P2 |
|---|---|---|
| `Ala` | tak | tak (A) |
| `ala` | nie (zaczyna się małą) | nie |
| `ALA` | nie (L to wielka) | tak |
| `A1a` | tak (1 i a to nie wielkie litery) | tak |
| `Ola` | tak | tak |

Wynik: `3 , 4`. Pułapka: w P2 pierwszy `^` to kotwica, drugi (w nawiasie) to „nie”.
</details>

### Trudniejsze

**Zadanie H1 (grupy, napis pusty).** `L = ["abab", "ab", "aba", "abba", ""]`, `P1 = "^(ab)+$"`, `P2 = "^(ab)*$"`.

<details><summary>Rozwiązanie</summary>

P1 = cały napis to „ab” powtórzone ≥ 1 raz. P2 = to samo, ale ≥ 0 razy — więc pasuje też napis pusty.

| napis | P1 | P2 |
|---|---|---|
| `abab` | tak | tak |
| `ab` | tak | tak |
| `aba` | nie (zostaje „a”) | nie |
| `abba` | nie | nie |
| `""` | nie (`+` wymaga jednego „ab”) | tak (zero powtórzeń) |

Wynik: `2 , 3`.
</details>

**Zadanie H2 (gwiazdka bez kotwic).** `L = ["xyz", "123", "", ".", "a"]`, `P1 = "[0-9]*"`, `P2 = "^[0-9]*$"`.

<details><summary>Rozwiązanie</summary>

P1 bez kotwic: `[0-9]*` może dopasować **napis pusty** na pozycji 0 — więc pasuje do **każdego** napisu. P2 = cały napis z samych cyfr, także pusty.

| napis | P1 | P2 |
|---|---|---|
| `xyz` | tak (pusty fragment) | nie |
| `123` | tak | tak |
| `""` | tak | tak (zero cyfr) |
| `.` | tak (pusty fragment) | nie |
| `a` | tak (pusty fragment) | nie |

Wynik: `5 , 2`.
</details>

**Zadanie H3 (dokładna długość).** `L = ["abc", "ab", "abcd", "a c", "..."]`, `P1 = "^.{3}$"`, `P2 = "^\.{3}$"`.

<details><summary>Rozwiązanie</summary>

P1 = dokładnie 3 dowolne znaki (spacja też jest znakiem). P2 = dokładnie trzy kropki.

| napis | P1 | P2 |
|---|---|---|
| `abc` | tak | nie |
| `ab` | nie | nie |
| `abcd` | nie | nie |
| `a c` | tak | nie |
| `...` | tak | tak |

Wynik: `3 , 1`.
</details>

**Zadanie H4 (dwa warunki, split).** Co wypisze program dla limeryku z podrozdziału 9.6 (wiersze: „It's a favourite project of mine,”, „A new value of Pi to assign.”, „I would fix it at 3,”, „For it's simpler, you see,”, „Than 3 point 1 4 1 5 9”)?

```python
import sys
import re
n = 0
for line in sys.stdin:
    x = line.split()
    if re.search("^[A-Z]", x[0]) and not re.search("s+", line):
        n += 1
        print(x[-1])
print(n)
```

<details><summary>Rozwiązanie</summary>

Warunek: pierwsze słowo zaczyna się wielką literą (każda linia limeryku!) **i** w linii **nie ma** litery s. `x[-1]` = ostatnie słowo.

| linia | ma „s”? | wypisze |
|---|---|---|
| It's a favourite… | tak („It's”) | — |
| A new value… assign. | tak | — |
| I would fix it at 3, | nie | `3,` |
| For it's simpler… | tak | — |
| Than 3 point 1 4 1 5 9 | nie | `9` |

Wynik:

```text
3,
9
2
```
</details>

**Zadanie H5 (regex + asembler, jak Test 2024).** Program-filtr ze wzorcem `ax, [0-9]+$` dostał na wejście poniższy kod. Jaka będzie wartość AX (hex) po wykonaniu **wypisanych** linii? (Na początku wszystkie rejestry = 0.)

```asm
   mov ax, 5
   mov bx, ax
   add ax, bx
   sub ax, 2
   add ax, 10
   mov cx, ax
```

<details><summary>Rozwiązanie</summary>

Wzorzec: „ax, ” (przecinek, spacja), potem cyfry do końca linii — czyli instrukcje, których **pierwszym** argumentem jest AX, a drugim **liczba**.

| linia | pasuje? | dlaczego |
|---|---|---|
| `mov ax, 5` | tak | `ax, 5` na końcu |
| `mov bx, ax` | nie | „ax” na końcu, bez przecinka i liczby po nim |
| `add ax, bx` | nie | po „ax, ” jest bx, nie cyfra |
| `sub ax, 2` | tak | `ax, 2` |
| `add ax, 10` | tak | `ax, 10` |
| `mov cx, ax` | nie | jak wyżej |

Nowy program: `mov ax, 5` → 5; `sub ax, 2` → 3; `add ax, 10` → 13 = 0Dh. Odpowiedź: **AX = 000D** (sprawdzone symulatorem `asm_sim.py`).
</details>

**Zadanie H6 (C: znaki i ostatni znak).** Co wypisze program dla wejścia `Ala ma kota` zakończonego Enterem?

```c
#include <stdio.h>
int main(){
  int t;
  char last = '?';
  while ((t = getchar()) != EOF) {
    if ('a' <= t && t <= 'z') t = t - ('a' - 'A');
    if (t != ' ' && t != '\n') last = (char)t;
    putchar(t);
  }
  putchar(last);
  putchar('\n');
  return 0; }
```

<details><summary>Rozwiązanie</summary>

Każda mała litera zamienia się na wielką (odejmujemy 32), reszta bez zmian i od razu jest wypisywana → `ALA MA KOTA` i Enter. `last` pamięta ostatni znak, który nie jest spacją ani `'\n'` — to `A` (już po zamianie). Potem `putchar(last)` i nowa linia.

Wynik:

```text
ALA MA KOTA
A
```
</details>

**Zadanie H7 (napis w C).** Co wypisze program?

```c
#include <stdio.h>
#include <string.h>
int main(){
  char T[] = "Ala ma";
  T[3] = '\0';
  printf("%d %d %s|\n", (int)strlen(T), (int)sizeof T, T);
  return 0; }
```

<details><summary>Rozwiązanie</summary>

Tablica: `A l a ␣ m a \0` — 7 bajtów (`sizeof` = 7, nie zmienia się). Wpisanie `'\0'` w miejsce spacji (indeks 3) „ucina” napis: `strlen` liczy do pierwszego `'\0'` → 3, a `%s` wypisuje `Ala`.

Wynik: `3 7 Ala|`.
</details>
