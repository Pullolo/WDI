# Rekonstrukcja funkcji run2par z wykładu (oryginału nie znamy).
import threading

def run2par(f1, a1, f2, a2):
    t1 = threading.Thread(target=f1, args=(a1,))
    t2 = threading.Thread(target=f2, args=(a2,))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
