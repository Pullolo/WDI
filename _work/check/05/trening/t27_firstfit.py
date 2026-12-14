# first-fit wg slajdu: naglowek n<0 zajety blok |n| komorek, n>0 wolny blok n komorek
def malloc(bl, s):
    for i, n in enumerate(bl):
        if n >= s:
            rest = n - s - 1
            if rest >= 1: bl[i:i+1] = [-s, rest]
            else: bl[i] = -n   # caly blok (gdy reszta nie miesci naglowka + 1 komorki)
            return i
bl = [-3, 4, -2, 4]
malloc(bl, 2); print(bl)
malloc(bl, 1); print(bl)
malloc(bl, 2); print(bl)
