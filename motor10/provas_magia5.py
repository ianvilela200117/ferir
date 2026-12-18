#!/usr/bin/env python3
"""O BANCO DA FASE 5b NO MUNDO: O GRAU 5 (o desenho: projeto/etapa_magia5/DESENHO.md, 7 e 8; a regra: projeto/etapa_magia5/regras_magia5.md, o capítulo 36).
A parte da luta (MU6 a régua dos 24, MU7 o grau 5, MU9 o calejo, MU10 os freios na luta, MU11 o robô, MU12 o sangue) está no `provas.py [N] magia5`; aqui, o que o grau 5 deixa no mundo.
Tudo roda em mundos gerados e em pastas de rascunho; a entrada de verdade, numa CÓPIA do mundo/: nada toca um save de verdade.
  MU8  o preço (1.000 lances de grau 5 em cada moeda, a luta que volta ao estado: o núcleo Lendário some; a idade soma o décimo do povo, e acima do máximo morre no fim da luta;
       a Mana máxima à metade por 28 dias, e o segundo no prazo pede outra moeda; o lugar maldito por uma estação; a notícia; cada lance, um evento; a virada tira o que venceu)
  MU10 os freios no mundo (a porta do estudo: a mão Lendária, o feito, só o escrito ou o túmulo, os 486 blocos; o grau 5 não se grava em peça)
  MU13 a entrada (os cinco escritos nos tesouros pela semente, em oculto; ninguém vivo sabe um grau 5; um evento; a segunda recusa; o estado inteiro; determinística;
       o save de hoje carrega antes dela; na cópia do mundo/, a MESA quase não cresce)
Uso: python3 provas_magia5.py [so=MU8,MU13] [lances=1000]      (dentro do provas_mundo.py roda inteiro)"""
import sys, os, io, copy, json, shutil, tempfile, contextlib, subprocess
import estado, tabelas as T, tabelas_magia_mundo as W

AQUI = os.path.dirname(os.path.abspath(__file__))


def quieto(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **k)


def recusa(f, *a, **k):
    try: quieto(f, *a, **k); return None
    except SystemExit as e: return str(e)


@contextlib.contextmanager
def rascunho():
    d = tempfile.mkdtemp(prefix='m10_magia5_'); velho = os.environ.get('MOTOR10_MUNDO'); os.environ['MOTOR10_MUNDO'] = d
    try: yield d
    finally:
        if velho is None: os.environ.pop('MOTOR10_MUNDO', None)
        else: os.environ['MOTOR10_MUNDO'] = velho
        shutil.rmtree(d, ignore_errors=True)


def mundo(s):
    import gera
    E, _ = quieto(gera.mundo, s); return E


def sn(x): return 'sim' if x else 'NÃO'
def _mestre(E, ef, txt='o banco da 5b'): return quieto(estado.aplica, E, 'mestre', ef, texto=txt)


def lancador(E, k='hora-parada', mao=8, feito=True):
    """um adulto vivo do mundo gerado, com idade escrita, vira lançador Lendário da tradição de `k` (pela mão do Mestre), sabendo `k`; devolve o id"""
    t = T.FEITICOS[k]['de']
    pid = next(q for q, p in sorted(E['gente'].items()) if isinstance(p, dict) and p.get('estado') == 'vivo' and isinstance(p.get('idade'), int) and 25 <= p['idade'] <= 50
               and estado.povo(p) == 'humano' and not p.get('jogador') and not p.get('feiticos'))
    ef = [['pessoa', pid, 'tradicao', 'poe', t], ['pessoa', pid, f'maestria.{t}', 'poe', mao], ['pessoa', pid, 'feitico', 'aprende', k]]
    if feito: ef.append(['pessoa', pid, f'marca.feito5_{t}', 'poe', E['relogio']['dia']])
    _mestre(E, ef); return pid


# ---------- MU8 ----------
def mu8(lances=1000):
    import luta, ato, provas as P, noticias
    ruins = []; C = dict(nucleo=0, anos=0, morreu=0, mana=0, nao=0, maldito=0, noticia=0)
    with rascunho():
        E = mundo(5); pid = lancador(E); p = E['gente'][pid]; dia = E['relogio']['dia']; lid = estado.onde(E, pid)
        nuc = __import__('itens').item('nucleo', 5, 'o núcleo da prova', dono=pid)
        quieto(estado.aplica, E, 'gera', [['item', 'nasce', nuc]], texto='o banco: o núcleo Lendário'); nid = f"i{E['itens']['seq']:04d}"
        mx = (estado._povo_reg(p).get('vida') or (16, 60, 90))[2]; anos = W.anos_grau5(mx)
        D0 = luta.D; luta.semente(5801)
        try:
            for moeda in ('nucleo', 'anos', 'mana'):
                for i in range(lances):
                    E1 = copy.deepcopy(E); q = E1['gente'][pid]
                    velho = moeda == 'anos' and i % 4 == 3                    # um em quatro paga os anos perto do fim da vida: passa do máximo
                    if velho: _mestre(E1, [['pessoa', pid, 'idade', 'poe', mx - anos + 1]])
                    id0 = q['idade']; mm0 = estado.mana_max(q); n0 = len(E1['_novos']); nt0 = len((E1['mundo'].get('noticias') or {}))
                    d = estado.lutador(E1, pid); d['g5_moedas'] = [x for x in d['g5_moedas'] if x['m'] == moeda]
                    if moeda == 'nucleo' and d['g5_moedas'] != [dict(m='nucleo', item=nid, nome='o núcleo da prova')]: ruins.append(f'o núcleo não vai à luta: {d["g5_moedas"]}'); break
                    S = luta.nova([d], [P.gm('o outro', amuleto=2)], quieto=True, inicio='perto')
                    if velho:                                  # o robô nunca paga com a vida: os anos que matam, só por ordem (a de quem o jogador comanda: preco=anos)
                        f = S['L'][0]; f['_restam'] = 2; quieto(__import__('magia').lanca, S, f, 'hora-parada', 'o outro', preco='anos')
                    luta.corre(S)
                    f = S['L'][0]
                    if not f.get('g5_pagos'): C['nao'] += 1; continue
                    quieto(ato.luta_fecha, E1, S); q = E1['gente'][pid]; evs = E1['_novos'][n0:]
                    if len(evs) != 1 or evs[0]['tipo'] != 'luta': ruins.append(f'{moeda} {i}: {len(evs)} eventos'); continue
                    if moeda == 'nucleo':
                        C['nucleo'] += 1
                        if nid in E1['itens']['itens']: ruins.append(f'{i}: o núcleo não sumiu')
                    elif moeda == 'anos':
                        C['anos'] += 1
                        if velho:
                            C['morreu'] += q['estado'] == 'morto'
                            if q['estado'] != 'morto' or q['idade'] != mx: ruins.append(f'{i}: passou do máximo e não morreu ({q["estado"]}, {q["idade"]})')
                        elif q['idade'] != id0 + anos: ruins.append(f'{i}: a idade {id0} → {q["idade"]} (o décimo: {anos})')
                    else:
                        C['mana'] += 1
                        if q.get('mana_funda') != dia + W.GRAU5['mana_dias'] or estado.mana_max(q) != int(mm0 * W.GRAU5['mana']): ruins.append(f'{i}: a Mana funda {q.get("mana_funda")}, a máxima {mm0} → {estado.mana_max(q)}')
                        if q['estado'] == 'vivo' and any(x['m'] == 'mana' for x in estado.grau5_da_luta(E1, pid)['g5_moedas']): ruins.append(f'{i}: o segundo no prazo ainda paga com a Mana funda')
                    mo = E1['lugares'][lid].get('maldito')
                    C['maldito'] += bool(isinstance(mo, dict) and mo.get('grau5') and mo.get('ate') == dia + W.GRAU5['maldito_dias'])
                    nts = [x for x in (E1['mundo'].get('noticias') or {}).values() if 'grau5' in (x.get('tags') or [])]
                    C['noticia'] += len((E1['mundo'].get('noticias') or {})) > nt0 and bool(nts)
                    if i < 15:
                        Pr = estado.valida(E1)
                        if Pr: ruins.append(f'{moeda} {i}: {Pr[:2]}')
        finally: luta.D = D0
        # a virada tira a Mana funda e o lugar maldito que venceram
        E2 = copy.deepcopy(E); d2 = E2['relogio']['dia']
        _mestre(E2, [['pessoa', pid, 'mana_funda', 'poe', d2], ['lugar', lid, 'maldito', 'poe', dict(nome='o rastro da prova', cat=2, tipo='azar', condicao=dict(tipo='sair', lugar=lid), ate=d2, grau5='hora-parada')]])
        meio = estado.mana_max(E2['gente'][pid]); quieto(__import__('magia_mundo').virada, E2)
        virou = E2['gente'][pid].get('mana_funda') is None and not E2['lugares'][lid].get('maldito') and estado.mana_max(E2['gente'][pid]) == estado.mana_max(E['gente'][pid]) > meio
        if not virou: ruins.append('a virada não tirou o que venceu')
    tot = C['nucleo'] + C['anos'] + C['mana']
    certo = not ruins and C['nucleo'] and C['anos'] and C['mana'] and C['morreu'] and C['maldito'] == tot and C['noticia'] == tot
    return [('MU8 O PREÇO NO MUNDO: o núcleo Lendário some; a idade soma o décimo do povo (acima do máximo, morre no fim da luta); a Mana máxima à metade por 28 dias, e o segundo no prazo pede outra '
             'moeda; o lugar maldito por uma estação; a notícia corre; cada lance, um evento só (o da luta); a virada tira a Mana funda e o lugar que venceram',
             f"{lances} lutas por moeda (o humano: {anos} anos): pagaram com o núcleo {C['nucleo']}, com os anos {C['anos']} ({C['morreu']} passaram do máximo e morreram), com a Mana funda {C['mana']}; "
             f"não lançaram {C['nao']}; o lugar maldito em {C['maldito']} de {tot}, a notícia em {C['noticia']}; a virada: {sn(virou)}" + (' · FALHAS: ' + ' | '.join(ruins[:4]) if ruins else ''), bool(certo))]


# ---------- MU10 (no mundo) ----------
def mu10():
    import magia_mundo as MM, encanto, itens, talento
    ruins = []
    with rascunho():
        E = mundo(6); k = 'hora-parada'
        pid = lancador(E, 'seta', mao=6, feito=False); lid = E['gente'][pid]['lugar']
        esc = itens.item('escrito', 4, 'o escrito da prova', feiticos=[k], dono=pid)
        quieto(estado.aplica, E, 'gera', [['item', 'nasce', esc]], texto='o banco: o escrito de grau 5'); eid = f"i{E['itens']['seq']:04d}"
        r_mao = recusa(MM.estudar, E, pid, k, {'escrito': eid}, blocos=1)
        _mestre(E, [['pessoa', pid, 'maestria.arcano', 'poe', 8]]); r_feito = recusa(MM.estudar, E, pid, k, {'escrito': eid}, blocos=1)
        _mestre(E, [['pessoa', pid, 'marca.feito5_arcano', 'poe', E['relogio']['dia']]])
        vivo = next(q for q, p in sorted(E['gente'].items()) if q != pid and p.get('estado') == 'vivo' and p.get('lugar') == lid)
        _mestre(E, [['pessoa', vivo, 'feitico', 'aprende', k]]); r_vivo = recusa(MM.estudar, E, pid, k, {'com': vivo}, blocos=1)
        r_sant = recusa(MM.estudar, E, pid, k, 'santuario', blocos=1)
        E1 = copy.deepcopy(E); r_esc = recusa(MM.estudar, E1, pid, k, {'escrito': eid}, blocos=1)
        andou = ((E1['gente'][pid].get('marca') or {}).get('estudo') or {}).get(k, 0)
        quer = talento.blocos(E['gente'][pid], 'arcano', W.ESTUDO[5])
        morto = next(q for q, p in sorted(E['gente'].items()) if q not in (pid, vivo) and p.get('estado') == 'vivo' and p.get('lugar') == lid)
        _mestre(E, [['pessoa', morto, 'feitico', 'aprende', k], ['pessoa', morto, 'estado', 'poe', 'morto']]); E2 = copy.deepcopy(E)
        r_tum = recusa(MM.estudar, E2, pid, k, {'tumulo': morto}, blocos=1); r_tumv = recusa(MM.estudar, copy.deepcopy(E), pid, k, {'tumulo': vivo}, blocos=1)
        arma = next((i for i, it in E['itens']['itens'].items() if it.get('dono') == pid and it.get('tipo') == 'arma'), None)
        r_enc = recusa(encanto.gravar, E, pid, arma or 'i0001', k)
        r_val = estado._encanto_erro(dict(feitico=k, grau=2, gasto=None))
        sabem = [p['nome'] for p in E['gente'].values() if p.get('estado') == 'vivo' and any(T.FEITICOS[x]['grau'] >= 5 for x in p.get('feiticos') or []) and p['nome'] != E['gente'][vivo]['nome']]
    certo = r_mao and 'Lendário' in r_mao and r_feito and 'feito' in r_feito and r_vivo and 'ninguém vivo' in r_vivo and r_sant and r_esc is None and andou == 1 and r_tum is None \
        and r_tumv and 'vivo' in r_tumv and r_enc and 'grau 5' in r_enc and r_val and W.ESTUDO[5] == 486
    return [('MU10 OS FREIOS NO MUNDO: o estudo do grau 5 pede a mão Lendária e o feito de tradição; ninguém vivo ensina (com=, o santuário e o ermo recusam); o escrito e o túmulo do mestre morto '
             'ensinam (486 blocos, vezes o talento); o grau 5 não se grava em peça (o encanto recusa; o gravador também)',
             f"sem a mão: {r_mao!r}; sem o feito: {r_feito!r}; com quem vive: {(r_vivo or '')[:70]!r}; o santuário: {(r_sant or '')[:60]!r}; pelo escrito: {'estudou ' + str(andou) + ' bloco' if r_esc is None else r_esc!r}; "
             f"pelo túmulo: {'estudou' if r_tum is None else r_tum!r}; o túmulo de quem vive: {(r_tumv or '')[:50]!r}; o encanto: {(r_enc or '')[:60]!r}; o gravador: {sn(r_val)}; os blocos: {quer} (a escada: {W.ESTUDO[5]})",
             bool(certo))]


# ---------- MU13 a entrada ----------
def mu13(sementes=6):
    import magia5
    ruins = []; vistos = {}
    with rascunho():
        for s in range(1, sementes + 1):
            E = mundo(s); P0 = estado.valida(E)
            if P0: ruins.append(f's{s}: o mundo antes da entrada: {P0[:2]}')
            E2 = copy.deepcopy(E); n0 = len(E['_novos']); quieto(magia5.entrada, E); evs = E['_novos'][n0:]
            if len(evs) != 1 or evs[0]['tipo'] != 'entrada': ruins.append(f's{s}: a entrada fez {len(evs)} eventos')
            if not recusa(magia5.entrada, E): ruins.append(f's{s}: a segunda entrada não recusou')
            P1 = estado.valida(E)
            if P1: ruins.append(f's{s}: o estado depois da entrada: {P1[:2]}')
            I = E['itens']['itens']; es = [(i, it) for i, it in I.items() if it.get('tipo') == 'escrito' and any(T.FEITICOS[x]['grau'] >= 5 for x in it.get('feiticos') or [])]
            if sorted(f for _, it in es for f in it['feiticos']) != sorted(W.ESCRITOS5): ruins.append(f's{s}: os escritos: {[it["feiticos"] for _, it in es]}')
            for i, it in es:
                if it.get('dono') or (E['lugares'].get(it.get('onde')) or {}).get('tipo') != 'sala' or it['cat'] != 4: ruins.append(f"s{s}: {it['nome']} fora de uma sala ou de outra categoria")
            if any(T.FEITICOS[x]['grau'] >= 5 for p in E['gente'].values() for x in p.get('feiticos') or []): ruins.append(f's{s}: alguém vivo sabe um grau 5')
            quieto(magia5.entrada, E2)
            if json.dumps(E2['itens'], sort_keys=True) != json.dumps(E['itens'], sort_keys=True): ruins.append(f's{s}: duas entradas do mesmo mundo deram outra coisa')
            vistos[s] = len({it['onde'] for _, it in es})
    mesa = _na_copia()
    certo = not ruins and mesa[0]
    return [('MU13 A ENTRADA DA MAGIA DE GRAU 5: os cinco escritos (Únicos) nas salas do mundo pela semente (o covil da calamidade, o fundo mais fundo, o dragão jovem, as criptas, os outros fundos), '
             'sem dono; ninguém vivo sabe um grau 5; um evento só, a segunda recusa, o estado inteiro antes e depois, determinística; na cópia do mundo/, a MESA não cresce mais de 0,6 KB',
             f"{sementes} mundos (os escritos em {', '.join(str(v) for v in vistos.values())} salas diferentes) · {mesa[1]}" + (' · FALHAS: ' + ' | '.join(ruins[:4]) if ruins else ''), bool(certo))]


def _na_copia():
    """a entrada de verdade numa CÓPIA do mundo/ (pela linha de comando): o save de hoje carrega; a entrada roda, a segunda recusa, o estado inteiro; a MESA antes e depois"""
    orig = os.path.join(AQUI, 'mundo')
    if not os.path.exists(os.path.join(orig, 'relogio.json')): return True, 'sem mundo/ para copiar (a cópia não roda)'
    d = tempfile.mkdtemp(prefix='m10_magia5_copia_')
    try:
        cp = os.path.join(d, 'mundo'); shutil.copytree(orig, cp, ignore=shutil.ignore_patterns('saidas', 'lutas'))
        amb = dict(os.environ, MOTOR10_MUNDO=cp)
        roda = lambda *a: subprocess.run([sys.executable] + list(a), cwd=AQUI, env=amb, capture_output=True, text=True)
        v0 = roda('estado.py', 'valida')
        if json.load(open(os.path.join(cp, 'mundo.json'), encoding='utf-8')).get('oculto', {}).get(W.MARCO5) is not None:
            r = roda('magia5.py', 'entrada'); return 'não roda duas vezes' in r.stderr + r.stdout, 'o mundo/ já passou pela entrada: a cópia recusa a segunda'
        a = roda('turno.py', 'abre'); r1 = roda('magia5.py', 'entrada'); r2 = roda('magia5.py', 'entrada'); v = roda('estado.py', 'valida'); b = roda('turno.py', 'abre')
        cresce = len(b.stdout.encode()) - len(a.stdout.encode()); saida = os.path.join(cp, 'saidas', 'entrada_magia5.txt')
        ok = 'inteiro' in v0.stdout and a.returncode == 0 and r1.returncode == 0 and r2.returncode != 0 and 'inteiro' in v.stdout and b.returncode == 0 and cresce <= 600 and os.path.exists(saida)
        oculto = os.path.exists(saida) and any(x in b.stdout.split('## SÓ O MESTRE')[0] for x in W.ESCRITOS5.values())      # (o SÓ O MESTRE pode dizer: o tesouro do covil)
        return ok and not oculto, (f"na cópia do mundo/: o save de hoje {'carrega inteiro' if 'inteiro' in v0.stdout else 'TORTO: ' + v0.stdout[-200:]}; a entrada {'rodou' if r1.returncode == 0 else 'QUEBROU: ' + (r1.stderr or r1.stdout)[-200:]}, "
                                   f"a segunda {'recusou' if r2.returncode else 'NÃO RECUSOU'}, o estado {'inteiro' if 'inteiro' in v.stdout else 'TORTO: ' + v.stdout[-200:]}, "
                                   f"a MESA {len(a.stdout.encode())} → {len(b.stdout.encode())} bytes ({cresce:+d}); o nome de um escrito na MESA fora do SÓ O MESTRE: {sn(oculto)}")
    finally: shutil.rmtree(d, ignore_errors=True)


def provas(n=None, so=None, lances=1000):
    """as metas MU8, MU10 (no mundo) e MU13 (n: o número do provas_mundo, não usado: os tamanhos são os do DESENHO)"""
    res = []
    for k, f in (('MU8', lambda: mu8(lances)), ('MU10', mu10), ('MU13', mu13)):
        if so and k not in so: continue
        try: res += f()
        except SystemExit as e: res.append((k, f'QUEBROU: {e}', False))
    return res


def main():
    op = dict(x.split('=', 1) for x in sys.argv[1:] if '=' in x)
    so = op['so'].split(',') if op.get('so') else None
    print('O BANCO DA FASE 5b NO MUNDO: O GRAU 5 (MU8, MU10 no mundo, MU13 a entrada)\n', flush=True)
    res = provas(so=so, lances=int(op.get('lances', 1000)))
    for nm, deu, passa in res: print(f"  {'passa' if passa else 'FALHA'}  {nm}: {deu}", flush=True)
    print(f"\n{sum(p for _, _, p in res)} de {len(res)} metas passam.")
    return all(p for _, _, p in res)


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    sys.exit(0 if main() else 1)
