#!/usr/bin/env python3
"""provas_nucleos.py — A ETAPA DA VARIEDADE, ÁREA 3: A PROVA DOS NÚCLEOS (nucleos.py, nucleos_luta.py, nucleos_mundo.py, tabelas_nucleos.py; projeto/etapa_variedade/areas/03_monstros.md, 2.8 a 2.10 e 8).      (variedade)

As metas, escritas ANTES de rodar:
  NU1 A FORÇA: o mesmo homem com e sem o núcleo (ligado + ativo), nos graus 0 e 2, na cena que o favorece e na neutra: até +9 na Épica, +11 na Única, +15 na Lendária; e nenhum passa de −9. E na cena que o favorece, cada um vale
      ao menos +2 na Épica, +3 na Única, +4 na Lendária. Mede-se em pares (a mesma semente com e sem). Quem diz é a medida LONGA, de 1000 pares ou mais, sem folga nenhuma, escrita em medidas_feras.json com a carimbada
      dos números que mediu: aqui se exige que a carimbada seja a de agora e que cada um dos 22 esteja na faixa, nas três categorias. As poucas lutas que correm aqui são só o alarme.
  NU2 A RESPOSTA: todo ativo é negado pela peça que traz a Resposta a ele; e a essência contrária o corta.
  NU2b A ORDEM DA TELA: a ordem de cada um dos 22, copiada da tela, a luta aceita e cumpre.
  NU3 UM NÚCLEO POR CORPO, em cada jeito de fechar a luta (caça, masmorra, estrada, guarda, toca, dragão, rival): do que sempre tem, um certo, nunca zero nem dois, contado com o que o motor já dá; do que só tem de vez, perto de um em três.
  NU4 A VONTADE: o prazo de cada categoria e humor; atendida, baixa; três agrados, acordo; à beira, uma véspera; o toma tem vítima e acontece uma vez; o segundo a cala; a peça de mão alheia nasce com fome.
  NU5 OS CINCO DESTINOS, pelas funções dos comandos: forjar (a marca na peça), vender (a prata muda de mão, não nasce), estudar (os três cortes), dar a um lugar (uma regra só) e devolver.
  NU6 O MUNDO: um ano de viradas em até 0,02 s por dia de média e 3 KB por semana; o save vale, vai e volta em JSON; o contador entre 0 e 100, com o teto do mundo; sem o marco, nada; na luta sem S['var'], dado por dado a mesma.

Nada toca o save: tudo em memória, com a pasta do mundo trocada por uma temporária.
Uso: python3 provas_nucleos.py [forca|mundo] · medir CAT N [grava] [semente=S] [ESPÉCIE...] (a medida longa, em segundo plano)     (tudo: até 1 minuto; semente fixa)"""
import contextlib, copy, io, json, os, random, secrets, sys, tempfile, time

sys.dont_write_bytecode = True; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); os.chdir(AQUI)
_TMP = tempfile.TemporaryDirectory(prefix='provas_nucleos_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(5); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)

import luta, bichos, estado, gera, itens, etapa_variedade, ganchos as G, tabelas as T, tabelas_nucleos as TN
import nucleos as N, nucleos_luta as NL, nucleos_mundo as NM, medidas_feras as MF
from pessoas import padrao, veste

FALHAS = []; T0 = time.process_time(); NV = {3: 90, 4: 150, 5: 220}; TETO = {3: 9, 4: 11, 5: 15}; PISO = {3: 2, 4: 3, 5: 4}
NVM = {3: 60, 4: 215, 5: 310}; NVL = {3: 100, 4: 152, 5: 228}; NVP = {3: 128, 4: 300, 5: 400}; NVA = {3: 48, 4: 270, 5: 375}      # o nível do mago (de longe), de quem enfrenta a lança, do mago (de perto) e do arqueiro


def confere(ok, texto):
    print(('  passa  ' if ok else '  FALHA  ') + texto); sys.stdout.flush()
    if not ok: FALHAS.append(texto)


def calado(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        try: return fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e)


# ---------- NU1: a força
def P(nm, cat, esp=None, grau=0, fam='espada', humor='desperto', nv=None):
    p = veste(padrao(nm, nv or NV[cat], molde='arqueiro' if fam == 'arco' else 'guerreiro'), arma=(fam, cat), armadura=('couro' if fam == 'arco' else 'malha', cat), escudo=cat if fam == 'espada' else None)
    if esp: p['equip']['arma'].update(nucleo_de=esp, nucleo_cat=cat, nucleo_grau=grau, nucleo_humor=humor)
    return p


def mago(nm, cat, nv=None): return veste(padrao(nm, nv or NV[cat], molde='mago', maestria={x: 6 for x in ('arcano', 'fé', 'verde', 'pacto', 'cajado')}, feiticos=['lança-de-fogo', 'seta', 'cura'], tradicao='arcano'), armadura=('couro', cat), foco=('cajado', cat))


# a cena que favorece cada um. `nv`: o nível do outro em cada categoria, para que a luta sem o núcleo fique perto de meio a meio: numa luta que já está ganha (ou perdida) nada se mede.
# Quem não está aqui (serpe, dragão da serra, basilisco) rende mais de homem para homem, medido: a cena que o favorece é a neutra
DOIS = dict(meus=1, deles=1); MAGO = dict(b='mago', inicio='longe', nv=NVM)
CENA = {'verme-do-brejo': dict(tempo=['lama']), 'dragão-das-grutas': dict(tempo=['escuro']), 'necromante': dict(meus=2, deles=2), 'vampiro': dict(ef='sangria'),
        'gigante': dict(fA='lança', nv=NVL), 'cavaleiro-da-cova': DOIS, 'múmia': dict(b='mago', nv=NVP), 'grifo': dict(b='arco', inicio='longe', nv=NVA), 'harpia': DOIS, 'golem-de-barro': MAGO, 'boi-de-cerro': dict(lugar=dict(sem_saida='B')), 'garça-velha': DOIS,
        'serpe-do-lodo': MAGO, 'bolor': dict(b='mago', nv=NVP), 'fiandeira': MAGO}


def corre(cat, n, esp=None, grau=0, cena=None, semente=1000, _c={}):
    """n lutas, cada uma com a semente dela: (os resultados, os usos por luta). Com e sem o núcleo correm as MESMAS sementes: a diferença se mede em pares, com um terço do ruído"""
    c = dict(cena or {}); ch = (cat, n, esp, grau, semente, json.dumps(c, sort_keys=True))
    if ch in _c: return _c[ch]
    meus = c.pop('meus', 0); deles = c.pop('deles', 0); fA = c.pop('fA', 'espada'); b_ = c.pop('b', None); ef = c.pop('ef', None); nv = (c.pop('nv', None) or {}).get(cat); out = []; u = 0
    for i in range(n):
        _R.seed(semente + i); p = P('Eu', cat, esp, grau, fA)
        if ef: p['equip']['arma']['efeitos'] = [dict(chave=ef)]
        a = [p] + [P(f'Meu{j}', cat) for j in range(meus)]; b = [mago('Ele', cat, nv) if b_ == 'mago' else P('Ele', cat, fam=b_ or 'espada', nv=nv)] + [P(f'Dele{j}', cat) for j in range(deles)]
        S = luta.nova(a, b, quieto=True, var=True, **copy.deepcopy(c)); luta.corre(S); out.append({'A': 1, 'B': 0}.get(S['fim'], .5)); u += (S.get('conta') or {}).get('nucleo', 0)
    if not esp or len(_c) < 400: _c[ch] = (out, u / n)
    return out, u / n


def dif(cat, n, esp, grau=0, cena=None, semente=1000):
    """(pontos a mais, o erro deles, usos por luta, quanto vence quem não o tem)"""
    a, u = corre(cat, n, esp, grau, cena, semente); b, _ = corre(cat, n, None, 0, cena, semente); d = [x - y for x, y in zip(a, b)]; m = sum(d) / n; return 100 * m, 100 * (sum((x - m) ** 2 for x in d) / n / n) ** .5, u, 100 * sum(b) / n


CARIMBO = lambda: MF.carimba([('nucleos_luta.py', '# ---------- a ordem e a tela')], TN.NUM, TN.FORCA, TN.RESISTE, CENA, NV, NVM, NVL, NVP, NVA)      # o que a medida longa mediu
def na_faixa(cat, x):
    """uma linha medida está na faixa? SEM folga: o piso na cena que o favorece; o teto nela, na neutra e com fome; e nenhuma abaixo do teto virado do avesso"""
    return PISO[cat] <= x['favor'] <= TETO[cat] and max(x['neutra'], x['fome']) <= TETO[cat] and min(x['neutra'], x['fome']) >= -TETO[cat]


def forca(n=40):
    print('NU1 a força (o mesmo homem com e sem o núcleo; em pares, a mesma semente com e sem)')
    for cat in (3, 4, 5):
        m = MF.le(f'nucleos/{cat}'); L = m.get('linhas') or {}; fora = [e for e in TN.NUCLEOS if e in L and not na_faixa(cat, L[e])]; mudo = [e for e, x in L.items() if x['usos'] <= 0 and e != 'dragão-das-grutas']      # o dela, na cena do escuro, é o ligado
        confere(m.get('carimbo') == CARIMBO() and set(L) == set(TN.NUCLEOS) and all(x['n'] >= 1000 for x in L.values()), f'a medida longa da {T.CATS[cat]} é a dos números de agora, com 1000 pares ou mais em cada um dos 22 (senão: `python3 provas_nucleos.py medir {cat} 1500 grava`)')
        if L: med = sum(x['favor'] for x in L.values()) / len(L); confere(not fora and not mudo and PISO[cat] <= med <= TETO[cat], f"na {T.CATS[cat]}, sem folga nenhuma, cada um vale de {PISO[cat]} a {TETO[cat]} na cena que o favorece, e nenhum passa de {TETO[cat]} na neutra nem com fome; média {med:+.1f} ({', '.join(fora + mudo) or 'os 22'})"); print('      ' + ' · '.join(f"{e} {x['favor']:+.1f}" for e, x in L.items()))
    L = (MF.le('nucleos/3').get('linhas') or {}); solta = []      # o alarme: poucas lutas, agora, contra o que está escrito
    for e in TN.NUCLEOS:
        f, ef, *_ = dif(3, n, e, 0, CENA.get(e)); x = L.get(e)
        if x and abs(f - x['favor']) > 3.5 * (max(ef, 100 / n) ** 2 + x['erro'] ** 2) ** .5: solta.append(f"{e} {f:+.1f}, e o escrito é {x['favor']:+.1f}")
    confere(not solta, f'o alarme: {n} lutas de cada um, agora, não desmentem o que está escrito ({"; ".join(solta) or "nenhum"})')


def medir(cat, n, es, semente=20000, grava=False):
    """a conta longa, SEM folga: sai com erro se algum ficar fora. Com `grava`, fica escrita em medidas_feras.json (os números, o N e a semente)"""
    fora = []; so = bool(es); car = CARIMBO(); L = {}
    for e in es or TN.NUCLEOS:
        c = CENA.get(e); f, ef, u, b = dif(cat, n, e, 0, c, semente); x, ex, *_ = dif(cat, n, e, 0, None, semente) if c else (f, ef); g, eg, *_ = dif(cat, n, e, 2, c, semente)
        L[e] = dict(favor=round(f, 2), erro=round(ef, 2), neutra=round(x, 2), erro_neutra=round(ex, 2), fome=round(g, 2), erro_fome=round(eg, 2), usos=round(u, 2), sem=round(b, 1), n=n, semente=semente); ok = na_faixa(cat, L[e]); fora += [] if ok else [e]
        print(f'{e:20} favor {f:+5.1f} ±{ef:.1f}   neutra {x:+5.1f} ±{ex:.1f}   com fome {g:+5.1f} ±{eg:.1f}   usos {u:.2f}   sem ele {b:.0f}%   (de {PISO[cat]} a {TETO[cat]}){"" if ok else "   FORA"}'); sys.stdout.flush()
        if grava: MF.grava(f'nucleos/{cat}', car, {e: L[e]}, so=True)
    print('fora: ' + (', '.join(fora) or 'nenhum')); return bool(fora)


def respostas():
    print('NU2 a resposta'); ok = []
    for e in TN.NUCLEOS:
        _R.seed(9); b = P('Ele', 3); b['equip']['escudo']['contra_nucleo'] = e; S = luta.nova([P('Eu', 3, e)], [b, P('Outro', 3)], var=True, quieto=False); NL.prepara(S); f = luta.por_nome(S, 'Eu'); n = f['nuc'][0]; n0 = len(S.get('log') or [])
        ok.append(NL.gasta(S, f, n) is False and n['usos'] == 0 and luta.por_nome(S, 'Ele')['nuc_contra_foi'] == [e]); n['usos'] = 1; ok.append(NL.gasta(S, f, n) is True)
    confere(all(ok), 'a peça que traz a Resposta nega o ativo de cada um dos 22, uma vez por luta, e só uma')
    cala = {'dragão-da-serra': 'água', 'elemental-do-fogo': 'água', 'bolor': 'fogo', 'fiandeira': 'som', 'serpe-do-lodo': 'elo', 'boi-de-cerro': 'vento'}; x = []
    for e, es in cala.items():
        for com in (0, 1):
            _R.seed(4); b = P('Ele', 3)
            if com: b['equip']['arma']['essencia'] = es; b['equip']['arma']['essencia_de'] = es
            S = luta.nova([P('Eu', 3, e)], [b, P('Outro', 3)], var=True, quieto=True); NL.prepara(S); f = luta.por_nome(S, 'Eu'); q = luta.por_nome(S, 'Ele')
            if com: luta.arma_de(S, q)['ess'] = [[es, 2]]
            q['x'] = f['x'] + luta.frente(f); pv = q['pv']; NL.FAZ[e](S, f, f['nuc'][0], 'Ele'); r = (q['pv'], q['chao'], bool(S.get('nuc_area')), NL._muda(S), bool(f.get('nuc_papo')), f.get('nuc_acende', -1) >= S['r'], bool(q.get('filetes')))
            x.append((e, com, r, pv))
    par = {e: [r for a, c, r, pv in x if a == e] for e in cala}; confere(all(v[0] != v[1] for v in par.values()), f'e a essência contrária, na mão do outro, corta o que ele faz ({", ".join(e for e, v in par.items() if v[0] == v[1]) or "os seis provados"})')


def tela():
    """cada um dos 22, pela mesma tela que o jogador lê: a ordem que aparece é copiada à letra (e em minúsculas), a luta a aceita, e quem a deu a cumpre"""
    print('NU2b a ordem da tela'); import agora; ruim = []; feito = []
    for e in TN.NUCLEOS:
        for perto in (True, False):
            _R.seed(3); a = P('Eu', 3, e); a['controla'] = True; S = luta.nova([a], [P('Ele', 3), P('Outro', 3)], var=True, quieto=False); NL.prepara(S); f = luta.por_nome(S, 'Eu'); q = luta.por_nome(S, 'Ele'); q['x'] = f['x'] + luta.frente(f) * (1 if perto else 9); luta.por_nome(S, 'Outro')['x'] = f['x'] + luta.frente(f) * 9
            if perto and e == 'necromante': luta.por_nome(S, 'Outro').update(estado='morto', pv=0)
            if perto: f.setdefault('nuc_bateu', {})['Ele'] = S['r']
            cru = next(o for o in G.junta('luta.opcoes', S, f) if o['k'] == 'nucleo:' + e); o = next(o for o in agora.opcoes(S, f) if o['k'] == 'nucleo:' + e)
            if cru['pode'] != o['pode'] or perto and not o['pode']: ruim.append((e, perto, cru['ordem'], o['porque'])); continue
            if not o['pode']: continue
            for od in (o['ordem'], o['ordem'].lower()):
                S2 = copy.deepcopy(S)
                if str(calado(luta.ordem, S2, f'Eu: {od}')).startswith('SAIU'): ruim.append((e, od))
            if perto and '`' + o['ordem'] + '`' not in '\n'.join(agora.linhas(S)): ruim.append((e, 'não está na tela'))
            if perto and e not in NL.ARMADOS: u = luta.por_nome(S2, 'Eu')['nuc'][0]; calado(luta.rodada, S2); u = next(n for x in S2['L'] if x['nome'] == 'Eu' for n in x['nuc']); feito.append(e) if u['visto'] or u['usos'] == 0 else ruim.append((e, 'mandado, e não fez'))
    confere(not ruim and len(feito) == len(TN.NUCLEOS) - len(NL.ARMADOS), f'os 22 ativos: a ordem escrita na tela é a que a luta aceita, com o alvo pelo nome, e o que se manda acontece ({ruim[:4] or "todos"})')


# ---------- o mundo de prova
def mundo(s=7, marco=True):
    E = calado(gera.mundo, s)[0]
    if marco: calado(etapa_variedade.entra, E, frentes=('nucleos',))
    pid = sorted(k for k, p in E['gente'].items() if p.get('rival') and p['estado'] == 'vivo' and not p.get('tradicao') and p['nivel'] >= 20)[0]; p = E['gente'][pid]; p['jogador'] = True; p.pop('rival', None)
    p.setdefault('maestria', {})['forja'] = 6; return E, pid


class Vivo:
    """os itens de agora: o motor troca o dicionário a cada evento"""
    def __init__(s, E): s.E = E
    def __getitem__(s, i): return s.E['itens']['itens'][i]
    def __contains__(s, i): return i in s.E['itens']['itens']
    def values(s): return s.E['itens']['itens'].values()


def nasce(E, dono, k, cat=3, tipo='nucleo', **kw):
    n = f"i{E['itens']['seq'] + 1:04d}"; it = itens.item(tipo, cat, f'{tipo} de prova', dono=dono, **(dict(de=k) if tipo == 'nucleo' else dict(familia='espada') if tipo == 'arma' else dict(oficio=kw.get('oficio') or 'forja') if tipo == 'ferramenta' else {}))
    if tipo != 'nucleo': it.update(nucleo_de=k, nucleo_cat=cat)
    it.update(kw); estado.aplica(E, 'mestre', [['item', 'nasce', it]], texto='prova'); return n


def corpos():
    print('NU3 um núcleo por corpo'); E, pid = mundo(); lid = next(k for k, l in E['lugares'].items() if l['tipo'] == 'ermo'); TC = bichos._tc(); ruim = []
    def motor(k, como, cat):
        """o que o motor dá sozinho, pela mesma função que cada jeito de fechar chama"""
        if como in ('caça', 'masmorra'): return cat >= 3 if k in TC.CHEFES and k not in TC.ESPECIES else int(bichos.despojo(k, random.Random(1), cat=cat)[1] is not None)
        return int(como == 'dragão' or como == 'rival dado')
    for como in ('caça', 'masmorra', 'estrada', 'guarda', 'toca', 'dragão', 'rival', 'rival dado'):
        for k, cat in [('serpe', 3), ('hidra', 4), ('vampiro', 3), ('dragão-da-serra-adulto', 3), ('verme-do-brejo-velho', 4)] + ([('necromante', 3)] if como != 'caça' else []):
            if como == 'dragão' and not k.startswith(('dragão', 'verme')) or k.startswith(('dragão', 'verme')) and como in ('caça', 'masmorra', 'toca', 'guarda'): continue
            c = dict(especie=k, cat=cat, nome='o bicho', **({'dado': True} if como == 'rival dado' else {})); m = sum(1 for x in bichos.despojo_mais(E, [c], [pid], lid, como.split()[0]) if x[:2] == ['item', 'nasce']) + motor(k, como, cat)
            if m != 1: ruim.append((como, k, m))
        for k in ('lobo', 'urso'):
            if sum(1 for x in bichos.despojo_mais(E, [dict(especie=k, cat=1, nome='x')], [pid], lid, como.split()[0]) if x[:2] == ['item', 'nasce']): ruim.append((como, k))
    for como in ('caça', 'masmorra'):                        # e toda espécie de Épica para cima, contada com o retorno do próprio bichos.despojo
        for k in sorted({*bichos.TB.ESPECIES, *TC.ESPECIES, *__import__('tabelas_feras').ESPECIES}):
            e = estado.especie(k)
            if e['cat'] < 3 or not N.especie_de(k): continue
            m = sum(1 for x in bichos.despojo_mais(E, [dict(especie=k, cat=e['cat'], nome='o bicho')], [pid], lid, como) if x[:2] == ['item', 'nasce']) + motor(k, como, e['cat']); quer = 1 if e.get('nucleo') or e.get('chefe') else int(N.vem(E, lid, k, 0))
            if m != quer: ruim.append((como, k, m, quer))
    confere(not ruim, f'do que sempre tem, um certo em cada jeito, contado com o do motor; do bicho comum, nenhum {ruim or ""}')
    q = [N.vem(E, l, 'basilisco', i) for l in list(E['lugares'])[:40] for i in range(20)]; confere(.27 < sum(q) / len(q) < .40, f'do que só tem de vez, {sum(q)} em {len(q)} (um em três), e perguntar de novo não muda: {q == [N.vem(E, l, "basilisco", i) for l in list(E["lugares"])[:40] for i in range(20)]}')
    ef = bichos.despojo_mais(E, [dict(especie='serpe', cat=3, nome='a serpe')], [], lid, 'estrada'); it = ef[0][2]; confere(it['solto'] and it['onde'] == lid and it['dono'] is None, 'sem ninguém no campo, ele fica no chão, solto')
    fecha_de_verdade()
    E0, p0 = mundo(marco=False); confere(bichos.despojo_mais(E0, [dict(especie='serpe', cat=3, nome='a')], [p0], lid, 'estrada') == [], 'no mundo sem o marco, nada')


def fecha_de_verdade():
    """a caça e a masmorra pelas funções do jogo, do encontro ao fim: o corpo comum, o chefe da sala e o que o motor sabe dar. Conta-se o que ficou no Livro"""
    import caca, masmorra, provas_caca as PC
    r = {}; TC = bichos._tc(); conta = lambda E: sum(i['tipo'] == 'nucleo' for i in E['itens']['itens'].values())
    def pronto(E, pid): PC.cacador(E, pid, nivel=320, cat=5, kit='espada', mao=8); p = E['gente'][pid]; p['atributos'] = {k: 220 for k in p['atributos']}; p['pv'] = estado.pv_max(p)
    for esp in ('vampiro', 'serpe', 'basilisco'):
        E, pid = mundo(); E['mundo']['oculto'].pop('nucleos/certo', None); lid = caca.ermos(E, E['gente'][pid]['lugar'])[0]; E['lugares'][lid]['bichos'][esp] = 2; E['lugares'][lid].setdefault('teto', {})[esp] = 2; pronto(E, pid); calado(caca.sair, E, pid, lid, None, 4)
        caca._marca(E, pid, dict(caca.saida(E['gente'][pid]), fase='encontro', encontro=dict(especie=esp, n=1, viu='caçador', margem=20, escuro=False, investe=False, persegue=False)), 'prova'); n0 = conta(E); calado(caca.atacar, E, pid)
        for _ in range(40):
            s = caca.saida(E['gente'][pid])
            if not s or s['fase'] != 'luta': break
            calado(caca.luta_roda, E, pid, [])
        r['caça', esp] = (2 - E['lugares'][lid]['bichos'].get(esp, 0), conta(E) - n0, int(N.vem(E, lid, esp, 0)) if esp == 'basilisco' else 1)
    for esp, chefe in (('vampiro', None), ('serpe', None), ('esqueleto', 'vampiro'), ('esqueleto', 'necromante')):
        E, pid = mundo(); mid = next(k for k, l in sorted(E['lugares'].items()) if l['tipo'] == 'masmorra'); lid = next(l for l in E['lugares'] if E['lugares'][l].get('pop') and mid in str(masmorra.masmorras(E, l))); E['gente'][pid]['lugar'] = lid; pronto(E, pid); calado(masmorra.descer, E, pid, mid)
        d = json.loads(json.dumps(estado.descida(E, pid))); sid = d['sala']; l = E['lugares'][sid]; l['bichos'] = {esp: 1}; l['chefe'] = dict(qual=chefe, vivo=True) if chefe else None; n0 = conta(E)
        masmorra._marca(E, pid, dict(d, fase='encontro', encontro=dict(sala=sid, onde=sid, n={esp: 1}, chefe=chefe, dragao=None, viu='grupo', inicio='perto', surpresa=None)), 'prova'); x = calado(masmorra.atacar, E, pid)
        for _ in range(40):
            d = estado.descida(E, pid)
            if not d or d['fase'] != 'luta': break
            x = calado(masmorra.luta_roda, E, pid, [])
        l = E['lugares'][sid]; r['masmorra', 'o chefe ' + chefe if chefe else esp] = (int(not (l['chefe'] or {}).get('vivo')) if chefe else 1 - (l.get('bichos') or {}).get(esp, 0), conta(E) - n0, 1)
    confere(all(v[0] == 1 and v[1] == v[2] for v in r.values()), 'fechadas de verdade: ' + ', '.join(f"{a}/{b} {v[1]} de {v[2]}{'' if v[0] == 1 else ' (NÃO MORREU)'}" for (a, b), v in r.items()))


def fome():
    print('NU4 a vontade'); E, pid = mundo(); p = E['gente'][pid]; i = nasce(E, pid, 'serpe', tipo='arma'); NM.virada(E); I = Vivo(E)
    confere([N.prazo(E, i, dict(grau=0, h=h)) for h in ('desperto', 'dormindo', 'em fúria', 'dado')] == [28, 56, 14, None] and N.prazo(E, i, dict(h='desperto', acordo=1)) == 56, 'o prazo da Épica: 28 dias, 56 dormindo ou de acordo, 14 em fúria, nenhum no dado')
    dias = {}
    for _ in range(130):
        E['relogio']['dia'] += 1; v0 = N.vontade(E, i); NM.virada(E); v = N.vontade(E, i)
        if v['grau'] != v0['grau'] or v.get('toma') != v0.get('toma'): dias[E['relogio']['dia']] = (v['grau'], v.get('toma', 0))
    d = list(dias.items()); confere([x[1] for x in d] == [(1, 0), (2, 0), (3, 0), (2, 1), (3, 1), (4, 2)] and d[3][0] == d[2][0] + 1, f'sozinha: inquieta, com fome, à beira, toma na noite seguinte, à beira, toma, e cala ({[x[0] for x in d]})')
    F = (E['mundo']['oculto'].get('despertar/feitos') or {}); confere(sum(1 for k in F if k.startswith('toma/' + i)) == 2, 'e cada toma conta uma vez no contador')
    v = N.vontade(E, i); [N.atende_v(E, i, v) or E['relogio'].__setitem__('dia', E['relogio']['dia'] + 1) for _ in range(3)]; confere(v['grau'] == 1, 'três agrados a acordam, inquieta')
    v.update(grau=0); a = []
    for _ in range(6): E['relogio']['dia'] += 3; N.atende_v(E, i, v); a.append(v['acordo'])
    confere(a == [0, 0, 1, 1, 1, 2], f'o acordo com três agrados, o segundo com seis ({a})')
    v = N.vontade(E, i); E['mundo']['oculto']['peca/' + i]['vontade'] = dict(v, grau=0, dono='outro'); NM.virada(E); confere(N.grau(E, i) == 3, 'tomada de outra mão, nasce à beira')
    mudo = []
    for g in (1, 2, 3):
        E2, p2 = mundo(); j = nasce(E2, p2, 'hidra', tipo='arma'); E2['mundo']['oculto']['peca/' + j] = dict(vontade=dict(grau=g - 1, dia=E2['relogio']['dia'] - 99, agrado=0, acordo=0, dono=p2, h='desperto')) if g < 3 else dict(vontade=dict(grau=0, dia=E2['relogio']['dia'], agrado=0, acordo=0, dono='outro', h='desperto')); NM.virada(E2); t = ' '.join(NM.mesa(E2)); mudo.append((g, N.grau(E2, j), N.quer_diz('hidra')[:20] in t, N.sabe(E2['gente'][p2], 'hidra', 'quer')))
    confere(all(a == b and c == d for a, b, c, d in mudo) and any(c for *_, c, d in mudo), f'o que ela quer só vai à mesa com a página escrita no caderno, em qualquer grau {[x for x in mudo if x[2] != x[3]] or ""}')
    q = nasce(E, pid, 'grifo', tipo='arma', nucleo_humor='dado'); NM.virada(E)
    for _ in range(60): E['relogio']['dia'] += 1; NM.virada(E)
    confere(N.grau(E, q) == 0, 'o dado não cobra dia nenhum'); calado(NM.quebrou, E, q); confere(N._peca(E, q).get('mudo') and not N.com_vontade(E, I[q]), 'e, quebrada a promessa, apaga')
    ruim = []
    for e in TN.NUCLEOS:                                     # o toma de cada um, com o save conferido
        j = nasce(E, pid, e, tipo='arma'); E['mundo']['oculto']['peca/' + j] = dict(vontade=dict(grau=3, dia=E['relogio']['dia'], agrado=0, acordo=0, dono=pid, h='desperto', avisa=E['relogio']['dia'] - 1)); NM.virada(E); r = E['mundo']['oculto'].get('nucleos/recado') or [0, '']
        if 'se serviu' not in r[1] or [x for x in estado.valida(E) if 'maestria' not in x]: ruim.append((e, r[1][:60], estado.valida(E)[:1]))
        if j in I: estado.aplica(E, 'mestre', [['item', j, 'some']], texto='prova'); E['mundo']['oculto'].pop('peca/' + j, None)
    confere(not ruim, f'cada um dos 22 toma, e o save vale {ruim[:2] or ""}')


def na_mao():
    """o que os núcleos somam e cobram fora da luta, pelo caminho do jogo: a cura recusada, o bloco da noite, a encomenda jurada; e o que é da cena sai dito na tela"""
    import ato, magia_mundo as MM; E, pid = mundo(); I = Vivo(E); p = E['gente'][pid]; lid = p['lugar']; fome = lambda i, g: E['mundo']['oculto'].setdefault('peca/' + i, {}).update(vontade=dict(grau=g, dia=E['relogio']['dia'], agrado=0, acordo=0, dono=pid, h='desperto'))
    q = sorted(k for k, x in E['gente'].items() if x['estado'] == 'vivo' and k != pid and not x.get('jogador'))[0]; Q = E['gente'][q]; Q.update(lugar=lid, papel='curandeiro'); Q.setdefault('maestria', {}).update(cura=8); Q.setdefault('carga', {})['remédio'] = 9; p.update(moedas=9000)
    estado.aplica(E, 'mestre', [['ferida', pid, 'abre', 'braços', False]], texto='prova'); r = {}
    for e in ('necromante', 'bolor'):
        i = nasce(E, pid, e, tipo='arma')
        for g in (0, 2): fome(i, g); r[e, g] = (N.nao_cura(E, q, pid, 'fé') is not None, N.nao_cura(E, q, pid, 'ofício') is not None); r['tratar', e, g] = str(calado(MM.tratar, copy.deepcopy(E), q, pid, 'sim'))
        estado.aplica(E, 'mestre', [['item', i, 'some']], texto='prova'); E['mundo']['oculto'].pop('peca/' + i, None)
    confere(r['necromante', 0] == r['bolor', 0] == (False, False) and r['necromante', 2] == (True, False) and r['bolor', 2] == (False, True) and 'não recebe' in r['tratar', 'bolor', 2] and 'não recebe' not in r['tratar', 'bolor', 0], 'com fome, o necromante recusa a mão da fé e o bolor faz o curandeiro fechar a porta; quietos, não')
    i = nasce(E, pid, 'vampiro', tipo='ferramenta'); fome(i, 0); s = []
    for g, b, uso in ((0, 5, ('bancada', 'forja')), (0, 0, ('bancada', 'forja')), (0, 5, None), (2, 5, ('bancada', 'forja')), (0, 2, ('bancada', 'forja'))):
        X = copy.deepcopy(E); X['mundo']['oculto']['peca/' + i]['vontade']['grau'] = g; X['relogio']['bloco'] = b; X['gente'][pid]['corpo'].update(sono=1, fome=0, cansaco=0); X['gente'][pid]['pv'] = estado.pv_max(p); calado(ato.passa, X, pid, 1, 'trabalhar', esforco='leve', uso=uso); s.append(X['gente'][pid]['corpo']['sono'] - 1)
    confere(s == [0, 0, 1, 1, 1], f'o vampiro na ferramenta: o bloco da noite na bancada não dá sono; de dia, à toa ou com fome, dá {s}')
    i = nasce(E, pid, 'cavaleiro-da-cova', tipo='ferramenta'); fome(i, 0); h = E['relogio']['dia']; enc = lambda **k: estado.aplica(E, 'mestre', [['pessoa', pid, 'marca.encomendas', 'poe', dict(L=[dict(dict(id='h1', mod='nome', de=q, lugar=lid, prata=9, fase='aberta', ate=h + 20), **k)])]], texto='prova'); L = lambda: E['gente'][pid]['marca']['encomendas']['L'][0]
    enc(); NM.virada(E); a = L()['ate'] - h; NM.virada(E); b = L()['ate'] - h; m0 = len(Q.get('memoria') or []); enc(jurada=True, fase='sem', falhou=True, depois=h + 9); NM.virada(E); NM.virada(E); m1 = len(E['gente'][q].get('memoria') or []); confere((a, b, m1 - m0) == (30, 30, 1), f'a encomenda jurada ganha metade a mais de prazo, uma vez (20 dias viram {a}), e falhar pesa outra vez em quem pediu ({m1 - m0})')
    ruim = []
    for e in TN.NUCLEOS:                                     # o que não tem conta nem comando diz de quem é
        for fer in (False, True):
            j = nasce(E, pid, e, tipo='ferramenta' if fer else 'arma'); fome(j, 0); estado.aplica(E, 'mestre', [x for x in N.aprende_ef(E, pid, e, '', 'ligado')], texto='prova') if not N.sabe(E['gente'][pid], e, 'ligado') else None; t = calado(NM.ver, E, pid, j); u = str(calado(NM.usa, copy.deepcopy(E), pid, j)); cena = e in (TN.CENA_FERR if fer else TN.CENA_LIGADO)
            if (TN.DA_CENA in t.split('na bancada:' if fer else 'faz:')[1].split('\n')[0]) != cena or (TN.DA_CENA in u) != cena or cena and 'acontece (' in u: ruim.append((e, fer))
            estado.aplica(E, 'mestre', [['item', j, 'some']], texto='prova'); E['mundo']['oculto'].pop('peca/' + j, None)
    confere(not ruim, f'os {len(TN.CENA_FERR)} poderes de ferramenta e os {len(TN.CENA_LIGADO)} ligados que são da cena dizem na tela que o Mestre julga, e só eles {ruim or ""}')


def cresce():
    """nenhum número de NUM piora de uma categoria para a outra. O sentido de cada um: o que é preço ou conta contra quem usa cresce ao contrário"""
    NUM = dict(TN.NUM, sopro={c: v * TN.FORCA[c] for c, v in TN.NUM['sopro'].items()})      # o sopro se lê já com a força da categoria, que o multiplica na luta
    ruim = [k for k, v in NUM.items() if isinstance(v, dict) and (lambda x: x != sorted(x, reverse=k in TN.MENOR_E_MELHOR))([v[c] for c in sorted(v)])]; sem = [k for k in TN.MENOR_E_MELHOR if k not in TN.NUM]
    confere(not ruim and not sem, f'nenhum número do núcleo piora quando a categoria sobe ({", ".join(ruim + sem) or "nenhum"}; {sum(isinstance(v, dict) for v in TN.NUM.values())} mudam com ela)')


def destinos():
    print('NU5 os cinco destinos'); import mercado, teste
    E, pid = mundo(); E['gente'][pid]['moedas'] = 5000; a = {k: nasce(E, pid, k) for k in ('serpe', 'hidra', 'vampiro', 'dragão-da-serra')}; NM.virada(E); d0 = teste.d20x; I = Vivo(E)
    def descansa():
        p = E['gente'][pid]
        p['corpo'].update(fome=0, sono=0, cansaco=0)
        E['relogio']['bloco'] = 1; p['carga'] = dict(p.get('carga') or {}, comida=60); p['pv'] = estado.pv_max(p)
    descansa()
    try:
        teste.d20x = lambda: [19]; confere('essência: ?' in NM.ver(E, pid, a['serpe']), 'antes de olhar, a mesa só tem o sinal, e "?"'); t1 = calado(NM.olha, E, pid, a['serpe']); confere('essência: veneno' in t1 and 'faz: ?' in t1, 'o primeiro corte: a essência e o que quer'); descansa()
        t2 = calado(NM.abre, E, pid, a['serpe']); confere('faz: Cria' in t2 and a['serpe'] in I, 'o segundo: o que faz e o que o desfaz, e o núcleo fica'); descansa(); t3 = calado(NM.abre, E, pid, a['serpe'], True); descansa()
        if a['serpe'] in I: t3 = calado(NM.abre, E, pid, a['serpe'], True); descansa()
        confere(a['serpe'] not in I and N._cad().sabe(E['gente'][pid], 'nuc/serpe@saber'), 'o terceiro: o núcleo acaba, e fica a página da Resposta')
        calado(NM.oferece, E, pid, a['hidra']); descansa(); s0 = mercado.prata_do_mundo(E); L = N._reg(E, a['hidra']).get('ofertas') or []; m0 = E['gente'][pid]['moedas']; calado(NM.vende, E, pid, a['hidra'], '1'); s1 = mercado.prata_do_mundo(E); confere(1 <= len(L) <= 3 and abs(s1 - s0) < 1e-6 and I[a['hidra']]['dono'] == L[0]['quem'] and E['gente'][pid]['moedas'] >= m0, f'vender: {len(L)} interessados, e a prata do mundo é a mesma')
        lid = E['gente'][pid]['lugar']; descansa(); t = calado(NM.dar, E, pid, a['vampiro']); confere(NM.no_lugar(E, lid) == 'vampiro' and a['vampiro'] not in I, f'dar a um lugar, com licença: {t.splitlines()[-1][:70]}'); descansa(); confere('já tem dono' in calado(NM.dar, E, pid, a['dragão-da-serra']), 'um lugar aceita um só')
        confere('não é o lugar' in calado(NM.devolve, E, pid, a['dragão-da-serra']), 'devolver pede o lugar dele'); E['mundo']['oculto']['nucleo/' + a['dragão-da-serra']]['lid'] = lid
        E['lugares'][lid].update(pop=0); r = calado(NM.devolve, E, pid, a['dragão-da-serra']); E['lugares'][lid].update(pop=400); confere(r.startswith('Devolvido') and 'dragão-da-serra' in E['mundo']['oculto']['nucleos/paz'], 'e, no lugar, a espécie lhe dá um ano de paz')
        g = nasce(E, pid, 'gigante', tipo='arma'); NM.virada(E); descansa(); r = calado(NM.arranca, E, pid, g); confere(N._peca(E, g).get('mudo') and not N.com_vontade(E, I[g]) and any(x['tipo'] == 'nucleo' and x['de'] == 'gigante' and N.humor_do(E, x['id']) == 'em fúria' for x in I.values()), f'arrancar: a peça cala, e o núcleo volta em fúria')
        n = nasce(E, pid, 'lobisomem'); NM.virada(E); it = itens.item('arma', 3, 'x', familia='espada', dono=pid); G.avisa('obra.nasce', E, pid, dict(nucleo=n, tipo='forjar', cat=3), it); confere(it.get('nucleo_de') == 'lobisomem' and it.get('nucleo_essencia') == 'fome' and it.get('nucleo_cat') == 3, 'forjar: a peça leva o núcleo, a categoria e a essência')
        it = itens.item('arma', 3, 'x', familia='espada', dono=pid); G.avisa('obra.nasce', E, pid, dict(contra_nucleo='serpe', tipo='forjar', cat=3), it); confere(it.get('contra_nucleo') == 'serpe', 'e, com a página, a peça sem núcleo leva a Resposta')
    finally: teste.d20x = d0
    confere(not [x for x in estado.valida(E) if 'maestria' not in x], 'o save vale depois de tudo')
    for _ in range(230): E['relogio']['dia'] += 1; NM.virada(E)
    confere(not any((v or {}).get('fim') for k, v in E['mundo']['oculto'].items() if k.startswith('nucleo/') and isinstance(v, dict) and v.get('fim', {}).get('dia', 999) < E['relogio']['dia'] - 1), 'e o que se vendeu chegou ao fim, com notícia'); confere(not [x for x in estado.valida(E) if 'maestria' not in x], 'o save vale')
    E, pid = mundo(); fs = []
    for como in ('forja', 'cofre', 'queima', 'elixir', 'crime', 'lugar'):
        q = sorted(k for k, x in E['gente'].items() if x['estado'] == 'vivo' and k != pid and (x.get('rival') if como == 'forja' else True))[3]; i = nasce(E, q, 'hidra'); NM.virada(E); E['mundo']['oculto']['nucleo/' + i]['fim'] = dict(como=como, quem=q, de=pid, dia=E['relogio']['dia'] + 1); n0 = len(E['mundo']['noticias'])
        for _ in range(95 if como == 'cofre' else 1): E['relogio']['dia'] += 1; NM.virada(E)
        if len(E['mundo']['noticias']) <= n0 and como not in ('forja', 'crime', 'cofre') or [x for x in estado.valida(E) if 'maestria' not in x]: fs.append((como, estado.valida(E)[:1]))
    confere(not fs, f'os seis fins do comprador acontecem, e o save vale {fs or ""}')


def perda():
    """a ferramenta de hidra devolve a obra perdida, pelo caminho do jogo: o que entrou, e nem um a mais, com o recobro, com a Têmpera Certa e sem nenhum; e só a ferramenta daquele ofício"""
    import oficio, teste; import chefes; d0 = teste.d20x; out = {}; trio = {}; nsp = oficio.O.NADA_SE_PERDE
    for nm, of, fx, doma in (('sozinha', 'forja', [], 'hidra'), ('com recobro', 'forja', [dict(chave='recobro')], 'hidra'), ('com a Têmpera Certa', 'forja', [], 'hidra'), ('a de couro, numa espada', 'couro', [], 'hidra'), ('o recobro, sem núcleo', 'forja', [dict(chave='recobro')], None), ('a que sai abaixo', 'forja', [], 'hidra'), ('o trio de Ontem, só', 'forja', [], None), ('o trio e o recobro', 'forja', [dict(chave='recobro')], None), ('o trio e a hidra', 'forja', [], 'hidra'), ('o trio, a hidra e o recobro', 'forja', [dict(chave='recobro')], 'hidra'), ('o trio e a Têmpera Certa', 'forja', [], None)):
        E, pid = mundo(); E['gente'][pid]['lugar'] = next(k for k, l in E['lugares'].items() if l.get('tipo') == 'capital'); f = nasce(E, pid, doma or 'hidra', tipo='ferramenta', oficio=of, forma='jogo', efeitos=fx, nome=f'jogo de {of}')
        if not doma: [E['itens']['itens'][f].pop(k) for k in ('nucleo_de', 'nucleo_cat')]
        for _ in range(3 * ('trio' in nm)): x = nasce(E, pid, 'hidra', tipo='ferramenta', oficio='couro', forma='jogo', efeitos=[], nome='jogo de couro'); [E['itens']['itens'][x].pop(k) for k in ('nucleo_de', 'nucleo_cat')]; E['itens']['itens'][x]['conjunto'] = 'mestre-ontem'
        NM.virada(E); p = E['gente'][pid]; p['carga'] = dict(metal=0, **{f'metal:{c}': 40 for c in range(5)}, comida=40); peca = oficio.molde('arma', 2, familia='espada'); v0 = oficio.valor
        if 'Têmpera' in nm: p['habilidades']['tempera_certa'] = dict(uso=0, grau=2, dia=1, origem='prova', usada=None); p.setdefault('marca', {})['tempera_certa'] = E['relogio']['dia']; oficio.valor = lambda *a, **k: (lambda c: dict(c, hab=dict(c.get('hab') or {}, salva=.5)))(v0(*a, **k))
        try:
            teste.d20x = lambda: [-200]; oficio.O.NADA_SE_PERDE = nsp if 'abaixo' in nm else 99      # hoje a ferramenta Épica já não deixa perder: a perda aqui é forçada, para o dia em que deixar
            R = calado(oficio.forjar, E, pid, peca, blocos=0); oid = R['obra'] if isinstance(R, dict) else None; antes = dict(E['gente'][pid]['carga']); entrou = sum((E['itens']['obras'][oid]['materia'] if oid else {}).values())
            for _ in range(25):
                if oid not in E['itens']['obras']: break
                q = E['gente'][pid]; q['corpo'].update(fome=0, sono=0, cansaco=0); R = calado(oficio.continua, E, pid, oid)
            volta_ = lambda: sum(E['gente'][pid]['carga'].get(k, 0) - antes.get(k, 0) for k in antes if k.startswith('metal')); so = volta_(); ab = str(calado(chefes.ontem, E, pid)) if 'trio' in nm else ''; voltou = volta_(); trio[nm] = (so, voltou, ab.startswith('SAIU')) if 'trio' in nm else None; out[nm] = (R.get('fim') if isinstance(R, dict) else R, entrou, voltou)
        finally: teste.d20x = d0; oficio.valor = v0; oficio.O.NADA_SE_PERDE = nsp
    ok = all(v[0] == ('abaixo' if 'abaixo' in k else 'perdeu') and v[1] > 1 for k, v in out.items()) and out['a que sai abaixo'][2] == (out['a que sai abaixo'][1] + 1) // 2 and all(out[k][1] == out[k][2] for k in ('sozinha', 'com recobro', 'com a Têmpera Certa')) and out['a de couro, numa espada'][2] == 0 and 0 < out['o recobro, sem núcleo'][2] < out['o recobro, sem núcleo'][1]
    confere(ok, 'a obra perdida e a ferramenta de hidra: ' + '; '.join(f'{k}, entraram {v[1]} e voltaram {v[2]}' + ('' if v[0] in ('perdeu', 'abaixo') else f' ({v[0]})') for k, v in out.items()))
    t = {k: v for k, v in trio.items() if v}; confere(len(t) == 5 and all(out[k][1] == v[1] and v[2] == (v[0] == v[1]) for k, v in t.items()) and any(0 < v[0] < v[1] for v in t.values()) and any(v[0] == 0 for v in t.values()), 'e o trio de Mestre Ontem devolve só o que ainda faltava (o que já tinha voltado, e o total; o saldo é sempre zero): ' + '; '.join(f'{k}, {v[0]} de {out[k][1]}, depois {v[1]}' + (', e nada a desfazer' if v[2] else '') for k, v in t.items()))


def vida():
    print('NU6 o mundo'); E, pid = mundo()
    for k in ('serpe', 'cavaleiro-da-cova'): nasce(E, pid, k, tipo='arma')
    for q in sorted(k for k, x in E['gente'].items() if x.get('rival') and k != pid)[:3]: nasce(E, q, 'vampiro', tipo='arma')
    NM.virada(E); n = 364; t = time.process_time(); b0 = len(json.dumps(E['mundo'], ensure_ascii=False)); ev = [0]; ap = estado.aplica
    def conta(E_, tipo, ef, *a, **k): ev[0] += len(json.dumps(ef, ensure_ascii=False).encode()); return ap(E_, tipo, ef, *a, **k)
    estado.aplica = conta; m = 0
    try:
        for _ in range(n): E['relogio']['dia'] += 1; NM.virada(E); m = max(m, sum(len(x.encode()) for x in NM.mesa(E)))
    finally: estado.aplica = ap
    dt = (time.process_time() - t) / n; confere(dt <= .02, f'um ano de viradas: {dt * 1000:.1f} ms por dia'); confere(ev[0] / 52 <= 3072, f'e {ev[0] / 52:.0f} bytes de efeitos por semana'); confere(m <= 2 * TN.MESA + 12, f'a linha da MESA tem até {m} bytes')
    o = E['mundo']['oculto']; confere(0 <= (o.get('despertar') or 0) <= 100 and (o.get('despertar/ano') or [0, 0])[1] <= 15, f"o contador fica entre 0 e 100 ({o.get('despertar')}), e o do mundo sozinho em até 15 por ano ({(o.get('despertar/ano') or [0, 0])[1]})")
    confere(not [x for x in estado.valida(E) if 'maestria' not in x], 'o save vale'); E2 = json.loads(json.dumps({k: v for k, v in E.items() if k != '_novos'})); confere(all(N.vontade(E2, i) == N.vontade(E, i) for i, x in E['itens']['itens'].items() if x.get('nucleo_de')) and NM.mesa(E2) == NM.mesa(E) and NM.so_mestre(E2) == NM.so_mestre(E), 'vai e volta em JSON e diz o mesmo')
    a = json.dumps(N.desperta_ef(E, 'nasce/x', 2)); E['mundo']['oculto']['despertar/feitos'] = {'nasce/x': 2}; confere('"soma", 2' in a and N.desperta_ef(E, 'nasce/x', 1) == [] and ['mundo', 'oculto', 'despertar', 'soma', 3] in N.desperta_ef(E, 'nasce/x', 5), 'o contador: o feito novo soma; o repetido, só a diferença, e só se for maior')
    E0, p0 = mundo(marco=False); nasce(E0, p0, 'serpe', tipo='arma'); x = json.dumps(E0['mundo'], sort_keys=True, ensure_ascii=False); NM.virada(E0); confere(x == json.dumps(E0['mundo'], sort_keys=True, ensure_ascii=False) and NM.mesa(E0) == [] and N.bloco(E0, p0, 'nada', True) == [] and N.desperta_ef(E0, 'x', 1) == [], 'no mundo sem o marco, nada')
    def seca(esp): _R.seed(2); S = luta.nova([P('Eu', 3, esp)], [P('Ele', 3)], quieto=True); luta.corre(S); return (S['fim'], S['r'], [(f['nome'], f['pv'], f['feridas']) for f in S['L']])
    confere(seca('serpe') == seca(None), "e a luta sem S['var'] é, dado por dado, a mesma")
    # a luta do mundo: o que se fez nela atende a vontade, e o que se viu vai ao caderno
    i = nasce(E, pid, 'hidra', tipo='arma'); [E['itens']['itens'][k].update(uso=None) for k, x in E['itens']['itens'].items() if x.get('dono') == pid and x.get('uso') == 'arma']; E['itens']['itens'][i]['uso'] = 'arma'; NM.virada(E); E['mundo']['oculto']['peca/' + i]['vontade'].update(grau=1)
    _R.seed(1); S = luta.nova([estado.lutador(E, pid)], [bichos.bicho('lobo')], var=True, quieto=True); f = S['L'][0]; ok = [n['esp'] for n in f.get('nuc') or ()]; f['feridas'].append(['braços', False]); f['nuc'][-1]['visto'] = True if f.get('nuc') else None; ef = N._volta(E, S, f, pid, []); estado.aplica(E, 'mestre', ef, texto='prova')
    confere('hidra' in ok and N.grau(E, i) == 0 and N.sabe(E['gente'][pid], 'hidra', 'ativo'), f'a luta do mundo: a ficha leva o núcleo {ok}, o corte a atende, e o ativo visto vai ao caderno')


if __name__ == '__main__':
    G.carrega(); a = sys.argv[1:]
    if a[:1] == ['medir']: sm = next((int(x[8:]) for x in a if x.startswith('semente=')), 20000); sys.exit(medir(int(a[1]), int(a[2]), [x for x in a[3:] if x != 'grava' and '=' not in x], sm, 'grava' in a))
    if not a or a[0] == 'mundo': respostas(); tela(); corpos(); fome(); na_mao(); cresce(); destinos(); perda(); vida()
    if not a or a[0] == 'forca': forca()
    print(f'{"TUDO PASSA" if not FALHAS else str(len(FALHAS)) + " FALHA(S): " + "; ".join(FALHAS)}   ({time.process_time() - T0:.0f} s de processador)'); sys.exit(bool(FALHAS))
