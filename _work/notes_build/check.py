import re, sys
from html.parser import HTMLParser

h = open(sys.argv[1], encoding="utf-8").read()
print("katex-error:", h.count('class="katex-error"'))
print("imgs data:", h.count('<img loading="lazy" src="data:'), " broken imgs:", len(re.findall(r'<img src="(?!data:)', h)))
print("videos:", h.count("<video "), " details:", h.count("<details>"), "/", h.count("</details>"))


class P(HTMLParser):
    """Zbiera widoczny tekst poza KaTeX, style i skryptami."""
    def __init__(self):
        super().__init__()
        self.skip = 0
        self.stack = []
        self.out = []

    def handle_starttag(self, tag, attrs):
        cls = dict(attrs).get("class", "") or ""
        s = tag in ("style", "script", "code", "pre") or "katex" in cls.split()
        if tag in ("br", "img", "hr", "meta", "link", "input"):
            return
        self.stack.append(s)
        if s:
            self.skip += 1

    def handle_endtag(self, tag):
        if tag in ("br", "img", "hr", "meta", "link", "input"):
            return
        if self.stack and self.stack.pop():
            self.skip -= 1

    def handle_data(self, d):
        if not self.skip:
            self.out.append(d)


p = P()
p.feed(h)
txt = "".join(p.out)
hits = [m.start() for m in re.finditer(r"\$", txt)]
print("stray $ in text:", len(hits))
for i in hits[:15]:
    print("   ", txt[max(0, i - 40):i + 40].replace("\n", " "))
bs = [m.start() for m in re.finditer(r"\\[a-zA-Z]{2,}", txt)]
print("stray \\commands in text:", len(bs))
for i in bs[:10]:
    print("   ", txt[max(0, i - 30):i + 30].replace("\n", " "))
