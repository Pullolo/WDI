import sys; sys.path.insert(0,'../../../tools')
from asm_sim import run
s10=open('a10.asm').read(); s11=open('a11.asm').read()
print("a10 cx:", [c for c in range(0,100) if run(s10,init={"cx":c})[1]["si"]==0x14])
print("a11 bx:", [hex(b) for b in range(0,65536) if run(s11,init={"bx":b})[1]["ax"]==0x28])
