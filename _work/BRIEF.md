# Wspólne wytyczne dla autorów (subagentów) — WDI

Projekt: materiały do nauki na **test indywidualny z „Wprowadzenia do informatyki” (WDI)**, prof. Jerzy Nawrocki,
Politechnika Poznańska, 1. rok. Test obejmuje **tematy 1–9** wykładu (pliki PDF 1–9), termin ok. 16.12.2026.
**AWK i semafory/współbieżność NIE wchodzą** (były na testach 2022–2024, ale nie ma ich w wykładach 1–9) — pomijaj je.
Odbiorca: student, który **nie zna tematu wcale**. Cel: po przeczytaniu notatek i obejrzeniu animacji ma zdać test
na ~90% (może mieć notatki obok). Najważniejsze: **prostota i 100% poprawność merytoryczna**.

Folder projektu: `/home/user/WDI/`

## Jak wygląda test (to jest najważniejsza informacja — ucz pod to!)

Test = ok. 7 zadań otwartych po ~10 pkt. Prawie każde zadanie to **„jaki będzie wynik działania programu?”** albo
**„jakie dane wejściowe dały taki wynik?”** — trzeba ręcznie prześledzić kod. Przykładowe typy (test z 19.12.2025):
1. Python: rekurencja + funkcja przekazana jako parametr → wynik `print`.
2. Złożoność obliczeniowa problemu/funkcji w notacji O().
3. Asembler 8086: `push/pop/mov/mul/add`… → jaka była wartość rejestru (hex).
4. C: `union { float x; unsigned char y[4]; }` → bajty IEEE 754 → jaka liczba na wejściu.
5. C: wskaźniki (`*x`, `&A`, `scanf("%d", y)`), dzielenie całkowite → jakie wejście dało wynik.
6. Python `re.search` z wyrażeniami regularnymi → ile napisów pasuje.
7. Układ cyfrowy z przerzutnikami D i wykresem czasowym → wartość wyjść w chwili t.
Wcześniejsze lata: tablice prawdy bramek (także bramki Toffoli), multipleksery, `call/ret` i rejestr SP,
sterta (kopiec) i licznik operacji, „ile kroków” pętli, NWD przez odejmowanie i O(10^n), Horner.

Wszystkie dawne testy (z odpowiedziami, część z uzasadnieniami prowadzącego) są w `testy/` (PDF — czytaj narzędziem
Read; rysunki układów są tylko na obrazach) oraz jako tekst w `_work/txt/zerowka_*.txt`, `_work/txt/egzamin_*.txt`,
`_work/txt/Test-Wdi-2026-CLEAR.txt`. **Uzasadnienia prowadzącego** (`*Explain*`, `*Justification*`) pokazują jego
sposób myślenia i notację — trzymaj się jej.

## PRIORYTET: ZADANIA (wymaganie użytkownika)

Użytkownik chce przede wszystkim **ćwiczyć na zadaniach**. Teoria ma być zwięzła, ale kompletna (od zera), a **główna
objętość rozdziału to zadania**: wszystkie dawne zadania z tematu rozwiązane krok po kroku + **dużo nowych zadań
treningowych** (patrz pkt 7 części A) w dokładnie takim stylu, jak na teście (kod → „jaki wynik?” oraz odwrotnie
„jakie wejście dało taki wynik?”, „jaka była wartość rejestru?”, „ile napisów pasuje?”, „jaka wartość wyjść w chwili t?”).
Każde nowe zadanie musi mieć jednoznaczną odpowiedź sprawdzoną obliczeniowo (uruchomionym kodem / symulatorem).

## Materiały źródłowe

- Wykłady (PDF, po angielsku): `/home/user/WDI/1-...pdf` … `9-...pdf`. **Uwaga: nazwy plików nie pokrywają się
  z treścią** — każdy plik zaczyna się powtórką poprzedniego wykładu („Repetitio est mater studiorum”), a tytuł pliku
  bywa mylący (np. `4-OOP-Part 1` to w większości podprogramy/stos). Zakres stron dla Twojego tematu masz w zadaniu.
- **Slajdy jako osobne obrazy w wysokiej rozdzielczości:** `_work/slides/W<nr pliku>/s<strona PDF>_<nr slajdu na stronie>.png`
  (np. `_work/slides/W3/s05_2.png` = plik 3, strona 5, slajd 2; kolejność slajdów na stronie: od lewej do prawej, od góry).
  Czytaj je narzędziem Read — kod, schematy i tabele są czytelne. Tekst wyciągnięty z PDF: `_work/txt/<plik>.txt`
  (szybki podgląd; gubi rysunki i formatowanie).

## Narzędzia do weryfikacji (OBOWIĄZKOWE — każdy wynik musi być sprawdzony obliczeniowo)

- **C:** `gcc` (Linux x86-64, little-endian — tak jak na wykładzie). Kompiluj i uruchamiaj każdy program z notatek/animacji
  (`gcc -o /tmp/x plik.c && /tmp/x <<< "dane"`; binarek nie zostawiaj w repozytorium).
- **Python:** `python3` (3.13). Uruchamiaj każdy fragment.
- **Asembler:** `python3 /home/user/WDI/_work/tools/asm_sim.py plik.asm --trace [--set bx=5]`
  — symulator podzbioru 8086 zgodny z konwencjami wykładu (push/pop = 2 bajty, call/ret = 4 bajty, stos rośnie w dół,
  `mul`/`div` przez DX:AX, `printReg`, `return0`, `_start:`). Sprawdzony na wszystkich zadaniach z asemblera z dawnych
  testów (wyniki zgodne z oficjalnymi). Z Pythona: `from asm_sim import run; out, regs = run(src, init={"bx": 5})`.
- **IEEE 754:** `python3 -c "import struct; print(struct.pack('<f', 0.15625).hex())"` itp.
- Pliki robocze do sprawdzania trzymaj w `_work/check/<NN>/` (Twój numer tematu). Nie zaśmiecaj innych katalogów.
  W `_work/check/<NN>/` mogą już leżeć skrypty z poprzedniej (przerwanej) sesji — możesz z nich korzystać, ale ufaj tylko
  temu, co sam uruchomisz.
- Nie wykonuj `git commit`/`git push` — robi to koordynator.

## Część A — rozdział notatek (Markdown)

Plik: `/home/user/WDI/_work/notatki_src/NN-temat.md` (NN i nazwa podane w zadaniu).

Struktura rozdziału (trzymaj się jej):
1. `# N. Tytuł tematu` + 2–3 zdania „o co tu chodzi i jakie zadania z tego bywają na teście”.
2. Sekcje `##` z teorią: **każde pojęcie** = definicja prostymi słowami → intuicja/analogia → szczegóły/zapis →
   mały przykład z kodem i **wynikiem** (sprawdzonym!). Zero skrótów myślowych; każdy symbol, instrukcja i operator
   wyjaśniony przy pierwszym użyciu. Pojęcia angielskie ze slajdów podawaj z polskim odpowiednikiem
   („stos (ang. *stack*)”).
3. **Przepisy krok po kroku** („Jak rozwiązać zadanie typu X”) — numerowane kroki, np. „jak śledzić asembler tabelką
   rejestrów”, „jak odczytać liczbę z bajtów IEEE 754”, „jak liczyć wywołania rekurencyjne drzewkiem”.
4. **Zadania z dawnych testów z tego tematu** — każde (wszystkie, które dotyczą Twojego tematu!) przepisane i rozwiązane
   krok po kroku z komentarzem *dlaczego*, z podaniem źródła („Test 2025-12-19, zad. 3”). Zgodność z oficjalną
   odpowiedzią obowiązkowa — jeśli wychodzi Ci inaczej, sprawdź jeszcze raz i opisz rozbieżność w raporcie.
5. **Typowe błędy / pułapki** (np. `/` vs `//`, dzielenie całkowite w C, kolejność bajtów little-endian, `mul` zeruje/ustawia DX…).
6. **Ściąga** — tabela/lista najważniejszych faktów z rozdziału (do szybkiego zerknięcia na teście).
7. **Trening — 20–30 NOWYCH zadań** w stylu testu, podzielonych na poziomy: `### Rozgrzewka` (5–8 prostych, jedno pojęcie
   na raz), `### Poziom testu` (10–15, jak prawdziwe zadania, różne warianty i pułapki), `### Trudniejsze` (4–6).
   Każde z odpowiedzią i **rozwiązaniem krok po kroku** (tabelka śledzenia / rachunek — nie samo „Odp.: 5”) schowanym w
   `<details><summary>Rozwiązanie</summary>` … `</details>` (po `<summary>…</summary>` zostaw pustą linię, żeby Markdown działał).
   Każda odpowiedź sprawdzona przez uruchomienie kodu (zapisz skrypty sprawdzające w `_work/check/NN/trening/`).
   Zadania mają ćwiczyć dokładnie te umiejętności, które są na teście, i pokrywać typowe pułapki.

Formatowanie (budowane do HTML przez markdown-it + KaTeX + highlight.js):
- Kod w blokach z językiem: ` ```c `, ` ```cpp `, ` ```python `, ` ```asm `, ` ```awk `, ` ```text `.
  Kod inline w backtickach — **obowiązkowo dla wszystkiego, co zawiera `$`** (AWK `$1`, regex `^...$`), bo `$` poza kodem
  jest traktowany jako wzór matematyczny.
- Wzory (gdy potrzebne): LaTeX inline `$...$`, blokowe `$$...$$` w osobnych liniach. Nie używaj `\[ \]`.
- Callouty jako cytaty z etykietą w pierwszej linii: `> **Definicja.** ...`, `> **Intuicja.** ...`, `> **Uwaga!** ...`,
  `> **Wzór.** ...`, `> **Przykład.** ...`, `> **Na teście.** ...`, `> **Wskazówka.** ...`, `> **Zapamiętaj.** ...`
- Tabele Markdown (tablice prawdy, śledzenie rejestrów/zmiennych krok po kroku — bardzo przydatne!). Bez HTML poza `<details>`.
- Rysunki: `![opis](img/NN-nazwa.png)`, pliki w `_work/notatki_src/img/` z prefiksem Twojego numeru. Generuj je sam
  (matplotlib; dla układów logicznych **schemdraw** jest zainstalowany: `schemdraw.logic` ma bramki AND/OR/NOT/NAND/XOR,
  a `schemdraw.logic.TimingDiagram` rysuje przebiegi czasowe). Białe/jasne tło, czytelne. Wycinki slajdów
  (`_work/slides/...`) tylko gdy naprawdę trzeba (np. rysunek układu z testu) — z podpisem „rysunek z testu/wykładu”.
- W miejscu, gdzie pasuje film, wstaw osobną linię: `@[video](NN-temat.mp4)` (nazwa pliku Twojej animacji).
- Język: polski, poprawna terminologia (przerzutnik, multiplekser, rejestr, stos, wskaźnik, przekazywanie przez wartość/
  przez referencję, sterta/kopiec, złożoność pesymistyczna, cecha i mantysa, wyrażenie regularne…).
- Długość: tyle, ile trzeba — zwykle 900–1800 linii Markdown, z czego **ponad połowa to zadania z rozwiązaniami**.
  Pisz przyjaźnie, krótkimi zdaniami. Lepiej więcej przykładów i zadań niż więcej teorii.

Jeśli slajd prowadzącego ma błąd/literówkę (zdarzają się — prowadzący sam publikował listy poprawek) — pisz poprawnie i
dodaj krótką uwagę „na slajdzie jest X, poprawnie jest Y”. Trzymaj się notacji prowadzącego.

## Część B — animacja z lektorem

Silnik: `/home/user/WDI/_work/mdanim.py` — **przeczytaj docstring na górze pliku** (elementy: Text, Tex,
Table, Box, Image, Figure, Row, Spacer, **Code**; operacje kroku: add/remove/update/highlight/clear/pause/sub).
Przykład: `_work/anim_src/00_demo.py` (śledzenie asemblera strzałką + komentarze ze stanem rejestrów; kod obok siebie).
Lektor = darmowy neuronowy głos offline **Piper** (model pl_PL-darkman-medium, fonetyzacja przez espeak-ng), generowany
automatycznie z pola `say` (z cache). Angielskie słowa czyta po polsku — dlatego pisz je w `say` fonetycznie. Ekran 1280×720, treść zaczyna się na y≈118.

Skrypt: `/home/user/WDI/_work/anim_src/NN_temat.py` → uruchom `python3 _work/anim_src/NN_temat.py`
z katalogu projektu (render trwa ok. 1–3 minut). Wynik: `animacje/NN-temat.mp4`
+ napisy `.srt` + podgląd klatek `animacje/_podglad/NN-temat/krokXXX.png`.

Wymagania:
- Długość ok. **4–6 minut**. Krótko i zrozumiale: najpierw idea (intuicja, obrazek), potem kluczowe reguły, potem
  **pełne rozwiązanie zadania w stylu testu krok po kroku** (najlepiej prawdziwego zadania z dawnego testu z Twojego
  tematu — pokaż kod, śledź go strzałką/podświetleniem, stan zmiennych/rejestrów w tabelce lub `notes=`), na koniec
  1–2 zdania podsumowania („zapamiętaj: …”).
- Narracja (`say`): pisana **do czytania na głos** — słowami, nie symbolami! Żadnych `→ ∧ ² Σ * / % & [] {}` itp.
  w `say`; żadnych nawiasów i skrótów („np.” → „na przykład”). Krótkie zdania, 1–3 zdania na krok.
  - Rejestry literami: „rejestr A X”, „B X”, „S P”. Liczby szesnastkowe słownie: „zero zero jeden osiem szesnastkowo”
    albo „osiemnaście szesnastkowo, czyli dwadzieścia cztery dziesiętnie”.
  - Operatory słownie: „x modulo dwa”, „dzielenie całkowite”, „gwiazdka x, czyli wartość wskazywana przez x”,
    „ampersand A, czyli adres zmiennej A”.
  - Angielskie słowa kluczowe/instrukcje możesz zapisać fonetycznie, jeśli syntezator mógłby je przekręcić
    (np. say="instrukcja pusz", „print ef”, „skan ef”, „ritern”, „dżamp”) — wtedy podaj poprawny zapis do napisów w `sub=`
    (np. `sub="Instrukcja push…"`). Napisy muszą być poprawne ortograficznie.
- Ekran: mało tekstu, duże elementy, kod przez `Code` (rozmiar 22–30), kolor do wyróżnień ([yellow] nowe pojęcie,
  [green] wynik/dobrze, [red] pułapka/źle). Wzory przez `Tex` (matplotlib mathtext; **bez** `\text{}` z polskimi
  znakami — polski tekst dawaj w `Text`). Schematy (bramki, stos, kopiec, pamięć) przez `Figure` (matplotlib/schemdraw)
  albo `Table`.
- **Nic nie może wychodzić poza ekran** — silnik wypisuje `!! UWAGA` przy przepełnieniu; czyść scenę (`clear=True`
  lub nowa `scene`) zanim się zapełni. Po renderze **obejrzyj klatki z `_podglad`** (Read na PNG; co najmniej co drugą)
  i popraw układ, jeśli coś się nakłada, jest ucięte lub nieczytelne.
- Wszystko, co mówi lektor i co jest na ekranie, musi być merytorycznie poprawne i spójne z notatkami.
- Nie modyfikuj `mdanim.py` ani `asm_sim.py` (wspólne). Jeśli czegoś brakuje — obejdź to w swoim skrypcie i zgłoś w raporcie.

## Raport końcowy (Twoja odpowiedź)
Krótko: ścieżki plików, długość filmu, lista sekcji notatek, lista zadań z testów i przykładów, co i czym sprawdziłeś
obliczeniowo (gcc/python/asm_sim/awk), wątpliwości/rozbieżności ze slajdami lub oficjalnymi odpowiedziami.

## Mapa rozdziałów (tematy 1–9) i źródła

Każdy plik PDF zaczyna się powtórką poprzedniego wykładu — **sam ustal dokładny zakres stron** dla swojego tematu
(przejrzyj `_work/txt/<plik>.txt` i slajdy `_work/slides/W<n>/`). Orientacyjnie:

| NN | Rozdział (plik .md / animacja) | Główne źródła | Typowe zadania testowe |
|----|-------------------------------|---------------|------------------------|
| 01 | `01-programowanie-imperatywne` — C i Python od zera: zmienne, wejście/wyjście (`printf/scanf`, `input/print`), operatory, dzielenie całkowite, warunki, pętle, tablice, funkcje | W1 (+ „More on loops” z W6) | „co wypisze”, „jakie wejście”, „ile razy wykona się pętla” |
| 02 | `02-uklady-cyfrowe` — bity, bramki, tablice prawdy, sumator, multiplekser, przerzutniki (D), wykresy czasowe, bramka Toffoli | W2 (+ początek W3) | wartość wyjść układu, przerzutniki D + przebieg czasowy |
| 03 | `03-asembler` — architektura von Neumanna, rejestry 8086, `mov/add/sub/mul/div/inc/dec/cmp`, skoki, pętle, maszyna Turinga | W3 | „jaka była/będzie wartość rejestru” (hex) |
| 04 | `04-stos-i-podprogramy` — stos, `push/pop`, SP, `call/ret`, parametry podprogramów, przekazywanie przez wartość/referencję, wskaźniki w C (`*`, `&`) | W4, W5 | asembler ze stosem, wskaźniki w C |
| 05 | `05-rekurencja-rekordy-pamiec` — rekurencja (drzewo wywołań), rekordy (`struct`), słowniki, dynamiczna alokacja pamięci, funkcje jako parametry | W5, W6 | rekurencja w Pythonie/C, „co wypisze” |
| 06 | `06-klasy-listy-kopiec` — klasy i obiekty, dziedziczenie, listy w Pythonie i C, kolejka priorytetowa, kopiec (sterta) | W6, W7 | kopiec (wstawianie/usuwanie), klasy w Pythonie |
| 07 | `07-zlozonosc` — notacja O, złożoność algorytmów i problemów (pesymistyczna), granice obliczalności | W7, W8 | O() funkcji/problemu, „ile kroków” |
| 08 | `08-liczby-rzeczywiste` — float/double, IEEE 754, `union` float/bajty, stabilność numeryczna, schemat Hornera, Newton/Heron, szereg Maclaurina | W8, W9 | bajty IEEE 754 ↔ liczba, Horner |
| 09 | `09-przetwarzanie-tekstu` — znaki, ASCII, `getchar/putchar`, konwersje typów, napisy, wyrażenia regularne (`re.search`) | W9 | „ile napisów pasuje do regex”, programy na znakach |

Dodatkowo (osobni autorzy): `10-testy-z-lat-ubieglych` (wszystkie dawne testy rozwiązane, w kolejności testów) oraz
`11-zestawy-cwiczeniowe` (nowe pełne zestawy próbne w formacie testu z kluczem i rozwiązaniami).

## Mapa zadań z dawnych testów → rozdział (zadania poza zakresem 1–9 pomijamy)

| Test | Zadanie → rozdział |
|------|--------------------|
| 2022-12-15 A | z1 tablica prawdy układu → 02; z2 asembler `cmp/je/jle/call/jmp` → 04 (pętle/skoki także 03); z3 Python rekurencja + funkcja jako parametr (`a=print`) → 05; z5 C tablica `mem`, `sizeof` → 01; z4, z6 AWK → **poza zakresem** |
| 2023-12-21 A i B | z1 `union` IEEE 754 → 08; z2 asembler `call/ret`, SI i SP → 04; z3a liczba cyfr O(log K), z3b NWD przez odejmowanie O(10^n) → 07; z5 przerzutniki D + bramki NOT-AND + przebieg G → 02; z6 Python rekurencja z funkcją jako parametrem → 05; z4 AWK → **poza zakresem** |
| 2024-12-19 A | z1 bramki Toffoli → 02; z2 asembler SP, `push`, `call` → 04; z3 Python `re.search` na liniach asemblera → 09 (wynik liczony asemblerem — odsyłacz do 04); z4 Horner w Pythonie z 1e300 → 08; z5 sterta max-heap, złożoność `Min` → 07 (kopiec — także 06); z6 SQL, z7 gramatyka, z8 drzewo decyzyjne → **poza zakresem** |
| 2025-12-19 | z1 rekurencja Fibonacci + funkcja jako parametr → 05; z2 złożoność problemu → 07; z3 asembler `push/pop/mul`, AX=0 → BX → 03; z4 `union` IEEE 754 → 08; z5 wskaźniki C + dzielenie całkowite → 04 (wskaźniki); z6 `re.search` → 09; z7 przerzutniki D + przebieg → 02 |
| Egzamin 2024-02-07 | z1 `union` IEEE 754 → 08; z2 asembler `call/ret/pop`, SP → 04; z4 multipleksery + przerzutnik D → 02; z6 kopiec w Pythonie, licznik `Count` → 06; z3, z5 AWK → **poza zakresem** (z5 część asemblerowa opcjonalnie jako trening w 04) |
| Egzamin poprawkowy 2024-02-19 | z1 multiplekser → 02; z2 C tablica Fibonacciego + `scanf` → 01; z3a/z3b asembler `div`, reszta, `and ax,1` → 03; z5 IEEE 754 bit znaku `xor dx,0x8000` → 08 (instrukcje bitowe — także 03); z4 AWK, z6 semafory → **poza zakresem** |

Uzasadnienia prowadzącego: `_work/txt/zerowka_2023_2024__Test-231221-A-Explain.txt`, `_work/txt/egzamin_Egz-1-Justification.txt`,
`_work/txt/egzamin_Egz-Popr-JUSTIFICATION-240219.txt` (odpowiedzi do Egzaminu 1 są w pliku Justification).
