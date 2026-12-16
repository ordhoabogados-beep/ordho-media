import numpy as np, glob, os, sys
from PIL import Image
from scipy import ndimage
import cv2
T = int(sys.argv[1]) if len(sys.argv) > 1 else 7   # grosor del contorno (px a 2x)
for f in sorted(glob.glob('/home/claude/chars/lib/*.png')):
    im = Image.open(f).convert('RGBA'); w, h = im.size
    im = im.resize((w*2, h*2), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)
    rgb, al = a[..., :3], a[..., 3]
    ivory = np.array([243, 238, 232], np.float32)
    ink = (np.abs(rgb - ivory).sum(2) > 120) & (al > 128)
    sil = ndimage.binary_fill_holes(ndimage.binary_dilation(ink, iterations=3))
    sil = ndimage.binary_erosion(sil, iterations=2)
    lab, n = ndimage.label(sil)
    if n > 1:
        sizes = ndimage.sum(sil, lab, range(1, n+1)); keep = np.argsort(sizes)[::-1]
        big = sizes[keep[0]]
        sil = np.isin(lab, [k+1 for k in keep if sizes[k] > big*0.002])
    s = cv2.GaussianBlur(sil.astype(np.float32), (0, 0), 2.2)
    fig_a = np.clip((s - 0.5) * 4 + 0.5, 0, 1)
    d = ndimage.distance_transform_edt(s < 0.5)
    ring = np.clip(T + 0.5 - d, 0, 1)
    # color: figura donde fig_a, marfil en el contorno
    out_rgb = rgb * fig_a[..., None] + ivory * (1 - fig_a[..., None])
    out_a = np.maximum(fig_a, ring)
    out = np.dstack([out_rgb, out_a * 255]).clip(0, 255).astype(np.uint8)
    ys, xs = np.where(out_a > 0.01)
    out = out[ys.min():ys.max()+1, xs.min():xs.max()+1]
    Image.fromarray(out, 'RGBA').save('/home/claude/chars/lib2/' + os.path.basename(f))
print('ok')
