# 3. Komputer i asembler 8086

Jak to się dzieje, że komputer „wykonuje program”? W tym rozdziale zaglądamy do środka: zobaczysz pomysł von Neumanna (program to liczby zapisane w pamięci), poznasz rejestry procesora 8086 i najważniejsze instrukcje jego asemblera. Na końcu krótko o maszynie Turinga — matematycznym modelu komputera.

Na teście prawie zawsze jest **jedno zadanie z asemblera** (ok. 10 pkt). Dostajesz kilka–kilkanaście instrukcji (`mov`, `add`, `sub`, `mul`, `div`, `cmp`, skoki, `push`/`pop`) i masz:

- podać końcową wartość rejestru **szesnastkowo** (np. `AX = 0018`), albo
- ustalić, **jaka była wartość początkowa** rejestru, skoro na końcu wyszło coś konkretnego.

Oba typy rozwiązuje się mechanicznie: **tabelką rejestrów** (śledzenie instrukcja po instrukcji), a przy zadaniach odwrotnych — **wykonaniem symbolicznym** (zamiast liczby wpisujesz `x`). Wszystko to ćwiczymy niżej na prawdziwych zadaniach z testów i na 30 nowych zadaniach.

@[video](03-asembler.mp4)

## 3.1. Od kalkulatora do komputera — pomysł von Neumanna

### Kalkulator „na przewodach”

W rozdziale 02 zbudowaliśmy z bramek **sumator 4-bitowy** — układ, który dodaje dwie liczby. To jest **kalkulator, a nie komputer**: robi zawsze to samo. Jak policzyć nim np. $2 \cdot A + 3$? Trzeba połączyć dwa sumatory przewodami: pierwszy liczy `Z = A + A`, drugi `S = Z + 3`. Żeby policzyć coś innego, trzeba **przełożyć przewody**. Tak programowano pierwsze maszyny liczące — przez przepinanie kabli.

### Pomysł von Neumanna

> **Definicja.** **Architektura von Neumanna** (John von Neumann, 1903–1957) odpowiada na pytanie „jak pozbyć się przewodów?”:
> 1. **Operacje kodujemy liczbami binarnymi** — każda operacja (dodaj, odejmij, wpisz…) dostaje swój numer, tzw. **kod operacji** (ang. *op code*).
> 2. **Kody operacji przechowujemy w pamięci** — razem z danymi.
>
> Program to więc po prostu **ciąg liczb w pamięci**. Zmiana programu = wpisanie innych liczb, bez lutowania.

> **Intuicja.** Wewnątrz procesora układ arytmetyczny liczy *naraz* A + B, A − B, A · B… a **multiplekser** (rozdział 02) wybiera, który z tych wyników trafi na wyjście. Sygnałem wyboru (adresem multipleksera) jest właśnie **kod operacji**. Tak liczba z pamięci „steruje” tym, co robi procesor.

Przykładowe kody operacji z wykładu (`Rd` — rejestr docelowy, ang. *destination*; `Rs` — rejestr źródłowy, ang. *source*; `Const` — stała liczba; strzałka ← znaczy „wpisz do”):

| kod operacji | operacja (schemat instrukcji) | przykład: kod | znaczenie |
|---|---|---|---|
| 0 | Rd ← Rd + Rs | `0 0 1` | R0 ← R0 + R1 |
| 1 | Rd ← Rd + Const | `1 0 11` | R0 ← R0 + 11 |
| 2 | Rd ← Rd − Rs | `2 0 1` | R0 ← R0 − R1 |
| 3 | Rd ← Rd − Const | `3 1 10` | R1 ← R1 − 10 |
| 4 | Rd ← Const | `4 1 11` | R1 ← 11 |

Instrukcja = kod operacji + argumenty (w tej tabeli zawsze dwa; w ogólności instrukcje mogą mieć różną długość — na slajdzie pod adresami 16–17 stoi instrukcja `6 3`, która ma tylko jeden argument). Program „R1 ← 1, potem R0 ← R0 + R1” to liczby `4 1 1` i `0 0 1`, zapisane w kolejnych komórkach pamięci, np. od adresu 10 (rysunek poniżej).

### Budowa komputera (IBM PC)

![Budowa komputera: mikroprocesor, magistrala systemowa, pamięć z programem i urządzenia wejścia-wyjścia](img/03-komputer.png)

- **Mikroprocesor** (procesor) — wykonuje instrukcje. W środku ma:
  - **jednostkę sterującą** (ang. *control unit*) — kieruje całym cyklem pracy,
  - **licznik rozkazów** (ang. *instruction counter*, IC; w procesorze 8086 nazywa się **IP**, ang. *instruction pointer*) — przechowuje **adres następnej instrukcji** w pamięci,
  - **słowo stanu** (ang. *status word*, PSW) — zbiór pojedynczych bitów, tzw. **flag** (np. SF, ZF — patrz 3.6),
  - **rejestry** (ang. *registers*) — kilka bardzo szybkich „szufladek” na liczby, na których procesor liczy,
  - **jednostkę arytmetyczno-logiczną** (ALU, ang. *arithmetic and logical unit*) — to ona dodaje, odejmuje, mnoży…
- **Pamięć** (ang. *memory*) — ciąg ponumerowanych komórek; numer komórki to jej **adres**. Są w niej i program, i dane.
- **Urządzenia wejścia-wyjścia** (ang. *input-output devices*) — klawiatura, ekran, dysk…
- **Magistrala systemowa** (ang. *system bus*) — wiązka przewodów łącząca procesor z pamięcią i urządzeniami.

### Cykl rozkazowy — 4 kroki

Procesor w kółko powtarza te same cztery kroki:

1. **Pobranie** (ang. *fetching*) — czyta z pamięci instrukcję spod adresu z licznika rozkazów.
2. **Następna instrukcja** (ang. *next instruction*) — zwiększa licznik rozkazów tak, by wskazywał kolejną instrukcję.
3. **Dekodowanie** (ang. *decoding*) — sprawdza, co znaczy kod operacji.
4. **Wykonanie** (ang. *executing*) — wykonuje operację (np. dodawanie w ALU).

> **Przykład (z wykładu).** W pamięci od adresu 10 leżą liczby `1 0 1 | 4 0 2 | …`, licznik rozkazów = 10, rejestry R0 = 3, R1 = 5.
> 1. Pobranie: kod operacji = 1, argument 1 = 0, argument 2 = 1.
> 2. Następna instrukcja: licznik rozkazów = 10 + 3 = **13** (instrukcja zajmuje 3 komórki).
> 3. Dekodowanie: kod 1 to „Rd ← Rd + Const”, czyli **R0 ← R0 + 1**.
> 4. Wykonanie: R0 = 3 + 1 = **4** (R1 bez zmian, 5).
>
> Następny obrót cyklu zacznie się od adresu 13: `4 0 2`, czyli R0 ← 2.

### Skok to zmiana licznika rozkazów

Normalnie instrukcje wykonują się po kolei, bo krok 2 przesuwa licznik rozkazów na następną. **Skok** (ang. *jump*) pod adres 99 to po prostu wpisanie 99 do licznika rozkazów — w kroku 1 następnego cyklu procesor pobierze instrukcję spod adresu 99.

> **Zapamiętaj.** `jmp adr` działa tak samo jak `mov IC, adr` — skok = wpisanie nowego adresu do licznika rozkazów.

### Języki: wysokiego poziomu → asembler → kod binarny

| poziom | przykład |
|---|---|
| język wysokiego poziomu (C, Python) | `X = 4*X + 1` |
| **język asemblera** (ang. *assembly language*) | `add ax, ax` / `add ax, ax` / `add ax, 1` |
| kod binarny (maszynowy) | `10011111` `11001110` `10111001` |

Język asemblera to **czytelny zapis kodu maszynowego**: zamiast numeru operacji piszemy jej nazwę (`add`), zamiast numeru rejestru — jego nazwę (`ax`). Program, który tłumaczy tekst w asemblerze na kod binarny, nazywa się **asembler** (ang. *assembler*). Na wykładzie używamy asemblera NASM i procesora Intel 8086 (16-bitowego).

(W przykładzie z tabeli: pierwsze `add ax, ax` podwaja AX, drugie podwaja jeszcze raz — razem 4·X; `add ax, 1` dodaje 1. Wychodzi X = 4·X + 1.)

## 3.2. Rejestry procesora 8086

> **Definicja.** **Rejestr** to mała, bardzo szybka komórka pamięci **wewnątrz procesora**. W 8086 najważniejsze rejestry mają **16 bitów** i nazwy **AX, BX, CX, DX, SI, DI**.

> **Intuicja.** Rejestry traktuj jak **zmienne w C**, które zawsze istnieją: `int ax, bx, cx, dx, si, di;` (każda 16-bitowa). Instrukcja asemblera to prawie zawsze jedno proste przypisanie na tych zmiennych.

Inne rejestry, które spotkasz:

- **SP** (ang. *stack pointer*, wskaźnik stosu) — adres szczytu stosu; zmieniają go `push`, `pop`, `call`, `ret` (szczegóły w rozdziale 04).
- **IP** — licznik rozkazów (adres następnej instrukcji). Nie piszesz do niego wprost; zmieniają go skoki.
- **Flagi** (bity słowa stanu) **SF** i **ZF** — ustawia je `cmp`, ale także `add`, `sub`, `inc`, `dec` i `neg` (według swojego wyniku); odczytują je skoki warunkowe (3.6). Skok patrzy na flagi z **ostatniej** takiej instrukcji — dlatego `cmp` stawiamy tuż przed skokiem.

### Rejestry 32-bitowe: EAX zawiera AX

Nowsze procesory mają rejestry 32-bitowe EAX, EBX, ECX, EDX, ESI, EDI. **AX to młodsza (prawa) połowa EAX** — ten sam kawałek sprzętu, a nie osobna zmienna:

![Rejestry: AX jest młodszą połową EAX; para DX:AX tworzy liczbę 32-bitową](img/03-rejestry.png)

> **Przykład (wykład 4, „Question”).** Co wypisze program?

```asm
mov  ax, 1      ; ax = 1;
mov  eax, 3     ; eax = 3;  -> zmienia też AX!
printReg ax     ; printf("%x\n", ax);
return0
```

Wypisze `ax = 0003`. Wpisanie 3 do EAX nadpisuje też jego młodszą połowę, czyli AX.

> **Uwaga!** W prawdziwym 8086 rejestr AX dzieli się jeszcze na bajty AH (starszy) i AL (młodszy). Na wykładzie i w testach tego nie było — możesz to pominąć.

### Zapis szesnastkowy (hex) — szybki kurs

Wyniki z rejestrów podaje się **szesnastkowo** (ang. *hexadecimal*, „hex”). Cyfry: `0 1 2 3 4 5 6 7 8 9 A B C D E F`, gdzie A = 10, B = 11, C = 12, D = 13, E = 14, F = 15. Jedna cyfra hex to 4 bity, więc rejestr 16-bitowy = **dokładnie 4 cyfry hex**. `printReg` wypisuje zawsze 4 cyfry, z zerami z przodu (`000C`).

> **Uwaga!** W odpowiedzi na teście zera z przodu **można pominąć** — oficjalna odpowiedź z testu 2025 to „F, 2” (zapis `000F, 0002` też jest dobry). Błędem jest natomiast podanie wartości **dziesiętnej**, np. 24 zamiast `18` (albo `0018`).

| hex | dziesiętnie | hex | dziesiętnie |
|---|---|---|---|
| `000A` | 10 | `0100` | 256 |
| `0010` | 16 | `1000` | 4096 |
| `0018` | 24 | `7FFF` | 32767 |
| `001E` | 30 | `8000` | 32768 |
| `0064` | 100 | `FFFF` | 65535 |

**Hex → dziesiętnie:** cyfry mają wagi 4096, 256, 16, 1 (kolejne potęgi 16). Np. `012C` = 0·4096 + 1·256 + 2·16 + 12·1 = 300.

**Dziesiętnie → hex:** dziel przez 16 i zbieraj reszty. Np. 300 : 16 = 18 reszta **12 (C)**; 18 : 16 = 1 reszta **2**; 1 : 16 = 0 reszta **1**. Reszty czytamy od ostatniej: `12C`, czyli `012C`.

W kodzie liczbę szesnastkową piszemy z przedrostkiem `0x` (np. `0x8000`). W uzasadnieniach prowadzący pisze też np. 12₁₀ = 0xC (indeks 10 = zapis dziesiętny).

### Jak wygląda cały program (NASM)

```asm
%include AuxMacros.asm   ; makra printReg i return0 (przygotowane przez prowadzącego)
 section .text           ; tu zaczyna się kod
  global _start
_start:                  ; od tej etykiety zaczyna się wykonanie
    mov dx, 258          ; dx = 258;
    printReg dx          ; printf("%x\n", dx);   -> wypisze: dx = 0102
    return0              ; return 0;   (koniec programu)
section .data            ; dalej dane pomocnicze dla makr — można je ignorować
```

- `printReg r` — wypisuje nazwę i wartość rejestru **szesnastkowo, 4 cyframi**: 258 = 0x0102, więc `dx = 0102`.
- `return0` — kończy program.
- `etykieta:` (ang. *label*) — nazwa miejsca w programie; służy jako cel skoków. Wykonanie zaczyna się od `_start:`.
- Średnik `;` rozpoczyna **komentarz** — wszystko za nim (do końca wiersza) pomija już asembler, czyli program tłumaczący; procesor w ogóle tego nie widzi (pułapka w teście z 2022 r.!).

W zadaniach testowych zwykle widzisz tylko „środek” programu — samą sekwencję instrukcji.

## 3.3. Instrukcje mov, add, sub (oraz inc, dec, neg)

Ogólna postać: `NAZWA cel, źródło`. **Cel** (`d`, ang. *destination*) to rejestr, do którego trafia wynik. **Źródło** (`s`, ang. *source*) to rejestr albo liczba. Kolejność jak w przypisaniu w C: **najpierw to, co się zmienia**.

| instrukcja | odpowiednik w C | przykład | efekt |
|---|---|---|---|
| `mov d, s` | `d = s;` | `mov bx, ax` | BX dostaje kopię AX (AX bez zmian) |
| `add d, s` | `d = d + s;` | `add ax, 5` | AX większe o 5 |
| `sub d, s` | `d = d - s;` | `sub ax, bx` | od AX odejmujemy BX |
| `inc d` | `d = d + 1;` | `inc cx` | CX większe o 1 |
| `dec d` | `d = d - 1;` | `dec cx` | CX mniejsze o 1 |
| `neg c` | `c = -c;` | `neg ax` | zmiana znaku (negacja algebraiczna) |

(`inc` i `dec` nie było na slajdach — to skróty `add d, 1` i `sub d, 1`, wygodne w pętlach.)

> **Przykład (wykład, „Basic instructions”).** Początkowo AX = 3, BX = 5. Co robi ten kod?

```asm
mov bx, ax
add ax, ax
add ax, ax
sub ax, bx
```

Śledzimy tabelką — **jeden wiersz = stan rejestrów po wykonaniu instrukcji**:

| instrukcja | AX | BX | komentarz |
|---|---|---|---|
| (start) | 3 | 5 | |
| `mov bx, ax` | 3 | **3** | BX = kopia AX |
| `add ax, ax` | **6** | 3 | 3 + 3 |
| `add ax, ax` | **12** | 3 | 6 + 6 |
| `sub ax, bx` | **9** | 3 | 12 − 3 |

Wynik: AX = 9 = 3 · (początkowe AX). Kod liczy `ax = 3 * ax;`, tyle że okrężną drogą (4·ax − ax). Krócej: `mov bx, ax` / `add ax, ax` / `add ax, bx` (2·ax + ax).

> **Uwaga!** Na następnym slajdzie prowadzący pokazuje tę krótszą, trzylinijkową wersję i nazywa ją „śmierdzącą” (ang. *smelly code*). Obie wersje — cztero- i trzylinijkowa — mają ten sam efekt uboczny: **zamazują BX** — jeśli była tam ważna wartość, przepadła. Dlatego w zadaniach z testów często widzisz `push`/`pop`, które chronią rejestry (3.8).

> **Uwaga!** Na slajdzie „Example of a simple program” po obliczeniu wyniku w AX jest `printReg dx` — wypisałoby to DX, a nie wynik. Żeby zobaczyć wynik (6 dla AX = 2), trzeba napisać `printReg ax`.

## 3.4. Arytmetyka 16-bitowa: przepełnienie i liczby ujemne (kod U2)

### Licznik, który się „przekręca”

Rejestr ma 16 bitów, więc mieści liczby od 0 (`0000`) do 65535 (`FFFF`). Co, gdy wynik wyjdzie poza ten zakres? **Rejestr liczy jak licznik kilometrów w samochodzie**: po `FFFF` przychodzi `0000`, a przed `0000` jest `FFFF`. Matematycznie: **każdy wynik bierzemy modulo 65536** (65536 = 2¹⁶ = 0x10000) — część, która się nie zmieściła, znika. To **przepełnienie** (ang. *overflow*).

| działanie | „prawdziwy” wynik | w rejestrze 16-bitowym |
|---|---|---|
| `FFFF` + 1 | 65536 = 0x10000 | `0000` |
| `0000` − 1 | −1 | `FFFF` |
| 5 − 8 | −3 | `FFFD` |
| `FFE2` + `001E` | 65536 = 0x10000 | `0000` |
| `7FFF` + 1 | 32768 | `8000` |

### Liczby ujemne: kod U2

Skąd wiadomo, że `FFFD` to −3? Procesor tego **nie wie** — to my decydujemy, jak czytać bity. Przyjęto **kod uzupełnień do dwóch** (U2, ang. *two's complement*):

> **Definicja.** W kodzie U2 na 16 bitach liczbę ujemną −x zapisujemy jako **65536 − x**. Wartości `0000`–`7FFF` czytamy jako 0…32767 (dodatnie), a `8000`–`FFFF` jako −32768…−1 (ujemne). Najstarszy bit = 1 (pierwsza cyfra hex ≥ 8) oznacza liczbę ujemną.

| liczba | U2 (hex) | rachunek |
|---|---|---|
| −1 | `FFFF` | 65536 − 1 = 65535 |
| −2 | `FFFE` | 65536 − 2 = 65534 |
| −3 | `FFFD` | 65536 − 3 = 65533 |
| −17 | `FFEF` | 65536 − 17 = 65519 |
| −30 | `FFE2` | 65536 − 30 = 65506 |
| −32768 | `8000` | 65536 − 32768 = 32768 |

**Szybki sposób w hex:** −x = `FFFF` − x + 1. Np. −17: x = 17 = `0011`; `FFFF` − `0011` = `FFEE` (każdą cyfrę odejmij od F); + 1 = **`FFEF`**.

**Odwrotnie** — jaka liczba to `FFE2`? Pierwsza cyfra ≥ 8, więc ujemna: `FFFF` − `FFE2` = `001D`, + 1 = `001E` = 30. To jest **−30**.

> **Zapamiętaj.** `add`, `sub`, `inc`, `dec`, `neg` oraz **AX po `mul`** (młodsze 16 bitów iloczynu) dają **te same bity**, niezależnie od tego, czy liczbę uważasz za „ze znakiem”, czy „bez znaku”. Dla nich można liczyć zwykłymi liczbami całkowitymi (także ujemnymi), a dopiero na końcu wziąć wynik modulo 65536 i zamienić na hex.
>
> **To nie działa dla `div` ani dla DX po `mul`** — one traktują rejestry jako liczby bez znaku. Przed `div`, oraz gdy pytają o DX po `mul`, zamień liczbę ujemną −x na 65536 − x (przykłady w 3.5).

> **Przykład.** `mov ax, -17` wpisuje do AX bity `FFEF`. Potem `add ax, 30` daje 13 (bo −17 + 30 = 13), czyli `000D`. Sprawdzenie „na liczniku”: 0xFFEF + 0x1E = 0x1000D → zostaje `000D`.

## 3.5. Mnożenie i dzielenie: mul, div i para DX:AX

### Dlaczego wynik mnożenia potrzebuje dwóch rejestrów?

Iloczyn dwóch liczb 4-cyfrowych może mieć 8 cyfr (na slajdzie: 9999 · 99 = 989 901, 999 · 999 = 998 001). Tak samo iloczyn dwóch liczb 16-bitowych może mieć **32 bity**. Dlatego `mul` zapisuje wynik w **dwóch** rejestrach: w parze **DX:AX** — DX to starsze 16 bitów, AX młodsze.

> **Definicja.** (wykład)
> - `mul z` — mnożenie: `(dx:ax) = ax * z;` — mnoży **AX** przez `z` (rejestr); wynik 32-bitowy: starsza połowa → **DX**, młodsza → **AX**.
> - `div z` — dzielenie: `ax = (dx:ax) / z;` oraz `dx = (dx:ax) % z;` — dzieli 32-bitową liczbę **DX:AX** przez `z`; **iloraz** (dzielenie całkowite) → **AX**, **reszta** → **DX**.

Wartość pary DX:AX = DX · 65536 + AX. Np. DX = `0001`, AX = `5F90` to 0x00015F90 = 65536 + 24464 = 90000 (rysunek w 3.2).

> **Uwaga!** `mul` i `div` mają **jeden** argument. Drugi czynnik i dzielna są „ukryte” w AX i DX:AX. `mul` **zawsze nadpisuje DX** — nawet gdy wynik jest mały (wtedy DX = 0).

> **Przykład (wykład).** Początkowo AX = 7, BX = 7, DX = 7.

```asm
mul ax        ; (dx:ax) = ax * ax
mov bx, 10
div bx        ; ax = (dx:ax) / 10,  dx = (dx:ax) % 10
mov bx, dx
```

| instrukcja | DX | AX | BX | komentarz |
|---|---|---|---|---|
| (start) | 7 | 7 | 7 | |
| `mul ax` | **0** | **49** | 7 | 7·7 = 49 mieści się w 16 bitach, więc DX = 0 |
| `mov bx, 10` | 0 | 49 | **10** | |
| `div bx` | **9** | **4** | 10 | 49 : 10 = 4 reszta 9 |
| `mov bx, dx` | 9 | 4 | **9** | |

Ten kod liczy `bx = (ax*ax) % 10;` — ostatnią cyfrę kwadratu.

> **Uwaga!** Działa to tylko dla AX od 0 do 809. Już dla AX = 810 iloczyn to 656100, a iloraz 656100 / 10 = 65610 nie mieści się w AX (jest większy niż 65535) — procesor zgłasza błąd dzielenia i program się przerywa.

> **Przykład (duży iloczyn).** `mov ax, 300` / `mov bx, 300` / `mul bx`: 300 · 300 = 90000 = 0x00015F90, więc **DX = `0001`, AX = `5F90`**. Gdyby zadanie pytało tylko o AX, odpowiedź to `5F90` — a nie 90000!

### Pułapki dzielenia

- **`div` dzieli całą parę DX:AX, a nie samo AX — zawsze sprawdź, co jest w DX.** Zwykle program zeruje DX tuż przed `div` (`mov dx, 0` albo `sub dx, dx`) i wtedy dzieli się samo AX. Jeśli w DX coś jest, dzielna wynosi DX·65536 + AX. Np. DX = 1, AX = 17, dzielenie przez 4: dzielna = 65536 + 17 = 65553, iloraz = 16388 = `4004`, reszta 1.
- Bywa, że DX ≠ 0 jest **celowe**: w przykładzie z wykładu powyżej (`mul ax` / `mov bx, 10` / `div bx`) DX nie jest zerowane — `mul` zostawia w DX:AX cały iloczyn i `div` dzieli właśnie jego (zob. też zadanie 28 w Treningu). Na teście kod się **czyta**, a nie pisze: nie zakładaj, że DX = 0 — sprawdź to w tabelce.
- Gdy iloraz nie mieści się w 16 bitach (> `FFFF`) albo dzielisz przez 0, procesor zgłasza **błąd** i program jest przerywany.
- `div` dzieli **całkowicie** (jak `/` w C dla liczb całkowitych albo `//` w Pythonie): 49 / 10 = 4, a nie 4,9.

### mul z liczbą „ujemną”

`mul` traktuje liczby jako **bez znaku**: −17 w AX (`FFEF`) to dla niego 65519. Ale młodsze 16 bitów iloczynu (czyli AX) są takie, jakbyśmy pomnożyli normalnie −17 i wzięli wynik modulo 65536:

| sposób | rachunek | DX | AX |
|---|---|---|---|
| procesor: `mov ax, -17` / `mov bx, 15` / `mul bx` | 65519 · 15 = 982785 = 0x000EFF01 | `000E` | `FF01` |
| zwykła matematyka | −17 · 15 = −255; 65536 − 255 = 65281 = 0xFF01 | – | `FF01` ✓ |

Wniosek: **AX po `mul` możesz liczyć „normalnie”, ze znakiem**; DX wychodzi wtedy inaczej, ale w takich zadaniach treść zwykle każe DX pominąć (tak było w teście z 2025 r.).

### div z liczbą „ujemną” i DX po mul — tu „ze znakiem” nie działa

`div` też liczy **bez znaku**, ale tu (inaczej niż dla AX po `mul`) rachunek „ze znakiem” daje **zły** wynik:

| sposób | rachunek | AX (iloraz) |
|---|---|---|
| procesor: `mov ax, -6` / `mov dx, 0` / `mov bx, 2` / `div bx` | −6 to `FFFA` = 65530; 65530 : 2 = 32765 = 0x7FFD | **`7FFD`** |
| zwykła matematyka (**błędnie**) | −6 : 2 = −3 → `FFFD` | ✗ |

Tak samo DX po `mul`: `mov ax, -6` / `mov bx, 2` / `mul bx` daje AX = `FFF4` (= −12, zgodnie z rachunkiem ze znakiem), ale **DX = `0001`** (bo 65530 · 2 = 131060 = 0x0001FFF4), a nie `FFFF`.

> **Zapamiętaj.** Przed `div`, oraz gdy pytają o DX po `mul`, zamień liczbę ujemną −x na 65536 − x i licz na liczbach bez znaku.

## 3.6. Porównania i skoki: cmp, flagi SF i ZF, je/jne/jg/jl/jng/jnl, jmp

Asembler nie ma `if` ani `while`. Ma tylko **skoki** (ang. *jumps*): „idź do etykiety X” — zawsze albo tylko pod jakimś warunkiem.

### cmp — porównaj

> **Definicja.** `cmp a, b` (ang. *compare*) oblicza **r = a − b**, ale **wyniku nigdzie nie zapisuje** (rejestry się nie zmieniają). Ustawia za to flagi w słowie stanu — m.in. SF i ZF (na wykładzie tylko te dwie):
> - **SF** (ang. *Sign Flag*, flaga znaku) = 1 dokładnie wtedy, gdy r < 0, czyli gdy **a < b**,
> - **ZF** (ang. *Zero Flag*, flaga zera) = 1 dokładnie wtedy, gdy r = 0, czyli gdy **a = b**.

Z tych dwóch bitów da się odczytać każdą relację (S oznacza SF = 1, Z oznacza ZF = 1):

| relacja | warunek na flagach |
|---|---|
| a < b | S |
| a <= b | S or Z |
| a == b | Z |
| a != b | not Z |
| a >= b | not S |
| a > b | not S and not Z |

### Skoki warunkowe i skok bezwarunkowy

| instrukcja | ang. | skacze, gdy (po `cmp a, b`) |
|---|---|---|
| `je e` | jump if equal | a == b |
| `jne e` | jump if not equal | a != b |
| `jg e` | jump if greater | a > b |
| `jl e` | jump if less | a < b |
| `jng e` | jump if not greater | a <= b |
| `jnl e` | jump if not less | a >= b |
| `jmp e` | jump | **zawsze** (skok bezwarunkowy) |

`e` to etykieta celu. Jeśli warunek **nie** jest spełniony, skoku nie ma — wykonuje się po prostu następna instrukcja.

Synonimy, które spotkasz w zadaniach: **`jle` = `jng`** (ang. *jump if less or equal* — jest w NWD na slajdzie i w teście z 2022 r.) oraz **`jge` = `jnl`**.

> **Uwaga!** `jg`, `jl`, `jng`, `jnl` porównują liczby **ze znakiem** (w kodzie U2). Dla nich `FFFF` to −1, więc `FFFF` jest **mniejsze** od 1! (Dla dociekliwych: procesor liczy r tylko na 16 bitach, więc przy bardzo odległych liczbach, np. 32767 i −1, odejmowanie się „przekręca”. Wykrywa to dodatkowa flaga przepełnienia OF, którą te skoki też biorą pod uwagę. Efekt jest zawsze taki jak w tabeli: poprawne porównanie liczb ze znakiem.)

Dla liczb **bez znaku** procesor ma osobne skoki: `ja` (ang. *jump if above*) i `jb` (ang. *jump if below*). Na wykładzie ich nie było. Natomiast `je`, `jne` i `jmp` znaku w ogóle nie biorą pod uwagę (równość bitów to równość liczb).

> **Przykład (wykład): minimum.** `ax = min{bx, cx}`. Początkowo BX = 5, CX = 3.

```asm
    mov ax, bx      ; ax = bx;
    cmp ax, cx      ; if (ax > cx)
    jng ok          ;    jeśli NIE (ax > cx) -> omiń przypisanie
    mov ax, cx      ;    ax = cx;
ok: return0
```

| instrukcja | AX | BX | CX | co się dzieje |
|---|---|---|---|---|
| (start) | ? | 5 | 3 | |
| `mov ax, bx` | **5** | 5 | 3 | |
| `cmp ax, cx` | 5 | 5 | 3 | 5 − 3 = 2 > 0, więc SF = 0, ZF = 0 („większe”) |
| `jng ok` | 5 | 5 | 3 | czy 5 <= 3? **nie** — bez skoku, idziemy dalej |
| `mov ax, cx` | **3** | 5 | 3 | |
| `ok: return0` | 3 | 5 | 3 | koniec: AX = 3 = min |

Gdyby BX = 2, to `jng ok` by skoczył (2 <= 3) i AX zostałoby równe 2.

### Jak zamienić if, if-else i while na skoki

> **Zapamiętaj.** Skaczemy **z warunkiem odwrotnym**: jeśli warunek z `if` *nie* jest spełniony, przeskakujemy ciało `if`.

Tabela z wykładu (warunek w C → skok, który omija ciało):

| w C | instrukcje |
|---|---|
| `if (c != z) ...` | `cmp c, z` / `je e` |
| `if (c == z) ...` | `cmp c, z` / `jne e` |
| `if (c < z) ...` | `cmp c, z` / `jnl e` |
| `if (c <= z) ...` | `cmp c, z` / `jg e` |
| `if (c >= z) ...` | `cmp c, z` / `jl e` |
| `if (c > z) ...` | `cmp c, z` / `jng e` |

**if-else:**

```asm
      cmp  c, z       ; if (c > z) {
      jng  els
      ins1            ;    ins1
      jmp  fini       ; } else {
els:  ins2            ;    ins2
fini:                 ; }
```

`jmp fini` jest konieczny — bez niego po `ins1` wykonałoby się też `ins2`.

**while:**

```asm
beg:  cmp  c, z       ; while (c == z) {
      jne  fini
      ...             ;    ...
      jmp  beg        ; }
fini:
```

Na końcu ciała `jmp beg` wraca do sprawdzenia warunku; gdy warunek przestanie być spełniony, `jne fini` wyskakuje z pętli.

## 3.7. Pętle w asemblerze

### Pętla z licznikiem — „ile razy?”

Najczęstsza postać w zadaniach: ciało, zmiana licznika, `cmp`, skok **wstecz** do etykiety (jak `do { … } while (…)` w C — ciało wykona się co najmniej raz):

```asm
     mov ax, 0
     mov cx, 4
pet: add ax, cx      ; ax += cx
     dec cx          ; cx--
     cmp cx, 0
     jg  pet         ; while (cx > 0) -> wróć do pet
```

Przy pętlach wygodniej robić tabelkę **„jeden wiersz = jeden obrót”**, a w ostatniej kolumnie zapisać decyzję skoku:

| obrót | AX po `add` | CX po `dec` | `cmp cx, 0` + `jg` |
|---|---|---|---|
| 1 | 0 + 4 = 4 | 3 | 3 > 0 → skok do `pet` |
| 2 | 4 + 3 = 7 | 2 | 2 > 0 → skok |
| 3 | 7 + 2 = 9 | 1 | 1 > 0 → skok |
| 4 | 9 + 1 = 10 | 0 | 0 > 0? **nie** → koniec |

Ciało wykonało się **4 razy**; AX = 10 = `000A`, CX = `0000`. (Program liczy 4 + 3 + 2 + 1.)

### Przykład z wykładu: NWD (algorytm Euklidesa przez odejmowanie)

```asm
whi: cmp ax, bx
     je  fin        ; while (ax != bx){
     jle els        ;    if (ax > bx){
     sub ax, bx     ;       ax -= bx;
     jmp od         ;    }else{
els: sub bx, ax     ;       bx -= ax; }
 od: jmp whi        ; }
fin: return0        ; ax = gcd(ax, bx)
```

(Na jednym slajdzie jest `jle els`, na innym `jng els` — to ta sama instrukcja.) Śledzimy dla AX = 9, BX = 6:

| obrót | `cmp ax, bx` | decyzja | AX | BX |
|---|---|---|---|---|
| 1 | 9 i 6 | nie równe; 9 <= 6? nie → `sub ax, bx` | **3** | 6 |
| 2 | 3 i 6 | nie równe; 3 <= 6? tak → skok do `els`: `sub bx, ax` | 3 | **3** |
| 3 | 3 i 3 | równe → `je fin` | 3 | 3 |

Wynik: AX = 3 = NWD(9, 6). Program kończy się, gdy AX = BX — i wtedy oba rejestry zawierają NWD (ang. *gcd*, greatest common divisor).

## 3.8. push i pop — przechowanie rejestrów (minimum)

Rejestrów jest mało. Gdy chcemy na chwilę użyć rejestru, a potem przywrócić jego starą wartość, odkładamy ją na **stos** (ang. *stack*).

> **Definicja.**
> - `push r` — połóż **kopię** wartości rejestru `r` na szczycie stosu (sam `r` się nie zmienia).
> - `pop r` — zdejmij wartość ze **szczytu** stosu i wpisz ją do rejestru `r`.
>
> Stos działa jak **stos talerzy**: zdejmujesz zawsze ten, który położyłeś **ostatni** (ang. *LIFO — last in, first out*).

Zapis stosu (jak w uzasadnieniach prowadzącego): `s=[a, b]` — szczyt jest **po prawej** (tu `b`).

**Typowe użycie — ochrona rejestrów:**

```asm
push dx        ; s=[dx]          zapamiętaj DX
push cx        ; s=[dx, cx]      zapamiętaj CX
...            ; tu wolno psuć CX i DX
pop  cx        ; s=[dx]          przywróć CX  (zdejmujemy w ODWROTNEJ kolejności!)
pop  dx        ; s=[]            przywróć DX
```

> **Zapamiętaj.**
> 1. `pop` zdejmuje to, co położono **ostatnie** — dlatego `pop` piszemy w odwrotnej kolejności niż `push`.
> 2. `pop` **nie musi** trafić do tego samego rejestru: `push ax` … `pop cx` to sposób na **skopiowanie** starej wartości AX do CX.
> 3. Para `push r` … `pop r` (z poprawnie „zagnieżdżonymi” innymi push/pop pomiędzy) sprawia, że **na końcu `r` ma taką wartość jak na początku** — w zadaniu możesz ją wtedy pominąć.

> **Przykład: zamiana miejscami.** AX = 1, BX = 2. Po `push ax` / `push bx` / `pop ax` / `pop bx` jest AX = 2, BX = 1 — bo `pop ax` zdjął ostatnio położoną wartość, czyli dawne BX.

Technicznie stos leży w pamięci, a rejestr **SP** wskazuje jego szczyt: `push` rejestru 16-bitowego zmniejsza SP o 2 (2 bajty), `pop` zwiększa SP o 2, a `call` (odkłada adres powrotu) zmniejsza SP o 4 i `ret` zwiększa o 4. Zadania, w których trzeba liczyć wartość SP (oraz instrukcje `call`/`ret`), są w **rozdziale 04**.

## 3.9. Wykonanie symboliczne — „jaka była wartość początkowa?”

Zadania odwrotne: znasz wynik, szukasz danych. Metoda z wykładu to **wykonanie symboliczne** (ang. *symbolic execution*): zamiast liczby wpisujesz do tabeli **niewiadomą x** i liczysz na wyrażeniach.

> **Przykład (wykład 4).** Po wykonaniu poniższego kodu wypisano `ax = 0005` i `dx = 0001`. Jaka była początkowa wartość AX?

```asm
             ; ax==x
add ax, 1    ; ax==x+1
mov bx, 3    ; ax==x+1     && bx==3
mov dx, 0    ; ax==x+1     && bx==3 && dx==0
div bx       ; ax==(x+1)/3 && bx==3 && dx==(x+1)%3
             ;  5==(x+1)/3 && bx==3 &&  1==(x+1)%3
```

(`&&` znaczy „i”, `==` — „równa się”, `/` — dzielenie całkowite, `%` — reszta z dzielenia, jak w C.)

Dzielenie z resztą „odwracamy” wzorem **dzielna = dzielnik · iloraz + reszta**: (x + 1) / 3 = 5 reszta 1, więc x + 1 = 3 · 5 + 1 = 16, czyli **x = 15** (szesnastkowo `000F`).

> **Wskazówka.** Gdy w zadaniu jest mnożenie, wyjdzie Ci równanie (np. kwadratowe). Pamiętaj, że rejestry liczą **modulo 65536** — rozwiązań może być więcej niż w „zwykłej” matematyce. Zawsze przeczytaj ograniczenie z treści (np. „BX < 32000”) i podaj **wszystkie** pasujące wartości. Pełny przykład: zadanie z testu 2025 (3.12).

## 3.10. Maszyna Turinga

### Skąd się wzięła

- 1880 — Emil du Bois-Reymond ogłasza „siedem zagadek świata”; o trzech z nich mówi *ignoramus et ignorabimus* („nie wiemy i nie będziemy wiedzieć”).
- 1900 — David Hilbert odpowiada: „w matematyce nie ma *ignorabimus*”. W 1928 r. stawia **problem decyzyjny** (niem. *Entscheidungsproblem*): znaleźć **algorytm**, który dla danego zbioru aksjomatów i zdania logiki pierwszego rzędu automatycznie rozstrzyga, czy to zdanie z nich wynika.
- 1936 — Alan Turing (praca *On Computable Numbers, with an Application to the Entscheidungsproblem*) pokazuje, że **taki algorytm nie istnieje**. Żeby to udowodnić, musiał najpierw ściśle zdefiniować, czym jest algorytm — i wymyślił w tym celu prostą maszynę.

### Budowa

![Maszyna Turinga: stan, głowica, nieskończona taśma](img/03-turing.png)

> **Definicja.** **Maszyna Turinga** składa się z:
> - **nieskończonej taśmy** podzielonej na komórki; w każdej jest jeden symbol (np. `0`, `1` albo `b` — pusta komórka, ang. *blank*),
> - **głowicy**, która stoi nad jedną komórką: **czyta** jej symbol i może **zapisać** nowy,
> - **stanu** (S0, S1, …) — „pamięci” maszyny,
> - **tablicy przejść** — dla każdej pary (stan, odczytany symbol) podaje trójkę **<w, m, s>**: co **zapisać** (w), gdzie **przesunąć** głowicę (m: L — w lewo, R — w prawo) i jaki będzie **nowy stan** (s).

Jeden krok maszyny: odczytaj symbol pod głowicą → znajdź w tablicy wiersz bieżącego stanu i kolumnę tego symbolu → zapisz w, przesuń głowicę o jedną komórkę zgodnie z m, przejdź do stanu s. Maszyna kończy pracę w stanie, z którego nie ma dalszych przejść (w przykładzie: Even albo Odd).

### Przykład z wykładu: czy liczba binarna jest parzysta?

| stan \ symbol | `0` | `1` | `b` |
|---|---|---|---|
| **S0** | <0, R, S0> | <1, R, S0> | <b, L, S1> |
| **S1** | <0, R, Even> | <1, R, Odd> | – |

Idea: w stanie S0 idziemy w prawo, niczego nie zmieniając (zapisujemy to, co odczytaliśmy), aż do pierwszego `b`. Wtedy cofamy się o jedną komórkę (na ostatnią cyfrę) i przechodzimy do S1. W S1 ostatnia cyfra decyduje: `0` → **Even** (parzysta), `1` → **Odd** (nieparzysta).

Śledzenie dla taśmy `1 0 1 b b …` (głowica na pierwszej komórce, stan S0):

| krok | stan | komórka | odczyt | przejście | nowa komórka | nowy stan |
|---|---|---|---|---|---|---|
| 1 | S0 | 1 | `1` | <1, R, S0> | 2 | S0 |
| 2 | S0 | 2 | `0` | <0, R, S0> | 3 | S0 |
| 3 | S0 | 3 | `1` | <1, R, S0> | 4 | S0 |
| 4 | S0 | 4 | `b` | <b, L, S1> | 3 | S1 |
| 5 | S1 | 3 | `1` | <1, R, Odd> | 4 | **Odd** |

Wynik: **Odd** — 101₂ = 5 jest nieparzyste. Taśma się nie zmieniła.

### Uniwersalna maszyna Turinga

Tablicę przejść też można zapisać jako ciąg symboli i położyć **na taśmie, przed danymi** (oddzielone znacznikiem, na slajdzie Δ): `S0 0 0 R S0 1 1 R S0 … Δ 1 0 1 b`. **Uniwersalna maszyna Turinga** czyta taki „program” z taśmy i wykonuje go na danych. To ten sam pomysł co u von Neumanna: **program przechowywany w pamięci razem z danymi**.

## 3.11. Przepisy krok po kroku

### Przepis A — „Jaka będzie wartość rejestru?” (śledzenie tabelką)

1. **Przeczytaj treść**: jakie są wartości początkowe? Od której etykiety startujemy (`_start:`)? O który rejestr pytają i w jakim zapisie (zwykle hex)?
2. **Wykreśl komentarze** (wszystko po `;`) — nie wykonują się.
3. **Narysuj tabelkę**: kolumna „instrukcja” + kolumna dla każdego używanego rejestru (+ „stos”, jeśli są `push`/`pop`).
4. **Wykonuj po jednej instrukcji** i wpisuj stan *po* niej. Liczby zapisuj dziesiętnie (łatwiej liczyć), ujemne — z minusem. Działa to dla `add`, `sub`, `inc`, `dec`, `neg` i dla AX po `mul`. **Przed `div`, oraz gdy pytają o DX po `mul`, zamień liczbę ujemną −x na 65536 − x** (3.5).
5. Przy `mul` zapisz **obie** połówki: DX i AX. Przy `div` sprawdź, co jest w DX (dzielna = DX·65536 + AX).
6. Przy `cmp` zapisz relację (np. „5 > 3”), przy skoku — decyzję („skok do ok” / „bez skoku”). Przy pętli przejdź na tabelkę „jeden wiersz = jeden obrót”.
7. **Na końcu** weź wynik modulo 65536 (liczba ujemna −x → 65536 − x) i zamień na **hex** (`printReg` wypisuje 4 cyfry, np. `0018`; w odpowiedzi zera z przodu można pominąć: `18`).

### Przepis B — „Jaka była wartość początkowa?” (zadanie odwrotne)

1. Oznacz nieznaną wartość literą **x**.
2. Śledź program jak w przepisie A, ale w komórkach pisz **wyrażenia** z x (`x+1`, `−17x`, `x²`…). Pary `push r` … `pop r` przywracające ten sam rejestr możesz pominąć.
3. Ułóż **równanie** z warunku końcowego (np. AX = 0).
4. Rozwiąż je. Pamiętaj:
   - przy `div`: dzielna = dzielnik · iloraz + reszta (i reszta < dzielnik),
   - przy `mul`/`add`/`sub`: równość zachodzi **modulo 65536** — mogą być dodatkowe rozwiązania,
   - przy pętlach: sprawdź **kilka sąsiednich wartości** — często pasuje cały przedział.
5. Wybierz rozwiązania spełniające ograniczenia z treści (np. „liczba naturalna < 32000”).
6. **Sprawdź** każde rozwiązanie, podstawiając je do programu (przepis A).
7. Podaj **wszystkie** pasujące wartości w żądanym zapisie (hex), oddzielone przecinkami.

### Przepis C — „Ile razy wykona się pętla?”

1. Znajdź etykietę początku pętli i skok, który do niej wraca. Zobacz, co zmienia licznik (np. `dec cx`) i jaki jest warunek (`cmp` + skok).
2. Zrób tabelkę: obrót | wartości rejestrów po ciele | wynik `cmp` | skok tak/nie.
3. Licz obroty, aż skok **nie** nastąpi. Uwaga na kolejność: czy warunek jest sprawdzany **przed** ciałem (wtedy ciało może nie wykonać się ani razu), czy **po** ciele (wykona się co najmniej raz).
4. Uwaga na skoki ze znakiem: licznik, który „przeskoczy” zero (np. 1 − 2 = −1 = `FFFF`), jest **ujemny** i `jg` już nie skoczy.

### Przepis D — liczba ujemna ↔ hex

- **−x → hex**: zamień x na hex (4 cyfry), każdą cyfrę odejmij od F, dodaj 1. (−17: `0011` → `FFEE` → `FFEF`.)
- **hex → liczba**: pierwsza cyfra 0–7 → liczba dodatnia, po prostu zamień. Pierwsza cyfra 8–F → ujemna: zrób to samo co wyżej (odejmij od F, dodaj 1) i dopisz minus. (`FFE2` → `001D` + 1 = `001E` = 30 → −30.)

## 3.12. Zadania z dawnych testów

Poniżej **wszystkie** zadania z asemblera z dawnych testów i egzaminów, poza tymi, w których chodzi głównie o `call`/`ret` i wartość SP (te są w rozdziale 04 — lista na końcu sekcji). Każda odpowiedź zgadza się z oficjalną i została sprawdzona symulatorem.

### Test 2025-12-19, zad. 3 — push, pop, mul: jaka była wartość BX?

> **Treść.** Dana jest następująca sekwencja instrukcji:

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

> Przed jej wykonaniem w rejestrze BX była liczba naturalna mniejsza niż 32000, a po jej wykonaniu w rejestrze AX było zero. **Jaka mogła być początkowa wartość rejestru BX?** Wszystkie możliwe wartości podaj w systemie heksadecymalnym i oddziel je przecinkami. Załóż procesor 8086/80286; bierzemy pod uwagę wyłącznie 16-bitową zawartość rejestru AX; zawartość DX i flagi procesora pomijamy.
>
> **Odpowiedź oficjalna: F, 2.**

**Rozwiązanie.** Oznaczmy początkowe BX = **x**, a początkowe CX i DX — `c` i `d`. Stos zapisujemy `s=[…]` (szczyt po prawej). Wartości AX liczymy modulo 65536.

| instrukcja | AX | CX | stos | komentarz |
|---|---|---|---|---|
| `push dx` | ? | c | [d] | zapamiętaj DX |
| `push cx` | ? | c | [d, c] | zapamiętaj CX |
| `mov ax, -17` | −17 (`FFEF`) | c | [d, c] | |
| `mul bx` | −17x | c | [d, c] | DX:AX = AX·BX; liczy się tylko AX (młodsze 16 bitów) |
| `push ax` | −17x | c | [d, c, −17x] | odłóż −17x |
| `mov ax, bx` | x | c | [d, c, −17x] | |
| `mul bx` | x² | c | [d, c, −17x] | AX = x·x (mod 65536) |
| `pop cx` | x² | **−17x** | [d, c] | zdejmij ostatnie: −17x trafia do **CX** |
| `add ax, cx` | x² − 17x | −17x | [d, c] | |
| `add ax, 30` | **x² − 17x + 30** | −17x | [d, c] | |
| `pop cx` | x² − 17x + 30 | c | [d] | CX przywrócone |
| `pop dx` | x² − 17x + 30 | c | [] | DX przywrócone |

Pierwsze dwa `push` i ostatnie dwa `pop` tylko chronią CX i DX — na AX nie wpływają. Środkowa para `push ax` … `pop cx` przenosi −17x z AX do CX.

**Równanie.** AX = 0, czyli

$$x^2 - 17x + 30 \equiv 0 \pmod{65536}$$

(Zapis „≡ … (mod 65536)” znaczy: lewa strona dzieli się przez 65536 — bo rejestr „gubi” wielokrotności 65536.)

Najpierw zwykłe równanie kwadratowe: Δ = 17² − 4·30 = 289 − 120 = 169, √Δ = 13, więc x = (17 − 13)/2 = **2** lub x = (17 + 13)/2 = **15**. Zatem x² − 17x + 30 = (x − 2)(x − 15).

**Czy są inne rozwiązania modulo 65536?** Potrzebujemy, by iloczyn (x − 2)(x − 15) dzielił się przez 65536 = 2¹⁶. Liczby x − 2 i x − 15 różnią się o 13 (liczbę nieparzystą), więc **jedna z nich jest nieparzysta** — nie ma w niej ani jednego czynnika 2. Wszystkie 16 dwójek musi więc siedzieć w drugiej liczbie: x − 2 = 65536·k albo x − 15 = 65536·k. Dla 0 ≤ x < 32000 zostają tylko x = 2 i x = 15.

**Sprawdzenie na liczbach (x = 15):**

| instrukcja | AX | CX | DX | komentarz |
|---|---|---|---|---|
| `mov ax, -17` | `FFEF` | c | d | |
| `mul bx` | `FF01` | c | `000E` | 65519·15 = 982785 = 0x000EFF01; AX = `FF01` = −255 ✓ |
| `push ax` | `FF01` | c | `000E` | s=[d, c, `FF01`] |
| `mov ax, bx` | `000F` | c | `000E` | |
| `mul bx` | `00E1` | c | `0000` | 15·15 = 225 = 0xE1 |
| `pop cx` | `00E1` | `FF01` | `0000` | |
| `add ax, cx` | `FFE2` | `FF01` | `0000` | 225 − 255 = −30 = `FFE2` |
| `add ax, 30` | **`0000`** | `FF01` | `0000` | −30 + 30 = 0 ✓ |
| `pop cx`, `pop dx` | `0000` | c | d | rejestry przywrócone |

Dla x = 2: −34 + 4 + 30 = 0 ✓.

**Odpowiedź: BX = `F`, `2`** (dziesiętnie 15 i 2). Zgodna z oficjalną. Symulator potwierdza: spośród wszystkich BX od 0 do 31999 AX = 0 wychodzi tylko dla 2 i 15.

### Test 2022-12-15, zad. 2 — NWD z pułapkami (call i komentarze)

> **Treść.** Początkowo AX = 21, BX = 28 (dziesiętnie). Jaki będzie wynik działania poniższej sekwencji instrukcji asemblera?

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

> **Odpowiedź oficjalna:** `ax = 0007`, `bx = 0007`.

**Dwie pułapki:**

1. `; mov ax, 5` i `; mov bx, 5` to **komentarze** — nie wykonują się.
2. `call etykieta` skacze do etykiety (i odkłada na stos adres powrotu, żeby instrukcja `ret` mogła później wrócić — szczegóły w rozdziale 04). W tym programie **nie ma żadnego `ret`**, więc nigdy nie wracamy: każde `call` działa tu po prostu jak `jmp`. Instrukcje `mov ax, 2`, `mov bx, 2`, `mov ax, 3`, `mov bx, 3` **nigdy się nie wykonają**.

Przy okazji: każde `call` zmniejsza SP o 4 (odkłada 4-bajtowy adres powrotu), a skoro nie ma `ret`, nikt go nie zdejmuje. Tu `call` wykona się 5 razy, więc SP zmaleje o 20 = 0x14, np. z `1000` do `0FEC`. Treść pyta jednak tylko o AX i BX.

Bez pułapek to algorytm NWD z wykładu (3.7). Śledzimy:

| krok | instrukcja | AX | BX | co się dzieje |
|---|---|---|---|---|
| 1 | `whi: cmp ax, bx` | 21 | 28 | 21 < 28 |
| 2 | `je fin` | 21 | 28 | nie równe — dalej |
| 3 | `jle els` | 21 | 28 | 21 <= 28 — skok do `els` |
| 4 | `els: sub bx, ax` | 21 | **7** | 28 − 21 |
| 5 | `od: call whi` | 21 | 7 | skok do `whi` |
| 6 | `cmp`, `je`, `jle` | 21 | 7 | 21 > 7 — żaden skok |
| 7 | `sub ax, bx` | **14** | 7 | 21 − 7 |
| 8 | `call od`, potem `od: call whi` | 14 | 7 | dwa skoki, lądujemy w `whi` |
| 9 | `cmp`, `je`, `jle` | 14 | 7 | 14 > 7 — żaden skok |
| 10 | `sub ax, bx` | **7** | 7 | 14 − 7 |
| 11 | `call od`, potem `od: call whi` | 7 | 7 | lądujemy w `whi` |
| 12 | `cmp ax, bx`, `je fin` | 7 | 7 | równe — skok do `fin` |
| 13 | `printReg ax`, `printReg bx` | 7 | 7 | wypisanie |

**Wynik:**

```text
ax = 0007
bx = 0007
```

(7 = NWD(21, 28).) Zgodne z oficjalną odpowiedzią; sprawdzone symulatorem.

### Egzamin poprawkowy 2024-02-19, zad. 3a i 3b — div i reszta z dzielenia

> **Treść 3a.** Uzupełnij poniższą sekwencję instrukcji tak, by była równoważna instrukcji `ax %= 2` języka C (załóż, że wartością AX są tylko liczby naturalne):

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

> **Treść 3b.** Powyższe instrukcje można zastąpić jedną, która robi dokładnie to samo. Napisz ją.
>
> **Odpowiedzi oficjalne:** 3a: `sub dx, dx`; 3b: `and ax, 1`.

**Rozwiązanie 3a.** Rozpisz, po co jest każda linia:

| instrukcja | po co? |
|---|---|
| `push cx`, `push dx` | zapamiętaj CX i DX — sekwencja ma zmienić tylko AX (jak `ax %= 2`) |
| `mov cx, 2` | dzielnik = 2 |
| `sub ___` | **?** |
| `div cx` | AX = (DX:AX) / 2, **DX = (DX:AX) % 2** |
| `mov ax, dx` | AX = reszta |
| `pop dx`, `pop cx` | przywróć DX i CX (odwrotna kolejność) |

`div` dzieli **32-bitową** liczbę DX:AX. My chcemy podzielić samo AX — więc DX musi być **zerem**. Zerowanie przez odejmowanie: `sub dx, dx` (DX = DX − DX = 0). Inne sposoby to `mov dx, 0` i `xor dx, dx`, ale w luce jest już `sub`.

**Odpowiedź 3a: `sub dx, dx`.** Śledzenie dla AX = 7, CX = `1111`, DX = `ABCD` (dowolne „śmieci”):

| instrukcja | AX | CX | DX | stos |
|---|---|---|---|---|
| `push cx` | 7 | `1111` | `ABCD` | [`1111`] |
| `push dx` | 7 | `1111` | `ABCD` | [`1111`, `ABCD`] |
| `mov cx, 2` | 7 | 2 | `ABCD` | [`1111`, `ABCD`] |
| `sub dx, dx` | 7 | 2 | **0** | [`1111`, `ABCD`] |
| `div cx` | **3** | 2 | **1** | [`1111`, `ABCD`] |
| `mov ax, dx` | **1** | 2 | 1 | [`1111`, `ABCD`] |
| `pop dx` | 1 | 2 | `ABCD` | [`1111`] |
| `pop cx` | 1 | `1111` | `ABCD` | [] |

Przy `div cx`: 7 : 2 = 3 reszta 1, więc AX = 3, DX = 1. Na końcu AX = 1 = 7 % 2 ✓, CX i DX wróciły do starych wartości ✓. (Bez zerowania DX dzielna byłaby 0xABCD0007, iloraz nie zmieściłby się w AX i program przerwałby się błędem dzielenia.)

**Rozwiązanie 3b.** Reszta z dzielenia przez 2 to **ostatni (najmłodszy) bit** liczby: liczby parzyste kończą się bitem 0, nieparzyste — bitem 1. Wystarczy wyzerować wszystkie bity AX oprócz ostatniego. Robi to instrukcja **`and`** (iloczyn logiczny bit po bicie, jak bramka AND z rozdziału 02): `and d, s` daje w każdym bicie 1 tylko tam, gdzie **oba** argumenty mają 1.

```text
AX       = 0000 0000 0000 0111   (7)
maska    = 0000 0000 0000 0001   (1)
AX and 1 = 0000 0000 0000 0001   (1 = 7 % 2)
```

**Odpowiedź 3b: `and ax, 1`.** Sprawdzone symulatorem dla wszystkich AX od 0 do 65535 (daje to samo, co sekwencja z 3a). Uogólnienie: `ax %= 8` to to samo co `and ax, 7`, a `ax %= 16` — to samo co `and ax, 15` (dzielnik musi być potęgą dwójki).

### Egzamin poprawkowy 2024-02-19, zad. 5 — zmiana znaku liczby IEEE 754 (xor)

> **Treść.** Para rejestrów DX:AX zawiera liczbę rzeczywistą reprezentowaną zgodnie ze standardem IEEE 754 (wykładnik jest w rejestrze DX). Poniższa sekwencja ma zmienić znak liczby na przeciwny (np. −4.0 → 4.0):

```asm
   mov  bx, dx
   and  dx, 0x7FFF
   ???  bx, ******
   or   dx, bx
```

> Jaką nazwę instrukcji wstawić w miejsce `???` i jaki operand w miejsce `******`?
>
> **Odpowiedź oficjalna:** `xor` i `0x8000` (czyli `xor bx, 0x8000`).

**Co trzeba wiedzieć.** Liczba typu `float` zajmuje 32 bity (szczegóły w rozdziale 08). **Najstarszy bit to znak**: 0 — plus, 1 — minus. W parze DX:AX najstarszy bit całej liczby to najstarszy bit DX. Zmiana znaku = **odwrócenie tego jednego bitu**, reszta bez zmian.

Instrukcje bitowe działają na każdej parze bitów osobno:

| a | b | `a and b` | `a or b` | `a xor b` |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 0 |

- `and` z maską zeruje bity tam, gdzie maska ma 0: `and dx, 0x7FFF` zeruje najstarszy bit (7FFF = 0111 1111 1111 1111), resztę zostawia.
- `or` ustawia na 1 bity, które są równe 1 w drugim argumencie.
- `xor` z maską **odwraca** bity tam, gdzie maska ma 1, a pozostałe zostawia (bo x xor 1 = not x, x xor 0 = x). Maska `0x8000` = 1000 0000 0000 0000 odwraca tylko najstarszy bit.

**Rozwiązanie.** Po `and` DX ma wyzerowany bit znaku. Żeby `or dx, bx` wpisało tam **odwrócony** znak, BX musi mieć w najstarszym bicie odwrócony znak, a w pozostałych bitach nic, co zepsułoby DX. `xor bx, 0x8000` odwraca najstarszy bit BX; pozostałe bity BX są kopią bitów DX, więc `or` ich nie zmienia (1 or 1 = 1, 0 or 0 = 0).

Śledzenie dla −4.0 (w IEEE 754: `C080 0000`, czyli DX = `C080`, AX = `0000`):

| instrukcja | DX | BX | komentarz |
|---|---|---|---|
| (start) | `C080` | ? | 1100 0000 1000 0000 — bit znaku = 1 (minus) |
| `mov bx, dx` | `C080` | `C080` | kopia |
| `and dx, 0x7FFF` | `4080` | `C080` | bit znaku w DX wyzerowany |
| `xor bx, 0x8000` | `4080` | `4080` | bit znaku w BX odwrócony: 1 → 0 |
| `or dx, bx` | **`4080`** | `4080` | DX:AX = `4080 0000` = **4.0** ✓ |

Dla +4.0 (DX = `4080`) wyjdzie DX = `C080`, czyli −4.0 ✓. **Odpowiedź: `xor bx, 0x8000`.** Sprawdzone symulatorem dla wszystkich 65536 wartości DX oraz na prawdziwych liczbach `float` (Python, moduł `struct`).

### Egzamin 2024-02-07, zad. 5 — jaka wartość CX? (część asemblerowa)

> **Treść (w skrócie).** Sekwencję instrukcji z zad. 2 tego egzaminu przetworzono programem w AWK. AWK w tym roku nie obowiązuje, więc podaję gotowy efekt: usunięto wiersze z `call`, a w wierszach z co najmniej trzema polami, których ostatnie pole zawiera jakiś znak niebędący cyfrą (warunek `$NF ~ /[^0-9]/`), ostatnie pole zamieniono na `cx`. Wykonanie zaczyna się od `_start:`, więc liczy się tylko ta część:

```asm
_start:
   mov  dx, 2
   mov  ax, cx
   mul  dx
   add  ax, cx
   printReg ax
   return0
```

> Jaka powinna być początkowa wartość rejestru CX, aby końcowa wartość AX była równa `000C`, czyli 12 dziesiętnie?
>
> **Odpowiedź oficjalna:** CX = `0004`.

**Rozwiązanie (wykonanie symboliczne, początkowe CX = p):**

| instrukcja | AX | CX | DX |
|---|---|---|---|
| `mov dx, 2` | ? | p | 2 |
| `mov ax, cx` | p | p | 2 |
| `mul dx` | 2p | p | 0 (dla małych p) |
| `add ax, cx` | **3p** | p | 0 |

3p = 12, więc p = 4. Innych rozwiązań nie ma (symulator sprawdził wszystkie CX od 0 do `FFFF` — tylko 4). **Odpowiedź: CX = `0004`.**

Zadanie 2 z tego egzaminu (`call`, `ret`, `pop` i SP; odpowiedź `AX = 000E`) — w rozdziale 04.

### Test 2024-12-19, zad. 3 — filtr wierszy + proste śledzenie

> **Treść.** Oto kod z zad. 2 tego testu (samo zad. 2 dotyczy `call` i SP — jest w rozdziale 04, odpowiedź `AX = 0018`):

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

> Program w Pythonie wypisuje tylko te wiersze, dla których `re.search("[a-z]+[,]", line)` coś znajduje. Na jego wejście podano powyższy kod i otrzymano nowy ciąg instrukcji. Jaka będzie heksadecymalna wartość AX po wykonaniu **nowego** ciągu?
>
> **Odpowiedź oficjalna:** AX = `0008`.

**Rozwiązanie.** Wzorzec `[a-z]+[,]` oznacza: co najmniej jedna mała litera, **a zaraz po niej przecinek** (wyrażenia regularne — rozdział 09). Przecinek po nazwie rejestru mają tylko instrukcje z dwoma argumentami, np. `dx,`. Zostają:

```asm
   mov  dx, 8
   mov  bx, 4
   mov  ax, SP
e: sub ax, SP
   add ax, dx
```

(Odpadły `push ax`, `call e`, `mul bx` — nie mają przecinka.)

| instrukcja | AX | DX | komentarz |
|---|---|---|---|
| `mov dx, 8` | ? | 8 | |
| `mov bx, 4` | ? | 8 | |
| `mov ax, SP` | SP | 8 | AX = bieżąca wartość SP (nieważne jaka) |
| `e: sub ax, SP` | **0** | 8 | nie ma już `push`/`call`, więc SP się nie zmieniło: SP − SP = 0 |
| `add ax, dx` | **8** | 8 | |

**Odpowiedź: AX = `0008`.** Zgodne z oficjalną; sprawdzone (filtr w Pythonie + symulator).

### Zadania z call/ret i SP — w rozdziale 04

Te zadania z asemblera dotyczą głównie stosu, `call`/`ret` i wartości SP, więc są rozwiązane w rozdziale 04:

- Test 2023-12-21 (grupy A i B), zad. 2 — wartość SI po rekurencyjnych `call f` (A: `SI = 0018`, B: `SI = 0010`),
- Egzamin 2024-02-07, zad. 2 — `call`, `ret`, `pop` i SP (`AX = 000E`),
- Test 2024-12-19, zad. 2 — `push`, `call`, `sub ax, SP` (`AX = 0018`).

## 3.13. Typowe błędy i pułapki

1. **Kolejność argumentów**: `mov bx, ax` to `bx = ax` (cel jest pierwszy), nie odwrotnie.
2. **Komentarze**: wszystko po `;` nie istnieje. W teście z 2022 r. za średnikiem stało `mov ax, 5` — kusiło, żeby to wykonać.
3. **Wynik szesnastkowo, nie dziesiętnie**: `printReg` wypisuje zawsze 4 cyfry (`0018`), a w odpowiedzi zera z przodu można pominąć (oficjalnie „F, 2”). Błędem jest podanie wartości dziesiętnej: 24 zamiast `18` (`0018`). Sprawdź, czy treść nie prosi o zapis dziesiętny.
4. **`mul` nadpisuje DX** — nawet mnożenie małych liczb ustawia DX (na 0). Jeśli trzymałeś coś w DX, przepadło.
5. **`div` dzieli całą parę DX:AX, a nie samo AX** — zawsze sprawdź, co jest w DX. Zwykle program zeruje DX przed `div` (`mov dx, 0` lub `sub dx, dx`); jeśli tego nie robi, dzielna to DX·65536 + AX (np. cały iloczyn po `mul`), a za duży iloraz kończy program błędem.
6. **`mul`/`div` mają jeden argument** i zawsze używają AX (i DX). `mul bx` to AX·BX, a nie BX·BX.
7. **Przepełnienie**: wyniki liczymy modulo 65536. `FFFF` + 1 = `0000`, 0 − 1 = `FFFF`.
8. **Liczby ujemne**: `mov ax, -17` wpisuje `FFEF`. Dla `jg`/`jl` to −17, ale dla `mul`/`div` to 65519 — dlatego przed `div` (i dla DX po `mul`) zamieniaj −x na 65536 − x.
9. **Skoki ze znakiem**: `jg`, `jl`, `jng`, `jnl` traktują `8000`–`FFFF` jako ujemne. Licznik, który zszedł poniżej zera (`FFFF` = −1), nie jest „> 0”.
10. **`pop` w odwrotnej kolejności**: `push dx`, `push cx` → `pop cx`, `pop dx`. `pop` zdejmuje to, co położono **ostatnie** — nawet jeśli wpisuje to do innego rejestru (`push ax` … `pop cx` = kopiowanie).
11. **`cmp` niczego nie zmienia** w rejestrach — ustawia tylko flagi.
12. **Skok z warunkiem odwrotnym**: `if (a > b)` tłumaczy się na `cmp a, b` + `jng` (omijamy ciało, gdy warunek NIE zachodzi).
13. **`call` bez `ret`** działa jak zwykły skok — instrukcje „po `call`” się nie wykonają (a SP i tak maleje o 4 przy każdym `call`).
14. **EAX a AX**: `mov eax, 3` zmienia też AX (AX to połowa EAX).
15. **Zadanie odwrotne — wszystkie rozwiązania**: modulo 65536 rozwiązań bywa więcej; sprawdź ograniczenie z treści i podaj wszystkie (oddzielone przecinkami, w hex).
16. **Pętla „do-while”**: jeśli `cmp` stoi na końcu pętli, ciało wykona się co najmniej raz.

## 3.14. Ściąga

| instrukcja | znaczenie (C) | uwagi |
|---|---|---|
| `mov d, s` | `d = s;` | cel pierwszy |
| `add d, s` | `d = d + s;` | modulo 65536 |
| `sub d, s` | `d = d - s;` | 0 − 1 = `FFFF` |
| `inc d` / `dec d` | `d++;` / `d--;` | |
| `neg c` | `c = -c;` | |
| `mul z` | `(dx:ax) = ax * z;` | DX = starsza połowa, AX = młodsza; bez znaku |
| `div z` | `ax = (dx:ax) / z; dx = (dx:ax) % z;` | dzieli **całą** parę DX:AX — sprawdź DX; bez znaku |
| `cmp a, b` | oblicz a − b; SF = (a < b), ZF = (a = b) | rejestry bez zmian |
| `je e` / `jne e` | skok, gdy a == b / a != b | ZF / not ZF |
| `jg e` / `jl e` | skok, gdy a > b / a < b | ze znakiem (U2) |
| `jng e` (= `jle`) / `jnl e` (= `jge`) | skok, gdy a <= b / a >= b | ze znakiem (U2) |
| `jmp e` | skok zawsze | = `mov IC, e` |
| `push r` / `pop r` | połóż na stos / zdejmij ze szczytu stosu | LIFO; SP − 2 / SP + 2 (rozdz. 04) |
| `call e` / `ret` | skok do `e` z odłożeniem adresu powrotu / powrót | SP − 4 / SP + 4 (rozdz. 04); `call` bez `ret` = zwykły skok |
| `and d, s` / `or d, s` / `xor d, s` | bitowe AND / OR / XOR | `and ax, 1` = ax % 2; `xor` z maską odwraca bity |
| `printReg r` | wypisz `r = XXXX` (hex) | |

- **Liczby:** 16 bitów = 4 cyfry hex = 0…65535. Ujemne (U2): −x = 65536 − x = `FFFF` − x + 1; `8000`–`FFFF` → ujemne. −1 = `FFFF`, −17 = `FFEF`, −30 = `FFE2`.
- **Potęgi 16:** 16, 256, 4096, 65536. **Para DX:AX** = DX·65536 + AX.
- **Liczenie z minusem:** dobre dla `add`, `sub`, `inc`, `dec`, `neg` i AX po `mul`. Przed `div` i dla DX po `mul`: −x → 65536 − x.
- **Skoki a znak:** `jg`, `jl`, `jng`, `jnl` — ze znakiem; `je`, `jne`, `jmp` — znak bez znaczenia; dla liczb bez znaku są `ja`/`jb` (nie było ich na wykładzie).
- **Odpowiedź:** w hex, nie dziesiętnie; zera z przodu można pominąć (`F` = `000F`).
- **if → skok odwrotny:** `if (c > z)` → `cmp c, z` + `jng`; `if (c == z)` → `jne`; `if (c < z)` → `jnl`; `if (c >= z)` → `jl`; `if (c <= z)` → `jg`; `if (c != z)` → `je`.
- **Cykl rozkazowy:** pobranie → następna instrukcja (licznik rozkazów wskazuje kolejną) → dekodowanie → wykonanie. Program = kody operacji w pamięci (von Neumann).
- **Maszyna Turinga:** taśma + głowica + stan + tablica przejść <co zapisać, gdzie (L/R), nowy stan>.

## 3.15. Trening

Wszystkie odpowiedzi sprawdzono symulatorem 8086 (zadania „jaka była wartość” — przeszukaniem wszystkich wartości z dozwolonego zakresu). Najpierw rozwiąż sam na kartce, potem otwórz rozwiązanie. Jeśli nie podano inaczej, rejestry, o których nic nie mówimy, mają na początku wartość 0, a wynik podajemy szesnastkowo (`printReg` wypisuje 4 cyfry; w odpowiedzi zera z przodu można pominąć).

### Rozgrzewka

**Zadanie 1.** Jaka będzie wartość AX po wykonaniu instrukcji?

```asm
mov ax, 7
mov bx, ax
add ax, ax
add ax, bx
sub ax, 1
```

<details><summary>Rozwiązanie</summary>

| instrukcja | AX | BX |
|---|---|---|
| `mov ax, 7` | 7 | 0 |
| `mov bx, ax` | 7 | 7 |
| `add ax, ax` | 14 | 7 |
| `add ax, bx` | 21 | 7 |
| `sub ax, 1` | 20 | 7 |

20 = 1·16 + 4 → **AX = `0014`**. (Kod liczy 3·AX − 1.)

</details>

**Zadanie 2.** Co wypisze ten fragment?

```asm
mov dx, 300
printReg dx
mov cx, 1000
printReg cx
```

<details><summary>Rozwiązanie</summary>

`printReg` wypisuje wartość szesnastkowo, 4 cyframi.

- 300 : 16 = 18 r. **12 (C)**; 18 : 16 = 1 r. **2**; 1 : 16 = 0 r. **1** → `12C`.
- 1000 : 16 = 62 r. **8**; 62 : 16 = 3 r. **14 (E)**; 3 : 16 = 0 r. **3** → `3E8`.

```text
dx = 012C
cx = 03E8
```

Sprawdzenie: 1·256 + 2·16 + 12 = 300; 3·256 + 14·16 + 8 = 768 + 224 + 8 = 1000 ✓.

</details>

**Zadanie 3.** Jakie będą wartości AX i CX?

```asm
mov ax, 5
sub ax, 8
mov cx, 0
dec cx
```

<details><summary>Rozwiązanie</summary>

| instrukcja | AX | CX | komentarz |
|---|---|---|---|
| `mov ax, 5` | 5 | 0 | |
| `sub ax, 8` | −3 = `FFFD` | 0 | 65536 − 3 = 65533 |
| `mov cx, 0` | `FFFD` | 0 | |
| `dec cx` | `FFFD` | −1 = `FFFF` | licznik „przekręca się” w dół |

**AX = `FFFD`, CX = `FFFF`.**

</details>

**Zadanie 4.** Jakie będą wartości DX i AX?

```asm
mov ax, 0x100
mov bx, 0x100
mul bx
```

<details><summary>Rozwiązanie</summary>

0x100 = 256. `mul bx`: DX:AX = 256 · 256 = 65536 = 0x0001 0000.

| instrukcja | DX | AX | BX |
|---|---|---|---|
| `mov ax, 0x100` | 0 | `0100` | 0 |
| `mov bx, 0x100` | 0 | `0100` | `0100` |
| `mul bx` | **`0001`** | **`0000`** | `0100` |

**DX = `0001`, AX = `0000`** — sam AX wynosi 0, bo cały wynik „wylał się” do DX.

</details>

**Zadanie 5.** Jakie będą wartości AX i DX?

```asm
mov ax, 100
mov dx, 0
mov bx, 7
div bx
```

<details><summary>Rozwiązanie</summary>

Dzielna DX:AX = 0·65536 + 100 = 100. 100 : 7 = 14 reszta 2 (bo 7·14 = 98).

| instrukcja | AX | BX | DX |
|---|---|---|---|
| `mov ax, 100` | 100 | 0 | 0 |
| `mov dx, 0` | 100 | 0 | 0 |
| `mov bx, 7` | 100 | 7 | 0 |
| `div bx` | **14** | 7 | **2** |

**AX = `000E`** (iloraz), **DX = `0002`** (reszta).

</details>

**Zadanie 6.** (a) Jaka będzie wartość CX? (b) A jaka, jeśli w pierwszej linii zamiast 5 będzie 12?

```asm
         mov ax, 5
         mov bx, 9
         cmp ax, bx
         jg  wieksze
         mov cx, 1
         jmp koniec
wieksze: mov cx, 2
koniec:  printReg cx
```

<details><summary>Rozwiązanie</summary>

(a) `cmp ax, bx` porównuje 5 i 9: 5 > 9? **nie** → `jg` nie skacze. Wykonuje się `mov cx, 1`, a potem `jmp koniec` przeskakuje `mov cx, 2`. **CX = `0001`.**

(b) 12 > 9? **tak** → `jg wieksze` skacze; `mov cx, 1` i `jmp koniec` są pominięte, wykonuje się `mov cx, 2`. **CX = `0002`.**

To jest tłumaczenie `if (ax > bx) cx = 2; else cx = 1;`.

</details>

**Zadanie 7.** Jakie będą wartości AX i BX?

```asm
mov ax, 1
mov bx, 2
push ax
push bx
pop ax
pop bx
```

<details><summary>Rozwiązanie</summary>

| instrukcja | AX | BX | stos (szczyt po prawej) |
|---|---|---|---|
| `mov ax, 1` | 1 | 0 | [] |
| `mov bx, 2` | 1 | 2 | [] |
| `push ax` | 1 | 2 | [1] |
| `push bx` | 1 | 2 | [1, 2] |
| `pop ax` | **2** | 2 | [1] |
| `pop bx` | 2 | **1** | [] |

**AX = `0002`, BX = `0001`** — rejestry zamieniły się wartościami (stos: ostatni włożony, pierwszy wyjęty).

</details>

**Zadanie 8.** Procesor z wykładu (tabela kodów operacji 0–4 z 3.1) ma w pamięci od adresu 10 liczby:

```text
adres:  10 11 12  13 14 15  16 17 18  19 20 21
treść:   4  0  5   4  1  3   0  0  1   3  0  2
```

Licznik rozkazów = 10, R0 = R1 = 0. (a) Jaka będzie wartość licznika rozkazów tuż po pobraniu pierwszej instrukcji (po kroku „następna instrukcja”)? (b) Jakie będą wartości R0 i R1 po wykonaniu wszystkich czterech instrukcji?

<details><summary>Rozwiązanie</summary>

Każda instrukcja zajmuje 3 komórki (kod operacji, argument 1, argument 2).

(a) Pobrana jest instrukcja z adresów 10–12, więc licznik rozkazów przesuwa się na **13**.

(b)

| adres | kod | znaczenie | R0 | R1 | licznik rozkazów po pobraniu |
|---|---|---|---|---|---|
| 10 | `4 0 5` | R0 ← 5 | 5 | 0 | 13 |
| 13 | `4 1 3` | R1 ← 3 | 5 | 3 | 16 |
| 16 | `0 0 1` | R0 ← R0 + R1 | 8 | 3 | 19 |
| 19 | `3 0 2` | R0 ← R0 − 2 | 6 | 3 | 22 |

**R0 = 6, R1 = 3.**

</details>

### Poziom testu

**Zadanie 9.** Jaka będzie wartość AX? Ile razy wykona się instrukcja `add ax, cx`?

```asm
     mov ax, 0
     mov cx, 5
pet: add ax, cx
     dec cx
     cmp cx, 0
     jg  pet
```

<details><summary>Rozwiązanie</summary>

| obrót | AX po `add` | CX po `dec` | `cmp cx, 0` + `jg` |
|---|---|---|---|
| 1 | 5 | 4 | 4 > 0 → skok |
| 2 | 9 | 3 | 3 > 0 → skok |
| 3 | 12 | 2 | 2 > 0 → skok |
| 4 | 14 | 1 | 1 > 0 → skok |
| 5 | 15 | 0 | 0 > 0? nie → koniec |

`add` wykonało się **5 razy**; **AX = 15 = `000F`** (5 + 4 + 3 + 2 + 1).

</details>

**Zadanie 10.** Co wypisze program?

```asm
     mov ax, 1
     mov cx, 0
pet: add ax, ax
     inc cx
     cmp ax, 1000
     jl  pet
     printReg ax
     printReg cx
```

<details><summary>Rozwiązanie</summary>

`add ax, ax` podwaja AX, `inc cx` liczy obroty. Pętla trwa, dopóki AX < 1000.

| obrót | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| AX | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
| AX < 1000? | tak | tak | tak | tak | tak | tak | tak | tak | tak | **nie** |

Po 10. obrocie AX = 1024 = 4·256 = 0x400, CX = 10.

```text
ax = 0400
cx = 000A
```

</details>

**Zadanie 11.** Program NWD z wykładu (3.7) uruchomiono dla AX = 36, BX = 60. Jaka będzie końcowa wartość AX? Ile razy wykona się instrukcja `cmp ax, bx`?

<details><summary>Rozwiązanie</summary>

| obrót | `cmp ax, bx` | decyzja | AX | BX |
|---|---|---|---|---|
| 1 | 36 i 60 | 36 <= 60 → `els`: BX = 60 − 36 | 36 | 24 |
| 2 | 36 i 24 | 36 > 24 → AX = 36 − 24 | 12 | 24 |
| 3 | 12 i 24 | 12 <= 24 → `els`: BX = 24 − 12 | 12 | 12 |
| 4 | 12 i 12 | równe → `je fin` | 12 | 12 |

**AX = 12 = `000C`** (= NWD(36, 60)). `cmp` wykonało się **4 razy** (odejmowań było 3).

</details>

**Zadanie 12.** Jakie będą wartości DX i AX (a) po pierwszym fragmencie, (b) po drugim?

```asm
; (a)
mov ax, 1000
mov bx, 1000
mul bx
; (b)
mov ax, -1
mov bx, -1
mul bx
```

<details><summary>Rozwiązanie</summary>

(a) 1000 · 1000 = 1 000 000. Dzielimy przez 65536: 1 000 000 = 15 · 65536 + 16960, a 16960 = 4·4096 + 2·256 + 4·16 + 0 = 0x4240. Zatem DX:AX = 0x000F4240: **DX = `000F`, AX = `4240`**.

(b) `mov ax, -1` wpisuje `FFFF`. `mul` liczy **bez znaku**: 65535 · 65535 = (65536 − 1)² = 65536·65534 + 1. Starsza część to 65534 = `FFFE`, młodsza to 1: **DX = `FFFE`, AX = `0001`**. AX zgadza się z (−1)·(−1) = 1, ale DX — nie (pułapka: `mul` nie zna liczb ujemnych).

</details>

**Zadanie 13.** Jakie będą wartości AX i DX?

```asm
mov ax, 17
mov dx, 1
mov bx, 4
div bx
```

<details><summary>Rozwiązanie</summary>

Pułapka: DX nie jest zerem! Dzielna to DX:AX = 1·65536 + 17 = 65553.
65553 : 4 = 16388 reszta 1 (4·16388 = 65552). 16388 = 4·4096 + 0·256 + 0·16 + 4 = 0x4004.

**AX = `4004`, DX = `0001`.** (Gdyby DX było 0, wyszłoby AX = 4, DX = 1.)

</details>

**Zadanie 14.** Po wykonaniu poniższych instrukcji wypisano `ax = 0007` i `dx = 0002`. Jaka była początkowa wartość AX?

```asm
add ax, 3
mov bx, 5
mov dx, 0
div bx
printReg ax
printReg dx
```

<details><summary>Rozwiązanie</summary>

Wykonanie symboliczne, początkowe AX = x:

| instrukcja | AX | BX | DX |
|---|---|---|---|
| `add ax, 3` | x + 3 | | |
| `mov bx, 5` | x + 3 | 5 | |
| `mov dx, 0` | x + 3 | 5 | 0 |
| `div bx` | (x + 3) / 5 | 5 | (x + 3) % 5 |

(x + 3) / 5 = 7 reszta 2, więc x + 3 = 5·7 + 2 = 37, czyli x = 34 = 2·16 + 2. **AX = `0022`** (jedyne rozwiązanie wśród 0…`FFFF`).

</details>

**Zadanie 15.** Po wykonaniu instrukcji wypisano `cx = 0005`. Jaka mogła być początkowa wartość AX, jeśli była to liczba z przedziału 1…100? Podaj wszystkie możliwości szesnastkowo.

```asm
     mov cx, 0
pet: add cx, 1
     sub ax, 3
     cmp ax, 0
     jg  pet
     printReg cx
```

<details><summary>Rozwiązanie</summary>

CX liczy obroty. Po k obrotach AX = x − 3k; pętla kręci się, dopóki AX > 0. CX = 5 znaczy: po 4 obrotach AX było jeszcze > 0, a po 5 — już ≤ 0:

- x − 12 > 0 → x > 12,
- x − 15 ≤ 0 → x ≤ 15.

Czyli x ∈ {13, 14, 15}. Sprawdzenie dla x = 13: AX = 10, 7, 4, 1, −2 → 5 obrotów ✓. Dla x = 12: 9, 6, 3, 0 → stop po 4 obrotach ✗. Dla x = 16: 13, 10, 7, 4, 1, −2 → 6 obrotów ✗.

**AX = `D`, `E`, `F`** (13, 14, 15).

</details>

**Zadanie 16.** Po wykonaniu instrukcji AX = `0005`. Jaka mogła być początkowa wartość AX, jeśli była mniejsza niż 100? Podaj wszystkie możliwości szesnastkowo.

```asm
mov bx, 7
mov dx, 0
div bx
add ax, dx
```

<details><summary>Rozwiązanie</summary>

Niech x = 7q + r (q — iloraz, r — reszta, 0 ≤ r ≤ 6). Po `div` AX = q, DX = r; po `add` AX = q + r = 5.

| q | r = 5 − q | x = 7q + r | hex |
|---|---|---|---|
| 0 | 5 | 5 | `5` |
| 1 | 4 | 11 | `B` |
| 2 | 3 | 17 | `11` |
| 3 | 2 | 23 | `17` |
| 4 | 1 | 29 | `1D` |
| 5 | 0 | 35 | `23` |

(q ≥ 6 dałoby r < 0 — niemożliwe.) **AX = `5`, `B`, `11`, `17`, `1D`, `23`.** Pułapka: łatwo podać tylko jedno rozwiązanie albo zapomnieć zamienić na hex.

</details>

**Zadanie 17.** Co wypisze program? Jaką operację w C on wykonuje?

```asm
     mov ax, 100
     mov cx, 0
pet: cmp ax, 7
     jl  kon
     sub ax, 7
     inc cx
     jmp pet
kon: printReg cx
     printReg ax
```

<details><summary>Rozwiązanie</summary>

To pętla `while (ax >= 7) { ax -= 7; cx++; }` — warunek jest sprawdzany **przed** ciałem (`jl kon` wyskakuje, gdy AX < 7). Odejmujemy 7 tyle razy, ile się da: 100 = 14·7 + 2.

| obrót | 1 | 2 | 3 | … | 13 | 14 | (sprawdzenie) |
|---|---|---|---|---|---|---|---|
| AX po `sub` | 93 | 86 | 79 | … | 9 | 2 | 2 < 7 → `kon` |
| CX | 1 | 2 | 3 | … | 13 | 14 | |

```text
cx = 000E
ax = 0002
```

Program liczy iloraz (CX = 100 / 7 = 14) i resztę (AX = 100 % 7 = 2) — dzielenie przez odejmowanie.

</details>

**Zadanie 18.** Jakie będą wartości AX, BX, CX?

```asm
mov ax, 1
mov bx, 2
mov cx, 3
push ax
push bx
push cx
pop ax
pop cx
pop bx
```

<details><summary>Rozwiązanie</summary>

| instrukcja | AX | BX | CX | stos |
|---|---|---|---|---|
| po trzech `mov` | 1 | 2 | 3 | [] |
| `push ax` | 1 | 2 | 3 | [1] |
| `push bx` | 1 | 2 | 3 | [1, 2] |
| `push cx` | 1 | 2 | 3 | [1, 2, 3] |
| `pop ax` | **3** | 2 | 3 | [1, 2] |
| `pop cx` | 3 | 2 | **2** | [1] |
| `pop bx` | 3 | **1** | 2 | [] |

**AX = `0003`, BX = `0001`, CX = `0002`.**

</details>

**Zadanie 19.** (Bliźniacze do testu 2025.) Przed wykonaniem poniższych instrukcji w BX była liczba naturalna mniejsza niż 30000, a po ich wykonaniu AX = 0. Jaka mogła być początkowa wartość BX? Podaj wszystkie możliwości szesnastkowo.

```asm
push dx
push cx
mov  ax, -9
mul  bx
push ax
mov  ax, bx
mul  bx
pop  cx
add  ax, cx
add  ax, 20
pop  cx
pop  dx
```

<details><summary>Rozwiązanie</summary>

Jak w teście 2025 (BX = x): po `mov ax, -9` / `mul bx` AX = −9x; `push ax` odkłada −9x; `mov ax, bx` / `mul bx` daje AX = x²; `pop cx` wpisuje −9x do CX; `add ax, cx` → x² − 9x; `add ax, 20` → **x² − 9x + 20**. Zewnętrzne `push`/`pop` tylko chronią CX i DX.

Równanie: x² − 9x + 20 = (x − 4)(x − 5) ≡ 0 (mod 65536). Liczby x − 4 i x − 5 to dwie kolejne liczby całkowite, więc jedna z nich jest nieparzysta; druga musi dzielić się przez 65536. Dla 0 ≤ x < 30000: x = 4 lub x = 5.

Sprawdzenie dla x = 5: −45 + 25 + 20 = 0 ✓ (w rejestrach: AX po pierwszym `mul` = `FFD3`, po drugim `0019`, suma `FFEC` = −20, + 20 = `0000`).

**BX = `4`, `5`.**

</details>

**Zadanie 20.** Jakie będą wartości AX i CX? Ile razy wykona się pętla?

```asm
     mov cx, 9
     mov ax, 0
pet: add ax, 3
     sub cx, 2
     cmp cx, 0
     jg  pet
```

<details><summary>Rozwiązanie</summary>

| obrót | AX | CX po `sub` | `cmp cx, 0` + `jg` |
|---|---|---|---|
| 1 | 3 | 7 | 7 > 0 → skok |
| 2 | 6 | 5 | skok |
| 3 | 9 | 3 | skok |
| 4 | 12 | 1 | skok |
| 5 | 15 | −1 = `FFFF` | −1 > 0? **nie** → koniec |

Pętla wykona się **5 razy**; **AX = `000F`, CX = `FFFF`**. Pułapka: `FFFF` dla `jg` to −1, a nie 65535 — dlatego pętla się kończy. (Gdyby zamiast `jg` było `jne`, pętla kręciłaby się w nieskończoność: CX byłoby zawsze nieparzyste — 1, `FFFF`, `FFFD`, … — i nigdy nie trafiłoby w 0.)

</details>

**Zadanie 21.** Co wypisze program?

```asm
     mov ax, 1234
     mov bx, 10
     mov cx, 0
pet: mov dx, 0
     div bx
     add cx, dx
     cmp ax, 0
     jne pet
     printReg cx
```

<details><summary>Rozwiązanie</summary>

Każde `div bx` (z DX = 0) dzieli AX przez 10: iloraz w AX, reszta (ostatnia cyfra) w DX. CX sumuje cyfry.

| obrót | AX przed | AX po `div` | DX (cyfra) | CX |
|---|---|---|---|---|
| 1 | 1234 | 123 | 4 | 4 |
| 2 | 123 | 12 | 3 | 7 |
| 3 | 12 | 1 | 2 | 9 |
| 4 | 1 | 0 | 1 | 10 |

Po 4. obrocie AX = 0 → `jne` nie skacze. Wypisze `cx = 000A` (suma cyfr 1 + 2 + 3 + 4 = 10).

</details>

**Zadanie 22.** Początkowo BX = 5, CX = `FFFE`, DX = 3 (szesnastkowo). Jaka będzie wartość AX?

```asm
    mov ax, bx
    cmp ax, cx
    jnl d1
    mov ax, cx
d1: cmp ax, dx
    jnl d2
    mov ax, dx
d2: printReg ax
```

<details><summary>Rozwiązanie</summary>

Program liczy maksimum z BX, CX, DX: `if (ax < cx) ax = cx; if (ax < dx) ax = dx;`. Skoki `jnl` porównują **ze znakiem**: CX = `FFFE` to −2.

| instrukcja | AX | porównanie | decyzja |
|---|---|---|---|
| `mov ax, bx` | 5 | | |
| `cmp ax, cx` / `jnl d1` | 5 | 5 i −2: 5 >= −2 | skok do `d1` (bez `mov ax, cx`) |
| `cmp ax, dx` / `jnl d2` | 5 | 5 i 3: 5 >= 3 | skok do `d2` |

**AX = `0005`.** Pułapka: kto potraktuje `FFFE` jako 65534, odpowie błędnie `FFFE`.

</details>

**Zadanie 23.** Jaka będzie wartość AX? Ile razy wykona się instrukcja `dec dx`?

```asm
     mov ax, 0
     mov cx, 3
zew: mov dx, 4
wew: inc ax
     dec dx
     cmp dx, 0
     jg  wew
     dec cx
     cmp cx, 0
     jg  zew
```

<details><summary>Rozwiązanie</summary>

Dwie pętle: zewnętrzna (CX = 3, 2, 1) i wewnętrzna (DX = 4, 3, 2, 1 — za każdym razem od nowa, bo `mov dx, 4` jest wewnątrz pętli zewnętrznej).

| obrót zewnętrzny | CX na początku | obroty wewnętrzne | AX po nich |
|---|---|---|---|
| 1 | 3 | 4 | 4 |
| 2 | 2 | 4 | 8 |
| 3 | 1 | 4 | 12 |

Po 3. obrocie CX = 0 → koniec. **AX = 12 = `000C`**; `dec dx` wykonało się 3 · 4 = **12 razy**.

</details>

**Zadanie 24.** (Pułapki jak w teście z 2022 r.) Co wypisze program? Jaka będzie na końcu wartość SP, jeśli na początku SP = `1000`?

```asm
     mov ax, 7
     mov cx, 0
pet: neg ax          ; ax = -ax
     inc cx ; inc cx
     cmp ax, 0
     jng pet
     call kon
     mov ax, 1
     mov cx, 1
kon: printReg ax
     printReg cx
     return0
```

<details><summary>Rozwiązanie</summary>

Najpierw pułapki: (1) w wierszu `inc cx ; inc cx` drugie `inc cx` stoi za średnikiem, więc to komentarz — wykonuje się tylko jedno `inc cx`; (2) `call kon` nie ma żadnego `ret`, więc działa jak zwykły skok — `mov ax, 1` i `mov cx, 1` nigdy się nie wykonają. Do tego `neg` zmienia znak, a `jng` porównuje liczby **ze znakiem**.

| instrukcja | AX | CX | co się dzieje |
|---|---|---|---|
| `mov ax, 7` | 7 | 0 | |
| `mov cx, 0` | 7 | 0 | |
| `pet: neg ax` | **−7** (`FFF9`) | 0 | zmiana znaku |
| `inc cx` | −7 | **1** | reszta wiersza to komentarz |
| `cmp ax, 0` | −7 | 1 | −7 < 0 (ze znakiem!) |
| `jng pet` | −7 | 1 | czy −7 <= 0? **tak** → skok do `pet` |
| `pet: neg ax` | **7** | 1 | −(−7) = 7 |
| `inc cx` | 7 | **2** | |
| `cmp ax, 0` | 7 | 2 | 7 > 0 |
| `jng pet` | 7 | 2 | czy 7 <= 0? nie → dalej |
| `call kon` | 7 | 2 | skok do `kon`; SP = `1000` − 4 = `0FFC` |
| `kon: printReg ax`, `printReg cx` | 7 | 2 | wypisanie |

```text
ax = 0007
cx = 0002
```

**SP = `0FFC`**: `call` odłożył 4-bajtowy adres powrotu, a bez `ret` nikt go nie zdjął. Typowe błędne odpowiedzi: CX = `0004` (wykonanie komentarza), AX = `0001` i CX = `0001` (wykonanie instrukcji pod `call`), brak skoku przy `FFF9` (potraktowanie `FFF9` jak dużej liczby dodatniej — a `jng` widzi w nim −7).

</details>

### Trudniejsze

**Zadanie 25.** Przed wykonaniem instrukcji w BX była liczba naturalna mniejsza niż 40000, a po ich wykonaniu AX = 0. Jaka mogła być początkowa wartość BX? Podaj **wszystkie** możliwości szesnastkowo.

```asm
push dx
push cx
mov  ax, -10
mul  bx
push ax
mov  ax, bx
mul  bx
pop  cx
add  ax, cx
add  ax, 16
pop  cx
pop  dx
```

<details><summary>Rozwiązanie</summary>

Jak w teście 2025: AX = x² − 10x + 16 = (x − 2)(x − 8) (mod 65536), gdzie x = BX.

Teraz x − 2 i x − 8 różnią się o 6 — liczbę **parzystą**, więc poprzedni argument („jedna jest nieparzysta”) nie działa!

- Jeśli x jest nieparzyste, obie liczby są nieparzyste — iloczyn nieparzysty, nie dzieli się przez 65536.
- Jeśli x jest parzyste, obie są parzyste. Gdyby obie dzieliły się przez 4, ich różnica 6 też dzieliłaby się przez 4 — a nie dzieli. Więc jedna z nich ma **dokładnie jedną** dwójkę, a druga musi mieć co najmniej 15 dwójek, czyli dzielić się przez 2¹⁵ = 32768.

Przypadki (0 ≤ x < 40000):

- x − 8 dzieli się przez 32768: x = 8 lub x = 32776 (wtedy x − 2 = 6 lub 32774 — po jednej dwójce ✓),
- x − 2 dzieli się przez 32768: x = 2 lub x = 32770 (wtedy x − 8 = −6 lub 32762 — po jednej dwójce ✓).

Sprawdzenie dla x = 32776 = `8008`: x² = (32768 + 8)² = 32768² + 2·32768·8 + 64; dwa pierwsze składniki dzielą się przez 65536, więc AX = 64 = `0040`. −10x = −327680 − 80, a 327680 = 5·65536, więc AX = −80 = `FFB0`. Suma: 64 − 80 + 16 = 0 ✓.

**BX = `2`, `8`, `8002`, `8008`** (dziesiętnie 2, 8, 32770, 32776). Symulator potwierdza dokładnie te cztery.

</details>

**Zadanie 26.** Po wykonaniu instrukcji wypisano `ax = 0006`. Jaka mogła być początkowa wartość AX (dowolna, od `0000` do `FFFF`)? Podaj wszystkie możliwości szesnastkowo.

```asm
mov cx, ax
mul ax
add ax, cx
printReg ax
```

<details><summary>Rozwiązanie</summary>

AX = x² + x (mod 65536) = 6, czyli x² + x − 6 = (x − 2)(x + 3) ≡ 0 (mod 65536). Różnica x + 3 − (x − 2) = 5 jest nieparzysta, więc jeden czynnik jest nieparzysty, a drugi dzieli się przez 65536:

- x − 2 ≡ 0 → x = 2,
- x + 3 ≡ 0 → x = 65536 − 3 = 65533 = `FFFD` (to jest −3).

Sprawdzenie dla `FFFD` (−3): (−3)² + (−3) = 9 − 3 = 6 ✓ (w rejestrach: po `mul ax` AX = `0009`, po `add` `0006`).

**AX = `2`, `FFFD`.**

</details>

**Zadanie 27.** (W stylu egzaminu poprawkowego 2024.) (a) Zapisz w C, co robi ta sekwencja (AX zawiera liczbę naturalną). (b) Zastąp ją **jedną** instrukcją. (c) Jaka będzie wartość AX, jeśli na początku AX = `1234`?

```asm
push cx
push dx
mov  cx, 16
mov  dx, 0
div  cx
mov  ax, dx
pop  dx
pop  cx
```

<details><summary>Rozwiązanie</summary>

(a) DX = 0, więc `div cx` dzieli samo AX przez 16; reszta trafia do DX i potem do AX. CX i DX są przywracane. To jest **`ax %= 16;`**

(b) 16 = 2⁴, więc reszta z dzielenia przez 16 to **4 najmłodsze bity** liczby. Zostawiamy je maską 15 = `000F` = 0000 0000 0000 1111: **`and ax, 15`** (albo `and ax, 0x000F`).

(c) Reszta z dzielenia przez 16 to po prostu **ostatnia cyfra hex**: `1234` % 16 = 4 → **AX = `0004`**. (Dziesiętnie: `1234` = 4660 = 291·16 + 4.)

Symulator potwierdza, że sekwencja i `and ax, 15` dają to samo dla wszystkich 65536 wartości AX.

</details>

**Zadanie 28.** Jakie będą wartości AX i DX? Jaka wartość była w DX tuż po `mul`?

```asm
mov ax, 300
mul ax
mov bx, 10
div bx
```

<details><summary>Rozwiązanie</summary>

| instrukcja | DX | AX | BX | komentarz |
|---|---|---|---|---|
| `mov ax, 300` | 0 | 300 | 0 | |
| `mul ax` | **`0001`** | `5F90` | 0 | 300² = 90000 = 0x00015F90 |
| `mov bx, 10` | `0001` | `5F90` | 10 | |
| `div bx` | **0** | **9000** | 10 | dzielna DX:AX = 90000; 90000 : 10 = 9000 r. 0 |

9000 = 2·4096 + 3·256 + 2·16 + 8 = 0x2328. **AX = `2328`, DX = `0000`**; po `mul` DX = `0001`.

Tu DX ≠ 0 przed `div` jest **dobre**: `mul` zostawił w DX:AX cały iloczyn, a `div` dzieli właśnie tę 32-bitową liczbę.

</details>

**Zadanie 29.** Maszyna Turinga ma tablicę przejść (Kon — stan końcowy):

| stan \ symbol | `0` | `1` | `b` |
|---|---|---|---|
| **S0** | <0, R, S0> | <1, R, S0> | <b, L, S1> |
| **S1** | <1, L, Kon> | <0, L, S1> | <1, L, Kon> |

Na taśmie jest `1 0 1 1 b b …`, głowica stoi na pierwszej komórce, stan S0. Co będzie na taśmie, gdy maszyna dojdzie do stanu Kon? Ile przejść wykona? Co ta maszyna robi?

<details><summary>Rozwiązanie</summary>

| krok | stan | komórka | odczyt | przejście | taśma po kroku |
|---|---|---|---|---|---|
| 1 | S0 | 1 | `1` | <1, R, S0> | 1 0 1 1 |
| 2 | S0 | 2 | `0` | <0, R, S0> | 1 0 1 1 |
| 3 | S0 | 3 | `1` | <1, R, S0> | 1 0 1 1 |
| 4 | S0 | 4 | `1` | <1, R, S0> | 1 0 1 1 |
| 5 | S0 | 5 | `b` | <b, L, S1> | 1 0 1 1 |
| 6 | S1 | 4 | `1` | <0, L, S1> | 1 0 1 **0** |
| 7 | S1 | 3 | `1` | <0, L, S1> | 1 0 **0** 0 |
| 8 | S1 | 2 | `0` | <1, L, Kon> | 1 **1** 0 0 |

Na taśmie: **`1 1 0 0`**, wykonano **8 przejść**. Maszyna **dodaje 1** do liczby binarnej: 1011₂ = 11, 1100₂ = 12. (W S1 idzie od końca w lewo: jedynki zamienia na zera — „przeniesienie” — aż trafi na 0 i zamieni je na 1.)

</details>

**Zadanie 30.** Po wykonaniu instrukcji wypisano `ax = 0024`. Jaka była początkowa wartość CX, jeśli była to liczba naturalna mniejsza niż 1000?

```asm
     mov ax, 0
pet: add ax, cx
     dec cx
     cmp cx, 0
     jg  pet
     printReg ax
```

<details><summary>Rozwiązanie</summary>

Dla CX = n ≥ 1 pętla dodaje n, n − 1, …, 1 (kończy się, gdy CX spadnie do 0), więc AX = 1 + 2 + … + n = n(n + 1)/2. (Dla n = 0 ciało wykona się raz, AX = 0.)

`0024` = 2·16 + 4 = 36. n(n + 1)/2 = 36 → n(n + 1) = 72 = 8 · 9 → **n = 8**.

| n | 6 | 7 | 8 | 9 |
|---|---|---|---|---|
| n(n+1)/2 | 21 | 28 | **36** | 45 |

**CX = `0008`.** (Symulator: wśród CX = 0…999 tylko 8.)

</details>
