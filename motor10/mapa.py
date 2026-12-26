#!/usr/bin/env python3
"""mapa.py — O MAPA DO MUNDO (o que se conhece de estrada), em SVG.

  python3 mapa.py                  escreve mundo/MAPA.svg (ou a pasta do MOTOR10_MUNDO) e diz o caminho

O mapa mostra só o que é público: os povoados (pelo tamanho), as estradas (os blocos de viagem e o perigo), os ermos (o perigo e o
habitat) e as masmorras (o nome e o ermo ou o povoado vizinho). Nada do SÓ O MESTRE: nem frente, nem dragão, nem o que há dentro de uma
masmorra, nem onde está peça nenhuma. O personagem aparece onde está (a estrela), e os lugares e estradas por onde ele já andou
vêm marcados. Passe o cursor (ou o dedo) num lugar: o detalhe dele.
As cores (o skill de dataviz): o perigo é uma rampa de uma cor só, do claro ao escuro (validada, clara e escura); o habitat e o tipo
vão escritos, nunca só na cor; a estrada de perigo 3 é tracejada."""
import math, os, sys
import estado
import ganchos as G      # (variedade)

RAMPA = {1: '#84b9f3', 2: '#338ced', 3: '#1757ac'}            # o perigo, claro (validada com --ordinal nos dois modos)
RAMPA_ESC = {1: '#1757ac', 2: '#338ced', 3: '#84b9f3'}        # no escuro, o pouco perigo recua para a superfície
TAM = dict(capital=11, cidade=8.5, vila=7, aldeia=5.5, posto=5)
TIPO_DIZ = dict(capital='a capital', cidade='cidade', vila='vila', aldeia='aldeia', posto='posto')
HAB_DIZ = dict(floresta='floresta', serra='serra', brejo='brejo', campo='campo', caverna='caverna')
POVOADOS = ('capital', 'cidade', 'vila', 'aldeia', 'posto')


def _esc(t): return str(t).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


def _larg(txt, fs, it=False, bold=False):
    """a largura estimada do texto (Georgia): o bastante para o rótulo não bater no vizinho"""
    return len(str(txt)) * fs * (0.50 if it else 0.55) * (1.07 if bold else 1.0)


def _sobre(a, b):
    w = min(a[2], b[2]) - max(a[0], b[0]); h = min(a[3], b[3]) - max(a[1], b[1])
    return w * h if w > 0 and h > 0 else 0.0


def _dseg(q, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]; l2 = dx * dx + dy * dy
    t = 0.0 if l2 == 0 else max(0.0, min(1.0, ((q[0] - a[0]) * dx + (q[1] - a[1]) * dy) / l2))
    return math.hypot(q[0] - a[0] - t * dx, q[1] - a[1] - t * dy)


class _Rotulos:
    """o posicionador guloso: cada rótulo tenta as posições em volta do ponto, na ordem, e fica na que menos bate no que já está posto"""
    def __init__(self, lim): self.obst = []; self.lim = lim
    def poe(self, box, peso=1.0): self.obst.append((box, peso))
    def custo(self, box, folga=3):
        box = (box[0] - folga, box[1] - folga, box[2] + folga, box[3] + folga)      # o halo e o respiro entre dois rótulos
        x0, y0, x1, y1 = self.lim
        fora = max(0, x0 - box[0]) + max(0, box[2] - x1) + max(0, y0 - box[1]) + max(0, box[3] - y1)
        return fora * 1000 + sum(_sobre(box, b) * p for b, p in self.obst)
    def escolhe(self, cands, extra=None):
        i = min(range(len(cands)), key=lambda i: self.custo(cands[i]) + i * 4 + (extra(cands[i]) if extra else 0))
        self.poe(cands[i], 1.5); return i


def gera(E):
    import mercado, oficio
    L = G.passa('mapa.lugares', E['lugares'], E); eu = estado.eu(E); p = E['gente'][eu] if eu else {}      # (variedade)
    aqui = estado.onde(E, eu) if eu else None
    andou = set(((p.get('marca') or {}).get('andou') or []))
    conhece = {aqui} | {x for k in andou if k in L for x in L[k].get('ponta') or []}
    pos = {k: (l['x'], l['y']) for k, l in L.items() if l.get('tipo') in POVOADOS + ('ermo',) and l.get('x') is not None}
    estradas = []
    for k, l in sorted(L.items()):
        if l.get('tipo') != 'estrada': continue
        pts = [l['ponta'][0]] + ([l['passa']] if l.get('passa') in pos else []) + [l['ponta'][1]]
        if all(q in pos for q in pts): estradas.append((k, l, pts))
    segs = [(pos[a], pos[b]) for _, _, pts in estradas for a, b in zip(pts, pts[1:])]
    # as masmorras não têm coordenada: ficam junto do vizinho (o ermo ou o povoado), no lado que está livre de lugar e de estrada,
    # de preferência para fora do mapa
    em_volta = {}
    for k, l in sorted(L.items()):
        if l.get('tipo') == 'masmorra' and l.get('vizinhos') and l['vizinhos'][0] in pos: em_volta.setdefault(l['vizinhos'][0], []).append(k)
    for anc, ks in sorted(em_volta.items()):
        ax, ay = pos[anc]; base = math.atan2(ay, ax) if (ax or ay) else 0.0
        for k in ks:
            melhor = None
            for j in range(24):
                a = base + j * math.pi / 12; dev = min(j, 24 - j) * math.pi / 12
                q = (ax + 1.5 * math.cos(a), ay + 1.5 * math.sin(a))
                dp = min((math.hypot(q[0] - x, q[1] - y) for kk, (x, y) in pos.items() if kk != anc), default=9.0)
                dr = min((_dseg(q, a_, b_) for a_, b_ in segs), default=9.0)
                nota = min(dp, 1.4 * dr, 1.6) - 0.12 * dev
                if melhor is None or nota > melhor[0]: melhor = (nota, q)
            pos[k] = melhor[1]
    xs = [x for x, _ in pos.values()]; ys = [y for _, y in pos.values()]
    W, H, ML, MT, LEG = 1640, 1320, 60, 110, 300
    sx = (W - ML * 2 - LEG) / (max(xs) - min(xs) + 2); sy = (H - MT - 60) / (max(ys) - min(ys) + 2); s = min(sx, sy)
    x0, y1 = min(xs) - 1, max(ys) + 1
    def P(k): x, y = pos[k]; return ML + (x - x0) * s, MT + (y1 - y) * s
    R_ERMO = 0.62 * s
    out = []
    A = out.append
    A(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Georgia, \'Times New Roman\', serif" class="viz-root">')
    A('<style>.viz-root{--surface-1:#ffffff;--plane:#f9f9f9;--text-primary:#191919;--text-secondary:#666666;--rule:#d9d9d9;'
      + ''.join(f'--p{n}:{c};' for n, c in RAMPA.items()) + '}'
      '@media (prefers-color-scheme: dark){.viz-root{--surface-1:#191919;--plane:#0b0b0b;--text-primary:#efefef;--text-secondary:#9c9c9c;--rule:#383838;'
      + ''.join(f'--p{n}:{c};' for n, c in RAMPA_ESC.items()) + '}}'
      '.halo{paint-order:stroke;stroke:var(--surface-1);stroke-width:4px;stroke-linejoin:round}'
      '.t1{fill:var(--text-primary)}.t2{fill:var(--text-secondary)}</style>')
    A(f'<rect width="{W}" height="{H}" fill="var(--surface-1)"/>')
    ano = (E['mundo'].get('meta') or {}).get('ano0'); nome = (E['mundo'].get('meta') or {}).get('nome', 'o mundo')
    A(f'<text x="{ML}" y="44" font-size="30" class="t1" font-weight="bold">{_esc(nome)}</text>')
    A(f'<text x="{ML}" y="72" font-size="15" class="t2">o reino no ano {ano} · {_esc(estado.quando(E))} · o mapa do que se conhece de estrada</text>')
    rot = _Rotulos((12, MT - 24, W - LEG - 24, H - 12))
    # os ermos: o círculo pelo perigo
    for k, l in L.items():
        if l.get('tipo') == 'ermo' and k in pos:
            x, y = P(k); pg = min(3, max(1, l.get('perigo') or 1))
            A(f'<g><title>{_esc(l["nome"])} · ermo de {HAB_DIZ.get(l.get("habitat"), l.get("habitat"))} · perigo {pg}</title>'
              f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{R_ERMO:.1f}" fill="var(--p{pg})" fill-opacity="0.22" stroke="var(--p{pg})" stroke-width="2"/></g>')
    # as estradas (e o caminho delas vira obstáculo leve para os rótulos)
    numeros = []
    for k, l, pts in estradas:
        c = [P(q) for q in pts]; pg = min(3, max(1, l.get('perigo') or 1)); anda = k in andou
        d = 'M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in c)
        A(f'<g><title>{_esc(l["nome"])} · {l.get("longe")} blocos (4 horas cada) · perigo {pg}' + (' · você já andou nela' if anda else '') + '</title>'
          f'<path d="{d}" fill="none" stroke="var(--rule)" stroke-width="{9 if anda else 6}" stroke-linecap="round" stroke-linejoin="round" opacity="0.001"/>'
          f'<path d="{d}" fill="none" stroke="var(--p{pg})" stroke-width="{3.5 if anda else 2}" stroke-linecap="round" stroke-linejoin="round"' + (' stroke-dasharray="7 5"' if pg >= 3 else '') + '/></g>')
        for (ax_, ay_), (bx_, by_) in zip(c, c[1:]):
            n = max(1, int(math.hypot(bx_ - ax_, by_ - ay_) / 8))
            for i in range(n + 1):
                qx, qy = ax_ + (bx_ - ax_) * i / n, ay_ + (by_ - ay_) * i / n
                rot.poe((qx - 2, qy - 2, qx + 2, qy + 2), 0.35)
        # o número de blocos no meio do caminho
        if len(c) == 3: mx, my = c[1][0] * 0.5 + (c[0][0] + c[2][0]) * 0.25, c[1][1] * 0.5 + (c[0][1] + c[2][1]) * 0.25
        else: mx, my = (c[0][0] + c[1][0]) / 2, (c[0][1] + c[1][1]) / 2
        numeros.append((mx, my, l.get('longe')))
    for mx, my, n in numeros:
        A(f'<text x="{mx:.1f}" y="{my + 4:.1f}" font-size="12" text-anchor="middle" class="t2 halo">{n}</text>')
        rot.poe((mx - 5, my - 6, mx + 5, my + 6), 1.0)
    # as marcas: masmorras e povoados (os rótulos vêm depois, por cima de tudo)
    for k, l in sorted(L.items()):
        if l.get('tipo') != 'masmorra' or k not in pos: continue
        x, y = P(k); viz = L.get((l.get('vizinhos') or [None])[0]) or {}
        A(f'<g><title>{_esc(l["nome"])} · masmorra, junto {_esc(viz.get("em", "de " + viz.get("nome", "?")))}</title>'
          f'<path d="M {x:.1f} {y - 7:.1f} L {x + 7:.1f} {y:.1f} L {x:.1f} {y + 7:.1f} L {x - 7:.1f} {y:.1f} Z" fill="var(--text-primary)" stroke="var(--surface-1)" stroke-width="2"/></g>')
        rot.poe((x - 8, y - 8, x + 8, y + 8), 3.0)
    povs = [(k, l) for k, l in sorted(L.items(), key=lambda kv: (-TAM.get(kv[1].get('tipo'), 0), kv[0])) if l.get('tipo') in POVOADOS and k in pos]
    for k, l in povs:
        x, y = P(k); r = TAM[l['tipo']]; ja = k in conhece
        try: povo = mercado.povo(E, k); forja = oficio.banca(E, k, 'forja')
        except Exception: povo, forja = None, None
        dica = f"{l['nome']} · {TIPO_DIZ[l['tipo']]}" + (f" · {povo:,} de povo".replace(',', '.') if povo else '') + (f" · forja de +{forja}" if forja else ' · sem forja') + (' · você já esteve aqui' if ja else '') + (' · você está aqui' if k == aqui else '')
        A(f'<g><title>{_esc(dica)}</title><circle cx="{x:.1f}" cy="{y:.1f}" r="{r + 8}" fill="var(--surface-1)" opacity="0.001"/>'
          + (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r + 4}" fill="none" stroke="var(--text-primary)" stroke-width="2"/>' if l['tipo'] == 'capital' else '')
          + f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="var(--text-primary)" stroke="var(--surface-1)" stroke-width="2"/></g>')
        rr = r + (4 if l['tipo'] == 'capital' else 0) + 2
        rot.poe((x - rr, y - rr, x + rr, y + rr), 3.0)
    # o personagem
    if aqui in pos:
        x, y = P(aqui); n = p.get('nome', 'você')
        pts = ' '.join(f'{x + (13 if i % 2 == 0 else 5.5) * math.cos(math.pi / 2 + i * math.pi / 5):.1f},{y - 30 - (13 if i % 2 == 0 else 5.5) * math.sin(math.pi / 2 + i * math.pi / 5):.1f}' for i in range(10))
        A(f'<g><title>{_esc(n)} está aqui</title><polygon points="{pts}" fill="var(--p2)" stroke="var(--surface-1)" stroke-width="2"/></g>')
        rot.poe((x - 14, y - 44, x + 14, y - 16), 3.0)
        w = _larg(n, 14, bold=True); rot.poe((x - w / 2, y - 62, x + w / 2, y - 46), 3.0)
        A(f'<text x="{x:.1f}" y="{y - 49:.1f}" font-size="14" font-weight="bold" text-anchor="middle" class="t1 halo">{_esc(n)}</text>')
    # o norte
    nx, ny = W - LEG - 40, MT + 10
    rot.poe((nx - 12, ny - 22, nx + 12, ny + 28), 3.0)
    A(f'<path d="M {nx} {ny} L {nx + 9} {ny + 26} L {nx} {ny + 20} L {nx - 9} {ny + 26} Z" fill="var(--text-primary)"/><text x="{nx}" y="{ny - 6}" font-size="14" text-anchor="middle" class="t1">N</text>')
    # os rótulos: primeiro os povoados (do maior ao menor), depois os ermos, por fim as masmorras.
    # Um rótulo não fica mais perto do ponto de outro lugar do que do seu (senão o olho erra de dono).
    def _dbox(px, py, b): return math.hypot(max(b[0] - px, 0, px - b[2]), max(b[1] - py, 0, py - b[3]))
    pontos = [(k, *P(k)) for k, l in L.items() if k in pos and (l.get('tipo') in POVOADOS or l.get('tipo') == 'masmorra')]
    def _dono(k):
        x, y = P(k)
        return lambda b: 400 if any(_dbox(px, py, b) < _dbox(x, y, b) + 4 for kk, px, py in pontos if kk != k) else 0
    for k, l in povs:
        x, y = P(k); r = TAM[l['tipo']] + (4 if l['tipo'] == 'capital' else 0); ja = k in conhece
        fs = 16 if l['tipo'] in ('capital', 'cidade') else 14
        txt = l['nome'] + (' ✓' if ja else ''); w = _larg(txt, fs, bold=ja); h = fs
        cands = []; ancs = []
        for ext in (0, 14):
            d = r + 5 + ext; u = r * 0.3
            cands += [(x + d, y - u - h - 1, x + d + w, y - u - 1), (x + d, y - h / 2, x + d + w, y + h / 2), (x + d, y + u + 1, x + d + w, y + u + 1 + h),
                      (x - d - w, y - u - h - 1, x - d, y - u - 1), (x - d - w, y - h / 2, x - d, y + h / 2), (x - d - w, y + u + 1, x - d, y + u + 1 + h),
                      (x - w / 2, y - d - h, x + w / 2, y - d), (x - w / 2, y + d, x + w / 2, y + d + h)]
            ancs += ['start'] * 3 + ['end'] * 3 + ['middle'] * 2
        i = rot.escolhe(cands, _dono(k)); b = cands[i]; an = ancs[i]
        tx = b[0] if an == 'start' else b[2] if an == 'end' else (b[0] + b[2]) / 2
        A(f'<text x="{tx:.1f}" y="{b[1] + fs * 0.8:.1f}" font-size="{fs}" text-anchor="{an}" class="t1 halo"' + (' font-weight="bold"' if ja else '') + f'>{_esc(txt)}</text>')
    for k, l in sorted(L.items()):
        if l.get('tipo') != 'ermo' or k not in pos: continue
        x, y = P(k); R = R_ERMO
        l2 = f'{HAB_DIZ.get(l.get("habitat"), "")} · perigo {l.get("perigo")}'
        w = max(_larg(l['nome'], 13, it=True), _larg(l2, 11)); h = 27
        q = R * 0.72
        cands = [(x - w / 2, y - h / 2, x + w / 2, y + h / 2), (x - w / 2, y + R + 3, x + w / 2, y + R + 3 + h),
                         (x - w / 2, y - R - 3 - h, x + w / 2, y - R - 3), (x + R + 4, y - h / 2, x + R + 4 + w, y + h / 2),
                         (x - R - 4 - w, y - h / 2, x - R - 4, y + h / 2),
                         (x + q, y + q, x + q + w, y + q + h), (x - q - w, y + q, x - q, y + q + h),
                         (x + q, y - q - h, x + q + w, y - q), (x - q - w, y - q - h, x - q, y - q)]
        ancs = ['middle'] * 3 + ['start', 'end', 'start', 'end', 'start', 'end']
        i = rot.escolhe(cands); b = cands[i]; an = ancs[i]
        cx = b[0] if an == 'start' else b[2] if an == 'end' else (b[0] + b[2]) / 2
        A(f'<text x="{cx:.1f}" y="{b[1] + 10.4:.1f}" font-size="13" font-style="italic" text-anchor="{an}" class="t2 halo">{_esc(l["nome"])}</text>'
          f'<text x="{cx:.1f}" y="{b[1] + 24.8:.1f}" font-size="11" text-anchor="{an}" class="t2 halo">{_esc(l2)}</text>')
    for k, l in sorted(L.items()):
        if l.get('tipo') != 'masmorra' or k not in pos: continue
        x, y = P(k); w = _larg(l['nome'], 12, it=True); h = 12
        cands = [(x - w / 2, y + 10, x + w / 2, y + 10 + h), (x - w / 2, y - 10 - h, x + w / 2, y - 10),
                 (x + 11, y - h / 2, x + 11 + w, y + h / 2), (x - 11 - w, y - h / 2, x - 11, y + h / 2),
                 (x + 9, y + 8, x + 9 + w, y + 8 + h), (x - 9 - w, y + 8, x - 9, y + 8 + h),
                 (x + 9, y - 8 - h, x + 9 + w, y - 8), (x - 9 - w, y - 8 - h, x - 9, y - 8)]
        ancs = ['middle', 'middle', 'start', 'end', 'start', 'end', 'start', 'end']
        i = rot.escolhe(cands, _dono(k)); b = cands[i]; an = ancs[i]
        tx = b[0] if an == 'start' else b[2] if an == 'end' else (b[0] + b[2]) / 2
        A(f'<text x="{tx:.1f}" y="{b[1] + 9.6:.1f}" font-size="12" font-style="italic" text-anchor="{an}" class="t2 halo">{_esc(l["nome"])}</text>')
    # a legenda
    lx, ly = W - LEG + 10, MT + 6
    A(f'<rect x="{lx - 14}" y="{ly - 22}" width="{LEG - 10}" height="560" rx="8" fill="var(--plane)" stroke="var(--rule)"/>')
    A(f'<text x="{lx}" y="{ly}" font-size="16" font-weight="bold" class="t1">Legenda</text>'); ly += 30
    for t in POVOADOS:
        A(f'<circle cx="{lx + 12}" cy="{ly - 5}" r="{TAM[t]}" fill="var(--text-primary)"/>' + (f'<circle cx="{lx + 12}" cy="{ly - 5}" r="{TAM[t] + 4}" fill="none" stroke="var(--text-primary)" stroke-width="2"/>' if t == 'capital' else '')
          + f'<text x="{lx + 34}" y="{ly}" font-size="13" class="t1">{TIPO_DIZ[t]}</text>'); ly += 28
    A(f'<text x="{lx}" y="{ly}" font-size="13" class="t1" font-weight="bold">Nome ✓</text><text x="{lx + 70}" y="{ly}" font-size="13" class="t2">você já esteve lá</text>'); ly += 26
    A(f'<path d="M {lx + 4} {ly - 14} L {lx + 20} {ly - 14}" stroke="var(--p2)" stroke-width="4"/><text x="{lx + 34}" y="{ly - 10}" font-size="13" class="t2">estrada por onde você andou</text>'); ly += 28
    A(f'<text x="{lx}" y="{ly}" font-size="14" font-weight="bold" class="t1">O perigo</text>'); ly += 22
    for n in (1, 2, 3):
        A(f'<circle cx="{lx + 12}" cy="{ly - 5}" r="9" fill="var(--p{n})" fill-opacity="0.22" stroke="var(--p{n})" stroke-width="2"/>'
          f'<path d="M {lx + 30} {ly - 5} L {lx + 70} {ly - 5}" stroke="var(--p{n})" stroke-width="2.5"' + (' stroke-dasharray="7 5"' if n >= 3 else '') + '/>'
          f'<text x="{lx + 80}" y="{ly}" font-size="13" class="t1">perigo {n}' + (' (tracejada)' if n >= 3 else '') + '</text>'); ly += 26
    A(f'<text x="{lx}" y="{ly + 4}" font-size="12" class="t2">círculo: ermo (o habitat vai escrito)</text>'); ly += 22
    A(f'<text x="{lx}" y="{ly + 4}" font-size="12" class="t2">linha: estrada; o número, os blocos</text>'); ly += 18
    A(f'<text x="{lx}" y="{ly + 4}" font-size="12" class="t2">de viagem (1 bloco = 4 horas)</text>'); ly += 30
    A(f'<path d="M {lx + 12} {ly - 12} L {lx + 19} {ly - 5} L {lx + 12} {ly + 2} L {lx + 5} {ly - 5} Z" fill="var(--text-primary)"/><text x="{lx + 34}" y="{ly}" font-size="13" class="t1">masmorra</text>'); ly += 30
    A(f'<polygon points="{" ".join(f"{lx + 12 + (9 if i % 2 == 0 else 4) * math.cos(math.pi / 2 + i * math.pi / 5):.1f},{ly - 5 - (9 if i % 2 == 0 else 4) * math.sin(math.pi / 2 + i * math.pi / 5):.1f}" for i in range(10))}" fill="var(--p2)"/>'
      f'<text x="{lx + 34}" y="{ly}" font-size="13" class="t1">onde você está</text>'); ly += 34
    A(f'<text x="{lx}" y="{ly}" font-size="12" class="t2">Passe o cursor num lugar ou</text>'); ly += 16
    A(f'<text x="{lx}" y="{ly}" font-size="12" class="t2">numa estrada: o detalhe dele.</text>')
    A('</svg>')
    return '\n'.join(out)


if __name__ == '__main__':
    E = estado.carrega()
    arq = os.path.join(estado.pasta(), 'MAPA.svg')
    open(arq, 'w', encoding='utf-8').write(gera(E))
    print(f'o mapa: {arq}')
