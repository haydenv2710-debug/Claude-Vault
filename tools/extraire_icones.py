#!/usr/bin/env python3
"""Extrait chaque icône d'une planche, une par une, en PNG transparent.
Usage : python extraire_icones.py PLANCHE.png DOSSIER_SORTIE [PREFIXE]
Sortie : <dossier>/natif/<prefixe>_cXX_rYY_<contour|clean|seule>.png (taille d'origine)
         <dossier>/256/...  (même icône centrée sur 256x256, prête à uploader)"""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
from skimage.segmentation import watershed
from skimage.feature import peak_local_max

def fond(a, win=141):
    """Estime le fond (damier + dégradés) en effaçant les objets plus petits que la fenêtre."""
    f = a.astype(np.float32); out = np.empty_like(f)
    s = 0.5; small = np.asarray(Image.fromarray(a).resize((int(a.shape[1]*s), int(a.shape[0]*s)), Image.BILINEAR), dtype=np.float32)
    w = int(win*s)|1
    for c in range(3):
        g = ndi.grey_closing(small[..., c], size=(w, w)); g = ndi.grey_opening(g, size=(w, w))
        out[..., c] = np.asarray(Image.fromarray(g).resize((a.shape[1], a.shape[0]), Image.BILINEAR))
    return out

def extraire_noir(path, dest, prefixe):
    """Planches sur fond de ciel : chaque icône a un contour noir ; on remplit l'intérieur."""
    a = np.asarray(Image.open(path).convert("RGB")); lum = a.astype(np.float32).mean(axis=2)
    m = ndi.binary_fill_holes(ndi.binary_closing(lum < 70, iterations=2)); m = ndi.binary_opening(m, iterations=2)
    lab, n = ndi.label(m); items = []
    for i, sl in enumerate(ndi.find_objects(lab), 1):
        if (lab[sl] == i).sum() < 2500 or sl[0].start < 130: continue
        items.append((sl, i, (sl[0].start+sl[0].stop)/2, (sl[1].start+sl[1].stop)/2))
    items.sort(key=lambda t: t[2]); rows, cur = [], [items[0]]
    for t in items[1:]:
        (cur.append(t) if abs(t[2]-np.mean([z[2] for z in cur])) < 60 else (rows.append(cur), cur := [t]))
    rows.append(cur)
    os.makedirs(os.path.join(dest, "natif"), exist_ok=True); os.makedirs(os.path.join(dest, "256"), exist_ok=True); tot = 0
    for ri, row in enumerate(rows, 1):
        for ci, (sl, i, _, _) in enumerate(sorted(row, key=lambda t: t[3]), 1):
            mk = ndi.binary_dilation(lab[sl] == i, iterations=1); al = ndi.gaussian_filter(mk.astype(np.float32), .7)
            ic = Image.fromarray(np.dstack([a[sl], (al*255).astype(np.uint8)]), "RGBA"); ic = ic.crop(ic.getchannel("A").getbbox())
            name = f"{prefixe}_c{ci:02d}_r{ri:02d}_seule.png"; ic.save(os.path.join(dest, "natif", name))
            sc = min(224/ic.width, 224/ic.height); r = ic.resize((max(1, round(ic.width*sc)), max(1, round(ic.height*sc))), Image.LANCZOS)
            cv = Image.new("RGBA", (256, 256), (0, 0, 0, 0)); cv.paste(r, ((256-r.width)//2, (256-r.height)//2), r)
            cv.save(os.path.join(dest, "256", name)); tot += 1
    print(f"{path} : {tot} icônes extraites dans {dest} (mode contour noir)")

def extraire(path, dest, prefixe, seuil=26, merge=3, aire_min=900):
    im = Image.open(path).convert("RGBA"); a = np.asarray(im.convert("RGB"))
    # Le fond est clair et peu saturé : « avant-plan » = coloré ou sombre (pas d'estimation de fond).
    f = a.astype(np.float32); sat = f.max(axis=2) - f.min(axis=2); lum = f.mean(axis=2)
    bgm = np.median(lum[sat < 20]) if (sat < 20).any() else 225
    d = np.maximum(sat * 1.2, np.clip(bgm - 30 - lum, 0, None) * 1.3)
    m = d > seuil
    m = ndi.binary_opening(m, iterations=1); m = ndi.binary_closing(m, iterations=1); m = ndi.binary_fill_holes(m)
    # une région par icône : watershed sur la distance au bord (sépare les icônes qui se touchent)
    dist = ndi.gaussian_filter(ndi.distance_transform_edt(m), 3)
    pk = peak_local_max(dist, min_distance=28, threshold_abs=10, labels=m.astype(int))
    mk0 = np.zeros(m.shape, int); mk0[tuple(pk.T)] = np.arange(1, len(pk) + 1)
    lab = watershed(-dist, mk0, mask=m); n = len(pk)
    comps = []
    for i, sl in enumerate(ndi.find_objects(lab), 1):
        mm = (lab[sl] == i) & m[sl]
        if mm.sum() < aire_min: continue
        ys, xs = np.nonzero(mm)
        bw_, bh_ = xs.max()-xs.min()+1, ys.max()-ys.min()+1
        reg = a[sl][mm]; lm = reg.astype(np.float32).mean()
        if lm > 205 and bh_ > 1.6*bw_: continue                      # étiquettes beiges (texte du pack)
        if xs.min()+sl[1].start > .9*a.shape[1] and ys.min()+sl[0].start > .8*a.shape[0]: continue   # logo du pack
        comps.append((sl, i, xs.min()+sl[1].start, xs.max()+sl[1].start, ys.min()+sl[0].start, ys.max()+sl[0].start))
    # colonnes : regrouper par chevauchement horizontal ; lignes : par position verticale
    comps.sort(key=lambda c: (c[2]+c[3])/2)
    cols, cur = [], [comps[0]]
    for c in comps[1:]:
        gap = c[2] - max(x[3] for x in cur)
        (cur.append(c) if gap < 30 else (cols.append(cur), cur := [c]))
    cols.append(cur)
    os.makedirs(os.path.join(dest, "natif"), exist_ok=True); os.makedirs(os.path.join(dest, "256"), exist_ok=True)
    total = 0
    for ci, col in enumerate(cols, 1):
        col.sort(key=lambda c: (c[4]+c[5])/2)
        rowlist, curr = [], [col[0]]
        for c in col[1:]:
            (curr.append(c) if abs((c[4]+c[5])/2 - np.mean([(z[4]+z[5])/2 for z in curr])) < 45 else (rowlist.append(curr), curr := [c]))
        rowlist.append(curr)
        for ri, items in enumerate(rowlist, 1):
            items = sorted(items, key=lambda c: c[2])
            for k, (sl, i, x0, x1, y0, y1) in enumerate(items):
                tag = "seule" if len(items) == 1 else ("contour", "clean")[min(k, 1)]
                pad = 6; X0, Y0, X1, Y1 = max(0, x0-pad), max(0, y0-pad), min(a.shape[1], x1+pad+1), min(a.shape[0], y1+pad+1)
                mk = ((lab[Y0:Y1, X0:X1] == i) & ndi.binary_dilation(m[Y0:Y1, X0:X1], iterations=1)) | (m[Y0:Y1, X0:X1] & (lab[Y0:Y1, X0:X1] == i))
                mk = ndi.binary_fill_holes(mk)
                soft = np.clip((d[Y0:Y1, X0:X1] - 14) / 30, 0, 1)
                alpha = np.where(ndi.binary_erosion(mk, iterations=2), 1.0, np.where(mk, soft, 0)).astype(np.float32)
                alpha = ndi.gaussian_filter(alpha, .6)
                rgba = np.dstack([a[Y0:Y1, X0:X1], (alpha*255).astype(np.uint8)])
                ic = Image.fromarray(rgba, "RGBA").crop(Image.fromarray(rgba[..., 3]).getbbox())
                ar = np.asarray(ic.getchannel("A")); edge = (ar > 128) & ~ndi.binary_erosion(ar > 128, iterations=3)
                tag = "contour" if np.asarray(ic.convert("RGB"), dtype=np.float32).mean(axis=2)[edge].mean() < 95 else "clean"
                total += 1; name = f"{prefixe}_{total:03d}_c{ci:02d}_r{ri:02d}_{tag}.png"
                ic.save(os.path.join(dest, "natif", name))
                s = min(224 / ic.width, 224 / ic.height); r = ic.resize((max(1, round(ic.width*s)), max(1, round(ic.height*s))), Image.LANCZOS)
                cv = Image.new("RGBA", (256, 256), (0, 0, 0, 0)); cv.paste(r, ((256-r.width)//2, (256-r.height)//2), r)
                cv.save(os.path.join(dest, "256", name))
    print(f"{path} : {total} icônes extraites dans {dest}")

if __name__ == "__main__":
    pre = sys.argv[3] if len(sys.argv) > 3 else os.path.splitext(os.path.basename(sys.argv[1]))[0]
    t = np.asarray(Image.open(sys.argv[1]).convert("RGB"), dtype=np.float32)
    ciel = (t.max(axis=2) - t.min(axis=2))[:100].mean() > 90     # fond de ciel bleu saturé -> contours noirs
    (extraire_noir if ciel else extraire)(sys.argv[1], sys.argv[2], pre)
