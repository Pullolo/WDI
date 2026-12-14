# Rysunki do rozdziału 03 -> _work/notatki_src/img/03-*.png
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch
OUT = "/home/user/WDI/_work/notatki_src/img/"

def box(ax, x, y, w, h, txt, fc="#dbe9ff", ec="#2a5caa", fs=12, bold=False, r=0.02):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.0,rounding_size={r}", fc=fc, ec=ec, lw=1.6))
    ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=fs, weight="bold" if bold else "normal")

# 1) architektura komputera
fig, ax = plt.subplots(figsize=(11, 5.6)); ax.set_xlim(0, 11); ax.set_ylim(0, 5.6); ax.axis("off")
box(ax, 0.2, 0.6, 4.6, 4.5, "", fc="#eef4ff")
ax.text(2.5, 4.8, "Mikroprocesor", ha="center", fontsize=14, weight="bold")
box(ax, 0.4, 3.2, 1.9, 1.2, "Jednostka\nsterująca", fs=11)
box(ax, 0.4, 2.3, 1.9, 0.7, "Licznik rozkazów\n(IC, w 8086: IP)", fc="#fff3c4", ec="#b8860b", fs=9.5)
box(ax, 0.4, 1.4, 1.9, 0.7, "Słowo stanu\n(flagi: SF, ZF, …)", fc="#fff3c4", ec="#b8860b", fs=9.5)
for i, r in enumerate(["AX", "BX", "CX", "DX"]):
    box(ax, 2.5, 3.6 - i * 0.62, 1.0, 0.5, r, fc="#ffe9a8", ec="#b8860b", fs=11)
ax.text(3.0, 1.0, "rejestry", ha="center", fontsize=10, style="italic")
box(ax, 3.7, 1.4, 0.95, 2.7, "ALU\n\n+  −\n×  ÷", fs=11)
ax.text(4.17, 1.0, "jedn. arytm.-\nlogiczna", ha="center", fontsize=8.5, style="italic")
# magistrala
ax.plot([5.4, 5.4], [0.4, 5.2], color="#2a5caa", lw=4)
ax.text(5.55, 0.4, "magistrala systemowa", rotation=90, fontsize=11, color="#2a5caa", va="bottom")
ax.plot([4.8, 5.4], [2.85, 2.85], color="#2a5caa", lw=3)
# pamięć
ax.text(7.9, 5.2, "Pamięć", ha="center", fontsize=14, weight="bold")
vals = [("10", "4", "kod operacji"), ("11", "1", "argument 1"), ("12", "1", "argument 2"),
        ("13", "0", "kod operacji"), ("14", "0", "argument 1"), ("15", "1", "argument 2")]
for i, (adr, v, opis) in enumerate(vals):
    y = 4.55 - i * 0.55
    ax.add_patch(Rectangle((7.0, y), 1.0, 0.5, fc="#fff9c4" if i < 3 else "#e1f5e1", ec="#555"))
    ax.text(7.5, y + 0.25, v, ha="center", va="center", fontsize=13, weight="bold")
    ax.text(6.85, y + 0.25, adr, ha="right", va="center", fontsize=11, color="#8a6d00")
    ax.text(8.1, y + 0.25, opis, va="center", fontsize=9.5, color="#444")
ax.text(9.65, 4.05, "R1 ← 1", fontsize=12, color="#8a6d00", weight="bold")
ax.text(9.65, 2.4, "R0 ← R0+R1", fontsize=12, color="#2e7d32", weight="bold")
ax.text(6.85, 4.62 + 0.45, "adres", ha="right", fontsize=9, color="#8a6d00")
ax.plot([5.4, 7.0], [3.5, 3.5], color="#2a5caa", lw=3)
box(ax, 6.2, 0.35, 1.9, 0.75, "Urządzenie\nwejścia-wyjścia", fc="#e8e8e8", ec="#666", fs=9.5)
box(ax, 8.4, 0.35, 1.9, 0.75, "Urządzenie\nwejścia-wyjścia", fc="#e8e8e8", ec="#666", fs=9.5)
ax.plot([5.4, 6.2], [0.72, 0.72], color="#2a5caa", lw=3)
fig.savefig(OUT + "03-komputer.png", dpi=130, bbox_inches="tight", facecolor="white"); plt.close(fig)

# 2) rejestry
fig, ax = plt.subplots(figsize=(11, 4.6)); ax.set_xlim(0, 11); ax.set_ylim(0, 4.6); ax.axis("off")
regs = ["AX", "BX", "CX", "DX", "SI", "DI"]
for i, r in enumerate(regs):
    y = 3.7 - i * 0.6
    ax.add_patch(Rectangle((1.0, y), 1.8, 0.52, fc="#c9d8f5", ec="#2a5caa"))
    ax.add_patch(Rectangle((2.8, y), 1.8, 0.52, fc="#ffe9a8", ec="#b8860b"))
    ax.text(0.85, y + 0.26, "E" + r, ha="right", va="center", fontsize=11, color="#2a5caa")
    ax.text(3.7, y + 0.26, r, ha="center", va="center", fontsize=12, weight="bold")
ax.annotate("", xy=(1.0, 4.42), xytext=(4.6, 4.42), arrowprops=dict(arrowstyle="<->", color="#2a5caa"))
ax.text(2.8, 4.48, "32 bity (EAX …)", ha="center", fontsize=10, color="#2a5caa")
ax.annotate("", xy=(2.8, 0.45), xytext=(4.6, 0.45), arrowprops=dict(arrowstyle="<->", color="#b8860b"))
ax.text(3.7, 0.12, "16 bitów = 4 cyfry hex", ha="center", fontsize=10, color="#8a6d00")
# DX:AX
ax.text(8.0, 3.9, "mul / div: para DX:AX = liczba 32-bitowa", ha="center", fontsize=12, weight="bold")
ax.add_patch(Rectangle((6.0, 2.7), 2.0, 0.7, fc="#f8d7da", ec="#a33"))
ax.add_patch(Rectangle((8.0, 2.7), 2.0, 0.7, fc="#ffe9a8", ec="#b8860b"))
ax.text(7.0, 3.05, "DX = 0001", ha="center", va="center", fontsize=13, family="monospace", weight="bold")
ax.text(9.0, 3.05, "AX = 5F90", ha="center", va="center", fontsize=13, family="monospace", weight="bold")
ax.text(7.0, 2.45, "starsze 16 bitów", ha="center", fontsize=10, color="#a33")
ax.text(9.0, 2.45, "młodsze 16 bitów", ha="center", fontsize=10, color="#8a6d00")
ax.text(8.0, 1.75, "0x00015F90 = 1·65536 + 24464 = 90000 = 300·300", ha="center", fontsize=11)
ax.text(8.0, 1.2, "(wynik:  mov ax, 300 / mov bx, 300 / mul bx)", ha="center", fontsize=10, family="monospace", color="#444")
fig.savefig(OUT + "03-rejestry.png", dpi=130, bbox_inches="tight", facecolor="white"); plt.close(fig)

# 3) maszyna Turinga
fig, ax = plt.subplots(figsize=(11, 3.0)); ax.set_xlim(0, 11); ax.set_ylim(0, 3.0); ax.axis("off")
tape = ["1", "0", "1", "b", "b", "b", "b", "b", "b"]
for i, s in enumerate(tape):
    ax.add_patch(Rectangle((2.2 + i * 0.85, 1.2), 0.85, 0.75, fc="#e3f0ff", ec="#2a5caa"))
    ax.text(2.2 + i * 0.85 + 0.425, 1.575, s, ha="center", va="center", fontsize=15,
            color="#2e7d32" if s == "b" else "black", style="italic" if s == "b" else "normal", weight="bold")
ax.text(2.2 + 9 * 0.85 + 0.15, 1.5, "…", fontsize=18)
ax.add_patch(Rectangle((2.2, 1.12), 0.85, 0.91, fill=False, ec="#d4a000", lw=4))
ax.text(2.62, 2.25, "głowica\n(czyta/pisze)", ha="center", fontsize=10, color="#8a6d00")
ax.add_patch(matplotlib.patches.Ellipse((1.0, 1.575), 1.3, 0.8, fc="#b2dfdb", ec="#00695c"))
ax.text(1.0, 1.575, "S0", ha="center", va="center", fontsize=15, weight="bold")
ax.text(1.0, 2.15, "stan", ha="center", fontsize=11)
ax.text(6.5, 2.35, "nieskończona taśma", ha="center", fontsize=12, color="#2a5caa")
ax.text(6.5, 0.55, "b = pusta komórka (ang. blank)", ha="center", fontsize=11, color="#2e7d32")
fig.savefig(OUT + "03-turing.png", dpi=130, bbox_inches="tight", facecolor="white"); plt.close(fig)
print("ok")
