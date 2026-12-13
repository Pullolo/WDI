import sys, glob, os
from PIL import Image
src, out, cols, cw = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
files = sys.argv[5:]
ims = [Image.open(f).convert("RGB") for f in files]
ch = int(cw * 572 / 1015)
rows = (len(ims) + cols - 1) // cols
G = Image.new("RGB", (cols * cw + (cols - 1) * 6, rows * ch + (rows - 1) * 6), (128, 0, 0))
for i, im in enumerate(ims):
    im = im.resize((cw, ch), Image.LANCZOS)
    G.paste(im, ((i % cols) * (cw + 6), (i // cols) * (ch + 6)))
G.save(out)
