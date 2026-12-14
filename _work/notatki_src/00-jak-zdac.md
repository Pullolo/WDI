# 0. Jak zdać test z WDI — instrukcja obsługi tych notatek

Te notatki są pisane dla kogoś, kto **zaczyna od zera**. Każdy rozdział tłumaczy teorię od podstaw, pokazuje
przepisy „krok po kroku”, rozwiązuje wszystkie zadania z dawnych testów i daje **dużo nowych zadań do treningu**
(z ukrytymi rozwiązaniami). Do każdego tematu jest krótki film z lektorem (4–6 minut).

## Jak wygląda test

> **Na teście.** Test ma ok. **7 zadań po 10 punktów**. Prawie każde zadanie to krótki program albo układ, a pytanie
> brzmi: **„jaki będzie wynik?”** albo odwrotnie **„jakie dane wejściowe dały taki wynik?”**. Odpowiedź jest krótka
> (liczba, kilka liczb, wartość rejestru w hex). Nie piszesz programów — **czytasz je i śledzisz**.

Tak wyglądał ostatni test (2025-12-19) — Twój będzie najpewniej bardzo podobny:

| Zad. | O czym | Gdzie | Co trzeba umieć |
|---|---|---|---|
| 1 | Python: rekurencja + funkcja przekazana jako parametr | rozdz. 05 | śledzić wywołania rekurencyjne |
| 2 | złożoność obliczeniowa problemu, notacja O() | rozdz. 07 | ocenić liczbę kroków najlepszego algorytmu |
| 3 | asembler 8086: `push/pop/mov/mul/add` → jaka była wartość BX | rozdz. 03 | śledzić rejestry, arytmetyka 16-bitowa |
| 4 | C: `union` float/bajty → IEEE 754 → jaka liczba na wejściu | rozdz. 08 | czytać bity liczby zmiennoprzecinkowej |
| 5 | C: wskaźniki `*x`, `&A`, `scanf` + dzielenie całkowite → jakie wejście | rozdz. 04 | rozumieć wskaźniki i `/` w C |
| 6 | Python `re.search` → ile napisów pasuje | rozdz. 09 | czytać wyrażenia regularne |
| 7 | przerzutniki D + wykres czasowy → wartość wyjść w chwili t | rozdz. 02 | stan przerzutników zbocze po zboczu |

We wcześniejszych latach pojawiały się też: tablice prawdy bramek i bramki Toffoli, multipleksery, `call/ret`
i wartość rejestru SP (rozdz. 04), kopiec (sterta) i licznik operacji
(rozdz. 06), schemat Hornera i niedomiar (rozdz. 08),
NWD przez odejmowanie i O(10ⁿ) (rozdz. 07), tablice i `sizeof` w C
(rozdz. 01).

## Plan nauki (gdy zostały 1–2 dni)

1. **Rozdziały w kolejności „najczęściej na teście”**: 03 asembler → 02 układy cyfrowe → 08 liczby rzeczywiste →
   04 stos i wskaźniki → 09 wyrażenia regularne → 05 rekurencja → 07 złożoność → 06 kopiec → 01 podstawy C/Pythona.
   Jeśli zupełnie nie znasz C ani Pythona, zacznij od rozdziału 01 (wystarczy go przejrzeć — resztę nadrobisz przy
   zadaniach).
2. W każdym rozdziale: **najpierw film** (5 minut, daje intuicję), potem teoria i **przepisy krok po kroku**,
   potem **zadania z dawnych testów** (przeczytaj rozwiązanie ze zrozumieniem), a na koniec **Trening** — rozwiązuj
   sam na kartce, dopiero potem rozwijaj „Rozwiązanie”. Zadania z poziomu „Rozgrzewka” i „Poziom testu” są
   najważniejsze; „Trudniejsze” — jeśli starczy czasu.
3. Gdy skończysz rozdziały, rób **całe arkusze**: najpierw dawne testy (rozdział 10), potem
   nowe zestawy próbne (rozdział 11). Mierz czas i licz punkty.
4. Przed samym testem przejrzyj **ściągi** na końcu każdego rozdziału (tabelki z najważniejszymi faktami) i sekcje
   **„Typowe błędy”**.

## Złote zasady na teście

> **Zapamiętaj.**
> 1. **Rysuj tabelkę.** Każdy program śledź w tabelce: wiersz = jedna instrukcja / jeden obrót pętli / jedno zbocze
>    zegara, kolumny = zmienne / rejestry / stos. Większość błędów to „przeskoczony” krok.
> 2. **Czytaj kod dosłownie.** Komentarz (`;` w asemblerze, `#` w Pythonie, `/* */` w C) się nie wykonuje.
>    `call` bez `ret` nie wraca. `/` na liczbach całkowitych w C ucina część ułamkową. `<` to nie `<=`.
> 3. **Zadanie odwrotne = sprawdź wszystkie kandydatury.** Gdy pytają „jakie liczby mogły być na wejściu”, wypisz
>    **wszystkie** (np. 18, 19, 20), a nie tylko pierwszą, którą znalazłeś.
> 4. **Uważaj na format odpowiedzi.** Rejestr podajesz **szesnastkowo** (24 dziesiętnie to `18` albo `0018`),
>    a liczbę 3-bitową z przerzutników — tak, jak każą (zwykle dziesiętnie).
> 5. **Sprawdź się na końcu.** Wstaw znalezioną odpowiedź do programu i „wykonaj” go jeszcze raz — w zadaniu
>    odwrotnym to najpewniejsza kontrola.
> 6. **Masz notatki obok** — nie ucz się na pamięć tabel (np. potęg dwójki, kodów ASCII), tylko wiedz, gdzie są
>    w ściągach.

## Jak czytać te notatki

- Ramki: **Definicja** (co to jest), **Intuicja** (jak o tym myśleć), **Uwaga!** (pułapka), **Na teście** (jak to
  wygląda w zadaniu), **Zapamiętaj** (najważniejsza reguła).
- Kod jest kolorowany; obok często jest tabelka śledzenia.
- Rozwiązania zadań są schowane pod „Rozwiązanie” — kliknij, żeby rozwinąć. **Najpierw spróbuj sam.**
- Wszystkie wyniki w notatkach zostały **sprawdzone komputerowo** (programy w C skompilowane i uruchomione,
  Python uruchomiony, asembler w symulatorze procesora 8086 zgodnym z konwencjami wykładu), a odpowiedzi do dawnych
  testów są zgodne z oficjalnymi odpowiedziami prowadzącego.
- Zakres: **tematy 1–9** wykładu. Zadania z dawnych lat dotyczące AWK, semaforów, SQL, gramatyk i drzew decyzyjnych
  pominięto — tych tematów nie było w Twoich wykładach 1–9.
