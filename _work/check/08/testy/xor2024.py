import struct
ok = True
for dx in range(65536):
    bx = dx
    d = dx & 0x7FFF
    bx ^= 0x8000
    d |= bx
    if d != dx ^ 0x8000: ok = False
print("xor bx,0x8000 dziala dla wszystkich DX:", ok)
for x in [-4.0, 4.0, 0.15625, -2.5, 7.0]:
    v = struct.unpack('>I', struct.pack('>f', x))[0]
    dx, ax = v >> 16, v & 0xFFFF
    bx = dx; dx &= 0x7FFF; bx ^= 0x8000; dx |= bx
    y = struct.unpack('>f', struct.pack('>I', (dx << 16) | ax))[0]
    print(x, "DX:AX=%04X:%04X" % (v>>16, v & 0xFFFF), "->", "%04X:%04X" % (dx, ax), y)
# inne kandydaty na ??? bx, ****
cands = {"xor 8000": lambda b: b ^ 0x8000, "add 8000": lambda b: (b + 0x8000) & 0xFFFF,
         "sub 8000": lambda b: (b - 0x8000) & 0xFFFF, "not": lambda b: (~b) & 0xFFFF,
         "and 8000": lambda b: b & 0x8000, "or 8000": lambda b: b | 0x8000}
for name, f in cands.items():
    good = all(((dx & 0x7FFF) | f(dx)) == dx ^ 0x8000 for dx in range(65536))
    print(name, good)
