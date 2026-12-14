# -*- coding: utf-8 -*-
"""
mdanim — mały silnik do animowanych wyjaśnień z lektorem (Piper offline pl_PL-darkman; opcjonalnie edge-tts).

Użycie (skrypt tematu):

    import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    from mdanim import *

    v = Video("01-logika", "Elementy logiki")
    s = v.scene("Co to jest zdanie?")
    s.step("Zdanie to stwierdzenie, które jest albo prawdziwe, albo fałszywe.",
           add=Text("**Zdanie** = prawda [green]1[/] albo fałsz [red]0[/]", id="def"))
    s.step("Na przykład: dwa plus dwa równa się pięć. To zdanie fałszywe.",
           add=Tex(r"$2+2=5$", id="ex"), highlight="ex")
    v.render()

Każdy krok (step) = jedno zdanie/kilka zdań lektora + zmiany na ekranie,
które pojawiają się na początku tej narracji. Czas kroku = długość nagrania.

Elementy:
  Text(markup, size=34, align="left"|"center", width=None, id=None)
      markup: **pogrubienie**, kolory: [yellow]..[/], [green], [red], [blue],
      [orange], [purple], [gray]. Zawijanie wierszy automatyczne. '\n' = nowa linia.
  Tex(r"$...$", size=40, color="white", id=None)  — wzór matplotlib mathtext
  Table(rows, header=True, size=30, colors={(r,c): "green"}, col_w=None, id=None)
      rows: lista wierszy (lista stringów, markup jak w Text). colors: tło komórek.
  Box(markup, kind="info"|"warn"|"ok"|"def", size=30, title=None, id=None)
  Image(path, height=None, width=None, id=None)
  Figure(draw_fn, w=6, h=3.5, id=None) — draw_fn(fig, ax) rysuje matplotlib (ciemny motyw)
  Row([el1, el2, ...], gap=40, id=None) — elementy obok siebie
  Spacer(h)
  Code(src, lang="python"|"c"|"cpp"|"asm"|"awk"|"text", size=26, hl=None, marks=None,
       arrow=None, notes=None, numbers=False, title=None, width=None, id=None)
      Listing kodu: czcionka mono + kolorowanie składni (pygments). Linie numerujemy od 1.
      hl=3 lub [3,4]      — żółte tło linii (np. „ta linia teraz się wykonuje”)
      marks={2:"green", 5:"red"} — kolorowe tło wybranych linii
      arrow=3             — strzałka ▶ przy linii 3 (wskaźnik wykonania; miejsce na nią
                            jest zawsze zarezerwowane, więc kod nie skacze)
      notes={3:"[yellow]ax = 5[/]"} — komentarz (markup) po prawej stronie linii,
                            np. stan rejestrów/zmiennych w śledzeniu programu
      title="program.c"   — mały podpis nad kodem
      width=900           — minimalna szerokość ramki (podawaj stałą przy kolejnych
                            update tej samej ramki, żeby kod nie „skakał”)

Operacje kroku: add=, remove= (id/lista), update=(id, NowyElement) lub lista par,
sub="..." (tekst napisów, jeśli say jest zapisane fonetycznie, np. say="rejestr A X", sub="rejestr AX"),
highlight= (id/lista — ramka tylko w tym kroku), pause= (dodatkowe sekundy ciszy),
clear=True (usuwa wszystko poza nagłówkiem przed dodaniem).
Pozycja: elementy układają się od góry w dół. Element może mieć at=(x, y)
(lewy-górny róg w pikselach, ekran 1280x720) — wtedy nie zajmuje miejsca w przepływie.
"""
import os, re, sys, json, hashlib, subprocess, shutil, math

from PIL import Image as PILImage, ImageDraw, ImageFont

for _s in (sys.stdout, sys.stderr):   # konsola Windows (cp1250) nie zna np. „Π”
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

W, H = 1280, 720
FPS = 30
TRANS_FRAMES = 12           # długość animacji wejścia (0.4 s)
MARGIN_X = 70
CONTENT_TOP = 118
GAP = 22
TEMPO = 1.0                 # (głos już ma tempo +5%)
STEP_PAD = 0.45             # cisza po każdym kroku (s)

ROOT = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(ROOT)
OUT_DIR = os.path.join(PROJECT, "animacje")
CACHE = os.path.join(ROOT, "_tts_cache")
BUILD = os.path.join(ROOT, "_build")

FONT_DIR = r"C:/Windows/Fonts"
for _fd in (r"C:/Windows/Fonts", "/usr/share/fonts/truetype/dejavu", "/usr/share/fonts/dejavu"):
    if os.path.exists(os.path.join(_fd, "DejaVuSans.ttf")):
        FONT_DIR = _fd
        break
F_REG = os.path.join(FONT_DIR, "DejaVuSans.ttf")
F_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")

BG = (24, 26, 38)
BG2 = (32, 35, 52)
FG = (236, 238, 245)
COL = {
    "white": FG,
    "yellow": (249, 214, 120),
    "green": (130, 214, 140),
    "red": (243, 128, 150),
    "blue": (120, 170, 250),
    "orange": (250, 170, 110),
    "purple": (200, 160, 245),
    "gray": (150, 155, 175),
}
CELL_BG = {
    "green": (40, 90, 55), "red": (110, 40, 55), "yellow": (105, 90, 35),
    "blue": (35, 65, 115), "purple": (75, 55, 110), "orange": (115, 70, 35),
    "gray": (55, 58, 75),
}
BOX_KIND = {
    "info": ((35, 50, 85), COL["blue"]),
    "def": ((45, 40, 80), COL["purple"]),
    "ok": ((30, 70, 45), COL["green"]),
    "warn": ((90, 45, 35), COL["orange"]),
}

_font_cache = {}


def font(size, bold=False):
    k = (size, bold)
    if k not in _font_cache:
        _font_cache[k] = ImageFont.truetype(F_BOLD if bold else F_REG, size)
    return _font_cache[k]


# ---------------------------------------------------------------- markup
_TAG = re.compile(r"\[(yellow|green|red|blue|orange|purple|gray|white)\]|\[/\]|\*\*")


def parse_markup(s, base="white"):
    """-> lista (tekst, kolor, bold)"""
    out, color, bold, pos = [], [base], False, 0
    for m in _TAG.finditer(s):
        if m.start() > pos:
            out.append((s[pos:m.start()], color[-1], bold))
        t = m.group(0)
        if t == "**":
            bold = not bold
        elif t == "[/]":
            if len(color) > 1:
                color.pop()
        else:
            color.append(m.group(1))
        pos = m.end()
    if pos < len(s):
        out.append((s[pos:], color[-1], bold))
    return out


def layout_markup(s, size, max_w, base="white", line_gap=1.28):
    """Zawija tekst; zwraca (linie, szerokość, wysokość). linia = [(x, tekst, kolor, bold)]"""
    lines_out = []
    for para in s.split("\n"):
        segs = parse_markup(para, base)
        # tokeny: słowa ze spacjami
        toks = []
        for txt, c, b in segs:
            for piece in re.findall(r"\S+\s*|\s+", txt):
                toks.append((piece, c, b))
        line, x = [], 0
        for piece, c, b in toks:
            f = font(size, b)
            w = f.getlength(piece)
            wn = f.getlength(piece.rstrip())
            if line and x + wn > max_w:
                lines_out.append(line)
                line, x = [], 0
                piece = piece.lstrip()
                if not piece:
                    continue
                w = f.getlength(piece)
            line.append((x, piece, c, b))
            x += w
        lines_out.append(line)
    lh = int(size * line_gap)
    width = 0
    for ln in lines_out:
        if ln:
            x, p, c, b = ln[-1]
            width = max(width, x + font(size, b).getlength(p.rstrip()))
    return lines_out, int(math.ceil(width)), lh * len(lines_out), lh


def draw_lines(img, lines, lh, size, x0=0, y0=0, align="left", total_w=None):
    d = ImageDraw.Draw(img)
    for i, ln in enumerate(lines):
        if not ln:
            continue
        lx, lp, lc, lb = ln[-1]
        lw = lx + font(size, lb).getlength(lp.rstrip())
        off = 0
        if align == "center" and total_w:
            off = (total_w - lw) / 2
        for x, piece, c, b in ln:
            d.text((x0 + off + x, y0 + i * lh), piece, font=font(size, b), fill=COL[c] + (255,))


# ---------------------------------------------------------------- elements
class El:
    id = None
    at = None
    align = "left"

    def surface(self):
        raise NotImplementedError


class Text(El):
    def __init__(self, markup, size=34, align="left", width=None, color="white", id=None, at=None):
        self.markup, self.size, self.align, self.width = markup, size, align, width
        self.color, self.id, self.at = color, id, at

    def surface(self):
        mw = self.width or (W - 2 * MARGIN_X)
        lines, w, h, lh = layout_markup(self.markup, self.size, mw, self.color)
        tw = w if self.align != "center" else w
        img = PILImage.new("RGBA", (max(tw, 1) + 4, h + 6), (0, 0, 0, 0))
        draw_lines(img, lines, lh, self.size, 2, 2, self.align, tw)
        return img


_tex_cache = {}


class Tex(El):
    def __init__(self, tex, size=40, color="white", align="center", id=None, at=None):
        self.tex, self.size, self.color, self.align, self.id, self.at = tex, size, color, align, id, at

    def surface(self):
        key = (self.tex, self.size, self.color)
        if key in _tex_cache:
            return _tex_cache[key]
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        from matplotlib import rcParams
        rcParams["mathtext.fontset"] = "dejavusans"
        fig = plt.figure(figsize=(0.01, 0.01), dpi=100)
        c = tuple(v / 255 for v in COL.get(self.color, FG))
        t = fig.text(0, 0, self.tex, fontsize=self.size * 0.75 * 1.0, color=c)
        import io
        buf = io.BytesIO()
        fig.savefig(buf, dpi=100, transparent=True, bbox_inches="tight", pad_inches=0.06)
        plt.close(fig)
        buf.seek(0)
        img = PILImage.open(buf).convert("RGBA")
        _tex_cache[key] = img
        return img


class Table(El):
    def __init__(self, rows, header=True, size=30, colors=None, col_w=None, align="center", id=None, at=None):
        self.rows, self.header, self.size = rows, header, size
        self.colors = colors or {}
        self.col_w, self.align, self.id, self.at = col_w, align, id, at

    def surface(self):
        ncol = max(len(r) for r in self.rows)
        padx, pady = 18, 8
        lh = int(self.size * 1.3)
        cw = []
        for c in range(ncol):
            m = 0
            for r in self.rows:
                if c < len(r):
                    _, w, _, _ = layout_markup(str(r[c]), self.size, 10000)
                    m = max(m, w)
            cw.append(max(m + 2 * padx, self.col_w or 0))
        rh = lh + 2 * pady
        tw, th = sum(cw) + 1, rh * len(self.rows) + 1
        img = PILImage.new("RGBA", (tw + 2, th + 2), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        for r, row in enumerate(self.rows):
            x = 0
            for c in range(ncol):
                y = r * rh
                bg = None
                if (r, c) in self.colors:
                    bg = CELL_BG[self.colors[(r, c)]]
                elif r == 0 and self.header:
                    bg = (48, 52, 78)
                if bg:
                    d.rectangle([x, y, x + cw[c], y + rh], fill=bg + (255,))
                d.rectangle([x, y, x + cw[c], y + rh], outline=(90, 95, 125, 255), width=1)
                if c < len(row):
                    txt = str(row[c])
                    base = "yellow" if (r == 0 and self.header) else "white"
                    lines, w, h, _ = layout_markup(txt, self.size, 10000, base)
                    sub = PILImage.new("RGBA", (w + 4, h + 4), (0, 0, 0, 0))
                    draw_lines(sub, lines, lh, self.size, 2, 0)
                    img.alpha_composite(sub, (int(x + (cw[c] - w) / 2), int(y + pady)))
                x += cw[c]
        return img


class Box(El):
    def __init__(self, markup, kind="info", size=30, title=None, width=None, align="center", id=None, at=None):
        self.markup, self.kind, self.size, self.title = markup, kind, size, title
        self.width, self.align, self.id, self.at = width, align, id, at

    def surface(self):
        bg, edge = BOX_KIND[self.kind]
        mw = (self.width or (W - 2 * MARGIN_X)) - 48
        lines, w, h, lh = layout_markup(self.markup, self.size, mw)
        th = 0
        if self.title:
            tl, tw_, th, tlh = layout_markup("**" + self.title + "**", int(self.size * 0.9), mw)
        bw = (self.width or max(w, (tw_ if self.title else 0)) + 48)
        bh = h + th + 30 + (8 if self.title else 0)
        img = PILImage.new("RGBA", (int(bw) + 2, int(bh) + 2), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([0, 0, bw, bh], radius=14, fill=bg + (255,), outline=edge + (255,), width=3)
        y = 14
        if self.title:
            sub = PILImage.new("RGBA", (int(bw), th + 4), (0, 0, 0, 0))
            tl2, _, _, tlh2 = layout_markup("**" + self.title + "**", int(self.size * 0.9), mw,
                                            base=[k for k, v in COL.items() if v == edge][0])
            draw_lines(sub, tl2, tlh2, int(self.size * 0.9), 0, 0)
            img.alpha_composite(sub, (24, y))
            y += th + 8
        sub = PILImage.new("RGBA", (int(bw), h + 4), (0, 0, 0, 0))
        draw_lines(sub, lines, lh, self.size, 0, 0)
        img.alpha_composite(sub, (24, y))
        return img


class Image(El):
    def __init__(self, path, height=None, width=None, align="center", id=None, at=None):
        self.path, self.height, self.width, self.align, self.id, self.at = path, height, width, align, id, at

    def surface(self):
        img = PILImage.open(self.path).convert("RGBA")
        if self.height:
            img = img.resize((int(img.width * self.height / img.height), self.height), PILImage.LANCZOS)
        elif self.width:
            img = img.resize((self.width, int(img.height * self.width / img.width)), PILImage.LANCZOS)
        return img


class Figure(El):
    """draw_fn(fig, ax) — rysunek matplotlib, ciemny motyw, przezroczyste tło."""

    def __init__(self, draw_fn, w=6, h=3.5, align="center", id=None, at=None):
        self.fn, self.w, self.h, self.align, self.id, self.at = draw_fn, w, h, align, id, at
        self._img = None

    def surface(self):
        if self._img is not None:
            return self._img
        import io
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        with plt.style.context("dark_background"):
            plt.rcParams["font.family"] = "DejaVu Sans"
            plt.rcParams["mathtext.fontset"] = "dejavusans"
            fig, ax = plt.subplots(figsize=(self.w, self.h), dpi=100)
            fig.patch.set_alpha(0)
            ax.set_facecolor((0, 0, 0, 0))
            self.fn(fig, ax)
            buf = io.BytesIO()
            fig.savefig(buf, dpi=100, transparent=True, bbox_inches="tight")
            plt.close(fig)
        buf.seek(0)
        self._img = PILImage.open(buf).convert("RGBA")
        return self._img


class Row(El):
    def __init__(self, items, gap=40, align="center", valign="center", id=None, at=None):
        self.items, self.gap, self.align, self.valign, self.id, self.at = items, gap, align, valign, id, at

    def surface(self):
        surfs = [i.surface() for i in self.items]
        w = sum(s.width for s in surfs) + self.gap * (len(surfs) - 1)
        h = max(s.height for s in surfs)
        img = PILImage.new("RGBA", (w, h), (0, 0, 0, 0))
        x = 0
        for s in surfs:
            y = (h - s.height) // 2 if self.valign == "center" else 0
            img.alpha_composite(s, (x, y))
            x += s.width + self.gap
        return img


class Spacer(El):
    def __init__(self, h=20, id=None):
        self.h, self.id = h, id

    def surface(self):
        return PILImage.new("RGBA", (1, self.h), (0, 0, 0, 0))



# ---------------------------------------------------------------- code listing
F_MONO = os.path.join(FONT_DIR, "DejaVuSansMono.ttf")
F_MONO_B = os.path.join(FONT_DIR, "DejaVuSansMono-Bold.ttf")
_mono_cache = {}


def mono(size, bold=False):
    k = (size, bold)
    if k not in _mono_cache:
        _mono_cache[k] = ImageFont.truetype(F_MONO_B if bold else F_MONO, size)
    return _mono_cache[k]


_LEXER_NAMES = {"python": "python", "py": "python", "c": "c", "cpp": "cpp", "c++": "cpp",
                "asm": "nasm", "nasm": "nasm", "awk": "awk", "sql": "sql"}
CODE_BG = (17, 19, 28)
CODE_EDGE = (70, 75, 105)


def _tok_color(tt):
    from pygments import token as T
    if tt in T.Comment or tt in T.Comment.Preproc:
        return COL["gray"] if tt not in T.Comment.Preproc else COL["purple"]
    if tt in T.Keyword:
        return COL["purple"]
    if tt in T.Name.Builtin:
        return COL["blue"]
    if tt in T.Name.Function or tt in T.Name.Class:
        return COL["yellow"]
    if tt in T.Name.Label:
        return COL["orange"]
    if tt in T.String:
        return COL["green"]
    if tt in T.Number:
        return COL["orange"]
    if tt in T.Operator:
        return (200, 205, 220)
    return FG


def _code_tokens(src, lang):
    """-> lista linii; linia = lista (tekst, kolor)"""
    lines = [[]]
    name = _LEXER_NAMES.get((lang or "text").lower())
    if name:
        from pygments.lexers import get_lexer_by_name
        lexer = get_lexer_by_name(name, stripnl=False, ensurenl=False)
        toks = lexer.get_tokens(src)
    else:
        from pygments import token as T
        toks = [(T.Text, src)]
    for tt, val in toks:
        c = _tok_color(tt)
        parts = val.split("\n")
        for i, part in enumerate(parts):
            if i > 0:
                lines.append([])
            if part:
                lines[-1].append((part, c))
    return lines


class Code(El):
    def __init__(self, src, lang="python", size=26, hl=None, marks=None, arrow=None, notes=None,
                 numbers=False, title=None, width=None, align="center", id=None, at=None):
        self.src = src.expandtabs(4).strip("\n")
        self.lang, self.size = lang, size
        self.hl = set(hl if isinstance(hl, (list, tuple, set)) else ([hl] if hl else []))
        self.marks = dict(marks or {})
        self.arrow, self.notes = arrow, dict(notes or {})
        self.numbers, self.title, self.width = numbers, title, width
        self.align, self.id, self.at = align, id, at

    def surface(self):
        f = mono(self.size)
        lines = _code_tokens(self.src, self.lang)
        n = len(lines)
        lh = int(self.size * 1.38)
        padx, pady = 20, 14
        arrow_w = int(self.size * 1.1)
        num_w = int(f.getlength("%d " % n)) + 6 if self.numbers else 0
        code_w = max([f.getlength("".join(t for t, _ in ln)) for ln in lines] + [10])
        note_x = padx + arrow_w + num_w + code_w + 34
        note_size = max(int(self.size * 0.92), 16)
        note_surfs = {}
        note_w = 0
        for ln_no, mk in self.notes.items():
            nl, nw, nh, nlh = layout_markup(mk, note_size, 10000, "yellow")
            sub = PILImage.new("RGBA", (nw + 4, nh + 4), (0, 0, 0, 0))
            draw_lines(sub, nl, nlh, note_size, 2, 0)
            note_surfs[ln_no] = sub
            note_w = max(note_w, nw)
        bw = int(note_x + note_w + padx) if self.notes else int(padx + arrow_w + num_w + code_w + padx)
        bw = max(bw, self.width or 0)
        title_h = int(self.size * 0.8) + 10 if self.title else 0
        bh = title_h + pady * 2 + lh * n
        img = PILImage.new("RGBA", (bw + 2, bh + 2), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        if self.title:
            d.text((4, 0), self.title, font=font(int(self.size * 0.75)), fill=COL["gray"] + (255,))
        top = title_h
        d.rounded_rectangle([0, top, bw, bh], radius=12, fill=CODE_BG + (255,), outline=CODE_EDGE + (255,), width=2)
        for i, ln in enumerate(lines, 1):
            y = top + pady + (i - 1) * lh
            bgc = None
            if i in self.marks:
                bgc = CELL_BG[self.marks[i]]
            elif i in self.hl:
                bgc = CELL_BG["yellow"]
            if bgc:
                d.rounded_rectangle([6, y - 2, bw - 6, y + lh - 2], radius=6, fill=bgc + (255,))
            if self.arrow == i:
                d.text((padx - 6, y), "▶", font=font(int(self.size * 0.85)), fill=COL["yellow"] + (255,))
            x = padx + arrow_w
            if self.numbers:
                num = "%d" % i
                d.text((x + num_w - 10 - f.getlength(num), y), num, font=f, fill=(110, 115, 140, 255))
                x += num_w
            for txt, c in ln:
                d.text((x, y), txt, font=f, fill=c + (255,))
                x += f.getlength(txt)
            if i in note_surfs:
                img.alpha_composite(note_surfs[i], (int(note_x), int(y + (self.size - note_size) * 0.5)))
        return img

# ---------------------------------------------------------------- TTS
# Dwa darmowe lektory:
#   "piper" (domyślny) — neuronowy głos offline Piper, model pl_PL-darkman-medium
#                         (licencja otwarta; model: MDANIM_PIPER_MODEL albo /home/user/tts/...)
#   "edge"              — darmowy głos Microsoft Edge pl-PL-MarekNeural (wymaga dostępu do
#                         speech.platform.bing.com). Wybór: zmienna środowiskowa MDANIM_TTS=edge|piper.
TTS_ENGINE = os.environ.get("MDANIM_TTS", "piper")
VOICE = "pl-PL-MarekNeural"   # edge-tts
VOICE_RATE = "+5%"
PIPER_MODEL = os.environ.get(
    "MDANIM_PIPER_MODEL",
    "/home/user/tts/vits-piper-pl_PL-darkman-medium/pl_PL-darkman-medium.onnx")
PIPER_LENGTH = 1.0            # >1 = wolniej
_piper_voice = None


def _tts_piper(text, out_mp3):
    global _piper_voice
    import wave, warnings
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        from piper import PiperVoice, SynthesisConfig
    if _piper_voice is None:
        _piper_voice = PiperVoice.load(PIPER_MODEL)
    wav = out_mp3 + ".wav"
    with wave.open(wav, "wb") as wf:
        _piper_voice.synthesize_wav(text, wf, syn_config=SynthesisConfig(
            length_scale=PIPER_LENGTH, sentence_silence=0.25))
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", wav, "-ac", "1", "-ar", "24000",
                    "-c:a", "libmp3lame", "-b:a", "64k", out_mp3], check=True, stdin=subprocess.DEVNULL)
    os.remove(wav)


def tts(text):
    os.makedirs(CACHE, exist_ok=True)
    if TTS_ENGINE == "piper":
        key = f"piper|{os.path.basename(PIPER_MODEL)}|{PIPER_LENGTH}|{text}"
    else:
        key = f"edge|{VOICE}|{VOICE_RATE}|{text}"
    h = hashlib.sha1(key.encode("utf-8")).hexdigest()[:16]
    mp3 = os.path.join(CACHE, h + ".mp3")
    if not os.path.exists(mp3):
        import time
        tmp = mp3 + f".{os.getpid()}.tmp.mp3"
        for attempt in range(6):
            try:
                if TTS_ENGINE == "piper":
                    _tts_piper(text, tmp)
                else:
                    import asyncio, edge_tts
                    asyncio.run(edge_tts.Communicate(text, VOICE, rate=VOICE_RATE).save(tmp))
                if os.path.getsize(tmp) < 500:
                    raise RuntimeError("pusty plik audio")
                os.replace(tmp, mp3)
                break
            except Exception as e:
                print("  TTS retry", attempt, e)
                time.sleep(3 + attempt * 5)
        else:
            raise RuntimeError("TTS failed")
    return mp3


def duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "default=nw=1:nk=1", path], capture_output=True, text=True, stdin=subprocess.DEVNULL)
    return float(r.stdout.strip())


# ---------------------------------------------------------------- scene model
class Step:
    def __init__(self, say, add=None, remove=None, update=None, highlight=None, pause=0.0, clear=False, sub=None):
        self.say = say
        self.sub = sub      # tekst napisów (domyślnie = say); przydatne, gdy say jest zapisane fonetycznie
        self.add = add if isinstance(add, list) else ([add] if add else [])
        self.remove = remove if isinstance(remove, list) else ([remove] if remove else [])
        if update and isinstance(update, tuple):
            update = [update]
        self.update = update or []
        self.highlight = highlight if isinstance(highlight, list) else ([highlight] if highlight else [])
        self.pause, self.clear = pause, clear


class Scene:
    def __init__(self, title, subtitle=None):
        self.title, self.subtitle, self.steps = title, subtitle, []

    def step(self, say, **kw):
        self.steps.append(Step(say, **kw))
        return self


class Video:
    def __init__(self, name, title):
        self.name, self.title, self.scenes = name, title, []

    def scene(self, title, subtitle=None):
        s = Scene(title, subtitle)
        self.scenes.append(s)
        return s

    # ---------------------------------------------- rendering
    def _header(self, title, idx):
        img = PILImage.new("RGBA", (W, 100), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        tag = self.title
        f = font(18)
        room = W - 2 * MARGIN_X - f.getlength(tag) - 30
        size = 40
        while size > 24 and font(size, True).getlength(title) > room:   # długi tytuł -> mniejsza czcionka
            size -= 2
        d.text((MARGIN_X, 30 + (40 - size) // 2), title, font=font(size, True), fill=COL["yellow"] + (255,))
        d.text((W - MARGIN_X - f.getlength(tag), 44), tag, font=f, fill=COL["gray"] + (255,))
        d.line([MARGIN_X, 94, W - MARGIN_X, 94], fill=(70, 75, 105, 255), width=2)
        return img

    def _place(self, el, cursor):
        s = el.surface()
        if el.at:
            return (int(el.at[0]), int(el.at[1])), s, cursor
        if el.align == "center":
            x = (W - s.width) // 2
        else:
            x = MARGIN_X
        return (x, cursor), s, cursor + s.height + GAP

    def render(self, only_check=False):
        os.makedirs(OUT_DIR, exist_ok=True)
        bdir = os.path.join(BUILD, self.name)
        if os.path.exists(bdir):
            shutil.rmtree(bdir, ignore_errors=True)
        os.makedirs(bdir, exist_ok=True)
        frames = []      # (path, duration)
        audio = []       # (wav path)
        srt = []
        t_now = 0.0
        fidx = [0]
        base = PILImage.new("RGBA", (W, H), BG + (255,))
        # subtelny gradient
        gd = ImageDraw.Draw(base)
        for y in range(H):
            k = y / H
            c = tuple(int(BG[i] * (1 - k) + BG2[i] * k) for i in range(3))
            gd.line([0, y, W, y], fill=c + (255,))

        def save(img, dur):
            p = os.path.join(bdir, "f%05d.png" % fidx[0])
            fidx[0] += 1
            img.convert("RGB").save(p)
            frames.append((p, dur))

        def compose(header, items, overlay=None):
            # items: list (pos, surf, alpha, dy)
            img = base.copy()
            if header is not None:
                img.alpha_composite(header, (0, 0))
            for (x, y), s, a, dy in items:
                if a <= 0:
                    continue
                if a < 1:
                    s = s.copy()
                    al = s.getchannel("A").point(lambda v: int(v * a))
                    s.putalpha(al)
                img.alpha_composite(s, (int(x), int(y + dy)))
            if overlay:
                overlay(img)
            return img

        prev_img = None
        total_steps = sum(len(s.steps) for s in self.scenes)
        k = 0
        for si, sc in enumerate(self.scenes):
            header = self._header(sc.title, si)
            state = []   # list of dict(id, el, pos, surf)
            cursor = CONTENT_TOP
            if sc.subtitle:
                pass
            # przejście sceny: crossfade z poprzedniej
            new_first = compose(header, [])
            if prev_img is not None:
                for f in range(TRANS_FRAMES):
                    a = (f + 1) / TRANS_FRAMES
                    save(PILImage.blend(prev_img, new_first, a), 1 / FPS)
                t_now += TRANS_FRAMES / FPS
                audio.append(("silence", TRANS_FRAMES / FPS))
            for st in sc.steps:
                k += 1
                print(f"[{self.name}] krok {k}/{total_steps}: {st.say[:60]}")
                mp3 = tts(st.say)
                dur_voice = duration(mp3) / TEMPO
                old = [dict(x) for x in state]
                if st.clear:
                    removed = state
                    state = []
                    cursor = CONTENT_TOP
                else:
                    removed = [x for x in state if x["id"] and x["id"] in st.remove]
                    state = [x for x in state if not (x["id"] and x["id"] in st.remove)]
                updated_old = {}
                for uid, nel in st.update:
                    for x in state:
                        if x["id"] == uid:
                            updated_old[uid] = (x["pos"], x["surf"])
                            ns = nel.surface()
                            nel.id = uid
                            if nel.at:
                                pos = nel.at
                            elif nel.align == "center":
                                pos = ((W - ns.width) // 2, x["pos"][1])
                            else:
                                pos = (MARGIN_X, x["pos"][1])
                            x.update(el=nel, pos=pos, surf=ns)
                            if not nel.at:   # element urósł -> kolejne dodawane elementy idą niżej
                                cursor = max(cursor, pos[1] + ns.height + GAP)
                            break
                    else:
                        raise ValueError(f"update: brak elementu o id={uid}")
                added = []
                for el in st.add:
                    pos, s, cursor = self._place(el, cursor)
                    if pos[1] + s.height > H - 12:
                        print(f"  !! UWAGA: element wychodzi poza ekran (dół {pos[1] + s.height} > {H})"
                              f" w scenie '{sc.title}' — dodaj clear/remove lub zmniejsz rozmiar")
                        self.overflow = True
                    if pos[0] + s.width > W - 10 or pos[0] < 0:
                        print(f"  !! UWAGA: element za szeroki ({s.width}px) w scenie '{sc.title}'")
                        self.overflow = True
                    d = dict(id=el.id, el=el, pos=pos, surf=s)
                    state.append(d)
                    added.append(d)
                hl = [x for x in state if x["id"] and x["id"] in st.highlight]
                missing = set(st.highlight) - {x["id"] for x in hl}
                if missing:
                    raise ValueError(f"highlight: brak id {missing}")

                def hl_overlay(a):
                    def ov(img):
                        d = ImageDraw.Draw(img, "RGBA")
                        for x in hl:
                            (px, py), s = x["pos"], x["surf"]
                            d.rounded_rectangle([px - 12, py - 8, px + s.width + 12, py + s.height + 8],
                                                radius=12, outline=COL["yellow"] + (int(255 * a),), width=4)
                    return ov

                n_tr = TRANS_FRAMES if (added or removed or st.update or hl or st.clear) else 0
                added_ids = set(id(x) for x in added)
                for f in range(n_tr):
                    a = (f + 1) / n_tr
                    e = 1 - (1 - a) ** 3
                    items = []
                    for x in removed:
                        items.append((x["pos"], x["surf"], 1 - e, 0))
                    for x in state:
                        if id(x) in added_ids:
                            items.append((x["pos"], x["surf"], e, (1 - e) * 18))
                        elif x["id"] in updated_old:
                            op, os_ = updated_old[x["id"]]
                            items.append((op, os_, 1 - e, 0))
                            items.append((x["pos"], x["surf"], e, 0))
                        else:
                            items.append((x["pos"], x["surf"], 1, 0))
                    save(compose(header, items, hl_overlay(e) if hl else None), 1 / FPS)
                hold = max(dur_voice + STEP_PAD + st.pause - n_tr / FPS, 0.3)
                final = compose(header, [(x["pos"], x["surf"], 1, 0) for x in state],
                                hl_overlay(1) if hl else None)
                save(final, hold)
                step_len = n_tr / FPS + hold
                audio.append((mp3, step_len))
                srt.append((t_now, t_now + dur_voice, st.sub or st.say))
                t_now += step_len
                prev_img = final if not hl else compose(header, [(x["pos"], x["surf"], 1, 0) for x in state])
        # ----- audio
        wavs = []
        for i, (src, dlen) in enumerate(audio):
            wp = os.path.join(bdir, "a%04d.wav" % i)
            if src == "silence":
                cmd = ["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
                       "-t", f"{dlen:.4f}", wp]
            else:
                cmd = ["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", src, "-af", f"atempo={TEMPO},apad",
                       "-ar", "24000", "-ac", "1", "-t", f"{dlen:.4f}", wp]
            subprocess.run(cmd, check=True, stdin=subprocess.DEVNULL)
            wavs.append(wp)
        alist = os.path.join(bdir, "audio.txt")
        with open(alist, "w", encoding="utf-8") as f:
            for wp in wavs:
                f.write(f"file '{wp.replace(os.sep, '/')}'\n")
        vlist = os.path.join(bdir, "video.txt")
        with open(vlist, "w", encoding="utf-8") as f:
            for p, dlen in frames:
                f.write(f"file '{p.replace(os.sep, '/')}'\nduration {dlen:.4f}\n")
            f.write(f"file '{frames[-1][0].replace(os.sep, '/')}'\n")
        srt_path = os.path.join(bdir, "sub.srt")

        def ts(t):
            ms = int(round(t * 1000))
            return "%02d:%02d:%02d,%03d" % (ms // 3600000, ms // 60000 % 60, ms // 1000 % 60, ms % 1000)

        with open(srt_path, "w", encoding="utf-8") as f:
            for i, (a, b, txt) in enumerate(srt, 1):
                f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{txt}\n\n")
        out = os.path.join(OUT_DIR, self.name + ".mp4")
        tmp = os.path.join(bdir, "av.mp4")
        cmd = ["ffmpeg", "-nostdin", "-y", "-v", "error",
               "-f", "concat", "-safe", "0", "-i", vlist,
               "-f", "concat", "-safe", "0", "-i", alist,
               "-map", "0:v", "-map", "1:a",
               "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-preset", "medium",
               "-r", str(FPS), "-fps_mode", "cfr",
               "-c:a", "aac", "-b:a", "128k", "-shortest", tmp]
        subprocess.run(cmd, check=True, stdin=subprocess.DEVNULL)
        cmd = ["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", tmp, "-i", srt_path,
               "-map", "0", "-map", "1", "-c", "copy", "-c:s", "mov_text",
               "-metadata:s:s:0", "language=pol", "-movflags", "+faststart", out]
        subprocess.run(cmd, check=True, stdin=subprocess.DEVNULL)
        shutil.copy(srt_path, os.path.join(OUT_DIR, self.name + ".srt"))
        # podgląd: klatka końcowa każdego kroku (do weryfikacji)
        prev_dir = os.path.join(OUT_DIR, "_podglad", self.name)
        if os.path.exists(prev_dir):
            shutil.rmtree(prev_dir)
        os.makedirs(prev_dir)
        n = 0
        for p, dlen in frames:
            if dlen > 0.2:
                n += 1
                shutil.copy(p, os.path.join(prev_dir, "krok%03d.png" % n))
        print(f"GOTOWE: {out}  ({t_now:.1f} s)  podgląd klatek: {prev_dir}")
        if getattr(self, "overflow", False):
            print("!! Były ostrzeżenia o wychodzeniu poza ekran — popraw.")
        return out
