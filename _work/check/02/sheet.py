import sys
from PIL import Image
out = sys.argv[1]; files = sys.argv[2:]
ims = [Image.open(f).convert("RGB") for f in files]
W = max(i.width for i in ims); H = sum(i.height + 14 for i in ims)
G = Image.new("RGB", (W, H), (255, 190, 190)); y = 0
for i in ims:
    G.paste(i, (0, y)); y += i.height + 14
G.save(out); print(G.size)
