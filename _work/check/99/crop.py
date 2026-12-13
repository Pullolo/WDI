import sys, fitz
# usage: crop.py pdf page(1-based) x0 y0 x1 y1 (fractions) out.png [dpi]
pdf, page, x0, y0, x1, y1, out = sys.argv[1:8]
dpi = int(sys.argv[8]) if len(sys.argv) > 8 else 250
d = fitz.open(pdf); p = d[int(page)-1]; r = p.rect
clip = fitz.Rect(r.width*float(x0), r.height*float(y0), r.width*float(x1), r.height*float(y1))
pix = p.get_pixmap(dpi=dpi, clip=clip)
pix.save(out)
print(out, pix.width, pix.height)
