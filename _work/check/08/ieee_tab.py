import struct
def b(x):  # bajty y[0..3] (little-endian) jak printf %x
    return ",".join("%x" % v for v in struct.pack('<f', x))
def big(x):
    return struct.pack('>f', x).hex()
def bits(x):
    v = struct.unpack('>I', struct.pack('>f', x))[0]
    s = format(v, '032b'); return s[0] + ' ' + s[1:9] + ' ' + s[9:]
for x in [1.0, 2.0, 4.0, 5.0, 0.5, 0.25, 0.125, 0.15625, 0.1875, 0.625, 1.25, 2.5, 7.0, 10.0, -2.0, -2.5, -4.0, 0.1, 0.375, 1.5, 9.5, 3.0, 0.75, 6.0, 12.0, -0.15625, 0.0, -0.0, 1/3]:
    print("%-10s y[0..3]=%-14s  hex(big)=%s  %s" % (x, b(x), big(x), bits(x)))
def frombytes(*y):  # y[0],y[1],y[2],y[3]
    return struct.unpack('<f', bytes(y))[0]
print(frombytes(0,0,0x40,0x3e), frombytes(0,0,0x20,0x3f)*2, frombytes(0,0,0x20,0x40)*2, frombytes(0,0,0x80,0x40)+3, 1/frombytes(0,0,0,0x3e))
# szeregi 3e20 -> 3ea0 -> 3f20...
for h in [0x3e20, 0x3ea0, 0x3f20, 0x3fa0, 0x4020]:
    print(hex(h), struct.unpack('>f', struct.pack('>I', h<<16))[0])
print(struct.unpack('>f', bytes.fromhex('c0a00000'))[0], struct.unpack('>f', bytes.fromhex('40a00000'))[0])
print(struct.pack('>f', float('inf')).hex(), struct.pack('>f', float('nan')).hex())
# range for 3e40xxxx
lo = struct.unpack('>f', bytes.fromhex('3e400000'))[0]; hi = struct.unpack('>f', bytes.fromhex('3e40ffff'))[0]
print(lo, hi, hi-lo, 1/(lo-5/32), 1/(hi-5/32))
