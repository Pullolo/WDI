import sys, glob, os
from PIL import Image
src, pref, start, end = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
files = []
for p in range(start, end+1):
    files += sorted(glob.glob(os.path.join(src, "s%02d_*.png" % p)))
out = "mont"
k = 0
for i in range(0, len(files), 4):
    grp = files[i:i+4]
    ims = [Image.open(f).convert("RGB") for f in grp]
    w, h = ims[0].size
    M = Image.new("RGB", (2*w, 2*h), "white")
    for j, im in enumerate(ims):
        M.paste(im.resize((w, h)), ((j%2)*w, (j//2)*h))
    name = os.path.join(out, "%s_%02d.png" % (pref, k))
    M.save(name)
    print(name, [os.path.basename(f) for f in grp])
    k += 1
