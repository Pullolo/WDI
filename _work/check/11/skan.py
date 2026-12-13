# Wstawia "if n==2: time.sleep(2)" przed każdą linię (01)..(26) programu z egzaminu
# (z wcięciem tej linii), uruchamia i pokazuje, co pojawiło się na wyjściu.
import subprocess, sys
LINES = """def reader(n):
    global numRe
    mutex.acquire()
    numRe += 1
    if numRe == 1:
       db.acquire()
    mutex.release()
    if n == 1: time.sleep(1)
    numRe -= 1
    if numRe == 0:
       db.release()
def writer(n):
    global writerNum
    db.acquire()
    writerNum += 1
    if writerNum == 2:
       print("Error: 2 writers")
    if n == 1: time.sleep(1)
    writerNum -= 1
    db.release()
mutex = threading.Semaphore(1)
db    = threading.Semaphore(1)
numRe = 0
writerNum = 0
run2par(reader, 1, reader, 2)
run2par(writer, 1, writer, 2)""".split("\n")
HEAD = "import threading, time\nfrom run2par import run2par\n"
for k in range(1, 27):
    tgt = LINES[k - 1]
    ind = tgt[:len(tgt) - len(tgt.lstrip())]
    prog = LINES[:k - 1] + [ind + "if n==2: time.sleep(2)"] + LINES[k - 1:]
    src = HEAD + "\n".join(prog) + "\n"
    try:
        r = subprocess.run([sys.executable, "-c", src], capture_output=True, text=True, timeout=15)
        out = r.stdout.strip().replace("\n", " | ")
        err = r.stderr.strip().splitlines()[-1] if r.stderr.strip() else ""
        print(f"przed ({k:02d}): wyjście = {out!r:22} {err}")
    except subprocess.TimeoutExpired:
        print(f"przed ({k:02d}): ZAWIESZENIE (program nie skończył się w 15 s)")
