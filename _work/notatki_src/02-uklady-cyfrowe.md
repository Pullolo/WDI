# 2. Układy cyfrowe

Komputer w środku nie zna liczb dziesiętnych, liter ani programów — zna tylko **zera i jedynki** płynące przewodami. W tym rozdziale zobaczysz, jak z kilku prostych „klocków” — **bramek logicznych** — zbudować układ, który **dodaje liczby** (sumator), **wybiera jeden z sygnałów** (multiplekser) i **pamięta bity** (przerzutniki, rejestry).

Na teście jest zwykle **jedno zadanie z układów cyfrowych** (ok. 10 pkt). Do tej pory pojawiały się cztery rodzaje:

- **tablica prawdy układu z bramek** — dla każdej kombinacji wejść policz wyjście,
- **bramki Toffoli** — tablica prawdy dla kilku bramek połączonych szeregowo,
- **multiplekser** — co pojawi się na wyjściu albo jakie wejścia ustawić,
- **przerzutniki D i wykres czasowy** — jaka liczba będzie na wyjściach w chwili t (najczęstsze w ostatnich latach!).

Każdy z tych typów rozwiązuje się **mechanicznie**, według przepisu z tego rozdziału: tabelka po bramce albo tabelka po zboczu zegara. Wszystkie odpowiedzi do zadań (z testów i treningowych) sprawdzono małym symulatorem napisanym w Pythonie.

@[video](02-uklady-cyfrowe.mp4)

## 2.1. Bity i liczby binarne

> **Definicja.** **Bit** (ang. *bit*, od *binary digit* — cyfra dwójkowa) to najmniejsza porcja informacji: **0 albo 1**. W układzie elektronicznym 0 to niskie napięcie na przewodzie, a 1 — wysokie. Można też myśleć: 0 = fałsz (F, ang. *false*), 1 = prawda (T, ang. *true*).

### System dwójkowy

W systemie dziesiętnym kolejne cyfry od prawej mają wagi 1, 10, 100, … W systemie **dwójkowym** (binarnym) wagi to **1, 2, 4, 8, 16, …** — każda następna dwa razy większa.

> **Wzór.** Liczba 4-bitowa $b_3 b_2 b_1 b_0$ ma wartość $8 \cdot b_3 + 4 \cdot b_2 + 2 \cdot b_1 + 1 \cdot b_0$.

> **Przykład.** $1011_2 = 8 + 0 + 2 + 1 = 11$. $0110_2 = 4 + 2 = 6$.

Bit z lewej (o największej wadze) to **bit najbardziej znaczący** (ang. *most significant bit*), bit z prawej — **najmniej znaczący**.

### Liczba 3-bitowa z wyjść Y2, Y1, Y0

Na testach pada zdanie: „jaka będzie wartość liczby 3-bitowej utworzonej przez wyjścia Y2, Y1, Y0 (Y2 jest bitem najbardziej znaczącym)”. Wtedy liczba = $4 \cdot Y_2 + 2 \cdot Y_1 + Y_0$. Warto znać tę tabelkę na pamięć:

| Y2 Y1 Y0 | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
|---|---|---|---|---|---|---|---|---|
| **dziesiętnie** | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |

### Zamiana dziesiętna → dwójkowa

Odejmuj od liczby największe wagi, jakie się mieszczą (8, 4, 2, 1). Gdzie odjąłeś — piszesz 1, gdzie nie — 0.

> **Przykład.** 12 → mieści się 8 (zostaje 4), mieści się 4 (zostaje 0), 2 się nie mieści, 1 się nie mieści → $1100_2$. Sprawdzenie: 8 + 4 = 12.

### Dodawanie dwójkowe

Dodajemy „pod kreską” od prawej, jak w szkole, tylko że $1 + 1 = 10_2$ (piszemy 0, **przenosimy 1** do następnej kolumny), a $1 + 1 + 1 = 11_2$ (piszemy 1, przenosimy 1).

> **Przykład (z wykładu).** 7 + 3 = 10:
>
> | | b3 | b2 | b1 | b0 |
> |---|---|---|---|---|
> | przeniesienie | 1 | 1 | 1 | |
> | 7 | 0 | 1 | 1 | 1 |
> | 3 | 0 | 0 | 1 | 1 |
> | **suma** | **1** | **0** | **1** | **0** |
>
> Kolumna b0: 1 + 1 = 10 → piszemy 0, przenosimy 1. Kolumna b1: 1 + 1 + 1 = 11 → 1, przenosimy 1. Kolumna b2: 1 + 0 + 1 = 10 → 0, przenosimy 1. Kolumna b3: 0 + 0 + 1 = 1. Wynik $1010_2 = 10$.

Właśnie to dodawanie za chwilę zbudujemy z bramek (sekcja 2.4).

## 2.2. Bramki logiczne

### Algebra Boole'a

> **Definicja.** **Algebra Boole'a** (George Boole, 1815–1864) to „arytmetyka” na dwóch wartościach {0, 1} z trzema działaniami: **and** (i), **or** (lub), **not** (nie). Na wykładzie zapisuje się je tak:
> - $A \cdot B$ — and (iloczyn logiczny),
> - $A + B$ — or (suma logiczna),
> - $\overline{A}$ — not (negacja, kreska nad literą). W tych notatkach piszemy też ¬A.

Działa to prawie jak zwykłe mnożenie i dodawanie: $0 \cdot 0 = 0$, $0 \cdot 1 = 0$, $1 \cdot 1 = 1$, $0 + 0 = 0$, $0 + 1 = 1$, ale **$1 + 1 = 1$** (to nie jest dodawanie liczb!). Claude Shannon (1916–2001) w pracy magisterskiej z 1937 roku pokazał, że tę algebrę można zbudować z przekaźników i przełączników — to początek elektroniki cyfrowej.

> **Definicja.** **Bramka logiczna** (ang. *logic gate*) to element elektroniczny, który z bitów na wejściach wylicza bit na wyjściu według jednej z operacji logicznych. **Tablica prawdy** (ang. *truth table*) to tabelka, która dla każdej kombinacji wejść podaje wyjście.

### Sześć bramek

![Symbole bramek NOT, AND, OR, NAND, NOR, XOR i ich wzory](img/02-bramki.png)

| A | B | NOT A | A AND B | A OR B | A NAND B | A NOR B | A XOR B |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 0 | 1 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 | 1 | 0 | 0 | 0 |

(Kolumna NOT A dotyczy tylko A — NOT ma jedno wejście.)

Jak to zapamiętać jednym zdaniem:

- **NOT** (negacja) — odwraca: 0 → 1, 1 → 0.
- **AND** (i) — daje 1 tylko wtedy, gdy **wszystkie** wejścia są 1.
- **OR** (lub) — daje 1, gdy **co najmniej jedno** wejście jest 1. Daje 0 tylko dla samych zer.
- **NAND** (nie-i, ang. *not and*) — odwrotność AND: 0 tylko wtedy, gdy wszystkie wejścia są 1.
- **NOR** (nie-lub, ang. *not or*) — odwrotność OR: 1 tylko dla samych zer.
- **XOR** (albo, ang. *exclusive or*) — daje 1, gdy wejścia są **różne** (dokładnie jedno jest 1).

> **Zapamiętaj.** **Kółeczko** na wyjściu (albo wejściu) bramki oznacza **negację**. NAND = AND z kółeczkiem, NOR = OR z kółeczkiem, NOT = trójkąt z kółeczkiem. Bramka XOR wygląda jak OR z dodatkową krzywą kreską z tyłu.

> **Uwaga!** Na slajdach z wykładu narysowane są bramki NOT, AND, OR i NAND (oraz wielowejściowe AND/OR). XOR pojawia się jako wzór (wyjście S0 półsumatora, „suma modulo 2” w bramkach Toffoli), a NOR wcale. Symbole NOR i XOR podajemy, bo są standardowe i mogą pojawić się w zadaniu — warto je rozpoznawać.

### XOR, czyli suma modulo 2

> **Wzór.** $A \oplus B = (A + B) \bmod 2$ — zwykła suma liczb, a z wyniku zostaje tylko reszta z dzielenia przez 2. Bo $1 + 1 = 2$, a $2 \bmod 2 = 0$.

Trzy własności, które bardzo się przydają (zwłaszcza przy bramkach Toffoli):

- $x \oplus 0 = x$ — XOR z zerem nic nie zmienia,
- $x \oplus 1 = \overline{x}$ — XOR z jedynką odwraca bit,
- $x \oplus x = 0$ — dwa razy to samo „kasuje się”.

### Dlaczego „bramki”?

![AND i OR jako furtki: AND z 0 blokuje, AND z 1 przepuszcza A; OR z 1 wymusza 1, OR z 0 przepuszcza A](img/02-furtki.png)

> **Intuicja.** Bramka AND to **furtka** dla sygnału A, a drugie wejście to **klamka**:
> - drugie wejście = 1 → furtka otwarta, na wyjściu jest **A**,
> - drugie wejście = 0 → furtka zamknięta, na wyjściu zawsze **0**.
>
> Podobnie OR: drugie wejście = 0 → przepuszcza **A**; drugie wejście = 1 → na wyjściu zawsze **1**. Na wykładzie OR, którego pozostałe wejścia są zerami, nazwano **zbieraczem sygnałów** (ang. *collector of signals*) — wypuszcza dalej ten jeden sygnał, który do niego dochodzi.

To spostrzeżenie bardzo upraszcza zadania: gdy na jednym wejściu AND widzisz 0 — nie musisz liczyć reszty, wynik to 0.

### Bramki wielowejściowe

> **Wzór.** $\text{AND}(x_1, x_2, x_3, \dots) = 1$ ⇔ **każde** $x_i = 1$. $\text{OR}(x_1, x_2, x_3, \dots) = 0$ ⇔ **każde** $x_i = 0$.
>
> Znak ⇔ czytamy „wtedy i tylko wtedy, gdy”: AND daje 1 wtedy i tylko wtedy, gdy każde wejście jest jedynką.

Trzywejściowy AND można zbudować z dwóch dwuwejściowych (quiz z wykładu): $\text{AND}(A, B, C) = \text{AND}(\text{AND}(A, B), C)$. Tak samo z OR.

### NAND — bramka, z której zrobisz wszystko

Na slajdzie pokazano układ scalony **7400** — „Quad 2-input NAND Gates”, czyli cztery 2-wejściowe bramki NAND w jednej obudowie — w technologii TTL (ang. *Transistor-Transistor Logic*, Texas Instruments, 1962). Z samych NAND-ów da się zbudować każdą inną bramkę, np. NOT: **połącz oba wejścia NAND razem** — wtedy $\text{NAND}(A, A) = \overline{A \cdot A} = \overline{A}$.

### Prawa De Morgana

> **Wzór.** Prawa De Morgana (Augustus De Morgan, 1806–1871):
>
> $$\overline{A \cdot B} = \overline{A} + \overline{B} \qquad \overline{A + B} = \overline{A} \cdot \overline{B}$$
>
> Prawa rozdzielności: $A \cdot (B + C) = A \cdot B + A \cdot C$ oraz $A + B \cdot C = (A + B) \cdot (A + C)$.

Po polsku: „nie (A i B)” to to samo co „nie A lub nie B”. Z tego wynika np., że NAND to OR z zanegowanymi wejściami.

> **Przykład.** A = 1, B = 0. AND = 0, OR = 1, NAND = 1, NOR = 0, XOR = 1, NOT A = 0. Sprawdzenie De Morgana: $\overline{A \cdot B} = \overline{0} = 1$ oraz $\overline{A} + \overline{B} = 0 + 1 = 1$ — zgadza się.

## 2.3. Jak policzyć wyjście układu z bramek

> **Definicja.** **Układ kombinacyjny** (ang. *combinational circuit*) to połączenie bramek bez pamięci: wyjście zależy **tylko od obecnych wartości wejść**. (Układy z pamięcią — przerzutniki — są w sekcji 2.7.)

### Jak czytać rysunek

| na rysunku | znaczenie |
|---|---|
| **kropka** na skrzyżowaniu przewodów | przewody są **połączone** (sygnał rozgałęzia się) |
| skrzyżowanie **bez kropki** | przewody **nie są połączone**, tylko się mijają |
| **mostek** (półokrąg na jednym przewodzie) | przewody się mijają, **brak połączenia** |
| **kółeczko** przy bramce | **negacja** |
| trójkąt z kółeczkiem narysowany pionowo | to też NOT — wejście tam, gdzie podstawa trójkąta, wyjście przy kółeczku |
| **szary/wyróżniony prostokąt** wokół bramek | tylko grupowanie (np. „to jest dekoder”), elektrycznie nic nie znaczy |

### Przepis: tablica prawdy układu

1. **Nazwij** każdy przewód wewnątrz układu (wyjście każdej bramki): P, R, T, …
2. **Ustal kolejność**: zaczynasz od bramek, do których dochodzą tylko wejścia układu, kończysz na bramce z wyjściem Z.
3. **Zrób tabelkę**: kolumny = wejścia, potem przewody wewnętrzne, na końcu Z. Wiersze = wszystkie kombinacje wejść w kolejności liczenia dwójkowego: dla dwóch wejść 00, 01, 10, 11; dla trzech — 000, 001, …, 111 (8 wierszy).
4. **Wypełniaj kolumnami**: najpierw całą kolumnę P (patrzysz tylko na wejścia P), potem R, … Każda komórka to jedna bramka z tablicy w 2.2.
5. **Sprawdź sensowność**: często wynik to znana funkcja (np. „Z = X AND Y”, „Z = XOR”). Korzystaj z furtek: AND z zerem = 0, OR z jedynką = 1.

> **Przykład.** Policzmy tablicę prawdy układu:
>
> ![Przykładowy układ: P = NAND(A, B), R = OR(B, C), Z = AND(P, R)](img/02-przyklad.png)
>
> Przewody: $P = \overline{A \cdot B}$ (NAND), $R = B + C$ (OR), $Z = P \cdot R$ (AND). Przewód B rozgałęzia się (kropka) i idzie do obu bramek.
>
> | A | B | C | P = NAND(A,B) | R = B OR C | Z = P AND R |
> |---|---|---|---|---|---|
> | 0 | 0 | 0 | 1 | 0 | 0 |
> | 0 | 0 | 1 | 1 | 1 | 1 |
> | 0 | 1 | 0 | 1 | 1 | 1 |
> | 0 | 1 | 1 | 1 | 1 | 1 |
> | 1 | 0 | 0 | 1 | 0 | 0 |
> | 1 | 0 | 1 | 1 | 1 | 1 |
> | 1 | 1 | 0 | 0 | 1 | 0 |
> | 1 | 1 | 1 | 0 | 1 | 0 |
>
> Kolumna Z: **0, 1, 1, 1, 0, 1, 0, 0**.

## 2.4. Półsumator, sumator i sumator 4-bitowy

### Po co to wszystko: architektura mikroprocesora

Wykład zaczyna się od budowy komputera IBM PC: **mikroprocesor**, **pamięć** (ang. *memory*) i **urządzenia wejścia-wyjścia** (ang. *input-output devices*), połączone **magistralą systemową** (ang. *system bus*). W samym mikroprocesorze są:

- **jednostka sterująca** (ang. *control unit*) — kieruje pracą procesora,
- **licznik rozkazów** (ang. *instruction counter*) — adres następnej instrukcji,
- **słowo stanu** (ang. *status word*) — kilka bitów opisujących wynik ostatniej operacji,
- **rejestry** (ang. *registers*) — szybka pamięć na kilka liczb,
- **jednostka arytmetyczno-logiczna** (ALU, ang. *arithmetic and logical unit*) — tu odbywa się liczenie.

W tym rozdziale budujemy z bramek dwie z tych części: **układ, który dodaje** (sumator — serce ALU) i **rejestry** (sekcja 2.7). Szczegóły architektury — w rozdziale 03.

### Problem: dodawanie

Na wykładzie pytanie brzmiało: jak zbudować urządzenie, które **automatycznie dodaje dwie liczby dwójkowe**? Sumator 4-bitowy ma 8 wejść (A3 A2 A1 A0 i B3 B2 B1 B0) i wyjścia S3 S2 S1 S0 (suma). Budujemy go kolumna po kolumnie — dokładnie jak dodawanie pod kreską z sekcji 2.1.

### Półsumator (kolumna b0)

> **Definicja.** **Półsumator** (ang. *half adder*) dodaje dwa bity A0 i B0. Wyjścia: **S0** — bit sumy, **C0** — przeniesienie (ang. *carry*) do następnej kolumny.

| A0 | B0 | C0 | S0 |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 0 |

> **Wzór.** $C_0 = A_0 \cdot B_0$ (AND), $S_0 = \overline{A_0} \cdot B_0 + A_0 \cdot \overline{B_0}$ — to jest dokładnie $A_0 \oplus B_0$ (XOR).

![Półsumator z bramek NOT, AND, OR: S0 = ¬A0·B0 + A0·¬B0, C0 = A0·B0](img/02-polsumator.png)

Wzór na S0 czytamy: „S0 = 1, gdy (A0 = 0 i B0 = 1) lub (A0 = 1 i B0 = 0)”, czyli gdy bity są różne.

### Sumator (kolejne kolumny)

> **Definicja.** **Sumator** (pełny sumator, ang. *full adder*; na slajdach „Adder 1”) dodaje **trzy** bity: A, B i przeniesienie C z poprzedniej kolumny. Wyjścia: S (bit sumy) i C1 (nowe przeniesienie).

| A | B | C | C1 | S |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 1 |
| 0 | 1 | 0 | 0 | 1 |
| 0 | 1 | 1 | 1 | 0 |
| 1 | 0 | 0 | 0 | 1 |
| 1 | 0 | 1 | 1 | 0 |
| 1 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 1 | 1 |

> **Intuicja.** Policz jedynki wśród A, B, C (0, 1, 2 albo 3) i zapisz ten wynik dwójkowo jako dwie cyfry „C1 S”: 0 = 00, 1 = 01, 2 = 10, 3 = 11. Czyli **S = 1, gdy jedynek jest nieparzyście wiele**, a **C1 = 1, gdy są co najmniej dwie**.

### Sumator 4-bitowy

Łączymy: półsumator dla kolumny 0 i trzy sumatory dla kolumn 1, 2, 3. Przeniesienie z każdego bloku idzie do bloku po lewej.

![Sumator 4-bitowy liczy 7 + 3: przeniesienia C0 = C1 = C2 = 1, C3 = 0, wynik S = 1010](img/02-sumator4.png)

Na rysunku: A = 0111 (7), B = 0011 (3). Półsumator: 1 + 1 → S0 = 0, C0 = 1. Sumator 1: 1 + 1 + 1 → S1 = 1, C1 = 1. Sumator 2: 1 + 0 + 1 → S2 = 0, C2 = 1. Sumator 3: 0 + 0 + 1 → S3 = 1, C3 = 0. Wynik **1010 = 10**.

> **Uwaga!** Jeśli ostatnie przeniesienie C3 = 1, to suma **nie mieści się w 4 bitach** (jest ≥ 16). Wtedy prawdziwy wynik = 16 + (S3 S2 S1 S0). Np. 9 + 8: S = 0001, C3 = 1 → 16 + 1 = 17.

### Sumator jako „kalkulator na przewodach” (początek wykładu 3)

Jak policzyć $2 \cdot A + 3$? Bierzemy dwa sumatory 4-bitowe: pierwszy dostaje A i A (liczy Z = A + A), drugi dostaje Z i stałą 0011 (liczy S = Z + 3). Działa, ale żeby policzyć coś innego, trzeba **przełożyć przewody**. Rozwiązaniem jest komputer, który operacje bierze z pamięci (pomysł von Neumanna — rozdział 03).

## 2.5. Bramka Toffoli i CNOT

Na wykładzie pokazano też dwa „egzotyczne” rodzaje bramek (ciekawostki — na teście ich nie było):

- **Bramki biochemiczne** — bramka OR zbudowana z **żywych komórek** (Ausländer i in., 2014). Wejścia to dwa gazy: CO₂ i aldehyd octowy (AA); wyjście to **świecące zielone białko GFP** (ang. *Green Fluorescent Protein*). Komórki świecą, gdy jest choć jeden z gazów — dokładnie jak OR. Z takich komórek zbudowano nawet pełny sumator (2018).
- **Bramki kwantowe** — działają na **kubitach** (ang. *qubits*). Kubit to para liczb zespolonych $\alpha$, $\beta$; stan $|0\rangle$ to para (1, 0), a $|1\rangle$ — para (0, 1). Pomiar kubitu daje 0 z prawdopodobieństwem $|\alpha|^2$ i 1 z prawdopodobieństwem $|\beta|^2$. Bramka kwantowa ma **tyle samo wyjść co wejść** i musi być **odwracalna** — z wyjść da się odtworzyć wejścia. Np. CNOT zamienia $|1\rangle, |1\rangle$ na $|1\rangle, |0\rangle$.

Na teście pojawiają się **klasyczne odpowiedniki** bramek kwantowych, czyli te same bramki działające po prostu na zerach i jedynkach.

> **Definicja.** **CNOT** (ang. *controlled NOT*, „sterowane NOT”) ma dwie linie: sterującą a i docelową x.
> $$(a, x) \to (a,\ (a + x) \bmod 2) = (a,\ a \oplus x)$$
> Gdy a = 1 — bit x zostaje odwrócony, gdy a = 0 — nic się nie dzieje.

> **Definicja.** **Bramka Toffoli** (CCNOT, ang. *controlled-controlled NOT*) ma trzy linie: dwie sterujące a, b i docelową x.
> $$(a, b, x) \to (a,\ b,\ (a \cdot b + x) \bmod 2) = (a,\ b,\ x \oplus (a \cdot b))$$
> Bit x jest odwracany **tylko wtedy, gdy a = 1 i b = 1**. Linie a i b przechodzą bez zmian.

![Symbole CNOT i bramki Toffoli: czarna kropka = linia sterująca, kółko z krzyżykiem = linia docelowa](img/02-toffoli.png)

**Jak czytać symbol:** pionowa kreska łączy linie jednej bramki. **Czarna kropka** = linia sterująca (jej wartość tylko „patrzy”), **⊕** (kółko z krzyżykiem) = linia docelowa (ta może się zmienić). Linia bez żadnego znaczka przechodzi przez bramkę bez zmian.

| a | b | x | wyjście a | wyjście b | wyjście $x \oplus (a \cdot b)$ |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 |
| 1 | 0 | 0 | 1 | 0 | 0 |
| 1 | 0 | 1 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 | 1 | **1** |
| 1 | 1 | 1 | 1 | 1 | **0** |

Dwa ważne przypadki szczególne:

- **x = 0** → wyjście to $0 \oplus a \cdot b = a \cdot b$ — bramka Toffoli liczy **AND**,
- **x = 1** → wyjście to $1 \oplus a \cdot b = \overline{a \cdot b}$ — liczy **NAND**, a z NAND-ów da się zbudować wszystko.

Zwykły klasyczny NOT też jest odwracalny: $x \to 1 - x$.

> **Zapamiętaj.** Bramka Toffoli zastosowana **dwa razy pod rząd** na tych samych liniach przywraca stan początkowy: $x \oplus ab \oplus ab = x$. Dokładnie to było na teście 2024 (sekcja 2.9).

### Przepis: układ z kilku bramek Toffoli/CNOT

1. Zrób tabelkę: wiersze = kombinacje wejść, kolumny = wartości **wszystkich linii po każdej bramce** (od lewej do prawej).
2. Dla każdej bramki: sprawdź, czy **wszystkie linie z kropkami mają teraz 1** (bierz wartości **aktualne**, po poprzednich bramkach, nie początkowe!).
3. Jeśli tak — odwróć linię z ⊕. Jeśli nie — wszystko bez zmian.
4. Linie, na których nie ma znaczka danej bramki, przepisz.

> **Przykład.** Bramka Toffoli, wejścia a = 1, b = 1, x = 0: obie linie sterujące = 1 → x odwracamy → wyjście (1, 1, 1). Dla a = 1, b = 0, x = 1: b = 0, więc nic się nie dzieje → (1, 0, 1).

## 2.6. Multiplekser i dekoder

### Multiplekser

> **Definicja.** **Multiplekser** (ang. *multiplexer*, MUX) ma kilka **wejść danych** D0, D1, D2, D3, **wejścia adresowe** A1 A0 i jedno wyjście Y. Adres A1A0 czytany jako liczba dwójkowa mówi, **które wejście danych trafia na wyjście**:
> $$Y = D_k, \quad \text{gdzie } k = (A_1 A_0)_2 = 2 \cdot A_1 + A_0$$

> **Intuicja.** Multiplekser to **zwrotnica** (przełącznik obrotowy): adres ustawia, z którego toru (wejścia) sygnał pojedzie na wyjście. Pozostałe wejścia są w tej chwili ignorowane.

![Multiplekser 4→1: adres A1A0 = 10 (czyli 2) wybiera wejście D2, więc Y = D2 = 1](img/02-mux.png)

| A1 | A0 | k | Y |
|---|---|---|---|
| 0 | 0 | 0 | D0 |
| 0 | 1 | 1 | D1 |
| 1 | 0 | 2 | D2 |
| 1 | 1 | 3 | D3 |

Multiplekser bywa rysowany jako prostokąt albo trapez, z opisem „MUX”, „M” albo „Multiplekser”.

> **Uwaga!** Na slajdzie z **trapezowym** symbolem multipleksera wejścia są ułożone odwrotnie: **D3 na górze, D0 na dole**. Zawsze czytaj **etykiety** D0…D3 przy przewodach, a nie kolejność od góry.

Najprostszy jest **multiplekser 2→1** — dwa wejścia danych D0, D1 i jedna linia adresowa A:

![Multiplekser 2→1: A = 0 daje Y = D0, A = 1 daje Y = D1](img/02-mux2.png)

> **Wzór.** Dla multipleksera 2→1: $Y = \overline{A} \cdot D_0 + A \cdot D_1$.

### Dekoder

> **Definicja.** **Dekoder** 2→4 (ang. *decoder*) ma wejścia A1 A0 i cztery wyjścia Y0, Y1, Y2, Y3. **Dokładnie jedno** wyjście ma wartość 1 — to o numerze $(A_1 A_0)_2$. Pozostałe są 0.

| A1 | A0 | Y0 | Y1 | Y2 | Y3 |
|---|---|---|---|---|---|
| 0 | 0 | **1** | 0 | 0 | 0 |
| 0 | 1 | 0 | **1** | 0 | 0 |
| 1 | 0 | 0 | 0 | **1** | 0 |
| 1 | 1 | 0 | 0 | 0 | **1** |

Dekoder buduje się z dwóch NOT i czterech AND: $Y_0 = \overline{A_1} \cdot \overline{A_0}$, $Y_1 = \overline{A_1} \cdot A_0$, $Y_2 = A_1 \cdot \overline{A_0}$, $Y_3 = A_1 \cdot A_0$. Taki dekoder (z wejściami X, Y) był „szarym prostokątem” w zadaniu z testu 2022.

### Multiplekser = dekoder + furtki AND + OR

![Budowa multipleksera: dekoder otwiera dokładnie jedną furtkę AND, OR zbiera sygnały](img/02-mux-budowa.png)

Dekoder ustawia 1 tylko na jednym wyjściu Yk — więc **otwarta jest tylko jedna furtka AND** (ta, przez którą przechodzi Dk). Pozostałe AND-y dają 0. Bramka OR jako „zbieracz sygnałów” wypuszcza na Y jedyny sygnał, który przeszedł — czyli Dk.

### Do czego to służy

- **Odczyt jednego z wielu rejestrów:** dla każdego bitu jest multiplekser; adres = numer rejestru, który chcemy odczytać.
- **Zapis do wybranego rejestru:** dekoder wybiera rejestr, a jego wyjście przechodzi przez AND z sygnałem zapisu W — tylko wybrany rejestr dostaje sygnał „zapisz”.
- **Wybór operacji w procesorze (wykład 3):** układ arytmetyczny liczy naraz kilka wyników (np. A + B, A − B, …), a multiplekser sterowany **kodem operacji** (00, 01, 10) wybiera, który z nich wychodzi. Więcej w rozdziale 03.

> **Wskazówka.** Gdy do wejść danych multipleksera podłączono stałe (0, 1) albo sygnały z linii adresowych — po prostu **podstaw**: najpierw ustal adres, potem zobacz, co jest podłączone do wybranego wejścia.

> **Przykład.** Multiplekser z rysunku powyżej: D0 = 0, D1 = 1, D2 = 1, D3 = 0. Dla A1A0 = 10 wybrane jest D2 = 1, więc Y = 1. Dla A1A0 = 11 — D3 = 0, więc Y = 0.

## 2.7. Przerzutniki i rejestry — układy z pamięcią

Bramki nie pamiętają niczego: zmienisz wejście — natychmiast zmienia się wyjście. Żeby komputer mógł przechować liczbę (np. w rejestrze), potrzebny jest układ z **pamięcią**.

Na wykładzie pokazano historyczny przykład: **pamięć ferrytowa** (ang. *magnetic core memory*, lata 1955–1975). Każdy bit to mały pierścień ferrytowy (rdzeń) nawleczony na siatkę przewodów; namagnesowanie w jedną stronę oznacza 0, w drugą — 1. Dziś bit przechowuje układ zbudowany z bramek.

> **Definicja.** **Układ sekwencyjny** (ang. *sequential circuit*) — wyjście zależy nie tylko od obecnych wejść, ale też od **historii** (tego, co było zapamiętane). Podstawowa „komórka pamięci” na 1 bit to **przerzutnik** (ang. *flip-flop*).

### Przerzutnik RS z dwóch bramek NAND

![Przerzutnik RS z dwóch NAND: wejścia ¬R i ¬S, wyjście Q zawrócone do pierwszej bramki](img/02-rs.png)

Wejścia nazywają się $\overline{R}$ (reset, „zeruj”) i $\overline{S}$ (set, „ustaw”). Kreska nad nazwą mówi, że wejście **działa, gdy ma wartość 0**:

| $\overline{S}$ | $\overline{R}$ | Q | znaczenie |
|---|---|---|---|
| 0 | 1 | 1 | zapisz 1 (set) |
| 1 | 0 | 0 | zapisz 0 (reset) |
| 1 | 1 | bez zmian | **pamiętaj** |
| 0 | 0 | — | nie używamy |

Skąd pamięć? Gdy $\overline{S} = \overline{R} = 1$, każda NAND działa jak NOT (furtka otwarta), więc dwie bramki tworzą pętlę „Q → zanegowane Q → Q”. Ta pętla sama się podtrzymuje: jeśli Q = 1, to zostanie 1; jeśli Q = 0, zostanie 0.

### Zegar i zbocza

> **Definicja.** **Sygnał zegarowy** (zegar, ang. *clock*) to sygnał, który regularnie zmienia się 0 → 1 → 0 → 1… **Zbocze narastające** (ang. *rising edge*) to chwila zmiany **z 0 na 1**, **zbocze opadające** (ang. *falling edge*) — z 1 na 0.

Na wykresie czasowym poziom wysoki = 1, niski = 0, czas płynie w prawo. Zbocze narastające to pionowa kreska „w górę”.

### Przerzutnik RS z zegarem i zatrzask D z bramek

**Przerzutnik RS z zegarem** (ang. *S-R flip-flop with clock signal*): przed przerzutnikiem RS stawiamy dwie bramki NAND — $\overline{S} = \text{NAND}(S, CL)$ i $\overline{R} = \text{NAND}(R, CL)$. Gdy CL = 0, obie NAND dają 1 (furtka zamknięta), więc przerzutnik **pamięta**. Gdy CL = 1, NAND-y działają jak NOT i przerzutnik reaguje na S i R.

**Zatrzask D** powstaje z niego tak: zamiast dwóch wejść S i R jest **jedno wejście D**, a do drugiej bramki idzie jego negacja:
$$\overline{S} = \text{NAND}(D, CL), \qquad \overline{R} = \text{NAND}(\overline{D}, CL)$$

![Zatrzask D z bramek: dwie NAND z wejściami D, CL i ¬D, CL, a za nimi przerzutnik RS z dwóch NAND](img/02-zatrzask-bramki.png)

| CL | D | $\overline{S}$ | $\overline{R}$ | Q |
|---|---|---|---|---|
| 0 | dowolne | 1 | 1 | bez zmian (pamięta) |
| 1 | 1 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 | 0 |

Czyli: gdy CL = 1, Q **powtarza D**; gdy CL = 0, Q się nie zmienia.

> **Uwaga!** Slajd z tym schematem jest podpisany „D flip-flop”, ale układ działa jak **zatrzask** (Q podąża za D przez cały czas, gdy CL = 1). Kolejne slajdy rozróżniają: „D latch” (zatrzask) i „D flip-flop triggered with rising edge” (przerzutnik wyzwalany zboczem). Na teście „przerzutnik D” to zawsze ten drugi — z trójkącikiem przy CL.

### Zatrzask a przerzutnik wyzwalany zboczem

Zestawmy oba elementy:

> **Definicja.** **Zatrzask D** (ang. *D latch*) ma wejście danych D i wejście zegarowe CL. Gdy **CL = 1**, wyjście Q **na bieżąco powtarza D**. Gdy CL = 0 — Q pamięta ostatnią wartość.

> **Definicja.** **Przerzutnik D wyzwalany zboczem narastającym** (ang. *edge-triggered D flip-flop*) zapisuje D **tylko w chwili zbocza narastającego CL**: $Q := D$ (znak := czytamy „przyjmuje wartość”: Q przyjmuje wartość D). Przez cały pozostały czas Q się nie zmienia, cokolwiek dzieje się z D.

![Symbole: zatrzask D (bez trójkącika) i przerzutnik D wyzwalany zboczem (trójkącik przy CL)](img/02-dff-symbol.png)

Różnicę widać na wykresie: zatrzask „przepuszcza” zmiany D przez cały czas, gdy CL = 1, a przerzutnik D patrzy na D tylko w chwilach 1, 2, 3 (zbocza narastające CL).

![Porównanie: Q zatrzasku zmienia się razem z D, gdy CL = 1; Q przerzutnika D zmienia się tylko na zboczu narastającym](img/02-zatrzask-zbocze.png)

> **Przykład.** Na rysunku w chwilach zboczy 1, 2, 3 wejście D ma wartości 0, 0, 1. Przerzutnik D: po zboczu 1 Q = 0, po zboczu 2 Q = 0, po zboczu 3 Q = 1. Krótki „impuls” D między zboczami nie ma na niego żadnego wpływu (a na zatrzask — ma).

### Złote zasady przerzutnika D (na teście)

> **Zapamiętaj.**
> 1. Liczą się **tylko zbocza narastające** CL (0 → 1). Zbocza opadające — ignorujesz.
> 2. W chwili zbocza: **Q := D** (Q przyjmuje wartość D), gdzie D to wartość **tuż przed zboczem**.
> 3. Przerzutniki ze wspólnym zegarem przełączają się **jednocześnie** — każdy bierze D wyliczone ze **starych** wartości Q (sprzed zbocza).
> 4. Między zboczami Q **stoi w miejscu**, nawet jeśli X i D się zmieniają.

### Rejestr i rejestr przesuwający

> **Definicja.** **Rejestr** (ang. *register*) to kilka przerzutników D ze **wspólnym sygnałem zapisu** podłączonym do wszystkich CL. Na zboczu tego sygnału wszystkie bity D3…D0 zapisują się naraz. Rejestr 4-bitowy pamięta liczbę 4-bitową.

![Rejestr 4-bitowy: cztery przerzutniki D, wspólny sygnał zapisu na wejściach CL](img/02-rejestr.png)

> **Definicja.** **Rejestr przesuwający** (ang. *shift register*): wyjście Q każdego przerzutnika jest podłączone do wejścia D następnego. Przy każdym zboczu zegara bity **przesuwają się o jedno miejsce**, a do pierwszego przerzutnika wchodzi nowy bit z wejścia X.

![Rejestr przesuwający z trzech przerzutników D: X → Y2 → Y1 → Y0, wspólny zegar C](img/02-t2025-z7-uklad.png)

Dla tego układu: na każdym zboczu narastającym C nowe Y2 = X, nowe Y1 = stare Y2, nowe Y0 = stare Y1. Po k zboczach: Y2 = X ze zbocza k, Y1 = X ze zbocza k − 1, Y0 = X ze zbocza k − 2.

## 2.8. Wykresy czasowe — przepis krok po kroku

To najważniejsza sekcja pod test. Zadanie wygląda zwykle tak: układ z przerzutników D, przebiegi sygnałów X i C, zaznaczona chwila **t** i pytanie o wartość wyjść w chwili t.

### Przepis A — wspólny zegar C (typowe zadanie)

1. **Wypisz równania** dla każdego przerzutnika: „D = co jest podłączone do jego D” (np. D2 = X, D1 = Y2, D0 = Y1), „CL = C”. Uwaga na NOT-y i bramki po drodze do D.
2. **Zapisz stan początkowy** (zwykle wszystkie wyjścia = 0 — podane w treści).
3. Na przebiegu C **zaznacz wszystkie zbocza narastające przed chwilą t** i ponumeruj je 1, 2, 3, … (najlepiej narysuj przez cały wykres pionowe kreski).
4. Na każdej kresce **odczytaj X** — wartość tuż przed zboczem (tam, gdzie kreska przecina przebieg X).
5. Zrób **tabelkę**: wiersz = zbocze, kolumny = X, potem nowe wartości wyjść. Nowe wartości licz z równań, wstawiając **stare** wartości wyjść (z poprzedniego wiersza).
6. Stan po ostatnim zboczu przed t = **odpowiedź**. Zamień Y2 Y1 Y0 na liczbę: $4 \cdot Y_2 + 2 \cdot Y_1 + Y_0$.

> **Uwaga!** Wartość X **w samej chwili t** nie ma znaczenia — liczą się tylko wartości X na zboczach. Zbocza **po** chwili t też się nie liczą. To dwie najczęstsze pułapki.

> **Przykład.** Pełne rozwiązanie zadania z testu 2025 tym przepisem jest w sekcji 2.9 (pierwsze zadanie) i w animacji na początku rozdziału. Wynik: 5.

### Przepis B — zegary z bramek, bez wspólnego zegara (test 2023)

Czasem CL przerzutników nie jest wspólnym zegarem, tylko wyjściem bramki, np. $CL_1 = Q_2 \cdot \overline{G}$. Wtedy:

1. Dla każdego przerzutnika wypisz **D = …** i **CL = …** jako wzory.
2. Wypisz chwile, w których zmienia się **sygnał wejściowy** (np. G: 0 → 1, potem 1 → 0).
3. W każdej takiej chwili:
   - **najpierw przelicz bramki** — nowe wartości wszystkich CL (dla nowego G, ale **starych** Q),
   - znajdź przerzutniki, których **CL zmieniło się z 0 na 1** — one zapisują swoje D (liczone ze starych Q),
   - **potem zmieniają się Q** — przelicz CL jeszcze raz; jeśli któreś CL znów zmieniło się z 0 na 1, to kolejny przerzutnik się przełącza (powtarzaj, aż nic się nie zmienia).
4. Zapisuj w tabelce wartości **wszystkich sygnałów** (G, każde D, CL, Q) w kolejnych chwilach t0, t1, t2, … — tak rozwiązał to zadanie prowadzący.

> **Wskazówka.** Zdanie z treści „czas propagacji przerzutnika jest dłuższy niż czas propagacji bramek NOT-AND” znaczy właśnie: **bramki przeliczają się pierwsze, przerzutniki zmieniają wyjście później**. Dzięki temu nie ma „szpilek” (krótkich, przypadkowych impulsów) na CL.

### Typowe układy — warto je rozpoznawać

| układ | równania | co robi |
|---|---|---|
| rejestr przesuwający | D2 = X, D1 = Y2, D0 = Y1 | przesuwa bity X w prawo |
| licznik Johnsona | D2 = ¬Y0, D1 = Y2, D0 = Y1 | 000 → 100 → 110 → 111 → 011 → 001 → 000 … |
| przerzutnik „przełączający” | D = ¬Q | Q zmienia się na przeciwne przy każdym zboczu |
| licznik 2-bitowy | D0 = ¬Q0, D1 = Q1 ⊕ Q0 | 0 → 1 → 2 → 3 → 0 … |

## 2.9. Zadania z dawnych testów

Poniżej **wszystkie** zadania o układach cyfrowych z dawnych testów i egzaminów. Każde przerysowano lub pokazano w oryginale („rysunek z testu”), rozwiązano krok po kroku i sprawdzono symulatorem. Wszystkie odpowiedzi zgadzają się z oficjalnymi.

### Test 2025-12-19, zad. 7 — rejestr przesuwający i wykres czasowy

To samo zadanie jest też w arkuszu „Test-Wdi-2026”, zad. 7.

> **Treść.** Dany jest układ cyfrowy jak poniżej. Jaka będzie wartość liczby 3-bitowej utworzonej przez wyjścia Y2, Y1, Y0 (Y2 jest bitem najbardziej znaczącym) w momencie t zaznaczonym na wykresie? Liczbę tę podaj dziesiętnie. Przyjmij, że przerzutniki D są wyzwalane zboczem narastającym C, na początku Y2 = Y1 = Y0 = 0, a opóźnienia propagacji pomijamy. Przebiegi sygnałów X i C są poniżej.
>
> **Odpowiedź oficjalna: 5.**

![Układ trzech przerzutników D i przebiegi X, C (rysunek z testu)](img/02-t2025-z7-oryg.png)

**Rozwiązanie (przepis A).**

1. Równania: D2 = X, D1 = Y2, D0 = Y1; wszystkie CL = C. To rejestr przesuwający.
2. Start: Y2 = Y1 = Y0 = 0.
3. Przed chwilą t przebieg C ma **5 zboczy narastających**. Numerujemy je i na każdym odczytujemy X:

![Rozwiązanie: ponumerowane zbocza C i wartości Y2, Y1, Y0 między zboczami](img/02-t2025-z7-rozw.png)

| zbocze | X na zboczu | Y2 := X | Y1 := stare Y2 | Y0 := stare Y1 | liczba |
|---|---|---|---|---|---|
| start | – | 0 | 0 | 0 | 0 |
| 1 | 1 | 1 | 0 | 0 | 4 |
| 2 | 1 | 1 | 1 | 0 | 6 |
| 3 | 1 | 1 | 1 | 1 | 7 |
| 4 | 0 | 0 | 1 | 1 | 3 |
| 5 | 1 | 1 | 0 | 1 | 5 |

Po 5. zboczu, aż do chwili t, nic się nie zmienia. **Odpowiedź: Y2Y1Y0 = 101 = 5.** ✔ zgodne z oficjalną.

> **Na teście.** Pułapka: tuż przed chwilą t sygnał X spada do 0. To nie ma znaczenia — po 5. zboczu nie ma już zbocza, które by tę wartość zapisało.

### Test 2023-12-21, grupa A, zad. 5 — przerzutniki z bramkami, sygnał G

> **Treść.** Dany jest następujący układ cyfrowy. W momencie t0 wartości sygnałów G, Q0, Q1, Q2 są równe zeru. Jaka będzie wartość sygnałów Q0, Q1, Q2 w momencie t2? Dla uproszczenia przyjmij, że czas propagacji sygnału dla przerzutnika typu D (od zmiany na wejściu CL do zmiany na wyjściu Q) jest dłuższy niż czas propagacji sygnału dla sekwencji bramek NOT-AND.
>
> **Odpowiedź oficjalna: Q0 = 0, Q1 = 1, Q2 = 1.**

![Układ z trzema przerzutnikami D, bramkami AND i NOT, wejście G (rysunek z testu, grupa A)](img/02-t2023a-z5-oryg.png)

![Przebieg G: między t0 i t2 jeden impuls (rysunek z testu)](img/02-t2023a-z5-oryg-G.png)

Przerzutniki na rysunku nie mają trójkącika przy CL. Traktujemy je jak przerzutniki D wyzwalane zboczem narastającym (dla zatrzasków wynik wychodzi taki sam).

**Rozwiązanie (przepis B).**

1. Równania (czytamy z rysunku, kropka = połączenie):
   - $D_2 = \overline{Q_0}$ (przez NOT), $CL_2 = G$,
   - $D_1 = Q_2$, $CL_1 = Q_2 \cdot \overline{G}$ (AND z Q2 i zanegowanym G),
   - $D_0 = Q_1$, $CL_0 = Q_1 \cdot G$.
2. Chwila **t0**: G = 0, Q0 = Q1 = Q2 = 0. Wtedy D2 = 1, CL2 = 0, CL1 = 0 · 1 = 0, CL0 = 0 · 0 = 0.
3. **G: 0 → 1.** Bramki najpierw: CL2 = G = 1 — **zbocze narastające CL2** → Q2 := D2 = 1. CL1 = Q2 · ¬G = 0 · 0 = 0 (¬G jest już 0, zanim Q2 zmieni się na 1, więc nie ma szpilki). CL0 = Q1 · G = 0 · 1 = 0. Po zmianie Q2: CL1 = 1 · 0 = 0 — bez zmian. Stan: Q2 = 1, Q1 = 0, Q0 = 0.
4. **G: 1 → 0.** CL2 spada (nieważne). ¬G = 1, więc CL1 = Q2 · ¬G = 1 · 1 = 1 — **zbocze narastające CL1** → Q1 := D1 = Q2 = 1. CL0 = Q1 · G: G jest już 0, więc CL0 = 0 (także po zmianie Q1 na 1). Stan: Q2 = 1, Q1 = 1, Q0 = 0.
5. Do chwili t2 G już się nie zmienia.

![Przebiegi wszystkich sygnałów: G, CL2, Q2, CL1, Q1, CL0, Q0 od t0 do t2](img/02-t2023a-z5-rozw.png)

| chwila | G | CL2 | Q2 | CL1 | Q1 | CL0 | Q0 |
|---|---|---|---|---|---|---|---|
| t0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| po G: 0 → 1 | 1 | 1 ↑ | **1** | 0 | 0 | 0 | 0 |
| po G: 1 → 0 (t2) | 0 | 0 | 1 | 1 ↑ | **1** | 0 | 0 |

**Odpowiedź: Q0 = 0, Q1 = 1, Q2 = 1.** ✔ zgodne z oficjalną.

> **Uwaga!** Po co założenie o czasie propagacji? Gdyby przerzutnik był szybszy niż NOT-AND, to przy G: 0 → 1 nowe Q2 = 1 doszłoby do bramki AND (CL1), **zanim ¬G spadnie do 0**. Na CL1 = Q2 · ¬G pojawiłaby się krótka **szpilka** (impuls 0 → 1 → 0), więc Q1 := 1, a potem CL0 = Q1 · G = 1, więc Q0 := 1. Wynik byłby Q0 = 1, Q1 = 1, Q2 = 1 zamiast 0, 1, 1. Założenie z treści wyklucza taką szpilkę: **najpierw bramki, potem przerzutniki**. (Przy G: 1 → 0 szpilki na CL0 być nie może: Q1 zmienia się dopiero wskutek spadku G, a G dochodzi do bramki AND bezpośrednio, więc G = 0 jest tam wcześniej niż nowe Q1.)

### Test 2023-12-21, grupa B, zad. 5 — ten sam układ, inne nazwy

> **Treść.** Jak w grupie A (te same założenia, ten sam przebieg G), ale inny rysunek. Jaka będzie wartość Q0, Q1, Q2 w momencie t2?
>
> **Odpowiedź oficjalna: Q0 = 1, Q1 = 1, Q2 = 0.**

![Układ z trzema przerzutnikami D, grupa B (rysunek z testu)](img/02-t2023b-z5-oryg.png)

**Rozwiązanie.** To ten sam układ co w grupie A, tylko przerzutniki ponumerowano odwrotnie:

- $D_0 = \overline{Q_2}$, $CL_0 = G$,
- $D_1 = Q_0$, $CL_1 = Q_0 \cdot \overline{G}$,
- $D_2 = Q_1$, $CL_2 = Q_1 \cdot G$.

| chwila | G | CL0 | Q0 | CL1 | Q1 | CL2 | Q2 |
|---|---|---|---|---|---|---|---|
| t0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| po G: 0 → 1 | 1 | 1 ↑ | **1** (bo D0 = ¬Q2 = 1) | 0 | 0 | 0 | 0 |
| po G: 1 → 0 (t2) | 0 | 0 | 1 | 1 ↑ | **1** (bo D1 = Q0 = 1) | 0 | 0 |

**Odpowiedź: Q0 = 1, Q1 = 1, Q2 = 0.** ✔ zgodne z oficjalną.

> **Wskazówka.** Grupy A i B różnią się tylko numeracją. Nie ucz się odpowiedzi na pamięć — rozpisz równania D i CL, a reszta wychodzi sama.

### Test 2024-12-19, grupa A, zad. 1 — dwie bramki Toffoli

> **Treść.** Dla podanego układu bramek Toffoli (w wersji klasycznej) uzupełnij jego tabelę prawdy (kolumna Y dla a, b = 00, 01, 10, 11).
>
> **Odpowiedź oficjalna: Y = 0, 0, 0, 0.**

![Dwie bramki Toffoli połączone szeregowo, trzecie wejście = 0, wyjście Y na trzeciej linii (rysunek z testu)](img/02-t2024-z1-oryg.png)

**Rozwiązanie.** Obie bramki mają kropki na liniach a, b i ⊕ na linii trzeciej. Linie a i b się nie zmieniają.

| a | b | linia 3 na wejściu | po bramce 1: $0 \oplus ab$ | po bramce 2 = Y |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 0 |
| 1 | 1 | 0 | 1 | 0 |

Tylko dla a = b = 1 bramki działają: pierwsza zmienia 0 na 1, druga z powrotem 1 na 0. **Odpowiedź: Y = 0, 0, 0, 0.** ✔ zgodne z oficjalną.

> **Zapamiętaj.** Dwie identyczne bramki Toffoli pod rząd = nic się nie dzieje ($x \oplus ab \oplus ab = x$).

### Test 2022-12-15, grupa A, zad. 1 — tablica prawdy układu

> **Treść.** Uzupełnij tablicę prawdy (kolumna Z dla X, Y = 00, 01, 10, 11) dla podanego układu.
>
> **Odpowiedź oficjalna: Z = 0, 0, 0, 1.**

![Układ z dekoderem w szarym prostokącie i bramkami AND, OR (rysunek z testu)](img/02-t2022-z1-oryg.png)

**Rozwiązanie.** Przerysowany układ z nazwanymi przewodami:

![Przerysowany układ z nazwanymi przewodami P0, P1, P2, P3](img/02-t2022-z1-rozw.png)

1. **Szary prostokąt to dekoder.** NOT-y są narysowane pionowo: X i Y wchodzą od dołu. Przewód nad kółeczkiem NOT to ¬X (¬Y), a przewód odbity kropką w lewo przed NOT-em to samo X (Y). Wyjścia czterech AND (od góry): $P_0 = \overline{X} \cdot \overline{Y}$, $P_1 = \overline{X} \cdot Y$, $P_2 = X \cdot \overline{Y}$, $P_3 = X \cdot Y$.
2. **Prawa część:** dwie bramki AND liczą $P_0 \cdot P_1$ i $P_1 \cdot P_2$ (P1 rozgałęzia się na obie — kropka), a OR zbiera: $Z = P_0 \cdot P_1 + P_1 \cdot P_2 + P_3$.
3. Dekoder ma zawsze **dokładnie jedno** wyjście = 1, więc iloczyny dwóch różnych wyjść, $P_0 \cdot P_1$ i $P_1 \cdot P_2$, są **zawsze 0**. Zostaje $Z = P_3 = X \cdot Y$.

| X | Y | P0 | P1 | P2 | P3 | P0·P1 | P1·P2 | Z |
|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 1 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |

**Odpowiedź: Z = 0, 0, 0, 1** (czyli Z = X AND Y). ✔ zgodne z oficjalną.

### Egzamin 2024-02-07, zad. 4 — dwa multipleksery i przerzutnik D

> **Treść.** Poniższy układ cyfrowy zawiera dwa multipleksery. Każdy z nich ma po 2 wejścia danych D0 i D1 odpowiadające wartościom 0 i 1 na linii adresowej. Początkowa wartość sygnału Y (pochodząca z wyjścia przerzutnika typu D) jest równa zeru. Jakie wartości mają mieć sygnały wejściowe A, B, C, aby wartością Y było 1?
>
> **Odpowiedź oficjalna: A = 1, B = 0, C = 1.**

![Dwa multipleksery M, bramka AND z zanegowanym B i przerzutnik D (rysunek z egzaminu)](img/02-egz2024-z4-oryg.png)

**Rozwiązanie.**

1. Bramka AND ma wejścia A i ¬B (NOT narysowany pionowo, od B w górę). Oznaczmy jej wyjście $\alpha = A \cdot \overline{B}$.
2. **Górny multiplekser:** α idzie (przez kropkę) **do obu** wejść D0 i D1. Cokolwiek wybierze adres, wynik to α. Więc **D = α**.
3. **Dolny multiplekser:** D0 = B, D1 = C, adres = C (strzałka idzie prosto z linii C do wejścia adresowego). Linia C idzie też w górę, mostkiem nad przewodem CL, do adresu górnego M — bez znaczenia, bo oba jego wejścia to α. Dla C = 0 wybrane D0 = B, dla C = 1 wybrane D1 = C = 1. Więc **CL = B gdy C = 0, a 1 gdy C = 1** — razem $CL = B + C$.
4. Y zmieni się z 0 na 1, gdy na CL pojawi się zbocze narastające (CL: 0 → 1), a D = 1 (tak to uzasadnił prowadzący: „musi być D = 1, CL = 1”).
5. D = 1 wtedy i tylko wtedy, gdy α = 1, czyli gdy **A = 1 i B = 0**. Przy B = 0: CL = C, więc CL = 1 wymaga **C = 1**.

**Odpowiedź: A = 1, B = 0, C = 1.** ✔ zgodne z oficjalną. Symulator sprawdził wszystkie 8 kombinacji — to jedyne rozwiązanie.

### Egzamin poprawkowy 2024-02-19, zad. 1 — multiplekser

> **Treść.** Dany jest następujący multiplekser (rysunek poniżej). Wpisz do tabelki wartości Y w zależności od A1, A0.
>
> **Odpowiedź oficjalna: Y = 0, 0, 1, 1.**

![Multiplekser 4→1, wejścia D0–D3 połączone przewodem z A1 (rysunek z egzaminu)](img/02-egzp2024-z1-oryg.png)

**Rozwiązanie.** Z rysunku: przewód od linii adresowej A1 idzie w lewo i w górę, i **wszystkie wejścia danych D0–D3 są do niego podłączone**. Multiplekser przepuszcza na Y wejście $D_k$, $k = (A_1 A_0)_2$. Ale **każde** wejście danych jest połączone z A1, więc którekolwiek zostanie wybrane, ma wartość A1. Zatem **Y = A1**.

| A1 | A0 | wybrane wejście | Y |
|---|---|---|---|
| 0 | 0 | D0 = A1 = 0 | 0 |
| 0 | 1 | D1 = A1 = 0 | 0 |
| 1 | 0 | D2 = A1 = 1 | 1 |
| 1 | 1 | D3 = A1 = 1 | 1 |

**Odpowiedź: Y = 0, 0, 1, 1.** ✔ zgodne z oficjalną.

## 2.10. Typowe błędy i pułapki

- **Wartość X w chwili t.** Liczą się wartości X **na zboczach**, nie w chwili t. Jeśli X zmienia się po ostatnim zboczu — nic to nie zmienia.
- **Zbocza po chwili t** — nie liczą się. Policz zbocza dokładnie (najlepiej ponumeruj je ołówkiem).
- **Zbocza opadające** (1 → 0) nic nie robią w przerzutniku wyzwalanym zboczem narastającym.
- **Nowe zamiast starych wartości.** Przy wspólnym zegarze wszystkie przerzutniki przełączają się naraz. Nowe Y1 = **stare** Y2, a nie to, które przed chwilą wpisałeś do tabelki. Licz każdy wiersz z poprzedniego wiersza.
- **Zła kolejność bitów.** Liczba to Y2 Y1 Y0 (Y2 najbardziej znaczący): 011 = 3, a nie 6.
- **Kółeczko negacji.** Kółeczko przy bramce lub przy wejściu D zmienia wynik na przeciwny. Łatwo je przeoczyć — sprawdź każde wejście.
- **Skrzyżowanie bez kropki** to **brak połączenia**. Mostek (półokrąg) — też brak połączenia.
- **NOT narysowany pionowo** (jak w testach 2022 i 2023): wejście jest przy podstawie trójkąta, wyjście przy kółeczku. Przewód odbity kropką **przed** NOT-em niesie niezanegowany sygnał.
- **1 + 1 w algebrze Boole'a** to 1 (OR), a w XOR to 0. Nie myl $A + B$ (OR) z $(A + B) \bmod 2$ (XOR).
- **Bramki Toffoli:** sprawdzaj warunek na **aktualnych** wartościach linii (po poprzednich bramkach), nie na wejściowych. Linia z ⊕ może być też linią z kropką w następnej bramce.
- **Multiplekser:** adres $A_1 A_0$ czytaj jako liczbę dwójkową (A1 to bit starszy): A1 = 1, A0 = 0 to wejście **D2**, nie D1.
- **Zegar z bramki (CL = Q·G itd.):** najpierw przelicz bramki, potem przełącz przerzutniki, potem sprawdź, czy zmiana Q nie dała nowego zbocza na innym CL.

## 2.11. Ściąga

- **Liczba binarna:** wagi 8 4 2 1; $Y_2 Y_1 Y_0 = 4 Y_2 + 2 Y_1 + Y_0$. 110 = 6, 101 = 5, 011 = 3.
- **Bramki:** AND = 1 gdy wszystkie 1; OR = 0 gdy wszystkie 0; NAND/NOR = odwrotności; XOR = 1 gdy różne; kółeczko = negacja.
- **Furtki:** AND z 0 → 0, AND z 1 → A; OR z 1 → 1, OR z 0 → A.
- **De Morgan:** $\overline{A \cdot B} = \overline{A} + \overline{B}$, $\overline{A + B} = \overline{A} \cdot \overline{B}$. NOT z NAND: połącz wejścia.
- **XOR:** $x \oplus 0 = x$, $x \oplus 1 = \overline{x}$, $x \oplus x = 0$.
- **Półsumator:** $C_0 = A_0 B_0$, $S_0 = A_0 \oplus B_0$. **Sumator:** S = 1 gdy nieparzyście wiele jedynek, C1 = 1 gdy co najmniej dwie.
- **Toffoli:** $(a, b, x) \to (a, b, x \oplus ab)$; x odwracane tylko przy a = b = 1. x = 0 → AND, x = 1 → NAND. Dwa razy to samo = nic. **CNOT:** $(a, x) \to (a, a \oplus x)$.
- **Multiplekser:** $Y = D_k$, $k = 2 A_1 + A_0$. 2→1: $Y = \overline{A} D_0 + A D_1$.
- **Dekoder:** dokładnie jedno wyjście = 1 (to o numerze adresu); iloczyn dwóch różnych wyjść = 0.
- **RS z NAND:** $\overline{S} = 0$ → Q = 1; $\overline{R} = 0$ → Q = 0; oba 1 → pamięta.
- **Zatrzask D:** Q = D, gdy CL = 1. **Przerzutnik D (trójkącik):** Q := D tylko na zboczu 0 → 1.
- **Przepis A (wspólny zegar):** równania D → zbocza przed t, ponumeruj → X na każdym zboczu → tabelka ze starymi wartościami → liczba.
- **Przepis B (CL z bramek):** przy każdej zmianie wejścia: bramki → które CL 0 → 1 → te Q := D (stare) → przelicz CL znowu.
- **Rejestr przesuwający (X → Y2 → Y1 → Y0):** po k zboczach Y2, Y1, Y0 = X ze zboczy k, k − 1, k − 2.

## 2.12. Trening

28 nowych zadań: rozgrzewka, poziom testu i zadania trudniejsze. Najpierw rozwiąż sam na kartce, potem otwórz rozwiązanie. Wszystkie odpowiedzi policzono symulatorem (bramki + przerzutniki D przełączane na zboczach). Jeśli nie napisano inaczej: przerzutniki D są wyzwalane **zboczem narastającym**, na początku wszystkie wyjścia przerzutników = 0, opóźnienia pomijamy, a liczbę z wyjść czytamy tak, że bit o najwyższym numerze jest najbardziej znaczący.

### Rozgrzewka

**Zadanie 1.** a) Zamień na liczby dziesiętne: $110_2$, $011_2$, $101_2$, $1010_2$, $1111_2$. b) Zamień na dwójkowe: 7, 12, 5.

<details><summary>Rozwiązanie</summary>

a) Wagi od prawej: 1, 2, 4, 8.

| dwójkowo | rachunek | dziesiętnie |
|---|---|---|
| 110 | 4 + 2 | **6** |
| 011 | 2 + 1 | **3** |
| 101 | 4 + 1 | **5** |
| 1010 | 8 + 2 | **10** |
| 1111 | 8 + 4 + 2 + 1 | **15** |

b) 7 = 4 + 2 + 1 → **111**. 12 = 8 + 4 → **1100**. 5 = 4 + 1 → **101**.

</details>

**Zadanie 2.** Podaj wyjścia bramek NOT A, AND, OR, NAND, NOR, XOR dla: a) A = 1, B = 0; b) A = 1, B = 1; c) A = 0, B = 0.

<details><summary>Rozwiązanie</summary>

| A | B | NOT A | AND | OR | NAND | NOR | XOR |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 1 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 | 1 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 |

Kontrola: NAND to zawsze odwrotność AND, NOR — odwrotność OR. XOR = 1 tylko gdy bity różne.

</details>

**Zadanie 3.** Policz Z dla wejść (A, B, C) = (1, 1, 0), (0, 1, 0) oraz (1, 1, 1).

![Układ: NAND z wejść A, B, potem OR z wejściem C, wyjście Z](img/02-tr-r3.png)

<details><summary>Rozwiązanie</summary>

Oznaczmy P = NAND(A, B). Wtedy Z = P OR C.

| A | B | C | P = NAND(A,B) | Z = P OR C |
|---|---|---|---|---|
| 1 | 1 | 0 | 0 | **0** |
| 0 | 1 | 0 | 1 | **1** |
| 1 | 1 | 1 | 0 | **1** |

W ostatnim wierszu wystarczy zauważyć C = 1: OR z jedynką to zawsze 1.

</details>

**Zadanie 4.** a) Podaj wyjścia C0 i S0 półsumatora dla A0 = 1, B0 = 1 oraz dla A0 = 0, B0 = 1. b) Podaj wyjścia C1 i S pełnego sumatora dla (A, B, C) = (1, 0, 1), (1, 1, 1), (0, 1, 0).

<details><summary>Rozwiązanie</summary>

a) 1 + 1 = $10_2$ → **C0 = 1, S0 = 0**. 0 + 1 = $01_2$ → **C0 = 0, S0 = 1**.

b) Liczymy jedynki i zapisujemy dwójkowo jako „C1 S”:

| A | B | C | ile jedynek | C1 | S |
|---|---|---|---|---|---|
| 1 | 0 | 1 | 2 = $10_2$ | **1** | **0** |
| 1 | 1 | 1 | 3 = $11_2$ | **1** | **1** |
| 0 | 1 | 0 | 1 = $01_2$ | **0** | **1** |

</details>

**Zadanie 5.** Uzupełnij tabelkę: Y dla A1A0 = 00, 01, 10, 11.

![Multiplekser 4→1 z wejściami D0 = 0, D1 = 1, D2 = 1, D3 = 0](img/02-tr-r5.png)

<details><summary>Rozwiązanie</summary>

Y = $D_k$, gdzie $k = (A_1 A_0)_2$.

| A1 | A0 | k | Y = Dk |
|---|---|---|---|
| 0 | 0 | 0 | D0 = **0** |
| 0 | 1 | 1 | D1 = **1** |
| 1 | 0 | 2 | D2 = **1** |
| 1 | 1 | 3 | D3 = **0** |

Y = 0, 1, 1, 0 — ten multiplekser liczy A1 XOR A0.

</details>

**Zadanie 6.** Przerzutnik D (D = X, CL = C), na początku Q = 0. Jaka jest wartość Q w chwili t₁, a jaka w chwili t₂?

![Przerzutnik D z wejściem X na D i zegarem C na CL](img/02-tr-r6-uklad.png)

![Przebiegi X i C z zaznaczonymi chwilami t₁ i t₂](img/02-tr-r6.png)

<details><summary>Rozwiązanie</summary>

Zbocza narastające C — numerujemy 1, 2, 3, 4 i na każdym odczytujemy X:

| zbocze | X na zboczu | Q po zboczu |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 0 | 0 |
| 3 | 1 | 1 |
| 4 | 1 | 1 |

- **t₁** leży między zboczem 2 a 3 → **Q = 0**. Pułapka: w chwili t₁ X jest już równe 1, ale żadne zbocze go jeszcze nie zapisało.
- **t₂** leży po zboczu 4 → **Q = 1**.

</details>

**Zadanie 7.** Podaj wyjścia bramki Toffoli (a, b, x) → (a, b, ?) dla wejść (1, 1, 0), (1, 0, 1), (1, 1, 1), (0, 1, 1).

<details><summary>Rozwiązanie</summary>

x jest odwracane tylko wtedy, gdy a = 1 i b = 1.

| wejście (a, b, x) | a = b = 1? | wyjście |
|---|---|---|
| (1, 1, 0) | tak | **(1, 1, 1)** |
| (1, 0, 1) | nie | **(1, 0, 1)** |
| (1, 1, 1) | tak | **(1, 1, 0)** |
| (0, 1, 1) | nie | **(0, 1, 1)** |

</details>

### Poziom testu

**Zadanie 8.** Uzupełnij tablicę prawdy (Z dla A, B = 00, 01, 10, 11). Jaką znaną bramkę zastępuje ten układ?

![Układ z dwóch NOT, dwóch AND i OR, wejścia A, B, wyjście Z](img/02-tr-t1.png)

<details><summary>Rozwiązanie</summary>

Górna bramka AND dostaje ¬A (przez NOT) i B: $P = \overline{A} \cdot B$. Dolna dostaje A i ¬B: $R = A \cdot \overline{B}$. Z = P OR R.

| A | B | ¬A | ¬B | P = ¬A·B | R = A·¬B | Z |
|---|---|---|---|---|---|---|
| 0 | 0 | 1 | 1 | 0 | 0 | **0** |
| 0 | 1 | 1 | 0 | 1 | 0 | **1** |
| 1 | 0 | 0 | 1 | 0 | 1 | **1** |
| 1 | 1 | 0 | 0 | 0 | 0 | **0** |

Z = 0, 1, 1, 0 — to **XOR**, zbudowany dokładnie jak wyjście S0 półsumatora.

</details>

**Zadanie 9.** Uzupełnij tablicę prawdy (Z dla wszystkich 8 kombinacji A, B, C). Uwaga na kolejność wejść na rysunku.

![Układ: P = AND(A, NOT C), R = NOR(C, B), Z = OR(P, R)](img/02-tr-t2.png)

<details><summary>Rozwiązanie</summary>

Na rysunku wejścia idą w kolejności A, C, B. Przewód C rozgałęzia się (kropka): raz przez NOT do górnej bramki AND, raz do bramki NOR.

- $P = A \cdot \overline{C}$ (AND),
- $R = \overline{C + B}$ (NOR — kółeczko na wyjściu OR): 1 tylko gdy C = 0 i B = 0,
- $Z = P + R$.

| A | B | C | ¬C | P | R | Z |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 1 | 0 | 1 | **1** |
| 0 | 0 | 1 | 0 | 0 | 0 | **0** |
| 0 | 1 | 0 | 1 | 0 | 0 | **0** |
| 0 | 1 | 1 | 0 | 0 | 0 | **0** |
| 1 | 0 | 0 | 1 | 1 | 1 | **1** |
| 1 | 0 | 1 | 0 | 0 | 0 | **0** |
| 1 | 1 | 0 | 1 | 1 | 0 | **1** |
| 1 | 1 | 1 | 0 | 0 | 0 | **0** |

Z = 1, 0, 0, 0, 1, 0, 1, 0.

</details>

**Zadanie 10.** Uzupełnij tablicę prawdy (Z dla A, B = 00, 01, 10, 11).

![Układ: P = NOR(A, B), R = AND(A, B), Z = NOR(P, R)](img/02-tr-t3.png)

<details><summary>Rozwiązanie</summary>

$P = \overline{A + B}$ (NOR), $R = A \cdot B$ (AND), $Z = \overline{P + R}$ (NOR).

| A | B | P | R | P OR R | Z |
|---|---|---|---|---|---|
| 0 | 0 | 1 | 0 | 1 | **0** |
| 0 | 1 | 0 | 0 | 0 | **1** |
| 1 | 0 | 0 | 0 | 0 | **1** |
| 1 | 1 | 0 | 1 | 1 | **0** |

Z = 0, 1, 1, 0 — znowu **XOR**. (P mówi „oba 0”, R mówi „oba 1”; Z = 1, gdy żadne z nich, czyli gdy bity są różne.)

</details>

**Zadanie 11.** Uzupełnij tablicę prawdy (Z dla X, Y = 00, 01, 10, 11). Szary prostokąt zawiera dekoder jak w teście 2022.

![Dekoder z bramek NOT i AND w szarym prostokącie; do bramki OR idą tylko wyjścia górnej i dolnej bramki AND](img/02-tr-t4.png)

<details><summary>Rozwiązanie</summary>

NOT-y są pionowe: przewód nad kółeczkiem to ¬X (¬Y), przewód odbity kropką przed NOT-em to X (Y). Bramki AND od góry: $\overline{X}\,\overline{Y}$, $\overline{X} Y$, $X \overline{Y}$, $X Y$. Do OR dochodzą tylko **górna** ($\overline{X} \cdot \overline{Y}$) i **dolna** ($X \cdot Y$) — wyjścia środkowych bramek wiszą niepodłączone.

| X | Y | górna AND = ¬X·¬Y | dolna AND = X·Y | Z |
|---|---|---|---|---|
| 0 | 0 | 1 | 0 | **1** |
| 0 | 1 | 0 | 0 | **0** |
| 1 | 0 | 0 | 0 | **0** |
| 1 | 1 | 0 | 1 | **1** |

Z = 1, 0, 0, 1 — Z = 1, gdy X i Y są **równe** (odwrotność XOR).

</details>

**Zadanie 12.** Bramka Toffoli w wersji klasycznej, trzecie wejście ustawione na 1. Uzupełnij tabelkę: Y dla a, b = 00, 01, 10, 11. Jaką bramkę realizuje ten układ?

![Bramka Toffoli z wejściami a, b, 1 i wyjściem Y na trzeciej linii](img/02-tr-t5.png)

<details><summary>Rozwiązanie</summary>

$Y = 1 \oplus (a \cdot b)$: jedynka zostaje odwrócona tylko dla a = b = 1.

| a | b | a·b | Y |
|---|---|---|---|
| 0 | 0 | 0 | **1** |
| 0 | 1 | 0 | **1** |
| 1 | 0 | 0 | **1** |
| 1 | 1 | 1 | **0** |

Y = 1, 1, 1, 0 — to **NAND**.

</details>

**Zadanie 13.** Dwie bramki Toffoli. Bramka 1: sterujące a i b, docelowa linia 3 (na wejściu 0). Bramka 2: sterujące a i linia 3, docelowa **linia b**. Uzupełnij Y1 i Y2 dla a, b = 00, 01, 10, 11.

![Dwie bramki Toffoli: w drugiej znak ⊕ jest na linii b, a kropki na liniach a i 3](img/02-tr-t6.png)

<details><summary>Rozwiązanie</summary>

Bramka 1: linia 3 := 0 ⊕ ab = ab. Bramka 2 patrzy na **aktualne** wartości: jeśli a = 1 i linia 3 = 1, odwraca b. Y1 = linia b po bramce 2, Y2 = linia 3.

| a | b | linia 3 po bramce 1 | warunek bramki 2: a = 1 i linia 3 = 1? | Y1 | Y2 |
|---|---|---|---|---|---|
| 0 | 0 | 0 | nie | **0** | **0** |
| 0 | 1 | 0 | nie | **1** | **0** |
| 1 | 0 | 0 | nie | **0** | **0** |
| 1 | 1 | 1 | tak → b: 1 → 0 | **0** | **1** |

Y1 = 0, 1, 0, 0; Y2 = 0, 0, 0, 1.

</details>

**Zadanie 14.** Trzy bramki CNOT. Uzupełnij P i Q dla a, b = 00, 01, 10, 11. Co robi ten układ?

![Trzy bramki CNOT: pierwsza i trzecia sterowane linią a, druga sterowana linią b](img/02-tr-t7.png)

<details><summary>Rozwiązanie</summary>

Bramka 1: b := a ⊕ b. Bramka 2 (kropka na b, ⊕ na a): a := a ⊕ b (aktualne b!). Bramka 3: b := a ⊕ b.

| a | b | po 1.: a, b | po 2.: a, b | po 3.: P, Q |
|---|---|---|---|---|
| 0 | 0 | 0, 0 | 0, 0 | **0, 0** |
| 0 | 1 | 0, 1 | 1, 1 | **1, 0** |
| 1 | 0 | 1, 1 | 0, 1 | **0, 1** |
| 1 | 1 | 1, 0 | 1, 0 | **1, 1** |

P = b, Q = a — układ **zamienia miejscami** dwa bity (ang. *swap*).

</details>

**Zadanie 15.** Multiplekser 4→1: adres A1 = A, A0 = B; wejścia D0 = C, D1 = 0, D2 = 1, D3 = ¬C. Uzupełnij Y dla wszystkich 8 kombinacji A, B, C.

![Multiplekser z wejściami D0 = C, D1 = 0, D2 = 1, D3 = NOT C, adres A, B](img/02-tr-t8.png)

<details><summary>Rozwiązanie</summary>

Adres AB wybiera wejście: 00 → D0, 01 → D1, 10 → D2, 11 → D3. Potem podstawiamy, co jest do niego podłączone.

| A | B | C | wybrane wejście | Y |
|---|---|---|---|---|
| 0 | 0 | 0 | D0 = C | **0** |
| 0 | 0 | 1 | D0 = C | **1** |
| 0 | 1 | 0 | D1 = 0 | **0** |
| 0 | 1 | 1 | D1 = 0 | **0** |
| 1 | 0 | 0 | D2 = 1 | **1** |
| 1 | 0 | 1 | D2 = 1 | **1** |
| 1 | 1 | 0 | D3 = ¬C | **1** |
| 1 | 1 | 1 | D3 = ¬C | **0** |

Y = 0, 1, 0, 0, 1, 1, 1, 0.

</details>

**Zadanie 16.** Każdy multiplekser M ma wejścia danych D0, D1 odpowiadające wartościom 0 i 1 na linii adresowej (dolne wyprowadzenie). Początkowo A = B = C = 0 i Y = 0. Jakie wartości mają mieć A, B, C, aby wartością Y było 1? (Mostek na przewodzie = brak połączenia.)

![Dwa multipleksery 2→1 adresowane sygnałem B i przerzutnik D z wyjściem Y](img/02-tr-t9.png)

<details><summary>Rozwiązanie</summary>

1. **Górny M** (adres B — przewód od B idzie w górę, przechodząc mostkiem nad przewodem CL): D0 = A, D1 = ¬A. Więc **D = A, gdy B = 0** i **D = ¬A, gdy B = 1**.
2. **Dolny M** (adres B): D0 = 0, D1 = C. Więc **CL = 0, gdy B = 0** i **CL = C, gdy B = 1**.
3. Żeby Y zmieniło się na 1, potrzebne jest zbocze narastające CL (CL: 0 → 1) przy D = 1.
4. CL = 1 wymaga **B = 1 i C = 1**. Wtedy D = ¬A, a D = 1 wymaga **A = 0**.

**Odpowiedź: A = 0, B = 1, C = 1.** Symulator sprawdził wszystkie 8 kombinacji — to jedyne rozwiązanie (np. dla A = B = C = 1 jest zbocze, ale D = ¬A = 0, więc Y zostaje 0).

</details>

**Zadanie 17.** Sumator 4-bitowy (półsumator + 3 sumatory). Dla każdej pary podaj przeniesienia C0, C1, C2, C3 i wynik S3 S2 S1 S0: a) 5 + 6, b) 9 + 8, c) 6 + 7, d) 11 + 6.

![Sumator 4-bitowy: półsumator i trzy sumatory połączone przeniesieniami](img/02-sumator4-pusty.png)

<details><summary>Rozwiązanie</summary>

Dodajemy kolumnami od prawej (b0 → b3).

a) 5 = 0101, 6 = 0110. b0: 1 + 0 = 1 (C0 = 0). b1: 0 + 1 + 0 = 1 (C1 = 0). b2: 1 + 1 + 0 = 10 → 0 (C2 = 1). b3: 0 + 0 + 1 = 1 (C3 = 0). **C0..C3 = 0, 0, 1, 0; S = 1011 = 11.**

b) 9 = 1001, 8 = 1000. b0: 1 + 0 = 1. b1: 0. b2: 0. b3: 1 + 1 = 10 → 0, C3 = 1. **C0..C3 = 0, 0, 0, 1; S = 0001**, a C3 = 1 oznacza przekroczenie 4 bitów: 16 + 1 = **17**.

c) 6 = 0110, 7 = 0111. b0: 0 + 1 = 1 (C0 = 0). b1: 1 + 1 + 0 = 10 → 0 (C1 = 1). b2: 1 + 1 + 1 = 11 → 1 (C2 = 1). b3: 0 + 0 + 1 = 1 (C3 = 0). **C0..C3 = 0, 1, 1, 0; S = 1101 = 13.**

d) 11 = 1011, 6 = 0110. b0: 1 + 0 = 1 (C0 = 0). b1: 1 + 1 = 10 → 0 (C1 = 1). b2: 0 + 1 + 1 = 10 → 0 (C2 = 1). b3: 1 + 0 + 1 = 10 → 0 (C3 = 1). **C0..C3 = 0, 1, 1, 1; S = 0001**, z C3 = 1: 16 + 1 = **17**.

</details>

**Zadanie 18.** Układ jak w teście 2025 (rejestr przesuwający: X → Y2 → Y1 → Y0, wspólny zegar C — rysunek w sekcji 2.7). Jaka liczba Y2Y1Y0 będzie w chwili t przy poniższych przebiegach?

![Przebiegi X i C, sześć impulsów zegara, chwila t między piątym a szóstym zboczem](img/02-tr-t11.png)

<details><summary>Rozwiązanie</summary>

Przed chwilą t jest **5** zboczy narastających C (szóste jest już po t). X na zboczach:

![Ponumerowane zbocza 1–5 na przebiegach X i C](img/02-tr-t11-rozw.png)

| zbocze | X | Y2 | Y1 | Y0 | liczba |
|---|---|---|---|---|---|
| start | – | 0 | 0 | 0 | 0 |
| 1 | 1 | 1 | 0 | 0 | 4 |
| 2 | 0 | 0 | 1 | 0 | 2 |
| 3 | 1 | 1 | 0 | 1 | 5 |
| 4 | 1 | 1 | 1 | 0 | 6 |
| 5 | 0 | 0 | 1 | 1 | 3 |

**Odpowiedź: 011 = 3.** Pułapka: w chwili t X = 1, ale to nie ma znaczenia — zbocze 6 jest dopiero po t.

</details>

**Zadanie 19.** Jaka liczba Y2Y1Y0 będzie w chwili t?

![Trzy przerzutniki D: D2 = NOT Y0 (sprzężenie zwrotne przez NOT), D1 = Y2, D0 = Y1, wspólny zegar C](img/02-tr-t12.png)

![Przebieg C z pięcioma impulsami i chwilą t po piątym](img/02-tr-t12-C.png)

<details><summary>Rozwiązanie</summary>

Równania: $D_2 = \overline{Y_0}$, $D_1 = Y_2$, $D_0 = Y_1$ (to licznik Johnsona). Przed t jest 5 zboczy.

| zbocze | D2 = ¬(stare Y0) | Y2 | Y1 | Y0 | liczba |
|---|---|---|---|---|---|
| start | – | 0 | 0 | 0 | 0 |
| 1 | 1 | 1 | 0 | 0 | 4 |
| 2 | 1 | 1 | 1 | 0 | 6 |
| 3 | 1 | 1 | 1 | 1 | 7 |
| 4 | 0 | 0 | 1 | 1 | 3 |
| 5 | 0 | 0 | 0 | 1 | 1 |

**Odpowiedź: 001 = 1.**

</details>

**Zadanie 20.** Jaka liczba Q1Q0 (Q1 — bit bardziej znaczący) będzie w chwili t?

![Dwa przerzutniki D: D0 = NOT Q0, D1 = Q1 XOR Q0, wspólny zegar C](img/02-tr-t13.png)

![Przebieg C z sześcioma impulsami i chwilą t po szóstym](img/02-tr-t13-C.png)

<details><summary>Rozwiązanie</summary>

Równania: $D_0 = \overline{Q_0}$, $D_1 = Q_1 \oplus Q_0$. Przed t jest 6 zboczy.

| zbocze | D1 = Q1 ⊕ Q0 (stare) | D0 = ¬Q0 (stare) | Q1 | Q0 | liczba |
|---|---|---|---|---|---|
| start | – | – | 0 | 0 | 0 |
| 1 | 0 | 1 | 0 | 1 | 1 |
| 2 | 1 | 0 | 1 | 0 | 2 |
| 3 | 1 | 1 | 1 | 1 | 3 |
| 4 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 1 | 0 | 1 | 1 |
| 6 | 1 | 0 | 1 | 0 | 2 |

To licznik: 0, 1, 2, 3, 0, 1, 2, … **Odpowiedź: 10 = 2.**

</details>

**Zadanie 21.** Jaka liczba Y2Y1Y0 będzie w chwili t?

![Trzy przerzutniki D: D2 = X, D1 = Y2 AND X, D0 = Y1 OR Y0, wspólny zegar C](img/02-tr-t14.png)

![Przebiegi X i C: pięć impulsów zegara przed chwilą t](img/02-tr-t14-przebiegi.png)

<details><summary>Rozwiązanie</summary>

Równania: $D_2 = X$, $D_1 = Y_2 \cdot X$, $D_0 = Y_1 + Y_0$. Przed t jest 5 zboczy; X na zboczach: 1, 1, 0, 1, 1.

| zbocze | X | Y2 := X | Y1 := Y2·X | Y0 := Y1 + Y0 | liczba |
|---|---|---|---|---|---|
| start | – | 0 | 0 | 0 | 0 |
| 1 | 1 | 1 | 0·1 = 0 | 0 + 0 = 0 | 4 |
| 2 | 1 | 1 | 1·1 = 1 | 0 + 0 = 0 | 6 |
| 3 | 0 | 0 | 1·0 = 0 | 1 + 0 = 1 | 1 |
| 4 | 1 | 1 | 0·1 = 0 | 0 + 1 = 1 | 5 |
| 5 | 1 | 1 | 1·1 = 1 | 0 + 1 = 1 | 7 |

(W kolumnach Y1 i Y0 wstawiamy **stare** Y2, Y1, Y0 z poprzedniego wiersza.) **Odpowiedź: 111 = 7.**

</details>

**Zadanie 22.** Układ jak w teście 2025 (rejestr przesuwający X → Y2 → Y1 → Y0). Który z przebiegów X (a, b, c, d) da w chwili t liczbę Y2Y1Y0 = 6?

![Cztery warianty przebiegu X i zegar C z czterema impulsami przed chwilą t](img/02-tr-t15.png)

<details><summary>Rozwiązanie</summary>

Przed t są 4 zbocza C. W rejestrze przesuwającym po 4 zboczach: Y2 = X z 4. zbocza, Y1 = X z 3. zbocza, Y0 = X z 2. zbocza. Chcemy 6 = 110, czyli X na zboczach 2, 3, 4 ma być 0, 1, 1.

| wariant | X na zboczach 1, 2, 3, 4 | Y2 Y1 Y0 | liczba |
|---|---|---|---|
| a) | 0, 1, 1, 0 | 0 1 1 | 3 |
| b) | 1, 0, 1, 1 | 1 1 0 | **6** ✔ |
| c) | 0, 1, 0, 1 | 1 0 1 | 5 |
| d) | 1, 1, 1, 0 | 0 1 1 | 3 |

**Odpowiedź: b).** W wariancie d) X wraca do 1 tuż przed t — bez znaczenia, bo po 4. zboczu nie ma już zbocza.

</details>

### Trudniejsze

**Zadanie 23.** Układ z testu 2023 (grupa A, przerysowany), ale sygnał G ma teraz **trzy** impulsy. W chwili t0 wszystkie sygnały są równe 0; czas propagacji przerzutnika jest dłuższy niż bramek NOT-AND. Jakie będą Q2, Q1, Q0 w chwili t?

![Przerysowany układ z testu 2023 grupa A: D2 = NOT Q0, CL2 = G; D1 = Q2, CL1 = Q2 AND NOT G; D0 = Q1, CL0 = Q1 AND G](img/02-tr-h1.png)

![Przebieg G z trzema impulsami między t0 i t](img/02-tr-h1-G.png)

<details><summary>Rozwiązanie</summary>

Równania jak w teście: $D_2 = \overline{Q_0}$, $CL_2 = G$; $D_1 = Q_2$, $CL_1 = Q_2 \cdot \overline{G}$; $D_0 = Q_1$, $CL_0 = Q_1 \cdot G$. Idziemy po kolejnych zmianach G (przepis B): najpierw bramki, potem przerzutniki.

| zmiana G | stan przed (Q2 Q1 Q0) | które CL ma zbocze 0 → 1 | co się zapisuje (ze starych wartości) | stan po |
|---|---|---|---|---|
| 1. G: 0 → 1 | 000 | CL2 (= G) | Q2 := ¬Q0 = 1 | 100 |
| 1. G: 1 → 0 | 100 | CL1 (= Q2·¬G = 1·1) | Q1 := Q2 = 1 | 110 |
| 2. G: 0 → 1 | 110 | CL2 i CL0 (= Q1·G = 1·1) | Q2 := ¬Q0 = 1, Q0 := Q1 = 1 | 111 |
| 2. G: 1 → 0 | 111 | CL1 (= 1·1) | Q1 := Q2 = 1 | 111 |
| 3. G: 0 → 1 | 111 | CL2 i CL0 | Q2 := ¬Q0 = **0**, Q0 := Q1 = 1 | 011 |
| 3. G: 1 → 0 | 011 | brak (CL1 = Q2·¬G = 0·1 = 0) | nic | 011 |

**Odpowiedź: Q2 = 0, Q1 = 1, Q0 = 1.** Przy 2. i 3. narastaniu G przełączają się **dwa** przerzutniki naraz — oba biorą stare wartości (Q2 bierze stare Q0).

</details>

**Zadanie 24.** Ile wynosi liczba Q2Q1Q0 w chwili t (po sześciu impulsach C)? Uwaga: tutaj zegary przerzutników **nie są wspólne**.

![Trzy przerzutniki D: każdy ma D = NOT Q; CL0 = C, CL1 = NOT Q0, CL2 = NOT Q1](img/02-tr-h2.png)

![Przebieg C z sześcioma impulsami przed chwilą t](img/02-tr-h2-C.png)

<details><summary>Rozwiązanie</summary>

Każdy przerzutnik ma $D = \overline{Q}$, więc **przy swoim zboczu zmienia stan na przeciwny**. Zegary: $CL_0 = C$, $CL_1 = \overline{Q_0}$, $CL_2 = \overline{Q_1}$. Zbocze narastające na $\overline{Q_0}$ jest wtedy, gdy Q0 **spada** z 1 na 0. Czyli: Q0 zmienia się przy każdym impulsie C, Q1 — gdy Q0 spada, Q2 — gdy Q1 spada.

| impuls C | co się dzieje | Q2 Q1 Q0 | liczba |
|---|---|---|---|
| start | – | 000 | 0 |
| 1 | Q0: 0 → 1 | 001 | 1 |
| 2 | Q0: 1 → 0, więc Q1: 0 → 1 | 010 | 2 |
| 3 | Q0: 0 → 1 | 011 | 3 |
| 4 | Q0: 1 → 0, więc Q1: 1 → 0, więc Q2: 0 → 1 | 100 | 4 |
| 5 | Q0: 0 → 1 | 101 | 5 |
| 6 | Q0: 1 → 0, więc Q1: 0 → 1 | 110 | 6 |

To **licznik** impulsów (zmiany „przelewają się” jak przy dodawaniu 1). **Odpowiedź: 110 = 6.**

</details>

**Zadanie 25.** Na początku Y2 = 0, Y1 = 0, **Y0 = 1**. Jaka liczba Y2Y1Y0 będzie w chwili t?

![Trzy przerzutniki D: D2 = Y1 XOR Y0, D1 = Y2, D0 = Y1, wspólny zegar C](img/02-tr-h3.png)

![Przebieg C z pięcioma impulsami przed chwilą t](img/02-tr-h3-C.png)

<details><summary>Rozwiązanie</summary>

Równania: $D_2 = Y_1 \oplus Y_0$, $D_1 = Y_2$, $D_0 = Y_1$. Przed t jest 5 zboczy.

| zbocze | D2 = Y1 ⊕ Y0 (stare) | Y2 | Y1 | Y0 | liczba |
|---|---|---|---|---|---|
| start | – | 0 | 0 | 1 | 1 |
| 1 | 0 ⊕ 1 = 1 | 1 | 0 | 0 | 4 |
| 2 | 0 ⊕ 0 = 0 | 0 | 1 | 0 | 2 |
| 3 | 1 ⊕ 0 = 1 | 1 | 0 | 1 | 5 |
| 4 | 0 ⊕ 1 = 1 | 1 | 1 | 0 | 6 |
| 5 | 1 ⊕ 0 = 1 | 1 | 1 | 1 | 7 |

**Odpowiedź: 111 = 7.** (Taki układ to generator liczb „pseudolosowych”: przechodzi przez wszystkie stany oprócz 000.)

</details>

**Zadanie 26.** Zegar przerzutników jest „bramkowany”: CL = C AND E. Jaka liczba Y1Y0 będzie w chwili t?

![Dwa przerzutniki D: D1 = X, D0 = Y1, oba CL = C AND E](img/02-tr-h4.png)

![Przebiegi X, C i E; X rośnie między drugim a trzecim impulsem C, E wraca do 1 w środku trzeciego impulsu C](img/02-tr-h4-przebiegi.png)

<details><summary>Rozwiązanie</summary>

Przerzutniki reagują na zbocza narastające **sygnału CL = C · E**, nie samego C. Rysujemy w myślach CL:

- **zbocze C nr 1** (E = 1): CL: 0 → 1 → zapis. X = 1 → Y1 := 1, Y0 := stare Y1 = 0 → **10**.
- **zbocza C nr 2 i 3**: E = 0, więc CL = 0 — **nic się nie dzieje**.
- **E: 0 → 1 w środku 3. impulsu C** (C = 1): CL = C · E zmienia się z 0 na 1 — to też jest **zbocze narastające CL**! X jest już 1 (wzrosło wcześniej, między 2. a 3. impulsem C) → Y1 := 1, Y0 := stare Y1 = 1 → **11**.
- Zbocze C nr 4 jest już po chwili t.

**Odpowiedź: Y1Y0 = 11 = 3.** Dwie typowe pomyłki dają **10 = 2**: liczenie zboczy samego C (zbocza 1, 2, 3 z X = 1, 0, 1) albo pominięcie zbocza wywołanego przez E (zostaje tylko zbocze 1).

</details>

**Zadanie 27.** Multipleksery M mają wejścia D0, D1 odpowiadające wartościom 0 i 1 na linii adresowej (dolne wyprowadzenie, oba adresowane sygnałem X). Jaka liczba Y1Y0 będzie w chwili t?

![Dwa przerzutniki D, każdy z multiplekserem na wejściu D adresowanym sygnałem X](img/02-tr-h5.png)

![Przebiegi X i C: sześć impulsów zegara przed chwilą t](img/02-tr-h5-przebiegi.png)

<details><summary>Rozwiązanie</summary>

Odczytujemy wejścia multiplekserów:

- lewy M: D0 = Y1 (sprzężenie z własnego wyjścia), D1 = ¬Y0 → $D_{\text{lewy}} = Y_1$ gdy X = 0, $\overline{Y_0}$ gdy X = 1,
- prawy M: D0 = Y0, D1 = Y1 → $D_{\text{prawy}} = Y_0$ gdy X = 0, $Y_1$ gdy X = 1.

Czyli: **X = 0 → przerzutniki pamiętają** swój stan, **X = 1 → licznik Johnsona** (Y1 := ¬Y0, Y0 := Y1). X na kolejnych 6 zboczach: 1, 1, 0, 1, 0, 0.

| zbocze | X | Y1 | Y0 | liczba |
|---|---|---|---|---|
| start | – | 0 | 0 | 0 |
| 1 | 1 | ¬0 = 1 | 0 | 2 |
| 2 | 1 | ¬0 = 1 | 1 | 3 |
| 3 | 0 | 1 | 1 | 3 |
| 4 | 1 | ¬1 = 0 | 1 | 1 |
| 5 | 0 | 0 | 1 | 1 |
| 6 | 0 | 0 | 1 | 1 |

**Odpowiedź: 01 = 1.**

</details>

**Zadanie 28.** Uzupełnij tablicę prawdy układu (S i Cout dla wszystkich 8 kombinacji A, B, Cin). Porównaj ją z tablicą pełnego sumatora z sekcji 2.4.

![Układ z dwóch XOR, dwóch AND i OR: P = A XOR B, R = A AND B, T = P AND Cin, S = P XOR Cin, Cout = T OR R](img/02-tr-h6.png)

<details><summary>Rozwiązanie</summary>

$P = A \oplus B$, $R = A \cdot B$, $T = P \cdot C_{in}$, $S = P \oplus C_{in}$, $C_{out} = T + R$.

| A | B | Cin | P | R | T | S | Cout |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 | **0** | **0** |
| 0 | 0 | 1 | 0 | 0 | 0 | **1** | **0** |
| 0 | 1 | 0 | 1 | 0 | 0 | **1** | **0** |
| 0 | 1 | 1 | 1 | 0 | 1 | **0** | **1** |
| 1 | 0 | 0 | 1 | 0 | 0 | **1** | **0** |
| 1 | 0 | 1 | 1 | 0 | 1 | **0** | **1** |
| 1 | 1 | 0 | 0 | 1 | 0 | **0** | **1** |
| 1 | 1 | 1 | 0 | 1 | 0 | **1** | **1** |

Kolumny S i Cout są identyczne z kolumnami S i C1 pełnego sumatora — to **pełny sumator zbudowany z dwóch półsumatorów** (para XOR + AND to półsumator) i bramki OR.

</details>
