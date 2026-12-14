# Sprawdzenie zadan rachunkowych (R1, R2, R4, H5) modulem struct
import struct
def bytes_y(x):  # y[0], y[1], y[2], y[3] jak printf("%x")
    return ",".join("%x" % v for v in struct.pack('<f', x))
def from_y(*y):
    return struct.unpack('<f', bytes(y))[0]
def bits(x):
    v = struct.unpack('>I', struct.pack('>f', x))[0]
    s = format(v, '032b'); return s[0] + ' ' + s[1:9] + ' ' + s[9:]
# R1
print("R1", 4+2+0.5+0.125, 0.25+0.125+0.0625, 0b10110, 1.5/32)
# R2
for x in [12, 0.375, 0.8125, 6.5]:
    print("R2", x, bits(x))
# R4
print("R4", from_y(0,0,0xa0,0x41), from_y(0,0,0x1c,0xc2), bits(-39.0))
# H5: DX:AX = C0A0:0000
def dxax(dx, ax=0):
    return struct.unpack('>f', struct.pack('>I', (dx << 16) | ax))[0]
print("H5", dxax(0xC0A0), dxax(0xC0A0 & 0x7FFF), dxax((0xC0A0 + 0x0080) & 0xFFFF), dxax(0xC0A0 ^ 0x8000))
# tabela potrzebna w tekscie
for x in [1.0, 2.0, 0.5, 4.0, 3.0, 6.0, 0.75, 0.375, -0.375, 100.0, 12.5, 20.0, -39.0, 13.75, 0.1, -2.0, 0.625, 0.3125, 0.0625, 9.0, 2.25]:
    print("%-8s %-14s %s  %s" % (x, bytes_y(x), struct.pack('>f', x).hex(), bits(x)))
