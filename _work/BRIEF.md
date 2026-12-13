# Wspólne wytyczne dla autorów (subagentów) — WDI

Projekt: materiały do nauki na **test indywidualny z „Wprowadzenia do informatyki” (WDI)**, prof. Jerzy Nawrocki,
Politechnika Poznańska, 1. rok. Test obejmuje **tematy 1–10** wykładu, termin wstępnie ok. 16.12.2026.
Odbiorca: student, który **nie zna tematu wcale**. Cel: po przeczytaniu notatek i obejrzeniu animacji ma zdać test
na ~90% (może mieć notatki obok). Najważniejsze: **prostota i 100% poprawność merytoryczna**.

Folder projektu: `E:/BigProjects/learning-wdi/`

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
AWK, sterta (kopiec) i licznik operacji, „ile kroków” pętli, NWD przez odejmowanie i O(10^n), Horner, semafory.

Wszystkie dawne testy (z odpowiedziami, część z uzasadnieniami prowadzącego) są w `testy/` (PDF — czytaj narzędziem
Read; rysunki układów są tylko na obrazach) oraz jako tekst w `_work/txt/zerowka_*.txt`, `_work/txt/egzamin_*.txt`,
`_work/txt/Test-Wdi-2026-CLEAR.txt`. **Uzasadnienia prowadzącego** (`*Explain*`, `*Justification*`) pokazują jego
sposób myślenia i notację — trzymaj się jej.

## Materiały źródłowe

- Wykłady (PDF, po angielsku): `E:/BigProjects/learning-wdi/1-...pdf` … `9-...pdf`. **Uwaga: nazwy plików nie pokrywają się
  z treścią** — każdy plik zaczyna się powtórką poprzedniego wykładu („Repetitio est mater studiorum”), a tytuł pliku
  bywa mylący (np. `4-OOP-Part 1` to w większości podprogramy/stos). Zakres stron dla Twojego tematu masz w zadaniu.
- **Slajdy jako osobne obrazy w wysokiej rozdzielczości:** `_work/slides/W<nr pliku>/s<strona PDF>_<nr slajdu na stronie>.png`
  (np. `_work/slides/W3/s05_2.png` = plik 3, strona 5, slajd 2; kolejność slajdów na stronie: od lewej do prawej, od góry).
  Czytaj je narzędziem Read — kod, schematy i tabele są czytelne. Tekst wyciągnięty z PDF: `_work/txt/<plik>.txt`
  (szybki podgląd; gubi rysunki i formatowanie).

## Narzędzia do weryfikacji (OBOWIĄZKOWE — każdy wynik musi być sprawdzony obliczeniowo)

- **C:** `gcc` (MSYS2, x86-64, little-endian — tak jak na wykładzie). Kompiluj i uruchamiaj każdy program z notatek/animacji.
- **Python:** `python` (3.12). Uruchamiaj każdy fragment.
- **Asembler:** `python E:/BigProjects/learning-wdi/_work/tools/asm_sim.py plik.asm --trace [--set bx=5]`
  — symulator podzbioru 8086 zgodny z konwencjami wykładu (push/pop = 2 bajty, call/ret = 4 bajty, stos rośnie w dół,
  `mul`/`div` przez DX:AX, `printReg`, `return0`, `_start:`). Sprawdzony na wszystkich zadaniach z asemblera z dawnych
  testów (wyniki zgodne z oficjalnymi). Z Pythona: `from asm_sim import run; out, regs = run(src, init={"bx": 5})`.
- **AWK:** `awk` (GNU Awk 5) w Git Bash.
- **IEEE 754:** `python -c "import struct; print(struct.pack('<f', 0.15625).hex())"` itp.
- Pliki robocze do sprawdzania trzymaj w `_work/check/<NN>/` (Twój numer tematu). Nie zaśmiecaj innych katalogów.

## Część A — rozdział notatek (Markdown)

Plik: `E:/BigProjects/learning-wdi/_work/notatki_src/NN-temat.md` (NN i nazwa podane w zadaniu).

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
7. **Zadania do samodzielnego rozwiązania** (6–10, w stylu testu) z rozwiązaniami schowanymi w
   `<details><summary>Rozwiązanie</summary>` … `</details>` (po `<summary>…</summary>` zostaw pustą linię, żeby Markdown działał).
   Każda odpowiedź sprawdzona przez uruchomienie kodu.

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
- Długość: tyle, ile trzeba, żeby człowiek od zera zrozumiał — zwykle 700–1500 linii Markdown. Pisz przyjaźnie,
  krótkimi zdaniami. Lepiej więcej przykładów niż więcej teorii.

Jeśli slajd prowadzącego ma błąd/literówkę (zdarzają się — prowadzący sam publikował listy poprawek) — pisz poprawnie i
dodaj krótką uwagę „na slajdzie jest X, poprawnie jest Y”. Trzymaj się notacji prowadzącego.

## Część B — animacja z lektorem

Silnik: `E:/BigProjects/learning-wdi/_work/mdanim.py` — **przeczytaj docstring na górze pliku** (elementy: Text, Tex,
Table, Box, Image, Figure, Row, Spacer, **Code**; operacje kroku: add/remove/update/highlight/clear/pause/sub).
Przykład: `_work/anim_src/00_demo.py` (śledzenie asemblera strzałką + komentarze ze stanem rejestrów; kod obok siebie).
Lektor = darmowy neuronowy głos Microsoft Edge (edge-tts, pl-PL-MarekNeural), generowany automatycznie z pola `say`
(z cache). Ekran 1280×720, treść zaczyna się na y≈118.

Skrypt: `E:/BigProjects/learning-wdi/_work/anim_src/NN_temat.py` → uruchom `python _work/anim_src/NN_temat.py`
z katalogu projektu (render trwa kilka minut — uruchamiaj w tle / z dużym timeoutem). Wynik: `animacje/NN-temat.mp4`
+ napisy `.srt` + podgląd klatek `animacje/_podglad/NN-temat/krokXXX.png`.

Wymagania:
- Długość ok. **4–7 minut**. Krótko i zrozumiale: najpierw idea (intuicja, obrazek), potem kluczowe reguły, potem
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
    (np. say="instrukcja pusz", „printef”, „skanef”) — wtedy podaj poprawny zapis do napisów w `sub=`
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
