# Sprawdzenie wszystkich zadan treningowych rozdzialu 08: uruchamia C (gcc) i Pythona,
# a dla zadan "jakie wejscie" robi brute-force po wszystkich wejsciach z rozsadnego zakresu.
import subprocess, os, struct, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__))
TMP = "/tmp/c08_tr"
os.makedirs(TMP, exist_ok=True)

def build(name):
    exe = os.path.join(TMP, name[:-2])
    subprocess.run(["gcc", "-w", "-o", exe, os.path.join(HERE, name), "-lm"], check=True)
    return exe

def run_c(name, inp=""):
    return subprocess.run([build(name)], input=inp, capture_output=True, text=True).stdout

def run_py(name, inp=""):
    return subprocess.run([sys.executable, os.path.join(HERE, name)], input=inp, capture_output=True, text=True).stdout

def show(tag, out):
    print(f"{tag:6s}| " + out.strip().replace("\n", " / "))

# --- zadania "co wypisze"
for n in ["r3.c", "r5.c", "r7.c", "t1.c", "t8.c", "t10a.c", "t10b.c", "t11.c", "t15.c", "h6.c"]:
    show(n, run_c(n))
for n in ["r6.py", "r8.py", "t9.py", "t12.py", "t13.py", "t14.py", "h4.py"]:
    show(n, run_py(n))

# --- zadania odwrotne: brute force
def brute_c(name, inputs, want):
    exe = build(name)
    hits = []
    for v in inputs:
        out = subprocess.run([exe], input=str(v), capture_output=True, text=True).stdout.strip()
        if out == want:
            hits.append(v)
    return hits

def brute_py(name, inputs, want):
    hits = []
    for v in inputs:
        out = subprocess.run([sys.executable, os.path.join(HERE, name)], input=str(v), capture_output=True, text=True).stdout.strip()
        if out == want:
            hits.append(v)
    return hits

Ks = [k for k in range(-300, 301) if k != 0]
print("t2 (float, wejscie 1):", run_c("t2.c", "1").strip())
print("t3 (float, wejscie 25):", run_c("t3.c", "25").strip())
print("t4 K:", brute_c("t4.c", Ks, "3d, 80"))
print("t5 K:", brute_c("t5.c", Ks, "20, 3f"))
print("t6 x:", brute_py("t6.py", range(-60, 61), "3.0"))
print("t7 x:", brute_py("t7.py", range(-60, 61), "13.0"))
print("h1 K:", brute_c("h1.c", Ks, "0,0,40,40"))
print("h2 K:", brute_c("h2.c", Ks, "bf, 40, 0, 0"))
print("h3 x:", brute_py("h3.py", range(-60, 61), "40.0"))
print("h7 K:", brute_c("h7.c", Ks, "3d"))
