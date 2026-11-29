#!/usr/bin/env python3
"""Mesure et compare des images (référence vs capture Studio).
Usage :
  python comparer_image.py palette REF.png [N]
  python comparer_image.py pipette REF.png X Y [RAYON]        (X,Y en pixels)
  python comparer_image.py bbox REF.png HEX [TOL]             (boîte englobante d'une couleur -> ratios Scale)
  python comparer_image.py extraire REF.png [SURFACE_MIN%]    (tous les éléments -> table Luau prête à coller)
  python comparer_image.py diff REF.png CAPTURE.png [SORTIE_PREFIX] [TOL] [IGNORER]
      IGNORER = zones en ratios "x0,y0,x1,y1;x0,y0,x1,y1" (icônes/texte sans source), exclues du score
Sortie : chiffres + images (<prefix>_overlay.png, <prefix>_diff.png)."""
import sys
import numpy as np
from scipy import ndimage as ndi
from PIL import Image

def load(p):
    return np.asarray(Image.open(p).convert("RGB"), dtype=np.int16)

def hexc(c):
    return "#%02X%02X%02X" % tuple(int(v) for v in c)

def palette(p, n=8):
    a = load(p); q = (a // 16) * 16 + 8
    flat = q.reshape(-1, 3)
    cols, cnt = np.unique(flat, axis=0, return_counts=True)
    for i in np.argsort(-cnt)[:n]:
        m = np.all(q == cols[i], axis=2); ys, xs = np.nonzero(m)
        print(f"{hexc(cols[i])}  {cnt[i]/flat.shape[0]*100:5.1f}%  zone x {xs.min()}-{xs.max()} y {ys.min()}-{ys.max()}")

def pipette(p, x, y, r=2):
    a = load(p); h, w, _ = a.shape
    reg = a[max(0, y-r):y+r+1, max(0, x-r):x+r+1].reshape(-1, 3)
    print(f"{hexc(reg.mean(axis=0))}  (image {w}x{h}, point {x/w:.4f},{y/h:.4f})")

def bbox(p, hx, tol=24):
    a = load(p); h, w, _ = a.shape
    t = np.array([int(hx.lstrip('#')[i:i+2], 16) for i in (0, 2, 4)])
    m = np.all(np.abs(a - t) <= tol, axis=2); ys, xs = np.nonzero(m)
    if not len(xs): print("aucun pixel"); return
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    print(f"px x {x0}-{x1} y {y0}-{y1} | Scale pos ({x0/w:.4f},{y0/h:.4f}) taille ({(x1-x0+1)/w:.4f},{(y1-y0+1)/h:.4f})")

def extraire(p, min_pct=0.4):
    """Découpe l'image en éléments (zones lisses ou dégradées) et sort leurs valeurs mesurées."""
    a = load(p); h, w, _ = a.shape
    e = np.zeros((h, w), bool)
    e[:, :-1] |= np.abs(a[:, 1:] - a[:, :-1]).max(axis=2) > 14
    e[:-1, :] |= np.abs(a[1:, :] - a[:-1, :]).max(axis=2) > 14
    lab, n = ndi.label(~e)
    out = []
    for i, sl in enumerate(ndi.find_objects(lab), 1):
        m = lab[sl] == i; area = m.sum()
        if area < h * w * min_pct / 100: continue
        y0, y1, x0, x1 = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
        bh, bw = y1 - y0, x1 - x0
        reg = a[sl]; ys = np.nonzero(m.any(axis=1))[0]
        top = reg[ys[:max(1, len(ys)//8)]][m[ys[:max(1, len(ys)//8)]]].mean(axis=0)
        bot = reg[ys[-max(1, len(ys)//8):]][m[ys[-max(1, len(ys)//8):]]].mean(axis=0)
        r = 0
        while r < min(bh, bw)//2 and not m[r, r]: r += 1
        ring = ndi.binary_dilation(lab == i, iterations=3) & ~ndi.binary_dilation(lab == i, iterations=1)
        rc = a[ring].mean(axis=0) if ring.any() else a[sl].mean(axis=(0, 1))
        out.append((y0, x0, dict(x=x0/w, y=y0/h, w=bw/w, h=bh/h, haut=hexc(top), bas=hexc(bot),
                    coins=r/min(bh, bw), contour=hexc(rc), remplissage=area/(bh*bw))))
    out.sort(key=lambda t: (round(t[0]/max(1, h//20)), t[1]))
    print(f"-- {len(out)} éléments mesurés (image {w}x{h}) : positions/tailles en Scale, coins = rayon/min(L,H)")
    print("local ELEMENTS = {")
    for k, (_, _, d) in enumerate(out, 1):
        print(f'\t{{ nom = "el{k:02d}", pos = UDim2.fromScale({d["x"]:.4f}, {d["y"]:.4f}), taille = UDim2.fromScale({d["w"]:.4f}, {d["h"]:.4f}), '
              f'haut = Color3.fromHex("{d["haut"]}"), bas = Color3.fromHex("{d["bas"]}"), contour = Color3.fromHex("{d["contour"]}"), coins = {d["coins"]:.3f} }},')
    print("}")

def diff(ref, cap, out="cmp", tol=18, ign=""):
    A = Image.open(ref).convert("RGB"); B = Image.open(cap).convert("RGB").resize(A.size)
    a = np.asarray(A, dtype=np.int16); b = np.asarray(B, dtype=np.int16)
    d = np.abs(a - b).max(axis=2); ok = d <= tol
    h0, w0 = d.shape; keep = np.ones(d.shape, bool)
    for z in filter(None, ign.split(";")):
        x0, y0, x1, y1 = [float(v) for v in z.split(",")]
        keep[int(y0*h0):int(y1*h0), int(x0*w0):int(x1*w0)] = False
    print(f"IDENTIQUE (tolérance {tol}) : {ok.mean()*100:.1f}% sur toute l'image")
    if ign: print(f"IDENTIQUE hors zones ignorées : {ok[keep].mean()*100:.1f}%  ({keep.mean()*100:.0f}% de l'image comptée)")
    ok = ok | ~keep
    Image.blend(A, B, .5).save(out + "_overlay.png")
    heat = np.zeros(a.shape, dtype=np.uint8); heat[..., 0] = np.clip(d * 3, 0, 255); heat[..., 1] = (ok * 60)
    Image.fromarray(heat).save(out + "_diff.png")
    h, w = d.shape; gy, gx = 6, 8; cells = []
    for j in range(gy):
        for i in range(gx):
            c = ok[j*h//gy:(j+1)*h//gy, i*w//gx:(i+1)*w//gx]
            cells.append((1 - c.mean(), i, j))
    print("Zones les plus différentes (colonne,ligne sur grille 8x6) :")
    for v, i, j in sorted(cells, reverse=True)[:5]:
        print(f"  col {i+1} ligne {j+1} : {v*100:.0f}% de pixels différents")

if __name__ == "__main__":
    c, a = sys.argv[1], sys.argv[2:]
    {"palette": lambda: palette(a[0], int(a[1]) if len(a) > 1 else 8),
     "pipette": lambda: pipette(a[0], int(a[1]), int(a[2]), int(a[3]) if len(a) > 3 else 2),
     "bbox": lambda: bbox(a[0], a[1], int(a[2]) if len(a) > 2 else 24),
     "extraire": lambda: extraire(a[0], float(a[1]) if len(a) > 1 else 0.4),
     "diff": lambda: diff(a[0], a[1], a[2] if len(a) > 2 else "cmp", int(a[3]) if len(a) > 3 else 18, a[4] if len(a) > 4 else "")}[c]()
