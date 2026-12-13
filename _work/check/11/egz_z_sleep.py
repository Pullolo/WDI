import threading, time
from run2par import run2par

def reader(n):
    global numRe
    mutex.acquire()
    numRe += 1
    if numRe == 1:
        db.acquire()
    mutex.release()
    if n == 1: time.sleep(1)
    numRe -= 1
    if n==2: time.sleep(2)          # WSTAWIONE przed linię (10)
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
run2par(writer, 1, writer, 2)
