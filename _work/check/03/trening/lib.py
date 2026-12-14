# Pomocnicze: uruchamianie asm_sim ze śledzeniem i generowanie tabelek Markdown
import sys, io, contextlib, re
sys.path.insert(0, "/home/user/WDI/_work/tools")
from asm_sim import run, parse_num

def trace(src, init=None):
    """Zwraca (out, regs, wiersze) — wiersze = lista (instrukcja, {rejestry}, flagi)."""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        out, regs = run(src, init=init or {}, trace=True)
    rows = []
    for line in buf.getvalue().splitlines():
        if "|" not in line:
            continue
        instr, st = line.split("|", 1)
        if "KONIEC" in st:
            continue
        d = dict(re.findall(r"(\w+)=([0-9A-F]+)", st))
        rows.append((instr.strip(), {k: int(v, 16) for k, v in d.items()}))
    return out, regs, rows

def s16(v):
    return v - 65536 if v >= 32768 else v

def md_table(rows, regs=("ax", "bx"), dec=True, skip_print=True):
    head = "| instrukcja | " + " | ".join(r.upper() for r in regs) + " |"
    sep = "|---|" + "---|" * len(regs)
    lines = [head, sep]
    for instr, st in rows:
        if skip_print and instr.lower().startswith("printreg"):
            continue
        instr = instr.split(";")[0].strip()
        cells = []
        for r in regs:
            v = st[r]
            cells.append(f"{v:04X}" + (f" ({v})" if dec else ""))
        lines.append(f"| `{instr}` | " + " | ".join(cells) + " |")
    return "\n".join(lines)

def check(name, src, init=None, expect_out=None, expect_regs=None):
    out, regs = run(src, init=init or {})
    ok = True
    if expect_out is not None and out != expect_out:
        ok = False
    if expect_regs:
        for k, v in expect_regs.items():
            if regs[k] != v:
                ok = False
    print(("OK  " if ok else "!!! ") + name, out, "" if ok else f"  oczekiwano {expect_out} {expect_regs}")
    assert ok, name
    return out, regs
