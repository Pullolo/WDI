import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from mdanim import *
from matplotlib.patches import Rectangle

v = Video("08-liczby-rzeczywiste", "Liczby rzeczywiste i IEEE 754")

C_S, C_E, C_M = "#2b6f99", "#2f7d3a", "#8a2a4a"   # tła pól: znak, cecha, mantysa
E_S, E_E, E_M = "#7cc8ff", "#82d68c", "#ff8fb0"


def bits_fig(bits, stage, nib=None, byte_lbl=None, note=None):
    """bits: napis 32 znaków (0/1/?); stage: 0 puste, 1 znak, 2 +cecha, 3 +mantysa, 4 +hex."""
    def draw(fig, ax):
        ax.set_xlim(-0.3, 32.3); ax.set_ylim(-2.5 if not note else -3.3, 2.7); ax.axis("off")
        for i in range(32):
            if i == 0: fc, ec = C_S, E_S
            elif i <= 8: fc, ec = C_E, E_E
            else: fc, ec = C_M, E_M
            ax.add_patch(Rectangle((i, 0), 1, 1, fc=fc, ec="#dddddd", lw=0.8))
            show = (i == 0 and stage >= 1) or (1 <= i <= 8 and stage >= 2) or (i >= 9 and stage >= 3)
            if show:
                ax.text(i + 0.5, 0.48, bits[i], ha="center", va="center", fontsize=15,
                        family="DejaVu Sans Mono", weight="bold",
                        color="#ffd75e" if bits[i] == "1" else ("#bbbbbb" if bits[i] == "?" else "white"))
        for x in (1, 9):
            ax.plot([x, x], [-0.15, 1.15], color="white", lw=3)
        ax.text(0.0, 2.25, "znak", ha="left", fontsize=14, color=E_S, weight="bold")
        ax.text(5, 1.4, "cecha = e + 127  (8 bitów)", ha="center", fontsize=14, color=E_E, weight="bold")
        ax.text(20.5, 1.4, "mantysa bez ukrytej jedynki (23 bity)", ha="center", fontsize=14, color=E_M, weight="bold")
        if stage >= 4:
            hexs = nib or "".join("%x" % int(bits[4*k:4*k+4], 2) if "?" not in bits[4*k:4*k+4] else "?"
                                  for k in range(8))
            for k in range(8):
                ax.plot([4*k + 0.15, 4*k + 3.85], [-0.3, -0.3], color="#c8a0f5", lw=2)
                ax.text(4*k + 2, -0.95, hexs[k], ha="center", va="center", fontsize=20, color="#c8a0f5", weight="bold")
            lbl = byte_lbl or ["y[3]", "y[2]", "y[1]", "y[0]"]
            for b in range(4):
                ax.plot([8*b + 0.2, 8*b + 7.8], [-1.55, -1.55], color="#ffa94d", lw=3)
                ax.text(8*b + 4, -2.1, lbl[b], ha="center", va="center", fontsize=16, color="#ffa94d", weight="bold")
        if note:
            ax.text(16, -3.0, note, ha="center", va="center", fontsize=14, color="white")
    return draw


B015 = "00111110001000000000000000000000"          # 0.15625
B25 = "0011111001000000" + "?" * 16               # test 2025: y[3]=3e, y[2]=40

# ------------------------------------------------------------------ 1. typy i pułapki
s = v.scene("Liczby rzeczywiste w C i w Pythonie")
s.step("W języku C liczby z przecinkiem mają typ flout, cztery bajty, albo dabl, osiem bajtów. "
       "W Pythonie typ flout to w środku dabl z języka C.",
       sub="W języku C liczby z przecinkiem mają typ float (4 bajty) albo double (8 bajtów). "
           "W Pythonie typ float to w środku double z języka C.",
       add=Table([["typ", "bajty", "bity"], ["[yellow]float[/]", "4", "32"], ["[yellow]double[/]", "8", "64"]],
                 size=30, id="typy"))
s.step("Stałą Plancka zapisujemy w notacji e: sześć przecinek sześćset dwadzieścia sześć e minus trzydzieści cztery. "
       "Litera e znaczy razy dziesięć do potęgi.",
       sub="Stałą Plancka zapisujemy w notacji E: 6.626e-34. Litera e znaczy „razy 10 do potęgi”.",
       add=Row([Code("6.626e-34", lang="c", size=30), Text("=", size=34), Tex(r"$6.626\cdot 10^{-34}$", size=40)],
               gap=30, id="enot"))
s.step("Uwaga! Zapis sześć przecinek sześćset dwadzieścia sześć razy dziesięć minus trzydzieści cztery to zwykłe "
       "odejmowanie. Wychodzi około trzydziestu dwóch.",
       sub="Uwaga! Zapis 6.626*10-34 to zwykłe odejmowanie. Wychodzi około 32.",
       add=Box("[red]6.626*10-34[/]  =  66.26 − 34  =  [red]32.26[/]", kind="warn", size=28, id="nein"))
s.step("Druga pułapka: w C dziesięć przez cztery to dzielenie całkowite, wynik dwa. "
       "Dziesięć przecinek zero przez cztery daje dwa i pół. W Pythonie ukośnik zawsze daje dwa i pół.",
       sub="Druga pułapka: w C 10/4 to dzielenie całkowite, wynik 2. 10.0/4 daje 2.5. "
           "W Pythonie / zawsze daje 2.5.",
       clear=True,
       add=Table([["wyrażenie", "C", "Python"], ["10 / 4", "[red]2[/]", "2.5"], ["10.0 / 4", "2.5", "2.5"],
                  ["10 // 4", "—", "2"]], size=30, id="dz"))

# ------------------------------------------------------------------ 2. postać zmiennoprzecinkowa
s = v.scene("Znak, cecha i mantysa")
s.step("Każdą liczbę zapisujemy jako znak, potęgę dwójki i mantysę. Mantysa jest zawsze między jeden a dwa, "
       "czyli dwójkowo zaczyna się od jedynki i przecinka.",
       add=[Tex(r"$x = (-1)^s \cdot 2^e \cdot m, \qquad m \in [1,\,2)$", size=44, id="wz"),
            Text("[blue]s[/] — znak (0 = plus, 1 = minus)    [green]e[/] — cecha    [orange]m[/] — mantysa = 1,xxx₂",
                 size=26, align="center", id="leg")])
s.step("Przykład z wykładu: zero przecinek jeden pięć sześć dwa pięć to jedna ósma plus jedna trzydziesta druga. "
       "Dwójkowo: zero przecinek zero zero jeden zero jeden.",
       sub="Przykład z wykładu: 0.15625 = 1/8 + 1/32. Dwójkowo: 0,00101.",
       add=Tex(r"$0.15625 = \frac{1}{8} + \frac{1}{32} = 0.00101_2$", size=42, id="p1"))
s.step("Przesuwamy przecinek o trzy miejsca w prawo, za pierwszą jedynkę. Mantysa to jeden przecinek zero jeden, "
       "a cecha to minus trzy.",
       sub="Przesuwamy przecinek o 3 miejsca w prawo, za pierwszą jedynkę. Mantysa to 1,01, a cecha to −3.",
       add=Tex(r"$= 1.01_2 \cdot 2^{-3}\qquad s=0,\ e=-3,\ m=1.25$", size=42, color="#82d68c", id="p2"))

# ------------------------------------------------------------------ 3. IEEE 754 na obrazku bitów
s = v.scene("IEEE 754 — pojedyncza precyzja (float)")
s.step("Standard I E E E siedemset pięćdziesiąt cztery. Trzydzieści dwa bity: jeden bit znaku, osiem bitów cechy "
       "i dwadzieścia trzy bity mantysy.",
       sub="Standard IEEE 754. 32 bity: 1 bit znaku, 8 bitów cechy i 23 bity mantysy.",
       add=Figure(bits_fig(B015, 0), w=12, h=3.3, id="bits"))
s.step("Zero przecinek jeden pięć sześć dwa pięć jest dodatnia, więc bit znaku to zero.",
       sub="0.15625 jest dodatnia, więc bit znaku to 0.",
       update=("bits", Figure(bits_fig(B015, 1), w=12, h=3.3, id="bits")))
s.step("Cechę zapisujemy z przesunięciem sto dwadzieścia siedem. Minus trzy plus sto dwadzieścia siedem "
       "to sto dwadzieścia cztery, dwójkowo zero jeden jeden jeden jeden jeden zero zero.",
       sub="Cechę zapisujemy z przesunięciem 127. −3 + 127 = 124, dwójkowo 01111100.",
       update=("bits", Figure(bits_fig(B015, 2), w=12, h=3.3, id="bits")),
       add=Tex(r"$\mathrm{cecha} = e + 127 = -3 + 127 = 124 = 01111100_2$", size=34, color="#82d68c", id="ce"))
s.step("Jedynki sprzed przecinka nie zapisujemy, bo jest zawsze. To ukryta jedynka. "
       "Zapisujemy tylko cyfry po przecinku: zero jeden i same zera.",
       sub="Jedynki sprzed przecinka nie zapisujemy, bo jest zawsze (ukryta jedynka). "
           "Zapisujemy tylko cyfry po przecinku: 01 i same zera.",
       update=("bits", Figure(bits_fig(B015, 3), w=12, h=3.3, id="bits")),
       remove="ce",
       add=Tex(r"$m = 1.01_2 \ \rightarrow\ \mathrm{zapisujemy}\ 01000\ldots0$", size=34, color="#ff8fb0", id="ma"))
s.step("Dzielimy bity na czwórki. Każda czwórka to jedna cyfra szesnastkowa: trzy, e, dwa, zero, i same zera. "
       "Dwie cyfry tworzą jeden bajt.",
       sub="Dzielimy bity na czwórki. Każda czwórka to jedna cyfra szesnastkowa: 3, e, 2, 0 i same zera. "
           "Dwie cyfry tworzą jeden bajt.",
       update=("bits", Figure(bits_fig(B015, 4), w=12, h=3.3, id="bits")),
       remove="ma",
       add=Text("0.15625  =  [yellow]3e 20 00 00[/] (hex)", size=32, align="center", id="hx"))
s.step("Uwaga: pierwszy bajt to znak i siedem bitów cechy. Ostatni bit cechy jest już w drugim bajcie. "
       "Granice pól nie pokrywają się z bajtami!",
       sub="Uwaga: pierwszy bajt to znak i 7 bitów cechy. Ostatni bit cechy jest już w drugim bajcie. "
           "Granice pól nie pokrywają się z bajtami!",
       highlight="bits")

# ------------------------------------------------------------------ 4. union + little-endian
s = v.scene("Podglądanie bajtów: union")
KOD_U = """union Real {
      float x;
      unsigned char y[4]; };
union Real z;
z.x= 0.15625;
printf("%x,%x,%x,%x\\n",
       z.y[0],z.y[1],z.y[2],z.y[3]);"""
s.step("Unia to struktura, której pola leżą w tym samym miejscu pamięci. "
       "Zapisujemy liczbę do iks, a czytamy jej cztery bajty z tablicy igrek.",
       sub="Unia to struktura, której pola leżą w tym samym miejscu pamięci. "
           "Zapisujemy liczbę do x, a czytamy jej cztery bajty z tablicy y.",
       add=Code(KOD_U, lang="c", size=26, width=760, id="ku"))
s.step("Program wypisuje zero, zero, dwadzieścia, trzy e. Bajty są w odwrotnej kolejności!",
       sub="Program wypisuje 0,0,20,3e. Bajty są w odwrotnej kolejności!",
       update=("ku", Code(KOD_U, lang="c", size=26, width=760, hl=[6, 7], notes={7: "[green]0,0,20,3e[/]"}, id="ku")))
s.step("Procesory Intel zapisują liczby w porządku little endian: pod najniższym adresem jest najmłodszy bajt. "
       "Zapamiętaj: igrek trzy to najstarszy bajt, ze znakiem i cechą.",
       sub="Procesory Intel zapisują liczby w porządku little-endian: pod najniższym adresem jest najmłodszy bajt. "
           "Zapamiętaj: y[3] to najstarszy bajt, ze znakiem i cechą.",
       add=Table([["y[0]", "y[1]", "y[2]", "[yellow]y[3][/]"], ["00", "00", "20", "[yellow]3e[/]"],
                  ["najmłodszy", "", "", "[yellow]najstarszy[/]"]], header=False, size=26, id="le"))

# ------------------------------------------------------------------ 5. Test 2025 zad. 4
s = v.scene("Test 2025, zadanie 4")
KOD_T = """union Real {
      float x;
      unsigned char y[4]; };
union Real z;
int K; scanf("%d", &K);
z.x= 1.0/8 + 1.0/32 + 1.0/K;
printf("%x, %x\\n", z.y[2],z.y[3]);"""
s.step("Zadanie z testu z dwa tysiące dwudziestego piątego roku. Program czyta liczbę całkowitą K "
       "i liczy jedna ósma plus jedna trzydziesta druga plus jeden przez K.",
       sub="Zadanie z testu z 2025 roku. Program czyta liczbę całkowitą K i liczy 1/8 + 1/32 + 1/K.",
       add=Code(KOD_T, lang="c", size=25, width=760, id="kt"))
s.step("Wypisał czterdzieści i trzy e. Jakie K podano na wejściu?",
       sub="Wypisał 40, 3e. Jakie K podano na wejściu?",
       update=("kt", Code(KOD_T, lang="c", size=25, width=760, hl=7, notes={7: "[green]40, 3e[/]"}, id="kt")))
s.step("Najpierw kolejność. Wypisano igrek dwa, potem igrek trzy. Najstarszy jest igrek trzy, "
       "więc liczba zaczyna się od bajtów trzy e, czterdzieści.",
       sub="Najpierw kolejność. Wypisano y[2], potem y[3]. Najstarszy jest y[3], "
           "więc liczba zaczyna się od bajtów 3e 40.",
       add=Text("od najstarszego:  [yellow]y[3] = 3e[/],  [yellow]y[2] = 40[/],  y[1] = ?,  y[0] = ?",
                size=28, align="center", id="kol"))
s = v.scene("Test 2025, zadanie 4 — rozpisujemy bity")
s.step("Rozpisujemy bajty na bity. Trzy e to zero zero jeden jeden, jeden jeden jeden zero. "
       "Czterdzieści to zero jeden zero zero, zero zero zero zero.",
       sub="Rozpisujemy bajty na bity. 3e = 0011 1110. 40 = 0100 0000.",
       add=Figure(bits_fig(B25, 4, byte_lbl=["y[3] = 3e", "y[2] = 40", "y[1] = ?", "y[0] = ?"]),
                  w=12, h=3.3, id="b25"))
s.step("Znak zero, liczba dodatnia. Cecha to zero jeden jeden jeden jeden jeden zero zero, "
       "czyli sto dwadzieścia cztery. Odejmujemy sto dwadzieścia siedem: e równa się minus trzy.",
       sub="Znak 0, liczba dodatnia. Cecha 01111100 = 124. Odejmujemy 127: e = −3.",
       add=Tex(r"$s=0 \qquad e = 124 - 127 = -3$", size=36, color="#82d68c", id="r1"))
s.step("Mantysa: po przecinku stoi jedynka, a potem zera. Z ukrytą jedynką: jeden przecinek jeden dwójkowo, "
       "czyli półtora.",
       sub="Mantysa: po przecinku stoi jedynka, a potem zera. Z ukrytą jedynką: 1,1 dwójkowo, czyli 1,5.",
       add=Tex(r"$m = 1.1_2 = 1.5 \qquad x = 1.5 \cdot 2^{-3} = 0.1875$", size=36, color="#ff8fb0", id="r2"))
s = v.scene("Test 2025, zadanie 4 — wynik")
s.step("Mamy więc równanie. Jedna ósma plus jedna trzydziesta druga to zero przecinek jeden pięć sześć dwa pięć, "
       "czyli liczba z wykładu.",
       sub="Mamy więc równanie. 1/8 + 1/32 = 0.15625, czyli liczba z wykładu.",
       add=Tex(r"$\frac{1}{8} + \frac{1}{32} + \frac{1}{K} = 0.1875$", size=44, id="q1"))
s.step("Jeden przez K to zero przecinek jeden osiem siedem pięć minus zero przecinek jeden pięć sześć dwa pięć, "
       "czyli zero przecinek zero trzy jeden dwa pięć. To jedna trzydziesta druga.",
       sub="1/K = 0.1875 − 0.15625 = 0.03125 = 1/32.",
       add=Tex(r"$\frac{1}{K} = 0.1875 - 0.15625 = 0.03125 = \frac{1}{32}$", size=44, color="#ffd75e", id="q2"))
s.step("Odpowiedź: K równa się trzydzieści dwa. Sprawdzamy sąsiadów: K trzydzieści jeden daje czterdzieści jeden, "
       "a K trzydzieści trzy daje trzy f. Tylko trzydzieści dwa pasuje.",
       sub="Odpowiedź: K = 32. Sprawdzamy sąsiadów: K = 31 daje 41, 3e, a K = 33 daje 3f, 3e. Tylko 32 pasuje.",
       add=Row([Box("[green]K = 32[/]", kind="ok", size=40, id="odp"),
                Table([["K", "wynik"], ["31", "41, 3e"], ["[green]32[/]", "[green]40, 3e[/]"], ["33", "3f, 3e"]],
                      size=24, id="sas")], gap=60, id="odprow"))

# ------------------------------------------------------------------ 6. stabilność
s = v.scene("Niedomiar, nadmiar, Horner")
s.step("Liczba dabl mieści się mniej więcej między dziesięć do minus trzysta dwudziestu czterech "
       "a dziesięć do trzysta ośmiu. Mniejszy wynik staje się zerem, to niedomiar. Większy staje się "
       "nieskończonością, to nadmiar.",
       sub="Liczba double mieści się mniej więcej między 10⁻³²⁴ a 10³⁰⁸. Mniejszy wynik staje się zerem "
           "(niedomiar). Większy staje się nieskończonością, inf (nadmiar).",
       add=Table([["wynik", "co się dzieje"], ["≈ 10⁻⁴⁰⁰", "[red]0[/]  (niedomiar)"],
                  ["≈ 10⁻¹⁰⁰ … 10³⁰⁰", "[green]OK[/]"], ["≈ 10⁴⁰⁰", "[red]inf[/]  (nadmiar)"]], size=27, id="zak"))
s.step("Dlatego z A równym trzy e minus dwieście wzór z A razy A daje zero, choć poprawny wynik to pięć. "
       "Po przekształceniu wzoru wychodzi pięć.",
       sub="Dlatego dla A = 3e-200 wzór z A*A daje 0, choć poprawny wynik to 5. Po przekształceniu wzoru wychodzi 5.",
       add=Row([Tex(r"$C\sqrt{A^2+B^2} \rightarrow 0$", size=34, color="#ff8fb0"),
                Tex(r"$C A\sqrt{1+(B/A)^2} \rightarrow 5$", size=34, color="#82d68c")], gap=60, id="hyp"))
s.step("Wielomiany liczymy schematem Hornera: wynik równa się poprzedni wynik razy iks plus kolejny współczynnik. "
       "Wyniki pośrednie nie uciekają poza zakres, więc schemat jest stabilny.",
       sub="Wielomiany liczymy schematem Hornera: p(x,n) = p(x,n−1)·x + a[n]. "
           "Wyniki pośrednie nie uciekają poza zakres, więc schemat jest stabilny.",
       clear=True,
       add=[Tex(r"$p(x,0)=a_0 \qquad p(x,n) = p(x,n-1)\cdot x + a_n$", size=40, id="hor"),
            Text("[yellow]a[0][/] stoi przy [yellow]najwyższej[/] potędze!", size=30, align="center", id="hor2")])

# ------------------------------------------------------------------ 7. podsumowanie
s = v.scene("Zapamiętaj")
s.step("Zapamiętaj przepis. Ułóż bajty od igrek trzy. Rozpisz je na bity. Pierwszy bit to znak, "
       "następne osiem to cecha, od której odejmujesz sto dwadzieścia siedem. "
       "Do mantysy dopisz ukrytą jedynkę.",
       sub="Zapamiętaj przepis. Ułóż bajty od y[3]. Rozpisz je na bity. Pierwszy bit to znak, następne 8 to cecha "
           "(odejmij 127). Do mantysy dopisz ukrytą jedynkę.",
       add=Box("1. bajty od [yellow]y[3][/] (najstarszy)\n2. bity: [blue]znak[/] | [green]8 bitów cechy − 127[/] | "
               "[orange]1,mantysa[/]\n3. x = ± m · 2ᵉ\n4. cofnij działania programu", kind="def", size=28, id="przep"))
s.step("Na końcu cofnij działania z programu, na przykład podzielenie przez dwa albo odjęcie trzech, "
       "i sprawdź sąsiednie wartości K. Powodzenia!",
       sub="Na końcu cofnij działania z programu (np. /= 2 albo -= 3) i sprawdź sąsiednie wartości K. Powodzenia!")

v.render()
