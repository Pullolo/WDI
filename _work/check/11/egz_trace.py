# Program z egzaminu + wstawiony sleep przed (10) + ślad: czas, wątek, linia, numRe, db, writerNum
import threading, time, sys
from run2par import run2par
T0 = time.time()
def log(who, line, what=""):
    print(f"t={time.time()-T0:4.1f}  {who:9} ({line:02d}) {what:28} numRe={numRe} db={db._value} mutex={mutex._value} writerNum={writerNum}")

def reader(n):
    global numRe
    me = f"reader({n})"
    mutex.acquire();                      log(me, 3, "mutex.acquire()")
    numRe += 1;                           log(me, 4, "numRe += 1")
    if numRe == 1:
        db.acquire();                     log(me, 6, "db.acquire()")
    mutex.release();                      log(me, 7, "mutex.release()")
    if n == 1: log(me, 8, "zasypia na 1 s"); time.sleep(1); log(me, 8, "budzi się")
    numRe -= 1;                           log(me, 9, "numRe -= 1")
    if n==2: log(me, 10, "WSTAWKA: zasypia na 2 s"); time.sleep(2); log(me, 10, "budzi się")
    if numRe == 0:
        db.release();                     log(me, 11, "db.release()")
    else:                                 log(me, 10, "numRe != 0, bez release")
def writer(n):
    global writerNum
    me = f"writer({n})"
    log(me, 14, "czeka na db.acquire()")
    db.acquire();                         log(me, 14, "db.acquire() przeszedł")
    writerNum += 1;                       log(me, 15, "writerNum += 1")
    if writerNum == 2:
        print("Error: 2 writers")
    if n == 1: log(me, 18, "zasypia na 1 s"); time.sleep(1); log(me, 18, "budzi się")
    writerNum -= 1;                       log(me, 19, "writerNum -= 1")
    db.release();                         log(me, 20, "db.release()")
mutex = threading.Semaphore(1)
db    = threading.Semaphore(1)
numRe = 0
writerNum = 0
log("main", 23, "start")
run2par(reader, 1, reader, 2)
log("main", 25, "czytelnicy skończyli")
run2par(writer, 1, writer, 2)
log("main", 26, "pisarze skończyli")
