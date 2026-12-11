#!/usr/bin/env python3
"""Monta a pasta de entrega e as folhas de conferencia.
uso: entrega.py montar [destino] | folha_fotos | quadros_videos | medir
montar: copia os finais para <destino>/{fotos,antes_depois,videos_4k,videos_1080}.
Regra do corretor: o destino e a pasta "melhorados" DENTRO da pasta dos originais do imovel,
ex.: D:\\videos\\originais\\ataides\\melhorados (nunca uma arvore "melhorados" separada).
Sem destino, usa <pasta>/entrega.
"""
import sys, os, json, glob, shutil, subprocess, tempfile
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fototool as ft
B = os.path.dirname(HERE)
def _lista(sub):
    d = os.path.join(B, sub)
    return sorted(n for n in os.listdir(d) if os.path.isdir(os.path.join(d, n))) if os.path.isdir(d) else []
FOTOS = _lista('fotos')    # uma pasta por foto: fotos/<nome>/<nome>_tratada.jpg
VIDEOS = _lista('videos')  # uma pasta por video: videos/<nome>/<nome>_tratado.mp4

def label(img, txt, scale=1.1):
    out = img.copy()
    cv2.rectangle(out, (0,0), (int(22*len(txt)*scale)+20, int(48*scale)), (0,0,0), -1)
    cv2.putText(out, txt, (10, int(34*scale)), cv2.FONT_HERSHEY_SIMPLEX, scale, (255,255,255), 2, cv2.LINE_AA)
    return out

def fit(img, h):
    s = h/img.shape[0]
    return cv2.resize(img, (int(round(img.shape[1]*s)), h), interpolation=cv2.INTER_AREA)

def folha_fotos(out=None, h=900, which='tratada'):
    rows = []
    row = []
    for n in FOTOS:
        p = f'{B}/fotos/{n}/{n}_tratada.jpg' if which == 'tratada' else f'{B}/originais/fotos/{n}.jpg'
        if not os.path.exists(p):
            print('FALTA', p); continue
        im = fit(cv2.imread(p), h)
        row.append(label(im, n[-4:]))
        if len(row) == 5:
            rows.append(np.hstack(row)); row = []
    if row:
        w = rows[0].shape[1] if rows else sum(r.shape[1] for r in row)
        r = np.hstack(row)
        if r.shape[1] < w:
            r = np.hstack([r, np.zeros((h, w-r.shape[1], 3), np.uint8)])
        rows.append(r)
    sheet = np.vstack(rows)
    out = out or f'{B}/entrega/_conferencia_fotos_{which}.jpg'
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cv2.imwrite(out, sheet, [cv2.IMWRITE_JPEG_QUALITY, 90])
    print(out, sheet.shape)

def medir():
    """Brilho/branco de cada foto final: media, p50, p95 de luminancia; cor media das areas claras e neutras."""
    for n in FOTOS:
        p = f'{B}/fotos/{n}/{n}_tratada.jpg'
        if not os.path.exists(p):
            print(n, 'FALTA'); continue
        im = cv2.imread(p).astype(np.float32)
        b, g, r = im[...,0], im[...,1], im[...,2]
        y = 0.2126*r + 0.7152*g + 0.0722*b
        mx = im.max(2); mn = im.min(2)
        sat = (mx-mn)/np.maximum(mx,1)
        bright = (y > np.percentile(y, 70)) & (sat < 0.12)
        cr, cg, cb = r[bright].mean(), g[bright].mean(), b[bright].mean()
        clip = (mx >= 254).mean()*100
        print(f'{n}: Ymed={y.mean():6.1f} p50={np.percentile(y,50):6.1f} p95={np.percentile(y,95):6.1f} '
              f'claros RGB=({cr:5.1f},{cg:5.1f},{cb:5.1f}) R-B={cr-cb:+5.1f} G-(R+B)/2={cg-(cr+cb)/2:+5.1f} estourado={clip:4.2f}% tam={im.shape[1]}x{im.shape[0]}')

def ffprobe(p):
    r = subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries',
        'stream=width,height,codec_name,pix_fmt,color_transfer,color_primaries,avg_frame_rate,nb_frames:format=duration,size',
        '-of','json',p], capture_output=True, text=True)
    return json.loads(r.stdout)

def quadros_videos(h=900):
    os.makedirs(f'{B}/entrega', exist_ok=True)
    for n in VIDEOS:
        fin = f'{B}/videos/{n}/{n}_tratado.mp4'
        src = f'{B}/originais/videos/{n}.mov'
        if not os.path.exists(fin):
            print('FALTA', fin); continue
        info = ffprobe(fin)
        dur = float(info['format']['duration'])
        st = info['streams'][0]
        print(n, st['width'], st['height'], st['codec_name'], st['pix_fmt'], st.get('color_transfer'), f'{dur:.2f}s', f"{int(info['format']['size'])/1e6:.1f}MB")
        tiles = []
        for k in range(6):
            t = dur*(k+0.5)/6
            tmp = os.path.join(tempfile.gettempdir(), f'_q_{n}_{k}.png')
            subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t:.3f}','-i',fin,'-frames:v','1',tmp])
            im = cv2.imread(tmp)
            if im is None: continue
            os.remove(tmp)
            tiles.append(label(fit(im, h), f'{n[-4:]} {t:.1f}s'))
        if tiles:
            sheet = np.hstack(tiles)
            out = f'{B}/entrega/_conferencia_video_{n}.jpg'
            cv2.imwrite(out, sheet, [cv2.IMWRITE_JPEG_QUALITY, 88])
            print(' ', out, sheet.shape)

def montar(destino=None):
    e = destino or f'{B}/entrega'
    print('destino:', e)
    os.makedirs(e+'/fotos', exist_ok=True); os.makedirs(e+'/videos_4k', exist_ok=True)
    os.makedirs(e+'/videos_1080', exist_ok=True); os.makedirs(e+'/antes_depois', exist_ok=True)
    for n in FOTOS:
        for suf, dst in (('_tratada.jpg','fotos'), ('_tratada_antes_depois.jpg','antes_depois')):
            p = f'{B}/fotos/{n}/{n}{suf}'
            if os.path.exists(p): shutil.copy2(p, f'{e}/{dst}/{n}{suf}')
            else: print('FALTA', p)
    for n in VIDEOS:
        for suf, dst in (('_tratado.mp4','videos_4k'), ('_tratado_1080.mp4','videos_1080')):
            p = f'{B}/videos/{n}/{n}{suf}'
            if os.path.exists(p):
                shutil.copy2(p, f'{e}/{dst}/{n}{suf}')
                mb = os.path.getsize(p)/1e6
                print(f'{n}{suf}: {mb:.1f} MB' + ('  !!! ACIMA DE 30 MB' if mb >= 30 else ''))
            else: print('FALTA', p)

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'medir'
    if cmd == 'folha_fotos': folha_fotos(which=sys.argv[2] if len(sys.argv) > 2 else 'tratada')
    elif cmd == 'medir': medir()
    elif cmd == 'quadros_videos': quadros_videos()
    elif cmd == 'montar': montar(sys.argv[2] if len(sys.argv) > 2 else None)
