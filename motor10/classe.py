#!/usr/bin/env python3
"""classe.py — MOTOR 10, A PARTE 2, FASE 4: AS CLASSES e A MISSÃO OCULTA (o contrato: projeto/etapa_efeitos/DESENHO.md, seção 8; os números: tabelas_classes.py;
a missão: projeto/etapa_classes/MISSAO_OCULTA.md; as regras: o capítulo 33). (O `classe.py` da raiz é do Ferir: este é o do motor 10.)

A classe NÃO se escolhe num menu: o mundo RECONHECE (no fim de cada ato, quando as chaves fecham) e OFERECE; nada entra sem o "aceito" do jogador.
As três chaves: o NÚMERO (a mão nas mães), o FEITO (o trabalho visto, o exame, a prova, o feito do mundo, o legado, o feito torto) e, na Épica, o SEGREDO (quem ensina, o escrito,
o lugar, ou o pedido de confiança de alguém: a MISSÃO OCULTA). O oculto não vai à mesa: a Secreta, o feito torto, a chave segredo, o prazo da cadeia e a missão selada só aparecem
quando abrem; a MESA mostra a oferta, a pista e o pedido aberto.

Uso (de dentro de motor10/):
  python3 classe.py ver [quem=PID]                 a classe, o degrau e o que falta; as ofertas abertas (o que dá, o que custa, o que deixa); a pista; os pedidos de confiança
  python3 classe.py ficha CHAVE                    a ficha de uma classe que o personagem tem, teve oferecida ou ouviu (o Mestre: mestre=1, qualquer uma)
  python3 classe.py reconhece                      o mundo olha o personagem agora (roda sozinho no fim de cada ato)
  python3 classe.py aceita CHAVE [voto=V]          o "aceito" (a classe de antes sai; na mesma linha as assinaturas ficam como de classe, fora dela viram comuns)
  python3 classe.py recusa CHAVE                   "agora não" (a Comum, a Incomum e a Rara voltam em 28 dias; a Épica numa estação; a Secreta e a Lendária não voltam)
  python3 classe.py prova CHAVE                    a PROVA da Rara (uma vez só; a chance antes; falhou, fecha para sempre): o dado de cem agora, ou a próxima luta de verdade decide
  python3 classe.py exame CHAVE com=PID            o EXAME da Incomum diante de quem tem a mão de Mestre e não o odeia (paga um bloco do salário dele; reprovar não fecha)
  python3 classe.py segredo CHAVE com=PID|escrito  a chave SEGREDO da Épica: quem tem a classe e o estima ensina (10 blocos), ou o escrito achado (30 blocos de estudo)
  python3 classe.py missao [cumpre PID]            os pedidos de confiança abertos · o Mestre dá por cumprido o pedido de PID (o recado, o segredo, a vingança)
  python3 classe.py cadeia obra=IID                a cadeia do Legatário: a obra do mestre reforjada (a Roda sobe um grau, até o Perito)
  (o Mestre) python3 classe.py feito [CHAVE] dureza=N "o que" [noticia=1]   o feito com a classe (o degrau) e, com CHAVE, o feito do mundo, o legado ou o evento dela
  (o Mestre) python3 classe.py visto CONTADOR N    o trabalho visto que o script não conta (guarda, defende, escondido)
  (o Mestre) python3 classe.py presa "NOME"      a presa que ele jura (a Presa Jurada: o dano a mais contra ela)
  (o Mestre) python3 classe.py torto TORTO         o feito torto que o Mestre viu (só os que valem neste mundo: o SÓ O MESTRE os lista)
  (o Mestre) python3 classe.py voto quebra|penitencia "o que"   o voto que o script não vê: quebrado (a classe apaga; 28 dias de penitência) · a penitência feita (acende um degrau abaixo)
  python3 classe.py entrada                        A ENTRADA DA FASE 4 (uma vez por save): a gente viva com classe; o personagem, a oferta do que as chaves dele já fecham
"""
import os, sys, json, re
import estado, talento, tabelas_mundo as M, tabelas_classes as TC, tabelas_habilidades as H

MARCO = 'entrada/4'
CONTA = ('lutas', 'guarda', 'defende', 'escondido')         # os contadores que não saem de um tipo de evento (a luta conta pelo gancho; os outros, o Mestre)


def vale(E):
    """este save vive pela regra das classes? (o marco da entrada da fase 4, ou o mundo que o gera.py fez desde ela)"""
    return ((E.get('mundo') or {}).get('oculto') or {}).get(MARCO) is not None


def _m(p): return p.get('marca') if isinstance(p.get('marca'), dict) else {}
def _dia(E): return E['relogio']['dia']
def _nome(f): return f['nome'][:1].upper() + f['nome'][1:]


# ---------- o catálogo deste mundo (a função pura, calculada uma vez por processo) ----------
_CAT = {}
def catalogo(E):
    cr = (E.get('mundo') or {}).get('cronica') or []; k = (E['relogio']['semente'], len(cr))
    if k not in _CAT: _CAT.clear(); _CAT[k] = TC.catalogo(E['relogio']['semente'], cr)
    return _CAT[k]


def ficha_de(E, k):
    """a ficha da classe k neste mundo (o catálogo; a Secreta de um feito torto que não vale aqui também se calcula, para quem a tem)"""
    c = catalogo(E).get(k)
    if c is None and TC.existe(k): c = TC.gera(E['relogio']['semente'], k, (E.get('mundo') or {}).get('cronica'))
    return c


# ---------- a mão nas mães (o NÚMERO) ----------
def _mao(p, c): return talento.mao_no(p, c) if c in TC.CAMINHOS else 0
def _armas(p): return sorted(((_mao(p, c), c) for c in TC.MAOS), reverse=True)


def numero(p, f):
    """a chave do NÚMERO: alguma das alternativas da ficha fecha? ('arma' é a melhor mão de arma; 'arma2', a segunda, outra)"""
    ar = _armas(p)
    for alt in f['num']:
        ok = True
        for c, v in alt.items():
            if c == 'arma': ok &= ar[0][0] >= v
            elif c == 'arma2': ok &= ar[1][0] >= v
            else: ok &= _mao(p, c) >= v
        if ok: return True
    return False


def _num_diz(f):
    out = []
    for alt in f['num']:
        out.append(' e '.join(f"{'uma mão de arma' if c == 'arma' else 'uma segunda mão de arma' if c == 'arma2' else c} {TC.MAO_DIZ.get(v, v)}" for c, v in alt.items()))
    return ' ou '.join(out)


# ---------- o TRABALHO VISTO (marca.vistos; os eventos do personagem, ato por ato) ----------
def _cauda(E, desde, nasce=None):
    """os eventos depois do id `desde` (o arquivo lido de trás para a frente, e os ainda não gravados). `nasce` (a equipe, o jogador de ofício): de quem não tem o `desde`, os de depois do dia em que nasceu ou herdou a vez"""
    arq = os.path.join(estado.pasta(), 'eventos.jsonl'); out = []; comeca = lambda e: nasce is not None and any(x[:3] == ['pessoa', 'nasce', nasce] or x[:4] == ['pessoa', nasce, 'jogador', 'poe'] for x in e.get('efeitos') or [])
    nv = E.get('_novos') or []; i = next((i for i in range(len(nv) - 1, -1, -1) if comeca(nv[i])), None)
    if i is not None: return nv[i + 1:]
    if os.path.exists(arq):
        with open(arq, 'rb') as fh:
            fh.seek(0, 2); pos = fh.tell(); buf = b''; para = False
            while pos > 0 and not para:
                k = min(1 << 16, pos); pos -= k; fh.seek(pos); buf = fh.read(k) + buf
                linhas = buf.split(b'\n'); buf = linhas[0] if pos > 0 else b''
                for x in reversed(linhas[1:] if pos > 0 else linhas):
                    if not x.strip(): continue
                    e = json.loads(x)
                    if e.get('id', 0) <= desde or comeca(e): para = True; break
                    out.append(e)
    novos = [e for e in E.get('_novos') or [] if e.get('id', 0) > desde]
    ids = {e.get('id') for e in novos}
    return [e for e in reversed(out) if e.get('id') not in ids] + novos


def _ultimo_id(E):
    nv = E.get('_novos') or []
    if nv: return nv[-1].get('id', 0)
    return max([e.get('id', 0) for e in _cauda(E, 10 ** 12)] + [E.get('relogio', {}).get('ev', 0) or 0, _ultimo_arquivo()])


def _ultimo_arquivo():
    arq = os.path.join(estado.pasta(), 'eventos.jsonl')
    if not os.path.exists(arq): return 0
    with open(arq, 'rb') as fh:
        fh.seek(0, 2); pos = fh.tell(); buf = b''
        while pos > 0:
            k = min(4096, pos); pos -= k; fh.seek(pos); buf = fh.read(k) + buf
            ls = [x for x in buf.split(b'\n') if x.strip()]
            if len(ls) >= 2 or pos == 0: return json.loads(ls[-1]).get('id', 0) if ls else 0
    return 0


def conta_atos(evs, pid):
    """os atos do personagem por tipo de evento (uma sequência de eventos do mesmo tipo com ele é UM ato). A obra, a leva, a gravação e a saída ao ermo contam ao fechar, uma vez cada, durma ele no meio ou não (a obra
    largada não conta); o tratamento, o que ele dá, e não o que recebe"""
    out = {}; ult = None
    for e in evs:
        if pid not in (e.get('quem') or []): continue
        tp = e.get('tipo')
        if tp in ('virada', 'classe', 'medida', 'semana', 'noticia'): continue
        if tp in TC.VISTOS_FECHA:                           # (a equipe, o jogador de ofício) contava a sequência: a leva com um sono no meio valia duas, e duas seguidas, uma; a caçada com luta, três
            ef = e.get('efeitos') or []; fez = dict(obra=any(x[0] == 'obra' and x[-1] == 'fecha' for x in ef) and ' larga a obra' not in str(e.get('texto')), saida=['pessoa', pid, 'marca.caca', 'poe', None] in ef, dele=e['quem'][0] == pid)
            if fez[TC.VISTOS_FECHA[tp]]: k = TC.VISTOS_EVENTO[tp]; out[k] = out.get(k, 0) + 1
            ult = tp; continue
        if tp != ult and tp in TC.VISTOS_EVENTO: k = TC.VISTOS_EVENTO[tp]; out[k] = out.get(k, 0) + 1
        ult = tp
    return out


def vistos(E, pid):
    """o trabalho visto do personagem agora: o guardado (marca.vistos) e os atos depois do último evento lido. Devolve ({contador: n}, o último id)"""
    p = E['gente'][pid]; mk = _m(p); v = dict(mk.get('vistos') or {}); desde = mk.get('vistos_ev') or 0
    evs = _cauda(E, desde) if desde else _cauda(E, 0, pid) if p.get('jogador') else []      # (a equipe, o jogador de ofício) só quem já vivia na entrada das classes tinha o `desde`: a quem nasceu depois, nada do que fazia se contava ("2 levas (0)", para sempre)
    for k, n in conta_atos(evs, pid).items(): v[k] = v.get(k, 0) + n
    ult = max([desde] + [e.get('id', 0) for e in evs])
    return v, ult


def _visto_n(p, v, cont):
    if cont.startswith('bancada:'):
        c = cont.split(':', 1)[1]; tr = p.get('treino') or {}
        return max([tr.get(x, 0) for x in TC.TT.MAOS[c]] + [0]) if c in TC.MAOS else tr.get(c, 0)
    return v.get(cont, 0)


# ---------- AS CHAVES ----------
def _oferta(p, k): return dict(((_m(p).get('ofertas') or {}).get(k)) or {})
def _segredos(p): return list(_m(p).get('segredos') or [])


def tem_segredo(p, k, f):
    s = _segredos(p)
    return k in s or any(x == f'caminho:{c}' for x in s for c in f['maes'])


def chaves(E, pid, k, f=None, v=None):
    """as três chaves da classe k para pid: (fecha tudo?, [o que falta, em palavras do mundo])"""
    p = E['gente'][pid]; f = f or ficha_de(E, k); falta = []
    if v is None: v = vistos(E, pid)[0]
    if not numero(p, f): falta.append(f"a mão: {_num_diz(f)}")
    tp = f['feito'][0]; of = _oferta(p, k); mk = _m(p)
    if tp == 'visto':
        if not any(_visto_n(p, v, c) >= n for c, n in f['feito'][1]):
            falta.append('o trabalho visto: ' + ' ou '.join(f"{n} {TC.VISTO_DIZ.get(c, 'blocos de bancada' if c.startswith('bancada:') else c)} ({_visto_n(p, v, c)})" for c, n in f['feito'][1]))
    elif tp == 'exame' and not of.get('exame'): falta.append('o exame: ' + TC.EXAMES[f['feito'][1]]['diz'])
    elif tp == 'prova' and of.get('prova') != 'passou': falta.append('a prova: ' + TC.PROVAS[f['feito'][1]]['diz'] + (' (declarada: a próxima luta decide)' if of.get('prova') == 'declarada' else ''))
    elif tp in ('mundo', 'legado', 'evento') and k not in (mk.get('feitos_classe') or []): falta.append({'mundo': f"o feito do mundo: {f['feito'][1] if len(f['feito']) > 1 else ''}", 'legado': 'o legado', 'evento': 'o evento do Mestre'}[tp])
    elif tp == 'torto' and f['feito'][1] not in (mk.get('tortos') or []): falta.append('?')
    elif tp == 'medida' and not of.get('medida'): falta.append('o primeiro da medida por uma estação')
    if f['rar'] == 'Épica' and not f.get('secreta') and not tem_segredo(p, k, f): falta.append('o segredo (quem ensina, o escrito, ou o pedido de quem confia em você)')
    return not falta, falta


def pode_ter(E, pid, k, f):
    """a classe k pode ser oferecida a pid agora? (não é a dele, não fechou, a Única e a Lendária sem dono vivo, a oferta recusada no prazo)"""
    p = E['gente'][pid]
    for c in ('classe', 'classe2'):
        if isinstance(p.get(c), dict) and p[c]['chave'] == k: return False
    if k in (p.get('classes_fechadas') or []): return False
    if f['rar'] in ('Única', 'Lendária') and estado._dono_de(E, k, menos=pid): return False
    if f['rar'] in ('Mítica', 'Primordial') and k not in (_m(p).get('feitos_classe') or []): return False
    of = _oferta(p, k)
    if of.get('pronta'): return False
    if of.get('volta') and of['volta'] > _dia(E): return False
    c1 = p.get('classe') if isinstance(p.get('classe'), dict) else None
    if c1 and TC.nivel(k) <= TC.nivel(c1['chave']) and not _segunda_pode(p, k) and not f.get('secreta'): return False      # (a escada) o mundo oferece só subir (a Secreta, sempre)
    return True


def _segunda_pode(p, k):
    c1 = p.get('classe') if isinstance(p.get('classe'), dict) else None
    return bool(c1) and not isinstance(p.get('classe2'), dict) and c1.get('degrau', 0) >= 2 and TC.nivel(c1['chave']) >= TC.SEGUNDA_DESDE and TC.nivel(k) >= TC.SEGUNDA_DESDE


def candidatas(E, pid, v=None):
    """as classes cujas três chaves fecham agora para pid (e que o mundo pode oferecer): [chave]"""
    p = E['gente'][pid]; out = []
    if v is None: v = vistos(E, pid)[0]
    for k, f in catalogo(E).items():
        if not numero(p, f) and not (f['feito'][0] == 'torto' and f['feito'][1] in (_m(p).get('tortos') or [])): continue
        if f['rar'] == 'Única' and not _oferta(p, k).get('medida'): continue
        if f.get('secreta') and f['feito'][1] not in (_m(p).get('tortos') or []): continue
        if f.get('secreta') and f.get('gerada') == 'secreta' and k != f"S:{f['torto']}:{_caminho_forte(p)}": continue
        if not pode_ter(E, pid, k, f): continue
        if chaves(E, pid, k, f, v)[0]: out.append(k)
    return out


def _caminho_forte(p):
    return max(TC.CAMINHOS, key=lambda c: (_mao(p, c), -TC.CAMINHOS.index(c)))


# ---------- O RECONHECER (no fim de cada ato) ----------
def reconhece(E, pid=None, grava_vistos=False):
    """o mundo olha o personagem: o trabalho visto, as chaves, as ofertas novas (marca.ofertas), o degrau que fechou, os pedidos de confiança que abrem.
    Um evento "classe" só se algo mudou (e os vistos só se gravam junto, ou na virada). Devolve as frases (o que a mesa diz)."""
    pid = pid or estado.eu(E)
    if not pid or not vale(E): return []
    p = E['gente'][pid]
    if p.get('estado') != 'vivo' or estado.luta_aberta(E): return []
    v, ult = vistos(E, pid); ef = []; L = []
    ofs = dict(_m(p).get('ofertas') or {}); novas = []
    cs = candidatas(E, pid, v); abertas = [k for k, o in ofs.items() if o.get('pronta')]
    sec = [k for k in cs if (ficha_de(E, k) or {}).get('secreta')]            # o feito torto oferece sempre ("algo mudou em você")
    cs = [k for k in cs if k not in sec]
    cs = (sorted(cs, key=lambda k: (-TC.nivel(k), -max([_mao(p, c) for c in ficha_de(E, k)['maes'] if c in TC.CAMINHOS] + [_armas(p)[0][0] if 'arma' in ficha_de(E, k)['maes'] else 0]), k))[:1]
          if not abertas else [])                       # UMA OFERTA POR VEZ: a mais alta, no caminho da mão mais forte (as outras esperam a resposta)
    for k in sec + cs:
        f = ficha_de(E, k); o = dict(ofs.get(k) or {}); o.update(dia=_dia(E), pronta=True, segunda=bool(_segunda_pode(p, k))); ofs[k] = o; novas.append(k)
        L.append(('ALGO MUDOU EM VOCÊ. ' if f.get('secreta') else 'O MUNDO RECONHECE. ') + f"{_nome(f)} ({'Secreta' if f.get('secreta') else f['rar']}): `classe.py ver` diz o que dá, o que custa e o que deixa")
    if novas: ef.append(['pessoa', pid, 'marca.ofertas', 'poe', ofs])
    ef += _degrau_ef(E, pid, L)
    ef += _missoes_abrem(E, pid, L)
    if ef or (grava_vistos and (v != (_m(p).get('vistos') or {}) or ult != (_m(p).get('vistos_ev') or 0))):
        ef = [['pessoa', pid, 'marca.vistos', 'poe', v], ['pessoa', pid, 'marca.vistos_ev', 'poe', ult]] + ef
        estado.aplica(E, 'classe', ef, onde=estado.onde(E, pid), quem=[pid], texto='o mundo reconhece' if novas else 'a classe: o trabalho visto')
    return L


def fim_do_ato(E, pid):
    """(o gancho do ato.passa) no fim de cada ato do personagem, o reconhecer; as frases vão à mesa nas notas do turno"""
    if not vale(E) or pid != estado.eu(E): return
    for x in reconhece(E, pid): E['turno']['notas'].append(f"(à mesa) {x}")


# ---------- a FICHA na mesa: o que dá, o que custa, o que deixa ----------
def _assin_diz(f, g0):
    """as HABILIDADES de sempre que a classe dá (as que qualquer um pode aprender); as que só ela dá saem no `_unicas_diz`"""
    out = []
    for t, k in TC.assinaturas(f):
        if t != 'H': continue
        n = TC.nome_assin(t, k); out.append(f"{n[:1].upper() + n[1:]} (habilidade, no {H.GRAUS[g0]}: {TC.faz_assin(t, k)})")
    return out


def _unicas_diz(f, degrau=None, v=None):
    """(a etapa 310, a parte 10) A ÚNICA e o resto que só esta classe dá: a ordem, o preço, o limite, os números do degrau (sem degrau, os três)"""
    import unica
    hs = [o for o in (unica.U.hab(k) for k in tuple(f['P']) + tuple(f['ps'])) if o]
    return ['SÓ ESTA CLASSE DÁ (ninguém ensina):'] + ['  ' + y for x in unica.linhas_classe(hs, degrau, v=v) for y in x.split('\n')] if hs else []


FEM = ('haste', 'forja', 'caça', 'coleta', 'cura', 'alquimia', 'manha', 'fé', 'arma')
def _de(c): return ('da ' if c in FEM else 'do ') + ('mão de arma' if c == 'arma' else c)


def _mesma_linha(c1, f):
    m1 = set(c1.get('maes') or ()); m2 = set(f['maes'])
    arma = lambda s: {('arma' if x in TC.MAOS else x) for x in s}
    return bool(m1 & m2) or bool(arma(m1) & arma(m2))


def oferta_diz(E, pid, k):
    """a oferta inteira (8.2): o que dá, o que custa (a fraqueza, o voto, o fardo, o preço da Lendária) e o que deixa"""
    p = E['gente'][pid]; f = ficha_de(E, k); g0 = TC.entra(k); o = _oferta(p, k)
    L = [f"{_nome(f)} ({'Secreta, ' + f['rar'] if f.get('secreta') else f['rar']}{', ' + ' e '.join(_de(c) for c in f['maes']) if f['maes'] else ''})" + (' · como SEGUNDA classe (o tributo: as assinaturas param no Mestre; as duas fraquezas e os dois votos valem)' if o.get('segunda') else '')]
    L.append('Dá: ' + (' · '.join(_assin_diz(f, g0)) or 'só o que é dela')); L += _unicas_diz(f, 0, None if o.get('segunda') else __import__('veio').na_oferta(p, f))      # (a equipe, veio) quem tem veio lê os números que vai ter
    custo = [f"fraqueza: {f['fraqueza']}"]
    if f.get('voto'): custo.append('voto: ' + ' ou '.join(f"{TC.VOTOS[x]['nome']} ({TC.VOTOS[x]['diz']})" for x in f['voto']) + ('; escolha um: `voto=CHAVE`' if len(f['voto']) > 1 else ''))
    if f.get('fardo'): custo.append(f"fardo: {f['fardo']}")
    if f['rar'] == 'Lendária': custo.append(f"o preço de entrada: a melhor mão de arma volta um grau; as assinaturas entram no Iniciante e sobem pela cadeia (as obras do mestre)")
    L.append('Custa: ' + ' · '.join(custo))
    c1 = p.get('classe') if isinstance(p.get('classe'), dict) else None
    if c1 and not o.get('segunda'):
        f1 = ficha_de(E, c1['chave']) or {}
        if _mesma_linha(dict(maes=f1.get('maes') or ()), f): L.append(f"Deixa: {c1.get('nome')} (a mesma linha: as assinaturas dela ficam como de classe, sem vaga, com o teto que tinham)")
        else: L.append(f"Deixa: {c1.get('nome')} (fora da linha: as assinaturas dela viram habilidades comuns, ocupam vaga e param no Perito; sem vaga, se perdem)")
    rec = {'Épica': 'a oferta volta na estação que vem', 'Secreta': 'não volta', 'Lendária': 'a Lendária espera outra pessoa', 'Única': 'a Única vai ao segundo da medida'}
    L.append(f"(a) aceito: `classe.py aceita {k}" + (f" voto=..." if f.get('voto') and len(f['voto']) > 1 else '') + f"` · (b) agora não: `classe.py recusa {k}` ({rec.get('Secreta' if f.get('secreta') else f['rar'], 'a oferta volta em 28 dias')})")
    return L


# ---------- ACEITA / RECUSA ----------
def _h_da(p, k):
    """as habilidades que a pessoa tem pela classe k: {chave: registro}"""
    return {h: r for h, r in (p.get('habilidades') or {}).items() if isinstance(r, dict) and str(r.get('origem') or '') == f'classe:{k}'}


def _h_suas(p, k, f):
    """(o jogador de guerra) as habilidades da classe k, venham dela ou do nó da árvore que as tomou (a origem vira 'arvore', a marca `classe` fica): o primeiro ponto na árvore da própria arma fazia a classe
    esquecer a habilidade dela, e o degrau já não a pedia, nem o mestre do caminho lhe corrigia a mão"""
    return dict(_h_da(p, k), **{h: r for h, r in (p.get('habilidades') or {}).items() if h in ((f or {}).get('H') or ()) and isinstance(r, dict) and r.get('classe') and r.get('origem') == 'arvore'})


def _sai_da_classe(E, pid, k, campo='classe', na_linha=False):
    """os efeitos de deixar a classe k: o deixa e, fora da linha, as assinaturas viram comuns (lição, no máximo Perito; sem vaga, se perdem). Devolve (efeitos, frases)"""
    p = E['gente'][pid]; ef = []; L = []
    if not na_linha:
        import habilidade
        import arvore; postas = []; hb_ = {h_: r_ for h_, r_ in (p.get('habilidades') or {}).items() if h_ not in _h_da(p, k)}; base_ = dict(p, habilidades=hb_)      # (variedade) as vagas como o gravador, a de golpe e a do que vale sempre
        for h, r in sorted(_h_da(p, k).items(), key=lambda x: -x[1].get('grau', 0)):
            ef.append(['pessoa', pid, 'habilidade', 'esquece', h])
            if h in __import__('evolui').gastas(p): L.append(f"{H.HABILIDADES[h]['nome']} se perde (a dele já virou trança)"); continue      # (a equipe, evolui)
            if not arvore.cabe(base_, postas + [h]) and not H.apelao(h):
                g = min(r.get('grau', 0), 3); postas.append(h)
                ef.append(['pessoa', pid, 'habilidade', 'aprende', dict(chave=h, origem='licao', grau=g)]); L.append(f"{H.HABILIDADES[h]['nome']} fica, como habilidade comum ({H.GRAUS[g]})")
            else: L.append(f"{H.HABILIDADES[h]['nome']} se perde (sem vaga)")
    ef.append(['pessoa', pid, campo, 'deixa', None])
    return ef, L


def _h_entra(E, pid, k, f, g, ja=()):
    p = E['gente'][pid]; ef = []
    for h in f['H']:
        if h not in H.HABILIDADES or (H.apelao(h) and TC.nivel(k) < TC.NIVEL['Lendária']): continue
        r = (p.get('habilidades') or {}).get(h)
        gg = g
        if isinstance(r, dict) and str(r.get('origem') or '').startswith('classe:') and r['origem'] != f'classe:{k}' and k not in (ja or ()): continue      # a da outra classe da linha fica dela
        ef.append(['pessoa', pid, 'habilidade', 'aprende', dict(chave=h, origem=f'classe:{k}', grau=gg)])
    return ef


def aceita(E, pid, k, voto=None):
    p = E['gente'][pid]; o = _oferta(p, k)
    if not o.get('pronta'): sys.exit(f"não há oferta aberta de {k} para {p['nome']} (as abertas: {', '.join(x for x, y in (_m(p).get('ofertas') or {}).items() if y.get('pronta')) or 'nenhuma'})")
    f = ficha_de(E, k); vs = f.get('voto') or ()
    if vs and len(vs) > 1 and voto not in vs: sys.exit(f"{_nome(f)} pede um voto: escolha um (" + ', '.join(f"voto={x} ({TC.VOTOS[x]['diz']})" for x in vs) + ')')
    voto = voto if vs and len(vs) > 1 else (vs[0] if vs else None)
    ef = []; L = []; campo = 'classe2' if o.get('segunda') else 'classe'
    c1 = p.get('classe') if isinstance(p.get('classe'), dict) else None; linha = []
    if c1 and campo == 'classe':
        f1 = ficha_de(E, c1['chave']) or dict(maes=())
        na = _mesma_linha(dict(maes=f1.get('maes') or ()), f)
        if isinstance(p.get('classe2'), dict):
            e2, l2 = _sai_da_classe(E, pid, p['classe2']['chave'], 'classe2'); ef += e2; L += l2
        e1, l1 = _sai_da_classe(E, pid, c1['chave'], 'classe', na); ef += e1; L += l1
        if na: linha = list(c1.get('linha') or []) + [c1['chave']]
    g = TC.entra(k)
    ef.append(['pessoa', pid, campo, 'toma', dict(chave=k, via=_via(f), voto=voto, linha=linha, nome=f['nome'], **_extra(k, f))])
    ef += _h_entra(E, pid, k, f, g)
    ofs = dict(_m(p).get('ofertas') or {}); ofs.pop(k, None); ef.append(['pessoa', pid, 'marca.ofertas', 'poe', ofs])
    fama = TC.FAMA.get(f['rar'], 0)
    if fama: ef.append(['pessoa', pid, 'fama', 'soma', fama])
    if f['rar'] in ('Única', 'Lendária'): ef.append(['mundo', 'classes', k, 'poe', dict(dono=pid, desde=_dia(E))])
    if f['rar'] == 'Lendária':
        ar = _armas(p)
        if ar[0][0] >= TC.LENDARIA_PRECO:
            fam = max((x for x in TC.TT.MAOS[ar[0][1]]), key=lambda x: (p.get('maestria') or {}).get(x, 0))
            ef.append(['pessoa', pid, f'maestria.{fam}', 'poe', p['maestria'][fam] - TC.LENDARIA_PRECO]); L.append(f"o preço: a mão de {fam} volta um grau")
        if f.get('base') == 'legatario' or k == 'legatario':
            ef.append(['pessoa', pid, 'marca.cadeia', 'poe', dict(classe=k, obras=[], faltam=TC.CADEIA['obras'], desde=_dia(E), de=f.get('de'))])
            r = estado.sorte(E, f'cadeia|{pid}'); prazo = _dia(E) + sum(r.randint(1, TC.CADEIA['prazo'][1]) for _ in range(TC.CADEIA['prazo'][0]))
            ef.append(['mundo', 'oculto', f'cadeia_{pid}', 'poe', dict(prazo=prazo, classe=k)])
    import noticias
    if f['rar'] in TC.NOTICIA or f['rar'] in ('Única', 'Lendária'):
        ef += noticias.nova(E, p['lugar'], f"{p['nome']} é agora {f['nome']}", 2 if f['rar'] in TC.NOTICIA else 3, ('classe',), janela=f['rar'] in ('Única', 'Lendária'), ja=ef, quem=pid)
    tipo = 'mestre' if f['rar'] in ('Mítica', 'Primordial') else 'classe'
    estado.aplica(E, tipo, ef, onde=estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} aceita: {f['nome']} ({f['rar']})")
    return [f"{p['nome']} é agora {f['nome']} ({f['rar']}{', segunda classe' if campo == 'classe2' else ''})" + (f"; o voto: {TC.VOTOS[voto]['nome']}" if voto else '')] + L + linha_classe(E, pid)


def _extra(k, f):
    """o que o registro da classe guarda da ficha quando ela é gerada (a luta lê as próprias e as passivas sem a semente): P, ps e de quem é o legado"""
    x = {'de': f['de']} if f.get('de') else {}
    if k not in TC.NUCLEO: x.update(P=list(f['P']), ps=list(f['ps']))
    return x


def _via(f):
    return {'prova': 'prova', 'medida': 'medida', 'legado': 'legado', 'torto': 'torto'}.get(f['feito'][0], 'segredo' if f['rar'] == 'Épica' else 'oferta')


def recusa(E, pid, k):
    p = E['gente'][pid]; o = _oferta(p, k)
    if not o.get('pronta'): sys.exit(f"não há oferta aberta de {k}")
    f = ficha_de(E, k); ofs = dict(_m(p).get('ofertas') or {}); ef = []
    if f.get('secreta') or f['rar'] == 'Lendária':
        ofs.pop(k, None); ef.append(['pessoa', pid, 'classe', 'fecha', k]); diz = 'não volta'
    elif f['rar'] == 'Única':
        ofs.pop(k, None); diz = 'a Única vai ao segundo da medida'
    else:
        d = TC.VOLTA.get(f['rar'], 28); o.update(pronta=False, volta=_dia(E) + d, recusas=o.get('recusas', 0) + 1); ofs[k] = o; diz = f"volta no Dia {_dia(E) + d}"
    ef.insert(0, ['pessoa', pid, 'marca.ofertas', 'poe', ofs])
    estado.aplica(E, 'classe', ef, onde=estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} recusa {f['nome']}")
    return [f"{p['nome']} recusa {f['nome']}: {diz}"]


# ---------- A PROVA (Rara), O EXAME (Incomum), O SEGREDO (Épica) ----------
def chance_prova(p, f):
    pr = TC.PROVAS[f['feito'][1]]
    if pr['tipo'] != 'cem': return None
    acima = sum(max(0, _mao(p, c) - 4) // 2 for c in f['maes'] if c in TC.CAMINHOS)
    return max(TC.PROVA_CHANCE[0], min(TC.PROVA_CHANCE[1], pr['base'] + pr.get('por_mao', 0) * acima))


def prova(E, pid, k, rola=None):
    """a PROVA: uma vez só; a chance mostrada antes; passou, a oferta na hora; falhou, a classe fecha para sempre"""
    import teste
    p = E['gente'][pid]; f = ficha_de(E, k) or sys.exit(f'não há a classe "{k}"')
    if f['feito'][0] != 'prova': sys.exit(f"{_nome(f)} não se ganha por prova")
    if not numero(p, f): sys.exit(f"a prova de {f['nome']} pede antes a mão: {_num_diz(f)}")
    if k in (p.get('classes_fechadas') or []): sys.exit(f"{_nome(f)} fechou para {p['nome']}: a prova é uma vez só")
    o = _oferta(p, k)
    if o.get('prova'): sys.exit(f"a prova de {f['nome']} já foi declarada ({o['prova']}): é uma vez só")
    pr = TC.PROVAS[f['feito'][1]]; ofs = dict(_m(p).get('ofertas') or {})
    if pr['tipo'] == 'luta':
        o.update(prova='declarada', dia=_dia(E)); ofs[k] = o
        estado.aplica(E, 'classe', [['pessoa', pid, 'marca.ofertas', 'poe', ofs]], onde=estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} declara a prova de {f['nome']}")
        return [f"A PROVA DE {f['nome'].upper()} está declarada: {pr['diz']}. A próxima luta de verdade com a condição decide (uma vez só: perdida, a classe fecha; a chance é a da luta, que a mesa mostra ao abri-la)."]
    ch = chance_prova(p, f)
    r = rola(ch) if rola else teste.rola_cem(E, f"a prova de {f['nome']}", ch, quem=pid)
    ok = r['passou']; o.update(prova='passou' if ok else 'falhou', dia=_dia(E)); ofs[k] = o; ef = [['pessoa', pid, 'marca.ofertas', 'poe', ofs]]
    if not ok: ef.append(['pessoa', pid, 'classe', 'fecha', k])
    estado.aplica(E, 'classe', ef, onde=estado.onde(E, pid), quem=[pid], texto=f"a prova de {f['nome']}: {'passou' if ok else 'falhou'}")
    L = [f"A PROVA DE {f['nome'].upper()} ({pr['diz']}): chance {round(ch * 100)}% · {teste.diz(E, r) if not rola else r['total']} · " + ('PASSOU' if ok else 'FALHOU: a classe fecha para sempre')]
    if ok: L += reconhece(E, pid)
    return L


def _quem_examina(E, pid, q, c):
    x = E['gente'].get(q) or sys.exit(f'não há a pessoa "{q}"')
    if x.get('estado') != 'vivo': sys.exit(f"{x['nome']} não examina ninguém: morreu")
    if estado.onde(E, q) != estado.onde(E, pid): sys.exit(f"{x['nome']} não está aqui")
    if _mao(x, c) < 6: sys.exit(f"{x['nome']} não tem a mão de Mestre em {c}: o exame é diante de quem tem")
    if __import__('gente').opiniao(E, q, pid)[0] < TC.EXAME_OPINIAO: sys.exit(f"{x['nome']} não o estima: não examina")
    return x


def exame(E, pid, k, q, rola=None):
    """o EXAME (Incomum): diante de quem tem a mão de Mestre no caminho e não o odeia; paga o salário de um bloco dele; reprovar não fecha"""
    import teste, ato
    p = E['gente'][pid]; f = ficha_de(E, k) or sys.exit(f'não há a classe "{k}"')
    if f['feito'][0] != 'exame': sys.exit(f"{_nome(f)} não se ganha por exame")
    if not numero(p, f): sys.exit(f"o exame de {f['nome']} pede antes a mão: {_num_diz(f)}")
    ex = TC.EXAMES[f['feito'][1]]; c = next(x for x in f['maes'] if x != 'arma') if any(x != 'arma' for x in f['maes']) else _armas(p)[0][1]
    x = _quem_examina(E, pid, q, c if c in TC.CAMINHOS else _armas(E['gente'][q])[0][1])
    sal = M.SALARIO.get(x.get('grau_oficio') or 'oficial', 6) * TC.EXAME_SALARIO
    if p.get('moedas', 0) < sal: sys.exit(f"o exame custa {sal} de prata (um bloco do salário de {x['nome']}); {p['nome']} tem {p.get('moedas', 0)}")
    ok = True; dado = ''
    if 'mostra' in ex:
        of, cat = ex['mostra']
        ok = any(it.get('feito_por') == pid and it.get('cat', 0) >= cat and it.get('efeitos') and it.get('dono') == pid for it in E['itens']['itens'].values())
        dado = 'a peça mostrada: ' + ('serve' if ok else f'nenhuma peça {"Incomum" if cat == 1 else "acima"} com efeito, feita por você, nas suas mãos')
    else:
        at, cd = ex['teste']; import tabelas as T; cd = T.cd(cd); r = rola(at, cd) if rola else teste.rola(E, f"o exame de {f['nome']}", at, cd, quem=pid)
        ok = r['passou']; dado = teste.diz(E, r) if not rola else str(r.get('total'))
    ef = [['pessoa', pid, 'moedas', 'soma', -sal], ['pessoa', q, 'moedas', 'soma', sal]]
    if ok: o = _oferta(p, k); o.update(exame=True); ofs = dict(_m(p).get('ofertas') or {}); ofs[k] = o; ef.append(['pessoa', pid, 'marca.ofertas', 'poe', ofs])
    if not rola: ato.passa(E, pid, 1, 'classe', esforco='leve', texto=f"o exame de {f['nome']} diante de {x['nome']}")
    estado.aplica(E, 'classe', ef, onde=estado.onde(E, pid), quem=[pid, q], texto=f"o exame de {f['nome']} diante de {x['nome']}: {'passou' if ok else 'reprovou'}")
    L = [f"O EXAME DE {f['nome'].upper()} diante de {x['nome']} ({sal} de prata, um bloco do salário dele): {dado} · " + ('PASSOU' if ok else 'REPROVOU (não fecha: pode tentar de novo)')]
    if ok: L += reconhece(E, pid)
    return L


def segredo(E, pid, k, com):
    """a chave SEGREDO da Épica: quem tem a classe e o estima (opinião 3 ou mais) ensina em 10 blocos de lição; ou o escrito achado, em 30 de estudo"""
    import ato, gente
    p = E['gente'][pid]; f = ficha_de(E, k) or sys.exit(f'não há a classe "{k}"')
    if f['rar'] != 'Épica': sys.exit(f"{_nome(f)} não pede segredo (só a Épica)")
    if tem_segredo(p, k, f): sys.exit(f"{p['nome']} já tem o segredo de {f['nome']}")
    if com == 'escrito':
        if not any(f'escrito:{c}' in _segredos(p) for c in f['maes']): sys.exit(f"{p['nome']} não achou escrito de {' nem de '.join(f['maes'])}")
        n = TC.SEGREDO['escrito_blocos']; quem = 'o escrito'; uso = 'estudo'
    else:
        x = E['gente'].get(com) or sys.exit(f'não há a pessoa "{com}"')
        if not (isinstance(x.get('classe'), dict) and x['classe']['chave'] == k): sys.exit(f"{x['nome']} não tem {f['nome']}: não ensina o segredo dela")
        if gente.opiniao(E, com, pid)[0] < TC.SEGREDO['opiniao']: sys.exit(f"{x['nome']} não o estima o bastante (opinião {TC.SEGREDO['opiniao']} ou mais)")
        if estado.onde(E, com) != estado.onde(E, pid): sys.exit(f"{x['nome']} não está aqui")
        n = TC.SEGREDO['ensina_blocos']; quem = x['nome']; uso = 'estudo'
    ja = dict(_m(p).get('segredo_n') or {}); feito0 = ja.get(k, 0)
    feitos, porque = ato.passa(E, pid, n - feito0, 'classe', esforco='leve', texto=f"o segredo de {f['nome']} ({quem})", uso=uso)
    tot = feito0 + feitos; ef = []
    if tot >= n:
        ja.pop(k, None); ef += [['pessoa', pid, 'marca.segredos', 'poe', _segredos(p) + [k]]]
    else: ja[k] = tot
    ef.append(['pessoa', pid, 'marca.segredo_n', 'poe', ja])
    estado.aplica(E, 'classe', ef, onde=estado.onde(E, pid), quem=[pid], texto=f"o segredo de {f['nome']}: {tot} de {n} blocos")
    L = [f"O SEGREDO DE {f['nome'].upper()} ({quem}): {tot} de {n} blocos" + (' · a chave fecha' if tot >= n else f" · parou: {porque}")]
    if tot >= n: L += reconhece(E, pid)
    return L


# ---------- OS DEGRAUS (Recebida · Firmada · Plena) ----------
def _falta_degrau(E, pid, campo='classe'):
    p = E['gente'][pid]; c = p.get(campo)
    if not isinstance(c, dict) or c.get('apagada') or c.get('degrau', 0) >= 2: return None
    f = ficha_de(E, c['chave']) or {}; alvo = TC.FIRMADA if c.get('degrau', 0) == 0 else TC.PLENA
    hs = _h_suas(p, c['chave'], f); falta = []
    for h in f.get('H') or ():
        if h not in hs: continue
        gmin = min(alvo['grau'], estado._teto_classe(p, h, f"classe:{c['chave']}"))
        if hs[h].get('grau', 0) < gmin: falta.append(f"{H.HABILIDADES[h]['nome']} no {H.GRAUS[gmin]}")
    fe = _m(p).get('classe_feito') or {}
    if not (fe.get('chave') == c['chave'] and fe.get('dureza', 0) >= alvo['dureza'] and (alvo is TC.FIRMADA or fe.get('noticia'))):
        falta.append(f"um feito de dureza {alvo['dureza']} com a classe" + (' que vire notícia' if alvo is TC.PLENA else ''))
    return falta


def _degrau_ef(E, pid, L):
    p = E['gente'][pid]; ef = []
    for campo in ('classe', 'classe2'):
        falta = _falta_degrau(E, pid, campo)
        if falta == []:
            c = p[campo]; d = c.get('degrau', 0) + 1; ef.append(['pessoa', pid, campo, 'degrau', d])
            if d == 2 and TC.FAMA.get(c.get('rar')): ef.append(['pessoa', pid, 'fama', 'soma', TC.FAMA[c['rar']]])
            L.append(f"★ A classe d{c['nome']} fica {TC.DEGRAUS[d].upper()}: " + ('tudo o que ela dá fica mais forte, e abre a classe de cima da mesma linha' if d == 1 else 'tudo o que ela dá chega ao cheio, e vêm o título, a fama e a porta da segunda classe') + ' (`classe.py ver`)')
            if d == 1 and campo == 'classe': __import__('veio').firmou(E, pid, ef, L)      # (a equipe, veio) quem nasceu com a escolha do veio pode trocá-lo, uma vez
            if campo == 'classe' and __import__('ganchos').vale(E): __import__('ramos').firmou(E, pid, d, ef, L)      # (variedade)
    return ef


def feito(E, pid, k, dureza, o_que, noticia=False):
    """(o Mestre) o feito com a classe: a dureza que conta para o degrau; com a CHAVE de uma classe de feito do mundo, de legado ou de evento, a chave dela"""
    p = E['gente'][pid]; ef = []; L = []
    c = p.get('classe') if isinstance(p.get('classe'), dict) else None
    if dureza and c:
        fe = _m(p).get('classe_feito') or {}
        if fe.get('chave') != c['chave'] or dureza > fe.get('dureza', 0) or (noticia and not fe.get('noticia')):
            ef.append(['pessoa', pid, 'marca.classe_feito', 'poe', dict(chave=c['chave'], dureza=max(dureza, fe.get('dureza', 0) if fe.get('chave') == c['chave'] else 0), noticia=bool(noticia or fe.get('noticia')), dia=_dia(E), o_que=o_que)])
            L.append(f"o feito com {c['nome']}: dureza {dureza}" + (' (notícia)' if noticia else ''))
    if k:
        f = ficha_de(E, k) or sys.exit(f'não há a classe "{k}"')
        if f['feito'][0] not in ('mundo', 'legado', 'evento'): sys.exit(f"{_nome(f)} não se ganha por feito do mundo, legado ou evento (o feito dela: {f['feito'][0]})")
        fs = list(_m(p).get('feitos_classe') or [])
        if k not in fs: ef.append(['pessoa', pid, 'marca.feitos_classe', 'poe', fs + [k]]); L.append(f"a chave do feito de {f['nome']} fecha ({o_que})")
    if not ef: sys.exit('nada muda: o feito não sobe nada')
    estado.aplica(E, 'mestre', ef, onde=estado.onde(E, pid), quem=[pid], texto=f"o feito: {o_que}")
    return L + reconhece(E, pid)


def visto(E, pid, cont, n):
    if cont not in TC.VISTO_DIZ: sys.exit(f"o contador é um de: {', '.join(TC.VISTO_DIZ)}")
    p = E['gente'][pid]; v, ult = vistos(E, pid); v[cont] = v.get(cont, 0) + int(n)
    estado.aplica(E, 'mestre', [['pessoa', pid, 'marca.vistos', 'poe', v], ['pessoa', pid, 'marca.vistos_ev', 'poe', ult]], onde=estado.onde(E, pid), quem=[pid], texto=f"o trabalho visto: +{n} {TC.VISTO_DIZ[cont]}")
    return [f"{TC.VISTO_DIZ[cont]}: {v[cont]}"] + reconhece(E, pid)


def presa(E, pid, nome):
    """(a Presa Jurada) jura uma presa: o nome de quem ele caça; o dano a mais vale contra ela até jurar outra (o Mestre registra a jura que o jogador declara)"""
    p = E['gente'][pid]
    if not any(isinstance(p.get(c), dict) and 'presa_jurada' in [x for _, x in TC.assinaturas(ficha_de(E, p[c]['chave']))] for c in ('classe', 'classe2')): sys.exit('ele não tem a Presa Jurada')
    import unica
    if unica.tem(p, 'presa_jurada', E): return __import__('unica_oficio').presa_diz(E, pid, nome)      # (a parte 10) o prazo de trocar, a espécie inteira na Firmada
    estado.aplica(E, 'mestre', [['pessoa', pid, 'marca.presa', 'poe', nome]], onde=estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} jura a presa: {nome}")
    return [f"a presa jurada: {nome}"]


def torto(E, pid, t, tipo='mestre'):
    """o feito torto (o Mestre, ou a luta que o viu): só os que valem neste mundo; a oferta diz só "algo mudou em você\""""
    if t not in TC.TORTOS: sys.exit(f'não há o feito torto "{t}"')
    p = E['gente'][pid]
    if t not in TC.tortos_vale(E['relogio']['semente']): return []
    ts = list(_m(p).get('tortos') or [])
    if t in ts: return []
    estado.aplica(E, tipo, [['pessoa', pid, 'marca.tortos', 'poe', ts + [t]]], onde=estado.onde(E, pid), quem=[pid], texto='algo mudou')
    return reconhece(E, pid)


# ---------- O VOTO ----------
def voto_de(f_ou_p):
    c = f_ou_p.get('classe') if isinstance(f_ou_p.get('classe'), dict) else None
    return c.get('voto') if c and not c.get('apagada') else None


def quebra_voto(E, pid, o_que, tipo='classe'):
    """o voto quebrado: a classe APAGA na hora (as assinaturas dormem, a passiva some) e abre a PENITÊNCIA (28 dias para um feito de dureza 4 a serviço do voto)"""
    p = E['gente'][pid]; c = p.get('classe')
    if not isinstance(c, dict) or not c.get('voto') or c.get('apagada'): sys.exit(f"{p['nome']} não tem voto aceso")
    ef = [['pessoa', pid, 'classe', 'apaga', dict(motivo=o_que, ate=_dia(E) + TC.PENITENCIA['dias'])]]
    estado.aplica(E, tipo, ef, onde=estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} quebra {TC.VOTOS[c['voto']]['nome']}: {o_que}")
    L = [f"{TC.VOTOS[c['voto']]['nome'].upper()} QUEBROU ({o_que}): {c['nome']} apaga (as assinaturas dormem, a passiva some). A penitência: até o Dia {_dia(E) + TC.PENITENCIA['dias']}, um feito de dureza {TC.PENITENCIA['dureza']} a serviço do voto (`classe.py voto penitencia`); sem ele, a classe se perde."]
    if c['chave'] in ('fiel', 'fiador'): L += torto(E, pid, 'voto_quebrado', 'classe')
    return L


def penitencia(E, pid, o_que):
    p = E['gente'][pid]; c = p.get('classe')
    if not isinstance(c, dict) or not c.get('apagada'): sys.exit(f"{p['nome']} não tem classe apagada")
    estado.aplica(E, 'classe', [['pessoa', pid, 'classe', 'acende', None]], onde=estado.onde(E, pid), quem=[pid], texto=f"a penitência: {o_que}")
    return [f"A PENITÊNCIA ({o_que}): {c['nome']} acende, {TC.DEGRAUS[max(0, c.get('degrau', 0) - 1)]}"]


# ---------- A CADEIA (o Legatário: as quatro obras do mestre) ----------
def cadeia(E, pid, iid):
    p = E['gente'][pid]; cd = _m(p).get('cadeia')
    if not isinstance(cd, dict) or cd.get('faltam', 0) <= 0: sys.exit(f"{p['nome']} não tem cadeia aberta")
    it = E['itens']['itens'].get(iid) or sys.exit(f'não há a peça "{iid}"')
    if it.get('feito_por') != pid or it.get('cat', 0) < TC.CADEIA['cat_minima'] or iid in cd['obras']: sys.exit(f"{it['nome']} não serve: a obra do mestre reforjada por {p['nome']}, Rara ou melhor, uma vez")
    k = cd['classe']; r = (p.get('habilidades') or {}).get('roda') or {}; g = min(3, r.get('grau', 0) + 1)
    cd = dict(cd, obras=cd['obras'] + [iid], faltam=cd['faltam'] - 1)
    ef = [['pessoa', pid, 'marca.cadeia', 'poe', cd]]
    if r and g > r.get('grau', 0): ef.append(['pessoa', pid, 'habilidade', 'aprende', dict(chave='roda', origem=f'classe:{k}', grau=g)])
    estado.aplica(E, 'classe', ef, onde=estado.onde(E, pid), quem=[pid], texto=f"a cadeia: a obra do mestre ({it['nome']})")
    return [f"A CADEIA: {it['nome']} reforjada; a Roda no {H.GRAUS[g]}; faltam {cd['faltam']}" + (' · a cadeia fecha: a ferramenta do mestre é do Mestre' if not cd['faltam'] else '')]


# ---------- A LUTA: a ficha (pessoas.ficha) e os ganchos (luta.py) ----------
def _grau_proprias(p, k, f):
    hs = [r.get('grau', 0) for h, r in _h_da(p, k).items()]
    return max(hs) if hs else TC.entra(k)


def ficha(F, p):
    """(o gancho do pessoas.ficha) F['classe']: o que a luta lê das classes acesas (as passivas e as próprias com número, o voto). Quem não tem classe: a ficha de antes, igual.
    (a etapa 310, a parte 10) A passiva traz o número do DEGRAU da classe, do catálogo das únicas (dados/unicas), e cada um tem a sua condição (os ganchos de baixo); o número
    fixo de antes da própria ativa só vale enquanto a luta não faz a habilidade (unica.feita): feita, ela tem ordem ou gatilho, e o fixo sai."""
    cs = [p[c] for c in ('classe', 'classe2') if isinstance(p.get(c), dict) and not p[c].get('apagada')]
    if not cs: return
    import unica
    out = dict(acerto=0, acerto1=0, defesa=0, coragem=0, resist=0, dano=0.0, dano_propria=0.0, temivel=0, grave_leve=0, expoe=0, voto=None, nomes=[])
    for c in cs:
        k = c['chave']; P, ps = TC.do_registro(c); f = TC.NUCLEO.get(k) or dict(H=(), P=P, ps=ps); dg = c.get('degrau', 0)
        g = c['g'] if isinstance(c.get('g'), int) else _grau_proprias(p, k, f)
        out['nomes'].append(c.get('nome') or k); out['voto'] = out['voto'] or c.get('voto'); d = 0.0
        for x in P:
            if unica.feita(x): continue
            for kk, v in ((TC._assin('P', x) or {}).get('luta') or {}).items():
                if kk == 'grave_leve': out['grave_leve'] = max(out['grave_leve'], TC.num(v[0], g)); out['grave_cond'] = v[1]
                elif kk == 'dano': d += TC.num(v, g)
                elif kk == 'dano_contra': out['presa'] = min(TC.num(v[1], g), 2 * TC.ESCADA[TC.raridade(k) or 'Comum']['dano'])      # contra um só: o dobro do teto da raridade (8.1)
                elif kk in ('temivel', 'expoe'): out[kk] = max(out[kk], v)
                else: out[kk] = out.get(kk, 0) + int(TC.num(v, g))
        for x in ps:
            n = _numeros(x, dg)
            for kk, v in ((TC._assin('ps', x) or {}).get('luta') or {}).items():
                v = TC.num(v, dg)
                if not v: continue
                if kk == 'dano': d += v
                elif kk == 'resist_fam': r = out.setdefault('resist_fam', {}); fm = TC.U.sem_acento(n['familia']); r[fm] = r.get(fm, 0) + v
                elif kk in ('coragem_posto', 'defesa_posto'):
                    if p.get('no_posto'): out[kk.split('_')[0]] += v      # (o Posto) só na luta do lugar onde mora: o estado.lutador diz
                else:
                    out[kk] = out.get(kk, 0) + v
                    if kk == 'acerto_tiro' and n.get('longe'): out['tiro_longe'] = [n['longe'], _numeros(x, dg - 1).get('acerto', 0)]      # o +2 é do tiro longo; o de perto fica no degrau de baixo
                    if kk == 'defesa_guarda' and n.get('reacao') == 0: out['guarda_livre'] = True
        out['dano'] += min(d, TC.ESCADA[TC.raridade(k) or 'Comum']['dano'])
    F['classe'] = out
    if p.get('acerto1'): out['acerto1'] += p['acerto1']            # (a Isca no Frasco) o primeiro golpe em quem veio pelo cheiro
    if p.get('alerta'): F['sono_viu'] = True                       # (o Cheiro de Gente) ele sentiu a tocaia: não perde o primeiro turno, ainda que os outros percam
    pr = (p.get('marca') or {}).get('presa') or p.get('presa')     # (a Presa Jurada) a presa que ele jurou: o nome (o Mestre a põe na marca, pelo `classe.py presa`)
    pj = unica.tem(p, 'presa_jurada') if pr else None              # ... e o que a jura vale na luta, do degrau dela
    if pj: n = pj[2]; out.update(presa=n['dano'] - 1, presa_acerto=n['acerto'], presa_outros=n['acerto_fora'], presa_ignora=bool(n['ignora_cobertura']))
    if pr and out.get('presa'): F['presa'] = pr
    if p.get('rastreou') and out.get('acerto_rastreou'): F['rastreou'] = p['rastreou']      # (o Bicho Lido) o que ele veio rastreando


def _numeros(k, degrau): o = TC.U.hab(k); return TC.U.graus(o)[max(0, min(2, degrau))] if o else {}


def _e_este(e, x): return x in (e.get('nome'), e.get('especie'), e.get('bicho'), e.get('povo'), e.get('id'))      # o alvo é aquele (o nome), ou da espécie dita
def sem_cobertura(a, e): c = a.get('classe') or {}; return bool(c.get('presa_ignora') and a.get('presa') and _e_este(e, a['presa']))      # (a Presa Jurada, na Plena) o tiro nela não vê muro nem corpo no meio


def luta_acerto(S, f, w=None, e=None):
    c = f['classe']; v = c.get('acerto', 0)
    if c.get('acerto1') and not f.get('classe_bateu'): v += c['acerto1']                          # (o Primeiro Talho) o primeiro golpe da luta, e só ele: o luta._golpe acende classe_bateu
    if c.get('acerto_tiro') and (w or {}).get('distancia') and not (w or {}).get('area'):        # (o Olho de Seteiro) só o tiro
        lg = c.get('tiro_longe'); v += lg[1] if lg and e is not None and abs(f['x'] - e['x']) < lg[0] else c['acerto_tiro']
    if c.get('acerto_rastreou') and e is not None and f.get('rastreou') and _e_este(e, f['rastreou']): v += c['acerto_rastreou']      # (o Bicho Lido) contra o que ele rastreou
    if c.get('presa_outros') and e is not None and f.get('presa'): v += c['presa_acerto'] if _e_este(e, f['presa']) else c['presa_outros']      # (a Presa Jurada) contra ela, e contra quem não é ela
    return v


def luta_defesa(S, f, w=None, a=None):
    """a: quem golpeia (sem ele, só o que vale sempre)"""
    c = f['classe']; v = c.get('defesa', 0)
    if c.get('defesa_chega') and a is not None and a.get('chegou_r') == S.get('r') and not (w or {}).get('distancia') and abs(a['x'] - f['x']) <= 1: v += c['defesa_chega']      # (o Passo Medido) contra quem veio colar nesta rodada
    if c.get('defesa_guarda') and f.get('guarda') and any(o['nome'] == f['guarda'] and o['estado'] == 'pe' and o['lado'] == f['lado'] for o in S.get('L') or ()): v += c['defesa_guarda']      # (o Corpo na Frente) enquanto guarda alguém
    return v


def luta_coragem(S, f): return f['classe'].get('coragem', 0) + (f['classe'].get('resist_fam') or {}).get('animo', 0)
def aguenta(S, f, fam, que):
    """(as Resistências) o que pega sem teste (o sangrar, o exposto, o veneno, o fogo): quem tem a família na classe testa o Vigor, e só ele. True: não pegou"""
    r = ((f.get('classe') or {}).get('resist_fam') or {}).get(fam, 0)
    if not r or f['estado'] != 'pe': return False
    import luta as L, tabelas as T
    t = sum(L.d20x()) + sum(L.d20x()) + T.bonus_luta((f.get('atributos') or {}).get('Vigor', 50)) + r; ok = t >= TC.RESISTE_CD
    L.diz(S, f"    {f['nome']} resiste ({que}): {t} contra {TC.RESISTE_CD}, {'não pega' if ok else 'pega'}"); return ok


def luta_resist(S, f, fam=None): return f['classe'].get('resist', 0) + ((f['classe'].get('resist_fam') or {}).get(fam, 0) if fam else 0)      # (o Ombro de Malho, a Resistência da Lendária) só na família dela


def guarda_livre(S, g):
    """(o Corpo na Frente, da Firmada em diante) pôr-se na frente de um colado não gasta a reação, uma vez por rodada (a mesma conta da Guardiã: não soma com ela)"""
    c = g.get('classe') or {}; gr = g.get('guardia_r') if isinstance(g.get('guardia_r'), list) else [0, 0]
    return bool(c.get('guarda_livre')) and gr[0] != S['r']


def luta_dano(S, a, e, w):
    """o dano fixo da classe no grupo TÉCNICA (o teto da raridade; contra a presa jurada, o número dela)"""
    c = a['classe']; d = c.get('dano', 0.0)
    if c.get('dano_propria') and (w or {}).get('propria'): d += c['dano_propria']
    if c.get('presa') and a.get('presa') and _e_este(e, a['presa']): d += c['presa']
    return d


def grave_leve(S, e):
    """(a Pele de Brasa) a ferida grave que vira leve: tantas por luta pelo grau, com a condição (a Sanha com 3 pontos). Devolve se ela segue grave"""
    c = e['classe']; n = c.get('grave_leve', 0)
    if not n or e.get('classe_gl', 0) >= n: return True
    if c.get('grave_cond') == 'sanha3' and not (e.get('acesa') == 'sanha' and e.get('sanha', 0) >= 3): return True
    e['classe_gl'] = e.get('classe_gl', 0) + 1
    import luta
    luta.diz(S, f"    a pele de {e['nome']} aguenta: a ferida grave vira leve (a classe)"); return False


def luta_expoe(S, a):
    """(o Golpe de Rito) depois de ver o acerto, 2 de Mana: o alvo exposto até o fim da rodada (uma vez por rodada; sem Mana, nada)"""
    c = a['classe']; q = c.get('expoe', 0)
    if not q or a.get('classe_expoe') == S['r'] or (a.get('mana') or 0) < q: return False
    a['mana'] -= q; a['classe_expoe'] = S['r']; return True


def nao_recua(S, f):
    """o VOTO DE NÃO RECUAR do robô (ou de quem disse "fica"): não recua de luta começada, salvo se todos os seus já caíram"""
    if f.get('voto_quebrou') or (f['classe'].get('voto') != 'nao_recua'): return False
    return any(o is not f and o['lado'] == f['lado'] and o['estado'] == 'pe' for o in S['L'])


def voto_quebra(S, f, acao):
    """a ordem que quebraria o voto de f (a luta para e pergunta): o nome do voto, ou None"""
    if not f.get('classe') or f.get('voto_quebrou'): return None
    v = f['classe'].get('voto')
    if v and TC.VOTOS[v].get('script') and acao in TC.VOTOS[v].get('quebra', ()) and nao_recua(S, f): return v
    return None


def da_luta(E, S):
    """(o gancho do ato.luta_fecha) o que a luta acabada diz às classes do personagem: a luta vencida (o trabalho visto), o feito para o degrau (a dureza), a prova declarada,
    o voto quebrado na ordem, os feitos tortos que a luta vê (a Bigorna-Viva, o Último de Pé, o Punho Nu). Um evento "classe". Devolve as frases da mesa."""
    pid = estado.eu(E)
    if not pid or not vale(E): return []
    f = next((x for x in S['L'] if x.get('id') == pid), None)
    if not f: return []
    p = E['gente'][pid]; ef = []; L = []; import habilidade
    venceu = S.get('fim') == f['lado'] and f['estado'] == 'pe'; dur = (S.get('dureza') or habilidade.dureza_luta(S)).get(f['lado'], 0) if S.get('fim') else 0      # (o conserto do turno 86) a dureza é por lado: a do lado do personagem, como em habilidade.volta
    v, ult = vistos(E, pid)
    if venceu and p.get('estado') == 'vivo': v['lutas'] = v.get('lutas', 0) + 1
    ef += [['pessoa', pid, 'marca.vistos', 'poe', v], ['pessoa', pid, 'marca.vistos_ev', 'poe', ult]]
    c = p.get('classe') if isinstance(p.get('classe'), dict) else None
    if venceu and c and not c.get('apagada') and dur:
        fe = _m(p).get('classe_feito') or {}
        if fe.get('chave') != c['chave'] or dur > fe.get('dureza', 0):
            ef.append(['pessoa', pid, 'marca.classe_feito', 'poe', dict(chave=c['chave'], dureza=dur, noticia=bool(fe.get('noticia')) if fe.get('chave') == c['chave'] else False, dia=_dia(E), o_que='a luta vencida')])
    if f.get('voto_quebrou') and c and not c.get('apagada'):
        ef.append(['pessoa', pid, 'classe', 'apaga', dict(motivo=f"a ordem de {f['voto_quebrou']} na luta", ate=_dia(E) + TC.PENITENCIA['dias'])])
        L.append(f"{TC.VOTOS[c['voto']]['nome'].upper()} QUEBROU: {c['nome']} apaga; a penitência até o Dia {_dia(E) + TC.PENITENCIA['dias']} (um feito de dureza {TC.PENITENCIA['dureza']} a serviço do voto)")
    ofs = dict(_m(p).get('ofertas') or {}); mudou = False
    for k, o in list(ofs.items()):
        if o.get('prova') != 'declarada': continue
        if S.get('duelo') and __import__('duelo').pela_regra(S): continue      # (a equipe, duelo) o duelo não é a luta da prova: nem a passa, nem fecha a classe
        fk = ficha_de(E, k); pr = TC.PROVAS[fk['feito'][1]]
        cond = dur >= pr.get('dureza', 0) and (not pr.get('quarto') or f['pv'] < f['pvmax'] * 0.25) and (not pr.get('arma') or _arma_da_luta(S, f) == pr['arma'])
        if venceu and cond: o = dict(o, prova='passou'); L.append(f"A PROVA DE {fk['nome'].upper()} PASSOU")
        elif not venceu and S.get('fim') and dur >= pr.get('dureza', 0):
            o = dict(o, prova='falhou'); ef.append(['pessoa', pid, 'classe', 'fecha', k]); L.append(f"A PROVA DE {fk['nome'].upper()} FALHOU: a classe fecha para sempre")
        else: continue
        ofs[k] = o; mudou = True
    if mudou: ef.append(['pessoa', pid, 'marca.ofertas', 'poe', ofs])
    tv = TC.tortos_vale(E['relogio']['semente']); ts = list(_m(p).get('tortos') or []); novo = []
    if f['estado'] == 'pe' and f.get('levou', 0) >= TC.VINTE_GOLPES and not f.get('classe_bateu'): novo.append('vinte_golpes')
    if venceu and sum(1 for o in S['L'] if o['lado'] != f['lado']) >= TC.ULTIMO_PE and all(o['estado'] != 'pe' for o in S['L'] if o['lado'] == f['lado'] and o is not f) and any(o['lado'] == f['lado'] and o is not f for o in S['L']): novo.append('ultimo_pe')
    if venceu and dur >= 4 and _arma_da_luta(S, f) is None: novo.append('mao_vazia')
    novo = [t for t in novo if t in tv and t not in ts]
    if novo: ef.append(['pessoa', pid, 'marca.tortos', 'poe', ts + novo])
    estado.aplica(E, 'classe', ef, onde=estado.onde(E, pid), quem=[pid], texto='a luta e a classe')
    return L + reconhece(E, pid)


def _arma_da_luta(S, f):
    import luta
    try: w = luta.arma_de(S, f)
    except Exception: return None
    if not w or w.get('nome') in (None, 'punhos', 'mãos nuas') or w.get('natural'): return None
    import tabelas_talento as TT
    fam = w.get('familia') or ((w.get('item') or {}).get('familia') if isinstance(w.get('item'), dict) else None)
    return next((c for c, fs in TT.MAOS.items() if fam in fs), None)


# ---------- A GENTE DO MUNDO (a mesma função pura) ----------
def _cam_papel(p):
    """o caminho do papel (8.9); quem não tem papel nenhum (a gente dos saves de antes do papel): o caminho da mão mais forte (LEITURA da construção).
    (a etapa do Dia 310) Quem vive de uma tradição (o mago rival, o aprendiz da torre, a benzedeira) tem a tradição por caminho, se a mão dela não é menor que a do papel."""
    t = p.get('tradicao') if _mao(p, p.get('tradicao')) >= 2 else None
    if p.get('rival'): return t if t and _mao(p, t) >= _armas(p)[0][0] else 'arma'
    if p.get('papel'):
        c = TC.PAPEL_CAMINHO.get(p['papel'])
        return t if t and (c is None or c == 'cura' and _mao(p, t) > _mao(p, c)) else c
    ms = [(_mao(p, c), c) for c in TC.CAMINHOS if c not in TC.MAOS] + [(v, 'arma') for v, _ in _armas(p)[:1]]
    v, c = max(ms, key=lambda x: x[0]) if ms else (0, None)
    return c if v >= 2 else None


_VIDA = {}
def _da_vida_por_raridade(E):
    """(a etapa do Dia 310) o que a vida explica, por raridade: {raridade: [(chave, ficha)]} do catálogo deste mundo, sem as que só o mundo dá (a Secreta, a do feito torto,
    a Única, a da crônica) e sem as que só o Mestre dá. Calculado uma vez por catálogo."""
    cat = catalogo(E)
    if _VIDA.get('cat') is not cat:
        d = {}
        for k, f in cat.items():
            if f['rar'] in TC.GENTE_RARIDADES and not f.get('secreta') and f['feito'][0] in ('visto', 'exame', 'prova', 'mundo'): d.setdefault(f['rar'], []).append((k, f))
        _VIDA.clear(); _VIDA.update(cat=cat, por=d)
    return _VIDA['por']


def servem(E, p, rar, cam):
    """as classes desta raridade que servem a esta pessoa: {chave: peso}. A mão fecha o número, e uma das mães é o caminho do papel (`cam`; 'arma': a melhor mão de arma);
    a do caminho do papel pesa mais que a do segundo caminho da mão (tabelas_classes.GENTE_PESO)."""
    ar = _armas(p); top = ar[0][1] if cam == 'arma' else cam; armas = {c for v, c in ar if v >= 2}; out = {}
    segundos = {c for c in TC.CAMINHOS if c != top and _mao(p, c) >= 2}
    for k, f in _da_vida_por_raridade(E).get(rar, ()):
        ms = set(f['maes']); arma = 'arma' in ms and ar[0][0] >= 2
        w = TC.GENTE_PESO[0] if top in ms else TC.GENTE_PESO[2] if arma and (cam == 'arma' or len(ms) == 1 or cam in ms) else TC.GENTE_PESO[1] if ms & segundos and len(ms) == 1 else 0
        if w and numero(p, f): out[k] = w
    return out


def quantos_tem(E):
    """quanta gente viva tem cada classe: {chave: n}"""
    out = {}
    for p in E['gente'].values():
        if isinstance(p, dict) and p.get('estado') == 'vivo' and isinstance(p.get('classe'), dict): out[p['classe']['chave']] = out.get(p['classe']['chave'], 0) + 1
    return out


def _sorteia(r, d, ja):
    """uma chave pelo peso (a ordem é a da chave: a mesma semente, a mesma classe). A classe que já tem muita gente viva (`ja`) pesa menos: peso ÷ (1 + quantos)^GENTE_ESPALHA: o mundo se espalha"""
    ks = sorted(d); d = {k: d[k] / (1 + ja.get(k, 0)) ** TC.GENTE_ESPALHA for k in ks}; x = r.random() * sum(d.values())
    for k in ks:
        x -= d[k]
        if x < 0: return k
    return ks[-1]


def da_vida(E, pid, ranking_lider=None, ja=None):
    """A CLASSE QUE A MÃO E A VIDA EXPLICAM (8.9): função da semente, da pessoa e do que a gente viva já é (`ja`: {chave: quantos}; sem ele, conta agora). Devolve (chave ou None,
    {caminho: mão nova} (a segunda mão do rival), via).
    (a etapa do Dia 310) A raridade sai da mão e da sorte (tabelas_classes.GENTE); a classe, pela semente, entre TODAS as da raridade que servem à pessoa (as do núcleo, as
    do molde, as variantes, as cruzadas): duas guardas da mesma vila não são a mesma classe só por terem a mesma lança."""
    p = E['gente'][pid]
    if p.get('jogador') or p.get('estado') != 'vivo' or not isinstance(p.get('maestria'), dict): return None, {}, None
    r = estado.sorte_fixa(E, f'classe|{pid}'); cam = _cam_papel(p); mais = {}; fx = 'gente'
    if cam is None: return None, {}, None
    ar = _armas(p)
    if p.get('rival'):
        import rivais
        fx = rivais.faixa(p); top = ar[0][1]
        if fx in ('veterano', 'Lenda'):
            outra = r.choice([c for c in TC.MAOS if c != top]); fam = TC.TT.MAOS[outra][0]
            if _mao(p, outra) < TC.SEGUNDA_MAO: mais[fam] = TC.SEGUNDA_MAO
        if pid == ranking_lider and ar[0][0] >= TC.UNICA_MAO and not estado._dono_de(E, 'lamina_mor'): return 'lamina_mor', mais, 'medida'
        if mais: p = dict(p, maestria={**p['maestria'], **mais})
    v = ar[0][0] if cam == 'arma' else _mao(p, cam)
    if v < 2 and not p.get('rival'): return None, {}, None
    lid = p.get('lugar'); cap = (E['lugares'].get(lid) or {}).get('tipo') == 'capital'
    if p.get('papel') == 'ferreiro' and cap and v >= 6: return TC.MESTRE_CAPITAL[r.randrange(2)], {}, 'gera'
    G = TC.GENTE[fx]
    for rar in TC.GENTE_RARIDADES:                          # da mais alta à Comum: cada uma com a chance da faixa, só se alguma serve
        ch = G.get(rar, 0); sorte = r.random()
        if sorte >= ch: continue
        d = servem(E, p, rar, cam)
        if d: return _sorteia(r, d, quantos_tem(E) if ja is None else ja), mais, 'gera'
    if p.get('rival'):                                      # o novato de mão de Leigo: uma Comum da arma que ele traz (a mão ainda não fecha o número: a do ofício que ele quer, como antes)
        fam = next((c for c, fs in TC.TT.MAOS.items() if any(f in p['maestria'] for f in fs)), None)
        d = {k: 1 for k, f in _da_vida_por_raridade(E).get('Comum', ()) if set(f['maes']) <= {fam, 'arma'}} or {'guarda_linha': 1}
        return _sorteia(r, d, quantos_tem(E) if ja is None else ja), mais, 'gera'
    return None, {}, None


def efeitos_da_vida(E, pid, tipo='entrada', ranking_lider=None, ja=None):
    """os efeitos que dão à pessoa a classe da vida e as habilidades dela (o gera e a entrada)"""
    k, mais, via = da_vida(E, pid, ranking_lider, ja)
    if not k: return [], None
    f = ficha_de(E, k)
    if f is None: return [], None
    p = E['gente'][pid]; ef = [['pessoa', pid, f'maestria.{fam}', 'poe', v] for fam, v in sorted(mais.items())]
    ef.append(['pessoa', pid, 'classe', 'toma', dict(chave=k, via=tipo if via == 'gera' else via, **_extra(k, f), voto=(f.get('voto') or (None,))[estado.sorte_fixa(E, f'voto|{pid}').randrange(len(f.get('voto') or (None,)))], nome=f['nome'])])
    g0 = TC.entra(k); ma = dict(p.get('maestria') or {}); ma.update(mais); q = dict(p, maestria=ma)
    import habilidade
    for h in f['H']:
        if h not in H.HABILIDADES or H.apelao(h): continue
        g = min(max(g0, habilidade.GRAU_DA_MAO.get(habilidade.mao_no(q, h), 0)), TC.teto(k), TC.NUCLEO.get(k, {}).get('teto', {}).get(h, 5))
        while g > 0 and habilidade.mao_no(q, h) < H.MAO_DO_GRAU[g]: g -= 1
        tt = H.TETO_TALENTO.get(talento.grau(q, habilidade.caminho_hab(q, h)), H.GM); g = max(0, min(g, tt))
        reg = (p.get('habilidades') or {}).get(h)
        if isinstance(reg, dict) and reg.get('grau', 0) >= g and str(reg.get('origem', '')).startswith('classe:'): continue
        ef.append(['pessoa', pid, 'habilidade', 'aprende', dict(chave=h, origem=f'classe:{k}', grau=g)])
    if f['rar'] in ('Única', 'Lendária'): ef.append(['mundo', 'classes', k, 'poe', dict(dono=pid, desde=_dia(E))])
    return ef, k


def _lider_ranking(E):
    R = (E.get('mundo') or {}).get('ranking') or {}
    lid = R.get('lider') or ((R.get('lista') or [[None]])[0][0] if R.get('lista') else None)
    if lid: return lid
    rv = [(p.get('nivel', 0), q) for q, p in E['gente'].items() if isinstance(p, dict) and p.get('rival') and p.get('estado') == 'vivo']      # (o mundo que nasce: o rival de nível mais alto)
    return max(rv)[1] if rv else None


def gente_entra(E, tipo):
    """os efeitos que dão classe a toda a gente viva (o gera e a entrada): {chave: n} e os efeitos"""
    ef = []; conta = {}; lid = _lider_ranking(E); ja = quantos_tem(E)
    for pid, p in sorted(E['gente'].items()):
        if not isinstance(p, dict) or p.get('estado') != 'vivo' or p.get('jogador') or isinstance(p.get('classe'), dict): continue
        e, k = efeitos_da_vida(E, pid, tipo, lid, ja)
        if k: ef += e; conta[k] = conta.get(k, 0) + 1; ja[k] = ja.get(k, 0) + 1
    return ef, conta


def entrada(E):
    """A ENTRADA DA FASE 4 (uma vez por save): a gente viva com classe (a mesma função pura); os feitos tortos do mundo no oculto; o personagem, o trabalho visto até hoje e
    a OFERTA do que as chaves dele já fecham (nada entra sem o "aceito"). Devolve (evento, linhas da saída inteira)"""
    W = (E.get('mundo') or {}).get('oculto') or {}
    if W.get(MARCO) is not None: sys.exit(f"a entrada das classes já rodou neste save (Dia {W[MARCO]}): não roda duas vezes")
    dia = _dia(E); sem = E['relogio']['semente']; tv = TC.tortos_vale(sem)
    ef = [['mundo', 'oculto', MARCO, 'poe', dia], ['mundo', 'oculto', 'tortos', 'poe', tv]]
    g_ef, conta = gente_entra(E, 'entrada'); ef += g_ef
    L = [f"A ENTRADA DAS CLASSES (a fase 4) · Dia {dia} · semente {sem}", '', f"O catálogo deste mundo: {len(catalogo(E))} classes (calculadas na hora; nada gravado além do que mudou)."]
    porr = {}
    for k, n in conta.items(): r = TC.raridade(k); porr[r] = porr.get(r, 0) + n
    vivos = [q for q, x in E['gente'].items() if isinstance(x, dict) and x.get('estado') == 'vivo' and not x.get('jogador')]
    L.append(f"A gente viva (nomeados e rivais): {len(vivos)}; com classe {sum(conta.values())} ({100 * sum(conta.values()) / max(1, len(vivos)):.1f}%) · sem classe {len(vivos) - sum(conta.values())}")
    L.append('Por raridade: ' + ' · '.join(f"{r} {porr[r]} ({100 * porr[r] / max(1, len(vivos)):.1f}%)" for r in TC.RARIDADES if r in porr))
    L.append('Por classe: ' + ', '.join(f"{ficha_de(E, k)['nome']} {n}" for k, n in sorted(conta.items(), key=lambda x: (-TC.nivel(x[0]), -x[1]))))
    eu = estado.eu(E)
    ev = estado.aplica(E, 'entrada', ef, texto='a entrada das classes (a fase 4): a gente viva com a classe que a mão e a vida explicam; os feitos tortos deste mundo no oculto')
    if eu and E['gente'][eu].get('estado') == 'vivo':
        p = E['gente'][eu]; v = retro_vistos(E, eu)
        estado.aplica(E, 'classe', [['pessoa', eu, 'marca.vistos', 'poe', v], ['pessoa', eu, 'marca.vistos_ev', 'poe', _ultimo_id(E)]], onde=estado.onde(E, eu), quem=[eu], texto='a classe: o trabalho visto até hoje')
        L += ['', f"O PERSONAGEM: {p['nome']} · a mão: " + ', '.join(f"{c} {TC.MAO_DIZ.get(_mao(p, c), _mao(p, c))}" for c in TC.CAMINHOS if _mao(p, c) > 0)]
        L.append('O trabalho visto até hoje (lido do registro): ' + (', '.join(f"{TC.VISTO_DIZ.get(c, c)} {n}" for c, n in sorted(v.items())) or 'nada') + f"; bancada de forja {(p.get('treino') or {}).get('forja', 0)} blocos")
        fr = reconhece(E, eu)
        L += ['', 'O QUE AS CHAVES DELE JÁ FECHAM (a oferta; nada entra sem o "aceito"):'] + ([f"  {x}" for x in fr] or ['  nada'])
        for k, o in (_m(E['gente'][eu]).get('ofertas') or {}).items():
            if o.get('pronta'): L += [f"  {x}" for x in oferta_diz(E, eu, k)]
        perto = [(k, chaves(E, eu, k)[1]) for k, f in catalogo(E).items() if numero(p, f) and not f.get('secreta') and f['rar'] not in ('Mítica', 'Primordial') and pode_ter(E, eu, k, f) and not chaves(E, eu, k)[0]]
        L += ['', 'O que a mão dele já abre e o que falta (o Mestre; à mesa vai só a pista):'] + [f"  {ficha_de(E, k)['nome']} ({ficha_de(E, k)['rar']}): falta {'; '.join(fl)}" for k, fl in perto[:12]]
    L += ['', f"Os feitos tortos deste mundo (SÓ O MESTRE): {', '.join(tv)}", '', f"O evento: #{ev['id'] if ev else '?'} ({len(ef)} efeitos). O estado: " + ('; '.join(estado.valida(E)) or 'inteiro.')]
    return ev, L


def retro_vistos(E, pid):
    """o trabalho visto do personagem desde o começo (a entrada), lido do registro inteiro; as lutas vencidas pelo texto do evento da luta"""
    import atributos
    evs = list(atributos._eventos(E)); v = conta_atos(evs, pid)
    n = sum(1 for e in evs if e.get('tipo') == 'luta' and pid in (e.get('quem') or []) and any(x[:3] == ['pessoa', pid, 'pv'] or x[:2] == ['pessoa', pid] for x in e.get('efeitos') or []) and 'MORREU' not in (e.get('texto') or ''))
    ab = (_m(E['gente'][pid]).get('abates') or 0)
    v['lutas'] = min(n, max(ab, 0)) if ab else 0
    return v


# ---------- AS MEDIDAS DO MUNDO e A ÚNICA (a virada da semana; a estação) ----------
def valores_medida(E, med):
    if med == 'ranking':
        R = (E.get('mundo') or {}).get('ranking') or {}; L = R.get('lista') or []
        return {k: len(L) - i for i, (k, _) in enumerate(L) if E['gente'].get(k, {}).get('estado') == 'vivo'}
    if med == 'caca':
        return {pid: _m(p).get('abates', 0) for pid, p in E['gente'].items() if isinstance(p, dict) and p.get('estado') == 'vivo' and _m(p).get('abates', 0) > 0}
    return {}


def medidas(E, forca_estacao=False):
    """TODA SEMANA a conta (um evento "medida"); NO FIM DA ESTAÇÃO, a Única a quem lidera e tem a mão de Mestre no caminho dela: o personagem recebe a oferta; a gente toma
    (quem tinha a Única a perde: as assinaturas viram comuns, no Perito). Nunca dois donos. Devolve as frases"""
    dia = _dia(E); fim = forca_estacao or ((dia - 1) % M.ESTACAO == 0 and dia > 1); ef = []; L = []; trocas = []
    for med, d in TC.MEDIDAS.items():
        if not d['conta']: continue
        vals = valores_medida(E, med); velho = ((E.get('mundo') or {}).get('medidas') or {}).get(med) or {}
        reg = dict(valores=dict(sorted(vals.items(), key=lambda x: -x[1])[:8]), lider=velho.get('lider'), desde=velho.get('desde'))
        if fim and vals:
            top = max(vals, key=lambda k: (vals[k], k))
            if top != velho.get('lider'): reg.update(lider=top, desde=dia)
            trocas.append((med, top))
        if reg != velho: ef.append(['mundo', 'medidas', med, 'poe', reg])
    if ef: estado.aplica(E, 'medida', ef, texto='as medidas das classes (a semana)')
    for med, top in trocas: L += _unica(E, med, top)
    return L


def _unica(E, med, top):
    u = TC.MEDIDAS[med]['unica']; f = ficha_de(E, u); x = E['gente'][top]
    cam = TC.MEDIDAS[med]['caminho']; mao = _armas(x)[0][0] if cam == 'arma' else _mao(x, cam)
    dono = estado._dono_de(E, u)
    if dono == top or mao < TC.UNICA_MAO: return []
    if x.get('jogador'):
        if not vale(E): return []
        o = _oferta(x, u); o.update(dia=_dia(E), pronta=True, medida=med); ofs = dict(_m(x).get('ofertas') or {}); ofs[u] = o
        estado.aplica(E, 'classe', [['pessoa', top, 'marca.ofertas', 'poe', ofs]], onde=estado.onde(E, top), quem=[top], texto=f"a Única da medida: {f['nome']}")
        return [f"O MUNDO RECONHECE: {f['nome']} (Única; o primeiro de {TC.MEDIDAS[med]['nome']} por uma estação)"]
    ef = []
    if dono:
        e1, _ = _sai_da_classe(E, dono, u); ef += e1
    c0 = x.get('classe') if isinstance(x.get('classe'), dict) else None
    if c0:
        if isinstance(x.get('classe2'), dict): ef += _sai_da_classe(E, top, x['classe2']['chave'], 'classe2')[0]
        ef += _sai_da_classe(E, top, c0['chave'])[0]
    ef.append(['pessoa', top, 'classe', 'toma', dict(chave=u, via='medida', nome=f['nome'], **_extra(u, f))])
    ef += _h_entra(E, top, u, f, TC.entra(u)); ef.append(['mundo', 'classes', u, 'poe', dict(dono=top, desde=_dia(E))])
    try: estado.aplica(E, 'classe', ef, onde=estado.onde(E, top), quem=[top] + ([dono] if dono else []), texto=f"a Única passa: {f['nome']}")
    except SystemExit: return []
    return [f"(só o Mestre) {f['nome']} passa a {x['nome']}" + (f" (de {E['gente'][dono]['nome']})" if dono else '')]


# ---------- A MISSÃO OCULTA (o pedido de confiança; projeto/etapa_classes/MISSAO_OCULTA.md) ----------
def _aonde(E, casa):
    """(a equipe, feitiços) os lugares a que se manda alguém de confiança: os de povo, com estrada aberta até lá (num save sem estrada, qualquer um que não seja sala de masmorra). O sorteio era entre todos os lugares do
    save, e quatro em cada cinco pedidos saíam numa sala que ninguém de fora conhece ("levar uma encomenda a o pátio de dentro")"""
    import regiao
    L = sorted(l for l in E['lugares'] if l != casa and not str(l).startswith('estrada') and E['lugares'][l].get('tipo') != 'sala'); P = [l for l in L if regiao.povoado(E, l)]
    return [l for l in P if regiao.caminho(E, casa, l)] or P or L or sorted(E['lugares'])


def _pedido(E, q, eu):
    x = E['gente'][q]; m = TC.missao_de(E['relogio']['semente'], q, x.get('papel'))
    r = estado.sorte_fixa(E, f'missao_alvo|{q}')
    ermos = sorted(l for l, z in E['lugares'].items() if l != x.get('lugar') and z.get('tipo') == 'ermo') if m['tipo'] == 'visita' else []      # (a equipe, o jogador de ofício) a visita pode ser ao mato; a encomenda, só a lugar de gente
    m['alvo'] = r.choice(_aonde(E, x.get('lugar')) + ermos)
    return m


def _missao_frase(E, q, m):
    x = E['gente'][q]; ha = m.get('alvo') in E['lugares']; a_l = __import__('masmorra')._a(E, m['alvo']) if ha else f"a {m.get('alvo')}"; em_l = estado.em(E, m['alvo']) if ha else f"em {m.get('alvo')}"
    t = {'entrega': f"levar uma encomenda {a_l}", 'visita': f"ir ver como estão as coisas {em_l}", 'caca': f"matar {m['n']} bichos do ermo que rondam",
         'recado': 'levar um recado que ninguém mais pode ouvir', 'segredo': 'guardar um segredo que lhe confia e trazê-lo de volta na hora certa', 'vinganca': 'cobrar uma ofensa antiga que lhe fizeram'}[m['tipo']]
    t = __import__('tramas').dita(E, q, m) or t      # (variedade) a frase é a da alma de quem pede, ou a da versão do pedido
    b = max(0, x.get('moedas') or 0); pg = m['paga']         # (a equipe, o jogador de ofício) prometia 25 de prata de quem não tem uma moeda
    paga = f"paga {pg} de prata" if b >= pg else f"queria pagar {pg} de prata, e hoje tem {b}" if b else 'não tem prata para pagar: pede pela confiança'
    return f"{x['nome']} confia em você e pede: {t} (até o Dia {m['ate']}; {paga})"


def _missoes_abrem(E, pid, L):
    """os pedidos de confiança que abrem agora: quem tem nome e confia (opinião 4 ou mais) e o feito (a mão de Treinado no caminho do papel dele, ou a fama 10)"""
    import gente
    p = E['gente'][pid]; ms = dict(_m(p).get('missoes') or {}); fechadas = set(((E.get('mundo') or {}).get('oculto') or {}).get('missoes_fechadas') or [])
    ef = []; mudou = False; lid = estado.onde(E, pid)
    for q, m in list(ms.items()):                            # o que o script vê cumprir (a entrega e a visita: estar lá; a caça: os bichos)
        if m.get('feito'): continue
        if m['tipo'] in ('entrega', 'visita') and (E['lugares'].get(m.get('alvo')) or {}).get('tipo') == 'sala' and lid != m['alvo']: m = ms[q] = dict(m, alvo=_pedido(E, q, pid)['alvo']); mudou = True; L.append('O PEDIDO, MELHOR DITO. ' + _missao_frase(E, q, m))      # (a equipe, feitiços) o que um save de antes abriu numa sala
        if (m['tipo'] in ('entrega', 'visita') and lid == m.get('alvo')) or (m['tipo'] == 'caca' and _m(p).get('abates', 0) - m.get('abates0', 0) >= m['n']):
            ms[q] = dict(m, feito=True); mudou = True; L.append(f"O PEDIDO DE {E['gente'][q]['nome'].upper()} está feito: volte a {E['gente'][q]['nome']} (`classe.py missao cumpre {q}`)")
    if len([1 for m in ms.values() if not m.get('feito')]) < TC.MISSAO_ABERTAS:
        for q, x in sorted(E['gente'].items()):
            if q == pid or q in ms or q in fechadas or not isinstance(x, dict) or x.get('estado') != 'vivo' or x.get('rival') or x.get('lugar') != lid: continue
            if not any(mm.get('de') == pid for mm in x.get('memoria') or []): continue
            if gente.opiniao(E, q, pid)[0] < TC.MISSAO_OPINIAO: continue
            c = TC.PAPEL_CAMINHO.get(x.get('papel'))
            if not ((c and ((_armas(p)[0][0] if c == 'arma' else _mao(p, c)) >= TC.MISSAO_MAO)) or (p.get('fama') or 0) >= TC.MISSAO_FAMA): continue
            m = __import__('tramas').pedido_proprio(E, q, pid, _pedido(E, q, pid), ms); m.update(dia=_dia(E), ate=_dia(E) + m['prazo'], abates0=_m(p).get('abates', 0)); ms[q] = m; mudou = True      # (variedade) nenhum pedido igual a outro aberto
            L.append('UM PEDIDO DE CONFIANÇA. ' + _missao_frase(E, q, m)); break
    if mudou: ef.append(['pessoa', pid, 'marca.missoes', 'poe', ms])
    lugar_s = TC.segredo_de(E['relogio']['semente'], lid)
    if lugar_s and _mao(p, lugar_s['caminho']) >= TC.MISSAO_MAO and f"escrito:{lugar_s['caminho']}" not in _segredos(p) and _segredos_lugar_ok(E, lid):
        ef.append(['pessoa', pid, 'marca.segredos', 'poe', _segredos(p) + [f"escrito:{lugar_s['caminho']}"]])
        L.append(f"AQUI HÁ ALGO: {lugar_s['o_que']}, que só quem sabe de {lugar_s['caminho']} entende (o escrito: `classe.py segredo CHAVE com=escrito`, {TC.SEGREDO['escrito_blocos']} blocos)")
    return ef


def _segredos_lugar_ok(E, lid):
    ls = [l for l in sorted(E['lugares']) if TC.segredo_de(E['relogio']['semente'], l)]
    return lid in ls[:TC.SEGREDO_LUGAR['max']]


def missao_cumpre(E, pid, q):
    """o pedido cumprido: a paga do bolso de quem pede (a prata nunca aparece nem some), a confiança (+2), e, 1 em 4, a chave segredo de uma Épica da mãe do papel dele"""
    import gente
    p = E['gente'][pid]; ms = dict(_m(p).get('missoes') or {}); m = ms.get(q) or sys.exit(f"não há pedido aberto de {q}")
    x = E['gente'][q]
    if TC.MISSAO_TIPOS[m['tipo']]['ve'] == 'script' and not m.get('feito'): sys.exit(f"o pedido de {x['nome']} ainda não está feito ({m['tipo']})")
    if TC.MISSAO_TIPOS[m['tipo']]['ve'] == 'script' and estado.onde(E, pid) != estado.onde(E, q): sys.exit(f"{x['nome']} está {estado.em(E, estado.onde(E, q))}: é lá que se dá o pedido por cumprido. Nada mudou.")      # (a equipe, o jogador de ofício) "volte a ele", e de longe também valia
    pg = min(m['paga'], max(0, x.get('moedas', 0))); ms.pop(q)
    ef = [['pessoa', pid, 'marca.missoes', 'poe', ms], ['mundo', 'oculto', 'missoes_fechadas', 'poe', list(((E.get('mundo') or {}).get('oculto') or {}).get('missoes_fechadas') or []) + [q]]]
    if pg: ef += [['pessoa', q, 'moedas', 'soma', -pg], ['pessoa', pid, 'moedas', 'soma', pg]]
    ef += gente.lembra(E, q, pid, 'cumpriu o pedido de confiança', 2, ajudou=True)
    ef += __import__('tramas').fim_pedido(E, q, m, ef)      # (variedade)
    L = [f"O PEDIDO DE {x['nome'].upper()} CUMPRIDO: {pg} de prata" + (' (era o que havia na bolsa)' if pg < m['paga'] else '')]
    if (x2 := __import__('tramas').pedido_diz(E, q, m)): L.append(x2)      # (variedade)
    c = TC.PAPEL_CAMINHO.get(x.get('papel'))
    if m.get('segredo') and c and c != 'arma':
        ef.append(['pessoa', pid, 'marca.segredos', 'poe', _segredos(p) + [f'caminho:{c}']]); L.append(f"{x['nome']} lhe conta o que só os de {c} sabem (a chave segredo de uma Épica de {c})")
    estado.aplica(E, 'missao' if 'missao' in M.EVENTOS else 'classe', ef, onde=estado.onde(E, pid), quem=[pid, q], texto=f"o pedido de confiança de {x['nome']}")
    return L + reconhece(E, pid)


def _missoes_vencem(E, pid):
    p = E['gente'][pid]; ms = dict(_m(p).get('missoes') or {}); ef = []; fech = list(((E.get('mundo') or {}).get('oculto') or {}).get('missoes_fechadas') or [])
    import gente; mudou = False      # (variedade)
    for q, m in list(ms.items()):
        if m['ate'] < _dia(E):
            if (g := __import__('tramas').guardou(E, m)): ms[q] = g; mudou = True; continue      # (variedade) o segredo guardado até o fim está feito
            ms.pop(q); fech.append(q); ef += __import__('tramas').pedido_vencido(E, q, m, ef)      # (variedade)
            ef += gente.lembra(E, q, pid, 'deixou o pedido de confiança sem fazer', TC.MISSAO_FALHA)
    if ef or mudou or len(ms) != len(_m(p).get('missoes') or {}):      # (variedade)
        ef = [['pessoa', pid, 'marca.missoes', 'poe', ms], ['mundo', 'oculto', 'missoes_fechadas', 'poe', fech]] + ef
    return ef


# ---------- A VIRADA (o dia: a morte leva as classes, a penitência vence, os pedidos vencem, a semana conta) ----------
def virada(E):
    if not vale(E): return
    dia = _dia(E); ef = []; eu = estado.eu(E)
    for pid, p in E['gente'].items():
        if not isinstance(p, dict) or p.get('estado') != 'morto': continue
        for campo in ('classe2', 'classe'):
            c = p.get(campo)
            if isinstance(c, dict):
                ef.append(['pessoa', pid, campo, 'deixa', None])
                if c.get('rar') in ('Única', 'Lendária'): ef.append(['mundo', 'classes', c['chave'], 'poe', dict(dono=None, desde=dia, legado=pid if c.get('rar') == 'Lendária' else None)])
    if ef: estado.aplica(E, 'virada', ef, texto='a morte leva as classes (a Lendária volta ao legado)')
    if eu and E['gente'][eu].get('estado') == 'vivo':
        p = E['gente'][eu]; c = p.get('classe'); ef = []
        if isinstance(c, dict) and c.get('apagada') and c['apagada']['ate'] < dia:
            e1, _ = _sai_da_classe(E, eu, c['chave']); ef += e1 + [['pessoa', eu, 'classe', 'fecha', c['chave']]]
            E['turno']['notas'].append(f"(à mesa) a penitência venceu: {c['nome']} se perde, e a porta fecha")
        ef += _missoes_vencem(E, eu)
        if ef: estado.aplica(E, 'classe', ef, onde=estado.onde(E, eu), quem=[eu], texto='a classe na virada')
        reconhece(E, eu, grava_vistos=True)
    if (E.get('mundo') or {}).get('meta') and (dia - 1) % M.SEMANA == 0:
        for x in medidas(E): E['turno']['notas'].append(x if x.startswith('(só') else f"(à mesa) {x}")


# ---------- A MESA ----------
def _unicas_linha(E, pid, c):
    """(a etapa 310, a parte 10) a linha curta das únicas desta classe: o nome, a ordem, o limite, o que está gasto agora; as passivas, só o nome"""
    import unica
    P, ps = TC.do_registro(c, E['relogio']['semente']); at = unica.linhas(E, pid, so=P + ps); nomes = [unica.diz(k, None, True) for k in ps + P if (unica.U.hab(k) or {}).get('quando') == 'passiva']
    return [f"ÚNICA{'S' if len(at) > 1 else ''}: " + ' · '.join(at) + (f" · sempre: {', '.join(nomes)}" if nomes else '')] if at else [f"SÓ DA CLASSE: {', '.join(nomes)}"] if nomes else []


def linha_classe(E, pid, campo='classe'):
    p = E['gente'][pid]; c = p.get(campo)
    if not isinstance(c, dict): return []
    if c.get('apagada'): return [f"CLASSE{' 2' if campo == 'classe2' else ''}: {c['nome']} ({c['rar']}) · APAGADA ({c['apagada']['motivo']}) · a penitência até o Dia {c['apagada']['ate']}"]
    hs = _h_suas(p, c['chave'], ficha_de(E, c['chave'])); fal = _falta_degrau(E, pid, campo)
    hd = ', '.join(f"{H.HABILIDADES[h]['nome']} no {H.GRAUS[r.get('grau', 0)]}" for h, r in hs.items())
    return [f"CLASSE{' 2' if campo == 'classe2' else ''}: {c['nome']} ({c['rar']}) · {TC.DEGRAUS[c.get('degrau', 0)]}" + (f" · {hd}" if hd else '') + (f" · voto: {TC.VOTOS[c['voto']]['nome']}" if c.get('voto') else '')
            + (__import__('ramos').no_nome(E, pid) if campo == 'classe' else '') + (f" · para {TC.DEGRAUS[c.get('degrau', 0) + 1]}: {'; '.join(fal)}" if fal else '')] + _unicas_linha(E, pid, c) + (__import__('unica_oficio').em_curso_diz(E, pid) if campo == 'classe' else [])      # (variedade)


def pista(E, pid):
    """A PISTA (8.2): a classe mais perto na linha do personagem (a mão já fecha), e quem conta como a ganhou (quem a tem, ou o papel que sabe dela). Uma só."""
    p = E['gente'][pid]; c1 = p.get('classe') if isinstance(p.get('classe'), dict) else None
    melhor = None; forte = _caminho_forte(p)
    for k, f in catalogo(E).items():
        if f.get('secreta') or f['rar'] in ('Mítica', 'Primordial', 'Única', 'Lendária') or k not in TC.NUCLEO or not numero(p, f) or not pode_ter(E, pid, k, f): continue
        if c1 and TC.nivel(k) <= TC.nivel(c1['chave']): continue
        if f['feito'][0] == 'prova' and _oferta(p, k).get('prova'): continue
        chave_ = (-(forte in f['maes'] or (forte in TC.MAOS and 'arma' in f['maes'])), TC.nivel(k), k)
        if melhor is None or chave_ < melhor[0]: melhor = (chave_, k)
    melhor = melhor[1] if melhor else None
    if not melhor: return []
    f = ficha_de(E, melhor); fonte = pista_de(E, melhor, estado.onde(E, pid))
    if not fonte: return []
    como = {'visto': ' ou '.join(f"{n} {TC.VISTO_DIZ.get(x, 'blocos de bancada')}" for x, n in f['feito'][1]) if f['feito'][0] == 'visto' else '', 'exame': TC.EXAMES[f['feito'][1]]['diz'] if f['feito'][0] == 'exame' else '', 'prova': TC.PROVAS[f['feito'][1]]['diz'] if f['feito'][0] == 'prova' else '',
            'mundo': f['feito'][1] if len(f['feito']) > 1 else ''}.get(f['feito'][0], '')
    return [f"PISTA: {fonte} fala d{'a' if f['nome'].startswith('a ') else 'o'} {f['nome'].split(' ', 1)[1]} ({f['rar']}): «{como}»" + (f" (prova: `classe.py prova {melhor}`)" if f['feito'][0] == 'prova' else '')]


def pista_de(E, k, lid=None):
    """a fonte de pista de uma classe no mundo: quem a tem (perto primeiro), ou quem tem o papel que sabe dela; a Única e a Lendária, a crônica"""
    f = ficha_de(E, k)
    if f is None: return None
    quem = [q for q, x in sorted(E['gente'].items()) if isinstance(x, dict) and x.get('estado') == 'vivo' and isinstance(x.get('classe'), dict) and x['classe']['chave'] == k]
    if quem:
        q = next((q for q in quem if E['gente'][q].get('lugar') == lid), quem[0]); return E['gente'][q]['nome']
    if f['rar'] in ('Única', 'Lendária') or f.get('secreta'): return 'a crônica' if (E.get('mundo') or {}).get('cronica') else None
    pap = TC.PISTA_PAPEL.get(f['maes'][0] if f['maes'] else 'arma')
    q = next((q for q, x in sorted(E['gente'].items()) if isinstance(x, dict) and x.get('estado') == 'vivo' and x.get('papel') == pap and (lid is None or x.get('lugar') == lid)), None) \
        or next((q for q, x in sorted(E['gente'].items()) if isinstance(x, dict) and x.get('estado') == 'vivo' and x.get('papel') == pap), None)
    return f"{E['gente'][q]['nome']} ({pap})" if q else None


def voce(E):
    if not vale(E): return []
    pid = estado.eu(E)
    if not pid: return []
    p = E['gente'][pid]; L = linha_classe(E, pid) + linha_classe(E, pid, 'classe2')
    for k, o in (_m(p).get('ofertas') or {}).items():
        if o.get('pronta'):
            f = ficha_de(E, k); L.append(f"OFERTA DE CLASSE: {f['nome']} ({'Secreta' if f.get('secreta') else f['rar']}) · `classe.py ver` diz o que dá, custa e deixa · `classe.py aceita {k}` ou `recusa {k}`")
        elif o.get('prova') == 'declarada': L.append(f"PROVA DECLARADA: {ficha_de(E, k)['nome']} (a próxima luta de verdade decide)")
    L += pista(E, pid)
    for q, m in (_m(p).get('missoes') or {}).items(): L.append(('PEDIDO FEITO (volte): ' if m.get('feito') else 'PEDIDO: ') + _missao_frase(E, q, m))
    return L


def so_mestre(E):
    if not vale(E): return []
    pid = estado.eu(E); L = [f"classes: os feitos tortos deste mundo: {', '.join(TC.tortos_vale(E['relogio']['semente']))}"]
    if not pid: return L
    if __import__('explica').sabe(E, pid, 'mestre'): L = []      # (as pequenas coisas) a lista dos feitos tortos é a mesma o ano todo
    p = E['gente'][pid]; W = (E.get('mundo') or {}).get('oculto') or {}
    cd = W.get(f'cadeia_{pid}')
    if cd and (_m(p).get('cadeia') or {}).get('faltam'): L.append(f"classes: o prazo da cadeia (oculto): Dia {cd['prazo']}" + (' VENCIDO: +4 na dureza das obras que faltam' if cd['prazo'] < _dia(E) else ''))
    import gente
    perto = []
    for q, x in sorted(E['gente'].items()):
        if q == pid or not isinstance(x, dict) or x.get('estado') != 'vivo' or x.get('rival') or q in (W.get('missoes_fechadas') or []) or q in (_m(p).get('missoes') or {}): continue
        if not any(mm.get('de') == pid for mm in x.get('memoria') or []): continue
        v = gente.opiniao(E, q, pid)[0]
        if TC.MISSAO_PERTO <= v < TC.MISSAO_OPINIAO: perto.append(f"{x['nome']} ({v}: {TC.missao_de(E['relogio']['semente'], q, x.get('papel'))['tipo']})")
    if perto: L.append('classes: pedidos selados perto de abrir: ' + ', '.join(perto[:5]))
    sec = [k for k in (_m(p).get('tortos') or [])]
    if sec: L.append(f"classes: feitos tortos dele: {', '.join(sec)}")
    return L


def ver(E, pid):
    p = E['gente'][pid]; L = [f"AS CLASSES DE {p['nome'].upper()}"] + (linha_classe(E, pid) + linha_classe(E, pid, 'classe2') or ['sem classe'])
    for c in ('classe', 'classe2'):                         # (a etapa 310, a parte 10) as únicas inteiras, com os números do degrau de agora
        if isinstance(p.get(c), dict) and not p[c].get('apagada'): P, ps = TC.do_registro(p[c], E['relogio']['semente']); L += _unicas_diz(dict(P=P, ps=ps), p[c].get('degrau', 0), __import__('unica').veio_de(E, p))
    for k, o in (_m(p).get('ofertas') or {}).items():
        if o.get('pronta'): L += [''] + ['OFERTA: ' + x if i == 0 else '  ' + x for i, x in enumerate(oferta_diz(E, pid, k))]
        elif o.get('volta'): L.append(f"{ficha_de(E, k)['nome']}: recusada; volta no Dia {o['volta']}")
    L += [''] + (pista(E, pid) or ['(nenhuma pista agora)'])
    for q, m in (_m(p).get('missoes') or {}).items(): L.append(_missao_frase(E, q, m))
    if p.get('classes_fechadas'): L.append('Fechadas: ' + ', '.join(ficha_de(E, k)['nome'] for k in p['classes_fechadas'] if ficha_de(E, k)))
    return L


def ficha_diz(E, pid, k, mestre=False):
    p = E['gente'][pid]; f = ficha_de(E, k) or sys.exit(f'não há a classe "{k}"')
    conhece = mestre or k in (_m(p).get('ofertas') or {}) or any(isinstance(p.get(c), dict) and p[c]['chave'] == k for c in ('classe', 'classe2')) or (k in TC.NUCLEO and not f.get('secreta'))
    if not conhece: sys.exit('essa classe o personagem não conhece')
    L = [f"{_nome(f)} ({f['rar']}{', Secreta' if f.get('secreta') else ''}) · mães: {', '.join(f['maes'])}", 'Assinaturas: ' + (' · '.join(_assin_diz(f, TC.entra(k))) or 'só o que é dela')] + _unicas_diz(f) + [f"Fraqueza: {f['fraqueza']}"]
    if f.get('voto'): L.append('Voto: ' + ' ou '.join(TC.VOTOS[x]['nome'] for x in f['voto']))
    if f.get('fardo'): L.append(f"Fardo: {f['fardo']}")
    if mestre: L.append(f"As chaves: a mão {_num_diz(f)} · o feito {f['feito']} · {'o segredo' if f['rar'] == 'Épica' else ''}")
    return L


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    if __import__('unica_gente').comando('classe'): sys.exit()      # (a etapa 310, a parte 10) a ordem de uma única da gente
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit()
    op = dict(x.split('=', 1) for x in a if '=' in x and not x.startswith('"')); pos = [x for x in a[1:] if '=' not in x]
    pos = __import__('sombra').palavras('classe', [a[0]] + pos, op)[1:]      # (o que sobra) a palavra e a opção que o comando não conhece recusam aqui: tabelas_palavras.py
    E = estado.carrega(); pid = op.get('quem') or estado.eu(E)
    cmd = a[0]
    if cmd == 'entrada':
        ev, L = entrada(E); estado.grava(E)
        os.makedirs(os.path.join(estado.pasta(), 'saidas'), exist_ok=True)
        arq = os.path.join(estado.pasta(), 'saidas', 'entrada_classes.txt'); open(arq, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
        print('\n'.join(L)); print(f"\n(a saída inteira: {arq})"); sys.exit()
    if not vale(E): sys.exit('as classes ainda não entraram neste save: `python3 classe.py entrada` (uma vez)')
    if not pid or pid not in E['gente']: sys.exit('não há o personagem')
    pede = dict(ficha=(1, 'a classe: `classe.py ficha CHAVE`'), aceita=(1, 'a classe da oferta: `classe.py aceita CHAVE`'), recusa=(1, 'a classe da oferta: `classe.py recusa CHAVE`'), prova=(1, 'a classe da prova: `classe.py prova CHAVE`'),
                exame=(1, 'a classe do exame e diante de quem: `classe.py exame CHAVE com=ID`'), segredo=(1, 'a classe Épica e quem a ensina: `classe.py segredo CHAVE com=ID` (ou `com=escrito`)'),
                visto=(2, f"o contador ({', '.join(TC.VISTO_DIZ)}) e quantos: `classe.py visto CONTADOR N`"), torto=(1, 'o feito torto: `classe.py torto TORTO`'), voto=(1, 'se o voto quebra ou se é a penitência: `classe.py voto quebra "o que"`')).get(cmd)
    if pede and len(pos) < pede[0] or cmd == 'missao' and pos[:1] == ['cumpre'] and len(pos) < 2: sys.exit(f"falta dizer {pede[1] if pede else 'de quem é o pedido: `classe.py missao cumpre ID`'}. Nada mudou.")      # (a equipe, acertos) uma frase, em vez de um erro de programa
    if cmd == 'ver': print('\n'.join(ver(E, pid))); sys.exit()
    if cmd == 'ficha': print('\n'.join(ficha_diz(E, pid, pos[0], op.get('mestre') == '1'))); sys.exit()
    if cmd == 'reconhece': L = reconhece(E, pid, grava_vistos=True)
    elif cmd == 'aceita': L = aceita(E, pid, pos[0], op.get('voto'))
    elif cmd == 'recusa': L = recusa(E, pid, pos[0])
    elif cmd == 'prova': L = prova(E, pid, pos[0])
    elif cmd == 'exame': L = exame(E, pid, pos[0], op.get('com') or sys.exit('o exame pede com=PID'))
    elif cmd == 'segredo': L = segredo(E, pid, pos[0], op.get('com') or sys.exit('o segredo pede com=PID ou com=escrito'))
    elif cmd == 'missao':
        if pos and pos[0] == 'cumpre': L = missao_cumpre(E, pid, pos[1])
        else: L = [_missao_frase(E, q, m) + (f" · FEITO: volte a {E['gente'][q]['nome']} (`classe.py missao cumpre {q}`)" if m.get('feito') else '') for q, m in (_m(E['gente'][pid]).get('missoes') or {}).items()] or ['nenhum pedido aberto']
    elif cmd == 'cadeia': L = cadeia(E, pid, op.get('obra') or sys.exit('a cadeia pede obra=IID'))
    elif cmd == 'feito': L = feito(E, pid, pos[0] if pos and not pos[0].startswith('dureza') and TC.existe(pos[0]) else None, estado.numero_dito(op.get('dureza', 0), 'a dureza do feito (a escala vai de 1 a 5)', 0, 5), ' '.join(x for x in pos if not TC.existe(x)) or 'o feito', op.get('noticia') == '1')
    elif cmd == 'visto': L = visto(E, pid, pos[0], estado.numero_dito(pos[1], 'quantos foram vistos', 1, 400))
    elif cmd == 'torto': L = torto(E, pid, pos[0]) or ['nada muda']
    elif cmd == 'presa': L = presa(E, pid, ' '.join(pos) or sys.exit('a presa pede o nome'))
    elif cmd == 'voto':
        txt = ' '.join(pos[1:]) or 'o voto'
        L = quebra_voto(E, pid, txt, 'mestre') if pos[0] == 'quebra' else penitencia(E, pid, txt)
    else: print(__doc__); sys.exit()
    estado.grava(E); print('\n'.join(L or ['nada muda']))
