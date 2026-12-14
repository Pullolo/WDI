import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from mdanim import *

v = Video("09-przetwarzanie-tekstu", "Przetwarzanie tekstu i wyrażenia regularne")

# 1. znaki i ASCII
s = v.scene("Znak to liczba")
s.step("Tekst to ciąg znaków. W języku C pojedynczy znak piszemy w apostrofach i ma typ czar. "
       "W cudzysłowie mamy już napis, czyli tablicę znaków.",
       sub="Tekst to ciąg znaków. W języku C pojedynczy znak piszemy w apostrofach i ma typ char. "
           "W cudzysłowie mamy już napis, czyli tablicę znaków.",
       add=Table([["zapis w C", "co to jest"], ["[yellow]'A'[/]", "jeden znak (char)"],
                  ["[yellow]\"A\"[/]", "napis: 'A' i znak końca '\\0'"]], size=30, id="t"))
s.step("W Pythonie nie ma osobnego typu znak. Znak to po prostu napis o długości jeden.",
       add=Box("Python: 'A' i \"A\" to ten sam napis długości 1", kind="info", size=28, id="py"))
s.step("Komputer przechowuje każdy znak jako liczbę, czyli kod a s k i. "
       "Cyfry, wielkie litery i małe litery leżą w tabeli po kolei.",
       sub="Komputer przechowuje każdy znak jako liczbę, czyli kod ASCII. "
           "Cyfry, wielkie litery i małe litery leżą w tabeli po kolei.",
       clear=True,
       add=Table([["znak", "kod"], ["'0' … '9'", "48 … 57"], ["'A' … 'Z'", "65 … 90"],
                  ["'a' … 'z'", "97 … 122"], ["spacja", "32"]], size=30, id="ascii"))
s.step("Stąd dwie sztuczki. Znak siedem minus znak zero daje liczbę siedem. "
       "A różnica między małą i wielką literą wynosi zawsze trzydzieści dwa.",
       add=Code("'7' - '0'  == 7\n'a' - 'A'  == 32\nord('A') == 65   chr(97) == 'a'", lang="python", size=28, id="tr"))
s.step("Funkcja get czar czyta jeden znak, a na końcu wejścia zwraca specjalną wartość i o ef. "
       "Taka pętla przechodzi przez całe wejście, więc na końcu w zmiennej last zostaje ostatni znak.",
       sub="Funkcja getchar czyta jeden znak, a na końcu wejścia zwraca EOF. "
           "Taka pętla przechodzi przez całe wejście, więc na końcu w zmiennej last zostaje ostatni znak.",
       clear=True,
       add=Code("int t;\nchar last;\nwhile ((t = getchar()) != EOF)\n    last = (char)t;\nputchar(last);",
                lang="c", size=28, hl=3, id="gc"))
s.step("Zapis czar w nawiasie to jawna konwersja typu, czyli rzutowanie. Bez niego kompilator i tak zamieni typ sam, niejawnie.",
       sub="Zapis (char) to jawna konwersja typu, czyli rzutowanie. Bez niego kompilator i tak zamieni typ sam, niejawnie.",
       update=("gc", Code("int t;\nchar last;\nwhile ((t = getchar()) != EOF)\n    last = (char)t;\nputchar(last);",
                lang="c", size=28, hl=4, id="gc")))

# 2. regex
s = v.scene("Wyrażenia regularne: re.search")
s.step("Wyrażenie regularne to wzorzec opisujący zbiór napisów. W Pythonie sprawdza je funkcja re search.",
       sub="Wyrażenie regularne to wzorzec opisujący zbiór napisów. W Pythonie sprawdza je funkcja re.search.",
       add=Code("import re\nif re.search(wzorzec, napis):\n    ...", lang="python", size=28, id="rs"))
s.step("Najważniejsze: re search szuka pasującego fragmentu gdziekolwiek w napisie. "
       "Wystarczy jeden kawałek, reszta napisu może być dowolna.",
       sub="Najważniejsze: re.search szuka pasującego fragmentu gdziekolwiek w napisie. "
           "Wystarczy jeden kawałek, reszta napisu może być dowolna.",
       add=Box("[yellow]re.search[/] = szukaj fragmentu [yellow]gdziekolwiek[/]", kind="warn", size=30, id="b"))
s.step("Daszek przyklejony na początku wzorca oznacza początek napisu, a dolar na końcu oznacza koniec napisu. "
       "Gdy są oba, wzorzec musi opisać cały napis.",
       add=Table([["wzorzec", "znaczenie"], ["^r", "zaczyna się od r"], ["r$", "kończy się na r"],
                  ["^r$", "[green]cały napis[/] to r"], ["r", "gdzieś w środku"]], size=28, id="kot"))
s.step("Teraz powtórzenia. Plus znaczy jeden lub więcej razy. Gwiazdka znaczy zero lub więcej razy. "
       "Znak zapytania: zero albo jeden raz. A liczby w nawiasie klamrowym podają, ile razy dokładnie.",
       clear=True,
       add=Table([["element", "znaczenie", "przykład"], ["r+", "1 lub więcej", "s+ : s, ss, sss"],
                  ["r*", "0 lub więcej", "as* : a, as, ass"], ["r?", "0 albo 1", "colou?r"],
                  ["r{n,m}", "od n do m razy", "[0-9]{2,3}"]], size=28, id="pow"))
s.step("Pułapka z gwiazdką: wzorzec a, a po nim s z gwiazdką, pasuje do każdego napisu, w którym jest choćby jedno a. Esów może być zero.",
       sub="Pułapka: wzorzec as* pasuje do każdego napisu, w którym jest choćby jedno a. Liter s może być zero.",
       add=Box("[red]as*[/] pasuje do „mine, a favourite” — wystarczy samo a", kind="warn", size=28, id="pul"))
s.step("Nawias kwadratowy oznacza zawsze dokładnie jeden znak ze zbioru. Minus między znakami tworzy zakres. "
       "Daszek na początku nawiasu odwraca zbiór: dowolny znak, którego tam nie ma.",
       clear=True,
       add=Table([["element", "znaczenie"], ["[abc]", "jeden znak: a, b lub c"], ["[0-7]", "jedna cyfra od 0 do 7"],
                  ["[^0-7]", "[yellow]jeden znak SPOZA[/] 0–7 (też 8, 9, x, -)"], ["[+-]", "plus albo minus"]],
                 size=28, id="naw"))
s.step("Kropka to dowolny jeden znak. Żeby szukać prawdziwej kropki albo plusa, stawiamy przed nimi ukośnik wsteczny. "
       "Kreska pionowa oznacza alternatywę, a nawiasy okrągłe tworzą grupę.",
       add=Table([["element", "znaczenie"], [".", "dowolny jeden znak"], ["\\.  \\+", "kropka, plus (dosłownie)"],
                  ["kot|pies", "kot albo pies"], ["(ab)+", "ab, abab, …"]], size=28, id="kr"))

# 3. Test 2025 z6
SRC = ('L= ["-37", "x1", ".5", "+1e1", "6+5"]\nfor w in L:\n    if re.search("^[^0-7][0-7]+", w):\n'
       '       count1 += 1\n    if re.search("[+-][0-7]+$", w):\n       count2 += 1\nprint(count1, ",", count2)')
s = v.scene("Test 2025, zadanie 6")
s.step("Rozwiążmy zadanie szóste z testu z dwa tysiące dwudziestego piątego roku. Mamy pięć napisów i dwa wzorce. "
       "Liczymy, ile napisów pasuje do każdego z nich.",
       add=Code(SRC, lang="python", size=24, id="k", width=1000))
s.step("Pierwszy wzorzec czytamy tak: od początku napisu jeden znak, który nie jest cyfrą od zera do siedmiu, "
       "a zaraz po nim co najmniej jedna cyfra od zera do siedmiu. Dolara nie ma, więc dalej może być cokolwiek.",
       update=("k", Code(SRC, lang="python", size=24, hl=3, id="k", width=1000)),
       add=Box("^ początek · [^0-7] jeden znak spoza 0–7 · [0-7]+ cyfry 0–7", kind="def", size=26, id="w1"))
T1 = [["napis", "pasuje?", "fragment"]]
rows1 = [("-37", "[green]tak[/]", "-37"), ("x1", "[green]tak[/]", "x1"), (".5", "[green]tak[/]", ".5"),
         ("+1e1", "[green]tak[/]", "+1  (reszta dowolna)"), ("6+5", "[red]nie[/]", "6 jest cyfrą 0–7")]
says1 = ["Minus trzydzieści siedem: minus nie jest cyfrą, potem trzy i siedem. Pasuje.",
         "Iks jeden: litera iks, potem jedynka. Pasuje.",
         "Kropka pięć: kropka w napisie to zwykły znak spoza cyfr, potem piątka. Pasuje.",
         "Plus jeden e jeden: plus, potem jedynka. Reszta nie ma znaczenia, bo brak dolara. Pasuje.",
         "Sześć plus pięć: pierwszy znak sześć jest cyfrą od zera do siedmiu, a tego wzorzec zabrania. Nie pasuje."]
s.step("Sprawdzamy napisy po kolei.", clear=True,
       add=[Code('re.search("^[^0-7][0-7]+", w)', lang="python", size=26, id="p"), Table(T1, size=28, id="tab")])
for r, sy in zip(rows1, says1):
    T1.append(list(r))
    s.step(sy, update=("tab", Table([x[:] for x in T1], size=28, id="tab")))
s.step("Pasują cztery napisy. Licznik count jeden wynosi cztery.",
       sub="Pasują cztery napisy: count1 = 4.",
       add=Text("[green]count1 = 4[/]", size=36, id="c1"))
s.step("Drugi wzorzec: znak plus albo minus, potem co najmniej jedna cyfra od zera do siedmiu, i dolar, czyli koniec napisu. "
       "Daszka nie ma, więc ten fragment może zaczynać się w dowolnym miejscu.",
       clear=True,
       add=[Code('re.search("[+-][0-7]+$", w)', lang="python", size=26, id="p2"),
            Box("[+-] plus albo minus · [0-7]+ cyfry 0–7 · $ koniec napisu", kind="def", size=26, id="w2")])
T2 = [["napis", "pasuje?", "fragment"]]
rows2 = [("-37", "[green]tak[/]", "-37 do końca"), ("x1", "[red]nie[/]", "brak + i -"), (".5", "[red]nie[/]", "brak + i -"),
         ("+1e1", "[red]nie[/]", "po +1 jest litera e"), ("6+5", "[green]tak[/]", "+5 na końcu")]
says2 = ["Minus trzydzieści siedem: minus i cyfry aż do końca. Pasuje.",
         "Iks jeden: nie ma ani plusa, ani minusa. Nie pasuje.",
         "Kropka pięć: kropka to nie plus. Nie pasuje.",
         "Plus jeden e jeden: po plusie jest jedynka, ale potem litera e, więc cyfry nie dochodzą do końca. Nie pasuje.",
         "Sześć plus pięć: na końcu jest plus pięć. Pasuje."]
s.step("Znowu napis po napisie.", remove="w2", add=Table(T2, size=28, id="tab2"))
for r, sy in zip(rows2, says2):
    T2.append(list(r))
    s.step(sy, update=("tab2", Table([x[:] for x in T2], size=28, id="tab2")))
s.step("Pasują dwa napisy, więc count dwa wynosi dwa. Print wypisuje elementy oddzielone spacjami: cztery, spacja, przecinek, spacja, dwa.",
       sub="Pasują dwa napisy: count2 = 2. print wypisuje elementy oddzielone spacjami: 4 , 2",
       add=Text("Wynik:  [green]4 , 2[/]", size=40, id="wyn"))

s = v.scene("Zapamiętaj")
s.step("Zapamiętaj: re search szuka gdziekolwiek, daszek i dolar przypinają wzorzec do początku i końca, "
       "a nawias kwadratowy to zawsze jeden znak. Daszek w nawiasie znaczy: nie te znaki.",
       sub="Zapamiętaj: re.search szuka gdziekolwiek, ^ i $ przypinają wzorzec do początku i końca, "
           "a nawias kwadratowy to zawsze jeden znak. ^ w nawiasie znaczy: nie te znaki.",
       add=Box("re.search → gdziekolwiek\n^ … $ → cały napis\n[...] → jeden znak,  [^...] → spoza zbioru\n+ ≥1,  * ≥0,  ? 0/1,  . dowolny,  \\. kropka",
               kind="ok", size=30, id="z"))
v.render()
