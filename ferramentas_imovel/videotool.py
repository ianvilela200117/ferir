#!/usr/bin/env python3
"""videotool.py - tratamento de videos imobiliarios por codigo (ffmpeg + OpenCV, sem IA generativa).

Uso (veja LEIAME_VIDEOS.md):
  videotool.py probe VIDEO
  videotool.py sheet VIDEO OUT.jpg [--fps 2] [--height 640]         folha de contato com o tempo impresso
  videotool.py frame VIDEO OUT.png (--time 1.5 | --index 45)        um quadro em tamanho cheio (ja convertido para SDR)
  videotool.py jitter VIDEO                                         mede a tremida (antes/depois de estabilizar)
  videotool.py preview JOB.json OUT.jpg [--times 0.5,2,3.5]         antes/depois da COR em alguns quadros (rapido, sem renderizar)
  videotool.py render JOB.json [--stage inter|final]                renderiza (inter = so o intermediario estabilizado)
  videotool.py patchpreview JOB.json OUT.jpg                        mostra a limpeza no quadro de referencia de cada remendo
  videotool.py compare ORIG FINAL OUT.jpg [--times ...]             quadros lado a lado, original x final
"""
import sys, os, json, math, argparse, subprocess, shutil
import numpy as np
import cv2

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fototool as ft

FF = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y']


def run(cmd, cwd=None, check=True):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if check and r.returncode != 0:
        raise SystemExit('ERRO ffmpeg:\n' + ' '.join(cmd) + '\n' + r.stderr[-3000:])
    return r


def probe(path):
    r = run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
             'stream=width,height,r_frame_rate,nb_frames,color_transfer,pix_fmt,codec_name:stream_side_data=rotation:format=duration,size',
             '-of', 'json', path])
    j = json.loads(r.stdout)
    st = j['streams'][0]
    rot = 0
    for sd in st.get('side_data_list', []):
        if 'rotation' in sd:
            rot = int(sd['rotation'])
    w, h = st['width'], st['height']
    if abs(rot) in (90, 270):
        w, h = h, w
    num, den = st['r_frame_rate'].split('/')
    info = {'width': w, 'height': h, 'fps': st['r_frame_rate'], 'fps_float': float(num) / float(den),
            'nb_frames': int(st.get('nb_frames', 0) or 0), 'duration': float(j['format']['duration']),
            'size_mb': round(int(j['format']['size']) / 1e6, 2), 'transfer': st.get('color_transfer', ''),
            'pix_fmt': st.get('pix_fmt'), 'codec': st.get('codec_name')}
    info['hdr'] = info['transfer'] in ('arib-std-b67', 'smpte2084')
    return info


def sdr_chain(info, sdr=None):
    """filtros que levam a entrada para RGB float, gama 709, SDR."""
    sdr = sdr or {}
    if info['hdr']:
        npl = sdr.get('npl', 100)
        tm = sdr.get('tonemap', 'hable')
        param = f":param={sdr['param']}" if sdr.get('param') is not None else ''
        return (f"zscale=t=linear:npl={npl},format=gbrpf32le,zscale=p=bt709,"
                f"tonemap=tonemap={tm}{param}:desat={sdr.get('desat', 0)},zscale=t=bt709,format=gbrpf32le")
    return "format=gbrp16le"


def trim_args(job):
    t = job.get('trim') or {}
    a = []
    if t.get('start'):
        a += ['-ss', str(t['start'])]
    if t.get('end'):
        a += ['-to', str(t['end'])]
    return a


def read_frames(path, vf, pix, w, h, extra_in=None):
    """gera quadros numpy a partir do ffmpeg."""
    bpp = {'bgr24': 3, 'gray': 1, 'rgb48le': 6}[pix]
    cmd = ['ffmpeg', '-hide_banner', '-loglevel', 'error'] + (extra_in or []) + ['-i', path, '-an', '-sn']
    if vf:
        cmd += ['-vf', vf]
    cmd += ['-f', 'rawvideo', '-pix_fmt', pix, '-']
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    n = w * h * bpp
    try:
        while True:
            buf = p.stdout.read(n)
            if len(buf) < n:
                break
            if pix == 'gray':
                yield np.frombuffer(buf, np.uint8).reshape(h, w)
            elif pix == 'bgr24':
                yield np.frombuffer(buf, np.uint8).reshape(h, w, 3)
            else:
                yield np.frombuffer(buf, np.uint16).reshape(h, w, 3)
    finally:
        p.stdout.close()
        p.wait()


def grab(path, time=None, index=None, sdr=None, info=None):
    """um quadro BGR uint8 (convertido para SDR se a fonte for HDR)."""
    info = info or probe(path)
    if index is not None:
        time = index / info['fps_float']
    vf = sdr_chain(info, sdr) + ",zscale=m=bt709:r=full,format=gbrp" if info['hdr'] else None
    cmd = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-ss', f'{max(time, 0):.4f}', '-i', path, '-frames:v', '1']
    if vf:
        cmd += ['-vf', vf]
    cmd += ['-f', 'rawvideo', '-pix_fmt', 'bgr24', '-']
    r = subprocess.run(cmd, capture_output=True)
    w, h = info['width'], info['height']
    if len(r.stdout) < w * h * 3:
        raise SystemExit(f'nao consegui ler quadro em t={time} de {path}: {r.stderr.decode()[-500:]}')
    return np.frombuffer(r.stdout[:w * h * 3], np.uint8).reshape(h, w, 3).copy()


# ----------------------------------------------------------------------------- cor (LUT a partir do mesmo `tone` das fotos)

def resolve_grade(job, info):
    g = dict(job.get('grade') or {})
    src = job['input']
    dur = info['duration']
    t0 = (job.get('trim') or {}).get('start') or 0.0
    t1 = (job.get('trim') or {}).get('end') or dur
    times = [t0 + (t1 - t0) * k for k in (0.1, 0.3, 0.5, 0.7, 0.9)]
    frames = [grab(src, time=t, sdr=job.get('sdr'), info=info) for t in times]
    small = [cv2.resize(f, None, fx=0.25, fy=0.25, interpolation=cv2.INTER_AREA) for f in frames]
    mosaic = cv2.cvtColor(np.hstack(small), cv2.COLOR_BGR2RGB).astype(np.float32) / 255
    flat = {'shadows': 0, 'highlights': 0, 'clarity': 0, 'contrast': 0, 'vibrance': 0, 'saturation': 1}
    wb = dict(g.get('wb') or {'mode': 'none'})
    if wb.get('mode') == 'ref':
        fr = grab(src, time=wb.get('time', (t0 + t1) / 2), sdr=job.get('sdr'), info=info)
        x0, y0, x1, y1 = [int(v) for v in wb['rect']]
        patch = cv2.cvtColor(fr[y0:y1, x0:x1], cv2.COLOR_BGR2RGB).astype(np.float32) / 255
        wb2 = dict(wb)
        wb2['rect'] = [0, 0, patch.shape[1], patch.shape[0]]
        wb2.pop('rects', None)
        _, ti = ft.tone(patch, dict(flat, wb=wb2, ev=0))
    else:
        _, ti = ft.tone(mosaic, dict(flat, wb=wb, ev=0))
    gains = ti['wb_gains']
    ev = g.get('ev', 0.0)
    if ev == 'auto':
        _, ti2 = ft.tone(mosaic, dict(flat, wb={'mode': 'gains', 'gains': gains, 'strength': 1.0}, ev='auto',
                                      auto_target=g.get('auto_target', 0.62)))
        ev = ti2['ev']
    fixed = dict(g)
    fixed['wb'] = {'mode': 'gains', 'gains': gains, 'strength': 1.0}
    fixed['ev'] = float(ev)
    fixed['shadows'] = fixed['highlights'] = fixed['clarity'] = 0
    fixed.setdefault('contrast', 0.10)
    fixed.setdefault('vibrance', 0.10)
    fixed.pop('local', None)
    return fixed


def write_cube(path, fixed, n=33):
    r = np.linspace(0, 1, n, dtype=np.float32)
    B, G, R = np.meshgrid(r, r, r, indexing='ij')
    grid = np.stack([R, G, B], -1).reshape(n * n, n, 3)
    out, _ = ft.tone(grid, fixed)
    with open(path, 'w') as f:
        f.write(f'LUT_3D_SIZE {n}\n')
        for row in out.reshape(-1, 3):
            f.write('%.6f %.6f %.6f\n' % (row[0], row[1], row[2]))


DENOISE = {'none': None, 'light': 'hqdn3d=1.0:1.0:2.0:2.0', 'medium': 'hqdn3d=2.0:1.5:3.0:3.0', 'strong': 'hqdn3d=3.0:2.5:4.0:4.0'}


# ----------------------------------------------------------------------------- render

def build_main_vf(job, info, lut_rel, trf_rel):
    parts = [sdr_chain(info, job.get('sdr'))]
    parts.append(f"lut3d=file={lut_rel}:interp=tetrahedral")
    dn = DENOISE.get(job.get('denoise', 'none'), job.get('denoise'))
    if dn:
        parts.append("zscale=m=bt709:r=tv,format=yuv444p10le")
        parts.append(dn)
        parts.append("zscale=d=error_diffusion,format=yuv444p")
    else:
        parts.append("zscale=m=bt709:r=tv:d=error_diffusion,format=yuv444p")
    st = job.get('stabilize') or {}
    if st.get('enable', False):
        parts.append(f"vidstabtransform=input={trf_rel}:smoothing={int(st.get('smoothing', 12))}:optzoom={int(st.get('optzoom', 1))}"
                     f":zoom={st.get('zoom', 0)}:maxangle={st.get('maxangle', -1)}:maxshift={st.get('maxshift', -1)}"
                     f":interpol=bicubic:crop=black" + (":tripod=1" if st.get('tripod') else ""))
    geo = job.get('geometry') or {}
    if geo.get('rotate_deg'):
        a = math.radians(float(geo['rotate_deg']))
        z = float(geo.get('zoom', 1.0 + abs(math.tan(a)) * max(info['width'], info['height']) / min(info['width'], info['height'])))
        parts.append(f"rotate={a}:bilinear=1:fillcolor=black,scale=iw*{z}:ih*{z}:flags=bicubic,crop={info['width']}:{info['height']}")
    elif geo.get('zoom') and float(geo['zoom']) != 1.0:
        z = float(geo['zoom'])
        parts.append(f"scale=iw*{z}:ih*{z}:flags=bicubic,crop={info['width']}:{info['height']}")
    return ",".join(parts)


def enc_args(job, info):
    e = job.get('encode') or {}
    t = job.get('trim') or {}
    dur = (t.get('end') or info['duration']) - (t.get('start') or 0.0)
    cap_mbps = max(float(e.get('max_mb', 27)) * 8.0 / max(dur, 0.5) - 0.3, 4.0)
    cap = ['-maxrate', f'{cap_mbps:.1f}M', '-bufsize', f'{cap_mbps * 1.5:.1f}M'] if e.get('cap', True) else []
    return cap + ['-c:v', 'libx264', '-preset', e.get('preset', 'slow'), '-crf', str(e.get('crf', 18)), '-profile:v', 'high',
            '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-color_range', 'tv',
            '-x264-params', 'aq-mode=3', '-r', info['fps'], '-movflags', '+faststart']


def cmd_render(args):
    job = json.load(open(args.job))
    src = job['input']
    outdir = job['outdir']
    os.makedirs(outdir, exist_ok=True)
    name = job.get('name') or os.path.splitext(os.path.basename(src))[0]
    info = probe(src)
    fixed = resolve_grade(job, info)
    json.dump(fixed, open(os.path.join(outdir, 'grade_resolvido.json'), 'w'), indent=1)
    write_cube(os.path.join(outdir, 'grade.cube'), fixed)
    st = job.get('stabilize') or {}
    tin = trim_args(job)
    if st.get('enable', False):
        trf = os.path.join(outdir, 'stab.trf')
        key = json.dumps({'t': job.get('trim'), 'sh': st.get('shakiness', 6), 'acc': st.get('accuracy', 15)}, sort_keys=True)
        keyf = trf + '.key'
        if not (os.path.exists(trf) and os.path.exists(keyf) and open(keyf).read() == key):
            run(FF + tin + ['-i', src, '-an', '-vf',
                            f"format=yuv420p,vidstabdetect=shakiness={int(st.get('shakiness', 6))}:accuracy={int(st.get('accuracy', 15))}:stepsize=6:mincontrast=0.25:result=stab.trf",
                            '-f', 'null', '-'], cwd=outdir)
            open(keyf, 'w').write(key)
    vf = build_main_vf(job, info, 'grade.cube', 'stab.trf')
    sharp = float(job.get('sharpen', 0.3))
    post = (f"cas={sharp}," if sharp > 0 else "") + "format=yuv420p"
    final = os.path.join(outdir, f'{name}_tratado.mp4')
    inter = os.path.join(outdir, 'inter.mkv')
    patch = job.get('patch')
    aud = ['-map', '0:v:0', '-map', '0:a:0?', '-c:a', 'aac', '-b:a', '192k'] if job.get('audio', True) else ['-map', '0:v:0', '-an']
    if args.stage == 'inter' or patch:
        if not (args.reuse_inter and os.path.exists(inter)):
            run(FF + tin + ['-i', src, '-an', '-vf', vf, '-c:v', 'libx264', '-qp', '0', '-preset', 'ultrafast', '-pix_fmt', 'yuv444p',
                            '-r', info['fps'], 'inter.mkv'], cwd=outdir)
        if args.stage == 'inter':
            print(json.dumps({'inter': inter, **probe(inter)}))
            return
        apply_patches(job, inter, outdir, info, post, enc_args(job, info), final, tin, src)
    else:
        run(FF + tin + ['-i', src, '-vf', vf + ',' + post] + aud + enc_args(job, info) + [final], cwd=outdir)
    out = {'final': final, **probe(final)}
    if job.get('also_1080', True):
        w, h = info['width'], info['height']
        sc = 'scale=1080:-2:flags=lanczos' if h >= w else 'scale=-2:1080:flags=lanczos'
        f1080 = os.path.join(outdir, f'{name}_tratado_1080.mp4')
        run(FF + ['-i', final, '-vf', sc + ',format=yuv420p', '-c:a', 'copy'] + enc_args(dict(job, encode={'crf': 18, 'preset': 'slow'}), info) + [f1080])
        out['final_1080'] = f1080
        out['size_1080_mb'] = probe(f1080)['size_mb']
    print(json.dumps(out))


# ----------------------------------------------------------------------------- remendo rastreado (clean plate) e limpeza quadro a quadro

def track_plane(grays, ref, track_mask, obj_mask):
    """homografias ref->t (em pixels da resolucao de `grays`) seguindo pontos de um plano."""
    n = len(grays)
    H = [None] * n
    H[ref] = np.eye(3)
    h, w = grays[0].shape
    fp = dict(qualityLevel=0.01, minDistance=7, blockSize=7)
    lk = dict(winSize=(31, 31), maxLevel=4, criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 30, 0.01))
    base = cv2.bitwise_and(track_mask, cv2.bitwise_not(obj_mask))
    for direction in (1, -1):
        p = cv2.goodFeaturesToTrack(grays[ref], maxCorners=700, mask=base, **fp)
        if p is None or len(p) < 12:
            continue
        ref_pts = p.reshape(-1, 2).astype(np.float32)
        cur = ref_pts.copy()
        prev = grays[ref]
        t = ref + direction
        while 0 <= t < n:
            nxt, st1, _ = cv2.calcOpticalFlowPyrLK(prev, grays[t], cur.reshape(-1, 1, 2), None, **lk)
            back, st2, _ = cv2.calcOpticalFlowPyrLK(grays[t], prev, nxt, None, **lk)
            nxt = nxt.reshape(-1, 2)
            fb = np.linalg.norm(back.reshape(-1, 2) - cur, axis=1)
            ok = (st1.ravel() == 1) & (st2.ravel() == 1) & (fb < 1.0)
            ok &= (nxt[:, 0] >= 2) & (nxt[:, 0] < w - 2) & (nxt[:, 1] >= 2) & (nxt[:, 1] < h - 2)
            ref_pts, cur = ref_pts[ok], nxt[ok]
            if len(cur) < 12:
                break
            Ht, inl = cv2.findHomography(ref_pts, cur, cv2.RANSAC, 1.5)
            if Ht is None or int(inl.sum()) < 10:
                break
            inl = inl.ravel().astype(bool)
            ref_pts, cur = ref_pts[inl], cur[inl]
            H[t] = Ht
            if len(cur) < 300:
                m_t = cv2.warpPerspective(base, Ht, (w, h), flags=cv2.INTER_NEAREST)
                for q in cur:
                    cv2.circle(m_t, (int(q[0]), int(q[1])), 9, 0, -1)
                newp = cv2.goodFeaturesToTrack(grays[t], maxCorners=700 - len(cur), mask=m_t, **fp)
                if newp is not None and len(newp):
                    newp = newp.reshape(-1, 2).astype(np.float32)
                    newref = cv2.perspectiveTransform(newp.reshape(-1, 1, 2), np.linalg.inv(Ht)).reshape(-1, 2)
                    cur = np.vstack([cur, newp])
                    ref_pts = np.vstack([ref_pts, newref.astype(np.float32)])
            prev = grays[t]
            t += direction
    return H


def refine_ecc(ref_roi_gray, frame_gray, Ht, roi, valid):
    x0, y0, x1, y1 = roi
    T = np.array([[1, 0, x0], [0, 1, y0], [0, 0, 1.0]])
    M = Ht @ T
    warped = cv2.warpPerspective(frame_gray, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
    W = np.eye(2, 3, dtype=np.float32)
    try:
        cc, W = cv2.findTransformECC(ref_roi_gray, warped, W, cv2.MOTION_AFFINE,
                                     (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 60, 1e-5), valid, 5)
    except cv2.error:
        return Ht, None
    W3 = np.vstack([W, [0, 0, 1]]).astype(np.float64)
    if cc < 0.80 or abs(W3[0, 2]) > 8 or abs(W3[1, 2]) > 8 or abs(W3[0, 0] - 1) > 0.05 or abs(W3[1, 1] - 1) > 0.05:
        return Ht, float(cc)
    return M @ W3 @ np.linalg.inv(T), float(cc)


def transform_region(op, H):
    """leva as regioes de uma operacao (coords do quadro de referencia) para o quadro atual."""
    o = {k: v for k, v in op.items() if k not in ('poly', 'polys', 'rect', 'rects', 'ellipse', 'ellipses', 'pts')}
    polys = []
    if 'poly' in op:
        polys.append(op['poly'])
    polys += op.get('polys', [])
    for r in ([op['rect']] if 'rect' in op else []) + op.get('rects', []):
        x0, y0, x1, y1 = r
        polys.append([[x0, y0], [x1, y0], [x1, y1], [x0, y1]])
    for e in ([op['ellipse']] if 'ellipse' in op else []) + op.get('ellipses', []):
        cx, cy, rx, ry = e[:4]
        polys.append([[cx + rx * math.cos(a), cy + ry * math.sin(a)] for a in np.linspace(0, 2 * math.pi, 24, endpoint=False)])
    for p in op.get('pts', []):
        x, y, r = p
        polys.append([[x + r * math.cos(a), y + r * math.sin(a)] for a in np.linspace(0, 2 * math.pi, 16, endpoint=False)])
    out = []
    for p in polys:
        q = cv2.perspectiveTransform(np.float32(p).reshape(-1, 1, 2), H).reshape(-1, 2)
        out.append(q.tolist())
    o['polys'] = out
    return o


def prepare_patches(job, inter, info_i):
    """le o intermediario, rastreia cada remendo. devolve lista de dicts prontos para compor."""
    spec = job['patch']
    w, h = info_i['width'], info_i['height']
    fps = info_i['fps_float']
    sc = 0.5
    hw, hh = int(w * sc) // 2 * 2, int(h * sc) // 2 * 2
    grays = [g.copy() for g in read_frames(inter, f'scale={hw}:{hh}:flags=area,format=gray', 'gray', hw, hh)]
    n = len(grays)
    S = np.diag([1 / (hw / w), 1 / (hh / h), 1.0])
    Si = np.linalg.inv(S)
    out = []
    for pi, pt in enumerate(spec.get('patches', [])):
        ref = int(round(pt.get('ref_time', spec.get('ref_time', 0)) * fps)) if 'ref_index' not in pt else int(pt['ref_index'])
        ref = min(max(ref, 0), n - 1)
        ref_bgr = grab(inter, index=ref, info=info_i)
        tm_full = ft.region_mask((h, w), pt['track'])
        mode = pt.get('mode', 'plate')
        d = {'name': pt.get('name', f'remendo{pi}'), 'mode': mode, 'ref': ref, 'pt': pt}
        if mode == 'plate':
            clean = ft.run_cleanup(ref_bgr, pt['cleanup'])
            diff = cv2.absdiff(clean, ref_bgr).max(2)
            m = (diff > 0).astype(np.uint8) * 255
            if m.sum() == 0:
                print(f"AVISO: remendo '{d['name']}' nao alterou nada no quadro de referencia")
                continue
            m = cv2.dilate(m, ft.ell(int(pt.get('grow', 3))))
            pad = int(pt.get('pad', 70))
            x0, y0, x1, y1 = ft.bbox_of(m, pad, (h, w))
            d.update({'roi': (x0, y0, x1, y1), 'clean': clean[y0:y1, x0:x1].copy(), 'refroi': ref_bgr[y0:y1, x0:x1].copy(),
                      'alpha': ft.soft_alpha(m[y0:y1, x0:x1], int(pt.get('feather', 6))),
                      'ring': ft.ring_of(m[y0:y1, x0:x1], int(pt.get('feather', 6)) + 4, int(pt.get('feather', 6)) + 26),
                      'refgray': cv2.cvtColor(ref_bgr[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY).astype(np.float32),
                      'valid': cv2.bitwise_not(cv2.dilate(m[y0:y1, x0:x1], ft.ell(6)))})
            obj_half = cv2.resize(cv2.dilate(m, ft.ell(8)), (hw, hh), interpolation=cv2.INTER_NEAREST)
        else:
            obj_half = np.zeros((hh, hw), np.uint8)
            if 'track_exclude' in pt:
                obj_half = cv2.resize(ft.region_mask((h, w), pt['track_exclude']), (hw, hh), interpolation=cv2.INTER_NEAREST)
        tm_half = cv2.resize(tm_full, (hw, hh), interpolation=cv2.INTER_NEAREST)
        Hh = track_plane(grays, ref, tm_half, obj_half)
        d['H'] = [None if x is None else S @ x @ Si for x in Hh]
        fr = pt.get('frames')
        if fr:
            d['H'] = [x if (fr[0] <= i <= fr[1]) else None for i, x in enumerate(d['H'])]
        tracked = [i for i, x in enumerate(d['H']) if x is not None]
        d['tracked'] = (min(tracked), max(tracked)) if tracked else None
        print(f"remendo '{d['name']}' ({mode}): quadro de referencia {ref}, rastreado nos quadros {d['tracked']} de 0..{n - 1}")
        out.append(d)
    return out, n


def compose_plate(frame, d, Ht, idx, use_ecc=True):
    h, w = frame.shape[:2]
    x0, y0, x1, y1 = d['roi']
    cc = None
    if use_ecc:
        g = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY).astype(np.float32)
        Ht, cc = refine_ecc(d['refgray'], g, Ht, d['roi'], d['valid'])
    T = np.array([[1, 0, x0], [0, 1, y0], [0, 0, 1.0]])
    M = Ht @ T
    cs = cv2.perspectiveTransform(np.float32([[0, 0], [x1 - x0, 0], [x1 - x0, y1 - y0], [0, y1 - y0]]).reshape(-1, 1, 2), M).reshape(-1, 2)
    bx0, by0 = max(int(math.floor(cs[:, 0].min())), 0), max(int(math.floor(cs[:, 1].min())), 0)
    bx1, by1 = min(int(math.ceil(cs[:, 0].max())) + 1, w), min(int(math.ceil(cs[:, 1].max())) + 1, h)
    if bx1 - bx0 < 4 or by1 - by0 < 4:
        return frame, cc, None
    Tb = np.array([[1, 0, -bx0], [0, 1, -by0], [0, 0, 1.0]])
    Mb = Tb @ M
    size = (bx1 - bx0, by1 - by0)
    cw = cv2.warpPerspective(d['clean'], Mb, size, flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    rw = cv2.warpPerspective(d['refroi'], Mb, size, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    a = cv2.warpPerspective(d['alpha'], Mb, size, flags=cv2.INTER_LINEAR, borderValue=0)
    rg = cv2.warpPerspective(d['ring'], Mb, size, flags=cv2.INTER_NEAREST, borderValue=0) > 0
    dst = frame[by0:by1, bx0:bx1].astype(np.float32)
    if rg.sum() > 50:
        gain = np.clip(dst[rg].mean(0) / (rw[rg].mean(0) + 1e-3), 0.85, 1.2)
        cw = cw * gain
        # granulado temporal igual ao do quadro (evita "ruido congelado")
        hp = dst - cv2.GaussianBlur(dst, (0, 0), 1.6)
        sig = np.median(np.abs(hp[rg]), axis=0) * 1.4826
        rng = np.random.default_rng(1000 + idx)
        nz = cv2.GaussianBlur(rng.normal(0, 1, size[::-1]).astype(np.float32), (0, 0), 0.7)
        nz /= (nz.std() + 1e-6)
        cw = cw + nz[..., None] * sig[None, None, :] * float(d['pt'].get('grain', 0.8))
    out = frame.copy()
    out[by0:by1, bx0:bx1] = np.clip(cw * a[..., None] + dst * (1 - a[..., None]), 0, 255).astype(np.uint8)
    return out, cc, (bx0, by0, bx1, by1)


def apply_patches(job, inter, outdir, info, post, enc, final, tin, src):
    info_i = probe(inter)
    w, h = info_i['width'], info_i['height']
    patches, n = prepare_patches(job, inter, info_i)
    aud = ['-map', '0:v:0', '-map', '1:a:0?', '-c:a', 'aac', '-b:a', '192k', '-shortest'] if job.get('audio', True) else ['-map', '0:v:0', '-an']
    cmd = FF + ['-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}', '-r', info['fps'], '-i', '-'] + tin + ['-i', src,
               '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv444p,' + post] + aud + enc + [final]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE, cwd=outdir)
    dbg = {d['name']: [] for d in patches}
    pick = set()
    for d in patches:
        if d['tracked']:
            pick |= set(int(round(k)) for k in np.linspace(d['tracked'][0], d['tracked'][1], 10))
    ccs = []
    for i, fr in enumerate(read_frames(inter, 'scale=in_color_matrix=bt709:in_range=tv,format=bgr24', 'bgr24', w, h)):
        out = fr
        for d in patches:
            Ht = d['H'][i] if i < len(d['H']) else None
            if Ht is None:
                continue
            if d['mode'] == 'plate':
                before = out
                out, cc, bb = compose_plate(out, d, Ht, i, use_ecc=d['pt'].get('ecc', True))
                if cc is not None:
                    ccs.append(cc)
                if bb and i in pick:
                    x0, y0, x1, y1 = bb
                    pair = np.hstack([before[y0:y1, x0:x1], np.full((y1 - y0, 6, 3), 255, np.uint8), out[y0:y1, x0:x1]])
                    dbg[d['name']].append(ft.label(cv2.resize(pair, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC), f'q{i}', 0.8))
            else:
                before = out
                for op in d['pt'].get('ops', []):
                    out = ft.CLEAN_OPS[op['op']](np.ascontiguousarray(out), transform_region(op, Ht))
                if i in pick:
                    s = 0.25
                    pair = np.hstack([cv2.resize(before, None, fx=s, fy=s, interpolation=cv2.INTER_AREA),
                                      cv2.resize(out, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)])
                    dbg[d['name']].append(ft.label(pair, f'q{i}', 0.8))
        try:
            p.stdin.write(np.ascontiguousarray(out).tobytes())
        except BrokenPipeError:
            break
    p.stdin.close()
    err = p.stderr.read().decode()
    if p.wait() != 0:
        raise SystemExit('ERRO ffmpeg (encode final):\n' + err[-3000:])
    for name, tiles in dbg.items():
        if not tiles:
            continue
        mh = max(t.shape[0] for t in tiles)
        mw = max(t.shape[1] for t in tiles)
        tiles = [cv2.copyMakeBorder(t, 0, mh - t.shape[0], 0, mw - t.shape[1], cv2.BORDER_CONSTANT, value=(40, 40, 40)) for t in tiles]
        if len(tiles) % 2:
            tiles.append(np.full_like(tiles[0], 40))
        sheet = np.vstack([np.hstack(tiles[k:k + 2]) for k in range(0, len(tiles), 2)])
        safe = ''.join(c if c.isalnum() else '_' for c in name)
        ft.imwrite(os.path.join(outdir, f'remendo_{safe}.jpg'), sheet, 88)
        print(f"previa do remendo '{name}' (esquerda = antes, direita = depois, varios quadros): {os.path.join(outdir, f'remendo_{safe}.jpg')}")
    if ccs:
        print(f'alinhamento fino (ECC): correlacao media {np.mean(ccs):.3f}, minima {np.min(ccs):.3f}')


def cmd_patchpreview(args):
    job = json.load(open(args.job))
    inter = os.path.join(job['outdir'], 'inter.mkv')
    if not os.path.exists(inter):
        raise SystemExit('rode antes: videotool.py render JOB.json --stage inter')
    info_i = probe(inter)
    spec = job['patch']
    tiles = []
    for pi, pt in enumerate(spec.get('patches', [])):
        ref = int(round(pt.get('ref_time', spec.get('ref_time', 0)) * info_i['fps_float'])) if 'ref_index' not in pt else int(pt['ref_index'])
        fr = grab(inter, index=ref, info=info_i)
        if pt.get('mode', 'plate') == 'plate':
            clean = ft.run_cleanup(fr, pt['cleanup'])
        else:
            clean = fr
            for op in pt.get('ops', []):
                clean = ft.CLEAN_OPS[op['op']](clean, op)
        m = (cv2.absdiff(clean, fr).max(2) > 0).astype(np.uint8) * 255
        bb = ft.bbox_of(m, 120, fr.shape) or (0, 0, fr.shape[1], fr.shape[0])
        x0, y0, x1, y1 = bb
        s = min(2.0, 1400 / max(x1 - x0, 1))
        a = cv2.resize(fr[y0:y1, x0:x1], None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC)
        b = cv2.resize(clean[y0:y1, x0:x1], None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC)
        tm = ft.region_mask(fr.shape, pt['track'])
        ov = fr.copy()
        cs, _ = cv2.findContours(tm, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        cv2.drawContours(ov, cs, -1, (0, 255, 0), 6)
        ov[m > 0] = (0.5 * ov[m > 0] + 0.5 * np.array([0, 0, 255])).astype(np.uint8)
        ft.imwrite(os.path.splitext(args.out)[0] + f'_{pi}_areas.jpg', cv2.resize(ov, None, fx=0.4, fy=0.4, interpolation=cv2.INTER_AREA), 85)
        tiles.append(np.vstack([ft.label(a, f'{pt.get("name", pi)} ANTES', 0.9), ft.label(b, 'DEPOIS', 0.9)]))
        print(f"remendo {pi} '{pt.get('name', '')}': quadro ref {ref}, area alterada x {x0}-{x1}, y {y0}-{y1}; verde = area de rastreio em ..._{pi}_areas.jpg")
    if tiles:
        mw = max(t.shape[1] for t in tiles)
        tiles = [cv2.copyMakeBorder(t, 0, 0, 0, mw - t.shape[1], cv2.BORDER_CONSTANT, value=(40, 40, 40)) for t in tiles]
        ft.imwrite(args.out, np.vstack(tiles), 90)
        print('ok', args.out)


# ----------------------------------------------------------------------------- medidas e previas

def cmd_probe(args):
    print(json.dumps(probe(args.video)))


def cmd_sheet(args):
    info = probe(args.video)
    pre = (sdr_chain(info) + ",zscale=m=bt709:r=tv,format=yuv420p,") if info['hdr'] else ""
    n = int(math.ceil(info['duration'] * args.fps))
    cols = min(n, args.cols)
    rows = int(math.ceil(n / cols))
    vf = (f"{pre}fps={args.fps},scale=-2:{args.height},drawtext=text='%{{pts\\:hms}}':x=8:y=8:fontsize=26:fontcolor=yellow:box=1:boxcolor=black@0.6,"
          f"tile={cols}x{rows}")
    run(FF + ['-i', args.video, '-vf', vf, '-frames:v', '1', '-q:v', '3', args.out])
    print('ok', args.out, f'{n} quadros, {cols}x{rows}')


def cmd_frame(args):
    info = probe(args.video)
    fr = grab(args.video, time=args.time, index=args.index, info=info)
    if args.out.lower().endswith('.png'):
        cv2.imwrite(args.out, fr)
    else:
        ft.imwrite(args.out, fr, 93)
    print('ok', args.out, fr.shape[1], fr.shape[0])


def motion_series(video, info, width=540):
    w, h = info['width'], info['height']
    sw = width if h >= w else int(width * w / h) // 2 * 2
    sh = int(sw * h / w) // 2 * 2
    pre = "format=yuv420p," if info['hdr'] else ""
    prev = None
    res = []
    for g in read_frames(video, f'{pre}scale={sw}:{sh}:flags=area,format=gray', 'gray', sw, sh):
        g = g.copy()
        if prev is not None:
            p0 = cv2.goodFeaturesToTrack(prev, maxCorners=500, qualityLevel=0.01, minDistance=8, blockSize=7)
            dx = dy = da = 0.0
            if p0 is not None and len(p0) >= 10:
                p1, st, _ = cv2.calcOpticalFlowPyrLK(prev, g, p0, None, winSize=(21, 21), maxLevel=3)
                ok = st.ravel() == 1
                if ok.sum() >= 10:
                    M, _ = cv2.estimateAffinePartial2D(p0[ok], p1[ok], method=cv2.RANSAC, ransacReprojThreshold=2.0)
                    if M is not None:
                        dx, dy, da = float(M[0, 2]), float(M[1, 2]), math.degrees(math.atan2(M[1, 0], M[0, 0]))
            res.append((dx, dy, da))
        prev = g
    return np.array(res), sw


def jitter_stats(video):
    info = probe(video)
    m, sw = motion_series(video, info)
    if len(m) < 8:
        return {'ok': False}
    k = 7
    ker = np.ones(k) / k
    pad = np.pad(m, ((k // 2, k // 2), (0, 0)), mode='edge')
    smooth = np.stack([np.convolve(pad[:, c], ker, mode='valid') for c in range(3)], 1)
    resid = (m - smooth)[k // 2:-(k // 2)]
    scale = info['width'] / sw
    mag = np.hypot(resid[:, 0], resid[:, 1]) * scale
    return {'ok': True, 'frames': int(len(m) + 1), 'largura_px': info['width'],
            'tremida_px_rms': round(float(np.sqrt((mag ** 2).mean())), 2),
            'tremida_px_p95': round(float(np.percentile(mag, 95)), 2),
            'tremida_pct_da_largura': round(float(np.sqrt((mag ** 2).mean())) / info['width'] * 100, 3),
            'tremida_rot_graus_rms': round(float(np.sqrt((resid[:, 2] ** 2).mean())), 3),
            'velocidade_media_px_por_quadro': round(float(np.hypot(m[:, 0], m[:, 1]).mean()) * scale, 2),
            'nota': 'tremida = parte rapida do movimento (velocidade quadro a quadro menos a media movel de 7 quadros), em pixels do video cheio. Abaixo de ~0,08% da largura ja esta liso; estabilizar so compensa acima disso.'}


def cmd_jitter(args):
    print(json.dumps(jitter_stats(args.video), ensure_ascii=False))


def parse_times(s, dur):
    if s:
        return [float(x) for x in s.split(',')]
    return [dur * k for k in (0.15, 0.5, 0.85)]


def cmd_preview(args):
    job = json.load(open(args.job))
    info = probe(job['input'])
    fixed = resolve_grade(job, info)
    tiles = []
    for t in parse_times(args.times, info['duration']):
        fr = grab(job['input'], time=t, sdr=job.get('sdr'), info=info)
        rgb = cv2.cvtColor(fr, cv2.COLOR_BGR2RGB).astype(np.float32) / 255
        out, _ = ft.tone(rgb, fixed)
        out = cv2.cvtColor((out * 255 + 0.5).astype(np.uint8), cv2.COLOR_RGB2BGR)
        tiles.append(ft.side_by_side(fr, out, args.height, f'SDR sem ajuste t={t:.1f}', 'com a cor do job'))
    gap = np.full((tiles[0].shape[0], 24, 3), 60, np.uint8)
    sheet = tiles[0]
    for t in tiles[1:]:
        sheet = np.hstack([sheet, gap, t]) if info['height'] >= info['width'] else np.vstack([sheet, np.full((24, sheet.shape[1], 3), 60, np.uint8), t])
    ft.imwrite(args.out, sheet, 88)
    print(json.dumps({'out': args.out, 'grade_resolvido': fixed}))


def cmd_compare(args):
    ia, ib = probe(args.orig), probe(args.final)
    tiles = []
    for t in parse_times(args.times, min(ia['duration'], ib['duration'])):
        a = grab(args.orig, time=t + args.offset, info=ia)
        b = grab(args.final, time=t, info=ib)
        tiles.append(ft.side_by_side(a, b, args.height, f'ORIGINAL t={t + args.offset:.1f}', f'TRATADO t={t:.1f}'))
    vertical = ia['height'] >= ia['width']
    sheet = tiles[0]
    for t in tiles[1:]:
        if vertical:
            sheet = np.hstack([sheet, np.full((sheet.shape[0], 24, 3), 60, np.uint8), t])
        else:
            sheet = np.vstack([sheet, np.full((24, sheet.shape[1], 3), 60, np.uint8), t])
    ft.imwrite(args.out, sheet, 88)
    print('ok', args.out)


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('probe'); s.add_argument('video'); s.set_defaults(fn=cmd_probe)
    s = sub.add_parser('sheet'); s.add_argument('video'); s.add_argument('out'); s.add_argument('--fps', type=float, default=2); s.add_argument('--height', type=int, default=640); s.add_argument('--cols', type=int, default=6); s.set_defaults(fn=cmd_sheet)
    s = sub.add_parser('frame'); s.add_argument('video'); s.add_argument('out'); s.add_argument('--time', type=float); s.add_argument('--index', type=int); s.set_defaults(fn=cmd_frame)
    s = sub.add_parser('jitter'); s.add_argument('video'); s.set_defaults(fn=cmd_jitter)
    s = sub.add_parser('preview'); s.add_argument('job'); s.add_argument('out'); s.add_argument('--times'); s.add_argument('--height', type=int, default=1100); s.set_defaults(fn=cmd_preview)
    s = sub.add_parser('render'); s.add_argument('job'); s.add_argument('--stage', default='final', choices=['inter', 'final']); s.add_argument('--reuse-inter', action='store_true'); s.set_defaults(fn=cmd_render)
    s = sub.add_parser('patchpreview'); s.add_argument('job'); s.add_argument('out'); s.set_defaults(fn=cmd_patchpreview)
    s = sub.add_parser('compare'); s.add_argument('orig'); s.add_argument('final'); s.add_argument('out'); s.add_argument('--times'); s.add_argument('--height', type=int, default=1100); s.add_argument('--offset', type=float, default=0.0); s.set_defaults(fn=cmd_compare)
    args = ap.parse_args()
    if args.cmd == 'frame' and args.time is None and args.index is None:
        args.time = 0.0
    args.fn(args)


if __name__ == '__main__':
    main()
