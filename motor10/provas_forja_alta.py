#!/usr/bin/env python3
"""provas_forja_alta.py — área 4 (parte 1): a obra que pergunta. Mundos de rascunho em pasta temporária; nunca o save.
  F1 as duas portas · F2 sem o marco, igual ao HEAD · F3 os robôs · F4 `ja_e_boa` · F5 o teto do Processo · F6 marcos · F8 o destino do núcleo · F9 preview = obra
  F10 as falhas · F11 muda_iid · F12 o último serviço · F13 a tela · F14 a entrada · F15 a virada · F16 a varredura com gravação e relógio
  F27 a porta em matriz (todo ofício e forma × Rara a Mítica × seis pagamentos, por comando) · F28 o que gasta peça × a peça numa obra ou na bancada de outro · F29 a chance dita ao abrir é a rolada, no foco, na leva, na gravação e na runa; as frases · F30 a varredura da mesa de runas e da botica
  F23 a obra em curso sempre tem saída na tela, a mão do dono, uma peça numa obra só, o núcleo calado, e a varredura disso com gravação
  F24 o que houve com o núcleo e com a mão se diz em todo fim; o jeito e a chance ao abrir e no ver; a peça com outro; a criança; toda recusa diz que nada mudou; as chaves das tabelas na tela
  F19 a volta ao fogo não cria riqueza, pede a mão e diz o que não conserta; o menu só oferece o que o comando faz · F20 a obra aberta antes da etapa
  F21 o conserto dito antes e depois, o reforço que não pega, a peça que espera, a matéria da leva, a morte na bancada, quem bate à porta, o que o bicho pede
  F22 o reforço de um degrau, a tardia consertada, a peça em duas obras, as três falhas, o remendo solto, o núcleo que não envelhece no ferro, as frases
  F18 a segunda leva de consertos: o preço das duas mãos, a pressa que se oferece, os blocos ditos e cobrados, a volta ao fogo, a herança pelo cria.herda, a prata enterrada
  F17 os consertos do juízo: os rumos que dão certo, o torrão, o sinal nos três fins, o que fugiu, a morte, quatro mãos, a herança, a marca velha, a nascença
Uso: python3 provas_forja_alta.py        (semente=N repete)
"""
import sys, os, io, json, math, random, secrets, tempfile, contextlib, subprocess, time, copy
sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); os.chdir(AQUI)
_TMP = tempfile.TemporaryDirectory(prefix='a04_forja_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
import tabelas_nucleos as TN, nucleos, provas_oficio as P, etapa_variedade as EV, estado, oficio, ato, ganchos as G, materiais, caderno
import forja_alta as F, tabelas_forja_alta as TF, tabelas_materiais as TM, tabelas_essencias as TE, tabelas_oficio as O, tabelas as T
SEM = int(next((a.split('=')[1] for a in sys.argv[1:] if a.startswith('semente=')), secrets.randbelow(10 ** 6))); random.seed(SEM)


def dado_da_semente(nome):
    """o dado do jogo é o `secrets`: aqui ele sai da semente e do nome da prova, para `semente=N` dar sempre a mesma corrida, sozinha ou com as outras"""
    R = random.Random(f'{SEM}|{nome}'); secrets.randbelow = R.randrange; random.SystemRandom = lambda: R


dado_da_semente('')
FALHOU = []


def confere(ok, texto):
    print(('ok   ' if ok else 'FALHA ') + texto, flush=True)
    if not ok: FALHOU.append(texto)


def quieto(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **k)


def mundo(perfil='Mestre de build', semente=1, marco=True):
    E = P.ferreiro_de(perfil, semente)
    if marco: EV.entra(E, frentes=())
    return E


def da(E, *ef): ef and estado.aplica(E, 'gera', list(ef), onde='vila', texto='a prova')


def nomes(cat, base='metal'): return sorted(n for n, r in TM.MATERIAL.items() if r['cat'] == cat and r.get('base') == base)


def peca(cat, nome=None, **kw): return dict(P.espada(cat), **({'materia_de': nome} if nome else {}), **kw)


def nucleo(E, cat, de='lobisomem', dono='eu'):
    da(E, ['item', 'nasce', dict(tipo='nucleo', cat=cat, nome=f'Núcleo {T.CATS[cat]} de prova', dur=[1, 1], dono=dono, onde=None, de=de, historia=[])]); return f"i{E['itens']['seq']:04d}"


def prepara(E, pc):
    if pc.get('materia_de'):
        da(E, *materiais.ensina_ef(E, 'eu', pc['materia_de'], trato=True))
        for t in ('b', 'a', ''):
            try: return materiais.na_peca(E, 'eu', dict(pc), dict(materia=pc['materia_de'], **({'trato': t} if t else {})))
            except SystemExit: pass
    return pc


def abre(E, pc, nid=None):
    """uma obra de espada aberta, com a matéria na mão"""
    if nid is None: pc = prepara(E, pc)
    mat = oficio.materia_da_obra(E, 'eu', pc)
    da(E, *[['pessoa', 'eu', 'carga.' + k, 'soma', n + 60] for k, n in mat.items()])
    return oficio.forjar(E, 'eu', pc, blocos=0, nucleo=nid)['obra']


def chance(c, quer): return sum(q for k, q in c['chances'].items() if k is not None and k >= quer)


def conta(E, cat, pc, teto_menos=0): return oficio.valor(E, 'eu', cat, 'forja', 'vila', 'acaso', None, pc)


# ---------- F1 ----------
def f1():
    pior = 0; teto = True
    for perfil in ('Treinado de build', 'Mestre de build', 'Mestre tardio', 'Lendário de build'):
        E = mundo(perfil)
        for cat in (3, 4, 5):
            a = conta(E, cat, peca(cat, nomes(cat)[0])); b = conta(E, cat, peca(cat, nucleo='x'))
            pior = max(pior, abs(chance(a, cat) - chance(b, cat))); teto &= a['teto'] == b['teto']
    confere(pior <= .01 and teto, f'F1 duas portas: maior diferença de chance {100 * pior:.2f} pontos (folga 1); mesmo teto: {teto}')


# ---------- F2 ----------
_F2 = r'''
import sys, os, json, tempfile, random, secrets
sys.dont_write_bytecode=True
sys.path.insert(0, sys.argv[1]); os.chdir(sys.argv[1]); t=tempfile.TemporaryDirectory(); os.environ['MOTOR10_MUNDO']=t.name
R=random.Random(int(sys.argv[2])); secrets.randbelow=lambda n: R.randrange(n)
import provas_oficio as P, oficio, estado
out=[]
for i in range(12):
    cat=i%6; E=P.ferreiro_de(('Treinado de build','Mestre de build','Lendário de build')[i%3], i+1)
    pc=P.espada(cat); nid=P.entrega(E, pc)
    r=oficio.forjar(E,'eu',pc,blocos=0,nucleo=nid); oid=r['obra']
    if E['itens']['obras'][oid]['pede']>3: oficio.continua(E,'eu',oid,1)
    estado.aplica(E,'mestre',[['obra',oid,'blocos','poe',E['itens']['obras'][oid]['pede']]],texto='p')
    f=oficio.remata(E,oid)
    out.append([f['fim'], f['texto'], E['itens']['itens'], E['gente']['eu'], (E.get('mundo') or {}).get('oculto')])
print(json.dumps(out, sort_keys=True, ensure_ascii=False, default=str))
'''


def f2():
    d = os.path.join(_TMP.name, 'head'); os.makedirs(d)
    ar = subprocess.run(['git', '-C', AQUI, 'archive', 'HEAD', '.', ':!mundo'], capture_output=True)
    if ar.returncode: return confere(False, 'F2 sem git para o gabarito: ' + ar.stderr.decode()[:100])
    subprocess.run(['tar', '-x', '-C', d], input=ar.stdout, check=True)
    s = os.path.join(_TMP.name, 'f2.py'); open(s, 'w').write(_F2)
    env = {k: v for k, v in os.environ.items() if k != 'MOTOR10_MUNDO'}; env['PYTHONHASHSEED'] = '0'
    a, b = (subprocess.run([sys.executable, s, x, str(SEM)], capture_output=True, text=True, env=env) for x in (d, AQUI))
    confere(a.returncode == 0 and b.returncode == 0 and a.stdout == b.stdout, f'F2 sem o marco, 12 obras iguais byte a byte ao HEAD ({len(a.stdout)} bytes){"" if a.returncode == 0 == b.returncode else " " + (a.stderr + b.stderr)[-300:]}')


# ---------- F3 e F4 ----------
# SUPOSTO (dito também na regra, 04_obra.md): 60% das peças ficam com quem as forja, e 40% vão à praça. O que só pesa em quem usa (durabilidade, essência que dorme) e o que só pesa em quem vende (o preço) entram nessa proporção
FICA = .6
SEMENTES_F3 = (11, 22, 33); CASOS_F3 = 240      # por apuro e por semente; cobra-se a média das três
# todo custo e todo ganho que o código conhece. Chave nova sem peso aqui derruba a prova (`_estranho`), e F3b confere que o comando não cobra nada fora delas
CUSTOS = {'ferida', 'cansaco', 'bens', 'prata', 'paga', 'blocos', 'espera', 'parado', 'opiniao', 'alma', 'noticia', 'pv'} | {'enterra', 'prata_cat', 'comum', 'carvao_cat', 'comida', 'lenha', 'pocoes'}      # os do segundo grupo já viraram bens ou prata em _custa
CUSTOS_BRUTOS = CUSTOS | {'quer', 'jornada'}
GANHOS = {'soma', 'escolhe', 'dur', 'marca', 'dorme', 'forro', 'alma_dorme', 'sinal', 'prazo', 'fecha_ja', 'humor', 'primeiro'}
MARCAS = {'trinca', 'viram', 'ninguem', 'duas_maos'}


def _estranho(c, g, brutos=False):
    e = sorted(set(c) - (CUSTOS_BRUTOS if brutos else CUSTOS)) + sorted(set(g) - GANHOS) + sorted({g.get('marca')} - MARCAS - {None})
    if e: raise ValueError(f'a prova de equilíbrio não conhece: {e}')


def _custo(E, o, c, casual, uso):
    pede = o['pede']; x = 0; _estranho(c, {})
    if c.get('ferida'): x += .22 if casual['luta'] else .05
    x += .012 * (c.get('cansaco') or 0)
    x += .01 * sum(c.get('bens', {}).values()) + .0005 * (c.get('prata', 0) + c.get('paga', 0))
    if c.get('blocos'): x += c['blocos'] / pede * casual['pressa']
    if c.get('espera'): x += .6 * c['espera'] / pede * casual['pressa'] + (.05 if casual['pressa'] > 1 else 0)
    if c.get('parado'): x += c['parado'] / pede * casual['pressa']
    if c.get('opiniao'): x += .03
    if c.get('alma'): x += .15
    if c.get('noticia'): x += 0
    if c.get('pv'): x += .1
    return x


def _humor_vale(g, cat, casual, uso, dar):
    """`ele_pede`: o que o humor vale, pelos números que o código lê (tabelas_nucleos.HUMOR, USOS e o primeiro prazo em dobro), contra o núcleo desperto e de prazo comum. `dar`: o que custa dar ao bicho o que ele
    quer, a mesma conta da bancada, que na vida se repete a cada prazo. SUPÕE-SE: um uso a mais do golpe dela vale .25 repartido pelos que ela já tem, e metade a quem luta pouco; o prazo que cai à metade é
    dar uma vez a mais, e o primeiro prazo em dobro, meia vez a menos; quem vende só sente que o comprador pergunta"""
    H = TN.HUMOR[g['humor']]; x = 0
    if not uso: return .02 if g.get('primeiro') else -.02 * (H['prazo'] < 1)
    x += H['usos'] * .25 / TN.USOS[cat] * (1 if casual['luta'] else .5)
    x -= (1 / H['prazo'] - 1) * (dar + .03)
    if g.get('primeiro'): x += .5 * dar + .03
    return x


def _ganho_custo(g, uso):
    """o que a saída marca na peça ou na vida, em fração (negativo: perda). O que mexe em preço ou em durabilidade é o número que o CÓDIGO lê (F18a confere que ele o lê), nunca um peso da prova"""
    x = 0; _estranho({}, g)
    m = g.get('marca')
    if m == 'trinca': x -= TF.TRINCA / 2 if uso else TF.TRINCA / 5      # metade da durabilidade, como o `dur` de baixo; quem vende só a perde se o comprador voltar
    if m == 'viram': x += 0 if uso else TF.VIRAM            # o preço é o que o código lê (peca.preco): só pesa em quem vende
    if m == 'ninguem': x += 0 if uso else TF.NINGUEM
    if m == 'duas_maos': x += 0 if uso else TF.DUAS_MAOS
    if g.get('dorme'): x -= .12 if uso else .02
    if g.get('forro'): x += .10 if uso else .05
    x += (g.get('dur') or 0) / 2
    if g.get('sinal'): x += -.10 if uso else .06
    if g.get('alma_dorme'): x -= .10 if uso else .02
    return x


# os robôs (peso da chance, peso do custo): o que pesa mais a chance, o que pesa mais o bolso, o do meio, e os extremos; todos olham as saídas que a TELA oferece (forja_alta.saidas). Os dois de um olho só
# (só a categoria; só o custo), do desenho, medem a contra b: a pressa não cobra nada em bens, e quem não olha a chance a tomaria sempre
ROBOS = dict(chance=(1.25, .85), bolso=(.7, 1.15), meio=(1, 1), muito_chance=(3, 1), muito_bolso=(1, 2), so_chance=(1, 0), so_custo=(0, 1))


def f3():
    mundos = {p: mundo(p) for p in ('Treinado de build', 'Mestre de build', 'Mestre tardio', 'Lendário de build')}
    V = {}; ninho = {}
    for a in TF.APUROS.values():
        for l in 'ab': _estranho(a[l][1], a[l][2], True)
    for x in (*TF.QUER_CUSTA.values(), *TF.CEDE.values()): _estranho(x, {}, True)
    pega = False
    try: _custo(None, dict(pede=9), dict(bens={}, vigilia=1), {}, True)
    except ValueError: pega = True
    confere(pega, 'F3a custo que a prova não conhece derruba a prova')
    for k, sem in [(k, s) for k in TF.APUROS for s in SEMENTES_F3]:
        V.setdefault(k, []); R = random.Random(f'F3|{k}|{sem}')      # semente fixa, por apuro: a mesma medida em toda rodada
        for i in range(CASOS_F3):
            E = mundos[R.choice(list(mundos))]; cat = R.choice((3, 4, 5))
            E2 = dict(E, itens=dict(E['itens'], obras={}))
            pc = peca(cat, nomes(cat)[R.randrange(len(nomes(cat)))])
            n = O.blocos_da_obra(cat, 'acaso', None); o = dict(id=f'o9{i:03d}', quem='eu', lugar='vila', tipo='forjar', oficio='forja', peca=pc, cat=cat, pede=n, blocos=int(n * .7), materia=oficio.materia_da_obra(E, 'eu', pc), apuros=[], nucleo=None)
            if k == 'ele_pede':      # um núcleo vivo de verdade na obra: a espécie sorteada entre todas (o que ele pede é o que custa)
                esp = R.choice(sorted(nucleos.NC)); o['nucleo'] = ninho.get((id(E), esp, cat)) or ninho.setdefault((id(E), esp, cat), nucleo(E, cat, de=esp))
            o['apuro'] = dict(k=k, n=o['blocos'], quem='eu')
            E2['itens']['obras'][o['id']] = o
            casual = dict(luta=R.random() < .35, pressa=R.choice((.6, 1, 1.6))); uso = R.random() < FICA
            res = {}
            for letra in F.saidas(k):
                ok, _ = F._previa(E2, 'eu', o, letra); c, g = dict(bens={}), F._da_pressa(k)
                if letra != 'pressa':
                    c, _, _ = F._custa(E2, 'eu', o, o['apuro'], letra); g = TF.APUROS[k][letra][2]
                if g.get('fecha_ja'):
                    ok2 = F._previa(E2, 'eu', o, letra)[1]; ok = chance(ok2, cat - 1) * .45 + chance(ok2, cat) * .55      # um degrau abaixo vale menos
                res[letra] = (ok, -_custo(E2, o, c, casual, uso) + _ganho_custo(g, uso) + (_humor_vale(g, cat, casual, uso, _custo(E2, o, F._custa(E2, 'eu', o, o['apuro'], 'a')[0], casual, uso)) if g.get('humor') else 0))
            if .05 <= F._previa(E2, 'eu', o, 'pressa')[0] <= .99: V[k].append((sem, res))
    linhas = []; pior = {}
    for nome, (W, C) in ROBOS.items():
        for k, casos in V.items():
            olha = ('a', 'b') if 0 in (W, C) else F.saidas(k)
            if not casos: continue
            conta_ = {x: 0 for x in olha}; por = {s: sum(z == s for z, _ in casos) for s in SEMENTES_F3}
            for sem, res in casos:
                # quem só olha uma coisa desempata pela outra
                conta_[max(olha, key=lambda l: (round(res[l][0] * W + res[l][1] * C, 6), res[l][1] if W else res[l][0]))] += 1 / por[sem] / len(SEMENTES_F3)      # a média das três sementes, cada uma com o mesmo peso
            x = max(conta_, key=conta_.get); fr = conta_[x]
            if fr > pior.get(nome, (0,))[0]: pior[nome] = (fr, k, x)
            linhas.append((nome, k, {l: round(100 * v) for l, v in conta_.items()}))
    for k in V:
        print(f'     {k}: ' + ' · '.join(f"{nome} " + '/'.join(str(d[l]) for l in d) for nome, q, d in linhas if q == k))
    vazios = [k for k, v in V.items() if len({s for s, _ in v}) < len(SEMENTES_F3)]
    for nome in ROBOS:
        fr, k, x = pior.get(nome, (0, '-', '-'))
        confere(fr <= .70 and not vazios, f'F3 robô {nome}: nenhuma saída passa de 70% na média de {len(SEMENTES_F3)} sementes de {CASOS_F3} casos (a maior: {k} {x} {100 * fr:.0f}%)' + (f'; sem caso: {vazios}' if vazios else ''))


def f3b():
    """o que `escolhe` cobra de verdade, efeito por efeito e no relógio, é o que `_custa` diz: custo escondido (o que a tela não diz, ou a prova não pesa) aparece aqui"""
    ruim = []; n = 0; aplica = estado.aplica
    for k in TF.APUROS:
        for letra in 'ab':
            for de in ('lobisomem', 'dragão-da-serra', 'grifo') if k == 'ele_pede' else ('lobisomem',):
                E = mundo(); _gente(E, 'ze', 900); nid = nucleo(E, 4, de=de) if k == 'ele_pede' else None; oid = abre(E, peca(4, nomes(4)[0])); p = E['gente']['eu']; p['moedas'] = 5000; p['pv'] = estado.pv_max(p); p['corpo'].update(fome=0, sono=0, cansaco=0)
                da(E, *[['pessoa', 'eu', 'carga.' + b, 'soma', 60] for b in ('carvão', 'comida', 'lenha', 'remédio')], ['obra', oid, 'nucleo', 'poe', nid], ['obra', oid, 'blocos', 'poe', 30], ['obra', oid, 'apuro', 'poe', dict(k=k, n=1, quem='ze')]); o = E['itens']['obras'][oid]
                c, linhas, _ = F._custa(E, 'eu', o, o['apuro'], letra); g = TF.APUROS[k][letra][2]; tela = '\n'.join(F._mostra_obra(E, 'eu', o)); t0, p0 = _agora(E), o['pede']; pago = {}; dentro = []
                def olha(E_, tipo, ef, *a, **kw):
                    if 'responde à obra' in str(kw.get('texto')): dentro.append(ef)
                    return aplica(E_, tipo, ef, *a, **kw)
                estado.aplica = olha
                try: ok, t = _recusa(F.c_escolhe, E, 'eu', [oid, letra])
                finally: estado.aplica = aplica
                for x in dentro[0] if dentro else []:
                    if x[0] == 'pessoa' and x[1] == 'eu' and x[2].startswith('carga.'): pago[x[2][6:]] = pago.get(x[2][6:], 0) - x[4]
                    elif x[0] == 'pessoa' and x[2] in ('moedas', 'cansaco', 'pv'): pago[(x[1], x[2])] = pago.get((x[1], x[2]), 0) - x[4]
                    elif x[0] == 'ferida': pago['ferida'] = 1
                    elif x[0] == 'pessoa' and x[2] == 'memoria': pago['opiniao'] = x[4]['peso']
                    elif x[0] == 'obra' and x[2] in ('pede', 'espera_ate'): pago[x[2]] = x[4]
                    elif x[0] == 'obra' and x[2] in ('apuros', 'apuro', 'com_quem', 'frases', 'enterrada', 'fregues', 'pediu', 'fecha_ja') or x[0] == 'estoque' or x[0] in ('noticia', 'mundo') or x[0] == 'item' and x[2] == 'humor' or x[0] == 'pessoa' and x[2].startswith('marca.caderno'): pass
                    else: ruim.append((k, letra, 'efeito que a prova não conhece', x[:4]))
                sinal = pago.pop(('ze', 'moedas'), 0); quer = {**{b: q for b, q in c['bens'].items() if q}, ('eu', 'cansaco'): -c.get('cansaco', 0), ('eu', 'pv'): c.get('pv', 0), ('eu', 'moedas'): c.get('prata', 0) + c.get('paga', 0) - (sinal if g.get('sinal') else 0), 'ferida': 1 if c.get('ferida') else 0, 'opiniao': c.get('opiniao', 0), 'espera_ate': E['relogio']['dia'] + c['espera'] if c.get('espera') else 0}
                if not g.get('fecha_ja'): quer['pede'] = c.get('blocos', 0)
                else: pago.pop('pede', None)
                difere = {q: (quer.get(q, 0), pago.get(q, 0)) for q in {*quer, *pago} if quer.get(q, 0) != pago.get(q, 0)}; obra = E['itens']['obras'].get(oid); tempo = _agora(E) - t0 + (obra['pede'] - p0 if obra else 0); devia = c.get('parado', 0) + c.get('blocos', 0)
                calado = [q for q in ('blocos', 'parado', 'cansaco', 'espera', 'prata', 'paga') if c.get(q) and str(c[q]) not in ' '.join(linhas)] + [l for l in linhas if l not in tela]
                n += ok
                if not ok or difere or calado or not g.get('fecha_ja') and tempo != devia: ruim.append((k, letra, de, t[:80] if not ok else '', difere, f'tempo {tempo} de {devia}', calado))
    confere(not ruim and n >= 22, f'F3b as {n} saídas cobram o que dizem, nada mais (bens, prata, corpo, blocos, relógio): {ruim[:3]}')


def f4():
    pior = 0; blocos = True
    for perfil in ('Treinado de build', 'Mestre de build', 'Mestre tardio', 'Lendário de build'):
        E = mundo(perfil)
        for cat in (3, 4, 5):
            n = O.blocos_da_obra(cat, 'acaso', None); n1 = O.blocos_da_obra(cat - 1, 'acaso', None); b = math.ceil(n * TF.MARCOS[cat][-1])
            a = conta(E, cat, peca(cat, nomes(cat)[0]))
            o = dict(id='o9', quem='eu', lugar='vila', tipo='forjar', oficio='forja', cat=cat, pede=n, blocos=b, peca=peca(cat, nomes(cat)[0]), apuros=[], fecha_ja=True)
            E['itens'].setdefault('obras', {})['o9'] = o
            fj = oficio.valor(E, 'eu', cat, 'forja', 'vila', 'acaso', None, o['peca'])
            E2 = dict(E, itens=dict(E['itens'], obras={'o9': o}))
            fj = F._previa(E2, 'eu', dict(o, fecha_ja=False, apuro=dict(k='ja_e_boa', n=b)), 'a')[1]
            del E['itens']['obras']['o9']
            direto = conta(E, cat - 1, peca(cat - 1, nomes(cat - 1)[0] if nomes(cat - 1) else None))
            pior = max(pior, chance(fj, cat - 1) - chance(direto, cat - 1))
            blocos &= chance(fj, cat - 1) / b <= chance(direto, cat - 1) / n1 + 1e-9
    confere(pior <= .01 and blocos, f'F4 tirar a peça antes contra o degrau de baixo direto: no máximo {100 * pior:+.1f} pontos; rende menos por bloco: {blocos}')


# ---------- F5 ----------
def f5():
    E = mundo(); extra = []

    def passiva(c, E_, pid, o):
        oficio.na_parte(c, 'processo', 'passiva de prova', extra[0]) if extra else None; return c
    G.P['obra.valor'].append((60, 9999, passiva)) if hasattr(G, 'P') else None
    reg = G.em('obra.valor', 60)(passiva)
    pc = peca(3, nomes(3)[0]); o = dict(id='o9', quem='eu', lugar='vila', tipo='forjar', oficio='forja', cat=3, pede=40, blocos=30, peca=pc, apuros=[['suor', 'a'], ['quatro_maos', 'a']])
    E['itens'].setdefault('obras', {})['o9'] = o
    proc = lambda c: sum(n for k, n in next(x for x in c['partes'] if x['parte'] == 'processo')['mais'])
    base = proc(conta(E, 3, pc)); o['apuros'] = []
    base = proc(conta(E, 3, pc)); extra.append(8); o['apuros'] = [['suor', 'a'], ['quatro_maos', 'a']]
    c = conta(E, 3, pc); alto = proc(c) - base; linha = any(k.startswith('mais fogo') for k, _ in next(x for x in c['partes'] if x['parte'] == 'processo')['mais'])
    extra[0] = -30; baixo = proc(conta(E, 3, pc)) - base
    extra.clear(); del E['itens']['obras']['o9']
    confere(alto == TE.PROCESSO_TETO[1] and baixo == TE.PROCESSO_TETO[0] and linha, f'F5 teto do Processo: +18 pedido dá {alto:+d} (teto +12), −20 dá {baixo:+d} (chão −8), com a parcela do corte na tela: {linha}')


# ---------- F6, F7, F9 ----------
def f6():
    voltas = 0; erros = []; recusas = 0; perguntas = 0; difere = 0
    for i in range(24):
        E = mundo('Mestre de build', i + 2); cat = 3 + i % 2; pc = peca(cat, nomes(cat)[i % len(nomes(cat))])
        try:
            pc = prepara(E, pc); antes = conta(E, cat, pc); oid = abre(E, pc)
        except SystemExit as x:
            if 'não serve' not in str(x): erros.append(str(x))
            continue
        o = E['itens']['obras'][oid]; dep = conta(E, cat, o['peca']); difere += antes['chances'] != dep['chances']
        for _ in range(80):
            o = E['itens']['obras'].get(oid)
            if not o: break
            if o.get('apuro'):
                perguntas += 1
                b0 = o['blocos']
                try: oficio.continua(E, 'eu', oid); erros.append('andou com pergunta aberta')
                except SystemExit: recusas += 1
                for l in random.sample(('a', 'b', 'pressa'), 3):
                    try:
                        F.c_escolhe(E, 'eu', [oid, l])
                        if l not in F.saidas(o['apuro']['k']): erros.append('aceitou a pressa que a tela não oferece')
                        break
                    except SystemExit: pass
                try: F.c_escolhe(E, 'eu', [oid, 'pressa']); erros.append('respondeu duas vezes') if o.get('apuro') is None else None
                except SystemExit: pass
                continue
            p = E['gente']['eu']; p['pv'] = estado.pv_max(p); p['cansaco'] = 0; p['feridas'] = []; p['moedas'] = 999; p['carga']['comida'] = 20
            if o.get('espera_ate', 0) > E['relogio']['dia']: E['relogio']['dia'] = o['espera_ate']
            falta = F.marcos(o); passou = len(o.get('apuros') or [])
            if passou < len(falta) and o['blocos'] > falta[passou] + 0 and not o.get('fecha_ja'): erros.append(f"pulou o marco {falta[passou]} ({o['blocos']})")
            try: oficio.continua(E, 'eu', oid, random.choice((1, 3, None, None)))
            except SystemExit as x:
                if 'descansa' not in str(x): erros.append(str(x)); break
            ks = [k for k, _ in (E['itens']['obras'].get(oid) or {}).get('apuros') or [] if k != '-']
            if len(ks) != len(set(ks)): erros.append('apuro repetido')
        voltas += oid not in E['itens']['obras']; erros += estado.valida(E)[:2]
    confere(not erros and voltas >= 18 and perguntas >= 20, f'F6/F7 {voltas} obras fechadas, {perguntas} perguntas, {recusas} vezes a obra não andou com a pergunta aberta; erros: {sorted(set(erros))[:4]}')
    confere(not difere, f'F9 a chance antes de abrir é a da obra aberta: {difere} diferenças em 24')


# ---------- F8 ----------
def f8():
    E = mundo(); r = []; mudos = []
    nid = nucleo(E, 3)
    for j, sai, mat, quer in (('no-fogo', None, None, 'some'), ('frio', None, None, 'fica'), ('na-mao', None, None, 'fica'), ('no-fogo', 3, None, 'some'), ('no-fogo', 2, 'x', 'fica'), ('no-fogo', 2, None, 'some')):
        o_ = dict(nucleo=nid, assenta=j, peca=dict(materia_de=mat, com_nucleo='eu')); it_ = None if sai is None else dict(cat=sai); ef = F.destino(E, o_, it_); t = F.destino_diz(E, o_, it_, ef, 'o núcleo')
        if 'o núcleo' not in t or ('ferida grave nos braços' in t) != any(x[0] == 'ferida' for x in ef): mudos.append((j, sai, t))
        some = any(x[0] == 'item' and x[2] == 'some' for x in ef); r.append(some == (quer == 'some'))
    confere(all(r) and not mudos, f'F8 destino do núcleo (fogo, frio, na mão, peça boa, matéria de nome, sem matéria), e a frase de cada um: {r} {mudos}')


# ---------- F10 ----------
def f10():
    E = mundo(); n = 0; com = {}
    for i in range(2000):
        cat = random.choice((3, 4, 5)); nm = random.choice(nomes(cat) + [x for x, r in TM.MATERIAL.items() if r['cat'] == cat])
        fim = random.choice(('abaixo', 'perdeu'))
        o = dict(id=f'o{i + 5000}', quem='eu', lugar='vila', tipo='forjar', oficio='forja', cat=cat, peca=dict(materia_de=nm), fim=fim, sai=cat - 1 if fim == 'abaixo' else None,
                 dados=dict(partes=[dict(parte=q, dado=[random.randint(1, 20)]) for q in ('materia', 'processo', 'tecnica', 'acaso')]))
        ess = TM.MATERIAL[nm]['essencia']
        for k, d in TF.FALHAS:
            if d['fim'] == fim and F._causa(E, o, d['causa'], ess) and estado.sorte_fixa(E, f"forja_alta|falha|{o['id']}|{k}").random() < d['p']: com[k] = com.get(k, 0) + 1; n += 1; break
    pior = max(com.values()) / 2000
    confere(.40 <= n / 2000 <= .70 and pior <= .30, f'F10 de 2000 obras altas falhadas, {n / 20:.0f}% deixam coisa; a mais comum {100 * pior:.0f}%; ' + ' '.join(f'{k} {v}' for k, v in sorted(com.items())))
    erros = []
    for k, d in TF.FALHAS:
        E = mundo(); o = dict(id='o7000', quem='eu', lugar='vila', tipo='forjar', oficio='forja', cat=4, peca=dict(materia_de=nomes(4)[0]), fim=d['fim'])
        iid = None
        if d['fim'] == 'abaixo': da(E, ['item', 'nasce', P.item('arma', 3, familia='espada', dono='eu')]); iid = f"i{E['itens']['seq']:04d}"
        try:
            F._deixa(E, 'eu', iid, o, k, d, 'maré', 'lobisomem')
            for a in ([], ['o7000'], ['o7000', 'alimenta'], ['o7000', 'torto'], [iid] if iid else []):
                try: F.c_falha(E, 'eu', a)
                except SystemExit: pass
            for _ in range(4): E['relogio']['dia'] += 100; F.virada(E)
        except Exception as x: erros.append(f'{k}: {x!r}')
        erros += [f'{k}: {x}' for x in estado.valida(E)[:2]]
    confere(not erros and F.ap_mole.caiu == 0, f'F10b as {len(TF.FALHAS)} falhas nascem, respondem e passam 400 dias: {erros[:4]} ap_mole.caiu={F.ap_mole.caiu} {F.ap_mole.porque or ""}')


# ---------- F11 ----------
def f11():
    E = mundo(); da(E, ['item', 'nasce', P.item('arma', 3, familia='espada', dono='eu')]); v = f"i{E['itens']['seq']:04d}"
    da(E, F.poe(f'peca/{v}', dict(atos=3, apelido='x')), F.poe('mitica/fogo/prova', dict(iid=v, dia=1)), F.poe('lista/prova', [v, 'a/' + v]), ['pessoa', 'eu', 'marca.laco', 'poe', {v: dict(n=1, grau=2)}])
    n, ef = F._refaz(E, v, lambda x: x.update(historia=list(x.get('historia') or []) + ['refeita']))
    da(E, *ef)
    resto = json.dumps([E['mundo']['oculto'], E['gente']['eu'].get('marca')], default=str); resto = resto.replace(f'"antes": "{v}"', '')
    confere(v not in resto and F.pm(E, n).get('atos') == 3 and n in E['itens']['itens'] and v not in E['itens']['itens'] and not estado.valida(E), f'F11 a peça troca de id ({v} -> {n}) e nada fica apontando para o velho')


# ---------- F12, F13, F14, F15 ----------
def f12():
    E = mundo(); r = []
    def S(lut, **kw): return dict(L=lut, log=[], quieto=True, var=True, **kw)
    g = lambda **kw: dict(dict(nome='A', lado='A', estado='morto', x=0, pv=-3, morte=[3, 0]), **kw)
    for caso, lut, kw, quer in (('o dono', [g(fa_ult='i1')], {}, True), ('o aliado colado', [g(), g(nome='B', estado='pe', fa_ult='i2', x=1)], {}, True), ('o aliado longe', [g(), g(nome='B', estado='pe', fa_ult='i2', x=9)], {}, False),
                               ('em duelo', [g(fa_ult='i1')], dict(duelo=True), False), ('já salvo por outra coisa', [g(fa_ult='i1', segurou=True)], {}, False), ('sem peça', [g()], {}, False)):
        s = S(lut, **kw); F._ultimo(s, lut[0]); r.append((caso, (lut[0]['estado'] == 'caido') == quer))
        if quer:
            lut[0]['estado'] = 'morto'; F._ultimo(s, lut[0]); r.append((caso + ' só uma vez', lut[0]['estado'] == 'morto'))
    confere(all(x for _, x in r), f'F12 o último serviço: {[c for c, x in r if not x] or "todos os casos certos"}')


def f13():
    E = mundo(); oid = abre(E, peca(3, nomes(3)[0]))
    for _ in range(40):
        if E['itens']['obras'][oid].get('apuro'): break
        p = E['gente']['eu']; p['cansaco'] = 0; p['carga']['comida'] = 20; oficio.continua(E, 'eu', oid)
    antes = json.dumps(E, sort_keys=True, default=str)
    a = [F.mesa(E), F.voce(E), F.so_mestre(E), F.retomar(E), F.c_ver(E, 'eu', []), G.junta('obra.mostra', E, 'eu', E['itens']['obras'][oid])]
    b = [F.mesa(E), F.voce(E), F.so_mestre(E), F.retomar(E), F.c_ver(E, 'eu', []), G.junta('obra.mostra', E, 'eu', E['itens']['obras'][oid])]
    igual = antes == json.dumps(E, sort_keys=True, default=str) and a == b
    tam = max([len(x.encode()) for x in a[0]] or [0]); txt = json.dumps(a, ensure_ascii=False)
    confere(igual and tam <= 250 and oid in txt and 'a_outra_mao' not in txt and 'forja_alta|' not in txt, f'F13 a tela não muda o mundo e repete igual: {igual}; a linha da MESA tem {tam} bytes (teto 250)')


def f14():
    erros = []; vazios = 0
    for s in range(1, 6):
        E = mundo('Mestre de build', s, marco=False); da(E, ['item', 'nasce', P.item('arma', 3, familia='espada', dono='eu', historia=['a', 'b', 'c'])])
        antes = json.dumps([E['gente'], E['itens']], sort_keys=True, default=str)
        try: EV.entra(E, frentes=())
        except SystemExit as x: erros.append(str(x))
        erros += estado.valida(E)[:2]; vazios += antes != json.dumps([E['gente'], E['itens']], sort_keys=True, default=str) and 0
        ef = F.efeitos_entrada(E)
        erros += [t for _, _, t, _ in ef if not t.startswith('(segredo do Mestre)')]
    confere(not erros, f'F14 a entrada em 5 sementes: {erros[:3] or "sem erro"}')


def f15():
    E = mundo()
    for i in range(60): da(E, F.poe(f'falha/o{i + 100}', dict(k='caco', quem='eu', lid='vila', d=1, cat=3, fim='perdeu')))
    E['relogio']['dia'] += 1; F.virada(E)
    t = time.time()
    for _ in range(20): F.virada(E)
    um = (time.time() - t) / 20
    for _ in range(400): E['relogio']['dia'] += 1; F.virada(E)
    confere(um <= .02 and F.ap_mole.caiu == 0 and not estado.valida(E), f'F15 a virada com 60 falhas vivas: {1000 * um:.1f} ms; 400 dias, ap_mole.caiu={F.ap_mole.caiu} {F.ap_mole.porque or ""}')


# ---------- F16 ----------
FORMAS16 = ('manda busca', 'cresce reforja', 'faz', 'forjar', 'escolhe', 'consertar', 'fazer', 'gravar')      # cada uma tem de acontecer: a que o sorteio não traz ganha a vez


def f16(n=700, perfil='Lendário de build', sem=None):
    """comandos de verdade (o `main` dos módulos, com gravação e relógio), sozinho e com gente na bancada, em dois lugares; o artesão muda de vila, morre e volta"""
    E = mundo(perfil, 3); R = random.Random(SEM + 16 if sem is None else sem)
    para_ = {'flechas': 'madeira', 'gole': 'erva', 'bainha': 'couro'}; serve = {k: [x for x, r in sorted(TM.MATERIAL.items()) if r['cat'] in (1, 2) and r['base'] == b][:4] for k, b in para_.items()}; serve['tambor'] = [x for x, r in sorted(TM.MATERIAL.items()) if r.get('tira') and r['cat'] <= 2 and r['base'] == 'couro'][:3]
    serve['tregua'] = [x for x, r in sorted(TM.MATERIAL.items()) if r['essencia'] in F.forja_outros.T.TREGUA_ESS and r['cat'] <= 2][:3]; serve['avesso'] = [x for x, r in sorted(TM.MATERIAL.items()) if r['base'] == 'couro' and r['cat'] <= 3 and TE.OPOSTA.get(TM.MATERIAL[nomes(3)[0]]['essencia']) == r['essencia']]; couros = sorted({x for L in serve.values() for x in L}); altas = [x for c in (3, 4, 5) for x in nomes(c)[:3]]
    comuns = ('metal:0', 'metal:1', 'metal:2', 'carvão', 'sal', 'lenha', 'madeira:0', 'madeira:1', 'madeira:2', 'couro:0', 'couro:1', 'couro:2', 'erva:0', 'erva:1', 'erva:2', 'remédio')
    for x in altas + couros: da(E, *materiais.ensina_ef(E, 'eu', x, trato=True))
    da(E, ['pessoa', 'eu', 'moedas', 'soma', 90000])
    for c in (3, 4): nucleo(E, c)
    for c in (3, 4, 5):      # peças maduras, para os rumos correrem de verdade no meio do resto
        i = _peca_nova(E, c, efeitos=[dict(chave='gume'), dict(chave='medo')], materia_de=nomes(c)[0]); da(E, F.poe(f'peca/{i}', dict(atos=99)))
    E['lugares']['longe'] = dict(copy.deepcopy(E['lugares']['vila']), nome='Longe', em='em Longe', estoque={})
    da(E, ['item', 'nasce', dict(P.item('armadura', 3, material='malha', dono='eu'), materia_de=nomes(3)[0], efeitos=[])])
    for q in ('ze', 'nina', 'bia'): x = _gente(E, q, 30000, papel='ferreiro'); x['maestria'] = {**x['maestria'], 'forja': 8 if q == 'ze' else 4, 'couro': 6, 'alquimia': 6}; x['memoria'] = []
    E['gente']['eu']['maestria'].update(couro=4, alquimia=4)
    if SEM % 2: E['gente']['eu']['maestria']['forja'] = 4      # metade das vezes ele não tem a mão das obras mais altas, e paga a quem a tem
    def folga(E):
        p = E['gente']['eu']
        if p['estado'] != 'vivo': return
        p.setdefault('carga', {}); p['carga'].update({k: 90 for k in comuns})
        for x in altas + couros: p['carga'][materiais.chave(x)] = 20
        _folga(E); p['carga']['comida'] = 200
    import alquimia, encanto, nucleos_mundo as NM
    R2 = random.Random(SEM + 161); calado = []; trocou = []; MAT = {materiais.chave(x) for x in TM.MATERIAL}; feit = next(x for x, r in sorted(T.FEITICOS.items()) if r['grau'] == 1 and x not in T.TRUQUES); E['gente']['eu']['feiticos'] = [feit]; E['gente']['eu']['maestria']['encanto'] = 6; [E['lugares'][x].update(botica=4, runas=4) for x in ('vila', 'longe')]; vez = [0]
    da(E, ['item', 'nasce', P.item('ferramenta', 3, forma='martelo', dono='eu')])
    def irmas():
        v = R2.choice; cat = v((3, 4)); nm = v(nomes(cat)[:3]); gastas = [k for k, x in E['itens']['itens'].items() if x.get('dono') == 'eu' and x.get('dur') and 0 < x['dur'][0] < x['dur'][1]] or ['i9999']; ferro = [k for k, x in E['itens']['itens'].items() if x.get('dono') == 'eu' and x.get('forma') == 'martelo'] or ['i9999']; k = v(gastas)
        vez[0] += 1      # uma de cada, em roda: nenhuma fica por sortear
        L = [(oficio, ['consertar', k]), (oficio, ['consertar', k, 'pago']), (oficio, ['consertar', k, f'pontos={R2.randint(1, 12)}']), (oficio, ['ver']), (oficio, ['forjar', 'ferramenta', 'martelo', T.CATS[cat], f'materia={nm}', 'trato=a', f'reforca={v(ferro)}']),
                  (alquimia, ['pede', 'cura', T.CATS[cat]]), (alquimia, ['fazer', 'cura', T.CATS[cat], f'nucleo={nm}'] + v(([], ['blocos=0']))), (encanto, ['gravar', v(lista('arma', 'armadura') or ['i9']), feit, f'nucleo={nm}'] + v(([], ['blocos=0'])))]
        nuc = (N0 := [k for k, x in E['itens']['itens'].items() if x.get('dono') == 'eu' and x['tipo'] == 'nucleo']) and v(N0) or 'i9999'; naobra = [o['nucleo'] for o in E['itens'].get('obras', {}).values() if o.get('nucleo')]; fresco = [k for k in N0 if not nucleos._reg(E, k).get('cala')]; nuc = v(fresco or [nuc]); nuc = v(naobra) if naobra and R2.random() < .6 else nuc; velha = [x for x in lista('arma') if E['itens']['itens'][x]['cat'] < 5 and E['itens']['itens'][x].get('familia') in ('espada', 'adaga', 'machado')]
        L += [(nucleos, v((['ver'], ['olha', nuc], ['oferece', nuc], ['vende', nuc, '1'], ['vende', nuc, '1'], ['da', nuc], ['devolve', nuc], ['abre', nuc]))), (oficio, ['forjar', 'arma', 'espada', T.CATS[min(5, max(3, (E['itens']['itens'].get(nuc) or {}).get('cat', cat)))], f'nucleo={nuc}'] + v(([], ['blocos=0'], ['assenta=frio'], ['assenta=no-fogo'], ['assenta=na-mao', 'com=eu'])))]
        if velha and (w := v(velha)): m_ = f"materia={v(nomes(min(5, E['itens']['itens'][w]['cat'] + 1))[:3])}"; L += [(oficio, ['forjar', 'arma', E['itens']['itens'][w]['familia'], T.CATS[E['itens']['itens'][w]['cat'] + v((1, 1, 2)) if E['itens']['itens'][w]['cat'] < 4 else 5], f'reforca={w}'] + v(([m_, 'trato=a'], [m_], [m_, 'trato=a', 'troca=materia'], [m_, 'troca=materia'], [m_, 'trato=a', f'nucleo={nuc}', 'assenta=frio'], [f'nucleo={nuc}'], [f'nucleo={nuc}', 'troca=nucleo'])))]
        L += [(F, ['banana'])]
        return L[vez[0] % len(L)]
    folga(E); estado.grava(E); cont = dict(cmd=0, ok=0, recusa=0, remates=0, dias=0); exc = []; textos = []; dinheiro = []; forma = {}; campo = []
    def lista(*tipo): return [i for i, x in E['itens']['itens'].items() if x.get('dono') == 'eu' and x['tipo'] in tipo]
    for i in range(n):
        E = estado.carrega(); obras = [k for k, o in E['itens'].get('obras', {}).items() if o['quem'] == 'eu']; armas = lista('arma') or ['i9999']; nucs = lista('nucleo') or ['i9999']; v = R.choice; q = v(('ze', 'nina', 'bia', 'bia', 'Ze', 'ninguém'))
        cat = v((3, 4, 5)); nm = v(nomes(cat)[:3]); mudo = [y for y in ('ze', 'nina', 'bia') if F.forja_outros.pedidos(E, por=y)]; q = v(mudo) if mudo and R.random() < .6 else q; madura = v([x for x in lista('arma', 'armadura', 'escudo') if F.madura(E, x)] or armas); oid = v(obras or ['o0']); k_ = v(('flechas', 'gole', 'bainha', 'bainha', 'avesso', 'tambor')); m = v(serve[k_] or couros) if R.random() < .9 else v(couros); peca_ = v(lista('arma', 'armadura') or ['i9999'])
        def refaz():
            it = E['itens']['itens'].get(madura) or {}; efs = [e['chave'] for e in it.get('efeitos') or []]; f = F.formas(E, it, sai) if efs and (sai := v(efs)) else {}
            return ['cresce', madura, 'reforja'] + ([v(efs), 'em', v(list(f))] + v(([], ['sim'], ['sim'], ['por', 'ze'], ['por', 'ze', 'sim'])) if f and R.random() < .8 else v(([], ['x', 'em', 'colher', 'sim'], ['por', q])))
        ofi = v([lambda: ['forjar', 'arma', v(('espada', 'adaga', 'machado')), T.CATS[cat], f'materia={nm}', v(('trato=a', 'trato=b', 'trato=meu', 'blocos=0'))] + ([f'nucleo={v(nucs)}', 'assenta=' + v(('frio', 'no-fogo', 'na-mao', 'torto')), 'com=eu'] if R.random() < .2 else []), lambda: ['larga', oid] if R.random() < .3 else ['ver'], lambda: ['escolhe', oid, v(('a', 'b', 'pressa', 'c'))], lambda: ['continua', oid, f'blocos={R.randint(1, 40)}'],
                 lambda: ['falha'] + v(([], ['o0001'], [v(armas)], ['o0002', 'alimenta'], ['x', 'limpa'])), lambda: ['jeito', nm, 'do Brejo'], lambda: ['consertar', v(armas)] + v(([], ['pago'])), lambda: ['pede', 'arma', 'espada', T.CATS[cat]] + v(([], [f'materia={nm}']))])
        alt = v([lambda: ['ver'], lambda: ['cresce', madura], lambda: ['cresce', madura, v(('aprende', 'herda', 'torto', 'ultimo')), v(('x', 'guardar', 'tomar', 'sim', 'nao'))], refaz, refaz, lambda: ['entrega', v(armas)], lambda: ['saga'] + v(([], ['abre', 'arma', 'espada'], ['porta', 'materia', nm], ['acende'], ['velho', 'conta'])),
                 lambda: ['manda', q, v(('busca', 'busca', 'desiste'))] + v(([], ['sim'])), lambda: ['manda', q, k_] + ([] if k_ not in ('bainha', 'avesso') else [v(armas) if k_ == 'bainha' else v(lista('armadura') or ['i9'])]) + [f'mat={m}'] + v(([], ['conta'], ['prazo=já', 'sim'], ['olho=fica', 'sim'], ['marca=sua', 'sim'], ['marca=duas', 'sim'])), lambda: ['faz', k_] + ([v(armas)] if k_ == 'bainha' else [v(lista('armadura') or ['i9'])] if k_ == 'avesso' else []) + [f'mat={m}'] + v(([], ['conta'])), lambda: ['faz', 'tregua', q, 'mat=' + v(serve['tregua'])] + v(([], ['sim'], ['sim'])),
                 lambda: ['da', v(('flechas', 'gole', 'tambor')), q], lambda: ['abre'] + v((['rio'], ['enterrar'], ['gole', 'de', 'vida'])), lambda: ['quebra']])
        perg = [k for k in obras if E['itens']['obras'][k].get('apuro')]; x = R.random()
        if perg and x < .7: script, args = oficio, ['escolhe', perg[0], v(('a', 'b', 'pressa'))]
        elif obras and textos and 'A OBRA ESPERA' in textos[-1] and R.random() < .5: script, args = oficio, ['larga', oid]      # o jeito da matéria que pede outra oficina: larga-se
        elif obras and x < .55: script, args = oficio, ['continua', oid]
        elif not obras and x < .25: script, args = oficio, ['forjar', 'arma', v(('espada', 'adaga', 'machado')), T.CATS[cat], f'materia={nm}', v(('trato=a', 'trato=b'))]
        elif x > .9: script, args = F, ['manda', q] + ([v(('busca', 'busca', 'desiste')), v(('', 'sim'))] if mudo and R.random() < .7 else [k_] + ([v(armas) if k_ == 'bainha' else v(lista('armadura') or ['i9'])] if k_ in ('bainha', 'avesso') else []) + [f'mat={m}', v(('prazo=já', 'olho=fica', 'marca=duas')), 'sim'])
        elif not obras and x < .32: script, args = F, refaz()
        else: script, args = (F, alt()) if x > .5 else (oficio, ofi())
        if R2.random() < .14: script, args = irmas()      # o conserto, o reforço, a leva e a gravação: o que também come matéria de nome
        cont['cmd'] += 1; m0 = oficio.prata_do_mundo(E); carga0 = dict(E['gente']['eu'].get('carga') or {}); era = {i: (x.get('materia_de'), x.get('nucleo_de')) for i, x in E['itens']['itens'].items() if x['tipo'] != 'nucleo'}
        try:
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf): script.main(args)
            t = buf.getvalue(); cont['ok'] += 1; textos.append(t); k = args[0] + (' ' + args[2] if args[0] in ('manda', 'cresce') and len(args) > 2 else ''); forma[k] = forma.get(k, 0) + 1
        except SystemExit as y:
            t = str(y); cont['recusa'] += 1; textos.append(t)
            if any(z in t for z in ('recusado, nada mudou', 'campo desconhecido', 'use [')): campo.append((args, t[:200]))
        except Exception as y:
            import traceback; exc.append(f'{args}: {y!r} @ {traceback.format_exc().splitlines()[-3].strip()}')
        E = estado.carrega(); trocou += [(args, j, era[a], (x.get('materia_de'), x.get('nucleo_de')), t[-300:]) for j, x in E['itens']['itens'].items() if j not in era and (a := F.pm(E, j).get('antes')) in era and any(p and p != q for p, q in zip(era[a], (x.get('materia_de'), x.get('nucleo_de')))) and 'Perdeu-se para sempre' not in t]; calado += [(args, b, t[-300:]) for b, q in carga0.items() if b in MAT and E['gente']['eu']['estado'] == 'vivo' and E['gente']['eu'].get('carga', {}).get(b, 0) < q and _curto(b, E) not in t.lower()]
        depois = {k for k in E['itens'].get('obras', {})}; cont['remates'] += args[0] in ('continua', 'escolhe') and any(k not in depois for k in obras)
        if oficio.prata_do_mundo(E) != m0: dinheiro.append((args, oficio.prata_do_mundo(E) - m0))
        if (z := estado.valida(E)): exc.append(f'{args}: {z[:2]}'); break
        # o mundo anda: o corpo descansa, a gente muda de vila, morre, volta; os prazos vencem
        if E['gente']['eu']['estado'] != 'vivo': cont['mortes'] = cont.get('mortes', 0) + 1; da(E, ['pessoa', 'eu', 'estado', 'poe', 'vivo'])      # morreu do que a obra cobra: a varredura segue
        folga(E); d0 = E['relogio']['dia']
        if i % 4 == 0: E['relogio']['dia'] += v((1, 1, 3, 9, 30, 95)); quieto(NM.virada, E); quieto(F.virada, E)
        for k, o in E['itens'].get('obras', {}).items():      # as semanas de bancada que a varredura não digita: a obra anda até perto do marco, ou o passa
            if not o.get('apuro') and args[0] == 'continua' and o['pede'] - o['blocos'] > 6: da(E, ['obra', k, 'blocos', 'soma', R.randint(1, min(60, o['pede'] - o['blocos'] - 3))])
        for k, x in E['itens']['itens'].items():
            if x.get('dono') == 'eu' and x.get('materia_de') and x.get('dur') and x['dur'][0] > 12 and R2.random() < .1: da(E, ['item', k, 'dur', 'soma', -R2.randint(1, 11)])      # a luta gasta
        if i % 9 == 0: E['gente'][v(('ze', 'nina', 'bia'))]['lugar'] = v(('vila', 'vila', 'longe'))
        if i % 5 == 0 and not any(o.get('nucleo') for o in E['itens'].get('obras', {}).values()) and all(nucleos._reg(E, x).get('cala') for x in lista('nucleo')): nucleo(E, v((3, 4, 5)), de='grifo'); quieto(NM.virada, E)      # um núcleo fresco: os saltos de dias calam os outros
        if i % 23 == 0 and not E['itens'].get('obras'): E['gente']['eu']['lugar'] = v(('vila', 'vila', 'longe'))
        if i % 41 == 40: z = v(('nina', 'bia')); da(E, ['pessoa', z, 'estado', 'poe', 'morto' if E['gente'][z]['estado'] == 'vivo' else 'vivo'])
        if i % 60 == 59: nucleo(E, v((3, 4, 5)), de='grifo'); laco_ = {x: dict(n=40, grau=3, forte=3) for x in lista('arma')}; da(E, ['pessoa', 'eu', 'marca.laco', 'poe', laco_])
        if i % 60 == 59: z = _peca_nova(E, v((3, 4, 5)), efeitos=[dict(chave=y) for y in R.sample(('gume', 'medo'), v((1, 2)))]); da(E, F.poe(f'peca/{z}', dict(atos=99, **v(({}, dict(trinca=dict(d=1)), dict(herdada='bia'))))))
        cont['dias'] += E['relogio']['dia'] - d0; estado.grava(E)
    def vez_de(k):      # a forma que o sorteio não trouxe ganha a vez dela, também por comando
        E = estado.carrega(); [da(E, ['obra', o, 'fecha']) for o in list(E['itens'].get('obras', {}))]; E['gente']['eu']['lugar'] = E['gente']['ze']['lugar'] = 'vila'; E['gente']['ze']['estado'] = 'vivo'; folga(E); nm = nomes(3)[0]
        w = _peca_nova(E, 3, efeitos=[dict(chave='gume')], materia_de=nm); da(E, F.poe(f'peca/{w}', dict(atos=99))); abre = (oficio, ['forjar', 'arma', 'espada', T.CATS[3], f'materia={nm}', 'trato=a', 'blocos=0'])
        if k == 'consertar': da(E, ['item', w, 'dur', 'soma', -3])
        estado.grava(E); L = {'gravar': [(encanto, ['gravar', w, feit, f'nucleo={nm}', 'blocos=0'])], 'consertar': [(oficio, ['consertar', w, 'pago'])], 'fazer': [(alquimia, ['fazer', 'cura', T.CATS[3], f'nucleo={nm}', 'blocos=0'])], 'forjar': [abre], 'escolhe': [abre, (oficio, ['escolhe', 'a'])],
                              'faz': [(F, ['faz', 'gole', f"mat={serve['gole'][0]}"])], 'cresce reforja': [(F, ['cresce', w, 'reforja', *F.ef_nome('gume').lower().split(), 'em', 'machado', 'sim'])], 'manda busca': [(F, ['manda', 'ze', 'gole', f"mat={serve['gole'][0]}", 'prazo=já', 'sim']), (F, ['manda', 'ze', 'busca'])]}[k]
        for m, a in L:
            if a == ['escolhe', 'a']: E = estado.carrega(); da(E, ['obra', max(E['itens']['obras']), 'apuro', 'poe', dict(k='trinca', n=1)]); estado.grava(E)
            if a[-1:] == ['busca']: E = estado.carrega(); E['relogio']['dia'] += 40; quieto(F.virada, E); estado.grava(E)
            ok, t, _ = _cmd(m, a); textos.append(t)
        return ok, t
    if n >= 700:
        for k in [k for k in FORMAS16 if not forma.get(k)]: ok, t = vez_de(k); forma[k] = int(ok); ok or print(f'     a vez de {k}: {t[:300]}')
    E = estado.carrega()
    for _ in range(500): E['relogio']['dia'] += 1; quieto(NM.virada, E); quieto(F.virada, E)
    estado.grava(E); w = estado.valida(estado.carrega())
    crus = [t for t in textos if 'Traceback' in t or 'forja_alta|' in t or 'a_outra_mao' in t]; presos = [(k, y['fim']) for k, y in F.forja_outros.pedidos(E) if y['fim'] in (None, 'morreu', 'sem_volta')]
    confere(not exc and not w and not crus and not campo and not F.ap_mole.caiu, f"F16 varredura ({perfil}, mão {E['gente']['eu']['maestria']['forja']}): {cont['cmd']} comandos ({cont['ok']} feitos, {cont['recusa']} recusados, {cont['remates']} obras fechadas), {cont['dias']} dias; exceções: {exc[:4]}; campos recusados: {campo[:3]}; valida: {w[:3]}; ap_mole.caiu {F.ap_mole.caiu} {F.ap_mole.porque or ''}")
    print(f"     feitos: {dict(sorted(forma.items()))}; de volta ao fogo: abertas {sum('vai ao fogo para sair' in t for t in textos)}, fechadas {sum(' sai do fogo: era ' in t for t in textos)}; mortes {cont.get('mortes', 0)}; de outra mão {sum('pela mão de' in t for t in textos)}")
    confere(cont['remates'] >= n // 70 and all(forma.get(k) for k in FORMAS16), f"F16c a varredura chega ao fim das coisas: {cont['remates']} obras fechadas")
    confere(not trocou, f'F16e nenhuma peça que voltou à bancada mudou calada de matéria ou de núcleo ({sum("o REFORÇO pega" in t for t in textos)} reforços que pegaram): {trocou[:2]}')
    confere(not calado, f'F16d toda matéria de nome que saiu da carga está no texto do comando que a gastou: {calado[:3]}')
    confere(not dinheiro and not presos, f'F16a a prata do mundo não muda, e 500 dias depois nenhuma encomenda ficou presa: {dinheiro[:3]} {presos}')
    import re
    verbos = set(re.findall(r'`(?:python3 )?(oficio|forja_alta|alquimia|encanto)\.py (\w+)', ' '.join(textos)))
    ruim = [(s, c) for s, c in verbos if c not in __import__('tabelas_palavras').PALAVRAS[s]]
    confere(not ruim, f'F16b todo verbo que a tela manda digitar existe: {sorted(verbos)} {ruim}')
    return textos


# ---------- F17: os consertos do juízo ----------
def _recusa(f, *a):
    try: return True, f(*a)
    except SystemExit as x: return False, str(x)


def _peca_nova(E, cat=3, dono='eu', **kw):
    da(E, ['item', 'nasce', dict(P.item('arma', cat, familia='espada', dono=dono), **kw)]); return f"i{E['itens']['seq']:04d}"


def _gente(E, pid, moedas=0, lugar='vila', **kw):
    p = copy.deepcopy(E['gente']['eu']); p.update(nome=pid.capitalize(), moedas=moedas, lugar=lugar, carga={}, **kw); p.pop('jogador', None); p.pop('marca', None); E['gente'][pid] = p; return p


def _luta(E, C, ordens=()):
    """uma luta do jogo, do cenário ao fim, pelos comandos de verdade: o texto todo"""
    n = len(os.listdir(_TMP.name)); arq = os.path.join(_TMP.name, f'c{n}.json'); json.dump(C, open(arq, 'w')); T_ = [ato.luta_nova(E, arq, os.path.join(_TMP.name, f'l{n}.json'))]
    for _ in range(80):
        L = [l for l in E['turno']['lutas'] if not l['fim']]
        if not L: break
        T_.append(ato.luta_roda(E, L[-1]['arq'], list(ordens)))
    return '\n'.join(T_)


def _folga(E):
    p = E['gente']['eu']; p['pv'] = estado.pv_max(p); p['feridas'] = []; p['carga']['comida'] = 20
    for k in ('fome', 'sono', 'cansaco'): p['corpo'][k] = 0


def _agora(E): return E['relogio']['dia'] * 6 + E['relogio']['bloco']


def f17():
    import tabelas_efeitos as TEF
    # os rumos: cada um tem um caso que DÁ CERTO; recusa do gravador é falha
    E = mundo(); feitos = []
    gume = dict(chave='gume')
    for rumo in ('aprende', 'reforja', 'herda', 'ultimo'):
        i = _peca_nova(E, 3, efeitos=[dict(gume)]); da(E, F.poe(f'peca/{i}', dict(atos=99, herdada='morto' if rumo == 'herda' else None)))
        if rumo == 'aprende':
            tela = F.c_cresce(E, 'eu', [i, 'aprende']); tres = F.aprende_tres(E, i, 1)
            ok, t = _recusa(F.c_cresce, E, 'eu', [i, 'aprende'] + F.ef_nome('gume').lower().split() + F.ef_nome(tres[0]).lower().split())
            ok = ok and [e['chave'] for e in E['itens']['itens'][i]['efeitos']] == [tres[0]] and F.ef_nome(tres[0]) in tela and not any('_' in F.ef_nome(k) for k in tres)
        elif rumo == 'reforja':
            da(E, ['pessoa', 'eu', 'carga.madeira:2', 'soma', 1]); ok, t = _recusa(F.c_cresce, E, 'eu', [i, rumo] + F.ef_nome('gume').lower().split() + ['em', 'machado', 'sim']); ok = ok and [o['item'] for o in E['itens']['obras'].values()] == [i]
            if ok: oid = next(iter(E['itens']['obras'])); da(E, ['obra', oid, 'blocos', 'poe', E['itens']['obras'][oid]['pede']]); oficio.continua(E, 'eu', oid); ok = not E['itens']['obras'] and any(x.get('familia') == 'machado' for x in E['itens']['itens'].values())
        else: ok, t = _recusa(F.c_cresce, E, 'eu', [i, rumo] + dict(herda=['tomar'], ultimo=['sim'])[rumo])
        feitos.append((rumo, ok, '' if ok else t))
    confere(all(x[1] for x in feitos), f'F17a cada rumo tem um caso que dá certo: {feitos}')
    # o torrão: um por dia; sem carvão, a conta volta a zero e ele cobra com número
    E = mundo(); da(E, ['pessoa', 'eu', 'carga.carvão', 'soma', 40], F.poe('falha/o1', dict(k='torrao', quem='eu', lid='vila', d=E['relogio']['dia'], cat=4, mat=None, comido=0)))
    n = sum(_recusa(F.c_falha, E, 'eu', ['o1', 'alimenta'])[0] for _ in range(30)); E['relogio']['dia'] += 1; F.virada(E); um = F.vivas(E)['o1']['comido']
    for _ in range(3): E['relogio']['dia'] += 1; F.virada(E)
    quatro = F.vivas(E)['o1']['comido']; E['gente']['eu']['carga']['carvão'] = 0; m0 = E['gente']['eu']['carga'].get('metal:1', 0)
    da(E, ['pessoa', 'eu', 'carga.metal:0', 'soma', 3]); m0 = E['gente']['eu']['carga']['metal:0']; E['turno']['conta'] = []; E['relogio']['dia'] += 1; F.virada(E)
    cobrado = [x for x in E['turno'].get('conta', []) if x['nome'] == 'O torrão']
    confere(n == 1 and um == 1 and quatro == 4 and F.vivas(E)['o1']['comido'] == 0 and E['gente']['eu']['carga']['metal:0'] == m0 - 1 and bool(cobrado), f'F17b torrão: 30 comidas no mesmo dia contam 1 ({n}, {um}); 3 dias comendo sozinho = {quatro}; sem carvão zera e cobra na tela')
    E['gente']['eu']['carga']['carvão'] = 60
    for _ in range(TF.TORRAO_DIAS + 1): E['relogio']['dia'] += 1; F.virada(E)
    confere('o1' not in F.vivas(E), 'F17b2 alimentado 30 dias seguidos, o torrão abre')
    # o dinheiro nos três fins: sai, perde, larga
    ruim = []
    for fim in ('sai', 'perde', 'larga', 'larga gasta'):
        E = mundo(); _gente(E, 'ze', 0); E['gente']['eu']['moedas'] = 1000 if fim != 'larga gasta' else 100
        o = dict(id='o2', quem='eu', lugar='vila', tipo='forjar', oficio='forja', cat=3, peca=peca(3), fregues=dict(quem='ze', sinal=300, prazo=14), apuros=[], enterrada=100)
        E['lugares']['vila']['estoque']['prata'] = 0; antes = (E['gente']['eu']['moedas'], E['gente']['ze']['moedas'])
        if fim == 'sai':
            i = _peca_nova(E, 3); F._fechou(E, 'eu', i, o); pr = F.pm(E, i)['prometida']
            ok0, t = _recusa(F.c_entrega, E, 'eu', [i]); da(E, ['pessoa', 'ze', 'moedas', 'soma', pr['resto']]); ok1, t = _recusa(F.c_entrega, E, 'eu', [i])
            ok = not ok0 and ok1 and E['gente']['eu']['moedas'] == antes[0] + 100 + pr['resto'] and pr['resto'] + 300 <= F._preco(E, o) + 300
        elif fim == 'perde': F._fechou(E, 'eu', None, o); ok = (E['gente']['eu']['moedas'], E['gente']['ze']['moedas']) == (antes[0] + 100 - 300, 300)
        else:
            F._largada_dinheiro(E, 'eu', o); deve = (F.oc(E).get('forja_alta/deve') or {}).get('eu|ze', 0)
            ok = E['gente']['ze']['moedas'] + deve == 300 and E['gente']['eu']['moedas'] + E['gente']['ze']['moedas'] == sum(antes) + 100
            if fim == 'larga gasta': da(E, ['pessoa', 'eu', 'moedas', 'soma', 500]); F._cobranca(E); ok = ok and E['gente']['ze']['moedas'] == 300 and not (F.oc(E).get('forja_alta/deve') or {})
        ok = ok and E['lugares']['vila']['estoque']['prata'] == 0      # a enterrada nunca passou pelo caixa da vila
        if not ok: ruim.append((fim, antes, E['gente']['eu']['moedas'], E['gente']['ze']['moedas']))
    confere(not ruim, f'F17c o sinal e a prata enterrada nos fins (sai, perde, larga, larga com o sinal gasto): {ruim}')
    # o que saiu pela janela volta à mão
    E = mundo(); E['lugares']['mato'] = dict(E['lugares']['vila'], nome='o mato', tipo='ermo', bichos=dict(lobisomem=1)); p = E['gente']['eu']; p['lugar'] = 'mato'
    for a in p['atributos']: p['atributos'][a] = 100
    da(E, ['item', 'i0001', 'uso', 'poe', None]); i = _peca_nova(E, 5); da(E, ['item', i, 'uso', 'poe', 'arma'], F.poe('falha/o3', dict(k='fugiu', quem='eu', lid='vila', d=E['relogio']['dia'], cat=4, ermo='mato', esp='lobisomem', nk='lobisomem', ncat=3, ate=E['relogio']['dia'] + 28)))
    nucs = lambda E: [x for x in E['itens']['itens'].values() if x['tipo'] == 'nucleo']; a = len(nucs(E)); vezes = []
    import luta; luta.D = luta.Dados(5)      # dado de prova: a força do herói não garante a vida dele
    for v in range(2):      # duas lutas DE VERDADE, pelos comandos do jogo (ato.luta_nova, ato.luta_roda): a primeira devolve o núcleo; a segunda, nada
        E['gente']['eu']['pv'] = estado.pv_max(E['gente']['eu']); t = _luta(E, dict(A=[dict(id='eu')], B=[dict(bicho='lobisomem')])); vezes.append((len(nucs(E)), 'saiu pela sua janela' in t, E['gente']['eu']['estado']))
    confere(a == 0 and vezes == [(1, True, 'vivo'), (1, False, 'vivo')] and nucs(E)[0].get('humor') == 'em fúria' and 'o3' not in F.vivas(E) and not estado.valida(E), f'F17d o bicho que fugiu, morto em luta de verdade no ermo dele, devolve o núcleo em fúria, uma vez: {vezes}')
    # quem morre: quem fez e quem pediu
    E = mundo(); _gente(E, 'ze'); import forja_outros as FO; F.ap_mole.caiu = 0; velho = FO.morreu; FO.morreu = lambda E, pid: ['a linha do morto']
    try: t = F._morte(E, 'ze')
    finally: FO.morreu = velho
    confere(F.ap_mole.caiu == 0 and t == ['a linha do morto'], f'F17e a morte de quem fez ou pediu: a linha chega ({t}), caiu={F.ap_mole.caiu}')
    # quatro mãos: na história vai quem perguntou, não o primeiro da lista
    E = mundo(); _gente(E, 'alineu'); _gente(E, 'zulmira'); i = _peca_nova(E, 3)
    F._fechou(E, 'eu', i, dict(id='o4', quem='eu', lugar='vila', tipo='forjar', oficio='forja', cat=3, peca=peca(3), apuros=[['quatro_maos', 'a']], com_quem=dict(quatro_maos='zulmira')))
    h = ' '.join(E['itens']['itens'][i].get('historia') or [])
    confere('Zulmira' in h and 'Alineu' not in h, f'F17f quatro mãos: a peça guarda o nome de quem perguntou ({h[-60:]})')
    # a herança: só o que veio do morto
    E = mundo(); _gente(E, 'filho'); a_ = _peca_nova(E, 3, dono='eu'); b = _peca_nova(E, 3, dono='filho'); da(E, F.poe(f'peca/{a_}', dict(atos=99)), F.poe(f'peca/{b}', dict(atos=99)))
    k = [x[2] for x in F._heranca_(E, 'eu', 'filho')]
    confere(k == [f'peca/{a_}.herdada'], f'F17g a herança só marca o que veio do morto: {k}')
    # a marca velha sempre acha alguém, avisa, e fecha
    E = mundo(); _gente(E, 'longe', lugar='outro'); E['lugares']['outro'] = dict(nome='Outro', tipo='vila'); i = _peca_nova(E, 3)
    da(E, F.poe('falha/o5', dict(k='marca_velha', quem='eu', lid='vila', d=E['relogio']['dia'], cat=3, iid=i, ate=E['relogio']['dia'] + 28)))
    E['relogio']['dia'] += 29; t1 = F.virada(E); quem = F.vivas(E).get('o5', {}).get('quem_conhece'); E['relogio']['dia'] += 29; t2 = F.virada(E)
    confere(quem == 'longe' and any('Longe' in x for x in t1) and 'o5' not in F.vivas(E) and t2 and any('(à mesa)' in x for x in E['turno']['notas']), f'F17h a marca velha: aparece alguém ({quem}), avisa e fecha: {t1} {t2}')
    # as marcas da nascença têm preço que o código lê
    E = mundo(); i = _peca_nova(E, 4); it = E['itens']['itens'][i]; import mercado; v0 = mercado.valor_em(E, 'vila', it)
    da(E, F.poe(f'peca/{i}.viram', dict(d=1))); v1 = mercado.valor_em(E, 'vila', it); da(E, F.poe(f'peca/{i}.viram', None), F.poe(f'peca/{i}.ninguem', dict(d=1))); v2 = mercado.valor_em(E, 'vila', it)
    confere(v1 < v0 < v2, f'F17i a rua viu nascer vale menos, ninguém viu vale mais: {v1:.0f} < {v0:.0f} < {v2:.0f}')


def f18():
    import mercado, bancada, cria, tabelas_bancada as B, itens
    # a: a tabela que a prova lê é a que o código cobra
    E = mundo(); i = _peca_nova(E, 4); it = E['itens']['itens'][i]; v0 = mercado.valor_em(E, 'vila', it); da(E, F.poe(f'peca/{i}.duas_maos', dict(d=1))); v1 = mercado.valor_em(E, 'vila', it); tela = ' '.join(F._mostra_peca(E, it, 'eu'))
    da(E, F.poe(f'peca/{i}.trinca', dict(d=1)), ['item', i, 'dur', 'soma', -int(it['dur'][1] * .6)]); m0 = E['itens']['itens'][i]['dur'][1]; F._depois(E, dict(L=[])); m1 = E['itens']['itens'][i]['dur'][1]
    _gente(E, 'ze', 5); oid = abre(E, peca(4, nomes(4)[0])); da(E, ['obra', oid, 'apuro', 'poe', dict(k='quatro_maos', n=1, quem='ze')]); o = E['itens']['obras'][oid]
    t = '\n'.join(F._mostra_obra(E, 'eu', o)); w = F._custa(E, 'eu', o, o['apuro'], 'a')[0]['paga']; E['gente']['eu']['moedas'] = w - 1; sem, _ = _recusa(F.c_escolhe, E, 'eu', [oid, 'a']); E['gente']['eu']['moedas'] = w; com, _ = _recusa(F.c_escolhe, E, 'eu', [oid, 'a'])
    confere(abs(v1 / v0 - 1 - TF.DUAS_MAOS) < 1e-6 and '10%' in tela and m0 - m1 == int(m0 * TF.TRINCA) and w > 0 and f'{w} de prata a Ze' in t and '10%' in t and not sem and com and (E['gente']['eu']['moedas'], E['gente']['ze']['moedas']) == (0, 5 + w),
            f'F18a quatro mãos custa de verdade: {w} de prata a quem ajuda e {-TF.DUAS_MAOS:.0%} do preço ({v0:.0f} -> {v1:.0f}), ditos antes; a trinca leva {m0 - m1} de {m0}')
    # b: a pressa só se oferece onde alguém a escolheria, e onde não se oferece o comando a recusa
    ruim = []
    for k, a in TF.APUROS.items():
        E = mundo(); _gente(E, 'ze', 900); nid = nucleo(E, 4); oid = abre(E, peca(4, nomes(4)[0])); da(E, ['obra', oid, 'nucleo', 'poe', nid], ['obra', oid, 'apuro', 'poe', dict(k=k, n=1, quem='ze')]); t = '\n'.join(F._mostra_obra(E, 'eu', E['itens']['obras'][oid]))
        ok, _ = _recusa(F.c_escolhe, E, 'eu', [oid, 'pressa']); tem = 'pressa' in F.saidas(k)
        if ok != tem or ('pressa' in t) != tem: ruim.append((k, ok, tem))
    confere(not ruim, f'F18b a pressa que a tela oferece é a que o comando aceita: {ruim}')
    # c: os blocos que a obra pede e o corpo não aguenta entram na obra; o rito e o telhado cobram os blocos que dizem
    ruim = []; cortou = 0
    for x in range(12):
        E = mundo('Mestre de build', x + 1); nid = nucleo(E, 4, de='lobisomem'); oid = abre(E, peca(4, nomes(4)[0])); da(E, ['obra', oid, 'nucleo', 'poe', nid], ['obra', oid, 'apuro', 'poe', dict(k='ele_pede', n=1)])
        p = E['gente']['eu']; p['corpo']['fome'] = x % 6; p['corpo']['sono'] = x % 5; o = E['itens']['obras'][oid]; n = F._custa(E, 'eu', o, o['apuro'], 'a')[0].get('parado') or 0; p0 = o['pede']; t0 = _agora(E); ok, t = _recusa(F.c_escolhe, E, 'eu', [oid, 'a'])
        cortou += ok and n > 0 and E['itens']['obras'][oid]['pede'] > p0
        if ok and (_agora(E) - t0) + (E['itens']['obras'][oid]['pede'] - p0) != n: ruim.append((x, n, _agora(E) - t0, E['itens']['obras'][oid]['pede'] - p0))
    for k, ato_, bem, q, pede in (('bigorna', 'limpa', 'sal', 2, 3), ('clarao', 'conserta', 'madeira:0', 6, 4)):
        for fome in (0, 4, 5):
            E = mundo(); da(E, F.poe('falha/o9', dict(k=k, quem='eu', lid='vila', d=1, cat=4, ess='maré', ate=999)), ['pessoa', 'eu', 'carga.' + bem, 'soma', 20]); p = E['gente']['eu']; p['carga']['comida'] = 0; p['corpo']['fome'] = fome; c0 = p['carga'][bem]; t0 = _agora(E); voltas = 0
            while 'o9' in F.vivas(E) and voltas < 8: F.c_falha(E, 'eu', ['o9', ato_]); voltas += 1
            if _agora(E) - t0 != pede or c0 - E['gente']['eu']['carga'].get(bem, 0) != q or 'o9' in F.vivas(E): ruim.append((k, fome, _agora(E) - t0, c0 - E['gente']['eu']['carga'].get(bem, 0)))
    confere(not ruim and cortou, f'F18c o tempo dito é o tempo cobrado (o que a obra pede, o rito, o telhado), também nas {cortou} vezes em que o corpo parou antes: {ruim}')
    # d: a volta ao fogo: a obra inteira nas três categorias
    r = []
    for cat, fam, forma in ((3, 'espada', 'machado'), (4, 'machado', 'montante'), (5, 'espada', 'alabarda')):
        E = mundo(); nm = next(x for x in nomes(cat) if materiais.nega(dict(tipo='arma', cat=cat, familia=fam), x) is None); _gente(E, 'ze')
        i = _peca_nova(E, cat, efeitos=[dict(chave='gume'), dict(chave='medo')], materia_de=nm, nome='Dente de Prova'); E['itens']['itens'][i]['familia'] = fam; da(E, F.poe(f'peca/{i}', dict(atos=99, apelido='a de Prova', bainha=dict(ess='sal', n=1, mat='x'))), ['pessoa', 'eu', 'marca.laco', 'poe', {i: dict(n=9, grau=2, forte=3)}])
        E['gente']['eu']['maestria']['forja'] = O.MAO_DA_OBRA[cat]; it = E['itens']['itens'][i]; da(E, ['item', i, 'dur', 'soma', -7]); gasta = [it['dur'][1] - 7, it['dur'][1]]
        bens = F.formas(E, it, 'gume')[forma][1]; n = O.blocos(cat) // 3 + O.blocos(cat) // 9 * sum(bens.values()); lista = F.c_cresce(E, 'eu', [i]); tela = F.c_cresce(E, 'eu', [i, 'reforja']); antes = json.dumps(E['itens'], sort_keys=True); torto, _ = _recusa(F.c_cresce, E, 'eu', [i, 'reforja', 'gume', 'em', 'colher'])
        conta_ = F.c_cresce(E, 'eu', [i, 'reforja', 'gume', 'em', forma]); seco, _ = _recusa(F.c_cresce, E, 'eu', [i, 'reforja', 'gume', 'em', forma, 'sim']) if bens else (False, 0); igual = antes == json.dumps(E['itens'], sort_keys=True)
        da(E, *[['pessoa', 'eu', 'carga.' + b, 'soma', q] for b, q in bens.items()]); F.c_cresce(E, 'eu', [i, 'reforja'] + F.ef_nome('gume').lower().split() + ['em', forma, 'sim']); oid = next(iter(E['itens']['obras'])); preso = bool(F.pode_vestir(E, 'eu', i)) and bool(G.primeiro('venda.recusa', E, 'eu', i, 'ze')) and not _recusa(F.c_cresce, E, 'eu', [i, 'aprende'])[0]
        feitos = 0; meio = True
        while oid in E['itens']['obras'] and feitos < 200: _folga(E); R = oficio.continua(E, 'eu', oid); feitos += R['feitos']; meio &= (oid in E['itens']['obras']) == (i in E['itens']['itens'])
        x = E['itens']['itens'].get(R['item']) or {}
        certo = dict(lista=' blocos de obra, conforme' in lista and 'desgaste fica' in lista, tela=f'{forma} ({n} blocos' in tela and 'desgaste fica' in tela, conta=f'{n} blocos' in conta_ and 'desgaste fica' in conta_ and 'Na praça' in conta_, gasto=x.get('dur') == gasta and 'nova na mão' not in R['texto'], recusas=not torto and not seco and igual, preso=preso, blocos=feitos == n, so_no_fim=meio, forma=x.get('familia') == forma, nome=x.get('nome') == 'Dente de Prova' and x.get('materia_de') == nm, efeito=[e['chave'] for e in x.get('efeitos') or []] == ['medo'],
                     laco=not bancada.laco(E['gente']['eu'], R['item']) and not bancada.laco(E['gente']['eu'], i), ficha=F.pm(E, R['item']).get('apelido') == 'a de Prova' and len(F.pm(E, R['item']).get('viradas') or []) == 1 and not F.pm(E, R['item']).get('bainha'), vale=not estado.valida(E))
        r += [(cat, k) for k, v in certo.items() if not v]
    confere(not r, f'F18d voltar ao fogo: outra forma, os blocos (um terço, e um nono por matéria a mais) ditos e gastos, um efeito e o laço a menos, e o resto fica: {r}')
    E = mundo(); i = _peca_nova(E, 3, efeitos=[dict(chave='gume')]); da(E, F.poe(f'peca/{i}', dict(atos=99))); era = json.dumps(E['itens']['itens'][i], sort_keys=True); da(E, ['pessoa', 'eu', 'carga.madeira:2', 'soma', 5]); F.c_cresce(E, 'eu', [i, 'reforja', 'gume', 'em', 'machado', 'sim'])
    oid = next(iter(E['itens']['obras'])); oficio.continua(E, 'eu', oid, 2); oficio.larga(E, 'eu', oid); fica = json.dumps(dict(E['itens']['itens'][i]), sort_keys=True) == era and not F.pm(E, i).get('viradas')
    n = 0; ruim = []
    for tipo, kw in [('arma', dict(familia=f)) for f in O.MATERIA_ARMA] + [('armadura', dict(material=m, cobre=c)) for m in O.MATERIA_ARMADURA for c in (['cabeça'], ['tronco', 'braços', 'pernas'])] + [('escudo', {})] + [('foco', dict(forma=f)) for f in ('varinha', 'cajado', 'símbolo', 'talismã')]:
        import tabelas_efeitos as TEF
        for cat in (3, 5):
            ks = [k for k in TEF.EFEITOS if not TEF.EFEITOS[k].get('contra') and k in itens.EFEITOS and TEF.cabe(k, tipo, cat, kw.get('familia'), material=kw.get('material')) is None][:3]
            x = itens.item(tipo, cat, dono='eu', **kw); x['efeitos'] = [dict(chave=k) for k in ks]; da(E, ['item', 'nasce', x]); i = f"i{E['itens']['seq']:04d}"; x = E['itens']['itens'][i]
            for sai in ks:
                for forma, (campos, bens) in F.formas(E, x, sai).items():
                    da(E, ['item', i, 'some']) if False else None; n += 1; E2 = dict(E, itens=copy.deepcopy(E['itens']), mundo=copy.deepcopy(E['mundo']), _novos=[]); o = dict(id='o1', quem='eu', lugar='vila', oficio='forja', item=i, op=dict(sai=sai, forma=forma)); E2['itens']['obras'] = {'o1': dict(o, tipo='outro', oo='reforja', cat=cat, pede=1, blocos=1, materia={})}
                    ok, t = _recusa(F._remata_reforja, E2, o)
                    if not ok or F._forma_diz(E2['itens']['itens'][t['item']]) != forma or estado.valida(E2): ruim.append((tipo, cat, forma, t if not ok else estado.valida(E2)[:1]))
    confere(fica and n > 60 and not ruim, f'F18e largar devolve a peça como era ({fica}); as {n} formas que a tela oferece saem todas do fogo: {ruim[:3]}')
    # f: a herança pelo comando do jogo: cria.herda, guardar, o luto, o laço que volta igual; tomar zera; sem vaga, recusa
    r = {}
    for como in ('guardar', 'tomar', 'cheio'):
        E = mundo(); _gente(E, 'filho'); E['gente']['eu']['herdeiro'] = 'filho'; i = _peca_nova(E, 3); laco = dict(n=22, grau=2, forte=2); da(E, F.poe(f'peca/{i}', dict(atos=99)), ['pessoa', 'eu', 'marca.laco', 'poe', {i: laco}])
        if como == 'cheio': a_, b_ = _peca_nova(E, 1, dono='filho'), _peca_nova(E, 1, dono='filho'); da(E, ['pessoa', 'filho', 'marca.laco', 'poe', {a_: dict(n=1, grau=0, forte=0), b_: dict(n=1, grau=0, forte=0)}])
        da(E, ['pessoa', 'eu', 'estado', 'poe', 'morto']); estado.mortes(E); quieto(cria.herda, E); lista = F.c_cresce(E, 'filho', [i])
        ok, t = _recusa(F.c_cresce, E, 'filho', [i, 'herda', 'guardar' if como == 'cheio' else como]); eu = E['gente']['filho']
        if como == 'cheio':
            r[como] = not ok and 'bancada.py larga' in t and bool(F.pm(E, i).get('herdada')); bancada.larga(E, 'filho', a_); ok, t = _recusa(F.c_cresce, E, 'filho', [i, 'herda', 'guardar']); r['cheio, com vaga'] = ok and bancada.laco(E['gente']['filho'], i) == laco; continue
        g = bancada.laco(eu, i)
        if como == 'tomar': r[como] = ok and g is None and F.pode_vestir(E, 'filho', i) is None; continue
        luto = F.pode_vestir(E, 'filho', i); E['relogio']['dia'] += 27; F.virada(E); ainda = F.pode_vestir(E, 'filho', i); E['relogio']['dia'] += 1; F.virada(E)
        r[como] = ok and 'herda' in lista and g == laco and bool(luto) and bool(ainda) and F.pode_vestir(E, 'filho', i) is None and bancada.laco(E['gente']['filho'], i) == laco and 'passa inteiro' in t and not estado.valida(E)
    E = mundo(); i = _peca_nova(E, 3, efeitos=[dict(chave='gume')]); da(E, F.poe(f'peca/{i}', dict(atos=99))); lista = F.c_cresce(E, 'eu', [i]); r['a lista'] = 'herda' not in lista and 'CHAVE' not in lista and '_' not in lista.replace('forja_alta', '')
    confere(all(r.values()), f'F18f a herança pelo cria.herda (o laço passa inteiro e está lá depois do luto): {r}')
    # g: a prata enterrada, de verdade, numa vila de caixa vazio: sai, larga, morre
    r = {}
    for fim in ('larga', 'fecha', 'morre'):
        E = mundo(); nid = nucleo(E, 4, de='dragão-da-serra'); oid = abre(E, peca(4, nomes(4)[0])); da(E, ['obra', oid, 'nucleo', 'poe', nid], ['obra', oid, 'apuro', 'poe', dict(k='ele_pede', n=1)]); E['gente']['eu']['moedas'] = 1000; E['lugares']['vila']['estoque']['prata'] = 0; tot = oficio.prata_do_mundo(E)
        F.c_escolhe(E, 'eu', [oid, 'a']); meio = (E['gente']['eu']['moedas'], E['lugares']['vila']['estoque'].get('prata', 0), oficio.prata_do_mundo(E) == tot == mercado.prata_do_mundo(E)); p0 = E['gente']['eu']['moedas']
        if fim == 'larga': oficio.larga(E, 'eu', oid)
        elif fim == 'fecha': o = E['itens']['obras'][oid]; da(E, ['obra', oid, 'apuros', 'poe', [['-', '-']] * 3], ['obra', oid, 'blocos', 'poe', o['pede']]); oficio.continua(E, 'eu', oid)
        else: da(E, ['pessoa', 'eu', 'estado', 'poe', 'morto'])
        r[fim] = meio[0] == 700 and meio[1] == 0 and meio[2] and oficio.prata_do_mundo(E) == tot and (E['gente']['eu']['moedas'] == p0 + 300 if fim != 'morre' else E['lugares']['vila']['estoque']['prata'] >= 1000 - 300 + 300)
    confere(all(r.values()), f'F18g a prata enterrada fica com a obra e volta inteira, mesmo com o caixa da vila vazio: {r}')
    # h: as palavras
    E = mundo(); t = G.primeiro('obra.recusa', E, 'eu', dict(tipo='forjar', oficio='forja', quem='eu', lugar='vila', cat=3, peca=peca(3), blocos=0, materia={})) or ''; v = ' '.join(oficio.ver(E, 'eu')); E0 = mundo(marco=False); v0 = ' '.join(oficio.ver(E0, 'eu')); da(E, ['pessoa', 'eu', 'marca.oo', 'poe', dict(gole={'sal:1': 2}, borra={'sal': 1})]); c = F.c_ver(E, 'eu', [])
    confere('obra Épica' in t and 'materia=NOME' in v and 'nucleo=ID' in v and 'a matéria Rara e um núcleo' not in v and 'a matéria Rara e um núcleo' in v0 and 'Goles guardados' in c and 'Borra no jarro' in c, f'F18h a tela diz as duas portas, concorda, e o `ver` mostra goles e borra: {t[:60]}')


def f19():
    """a volta ao fogo não cria riqueza, pede a mão (ou a paga), e diz antes o que não conserta; o menu só oferece o que o comando faz"""
    import mercado, unica_oficio, tabelas_mercado as C, tabelas_mundo as W
    ruim = []; n = 0; maior = 0; E = mundo()
    # a: toda forma, das categorias 3, 4 e 5, nova e gasta, com e sem matéria de nome: o preço não sobe; ida e volta não ganha; a conta do metal não passa do que entrou
    for cat in (3, 4, 5):
        for fam in O.MATERIA_ARMA:
            for nm in (None, next((x for x in nomes(cat) if materiais.nega(dict(tipo='arma', cat=cat, familia=fam), x) is None), None)):
                it = dict(P.item('arma', cat, familia=fam, dono='eu'), efeitos=[dict(chave='gume')], **({'materia_de': nm} if nm else {})); it['dur'] = [it['dur'][1] * 3 // 4, it['dur'][1]]; v0 = mercado.valor(it)
                for forma, (campos, bens) in F.formas(E, it, 'gume').items():
                    x = F._refeita(E, it, 'gume', campos, bens); n += 1; dif = W.peso_do_item(x) / W.peso_do_item(it); maior = max(maior, dif); bl = F._reforja_blocos(it, bens)
                    if mercado.valor(x) > v0 + 1e-9 or sum(F._leva(x, nm).values()) > sum(F._leva(it, nm).values()) and not bens or not O.blocos(cat) // 3 <= bl <= O.blocos(cat) or bens and bl == O.blocos(cat) // 3: ruim.append((cat, fam, forma, v0, mercado.valor(x), bens, bl))
                    y = dict(x, efeitos=[dict(chave='gume')])
                    for f2, (c2, b2) in F.formas(E, y, 'gume').items():
                        if mercado.valor(F._refeita(E, y, 'gume', c2, b2)) > v0 + 1e-9: ruim.append((cat, fam, forma, f2, 'a corrente ganha'))
                    lv = F._refeita(E, dict(it, obra_levou={'metal:2': 1}), 'gume', campos, bens)['obra_levou']
                    if sum(lv.values()) != 1 + sum(bens.values()): ruim.append((cat, fam, forma, lv))
    confere(not ruim and n > 200 and maior > 4, f'F19a {n} voltas ao fogo (até {maior:.0f} vezes o tamanho): nenhuma vale mais do que valia, nem em corrente; a diferença de tamanho se paga em matéria e em blocos: {ruim[:3]}')
    # b: o preço em toda porta de venda, com o id novo
    E = mundo(); i = _peca_nova(E, 3, efeitos=[dict(chave='gume')]); da(E, ['pessoa', 'eu', 'carga.metal:2', 'soma', 9], ['pessoa', 'eu', 'carga.madeira:2', 'soma', 9], ['item', i, 'dur', 'soma', -9], F.poe(f'peca/{i}', dict(atos=99, trinca=dict(d=1)))); E['itens']['itens'][i]['familia'] = 'adaga'; v0 = mercado.valor_em(E, 'vila', E['itens']['itens'][i])
    E['gente']['eu']['maestria']['forja'] = 2; r = {}; r['sem a mão'] = not _recusa(F.c_cresce, E, 'eu', [i, 'reforja', 'gume', 'em', 'montante', 'sim'])[0] and not E['itens']['obras']; t0 = F.c_cresce(E, 'eu', [i, 'reforja']); r['a tela diz a mão'] = T.MAESTRIAS[4] in t0 and 'ninguém' in t0
    q = _gente(E, 'ze'); q['maestria'] = dict(forja=2); r['guia sem mão não serve'] = not _recusa(F.c_cresce, E, 'eu', [i, 'reforja', 'gume', 'em', 'montante', 'por', 'ze', 'sim'])[0]; q['maestria'] = dict(forja=4); E['lugares']['longe'] = dict(E['lugares']['vila'], nome='Longe', estoque={}); q2 = _gente(E, 'nina'); q2['maestria'] = dict(forja=6); da(E, ['pessoa', 'eu', 'moedas', 'soma', 1000]); tot = oficio.prata_do_mundo(E)
    t1 = F.c_cresce(E, 'eu', [i, 'reforja', 'gume', 'em', 'montante', 'por', 'Ze']); r['a conta antes'] = not E['itens']['obras'] and 'a trinca no miolo também' in t1 and 'ao todo' in t1 and f"{E['itens']['itens'][i]['dur'][0]} de " in t1
    F.c_cresce(E, 'eu', [i, 'reforja', 'gume', 'em', 'montante', 'por', 'Ze', 'sim']); oid, o = next(iter(E['itens']['obras'].items())); paga = o['por_paga']; r['o total dito'] = f"{paga * o['pede']} ao todo" in t1
    _folga(E); R = oficio.continua(E, 'eu', oid, 2); r['paga por bloco'] = R['feitos'] == 2 and E['gente']['ze']['moedas'] == 2 * paga and oficio.prata_do_mundo(E) == tot
    E['gente']['ze']['lugar'] = 'longe'; ok, t = _recusa(oficio.continua, E, 'eu', oid); r['sem o guia, não anda, e diz a saída'] = not ok and 'reforja por PESSOA' in t and 'larga' in t and 'nina' in t
    F.c_cresce(E, 'eu', [i, 'reforja', 'por', 'nina']); E['gente']['eu']['moedas'] = paga2 = E['itens']['obras'][oid]['por_paga']; _folga(E); R = oficio.continua(E, 'eu', oid); r['a prata acaba, a obra espera'] = R['feitos'] == 1 and E['gente']['eu']['moedas'] == 0 and not _recusa(oficio.continua, E, 'eu', oid)[0]
    E['gente']['eu']['moedas'] = 5000; dur = list(E['itens']['itens'][i]['dur'])
    for _ in range(60):
        if oid not in E['itens']['obras']: break
        _folga(E); R = oficio.continua(E, 'eu', oid)
    x = E['itens']['itens'][R['item']]; r['a praça paga o que pagava'] = x['familia'] == 'montante' and mercado.valor_em(E, 'vila', x) <= v0 + 1e-9 and mercado.valor(x) <= v0 + 1e-9; r['o desgaste e a trinca ficam'] = x['dur'] == dur and bool(F.pm(E, R['item']).get('trinca')); r['vale'] = not estado.valida(E)
    import encomendas, unica_gente; ped = dict(tipo='arma', familia='montante', cat=x['cat']); velhas = encomendas.aberta, unica_gente._u; feito = E['itens']['itens'][R['item']].get('feito_por'); E['itens']['itens'][R['item']]['feito_por'] = 'eu'      # a encomenda paga pela tabela, e não pela peça
    encomendas.aberta = lambda *a: dict(pede=ped, de='nina', alvo=None, mod='nome', fase='aberta'); unica_gente._u = lambda p, k: dict(L=[dict(ped, lugar='vila', de='nina', prata=9)]) if k == 'obra' else velhas[1](p, k)
    try:
        t1 = encomendas.serve(E, 'eu', R['item']) or ''; ok, t2 = _recusa(unica_gente.entrega, E, 'eu', R['item']); r['nem a encomenda compra o tamanho novo'] = 'voltou ao fogo' in t1 and not ok and 'voltou ao fogo' in t2
        guarda = E['itens']['itens'][R['item']].pop('vale_peso'); r['a que não cresceu serve'] = encomendas.serve(E, 'eu', R['item']) is None; E['itens']['itens'][R['item']]['vale_peso'] = guarda
    finally: encomendas.aberta, unica_gente._u = velhas; E['itens']['itens'][R['item']]['feito_por'] = feito
    confere(all(r.values()), f'F19b a mão de outro, da conta ao fim: {[k for k, v in r.items() if not v]}')
    # c: o menu e o comando fazem a mesma conta; quem não pode mudar não aparece como quem espera
    ruim = []; vazias = 0
    for cat in (3, 4, 5):
        for efs in (['gume'], ['gume', 'medo'], []):
            for velho in (False, True):
                E = mundo(); i = _peca_nova(E, cat, efeitos=[dict(chave=k) for k in efs]); da(E, F.poe(f'peca/{i}', dict(atos=99))); era = F._fogo_velho; F._fogo_velho = (lambda E, it: True) if velho else era
                try:
                    menu = F.c_cresce(E, 'eu', [i]); mesa_ = ' '.join(F.mesa(E))
                    for k in ('aprende', 'reforja'):
                        if (f'  {k}:' in menu) != _recusa(F.c_cresce, E, 'eu', [i, k])[0]: ruim.append((cat, efs, velho, k))
                    podia = '  aprende:' in menu or '  reforja:' in menu; vazias += not podia
                    if podia != ('espera por você' in mesa_) or not podia and 'Aprender e voltar ao fogo:' not in menu: ruim.append((cat, efs, velho, 'a mesa', mesa_))
                finally: F._fogo_velho = era
    E = mundo(); i = _peca_nova(E, 3, efeitos=[dict(chave='gume')]); da(E, F.poe(f'peca/{i}', dict(atos=99))); tres = F.aprende_tres; F.aprende_tres = lambda *a: []      # sem outro efeito que caiba
    try: menu = F.c_cresce(E, 'eu', [i]); ruim += [('aprende sem o que trocar', menu)] if '  aprende:' in menu else []
    finally: F.aprende_tres = tres
    confere(not ruim and vazias >= 9, f'F19c o menu só oferece o rumo que o comando aceita ({vazias} peças sem rumo): {ruim[:3]}')
    # d: a matéria riscada, na obra da categoria errada: a recusa se diz, sem cair, e a categoria concorda com "matéria"
    import itens; ruim = []; n = 0
    for k, m in sorted(TM.MATERIAL.items()):
        for c in range(1, 6):
            if c == m['cat'] or m['cat'] >= len(itens.FEM): continue
            E = mundo(); da(E, *materiais.ensina_ef(E, 'eu', k, trato=True)); E['gente']['eu']['jogador'] = True; n += 1
            try: t = materiais._nao_pode(E, 'eu', dict(tipo='forjar', oficio='forja', lugar='vila', quem='eu', previa=True, blocos=0, pede=9, peca=dict(tipo='arma', familia='espada', cat=c, materia_de=k, trato='cego')))
            except Exception as x: t = repr(x)
            if f'matéria é {itens.FEM[m["cat"]]}:' not in str(t): ruim.append((k, c, t))
        if n > 60: break
    confere(not ruim and n > 30, f'F19d {n} matérias riscadas na obra da categoria errada: a recusa diz a categoria no feminino, e não cai: {ruim[:2]}')


def f20():
    """a obra aberta ANTES da etapa: fecha sempre; pergunta uma vez só, o último marco que passou, e depois os que faltam"""
    ruim = []; n = 0; perguntas = 0
    def anda(E, oid, max_=400):
        feitas = 0; o = E['itens']['obras'][oid]; parado = 0
        for _ in range(max_):
            o = E['itens']['obras'].get(oid)
            if not o: return feitas, None
            _folga(E); E['gente']['eu']['moedas'] = 5000
            if o.get('espera_ate', 0) > E['relogio']['dia']: E['relogio']['dia'] = o['espera_ate']
            if o.get('apuro'):
                feitas += 1
                for l in ('pressa', 'b', 'a'):
                    if _recusa(F.c_escolhe, E, 'eu', [oid, l])[0]: break
                else: return feitas, 'nenhuma saída serve'
                continue
            b0 = o['blocos']; ok, t = _recusa(oficio.continua, E, 'eu', oid)
            if not ok: return feitas, t
            o = E['itens']['obras'].get(oid); parado = 0 if not o or o['blocos'] > b0 or o.get('apuro') else parado + 1
            if parado > 3: return feitas, f"parou em {o['blocos']} de {o['pede']}"
        return feitas, 'não acaba'
    for cat in (3, 4, 5):
        pede = O.blocos_da_obra(cat, 'acaso', None); ms = [m for m in dict.fromkeys(math.ceil(f * pede) for f in TF.MARCOS[cat])]
        for b in sorted({0, 1, ms[0] - 1, ms[0], ms[0] + 1, ms[-1], ms[-1] + 1, (ms[-1] + pede) // 2, pede - 1}):
            for com_nucleo in (True, False):
                E = mundo('Lendário de build', marco=False); nid = nucleo(E, cat) if com_nucleo else None; pc = peca(cat); mat = oficio.materia_da_obra(E, 'eu', pc); da(E, *[['pessoa', 'eu', 'carga.' + k, 'soma', q] for k, q in mat.items()])
                ok, R = _recusa(lambda: oficio.forjar(E, 'eu', pc, blocos=0, nucleo=nid))
                if not ok:      # a obra alta de antes pedia o núcleo ao abrir: sem ele não há obra velha
                    if com_nucleo: ruim.append((cat, b, R))
                    continue
                oid = R['obra']; da(E, ['obra', oid, 'blocos', 'poe', b]); EV.entra(E, frentes=()); n += 1; passou = sum(m <= b for m in ms)
                quieto(oficio.continua, E, 'eu', oid, 1) if passou else None; o = E['itens']['obras'][oid]
                if passou and not (o.get('apuro') and len(o.get('apuros') or []) == passou - 1 and o['blocos'] == b): ruim.append((cat, b, 'não perguntou o último', o.get('apuros'), o.get('apuro')))
                feitas, erro = anda(E, oid); perguntas += feitas
                if erro or feitas != len(ms) - max(0, passou - 1) or estado.valida(E): ruim.append((cat, b, com_nucleo, erro, feitas, len(ms), estado.valida(E)[:1]))
    confere(not ruim and n >= 24, f'F20a {n} obras Épicas, Únicas e Lendárias abertas antes da etapa, em todo ponto: todas fecham ({perguntas} perguntas): {ruim[:3]}')
    # as irmãs: a obra baixa, o ajuste, a leva, a gravação e a pedra de antes; e a que andou por mão alheia (o que sonha soma blocos de fora)
    ruim = []; n = 0
    for cat in (0, 1, 2):
        E = mundo(marco=False); pc = peca(cat); mat = oficio.materia_da_obra(E, 'eu', pc); da(E, *[['pessoa', 'eu', 'carga.' + k, 'soma', q] for k, q in mat.items()]); oid = oficio.forjar(E, 'eu', pc, blocos=0)['obra']; EV.entra(E, frentes=()); r = anda(E, oid); n += 1
        if r != (0, None) or estado.valida(E): ruim.append((cat, r))
    for tipo, reg in (('ajustar', dict(item='i0001', para='eu')), ('leva', dict(leva=dict(bem='poção:0'))), ('gravar', {}), ('pedra', {}), ('outro', dict(oo='nada'))):
        for cat in (2, 3, 4, 5):
            E = mundo(); o = dict(dict(id='o0009', quem='eu', lugar='vila', tipo=tipo, oficio='forja', cat=cat, pede=O.blocos(cat), blocos=O.blocos(cat) - 1, materia={}, nucleo=None), **reg); E['itens'].setdefault('obras', {})['o0009'] = o; n += 1; F.chegou(E, 'eu', 'o0009')
            if o.get('apuro') or F.ate_marco(E, o, 1) != 1: ruim.append((tipo, cat))
    E = mundo(); oid = abre(E, peca(4, nomes(4)[0])); ms = F.marcos(E['itens']['obras'][oid]); da(E, ['obra', oid, 'blocos', 'soma', ms[-1] + 1]); r = anda(E, oid); n += 1
    if r != (1, None): ruim.append(('andou por outra mão', r))
    confere(not ruim, f'F20b as {n} irmãs (baixas, ajuste, leva, gravação, pedra, a que outra mão adiantou) não travam: {ruim[:3]}')


# ---------- F21: o conserto, o reforço que não pega, o que o bicho pede, a morte na bancada ----------
def _curto(b, E): return estado.nome_bem(b, E['gente']['eu']).partition(' (')[0].lower()      # sem o que se vê dela


def _saiu(E, antes): return {b: q - E['gente']['eu']['carga'].get(b, 0) for b, q in antes.items() if q > E['gente']['eu']['carga'].get(b, 0)}


def f21a():
    """o conserto: a oficina e a ficha dizem antes o que o comando cobra, e o comando diz depois tudo o que saiu da carga"""
    ruim = []; n = 0; gastou = 0; parou = 0
    for cat in (3, 4, 5):
        nm = nomes(cat)[0]; bem = materiais.chave(nm)
        for tem in (0, 5):
            for falta in (3, 12, .3, .6):
                for pago in (False, True):
                    for aqui in (False, True):      # `pontos=` que a tela sugere, para parar nos três quartos
                        E = mundo('Lendário de build'); E['gente']['eu']['maestria']['forja'] = 8; E['lugares']['vila']['oficina'] = 4; i = _peca_nova(E, cat, materia_de=nm); it = E['itens']['itens'][i]; m = it['dur'][1]; f = falta if isinstance(falta, int) else int(m * falta)
                        da(E, ['item', i, 'dur', 'soma', -f], ['pessoa', 'eu', 'moedas', 'soma', 10 ** 6], *[['pessoa', 'eu', 'carga.' + b, 'soma', 90] for b in ('metal:2', 'madeira:2')], *([['pessoa', 'eu', 'carga.' + bem, 'soma', tem]] if tem else []))
                        it = E['itens']['itens'][i]; nome = _curto(bem, E); lim = F.tres_quartos(it); d0 = m - f; antes = copy.deepcopy(E['gente']['eu']['carga']); prata = E['gente']['eu']['moedas']
                        linha = next((x for x in oficio.ver(E, 'eu') if x.startswith('- consertar') and i in x), ''); ficha = '\n'.join(F._mostra_peca(E, it, 'eu')); so = lim - d0
                        if aqui and so < 1: continue
                        ok, R = _recusa(oficio.consertar, E, 'eu', i, so if aqui else None, pago); n += 1; t = R['texto'] if ok else R; saiu = _saiu(E, antes); ate = E['itens']['itens'][i]['dur'][0]; caso = (cat, tem, f, pago, aqui); gastou += bem in saiu
                        if not linha or linha.split('): ', 1)[1] not in ficha: ruim.append((caso, 'a ficha não diz o que a oficina diz', linha, ficha))
                        if ok != (tem > 0 or d0 < lim): ruim.append((caso, 'recusa', t))
                        if not ok and nome not in linha: ruim.append((caso, 'a oficina oferece o que o comando recusa', linha))
                        if ok and any(_curto(b, E) not in t.lower() for b in saiu): ruim.append((caso, 'saiu calado', saiu, t))
                        if ok and any(_curto(b, E) not in linha.lower() for b in saiu): ruim.append((caso, 'não disse antes', saiu, linha))
                        if ok and saiu.get(bem, 0) != (ate > lim): ruim.append((caso, 'a unidade da matéria', saiu, ate, lim))
                        if ok and not aqui and pago and f"pago, {prata - E['gente']['eu']['moedas']} de prata" not in linha: ruim.append((caso, 'o preço', prata - E['gente']['eu']['moedas'], linha))
                        if ok and not pago and not aqui and not R['parou'] and f"você, {estado.tantos(R['feitos'], 'bloco')}" not in linha: ruim.append((caso, 'os blocos', R['feitos'], linha))
                        if tem and so > 0 and f'pontos={so}`' not in linha: ruim.append((caso, 'não diz como parar', linha))
                        if ok and not R['parou'] and ate != (lim if aqui or not tem else m): ruim.append((caso, 'até onde', ate, lim, m))
                        if estado.valida(E): ruim.append((caso, estado.valida(E)[:1]))
    # o conserto que o corpo parou depois dos três quartos continua sem outra unidade; gasta de novo, é outro conserto
    E = mundo('Lendário de build'); E['gente']['eu']['maestria']['forja'] = 8; nm = nomes(4)[0]; bem = materiais.chave(nm); i = _peca_nova(E, 4, materia_de=nm); it = E['itens']['itens'][i]; lim = F.tres_quartos(it)
    da(E, ['item', i, 'dur', 'soma', lim - 2 - it['dur'][1]], ['pessoa', 'eu', 'carga.' + bem, 'soma', 1], ['pessoa', 'eu', 'carga.metal:2', 'soma', 90])
    r = {}; carga = lambda: E['gente']['eu']['carga'].get(bem, 0); dur = lambda: E['itens']['itens'][i]['dur']
    _folga(E); oficio.consertar(E, 'eu', i, 4); r['passou e gastou'] = carga() == 0 and dur()[0] == lim + 2
    _folga(E); L_ = next(x for x in oficio.ver(E, 'eu') if i in x and x.startswith('- cons')); R = oficio.consertar(E, 'eu', i); r['continua sem outra'] = dur()[0] == dur()[1] and 'já entrou' in L_ and 'entrou nela' not in R['texto']
    da(E, ['item', i, 'dur', 'soma', -1]); _folga(E); ok, t = _recusa(oficio.consertar, E, 'eu', i); r['gasta de novo, pede outra'] = not ok and _curto(bem, E) in t
    confere(not ruim and all(r.values()) and gastou >= 12, f'F21a {n} consertos (mão e pago, com e sem a matéria, antes e depois dos três quartos): a tela diz antes, o comando diz depois, e o preço é o dito; {gastou} gastaram matéria de nome: {ruim[:2]} {[k for k, v in r.items() if not v]}')
    # a que cresceu no fogo: o conserto cobra pelo que a praça paga, e a conta da volta ao fogo o diz
    E = mundo('Lendário de build'); E['gente']['eu']['maestria']['forja'] = 8; E['lugares']['vila']['oficina'] = 4; da(E, ['item', 'nasce', dict(P.item('arma', 3, familia='adaga', dono='eu'), materia_de=nomes(3)[0], efeitos=[dict(chave='gume')])]); i = f"i{E['itens']['seq']:04d}"; da(E, F.poe(f'peca/{i}', dict(atos=99)), ['pessoa', 'eu', 'moedas', 'soma', 10 ** 6], *[['pessoa', 'eu', 'carga.' + b, 'soma', 90] for b in ('metal:2', 'madeira:2', materiais.chave(nomes(3)[0]))])
    it = E['itens']['itens'][i]; F_ = F.formas(E, it, 'gume'); W_ = __import__('tabelas_mundo'); maior = max(F_, key=lambda k: W_.peso_do_item(F._noutra(it, 'gume', F_[k][0]))); c0 = O.conserto_pago(3, 10, oficio.peso_preco(it)); tela = F.c_cresce(E, 'eu', [i, 'reforja'] + F.ef_nome('gume').lower().split() + ['em'] + maior.split())
    F.c_cresce(E, 'eu', [i, 'reforja'] + F.ef_nome('gume').lower().split() + ['em'] + maior.split() + ['sim']); oid = next(iter(E['itens']['obras'])); da(E, ['obra', oid, 'blocos', 'poe', E['itens']['obras'][oid]['pede']]); _folga(E); R = oficio.continua(E, 'eu', oid); j = R['item']; da(E, ['item', j, 'dur', 'soma', -10]); m0 = E['gente']['eu']['moedas']; oficio.consertar(E, 'eu', j, 10, True)
    confere(m0 - E['gente']['eu']['moedas'] == c0 and f'10 pontos custam {c0} de prata, como hoje' in tela, f"F21b a adaga que virou {maior} conserta-se pelo mesmo preço ({m0 - E['gente']['eu']['moedas']} de prata por 10 pontos; antes, {c0}), dito na conta")


def f21c():
    """o reforço que não pega: nenhuma falha que more na peça, em cada causa; e 400 dias com todos os atos"""
    ruim = []; n = 0; viu = set(); c0 = F.ap_mole.caiu
    def ok_(o, E, atos=True):
        for f in list(F.vivas(E)): viu.add(F.vivas(E)[f]['k']); ruim.append(('mora na peça que não há', F.vivas(E)[f])) if F.vivas(E)[f]['k'] in ('fria', 'tardia', 'marca_velha') and not F.vivas(E)[f].get('iid') else None
        for a in [[]] + [[o] + x for x in ([], ['dá'], ['raspa'], ['alimenta'], ['joga'], ['limpa'], ['conserta'], ['eu'], ['ze'], ['torto'])]: _recusa(F.c_falha, E, 'eu', a)
    for cat in (3, 4, 5):
        E = mundo('Lendário de build'); _gente(E, 'ze')
        velha = _peca_nova(E, cat - 1)
        for nm in [x for x, r in sorted(TM.MATERIAL.items()) if r['cat'] == cat][:40]:
            for parte in ('processo', 'acaso', 'materia'):
                for com in (None, 'lobisomem'):
                    n += 1; o = dict(id=f'o{9000 + n}', quem='eu', lugar='vila', tipo='forjar', oficio='forja', cat=cat, peca=dict(P.espada(cat), **({} if com else {'materia_de': nm})), nucleo='i9' if com else None, nuc_antes=dict(de=com, cat=cat) if com else None, reforca=velha, fim='abaixo', sai=cat - 1, dados=dict(partes=[dict(parte=q, dado=[1 if q == parte else 9]) for q in ('materia', 'processo', 'tecnica', 'acaso')]), apuros=[], materia={})
                    t = F._fechou(E, 'eu', None, o); ok_(o['id'], E)
                    if any('deixa uma coisa' in x for x in t): ruim.append((cat, nm, parte, t))
        for _ in range(8): E['relogio']['dia'] += 50; quieto(F.virada, E); ok_('o9001', E)
        ruim += estado.valida(E)[:1]
    # de verdade: o martelo que volta à bigorna na mão de quem não chega, até cair; e a obra nova da mesma mão, que faz peça e pode deixar a que mora nela
    caiu = pegou = 0
    for k in range(18):
        E = mundo('Treinado de build', k + 1); cat = 3 + k % 3; nm = nomes(cat)[k % 2]; da(E, ['item', 'nasce', P.item('ferramenta', cat - 1, forma='martelo', dono='eu')]); v = f"i{E['itens']['seq']:04d}"; pc = dict(oficio.molde('ferramenta', cat, oficio='martelo'), materia_de=nm)
        try: pc = prepara(E, pc); mat = oficio.materia_da_obra(E, 'eu', pc); da(E, *[['pessoa', 'eu', 'carga.' + b, 'soma', q + 9] for b, q in mat.items()]); oid = oficio.forjar(E, 'eu', pc, blocos=0, reforca=v)['obra']
        except SystemExit as x: continue
        ms = len(F.marcos(E['itens']['obras'][oid])); da(E, ['obra', oid, 'apuros', 'poe', [['-', '-']] * ms], ['obra', oid, 'blocos', 'poe', E['itens']['obras'][oid]['pede'] - 1]); _folga(E); ok, R = _recusa(oficio.continua, E, 'eu', oid)
        if not ok or E['itens']['obras'].get(oid): continue
        caiu += R['item'] is None; pegou += R['item'] is not None; ok_(oid, E)
        for _ in range(4): E['relogio']['dia'] += 100; quieto(F.virada, E); ok_(oid, E)
        ruim += [(oid, x) for x in estado.valida(E)[:1]]
    confere(not ruim and F.ap_mole.caiu == c0 and caiu >= 4, f'F21c {n} reforços que não pegam, em cada causa, com 400 dias e todos os atos: nenhuma falha mora em peça que não há; {caiu} caíram e {pegou} pegaram na bancada de verdade: {ruim[:2]}')


def f21d():
    """a peça que espera, dita igual em quatro telas; a matéria de nome da leva e da gravação; quem morre na bancada; os que batem à porta; o que o bicho pede"""
    ruim = []; n = 0
    for cat in (3, 4, 5):
        for caso in ('nova', 'madura', 'gasta', 'há pouco', 'no fogo', 'partida', 'sem rumo'):
            E = mundo('Lendário de build'); E['gente']['eu']['maestria']['forja'] = 8; hoje = E['relogio']['dia'] = 500; i = _peca_nova(E, cat, efeitos=[] if caso == 'sem rumo' else [dict(chave='gume')]); n += 1
            da(E, F.poe(f'peca/{i}', dict(atos=0 if caso == 'nova' else 99, viradas=[1] * TF.VIDAS[cat] if caso == 'gasta' else [hoje - 5] if caso == 'há pouco' else [], **({'partida': dict(d=1)} if caso == 'partida' else {}))))
            if caso == 'no fogo': da(E, ['obra', 'abre', dict(quem='eu', lugar='vila', tipo='outro', oo='reforja', nome='x', oficio='forja', cat=cat, blocos=0, pede=9, materia={}, nucleo=None, item=i, op=dict(sai='gume', forma='machado'))])
            nome = E['itens']['itens'][i]['nome']; espera = [f'{nome} espera por você' in ' '.join(F.mesa(E)), f'({i}) espera por você' in F.c_ver(E, 'eu', []), 'Ela espera por você' in '\n'.join(F._mostra_peca(E, E['itens']['itens'][i], 'eu')), f'{nome} espera por você' in F.c_cresce(E, 'eu', [i])]
            if len(set(espera)) != 1 or espera[0] != (caso == 'madura'): ruim.append((cat, caso, espera))
    confere(not ruim, f'F21d "espera por você": a MESA, a lista, a ficha e `cresce` dizem o mesmo em {n} casos: {ruim[:3]}')
    import alquimia, encanto
    ruim = []
    for cat in (3,):
        nm = next(x for x, r in sorted(TM.MATERIAL.items()) if r['cat'] == cat); bem = materiais.chave(nm)
        for tipo in ('leva', 'gravar'):
            for fim in ('larga', 'perde'):
                E = mundo('Lendário de build'); l = E['lugares']['vila']; l.update(botica=4, runas=4); p = E['gente']['eu']; p['maestria'].update(alquimia=6, encanto=8); i = _peca_nova(E, cat); da(E, ['pessoa', 'eu', 'carga.' + bem, 'soma', 2], *[['pessoa', 'eu', 'carga.' + b, 'soma', 9] for b in ('erva:2', 'sal', 'osso:2')]); f = next(x for x, r in sorted(T.FEITICOS.items()) if r['grau'] == 1 and x not in T.TRUQUES); E['gente']['eu']['feiticos'] = [f]
                p = E['gente']['eu']; nome = estado.nome_bem(bem, p); antes = copy.deepcopy(p['carga'])
                conta_ = alquimia.pede(E, 'eu', 'cura', T.CATS[cat]) if tipo == 'leva' else encanto.gravar(E, 'eu', i, f, so_conta=True)['texto']
                if 'nucleo=NOME' not in conta_: ruim.append((tipo, 'a conta não diz a segunda porta', conta_[:200]))
                ok, R = _recusa(alquimia.fazer, E, 'eu', 'cura', T.CATS[cat], 0, nm) if tipo == 'leva' else _recusa(encanto.gravar, E, 'eu', i, f, None, None, 0, nm)
                if not ok: ruim.append((tipo, R)); continue
                oid = R['obra']
                if nome not in R['texto'] or E['itens']['obras'][oid]['materia'].get(bem) != 1 or E['gente']['eu']['carga'].get(bem) != 1: ruim.append((tipo, 'abriu calado', R['texto'][:200]))
                if fim == 'larga': t = oficio.larga(E, 'eu', oid)['texto']; ok = nome in t and E['gente']['eu']['carga'] == antes
                else:
                    p = E['gente']['eu']; l = E['lugares']['vila']; p['maestria'].update(alquimia=0, encanto=0); l.update(botica=0, runas=0); p['atributos']['Afinidade'] = 1; da(E, ['obra', oid, 'blocos', 'poe', E['itens']['obras'][oid]['pede'] - 1]); _folga(E); R = oficio.continua(E, 'eu', oid); t = R['texto']; ok = nome in t or R['fim'] not in ('perdeu', 'maldita')
                if not ok or estado.valida(E): ruim.append((tipo, fim, t[:200], estado.valida(E)[:1]))
    confere(not ruim, f'F21e a leva e a gravação dizem a matéria de nome antes, ao abrir, ao perder, e a devolvem se nada andou: {ruim[:2]}')
    # a morte no meio dos blocos: o comando termina, grava, e diz
    ruim = []; n = 0
    for nome_, arma in (('continua', lambda E: ['continua', abre(E, peca(4, nomes(4)[0]))]), ('baixa', lambda E: ['continua', abre(E, peca(1))]), ('forjar', lambda E: (da(E, *[['pessoa', 'eu', 'carga.' + b, 'soma', 9] for b in ('metal:0', 'madeira:0')]), ['forjar', 'arma', 'espada', 'Comum'])[1]), ('consertar', lambda E: (da(E, ['item', 'i0001', 'dur', 'soma', -9], *[['pessoa', 'eu', 'carga.' + b, 'soma', 9] for b in ('metal:0', 'metal:1', 'metal:2', 'madeira:1')]), ['consertar', 'i0001'])[1]), ('consertar pago', lambda E: (da(E, ['item', 'i0001', 'dur', 'soma', -9]), ['consertar', 'i0001', 'pago'])[1])):
        E = mundo(); a = arma(E); E['gente']['eu']['pv'] = 0; estado.grava(E); n += 1; buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf): oficio.main(a)
        except SystemExit as x: ruim.append((nome_, str(x)[:200])); continue
        except Exception as x: ruim.append((nome_, repr(x))); continue
        E = estado.carrega()
        if E['gente']['eu']['estado'] != 'morto' or 'morre' not in buf.getvalue() or estado.valida(E): ruim.append((nome_, E['gente']['eu']['estado'], buf.getvalue()[:200], estado.valida(E)[:1]))
    confere(not ruim, f'F21f quem morre na bancada morre, e o comando diz e grava ({n} comandos): {ruim[:3]}')
    # quem bate à porta não bate toda semana
    E = mundo('Lendário de build')
    for q in ('ze', 'nina', 'bia'): _gente(E, q, 9000, papel='ferreiro')['memoria'] = []
    veio = []; obras = 60
    for x in range(obras):
        oid = abre(E, peca(3 + x % 3, nomes(3 + x % 3)[0])); ms = F.marcos(E['itens']['obras'][oid])
        for m in ms:
            da(E, ['obra', oid, 'blocos', 'poe', m]); F.chegou(E, 'eu', oid); o = E['itens']['obras'][oid]; a = o.get('apuro') or {}
            if a.get('quem'): veio.append((a['k'], a['quem'], E['relogio']['dia']))
            if a: da(E, ['obra', oid, 'apuro', 'poe', None], ['obra', oid, 'apuros', 'poe', list(o.get('apuros') or []) + [[a['k'], 'pressa']]])
        da(E, ['obra', oid, 'fecha']); E['relogio']['dia'] += 7
    perto = [(a, b) for x, a in enumerate(veio) for b in veio[x + 1:] if a[0] == b[0] and b[2] - a[2] < TF.MESMA_PORTA or a[1] == b[1] and b[2] - a[2] < TF.MESMO_ROSTO]
    confere(veio and not perto and not estado.valida(E), f'F21g em {obras} obras seguidas, uma por semana, {len(veio)} vezes alguém bateu à porta; a mesma pergunta em menos de {TF.MESMA_PORTA} dias, ou a mesma pessoa em menos de {TF.MESMO_ROSTO}: {perto[:2]}')
    # o que ele pede: uma palavra, sem a regra; e fica sabido (a ficha não diz só "?")
    ruim = []
    for esp in sorted(nucleos.NC):
        E = mundo(); nid = nucleo(E, 4, de=esp); oid = abre(E, peca(4, nomes(4)[0])); da(E, ['obra', oid, 'nucleo', 'poe', nid], ['obra', oid, 'blocos', 'poe', F.marcos(E['itens']['obras'][oid])[0]]); F.chegou(E, 'eu', oid); o = E['itens']['obras'][oid]; t = '\n'.join(F._mostra_obra(E, 'eu', o)); regra = nucleos.quer_diz(esp).partition(':')[2].strip(); q = nucleos.quer_de(esp)
        F.c_escolhe(E, 'eu', [oid, 'pressa']); i = _peca_nova(E, 4, nucleo_de=esp); ficha = '\n'.join(F._mostra_peca(E, E['itens']['itens'][i], 'eu')); livro = json.dumps(E['gente']['eu']['marca']['caderno'], ensure_ascii=False)
        if (o.get('apuro') or {}).get('k') != 'ele_pede' and 'Ele quer' not in t or f'Ele quer: {q}.' not in t or regra[:25] in t + ficha + livro + ' '.join(o.get('frases') or []) or f'pediu, na bancada: {q}' not in ficha or f'pediu: {q}' not in livro: ruim.append((esp, t[:200], ficha))
        if nucleos.humor_do(E, nid) != 'em fúria' or 'é dizer não' not in t: ruim.append((esp, 'a pressa não negou', nucleos.humor_do(E, nid)))
    confere(not ruim, f'F21h os {len(nucleos.NC)} bichos pedem uma palavra, sem a regra; o caderno e a ficha guardam o que se ouviu; seguir sem olhar é dizer não: {ruim[:2]}')


def f21():
    f21a(); f21c(); f21d()


# ---------- F22: o reforço de um degrau, a tardia, a peça em duas obras, o limite das falhas, o remendo solto, o núcleo no ferro, as frases ----------
def _martelo(E, cat):
    da(E, ['item', 'nasce', P.item('ferramenta', cat, forma='martelo', dono='eu')]); return f"i{E['itens']['seq']:04d}"


def _reforca(E, cat, v, nm=None, blocos=0):
    pc = dict(oficio.molde('ferramenta', cat, oficio='martelo'), materia_de=nm or nomes(cat)[0]); pc = prepara(E, pc)
    da(E, *[['pessoa', 'eu', 'carga.' + b, 'soma', q + 9] for b, q in oficio.materia_da_obra(E, 'eu', pc).items()]); return oficio.forjar(E, 'eu', pc, blocos=blocos, reforca=v)


def f22a():
    """o reforço, pelos comandos, categorias 3, 4 e 5, de um e de dois degraus, em todo marco: a chance dita é a de PEGAR; nenhuma saída que não pode pegar sem dizer a perda; a de um degrau nunca oferece tirar do fogo"""
    import re
    ruim = []; n = 0; viu = {1: 0, 2: 0}; fins = dict(pegou=0, nao=0); zero = 0
    for cat in (3, 4, 5):
        for degraus in (1, 2):
            for k in range(6):
                E = mundo(('Mestre de build', 'Lendário de build')[k % 2], k + 1); v = _martelo(E, cat - degraus); nome = E['itens']['itens'][v]['nome']; ok, R = _recusa(_reforca, E, cat, v, nomes(cat)[k % 3])
                if not ok: continue
                oid = R['obra']; n += 1; mat = E['itens']['obras'][oid]['materia']; perde = [f"{q} de {estado.nome_bem(b, E['gente']['eu'])}" for b, q in mat.items()]
                if 'só pega se a peça sair' not in R['texto'] or any(x not in R['texto'] for x in perde): ruim.append((cat, degraus, 'abre sem dizer o que se perde', R['texto'][-300:]))
                for _ in range(9):
                    o = E['itens']['obras'].get(oid)
                    if not o: break
                    _folga(E); E['gente']['eu']['moedas'] = 9000; falta = [m for m in F.marcos(o) if m > o['blocos']]
                    if o.get('apuro'):
                        L = F._mostra_obra(E, 'eu', o); t = '\n'.join(L); viu[degraus] += o['apuro']['k'] == 'ja_e_boa'
                        if o['apuro']['k'] == 'ja_e_boa' and degraus == 1: ruim.append((cat, 'oferece tirar do fogo'))
                        if 'Chance de sair' in t or not any('Se não,' in x and x.count(' de ') > 2 for x in L): ruim.append((cat, degraus, 'a chance não é a de pegar', t[:300]))
                        for l in F.saidas(o['apuro']['k']):
                            linha = next(x for x in L if x.startswith(f'  {l})')); q = F._previa(E, 'eu', o, l)[0]; zero += q == 0
                            if q < 1e-9 and 'não pega' not in linha: ruim.append((cat, degraus, l, 'chance zero calada', linha))
                            if f'{100 * q:.0f}%' not in linha: ruim.append((cat, degraus, l, 'a chance dita', linha))
                        ls = list(F.saidas(o['apuro']['k'])); l = ls[k % len(ls)] if o['apuro']['k'] != 'ja_e_boa' else 'a'; ok, t = _recusa(F.c_escolhe, E, 'eu', [oid, l])
                        if not ok: ok, t = _recusa(F.c_escolhe, E, 'eu', [oid, 'b'])
                    else:
                        if o.get('espera_ate', 0) > E['relogio']['dia']: E['relogio']['dia'] = o['espera_ate']
                        da(E, ['obra', oid, 'blocos', 'poe', (falta[0] if falta else o['pede']) - 1]); ok, R = _recusa(oficio.continua, E, 'eu', oid, 1); t = R['texto'] if ok else R
                    if not ok: ruim.append((cat, degraus, t[:200])); break
                fins['pegou' if v not in E['itens']['itens'] else 'nao'] += 1
                if v in E['itens']['itens'] and not (nome in t and all(x in t for x in [f"{q} de {oficio._mat(b)}" for b, q in mat.items()] if 'não pega' in t)): ruim.append((cat, degraus, 'não pegou, e não disse o que se gastou', t[-300:]))
                if estado.valida(E): ruim.append(estado.valida(E)[:1])
    # a obra que já estava parada nessa pergunta (aberta antes deste conserto): a opção diz que não pega
    for cat in (3, 4, 5):
        E = mundo('Lendário de build'); v = _martelo(E, cat - 1); oid = _reforca(E, cat, v)['obra']; da(E, ['obra', oid, 'apuro', 'poe', dict(k='ja_e_boa', n=1)]); L = F._mostra_obra(E, 'eu', E['itens']['obras'][oid]); a = next(x for x in L if x.startswith('  a)'))
        if 'reforço pegar: 0%' not in a or 'não pega' not in a: ruim.append((cat, 'a velha pergunta', a))
        E = mundo('Lendário de build'); v = _martelo(E, cat); ok, t = _recusa(_reforca, E, cat, v)      # a peça da categoria da obra: só de matéria de nome, nunca pegaria
        if ok or 'teto desta obra' not in t: ruim.append((cat, 'abriu o que nunca pega', str(t)[:200]))
    confere(not ruim and n >= 30 and viu[2] and fins['pegou'] and fins['nao'], f'F22a {n} reforços por comando (Épica, Única e Lendária, um e dois degraus): a chance é a de pegar, a perda está dita, e tirar do fogo só onde ainda pega ({viu[2]} vezes); {fins}: {ruim[:2]}')


def f22b():
    """a que ainda não é: o conserto quebra a espera, dito antes e depois, por toda porta. A mesma peça não vai a duas obras. O limite das falhas conta a marca velha"""
    ruim = []
    def tardia(cat=3, **kw):
        E = mundo('Lendário de build'); E['gente']['eu']['maestria']['forja'] = 8; E['lugares']['vila']['oficina'] = 4; i = _peca_nova(E, cat - 1, **kw); o = dict(id='o0900', quem='eu', lugar='vila', tipo='forjar', oficio='forja', cat=cat, peca={}, fim='abaixo'); F._deixa(E, 'eu', i, o, 'tardia', dict(F.TF.FALHAS)['tardia'], 'x', None); F.virada(E)
        da(E, ['item', i, 'dur', 'soma', -12], ['pessoa', 'eu', 'moedas', 'soma', 90000], *[['pessoa', 'eu', 'carga.' + b, 'soma', 90] for b in ('metal:0', 'metal:1', 'metal:2', 'madeira:2')]); return E, i
    for cat in (3, 4, 5):
        for pago in (False, True):
            E, i = tardia(cat); linha = next(x for x in oficio.ver(E, 'eu') if x.startswith('- consertar') and i in x); R = oficio.consertar(E, 'eu', i, 3, pago); n0 = len(E['itens']['itens'])
            if 'deixa de esperar' not in linha or 'deixou de esperar' not in R['texto'] or F.pm(E, i).get('tardia') or F.pm(E, i).get('falha'): ruim.append((cat, pago, linha, R['texto']))
            for _ in range(9): E['relogio']['dia'] += 50; quieto(F.virada, E)
            if i not in E['itens']['itens'] or len(E['itens']['itens']) != n0 or E['itens']['itens'][i]['cat'] != cat - 1: ruim.append((cat, pago, 'subiu depois de consertada'))
        E, i = tardia(cat)
        for _ in range(9): E['relogio']['dia'] += 50; quieto(F.virada, E)
        if i in E['itens']['itens'] or not any(x['cat'] == cat and x['tipo'] == 'arma' for x in E['itens']['itens'].values()): ruim.append((cat, 'a que ninguém tocou não subiu'))
        E, i = tardia(cat, efeitos=[dict(chave='gume')]); _, ef = F._refaz(E, i, lambda x: None); da(E, *ef); j = f"i{E['itens']['seq']:04d}"
        if F.pm(E, j).get('tardia') or F.pm(E, j).get('falha'): ruim.append((cat, 'a refeita ainda espera'))
    confere(not ruim, f'F22b a que ainda não é: consertada (à mão ou paga), deixa de esperar, com aviso antes e depois; intocada, sobe: {ruim[:2]}')
    ruim = []
    for cat in (3, 4):
        def forte():
            E = mundo('Lendário de build'); E['gente']['eu']['maestria']['forja'] = 8; i = _peca_nova(E, cat, efeitos=[dict(chave='gume')], materia_de=nomes(cat)[0], nome='Dente de Prova'); da(E, F.poe(f'peca/{i}', dict(atos=99)), ['pessoa', 'eu', 'marca.laco', 'poe', {i: dict(n=40, grau=3, forte=3)}], *[['pessoa', 'eu', 'carga.' + b, 'soma', 90] for b in ('metal:2', 'madeira:2', 'couro:2')])
            pc = prepara(E, dict(P.espada(cat + 1), materia_de=nomes(cat + 1)[0])); da(E, *[['pessoa', 'eu', 'carga.' + b, 'soma', q] for b, q in oficio.materia_da_obra(E, 'eu', pc).items()]); return E, i, dict(pc, troca='materia')
        volta = lambda E, i: _recusa(F.c_cresce, E, 'eu', [i, 'reforja'] + F.ef_nome('gume').lower().split() + ['em', 'machado', 'sim'])
        E, i, pc = forte(); a, _ = volta(E, i); b, t = _recusa(lambda: oficio.forjar(E, 'eu', pc, blocos=0, reforca=i)); antes = len(E['itens']['obras'])
        if not a or b or 'quebrada no fogo' not in t or antes != 1: ruim.append((cat, 'reforço da que está no fogo', a, b, t))
        E, i, pc = forte(); a, R = _recusa(lambda: oficio.forjar(E, 'eu', pc, blocos=0, reforca=i)); b, t = volta(E, i)
        if not a or b or 'num reforço' not in t: ruim.append((cat, 'volta ao fogo da que se reforça', a, R if not a else '', b, t))
        if a:      # a peça muda de mão no meio: a obra o diz antes de gastar bloco, pelo nome, e o fim também
            _gente(E, 'ze'); da(E, ['item', i, 'dono', 'poe', 'ze']); oid = R['obra']; ok, t = _recusa(oficio.continua, E, 'eu', oid); da(E, ['item', i, 'some'], ['obra', oid, 'apuros', 'poe', [['-', '-']] * 3], ['obra', oid, 'blocos', 'poe', E['itens']['obras'][oid]['pede']]); t2 = oficio.continua(E, 'eu', oid, 0)['texto']
            if ok or 'Dente de Prova' not in t or 'larga' not in t or i in t2 or 'Dente de Prova' not in t2 and 'se perde' not in t2: ruim.append((cat, 'mudou de mão', t, t2[-300:]))
    confere(not ruim, f'F22c a mesma peça não vai a duas obras, e a que muda de mão no meio se diz pelo nome: {ruim[:2]}')
    E = mundo(); E['mundo'].setdefault('oculto', {})['falha/b1'] = dict(k='bigorna', lid='vila', ate=9999, ess='fogo', quem='eu')
    confere(F._pesos({'x': 1.0}, E, None, {}) == {'x': 1.0}, 'F22c2 com uma bigorna que lembra no mundo, o ferreiro que forja sem obra registrada não quebra o dia')
    ruim = []
    for ordem in (['caco', 'caco', 'caco', 'marca_velha'], ['marca_velha', 'caco', 'bigorna', 'torrao'], ['marca_velha'] * 5, ['fria', 'tardia', 'caco', 'marca_velha', 'clarao', 'caco']):
        E = mundo(); iids = []
        for x, k in enumerate(ordem):
            d = dict(TF.FALHAS)[k]; i = _peca_nova(E, 3) if d.get('mora') else None; iids.append(i); E['relogio']['dia'] += 1; t = F._deixa(E, 'eu', i, dict(id=f'o{800 + x}', quem='eu', lugar='vila', tipo='forjar', oficio='forja', cat=4, peca={}, fim=d['fim']), k, d, 'maré', None)[0]
            V = F.vivas(E, 'eu'); soltas = sum(1 for y in ordem[:x + 1] if y not in ('fria', 'tardia'))
            if len(V) != min(TF.FALHAS_VIVAS, soltas) or ('se perdeu, por ser a mais velha' in t) != (soltas > TF.FALHAS_VIVAS and k not in ('fria', 'tardia')): ruim.append((ordem, x, sorted(V), t))
            if [y for y, k2 in zip(iids, ordem) if k2 == 'marca_velha' and y and bool(F.pm(E, y).get('falha')) != any(z.get('iid') == y for z in V.values())]: ruim.append((ordem, x, 'a ficha promete quem não vem'))
        ruim += estado.valida(E)[:1]
    confere(not ruim, f'F22d três falhas vivas por pessoa, contada a marca velha; a que sai, sai também da peça, e se diz: {ruim[:2]}')


def f22e():
    """todo remendo que não é o `consertar` para nos três quartos na peça de matéria de nome, e o diz; na outra peça, vai até o fim"""
    import magia_mundo, unica_gente, unica_oficio, tabelas_unicas as U
    ruim = []; n = 0
    for cat in (1, 2, 3, 4, 5):
        for nm in (next((x for x in nomes(cat) if materiais.nega(dict(tipo='arma', cat=cat, familia='espada'), x) is None), None), None):
            for falta in (.6, .3, .2):
                E = mundo('Lendário de build'); i = _peca_nova(E, cat, **({'materia_de': nm} if nm else {})); it = E['itens']['itens'][i]; m = it['dur'][1]; da(E, ['item', i, 'dur', 'soma', -int(m * falta)], *[['pessoa', 'eu', 'carga.' + b, 'soma', 90] for b in ('metal:0', 'metal:1', 'metal:2')]); it = E['itens']['itens'][i]; d0 = it['dur'][0]; lim = F.tres_quartos(it) if nm else m; q = oficio.falta_solta(E, it); n += 1
                if q != max(0, lim - d0): ruim.append((cat, nm, falta, 'a conta', q))
                nao = oficio.recusa_solta(E, 'eu', it, 5)
                if bool(nao) != (d0 >= lim) or nao and _curto(materiais.chave(nm), E) not in nao: ruim.append((cat, nm, falta, 'a recusa', nao))
                dado, ef, b = unica_oficio._conserto_de(E, 'eu', it, 999, dict(E['gente']['eu']['carga']))
                if d0 + dado != min(m, max(lim, d0)): ruim.append((cat, nm, falta, 'a bancada das únicas', dado))
                p = E['gente']['eu']; p.setdefault('marca', {})['unicas_v'] = None; p['marca'].pop('unicas_v'); velha = unica_gente._u; unica_gente._u = lambda p_, k: dict(L=[i], cada=1, q=999) if k == 'nomes' else velha(p_, k)
                try: unica_gente._v_nomes(E, 'eu', p)
                finally: unica_gente._u = velha
                if E['itens']['itens'][i]['dur'][0] != min(m, max(lim, d0)): ruim.append((cat, nm, falta, 'o fio que volta', E['itens']['itens'][i]['dur'], lim))
                ruim += estado.valida(E)[:1]
    # o feitiço, pelo comando (só pega na Comum: a que era para ser Incomum e saiu um degrau abaixo): soma até ali, diz por que parou, e depois recusa sem gastar
    E = mundo('Lendário de build'); nm = nomes(1)[0]; i = _peca_nova(E, 0, materia_de=nm); it = E['itens']['itens'][i]; lim = F.tres_quartos(it); da(E, ['item', i, 'dur', 'soma', lim - 1 - it['dur'][1]]); p = E['gente']['eu']; p['feiticos'] = list(p.get('feiticos') or []) + ['remendar']; p['mana'] = 90
    ok, t = _recusa(magia_mundo.truque, E, 'eu', 'remendar', i)
    r1 = (E['itens']['itens'][i]['dur'][0], _curto(materiais.chave(nm), E) in str(t)); E['relogio']['dia'] += 1; m0 = E['gente']['eu']['mana']; ok2, t2 = _recusa(magia_mundo.truque, E, 'eu', 'remendar', i)
    if not ok or r1 != (lim, True) or ok2 or E['gente']['eu']['mana'] != m0 or 'consertar' not in t2: ruim.append(('o feitiço', ok, t, r1, lim, ok2, t2))
    confere(not ruim, f'F22e {n} peças, de matéria de nome e comuns: o feitiço, as únicas e o fio que volta param nos três quartos na de nome, e o dizem: {ruim[:2]}')


def f22f():
    """o núcleo no ferro: a Lendária de 243 e a de 487 blocos, dia a dia, até o remate, dos três jeitos de assentar; a presa no save volta a andar; largada, os dias seguem de onde estavam; não se vende nem se dá o que está na obra"""
    import nucleos_mundo as NM
    ruim = []; dias_ = {}
    def novo(assenta=None, velho=0, **kw):
        E = mundo('Lendário de build'); p = E['gente']['eu']; p['maestria']['forja'] = 8; p['moedas'] = 99999; nid = nucleo(E, 5, de='grifo'); quieto(NM.virada, E)
        for _ in range(velho): E['relogio']['dia'] += 1; quieto(NM.virada, E)
        E['gente']['eu'].setdefault('carga', {})
        pc = dict(prepara(E, peca(5, nomes(5)[0])) if assenta else peca(5), nucleo=nid, **({'assenta': assenta} if assenta else {}), **({'com_nucleo': 'eu'} if assenta == 'na-mao' else {})); da(E, *[['pessoa', 'eu', 'carga.' + k, 'soma', q] for k, q in oficio.materia_da_obra(E, 'eu', pc).items()]); return E, nid, pc, lambda b: oficio.forjar(E, 'eu', pc, blocos=b, nucleo=nid, **kw)
    for assenta, velho, kw, pede in ((None, 85, {}, 243), ('frio', 20, {}, 243), ('na-mao', 50, {}, 243), (None, 20, dict(quarto='paciencia', capricho='materia'), 487)):
        E, nid, pc, abre_ = novo(assenta, velho, **kw); R = abre_(2); oid = R['obra']; o = E['itens']['obras'][oid]; dias = 0; antes = (nucleos._reg(E, nid).get('cala'), nucleos._reg(E, nid).get('noticia'), 'eu')      # a notícia dos 30 dias pode ter corrido na mochila, antes da obra
        if o['pede'] not in (pede, pede - 1): ruim.append((assenta, 'os blocos', o['pede']))
        if f"faltavam {90 - velho} dias" not in R['texto']: ruim.append((assenta, 'forjar não diz o prazo', R['texto'][:300]))
        while oid in E['itens']['obras'] and dias < 900:
            _folga(E); E['relogio'].update(dia=E['relogio']['dia'] + 1, bloco=0); quieto(NM.virada, E); quieto(F.virada, E); dias += 1; o = E['itens']['obras'][oid]
            if oid in E['itens']['obras'] and nid in E['itens']['itens'] and (N_ := (nucleos._reg(E, nid).get('cala'), nucleos._reg(E, nid).get('noticia'), E['itens']['itens'][nid]['dono'])) != antes: ruim.append((assenta, pede, dias, 'envelheceu no ferro', N_)); break
            if o.get('espera_ate', 0) > E['relogio']['dia']: continue
            ok, t = _recusa(F.c_escolhe, E, 'eu', [oid, 'b']) if o.get('apuro') else _recusa(oficio.continua, E, 'eu', oid, 1)
            if not ok: ruim.append((assenta, pede, dias, t)); break
        dias_[(assenta or 'no-fogo', pede)] = dias
        if oid in E['itens']['obras'] or dias < pede - 20 or estado.valida(E): ruim.append((assenta, pede, dias, 'não chegou ao remate', estado.valida(E)[:1]))
    # a que ficou presa no save, com o núcleo já calado dentro dela
    E, nid, pc, abre_ = novo(); oid = abre_(2)['obra']; da(E, F.poe(f'nucleo/{nid}.cala', True), F.poe(f'nucleo/{nid}.dia', E['relogio']['dia'] - 174), ['obra', oid, 'blocos', 'poe', 174], ['obra', oid, 'apuros', 'poe', [['-', '-']] * 3]); _folga(E); ok, t = _recusa(oficio.continua, E, 'eu', oid, 1); E['relogio']['dia'] += 1; quieto(NM.virada, E)
    if not ok or nucleos._reg(E, nid).get('cala') or nucleos.cat_de(E, nid) != 5: ruim.append(('a presa no save', t))
    # sem bloco nenhum ainda está na mochila (os dias correm); largada, a conta segue de onde parou
    E, nid, pc, abre_ = novo(velho=10); R = abre_(0); oid = R['obra']
    if 'daqui a 80 dias' not in R['texto']: ruim.append(('aberta sem bloco', R['texto'][:400]))
    linha = oficio.pede(E, 'eu', dict(pc)); ruim += [('pede não diz o prazo', linha[-300:])] if 'daqui a 80 dias' not in linha else []
    for _ in range(10): E['relogio']['dia'] += 1; quieto(NM.virada, E)
    d1 = nucleos.dias_mochila(E, nid); _folga(E); oficio.continua(E, 'eu', oid, 1)
    for _ in range(200): E['relogio']['dia'] += 1; quieto(NM.virada, E)
    d2 = nucleos.dias_mochila(E, nid); vende = {}
    for nome_, f in (('oferece', lambda: NM.oferece(E, 'eu', nid)), ('vende', lambda: NM.vende(E, 'eu', nid, '1')), ('abre', lambda: NM.abre(E, 'eu', nid)), ('dar', lambda: NM.dar(E, 'eu', nid)), ('devolve', lambda: NM.devolve(E, 'eu', nid))): ok, t = _recusa(f); vende[nome_] = not ok and oid in t and 'larga' in t
    vende['loja e presente'] = oid in str(G.primeiro('venda.recusa', E, 'eu', nid, 'ze')); oficio.larga(E, 'eu', oid); E['relogio']['dia'] += 1; quieto(NM.virada, E); d3 = nucleos.dias_mochila(E, nid)
    for _ in range(90): E['relogio']['dia'] += 1; quieto(NM.virada, E)
    if not d1 == d2 == 20 or not 20 <= d3 <= 21 or not (nucleos._reg(E, nid).get('cala') or E['itens']['itens'][nid]['dono'] != 'eu') or not all(vende.values()): ruim.append(('a conta dos dias', d1, d2, d3, vende))
    confere(not ruim, f'F22f o núcleo no ferro não envelhece: dias até o remate {dias_}; largada a obra, a conta segue de {d2}; o que está na obra não se vende, não se abre, não se dá: {ruim[:2]}')


def f22g():
    """as frases: a parada com ponto, um bloco passa, o que saiu e o que entrou com número, o comando que não existe"""
    ruim = []; n = 0
    E = mundo('Lendário de build'); E['gente']['eu']['maestria']['forja'] = 8; nm = nomes(4)[0]; i = _peca_nova(E, 4, materia_de=nm); it = E['itens']['itens'][i]; lim = F.tres_quartos(it); da(E, ['item', i, 'dur', 'soma', lim - 2 - it['dur'][1]], ['pessoa', 'eu', 'carga.' + materiais.chave(nm), 'soma', 1], ['pessoa', 'eu', 'carga.metal:2', 'soma', 90]); _folga(E); E['gente']['eu']['corpo']['sono'] = 3; t = oficio.consertar(E, 'eu', i)['texto']
    if 'PAROU' not in t or 'Passou dos três quartos' not in t or not t.split(' Passou dos')[0].endswith('.'): ruim.append(('parou', t))
    for k in TF.APUROS:
        for l in 'ab':
            E = mundo(); _gente(E, 'ze', 9000); nid = nucleo(E, 4, de='grifo') if k == 'ele_pede' else None; oid = abre(E, peca(4, nomes(4)[0])); p = E['gente']['eu']; _folga(E); p['moedas'] = 5000; da(E, *[['pessoa', 'eu', 'carga.' + b, 'soma', 60] for b in ('carvão', 'comida', 'lenha', 'remédio')], ['obra', oid, 'nucleo', 'poe', nid], ['obra', oid, 'blocos', 'poe', 30], ['obra', oid, 'apuro', 'poe', dict(k=k, n=1, quem='ze')]); a0 = copy.deepcopy(E['gente']['eu']); o0 = E['itens']['obras'][oid]; c = F._custa(E, 'eu', o0, o0['apuro'], l)[0]; ok, t = _recusa(F.c_escolhe, E, 'eu', [oid, l]); n += ok
            if not ok: ruim.append((k, l, t[:200])); continue
            for b, q in c['bens'].items():
                if f"{q} de {estado.nome_bem(b, a0)} (de {a0['carga'][b]})" not in t: ruim.append((k, l, b, t[:300]))
            falta = [q for q in ('prata', 'paga', 'pv', 'blocos') if c.get(q) and str(c[q]) not in t.split('\n')[1]]
            if falta or TF.APUROS[k][l][2].get('sinal') and ('Entrou:' not in t or f"Na bolsa: {E['gente']['eu']['moedas']}" not in t): ruim.append((k, l, falta, t[:300]))
            if TF.APUROS[k][l][2].get('humor') and f"{E['itens']['itens'][nid]['nome']} fica {TF.APUROS[k][l][2]['humor']}" not in t: ruim.append((k, l, 'o humor do núcleo, calado', t[:300]))
            if '1 bloco passam' in t or 'None' in t: ruim.append((k, l, t[:200]))
    if n < 20: ruim.append(('poucas', n))
    E = mundo(); estado.grava(E); antes = open(os.path.join(_TMP.name, 'eventos.jsonl')).read() if os.path.exists(os.path.join(_TMP.name, 'eventos.jsonl')) else ''; buf = io.StringIO()
    import alquimia, encanto
    for mod, tem in ((F, 'cresce'), (oficio, 'escolhe'), (alquimia, 'fazer'), (encanto, 'gravar')):
        with contextlib.redirect_stdout(buf): ok, t = _recusa(mod.main, ['banana'])
        if ok or 'comando desconhecido' not in t or 'banana' not in t or tem not in t or 'Nada mudou' not in t or buf.getvalue(): ruim.append(('banana', mod.__name__, ok, t, buf.getvalue()[:80]))
    confere(not ruim, f'F22g as {n} respostas dizem o que saiu e o que entrou, com o número; as frases e o comando que não existe: {ruim[:2]}')


def f22():
    f22a(); f22b(); f22e(); f22f(); f22g()


# ---------- F23: a obra em curso sempre tem fim, a mão do dono, uma peça numa obra só, o núcleo que calou ----------
NM23 = {3: 'azougue-velho', 4: 'ouro-de-tolo', 5: 'aço-de-trégua'}      # uma matéria de cada categoria cujo jeito não pede nada de fora


def _trato23(c): return ['trato=a'] if c < 5 else []


def _mundo23(sem=5):
    E = mundo('Lendário de build', sem); p = E['gente']['eu']; p['maestria'].update(forja=8, couro=8, alquimia=8, encanto=8); p['moedas'] = 50000
    for q in ('ze', 'nina'): x = _gente(E, q, 100, papel='ferreiro'); x['memoria'] = []; x['maestria'] = {**x['maestria'], 'forja': 8}
    E['lugares']['longe'] = dict(copy.deepcopy(E['lugares']['vila']), nome='Longe', em='em Longe', estoque={}); E['lugares']['vila'].update(botica=4, runas=4)
    for c in (3, 4, 5):
        da(E, *materiais.ensina_ef(E, 'eu', NM23[c], trato=True))
    _enche23(E); return E


def _enche23(E):
    p = E['gente']['eu']; p.setdefault('carga', {}); _folga(E)
    for k in ('metal:0', 'metal:1', 'metal:2', 'carvão', 'sal', 'lenha', 'madeira:0', 'madeira:2', 'couro:0', 'couro:2', 'erva:0', 'erva:2', 'remédio'): p['carga'][k] = 300
    for c in (3, 4, 5):
        p['carga'][materiais.chave(NM23[c])] = 30
    p['carga']['comida'] = 200


def _cmd(mod, args):
    """um comando de verdade, com gravação: (feito, o texto, o mundo depois)"""
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf): mod.main(list(args))
        return True, buf.getvalue(), estado.carrega()
    except SystemExit as x: return False, str(x), estado.carrega()


def _abre23(E, cat, *mais, blocos=0):
    estado.grava(E); return _cmd(oficio, ['forjar', 'arma', 'espada', T.CATS[cat], f'materia={NM23[cat]}', *_trato23(cat), f'blocos={blocos}', *mais])


def _poe_bloco(E, oid, n):
    da(E, ['obra', oid, 'blocos', 'poe', n], ['obra', oid, 'apuros', 'poe', [['-', '-']] * 3]); _enche23(E); estado.grava(E)


def f23a():
    """os três jeitos na tela, em número; frio e na mão só sobre matéria de nome; o acordo de quem vai usar; e a saída quando a mão falta, sem perder a obra"""
    import nucleos_mundo as NM; ruim = []
    for cat in (3, 4, 5):
        E = _mundo23(); nid = nucleo(E, cat, de='grifo'); nm = NM23[cat]; estado.grava(E)
        for j in ('frio', 'na-mao'):
            ok, t, E = _cmd(oficio, ['forjar', 'arma', 'espada', T.CATS[cat], f'nucleo={nid}', f'assenta={j}', *(['com=ze'] if j == 'na-mao' else []), 'blocos=0'])
            if ok or 'matéria de nome' not in t or E['itens']['obras']: ruim.append((cat, j, 'abriu sem matéria', t[:200]))
        ok, t, E = _cmd(oficio, ['pede', 'arma', 'espada', T.CATS[cat], f'materia={nm}', *_trato23(cat), f'nucleo={nid}'])
        if not ok or not all(x in t for x in ('  no-fogo: ', '  frio: ', '  na-mao (com=', 'Chance de perder o núcleo: 0%', 'ferida grave', 'até ')) or t.count('Chance de perder o núcleo') != 3: ruim.append((cat, 'pede sem os três jeitos', t[-900:]))
        for mata, muda in (('estado', 'morto'), ('lugar', 'longe'), ('odeia', None)):
            E = _mundo23(); nid = nucleo(E, cat, de='grifo'); ok, t, E = _abre23(E, cat, f'nucleo={nid}', 'assenta=na-mao', 'com=ze')
            if not ok or 'Do bloco ' not in t: ruim.append((cat, 'na mão não abre', t[-300:])); continue
            oid = sorted(E['itens']['obras'])[0]; o = E['itens']['obras'][oid]; lim = F._bloco_mao(o)
            if muda: E['gente']['ze'].update({mata: muda}, moedas=0, carga={})
            else: da(E, ['pessoa', 'ze', 'memoria', 'junta', dict(dia=E['relogio']['dia'], de='eu', o_que='me traiu', peso=-5)])
            _poe_bloco(E, oid, max(0, lim - 3)); ok, t, E = _cmd(oficio, ['continua', oid, 'blocos=20'])      # anda até onde a mão faz falta, e não passa
            if E['itens']['obras'][oid]['blocos'] > lim: ruim.append((cat, mata, 'passou sem a mão', E['itens']['obras'][oid]['blocos'], lim))
            _poe_bloco(E, oid, lim); ok, t, E = _cmd(oficio, ['continua', oid, 'blocos=1'])
            if ok or not all(x in t for x in ('Ze ', 'com=ID', 'assenta=frio', 'larga')): ruim.append((cat, mata, 'sem saída na tela', t[:400]))
            ok, t, E = _cmd(oficio, ['continua', oid] + (['com=nina'] if mata == 'lugar' else ['assenta=frio']))
            ok2, t2, E = _cmd(oficio, ['continua', oid, 'blocos=1'])
            if not ok or not ok2 or E['itens']['obras'][oid]['blocos'] != lim + 1 or ('Nina' if mata == 'lugar' else 'frio') not in t or estado.valida(E): ruim.append((cat, mata, 'a saída não andou', t[:300], t2[:300]))
    E = _mundo23(); nid = nucleo(E, 3, de='grifo'); E['gente']['ze'].update(estado='morto', moedas=0, carga={}); ok, t, E = _abre23(E, 3, f'nucleo={nid}', 'assenta=na-mao', 'com=ze')
    if ok or 'morreu' not in t: ruim.append(('nasceu com a mão morta', t[:200]))
    confere(not ruim, f'F23a os três jeitos em número, frio e na mão só sobre matéria de nome, o acordo, e a saída sem perder a obra (Épica, Única, Lendária; morte, partida, recusa): {ruim[:2]}')


def f23b():
    """o que uma obra em curso perde no meio: cada recusa diz a saída, e a saída funciona"""
    ruim = []; n = 0
    for cat in (3, 4, 5):
        for caso in ('longe', 'sem banca', 'núcleo vendido', 'núcleo calado', 'matéria some', 'peça vendida'):
            E = _mundo23(); nid = nucleo(E, cat, de='grifo'); velha = None
            if caso == 'peça vendida': velha = _peca_nova(E, cat, efeitos=[dict(chave='gume')], materia_de=NM23[cat], nome='Dente de Prova'); estado.grava(E); ok, t, E = _cmd(oficio, ['ajustar', velha, 'blocos=0'])
            else: ok, t, E = _abre23(E, cat, *([f'nucleo={nid}'] if 'núcleo' in caso else []))
            if not ok: ruim.append((cat, caso, 'não abre', t[:200])); continue
            oid = sorted(E['itens']['obras'])[0]
            if caso == 'longe': E['gente']['eu']['lugar'] = 'longe'
            elif caso == 'sem banca': E['lugares']['vila'].update(oficina=None)
            elif caso == 'núcleo vendido': da(E, ['item', nid, 'dono', 'poe', 'ze'])
            elif caso == 'núcleo calado': da(E, F.poe(f'nucleo/{nid}', dict(cala=True, dia=1, dono='eu'))); da(E, ['obra', oid, 'peca', 'poe', {k: v for k, v in E['itens']['obras'][oid]['peca'].items() if k != 'materia_de'}])
            elif caso == 'matéria some': E['gente']['eu']['carga'] = {'comida': 20}
            else: da(E, ['item', velha, 'dono', 'poe', 'ze'])
            estado.grava(E); ok, t, E = _cmd(oficio, ['continua', oid, 'blocos=1']); n += 1
            if not ok and 'larga' not in t: ruim.append((cat, caso, 'sem saída', t[:300]))
            ok, t, E = _cmd(oficio, ['larga', oid])
            if not ok or oid in E['itens']['obras'] or '()' in t or estado.valida(E): ruim.append((cat, caso, 'larga não solta', t[:300]))
            if caso in ('longe', 'sem banca') and 'núcleo' in caso: ruim.append(caso)
    E = _mundo23(); nid = nucleo(E, 4, de='grifo'); ok, t, E = _abre23(E, 4, f'nucleo={nid}'); ok, t, E = _cmd(oficio, ['larga', sorted(E['itens']['obras'])[0]])
    if 'volta à mochila' not in t or 'cala daqui a' not in t: ruim.append(('larga não diz o núcleo', t))
    sem_saida = [k for k, d in TF.APUROS.items() if 'pressa' not in F.saidas(k) and not any(set(d[l][1]) <= {'noticia', 'espera', 'blocos', 'parado', 'cansaco', 'opiniao'} for l in 'ab')]      # sem bem, prata nem vida
    confere(not ruim and not sem_saida, f'F23b {n} obras que perderam algo no meio: a recusa diz a saída e `larga` solta; todo apuro tem saída sem custo: {ruim[:2]} {sem_saida}')


def f23c():
    """uma peça, uma obra; e o núcleo que calou vale um degrau abaixo"""
    import encanto, nucleos_mundo as NM, alquimia; ruim = []
    E = _mundo23(); E['gente']['eu']['feiticos'] = [next(x for x, r in sorted(T.FEITICOS.items()) if r['grau'] == 1 and x not in T.TRUQUES)]; feit = E['gente']['eu']['feiticos'][0]
    nm = NM23[3]; i = _peca_nova(E, 3, efeitos=[dict(chave='gume')], materia_de=nm, nome='Dente de Prova'); da(E, F.poe(f'peca/{i}', dict(atos=99)), ['pessoa', 'eu', 'marca.laco', 'poe', {i: dict(n=40, grau=3, forte=3)}]); estado.grava(E)
    reforco_ = ['forjar', 'arma', 'espada', T.CATS[4], f'materia={NM23[4]}', 'trato=a', f'reforca={i}', 'troca=materia', 'blocos=0']
    for abre_, nome_ in (((oficio, ['ajustar', i, 'blocos=0']), 'ajuste'), ((encanto, ['gravar', i, feit, f'nucleo={nm}', 'blocos=0']), 'gravação'), ((oficio, reforco_), 'reforço')):
        estado.grava(E); ok, t, E2 = _cmd(*abre_)
        if not ok: ruim.append((nome_, 'não abre', t[:200])); continue
        for outro, qual in ((oficio, ['ajustar', i, 'blocos=0']), (encanto, ['gravar', i, feit, f'nucleo={nm}', 'blocos=0']), (oficio, reforco_), (F, ['cresce', i, 'reforja', *F.ef_nome('gume').lower().split(), 'em', 'machado', 'sim'])):
            ok, t, E2 = _cmd(outro, qual)
            if ok and len(E2['itens']['obras']) > 1: ruim.append((nome_, 'duas obras na peça', qual, t[-200:]))
    for n in ('1', '2 sim'):
        nid = nucleo(E, 4, de='grifo'); estado.grava(E); ok, t, _ = _cmd(NM, ['vende', nid, *n.split()])
        if ' ' in n and (ok or 'sobrou palavra' not in t): ruim.append(('vende', t[:200]))
    ok, t, _ = _cmd(oficio, ['ajuda'])
    if not all(x in t for x in ('escolhe OBRA', 'falha [', 'jeito MATERIAL', 'materia=', 'trato=', 'assenta=')): ruim.append(('ajuda', t[-300:]))
    # o que calou na mochila
    for cru, obra, pede_ in ((4, 3, True), (5, 4, True), (3, 3, False)):
        E = _mundo23(); nid = nucleo(E, cru, de='grifo'); da(E, F.poe(f'nucleo/{nid}', dict(cala=True, dia=1, dono='eu'))); ok, t, E = _abre23(E, obra, f'nucleo={nid}')
        if ok != pede_: ruim.append(('calado', cru, obra, t[:300]))
        if cru == 3:
            ok, t, E = _cmd(alquimia, ['fazer', 'cura', T.CATS[3], f'nucleo={nid}', 'blocos=0'])
            if not ok: ruim.append(('o Épico calado não faz o elixir', t[:300]))
    confere(not ruim, f'F23c uma peça numa obra só (ajuste, gravação, reforço, volta ao fogo); o calado vale um degrau abaixo e o Épico ainda faz elixir; a palavra que sobra recusa; a ajuda diz os comandos: {ruim[:2]}')


def f23d(n=160):
    """comandos de verdade sorteados em volta da obra em curso, com a gente morrendo, partindo e voltando: nenhuma obra fica sem saída, nenhuma peça em duas"""
    import encanto, nucleos_mundo as NM; R = random.Random(SEM + 23); E = _mundo23(); feit = next(x for x, r in sorted(T.FEITICOS.items()) if r['grau'] == 1 and x not in T.TRUQUES); E['gente']['eu']['feiticos'] = [feit]
    ruim = []; feitos = 0; fechadas = 0; m0 = None; estado.grava(E)
    for k in range(n):
        E = estado.carrega(); v = R.choice; _enche23(E); obras = sorted(E['itens']['obras']); oid = v(obras or ['o0']); cat = v((3, 4, 5))
        L = E['itens']['itens']; armas = [i for i, x in L.items() if x['tipo'] == 'arma' and x.get('dono') == 'eu']; nucs = [i for i, x in L.items() if x['tipo'] == 'nucleo' and x.get('dono') == 'eu']
        if len(nucs) < 3: nucleo(E, cat, de='grifo'); nucs = [f"i{E['itens']['seq']:04d}"]
        if len(armas) < 2: _peca_nova(E, v((3, 4)), efeitos=[dict(chave='gume')], materia_de=NM23[3])
        if k % 3 == 0: z = v(('ze', 'nina')); E['gente'][z].update(estado=v(('vivo', 'vivo', 'morto')), lugar=v(('vila', 'vila', 'longe'))); E['gente'][z]['estado'] == 'vivo' or (E['gente'][z].update(moedas=0, carga={}), [it.update(dono='eu') for it in E['itens']['itens'].values() if it.get('dono') == z])
        if k % 11 == 0: E['gente']['eu']['lugar'] = v(('vila', 'vila', 'longe'))
        if obras and k % 4 == 0 and not E['itens']['obras'][oid].get('apuro'):
            o = E['itens']['obras'][oid]; q = R.randint(o['blocos'], o['pede'] - 1); da(E, ['obra', oid, 'blocos', 'poe', q])
        estado.grava(E); j = v(('no-fogo', 'frio', 'na-mao')); a = v(armas or ['i9']); nm = NM23[cat]
        script, args = v(((oficio, ['forjar', 'arma', 'espada', T.CATS[cat], f'materia={nm}', *_trato23(cat), v(('blocos=0', 'blocos=3'))] + ([f'nucleo={v(nucs)}', f'assenta={j}', f"com={v(('eu', 'ze', 'nina'))}"] if R.random() < .7 else [])),
                          (oficio, ['continua', oid, f'blocos={R.randint(1, 30)}']), (oficio, ['continua', oid, f'blocos={R.randint(1, 300)}']), (oficio, ['continua', oid, v(('com=ze', 'com=nina', 'com=eu', 'assenta=frio', 'assenta=torto'))]),
                          (oficio, ['escolhe', oid, v(('a', 'b', 'pressa'))]), (oficio, ['larga', oid]) if R.random() < .4 else (oficio, ['ver']), (oficio, ['ajustar', a, 'blocos=0']), (encanto, ['gravar', a, feit, f'nucleo={NM23[3]}', 'blocos=0']),
                          (oficio, ['forjar', 'arma', 'espada', T.CATS[5], f'materia={NM23[5]}', f'reforca={a}', 'blocos=0']), (NM, ['ver', v(nucs)]), (NM, ['vende', v(nucs), '1']), (F, ['cresce', a]), (oficio, ['preparo', v(('receita', 'ajudante', 'fogo', 'bigorna')), v(('Raro', 'Épico', 'nada')), 'a prova'])))
        E = estado.carrega(); m0 = oficio.prata_do_mundo(E); antes = set(E['itens']['obras']); era = _retrato24(E)
        try: ok, t, E = _cmd(script, args); feitos += ok
        except Exception as x:
            ruim.append((args, repr(x))); break
        fechadas += bool(antes - set(E['itens']['obras'])) and args[0] != 'larga'
        if any(z in t for z in ('recusado, nada mudou', 'campo desconhecido')): ruim.append((args, t[:200]))
        if (c := _calado24(E, era, t)): ruim.append((args, 'mudou calado', c, t[-500:]))      # o núcleo que some ou se enfurece e a mão que se fere: o texto do comando diz
        if (w := estado.valida(E)) or oficio.prata_do_mundo(E) != m0: ruim.append((args, w[:2], oficio.prata_do_mundo(E) - m0)); break
        pecas = [x for o in E['itens']['obras'].values() for x in (o.get('item'), o.get('reforca')) if x]
        if len(pecas) != len(set(pecas)): ruim.append((args, 'peça em duas obras', pecas))
        if E['gente']['eu']['estado'] != 'vivo': E['gente']['eu']['estado'] = 'vivo'; estado.grava(E)
        if k % 2 == 0:      # cada obra aberta: ou anda, ou a recusa diz o que fazer (sobre uma cópia: nada se grava)
            for q in list(E['itens']['obras']):
                E2 = copy.deepcopy(E); _enche23(E2); E2['gente']['eu']['corpo'].update(sono=0, cansaco=0, fome=0)
                o2 = E2['itens']['obras'][q]
                if nao := G.primeiro('obra.recusa', E2, 'eu', o2):
                    if not any(z in oficio._com_saida(E2, q, nao) for z in ('larga',)): ruim.append(('presa', q, nao[:200]))
        if k % 40 == 39:
            for _ in range(100): E['relogio']['dia'] += 1; quieto(NM.virada, E); quieto(F.virada, E)
            _enche23(E); estado.grava(E)
    E = estado.carrega()
    for q in sorted(E['itens']['obras']):
        ok, t, E = _cmd(oficio, ['larga', q])
        if not ok: ruim.append(('larga', q, t[:200]))
    confere(not ruim and feitos > n // 4 and not F.ap_mole.caiu, f'F23d {n} comandos em volta da obra ({feitos} feitos, {fechadas} fechadas): sem exceção, prata igual, valida vazio, nenhuma obra presa nem peça em duas: {ruim[:2]}')


def f23e():
    """de longe, `escolhe` e a troca de mão dizem o número da obra, o lugar e a saída; o na-mao sem ninguém (ou com quem não existe) diz quem aqui aceita; e a mão que falta no meio do comando (a noite levou quem ajudava) para o trabalho ali, com as saídas"""
    import alma; ruim = []; n = 0; virada_ = alma.virada
    def morre(E, *a, **k):
        r = virada_(E, *a, **k)
        if E['gente']['ze']['estado'] == 'vivo' and E['relogio']['dia'] > 1: da(E, ['pessoa', 'ze', 'estado', 'poe', 'morto'])
        return r
    for cat in (3, 4, 5):
        for com in ([], ['com=ninguem']):
            E = _mundo23(); nid = nucleo(E, cat, de='grifo'); ok, t, E = _abre23(E, cat, f'nucleo={nid}', 'assenta=na-mao', *com); n += 1
            if ok or E['itens']['obras'] or 'com=ze' not in t or 'com=nina' not in t or 'com=eu' not in t or com and 'ninguem' not in t: ruim.append((cat, com, t[-400:]))
        ok, t, E = _abre23(E, cat, f'nucleo={nid}', 'assenta=na-mao', 'com=ze'); oid = sorted(E['itens']['obras'])[0]; o = E['itens']['obras'][oid]; _poe_bloco(E, oid, F._bloco_mao(o)); E['itens']['obras'][oid]['apuro'] = dict(k='pancada_de_amanha', n=1); E['gente']['eu']['lugar'] = 'longe'; estado.grava(E)
        for a in ([oid], [oid, 'a'], [oid, 'pressa']):
            ok, t, E = _cmd(oficio, ['escolhe', *a]); n += 1
            if ok or oid not in t or estado.de(E, 'vila').split()[-1] not in t or f'larga {oid}' not in t: ruim.append((cat, 'escolhe de longe', a, t[-300:]))
        ok, t, E = _cmd(oficio, ['continua', oid, 'com=nina']); n += 1
        if ok or oid not in t or f'larga {oid}' not in t: ruim.append((cat, 'a mão, de longe', t[-300:]))
        for modo in ('na-mao', 'reforja'):
            if modo == 'reforja': E = _mundo23(); v = _peca_nova(E, min(cat, 4), efeitos=[dict(chave='gume')], materia_de=NM23[min(cat, 4)], nome='Dente'); da(E, F.poe(f'peca/{v}', dict(atos=99))); E['gente']['eu']['maestria']['forja'] = 2; estado.grava(E); ok, t, E = _cmd(F, ['cresce', v, 'reforja', 'gume', 'em', 'montante', 'por', 'ze', 'sim'])
            else: E['gente']['eu']['lugar'] = 'vila'; E['itens']['obras'][oid]['apuro'] = None; E['itens']['obras'][oid]['apuros'] = [['-', '-']] * 3
            oid = (sorted(E['itens']['obras']) or ['?'])[0]; _enche23(E); E['relogio'].update(dia=1, bloco=4); estado.grava(E); b0 = (E['itens']['obras'].get(oid) or {}).get('blocos'); alma.virada = morre
            try: ok, t, E = _cmd(oficio, ['continua', oid, 'blocos=8'])
            finally: alma.virada = virada_
            n += 1
            if not ok or E['gente']['ze']['estado'] != 'morto' or E['itens']['obras'][oid]['blocos'] != b0 + 2 or 'falta a mão de Ze' not in t: ruim.append((cat, modo, 'não parou ao faltar a mão', ok, b0, t[-400:])); continue
            ok, t, E = _cmd(oficio, ['continua', oid])
            if ok or 'Nina' not in t or 'larga' not in t: ruim.append((cat, modo, 'sem saída', t[-300:]))
            ok, t, E = _cmd(oficio, ['continua', oid, 'com=nina', 'blocos=1']) if modo == 'na-mao' else _cmd(F, ['cresce', v, 'reforja', 'por', 'nina'])
            if not ok or estado.valida(E): ruim.append((cat, modo, 'a outra mão não serve', t[-300:]))
    confere(not ruim, f'F23e {n} comandos (Épica, Única, Lendária): de longe, a obra, o lugar e a saída; o na-mao sem ninguém lista quem aceita; a mão que falta de noite para o trabalho ali: {ruim[:2]}')


# ---------- F24: nada muda calado ----------
JEITOS24 = ('no-fogo', 'frio', 'na-mao')


def _obra24(cat, j, nome=True, reforca=False, tipo='forja'):
    """uma obra com o núcleo dentro, aberta pelo comando e a um bloco do fim, com Ze a segurar no na-mao: (E, a obra, o núcleo, a peça do reforço)"""
    E = _mundo23(); nid = nucleo(E, cat, de='grifo'); velha = None; com = ['com=ze'] if j == 'na-mao' else []; mt = [f'materia={NM23[cat]}', *_trato23(cat)] if nome else []
    if reforca: velha = _peca_nova(E, cat - 1, efeitos=[dict(chave='gume')], nome='Dente de Prova'); da(E, ['pessoa', 'eu', 'marca.laco', 'poe', {velha: dict(n=40, grau=3, forte=3)}])
    estado.grava(E); ok, t, E = _cmd(oficio, ['forjar', 'arma', 'espada', T.CATS[cat], *mt, f'nucleo={nid}', f'assenta={j}', *com, *([f'reforca={velha}'] if velha else []), 'blocos=0'])
    if not ok: raise AssertionError((cat, j, nome, reforca, t))
    oid = sorted(E['itens']['obras'])[0]; _poe_bloco(E, oid, E['itens']['obras'][oid]['pede'] - 1); return E, oid, nid, velha, t


def _retrato24(E): return {i: (x['nome'], nucleos.humor_do(E, i)) for i, x in E['itens']['itens'].items() if x['tipo'] == 'nucleo'}, {q: (p['nome'], len(p.get('feridas') or [])) for q, p in E['gente'].items()}


def _calado24(E, era, t):
    """o que mudou neste comando, no núcleo (sumiu, ou voltou em fúria) e na mão (a ferida), e o texto não diz"""
    hoje = _retrato24(E); L = [f'{n} sumiu' for i, (n, h) in era[0].items() if i not in hoje[0] and n not in t and 'úcleo' not in t] + [f'{n} em fúria' for i, (n, h) in era[0].items() if hoje[0].get(i, (n, h))[1] == 'em fúria' != h and 'fúria' not in t]
    return L + [f'{n} ferida' for q, (n, k) in era[1].items() if q != 'eu' and hoje[1].get(q, (n, k))[1] > k and f'{n} sai com ferida' not in t]


def _nuc24(E, nid): return (nid in E['itens']['itens'], nucleos.humor_do(E, nid) if nid in E['itens']['itens'] else None, len(E['gente']['ze'].get('feridas') or []))


def f24a():
    """nos três jeitos, com a peça que nasce boa, a que sai abaixo da Épica, a perdida, e o reforço que não pega e que pega: o texto do comando cita o núcleo e a ferida toda vez que o estado mudou"""
    ruim = []; n = 0
    for cat in (3, 4, 5):
        for j in JEITOS24:
            for caso, soma in (('boa', O.VALOR_CD[cat] + 1), ('abaixo', O.VALOR_CD[2] + 1), ('perde', -300), ('não pega', O.VALOR_CD[min(cat - 1, 3)] + 1 if cat > 3 else O.VALOR_CD[2] + 1), ('pega', O.VALOR_CD[cat] + 1), ('sem nome', O.VALOR_CD[2] + 1)):
                if caso == 'sem nome' and j != 'no-fogo': continue
                E, oid, nid, velha, _ = _obra24(cat, j, nome=caso != 'sem nome', reforca='pega' in caso); antes = _nuc24(E, nid)
                if caso == 'perde': [it.update(dono='nina', uso=None) for it in E['itens']['itens'].values() if it['tipo'] == 'ferramenta']; estado.grava(E)      # a ferramenta Épica não deixa a obra se perder
                with P.dado_posto([soma - O.VALOR_CD[cat]] * 3): ok, t, E = _cmd(oficio, ['continua', oid, 'blocos=1'])
                n += 1; depois = _nuc24(E, nid); r = (cat, j, caso)
                if not ok or oid in E['itens']['obras']: ruim.append((r, 'não fechou', t[:300])); continue
                x = next((x for x in E['itens']['itens'].values() if x.get('nucleo_de') and x['cat'] < 3), None)
                if x: ruim.append((r, 'peça abaixo da Épica com núcleo', x['nome']))
                funde = 'fica preso nela' if j == 'frio' else 'se funde nela'; quer = dict(boa=funde, pega=funde).get(caso) or ('fica na mão' if j == 'frio' else 'em fúria' if j == 'na-mao' or caso == 'abaixo' else 'se perde')
                if quer not in t or 'Núcleo' not in t: ruim.append((r, 'o texto cala o núcleo', antes, depois, t[-500:]))
                if depois[0] == (quer in (funde, 'se perde')): ruim.append((r, 'o texto não é o estado', quer, depois))
                if (depois[1] == 'em fúria') != (quer == 'em fúria'): ruim.append((r, 'o humor não é o dito', depois))
                if (depois[2] > antes[2]) != ('Ze sai com ferida grave nos braços' in t) or (depois[2] > antes[2]) != (j == 'na-mao' and quer == 'em fúria'): ruim.append((r, 'a ferida', antes, depois, t[-300:]))
                if t.count(funde) + t.count('se perde;') > 1 or estado.valida(E): ruim.append((r, 'dito duas vezes, ou inválido', t[-300:]))
    # a única que baixa a peça já nascida
    E = _mundo23(); nid = nucleo(E, 3, de='grifo'); o = dict(nucleo=nid, assenta='frio', peca=dict(materia_de='x')); it = dict(cat=2, nucleo_de='grifo', assenta='frio'); ef = [['item', nid, 'some']]; F.rebaixou(E, o, it, ef)
    if ef or it.get('nucleo_de') or 'fica na mão' not in F.destino_diz(E, o, it, ef, 'X'): ruim.append(('a que racha na brasa', ef, it))
    # o amuleto e o foco (o teste de passar)
    for m, sinal in ((1, 'se funde nela'), (-2, 'se perde'), (-60, 'se perde')):
        E = _mundo23(); nid = nucleo(E, 3, de='grifo'); da(E, *[['pessoa', 'eu', 'carga.' + k, 'soma', 40] for k in oficio.materia_da_obra(E, 'eu', oficio.molde('amuleto', 'Épico'))]); estado.grava(E); ok, t, E = _cmd(oficio, ['forjar', 'amuleto', 'Épico', f'nucleo={nid}', 'blocos=0'])
        if not ok: ruim.append(('amuleto', t[:200])); continue
        oid = sorted(E['itens']['obras'])[0]; da(E, ['obra', oid, 'blocos', 'poe', E['itens']['obras'][oid]['pede'] - 1]); _enche23(E); estado.grava(E)
        with P.dado_posto([m] * 3): ok, t, E = _cmd(oficio, ['continua', oid, 'blocos=1'])
        if not ok or sinal not in t or nid in E['itens']['itens']: ruim.append(('amuleto', m, t[-300:]))
    confere(not ruim, f'F24a {n} remates pelo comando (três jeitos, Épica, Única e Lendária; boa, abaixo da Épica, perdida, reforço que pega e que não pega): o texto diz o que houve com o núcleo e com a mão, e é o que o estado gravou: {ruim[:2]}')


def f24b():
    """o jeito, o que ele arrisca em número e os outros jeitos: ao abrir, em `oficio.py ver`, em `forja_alta.py ver`, na ficha da peça; e a chance dita é a da conta"""
    import re; ruim = []
    for cat in (3, 4, 5):
        for j in JEITOS24:
            for nome in (True, False) if j == 'no-fogo' else (True,):
                E, oid, nid, _, t0 = _obra24(cat, j, nome); o = E['itens']['obras'][oid]; E['itens']['obras'][oid]['blocos'] = 0; estado.grava(E)
                telas = [('abrir', t0)] + [(q, _cmd(m, ['ver'])[1]) for q, m in (('oficio ver', oficio), ('forja_alta ver', F))]
                for q, t in telas:
                    if f"entra {TF.ASSENTA[j]['nome']}: " not in t or not re.search(r'chance de perder o núcleo, \d+%', t) or 'Outros jeitos: assenta=' not in t or 'larga ' + oid not in t: ruim.append((cat, j, nome, q, t[-600:]))
                    if j != 'no-fogo' and 'sair abaixo da Épica, ' not in t: ruim.append((cat, j, q, 'sem a chance de sair abaixo'))
                ch = oficio.valor(E, 'eu', cat, 'forja', 'vila', o.get('quarto') or 'acaso', o.get('capricho'), E['itens']['obras'][oid]['peca'], o.get('un'))['chances']; perde = ch.get(None, 0); abaixo = sum(v for k, v in ch.items() if k is None or k < 3)
                some = 0 if j != 'no-fogo' else perde if nome else abaixo
                if f'perder o núcleo, {100 * some:.0f}%' not in telas[1][1]: ruim.append((cat, j, 'a chance não é a da conta', some, telas[1][1][-400:]))
                ok, t, E = _cmd(oficio, ['larga', oid])
                if nid not in E['itens']['itens'] or 'volta' not in t: ruim.append((cat, j, 'larga antes do primeiro bloco não devolve', t))
    for j in JEITOS24:
        E = _mundo23(); i = _peca_nova(E, 3, nucleo_de='grifo', nucleo_cat=3, assenta=j); t = ' '.join(F._mostra_peca(E, E['itens']['itens'][i], 'eu'))
        if f"assentado {TF.ASSENTA[j]['nome']}" not in t: ruim.append((j, 'a ficha cala', t))
    confere(not ruim, f'F24b o jeito e a chance de perder o núcleo ao abrir, nos dois `ver` e na ficha, nos três jeitos: {ruim[:2]}')


def f24c():
    """a peça na bancada de outro não vai a obra nenhuma, e diz com quem está; a que está numa obra não vai a outro; a criança não segura o núcleo; toda recusa de abrir diz que nada mudou"""
    import encanto, alquimia, nucleos_mundo as NM; ruim = []
    E = _mundo23(); feit = next(x for x, r in sorted(T.FEITICOS.items()) if r['grau'] == 1 and x not in T.TRUQUES); E['gente']['eu']['feiticos'] = [feit]; i = _peca_nova(E, 3, efeitos=[dict(chave='gume')], materia_de=NM23[3], nome='Dente de Prova'); it = E['itens']['itens'][i]; it['dur'][0] -= 5
    da(E, F.poe(f'peca/{i}', dict(atos=99)), ['pessoa', 'eu', 'marca.laco', 'poe', {i: dict(n=40, grau=3, forte=3)}]); ma = next(n for n in sorted(TM.MATERIAL) if TM.MATERIAL[n]['cat'] <= 1 and TM.MATERIAL[n]['base'] in ('couro', 'madeira') and TM.MATERIAL[n]['essencia'] not in [e for e, _n, _d in __import__('essencias').da_peca(it)]); da(E, *materiais.ensina_ef(E, 'eu', ma, trato=True), ['pessoa', 'eu', 'carga.' + materiais.chave(ma), 'soma', 5])
    portas = {'reforço': (oficio, ['forjar', 'arma', 'espada', T.CATS[4], f'materia={NM23[4]}', 'trato=a', f'reforca={i}', 'troca=materia', 'blocos=0']), 'ajuste': (oficio, ['ajustar', i, 'blocos=0']), 'gravação': (encanto, ['gravar', i, feit, f'nucleo={NM23[3]}', 'blocos=0']),
              'bainha': (F, ['faz', 'bainha', i, f'mat={ma}']), 'encomenda': (F, ['manda', 'ze', 'bainha', i, f'mat={ma}', 'olho=fica', 'sim']), 'volta ao fogo': (F, ['cresce', i, 'reforja', *F.ef_nome('gume').lower().split(), 'em', 'machado', 'sim']), 'conserto': (oficio, ['consertar', i])}
    E['gente']['eu']['maestria']['couro'] = 8; E['gente']['ze']['maestria']['couro'] = 8; E['gente']['nina'].update(papel='criança', idade=6); estado.grava(E); base = copy.deepcopy(E); viu = 0
    for q, (m, a) in portas.items():
        E = copy.deepcopy(base); estado.grava(E); ok, t, _ = _cmd(m, a); viu += ok
        if not ok: ruim.append((q, 'nem livre abre', t[:300]))
        E = copy.deepcopy(base); da(E, F.poe(f'peca/{i}.com', 'ze')); estado.grava(E); ok, t, _ = _cmd(m, a)
        if ok or 'Ze' not in t or 'até a entrega' not in t or 'Nada mudou.' not in t: ruim.append((q, 'com outro', ok, t[:300]))
        E = copy.deepcopy(base); estado.grava(E); ok, t, E = _cmd(*portas['ajuste']); ok, t, E = _cmd(m, a)
        if q != 'conserto' and (ok or 'o0' not in t or t.count('Nada mudou.') != 1): ruim.append((q, 'em obra', ok, t[:300]))
    # a criança
    E = copy.deepcopy(base); nid = nucleo(E, 3, de='grifo'); ok, t, E = _abre23(E, 3, f'nucleo={nid}', 'assenta=na-mao', 'com=nina')
    if ok or 'é criança' not in t or 'com=nina' in t: ruim.append(('a criança segurou', t[:300]))
    E = copy.deepcopy(base); E['gente']['nina'].update(papel='', idade=TF.MAO_IDADE)
    if F.mao_nao(E, 'eu', 'nina'): ruim.append(('a crescida não segura', F.mao_nao(E, 'eu', 'nina')))
    # o núcleo que já está noutra obra, e as outras recusas de abrir
    E = copy.deepcopy(base); nid = nucleo(E, 3, de='grifo'); solta = _peca_nova(E, 3, nome='Sem Laço'); ok, t, E = _abre23(E, 3, f'nucleo={nid}'); oid = sorted(E['itens']['obras'])[0]; ok, t, E = _abre23(E, 3, f'nucleo={nid}')
    if ok or oid not in t or 'Nada mudou.' not in t: ruim.append(('o núcleo em duas', t))
    for a in (['forjar', 'arma', 'espada', T.CATS[4], f'materia={NM23[4]}', 'trato=a', f'reforca={solta}'], ['forjar', 'arma', 'espada', T.CATS[4], 'nucleo=' + nucleo(E, 4, de='grifo'), 'assenta=frio'], ['forjar', 'arma', 'espada', T.CATS[4]], ['ajustar', 'i9999'], ['ajustar', solta, 'para=ze', 'quem=nina'], ['larga', 'o9999'], ['continua', 'o9999']):
        estado.grava(E); foto = json.dumps(E['itens'], sort_keys=True); ok, t, E = _cmd(oficio, a)
        if ok or t.count('Nada mudou.') != 1 or json.dumps(E['itens'], sort_keys=True) != foto: ruim.append(('a recusa não diz que nada mudou', a, t[:300]))
    E['gente']['ze'].update(estado='vivo'); t = F._mao_saidas(E, 'eu', dict(id='o1', peca=dict(com_nucleo='nina'))) + str(TF.ASSENTA)
    if any(x in t for x in ('a peça é dela', 'dona', 'esperar ou buscar')): ruim.append(('promete a peça a quem segura, ou manda esperar a criança crescer', t[:200]))
    confere(not ruim and viu == len(portas), f'F24c a peça com outro não vai a nenhuma de {len(portas)} portas, e diz com quem está; a criança não segura; a recusa diz a obra e que nada mudou: {ruim[:2]}')


def f24d():
    """tudo de que a obra em curso depende, um por um: perdido aquilo, a tela diz a saída e o que saiu; e toda chave de custo, perda ou chance das tabelas da área está escrita numa tela"""
    import re; ruim = []; n = 0
    perde = {'pessoa morta': ('na-mao', lambda E, o, nid: E['gente']['ze'].update(estado='morto', moedas=0, carga={})), 'pessoa longe': ('na-mao', lambda E, o, nid: E['gente']['ze'].update(lugar='longe')), 'pessoa que é criança': ('na-mao', lambda E, o, nid: E['gente']['ze'].update(papel='criança', idade=7)),
             'núcleo vendido': ('frio', lambda E, o, nid: da(E, ['item', nid, 'dono', 'poe', 'ze'])), 'núcleo sumido': ('no-fogo', lambda E, o, nid: da(E, ['item', nid, 'some'])), 'lugar': ('no-fogo', lambda E, o, nid: E['gente']['eu'].update(lugar='longe')),
             'oficina': ('no-fogo', lambda E, o, nid: E['lugares']['vila'].update(oficina=None)), 'saber': ('no-fogo', lambda E, o, nid: E['gente']['eu']['maestria'].update(forja=0)), 'estação': ('no-fogo', lambda E, o, nid: E['relogio'].update(dia=E['relogio']['dia'] + 91)), 'matéria': ('no-fogo', lambda E, o, nid: E['gente']['eu'].update(carga={'comida': 90}))}
    for cat in (3, 4, 5):
        for caso, (j, f) in perde.items():
            E, oid, nid, _, _ = _obra24(cat, j); _poe_bloco(E, oid, F._bloco_mao(E['itens']['obras'][oid])); f(E, E['itens']['obras'][oid], nid); estado.grava(E); ok, t, E = _cmd(oficio, ['continua', oid, 'blocos=1']); n += 1
            if not ok and ('larga' not in t or 'Nada mudou.' not in t): ruim.append((cat, caso, 'sem saída', t[:300]))
            if ok and oid in E['itens']['obras'] and E['itens']['obras'][oid]['blocos'] == F._bloco_mao(E['itens']['obras'][oid]): ruim.append((cat, caso, 'não andou, e não disse por quê', t[:300]))
            ok, t, E = _cmd(oficio, ['larga', oid])
            if not ok or oid in E['itens']['obras'] or estado.valida(E): ruim.append((cat, caso, 'larga não solta', t[:300]))
        for caso in ('vendida', 'sumida', 'com outro'):      # a peça do reforço
            if cat < 5: continue
            E, oid, nid, velha, _ = _obra24(cat, 'no-fogo', reforca=True); da(E, ['item', velha, 'dono', 'poe', 'ze'] if caso == 'vendida' else ['item', velha, 'some'] if caso == 'sumida' else F.poe(f'peca/{velha}.com', 'ze')); estado.grava(E); ok, t, E = _cmd(oficio, ['continua', oid, 'blocos=1']); n += 1
            if (ok or 'larga' not in t) and caso != 'com outro': ruim.append((cat, 'reforço', caso, t[:300]))
            if oid in E['itens']['obras'] and not _cmd(oficio, ['larga', oid])[0]: ruim.append((cat, 'reforço', caso, 'larga não solta'))
    for sp, diz in (('vampiro', 'ato.py esperar 1'), ('espectro', 'ato.py dormir')):      # a hora e o dia em que o que há no ferro não o deixa andar: a tela diz como andar
        E = _mundo23(); nid = nucleo(E, 3, de=sp); ok, t, E = _abre23(E, 3, f'nucleo={nid}'); oid = sorted(E['itens']['obras'])[0]; _poe_bloco(E, oid, 1); E['relogio']['bloco'] = 3 if sp == 'vampiro' else 0
        while sp == 'espectro' and estado.sorte_fixa(E, f"forja_alta|sumiu|{oid}|{E['relogio']['dia']}").randrange(6): E['relogio']['dia'] += 1
        estado.grava(E); ok, t, E = _cmd(oficio, ['continua', oid, 'blocos=2']); n += 1
        if E['itens']['obras'][oid]['blocos'] != 1 or diz not in t: ruim.append((sp, 'não andou, e não disse como andar', t[:300]))
    # as chaves: o que cobra, tira ou arrisca, e a tela onde se lê. A conta das perguntas (APUROS) e das falhas é a da F13, da F22 e da F18
    E, oid, nid, _, abrir = _obra24(3, 'na-mao'); n2 = nucleo(E, 3); estado.grava(E); telas = abrir + _cmd(oficio, ['pede', 'arma', 'espada', T.CATS[3], f'materia={NM23[3]}', f'nucleo={n2}'])[1]
    for j, d in TF.ASSENTA.items():
        if d['defeito'] not in telas and j != 'no-fogo': ruim.append(('ASSENTA', j, 'o defeito não está na tela'))
    for k, d in dict(TF.FALHAS).items():
        E = _mundo23(); i = _peca_nova(E, 3); da(E, F.poe(f'peca/{i}', dict(falha=k)))
        if d['regra'] not in ' '.join(F._mostra_peca(E, E['itens']['itens'][i], 'eu')): ruim.append(('FALHAS', k))
    confere(not ruim, f'F24d {n} obras que perderam aquilo de que dependem (pessoa, núcleo, lugar, oficina, saber, estação, matéria, a peça do reforço), Épica, Única e Lendária: a tela diz a saída, e larga solta: {ruim[:2]}')


def f24(): f24a(); f24b(); f24c(); f24d()


def f25():
    """o núcleo na mão junto do jeito que pede alguém; a falha que rende; a entrada em outro mundo; e onde anda o que fugiu"""
    ruim = []; n = 0
    for nm, cat, alvo, tr in (('cobre-irmão', 4, ['arma', 'espada'], 'a'), ('ouro-dormido', 5, ['arma', 'espada'], 'b'), ('osso-de-gigante', 3, ['amuleto'], 'a')):
        for ass, com in (('na-mao', 'ze'), ('frio', 'ze'), ('na-mao', None)):
            E = _mundo23(); da(E, *materiais.ensina_ef(E, 'eu', nm, trato=True)); ch_ = materiais.chave(nm); E['gente']['eu']['carga'][ch_] = 30; nid = nucleo(E, cat, de='grifo'); da(E, ['item', 'nasce', P.item('arma', 1, familia='espada', dono='ze')]); da(E, ['item', f"i{E['itens']['seq']:04d}", 'uso', 'poe', 'arma']); estado.grava(E); n += 1
            ok, t, E = _cmd(oficio, ['forjar', *alvo, T.CATS[cat], f'materia={nm}', f'trato={tr}', f'nucleo={nid}', f'assenta={ass}', 'blocos=0'] + ([f'com={com}'] if com else [])); o = next(iter(E['itens']['obras'].values()), None)
            if ok != bool(com) or com and (not o or o['peca'].get('com') != 'ze' or (o['peca'].get('com_nucleo') == 'ze') != (ass == 'na-mao')): ruim.append((nm, ass, com, t[-300:]))
    confere(not ruim, f'F25a {n} obras de jeito que pede alguém, com o núcleo na mão e a frio: o com= vale para os dois: {ruim[:2]}')
    ruim = []; E = _mundo23(); nid = nucleo(E, 3, de='grifo'); ok, t, E = _abre23(E, 3, f'nucleo={nid}'); o = next(iter(E['itens']['obras'].values()))
    for cans, quer in ((0, False), (95, True)):
        E['gente']['eu']['corpo'].update(cansaco=cans, fome=0, sono=0) if 'sono' in E['gente']['eu']['corpo'] else E['gente']['eu']['corpo'].update(cansaco=cans, fome=0)
        t = ' '.join(F._mostra_obra(E, 'eu', o)); pn = -__import__('corpo').pena(E['gente']['eu'], estado.agora(E))
        if (f'O corpo de quem bate tira {pn} desta conta' in t) != quer or bool(pn) != quer: ruim.append((cans, pn, t[-300:]))
    confere(not ruim, f'F25d a obra aberta diz quanto o corpo tira da chance, e que vale o corpo do último bloco: {ruim[:2]}')
    # a que ainda não é: em grade, falhar nunca rende mais do que quase acertar
    ruim = []; n = 0; P_ = dict(TF.FALHAS)['tardia']['p']; CD = O.VALOR_CD
    for cat in (3, 4, 5):
        for falta in range(-3, 60):
            o = dict(cat=cat, peca=dict(materia_de='x'), dados=dict(total=CD[cat] - falta)); n += 1
            if F._causa(None, o, 'fado', 'tempo') != (falta < O.POR_POUCO): ruim.append((cat, falta))
        for soma in range(CD[cat] - 130, CD[cat] - 20, 3):
            q = {}
            for (uns, prima), g in oficio._acumula('acaso', None, False).items():
                a = [sum(x) for x in zip(*g.values())]; ant = 0
                for i, y in enumerate(a):
                    s = oficio._resolve(soma + i, uns, 2 if prima else 0, cat, -1)['cat']; k = 'sai' if s is not None and s >= cat else 'tarde' if s is not None and CD[cat] - soma - i < O.POR_POUCO else 'nao'; q[k] = q.get(k, 0) + y - ant; ant = y
            n += 1
            if P_ * q.get('tarde', 0) > max(.10, q.get('sai', 0)): ruim.append((cat, soma, q))
    confere(not ruim and not F._causa(None, dict(cat=4, peca={}), 'fado', 'tempo'), f'F25b {n} casos: só a que errou por pouco cresce depois; a obra impossível não rende peça alta por falhar: {ruim[:2]}')
    # a entrada: o código fixo só marca peça alta; e a linha curta do que fugiu diz onde e até quando
    ruim = []; i = next(iter(__import__('tabelas_segredo').OFICIOS['MITICAS_ENTRADA']))
    for cat, quer in ((0, False), (4, False), (5, True), (6, True)):
        E = mundo(); E['itens']['itens'][i] = dict(P.item('arma', cat, familia='adaga', dono='eu'), id=i); t = str(F.efeitos_entrada(E))
        if (f'peca/{i}.mitica' in t) != quer or ('mitica/fogo/' in t) != quer: ruim.append((cat, 'a entrada'))
    E = mundo(); E['lugares']['mato'] = dict(copy.deepcopy(E['lugares']['vila']), nome='a Serra do Gamo', estoque={}); E['lugares']['mato']['em'] = 'na Serra do Gamo'; d = E['relogio']['dia'] + 28; da(E, F.poe('falha/o3', dict(k='fugiu', quem='eu', lid='vila', d=1, cat=4, ermo='mato', esp='lobisomem', nk='lobisomem', ncat=3, ate=d)))
    onde = estado.em(E, 'mato'); telas = [F.c_falha(E, 'eu', []), F.c_falha(E, 'eu', ['o3']), F._onde_fugiu(E, F.vivas(E)['o3'])]
    if any(onde not in x or f'Dia {d}' not in x or 'em a Serra' in x for x in telas): ruim.append((onde, telas))
    confere(not ruim, f'F25c a entrada marca só peça Lendária ou maior; o que fugiu se diz com o lugar e o dia, nas três telas: {ruim[:2]}')


def f23():
    f23a(); f23b(); f23c(); f23d(); f23e()


# ---------- F26: a peça pronta que volta à bancada é a mesma ----------
MUDA26 = dict(      # o que cada obra pode mudar na peça, e que a tela tem de dizer antes: o resto segue
    reforço={'cat', 'dur', 'efeitos_livres', 'cheios_livres', 'feito_por', 'historia', 'id', 'obra_levou', 'teto_efeitos', 'oc.antes', 'laco_eu', 'oc.sing', 'oc.dec', 'oc.calada', 'oc.lembra'},
    gravação={'encantos', 'historia'}, runa={'efeitos', 'historia'}, ajuste={'sob_medida', 'historia'}, conserto={'dur', 'historia', 'oc.conserto', 'oc.remendos'}, bainha={'oc.bainha', 'historia'}, avesso={'oc.mao2', 'historia'},
    reforja={'efeitos', 'familia', 'id', 'laco_eu', 'oc.antes', 'oc.bainha', 'oc.viradas', 'historia', 'efeitos_livres'}, saga={'cat', 'dur', 'id', 'oc.antes', 'teto_efeitos', 'historia'}, dia={'cat', 'dur', 'id', 'oc.antes', 'teto_efeitos', 'historia', 'oc.tardia'})
GANHA26 = {'materia': {'materia_de', 'trato', 'liga', 'liga_de', 'defeito_de', 'oc.mao'}, 'nucleo': {'nucleo_de', 'nucleo_cat', 'nucleo_essencia', 'nucleo_humor', 'assenta', 'oc.vontade'}}
LEVA26 = {'materia': GANHA26['materia'] | {'tom', 'jeito', 'ligado', 'conjunto', 'oc.assobia', 'oc.conhece'}, 'nucleo': GANHA26['nucleo']}


def _cheia26(E, tipo, cat, mat=True, nuc=True):
    """uma peça com tudo o que uma peça pode ter: a matéria e o núcleo, com o que eles deixam nela; nome, história, sinete, sob medida, encanto, maldição; e o que o mundo guarda dela"""
    it = P.item(tipo, cat, dono='eu', **dict(arma=dict(familia='espada'), armadura=dict(material='malha'), ferramenta=dict(forma='martelo'), foco=dict(forma='varinha'))[tipo]); ef = dict(arma='gume', ferramenta='prumo').get(tipo)
    it.update(nome='Dente de Prova', dia=0, efeitos=[dict(chave=ef)] if ef else [], feito_por='ze', sinete='ze', historia=['Dia 1: nasceu', 'Dia 2: matou'])
    if tipo in ('arma', 'armadura'): it.update(sob_medida=dict(dono='Nina', grau=3, id='nina'), encantos=[dict(feitico='afugentar', grau=2, dia=1, de='ze')], maldita=dict(nome='a de prova', cat=cat, tipo='azar', condicao=dict(tipo='devolver', item='i0001', onde='vila')))
    if mat: it.update(materia_de=NM23[cat], trato=dict(l='a', d=1), tom='aviso', jeito='gorda', ligado='nina', conjunto='x')
    if nuc: it.update(nucleo_de='lobisomem', nucleo_cat=cat, nucleo_essencia=nucleos.essencia_de('lobisomem'), assenta='frio')
    da(E, ['item', 'nasce', it]); i = f"i{E['itens']['seq']:04d}"
    ocu = dict(atos=99, herdada='ze', forro=True, apelido='o Velho', bainha=dict(ess='terra', n=1, mat='couro:1', por='ze', dia=1), trinca=dict(d=1), marca_de_prova=7, **(dict(assobia=True, conhece='eu', mao=['eu', 1]) if mat else {}), **(dict(vontade=dict(nucleos.vontade(E, i), agrado=5)) if nuc else {}))
    da(E, F.poe(f'peca/{i}', ocu), ['pessoa', 'eu', 'marca.laco', 'poe', {i: dict(n=40, grau=3, forte=3)}], ['pessoa', 'nina', 'marca.laco', 'poe', {i: dict(n=9, grau=1, forte=0)}]); return i


def _foto26(E, i):
    laco = lambda q: list(((E['gente'][q].get('marca') or {}).get('laco') or {}).values())
    return copy.deepcopy({**E['itens']['itens'][i], **{'oc.' + k: v for k, v in F.pm(E, i).items()}, 'laco_eu': laco('eu'), 'laco_nina': laco('nina')})


def _muda26(a, b): return {k for k in {*a, *b} if a.get(k) != b.get(k)}


def _fim26(E, mod, args):
    """abre a obra por comando e leva-a ao fim por comando, com dado alto: (abriu, o texto de abrir, o de fechar, o mundo)"""
    estado.grava(E); ok, t, E = _cmd(mod, args); t2 = ''; dado = secrets.randbelow
    if not ok: return ok, t, t2, E
    secrets.randbelow = lambda n: max(0, n - 2)
    try:
        for oid in sorted(E['itens']['obras']): E['itens']['obras'][oid]['apuros'] = [['-', '-']] * 3; _poe_bloco(E, oid, E['itens']['obras'][oid]['pede'] - 1); _enche23(E); estado.grava(E); ok, t2, E = _cmd(oficio, ['continua', oid])
    finally: secrets.randbelow = dado
    return ok, t, t2, E


def _mundo26():
    E = _mundo23()
    for q in ('ze', 'nina'): E['gente'][q]['lugar'] = 'vila'
    E['gente']['eu']['feiticos'] = ['prender', 'afugentar']; return E


def f26a():
    """O REFORÇO, por comando: a peça (arma, ferramenta) que já tem matéria, núcleo, ou os dois × o que a obra traz: ou segue, ou se recusa sem mudar nada, ou se troca com a palavra dita, e a tela diz antes o que se perde, pelo nome"""
    ruim = []; n = dict(recusa=0, segue=0, troca=0)
    # o que a obra traz: (nome, matéria, núcleo, assenta, troca), e o que se espera conforme o que a peça tem (matéria, núcleo)
    M, N = 'materia', 'nucleo'; espera = {('m',): {(0, 0): 'ok', (0, 1): 'ok', (1, 0): 'nao', (1, 1): 'nao'}, ('n',): {(0, 0): 'ok', (0, 1): 'nao', (1, 0): 'ok', (1, 1): 'nao'}, ('m', 'frio'): {(0, 0): 'ok', (0, 1): 'nao', (1, 0): 'nao', (1, 1): 'nao'},
                                          ('m', 'n'): {(0, 0): 'ok', (0, 1): 'nao', (1, 0): 'nao', (1, 1): 'nao'}, ('m', M): {(0, 0): 'nao', (0, 1): 'nao', (1, 0): M, (1, 1): M}, ('n', N): {(0, 0): 'nao', (0, 1): 'nao', (1, 0): 'nao', (1, 1): N},
                                          ('m', 'frio', M): {(0, 0): 'nao', (0, 1): 'nao', (1, 0): M, (1, 1): 'nao'}, ('m', N): {(0, 0): 'nao', (0, 1): 'nao', (1, 0): 'nao', (1, 1): 'nao'}, ('n', M): {(0, 0): 'nao', (0, 1): 'nao', (1, 0): 'nao', (1, 1): 'nao'}}
    for q, (traz, casos) in enumerate(espera.items()):
        for (m, nu), quer in casos.items():
            for tipo in ('arma', 'ferramenta') if quer not in ('nao', 'ok') or m and nu else (('arma', 'ferramenta')[(q + m + nu) % 2],):
                cat = 3 + (q + m) % 2; E = _mundo26(); i = _cheia26(E, tipo, cat, m, nu); nid = nucleo(E, cat + 1, de='grifo'); velha = estado.nome_bem(materiais.chave(NM23[cat]), E['gente']['eu']); nova = estado.nome_bem(materiais.chave(NM23[cat + 1]), E['gente']['eu']); a = _foto26(E, i); s0 = json.dumps(E['itens'], sort_keys=True, default=str)
                cab = ['arma', 'espada'] if tipo == 'arma' else ['ferramenta', 'martelo']; op = ([f'materia={NM23[cat + 1]}', *_trato23(cat + 1)] if 'm' in traz else []) + ([f'nucleo={nid}'] if 'n' in traz or 'frio' in traz else []) + (['assenta=frio'] if 'frio' in traz else []) + [f'troca={x}' for x in (M, N) if x in traz] + [f'reforca={i}']
                caso = (tipo, cat, traz, (m, nu)); estado.grava(E); okp, tp, _ = _cmd(oficio, ['pede', *cab, T.CATS[cat + 1], *op]); ok, t, t2, E2 = _fim26(E, oficio, ['forjar', *cab, T.CATS[cat + 1], *op, 'blocos=0'])
                if quer == 'nao':
                    n['recusa'] += 1; diz = t.replace(' Nada mudou.', '').rstrip('.')
                    if ok or json.dumps(E2['itens'], sort_keys=True, default=str) != s0 or 'Nada mudou' not in t or 'troca=' not in t and 'Tire o' not in t and 'tire o' not in t and 'materia=NOME' not in t: ruim.append((caso, 'não recusou limpo', t[:300]))
                    if diz not in tp: ruim.append((caso, 'o pede não diz a recusa', tp[-400:]))
                    if 'para sempre' in t and not any(x in t for x in (velha, 'o núcleo do lobisomem')): ruim.append((caso, 'a recusa não diz o que se perde', t))
                    continue
                n['segue' if quer == 'ok' else 'troca'] += 1
                if not okp or not ok: ruim.append((caso, 'não abriu', t[:400])); continue
                novo = max(k for k, x in E2['itens']['itens'].items() if x['nome'] == 'Dente de Prova'); b = _foto26(E2, novo); d = _muda26(a, b)
                pode = MUDA26['reforço'] | (GANHA26[M] if 'm' in traz and not m else set()) | (GANHA26[N] if {'n', 'frio'} & {*traz} and not nu else set()) | (LEVA26[quer] if quer in LEVA26 else set())
                if d - pode or b['cat'] != cat + 1 or i in E2['itens']['itens'] or b['historia'][:2] != a['historia'] or b['laco_nina'] != a['laco_nina'] or estado.valida(E2): ruim.append((caso, 'mudou calado', {k: (a.get(k), b.get(k)) for k in d - pode}, estado.valida(E2)[:1]))
                for onde, x in (('pede', tp), ('abertura', t), ('fim', t2)):
                    fica = ([velha] if m and quer != M else []) + (['o núcleo do lobisomem'] if nu and quer != N else []) + ['Seguem em Dente de Prova', 'obra da sua mão, e não mais de Ze']; sai = [velha] if quer == M else ['o núcleo do lobisomem'] if quer == N else []
                    linha = next((l for l in x.splitlines() if 'Seguem em Dente de Prova' in l), ''); corta = 'Perdeu-se para sempre' if onde == 'fim' else 'PERDE-SE para sempre'
                    if any(y not in linha.split(corta)[0] for y in fica[:-1]) or fica[-1] not in linha or any(y not in linha.partition(corta)[2] for y in sai) or bool(sai) != (corta in linha): ruim.append((caso, onde, 'não diz', fica, sai, linha or x[-300:]))
    confere(not ruim and min(n.values()) >= 6, f'F26a o reforço de peça que já tem matéria ou núcleo, por comando: {n}; o que seguia seguiu campo a campo, e o que se perde está dito, pelo nome, no `pede`, ao abrir e no fim: {ruim[:2]}')


def f26b():
    """A MATRIZ: uma peça com todos os campos cheios × toda obra que mexe em peça pronta: só muda o que essa obra muda"""
    import encanto, forja_saga as S; ruim = []; feitas = []; forja_ = F.ef_nome('gume').lower().split()
    couro = lambda ate, serve: next(x for x, r in sorted(TM.MATERIAL.items()) if r['base'] == 'couro' and r['cat'] <= ate and r['de'] != 'liga' and serve(r['essencia'])); oposto = TE.OPOSTA.get(TM.MATERIAL[NM23[3]]['essencia'])
    casos = [('gravação', 'arma', 5, encanto, lambda i: ['gravar', i, 'prender', f'nucleo={NM23[5]}', 'blocos=0'], ()), ('runa', 'ferramenta', 3, encanto, lambda i: ['runa', i, 'afinada', f'nucleo={NM23[3]}', 'blocos=0'], ()),
             ('ajuste', 'arma', 3, oficio, lambda i: ['ajustar', i, 'troca=medida', 'blocos=0'], ()), ('conserto', 'arma', 3, oficio, lambda i: ['consertar', i], ('dur',)), ('conserto', 'armadura', 3, oficio, lambda i: ['consertar', i, 'pago'], ('dur',)),
             ('bainha', 'arma', 3, F, lambda i: ['faz', 'bainha', i, f"mat={couro(2, lambda e: e == 'terra')}"], ('sem_bainha', couro(2, lambda e: e == 'terra'))), ('avesso', 'armadura', 3, F, lambda i: ['faz', 'avesso', i, f'mat={couro(3, lambda e: e == oposto)}'], ('mat', couro(3, lambda e: e == oposto))),
             ('reforja', 'arma', 3, F, lambda i: ['cresce', i, 'reforja', *forja_, 'em', 'machado', 'sim'], ())]
    for nome, tipo, cat, mod, args, prep in casos:
        E = _mundo26(); i = _cheia26(E, tipo, cat)
        if 'dur' in prep: da(E, ['item', i, 'dur', 'soma', -20])
        if 'sem_bainha' in prep: da(E, F.poe(f'peca/{i}.bainha', None))
        if len(prep) == 2: da(E, *materiais.ensina_ef(E, 'eu', prep[1], trato=True), ['pessoa', 'eu', 'carga.' + materiais.chave(prep[1]), 'soma', 6])
        a = _foto26(E, i); ok, t, t2, E = _fim26(E, mod, args(i))
        if not ok: ruim.append((nome, tipo, 'não fez', t[:300], t2[:300])); continue
        novo = i if i in E['itens']['itens'] else f"i{E['itens']['seq']:04d}"; b = _foto26(E, novo); d = _muda26(a, b); feitas.append(nome)
        if d - MUDA26[nome] or not d or b['historia'][:2] != a['historia'] or estado.valida(E): ruim.append((nome, tipo, 'mudou calado', {k: (a.get(k), b.get(k)) for k in d - MUDA26[nome]}, estado.valida(E)[:1]))
        if nome == 'reforja' and not all(x in t for x in ('sem Gume', 'o laço vai a zero', 'a bainha se perde')): ruim.append((nome, 'não diz antes', t))
    # o ajuste que tomaria a medida de outra pessoa pede a palavra, e diz de quem
    E = _mundo26(); i = _cheia26(E, 'arma', 3); estado.grava(E); s0 = json.dumps(E['itens'], sort_keys=True, default=str); ok, t, E = _cmd(oficio, ['ajustar', i])
    if ok or 'o sob medida de Nina' not in t or 'troca=medida' not in t or json.dumps(E['itens'], sort_keys=True, default=str) != s0: ruim.append(('ajuste', 'tomou a medida calado', t[:300]))
    # a gravação que falha feio em peça já maldita não troca a maldição dela
    E = _mundo26(); i = _cheia26(E, 'arma', 5); estado.grava(E); ok, t, E = _cmd(encanto, ['gravar', i, 'prender', f'nucleo={NM23[5]}', 'blocos=0']); oid = sorted(E['itens']['obras'])[0]; _poe_bloco(E, oid, E['itens']['obras'][oid]['pede'] - 1); E['gente']['eu']['maestria']['encanto'] = 1; estado.grava(E); dado = secrets.randbelow; secrets.randbelow = lambda n: 0
    try: ok, t, E = _cmd(oficio, ['continua', oid])
    finally: secrets.randbelow = dado
    if (E['itens']['itens'][i].get('maldita') or {}).get('nome') != 'a de prova' or 'FALHOU POR' in t and 'segue com a maldição que tinha' not in t or 'FALHOU POR' not in t: ruim.append(('gravação', 'a maldição', t[-400:]))
    # a peça que muda de categoria sem obra: a saga e o dia que faltava
    E = _mundo26(); i = _cheia26(E, 'arma', 4); da(E, ['item', i, 'teto_efeitos', 'poe', O.efeitos_max(4) + 1]); a = _foto26(E, i); novo, ef = S.troca_peca(E, i, lambda x: x.update(cat=6)); da(E, *ef); b = _foto26(E, novo); feitas.append('saga')
    if (d := _muda26(a, b) - MUDA26['saga']) or b['teto_efeitos'] != O.efeitos_max(6) + 1 or estado.valida(E): ruim.append(('saga', d, b['teto_efeitos'], estado.valida(E)[:1]))
    E = _mundo26(); i = _cheia26(E, 'arma', 3); da(E, ['item', i, 'teto_efeitos', 'poe', O.efeitos_max(3) + 1]); E['mundo']['oculto']['peca/' + i]['tardia'] = dict(dia=3, alvo=4); a = _foto26(E, i); F._tarde(E, i); E['relogio']['dia'] = 5; F._tarde(E, i); b = _foto26(E, f"i{E['itens']['seq']:04d}"); feitas.append('dia')
    if (d := _muda26(a, b) - MUDA26['dia']) or b['cat'] != 4 or b.get('teto_efeitos') != O.efeitos_max(4) + 1 or estado.valida(E): ruim.append(('dia', d, estado.valida(E)[:1]))
    # a herança: só o laço, e só o que a tela diz
    for modo in ('guardar', 'tomar'):
        E = _mundo26(); i = _cheia26(E, 'arma', 3); da(E, ['pessoa', 'ze', 'marca.laco', 'poe', {i: dict(n=20, grau=2, forte=1)}], ['pessoa', 'eu', 'marca.laco', 'poe', {}], ['pessoa', 'ze', 'estado', 'poe', 'morto']); a = _foto26(E, i); estado.grava(E); ok0, t0, _ = _cmd(F, ['cresce', i]); ok, t, E = _cmd(F, ['cresce', i, 'herda', modo]); feitas.append('herança')
        if not ok or 'guardar' not in t0 or 'laço' not in t or (d := _muda26(a, _foto26(E, i)) - {'laco_eu', 'oc.herdada', 'oc.luto', 'historia'}) or estado.valida(E): ruim.append(('herança', modo, ok, t[:200]))
    confere(not ruim and len(feitas) == len(casos) + 4, f'F26b a matriz, {len(feitas)} obras em peça com todos os campos cheios ({", ".join(dict.fromkeys(feitas))}): só muda o que a obra diz: {ruim[:2]}')


def f26c():
    """a volta do reforço: o foco na mesa de runas; a peça a que arrancaram o núcleo; a obra de antes, aberta sem a palavra; a mesma matéria; a de duas matérias; o casamento por cima do núcleo; a palavra fora do lugar"""
    import encanto, nucleos_mundo as NM; ruim = []; r_ = lambda E, *a: _fim26(E, oficio, ['forjar', 'arma', 'espada', *a, 'blocos=0'])
    E = _mundo26(); i = _cheia26(E, 'foco', 3, False, True); nid = nucleo(E, 4, de='grifo'); p = E['gente']['eu']; pc = oficio.molde('foco', 'Único', None, forma='varinha')
    for k, q in oficio.materia_da_obra(E, 'eu', pc).items(): p['carga'][k] = p['carga'].get(k, 0) + q + 5
    estado.grava(E); ok, t, E2 = _cmd(encanto, ['fazer', 'foco', 'varinha', T.CATS[4], f'nucleo={nid}', f'reforca={i}', 'blocos=0'])
    if ok or 'já traz o núcleo do lobisomem' not in t: ruim.append(('foco', 'o núcleo de fora entrou', t[:300]))
    a = _foto26(E, i); estado.grava(E); ok, t, E2 = _cmd(encanto, ['fazer', 'foco', 'varinha', T.CATS[4], f'reforca={i}', 'blocos=0'])
    if ok or 'pede matéria de nome da categoria' not in t or E2['itens'].get('obras'): ruim.append(('foco', 'o reforço abriu sem pagar a porta', ok, t[:300]))
    ok, t, t2, E = _fim26(E, encanto, ['fazer', 'foco', 'varinha', T.CATS[4], f'materia={NM23[4]}', 'trato=a', f'reforca={i}', 'blocos=0']); novo = f"i{E['itens']['seq']:04d}"
    if not ok or i in E['itens']['itens'] or (d := _muda26(a, _foto26(E, novo)) - MUDA26['reforço'] - {'materia_de', 'trato', 'oc.mao'}) or E['itens']['itens'][novo].get('materia_de') != NM23[4] or 'o núcleo do lobisomem' not in t or 'o núcleo do lobisomem' not in t2: ruim.append(('foco', 'não seguiu', ok, d, t[-300:], t2[-300:]))
    E = _mundo26(); i = _cheia26(E, 'arma', 3); nid = nucleo(E, 4, de='grifo'); da(E, F.poe(f'peca/{i}.mudo', 1), F.poe(f'peca/{i}.vontade', None)); ok, t, t2, E = r_(E, T.CATS[4], f'nucleo={nid}', f'reforca={i}'); novo = f"i{E['itens']['seq']:04d}"
    if not ok or E['itens']['itens'][novo]['nucleo_de'] != 'grifo' or 'mudo' in F.pm(E, novo) or E['itens']['itens'][novo]['materia_de'] != NM23[3] or 'lobisomem' in t + t2: ruim.append(('o arrancado', ok, t[-300:]))
    E = _mundo26(); i = _cheia26(E, 'arma', 3); nid = nucleo(E, 4, de='grifo'); estado.grava(E); ok, t, E = _cmd(oficio, ['forjar', 'arma', 'espada', T.CATS[4], f'nucleo={nid}', 'troca=nucleo', f'reforca={i}', 'blocos=0']); oid = sorted(E['itens']['obras'])[0]; o = E['itens']['obras'][oid]; o['peca'].pop('troca')
    a = _foto26(E, i); o['apuros'] = [['-', '-']] * 3; _poe_bloco(E, oid, o['pede'] - 1); dado = secrets.randbelow; secrets.randbelow = lambda n: max(0, n - 2); estado.grava(E)
    try: ok, t, E = _cmd(oficio, ['continua', oid])
    finally: secrets.randbelow = dado
    novo = f"i{E['itens']['seq']:04d}"
    if not ok or _muda26(a, _foto26(E, novo)) - MUDA26['reforço'] or nid not in E['itens']['itens'] or 'não chegou a entrar' not in t: ruim.append(('a de antes, sem a palavra', t[-600:]))
    E = _mundo26(); i = _cheia26(E, 'arma', 3, True, False); da(E, ['item', i, 'some']); it = dict(P.item('arma', 3, familia='espada', dono='eu'), nome='Dente de Prova', materia_de=NM23[4], trato=dict(l='a', d=2)); da(E, ['item', 'nasce', it]); i = f"i{E['itens']['seq']:04d}"; da(E, F.poe(f'peca/{i}', dict(assobia=True)), ['pessoa', 'eu', 'marca.laco', 'poe', {i: dict(n=40, grau=3, forte=3)}])
    ok, t, t2, E = r_(E, T.CATS[4], f'materia={NM23[4]}', 'trato=a', f'reforca={i}'); novo = f"i{E['itens']['seq']:04d}"
    if not ok or E['itens']['itens'][novo].get('trato') != dict(l='a', d=2) or not F.pm(E, novo).get('assobia') or 'PERDE-SE' in t: ruim.append(('a mesma matéria', ok, t[-300:]))
    E = _mundo26(); i = _cheia26(E, 'arma', 3, True, False); da(E, ['item', i, 'some']); it = dict(P.item('arma', 3, familia='espada', dono='eu'), nome='Dente de Prova', materia_de=NM23[3], trato=dict(l='a', d=1), liga='casa-oposta', liga_de=['fome', 'vento'], defeito_de=NM23[3]); da(E, ['item', 'nasce', it]); i = f"i{E['itens']['seq']:04d}"; da(E, ['pessoa', 'eu', 'marca.laco', 'poe', {i: dict(n=40, grau=3, forte=3)}]); nid = nucleo(E, 4, de='grifo')
    ok, t, _, _ = r_(copy.deepcopy(E), T.CATS[4], f'nucleo={nid}', f'reforca={i}')
    if ok or 'duas matérias casadas' not in t: ruim.append(('casada e núcleo', t[:300]))
    ok, t, t2, E = r_(E, T.CATS[4], f'materia={NM23[4]}', 'trato=a', 'troca=materia', f'reforca={i}'); novo = f"i{E['itens']['seq']:04d}"
    if not ok or E['itens']['itens'][novo].get('liga') or 'a segunda matéria casada com ela' not in t: ruim.append(('casada, troca', ok, t[-300:]))
    for a in ([f'nucleo={nid}', 'troca=nucleo'], ['troca=tudo', f'reforca={novo}'], [f'materia={NM23[4]}', 'trato=a', 'troca=materia']):
        ok, t, _, _ = r_(copy.deepcopy(E), T.CATS[5], *a)
        if ok or 'troca=' not in t or 'Nada mudou' not in t: ruim.append(('a palavra fora do lugar', a, t[:200]))
    # o núcleo que já lhe arrancaram não volta pela outra porta
    if F.tem_nucleo(E, dict(id=novo, nucleo_de=None)): ruim.append('tem_nucleo')
    confere(not ruim, f'F26c o foco, o núcleo arrancado, a obra de antes, a mesma matéria, a casada, a palavra fora do lugar: {ruim[:2]}')


def f26d():
    """a obra de duas oficinas com o núcleo que desfaz bloco: a metade que espera a outra oficina não se desfaz, e toda recusa de `leva` diz a saída; a outra metade de quem morreu no meio; as frases"""
    ruim = []; duas = [n for n, r in sorted(TM.MATERIAL.items()) if r['base'] == 'metal' and any((r['trato'] or {}).get(s, ('', {}))[1].get('pede', {}).get('duas_oficinas') for s in 'ab')]
    for nm in duas:
        s = next(s for s in 'ab' if TM.MATERIAL[nm]['trato'][s][1].get('pede', {}).get('duas_oficinas'))
        for dias in (1, 2, 5, 40):
            E = _mundo26(); da(E, *materiais.ensina_ef(E, 'eu', nm, trato=True), ['pessoa', 'eu', 'carga.' + materiais.chave(nm), 'soma', 20]); cat = TM.MATERIAL[nm]['cat']; nid = nucleo(E, cat, de='hidra'); estado.grava(E)
            ok, t, E = _cmd(oficio, ['forjar', 'arma', 'espada', T.CATS[cat], f'materia={nm}', f'trato={s}', f'nucleo={nid}', 'blocos=0'])
            if not ok: ruim.append((nm, 'não abre', t[:300])); break
            oid = sorted(E['itens']['obras'])[0]; o = E['itens']['obras'][oid]; meio = o['pede'] // 2; o.update(blocos=meio, ult=E['relogio']['dia'], mat_ult=estado.agora(E), apuros=[['-', '-']] * 3); estado.grava(E); ok, t, E = _cmd(materiais, ['leva', oid])
            if ok or f'larga {oid}' not in t: ruim.append((nm, 'leva aqui mesmo', t))
            for _ in range(dias): E['relogio']['dia'] += 1; quieto(F.virada, E)
            if E['itens']['obras'][oid]['blocos'] != meio: ruim.append((nm, dias, 'desfez no caminho', E['itens']['obras'][oid]['blocos'], meio))
            E['gente']['eu']['lugar'] = 'longe'; estado.grava(E); ok, t, E = _cmd(materiais, ['leva', oid])
            if not ok: ruim.append((nm, dias, 'a outra oficina não a recebe', t)); continue
            for _ in range(3): E['relogio']['dia'] += 1; quieto(F.virada, E)
            if E['itens']['obras'][oid]['blocos'] >= meio: ruim.append((nm, dias, 'depois de levada, a parada volta a desfazer'))
        E['itens']['obras'][oid].update(blocos=meio - 2, mat_la=None, lugar='vila'); estado.grava(E); ok, t, E = _cmd(materiais, ['leva', oid])
        if ok or f'continua {oid}' not in t or f'larga {oid}' not in t: ruim.append((nm, 'a recusa sem saída', t))
    par = [(n, s) for n, r in sorted(TM.MATERIAL.items()) for s in 'ab' if r['trato'] and r['trato'][s][1].get('da', {}).get('marca') == 'par']; import materiais_defeito as X
    for n, s in par:
        for caso, quer in (('vivo', 'entrou em'), ('morto', 'morreu antes do fim'), ('sem peça', 'já não tem uma peça')):
            E = _mundo26(); da(E, ['item', 'nasce', P.item('arma', 1, familia='espada', dono='ze')], ['item', 'nasce', P.item('arma', 3, familia='espada', dono='eu')]); i = f"i{E['itens']['seq']:04d}"; j = f"i{E['itens']['seq'] - 1:04d}"; E['itens']['itens'][j]['uso'] = 'arma'
            if caso == 'morto': E['gente']['ze']['estado'] = 'morto'
            if caso == 'sem peça': E['itens']['itens'][j]['uso'] = None
            t = ' '.join(X.nasceu(E, 'eu', i, dict(id='o1', peca=dict(materia_de=n, trato=s, com='ze')), n, dict(marca='par')))
            if quer not in t or 'Ze' not in t or bool(F.pm(E, i).get('par')) != (caso == 'vivo'): ruim.append((n, caso, t))
    E, oid, nid, _, _ = _obra24(3, 'na-mao'); E['gente']['ze']['estado'] = 'morto'; estado.grava(E); ok, t, E = _cmd(oficio, ['continua', oid, 'assenta=frio'])
    if not ok or 'da Épica' not in t or 'da épica' in t: ruim.append(('a frase do frio', t[:300]))
    for cat in (4, 5):
        E = _mundo26(); nid = nucleo(E, cat, de='grifo'); ok, t, t2, E = _fim26(E, oficio, ['forjar', 'arma', 'espada', T.CATS[cat], f'materia={NM23[cat]}', *_trato23(cat), f'nucleo={nid}', 'assenta=frio', 'blocos=0']); h = ' '.join(E['itens']['itens'][f"i{E['itens']['seq']:04d}"]['historia'])
        if estado.nome_bem(materiais.chave(NM23[cat]), E['gente']['eu']) not in h or 'matéria Rara' in h or f'núcleo {T.CATS[cat]}' not in h: ruim.append((cat, 'a história', h[:300]))
    confere(not ruim and duas and par, f'F26d duas oficinas e a hidra ({len(duas)} matéria(s), 1 a 40 dias de estrada): {len(par)} jeito(s) de par, com o vivo, o morto e o que já não tem peça; as frases: {ruim[:2]}')


def f26(): f26a(); f26b(); f26c(); f26d()


FORMAS27 = {      # a forma: (o módulo, os argumentos antes da categoria, onde se diz a matéria, o que se poria na peça para saber se a matéria entra, a peça que tem de existir)
    'espada': ('oficio', ['forjar', 'arma', 'espada'], 'materia', dict(tipo='arma', familia='espada'), None), 'malha': ('oficio', ['forjar', 'armadura', 'malha'], 'materia', dict(tipo='armadura', material='malha'), None),
    'gibão de couro': ('oficio', ['forjar', 'armadura', 'couro'], 'materia', dict(tipo='armadura', material='couro'), None), 'escudo': ('oficio', ['forjar', 'escudo'], 'materia', dict(tipo='escudo'), None),
    'ferramenta': ('oficio', ['forjar', 'ferramenta', 'martelo'], 'materia', dict(tipo='ferramenta', forma='martelo'), None),
    'foco': ('encanto', ['fazer', 'foco', 'varinha'], 'materia', dict(tipo='foco', forma='varinha'), None), 'foco pelo oficio.py': ('oficio', ['forjar', 'foco', 'cajado'], 'materia', dict(tipo='foco', forma='cajado'), None),
    'amuleto': ('encanto', ['fazer', 'amuleto'], 'materia', dict(tipo='amuleto'), None),
    'leva de cura': ('alquimia', ['fazer', 'cura'], 'nucleo', 'erva', None), 'leva de sangue': ('alquimia', ['fazer', 'elixir', 'de', 'sangue'], 'nucleo', 'erva', None),
    'gravação': ('encanto', ['gravar', 'IID', 'prender'], 'nucleo', '*', dict(tipo='arma', familia='espada')), 'runa': ('encanto', ['runa', 'IID', 'afinada'], 'nucleo', '*', dict(tipo='ferramenta', forma='martelo')),
    'pedra de encanto': ('encanto', ['pedra', 'prender'], 'nucleo', '*', None),
    **{k: ('forja_alta', ['faz', k] + a, 'mat', b, p) for k, a, b, p in (('flechas', [], 'metal', None), ('gole', [], 'erva', None), ('bainha', ['IID'], 'couro', dict(tipo='arma', familia='espada')),
       ('avesso', ['IID'], 'oposta', dict(tipo='armadura', material='malha', materia_de='azougue-velho')), ('tambor', [], 'pele', None), ('tregua', ['ze'], 'essência', None))}}
PAGAS27 = ('sem nada', 'comum', 'de nome, certa', 'de nome, abaixo', 'núcleo', 'núcleo abaixo')


def porta27(E, forma, cat, paga):
    """(o módulo, os argumentos) do comando que abre a obra desta forma e categoria, pagando assim, com o que é preciso já na mão; None se não há como pagar assim. Só usa o que já existia antes da área"""
    mod, pre, onde, serve, tem = FORMAS27[forma]; p = E['gente']['eu']; ef = []; faz = pre[0] == 'faz'
    if tem: ef.append(['item', 'nasce', dict(P.item(tem['tipo'], cat if not faz else 3, dono='eu', **{k: v for k, v in tem.items() if k not in ('tipo', 'materia_de')}), **{k: v for k, v in tem.items() if k == 'materia_de'})])
    c = cat - 1 if 'abaixo' in paga else cat; diz = []
    if 'de nome' in paga:
        cabe = lambda n, r: r['cat'] == c and n not in TM.SO_SAGA and (materiais.nega(dict(serve, cat=c), n) is None if isinstance(serve, dict) else serve == '*' or r['base'] == serve or serve == 'pele' and r['base'] == 'couro' and r.get('tira') or serve == 'erva' and r['base'] == 'peçonha' or serve == 'essência' and r['essencia'] in ('elo', 'vida', 'sal') or serve == 'oposta' and r['base'] in ('couro', 'erva') and r['essencia'] == TE.OPOSTA[TM.MATERIAL['azougue-velho']['essencia']])
        livre = lambda r: next((s for s in 'ab' if r['trato'] and not (r['trato'][s][1].get('pede') or {}).keys() - {'seguido', 'calado', 'ultimo'} and not (r['trato'][s][1].get('custa') or {}).keys() & {'pecas_raras', 'bigorna', 'encanto', 'anos'} and not (r['trato'][s][1].get('da') or {}).keys() & {'escolhe', 'marca'}), None)
        n = next((n for n, r in sorted(TM.MATERIAL.items(), key=lambda x: x[0]) if cabe(n, r) and (onde != 'materia' or not r['trato'] or livre(r))), None)
        if not n: return None
        ef += materiais.ensina_ef(E, 'eu', n, trato=True) + [['pessoa', 'eu', 'carga.' + materiais.chave(n), 'soma', 9]]; diz = [f'{onde}={n}'] + ([f'trato={livre(TM.MATERIAL[n])}'] if onde == 'materia' and TM.MATERIAL[n]['trato'] else [])
    elif paga == 'comum': diz = [f"{onde}={'couro' if serve in ('couro', 'pele') else 'erva' if serve in ('erva', 'essência') else 'metal'}"]
    elif 'núcleo' in paga: ef.append(['item', 'nasce', dict(tipo='nucleo', cat=c, nome=f'Núcleo {T.CATS[c]} de prova', dur=[1, 1], dono='eu', onde=None, de='lobisomem', historia=[])]); diz = ['mat=IDN' if faz else 'nucleo=IDN']
    seq = E['itens']['seq'] + bool(tem); estado.aplica(E, 'gera', ef, onde='vila', texto='a prova') if ef else None; iid, idn = f'i{seq:04d}', f"i{E['itens']['seq']:04d}"
    p = E['gente']['eu']; p.setdefault('carga', {})
    for k in ('metal', 'madeira', 'couro', 'erva', 'osso', 'peçonha'):
        for j in range(3): p['carga'][f'{k}:{j}'] = 300
    p['carga'].update(comida=300, lenha=300, sal=300); p['carga']['carvão'] = 300
    return mod, [a.replace('IID', iid) for a in pre] + ([] if faz or tem and mod == 'encanto' else [T.CATS[cat]]) + [d.replace('IDN', idn) for d in diz] + (['sim'] if faz else ['blocos=0'])


def f27():
    """A MATRIZ DA PORTA: da Épica à Lendária, matéria de nome da categoria ou núcleo dela; na Mítica, só o núcleo; nunca a matéria comum sozinha, nem a de uma categoria abaixo, em ofício nenhum"""
    import importlib; base = _mundo26(); base['itens']['itens'] = {k: v for k, v in base['itens']['itens'].items() if v['tipo'] != 'nucleo'}; ruim = []; abertas = fechadas = 0; p = base['gente']['eu']; p['carga'] = {}; (p.get('marca') or {}).pop('caderno', None)
    MIUDA = {'flechas', 'gole', 'bainha', 'avesso', 'tambor', 'tregua'}      # pagam sempre com matéria de nome, e a categoria delas é a da matéria dita
    for f in FORMAS27:
        for cat in range(2, 7):
            for paga in PAGAS27:
                E = copy.deepcopy(base); cmd = porta27(E, f, cat, paga)
                if not cmd: continue
                estado.grava(E); era = json.dumps(E['gente']['eu'].get('carga'), sort_keys=True); ok, t, E2 = _cmd(importlib.import_module(cmd[0]), cmd[1])
                if f in MIUDA: quer = 'de nome' in paga
                elif f == 'pedra de encanto': quer = cat == 2 and paga == 'sem nada'
                elif cat == 2: quer = f == 'gravação' or paga == 'sem nada' and f != 'leva de sangue' or paga == 'de nome, certa' and FORMAS27[f][2] == 'materia'
                elif cat == 6: quer = f in ('gravação', 'runa') and paga == 'núcleo'
                else: quer = paga in ('de nome, certa', 'núcleo')
                abertas += ok; fechadas += not ok
                if ok != quer: ruim.append((f, cat, paga, 'abre' if ok else 'não abre', t[:160]))
                elif not ok and ('ada mudou' not in t or E2['itens'].get('obras') or json.dumps(E2['gente']['eu'].get('carga'), sort_keys=True) != era): ruim.append((f, cat, paga, 'recusou e mexeu, ou não disse', t[:160]))
                elif not ok and 3 <= cat <= 5 and paga == 'sem nada' and f not in MIUDA | {'pedra de encanto'} and not ('matéria de nome' in t and 'núcleo' in t): ruim.append((f, cat, 'a recusa não diz as duas portas', t[:160]))
                elif ok and 3 <= cat <= 5 and f not in MIUDA:
                    o = next(iter(E2['itens']['obras'].values())); nome = any(TM.MATERIAL.get(k.partition(':')[0], {}).get('cat') == cat for k in o['materia'])
                    if nome != (paga == 'de nome, certa') or bool(o.get('nucleo')) != (paga == 'núcleo'): ruim.append((f, cat, paga, 'abriu e não levou o que pagou', o['materia'], o.get('nucleo')))
    confere(not ruim and abertas > 100, f'F27 a porta: {len(FORMAS27)} formas × Rara a Mítica × {len(PAGAS27)} pagamentos ({abertas} abrem, {fechadas} recusam): {ruim[:3]}')


def f28():
    """A MATRIZ DO GASTO: tudo o que gasta uma peça sua × a peça livre, num ajuste, numa gravação, num reforço, na bancada de outro: a presa não se oferece nem se gasta"""
    import encanto, reacoes, nucleos_mundo as NM, unica_oficio, reinos, reinos_cidades, reinos_leis, casos, lacos_var, terras; ruim = []; n = 0
    diz_presa = lambda t: 'uma peça só vai a uma obra de cada vez' in t
    def tenta(f, *a, **k):
        try: return str(quieto(f, *a, **k))
        except SystemExit as x: return str(x)
        except Exception as x: return f'(quebrou adiante: {x!r})'
    for caso in ('livre', 'ajuste', 'gravação', 'reforço', 'encomenda'):
        E = _mundo26(); da(E, *materiais.ensina_ef(E, 'eu', 'ouro-dormido', trato=True), *materiais.ensina_ef(E, 'eu', 'lírio-cego', trato=True), ['pessoa', 'eu', 'carga.' + materiais.chave('ouro-dormido'), 'soma', 5], ['pessoa', 'eu', 'carga.' + materiais.chave('lírio-cego'), 'soma', 5])
        da(E, *[['item', 'nasce', dict(P.item('arma', 2, familia='espada', dono='eu'), nome=f'Rara {j}', feito_por='eu', efeitos=[dict(chave='gume')])] for j in 'abcd']); ids = [f"i{E['itens']['seq'] - j:04d}" for j in (3, 2, 1, 0)]; x = ids[0]; E['gente']['eu']['carga']['osso:2'] = 50; estado.grava(E)
        if caso == 'ajuste': ok, t, E = _cmd(oficio, ['ajustar', x, 'blocos=0'])
        elif caso == 'gravação': ok, t, E = _cmd(encanto, ['gravar', x, 'prender', 'blocos=0'])
        elif caso == 'reforço': da(E, ['pessoa', 'eu', 'marca.laco', 'poe', {x: dict(n=40, grau=3, forte=3)}]); estado.grava(E); ok, t, E = _cmd(oficio, ['forjar', 'arma', 'espada', T.CATS[3], f'materia={NM23[3]}', 'trato=a', f'reforca={x}', 'blocos=0'])
        else: ok, t = True, ''; da(E, F.poe(f'peca/{x}', dict(com='ze'))) if caso == 'encomenda' else None; estado.grava(E)
        if not ok or caso not in ('livre', 'encomenda') and not F.obra_na_peca(E, x): ruim.append((caso, 'o caso não se armou', t[:200])); continue
        presa = caso != 'livre'; gasta = ['forjar', 'arma', 'espada', T.CATS[5], 'materia=ouro-dormido', 'trato=a']
        # o ouro dormido come três peças Raras: a lista das que servem, a presa dita, e as livres
        ok, t, _ = _cmd(oficio, gasta + ['blocos=0']); serve = t.partition('(servem:')[2]
        if ok or ids[1] not in serve or (x in serve) == presa: ruim.append((caso, 'a lista do gasta=', t[:300]))
        ok, t, E2 = _cmd(oficio, gasta + ['gasta=' + ','.join(ids[:3]), 'blocos=0'])
        if ok == presa or presa and (not diz_presa(t) or 'Nada mudou' not in t): ruim.append((caso, 'gasta= com ela', ok, t[:300]))
        estado.grava(E); ok, t, E2 = _cmd(oficio, gasta + ['gasta=' + ','.join(ids[1:]), 'blocos=0']); oid = max(E2['itens'].get('obras') or {'-': 0}); so = E2['itens']['obras'].get(oid) or {}
        if not ok or any(i in E2['itens']['itens'] for i in ids[1:]) or x not in E2['itens']['itens']: ruim.append((caso, 'gasta= com as livres', ok, t[:300]))
        else:
            ok, t, E2 = _cmd(oficio, ['larga', oid])
            if not ok or 'não volta' not in t or not all(i in t for i in ids[1:]): ruim.append((caso, 'largar não diz as peças que não voltam', t[:300]))
        n += 4
        # a peça de cujo encanto o lírio se serve
        E1 = copy.deepcopy(E); E1['itens']['itens'][x]['encantos'] = [dict(feitico='afugentar', grau=1, dia=1, de='ze')]
        if bool(materiais._encantada(E1, 'eu')) == presa: ruim.append((caso, 'o encanto que o lírio come'))
        # as outras bocas: cada uma recusa a presa pela mesma frase, e a livre não ouve isso
        da(E1, ['item', 'nasce', dict(P.item('arma', 5, familia='espada', dono='eu'), materia_de='ouro-dormido', trato=dict(l='b', d=1))]); ouro = f"i{E1['itens']['seq']:04d}"; I = E1['itens']['itens']; da(E1, ['item', 'nasce', dict(P.item('arma', 3, familia='espada', dono='eu'), nucleo_de='lobisomem', nucleo_cat=3)]); viva = f"i{E1['itens']['seq']:04d}"
        import materiais_defeito as MD; velho = nucleos.quer_de; nucleos.quer_de = lambda k: 'encanto'
        try: boca = {'o núcleo que come encanto': tenta(NM.alimenta, copy.deepcopy(E1), 'eu', viva, x)}
        finally: nucleos.quer_de = velho
        boca.update({'o ouro dormido na mão': tenta(MD.cuida, copy.deepcopy(E1), 'eu', ouro, da=x), 'o enxerto, de': str(reacoes._enxerto_erro(E1, 'eu', I[x], I[ids[1]])), 'o enxerto, para': str(reacoes._enxerto_erro(E1, 'eu', I[ids[1]], I[x])),
                     'derreter': tenta(unica_oficio._derrete, copy.deepcopy(E1), 'eu', 'volta_ao_fogo', dict(materia_volta=.5), alvo=x), 'o Monte': tenta(reinos_cidades.escoria, copy.deepcopy(E1), 'eu', [x], 'vila'), 'a parede de Grundar': tenta(reinos_leis._peca, copy.deepcopy(E1), x, 'eu', sai=True),
                     'a peça que o laço pede': tenta(lacos_var._cobra_custo, copy.deepcopy(E1), 'eu', 'ze', dict(peca='some'), dict(peca=x)), 'quebrar na Terra Calada': tenta(terras._peca_calada, copy.deepcopy(E1), 'eu', dict(lid='vila'), 'quebrar', [x], {})})
        for k, t in boca.items():
            n += 1
            if diz_presa(t) != presa: ruim.append((caso, k, t[:200]))
        if (casos._obra_do_rumo(E1, 'eu', 2, 'ze', x) == x) == presa: ruim.append((caso, 'o rumo do caso'))
    # o reforço que não se come a si mesmo
    E = _mundo26(); da(E, *materiais.ensina_ef(E, 'eu', 'ouro-dormido', trato=True), ['pessoa', 'eu', 'carga.' + materiais.chave('ouro-dormido'), 'soma', 5], *[['item', 'nasce', P.item('arma', 2, familia='espada', dono='eu')] for _ in 'abc']); ids = [f"i{E['itens']['seq'] - j:04d}" for j in (2, 1, 0)]
    da(E, ['pessoa', 'eu', 'marca.laco', 'poe', {ids[0]: dict(n=40, grau=3, forte=3)}]); estado.grava(E)
    for a in ([], ['gasta=' + ','.join(ids)]):
        ok, t, E2 = _cmd(oficio, ['forjar', 'arma', 'espada', T.CATS[5], 'materia=ouro-dormido', 'trato=a', f'reforca={ids[0]}', *a, 'blocos=0'])
        if ok or ids[0] in t.partition('servem:')[2] or a and 'a peça que o reforço pega' not in t: ruim.append(('a própria peça do reforço', a, t[:300]))
    # o pedido cuja peça sumiu: o sinal e a matéria, antes e depois da virada
    for some in (True, False):
        E = _mundo26(); da(E, ['item', 'nasce', dict(P.item('arma', 3, familia='espada', dono='eu'), nome='Dente')]); i = f"i{E['itens']['seq']:04d}"; m = next(x for x, r in sorted(TM.MATERIAL.items()) if r['base'] == 'couro' and r['cat'] == 1)
        da(E, *materiais.ensina_ef(E, 'eu', m, trato=True), ['pessoa', 'eu', 'carga.' + materiais.chave(m), 'soma', 6]); E['gente']['ze']['maestria']['couro'] = 8; estado.grava(E); ok, t, E = _cmd(F, ['manda', 'ze', 'bainha', i, f'mat={m}', 'sim'])
        if not ok: ruim.append(('a encomenda não abriu', t[:300])); continue
        v = F.oc(E)[next(k for k in F.oc(E) if str(k).startswith('pedido/'))]; da(E, ['item', i, 'some'] if some else ['item', i, 'dono', 'poe', 'nina'])
        for vira in (False, True):
            if vira: E['relogio']['dia'] += 1; quieto(F.virada, E)
            estado.grava(E); ok, t, E = _cmd(F, ['manda', 'ze', 'busca'])
            if ok or 'Dente' not in t or estado.nome_bem(materiais.chave(m), E['gente']['eu']) not in t or str(v['preco'] - v['resta']) not in t or 'prata' not in t: ruim.append(('o pedido cuja peça sumiu', some, vira, t[:300]))
    confere(not ruim and n > 50, f'F28 a peça que se gasta × obra e encomenda ({n} casas), a peça do reforço, a que sumiu na mão de outro: {ruim[:3]}')


def f29(N=300):
    """a chance que se diz ao abrir é a que o dado rola: o foco com o jeito que soma, a leva, a gravação, a runa; o que se abre sem blocos= só abre; e as frases"""
    import encanto, alquimia, re; ruim = []; ditos = {}
    soma = next((n, s) for n, r in sorted(TM.MATERIAL.items()) for s in 'ab' if r['cat'] == 3 and r['trato'] and (r['trato'][s][1].get('da') or {}).get('soma', 0) >= 4 and not set(r['trato'][s][1].get('pede') or {}) - {'seguido', 'calado'} and materiais.nega(dict(tipo='foco', forma='varinha', cat=3), n) is None)
    base = _mundo26(); da(base, *materiais.ensina_ef(base, 'eu', soma[0], trato=True), ['pessoa', 'eu', 'carga.' + materiais.chave(soma[0]), 'soma', 5], ['item', 'nasce', P.item('arma', 3, familia='espada', dono='eu')], ['item', 'nasce', P.item('ferramenta', 3, forma='martelo', dono='eu')]); s = base['itens']['seq']; arma, fer = f'i{s - 1:04d}', f'i{s:04d}'; base['gente']['eu']['carga'].update({'osso:2': 50})
    casos_ = {'foco': (encanto, ['fazer', 'foco', 'varinha', T.CATS[3], f'materia={soma[0]}', f'trato={soma[1]}'], r'sai Épica(?: ou acima)? (\d+)%'), 'leva': (alquimia, ['fazer', 'cura', T.CATS[3], f'nucleo={NM23[3]}'], r'acerta (\d+)%'),
              'gravação': (encanto, ['gravar', arma, 'prender', f'nucleo={NM23[3]}'], r'pega (\d+)% · sai um grau abaixo (\d+)%'), 'runa': (encanto, ['runa', fer, 'afinada', f'nucleo={NM23[3]}'], r'passa (\d+)%')}
    da(base, *materiais.ensina_ef(base, 'eu', 'chapéu-de-coveiro', trato=True), ['pessoa', 'eu', 'carga.' + materiais.chave('chapéu-de-coveiro'), 'soma', 3]); casos_['leva'][1][3] = 'nucleo=chapéu-de-coveiro'
    for k, (mod, args, acha) in casos_.items():
        E = copy.deepcopy(base); estado.grava(E); ok, t, E = _cmd(mod, args); m = re.search(acha, t.partition('Hoje: ')[2]); o = next(iter((E['itens'].get('obras') or {}).values()), {})
        if not ok or not m or o.get('blocos') or 'larga ' not in t: ruim.append((k, 'a abertura não diz a chance, ou trabalhou sem avisar', ok, o.get('blocos'), t[:500])); continue
        E['itens']['obras'][o['id']].update(blocos=o['pede'], apuros=[['-', '-']] * 3); certo = 0
        for _ in range(N):
            E2 = copy.deepcopy(E); quieto(oficio.remata, E2, o['id'])
            certo += {'foco': lambda: any(i not in E['itens']['itens'] and x['cat'] >= 3 for i, x in E2['itens']['itens'].items()), 'leva': lambda: any(i not in E['itens']['itens'] and x['cat'] == 3 for i, x in E2['itens']['itens'].items()),
                      'gravação': lambda: bool(E2['itens']['itens'][arma].get('encantos')), 'runa': lambda: any(e.get('chave') == 'afinada' for e in E2['itens']['itens'][fer].get('efeitos') or [])}[k]()
        ditos[k] = (sum(map(int, m.groups())), round(100 * certo / N))
        if abs(ditos[k][0] - ditos[k][1]) > 11: ruim.append((k, 'dito e rolado', ditos[k]))
    E = _mundo26(); c0 = F.conta_passar(E, 'eu', dict(quem='eu', tipo='forjar', oficio='encanto', cat=3, lugar='vila', peca=dict(tipo='foco', forma='varinha', cat=3))); c1 = F.conta_passar(E, 'eu', dict(quem='eu', tipo='forjar', oficio='encanto', cat=3, lugar='vila', peca=dict(tipo='foco', forma='varinha', cat=3, materia_de=soma[0], trato=soma[1])))
    q = TM.MATERIAL[soma[0]]['trato'][soma[1]][1]['da']['soma']
    if c1['soma'] - c0['soma'] != min(3, q // 4) or 'o jeito da matéria' not in oficio.diz_conta(c1): ruim.append(('o quarto do jeito', q, c0['soma'], c1['soma']))
    # as frases
    if any(' ' + materiais.cat_diz(n, 2) != ' ' + c for n, c in (('linho de jura', 'Raro'), ('boca-do-brejo', 'Rara'), ('ferro-semente', 'Raro'), ('barba do fundo', 'Rara'))): ruim.append('o gênero')
    if 'linho-de-jura' in TM.MATERIAL and '-' in TM.MATERIAL['linho-de-jura']['nome']: ruim.append('o linho mostra a chave')
    confere(not ruim, f'F29 a chance dita ao abrir e a rolada em {N}: {ditos}; o jeito que soma {q} dá +{min(3, q // 4)} no teste do foco; as frases: {ruim[:3]}')


def f30(N=45):
    """a varredura da mesa de runas e da botica, com gravação: pagamentos sorteados, a obra ao fim ou largada; nada quebra, nada é recusado pelo Livro, a prata não muda, e o que se perde foi dito num comando anterior"""
    import encanto, alquimia, collections; ruim = []; c = collections.Counter(); R = random.Random(f'{SEM}|f30'); v = R.choice
    for _ in range(N):
        E = _mundo26(); cat = v((3, 3, 4, 5)); forma = v(('foco', 'foco', 'amuleto', 'leva', 'gravação', 'runa', 'reforço')); i = None; alvo = min(5, max(4, cat)) if forma == 'reforço' else cat
        if forma in ('gravação', 'runa'): da(E, ['item', 'nasce', P.item('arma', cat, familia='espada', dono='eu') if forma == 'gravação' else P.item('ferramenta', cat, forma='martelo', dono='eu')]); i = f"i{E['itens']['seq']:04d}"
        if forma == 'reforço': i = _cheia26(E, 'foco', alvo - 1, v((0, 1)), v((0, 1)))
        nid = nucleo(E, v((alvo, alvo, max(3, alvo - 1))), de=v(('grifo', 'hidra', 'lobisomem', 'vampiro', 'serpe'))); nm = v([n for n, r in sorted(TM.MATERIAL.items()) if r['cat'] == v((alvo, alvo, alvo, alvo - 1)) and n not in TM.SO_SAGA] or [NM23[alvo]])
        da(E, *materiais.ensina_ef(E, 'eu', nm, trato=True), ['pessoa', 'eu', 'carga.' + materiais.chave(nm), 'soma', 5]); E['gente']['eu']['carga'].update({'osso:2': 90, 'peçonha:2': 90})
        cab = {'foco': ['fazer', 'foco', v(('varinha', 'cajado')), T.CATS[cat]], 'amuleto': ['fazer', 'amuleto', T.CATS[cat]], 'leva': ['fazer', v(('cura', 'mana')), T.CATS[cat]], 'gravação': ['gravar', i, 'prender'], 'runa': ['runa', i, 'afinada'], 'reforço': ['fazer', 'foco', 'varinha', T.CATS[alvo], f'reforca={i}']}[forma]
        solta = forma in ('leva', 'gravação', 'runa'); op = v(([], [f'nucleo={nm}'], [f'nucleo={nid}'], [f'nucleo={nid}']) if solta else ([], [f'materia={nm}'], [f'nucleo={nid}'], [f'materia={nm}', f'nucleo={nid}', *v(([], ['assenta=frio'], ['assenta=na-mao', 'com=ze']))], ['materia=metal']))
        if not solta and f'materia={nm}' in op: op = op + v(([], ['trato=a'], ['trato=b'], ['trato=a', 'com=nina'])) + (['tom=aviso'] if R.random() < .2 else []) + (['troca=' + v(('materia', 'nucleo'))] if forma == 'reforço' and R.random() < .4 else [])
        mod = alquimia if forma == 'leva' else encanto; estado.grava(E); prata = oficio.prata_do_mundo(E); antes = json.dumps(E['itens'], sort_keys=True, default=str); tudo = ''
        def roda(m, a):
            nonlocal E, tudo
            E['gente']['eu'].update(cansaco=0, fome=0, sono=0); estado.grava(E); era = {k: (x['nome'], x['tipo']) for k, x in E['itens']['itens'].items()}
            try: ok, t, E = _cmd(m, a)
            except Exception as x: ruim.append((a, repr(x))); return False, 'QUEBROU'
            c[a[0]] += 1
            if 'recusado, nada mudou' in t or estado.valida(E) or oficio.prata_do_mundo(E) != prata: ruim.append((a, 'o Livro ou a prata', t[:200], estado.valida(E)[:2]))
            for k, (n, tp) in era.items():
                if k not in E['itens']['itens'] and n not in tudo + (t if a[0] == 'continua' and tp == 'foco' else ''): ruim.append((a, 'some sem aviso num comando anterior', n, t[-300:]))
            tudo += t; return ok, t
        if not solta: roda(mod, ['pede'] + cab[1:] + op)
        ok, t = roda(mod, cab + op)
        if not ok:
            c['recusa'] += 1
            if json.dumps(E['itens'], sort_keys=True, default=str) != antes or 'ada mudou' not in t: ruim.append((cab, op, 'a recusa mexeu, ou não diz que nada mudou', t[:250]))
            continue
        oid = next(iter(E['itens']['obras'])); o = E['itens']['obras'][oid]; c['abre ' + forma] += 1
        if not op or o['blocos'] or ('Hoje' not in t and 'hoje' not in t) or '%' not in t or 'antes do primeiro bloco' not in t.lower(): ruim.append((cab, op, 'a abertura não avisa', t[:400]))
        if R.random() < .25:
            ok, t = roda(oficio, ['larga', oid]); c['largada'] += 1
            if not ok or any(E['gente']['eu']['carga'].get(k, 0) < q for k, q in o['materia'].items()) or o.get('nucleo') and o['nucleo'] not in E['itens']['itens']: ruim.append((cab, op, 'largar não devolve', t[:300]))
            continue
        for _k in range(9):
            o = E['itens']['obras'].get(oid)
            if not o: break
            if o['blocos'] < o['pede'] - 1: E['itens']['obras'][oid]['blocos'] = o['pede'] - 1
            E['itens']['obras'][oid]['apuros'] = [['-', '-']] * 3; _enche23(E); E['gente']['eu']['carga'].update({'osso:2': 90}); E['relogio']['dia'] = max(E['relogio']['dia'], o.get('espera_ate') or 0); prata = oficio.prata_do_mundo(E); ok, t = roda(oficio, ['continua', oid])
            if not ok:
                if 'outra oficina' in t: roda(oficio, ['larga', oid]); break
                E['relogio']['bloco'] = (E['relogio']['bloco'] + 1) % 6
        c['fim' if oid not in E['itens']['obras'] else 'espera a hora'] += 1
    confere(not ruim and c['fim'] >= N // 9, f'F30 a varredura da mesa de runas e da botica, {sum(c[k] for k in ("pede", "fazer", "gravar", "runa", "continua", "larga"))} comandos com gravação: {dict(c)}: {ruim[:2]}')


def f31():      # (variedade) os leves que sobraram: a porta solta só lista o núcleo que serve
    t = F.porta_nao(_mundo26(), 'eu', 5, None, None, solta=True) or ''
    confere('um núcleo' in t and '(nucleo=ID)' in t and 'Épico (i' not in t, f'F31 a porta solta diz o núcleo da categoria: {t[:200]}')


if __name__ == '__main__':
    print(f'semente={SEM}'); t0 = time.time()
    so = [a for a in sys.argv[1:] if a.startswith('f')]
    for f in (f1, f2, f3, f3b, f4, f5, f6, f8, f10, f11, f12, f13, f14, f15, f16, f17, f18, f19, f20, f21, f22, f23, f24, f25, f26, f27, f28, f29, f30, f31):
        if so and f.__name__ not in so: continue
        t = time.time(); dado_da_semente(f.__name__)
        try: f()
        except (Exception, SystemExit) as x:
            import traceback; traceback.print_exc(); confere(False, f'{f.__name__} quebrou: {x!r}')
    print(f'{len(FALHOU)} falha(s) em {time.time() - t0:.0f} s'); sys.exit(1 if FALHOU else 0)
