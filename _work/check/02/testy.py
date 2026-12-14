# -*- coding: utf-8 -*-
"""Sprawdzenie wszystkich zadań o układach cyfrowych z dawnych testów (symulatorem sim.py)."""
from itertools import product
from sim import *

print("=== Test 2022-12-15-A, zad. 1 (tablica prawdy, dekoder + AND/OR) ===")
for X, Y in product((0, 1), repeat=2):
    nX, nY = NOT(X), NOT(Y)
    g1 = AND(nX, nY)   # górna bramka AND (X=0, Y=0)
    g2 = AND(nX, Y)    # druga
    g3 = AND(X, nY)    # trzecia
    g4 = AND(X, Y)     # czwarta
    a1 = AND(g1, g2)
    a2 = AND(g2, g3)
    Z = OR(a1, a2, g4)
    print(X, Y, "->", "g1..g4 =", g1, g2, g3, g4, " a1,a2 =", a1, a2, " Z =", Z)
print("oficjalnie: 0 0 0 1")

print("\n=== Test 2023-12-21-A, zad. 5 ===")
G = Wave(0, [1.0, 2.0])     # t0 = 0.5, impuls G od 1 do 2, t2 = 2.5
ffs = {
    "Q2": (lambda q, x: NOT(q["Q0"]), lambda q, x: x["G"]),
    "Q1": (lambda q, x: q["Q2"], lambda q, x: AND(q["Q2"], NOT(x["G"]))),
    "Q0": (lambda q, x: q["Q1"], lambda q, x: AND(q["Q1"], x["G"])),
}
q, h = simulate(ffs, {"G": G}, {"Q0": 0, "Q1": 0, "Q2": 0}, verbose=True)
print("t2:", q, " oficjalnie: Q0=0, Q1=1, Q2=1")

print("\n=== Test 2023-12-21-B, zad. 5 ===")
ffs = {
    "Q0": (lambda q, x: NOT(q["Q2"]), lambda q, x: x["G"]),
    "Q1": (lambda q, x: q["Q0"], lambda q, x: AND(q["Q0"], NOT(x["G"]))),
    "Q2": (lambda q, x: q["Q1"], lambda q, x: AND(q["Q1"], x["G"])),
}
q, h = simulate(ffs, {"G": G}, {"Q0": 0, "Q1": 0, "Q2": 0}, verbose=True)
print("t2:", q, " oficjalnie: Q0=1, Q1=1, Q2=0")

print("\n=== Test 2024-12-19-A, zad. 1 (dwie bramki Toffoli) ===")
for a, b in product((0, 1), repeat=2):
    a1, b1, x1 = toffoli(a, b, 0)
    a2, b2, Y = toffoli(a1, b1, x1)
    print(a, b, "-> po 1. bramce x =", x1, " Y =", Y)
print("oficjalnie: 0 0 0 0")

print("\n=== Test 2025-12-19, zad. 7 (= Test-Wdi-2026-CLEAR zad. 7) ===")
# wymiary odczytane z rysunku: zbocza narastające C w 1,2,3,4,5; X: 0->1 w 0.65, 1->0 w 3.65, 0->1 w 4.65, 1->0 w 5.65; t = 6.15
C = clock(1.0, 5, 1.0, 0.35)
X = Wave(0, [0.65, 3.65, 4.65, 5.65])
ffs = {
    "Y2": (lambda q, x: x["X"], lambda q, x: x["C"]),
    "Y1": (lambda q, x: q["Y2"], lambda q, x: x["C"]),
    "Y0": (lambda q, x: q["Y1"], lambda q, x: x["C"]),
}
q, h = simulate(ffs, {"X": X, "C": C}, {"Y2": 0, "Y1": 0, "Y0": 0}, t_end=6.15)
for k, (t, who, qq) in enumerate(h, 1):
    print(f"  zbocze {k} (t={t}): X={X.value(t)} -> Y2Y1Y0 = {qq['Y2']}{qq['Y1']}{qq['Y0']}")
v = q["Y2"] * 4 + q["Y1"] * 2 + q["Y0"]
print("wynik:", v, " oficjalnie: 5")

print("\n=== Egzamin 2024-02-07, zad. 4 (2 multipleksery + przerzutnik D) ===")
sol = []
for A, B, Cc in product((0, 1), repeat=3):
    alfa = AND(A, NOT(B))
    D = mux([alfa, alfa], Cc)           # górny multiplekser, adres = C
    CL = mux([B, Cc], Cc)               # dolny multiplekser, adres = C
    # stan początkowy: wszystko 0 (CL = 0), Y = 0; potem ustawiamy A, B, C
    q, h = simulate({"Y": (lambda q, x: x["D"], lambda q, x: x["CL"])},
                    {"D": Wave(0, [1.0] if D else []), "CL": Wave(0, [1.5] if CL else [])}, {"Y": 0})
    print(A, B, Cc, "-> alfa =", alfa, " D =", D, " CL =", CL, " Y =", q["Y"])
    if q["Y"] == 1:
        sol.append((A, B, Cc))
print("rozwiązania:", sol, " oficjalnie: A=1, B=0, C=1")

print("\n=== Egzamin poprawkowy 2024-02-19, zad. 1 (multiplekser, wszystkie D = A1) ===")
for A1, A0 in product((0, 1), repeat=2):
    print(A1, A0, "-> Y =", mux([A1, A1, A1, A1], A1, A0))
print("oficjalnie: 0 0 1 1")
