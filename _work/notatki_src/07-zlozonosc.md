# 7. Złożoność obliczeniowa

Ile czasu będzie działał program, gdy dostanie dużo danych? Zamiast mierzyć sekundy (zależą od komputera) **liczymy kroki** i opisujemy, jak ich liczba rośnie razem z rozmiarem danych. Służy do tego **notacja „duże O”**, np. $O(n)$, $O(n^2)$, $O(\log n)$.

Na teście jest zwykle **jedno zadanie (ok. 10 pkt, czasem dwa po 5 pkt)**: „korzystając z notacji O() opisz pesymistyczną złożoność” — funkcji w C/Pythonie albo **problemu** opisanego słowami. Odpowiedź to krótki wzór, ale łatwo o pułapkę: *względem czego* liczymy (liczba elementów? wartość liczby? liczba cyfr?) i *czy pytają o program, czy o problem*.

@[video](07-zlozonosc.mp4)

## 7.1. Po co liczyć kroki?

Na wykładzie pytanie brzmiało: mamy kilka algorytmów sortowania (sortowanie przez kopcowanie, przez wybieranie…) — **który jest najszybszy?** Czas wykonania zależy od:

- **ilości danych** (posortować 3 liczby to co innego niż 15 albo milion),
- **rodzaju komputera** (procesor, pamięć podręczna…).

Drugiego czynnika nie chcemy w opisie algorytmu. Dlatego zamiast sekund liczymy **kroki o stałym czasie** (ang. *fixed-time steps*): jedno przypisanie, jedno porównanie, jeden obrót pętli. Wynik to **funkcja rozmiaru danych** $n$.

> **Definicja.** **Rozmiar danych** $n$ — liczba, która mówi, „ile jest danych”: liczba elementów ciągu, liczba węzłów kopca, **liczba cyfr** liczby na wejściu… Zadanie zawsze mówi (albo trzeba ustalić), względem czego liczymy.

### Przykład z wykładu: odwracanie ciągu

Program wczytuje liczby $x_1,\dots,x_n$ i wypisuje je w odwrotnej kolejności (stos w tablicy):

```c
#include <stdio.h>
#define MAX 100
int main(void){
    int x, Top = MAX, Stack[MAX];
    while (scanf("%d", &x) != EOF){   /* obrót 1. pętli: n razy */
        Stack[--Top] = x;
    }
    while (Top < MAX){                /* obrót 2. pętli: n razy */
        printf("%d ", Stack[Top++]);
    }
    printf("\n");                     /* 1 raz */
    return 0;
}
```

Dla wejścia `1 16 2 2 10` program wypisuje `10 2 2 16 1`.

Ile kroków? Zależy, co uznamy za krok: można powiedzieć $n$ (tylko pierwsza pętla), $2n$ (obie pętle), $2n+1$ (plus ostatni `printf`)… Prowadzący pyta: **czy to rozróżnienie jest naprawdę ważne?** Odpowiedź: **nie**. Ważne jest tylko to, że liczba kroków rośnie **proporcjonalnie do $n$** (liniowo). To właśnie zapisuje notacja $O(n)$.

## 7.2. Notacja „duże O”

### Co jest ważne, a co nie

![Wykres wzrostu funkcji](img/07-wzrost.png)

Dla dużych danych:

- **WAŻNE:** *rodzaj* wzrostu. Każda funkcja kwadratowa rośnie w końcu szybciej niż liniowa, sześcienna szybciej niż kwadratowa, a $2^n$ szybciej niż każdy wielomian.
- **NIEWAŻNE:** stałe współczynniki ($2n$ czy $5n$ — to wciąż „liniowo”) i składniki rosnące wolniej (w $n^2+3n$ składnik $3n$ jest dla dużych $n$ pomijalny).

> **Definicja (prostymi słowami).** $f$ jest $O(g)$ (czytaj: „ef jest o od gie”), gdy — **pomijając stałe współczynniki** — $f$ **rośnie nie szybciej niż** $g$.

> **Definicja (formalna, ze slajdu).** Nieujemna funkcja $f(x)$ jest rzędu nieujemnej funkcji $g(x)$, czyli $f(x)$ jest $O(g(x))$, **wtedy i tylko wtedy, gdy istnieje stała $C$** taka, że dla **prawie wszystkich** nieujemnych $x$ zachodzi
> $$f(x) \le C\cdot g(x).$$
> „Prawie wszystkich” = wszystkich z wyjątkiem skończenie wielu (małe $x$ mogą nie spełniać nierówności — nas interesują duże).

> **Przykład (ze slajdu).**
> - $f(x)=2x$ jest $O(x)$ (bierzemy $C=2$),
> - $f(x)=2x^2+3x+1$ jest $O(x^2)$ (dla $x\ge 1$: $2x^2+3x+1 \le 2x^2+3x^2+x^2 = 6x^2$, więc $C=6$),
> - $f(x)=15$ jest $O(1)$ — stała liczba kroków, niezależna od danych.

### Przepis na uproszczenie wzoru

1. **Weź najszybciej rosnący składnik**, resztę wyrzuć.
2. **Usuń stały współczynnik** przed nim.
3. Podstawy logarytmu nie piszemy: $\log_2 n$, $\log_{10} n$ różnią się tylko stałym czynnikiem, więc piszemy $O(\log n)$.

| liczba kroków | złożoność |
|---|---|
| $7$ | $O(1)$ |
| $3n+5$ | $O(n)$ |
| $\tfrac12 n^2 + \tfrac32 n + 1$ | $O(n^2)$ |
| $n^3 + 1000n^2$ | $O(n^3)$ |
| $5\log_2 n + 2$ | $O(\log n)$ |
| $n\log_2 n + n$ | $O(n\log n)$ |
| $2^n + n^{10}$ | $O(2^n)$ |
| $0{,}5\cdot \mathit{Last}$ | $O(\mathit{Last})$ |

> **Uwaga!** Formalnie $O(\ldots)$ to tylko ograniczenie z góry — $n$ jest też $O(n^2)$. Ale na teście proszą o opis „**w możliwie najprostszy sposób**” i chodzi o **najmniejszą** (najdokładniejszą) prostą funkcję. Odpowiedź $O(n^2)$ tam, gdzie jest $O(n)$, będzie uznana za błędną.

### Hierarchia — zapamiętaj kolejność

$$1 \;<\; \log n \;<\; n \;<\; n\log n \;<\; n^2 \;<\; n^3 \;<\; 2^n \;<\; 10^n \;<\; n!$$

(„$<$” znaczy tu „rośnie wolniej”.) Jak to wygląda w liczbach:

| $n$ | $\log_2 n$ | $n\log_2 n$ | $n^2$ | $2^n$ | $n!$ |
|---|---|---|---|---|---|
| 10 | ≈3,3 | ≈33 | 100 | 1024 | 3 628 800 |
| 20 | ≈4,3 | ≈86 | 400 | ≈ milion | ≈ $2{,}4\cdot10^{18}$ |
| 1000 | ≈10 | ≈10 000 | milion | astronomicznie dużo | jeszcze więcej |

Funkcje do $n^3$ (ogólnie: wielomiany) to **złożoność wielomianowa** — algorytmy praktyczne. $2^n$, $10^n$, $n!$ to **złożoność wykładnicza** (i silnia) — dla większych $n$ nierealne.

> **Przykład z wykładu.** Wypisanie wszystkich **permutacji** (ustawień w kolejności) zbioru $n$ liter: permutacji jest $n!$ ($A$; $BA, AB$; 6 dla trzech liter…). Jeśli dla 1 litery zajmuje to 1 ns, to $C(n)=n\cdot C(n-1)=n!\cdot 1\,\text{ns}$, a $C(26)\approx 12\,788\,288\,741$ **lat**. To jest **obliczeniowa niewykonalność** (ang. *computational intractability*).

## 7.3. Złożoność algorytmu — rodzaje

Na wykładzie rozróżniono:

| | przypadek **pesymistyczny** (najgorszy, ang. *worst case*) | przypadek **średni** (ang. *average case*) |
|---|---|---|
| **złożoność czasowa** (czas wykonania) | **← tym się zajmujemy** | |
| **złożoność pamięciowa** (zużycie pamięci) | | |

> **Definicja.** **Pesymistyczna złożoność czasowa** = liczba kroków dla **najgorszych możliwych danych** danego rozmiaru $n$. Np. szukanie liczby w ciągu: najgorzej, gdy jej nie ma — trzeba obejrzeć wszystkie $n$ elementów, więc $O(n)$, nawet jeśli czasem znajdziemy ją od razu.

### Obliczenia złożone (jedno po drugim)

> **Wzór.** Jeśli najpierw wykonujemy obliczenie $O(f(n))$, a potem obliczenie $O(g(n))$, to całość jest
> $$O(\max(f(n), g(n))).$$
> Liczy się to wolniejsze. Np. pętla $O(n)$, a po niej pętla $O(n^2)$ → całość $O(n^2)$.

### Zagadka z wykładu: `push`

```c
#define MAX 100
int Top, Stack[MAX];
void push(int e){
    Top = Top - 1;
    Stack[Top] = e;
    return;
}
```

Zawsze 3 instrukcje, bez względu na to, ile jest elementów na stosie → **$O(1)$** (złożoność stała).

## 7.4. Jak liczyć kroki — typowe konstrukcje

### Pojedyncza pętla

```python
for i in range(n):      # n obrotów
    s += i              # O(1) w każdym
```

$n$ obrotów × $O(1)$ = $O(n)$.

### Pętle zagnieżdżone

```python
for i in range(n):          # n razy
    for j in range(n):      #   n razy
        c += 1
```

Instrukcja `c += 1` wykona się $n\cdot n = n^2$ razy → $O(n^2)$. Dla $n=5$: 25 razy.

Gdy pętla wewnętrzna zależy od zewnętrznej:

```python
for i in range(n):
    for j in range(i):      # i obrotów: 0, 1, 2, ..., n-1
        c += 1
```

Razem $0+1+\dots+(n-1) = \frac{n(n-1)}{2} = \frac12 n^2 - \frac12 n$ → wciąż **$O(n^2)$**. Dla $n=10$: 45.

> **Wzór.** $1+2+3+\dots+m = \dfrac{m(m+1)}{2}$ — przydaje się przy „trójkątnych” pętlach.

### Pętla podwajająca (albo dzieląca na pół) → logarytm

```python
i = 1
while i < n:
    i *= 2          # i = 1, 2, 4, 8, ...
```

Po $k$ obrotach $i=2^k$. Pętla kończy się, gdy $2^k \ge n$, czyli po ok. $\log_2 n$ obrotach → **$O(\log n)$**. Dla $n=100$: $i$ = 1, 2, 4, 8, 16, 32, 64, 128 — **7 obrotów** ($2^7=128\ge100$).

> **Intuicja.** **Logarytm** $\log_2 n$ odpowiada na pytanie: „ile razy trzeba podwoić 1 (albo podzielić $n$ na pół), żeby dojść do $n$ (do 1)?”. $\log_2 1024 = 10$, $\log_2$ miliona ≈ 20. Rośnie bardzo wolno.

Tak samo działa dzielenie przez 10: pętla `while k > 0: k //= 10` obraca się tyle razy, ile cyfr ma $k$ — czyli $O(\log k)$.

### Rekurencja — drzewo wywołań

```python
def F(n):
    if n < 2: return 1
    else: return F(n-1) + F(n-2)
```

Każde wywołanie (poza końcem) robi **dwa** kolejne. Drzewo wywołań ma ok. dwa razy więcej węzłów na każdym kolejnym poziomie, a poziomów jest ok. $n$ → liczba wywołań rośnie wykładniczo, **$O(2^n)$**. Dla $n=6$: 25 wywołań (patrz rozdział 05). Natomiast funkcja, która wywołuje siebie **raz**, dla $n-1$ (np. silnia), robi $n+1$ wywołań → $O(n)$; a dla $n/2$ → $O(\log n)$.

### Przykład z quizu na wykładzie: wielomian i potęgowanie

```python
def power(b, e):         # b**e; e mnożeń
    if e == 0: return 1
    else: return b*power(b, e-1)

def p(x, a):             # wartość wielomianu a[0] + a[1]x + ... + a[n]x^n
    s = 0
    n = len(a) - 1
    for j in range(n+1):
        s += a[j]*power(x, j)
    return s
```

Pytanie: ile mnożeń (w notacji O) w zależności od stopnia $n$? Dla wyrazu $j$: `power` robi $j$ mnożeń, plus jedno `a[j]*…` → $j+1$. Razem
$$1+2+\dots+(n+1) = \frac{(n+1)(n+2)}{2} = \tfrac12(n^2+3n+2) \;\Rightarrow\; O(n^2).$$
Dla $n=3$ (`a=[1,2,3,4]`): 10 mnożeń (sprawdzone licznikiem). Ten sam wielomian **schematem Hornera** (rozdział 08) liczy się w $O(n)$.

## 7.5. Kopiec: wstawianie i usuwanie w $O(\log n)$

Kopiec (sterta, ang. *heap*) dokładnie omawia rozdział 06. Tu potrzebujemy tylko tyle:

- **max-kopiec** to drzewo binarne, **zrównoważone** (wypełniane poziomami od lewej), w którym *wartość(ojciec) ≥ wartość(syn)*; największy element jest w korzeniu;
- trzyma się go w tablicy `V[1..Last]`; ojciec elementu `x` to `x/2` (dzielenie całkowite: w C `(int)x/2`, w Pythonie `x // 2`); synowie `2x` i `2x+1`;
- **`Insert(e)`**: wstaw na koniec (`V[++Last]=e`) i zamieniaj z ojcem, dopóki jest od niego większy — „wędrówka w górę”;
- **`TakeMax()`**: zabierz korzeń, na jego miejsce wstaw ostatni element i zamieniaj z większym synem — „wędrówka w dół”.

Ile zamian najwyżej? Tyle, ile wynosi **wysokość drzewa** $h$. Ze slajdu:

| liczba węzłów $n$ | wysokość $h$ |
|---|---|
| 2 … 3 | 1 |
| 4 … 7 | 2 |
| 8 … 15 | 3 |
| $2^h$ … $2^{h+1}-1$ | $h$ |

Czyli $n = 2^h\cdot\varepsilon$, gdzie $1\le\varepsilon<2$, stąd $h=\log_2 n - \log_2\varepsilon$, czyli **$h = O(\log n)$**. Zatem:

- `Insert` — pesymistycznie $O(\log n)$,
- `TakeMax` — pesymistycznie $O(\log n)$.

**Sortowanie przez kopcowanie** (ang. *heapsort*): $n$ razy `insert`, potem $n$ razy `takeMax` → $n\cdot O(\log n) + n\cdot O(\log n)$ = **$O(n\log n)$**.

Dla porównania **sortowanie przez wybieranie** (ang. *selection sort*) z wykładu: $n$ razy szuka maksimum w całej tablicy (`IndexMax` — pętla po $n$ elementach) → $n\cdot O(n) =$ **$O(n^2)$**. Heapsort jest więc szybszy.

## 7.6. Rozmiar danych to liczba cyfr

Gdy danymi jest **jedna liczba** $K$, „rozmiar danych” to zwykle **liczba cyfr** $n$ potrzebnych do jej zapisania — tyle znaków trzeba wczytać.

> **Zapamiętaj.** Liczba $n$-cyfrowa leży między $10^{n-1}$ a $10^n-1$. Zatem
> - liczba cyfr $n$ liczby $K$ jest **$O(\log K)$**,
> - wartość $K$ liczby $n$-cyfrowej jest **$O(10^n)$**.

Pułapka: pętla `for i in range(K)` wygląda na „liniową”, ale **względem liczby cyfr** jest **wykładnicza**: dopisanie jednej cyfry do $K$ mnoży czas przez 10.

## 7.7. Złożoność problemu

> **Definicja.** **Złożoność problemu** = złożoność **najlepszego (najszybszego) algorytmu**, który ten problem rozwiązuje. Nie patrzymy na jakiś konkretny (być może głupi) program, tylko pytamy: *jak szybko w ogóle da się to zrobić?*

Dwie strony:

1. **Ograniczenie z góry** — wymyślamy algorytm. Jeśli umiemy w $O(n)$, to problem jest co najwyżej $O(n)$.
2. **Ograniczenie z dołu** — dowodzimy, że szybciej się nie da. Najprostszy argument: **trzeba przeczytać dane**. Jeśli odpowiedź zależy od wszystkich $n$ elementów wejścia (choćby od ich liczby), każdy algorytm musi wykonać co najmniej $n$ kroków.

Gdy oba ograniczenia się spotkają (np. „umiem w $O(n)$” i „mniej niż $n$ się nie da”), znamy złożoność problemu.

> **Na teście.** Problem opisany słowami bywa **przebraniem trudnego problemu** (np. podziału zbioru), ale ze specjalnymi danymi, dla których wystarcza prosta obserwacja. Zawsze najpierw zastanów się: **co tak naprawdę trzeba policzyć?**

### Problemy łatwe i trudne

Na wykładzie:

- **Problem plecakowy** (ang. *knapsack problem*): przedmioty mają wagi $w_i$ i wartości $v_i$, plecak ma pojemność $C$. Wersja decyzyjna: czy da się zapakować przedmioty o łącznej wartości co najmniej $K$?
- **Problem podziału** (ang. *partition problem*): przedmioty mają rozmiary $s_i$. Czy zbiór da się podzielić na **dwa podzbiory o równej sumie**?
- **Redukcja w czasie wielomianowym**: podział da się zamienić na plecak ($w_i=v_i=s_i$, $C=K=\tfrac12\sum s_i$). Dla problemu podziału **nie jest znany algorytm wielomianowy** — więc gdyby ktoś znalazł wielomianowy algorytm dla plecaka, to rozwiązałby też podział. Takie problemy nazywamy trudnymi (znane algorytmy są wykładnicze, np. sprawdzanie wszystkich $2^n$ podzbiorów).

### Granice obliczalności — problem stopu

Czy da się napisać funkcję `WillHalt(p)`, która dla **dowolnego** programu `p` powie, czy się on zatrzyma? Wykład (analogia z wróżką, która „widzi przyszłość” — jak udowodnić, że kłamie? zrobić odwrotnie, niż przepowie):

```python
prog = '''
while WillHalt(prog):
    pass
print(13)
'''
```

Jeśli `WillHalt(prog)` powie „zatrzyma się”, program kręci się w nieskończoność; jeśli powie „nie zatrzyma się”, program się zatrzymuje i wypisuje 13. Zawsze się myli → taka funkcja **nie istnieje**.

> **Zapamiętaj.** **Problem stopu jest nierozstrzygalny** (ang. *the halting problem is undecidable*) — Alan Turing, 1936. Nie da się automatycznie przeanalizować każdego programu. Gdyby się dało, można by np. „udowodnić” Wielkie Twierdzenie Fermata, pytając, czy program szukający kontrprzykładu ($a^p+b^p=c^p$ dla $p=3$) się zatrzyma. (Dla $p=2$ ten program zatrzymuje się i wypisuje `(4, 3)`, bo $4^2+3^2=5^2$.)

## 7.8. Przepisy

### Jak określić O() programu / funkcji

1. **Ustal, co jest rozmiarem danych** $n$ (podane w treści: liczba elementów, `Last`, liczba cyfr…).
2. **Znajdź najgorszy przypadek** — dane, przy których pętle kręcą się najdłużej (`break` się nie wykonuje, szukanego elementu nie ma, jeden z argumentów NWD to 1…).
3. **Zlicz obroty pętli jako funkcję $n$:**
   - pętla do $n$ → $n$; dwie zagnieżdżone → $n\cdot n$; „trójkątne” → $\frac{n(n-1)}2$;
   - `i *= 2` / `i //= 2` → $\log n$; `k //= 10` → liczba cyfr;
   - pętle jedna po drugiej → **dodaj** (a potem weź największy składnik);
   - wywołanie funkcji w pętli → mnożenie przez koszt funkcji;
   - rekurencja → narysuj drzewo wywołań dla małego $n$ i policz węzły.
4. **Zostaw najszybciej rosnący składnik, wyrzuć stałe** → odpowiedź $O(\ldots)$.
5. **Sprawdź jednostki:** jeżeli $n$ to liczba cyfr, a pętla kręci się „wartość liczby” razy → $O(10^n)$.

### Jak określić złożoność problemu

1. Zrozum, **co jest wynikiem** — sformułuj problem jak najprościej (może jest trik, np. wystarczy policzyć elementy).
2. Wymyśl **najszybszy algorytm** i policz jego złożoność (przepis wyżej).
3. Sprawdź **dolne ograniczenie**: czy trzeba przeczytać wszystkie dane? Jeśli tak, nie zejdziesz poniżej $O(n)$.
4. Odpowiedź = złożoność najlepszego algorytmu (np. $O(n)$).

## 7.9. Zadania z dawnych testów

### Test 2025-12-19, zad. 2 — problem podziału jednorodnego ciągu

> Problem podziału jednorodnego ciągu liczb jest zdefiniowany następująco: dany jest ciąg $C$ złożony z $n$ **takich samych** liczb naturalnych (na wejściu jest lista $n$ liczb), np. dla $n=4$: `33 33 33 33`. Czy ciąg $C$ można podzielić na dwie równe części, tzn. czy istnieją ciągi $A$, $B$ takie, że: $A$, $B$ są zbudowane z elementów $C$; łączna suma elementów $A$ i $B$ jest równa sumie elementów $C$; suma elementów $A$ jest równa sumie elementów $B$? Korzystając z notacji O() opisz pesymistyczną złożoność obliczeniową tego problemu.

**Odpowiedź: $O(n)$.**

Rozwiązanie:

1. **Rozpoznaj przebranie.** To jest problem podziału z wykładu (trudny, brak algorytmu wielomianowego), ale z bardzo specjalnymi danymi: wszystkie liczby są równe, np. $x$.
2. **Co naprawdę trzeba policzyć?** Jeśli $A$ ma $k$ elementów, a $B$ ma $n-k$, to sumy są $kx$ i $(n-k)x$. Równe ⇔ $k = n-k$ ⇔ $n = 2k$ ⇔ **$n$ jest parzyste**. (Dla $n=4$: `33 33 | 33 33` — tak; dla $n=3$ — nie. Gdyby $x=0$, odpowiedź zawsze „tak”, ale to nic nie zmienia w złożoności.)
3. **Algorytm:** wczytaj listę, policz jej elementy, sprawdź `n % 2 == 0`. Liczenie elementów to jeden obrót na element → $O(n)$.
4. **Dolne ograniczenie:** żeby wiedzieć, ile jest liczb, trzeba je przeczytać — $n$ kroków. Szybciej się nie da.
5. Złożoność problemu = złożoność najlepszego algorytmu = **$O(n)$**.

> **Uwaga!** Pułapki: (a) „to problem podziału, więc $O(2^n)$” — nie, bo pytają o *ten* problem, a on ma prosty trik; (b) „$O(1)$, bo wystarczy sprawdzić parzystość” — nie, bo $n$ trzeba najpierw poznać, czytając całe wejście.

### Test 2023-12-21 (A i B), zad. 3a — liczba cyfr

> Za pomocą notacji „duże O” opisz — w możliwie najprostszy sposób — liczbę cyfr dziesiętnych, $n$, potrzebnych do zapisania liczby naturalnej $K$.

**Odpowiedź: $n$ jest $O(\log K)$.**

Uzasadnienie (jak u prowadzącego):

- *Na skróty:* większa liczba nie ma mniej cyfr. Największa liczba $n$-cyfrowa to $10^n-1$. Liczba $K$ potrzebuje więc nie więcej niż $1+\log_{10} K$ cyfr → $O(\log K)$.
- *Formalnie:* $K$ ma $n$ cyfr ⇔ $10^{n-1} \le K < 10^n$. Stąd $n-1 \le \log_{10}K$, czyli $n\le 1+\log_{10}K = \log_{10}(10K)$. Dla $K\ge10$ jest $10K\le K^2$, więc $n\le 2\log_{10}K$ — warunek definicji z $C=2$. Zatem $n$ jest $O(\log_{10}K)$, prościej $O(\log K)$.

Przykład: $K=2026$ → $\log_{10}2026\approx3{,}3$ → 4 cyfry.

### Test 2023-12-21 (A i B), zad. 3b — NWD przez odejmowanie

> Dana jest funkcja w Pythonie:
> ```python
> def GCD(a, b):
>     while a != b:
>         if a > b: a -= b
>         else:     b -= a
>     return a
> ```
> Zakładając, że danymi wejściowymi są liczby naturalne dodatnie i każda z nich ma maksymalnie $n$ cyfr dziesiętnych, opisz — w możliwie najprostszy sposób — złożoność czasową najgorszego przypadku funkcji `GCD` w zależności od $n$. Skorzystaj z notacji „duże O”.

**Odpowiedź: $O(10^n)$.**

Rozwiązanie:

1. `GCD` liczy największy wspólny dzielnik (NWD, ang. *greatest common divisor*), odejmując mniejszą liczbę od większej, aż będą równe. Np. `GCD(12, 18)`: $(12,18)\to(12,6)\to(6,6)$ → wynik 6 po 2 obrotach.
2. **Najgorszy przypadek:** jeden argument równy **1**. Wtedy każdy obrót odejmuje tylko 1: `GCD(1, 999)` robi **998** obrotów (sprawdzone licznikiem), `GCD(100, 1)` — 99. Liczba obrotów ≈ wartość drugiego argumentu.
3. Liczba $n$-cyfrowa ma wartość od $10^{n-1}$ do $10^n-1$. Najgorzej: `GCD(1, 10^n − 1)` → $10^n-2$ obrotów.
4. Złożoność względem **liczby cyfr** $n$: **$O(10^n)$** — wykładnicza!

> **Uwaga!** Odpowiedź $O(a+b)$ albo $O(\max(a,b))$ jest prawdziwa, ale **nie odpowiada na pytanie** — pytano „w zależności od $n$” (liczby cyfr). Tu cały sens zadania: algorytm „liniowy względem wartości” jest **wykładniczy względem rozmiaru danych**.

### Test 2024-12-19 A, zad. 5 — minimum na max-kopcu

> Załóżmy, że sterta typu max-heap jest zaimplementowana za pomocą tablicy `v` i zmienna `Last` wskazuje ostatni element (tak jak na wykładzie). Oto funkcja w C, która w dość inteligentny sposób znajduje minimalny element na tego typu stercie:
> ```c
> int Min(int v[], int Last){
>     int i, min, Left = 1;
>     while (Left*2 <= Last) Left *= 2;
>     /* Left = lewy liść */
>     min = v[Left];
>     for (i = Left; i <= Last; i += 1){
>         if (v[i] < min)
>             min = v[i];}
>     return min;}
> ```
> Opisz złożoność czasową tej funkcji za pomocą notacji duże O, przyjmując, że argumentem jest liczba elementów na stercie określona wartością parametru `Last`.

**Odpowiedź: $O(\mathit{Last})$** (oficjalnie uznawane także $O(\mathit{Last}/2)$, $O(0{,}5\cdot \mathit{Last})$ — to to samo).

Rozwiązanie:

1. **Pętla `while`** podwaja `Left`: 1, 2, 4, 8, … dopóki `Left*2 <= Last`. To ok. $\log_2 \mathit{Last}$ obrotów → $O(\log \mathit{Last})$. Na końcu `Left` = pierwszy indeks najniższego poziomu (najbardziej lewy liść).
2. **Pętla `for`** przegląda indeksy od `Left` do `Last`, czyli najniższy poziom drzewa. Na najniższym poziomie jest nawet połowa wszystkich węzłów — liczba obrotów $\mathit{Last}-\mathit{Left}+1$ to nawet ok. $\mathit{Last}/2$ → $O(\mathit{Last})$.
3. Obie pętle jedna po drugiej: $O(\max(\log \mathit{Last}, \mathit{Last})) = O(\mathit{Last})$.

Przykład: `Last = 20` → `while` obraca się 4 razy (`Left` = 2, 4, 8, 16), `for` 5 razy (indeksy 16…20). Dla `Last = 31` `for` obróciłby się 16 razy (prawie połowa).

> **Uwaga!** Pułapka: „przecież funkcja jest *inteligentna*, patrzy tylko na liście, więc $O(\log n)$” — nie. Pętla podwajająca jest logarytmiczna, ale liści jest liniowo wiele. „Połowa” to stały współczynnik $\tfrac12$ — pomijamy go.

## 7.10. Typowe błędy i pułapki

- **Mylenie „względem czego”.** Pętla wykonująca się $K$ razy to $O(K)$ względem wartości, ale $O(10^n)$ względem liczby cyfr $n$. Czytaj, co jest argumentem.
- **Pozostawianie stałych:** nie pisz $O(2n)$, $O(n/2)$, $O(3n^2+n)$ — pisz $O(n)$, $O(n^2)$ (choć prowadzący uznał $O(\mathit{Last}/2)$, najbezpieczniej podać najprostszą postać).
- **Złożoność za duża:** $O(n^2)$ zamiast $O(n)$ to też błąd, gdy pytają o „możliwie najprostszy”, czyli najdokładniejszy opis.
- **Zagnieżdżona ≠ zawsze $n^2$.** Jeśli wewnętrzna pętla robi stałą liczbę obrotów (np. 3), całość jest $O(n)$. Jeśli wewnętrzna podwaja — $O(n\log n)$. Jeśli zewnętrzna dzieli $n$ na pół, a wewnętrzna idzie do $i$ — $n+\frac n2+\frac n4+\dots<2n$ → $O(n)$.
- **Problem ≠ program.** O złożoność problemu pytamy o **najlepszy** algorytm — nie analizuj programu naiwnego, szukaj triku.
- **Problem nie może być szybszy niż czytanie danych** — jeśli odpowiedź zależy od całego wejścia, to co najmniej $O(n)$, nie $O(1)$.
- **Najgorszy, nie najlepszy przypadek.** `break` w pętli może skończyć ją od razu, ale pesymistycznie się nie wykonuje.
- **Podstawa logarytmu nie ma znaczenia**, ale logarytm i liczba cyfr — mają: liczba cyfr $K$ to $O(\log K)$, nie $O(K)$.

## 7.11. Ściąga

| Konstrukcja | Złożoność |
|---|---|
| stała liczba instrukcji (np. `push`, `pop`) | $O(1)$ |
| pętla `i *= 2` / `i //= 2` do $n$ | $O(\log n)$ |
| pętla `k //= 10` — liczba cyfr liczby $K$ | $O(\log K)$ |
| pętla do $n$ | $O(n)$ |
| pętla do $n$ × pętla podwajająca | $O(n\log n)$ |
| dwie zagnieżdżone pętle do $n$ (też „trójkątne”) | $O(n^2)$ |
| pętle jedna po drugiej $O(f)$, $O(g)$ | $O(\max(f,g))$ |
| rekurencja z dwoma wywołaniami $n-1$ (lub $n-1$ i $n-2$) | $O(2^n)$ |
| rekurencja jedno wywołanie $n-1$ / $n/2$ | $O(n)$ / $O(\log n)$ |
| wszystkie permutacje | $O(n!)$ |
| kopiec: `Insert`, `TakeMax` | $O(\log n)$ |
| heapsort / selection sort | $O(n\log n)$ / $O(n^2)$ |
| liczba cyfr $K$ / wartość liczby $n$-cyfrowej | $O(\log K)$ / $O(10^n)$ |
| NWD przez odejmowanie, $n$ cyfr | $O(10^n)$ |
| problem jednorodnego podziału (Test 2025) | $O(n)$ |
| problem stopu | nierozstrzygalny |

Hierarchia: $1 < \log n < n < n\log n < n^2 < n^3 < 2^n < 10^n < n!$. Definicja: $f$ jest $O(g)$ ⇔ istnieje $C$: $f(x)\le C\cdot g(x)$ dla prawie wszystkich $x$.

## 7.12. Trening

Dokładne liczby sprawdzone skryptami `_work/check/07/trening/liczniki.py` (Python) i `t2_heap.c` (C).

### Rozgrzewka

**Zadanie 1.** Ile razy wykona się `s += i` dla `n = 10`? Jaka jest złożoność?

```python
s = 0
for i in range(n):
    s += i
```

<details><summary>Rozwiązanie</summary>

`range(n)` daje `0, 1, …, n-1` — $n$ wartości. Dla $n=10$: **10 razy**. Złożoność **$O(n)$**.

</details>

**Zadanie 2.** Ile razy wykona się `c += 1` dla `n = 5`? Złożoność?

```python
for i in range(n):
    for j in range(n):
        c += 1
```

<details><summary>Rozwiązanie</summary>

Zewnętrzna pętla: 5 obrotów, w każdym wewnętrzna: 5 obrotów → $5\cdot5=$ **25**. Ogólnie $n^2$ → **$O(n^2)$**.

</details>

**Zadanie 3.** Ile razy obróci się pętla dla `n = 100`, a ile dla `n = 64`? Złożoność?

```python
i = 1
while i < n:
    i *= 2
```

<details><summary>Rozwiązanie</summary>

| obrót | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| `i` po obrocie | 2 | 4 | 8 | 16 | 32 | 64 | 128 |

Dla $n=100$: warunek `i < 100` fałszywy dopiero przy `i = 128` → **7 obrotów**. Dla $n=64$: przy `i = 64` warunek `64 < 64` fałszywy → **6 obrotów** ($\log_2 64=6$). Złożoność **$O(\log n)$**.

</details>

**Zadanie 4.** Uprość: (a) $3n^2+100n+7$, (b) $500$, (c) $n + \log_2 n$, (d) $2^n + n^5$, (e) $\frac{n(n+1)}{2}$, (f) $4n\log_2 n + 10n$.

<details><summary>Rozwiązanie</summary>

Zostaw najszybciej rosnący składnik, usuń stałą: (a) $O(n^2)$, (b) $O(1)$, (c) $O(n)$, (d) $O(2^n)$ — wykładnicza „wygrywa” z każdym wielomianem, (e) $\frac12n^2+\frac12n$ → $O(n^2)$, (f) $O(n\log n)$.

</details>

**Zadanie 5.** Uporządkuj od najwolniej do najszybciej rosnącej: $n!$, $n^2$, $\log n$, $2^n$, $n\log n$, $1$, $10^n$, $n$.

<details><summary>Rozwiązanie</summary>

$1 < \log n < n < n\log n < n^2 < 2^n < 10^n < n!$.

</details>

**Zadanie 6.** Jaka jest złożoność funkcji (lista `a` ma $n$ elementów)?

```python
def f(a):
    return a[0] + a[len(a)-1]
```

<details><summary>Rozwiązanie</summary>

Stała liczba operacji, niezależnie od $n$ (jak `push` z wykładu) → **$O(1)$**.

</details>

### Poziom testu

**Zadanie 7.** Ile razy wykona się `c += 1` dla `n = 10`? Złożoność?

```python
for i in range(n):
    for j in range(i):
        c += 1
```

<details><summary>Rozwiązanie</summary>

Dla `i = 0` wewnętrzna pętla 0 obrotów, `i = 1` — 1, …, `i = 9` — 9. Suma $0+1+\dots+9 = \frac{9\cdot10}{2}=$ **45**. Ogólnie $\frac{n(n-1)}2$ → **$O(n^2)$**.

</details>

**Zadanie 8.** Ile razy wykona się `c++` dla `n = 16`, a ile dla `n = 10`? Złożoność?

```c
for (i = 0; i < n; i++)
    for (j = 1; j < n; j *= 2)
        c++;
```

<details><summary>Rozwiązanie</summary>

Wewnętrzna pętla: `j` = 1, 2, 4, 8 (dla `n = 16`: przy 16 warunek fałszywy) → 4 obroty. Zewnętrzna: 16 obrotów. Razem $16\cdot4=$ **64**. Dla `n = 10`: `j` = 1, 2, 4, 8 → 4 obroty, razem $10\cdot4=$ **40**. Złożoność **$O(n\log n)$**.

</details>

**Zadanie 9.** Ile razy łącznie wykona się `c += 1` dla `n = 10`? Złożoność?

```python
for i in range(n):
    c += 1
for j in range(n*n):
    c += 1
```

<details><summary>Rozwiązanie</summary>

Pętle **jedna po drugiej** (nie zagnieżdżone): $10 + 100 =$ **110**. $O(\max(n, n^2)) =$ **$O(n^2)$**.

</details>

**Zadanie 10.** Ile obrotów zrobi pętla dla `k = 2026`, a ile dla `k = 100000`? Opisz złożoność (a) względem wartości $k$, (b) względem liczby cyfr $d$ liczby $k$.

```python
while k > 0:
    k //= 10
```

<details><summary>Rozwiązanie</summary>

Każdy obrót „odcina” ostatnią cyfrę: 2026 → 202 → 20 → 2 → 0 — **4 obroty**; 100000 ma 6 cyfr → **6 obrotów**. (a) $O(\log k)$; (b) $O(d)$ — liniowo względem liczby cyfr.

</details>

**Zadanie 11.** Ile razy zostanie wywołana funkcja `f` (licząc pierwsze wywołanie) dla `f(4)`? Złożoność?

```python
def f(n):
    if n == 0: return 1
    return f(n-1) + f(n-1)
```

<details><summary>Rozwiązanie</summary>

Każde wywołanie z $n>0$ robi dwa wywołania z $n-1$. Poziomy drzewa: `f(4)` — 1, `f(3)` — 2, `f(2)` — 4, `f(1)` — 8, `f(0)` — 16. Razem $1+2+4+8+16 = 31 = 2^5-1$. Ogólnie $2^{n+1}-1$ → **$O(2^n)$**. (Pułapka: to samo da się policzyć jako `2*f(n-1)` — jedno wywołanie, $O(n)$; ale ten kod tak nie robi.)

</details>

**Zadanie 12.** Ile razy zostanie wywołana `g` dla `g(64)`, a ile dla `g(100)`? Złożoność?

```python
def g(n):
    if n <= 1: return
    g(n // 2)
```

<details><summary>Rozwiązanie</summary>

`g(64)` → 32 → 16 → 8 → 4 → 2 → 1: **7 wywołań**. `g(100)` → 50 → 25 → 12 → 6 → 3 → 1: też **7**. Złożoność **$O(\log n)$**.

</details>

**Zadanie 13.** Ile wywołań funkcji `F` nastąpi przy obliczaniu `F(6)` (z pierwszym włącznie)? Jaka jest wartość `F(6)`? Złożoność liczby wywołań?

```python
def F(n):
    if n < 2: return 1
    else: return F(n-1) + F(n-2)
```

<details><summary>Rozwiązanie</summary>

Liczba wywołań $W(n) = 1 + W(n-1) + W(n-2)$, $W(0)=W(1)=1$:

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| $F(n)$ | 1 | 1 | 2 | 3 | 5 | 8 | 13 |
| $W(n)$ | 1 | 1 | 3 | 5 | 9 | 15 | 25 |

**25 wywołań**, `F(6) = 13`. Złożoność **$O(2^n)$** (wykładnicza).

</details>

**Zadanie 14.** Problem: „Dany jest ciąg $n$ liczb całkowitych. Czy jest w nim zero?” Opisz pesymistyczną złożoność problemu.

<details><summary>Rozwiązanie</summary>

Algorytm: przeglądaj elementy, zatrzymaj się na zerze. Najgorszy przypadek: zera nie ma (albo jest na końcu) — trzeba obejrzeć wszystkie $n$. Szybciej się nie da: nieobejrzany element mógłby być zerem. **$O(n)$**.

</details>

**Zadanie 15.** Problem: „Dany jest ciąg $n$ liczb, z których każda jest równa 0 albo 1. Czy da się go podzielić na dwa ciągi o równych sumach (każdy element trafia do dokładnie jednego)?” Opisz pesymistyczną złożoność problemu.

<details><summary>Rozwiązanie</summary>

Wygląda jak trudny problem podziału — ale zera nic nie zmieniają, a jedynki trzeba podzielić po równo. Odpowiedź „tak” ⇔ **liczba jedynek jest parzysta**. Algorytm: policz jedynki w jednym przejściu → $O(n)$. Trzeba przeczytać wszystkie elementy (każdy może zmienić parzystość) → nie szybciej. **$O(n)$** (nie $O(2^n)$!).

</details>

**Zadanie 16.** Ile odejmowań wykona `GCD(1, 999)` z Testu 2023 zad. 3b, a ile `GCD(12, 18)`? A ile `GCD(99, 99)`?

<details><summary>Rozwiązanie</summary>

- `GCD(1, 999)`: za każdym razem `b -= 1`, aż `b = 1`: $999-1=$ **998** odejmowań.
- `GCD(12, 18)`: $(12,18)\to(12,6)\to(6,6)$ — **2**.
- `GCD(99, 99)`: `a != b` od razu fałszywe — **0**.

Najgorzej jest, gdy jeden argument to 1 — stąd $O(10^n)$ względem liczby cyfr.

</details>

**Zadanie 17.** Funkcja sprawdza, czy $K$ jest liczbą pierwszą:

```python
def pierwsza(K):
    for d in range(2, K):
        if K % d == 0: return False
    return K > 1
```

Opisz pesymistyczną złożoność względem liczby cyfr $n$ liczby $K$.

<details><summary>Rozwiązanie</summary>

Najgorszy przypadek: $K$ pierwsza — pętla przechodzi wszystkie $d$ od 2 do $K-1$, ok. $K$ obrotów. $K$ $n$-cyfrowe ma wartość do $10^n-1$ → **$O(10^n)$**. (Względem wartości $K$ byłoby $O(K)$ — ale pytają o cyfry.)

</details>

**Zadanie 18.** Liczba $K$ jest zapisywana w systemie **dwójkowym**. Ile bitów potrzeba dla $K=1000$? Opisz liczbę bitów w notacji O.

<details><summary>Rozwiązanie</summary>

$2^9=512 \le 1000 < 1024=2^{10}$ → **10 bitów** (`1111101000`). Liczba bitów to $\lfloor\log_2K\rfloor+1$ → **$O(\log K)$** — tak samo jak cyfr dziesiętnych, bo podstawa logarytmu nie ma znaczenia.

</details>

**Zadanie 19.** Ile razy obróci się pętla `while`, a ile pętla `for` w funkcji `Min` z Testu 2024 zad. 5 dla `Last = 20`? A dla `Last = 11`?

<details><summary>Rozwiązanie</summary>

`Last = 20`: `Left` = 1 → 2 → 4 → 8 → 16 (dalej $32 > 20$): **4** obroty `while`; `for` dla `i` = 16…20: **5** obrotów.
`Last = 11`: `Left` → 2 → 4 → 8 ($16>11$): **3** obroty; `for` `i` = 8…11: **4** obroty.
Złożoność $O(\mathit{Last})$.

</details>

**Zadanie 20.** Do max-kopca z 11 elementami (tablica `V[1..11]`, jak na wykładzie) wstawiamy element większy od wszystkich. Ile zamian z ojcem nastąpi? Jaka jest złożoność `Insert` dla kopca z $n$ elementami?

<details><summary>Rozwiązanie</summary>

Nowy element ląduje w `V[12]`. Ojcowie: $12\to6\to3\to1$ (dzielenie całkowite przez 2). Przy każdym kroku jest większy od ojca → **3 zamiany**, kończy w korzeniu. To wysokość drzewa ($8\le12\le15$ → $h=3$). Ogólnie $O(\log n)$. (Sprawdzone programem `t2_heap.c`.)

</details>

### Trudniejsze

**Zadanie 21.** Ile razy wykona się `c += 1` dla `n = 16`? Złożoność?

```python
i = n
while i > 0:
    for j in range(i):
        c += 1
    i //= 2
```

<details><summary>Rozwiązanie</summary>

`i` = 16, 8, 4, 2, 1 → $16+8+4+2+1 =$ **31**. Ogólnie $n + \frac n2 + \frac n4 + \dots < 2n$ → **$O(n)$**. Pułapka: „pętla logarytmiczna × pętla liniowa = $O(n\log n)$” — to tylko ograniczenie z góry, a dokładnie jest $O(n)$, bo wewnętrzna pętla się skraca.

</details>

**Zadanie 22.** Ile razy wykona się `c += 1` dla `n = 10`? Złożoność?

```python
for i in range(n):
    for j in range(i, i + 3):
        c += 1
```

<details><summary>Rozwiązanie</summary>

Wewnętrzna pętla zawsze ma 3 obroty (`i`, `i+1`, `i+2`). Razem $3n =$ **30** → **$O(n)$**. Zagnieżdżenie nie oznacza automatycznie $n^2$.

</details>

**Zadanie 23.** Ile razy wykona się `c += 1` w wywołaniu `h(10)`? Złożoność?

```python
def h(n):
    global c
    if n == 0: return
    for i in range(n):
        c += 1
    h(n - 1)
```

<details><summary>Rozwiązanie</summary>

`h(10)` robi 10, `h(9)` — 9, …, `h(1)` — 1. Suma $\frac{10\cdot11}2=$ **55**. Ogólnie $\frac{n(n+1)}2$ → **$O(n^2)$**.

</details>

**Zadanie 24.** Program wypisuje wszystkie ustawienia (permutacje) $n$ różnych liter. Ile wierszy wypisze dla $n=5$? Złożoność?

<details><summary>Rozwiązanie</summary>

Pierwszą literę wybieramy na 5 sposobów, drugą na 4, … → $5! = 120$ wierszy. Złożoność **$O(n!)$** (por. wykład: $C(26)\approx 12{,}8$ mld lat).

</details>

**Zadanie 25.** Liczba $k$ ma w zapisie dwójkowym $b$ bitów. Ile obrotów zrobi pętla dla $k = 255$ ($b=8$)? Złożoność względem $b$?

```python
while k > 0:
    k -= 1
```

<details><summary>Rozwiązanie</summary>

Pętla robi dokładnie $k$ obrotów: **255**. Liczba $b$-bitowa ma wartość do $2^b-1$ → **$O(2^b)$**. (Dla liczby cyfr dziesiętnych byłoby $O(10^n)$ — jak w NWD.)

</details>

**Zadanie 26.** Czy da się napisać funkcję w Pythonie, która dla dowolnego programu odpowie, czy ten program kiedyś się zatrzyma? Uzasadnij jednym zdaniem.

<details><summary>Rozwiązanie</summary>

**Nie** — problem stopu jest nierozstrzygalny (Turing, 1936). Gdyby `WillHalt` istniała, program `while WillHalt(prog): pass` robiłby zawsze odwrotnie, niż ona przewiduje — sprzeczność.

</details>
