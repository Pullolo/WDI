# 8. Liczby rzeczywiste i metody numeryczne

Komputer przechowuje liczby całkowite dokładnie, ale z liczbami „z przecinkiem” (rzeczywistymi) jest kłopot: ma na nie tylko 32 albo 64 bity. W tym rozdziale zobaczysz, jak zapisuje się je w pamięci (standard **IEEE 754**), dlaczego czasem wynik nagle staje się zerem albo nieskończonością i jak temu zaradzić (**schemat Hornera**, przekształcanie wzorów). Na końcu dwie metody numeryczne z wykładu: **metoda Newtona/Herona** liczenia pierwiastka i **szereg Maclaurina** dla $e^x$.

Na teście z tego tematu prawie zawsze jest jedno zadanie (ok. 10 pkt), najczęściej jednego z dwóch typów:

- program w C z `union { float x; unsigned char y[4]; }` wypisuje **bajty** liczby → masz ustalić, **jaka liczba była na wejściu** (Test 2023, Egzamin 2024, Test 2025);
- program liczy wielomian schematem Hornera z liczbami typu `1e300`, `1e-50` → **ile razy wykona się pętla**, zanim wynik stanie się zerem (Test 2024).

Oba typy rozwiązuje się mechanicznie — przepisy są w podrozdziale 8.8.

@[video](08-liczby-rzeczywiste.mp4)

## 8.1. Liczby rzeczywiste w C i w Pythonie

### Typy `float` i `double`

> **Definicja.** W języku C są dwa podstawowe typy liczb rzeczywistych (zmiennoprzecinkowych, ang. *floating point*):
> - `float` — **pojedyncza precyzja** (ang. *single precision*), zajmuje **4 bajty** = 32 bity, ok. 7 cyfr znaczących;
> - `double` — **podwójna precyzja** (ang. *double precision*), zajmuje **8 bajtów** = 64 bity, ok. 16 cyfr znaczących.
>
> W Pythonie typ liczb rzeczywistych nazywa się `float`, ale w środku to jest **64-bitowy `double`** z C.

Operator `sizeof` w C podaje rozmiar zmiennej w bajtach (przykład z wykładu):

```c
#include <stdio.h>
int main(){
    float  x;
    double y;
    printf("%d, %d\n", sizeof x, sizeof y); }
```

Wynik: `4, 8`.

### Wypisywanie: `%f` i `%g`

W `printf` liczbę rzeczywistą wypisujemy formatem:

- `%f` — zawsze **6 cyfr po kropce**: `3.000000`;
- `%g` — „ładnie”: bez zbędnych zer, maksymalnie 6 cyfr znaczących, a dla bardzo dużych/małych liczb notacja wykładnicza: `3`, `2.5`, `6.626e-34`, `1e+100`.

```c
#include <stdio.h>
int main(){
    float x= 0.4, y= 7.5;
    printf("%f\n", x*y);
    printf("%g\n", x*y); }
```

Wynik:

```text
3.000000
3
```

W Pythonie `print(0.4*7.5)` wypisze `3.0` — Python zawsze pokazuje przy liczbie rzeczywistej co najmniej jedną cyfrę po kropce, a wypisuje tyle cyfr, ile trzeba, żeby dokładnie oddać liczbę (np. `2.7180555555555554`).

### Notacja wykładnicza (naukowa): `6.626e-34`

Stała Plancka to $6{,}626 \cdot 10^{-34}$. Jak to wpisać w programie?

> **Uwaga!** Zapis `6.626*10-34` **nie** oznacza $6{,}626 \cdot 10^{-34}$! To jest zwykłe wyrażenie: „6,626 razy 10, minus 34” = 66,26 − 34 = 32,26. W C (`float`) wypisze się `32.259998`, w Pythonie `32.260000000000005`. Prowadzący skomentował to na slajdzie krótko: *Nein!*

> **Definicja.** **Notacja E**: zapis `a e b` (bez spacji: `aeb`) oznacza $a \cdot 10^{b}$.
> - `5e-2` = $5 \cdot 10^{-2}$ = 0,05
> - `5e0` = $5 \cdot 10^{0}$ = 5
> - `5e2` = $5 \cdot 10^{2}$ = 500
> - `6.626e-34` = $6{,}626 \cdot 10^{-34}$
> - `200e-2` = 2,0; `0.2e2` = 20,0; `25e-1` = 2,5; `1e1` = 10,0

Liczba zapisana z `e` jest **zawsze liczbą rzeczywistą** (nawet `1e2` to 100.0, a nie całkowite 100). W Pythonie `print(1e2)` wypisze `100.0`.

> **Uwaga!** Liczby rzeczywiste są przybliżone. `0.1` nie da się zapisać dokładnie w systemie dwójkowym (tak jak 1/3 w dziesiętnym), dlatego w Pythonie `0.1 + 0.2` daje `0.30000000000000004`. Na teście liczby są jednak dobrane tak, żeby wszystko wychodziło dokładnie (potęgi dwójki: 0,5; 0,25; 0,125; 0,0625…).

### Typ wyniku działania: `10.0/4` a `10/4`

To jest **najczęstsza pułapka** — i w tym rozdziale, i w całym teście.

> **Zapamiętaj.** W C typ wyniku operatora zależy od **typów argumentów**, a nie od tego, do czego wynik zapisujemy:
> - `int / int` → **dzielenie całkowite** (część ułamkowa jest odcinana): `10/4` = `2`, `7/2` = `3`, `-7/2` = `-3`;
> - jeśli choć jeden argument jest rzeczywisty (`10.0`, `4.0`, zmienna `float`/`double`) → zwykłe dzielenie: `10.0/4` = `2.5`.

Przykład z wykładu:

```c
#include <stdio.h>
int main(){
    float a= 10.0 / 4;
    float b= 10   / 4;
    printf("%g %g\n", a, b);}
```

Wynik: `2.5 2`. Dlaczego `b` = 2? Najpierw liczy się `10 / 4` na liczbach całkowitych = `2`, i dopiero ta dwójka jest zamieniana na `float` (2.0) przy zapisie do `b`. Typ zmiennej `b` niczego tu nie ratuje.

To samo w Pythonie:

```python
a= 10.0 / 4
b= 10   / 4
print(a, b)
```

Wynik: `2.5 2.5`. W Pythonie 3 operator `/` **zawsze** daje liczbę rzeczywistą (nawet `6/3` = `2.0`). Dzielenie całkowite w Pythonie to `//`: `10 // 4` = `2`, a `10.0 // 4` = `2.0` (całkowite, ale typu `float`, bo argument był rzeczywisty).

| Wyrażenie | C | Python |
|---|---|---|
| `10/4` | `2` (int) | `2.5` |
| `10.0/4` | `2.5` | `2.5` |
| `10//4` | — (nie ma `//`) | `2` |
| `10.0//4` | — | `2.0` |
| `7/2*2.0` | `6` (bo `7/2`=3, potem 3·2.0) | `7.0` |
| `2**3` | — (nie ma `**`) | `8` |
| `2.0**3` | — | `8.0` |

> **Uwaga!** Działania wykonują się od lewej: w C `10/4*2.0` = `(10/4)*2.0` = `2*2.0` = `4`, a `10.0/4*2` = `2.5*2` = `5`.

### Biblioteka matematyczna

Pierwiastek: w C `#include <math.h>` i funkcja `sqrt(x)` (przy kompilacji gcc czasem potrzeba `-lm`), w Pythonie `import math` i `math.sqrt(x)`. Przykład z wykładu: dla `a= 3e-1`, `b= 4e-1` wyrażenie `sqrt(a*a + b*b)` daje `0.5` (bo $\sqrt{0{,}09 + 0{,}16} = \sqrt{0{,}25}$).

## 8.2. Ułamki dwójkowe

Zanim zobaczymy IEEE 754, musimy umieć zapisać ułamek w systemie dwójkowym.

> **Definicja.** W systemie dziesiętnym cyfry po przecinku mają wagi $10^{-1}, 10^{-2}, \dots$ W systemie dwójkowym cyfry po przecinku mają wagi
> $$2^{-1} = 0{,}5 \qquad 2^{-2} = 0{,}25 \qquad 2^{-3} = 0{,}125 \qquad 2^{-4} = 0{,}0625 \qquad 2^{-5} = 0{,}03125$$

Przykłady (indeks ₂ oznacza zapis dwójkowy):

- $0{,}1_2 = \tfrac12 = 0{,}5$
- $0{,}01_2 = \tfrac14 = 0{,}25$
- $0{,}11_2 = \tfrac12 + \tfrac14 = 0{,}75$
- $1{,}01_2 = 1 + \tfrac14 = 1{,}25$
- $110{,}101_2 = 4 + 2 + \tfrac12 + \tfrac18 = 6{,}625$
- $0{,}00101_2 = \tfrac18 + \tfrac1{32} = 0{,}15625$ ← liczba z wykładu

**Jak zamienić ułamek dziesiętny na dwójkowy?** Rozłóż go na sumę potęg dwójki (od największej): $0{,}8125 = 0{,}5 + 0{,}25 + 0{,}0625 = 0{,}1101_2$. Albo metodą mnożenia przez 2: mnożysz część ułamkową przez 2, część całkowita wyniku (0 lub 1) to kolejna cyfra:

| ułamek | ·2 | cyfra |
|---|---|---|
| 0,8125 | 1,625 | 1 |
| 0,625 | 1,25 | 1 |
| 0,25 | 0,5 | 0 |
| 0,5 | 1,0 | 1 (koniec, zostało 0) |

Czyli $0{,}8125 = 0{,}1101_2$.

> **Wskazówka.** Mnożenie przez 2 przesuwa przecinek w zapisie dwójkowym o jedno miejsce w prawo, dzielenie przez 2 — w lewo (tak jak mnożenie przez 10 w systemie dziesiętnym). Np. $1{,}01_2 \cdot 2^{-3} = 0{,}00101_2$.

### Stałoprzecinkowo czy zmiennoprzecinkowo?

Na wykładzie pokazano najpierw zapis **stałoprzecinkowy** (ang. *fixed-point*): np. 4 bity części całkowitej i 4 bity ułamkowej, przecinek zawsze w tym samym miejscu. Słabość: dla bardzo małych liczb prawie wszystkie bity to zera, a „znaczący blok” jedynek ucieka poza dostępne bity. Rozwiązanie: **przesuwać przecinek** tak, żeby zawsze stał zaraz za pierwszą jedynką, i osobno zapamiętać, o ile go przesunęliśmy. To jest **normalizacja** i zapis **zmiennoprzecinkowy**.

## 8.3. Zapis zmiennoprzecinkowy: znak, cecha, mantysa

> **Definicja.** Każdą liczbę rzeczywistą $x \neq 0$ można zapisać jako
> $$x = (-1)^s \cdot 2^e \cdot m$$
> gdzie:
> - $s \in \{0, 1\}$ — **znak** (ang. *sign*): 0 = dodatnia, 1 = ujemna;
> - $e$ — **cecha** (wykładnik, ang. *exponent*) — liczba całkowita, „o ile przesunięto przecinek”;
> - $m$ — **mantysa** (ang. *mantissa*), $m \in [1, 2)$, czyli w zapisie dwójkowym zawsze $m = 1{,}\text{xxxx}_2$.

> **Przykład.** $0{,}15625 = 0{,}00101_2 = 1{,}01_2 \cdot 2^{-3}$, więc $s = 0$, $e = -3$, $m = 1{,}01_2 = 1{,}25$.
> Sprawdzenie: $1{,}25 \cdot \tfrac18 = 0{,}15625$. ✔

> **Intuicja.** To jest „notacja naukowa” w systemie dwójkowym. Tak jak $6{,}626 \cdot 10^{-34}$ ma jedną cyfrę przed przecinkiem, tak tutaj mantysa ma jedną cyfrę przed przecinkiem — i w systemie dwójkowym ta cyfra to **zawsze 1**.

Więcej przykładów (sprawdź na palcach!):

| $x$ | dwójkowo | $s$ | $e$ | $m$ |
|---|---|---|---|---|
| 1 | $1{,}0_2 \cdot 2^0$ | 0 | 0 | 1 |
| 4 | $1{,}0_2 \cdot 2^2$ | 0 | 2 | 1 |
| 6 | $110_2 = 1{,}1_2 \cdot 2^2$ | 0 | 2 | 1,5 |
| 0,75 | $0{,}11_2 = 1{,}1_2 \cdot 2^{-1}$ | 0 | −1 | 1,5 |
| −0,375 | $-0{,}011_2 = -1{,}1_2 \cdot 2^{-2}$ | 1 | −2 | 1,5 |
| 12,5 | $1100{,}1_2 = 1{,}1001_2 \cdot 2^3$ | 0 | 3 | 1,5625 |
| 100 | $1100100_2 = 1{,}1001_2 \cdot 2^6$ | 0 | 6 | 1,5625 |

**Jak szybko znaleźć $e$:** to taka potęga dwójki, że $2^e \le |x| < 2^{e+1}$. Np. dla 12,5: $8 \le 12{,}5 < 16$, więc $e = 3$, a $m = 12{,}5 / 8 = 1{,}5625$.

## 8.4. Standard IEEE 754 — pojedyncza precyzja (`float`)

> **Definicja.** **IEEE 754-1985, pojedyncza precyzja**: liczba zajmuje 32 bity, od najstarszego (bit 31) do najmłodszego (bit 0):
>
> | bit 31 | bity 30–23 (8 bitów) | bity 22–0 (23 bity) |
> |---|---|---|
> | znak $s$ | **cecha z przesunięciem**: $e + 127$ | mantysa **bez wiodącej jedynki**: $m - 1$ (cyfry po „1,”) |

Dwa sprytne pomysły:

1. **Przesunięcie 127** (ang. *bias*): cecha może być ujemna, a w 8 bitach chcemy trzymać liczbę bez znaku 0…255. Dlatego zapisuje się $e + 127$. Np. $e = -3$ → zapisujemy $124$; $e = 0$ → $127$; $e = 2$ → $129$.
2. **Ukryta jedynka**: mantysa zawsze zaczyna się od „1,” — więc tej jedynki **nie zapisuje się** (oszczędzamy bit). Zapisuje się tylko cyfry po przecinku, dopełnione zerami do 23 bitów.

Wzory w notacji prowadzącego (z jego uzasadnienia do Egzaminu 2024):

$$\text{exp}_{754} = 127 + e \qquad\qquad m_{754} = m - 1$$

i odwrotnie:

$$e = \text{exp}_{754} - 127 \qquad\qquad m = m_{754} + 1$$

### Przykład z wykładu: 0,15625

$0{,}15625 = 1{,}01_2 \cdot 2^{-3}$:

- znak: $s = 0$;
- cecha: $127 + (-3) = 124 = 01111100_2$;
- mantysa (po „1,”): $01$ i dalej same zera: $0100\,0000\,0000\,0000\,0000\,000$.

![Bity liczby 0,15625 w IEEE 754](img/08-ieee754.png)

Wszystkie 32 bity po kolei, pogrupowane po 4 (każda czwórka = jedna cyfra szesnastkowa):

```text
0011 1110 0010 0000 0000 0000 0000 0000
  3    e    2    0    0    0    0    0      = 0x3e200000
```

Bajty (po 8 bitów) od najstarszego: `3e`, `20`, `00`, `00`.

> **Uwaga!** Najtrudniejsze miejsce: **granice pól nie pokrywają się z granicami bajtów!** Pierwszy bajt (najstarszy) to znak + **7 starszych bitów cechy**. Drugi bajt to **najmłodszy bit cechy** + 7 pierwszych bitów mantysy. Dlatego nie da się „odczytać cechy z jednego bajtu” — trzeba rozpisać bity.

### Typowe liczby (warto mieć pod ręką)

Bajty od najstarszego (tak jak 32-bitowa liczba szesnastkowo):

| liczba | bity: s \| cecha \| mantysa | hex |
|---|---|---|
| 1 | 0 \| 01111111 \| 000… | `3f 80 00 00` |
| 2 | 0 \| 10000000 \| 000… | `40 00 00 00` |
| 3 | 0 \| 10000000 \| 1000… | `40 40 00 00` |
| 4 | 0 \| 10000001 \| 000… | `40 80 00 00` |
| 6 | 0 \| 10000001 \| 1000… | `40 c0 00 00` |
| 0,5 | 0 \| 01111110 \| 000… | `3f 00 00 00` |
| 0,75 | 0 \| 01111110 \| 1000… | `3f 40 00 00` |
| 0,625 | 0 \| 01111110 \| 0100… | `3f 20 00 00` |
| 0,15625 | 0 \| 01111100 \| 0100… | `3e 20 00 00` |
| −2 | 1 \| 10000000 \| 000… | `c0 00 00 00` |
| 100 | 0 \| 10000101 \| 1001000… | `42 c8 00 00` |
| 0,1 | 0 \| 01111011 \| 1001100110011001100 1101 | `3d cc cc cd` (nie jest dokładne!) |

> **Zapamiętaj.** Liczba ujemna różni się od dodatniej **tylko najstarszym bitem**: w hex najstarszy bajt rośnie o `80` (`40` → `c0`, `3f` → `bf`, `3e` → `be`). Pomnożenie liczby przez 2 = cecha + 1 (mantysa bez zmian); podzielenie przez 2 = cecha − 1.

### Podwójna precyzja (`double`) — tylko dla orientacji

64 bity: 1 bit znaku, **11 bitów cechy z przesunięciem 1023**, 52 bity mantysy. Zakres: najmniejsza „zwykła” liczba ≈ $2{,}23 \cdot 10^{-308}$ (slajd wykładu), największa ≈ $1{,}8 \cdot 10^{308}$. Dla `float`: od ≈ $1{,}2 \cdot 10^{-38}$ do ≈ $3{,}4 \cdot 10^{38}$.

## 8.5. `union` i kolejność bajtów (little-endian)

### Co to jest `union`?

> **Definicja.** `struct` (rekord) przechowuje pola **jedno za drugim** — każde ma swoje miejsce w pamięci. **`union`** (unia) przechowuje wszystkie pola **w tym samym miejscu** — pola nakładają się na siebie. Rozmiar unii = rozmiar największego pola.

Przykład z wykładu:

```c
#include <stdio.h>
int main(){
    union  Point1{ float x; float y; };
    struct Point2{ float x; float y; };
    union  Point1 a;
    struct Point2 b;
    printf("%d\n", sizeof (float));
    printf("%d, %d\n", sizeof a, sizeof b);}
```

Wynik:

```text
4
4, 8
```

W unii `a` pola `x` i `y` to **ta sama** komórka (4 bajty), w strukturze `b` to dwie różne (4 + 4 = 8 bajtów).

![struct a union](img/08-union.png)

### Podglądanie bajtów liczby

Sztuczka z wykładu: unia z polem `float x` i tablicą 4 bajtów `unsigned char y[4]`. Zapisujemy liczbę do `x`, a odczytujemy jej bajty z `y`:

```c
#include <stdio.h>
int main(){
    union Real {
          float x;
          unsigned char y[4];
    };
    union Real z;
    z.x= 0.15625;
    printf("%g\n", z.x);
    printf("%x,%x,%x,%x\n", z.y[0],z.y[1],z.y[2],z.y[3]);
}
```

Wynik:

```text
0.15625
0,0,20,3e
```

- `unsigned char` — liczba bez znaku zajmująca 1 bajt (0…255);
- `%x` — wypisz liczbę całkowitą **szesnastkowo**, małymi literami, **bez zer wiodących** (dlatego `0`, a nie `00`; `3e`, a nie `3E`).

Ale zaraz: liczba to `3e 20 00 00`, a wypisało się `0,0,20,3e` — **odwrotnie**! Dlaczego?

> **Definicja.** **Little-endian** („cienki koniec pierwszy”): procesory Intel/AMD (x86) zapisują liczby wielobajtowe w pamięci tak, że pod **najniższym adresem jest najmłodszy bajt**. Więc:
> - `y[0]` = najmłodszy bajt (końcówka mantysy),
> - `y[3]` = **najstarszy bajt** (znak + 7 bitów cechy).

> **Zapamiętaj.** `y[3]` i `y[2]` to bajty z **cechą** i początkiem mantysy — to one niosą prawie całą informację. `y[1]` i `y[0]` to końcówka mantysy (dla „ładnych” liczb: `0, 0`).

> **Na teście.** Zawsze sprawdź, **w jakiej kolejności `printf` wypisuje bajty**! W Teście 2023 było `z.y[0],z.y[1],z.y[2],z.y[3]` (najstarszy na końcu), a na Egzaminie 2024 `z.y[3],z.y[2],z.y[1],z.y[0]` (najstarszy na początku). W Teście 2025 tylko dwa: `z.y[2],z.y[3]`.

Ten sam wynik możesz sprawdzić w Pythonie (moduł `struct`; `'<f'` = float little-endian):

```python
import struct
print(struct.pack('<f', 0.15625).hex())   # bajty y[0] y[1] y[2] y[3]
print(struct.unpack('<f', bytes([0, 0, 0x20, 0x3e]))[0])
```

Wynik:

```text
0000203e
0.15625
```

## 8.6. Niedomiar, nadmiar i stabilność numeryczna

### Zakres liczb

![Zakres liczb double](img/08-zakres.png)

> **Definicja.**
> - **Nadmiar** (przepełnienie, ang. *overflow*): wynik jest za duży (dla `double` > ok. $1{,}8 \cdot 10^{308}$) → staje się **nieskończonością**: C wypisze `inf`, Python też `inf` (np. `1e300 * 1e100`). Ujemny: `-inf`.
> - **Niedomiar** (ang. *underflow*): wynik jest za mały co do wartości bezwzględnej (dla `double` < ok. $4{,}9 \cdot 10^{-324}$) → staje się **zerem**: `0` w C, `0.0` w Pythonie (np. `1e-200 * 1e-200`).
>
> Między ok. $10^{-324}$ a $2{,}2 \cdot 10^{-308}$ są tzw. liczby **subnormalne** (zdenormalizowane) — jeszcze niezerowe, ale z mniejszą dokładnością. Na teście wystarczy reguła: **wynik rzędu $10^{-330}$ i mniej → 0; wynik rzędu $10^{310}$ i więcej → inf**.

> **Wskazówka.** Rachunki „rzędów wielkości” rób na wykładnikach: $10^{300} \cdot 10^{-50} = 10^{250}$, $10^{-200} \cdot 10^{-200} = 10^{-400}$ → 0, $(10^{100})^4 = 10^{400}$ → inf. `inf` pomnożone przez liczbę dodatnią to dalej `inf`; `inf` > każda liczba; `0` razy cokolwiek skończonego = 0.

### „F” czy „Finished”? (zagadka z wykładu)

```c
#include <stdio.h>
int main(){
    float x;
    printf("F");
    for(x= 1.0; x > 0.0; x/= 10)
        ;
    printf("inished\n");
    return 0;
}
```

Wynik: `Finished`. Wydawałoby się, że dzielenie przez 10 nigdy nie da zera — ale dzięki **niedomiarowi** po kilkudziesięciu obrotach `x` staje się dokładnie 0 i pętla się kończy (dla `float` po 46 obrotach, w Pythonie — gdzie liczby są 64-bitowe — po 324). Wersja w Pythonie też wypisuje `Finished`.

### Przeciwprostokątna: `3e-200`, `4e-200`, `1e200`

> **Definicja.** Algorytm jest **numerycznie stabilny**, jeśli błędy (zaokrąglenia, niedomiar…) w trakcie obliczeń nie psują znacząco wyniku. **Niestabilny** — gdy przejściowy wynik ucieka poza zakres, choć wynik końcowy jest „normalny”.

Długość przeciwprostokątnej $c = \sqrt{a^2 + b^2}$. Wzór można przekształcić (wyciągamy $a$ przed pierwiastek):

$$\sqrt{a^2 + b^2} = a\sqrt{1 + (b/a)\cdot(b/a)}$$

Matematycznie to to samo. Program z wykładu:

```c
#include <stdio.h>
#include <math.h>
#define A 3e-200
#define B 4e-200
#define C 1e200
int main (){
    double m;
    m= C*sqrt(A*A + B*B);
    printf("m= %g\n",m);
    m= C*A*sqrt(1 + (B/A)*(B/A));
    printf("m= %g\n",m);
    return(0);
}
```

Wynik:

```text
m= 0
m= 5
```

(`#define A 3e-200` — dyrektywa preprocesora: wszędzie w programie zamiast `A` zostanie wstawione `3e-200`.)

Dlaczego?

- Pierwszy wzór: `A*A` = $9 \cdot 10^{-400}$ → **niedomiar → 0**. Tak samo `B*B` → 0. `sqrt(0)` = 0, a `C*0` = 0. Wynik **0**, choć prawdziwy to $10^{200} \cdot 5 \cdot 10^{-200} = 5$.
- Drugi wzór: `B/A` = 4/3 (normalna liczba), `1 + 16/9 = 25/9`, pierwiastek = 5/3; `C*A` = $10^{200} \cdot 3 \cdot 10^{-200} = 3$; wynik $3 \cdot 5/3 = $ **5**. ✔

Wersja w Pythonie daje `m= 0.0` i `m= 5.0`.

> **Uwaga!** Przekształcony wzór też ma słabość: gdyby `B` było ogromne, a `A` malutkie (np. `B/A` = $10^{400}$), to `B/A` da **inf**. Rozwiązanie: dzielić zawsze przez **większą** z liczb $a$, $b$ (wtedy iloraz jest ≤ 1).

## 8.7. Wielomiany: funkcja `Power` a schemat Hornera

### Wersja „wprost” z funkcją `Power` (niestabilna)

Wielomian $p(x) = a_0 x^0 + a_1 x^1 + \dots + a_n x^n = \sum_{k=0}^{n} a_k x^k$. Najprostszy program (z wykładu):

```c
#include <stdio.h>
double Power(double b, int k){
    double res= 1.0;
    int i;
    for (i= 1; i <= k; i++)
        res*= b;
    return res; }
double p(double x, int n, double a[]){
    double result = 0.0;
    int k;
    for (k= 0; k <= n; k++)
        result += a[k]*Power(x,k);
    return result; }
int main(){
    double a[]= {0, 0, 0, 0, 0, 0, 0, 0, 1e300};
    printf("%g\n", p(1e-50, 8, a));
    return 0; }
```

Tu $p(x) = 10^{300} x^8$, więc $p(10^{-50}) = 10^{300} \cdot 10^{-400} = 10^{-100}$. Ale program wypisuje **`0`**! Dlaczego? `Power(1e-50, 8)` liczy po kolei $10^{-50}, 10^{-100}, \dots, 10^{-300}, 10^{-350}$ → niedomiar → **0**, a potem $10^{-400}$ → dalej 0. $10^{300} \cdot 0 = 0$. **Niestabilne.** (W Pythonie: `0.0`.)

> **Quiz z wykładu.** Ile mnożeń wykonuje taka wersja (z `power`) dla wielomianu stopnia $n$? Dla składnika $a_j x^j$: $j$ mnożeń w `power` + 1 mnożenie przez $a_j$. Razem $\sum_{j=0}^{n}(j+1) = \frac{(n+1)(n+2)}{2}$ → **$O(n^2)$**. Schemat Hornera potrzebuje tylko $n$ mnożeń → **$O(n)$**.

### Schemat Hornera (stabilny)

> **Uwaga!** W schemacie Hornera z wykładu współczynniki są numerowane **odwrotnie**: $a_0$ stoi przy **najwyższej** potędze!
> $$p(x, n) = a_0 x^n + a_1 x^{n-1} + \dots + a_{n-1} x + a_n$$

> **Twierdzenie (schemat Hornera).** Wartość wielomianu można obliczyć rekurencyjnie:
> $$p(x, 0) = a_0 \qquad\qquad p(x, n) = p(x, n-1)\cdot x + a_n$$

Dowód: $a_0x^n + \dots + a_{n-1}x + a_n = (a_0x^{n-1} + \dots + a_{n-1})\cdot x + a_n$ — wyciągnęliśmy $x$ przed nawias. Rozwinięcie np. dla $n=3$: $p = ((a_0 x + a_1)x + a_2)x + a_3$.

```c
double p(double x, int n, double a[ ]){
    if (n == 0) return a[0];
    else return p(x, n-1, a)*x + a[n];
}
```

Python:

```python
def p(x, n, a):
    if n==0:
        return a[0]
    else:
        return p(x, n-1, a)*x + a[n]
a=[1e300, 0, 0, 0, 0, 0, 0, 0, 0]
print(p(1e-50, 8, a))
```

Wynik: `1.0000000000000003e-100` (w C: `1e-100`). Wyniki pośrednie (tabelka ze slajdu):

| $n$ | $p(10^{-50}, n)$ |
|---|---|
| 0 | $10^{300}$ |
| 1 | $10^{250}$ |
| 2 | $10^{200}$ |
| 3 | $10^{150}$ |
| 4 | $10^{100}$ |
| 5 | $10^{50}$ |
| 6 | $10^{0} = 1$ |
| 7 | $10^{-50}$ |
| 8 | $10^{-100}$ |

Żaden wynik pośredni nie wychodzi poza zakres — **schemat Hornera jest numerycznie stabilny** (dla tego przykładu: duże $a_0$ „równoważy” małe $x$ krok po kroku).

> **Przykład (ręcznie).** $a = [2, -3, 0, 5]$, $x = 2$ (czyli $2x^3 - 3x^2 + 0x + 5$):
> $p_0 = 2$; $p_1 = 2\cdot2 - 3 = 1$; $p_2 = 1\cdot2 + 0 = 2$; $p_3 = 2\cdot 2 + 5 = 9$. Sprawdzenie: $16 - 12 + 5 = 9$ ✔.

## 8.8. Metoda Newtona i algorytm Herona ($\sqrt{a}$)

Jak komputer liczy $\sqrt{a}$? Szukamy $x$, dla którego $f(x) = x^2 - a = 0$. **Metoda Newtona**: zaczynamy od przybliżenia $x_k$, prowadzimy styczną do wykresu $f$ w punkcie $x_k$ i bierzemy miejsce, gdzie styczna przecina oś — to $x_{k+1}$. Z $f'(x_k) = f(x_k)/(x_k - x_{k+1})$ i $f'(x) = 2x$ wychodzi:

$$x_{k+1} = \tfrac12\left(x_k + \frac{a}{x_k}\right)$$

![Metoda Newtona](img/08-newton.png)

To jest **algorytm Herona** (Heron z Aleksandrii). Intuicja: jeśli $x$ jest za duże, to $a/x$ jest za małe — średnia jest lepsza od obu. Przybliżenie startowe: $x_0 = a$, gdy $a \ge 1$, oraz $x_0 = 1$, gdy $a < 1$.

Program z wykładu (kończy, gdy **błąd względny** $|x_{\text{nowe}} - x|/x_{\text{nowe}}$ spadnie do `MaxErr`):

```python
MaxErr= 0.03
def SqR(a):
    X= a if a >= 1 else 1
    NewX= 0.5*(X + a/X)
    Err= (NewX - X)/NewX
    if Err < 0: Err= -Err
    while Err > MaxErr:
        X= NewX
        NewX= 0.5*(X + a/X)
        Err= (NewX - X)/NewX
        if Err < 0: Err= -Err
    return NewX
print("Square root of 2 = ", SqR(2))
```

Wynik: `Square root of 2 =  1.4142156862745097`. Śledzenie:

| krok | X | NewX | Err | Err > 0.03? |
|---|---|---|---|---|
| start | 2 | 0,5·(2 + 1) = 1,5 | 0,5/1,5 = 0,333 | tak → obrót |
| obrót 1 | 1,5 | 0,5·(1,5 + 1,333) = 1,41667 | 0,0588 | tak → obrót |
| obrót 2 | 1,41667 | 1,4142157 | 0,0017 | nie → koniec |

## 8.9. Szereg Maclaurina: $e^x$ i $\cos x$

> **Definicja.** **Szereg Maclaurina** przybliża funkcję sumą potęg: $f(x) \approx f(0) + f'(0)x + \frac{f''(0)}{2!}x^2 + \dots$ Dla $e^x$ (bo $(e^x)' = e^x$ i $e^0 = 1$):
> $$e^x = \frac{x^0}{0!} + \frac{x^1}{1!} + \frac{x^2}{2!} + \frac{x^3}{3!} + \dots = 1 + x + \frac{x^2}{2} + \frac{x^3}{6} + \dots$$
> ($k!$ = „k silnia” = $1\cdot2\cdot\ldots\cdot k$, $0! = 1$.)

Program z wykładu (sumuje `N` pierwszych składników; licznik `num` = $x^k$, mianownik `den` = $k!$):

```c
#include <stdio.h>
#define N 7
double e(double x){
    double Sum=0, T;
    double num= 1.0;
    double den=1.0;
    int i;
    for (i=1; i<=N; i++){
        T= num/den;
        Sum+= T;
        num*= x;
        den*= i;
    }
    return Sum;}
int main (){
    printf("%g \n", e(1));}
```

Wynik: `2.71806` (prawdziwe $e \approx 2{,}71828$; Python wypisuje `2.7180555555555554`).

Śledzenie dla $x = 1$: w obrocie $i$ najpierw `T = num/den`, dopiero potem `num` i `den` się zmieniają.

| i | num | den | T | Sum |
|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 |
| 2 | 1 | 1 | 1 | 2 |
| 3 | 1 | 2 | 0,5 | 2,5 |
| 4 | 1 | 6 | 0,16667 | 2,66667 |
| 5 | 1 | 24 | 0,04167 | 2,70833 |
| 6 | 1 | 120 | 0,00833 | 2,71667 |
| 7 | 1 | 720 | 0,00139 | 2,71806 |

Sumujemy więc $\frac{1}{0!} + \frac1{1!} + \dots + \frac1{6!}$ — **7 składników** (od $x^0$ do $x^6$).

> **Uwaga!** W 2. obrocie `den` jest dalej 1, bo w 1. obrocie wykonało się `den*= 1`. To się zgadza: $1! = 1$.

**Cosinus.** Pochodne $\cos$ w zerze: $1, 0, -1, 0, 1, \dots$, więc
$$\cos x = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \dots$$
W programie kolejny składnik powstaje z poprzedniego przez pomnożenie licznika przez $-x^2$ i mianownika przez $(2i-1)(2i)$ (czyli $1\cdot2$, potem $3\cdot4$, …).

## 8.10. Przepisy krok po kroku

### Przepis A: liczba → bajty (co wypisze program z `union`)

1. Policz wartość `z.x` (uważaj na `int/int` i kolejność działań!).
2. Zapisz liczbę jako $(-1)^s \cdot 1{,}\text{xxx}_2 \cdot 2^e$: znajdź $e$ takie, że $2^e \le |x| < 2^{e+1}$, potem $m = |x| / 2^e$ zapisz dwójkowo.
3. Cecha: $e + 127$ → 8 bitów (np. $-3 + 127 = 124 = 01111100$).
4. Wypisz 32 bity: `s | cecha (8) | cyfry mantysy po „1,” dopełnione zerami (23)`.
5. Pogrupuj po 4 bity → cyfry hex. Pary cyfr to bajty, od najstarszego: B3 B2 B1 B0.
6. `y[3]` = B3 (najstarszy), `y[2]` = B2, `y[1]` = B1, `y[0]` = B0. Wypisz w kolejności z `printf`, `%x` bez zer wiodących (`0`, nie `00`).

### Przepis B: bajty → liczba (jaka liczba w `z.x`)

1. **Ustal, który bajt jest najstarszy**: `y[3]`! Ułóż bajty w kolejności `y[3] y[2] y[1] y[0]` (jeśli `printf` wypisał `y[0],y[1],y[2],y[3]`, czytaj wynik **od końca**).
2. Rozpisz `y[3]` i `y[2]` na bity (każda cyfra hex → 4 bity: `3`=0011, `e`=1110, `4`=0100, `8`=1000, `c`=1100, `f`=1111…).
3. Pierwszy bit = znak $s$. Następne **8 bitów** = cecha (7 z `y[3]` + 1 z `y[2]`). Odejmij 127 → $e$.
4. Pozostałe 7 bitów `y[2]` (i ewentualnie `y[1]`, `y[0]`) = mantysa po przecinku: $m = 1{,}\text{bity}_2$.
5. $x = (-1)^s \cdot m \cdot 2^e$.

> **Przykład.** `40 80 00 00`: `0100 0000 1000 0000 …` → s=0, cecha `10000001` = 129 → e = 2, mantysa `0000…` → m = 1 → x = 4.

### Przepis C: „jaka liczba była na wejściu?” / „jakie K podano?”

1. Przepisem B odczytaj, ile wynosi `z.x` **w chwili `printf`**.
2. Cofnij operacje wykonane między `scanf` a `printf` **w odwrotnej kolejności i odwrotnym działaniem**: `z.x /= 2` → pomnóż przez 2; `z.x -= 3` → dodaj 3.
3. Jeśli `z.x` = wyrażenie z `K` (np. `1.0/8 + 1.0/32 + 1.0/K`) — ułóż równanie i wylicz `K`.
4. **Jeśli wypisano tylko 2 bajty** (`y[2]`, `y[3]`), to `y[1]`, `y[0]` są nieznane — liczba może być trochę większa (przedział). Najpierw przyjmij `y[1]=y[0]=0` (na teście liczby są „ładne”), potem sprawdź, czy sąsiednie `K` (np. K−1, K+1) dają inne bajty.
5. Uważaj na **dzielenie całkowite** w wyrażeniu (np. `30/K` przy `int K` → kilka K może dać ten sam wynik — wtedy podaj wszystkie).
6. Sprawdzenie: przelicz program „do przodu” dla znalezionej odpowiedzi.

### Przepis D: schemat Hornera ręcznie

1. Wypisz współczynniki $a_0, a_1, \dots, a_n$ (z listy/tablicy, $a_0$ = pierwszy element = **najwyższa** potęga).
2. $p_0 = a_0$; potem dla $k = 1 \dots n$: $p_k = p_{k-1}\cdot x + a_k$. Rób tabelkę.
3. Przy liczbach typu $10^{300}$ licz na wykładnikach: mnożenie przez $10^{-50}$ = odjęcie 50 od wykładnika.
4. Po każdym kroku sprawdź zakres: wykładnik < ok. −323 → **0** (i od tej pory zostaje 0, bo dalej tylko mnożymy i dodajemy zera); wykładnik > 308 → **inf**.

### Przepis E: kiedy wynik → 0 albo inf (pętle „ile razy”)

1. Wypisz kolejne wartości zmiennej sterującej w postaci $10^{k}$.
2. Dla każdego obrotu policz **wszystkie wyniki pośrednie** (także wewnątrz `Power`, w `A*A`, w Hornerze!) — liczy się pierwszy wynik pośredni, który wypadnie poza zakres.
3. Zakres `double`: $|w| < \approx 5 \cdot 10^{-324}$ → 0; $|w| > \approx 1{,}8 \cdot 10^{308}$ → inf. Zakres `float`: ≈ $1{,}4 \cdot 10^{-45}$ … $3{,}4 \cdot 10^{38}$.
4. Policz, ile razy warunek pętli był prawdziwy (licznik zwiększa się tylko wtedy).

## 8.11. Zadania z dawnych testów

### Test 2023-12-21 A, zad. 1 (10 pkt)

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

Po wykonaniu otrzymano: `0, 0, 20, 3f`. Jaka liczba była na wejściu?

**Rozwiązanie.**

1. Wypisano `y[0], y[1], y[2], y[3]`, czyli najstarszy bajt jest **na końcu**. Liczba od najstarszego bajtu: `3f 20 00 00`.
2. Bity: `3f` = `0011 1111`, `20` = `0010 0000`:
   ```text
   0 | 0111 1110 | 010 0000 0000 0000 0000 0000
   s     cecha        mantysa
   ```
3. $s = 0$; cecha $= 01111110_2 = 126$ → $e = 126 - 127 = -1$; mantysa $= 1{,}01_2 = 1{,}25$.
4. W chwili `printf`: $z.x = 1{,}25 \cdot 2^{-1} = 0{,}625$.
5. Przed `printf` wykonano `z.x /= 2`, więc na wejściu było $0{,}625 \cdot 2 =$ **1.25**.

**Odp.: 1.25** ✔ (zgodne z oficjalną).

> **Sposób prowadzącego (szybszy).** Porównaj z przykładem z wykładu: `0,0,20,3e` to 0,15625 = $1{,}01_2\cdot2^{-3}$. Tu jest `3f` zamiast `3e` — w najstarszym bajcie wzrósł bit, który jest **drugim od końca bitem cechy**, więc cecha jest większa o 2: $e = -1$, mantysa ta sama. Czyli $1{,}01_2 \cdot 2^{-1}$, a przed dzieleniem $1{,}01_2 = 1{,}25$.

### Test 2023-12-21 B, zad. 1 (10 pkt)

Ten sam program, wynik: `0, 0, 20, 40`.

**Rozwiązanie.** Od najstarszego: `40 20 00 00`. Bity: `0100 0000 0010 0000…` → $s = 0$, cecha $= 10000000_2 = 128$ → $e = 1$, mantysa $1{,}01_2 = 1{,}25$. $z.x = 1{,}25 \cdot 2 = 2{,}5$. Przed `/= 2`: $2{,}5 \cdot 2 =$ **5**.

**Odp.: 5** ✔ (zgodne z oficjalną).

### Egzamin 2024-02-07, zad. 1 (10 pkt)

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

Wynik: `40, 80, 0, 0`. Jaka liczba była na wejściu?

**Rozwiązanie.**

1. Tym razem wypisano `y[3], y[2], y[1], y[0]` — **najstarszy bajt pierwszy**. Liczba: `40 80 00 00` (czytamy wprost).
2. Bity: `0100 0000 1000 0000 0000…`:
   ```text
   0 | 1000 0001 | 000 0000 0000 0000 0000 0000
   ```
3. $s = 0$; cecha $= 10000001_2 = 129$ → $e = 129 - 127 = 2$; $m_{754} = 0$ → $m = 1$.
4. $z.x = 1 \cdot 2^2 = 4$ (zresztą `0,0,80,40` to liczba 4.0 z wykładu).
5. Przed `printf` było `z.x -= 3`, więc na wejściu: $4 + 3 =$ **7**.

**Odp.: 7** ✔ (zgodne z oficjalną).

### Test 2025-12-19, zad. 4 (10 pkt)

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

Wynik: `40, 3e`. Jaką liczbę podano na wejściu?

**Rozwiązanie.**

1. Wypisano `y[2]` = `40` i `y[3]` = `3e`. Najstarszy jest `y[3]`, więc dwa najstarsze bajty to `3e 40`. Bajtów `y[1]`, `y[0]` nie znamy.
2. Bity: `3e` = `0011 1110`, `40` = `0100 0000`:
   ```text
   0 | 0111 1100 | 100 0000 ???? ????  ???? ????
   ```
3. $s = 0$; cecha $= 01111100_2 = 124$ → $e = -3$; mantysa $= 1{,}1_2 = 1{,}5$ (jeśli `y[1]=y[0]=0`).
4. $z.x = 1{,}5 \cdot 2^{-3} = 0{,}1875$.
5. Równanie: $\frac18 + \frac1{32} + \frac1K = 0{,}1875$. Ale $\frac18 + \frac1{32} = 0{,}15625$ (to liczba z wykładu: `0,0,20,3e`!). Zatem $\frac1K = 0{,}1875 - 0{,}15625 = 0{,}03125 = \frac1{32}$, czyli $K = 32$.
6. Czy inne `K` nie dałoby tych samych dwóch bajtów? Nieznane bajty mogą tylko zwiększyć liczbę, maksymalnie do $0{,}1875 + 2^{-3}\cdot2^{-7} \approx 0{,}18848$. Wtedy $1/K < 0{,}03223$, czyli $K > 31{,}03$ — a $K \le 32$. Zostaje tylko 32. (Dla K = 31 wychodzi `41, 3e`, dla K = 33 — `3f, 3e`.)

> **Intuicja.** $\frac18 + \frac1{32} + \frac1{32} = \frac18 + \frac1{16} = 0{,}001_2 + 0{,}0001_2 = 0{,}0011_2 = 1{,}1_2\cdot2^{-3}$.

**Odp.: 32** ✔ (zgodne z oficjalną; brute-force po K od −1 000 000 do 1 000 000 w gcc znajduje tylko K = 32).

### Egzamin poprawkowy 2024-02-19, zad. 5 (10 pkt)

Para rejestrów DX:AX zawiera liczbę rzeczywistą w standardzie IEEE 754 (wykładnik, czyli najstarsza część, jest w DX). Poniższa sekwencja ma zmienić znak liczby na przeciwny (np. −4.0 → 4.0):

```asm
   mov  bx, dx
   and  dx, 0x7FFF
   ???  bx, ******
   or   dx, bx
```

Co wstawić w miejsce `???` i `******`?

**Rozwiązanie.**

1. Znak to **najstarszy bit** całej 32-bitowej liczby, czyli najstarszy (15.) bit rejestru DX. Zmiana znaku = zanegowanie tylko tego bitu.
2. `mov bx, dx` — kopia DX do BX.
3. `and dx, 0x7FFF` — `0x7FFF` = `0111 1111 1111 1111`: AND z zerem zeruje bit 15, AND z jedynkami zostawia resztę. DX = liczba z wyzerowanym znakiem.
4. `or dx, bx` na końcu wpisze do DX jedynki z BX. Żeby wynik był dobry, BX musi mieć: bit 15 = **zanegowany** stary znak, pozostałe bity = 0 (no, prawie — pozostałe bity BX i tak są równe bitom DX, więc OR ich nie zepsuje; ważny jest bit 15).
5. Negację wybranego bitu daje **XOR z maską**: tam, gdzie w masce 1, bit się odwraca; tam, gdzie 0 — zostaje. Maska z jedynką tylko na bicie 15: `0x8000` = `1000 0000 0000 0000`.

**Odp.: `xor bx, 0x8000`** ✔ (zgodne z oficjalną).

Sprawdzenie dla −4.0: DX:AX = `C080:0000` → BX = `C080`, DX = `4080`, BX xor `8000` = `4080`, DX or BX = `4080` → DX:AX = `4080:0000` = 4.0 ✔. (Sprawdziłem w Pythonie dla wszystkich 65 536 wartości DX.)

> **Uwaga!** Formalnie zadziała też `add bx, 0x8000` (dodanie $2^{15}$ do rejestru 16-bitowego odwraca bit 15, a przeniesienie „wylatuje” poza rejestr) — ale oczekiwana odpowiedź to `xor`, bo to instrukcja „do negowania bitów”.

### Test 2024-12-19 A, zad. 4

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

Jaki będzie wynik?

**Rozwiązanie.** To schemat Hornera: $p = a_0 \cdot x^8$ (pozostałe współczynniki to 0), liczony krok po kroku: $a_0$, potem 8 razy „razy $10^{-50}$”, czyli wynik pośredni maleje o 50 rzędów w każdym kroku. Ostatni wynik to $a_0 \cdot 10^{-400}$.

| obrót pętli | $a_0$ | wyniki pośrednie Hornera | $p$ | $p > 0$? | count po obrocie |
|---|---|---|---|---|---|
| 1 | $10^{300}$ | $10^{300}, 10^{250}, \dots, 10^{-100}$ | $10^{-100}$ | tak | 1 |
| 2 | $10^{150}$ | $10^{150}, \dots, 10^{-200}, 10^{-250}$ | $10^{-250}$ | tak | 2 |
| 3 | $10^{0} = 1$ | $1, 10^{-50}, \dots, 10^{-300}, 10^{-350} \to 0$ | 0 | **nie** | — |

W trzecim sprawdzeniu $10^{-350}$ to niedomiar → 0, potem $0 \cdot 10^{-50} = 0$. Pętla się kończy, wypisuje **2**.

**Odp.: 2** ✔ (zgodne z oficjalną; Python wypisuje `2`).

### Quiz z wykładu (powtórka na początku wykładu 9)

**1.** `x=int(input())`, `print(x - 200e-2 - 0.2e2)` wypisało `0.0`. Jaka liczba była na wejściu?
`200e-2` = 2,0, `0.2e2` = 20,0, więc $x - 2 - 20 = 0$ → **x = 22**. (Wynik jest `float`, bo odejmujemy liczby rzeczywiste.)

**2.** Program z `union Real`, `z.x= 1.0/K;`, `printf("%x,%x,%x,%x\n", z.y[0],z.y[1],z.y[2],z.y[3]);` wypisał `0,0,0,3e`. Jakie K?
Od najstarszego: `3e 00 00 00` = `0011 1110 0000 0000…` → cecha $01111100_2 = 124$, $e = -3$, $m = 1$ → $z.x = 2^{-3} = 0{,}125 = 1/8$ → **K = 8**.

## 8.12. Typowe błędy i pułapki

1. **`int/int` w C** — `10/4` = 2, `1/K` = 0 dla K > 1! Dlatego w zadaniach pisze się `1.0/K`. Typ zmiennej po lewej stronie `=` nie zmienia tego, jak liczy się prawa strona.
2. **Python: `/` vs `//`** — `/` zawsze daje `float` (`6/3` = `2.0`), `//` to dzielenie całkowite (zaokrąglenie w dół: `-7//2` = `-4`). Wynik z `float` wypisuje się z `.0`: `13.0`, a nie `13`.
3. **`6.626*10-34` ≠ `6.626e-34`.**
4. **Kolejność bajtów**: `y[3]` = najstarszy (znak i cecha). Sprawdź kolejność w `printf`!
5. **Granica cechy**: cecha to 8 bitów — **7 z najstarszego bajtu i 1 z następnego**. Nie bierz całego bajtu `3e` za cechę!
6. **Przesunięcie 127**: $e$ = cecha − 127, a nie cecha.
7. **Ukryta jedynka**: mantysa = **1**,bity — nie zapomnij dodać jedynki.
8. **`%x` bez zer wiodących**: bajt 0 wypisuje się jako `0`, małe litery (`3e`, `c0`).
9. **Cofanie operacji**: `z.x /= 2` przed `printf` → wejście było **2 razy większe**. `z.x -= 3` → wejście było o 3 **większe**.
10. **Tylko 2 bajty wypisane** → sprawdź sąsiednie K.
11. **Horner z wykładu**: `a[0]` przy **najwyższej** potędze; w wersji z `Power` — `a[k]` przy $x^k$. W tablicy `[1e300, 0, …, 0]` (9 elementów) w Hornerze jest $10^{300}x^8$, a w wersji `Power` byłby to stały wyraz $10^{300}$!
12. **Niedomiar „zaraża”**: gdy wynik pośredni stał się 0, kolejne mnożenia dają 0 (a w `Power` cały składnik jest 0). `inf` mnożony przez liczbę dodatnią daje `inf`; `inf > inf` jest fałszem.
13. **`%g`** ucina do 6 cyfr znaczących: `2.71806`, `6.33333`, `-0.333333`.

## 8.13. Ściąga

| Fakt | Wartość |
|---|---|
| `sizeof(float)`, `sizeof(double)` | 4, 8 |
| `aeb` | $a \cdot 10^b$, zawsze liczba rzeczywista |
| C: `10/4`, `10.0/4` | `2`, `2.5` |
| Python: `10/4`, `10//4`, `10.0//4` | `2.5`, `2`, `2.0` |
| liczba | $(-1)^s \cdot 2^e \cdot m$, $m \in [1,2)$ |
| `float` IEEE 754 | 1 bit znaku \| 8 bitów cechy $e+127$ \| 23 bity mantysy $m-1$ |
| `double` | 1 \| 11 (przesunięcie 1023) \| 52 |
| little-endian | `y[0]` najmłodszy, **`y[3]` najstarszy** |
| 0,15625 | $1{,}01_2\cdot2^{-3}$ → `3e200000` → `0,0,20,3e` |
| 4,0 | `40800000` → `0,0,80,40` |
| 1,0 / 2,0 / 0,5 | `3f800000` / `40000000` / `3f000000` |
| zmiana znaku | najstarszy bajt ± `80`; w DX: `xor dx, 0x8000` |
| ·2 / :2 | cecha +1 / −1 |
| `double`: 0 | wynik < ok. $5\cdot10^{-324}$ (niedomiar) |
| `double`: inf | wynik > ok. $1{,}8\cdot10^{308}$ (nadmiar) |
| Horner | $p_0 = a_0$, $p_k = p_{k-1}x + a_k$ (stabilny, $O(n)$ mnożeń) |
| Power | $\sum a_k x^k$, niestabilny, $O(n^2)$ mnożeń |
| Heron | $x_{k+1} = \frac12(x_k + a/x_k)$, start $a$ (lub 1, gdy $a<1$) |
| $e^x$ | $\sum x^k/k!$; `e(1)` dla N=7 → `2.71806` |
| $\cos x$ | $1 - x^2/2! + x^4/4! - \dots$ |

## 8.14. Trening

Wszystkie odpowiedzi sprawdzone uruchomieniem (gcc / python3, zadania odwrotne — przeszukaniem wszystkich K od −100 000 do 100 000); skrypty w `_work/check/08/trening/` (`weryfikacja.py`). We wszystkich programach z `union Real` deklaracja jest taka sama jak na teście:

```c
union Real {
      float x;
      unsigned char y[4]; };
union Real z;
```

### Rozgrzewka

**R1.** Zamień na liczby dziesiętne: a) $110{,}101_2$, b) $0{,}0111_2$, c) $10110_2$.

<details><summary>Rozwiązanie</summary>

a) $4 + 2 + 0{,}5 + 0{,}125 = $ **6,625**.
b) $0{,}25 + 0{,}125 + 0{,}0625 = $ **0,4375**.
c) $16 + 4 + 2 = $ **22**.

</details>

**R2.** Zapisz w postaci IEEE 754 (bity: znak | cecha | mantysa) liczby: a) 12, b) 0,375.

<details><summary>Rozwiązanie</summary>

a) $12 = 1100_2 = 1{,}1_2 \cdot 2^3$. $s = 0$, cecha $= 127 + 3 = 130 = 10000010_2$, mantysa (po „1,”) = `1000…`:
`0 | 10000010 | 10000000000000000000000` (hex `41400000`).

b) $0{,}375 = 0{,}011_2 = 1{,}1_2 \cdot 2^{-2}$. Cecha $= 125 = 01111101_2$:
`0 | 01111101 | 10000000000000000000000` (hex `3ec00000`).

</details>

**R3.** Co wypisze program?

```c
#include <stdio.h>
int main(){
    union Real {
          float x;
          unsigned char y[4]; };
    union Real z;
    z.x= 6.0;
    printf("%x,%x,%x,%x\n", z.y[0],z.y[1],z.y[2],z.y[3]);
    return 0; }
```

<details><summary>Rozwiązanie</summary>

$6 = 110_2 = 1{,}1_2 \cdot 2^2$; cecha $= 129 = 10000001_2$.
Bity: `0100 0000 1100 0000 0000 …` = `40 c0 00 00`. Wypisujemy od `y[0]` (najmłodszego):

**`0,0,c0,40`**

</details>

**R4.** Jakie liczby mają bajty (od najstarszego): a) `41 a0 00 00`, b) `c2 1c 00 00`?

<details><summary>Rozwiązanie</summary>

a) `0100 0001 1010 0000…` → s = 0, cecha `10000011` = 131 → e = 4, mantysa $1{,}01_2 = 1{,}25$ → $1{,}25 \cdot 16 = $ **20**.

b) `1100 0010 0001 1100…` → s = 1, cecha `10000100` = 132 → e = 5, mantysa $1{,}00111_2 = 1 + \frac18 + \frac1{16} + \frac1{32} = 1{,}21875$ → $-1{,}21875 \cdot 32 = $ **−39**.

</details>

**R5.** Co wypisze program?

```c
#include <stdio.h>
int main(){
    float a= 7 / 2;
    float b= 7.0 / 2;
    float c= 7 / 2 * 2.0;
    printf("%g %g %g\n", a, b, c);
    printf("%f\n", b);
    return 0; }
```

<details><summary>Rozwiązanie</summary>

- `a`: `7/2` to dzielenie całkowite = 3 → `3`.
- `b`: `7.0/2` = 3.5.
- `c`: od lewej: `7/2` = 3, potem `3 * 2.0` = 6.0 → `6`.
- `%f` → 6 cyfr po kropce.

```text
3 3.5 6
3.500000
```

</details>

**R6.** Co wypisze program w Pythonie?

```python
print(7 / 2, 7 // 2, 7.0 // 2)
print(2 ** 3, 2.0 ** 3, 200e-2, 0.2e2)
print(6 / 3, 6 // 3)
```

<details><summary>Rozwiązanie</summary>

`/` zawsze daje float; `//` całkowite, ale z float-em typu float; liczby z `e` są float.

```text
3.5 3 3.0
8 8.0 2.0 20.0
2.0 2
```

</details>

**R7.** Co wypisze program?

```c
#include <stdio.h>
int main(){
    union U  { float x; unsigned char y[4]; };
    struct S { float x; unsigned char y[4]; };
    union D  { double d; float f; };
    union U a; struct S b; union D c;
    printf("%d, %d, %d\n", sizeof a, sizeof b, sizeof c);
    return 0; }
```

<details><summary>Rozwiązanie</summary>

- unia `a`: pola nakładają się, największe ma 4 bajty → 4;
- struktura `b`: pola jedno za drugim: 4 + 4 = 8;
- unia `c`: największe pole `double` = 8.

**`4, 8, 8`**

</details>

### Poziom testu

**T1.** Co wypisze program?

```c
#include <stdio.h>
int main(){
    union Real {
          float x;
          unsigned char y[4]; };
    union Real z;
    z.x= 0.75;
    z.x*= 4;
    printf("%x,%x,%x,%x\n", z.y[0],z.y[1],z.y[2],z.y[3]);
    return 0; }
```

<details><summary>Rozwiązanie</summary>

$z.x = 0{,}75 \cdot 4 = 3 = 11_2 = 1{,}1_2 \cdot 2^1$. Cecha $= 128 = 10000000_2$.
Bity: `0100 0000 0100 0000 …` = `40 40 00 00`. Od `y[0]`:

**`0,0,40,40`**

</details>

**T2.** Co wypisze program, gdy na wejściu podamy `1`?

```c
#include <stdio.h>
int main(){
    union Real {
          float x;
          unsigned char y[4]; };
    union Real z;
    scanf("%f", &z.x);
    z.x-= 3;
    printf("%x, %x, %x, %x\n", z.y[3],z.y[2],z.y[1],z.y[0]);
    return 0; }
```

<details><summary>Rozwiązanie</summary>

$z.x = 1 - 3 = -2 = -1{,}0_2 \cdot 2^1$: s = 1, cecha 128 = `10000000`, mantysa 0.
Bity: `1100 0000 0000 0000 …` = `c0 00 00 00`. Wypisujemy od `y[3]` (najstarszego):

**`c0, 0, 0, 0`**

</details>

**T3.** Program jak w Teście 2023 (`scanf("%f", &z.x); z.x/= 2;` i wypisanie `z.y[0],z.y[1],z.y[2],z.y[3]`) wypisał `0, 0, 48, 41`. Jaka liczba była na wejściu?

<details><summary>Rozwiązanie</summary>

Od najstarszego: `41 48 00 00` = `0100 0001 0100 1000 …`
- s = 0, cecha `10000010` = 130 → e = 3,
- mantysa `1001` → $m = 1{,}1001_2 = 1 + 0{,}5 + 0{,}0625 = 1{,}5625$.

$z.x = 1{,}5625 \cdot 8 = 12{,}5$. Przed `/= 2`: $12{,}5 \cdot 2 =$ **25**.

</details>

**T4.** Program wypisał `3d, 80`. Jakie K podano?

```c
#include <stdio.h>
int main(){
    union Real {
          float x;
          unsigned char y[4]; };
    union Real z;
    int K; scanf("%d", &K);
    z.x= 1.0/K;
    printf("%x, %x\n", z.y[3],z.y[2]);
    return 0; }
```

<details><summary>Rozwiązanie</summary>

Wypisano `y[3]`, `y[2]` — najstarszy pierwszy: `3d 80`.
`0011 1101 1000 0000` → s = 0, cecha `01111011` = 123 → e = −4, mantysa `0000000` → m = 1 (przy `y[1]=y[0]=0`).
$z.x = 2^{-4} = 0{,}0625 = 1/16$ → **K = 16**.
Sprawdzenie sąsiadów: $1/15 \approx 0{,}0667$ i $1/17 \approx 0{,}0588$ mają inne bajty (`3d 88`, `3d 70`). Tylko K = 16.

</details>

**T5.** Program wypisał `20, 3f`. Jakie K podano?

```c
#include <stdio.h>
int main(){
    union Real {
          float x;
          unsigned char y[4]; };
    union Real z;
    int K; scanf("%d", &K);
    z.x= 1.0/2 + 1.0/K;
    printf("%x, %x\n", z.y[2],z.y[3]);
    return 0; }
```

<details><summary>Rozwiązanie</summary>

Uwaga na kolejność: najpierw `y[2]` = `20`, potem `y[3]` = `3f`. Od najstarszego: `3f 20`.
`0011 1111 0010 0000` → s = 0, cecha `01111110` = 126 → e = −1, mantysa $1{,}01_2 = 1{,}25$.
$z.x = 1{,}25 \cdot 0{,}5 = 0{,}625$. Równanie: $0{,}5 + 1/K = 0{,}625$ → $1/K = 0{,}125$ → **K = 8**.
(Sąsiedzi: K = 7 daje 0,642…, K = 9 daje 0,611… — inne bajty.)

</details>

**T6.** Program w Pythonie wypisał `3.0`. Jaką liczbę podano na wejściu?

```python
x= int(input())
print(x/4 - 25e-1 + 0.5e1)
```

<details><summary>Rozwiązanie</summary>

`25e-1` = 2,5; `0.5e1` = 5,0. Równanie: $x/4 - 2{,}5 + 5 = 3$ → $x/4 = 0{,}5$ → **x = 2**.
(`/` w Pythonie to zwykłe dzielenie, więc tylko jedno x.)

</details>

**T7.** Program w Pythonie wypisał `13.0`. Jakie liczby mogły być na wejściu? Podaj wszystkie.

```python
x= int(input())
print(x // 4 + 1e1)
```

<details><summary>Rozwiązanie</summary>

`1e1` = 10,0. Więc `x // 4` = 3. Dzielenie całkowite (w dół) daje 3 dla x = 12, 13, 14, 15.

**12, 13, 14, 15**

</details>

**T8.** Co wypisze program?

```c
#include <stdio.h>
int main(){
    union Real {
          float x;
          unsigned char y[4]; };
    union Real z;
    z.x= -0.375;
    printf("%x, %x\n", z.y[3],z.y[2]);
    z.x= 100;
    printf("%x,%x,%x,%x\n", z.y[0],z.y[1],z.y[2],z.y[3]);
    return 0; }
```

<details><summary>Rozwiązanie</summary>

- $-0{,}375 = -1{,}1_2 \cdot 2^{-2}$: s = 1, cecha 125 = `01111101`, mantysa `1000…`.
  Bity: `1011 1110 1100 0000` → `be c0`. Wypisujemy `y[3]`, `y[2]`: `be, c0`.
- $100 = 1100100_2 = 1{,}1001_2 \cdot 2^6$: cecha 133 = `10000101`, mantysa `1001000…`.
  Bity: `0100 0010 1100 1000 0000…` → `42 c8 00 00`. Od `y[0]`: `0,0,c8,42`.

```text
be, c0
0,0,c8,42
```

</details>

**T9.** Co wypisze program?

```python
def p(x, n, a):
    if n==0: return a[0]
    else:
       return p(x, n-1, a)*x + a[n]
a=[1e300, 0, 0, 0, 0, 0, 0, 0, 0]
count= 0
while p(1e-50, 8, a) > 0:
      a[0]= a[0] / 1e100
      count+= 1
print(count)
```

<details><summary>Rozwiązanie</summary>

Jak w Teście 2024, ale dzielimy przez $10^{100}$. $p = a_0 \cdot 10^{-400}$, liczone przez kolejne mnożenia; najmniejszy wynik pośredni to ostatni: $a_0\cdot10^{-400}$.

| obrót | $a_0$ | $p$ | $p > 0$? |
|---|---|---|---|
| 1 | $10^{300}$ | $10^{-100}$ | tak, count = 1 |
| 2 | $10^{200}$ | $10^{-200}$ | tak, count = 2 |
| 3 | $10^{100}$ | $10^{-300}$ | tak, count = 3 |
| 4 | $10^{0}$ | $10^{-400}$ → 0 (już $10^{-350}$ → 0) | nie |

**3**

</details>

**T10.** Co wypiszą oba programy?

```c
#include <stdio.h>
double Power(double b, int k){
    double res= 1.0;
    int i;
    for (i= 1; i <= k; i++)
        res*= b;
    return res; }
double p(double x, int n, double a[]){
    double result = 0.0;
    int k;
    for (k= 0; k <= n; k++)
        result += a[k]*Power(x,k);
    return result; }
int main(){
    double a[]= {0, 0, 0, 0, 1e-300};
    printf("%g\n", p(1e100, 4, a));
    return 0; }
```

```c
#include <stdio.h>
double p(double x, int n, double a[ ]){
    if (n == 0) return a[0];
    else return p(x, n-1, a)*x + a[n];
}
int main(){
    double a[]= {1e-300, 0, 0, 0, 0};
    printf("%g\n", p(1e100, 4, a));
    return 0; }
```

<details><summary>Rozwiązanie</summary>

Oba liczą $10^{-300}\cdot x^4$ dla $x = 10^{100}$, czyli matematycznie $10^{100}$.

- Wersja `Power`: $a_4 = 10^{-300}$ przy $x^4$. `Power(1e100, 4)`: $10^{100}, 10^{200}, 10^{300}, 10^{400}$ → **nadmiar, inf**. $10^{-300} \cdot \infty = \infty$. Pozostałe składniki to 0·(skończona liczba) = 0. Wynik: `inf`.
- Horner: $a_0 = 10^{-300}$ przy $x^4$. $10^{-300} \to 10^{-200} \to 10^{-100} \to 10^{0} \to 10^{100}$. Wynik: `1e+100`.

```text
inf
1e+100
```

</details>

**T11.** Co wypisze program?

```c
#include <stdio.h>
#include <math.h>
#define A 6e-170
#define B 8e-170
#define C 1e170
int main (){
    double m;
    m= C*sqrt(A*A + B*B);
    printf("m= %g\n",m);
    m= C*A*sqrt(1 + (B/A)*(B/A));
    printf("m= %g\n",m);
    return(0);
}
```

<details><summary>Rozwiązanie</summary>

- `A*A` = $36\cdot10^{-340} = 3{,}6\cdot10^{-339}$ → niedomiar → 0; `B*B` też 0. `sqrt(0)` = 0 → `m= 0`.
- `B/A` = 4/3; $1 + 16/9 = 25/9$; pierwiastek 5/3. `C*A` = 6. $6 \cdot 5/3 = 10$ → `m= 10`.

```text
m= 0
m= 10
```

</details>

**T12.** Co wypisze program?

```python
x= 1e300
n= 0
while x > 0:
    x= x / 1e100
    n+= 1
print(n, x)
```

<details><summary>Rozwiązanie</summary>

| n po obrocie | x |
|---|---|
| 1 | $10^{200}$ |
| 2 | $10^{100}$ |
| 3 | $1$ |
| 4 | $10^{-100}$ |
| 5 | $10^{-200}$ |
| 6 | $10^{-300}$ (jeszcze się mieści) |
| 7 | $10^{-400}$ → 0.0 |

Teraz `x > 0` jest fałszem. Wypisze **`7 0.0`**.

</details>

**T13.** Co wypisze program?

```python
x= 1.0
n= 0
while x * 1e100 > x:
    x= x * 1e100
    n+= 1
print(n, x)
```

<details><summary>Rozwiązanie</summary>

| sprawdzenie | x | x·1e100 | warunek | po obrocie |
|---|---|---|---|---|
| 1 | 1 | $10^{100}$ | tak | x = $10^{100}$, n = 1 |
| 2 | $10^{100}$ | $10^{200}$ | tak | n = 2 |
| 3 | $10^{200}$ | $10^{300}$ | tak | n = 3 |
| 4 | $10^{300}$ | $10^{400}$ → inf | inf > $10^{300}$ — tak | x = inf, n = 4 |
| 5 | inf | inf | inf > inf — **nie** | koniec |

**`4 inf`**

</details>

**T14.** Co wypisze program (algorytm Herona)?

```python
MaxErr= 0.03
def SqR(a):
    X= a if a >= 1 else 1
    NewX= 0.5*(X + a/X)
    Err= (NewX - X)/NewX
    if Err < 0: Err= -Err
    while Err > MaxErr:
        X= NewX
        NewX= 0.5*(X + a/X)
        Err= (NewX - X)/NewX
        if Err < 0: Err= -Err
        print("*", end="")
    return NewX
print(SqR(4))
```

<details><summary>Rozwiązanie</summary>

| krok | X | NewX | Err | dalej? |
|---|---|---|---|---|
| start | 4 | 0,5·(4+1) = 2,5 | 1,5/2,5 = 0,6 | tak |
| obrót 1 (`*`) | 2,5 | 0,5·(2,5+1,6) = 2,05 | 0,45/2,05 ≈ 0,22 | tak |
| obrót 2 (`*`) | 2,05 | 0,5·(2,05+1,9512…) = 2,000609… | ≈ 0,0247 | nie |

`print("*", end="")` nie przechodzi do nowej linii, więc gwiazdki są przyklejone do wyniku:

**`**2.000609756097561`**

</details>

**T15.** Co wypisze program?

```c
#include <stdio.h>
#define N 4
double e(double x){
    double Sum=0, T;
    double num= 1.0;
    double den=1.0;
    int i;
    for (i=1; i<=N; i++){
        T= num/den;
        Sum+= T;
        num*= x;
        den*= i;
    }
    return Sum;}
int main (){
    printf("%g \n", e(2));}
```

<details><summary>Rozwiązanie</summary>

| i | num | den | T | Sum |
|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 |
| 2 | 2 | 1 | 2 | 3 |
| 3 | 4 | 2 | 2 | 5 |
| 4 | 8 | 6 | 1,33333 | 6,33333 |

Czyli $1 + 2 + \frac{4}{2!} + \frac{8}{3!}$. `%g` → 6 cyfr znaczących: **`6.33333`** (ze spacją na końcu).

</details>

### Trudniejsze

**H1.** Program wypisał `0,0,40,40`. Jakie liczby mogły być na wejściu? Podaj wszystkie.

```c
#include <stdio.h>
int main(){
    union Real {
          float x;
          unsigned char y[4]; };
    union Real z;
    int K; scanf("%d", &K);
    z.x= 30/K;
    printf("%x,%x,%x,%x\n", z.y[0],z.y[1],z.y[2],z.y[3]);
    return 0; }
```

<details><summary>Rozwiązanie</summary>

Od najstarszego: `40 40 00 00` = 3.0 (patrz T1). Ale `30/K` to **dzielenie całkowite** (`30` i `K` są `int`)! `30/K` = 3 dla K = 8 (3,75 → 3), 9 (3,33 → 3), 10 (3). Dla K = 7: 4, dla K = 11: 2. Ujemne K dają wynik ujemny.

**8, 9, 10**

</details>

**H2.** Program wypisał `bf, 40, 0, 0`. Jakie K podano?

```c
#include <stdio.h>
int main(){
    union Real {
          float x;
          unsigned char y[4]; };
    union Real z;
    int K; scanf("%d", &K);
    z.x= K;
    z.x/= 8;
    z.x-= 1;
    printf("%x, %x, %x, %x\n", z.y[3],z.y[2],z.y[1],z.y[0]);
    return 0; }
```

<details><summary>Rozwiązanie</summary>

Najstarszy pierwszy: `bf 40 00 00` = `1011 1111 0100 0000…` → s = 1, cecha `01111110` = 126 → e = −1, m = $1{,}1_2 = 1{,}5$ → $z.x = -1{,}5 \cdot 0{,}5 = -0{,}75$.
Cofamy: przed `-= 1`: $-0{,}75 + 1 = 0{,}25$; przed `/= 8`: $0{,}25 \cdot 8 = 2$ (tu dzielenie jest rzeczywiste, bo `z.x` to `float`).

**K = 2**

</details>

**H3.** Program wypisał `40.0`. Jakie liczby mogły być na wejściu? Podaj wszystkie.

```python
x= int(input())
print(x // 3 * 1e1 - 2e1)
```

<details><summary>Rozwiązanie</summary>

Od lewej: `(x // 3) * 10.0 - 20.0 = 40` → `x // 3 * 10 = 60` → `x // 3 = 6` → x ∈ {18, 19, 20}.

**18, 19, 20**

</details>

**H4.** Co wypisze program?

```python
def Power(b, k):
    res= 1.0
    for i in range(1, k+1):
        res*= b
    return res
def p1(x, n, a):          # wersja z Power: a[k] * x**k
    result= 0.0
    for k in range(0, n+1):
        result+= a[k]*Power(x, k)
    return result
def p2(x, n, a):          # schemat Hornera: a[0] * x**n + ...
    if n==0: return a[0]
    else: return p2(x, n-1, a)*x + a[n]
x= 1.0
c1= 0
while p1(x, 4, [0, 0, 0, 0, 1e100]) > 0:
    x= x / 1e50
    c1+= 1
x= 1.0
c2= 0
while p2(x, 4, [1e100, 0, 0, 0, 0]) > 0:
    x= x / 1e50
    c2+= 1
print(c1, c2)
```

<details><summary>Rozwiązanie</summary>

Oba liczą $10^{100}\cdot x^4$.

**p1 (Power):** liczy $x^4$ osobno, potem mnoży przez $10^{100}$.
- x = 1: $x^4 = 1$ → $10^{100} > 0$, c1 = 1.
- x = $10^{-50}$: $x^4 = 10^{-200}$ → $10^{-100} > 0$, c1 = 2.
- x = $10^{-100}$: Power: $10^{-100}, 10^{-200}, 10^{-300}, 10^{-400} \to 0$ → wynik 0 → koniec. **c1 = 2**.

**p2 (Horner):** $10^{100}$, potem 4 razy „·x”.
- x = 1: $10^{100}$, c2 = 1.
- x = $10^{-50}$: $10^{100} \to 10^{50} \to 1 \to 10^{-50} \to 10^{-100}$ > 0, c2 = 2.
- x = $10^{-100}$: $10^{100} \to 1 \to 10^{-100} \to 10^{-200} \to 10^{-300}$ > 0, c2 = 3.
- x = $10^{-150}$: $10^{100} \to 10^{-50} \to 10^{-200} \to 10^{-350} \to 0$ → koniec. **c2 = 3**.

**`2 3`**

</details>

**H5.** Para DX:AX zawiera liczbę w IEEE 754 (DX = starsza połowa): DX = `C0A0`, AX = `0000`. a) Jaka to liczba? b) Jaka liczba będzie w DX:AX po wykonaniu instrukcji:

```asm
   and  dx, 0x7FFF
   add  dx, 0x0080
```

<details><summary>Rozwiązanie</summary>

a) `C0A0` = `1100 0000 1010 0000` → s = 1, cecha `10000001` = 129 → e = 2, mantysa $1{,}01_2 = 1{,}25$ → $-1{,}25 \cdot 4 =$ **−5**.

b) `and dx, 0x7FFF` zeruje bit znaku: DX = `40A0` (liczba 5). `0x0080` = `0000 0000 1000 0000` — jedynka stoi dokładnie na **najmłodszym bicie cechy** (bit 7 w DX = bit 23 całej liczby). Dodanie jej zwiększa cechę o 1, czyli mnoży liczbę przez 2: DX = `4120` → `0100 0001 0010 0000` → cecha 130, e = 3, m = 1,25 → **10**.

</details>

**H6.** Co wypisze program (szereg Maclaurina dla cosinusa)?

```c
#include <stdio.h>
#define N 3
double c(double x){
    double Sum=0, T;
    double num= 1.0;
    double den= 1.0;
    int i;
    for (i=1; i<=N; i++){
        T= num/den;
        Sum+= T;
        num*= -x*x;
        den*= (2*i-1)*(2*i);
    }
    return Sum;}
int main (){
    printf("%g\n", c(2));}
```

<details><summary>Rozwiązanie</summary>

| i | num | den | T | Sum |
|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 |
| 2 | −4 | 1·2 = 2 | −2 | −1 |
| 3 | 16 | 2·3·4 = 24 | 0,666667 | −0,333333 |

Czyli $1 - \frac{2^2}{2!} + \frac{2^4}{4!}$. `%g`: **`-0.333333`**.

</details>

**H7.** Program wypisał `c0, 40`. Jakie K podano?

```c
#include <stdio.h>
int main(){
    union Real {
          float x;
          unsigned char y[4]; };
    union Real z;
    int K; scanf("%d", &K);
    z.x= K/4.0 - 1;
    printf("%x, %x\n", z.y[3],z.y[2]);
    return 0; }
```

<details><summary>Rozwiązanie</summary>

Najstarszy pierwszy: `c0 40` = `1100 0000 0100 0000` → s = 1, cecha `10000000` = 128 → e = 1, m = $1{,}1_2 = 1{,}5$ → $z.x = -3$ (przy `y[1]=y[0]=0`).
$K/4 - 1 = -3$ → $K/4 = -2$ → **K = −8**. (`4.0` jest rzeczywiste, więc dzielenie jest zwykłe; sąsiednie K = −7 i −9 dają −2,75 i −3,25 — inne bajty.)

</details>
