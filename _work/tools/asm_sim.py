# -*- coding: utf-8 -*-
"""
asm_sim.py — symulator podzbioru asemblera x86 (NASM, tryb jak na wykładzie WDI: rejestry 16-bitowe
AX, BX, CX, DX, SI, DI, SP, BP + ich 32-bitowe wersje EAX... i 8-bitowe AL/AH...).

Konwencje z wykładu (Nawrocki, WDI):
  * PUSH/POP rejestru 16-bitowego -> 2 bajty;  CALL/RET -> 4 bajty (adres powrotu 32-bitowy)
  * stos rośnie w dół: PUSH/CALL zmniejszają SP, POP/RET zwiększają
  * MUL z  (16-bit):  DX:AX = AX * z (bez znaku);   DIV z: AX = (DX:AX) / z,  DX = (DX:AX) % z
  * printReg r  -> wypisuje "r = XXXX" (hex, 4 cyfry dla rejestru 16-bit);  return0 -> koniec
  * Start od etykiety _start: (jeśli jest), w przeciwnym razie od pierwszej linii.

Użycie:
  python asm_sim.py plik.asm [--trace] [--sp 0x1000] [--set bx=5 --set cx=3]
  echo "mov ax, 5" | python asm_sim.py - --trace
W Pythonie:
  from asm_sim import run
  out, regs = run(src, init={"bx": 5}, trace=False)   # out = lista wypisanych linii

Obsługiwane: mov add sub and or xor not neg inc dec mul div imul(1-arg) cmp test shl shr
             jmp je jz jne jnz jg jnle jge jnl jl jnge jle jng ja jnbe jae jnb jb jnae jbe jna
             call ret push pop nop printReg return0 ; komentarze ; etykiety "x:" (także z instrukcją
             w tej samej linii) ; numery linii w nawiasach "(01)" na początku są ignorowane.
Liczby: 17, -17, 0x1F, 1Fh, 0b101, 'A'.
"""
import re
import sys

R32 = ["eax", "ebx", "ecx", "edx", "esi", "edi", "esp", "ebp"]
R16 = {r[1:]: r for r in R32}                       # ax -> eax ...
R8 = {"al": ("eax", 0), "ah": ("eax", 8), "bl": ("ebx", 0), "bh": ("ebx", 8),
      "cl": ("ecx", 0), "ch": ("ecx", 8), "dl": ("edx", 0), "dh": ("edx", 8)}


class AsmError(Exception):
    pass


class CPU:
    def __init__(self, sp=0x1000, init=None):
        self.r = {k: 0 for k in R32}
        self.r["esp"] = sp
        self.mem = {}          # adres -> (rozmiar, wartość)
        self.ZF = self.SF = self.CF = self.OF = 0
        for k, v in (init or {}).items():
            self.set(k.lower(), v)

    # -- rejestry
    def size(self, name):
        if name in R32:
            return 32
        if name in R16:
            return 16
        if name in R8:
            return 8
        raise AsmError(f"nieznany rejestr {name}")

    def get(self, name):
        if name in R32:
            return self.r[name]
        if name in R16:
            return self.r[R16[name]] & 0xFFFF
        if name in R8:
            full, sh = R8[name]
            return (self.r[full] >> sh) & 0xFF
        raise AsmError(f"nieznany rejestr {name}")

    def set(self, name, v):
        if name in R32:
            self.r[name] = v & 0xFFFFFFFF
        elif name in R16:
            f = R16[name]
            self.r[f] = (self.r[f] & 0xFFFF0000) | (v & 0xFFFF)
        elif name in R8:
            f, sh = R8[name]
            self.r[f] = (self.r[f] & ~(0xFF << sh) & 0xFFFFFFFF) | ((v & 0xFF) << sh)
        else:
            raise AsmError(f"nieznany rejestr {name}")

    # -- stos
    def push(self, val, nbytes):
        self.r["esp"] = (self.r["esp"] - nbytes) & 0xFFFFFFFF
        self.mem[self.r["esp"]] = (nbytes, val)

    def pop(self, nbytes):
        a = self.r["esp"]
        if a not in self.mem:
            raise AsmError(f"POP z pustego/nieznanego miejsca stosu (SP={a:#x})")
        n, v = self.mem[a]
        if n != nbytes:
            # wykład: mieszanie 2- i 4-bajtowych elementów jest możliwe (sztuczki na egzaminie);
            # odtwarzamy bajty little-endian
            data = bytearray()
            addr = a
            while len(data) < nbytes:
                if addr not in self.mem:
                    raise AsmError(f"POP: brak danych na stosie pod {addr:#x}")
                k, w = self.mem[addr]
                data += int(w).to_bytes(k, "little")
                addr += k
            v = int.from_bytes(data[:nbytes], "little")
            # usuń zużyte wpisy, resztę zostaw jako częściowe
            addr = a
            used = 0
            while used < nbytes:
                k, w = self.mem.pop(addr)
                if used + k > nbytes:   # częściowo zużyty element -> reszta zostaje
                    rest = int(w).to_bytes(k, "little")[nbytes - used:]
                    self.mem[addr + (nbytes - used)] = (len(rest), int.from_bytes(rest, "little"))
                used += k
                addr += k
        else:
            del self.mem[a]
        self.r["esp"] = (a + nbytes) & 0xFFFFFFFF
        return v

    def flags_sub(self, a, b, bits):
        m = (1 << bits) - 1
        res = (a - b) & m
        self.ZF = int(res == 0)
        self.SF = (res >> (bits - 1)) & 1
        self.CF = int((a & m) < (b & m))
        sa, sb, sr = (a >> (bits - 1)) & 1, (b >> (bits - 1)) & 1, self.SF
        self.OF = int(sa != sb and sr != sa)
        return res

    def flags_add(self, a, b, bits):
        m = (1 << bits) - 1
        full = (a & m) + (b & m)
        res = full & m
        self.ZF = int(res == 0)
        self.SF = (res >> (bits - 1)) & 1
        self.CF = int(full > m)
        sa, sb = (a >> (bits - 1)) & 1, (b >> (bits - 1)) & 1
        self.OF = int(sa == sb and self.SF != sa)
        return res

    def flags_logic(self, res, bits):
        m = (1 << bits) - 1
        res &= m
        self.ZF = int(res == 0)
        self.SF = (res >> (bits - 1)) & 1
        self.CF = self.OF = 0
        return res


def parse_num(t):
    t = t.strip()
    neg = t.startswith("-")
    if neg:
        t = t[1:].strip()
    if re.fullmatch(r"'.'", t):
        v = ord(t[1])
    elif re.fullmatch(r"0[xX][0-9a-fA-F]+", t):
        v = int(t, 16)
    elif re.fullmatch(r"[0-9][0-9a-fA-F]*[hH]", t):
        v = int(t[:-1], 16)
    elif re.fullmatch(r"0[bB][01]+", t):
        v = int(t[2:], 2)
    elif re.fullmatch(r"[0-9]+", t):
        v = int(t)
    else:
        raise AsmError(f"nie rozumiem liczby/operandu: {t!r}")
    return -v if neg else v


JUMPS = {
    "jmp": lambda c: True,
    "je": lambda c: c.ZF, "jz": lambda c: c.ZF,
    "jne": lambda c: not c.ZF, "jnz": lambda c: not c.ZF,
    "jg": lambda c: not c.ZF and c.SF == c.OF, "jnle": lambda c: not c.ZF and c.SF == c.OF,
    "jge": lambda c: c.SF == c.OF, "jnl": lambda c: c.SF == c.OF,
    "jl": lambda c: c.SF != c.OF, "jnge": lambda c: c.SF != c.OF,
    "jle": lambda c: c.ZF or c.SF != c.OF, "jng": lambda c: c.ZF or c.SF != c.OF,
    "ja": lambda c: not c.CF and not c.ZF, "jnbe": lambda c: not c.CF and not c.ZF,
    "jae": lambda c: not c.CF, "jnb": lambda c: not c.CF, "jnc": lambda c: not c.CF,
    "jb": lambda c: c.CF, "jnae": lambda c: c.CF, "jc": lambda c: c.CF,
    "jbe": lambda c: c.CF or c.ZF, "jna": lambda c: c.CF or c.ZF,
}


def parse(src):
    prog, labels = [], {}
    for raw in src.splitlines():
        line = raw.split(";")[0].strip()
        line = re.sub(r"^\(\d+\)\s*", "", line)
        while True:
            m = re.match(r"^([A-Za-z_.$][\w.$]*)\s*:\s*(.*)$", line)
            if not m:
                break
            labels[m.group(1).lower()] = len(prog)
            line = m.group(2).strip()
        if not line:
            continue
        parts = line.split(None, 1)
        op = parts[0].lower()
        args = [a.strip() for a in parts[1].split(",")] if len(parts) > 1 else []
        prog.append((op, args, raw.strip()))
    return prog, labels


def run(src, init=None, sp=0x1000, trace=False, max_steps=200000):
    prog, labels = parse(src)
    c = CPU(sp=sp, init=init)
    out = []
    pc = labels.get("_start", 0)
    RET_BASE = 0x40000000   # „adresy” powrotu kładzione przez CALL (32-bit)

    def val(a, bits_hint=16):
        al = a.lower()
        if al in R32 or al in R16 or al in R8:
            return c.get(al)
        return parse_num(a) & ((1 << bits_hint) - 1)

    def bits_of(a):
        return c.size(a.lower())

    steps = 0
    while 0 <= pc < len(prog):
        steps += 1
        if steps > max_steps:
            raise AsmError("za dużo kroków (pętla nieskończona?)")
        op, args, raw = prog[pc]
        npc = pc + 1
        if op in ("mov",):
            d = args[0].lower()
            c.set(d, val(args[1], bits_of(d)))
        elif op in ("add", "sub", "cmp", "and", "or", "xor", "test"):
            d = args[0].lower()
            b = bits_of(d)
            x, y = c.get(d), val(args[1], b)
            if op == "add":
                c.set(d, c.flags_add(x, y, b))
            elif op == "sub":
                c.set(d, c.flags_sub(x, y, b))
            elif op == "cmp":
                c.flags_sub(x, y, b)
            elif op == "and":
                c.set(d, c.flags_logic(x & y, b))
            elif op == "or":
                c.set(d, c.flags_logic(x | y, b))
            elif op == "xor":
                c.set(d, c.flags_logic(x ^ y, b))
            elif op == "test":
                c.flags_logic(x & y, b)
        elif op in ("inc", "dec", "neg", "not"):
            d = args[0].lower()
            b = bits_of(d)
            x = c.get(d)
            if op == "inc":
                cf = c.CF; c.set(d, c.flags_add(x, 1, b)); c.CF = cf
            elif op == "dec":
                cf = c.CF; c.set(d, c.flags_sub(x, 1, b)); c.CF = cf
            elif op == "neg":
                c.set(d, c.flags_sub(0, x, b)); c.CF = int(x != 0)
            else:
                c.set(d, (~x) & ((1 << b) - 1))
        elif op in ("shl", "sal", "shr"):
            d = args[0].lower(); b = bits_of(d); n = val(args[1], 8)
            x = c.get(d)
            res = (x << n) if op != "shr" else (x >> n)
            c.set(d, c.flags_logic(res, b))
        elif op == "mul":
            s = args[0].lower(); b = bits_of(s)
            if b == 16:
                p = c.get("ax") * c.get(s)
                c.set("ax", p & 0xFFFF); c.set("dx", p >> 16)
                c.CF = c.OF = int((p >> 16) != 0)
            elif b == 8:
                p = c.get("al") * c.get(s); c.set("ax", p & 0xFFFF)
            else:
                p = c.get("eax") * c.get(s)
                c.set("eax", p & 0xFFFFFFFF); c.set("edx", p >> 32)
        elif op == "imul" and len(args) == 1:
            s = args[0].lower()
            def sx(v, b): return v - (1 << b) if v >> (b - 1) else v
            p = sx(c.get("ax"), 16) * sx(c.get(s), 16)
            p &= 0xFFFFFFFF
            c.set("ax", p & 0xFFFF); c.set("dx", p >> 16)
        elif op == "div":
            s = args[0].lower(); b = bits_of(s)
            z = c.get(s)
            if z == 0:
                raise AsmError(f"dzielenie przez zero: {raw}")
            if b == 16:
                n = (c.get("dx") << 16) | c.get("ax")
                q, r = divmod(n, z)
                if q > 0xFFFF:
                    raise AsmError(f"przepełnienie DIV (iloraz {q} > 0xFFFF): {raw}")
                c.set("ax", q); c.set("dx", r)
            elif b == 8:
                n = c.get("ax"); q, r = divmod(n, z)
                c.set("al", q); c.set("ah", r)
            else:
                n = (c.get("edx") << 32) | c.get("eax"); q, r = divmod(n, z)
                c.set("eax", q); c.set("edx", r)
        elif op in JUMPS:
            if JUMPS[op](c):
                t = args[0].lower()
                if t not in labels:
                    raise AsmError(f"brak etykiety {t}")
                npc = labels[t]
        elif op == "call":
            t = args[0].lower()
            if t not in labels:
                raise AsmError(f"brak etykiety {t}")
            c.push(RET_BASE + pc + 1, 4)
            npc = labels[t]
        elif op == "ret":
            a = c.pop(4)
            if not (RET_BASE <= a < RET_BASE + len(prog) + 1):
                raise AsmError(f"RET zdjął ze stosu coś, co nie jest adresem powrotu ({a:#x}) — "
                               f"zostawiam (na wykładzie tak bywa w zadaniach-pułapkach)")
            npc = a - RET_BASE
        elif op == "push":
            s = args[0].lower()
            if s in R32:
                c.push(c.get(s), 4)
            else:
                c.push(val(args[0], 16), 2)
        elif op == "pop":
            d = args[0].lower()
            c.set(d, c.pop(4 if d in R32 else 2))
        elif op == "printreg":
            d = args[0].lower()
            w = {32: 8, 16: 4, 8: 2}[bits_of(d)]
            out.append(f"{d} = {c.get(d):0{w}X}")
        elif op in ("return0", "hlt"):
            if trace:
                print(f"{raw:<32} | KONIEC")
            break
        elif op == "nop":
            pass
        else:
            raise AsmError(f"nieobsługiwana instrukcja: {raw}")
        if trace:
            st = " ".join(f"{n}={c.get(n):04X}" for n in ("ax", "bx", "cx", "dx", "si", "di", "sp"))
            print(f"{raw:<32} | {st}  ZF={c.ZF} SF={c.SF} CF={c.CF} OF={c.OF}")
        pc = npc
    regs = {n: c.get(n) for n in ("ax", "bx", "cx", "dx", "si", "di", "sp", "bp")}
    regs["start_sp"] = sp
    return out, regs


if __name__ == "__main__":
    import argparse
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--trace", action="store_true")
    ap.add_argument("--sp", default="0x1000")
    ap.add_argument("--set", action="append", default=[], help="np. --set bx=5")
    a = ap.parse_args()
    src = sys.stdin.read() if a.file == "-" else open(a.file, encoding="utf-8").read()
    init = {}
    for kv in a.set:
        k, v = kv.split("=")
        init[k.strip()] = parse_num(v)
    out, regs = run(src, init=init, sp=parse_num(a.sp), trace=a.trace)
    print("\n".join(out) if out else "(printReg nic nie wypisał)")
    print("końcowe rejestry:", " ".join(f"{k}={v:04X}" for k, v in regs.items() if k != "start_sp"))
