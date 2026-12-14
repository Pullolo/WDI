# Ostateczna weryfikacja zadan treningowych rozdzialu 08 (uruchamia gcc/python + brute force).
import subprocess, os, struct, sys
H = os.path.dirname(os.path.abspath(__file__)); T = "/tmp/c08v"; os.makedirs(T, exist_ok=True)
def exe(n):
    e = os.path.join(T, n[:-2]); subprocess.run(["gcc","-w","-o",e,os.path.join(H,n),"-lm"],check=True); return e
def rc(n, i=""): return subprocess.run([exe(n)],input=i,capture_output=True,text=True).stdout.strip()
def rp(n, i=""): return subprocess.run([sys.executable,os.path.join(H,n)],input=i,capture_output=True,text=True).stdout.strip()
def f32(v): return struct.pack('<f', v)          # konwersja double->float jak w C (zaokraglenie)
def hx(b, idx): return ", ".join("%x" % b[i] for i in idx)
exp = {}
def ok(tag, got, want):
    print(("OK  " if got == want else "ZLE ") + tag, repr(got)); assert got == want
ok("R3", rc("r3.c"), "0,0,c0,40")
ok("R5", rc("r5.c"), "3 3.5 6\n3.500000")
ok("R6", rp("r6.py"), "3.5 3 3.0\n8 8.0 2.0 20.0\n2.0 2")
ok("R7", rc("r7.c"), "4, 8, 8")
ok("T1", rc("t1.c"), "0,0,40,40")
ok("T2", rc("t2.c","1"), "c0, 0, 0, 0")
R = [k for k in range(-100000, 100001) if k]
# T3: wejscie float; z.x/2 -> 0,0,48,41 ; dzielenie przez 2 jest dokladne, wiec x = 2*12.5
ok("T3", rc("t3.c","25"), "0, 0, 48, 41")
ok("T4", [k for k in R if hx(f32(1.0/k),[3,2])=="3d, 80"], [16]); ok("T4c", rc("t4.c","16"), "3d, 80")
ok("T5", [k for k in R if hx(f32(0.5+1.0/k),[2,3])=="20, 3f"], [8]); ok("T5c", rc("t5.c","8"), "20, 3f")
ok("T6", [x for x in range(-1000,1001) if rp("t6.py",str(x))=="3.0"] if False else [x for x in range(-1000,1001) if str(x/4-25e-1+0.5e1)=="3.0"], [2]); ok("T6c", rp("t6.py","2"), "3.0")
ok("T7", [x for x in range(-1000,1001) if str(x//4+1e1)=="13.0"], [12,13,14,15]); ok("T7c", rp("t7.py","13"), "13.0")
ok("T8", rc("t8.c"), "be, c0\n0,0,c8,42")
ok("T9", rp("t9.py"), "3")
ok("T10a", rc("t10a.c"), "inf"); ok("T10b", rc("t10b.c"), "1e+100")
ok("T11", rc("t11.c"), "m= 0\nm= 10")
ok("T12", rp("t12.py"), "7 0.0")
ok("T13", rp("t13.py"), "4 inf")
ok("T14", rp("t14.py"), "**2.000609756097561")
ok("T15", rc("t15.c"), "6.33333")
ok("H1", [k for k in R if hx(f32(float(int(30/k))),[0,1,2,3])=="0, 0, 40, 40"], [8,9,10]); ok("H1c", rc("h1.c","9"), "0,0,40,40")
ok("H2", [k for k in R if hx(f32(k/8-1),[3,2,1,0])=="bf, 40, 0, 0"], [2]); ok("H2c", rc("h2.c","2"), "bf, 40, 0, 0")
ok("H3", [x for x in range(-1000,1001) if str(x//3*1e1-2e1)=="40.0"], [18,19,20]); ok("H3c", rp("h3.py","19"), "40.0")
ok("H4", rp("h4.py"), "2 3")
dxax = lambda dx: struct.unpack('>f', struct.pack('>I', dx<<16))[0]
ok("H5a", dxax(0xC0A0), -5.0); ok("H5b", dxax(((0xC0A0 & 0x7FFF)+0x0080)&0xFFFF), 10.0)
ok("H6", rc("h6.c"), "-0.333333")
ok("H7", [k for k in R if hx(f32(k/4.0-1),[3,2])=="c0, 40"], [-8]); ok("H7c", rc("h7.c","-8"), "c0, 40")
print("WSZYSTKO OK")
