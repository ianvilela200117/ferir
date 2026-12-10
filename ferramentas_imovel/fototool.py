#!/usr/bin/env python3
"""fototool.py - tratamento de fotos imobiliarias por codigo (processamento classico, sem IA generativa).

Uso:
  fototool.py run RECEITA.json            aplica a receita inteira e grava a saida + previas
  fototool.py masks RECEITA.json OUT.jpg  mostra as mascaras de limpeza em vermelho sobre o original
  fototool.py grid IMG OUT.jpg [--step 100] [--region x0,y0,x1,y1] [--scale 2]
  fototool.py crop IMG x0 y0 x1 y1 OUT.jpg [--scale 2]
  fototool.py compare A.jpg B.jpg OUT.jpg [--height 1600] [--region-frac fx0,fy0,fx1,fy1]
  fototool.py vcheck IMG [OUT_overlay.jpg]   mede o quanto as verticais estao tortas
  fototool.py diff A.jpg B.jpg OUT.jpg     (mesmo tamanho) lista e desenha onde as duas imagens diferem
  fototool.py stats IMG [x0 y0 x1 y1]      medias de cor/luminancia (para conferir branco e exposicao)

Todas as coordenadas das receitas sao em pixels da imagem ORIGINAL (x para a direita, y para baixo).
Veja LEIAME_FOTOS.md para o formato da receita.
"""
import sys, os, json, math, argparse
import numpy as np
import cv2

RNG_SEED = 12345

# ----------------------------------------------------------------------------- util

def imread(path):
    im = cv2.imread(path, cv2.IMREAD_COLOR)
    if im is None:
        raise SystemExit(f"nao consegui abrir {path}")
    return im


def imwrite(path, bgr, q=95):
    from PIL import Image, ImageCms
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
    im = Image.fromarray(rgb)
    if path.lower().endswith('.png'):
        im.save(path)
        return
    icc = ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes()
    im.save(path, quality=q, subsampling=0, optimize=True, icc_profile=icc)


def ell(r):
    r = max(int(r), 0)
    return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))


def srgb2lin(x):
    x = np.clip(x, 0, 1)
    return np.where(x <= 0.04045, x / 12.92, ((x + 0.055) / 1.055) ** 2.4).astype(np.float32)


def lin2srgb(x):
    x = np.clip(x, 0, None)
    return np.where(x <= 0.0031308, x * 12.92, 1.055 * np.power(x, 1 / 2.4) - 0.055).astype(np.float32)


def luma_lin(rgb):
    return 0.2126 * rgb[..., 0] + 0.7152 * rgb[..., 1] + 0.0722 * rgb[..., 2]


def region_mask(shape, op):
    h, w = shape[:2]
    m = np.zeros((h, w), np.uint8)
    polys = []
    if 'poly' in op:
        polys.append(op['poly'])
    polys += op.get('polys', [])
    for p in polys:
        cv2.fillPoly(m, [np.array(p, np.float32).round().astype(np.int32).reshape(-1, 1, 2)], 255)
    rects = []
    if 'rect' in op:
        rects.append(op['rect'])
    rects += op.get('rects', [])
    for r in rects:
        x0, y0, x1, y1 = [int(round(v)) for v in r]
        m[max(y0, 0):max(y1, 0), max(x0, 0):max(x1, 0)] = 255
    ells = []
    if 'ellipse' in op:
        ells.append(op['ellipse'])
    ells += op.get('ellipses', [])
    for e in ells:
        cx, cy, rx, ry = e[:4]
        ang = e[4] if len(e) > 4 else 0
        cv2.ellipse(m, (int(round(cx)), int(round(cy))), (int(round(rx)), int(round(ry))), ang, 0, 360, 255, -1)
    for p in op.get('pts', []):
        x, y, r = p
        cv2.circle(m, (int(round(x)), int(round(y))), int(round(r)), 255, -1)
    d = int(op.get('dilate', 0))
    if d > 0:
        m = cv2.dilate(m, ell(d))
    return m


def bbox_of(mask, pad, shape):
    ys, xs = np.nonzero(mask)
    if len(xs) == 0:
        return None
    h, w = shape[:2]
    x0 = max(int(xs.min()) - pad, 0)
    y0 = max(int(ys.min()) - pad, 0)
    x1 = min(int(xs.max()) + pad + 1, w)
    y1 = min(int(ys.max()) + pad + 1, h)
    return x0, y0, x1, y1


def soft_alpha(mask, feather):
    """alpha = 1 dentro da mascara, caindo suavemente para fora ao longo de `feather` px."""
    a = (mask > 0).astype(np.float32)
    if feather <= 0:
        return a
    d = cv2.dilate(mask, ell(feather))
    b = cv2.GaussianBlur((d > 0).astype(np.float32), (0, 0), max(feather / 2.0, 0.5))
    return np.maximum(a, b)


def ring_of(mask, inner=2, outer=18):
    return cv2.subtract(cv2.dilate(mask, ell(outer)), cv2.dilate(mask, ell(inner)))


def add_grain(img, mask, ref_img, ring, amount=1.0):
    """acrescenta ruido fino na area preenchida, medido no anel em volta (evita mancha 'lisa demais')."""
    if amount <= 0 or ring.sum() == 0:
        return img
    ref = ref_img.astype(np.float32)
    hp = ref - cv2.GaussianBlur(ref, (0, 0), 1.6)
    sig = np.array([np.median(np.abs(hp[..., c][ring > 0])) * 1.4826 for c in range(3)], np.float32)
    rng = np.random.default_rng(RNG_SEED)
    n = rng.normal(0, 1, img.shape[:2]).astype(np.float32)
    n = cv2.GaussianBlur(n, (0, 0), 0.7)
    n /= (n.std() + 1e-6)
    out = img.astype(np.float32)
    a = cv2.GaussianBlur((mask > 0).astype(np.float32), (0, 0), 1.5)
    for c in range(3):
        out[..., c] += n * sig[c] * amount * a
    return np.clip(out, 0, 255).astype(np.uint8)


# ----------------------------------------------------------------------------- limpeza (cleanup)

def op_inpaint(img, op):
    """remove o que estiver na mascara preenchendo com o entorno.
    method: shiftmap (padrao; textura/estrutura), fsr (lento, bom em textura fina), telea | ns (manchas pequenas em
    superficie lisa), biharmonic (liso), smooth (ajusta um plano de cor ao entorno: paredes/teto/piso lisos)."""
    mask = region_mask(img.shape, op)
    method = op.get('method', 'shiftmap')
    ctx = int(op.get('context', 140))
    bb = bbox_of(mask, ctx, img.shape)
    if bb is None:
        return img
    if 'sample' in op:
        bb2 = bbox_of(cv2.bitwise_or(mask, region_mask(img.shape, op['sample'])), 4, img.shape)
        bb = (min(bb[0], bb2[0]), min(bb[1], bb2[1]), max(bb[2], bb2[2]), max(bb[3], bb2[3]))
    x0, y0, x1, y1 = bb
    crop = img[y0:y1, x0:x1].copy()
    m = mask[y0:y1, x0:x1].copy()
    # opcional: area que NAO pode servir de fonte (ex.: outro objeto vizinho)
    excl = None
    if 'exclude' in op:
        excl = region_mask(img.shape, op['exclude'])[y0:y1, x0:x1]
    if method in ('telea', 'ns'):
        flag = cv2.INPAINT_TELEA if method == 'telea' else cv2.INPAINT_NS
        res = cv2.inpaint(crop, m, float(op.get('radius', 5)), flag)
        res = add_grain(res, m, crop, ring_of(m), op.get('grain', 1.0))
    elif method == 'shiftmap':
        src = crop
        valid = cv2.bitwise_not(m)
        if excl is not None:
            # preenche provisoriamente a area excluida para ela nao ser copiada
            src = cv2.inpaint(crop, excl, 5, cv2.INPAINT_TELEA)
        lab = cv2.cvtColor(src, cv2.COLOR_BGR2Lab)
        dst = np.zeros_like(lab)
        cv2.xphoto.inpaint(lab, valid, dst, cv2.xphoto.INPAINT_SHIFTMAP)
        res = cv2.cvtColor(dst, cv2.COLOR_Lab2BGR)
        if excl is not None:
            res[excl > 0] = crop[excl > 0]
    elif method == 'fsr':
        valid = cv2.bitwise_not(m)
        dst = np.zeros_like(crop)
        cv2.xphoto.inpaint(crop, valid, dst, cv2.xphoto.INPAINT_FSR_FAST if op.get('fast', True) else cv2.xphoto.INPAINT_FSR_BEST)
        res = dst
    elif method == 'biharmonic':
        from skimage.restoration import inpaint_biharmonic
        r = inpaint_biharmonic(crop.astype(np.float32) / 255, m > 0, channel_axis=-1)
        res = np.clip(r * 255, 0, 255).astype(np.uint8)
        res = add_grain(res, m, crop, ring_of(m), op.get('grain', 1.0))
    elif method == 'membrane':
        if 'sample' in op:
            allowed = region_mask(img.shape, op['sample'])[y0:y1, x0:x1] > 0
        else:
            allowed = np.ones(m.shape, bool)
        if excl is not None:
            allowed &= ~(excl > 0)
        res = membrane_fill(crop, m, allowed, float(op.get('presmooth', 2.0)))
        res = add_grain(res, m, crop, cv2.bitwise_and(ring_of(m), allowed.astype(np.uint8) * 255), op.get('grain', 1.0))
    elif method == 'smooth':
        samp = region_mask(img.shape, op['sample'])[y0:y1, x0:x1] if 'sample' in op else None
        res = smooth_fill(crop, m, order=int(op.get('order', 2)), ring=int(op.get('ring', 30)), excl=excl, sample=samp)
        res = add_grain(res, m, crop, ring_of(m), op.get('grain', 1.0))
    else:
        raise SystemExit(f"inpaint: method desconhecido {method}")
    f = int(op.get('feather', 2))
    a = cv2.GaussianBlur((m > 0).astype(np.float32), (0, 0), max(f, 0.01))[..., None] if f > 0 else (m > 0).astype(np.float32)[..., None]
    a = np.maximum(a, (cv2.erode(m, ell(max(f, 1))) > 0).astype(np.float32)[..., None])
    out = img.copy()
    out[y0:y1, x0:x1] = np.clip(res.astype(np.float32) * a + crop.astype(np.float32) * (1 - a), 0, 255).astype(np.uint8)
    return out


def membrane_fill(crop, m, allowed, presmooth=2.0):
    """preenchimento harmonico (membrana): interpola suavemente a partir da borda, usando como fonte SO os pixels
    'allowed' (mesma superficie); as outras bordas ficam livres. Ideal para parede/teto/piso liso com degrade de luz."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.linalg import spsolve
    h, w = m.shape
    unk = m > 0
    n = int(unk.sum())
    if n == 0:
        return crop
    src_ok = allowed & ~unk
    cf = crop.astype(np.float32)
    if presmooth > 0:
        wgt = src_ok.astype(np.float32)
        den = cv2.GaussianBlur(wgt, (0, 0), presmooth) + 1e-6
        cf = np.dstack([cv2.GaussianBlur(cf[..., c] * wgt, (0, 0), presmooth) / den for c in range(3)])
    idx = -np.ones((h, w), np.int64)
    idx[unk] = np.arange(n)
    ys, xs = np.nonzero(unk)
    ar = np.arange(n)
    rows, cols, vals = [], [], []
    diag = np.zeros(n)
    b = np.zeros((n, 3))
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        yy, xx = ys + dy, xs + dx
        ok = (yy >= 0) & (yy < h) & (xx >= 0) & (xx < w)
        i, yy, xx = ar[ok], yy[ok], xx[ok]
        nu = unk[yy, xx]
        rows.append(i[nu]); cols.append(idx[yy[nu], xx[nu]]); vals.append(-np.ones(int(nu.sum())))
        np.add.at(diag, i[nu], 1)
        nd = (~nu) & src_ok[yy, xx]
        np.add.at(diag, i[nd], 1)
        np.add.at(b, i[nd], cf[yy[nd], xx[nd]].astype(np.float64))
    reg = 1e-6
    mean_col = cf[src_ok].mean(0) if src_ok.any() else cf.reshape(-1, 3).mean(0)
    diag = diag + reg
    b = b + reg * mean_col[None, :]
    A = coo_matrix((np.concatenate(vals + [diag]), (np.concatenate(rows + [ar]), np.concatenate(cols + [ar]))), shape=(n, n)).tocsc()
    res = crop.copy()
    for c in range(3):
        res[ys, xs, c] = np.clip(spsolve(A, b[:, c]), 0, 255).astype(np.uint8)
    return res


def smooth_fill(crop, m, order=2, ring=30, excl=None, sample=None):
    h, w = m.shape
    rg = ring_of(m, 2, ring) if sample is None else cv2.bitwise_and(sample, cv2.bitwise_not(m))
    if excl is not None:
        rg[excl > 0] = 0
    ys, xs = np.nonzero(rg)
    if len(xs) < 20:
        return cv2.inpaint(crop, m, 5, cv2.INPAINT_TELEA)

    def design(x, y):
        x = x / w * 2 - 1
        y = y / h * 2 - 1
        cols = [np.ones_like(x), x, y]
        if order >= 2:
            cols += [x * x, x * y, y * y]
        if order >= 3:
            cols += [x ** 3, x * x * y, x * y * y, y ** 3]
        return np.stack(cols, 1)

    A = design(xs.astype(np.float32), ys.astype(np.float32))
    my, mx = np.nonzero(m)
    B = design(mx.astype(np.float32), my.astype(np.float32))
    res = crop.copy()
    for c in range(3):
        v = crop[ys, xs, c].astype(np.float32)
        wgt = np.ones_like(v)
        for _ in range(4):
            coef, *_ = np.linalg.lstsq(A * wgt[:, None], v * wgt, rcond=None)
            r = v - A @ coef
            s = np.median(np.abs(r)) * 1.4826 + 1e-3
            wgt = 1.0 / np.maximum(1.0, np.abs(r) / (2.0 * s))
        res[my, mx, c] = np.clip(B @ coef, 0, 255).astype(np.uint8)
    return res


def op_spots(img, op):
    """varias manchinhas de uma vez: pts = [[x, y, raio], ...]"""
    o = dict(op)
    o.setdefault('method', 'telea')
    o.setdefault('context', 40)
    out = img
    for p in op.get('pts', []):
        o2 = dict(o)
        o2['pts'] = [p]
        out = op_inpaint(out, o2)
    return out


def op_clone(img, op):
    """carimbo: copia uma regiao limpa por cima do defeito.
    - simples: {"poly"/"rect"/"ellipse": destino, "dx": .., "dy": ..}  -> a fonte e o destino deslocado de (dx, dy)
    - com perspectiva: {"src_quad": [[x,y]x4], "dst_quad": [[x,y]x4]} (mesma ordem de cantos); a mascara padrao e o dst_quad
    match: "plane" (padrao; iguala cor/claridade da fonte ao entorno do destino), "mean" ou "none"
    blend: "feather" (padrao) ou "poisson"."""
    h, w = img.shape[:2]
    has_region = any(k in op for k in ('poly', 'polys', 'rect', 'rects', 'ellipse', 'ellipses', 'pts'))
    if 'src_quad' in op:
        src = np.float32(op['src_quad'])
        dst = np.float32(op['dst_quad'])
        H = cv2.getPerspectiveTransform(src, dst)
        warped = cv2.warpPerspective(img, H, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        mask = region_mask(img.shape, op) if has_region else region_mask(img.shape, {'poly': op['dst_quad'], 'dilate': op.get('dilate', 0)})
    else:
        dx, dy = float(op['dx']), float(op['dy'])
        M = np.float32([[1, 0, -dx], [0, 1, -dy]])
        warped = cv2.warpAffine(img, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        mask = region_mask(img.shape, op)
    f = int(op.get('feather', 6))
    bb = bbox_of(mask, f * 3 + 30, img.shape)
    if bb is None:
        return img
    x0, y0, x1, y1 = bb
    m = mask[y0:y1, x0:x1]
    dstc = img[y0:y1, x0:x1].astype(np.float32)
    srcc = warped[y0:y1, x0:x1].astype(np.float32)
    match = op.get('match', 'plane')
    if match != 'none':
        rg = ring_of(m, f + 2, f + 22)
        if 'match_exclude' in op:
            rg[region_mask(img.shape, op['match_exclude'])[y0:y1, x0:x1] > 0] = 0
        ys, xs = np.nonzero(rg)
        if len(xs) > 30:
            diff = dstc[ys, xs] - srcc[ys, xs]
            if match == 'mean':
                srcc += np.median(diff, axis=0)[None, None, :]
            else:
                hh, ww = m.shape
                A = np.stack([np.ones(len(xs)), xs / ww * 2 - 1, ys / hh * 2 - 1], 1).astype(np.float32)
                gy, gx = np.mgrid[0:hh, 0:ww].astype(np.float32)
                G = np.stack([np.ones(hh * ww, np.float32), (gx / ww * 2 - 1).ravel(), (gy / hh * 2 - 1).ravel()], 1)
                for c in range(3):
                    v = diff[:, c]
                    wgt = np.ones_like(v)
                    for _ in range(4):
                        coef, *_ = np.linalg.lstsq(A * wgt[:, None], v * wgt, rcond=None)
                        r = v - A @ coef
                        s = np.median(np.abs(r)) * 1.4826 + 1e-3
                        wgt = 1.0 / np.maximum(1.0, np.abs(r) / (2.0 * s))
                    srcc[..., c] += (G @ coef).reshape(hh, ww)
    srcc = np.clip(srcc, 0, 255)
    out = img.copy()
    if op.get('blend', 'feather') == 'poisson':
        mm = cv2.dilate(m, ell(max(f, 1)))
        mm[0, :] = mm[-1, :] = 0
        mm[:, 0] = mm[:, -1] = 0
        ys, xs = np.nonzero(mm)
        center = (int((xs.min() + xs.max()) // 2), int((ys.min() + ys.max()) // 2))
        res = cv2.seamlessClone(srcc.astype(np.uint8), dstc.astype(np.uint8), mm, center, cv2.NORMAL_CLONE)
        out[y0:y1, x0:x1] = res
    else:
        a = soft_alpha(m, f)[..., None]
        out[y0:y1, x0:x1] = np.clip(srcc * a + dstc * (1 - a), 0, 255).astype(np.uint8)
    return out


def op_destain(img, op):
    """tira MANCHA DE COR (terra vermelha, encardido, sujeira esverdeada) de piso/parede sem apagar rejunte, sombra ou reflexo:
    dentro do poligono, puxa a cor dos pixels manchados para a cor local 'limpa' da superficie.
    strength 0..1 (cor), luma 0..1 (quanto iguala tambem a claridade), thr0/thr1 = desvio de cor (Lab) em que comeca/termina
    a correcao, sigma = tamanho (px) da vizinhanca usada como referencia, toward = [da, db] limita a manchas nessa direcao de
    cor (ex.: [1, 1] = avermelhado/alaranjado)."""
    mask = region_mask(img.shape, op)
    bb = bbox_of(mask, 10, img.shape)
    if bb is None:
        return img
    x0, y0, x1, y1 = bb
    crop = img[y0:y1, x0:x1].astype(np.float32) / 255
    m = (mask[y0:y1, x0:x1] > 0).astype(np.float32)
    lab = cv2.cvtColor(crop, cv2.COLOR_BGR2Lab)
    L, A, B = lab[..., 0], lab[..., 1], lab[..., 2]
    sigma = float(op.get('sigma', 45))
    thr0 = float(op.get('thr0', 3.0))
    thr1 = float(op.get('thr1', 9.0))
    strength = float(op.get('strength', 1.0))
    luma = float(op.get('luma', 0.6))
    toward = op.get('toward')
    inside = m > 0
    refA = np.full_like(A, np.median(A[inside]))
    refB = np.full_like(B, np.median(B[inside]))
    refL = np.full_like(L, np.median(L[inside]))
    p = np.zeros_like(L)
    for _ in range(int(op.get('iters', 3))):
        dA, dB = A - refA, B - refB
        if toward is not None:
            t = np.array(toward, np.float32)
            t /= (np.linalg.norm(t) + 1e-6)
            d = np.maximum(dA * t[0] + dB * t[1], 0)
        else:
            d = np.sqrt(dA * dA + dB * dB)
        p = np.clip((d - thr0) / max(thr1 - thr0, 1e-3), 0, 1)
        p = p * p * (3 - 2 * p)
        wgt = m * (1 - p) + 1e-4
        den = cv2.GaussianBlur(wgt, (0, 0), sigma)
        refA = cv2.GaussianBlur(A * wgt, (0, 0), sigma) / den
        refB = cv2.GaussianBlur(B * wgt, (0, 0), sigma) / den
        refL = cv2.GaussianBlur(L * wgt, (0, 0), sigma) / den
    p = cv2.GaussianBlur(p, (0, 0), float(op.get('soften', 1.2))) * m
    k = np.clip(p * strength, 0, 1)
    A2 = A + (refA - A) * k
    B2 = B + (refB - B) * k
    # claridade: so clareia/escurece a parte de baixa frequencia da mancha, preservando a textura fina
    Llow = cv2.GaussianBlur(L, (0, 0), float(op.get('luma_sigma', 6)))
    L2 = L + (refL - Llow) * np.clip(p * luma, 0, 1)
    res = cv2.cvtColor(np.dstack([L2, A2, B2]).astype(np.float32), cv2.COLOR_Lab2BGR)
    f = float(op.get('feather', 6))
    a = cv2.GaussianBlur(m, (0, 0), f) if f > 0 else m
    a = np.minimum(a, m)[..., None]
    out = img.copy()
    out[y0:y1, x0:x1] = np.clip((res * a + crop * (1 - a)) * 255, 0, 255).astype(np.uint8)
    return out


CLEAN_OPS = {'inpaint': op_inpaint, 'spots': op_spots, 'clone': op_clone, 'destain': op_destain}


def run_cleanup(img, ops, upto=None):
    for i, op in enumerate(ops):
        if upto is not None and i >= upto:
            break
        if op.get('skip'):
            continue
        fn = CLEAN_OPS.get(op.get('op'))
        if fn is None:
            raise SystemExit(f"cleanup: op desconhecida: {op.get('op')}")
        img = fn(img, op)
    return img


# ----------------------------------------------------------------------------- verticais (upright)

def detect_vp(bgr, f, max_side=1500, ang_tol=28.0, min_len_frac=0.03, inl_deg=1.2, iters=1500):
    """acha o ponto de fuga das verticais. devolve (d, info); d = direcao vertical no referencial da camera (dy > 0)."""
    h, w = bgr.shape[:2]
    s = min(1.0, max_side / max(h, w))
    small = cv2.resize(bgr, None, fx=s, fy=s, interpolation=cv2.INTER_AREA) if s < 1 else bgr
    gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
    lsd = cv2.createLineSegmentDetector(cv2.LSD_REFINE_STD)
    lines = lsd.detect(gray)[0]
    if lines is None:
        return None, {'n': 0}
    segs = lines.reshape(-1, 4) / s
    return vp_from_segments(segs, w, h, f, ang_tol, min_len_frac * max(h, w), inl_deg, iters)


def vp_from_segments(segs, w, h, f, ang_tol=28.0, min_len=0.0, inl_deg=1.2, iters=1500, ransac=True):
    cx, cy = w / 2.0, h / 2.0
    p1 = (segs[:, :2] - [cx, cy]) / f
    p2 = (segs[:, 2:] - [cx, cy]) / f
    dv = p2 - p1
    length = np.linalg.norm(dv, axis=1) * f
    ang = np.degrees(np.arctan2(np.abs(dv[:, 0]), np.abs(dv[:, 1]) + 1e-9))
    keep = (length >= min_len) & (ang <= ang_tol)
    p1, p2, dv, length, segs = p1[keep], p2[keep], dv[keep], length[keep], segs[keep]
    n = len(p1)
    if n < 2:
        return None, {'n': n}
    P1 = np.c_[p1, np.ones(n)]
    P2 = np.c_[p2, np.ones(n)]
    Ls = np.cross(P1, P2)
    Ls /= (np.linalg.norm(Ls[:, :2], axis=1, keepdims=True) + 1e-12)
    mid = (p1 + p2) / 2
    dirn = dv / (np.linalg.norm(dv, axis=1, keepdims=True) + 1e-12)

    def ang_err(v):
        t = np.c_[v[0] - mid[:, 0] * v[2], v[1] - mid[:, 1] * v[2]]
        t /= (np.linalg.norm(t, axis=1, keepdims=True) + 1e-12)
        c = np.abs(np.sum(t * dirn, axis=1))
        return np.degrees(np.arccos(np.clip(c, 0, 1)))

    def refine(idx):
        wts = length[idx]
        M = (Ls[idx] * wts[:, None]).T @ Ls[idx]
        _, vecs = np.linalg.eigh(M)
        return vecs[:, 0]

    if ransac and n > 2:
        rng = np.random.default_rng(RNG_SEED)
        prob = length / length.sum()
        best, best_score = None, -1
        for _ in range(iters):
            i, j = rng.choice(n, 2, replace=False, p=prob)
            v = np.cross(Ls[i], Ls[j])
            nv = np.linalg.norm(v)
            if nv < 1e-9:
                continue
            v = v / nv
            e = ang_err(v)
            score = length[e < inl_deg].sum()
            if score > best_score:
                best, best_score = v, score
        v = best
        for _ in range(3):
            inl = ang_err(v) < inl_deg
            if inl.sum() < 2:
                break
            v = refine(np.nonzero(inl)[0])
        inl = ang_err(v) < inl_deg
    else:
        v = refine(np.arange(n))
        inl = np.ones(n, bool)
    d = v / np.linalg.norm(v)
    if d[1] < 0:
        d = -d
    roll = math.degrees(math.atan2(d[0], d[1]))
    pitch = -math.degrees(math.asin(np.clip(d[2], -1, 1)))
    info = {'n': int(n), 'inliers': int(inl.sum()), 'inlier_len': float(length[inl].sum()), 'total_len': float(length.sum()),
            'roll_deg': roll, 'pitch_deg': pitch, 'segs': segs, 'inl': inl}
    return d, info


def d_from_angles(roll_deg, pitch_deg):
    r, p = math.radians(roll_deg), math.radians(pitch_deg)
    return np.array([math.sin(r) * math.cos(p), math.cos(r) * math.cos(p), -math.sin(p)])


def homography_from_d(d, w, h, f, strength=1.0):
    y = np.array([0.0, 1.0, 0.0])
    axis = np.cross(d, y)
    na = np.linalg.norm(axis)
    theta = math.atan2(na, float(np.dot(d, y))) * strength
    if na < 1e-9 or abs(theta) < 1e-9:
        return np.eye(3)
    rvec = (axis / na * theta).reshape(3, 1)
    R, _ = cv2.Rodrigues(rvec)
    K = np.array([[f, 0, w / 2.0], [0, f, h / 2.0], [0, 0, 1.0]])
    return K @ R @ np.linalg.inv(K)


def largest_rect(quad, aspect, n=60):
    quad = quad.astype(np.float32).reshape(-1, 1, 2)
    xs, ys = quad[:, 0, 0], quad[:, 0, 1]

    def inside(x, y):
        return cv2.pointPolygonTest(quad, (float(x), float(y)), False) >= 0

    def max_hh(cx, cy, hi):
        if not inside(cx, cy):
            return 0.0
        lo = 0.0
        for _ in range(22):
            mid = (lo + hi) / 2
            hw = mid * aspect
            if inside(cx - hw, cy - mid) and inside(cx + hw, cy - mid) and inside(cx + hw, cy + mid) and inside(cx - hw, cy + mid):
                lo = mid
            else:
                hi = mid
        return lo

    hi0 = float(ys.max() - ys.min()) / 2
    best = (0.0, 0.0, 0.0)
    gx = np.linspace(xs.min(), xs.max(), n)
    gy = np.linspace(ys.min(), ys.max(), n)
    for cx in gx:
        for cy in gy:
            hh = max_hh(cx, cy, hi0)
            if hh > best[0]:
                best = (hh, cx, cy)
    hh, cx, cy = best
    stepx, stepy = (gx[1] - gx[0]), (gy[1] - gy[0])
    for _ in range(3):
        for ax in np.linspace(cx - stepx, cx + stepx, 9):
            for ay in np.linspace(cy - stepy, cy + stepy, 9):
                v = max_hh(ax, ay, hi0)
                if v > best[0]:
                    best = (v, ax, ay)
        hh, cx, cy = best
        stepx /= 4
        stepy /= 4
    return cx, cy, hh, max_hh


def geometry(img_shape, recipe, bgr_for_detect=None):
    """monta a homografia final (verticais + recorte + tamanho). devolve (Hfinal, (W, H), info)."""
    h, w = img_shape[:2]
    up = recipe.get('upright', {'mode': 'none'}) or {'mode': 'none'}
    mode = up.get('mode', 'auto')
    f = float(up.get('f_ratio', 0.38)) * max(w, h)
    info = {'mode': mode}
    H = np.eye(3)
    if mode != 'none':
        d = None
        if mode == 'auto':
            d, vi = detect_vp(bgr_for_detect, f, ang_tol=float(up.get('ang_tol', 28)))
            if d is None or vi.get('inliers', 0) < int(up.get('min_inliers', 8)) or abs(vi['roll_deg']) > float(up.get('max_roll', 6)) or abs(vi['pitch_deg']) > float(up.get('max_pitch', 12)):
                print('AVISO: deteccao automatica de verticais pouco confiavel (poucas linhas ou angulo exagerado); SEM correcao. Use upright.mode="lines" com vlines marcadas a mao, ou "manual".', {k: vi.get(k) for k in ('n', 'inliers', 'roll_deg', 'pitch_deg')} if vi else None)
                info['auto_rejected'] = True
                d = None
            else:
                info.update({k: vi[k] for k in ('n', 'inliers', 'roll_deg', 'pitch_deg')})
        elif mode == 'lines':
            segs = np.array(up['vlines'], np.float64).reshape(-1, 4)
            d, vi = vp_from_segments(segs, w, h, f, ang_tol=89.0, ransac=False)
            info.update({k: vi[k] for k in ('n', 'roll_deg', 'pitch_deg')})
        elif mode == 'manual':
            d = d_from_angles(float(up.get('roll_deg', 0)), float(up.get('pitch_deg', 0)))
            info.update({'roll_deg': up.get('roll_deg', 0), 'pitch_deg': up.get('pitch_deg', 0)})
        else:
            raise SystemExit(f'upright.mode desconhecido: {mode}')
        if d is not None:
            # ajustes finos somados ao que foi detectado
            if up.get('roll_add') or up.get('pitch_add'):
                roll = math.degrees(math.atan2(d[0], d[1])) + float(up.get('roll_add', 0))
                pitch = -math.degrees(math.asin(np.clip(d[2], -1, 1))) + float(up.get('pitch_add', 0))
                d = d_from_angles(roll, pitch)
            H = homography_from_d(d, w, h, f, float(up.get('strength', 1.0)))
    corners = np.float32([[0, 0], [w, 0], [w, h], [0, h]]).reshape(-1, 1, 2)
    wc_h = (H @ np.c_[corners.reshape(-1, 2), np.ones(4)].T).T
    if (wc_h[:, 2] <= 0.15).any():
        raise SystemExit('correcao de perspectiva forte demais (canto vai para o infinito): reduza upright.strength')
    wc = wc_h[:, :2] / wc_h[:, 2:3]
    size = recipe.get('size', [1440, 2560])
    W, Hh = int(size[0]), int(size[1])
    aspect = W / Hh
    cr = recipe.get('crop', {}) or {}
    cx, cy, hh, max_hh = largest_rect(wc, aspect)
    sx, sy = cr.get('shift', [0, 0])
    if sx or sy:
        cx2, cy2 = cx + sx * 2 * hh * aspect, cy + sy * 2 * hh
        hh2 = max_hh(cx2, cy2, hh)
        if hh2 > 0:
            cx, cy, hh = cx2, cy2, hh2
        else:
            print('AVISO: crop.shift saiu da area valida; ignorado')
    hh /= float(cr.get('zoom', 1.0))
    hw = hh * aspect
    sc = W / (2 * hw)
    T = np.array([[sc, 0, -(cx - hw) * sc], [0, sc, -(cy - hh) * sc], [0, 0, 1.0]])
    info['crop_keep_frac'] = float((2 * hw) * (2 * hh) / (w * h))
    info['scale'] = float(sc)
    return T @ H, (W, Hh), info


# ----------------------------------------------------------------------------- cor e luz (tone)

def local_adjust(lin, adj, shape_mask_fn):
    m = shape_mask_fn(adj)
    f = float(adj.get('feather', 40))
    a = (m > 0).astype(np.float32)
    if f > 0:
        a = cv2.GaussianBlur(a, (0, 0), f)
    a = a[..., None] * float(adj.get('amount', 1.0))
    out = lin.copy()
    if 'ev' in adj:
        out = out * (2.0 ** float(adj['ev']))
    t, ti = float(adj.get('temp', 0)), float(adj.get('tint', 0))
    if t or ti:
        g = np.array([1 + 0.01 * t, 1 - 0.01 * ti, 1 - 0.01 * t], np.float32)
        y0 = luma_lin(out)
        out = out * g
        out *= (y0 / (luma_lin(out) + 1e-6))[..., None]
    if 'sat' in adj:
        y = luma_lin(out)[..., None]
        out = y + (out - y) * float(adj['sat'])
    return lin * (1 - a) + np.clip(out, 0, None) * a


def tone(rgbf, p, mask_fn=None):
    """rgbf: float32 RGB codificado sRGB em [0,1]. devolve float32 RGB codificado em [0,1]."""
    p = p or {}
    lin = srgb2lin(rgbf)
    h, w = lin.shape[:2]
    # --- balanco de branco
    wb = p.get('wb', {'mode': 'none'}) or {'mode': 'none'}
    mode = wb.get('mode', 'none')
    gains = np.ones(3, np.float32)
    if mode == 'ref':
        acc = []
        rects = wb.get('rects') or [wb['rect']]
        for r in rects:
            x0, y0, x1, y1 = [int(v) for v in r]
            px = lin[y0:y1, x0:x1].reshape(-1, 3)
            px = px[(px.max(1) < 0.97) & (px.min(1) > 0.01)]
            if len(px):
                acc.append(px)
        px = np.concatenate(acc) if acc else lin.reshape(-1, 3)
        m = np.median(px, axis=0)
        gains = m.mean() / m
    elif mode == 'auto':
        y = luma_lin(lin)
        mx, mn = lin.max(2), lin.min(2)
        sat = (mx - mn) / (mx + 1e-6)
        lo, hi = np.percentile(y, [45, 97])
        sel = (y > lo) & (y < hi) & (sat < float(wb.get('max_sat', 0.22))) & (mx < 0.97)
        if sel.sum() > 500:
            m = lin[sel].mean(0)
            gains = m.mean() / m
    elif mode == 'gains':
        gains = np.array(wb['gains'], np.float32)
    s = float(wb.get('strength', 1.0 if mode in ('ref', 'gains') else 0.7))
    gains = gains ** s
    t, ti = float(wb.get('temp', 0)), float(wb.get('tint', 0))
    gains = gains * np.array([1 + 0.01 * t, 1 - 0.01 * ti, 1 - 0.01 * t], np.float32)
    gains = gains / (0.2126 * gains[0] + 0.7152 * gains[1] + 0.0722 * gains[2])
    lin = lin * gains
    # --- ajustes locais (antes da exposicao global)
    if mask_fn is not None:
        for adj in p.get('local', []):
            lin = local_adjust(lin, adj, mask_fn)
    # --- exposicao
    y = luma_lin(lin)
    ev = p.get('ev', 'auto')
    if ev == 'auto':
        p90 = float(np.percentile(y, 90))
        target = float(p.get('auto_target', 0.62))
        ev = float(np.clip(math.log2(target / max(p90, 1e-4)), -0.5, 1.5))
    ev = float(ev)
    lin = lin * (2.0 ** ev)
    y = luma_lin(lin)
    # --- sombras / altas luzes locais (camada base por filtro guiado, sem halo)
    sh, hl, cl = float(p.get('shadows', 0.35)), float(p.get('highlights', 0.25)), float(p.get('clarity', 0.0))
    if sh or hl or cl:
        logy = np.log2(y + 1e-4).astype(np.float32)
        r = max(int(float(p.get('radius_frac', 0.03)) * max(h, w)), 4)
        base = cv2.ximgproc.guidedFilter(logy, logy, r, float(p.get('eps', 0.06)))
        detail = logy - base
        pivot = float(p.get('pivot', math.log2(0.30)))
        below = np.minimum(base - pivot, 0)
        above = np.maximum(base - pivot, 0)
        base2 = pivot + below * (1 - 0.6 * sh) + above * (1 - 0.6 * hl)
        logy2 = base2 + detail * (1 + cl)
        ratio = np.exp2(logy2 - logy)
        lin = lin * ratio[..., None]
        y = y * ratio
    # --- ombro suave nas altas luzes (nao estoura)
    t0 = float(p.get('shoulder', 0.72))
    y2 = np.where(y <= t0, y, t0 + (1 - t0) * (1 - np.exp(-(y - t0) / (1 - t0))))
    lin = lin * (y2 / (y + 1e-6))[..., None]
    y = y2
    mx = lin.max(2)
    k = np.where(mx > 1.0, (1.0 - y) / (mx - y + 1e-6), 1.0)
    k = np.clip(k, 0, 1)[..., None]
    lin = y[..., None] + (lin - y[..., None]) * k
    enc = lin2srgb(np.clip(lin, 0, 1))
    # --- niveis
    black, white = float(p.get('black', 0.0)), float(p.get('white', 1.0))
    if black or white != 1.0:
        enc = np.clip((enc - black) / max(white - black, 1e-3), 0, 1)
    # --- contraste (curva S)
    c = float(p.get('contrast', 0.12))
    if c:
        s_curve = 0.5 - 0.5 * np.cos(np.pi * enc)
        enc = enc + (s_curve - enc) * c
    # --- gama fina de meios-tons
    g = float(p.get('gamma', 1.0))
    if g != 1.0:
        enc = np.power(np.clip(enc, 0, 1), 1.0 / g)
    # --- saturacao / vibracao
    sat, vib = float(p.get('saturation', 1.0)), float(p.get('vibrance', 0.12))
    if sat != 1.0 or vib:
        gray = (0.299 * enc[..., 0] + 0.587 * enc[..., 1] + 0.114 * enc[..., 2])[..., None]
        mx, mn = enc.max(2), enc.min(2)
        spx = ((mx - mn) / (mx + 1e-6))[..., None]
        enc = gray + (enc - gray) * (sat * (1 + vib * (1 - spx)))
    return np.clip(enc, 0, 1).astype(np.float32), {'ev': ev, 'wb_gains': [float(v) for v in gains]}


def denoise_f(rgbf, p):
    """suaviza ruido/artefato de JPEG e degraus de 8 bits SEM criar faixas (filtro guiado = ajuste linear local).
    eps / chroma_eps = amplitude (0..1) abaixo da qual a variacao e tratada como ruido; radius em px."""
    p = p or {}
    e, r = float(p.get('eps', 0.012)), int(p.get('radius', 4))
    ce, cr = float(p.get('chroma_eps', 0.02)), int(p.get('chroma_radius', 8))
    ycc = cv2.cvtColor(rgbf, cv2.COLOR_RGB2YCrCb)
    Y = ycc[..., 0]
    Y2 = cv2.ximgproc.guidedFilter(Y, Y, r, e * e) if e > 0 and r > 0 else Y
    if ce > 0 and cr > 0:
        Cr = cv2.ximgproc.guidedFilter(Y2, ycc[..., 1], cr, ce * ce)
        Cb = cv2.ximgproc.guidedFilter(Y2, ycc[..., 2], cr, ce * ce)
    else:
        Cr, Cb = ycc[..., 1], ycc[..., 2]
    return np.clip(cv2.cvtColor(np.dstack([Y2, Cr, Cb]).astype(np.float32), cv2.COLOR_YCrCb2RGB), 0, 1)


def sharpen(rgbf, p):
    """nitidez so na luminancia, com limiar (nao realca ruido) e limite (nao cria halo). rgbf float [0,1]."""
    p = p or {}
    amount = float(p.get('amount', 0.45))
    if amount <= 0:
        return rgbf
    sigma = float(p.get('sigma', 1.0))
    thr = float(p.get('threshold', 1.5)) / 255.0
    lim = float(p.get('limit', 14)) / 255.0
    Y = 0.299 * rgbf[..., 0] + 0.587 * rgbf[..., 1] + 0.114 * rgbf[..., 2]
    d = Y - cv2.GaussianBlur(Y, (0, 0), sigma)
    gain = np.clip((np.abs(d) - thr) / (thr + 1e-6), 0, 1) if thr > 0 else 1.0
    d = np.clip(d, -lim, lim) * gain * amount
    return np.clip(rgbf + d[..., None], 0, 1)


def to_u8_dither(rgbf, amount=0.5):
    rng = np.random.default_rng(RNG_SEED)
    n = (rng.random(rgbf.shape[:2], dtype=np.float32) - rng.random(rgbf.shape[:2], dtype=np.float32)) * amount
    return np.clip(rgbf * 255.0 + n[..., None] + 0.5, 0, 255).astype(np.uint8)


# ----------------------------------------------------------------------------- pipeline

def label(img, text, scale=1.4):
    out = img.copy()
    (tw, th), _ = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, scale, 3)
    cv2.rectangle(out, (0, 0), (tw + 24, th + 26), (0, 0, 0), -1)
    cv2.putText(out, text, (12, th + 12), cv2.FONT_HERSHEY_SIMPLEX, scale, (255, 255, 255), 3, cv2.LINE_AA)
    return out


def side_by_side(a, b, height=1600, la='ANTES', lb='DEPOIS'):
    def fit(im):
        s = height / im.shape[0]
        return cv2.resize(im, (int(round(im.shape[1] * s)), height), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
    a2, b2 = label(fit(a), la), label(fit(b), lb)
    gap = np.full((height, 16, 3), 255, np.uint8)
    return np.hstack([a2, gap, b2])


def cmd_run(args):
    rec = json.load(open(args.recipe))
    src = imread(rec['input'])
    out_path = rec['output']
    base = os.path.splitext(out_path)[0]
    img = src
    ops = rec.get('cleanup', [])
    if ops:
        img = run_cleanup(img, ops)
        imwrite(base + '_limpa.jpg', img, 95)
    Hf, (W, Hh), ginfo = geometry(src.shape, rec, bgr_for_detect=src)
    rgbf = cv2.cvtColor(img, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0
    dn = rec.get('denoise', {})
    if dn is not False and not (isinstance(dn, dict) and dn.get('off')):
        rgbf = denoise_f(rgbf, dn if isinstance(dn, dict) else {})
    toned, tinfo = tone(rgbf, rec.get('tone', {}), mask_fn=lambda adj: region_mask(src.shape, adj))
    warped = cv2.warpPerspective(toned, Hf, (W, Hh), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
    warped = sharpen(np.clip(warped, 0, 1), rec.get('sharpen', {}))
    final = cv2.cvtColor(to_u8_dither(warped, float(rec.get('dither', 0.5))), cv2.COLOR_RGB2BGR)
    imwrite(out_path, final, int(rec.get('quality', 95)))
    # "antes" na mesma geometria so para conferencia de cor? nao: o antes e o original inteiro
    imwrite(base + '_antes_depois.jpg', side_by_side(src, final), 88)
    info = {'geometry': ginfo, 'tone': tinfo, 'output': out_path, 'size': [W, Hh]}
    json.dump({k: v for k, v in info.items()}, open(base + '_info.json', 'w'), indent=1, default=float)
    print(json.dumps(info, default=float))


def cmd_masks(args):
    rec = json.load(open(args.recipe))
    src = imread(rec['input'])
    ov = src.copy()
    colors = {'inpaint': (0, 0, 255), 'spots': (0, 0, 255), 'clone': (255, 0, 255), 'destain': (0, 200, 255)}
    for i, op in enumerate(rec.get('cleanup', [])):
        if op.get('op') == 'clone' and 'src_quad' in op and not any(k in op for k in ('poly', 'polys', 'rect', 'rects', 'ellipse')):
            m = region_mask(src.shape, {'poly': op['dst_quad']})
            cv2.polylines(ov, [np.int32(op['src_quad']).reshape(-1, 1, 2)], True, (0, 255, 0), 2)
        else:
            m = region_mask(src.shape, op)
            if op.get('op') == 'clone' and 'dx' in op:
                ms = np.roll(np.roll(m, int(op['dy']), 0), int(op['dx']), 1)
                cs, _ = cv2.findContours(ms, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
                cv2.drawContours(ov, cs, -1, (0, 255, 0), 2)
        col = colors.get(op.get('op'), (0, 0, 255))
        ov[m > 0] = (0.45 * ov[m > 0] + 0.55 * np.array(col)).astype(np.uint8)
        ys, xs = np.nonzero(m)
        if len(xs):
            cv2.putText(ov, str(i), (int(xs.min()), max(int(ys.min()) - 4, 14)), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2, cv2.LINE_AA)
    for adj in rec.get('tone', {}).get('local', []):
        m = region_mask(src.shape, adj)
        cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        cv2.drawContours(ov, cs, -1, (255, 255, 0), 2)
    if args.region:
        x0, y0, x1, y1 = [int(v) for v in args.region.split(',')]
        ov = ov[y0:y1, x0:x1]
    if args.scale != 1:
        ov = cv2.resize(ov, None, fx=args.scale, fy=args.scale, interpolation=cv2.INTER_CUBIC)
    imwrite(args.out, ov, 90)
    print('ok', args.out, ov.shape[1], ov.shape[0])


def cmd_grid(args):
    img = imread(args.img)
    h, w = img.shape[:2]
    x0, y0, x1, y1 = 0, 0, w, h
    if args.region:
        x0, y0, x1, y1 = [int(v) for v in args.region.split(',')]
        x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, w), min(y1, h)
    crop = img[y0:y1, x0:x1]
    sc = args.scale
    if sc != 1:
        crop = cv2.resize(crop, None, fx=sc, fy=sc, interpolation=cv2.INTER_CUBIC if sc > 1 else cv2.INTER_AREA)
    out = crop.copy()
    step = args.step
    fs = 0.5 if step * sc < 80 else 0.6
    for gx in range((x0 // step) * step, x1 + 1, step):
        if gx < x0:
            continue
        px = int(round((gx - x0) * sc))
        cv2.line(out, (px, 0), (px, out.shape[0] - 1), (0, 255, 255), 1)
        cv2.putText(out, str(gx), (px + 2, 14), cv2.FONT_HERSHEY_SIMPLEX, fs, (0, 0, 0), 3, cv2.LINE_AA)
        cv2.putText(out, str(gx), (px + 2, 14), cv2.FONT_HERSHEY_SIMPLEX, fs, (0, 255, 255), 1, cv2.LINE_AA)
    for gy in range((y0 // step) * step, y1 + 1, step):
        if gy < y0:
            continue
        py = int(round((gy - y0) * sc))
        cv2.line(out, (0, py), (out.shape[1] - 1, py), (0, 255, 255), 1)
        cv2.putText(out, str(gy), (2, py - 3), cv2.FONT_HERSHEY_SIMPLEX, fs, (0, 0, 0), 3, cv2.LINE_AA)
        cv2.putText(out, str(gy), (2, py - 3), cv2.FONT_HERSHEY_SIMPLEX, fs, (0, 255, 255), 1, cv2.LINE_AA)
    out = cv2.addWeighted(out, 0.6, crop, 0.4, 0)
    imwrite(args.out, out, 90)
    print('ok', args.out, out.shape[1], out.shape[0], f'regiao original x {x0}-{x1}, y {y0}-{y1}, escala {sc}')


def cmd_crop(args):
    img = imread(args.img)
    crop = img[max(args.y0, 0):args.y1, max(args.x0, 0):args.x1]
    if args.scale != 1:
        crop = cv2.resize(crop, None, fx=args.scale, fy=args.scale, interpolation=cv2.INTER_CUBIC if args.scale > 1 else cv2.INTER_AREA)
    imwrite(args.out, crop, 92)
    print('ok', args.out, crop.shape[1], crop.shape[0])


def cmd_compare(args):
    a, b = imread(args.a), imread(args.b)
    if args.region_frac:
        fx0, fy0, fx1, fy1 = [float(v) for v in args.region_frac.split(',')]
        a = a[int(fy0 * a.shape[0]):int(fy1 * a.shape[0]), int(fx0 * a.shape[1]):int(fx1 * a.shape[1])]
        b = b[int(fy0 * b.shape[0]):int(fy1 * b.shape[0]), int(fx0 * b.shape[1]):int(fx1 * b.shape[1])]
    imwrite(args.out, side_by_side(a, b, args.height, args.la, args.lb), 90)
    print('ok', args.out)


def cmd_vcheck(args):
    img = imread(args.img)
    h, w = img.shape[:2]
    f = args.f_ratio * max(w, h)
    d, info = detect_vp(img, f)
    if d is None:
        print(json.dumps({'ok': False, 'n': info.get('n', 0)}))
        return
    segs, inl = info.pop('segs'), info.pop('inl')
    # inclinacao media das verticais por terco da imagem (graus; + = topo cai para a direita)
    thirds = []
    for k in range(3):
        xa, xb = w * k / 3, w * (k + 1) / 3
        sel = inl & (((segs[:, 0] + segs[:, 2]) / 2 >= xa) & ((segs[:, 0] + segs[:, 2]) / 2 < xb))
        if sel.sum() == 0:
            thirds.append(None)
            continue
        s = segs[sel]
        dx = np.where(s[:, 1] < s[:, 3], s[:, 0] - s[:, 2], s[:, 2] - s[:, 0])
        dy = np.abs(s[:, 3] - s[:, 1])
        L = np.hypot(dx, dy)
        thirds.append(float(np.degrees(np.arctan2((dx * L).sum(), (dy * L).sum()))))
    info['tilt_left_center_right_deg'] = thirds
    print(json.dumps(info, default=float))
    if args.out:
        ov = img.copy()
        for s, i in zip(segs, inl):
            cv2.line(ov, (int(s[0]), int(s[1])), (int(s[2]), int(s[3])), (0, 255, 0) if i else (0, 0, 255), 2, cv2.LINE_AA)
        imwrite(args.out, ov, 88)


def cmd_diff(args):
    a, b = imread(args.a), imread(args.b)
    if a.shape != b.shape:
        raise SystemExit(f'tamanhos diferentes: {a.shape} x {b.shape}')
    d = cv2.absdiff(a, b).max(2)
    m = (cv2.GaussianBlur(d, (0, 0), 1.5) > args.thr).astype(np.uint8) * 255
    m = cv2.dilate(m, ell(6))
    n, lab, stats, _ = cv2.connectedComponentsWithStats(m)
    ov = b.copy()
    boxes = []
    for i in range(1, n):
        x, y, ww, hh, area = stats[i]
        if area < args.min_area:
            continue
        boxes.append([int(x), int(y), int(x + ww), int(y + hh), int(area)])
        cv2.rectangle(ov, (x, y), (x + ww, y + hh), (0, 0, 255), 2)
    imwrite(args.out, ov, 88)
    print(json.dumps({'changed_frac': float((m > 0).mean()), 'boxes_x0y0x1y1_area': boxes}))


def cmd_stats(args):
    img = imread(args.img)
    if args.box:
        x0, y0, x1, y1 = args.box
        img = img[y0:y1, x0:x1]
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB).astype(np.float32)
    lum = 0.299 * rgb[..., 0] + 0.587 * rgb[..., 1] + 0.114 * rgb[..., 2]
    pct = np.percentile(lum, [1, 10, 50, 90, 99])
    print(json.dumps({'mean_rgb': [round(float(v), 1) for v in rgb.reshape(-1, 3).mean(0)],
                      'median_rgb': [round(float(v), 1) for v in np.median(rgb.reshape(-1, 3), axis=0)],
                      'luma_p1_p10_p50_p90_p99': [round(float(v), 1) for v in pct],
                      'clip_hi_frac': float((lum >= 254).mean()), 'clip_lo_frac': float((lum <= 1).mean())}))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('run'); s.add_argument('recipe'); s.set_defaults(fn=cmd_run)
    s = sub.add_parser('masks'); s.add_argument('recipe'); s.add_argument('out'); s.add_argument('--region'); s.add_argument('--scale', type=float, default=1); s.set_defaults(fn=cmd_masks)
    s = sub.add_parser('grid'); s.add_argument('img'); s.add_argument('out'); s.add_argument('--step', type=int, default=100); s.add_argument('--region'); s.add_argument('--scale', type=float, default=1); s.set_defaults(fn=cmd_grid)
    s = sub.add_parser('crop'); s.add_argument('img'); s.add_argument('x0', type=int); s.add_argument('y0', type=int); s.add_argument('x1', type=int); s.add_argument('y1', type=int); s.add_argument('out'); s.add_argument('--scale', type=float, default=1); s.set_defaults(fn=cmd_crop)
    s = sub.add_parser('compare'); s.add_argument('a'); s.add_argument('b'); s.add_argument('out'); s.add_argument('--height', type=int, default=1600); s.add_argument('--region-frac'); s.add_argument('--la', default='ANTES'); s.add_argument('--lb', default='DEPOIS'); s.set_defaults(fn=cmd_compare)
    s = sub.add_parser('vcheck'); s.add_argument('img'); s.add_argument('out', nargs='?'); s.add_argument('--f-ratio', type=float, default=0.38); s.set_defaults(fn=cmd_vcheck)
    s = sub.add_parser('diff'); s.add_argument('a'); s.add_argument('b'); s.add_argument('out'); s.add_argument('--thr', type=float, default=10); s.add_argument('--min-area', type=int, default=60); s.set_defaults(fn=cmd_diff)
    s = sub.add_parser('stats'); s.add_argument('img'); s.add_argument('box', nargs='*', type=int); s.set_defaults(fn=cmd_stats)
    args = ap.parse_args()
    args.fn(args)


if __name__ == '__main__':
    main()
