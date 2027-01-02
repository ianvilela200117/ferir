"""materiais_defeito.py — MOTOR 10, A ETAPA DA VARIEDADE, área 1: O QUE A MATÉRIA DE NOME COBRA, os seis vivos e o segundo poder (a tabela: tabelas_materiais.py; quem o importa e o chama é
materiais.py; a regra: projeto/etapa_variedade/regras/01_materiais.md). Cada defeito mora num só lugar, e o número dele passa pela dose da peça (0 calado, 0.5, 1, 2).

PARA AS OUTRAS ÁREAS:
  usou(S, f, ess)       (a 6) a lei desta essência agiu na mão de f: a peça se mostra a quem não a conhecia, e as que contam os usos contam
  sorte_agiu(S, f)      (a 6) a essência da sorte mexeu num dado de f: alguém paga
  salto(S, f, nx)       (a 5 e a 6) f vai saltar para a casa nx: devolve a casa em que ele cai
  sem_voz(f)            (a 5, a 7) ele não manda, não brada e não diz palavra de feitiço
  cala(S, f, nome), acorda_voz(S, f, nome)      a essência daquela peça dorme ou volta, no meio da luta"""
import math, sys
import tabelas_mundo as M, tabelas_essencias as TE, tabelas_materiais as TM
import essencias as ES, ganchos as G

MAT = TM.MATERIAL; VIVOS = TM.VIVOS


def _A(): import materiais; return materiais
def _L(): import luta; return luta


# ====================================================================================================== A CONTA
# UM PONTO SÓ: tudo o que uma matéria de nome tira do personagem (PV, prata, comida, Mana, durabilidade, sono, cansaço, a peça mesma), no dia, no bloco, no golpe, na obra e na estrada, passa por
# `cobrou`. É ela que soma por peça, manda dizer na tela do ato que fez o tempo andar (estado.grava chama `na_hora`) e deixa a linha na MESA até o fim do turno seguinte. A Novidade (materiais_mundo) fica
# na mesma lista. Mora no caderno do turno: turno['conta'] = [dict(n=o turno, p=a peça, nome, soma={o que: quanto}, dias=[...], novo={...} o que ainda não se disse) | dict(n, t=a frase da novidade, novo)]
DIZ_QUE = {'pv': 'PV', 'moedas': 'prata', 'mana': 'Mana', 'sono': 'sono', 'cansaco': 'cansaço', 'cura': 'cura'}; PESA = ('sono', 'cansaco')      # o que ela põe no corpo, em vez de levar


def cobrou(E, peca, o_que, quanto=1, dito=False):
    """a peça `peca` cobrou `quanto` de `o_que` do personagem. o_que: 'pv', 'moedas', 'mana', 'sono', 'cansaco', 'cura', 'carga.BEM', 'dur.ITEM', 'estoque.LUGAR.BEM', ou '=' e a frase do que não tem número
    ("=não está onde foi guardada"). `dito`: a luta já o disse. A peça da gente do mundo cobra calada: ninguém lê a vida dos outros"""
    import estado
    eu = estado.eu(E); q = abs(quanto or 0)
    if not eu or peca.get('dono') != eu or not q or not G.vale(E): return
    iid = peca.get('dele') or peca.get('id') or peca['nome']; T_ = E['turno']; L = T_.setdefault('conta', []); hoje = E['relogio']['dia']
    x = next((x for x in L if x.get('p') == iid and x['n'] == T_['n']), None)
    if x is None: x = dict(n=T_['n'], p=iid, nome=peca['nome'], soma={}, dias=[]); L.append(x)
    if hoje not in x['dias']: x['dias'].append(hoje)
    for m in [x['soma']] + ([] if dito else [x.setdefault('novo', {})]): m[o_que] = 1 if o_que[0] == '=' else m.get(o_que, 0) + q


SUMIU = 'não está onde foi guardada'


def _e(L): return ', '.join(L[:-1]) + ' e ' + L[-1] if len(L) > 1 else ''.join(L)


def conta_diz(E, x, que='soma'):
    """a conta de uma peça, numa frase: o que ela levou, o que pôs no corpo dele, e o que mais fez"""
    import estado
    its = E['itens']['itens']; leva = {}; pesa = []; frases = []; p = E['gente'].get(estado.eu(E))
    for k, q in (x.get(que) or {}).items():
        if k[0] == '=': frases.append(k[1:]); continue
        a, _, b = k.partition('.')
        if a in PESA: pesa.append(f'{q:g} de {DIZ_QUE[a]}'); continue
        if a == 'carga': nm = estado.nome_bem(b, p)
        elif a == 'dur': nm = 'durabilidade' + ('' if b == x['p'] else f" de {(its.get(b) or {}).get('nome', 'outra peça')}")
        elif a == 'estoque': l, _, b = b.partition('.'); nm = f"{estado.nome_bem(b, p)} do que há {estado.em(E, l)}"
        else: nm = DIZ_QUE[a]
        leva[nm] = leva.get(nm, 0) + q
    return f"{x['nome']} " + _e((['levou ' + _e([f'{q:g} de {nm}' for nm, q in leva.items()])] if leva else []) + (['pôs nele ' + _e(pesa) + ' a mais'] if pesa else []) + frases)


def novidades(E):
    """[(a chave, a frase)] das novidades que ainda ninguém contou ao jogador"""
    return sorted(((k, v['t']) for k, v in (E['mundo'].get('oculto') or {}).items() if k.startswith('novidade/') and v), key=lambda x: (int(x[0].split('/')[1]), x[0]))


def _conta_junta(E):
    """(as linhas da conta, a mais antiga primeiro, com os registros de cada uma): uma por peça, com os dias somados, e uma por novidade"""
    out = []; ps = {}
    for x in (E.get('turno') or {}).get('conta') or []:
        if x.get('t'): out.append(dict(t=x['t'], de=[x])); continue
        y = ps.get(x['p'])
        if y is None: y = ps[x['p']] = dict(p=x['p'], nome=x['nome'], soma={}, dias=[], de=[]); out.append(y)
        y['de'].append(x); y['dias'] = sorted(set(y['dias']) | set(x['dias']))
        for k, q in x['soma'].items(): y['soma'][k] = 1 if k[0] == '=' else y['soma'].get(k, 0) + q
    return sorted(out, key=lambda y: 2 if y.get('t') else 0 if any(k.startswith('=' + SUMIU) for k in y['soma']) else 1)      # a peça que sumiu primeiro, depois o que se perdeu, depois a novidade


def conta_mesa(E):
    """[(a linha da MESA, os registros que ela mostra)]"""
    return [(f"**Novidade:** {y['t']}" if y.get('t') else conta_diz(E, y).replace(y['nome'], f"**{y['nome']}**", 1) + (f" ({len(y['dias'])} dias)." if len(y['dias']) > 1 else '.'), y['de']) for y in _conta_junta(E)]


def na_hora(E):
    """(estado.grava) as frases do que se cobrou, e do que houve de novo, neste ato: ditas uma vez, na tela dele. A novidade que o mundo escreveu (materiais_mundo._novidade: um efeito, que pode ter vindo numa
    carta) passa daqui para a conta do turno; com luta aberta ela espera"""
    import estado
    nv = novidades(E)
    if nv and not estado.luta_aberta(E):
        E['turno'].setdefault('conta', []).extend(dict(n=E['turno']['n'], t=t, novo=True) for _, t in nv)
        estado.aplica(E, 'variedade', [['mundo', 'oculto', k, 'poe', None] for k, _ in nv], texto='(segredo do Mestre) a novidade foi contada')
    L = []
    for x in (E.get('turno') or {}).get('conta') or []:
        q = x.pop('novo', None)
        if q: L.append(x['t'] if x.get('t') else conta_diz(E, dict(x, novo=q), 'novo') + '.')
    return L


def conta_passa(E, mostradas):
    """(turno.fecha) o que segue para o turno que vem: tudo o que é deste turno, e do anterior só o que não coube na MESA (`mostradas`: os registros que couberam)"""
    t = E['turno']; return [x for x in t.get('conta') or [] if x['n'] == t['n'] or not any(x is y for y in mostradas)]


def _reparte(E, conta, ef, antes=lambda c: 0):
    """`conta`: [(a peça, o efeito que ela pediu)]; `ef`: os efeitos do dia, já somados e cortados pelo que havia. Cada peça responde pelo que DE FATO saiu. `antes(campo)`: o que o bloco mesmo já mudou no
    sono ou no cansaço, antes dela (o corpo só vai até M.MED_MAX)"""
    real = {tuple(x[:4]): x[4] for x in ef if len(x) == 5 and x[3] == 'soma' and isinstance(x[4], (int, float))}
    for k, v in real.items():
        if k[0] == 'pessoa' and k[2] in PESA: real[k] = max(0, min(v, M.MED_MAX - max(0, min(M.MED_MAX, E['gente'][k[1]]['corpo'][k[2]] + antes(k[2])))))
    for y, x in conta:
        if x[0] == '=': cobrou(E, y, x); continue
        if x[0] == 'ferida': cobrou(E, y, '=abriu nele uma ferida nos ' + x[3]); continue
        k = tuple(x[:4]); q = min(abs(x[4]), abs(real.get(k, 0))); real[k] = real.get(k, 0) - (q if x[4] > 0 else -q)
        cobrou(E, y, 'dur.' + x[1] if x[0] == 'item' else f'estoque.{x[1]}.{x[2]}' if x[0] == 'estoque' else x[2], q)


# ====================================================================================================== A LUTA
def _itens(S, f):
    """as peças de matéria de nome que f leva: [(a chave em S['itens'], o que é)], uma vez por peça. A conta é feita uma vez por luta, e só fica guardada depois de ela abrir (a tela, antes disso, olha e não escreve nada)"""
    if 'mat_i' not in f:
        L = [(x['item'], q) for q, x in (('arma', f.get('arma')), ('arma2', f.get('arma2')), ('arma', f.get('punho')), ('escudo', f.get('escudo'))) if x and x.get('item')]
        L += [(x['item'], 'veste') for x in (f.get('partes') or {}).values() if x.get('item')] + [(x['item'], 'escudo' if x.get('escudo') else 'foco' if x.get('foco') else 'veste') for x in f.get('fontes') or [] if isinstance(x.get('item'), str)]
        v = {}
        for k, q in L:
            if isinstance(k, str) and (S['itens'].get(k) or {}).get('materia_de') in MAT: v.setdefault(k, q)
        v = [list(x) for x in v.items()]
        if not S.get('mat_abriu'): return v
        f['mat_i'] = v
    return f['mat_i']


def _reg(f, it, k): return (f.get('materia') or {}).get(it.get('id') or it.get('nome')) or {}


def faces(it):
    """a peça e, se é casada, a alma dela vista como peça à parte (materiais.alma)"""
    a = _A().alma(it); return [it, a] if a else [it]


def _vozes_de(S, f):
    """[(a chave, o que é, a peça ou a alma dela, vista à parte)]"""
    return [(k, q, y) for k, q in _itens(S, f) for y in faces(S['itens'][k])]


def pecas(S, f, tudo=False):
    """[(nome, dose, chave, o que é)] do que cobra AGORA defeito próprio: a peça vestida e a que está na mão, o corpo e a alma. `tudo`: na abertura da luta, que não é rodada, cobram as duas caras da liga de opostas"""
    I = _itens(S, f)
    if not I: return []
    A = _A(); na_mao = None; out = []
    for k, q in I:
        it = S['itens'].get(k) or {}; ys = A.cobradores(it)
        if not ys: continue
        if q in ('arma', 'arma2'):
            if na_mao is None: na_mao = _L().arma_de(S, f).get('item')
            if k != na_mao: continue
        for y in ys:
            if it.get('liga') == 'casa-oposta' and not tudo and (S['r'] % 2 == 0) == (y is it): continue      # uma cara por vez: na rodada ímpar cobra o corpo, na par, a alma
            d = _reg(f, y, k).get('d', A.dose(y))
            if d: out.append((y['materia_de'], d, k, q))
    return out


def dose_de(S, f, nome, tudo=False): return max((d for n, d, _, _ in pecas(S, f, tudo) if n == nome), default=0)
def _tem(S, nome): return any(y['materia_de'] == nome for f in S['L'] for _, _, y in _vozes_de(S, f))


def sofreu(S, f, nome, o_que=None, quanto=1, k=None, dito=False):
    """(o `cobrou` da luta) o defeito sentido uma vez diz a própria frase, e quem o sentiu passa a sabê-lo (o caderno se escreve quando a luta fecha). O que ele TIRA (o_que, quanto, como em `cobrou`) se diz
    toda vez, com o número, e fica anotado em f['mat_conta'] até a volta ao mundo. `dito`: a frase de quem chama já traz o número"""
    if nome not in f.setdefault('mat_sofreu', []): f['mat_sofreu'].append(nome); _L().diz(S, f"    a peça de {f['nome']} cobra: {MAT[nome]['defeito']}")
    if not o_que or quanto <= 0: return
    tirou(S, f, k or next((c for c, _, y in _vozes_de(S, f) if y['materia_de'] == nome), None), o_que, quanto, dito)


def tirou(S, f, k, o_que, quanto, dito=False):
    """na luta, a peça `k` tirou `quanto` de `o_que` de quem a leva: diz-se o número (se quem chama não o disse), e guarda-se em f['mat_conta'] para a conta do mundo"""
    if quanto <= 0: return
    it = S['itens'].get(k) or {}; f.setdefault('mat_conta', []).append([it.get('id'), o_que, quanto])
    if not dito and o_que[0] != '=': _L().diz(S, f"    {it.get('nome') or 'a peça'}, de {f['nome']}, levou {quanto:g} de {'durabilidade' if o_que == 'dur' else DIZ_QUE[o_que]}")


def _muda(S, f, nome, v):
    """cala (v) ou acorda a matéria de nome `nome` que f leva. A alma que dorme cala a peça, no casamento de distantes; nos outros, só a voz dela. Só acorda o que a luta calou: o que o mundo pôs a dormir segue dormindo"""
    A = _A()
    for k, _, y in _vozes_de(S, f):
        it = S['itens'][k]
        if y['materia_de'] != nome or not A.cobra(y): continue
        r = f.setdefault('materia', {}).setdefault(it.get('id') or it.get('nome'), {}); so = y is not it and it['liga'] != 'casa-distante'; c = 'calou_alma' if so else 'calou'
        if v:
            if r.get('gasto') or r.get(c) or so and 'liga' in r: continue
            r[c] = True; r.update({'liga': None, 'liga_de': None} if so else {'gasto': True})
        else:
            if not r.pop(c, None): continue
            for x in ('liga', 'liga_de') if so else ('gasto',): r.pop(x, None)
        m = sys.modules.get('vestes')
        if m and hasattr(m, 'refaz'): m.refaz(S, f)


def cala(S, f, nome): _muda(S, f, nome, True)
def acorda_voz(S, f, nome): _muda(S, f, nome, False)
def sem_voz(f): return bool(f.get('sem_voz'))
def _num(n): return int(math.floor(abs(n) + .5)) * (1 if n >= 0 else -1)


@G.em('ficha.gente', 30)
def _ficha(E, p, F):
    """o que a luta (que não tem mundo) precisa saber das peças de matéria desta pessoa"""
    A = _A(); eq = p.get('equip') or {}; pid = next((k for k in [F.get('id')] if k), None)
    its = [it for it in E['itens']['itens'].values() if it.get('uso') and it.get('materia_de') in MAT and it.get('dono') == pid] if pid else []
    mk = (p.get('marca') or {}); hoje = E['relogio']['dia']
    if (A.mm(p, 'azar') or 0) >= hoje: F['mat_azar1'] = True      # `mat.azar` é só isto; o não achar sinal, de quem matou a mãe-do-mato, é outro campo (`mat.sem_sinal`)
    if not its: return
    F['materia'] = {}; F['mat_dia'] = E['relogio']['bloco'] not in M.ESCUROS
    for it in [y for x in its for y in faces(x)]:
        r = A.da_peca(E, it['id']); q = A._como_esta(E, it); n = it['materia_de']
        if n == 'ferro-ouriço':
            m = r.get('mao') or [None, hoje]
            if r.get('conhece') == pid and r.get('outro') or m[0] == pid and hoje - m[1] >= 30: q['d'] = 0      # ele conhece esta mão
        if r.get('medo'): q['medo'] = r['medo']
        if r.get('raio'): q['raio'] = True
        if r.get('lastro'): q['lastro'] = True
        if r.get('voos') is not None: q['voos'] = r['voos']
        F['materia'][it['id']] = q
    seg = [[it['id'], MAT[it['materia_de']]['segunda'], (A.da_peca(E, it['id']).get('sal') or 0)] for it in its if MAT[it['materia_de']].get('segunda') and not A.da_peca(E, it['id']).get('segunda')]
    if seg: F['mat_seg'] = seg
    F['mat_parado'] = hoje - max(A.mm(p, 'luta') or 0, mk.get('luta_dia') or 0)


@G.em('luta.abre', 30)
def _abre(S):
    L = _L(); chuva = 'chuva' in (S.get('tempo') or ()); S['mat_abriu'] = True
    for f in S['L']:
        if not _itens(S, f): continue
        f['mat_x0'] = f['x']
        for n, d, k, q in pecas(S, f, tudo=True):
            if S.get('surpresa') and S['surpresa'] != f['lado']:
                if n == 'ferro-sineiro' and (d >= 1 or L.D.d(2) == 1) or n == 'cobre-de-brasa' and 'escuro' in (S.get('tempo') or ()) or n == 'carvalho-do-raio' and chuva:
                    S['surpresa'] = None; L.diz(S, f"  {dict([('ferro-sineiro', 'um som claro'), ('cobre-de-brasa', 'um brilho no escuro')]).get(n, 'um estalo')} entrega {f['nome']}: ninguém é pego de surpresa"); sofreu(S, f, n)
            if n == 'ferro-ouriço':
                x = min(f['pv'] - 1, _num(.02 * d * f['pvmax']))
                if x > 0: f['pv'] -= x; L.diz(S, f"  {f['nome']} fecha a mão, e a peça o arranha ({x} de PV)"); sofreu(S, f, n, 'pv', x, k, dito=True)
            if n == 'chumbo-mudo': f['sem_voz'] = d; sofreu(S, f, n)
        for k, q, y in _vozes_de(S, f):
            n = y['materia_de']
            if n == 'cobre-de-brasa' and chuva and dose_de(S, f, n, True): cala(S, f, n)
            if _reg(f, y, k).get('lastro'): cala(S, f, n)


@G.em('luta.recusa', 60)
def _recusa(S, f, ac):
    if ac[0] == 'puxar' and any('osso-de-gigante' == n for o in S['L'] if len(ac) > 1 and ac[1] in (o['nome'], o) for n, *_ in pecas(S, o)): return 'nem o chão o larga: pesado demais para um só'
    if not _itens(S, f): return None
    if ac[0] == 'fugir' and _ela_manda(S, f): sofreu(S, f, 'pele-do-lobisomem'); return 'ela não deixa: as pernas não viram'
    if sem_voz(f) and (ac[0] == 'animar' or ac[0] == 'hab' and len(ac) > 1 and ac[1] in ('brado', 'voz_praca')): return 'abre a boca, e não sai som nenhum'
    return None


def _ela_manda(S, f): d = dose_de(S, f, 'pele-do-lobisomem'); return bool(d and not f.get('mat_dia', 'escuro' not in (S.get('tempo') or ())) and f['pv'] < f['pvmax'] * .5 * d)


@G.em('luta.quebra', 40)
def _quebra(S, f, rende):
    if _itens(S, f) and _ela_manda(S, f): sofreu(S, f, 'pele-do-lobisomem'); return 'fica'


@G.em('luta.selados', 60)
def _mudo_nao_tenta(S, f):
    """quem o chumbo calou de todo não fica tentando: o robô larga a palavra e usa o que tem na mão"""
    import tabelas_magia as TMG
    return [k for k in f.get('feiticos') or () if k in TMG.FEITICOS] if (f.get('sem_voz') or 0) >= 1 else []


@G.em('luta.vai_lancar', 40)
def _lancar(S, f, k, alvo):
    if not f.get('mat_i') and not _itens(S, f): return None
    import tabelas_magia as TMG
    if sem_voz(f) and k in TMG.FEITICOS and f['sem_voz'] >= 1: sofreu(S, f, 'chumbo-mudo'); return 'a palavra não sai da boca'
    d = dose_de(S, f, 'ferro-cego')
    if d and (x := min(max(0, (f.get('mana') or 0) - __import__('magia').custo(f, k)), max(1, _num(d)))) > 0: f['mana'] -= x; sofreu(S, f, 'ferro-cego', 'mana', x)      # come do que sobra depois do feitiço: o que ele mandou lançar com a Mana que tinha não vai ao osso
    return None


def _apara(S, f):
    """a chave da peça que apara o golpe agora: o escudo inteiro, ou a arma da mão"""
    return _L().guarda_de(S, f)[1].get('item')


@G.em('luta.fixo', 40)
def _fixo(S, f, qual, w, alvo):
    if qual == 'acerto':
        v = 0
        if f.get('mat_azar') and w is not None: v -= f['mat_azar']
        if alvo and S['r'] == 1 and not f.get('turnos_golpe') and f.get('mat_i'):
            it = S['itens'].get((w or {}).get('item')) or {}
            if it.get('materia_de') and _reg(f, it, 0).get('medo') and _reg(f, it, 0)['medo'] == alvo.get('id'): v += 8
        return v
    if qual == 'defesa' and _itens(S, f) and any(n == 'ferro-do-vento' and k == _apara(S, f) for n, _, k, _ in pecas(S, f)): return -1      # quem apara com ele, apara mal
    return 0


@G.em('luta.dado', 20)
def _dado(j, S, a, e, w, df, bon):
    """o azar da corça branca: o primeiro crítico dele em cada luta vale golpe comum"""
    if a.get('mat_azar1') and j.get('crit'): a['mat_azar1'] = False; _L().diz(S, f"    o golpe perfeito de {a['nome']} escorrega: a sorte dele tem dona"); return dict(j, crit=False)


@G.em('luta.golpeou', 40)
def _golpeou(S, a, e, w, dano, parte):
    L = _L(); gv = S.get('gv') or {}
    if a.get('mat_azar') and not gv.get('livre'): a['mat_azar'] = 0
    if _itens(S, a):
        for n, d, k, q in pecas(S, a):
            if n == 'ouro-de-tolo' and gv.get('crit'): a['mat_azar'] = _num(8 * d); sofreu(S, a, n)
            elif n == 'estanho-de-corrente' and k == w.get('item'): _lava(S, a, k, w, d)
        r = next((r for y in faces(S['itens'].get(w.get('item')) or {}) if (r := _reg(a, y, 0)).get('raio')), {})
        if r.get('raio') and dano > 0 and e['estado'] == 'pe':
            r['raio'] = False; r['raio_foi'] = True; x = max(1, _num(.10 * e['pvmax'])); L.diz(S, f"    o raio guardado desce pelo golpe em {e['nome']}: mais {x}"); e['pv'] -= x; S['dano_r'] += x / e['pvmax']; e['agressor'] = a['nome']
            if e['pv'] <= 0: L._cai(S, e, x)
        if gv.get('crit'):
            a['mat_crit'] = a.get('mat_crit', 0) + 1
            if a['mat_crit'] >= 2: acorda(S, a, 'sorte')
        elif not gv.get('livre'): a['mat_crit'] = 0
    if _itens(S, e) and w.get('golpe') == 'impacto':
        for n, d, k, q in pecas(S, e):
            if n == 'aço-da-geada' and ((e.get('partes') or {}).get(parte) or {}).get('item') == k: x = S['itens'][k]['dur'][0]; L._gasta_armadura(S, e, S['itens'][k]['nome'], k, max(1, _num(d))); sofreu(S, e, n, 'dur', x - S['itens'][k]['dur'][0], k)


def _lava(S, a, k, w, d):
    """a água leva o que se pôs no ferro: o veneno da lâmina, o óleo e o encanto aceso (metade do defeito: uma vez em duas)"""
    it = S['itens'][k]; foi = False
    if d < 1 and _L().D.d(2) == 1: return
    for c in ('veneno', 'banho', 'aceso'):      # a dose de veneno, o óleo (bancada.banho) e o encanto aceso
        if w.get(c) is not None: w[c] = None; foi = True      # a dose Comum é a categoria 0
    if foi and it.get('veneno') and it.get('id'): a.setdefault('venenos_gastos', []).append(it['id'])      # no mundo, a dose também se foi (ato lê a lista)
    if foi: _L().diz(S, f"    o que {a['nome']} pôs na peça escorre com o primeiro golpe"); sofreu(S, a, 'estanho-de-corrente', '=lavou o que se pôs nela', 1, k)


@G.em('luta.errou', 40)
def _errou(S, a, e, w):
    L = _L(); gv = S.get('gv') or {}
    if a.get('mat_azar') and not gv.get('livre'): a['mat_azar'] = 0
    if a.get('mat_crit'): a['mat_crit'] = 0
    if _itens(S, a):
        for n, d, k, _ in pecas(S, a):
            if n == 'estanho-de-corrente' and k == w.get('item'): _lava(S, a, k, w, d)      # o primeiro golpe, tenha ferido ou não
    if _itens(S, a) and (gv.get('falta') or 0) >= 10:
        d = dose_de(S, a, 'leite-de-surucucu')
        if d and a['estado'] == 'pe' and a.get('mat_arranhou', 0) < max(1, d):      # uma vez por luta (duas, com o defeito dobrado)
            import magia, tabelas_magia as TMG
            a['mat_arranhou'] = a.get('mat_arranhou', 0) + 1; magia._envenena(S, a, a['pvmax'] * .06, (TMG.VENENO_LAMINA['fracao'], TMG.VENENO_LAMINA['rodadas']), 1); sofreu(S, a, 'leite-de-surucucu', '=o envenenou')
    if gv.get('aparado') and w.get('golpe') == 'impacto' and _itens(S, e):
        x = L.arma_de(S, e)
        for n, d, k, q in pecas(S, e):
            if n == 'aço-da-geada' and k == x.get('item'): y = S['itens'][k]['dur'][0]; L._gasta(S, e, x, max(1, _num(d))); sofreu(S, e, n, 'dur', y - S['itens'][k]['dur'][0], k)


@G.em('luta.pisou', 40)
def _pisou(S, f, de):
    """quem é leve vai uma casa a mais (uma vez por empurrão)"""
    if not _itens(S, f): return None
    if S.get('anda') == f['nome'] or f.get('mat_voa'): f['mat_andou'] = True; return None
    d = dose_de(S, f, 'ferro-do-vento'); quem = [S['r'], S.get('vez') or '', f['turnos_n']]
    if d and f.get('mat_voou') != quem and (d >= 1 or _L().D.d(2) == 1):
        import habilidade
        f['mat_voou'] = quem; f['mat_voa'] = True; q = habilidade._desliza(S, f, 1 if f['x'] > de else -1, max(1, int(d))); f.pop('mat_voa')
        if q: _L().diz(S, f"    {f['nome']} é leve demais: vai uma casa a mais"); sofreu(S, f, 'ferro-do-vento')
    return None


@G.em('luta.cura', 60)
def _cura(g, S, e, de, tipo, k):
    """a cura em quem veste o que a seca ou a apaga; e o lírio, que apaga a dos amigos por perto"""
    v = g; magico = tipo in ('magia', 'poção', 'única')
    if _itens(S, e):
        for n, d, _, _ in pecas(S, e):
            u = v
            if n == 'prata-de-salina': v *= 1 - .2 * d
            elif n == 'ferro-cego' and magico: v *= max(0, 1 - .5 * d)
            elif n == 'ferro-de-estrela' and magico: v *= 0 if d >= 1 else .5
            else: continue
            sofreu(S, e, n, 'cura', int(u) - int(v))
    if tipo == 'magia' and any(o is not e and o['lado'] == e['lado'] and o['estado'] == 'pe' and abs(o['x'] - e['x']) <= 2 * dose_de(S, o, 'lírio-cego') and dose_de(S, o, 'lírio-cego') for o in S['L'] if _itens(S, o)):
        o = next(o for o in S['L'] if o is not e and o['lado'] == e['lado'] and dose_de(S, o, 'lírio-cego')); sofreu(S, o, 'lírio-cego', '=apagou a cura de um dos seus'); v = 0
    return int(v) if v != g else None


@G.em('luta.feitico', 40)
def _feitico(dano, S, a, e, k, elemento):
    if not _itens(S, e): return None
    if elemento == 'raio' and 'chuva' in (S.get('tempo') or ()):
        d = dose_de(S, e, 'fio-de-trovão')
        if d: v = int(dano * (1 + .5 * d)); sofreu(S, e, 'fio-de-trovão', 'pv', min(v - int(dano), max(0, e['pv'] - int(dano)))); return v
    if elemento == 'fogo' and dano > 0: _queimou(S, e)
    return None


def _queimou(S, e):
    """fogo em quem o veste: a seda acaba até o conserto, a flor até anoitecer; e fogo em pinho dura mais uma rodada"""
    for n, d, k, q in pecas(S, e):
        if n in ('seda-surda', 'flor-da-geada') and f'{k}|{n}' not in e.setdefault('mat_ardeu', []): e['mat_ardeu'].append(f'{k}|{n}'); cala(S, e, n); sofreu(S, e, n, '=apagou-se no fogo', 1, k); _L().diz(S, f"    o fogo pega na peça de {e['nome']}, e ela se apaga por dentro")


@G.em('luta.turno', 40)
def _turno(S, f):
    if not f.get('mat_i') and not _itens(S, f): return
    if f.get('queimando') and f.get('sangra') and not f.get('mat_resina'):
        d = dose_de(S, f, 'pinho-da-queimada')
        if d: f['sangra'] = [f['sangra'][0], f['sangra'][1] + max(1, _num(d))]; f['mat_resina'] = True; sofreu(S, f, 'pinho-da-queimada', '=fez o fogo durar nele uma rodada a mais')
        _queimou(S, f)
    elif not f.get('queimando'): f.pop('mat_resina', None)


@G.em('luta.rodada', 30)
def _rodada(S):
    if S['r'] == 2:
        for f in S['L']:
            for k, q, y in _vozes_de(S, f):
                if _reg(f, y, k).get('lastro'): acorda_voz(S, f, y['materia_de'])


@G.em('luta.fecha_rodada', 40)
def _fecha(S):
    for f in S['L']:
        if not _itens(S, f): continue
        if f.get('veneno'): f['mat_envenenado'] = True
        if any(y['materia_de'] == 'cálamo-de-grifo' for _, _, y in _vozes_de(S, f)):
            if dose_de(S, f, 'cálamo-de-grifo', True) and not f.pop('mat_andou', None): cala(S, f, 'cálamo-de-grifo')
            else: acorda_voz(S, f, 'cálamo-de-grifo')


@G.em('luta.alvo', 60)
def _alvo(S, f, limpos):
    """a chama chama: sem vida escolhe quem leva a candeia; na chuva, quem lança raio escolhe quem leva o fio. E a goela de medo: bicho pequeno não investe nele na primeira rodada"""
    c = [z for z in limpos if _itens(S, z[0])]      # cada um é (quem, a tampa...)
    if not c: return None
    import magia
    if magia.sem_vida(f):
        z = next((z for z in c if dose_de(S, z[0], 'candeia-de-cova')), None)
        if z: sofreu(S, z[0], 'candeia-de-cova'); return z
    if 'chuva' in (S.get('tempo') or ()) and any(magia.elem_de(k) == 'raio' for k in f.get('feiticos') or []):
        z = next((z for z in c if dose_de(S, z[0], 'fio-de-trovão')), None)
        if z: return z
    if S['r'] == 1 and f.get('bicho') and f.get('cat_corpo', 0) <= 1:
        o = [z for z in limpos if not any(S['itens'][k].get('tom') == 'medo' for k, _ in _itens(S, z[0]))]
        if o and len(o) < len(limpos): return min(o, key=lambda z: _L().dist(f, z[0]))
    return None


@G.em('luta.lancou', 60)
def _lancou(S, f, k, alvo):
    if alvo and alvo is not f and alvo['lado'] != f['lado'] and alvo.get('mat_seg'):
        alvo['mat_magia'] = alvo.get('mat_magia', 0) + 1
        if alvo['mat_magia'] >= 3 and alvo['estado'] == 'pe': acorda(S, alvo, 'vazio')


@G.em('luta.caiu', 60)
def _caiu(S, e):
    import magia
    if _itens(S, e) and e['estado'] == 'caido': e['mat_caiu'] = True
    if e.get('mat_contou'): return
    e['mat_contou'] = True; a = _L().por_nome(S, e.get('agressor') or '')
    if not a or a['lado'] == e['lado'] or not _itens(S, a): return
    a['mat_derrubou'] = max(a.get('mat_derrubou', -1), max(e.get('cat_corpo') or 0, min(6, (e.get('nivel') or 0) // 10)))
    if not a.get('mat_seg'): return
    sem = magia.sem_vida(e); cedo = not e.get('turnos_n')
    if e.get('queimando'): acorda(S, a, 'fogo')
    if S['r'] == 1 and cedo: acorda(S, a, 'vento')
    if (e.get('ocupa') or 1) > (a.get('ocupa') or 1): acorda(S, a, 'peso')
    if S.get('surpresa') == e['lado'] and cedo: acorda(S, a, 'sombra')
    if e.get('atordoado'): acorda(S, a, 'som')
    if e.get('fugiu') or e.get('abalado') and e.get('acuado'): acorda(S, a, 'espinho')
    if a['pv'] < a['pvmax'] * .25: acorda(S, a, 'sangue')
    if a.get('mat_parado', 0) >= 7: acorda(S, a, 'fome')
    if sem:
        for x in a['mat_seg']:
            if x[1] == 'sal': x[2] += 1; a['mat_sal'] = x[2]
            if x[1] == 'sal' and x[2] >= 3: acorda(S, a, 'sal')


def acorda(S, f, ess):
    """o feito da essência escondida se cumpriu na luta: a peça acorda quando ela fecha"""
    for iid, e, _ in f.get('mat_seg') or []:
        if e == ess and iid not in f.setdefault('mat_acordou', []): f['mat_acordou'].append(iid); _L().diz(S, f"    a peça de {f['nome']} responde de um jeito que nunca respondeu")


# ---- o que as outras áreas chamam
def usou(S, f, ess):
    L = f.setdefault('mat_usou', [])
    for k, _, it in _vozes_de(S, f):
        if MAT[it['materia_de']]['essencia'] != ess: continue
        L.append(it.get('id') or it['nome']); r = _reg(f, it, k)
        if _A().cobra(it) and it['materia_de'] == 'âmbar-de-véspera' and L.count(it.get('id') or it['nome']) >= 12 - (r.get('voos') or 0): cala(S, f, it['materia_de'])


def sorte_agiu(S, f):
    if not dose_de(S, f, 'pele-da-corça-branca'): return
    L = _L(); perto = [o for o in S['L'] if o is not f and o['lado'] == f['lado'] and o['estado'] == 'pe' and L.dist(f, o) <= 4]; o = min(perto, key=lambda x: L.dist(f, x), default=None)
    if o is None and [x for x in S['L'] if x is not f and x['lado'] == f['lado'] and x['estado'] == 'pe']: return      # longe dos seus: ninguém paga
    o = o or f; o['mat_azar'] = _num(8 * dose_de(S, f, 'pele-da-corça-branca')); sofreu(S, f, 'pele-da-corça-branca'); L.diz(S, f"    a sorte de {f['nome']} sai de alguém: {o['nome']} vai pagar no próximo golpe")


def salto(S, f, nx):
    d = dose_de(S, f, 'ferro-da-outra-margem')
    if not d or f['pv'] >= f['pvmax'] * .25 * max(1, d): return nx
    L = _L(); xs = [x for x in (nx - 1, nx + 1) if L._livre(S, f, x, False) == 'sim'] or [nx]; sofreu(S, f, 'ferro-da-outra-margem'); return xs[L.D.d(len(xs)) - 1]


# ---- a luta que volta ao mundo
@G.em('luta.volta', 40)
def _volta(E, S, f, pid, ja):
    A = _A(); its = _itens(S, f); p = E['gente'][pid]; ef = []
    if not its:      # sem peça nenhuma, só interessa a quem já anda às voltas com matéria de nome (o jeito que pede uma luta vencida)
        if not p.get('jogador') or not (any(b.partition(':')[0] in MAT for b in p.get('carga') or {}) or any(k.startswith('mat/') and v for k, v in ((p.get('marca') or {}).get('caderno') or {}).items())): return []
    hoje = E['relogio']['dia']; ganhou = S.get('fim') == f['lado']; ef += [A.mef(pid, 'luta', hoje)] + ([A.mef(pid, 'venceu', hoje)] if ganhou else [])
    if p.get('jogador'):
        for n in f.get('mat_sofreu') or []: ef += A.pag(E, pid, f'mat/{n}@defeito', f"{A._chama(E, pid, n)}, o que cobra: {A.defeito_diz(n)}")
        for iid, o_que, q in f.get('mat_conta') or []:
            if iid in E['itens']['itens']: cobrou(E, dict(E['itens']['itens'][iid], dono=pid), f'dur.{iid}' if o_que == 'dur' else o_que, q, dito=True)      # o que a luta já disse, golpe a golpe, entra na conta da peça
    if f['estado'] in ('morto',): return ef
    grave = any(len(x) > 1 and x[1] for x in (f.get('feridas') or [])[f.get('feridas_antes', 0):]) or any(o is not f and o['lado'] == f['lado'] and o['estado'] == 'morto' for o in S['L'])
    noite = 'chuva' in (S.get('tempo') or ()); todos = [o for o in S['L'] if o['lado'] != f['lado']]; fatos = set()
    if ganhou:
        if noite: fatos |= {'raio'} | ({'água'} if S['r'] >= 6 else set())
        if f.get('mat_x0') == f['x'] and not f.get('mat_andou'): fatos.add('terra')
        if any(o is not f and o['lado'] == f['lado'] and o['estado'] in ('caido', 'morto') for o in S['L']) and f['estado'] == 'pe': fatos.add('elo')
        if any(o['estado'] == 'rendido' for o in todos): fatos.add('mente')
    if f.get('mat_envenenado') or f.get('veneno'): fatos.add('veneno')
    if f.get('mat_caiu') and f['pv'] > 0: fatos.add('vida')
    for iid, e, _ in f.get('mat_seg') or []:
        if e in fatos and iid not in f.setdefault('mat_acordou', []): f['mat_acordou'].append(iid)
    if f.get('mat_sal'): ef += [A.pe(i, 'sal', q) for i, e, q in f['mat_seg'] if e == 'sal']
    for iid in dict.fromkeys(f.get('mat_acordou') or []): ef += acorda_ef(E, iid, pid)
    for k, _, it in _vozes_de(S, f):
        iid = it.get('id'); n = it['materia_de']; r = _reg(f, it, k); cobra = bool(A.cobra(it)); casa = 'dele' in it      # casa: é a alma do casamento, e o registro dela é à parte
        if (it['dele'] if casa else iid) not in E['itens']['itens']: continue
        it = dict(it, dono=pid)
        if r.get('raio_foi'): ef.append(A.pe(iid, 'raio', None))
        if f'{k}|{n}' in (f.get('mat_ardeu') or []): ef.append(A.pe(iid, 'dorme', 'até o conserto' if n == 'seda-surda' else hoje + 1))
        if n == 'azougue-velho' and grave and cobra: ef.append(A.pe(iid, 'lembra', hoje + _num(3 * A.dose(it)))); cobrou(E, it, '=lembra do que viu: por três noites o sono rende a metade' if A.dose(it) == 1 else '=lembra do que viu: nas noites que vêm o sono rende a metade')
        if iid in (f.get('mat_usou') or []):
            if p.get('jogador') and not A.conhece(p, n): ef += A.ensina_ef(E, pid, n)
            if n == 'ferro-de-amanhã' and r.get('d'): ef.append(A.mef(pid, 'cobra', hoje + 1)); cobrou(E, it, '=cobra amanhã: até o segundo bloco do dia, nada que ele faça rende')
            if n == 'âmbar-de-véspera' and cobra:
                q = min(12, (r.get('voos') or 0) + f['mat_usou'].count(iid)); ef += [A.pe(iid, 'voos', q), ['pessoa', pid, 'sono', 'soma', 1]] + ([A.pe(iid, 'dorme', 'para sempre: o que havia dentro voou')] if q >= 12 else []); _reparte(E, [(it, ef[-1 - (q >= 12)])] + [(it, '=ficou muda: o que havia dentro voou')] * (q >= 12), ef)
        v = (A.da_peca(E, iid).get('viva') or {})
        if v and not casa and not v.get('feito') and f.get('mat_derrubou', -1) >= MAT[n]['cat']: ef.append(A.pe(iid, 'viva', dict(v, feito=1, **({'comeu': hoje} if n == 'boca-do-brejo' else {}))))
        elif n == 'boca-do-brejo' and v and f.get('mat_derrubou', -1) >= 0: ef.append(A.pe(iid, 'viva', dict(v, comeu=hoje)))
    return ef


def acorda_ef(E, iid, pid):
    """a peça acorda para a essência escondida: uma vez, e não soma: escolhe-se qual das duas fala"""
    A = _A(); it = E['itens']['itens'].get(iid) or {}; n = it.get('materia_de'); s = (MAT.get(n) or {}).get('segunda')
    if not s or A.da_peca(E, iid).get('segunda'): return []
    ef = [A.pe(iid, 'segunda', s), ['item', iid, 'historia', 'junta', f"Dia {E['relogio']['dia']}: acordou para outra coisa"]]
    if E['gente'].get(pid, {}).get('jogador'): ef += A.pag(E, pid, f'seg/{n}', f"{A._chama(E, pid, n)} tem outra voz: {ES.nome(s).lower()}. `materiais.py face {iid}` escolhe qual fala")
    return ef


# ====================================================================================================== O DIA
def dorme_agora(E, it, n, r):
    """a essência desta peça dorme agora, pelo próprio defeito dela?"""
    import ceu
    hoje = E['relogio']['dia']; d = _A().dose(it); dono = E['gente'].get(it.get('dono')) or {}; lid = dono.get('lugar'); b = E['relogio']['bloco']
    if r.get('parda') and b not in M.ESCUROS: return True
    if not d: return False
    if n == 'cobre-de-raiz': return hoje - (r.get('bebeu') or hoje) > 7 / d
    if n == 'prata-viúva': return b in (2, 3) and bool(lid) and ceu.nome(E, lid, pid=it['dono']) in ('limpo', 'calor')
    if n == 'cobre-de-brasa': return bool(lid) and ceu.nome(E, lid, pid=it['dono']) == 'chuva'
    if n == 'flor-da-geada': return bool(lid) and b not in M.ESCUROS and ceu.nome(E, lid, pid=it['dono']) == 'calor'
    return False


def _inverno(E): return M.ESTACOES[((E['relogio']['dia'] - 1) % M.ANO) // M.ESTACAO] == 'inverno'


def prazo(E, it):
    n = it['materia_de']; k = VIVOS[n]['k'] * (3 if n == 'boca-do-brejo' and _inverno(E) else 1); d = _A().dose(it); return max(1, round(k / d)) if d else k * 2


def recusa(E, it):
    """o porquê de a peça viva não querer este dono, ou None"""
    A = _A(); p = E['gente'].get(it.get('dono')) or {}; n = it['materia_de']; pid = it.get('dono')
    fogo = lambda: any(x.get('dono') == pid and x.get('uso') and x['id'] != (it.get('dele') or it.get('id')) and any(e == 'fogo' for e, *_ in ES.da_peca(x)) for x in E['itens']['itens'].values() if x.get('materia_de') or x.get('nucleo_essencia'))
    if n == 'pele-de-trasgo': return 'tem fogo perto dela' if fogo() else None
    if n == 'boca-do-brejo': return 'tem fome no dono' if (p.get('corpo') or {}).get('fome', 0) >= M.LIMIARES['fome'][0] else None
    if n == 'vespeiro-azul': import magia; return 'tem fogo no dono' if fogo() or any(magia.elem_de(k) == 'fogo' for k in p.get('feiticos') or []) else None
    if n == 'roseira-da-penha': return None if not p.get('jogador') or A.pagina(p, f'mat/{n}@nome') else 'espera um nome que o dono não sabe dizer'
    if n == 'avô-da-mata': return 'lembra do que o dono fez à mata' if A.mm(p, 'queimou') or ((p.get('marca') or {}).get('arrancou') or 0) >= 3 else None
    return None


def fase(E, it, r):
    """a fase da peça viva: ok, queixa, murcha ou dorme. A da gente do mundo se dá por cuidada"""
    p = E['gente'].get(it.get('dono')) or {}; v = r.get('viva')
    if not p.get('jogador') or not v: return 'ok'
    k = prazo(E, it); d = E['relogio']['dia'] - v['comeu']; q = 'ok' if d <= k else 'queixa' if d <= 2 * k else 'murcha' if d <= 4 * k else 'dorme'
    return 'murcha' if q in ('ok', 'queixa') and (recusa(E, it) or it['materia_de'] == 'boca-do-brejo' and _inverno(E)) else q


def _resta(E, pid, ja):
    """a carga e a prata dele AGORA: as do mundo, menos o que as outras peças já comeram neste mesmo dia (`ja`, os efeitos ainda por aplicar)"""
    p = E['gente'][pid]; c = dict(p.get('carga') or {}); m = p.get('moedas') or 0
    for x in ja:
        if len(x) != 5 or x[0] != 'pessoa' or x[1] != pid or x[3] != 'soma': continue
        if x[2].startswith('carga.'): c[x[2][6:]] = c.get(x[2][6:], 0) + x[4]
        elif x[2] == 'moedas': m += x[4]
    return c, m


def _come(E, pid, qs, ja=()):
    """o primeiro bem da carga que serve, em ordem: [o efeito] ou []"""
    c = _resta(E, pid, ja)[0]
    for q in qs:
        b = next((b for b in sorted(c) if (b == q or q.endswith(':') and b.startswith(q)) and c[b] >= 1), None)
        if b: return [['pessoa', pid, f'carga.{b}', 'soma', -1]]
    return []


def _fere(E, pid, fr):
    import estado
    p = E['gente'][pid]; x = min(p['pv'] - 1, max(1, round(fr * estado.pv_max(p)))); return [['pessoa', pid, 'pv', 'soma', -x]] if x > 0 else []


def _custou(p, ef):
    """o sangue que o cuidado tirou, em número (dito antes de o efeito entrar)"""
    x = -sum(e[4] for e in ef if e[2:4] == ['pv', 'soma']); return f": {x} de PV (de {p['pv']}, ficam {p['pv'] - x})" if x else ''


def _outro_metal(E, pid, iid):
    L = [x for x in E['itens']['itens'].values() if x.get('dono') == pid and x.get('uso') and x['id'] != iid.rstrip('~') and x['tipo'] in ('arma', 'armadura', 'escudo') and x.get('material') not in ('couro', 'pano') and x['dur'][0] > 1]
    return max(L, key=lambda x: (x['dur'][0], x['id']), default=None)


def virada(E):
    """um dia de todas as peças de matéria de nome que têm dono vivo: os efeitos (um evento só, e nenhum se nada cobrou)"""
    import ceu, estado, noticias
    A = _A(); hoje = E['relogio']['dia']; conta = []; ef = [A.mef(k, 'sem_mana', None) for k, g in E['gente'].items() if 0 < ((g.get('marca') or {}).get('mat.sem_mana') or 0) < hoje]      # a Mana que o lírio apagou volta
    def tira(efs, *frases):      # o que esta peça cobra hoje: vai ao evento, à conta (`cobrou`) e, da primeira vez, à página do defeito
        efs = list(efs); conta.extend([(it, x) for x in efs] + [(it, '=' + x) for x in frases]); ef.extend(efs + (_sente(E, pid, n) if efs or frases else []))
    for it in [y for x in E['itens']['itens'].values() if x.get('materia_de') in MAT for y in faces(x)]:      # o corpo, e a alma do casamento como peça à parte (o registro dela é `IID~`; o que se gasta é a peça de verdade)
        iid = it['id']; real = it.get('dele') or iid; n = it['materia_de']; pid = it.get('dono'); p = E['gente'].get(pid)
        if not p or p['estado'] != 'vivo': continue
        r = A.da_peca(E, iid); uso = bool(it.get('uso')); s = None if real != iid else MAT[n]['segunda']; q = A._como_esta(E, it); d = q.get('d', 0); lid = p['lugar']; pe = lambda c, v: A.pe(iid, c, v); sede = lambda ch: estado.sorte(E, f'materiais|{ch}|{iid}').random()
        # a mão que a leva
        m = r.get('mao')
        if not m or m[0] != pid:
            if m and real == iid: ef += A.passou(E, m[0], it, pid)
            ef.append(pe('mao', [pid, hoje])); m = [pid, hoje]
            if MAT[n]['vivo'] and (r.get('viva') or {}).get('dono') != pid: ef.append(pe('viva', dict(comeu=hoje, dono=pid, desde=hoje, feito=0, dom=0)))
        if s and not r.get('segunda'):
            if s == 'tempo' and hoje - m[1] >= 91 or s == 'silêncio' and uso and (A.mm(p, 'pediu') or 0) // M.BLOCOS_DIA + 1 <= hoje - 7 and hoje - m[1] >= 7: ef += acorda_ef(E, iid, pid)
            elif not p.get('jogador') and p.get('nivel', 0) >= 30 and hoje % M.ESTACAO == 1 and hoje - m[1] >= 91 and sede('acorda') < .10: ef += acorda_ef(E, iid, pid)
        # o sono do trato
        x = r.get('dorme')
        if x == 'até o próximo inverno' and _inverno(E) or x == 'até ver um morto' and any(g['estado'] == 'morto' and (g.get('morte') or {}).get('onde') == lid and hoje - ((g.get('morte') or {}).get('dia') or -99) <= 3 for g in E['gente'].values()) \
                or x == 'até você saber um nome' and (not p.get('jogador') or A.pagina(p, f'mat/{n}@nome')) or isinstance(x, int) and x <= hoje: ef.append(pe('dorme', None))
        if r.get('porta') and r['porta'][1] > hoje and r['porta'][0] == lid and sede('porta') < .1: conta.append((it, ['pessoa', pid, 'sono', 'soma', 2])); ef.append(conta[-1][1])
        b = r.get('bolor')
        if b and hoje > b[1] and (hoje - b[1]) % 7 == 0:
            es = E['lugares'][b[0]].get('estoque') or {}; xs = [['estoque', b[0], c, 'soma', -(es[c] // 10)] for c in sorted(es) if c.partition(':')[0] in ('madeira', 'couro', 'erva') and es[c] >= 10]; ef += xs
            if lid == b[0]: conta += [(it, x) for x in xs]      # longe dali, ele não vê o bolor comer
            if hoje - b[1] >= 56: ef.append(pe('bolor', None))
        if n == 'cobre-irmão': ef += _irmas(E, it, r, d, conta)
        if MAT[n]['vivo']: ef += _vivo(E, it, r, pid, p, hoje, ef, conta) if A.cobra(it) else []; continue
        if n == 'avô-da-mata': continue
        # guardada fora do corpo
        if n == 'erva-andeja' and not uso and d and sede('anda') < d / 30:
            v = sorted(k for k, l in E['lugares'].items() if l.get('tipo') in M.POVOADOS and k != lid)
            if v:
                para = estado.sorte(E, f'materiais|aonde|{iid}').choice(v); tira([], SUMIU + ': andou de noite'); ef += [['item', real, 'dono', 'poe', None], ['item', real, 'onde', 'poe', para]] + noticias.nova(E, para, f"acharam {estado.em(E, para)} uma peça que ninguém perdeu ali: {it['nome']}", peso=1, tags=['achado'], ja=ef)
            continue
        if not d or not uso and n not in ('ouro-dormido', 'chapéu-de-coveiro', 'barrilheira', 'chumbo-doce', 'amieiro-afogado', 'bronze-da-maré', 'cobre-de-raiz'): continue
        c, prata = _resta(E, pid, ef); tempo = ceu.nome(E, lid, pid=pid) if lid else ''
        if n == 'ferro-do-brejo':
            if not r.get('ult'): ef.append(pe('ult', hoje))
            elif hoje - r['ult'] >= 10 / d:
                o = _outro_metal(E, pid, iid); ef.append(pe('ult', hoje))
                if o and not _de_ess(E, pid, 'sal'): tira([['item', o['id'], 'dur', 'soma', -1]])
        elif n == 'cobre-de-raiz':
            if not r.get('bebeu') or tempo == 'chuva' or _de_ess(E, pid, 'água'):
                if r.get('bebeu') != hoje: ef.append(pe('bebeu', hoje))
            elif hoje - r['bebeu'] == int(7 / d) + 1: tira([], 'secou: não faz nada até beber')
        elif n == 'ferro-de-ceifa':
            desde = max(A.mm(p, 'luta') or 0, (p.get('marca') or {}).get('luta_dia') or 0, r.get('ult') or 0, m[1]); x = hoje - desde - round(14 / d)
            if 0 <= x < 3: tira(_fere(E, pid, .05))
        elif n == 'chumbo-doce':
            if c.get('comida', 0) >= 1 and A.colhe(E, pid).get('sal') != 1 and sede('doce') < d / 6 * (.5 if A._povo_de(p) == 'anão' else 1): tira([['pessoa', pid, 'carga.comida', 'soma', -1]] + _fere(E, pid, .08))
        elif n == 'amieiro-afogado':
            if not r.get('molhou') or tempo in ('chuva', 'lama') or A._lugar_tem(E, lid, 'rio'):
                if hoje - (r.get('molhou') or 0) >= 7: ef.append(pe('molhou', hoje))
            elif hoje - r['molhou'] > 20 / d and it['dur'][0] > 1: tira([['item', real, 'dur', 'soma', -min(it['dur'][0] - 1, 2 if tempo == 'calor' else 1)]])
        elif n == 'barrilheira':
            tira(_come(E, pid, ['erva:0'], ef) if not d < 1 or hoje % 2 else [])
            if tempo == 'chuva' and estado.fora(E, pid): tira([], 'calou na chuva, até amanhã'); ef.append(pe('dorme', hoje + 1))
        elif n == 'chapéu-de-coveiro':
            tira([] if d < 1 and hoje % 2 else [['pessoa', pid, 'carga.comida', 'soma', -min(c['comida'], _num(max(1, d)))]] if c.get('comida', 0) >= 1 and A.colhe(E, pid).get('sal') != 1 else [])
        elif n == 'ouro-dormido':
            x = min(c.get('comida', 0), max(1, _num(3 * d)))
            tira([['pessoa', pid, 'carga.comida', 'soma', -x]] if x >= 1 else [['pessoa', pid, 'moedas', 'soma', -max(1, int(prata * .01 * d))]] if prata >= 1 else _fere(E, pid, .03))
        elif n == 'bronze-da-maré':
            if sede('toca') < d / 10: tira([['pessoa', pid, 'sono', 'soma', 2]]); ef += noticias.nova(E, lid, f"um toque de sino acordou {estado.em(E, lid)}, e não há sino", peso=1, tags=['estranho'], ja=ef)
        elif n == 'osso-de-alba':
            x = r.get('doentes')
            if x and x[0] == lid and hoje - x[1] >= 1:
                import gente
                v = sorted(k for k, g in E['gente'].items() if g['estado'] == 'vivo' and not g.get('jogador') and g.get('lugar') == lid); k = estado.sorte(E, f'materiais|doente|{iid}').choice(v) if v else None
                ef += (gente.lembra(E, k, pid, 'não atendeu os doentes que vieram atrás da luz', -1) if k else []) + [pe('doentes', None)]; tira([], 'trouxe doentes que ninguém atendeu, e eles lembram')
        if r.get('solto_doi') and hoje % 10 == 0 and it['dur'][0] > 1: conta.append((it, ['item', real, 'dur', 'soma', -1])); ef.append(conta[-1][1])
    ef = _junta(E, ef); _reparte(E, conta, ef); return ef


def _teto(E, x):
    """até onde esta soma pode descer: a carga, a prata e o estoque a zero; o PV e a durabilidade a 1 (defeito não mata nem quebra)"""
    import estado
    a, i, c = x[:3]
    if a == 'pessoa':
        p = E['gente'][i]
        if c.startswith('carga.'): return (p.get('carga') or {}).get(c[6:], 0)
        return p.get('moedas') or 0 if c == 'moedas' else max(0, p['pv'] - 1) if c == 'pv' else None
    if a == 'estoque': return (E['lugares'][i].get('estoque') or {}).get(c, 0)
    return max(0, E['itens']['itens'][i]['dur'][0] - 1) if a == 'item' and c == 'dur' else None


def _junta(E, ef):
    """a mesma coisa mexida por duas peças no mesmo dia (a carga, a prata, o PV, a durabilidade, o estoque): um efeito só, que nunca passa do que há. Sem isto, duas que comem no mesmo dia derrubavam a virada"""
    out = []; ja = {}
    for x in ef:
        k = tuple(x[:4]) if len(x) == 5 and x[3] == 'soma' and isinstance(x[4], (int, float)) and x[0] in ('pessoa', 'item', 'estoque', 'lugar') else None      # (a lembrança também se soma, mas é uma linha a mais, não um número)
        if k and k in ja: ja[k][4] += x[4]
        else:
            x = list(x); out.append(x)
            if k: ja[k] = x
    for x in ja.values():
        if x[4] < 0 and (t := _teto(E, x)) is not None: x[4] = -min(-x[4], t)
    return [x for x in out if not (len(x) == 5 and x[3] == 'soma' and x[4] == 0)]


def _de_ess(E, pid, ess): return any(x.get('dono') == pid and x.get('uso') and MAT[x['materia_de']]['essencia'] == ess for x in E['itens']['itens'].values() if x.get('materia_de') in MAT)


def _sente(E, pid, n):
    """o defeito sofrido uma vez vai ao caderno do jogador"""
    A = _A(); return A.pag(E, pid, f'mat/{n}@defeito', f"{A._chama(E, pid, n)}, o que cobra: {A.defeito_diz(n)}") if E['gente'][pid].get('jogador') else []


def _irmas(E, it, r, d, conta):
    """metade do que uma das duas peças perdeu, a outra perde também (se estão a menos de um dia uma da outra)"""
    A = _A(); o = E['itens']['itens'].get(r.get('par'))
    if not o: return []
    a, b = it['dur'][0], o['dur'][0]; v = r.get('dur') or [a, b]; pa, pb = max(0, v[0] - a), max(0, v[1] - b); ef = []
    da, db = E['gente'].get(it.get('dono')) or {}, E['gente'].get(o.get('dono')) or {}
    if da.get('lugar') and da.get('lugar') == db.get('lugar'):
        x, y = min(a - 1, _num(pb * .5 * d)), min(b - 1, _num(pa * .5 * d))
        if x > 0: ef.append(['item', it['id'], 'dur', 'soma', -x]); conta.append((it, ef[-1])); a -= x
        if y > 0: ef.append(['item', o['id'], 'dur', 'soma', -y]); conta.append((o, ef[-1])); b -= y
        if ef: ef += _sente(E, it['dono'], it['materia_de'])
    return ef + ([A.pe(it['id'], 'dur', [a, b])] if [a, b] != v or 'dur' not in r else [])


def _vivo(E, it, r, pid, p, hoje, ja, conta):
    """a fome e a queixa de uma peça viva do jogador, e o que ela dá depois de 40 dias"""
    import estado
    if not p.get('jogador'): return []
    A = _A(); n = it['materia_de']; iid = it['id']; v = r.get('viva')
    if not v or v.get('dono') != pid: return []
    f = fase(E, it, r); d = hoje - v['comeu']; k = prazo(E, it); ef = []
    if n == 'roseira-da-penha' and not recusa(E, it):      # o sol de um dia claro, ao ar livre, a alimenta sem ninguém fazer nada
        import ceu
        if it.get('uso') and ceu.nome(E, p['lugar'], pid=pid) in ('limpo', 'calor', 'vento') and (estado.fora(E, pid)) and v['comeu'] != hoje: return [A.pe(iid, 'viva', dict(v, comeu=hoje))]
    if n == 'avô-da-mata':
        q = len([1 for x_, y in ((p.get('marca') or {}).get('caderno') or {}).items() if y and not x_.startswith(f'mat/{n}') and (y.get('d') or 0) > v['comeu']])
        if q: return [A.pe(iid, 'viva', dict(v, comeu=hoje))]
        if r.get('fala_só') and hoje % M.ESTACAO == 1: import noticias; conta.append((it, '=falou o que não devia, e a rua repete')); ef += noticias.nova(E, p['lugar'], f"contam por aí um segredo de {p['nome']}, com palavras que só ele saberia", peso=1, tags=['boato'])
    if d > k and _A().dose(it) and f in ('queixa', 'murcha', 'ok'):
        q0 = len(ef)
        if n == 'boca-do-brejo': ef += _come(E, pid, ['comida', 'erva:', 'couro:'], ja)
        elif n == 'vespeiro-azul': ef += _fere(E, pid, .03)
        elif n == 'roseira-da-penha' and (d - k) % k == 1: ef.append(['ferida', pid, 'abre', 'braços', False])
        elif n == 'avô-da-mata': ef.append(['pessoa', pid, 'sono', 'soma', 2])
        conta += [(it, x) for x in ef[q0:]]
        if d == k + 1: ef += _sente(E, pid, n)
    if f == 'murcha' and v.get('desde') != hoje and not v.get('dom'): ef.append(A.pe(iid, 'viva', dict(v, desde=hoje)))
    elif 'dele' not in it and f in ('ok', 'queixa') and v.get('feito') and not v.get('dom') and hoje - v['desde'] >= TM.DOM_DIAS and VIVOS[n]['dom']: ef += [A.pe(iid, 'viva', dict(v, dom=1, dom_dia=hoje)), ['item', iid, 'historia', 'junta', f'Dia {hoje}: tomou gosto por {p["nome"]}']]
    return ef


@G.em('bloco', 40)
def _bloco(E, pid, esforco, dorme):
    """o que as peças cobram a cada bloco: o sono da gorda, o aperto da pele, a memória do azougue, o peso do chumbo, o corpo que paga o amanhã"""
    A = _A(); its = [it for it in E['itens']['itens'].values() if it.get('dono') == pid and it.get('uso') and it.get('materia_de') in MAT]
    p = E['gente'][pid]; hoje = E['relogio']['dia']; b = E['relogio']['bloco']; ef = []; conta = []
    def tira(*x): conta.append((it, list(x))); ef.append(list(x)); ef.extend(_sente(E, pid, n))
    if A.mm(p, 'cobra') is not None and dorme:
        x = (A.mm(p, 'dormiu') or 0) + 1
        ef += [A.mef(pid, 'cobra', None), A.mef(pid, 'dormiu', None)] if x >= 4 or A.mm(p, 'cobra') < hoje else [A.mef(pid, 'dormiu', x)]
    for it in [y for x in its for y in faces(x)]:
        n = it['materia_de']; r = A.da_peca(E, it['id']); d = A._como_esta(E, it)['d'] if n in ('chumbo-manso', 'azougue-velho', 'couro-de-inverneira', 'pele-de-trasgo') else 0
        if n == 'chumbo-manso' and d and esforco in ('leve', 'pesado') and (hoje * M.BLOCOS_DIA + b) % max(1, round(4 / d)) == 0 and estadofora(E, pid): tira('pessoa', pid, 'cansaco', 'soma', 1)
        elif n == 'azougue-velho' and A.cobra(it) and dorme and (r.get('lembra') or 0) >= hoje: tira('pessoa', pid, 'sono', 'soma', 1)
        elif n == 'couro-de-inverneira' and d and it.get('jeito') != 'seca':
            if _inverno(E) and not dorme and b in M.ESCUROS: tira('pessoa', pid, 'sono', 'soma', max(1, _num(d)))
            elif not dorme and esforco == 'pesado' and __import__('ceu').nome(E, p['lugar'], pid=pid) == 'calor': tira('pessoa', pid, 'cansaco', 'soma', 1)
        elif n == 'pele-de-trasgo' and d and p.get('jogador') and fase(E, it, r) in ('queixa', 'murcha') and hoje - (r.get('viva') or {}).get('comeu', hoje) > prazo(E, it) and esforco in ('leve', 'pesado'): tira('pessoa', pid, 'cansaco', 'soma', 1)
        if dorme == 'chao' and 'dele' not in it and MAT[n].get('segunda') == 'gelo' and not r.get('segunda') and _inverno(E) and estadofora(E, pid): ef += acorda_ef(E, it['id'], pid)
    if conta: import corpo; _reparte(E, conta, _junta(E, ef), lambda c: sum(x[4] for x in corpo.bloco(E, pid, esforco, dorme) if x[:4] == ['pessoa', pid, c, 'soma']))
    return ef


def estadofora(E, pid): import estado; return bool(estado.fora(E, pid))


# ====================================================================================================== A ESTRADA, A FALA, A OFICINA
def _usa(E, pid, *nomes):
    """as doses das peças que ele usa entre estas: {nome: dose}"""
    A = _A(); out = {}
    for y in (y for it in E['itens']['itens'].values() if it.get('dono') == pid and it.get('uso') and it.get('materia_de') in MAT for y in A.cobradores(it)):
        if y['materia_de'] in nomes: out[y['materia_de']] = max(out.get(y['materia_de'], 0), A._como_esta(E, y)['d'])
    return out


def _marca_de(E, pid, campo): A = _A(); return any(A.da_peca(E, it['id']).get(campo) for it in E['itens']['itens'].values() if it.get('dono') == pid and it.get('uso') and it.get('materia_de') in MAT)


@G.em('passiva', 40)
def _passiva(E, p, gancho, ctx):
    if E is None or gancho not in ('escondido', 'fuga', 'rastro'): return 0
    pid = next((k for k, q in E['gente'].items() if q is p), None)
    if not pid: return 0
    if gancho == 'fuga': return -_num(6 * _usa(E, pid, 'ferro-de-soleira').get('ferro-de-soleira', 0))
    if gancho == 'rastro':
        d = _usa(E, pid, 'couro-de-inverneira').get('couro-de-inverneira', 0) if _inverno(E) else 0
        return -_num(4 * d) + (4 if any(it.get('tom') == 'chamado' for it in E['itens']['itens'].values() if it.get('dono') == pid and it.get('uso') and it.get('materia_de') in MAT) else 0)
    u = _usa(E, pid, 'ferro-sineiro', 'cobre-de-brasa', 'ouro-dalva'); v = -8 * u.get('ferro-sineiro', 0) - 40 * min(1, u.get('ouro-dalva', 0)) - (6 * u.get('cobre-de-brasa', 0) if E['relogio']['bloco'] in M.ESCUROS else 0)
    return _num(v - (8 if _marca_de(E, pid, 'assobia') else 0) - (3 if _marca_de(E, pid, 'repete') else 0))


@G.em('fala.conta', 40)
def _fala(E, pid, ouvinte, degrau, jeito):
    import fala
    u = _usa(E, pid, 'ouro-dalva', 'prata-viúva', 'chumbo-mudo', 'pele-de-pantera')
    if not u: return []
    o = E['gente'].get(ouvinte) or {}; L = []
    if u.get('chumbo-mudo'): L.append((-_num(4 * u['chumbo-mudo']), 'a voz que não sai direito'))
    if u.get('ouro-dalva') and getattr(fala, 'CAMINHO', None) == 'mentira': L.append((-_num(8 * u['ouro-dalva']), 'a luz no rosto de quem mente'))
    if u.get('prata-viúva') and not any(m.get('de') == pid for m in o.get('memoria') or []): L.append((-_num(2 * u['prata-viúva']), 'a sombra que a peça faz'))
    if u.get('pele-de-pantera') and not _nobre(E, pid) and (o.get('papel') or o.get('oficio')) in ('guarda', 'capitão', 'senhor'): L.append((-_num(4 * u['pele-de-pantera']), 'a pele que a lei não deixa vestir'))
    return L


def _nobre(E, pid): return (E['gente'][pid].get('papel') or '') in ('nobre', 'senhor', 'rei')


@G.em('fala.depois', 60)
def _pediu(E, pid, ouvinte, ok, jeito):
    """a data do último pedido: o trato calado e a essência do silêncio a leem. Só se escreve de quem tem o que a leia"""
    import estado
    A = _A()
    if any(o.get('quem') == pid and A._tem(o) and A._tr(o['peca'])[0].get('calado') for o in (E['itens'].get('obras') or {}).values()) or any(it.get('dono') == pid and (MAT.get(it.get('materia_de')) or {}).get('segunda') == 'silêncio' for it in E['itens']['itens'].values()):
        A._aplica(E, pid, 'fala', [A.mef(pid, 'pediu', estado.agora(E))], f"{E['gente'][pid]['nome']} pediu uma coisa a alguém")
    return []


@G.em('viagem.bloco', 40)
def _estrada(E, pid, v):
    """o fio que chama: cada bloco de estrada na chuva"""
    import ceu, estado
    d = _usa(E, pid, 'fio-de-trovão').get('fio-de-trovão', 0)
    if not d or _de_ess(E, pid, 'terra') or ceu.nome(E, E['gente'][pid]['lugar'], pid=pid) != 'chuva' or estado.sorte(E, f'materiais|raio|{pid}').random() >= d / 20: return []
    fere = _fere(E, pid, .10); x = -fere[0][4] if fere else 0; cobrou(E, next(y for it in E['itens']['itens'].values() if it.get('dono') == pid and it.get('uso') and it.get('materia_de') in MAT for y in _A().cobradores(it) if y['materia_de'] == 'fio-de-trovão'), 'pv' if x else '=chamou um raio', x or 1, dito=True)
    _A()._aplica(E, pid, 'viagem', fere + _sente(E, pid, 'fio-de-trovão'), f"um raio cai na estrada, em cima de {E['gente'][pid]['nome']}"); return [f"Um clarão, e o chão some: o raio achou {E['gente'][pid]['nome']} ({x} de PV)."]


@G.em('viagem.encontro', 60)
def _noite(enc, E, pid, v):
    """a goela de aviso e o vespeiro que tomou gosto: ninguém os pega dormindo. E a soleira riscada, por uma noite"""
    if not isinstance(enc, dict) or not v.get('acampa'): return None
    A = _A(); p = E['gente'][pid]
    if A.mm(p, 'soleira') == E['relogio']['dia'] and _morto(enc): return False
    if enc.get('viu') != 'nós' and any(it.get('tom') == 'aviso' or it['materia_de'] == 'vespeiro-azul' and (A.da_peca(E, it['id']).get('viva') or {}).get('dom') for it in E['itens']['itens'].values() if it.get('dono') == pid and it.get('uso') and it.get('materia_de') in MAT): return dict(enc, viu='nós')
    return None


def _morto(enc):
    import estado
    e = estado.especie(enc.get('especie')) or {}; return 'sem vida' in (e.get('tracos') or ()) or 'imaterial' in (e.get('tracos') or ())


@G.em('viagem.chega', 40)
def _chega(E, pid):
    A = _A(); L = []; lid = E['gente'][pid]['lugar']
    for it in [y for x in E['itens']['itens'].values() if x.get('dono') == pid and x.get('uso') and x.get('materia_de') in MAT for y in faces(x)]:
        n = it['materia_de']; r = A.da_peca(E, it['id']); ef = []
        if n == 'osso-de-alba' and A._como_esta(E, it)['d'] and not A._como_esta(E, it).get('gasto'):
            ef.append(A.pe(it['id'], 'doentes', [lid, E['relogio']['dia']])); L.append(f"A notícia chegou antes dele: há doentes à espera na porta. Atender é 1 bloco (`materiais.py cuida {it.get('dele') or it['id']}`); quem não atende, eles lembram.")
        if 'dele' not in it and MAT[n].get('segunda') == 'passagem' and not r.get('segunda'):
            v = r.get('chao') or []
            if lid not in v: ef.append(A.pe(it['id'], 'chao', v + [lid]) ); ef += acorda_ef(E, it['id'], pid) if len(v) >= 4 else []
        A._aplica(E, pid, 'viagem', ef, f"{E['gente'][pid]['nome']} chega")
    return L


@G.em('ermo.entra', 40)
def _ermo(E, pid, lid):
    """o que as peças chamam no ermo: o lobo atrás da pele do guia, quem voa atrás da goela, os mortos atrás da candeia. Vêm do ermo do lado, e ficam"""
    u = _usa(E, pid, 'couro-do-guia', 'goela-de-harpia', 'candeia-de-cova'); l = E['lugares'].get(lid) or {}; bs = l.get('bichos') or {}
    if not u or not bs: return []
    import estado
    quer = {'couro-do-guia': lambda e: e == 'lobo', 'goela-de-harpia': lambda e: 'voa' in (estado.especie(e).get('tracos') or ()) and l.get('habitat') in ('serra', 'ruína'), 'candeia-de-cova': lambda e: 'sem vida' in (estado.especie(e).get('tracos') or ())}
    ef = []; tt = l.get('teto') or {}
    for n, d in u.items():
        for b in sorted(bs):
            if d and estado.especie(b) and not estado.especie(b).get('chefe') and quer[n](b) and 1 <= bs[b] < tt.get(b, 0) * 1.5: ef += [['lugar', lid, f'bichos.{b}', 'soma', 1 if d < 2 else 2]] + _sente(E, pid, n)
    _A()._aplica(E, pid, 'coletar', ef, f"alguma coisa vem atrás de {E['gente'][pid]['nome']} {estado.em(E, lid)}"); return ['Alguma coisa no ermo se virou para o lado dele.'] if ef else []


@G.em('sala.entra', 60)
def _sala(E, pid, sid):
    A = _A(); ef = []
    for it in E['itens']['itens'].values():
        if it.get('dono') == pid and it.get('uso') and (MAT.get(it.get('materia_de')) or {}).get('segunda') == 'luz' and not A.da_peca(E, it['id']).get('segunda'):
            v = A.da_peca(E, it['id']).get('salas') or []
            if sid not in v: ef += [A.pe(it['id'], 'salas', v + [sid])] + (acorda_ef(E, it['id'], pid) if len(v) >= 9 else [])
    A._aplica(E, pid, 'masmorra', ef, f"{E['gente'][pid]['nome']} entra numa sala"); return []


@G.em('conserto', 40)
def _conserto(E, pid, iid, q):
    A = _A(); it = E['itens']['itens'].get(iid) or {}
    if it.get('materia_de') not in MAT: return
    ef = [A.pe(y['id'], 'dorme', None) for y in faces(it) if A.da_peca(E, y['id']).get('dorme') == 'até o conserto']
    if MAT[it['materia_de']].get('segunda') == 'podridão' and it['dur'][0] - q <= 1: ef += acorda_ef(E, iid, it.get('dono'))
    A._aplica(E, pid, 'consertar', ef, f"{it['nome']} volta a responder" if ef else '')


@G.em('vencido', 60)
def _vencido(E, quem, nome, que, lid):
    """quem mata rendido: a luz do osso se apaga por um ano; e a promessa feita à mata se quebra"""
    if que != 'matou_rendido' or quem not in E['gente']: return
    A = _A(); ef = []
    for it in [y for x in E['itens']['itens'].values() if x.get('dono') == quem and x.get('materia_de') in MAT for y in faces(x)]:
        if it.get('materia_de') == 'osso-de-alba': ef.append(A.pe(it['id'], 'dorme', E['relogio']['dia'] + M.ANO)); cobrou(E, it, '=apagou-se por um ano: quem se rendeu morreu na sua mão')
        elif it.get('materia_de') == 'avô-da-mata' and 'rendido' in str(it.get('promessa') or ''): ef.append(A.pe(it['id'], 'dorme', 'até o reparo do que se prometeu')); cobrou(E, it, '=calou: a promessa feita a ela se quebrou')
    A._aplica(E, quem, 'variedade', ef, 'uma luz se apaga')


@G.em('obra.valor', 60)
def _maos_rachadas(c, E, pid, o):
    import oficio
    if o.get('tipo') == 'forjar' and (_A().mm(E['gente'][pid], 'rachadas') or 0) >= E['relogio']['dia']: oficio.na_parte(c, 'tecnica', 'as mãos rachadas', -2)
    return c


# ---- o que o trato deixou na peça que nasceu
def nasceu(E, pid, iid, o, n, da):
    import estado, gente, noticias
    A = _A(); hoje = E['relogio']['dia']; p = E['gente'][pid]; it = E['itens']['itens'][iid]; pc = o['peca']; com = pc.get('com') or pc.get('ligado'); ef = [A.pe(iid, 'mao', [it.get('dono') or pid, hoje])]; L = []; m = da.get('marca'); lid = p['lugar']
    if MAT[n]['vivo']: ef.append(A.pe(iid, 'viva', dict(comeu=hoje, dono=it.get('dono') or pid, desde=hoje, feito=0, dom=0)))
    if da.get('dorme'): ef.append(A.pe(iid, 'dorme', hoje + da['dorme'] if isinstance(da['dorme'], int) else da['dorme'])); L.append(f"O que há nela dorme: {'por ' + str(da['dorme']) + ' dias' if isinstance(da['dorme'], int) else da['dorme']}.")
    if da.get('fere'): ef.append(['ferida', pid, 'abre', 'braços', False]); L.append(f"{p['nome']} sai da obra com a mão ferida.")
    if m == 'dono:eu': ef.append(A.pe(iid, 'conhece', pid))
    elif m == 'dono:outro': ef += [A.pe(iid, 'conhece', com), A.pe(iid, 'outro', True)]
    elif m == 'noticia': ef += noticias.nova(E, lid, f"{p['nome']} acabou {estado.em(E, lid)} uma peça de que a rua inteira fala", peso=2, tags=['obra'], ja=ef)
    elif m == 'denuncia': ef += noticias.nova(E, lid, f"dizem que {p['nome']} trabalhou de noite uma coisa que não gosta de sol", peso=1, tags=['obra', 'boato'], ja=ef)
    elif m == 'sabe_medo': ef.append(A.pe(iid, 'medo', pid))
    elif m in ('runas_mudas', 'mana_seca'):
        for k in [k for k in A.gente_perto(E, pid) if E['gente'][k].get('feiticos')][:3]:
            ef += gente.lembra(E, k, pid, 'calou as runas daqui com o que forjou' if m == 'runas_mudas' else 'secou a minha Mana enquanto forjava', -2)
            if m == 'mana_seca' and (E['gente'][k].get('mana') or 0) >= 2: ef.append(['pessoa', k, 'mana', 'soma', -(E['gente'][k]['mana'] // 2)])
    elif m == 'porta_aberta': ef.append(A.pe(iid, 'porta', [lid, hoje + 30]))
    elif m == 'par':
        q2 = E['gente'].get(com) or {}; o2 = A._irma(E, com) if q2.get('estado') == 'vivo' else None
        if o2: ef.append(A.pe(iid, 'par', o2)); L.append(f"A outra metade entrou em {E['itens']['itens'][o2]['nome']}, de {E['gente'][com]['nome']}: o que uma sente, a outra sente.")
        else: L.append(f"A outra metade não entrou em peça nenhuma: {q2.get('nome', 'quem a levaria')} " + ('já não tem uma peça de uso que sirva' if q2.get('estado') == 'vivo' else 'morreu antes do fim') + f". Ela se perde, e {it['nome']} fica sem irmã.")
    elif m == 'irmão_solto': ef.append(A.pe(iid, 'solto_doi', True))
    elif m == 'mordida' and com and E['gente'][com]['estado'] == 'vivo': ef.append(['ferida', com, 'abre', 'braços', False]); L.append(f"O ouro mordeu a mão de {E['gente'][com]['nome']}.")
    elif m == 'letras' and p.get('jogador'): ef += A.pag(E, pid, f'mat/{n}@letras', f"{A._chama(E, pid, n)}: há letras na casca dela, de mão nenhuma, e ficaram na peça")
    elif m == 'mãos_rachadas': ef.append(A.mef(pid, 'rachadas', hoje + 3))
    elif m in ('assobia', 'parda', 'repete', 'gravada', 'fala_só'): ef.append(A.pe(iid, m, True))
    elif m in ('azar_dele', 'azar_meu'):
        q = pid if m == 'azar_meu' else com; ef.append(A.mef(q, 'azar', hoje + 30))
        if q != pid: ef += gente.lembra(E, q, pid, 'me fez estrear uma pele de azar', -4)
    elif m == 'bolor': ef.append(A.pe(iid, 'bolor', [lid, hoje]))
    elif m == 'furado': ef.append(A.pe(iid, 'voos', 4))
    if pc.get('trato') == 'meu': ef.append(A.pe(iid, 'jeito_meu', pid))
    A._aplica(E, pid, 'forjar', ef, f"{it['nome']} sai da bancada de {p['nome']}")
    return L


# ====================================================================================================== CUIDAR
# (o que se faz, o que gasta {bem: n}, por quantos dias (None: até desfazer), se cala a essência junto)
CUIDA = {
    'ferro-do-brejo': ('unta as peças de metal', {'erva:': 1}, 10, False), 'ferro-sineiro': ('embrulha a peça em pano', {'pano': 1}, None, True), 'ferro-ouriço': ('forra a mão com uma luva de couro Raro', {'couro:2': 1}, None, False),
    'cobre-de-brasa': ('põe a peça na bainha', {'couro:0': 1}, None, True), 'chumbo-doce': ('embrulha a peça em pano, longe da comida', {'pano': 1}, None, False), 'ouro-dalva': ('embrulha a peça em pano, com 1 de prata viúva', {'pano': 1, 'prata-viúva:3': 1}, None, True),
    'bronze-da-maré': ('afoga a peça num balde de água com sal', {'sal': 1}, 10, True), 'couro-do-guia': ('acende uma fogueira por noite', {'lenha': 2}, 10, False), 'barrilheira': ('guarda-a em saco de couro', {'couro:0': 1}, None, False),
    'goela-de-harpia': ('tapa a boca da peça com pano', {'pano': 1}, None, True), 'leite-de-surucucu': ('bebe uma gota do mesmo leite', {'leite-de-surucucu:1': 1}, 30, False), 'pele-de-pantera': ('põe uma capa por cima', {'couro:0': 1}, None, False),
    'seda-surda': ('põe uma capa molhada por cima', {'couro:0': 1}, 10, False), 'pele-do-lobisomem': ('põe sal na bainha', {'sal': 1}, 10, True), 'candeia-de-cova': ('cobre a chama com pano grosso', {'pano': 1}, None, True),
    'erva-andeja': ('amarra a peça com nó de espinheiro', {'madeira:0': 1}, None, True), 'chapéu-de-coveiro': ('enterra a peça em sal', {'sal': 2}, 20, False), 'pinho-da-queimada': ('molha a capa', {'pano': 1}, 10, False),
}


def _paga(E, pid, q):
    c = E['gente'][pid].get('carga') or {}; ef = []
    for b, n in q.items():
        k = next((k for k in sorted(c) if (k == b or b.endswith(':') and k.startswith(b)) and c[k] >= n), None)
        if not k: import estado; sys.exit(f"falta {n} de {_A().nome_na_tela(b, E['gente'][pid]) or (estado.nome_bem(b) if not b.endswith(':') else b[:-1] + ' (qualquer)')}. Nada mudou.")
        ef.append(['pessoa', pid, f'carga.{k}', 'soma', -n])
    return ef


def _qual_cuida(E, p, it, alma, solta):
    """de uma peça casada, qual das duas matérias recebe o cuidado: a peça, ou a alma dela vista à parte"""
    A = _A(); ys = A.cobradores(it) or [it]; hoje = E['relogio']['dia']
    if alma: return next((y for y in ys if y is not it), it)
    if len(ys) == 1: return ys[0]
    def falta(y):
        r = A.da_peca(E, y['id']); c = r.get('calma'); posto = bool(c and (c[0] is None or c[0] > hoje + 1) or r.get('forro') or r.get('lastro')); n = y['materia_de']
        if solta: return posto
        if MAT[n]['vivo']: return (r.get('viva') or {}).get('comeu') != hoje
        return not posto and bool(A.pagina(p, f'mat/{n}@defeito'))
    return next((y for y in ys if falta(y)), ys[0])


def cuida(E, pid, iid, solta=False, com=None, da=None):
    """dá à peça o que ela pede, ou desfaz o que se pôs nela (solta). Peça casada: cuida-se do que ela cobra e ainda não está cuidado, o corpo antes da alma; `IID~` diz que é da alma"""
    import ato, ceu, estado, gente
    A = _A(); p = E['gente'][pid]; it = E['itens']['itens'].get(iid.rstrip('~')) or sys.exit(f'não há a peça "{iid}". Nada mudou.')
    if it.get('materia_de') in MAT: it = _qual_cuida(E, p, it, iid.endswith('~'), solta)
    iid = it['id']; n = it.get('materia_de'); hoje = E['relogio']['dia']; r = A.da_peca(E, iid)
    if it.get('dono') != pid or n not in MAT: sys.exit('essa peça não é dele, ou não pede cuidado. Nada mudou.')
    if not MAT[n]['vivo'] and not A.pagina(p, f'mat/{n}@defeito'): sys.exit('ele não sabe o que a peça cobra, e não há como cuidar do que não se sabe. Nada mudou.')
    faz = lambda ef, txt: A._aplica(E, pid, 'consertar', ef, f"{p['nome']} cuida de {it['nome']}") and txt or txt
    def bloco(texto, **k):
        fez, pq = ato.passa(E, pid, 1, 'consertar', esforco='leve', texto=texto, **k)
        if not fez: sys.exit(f'não houve bloco para isto{": " + pq if pq else ""}')
    if solta:
        if not r.get('calma') and not r.get('forro') and not r.get('lastro'): sys.exit('não há o que desfazer. Nada mudou.')
        return faz([A.pe(iid, c, None) for c in ('calma', 'forro', 'lastro') if r.get(c)], 'Desfeito: ela volta a ser o que é, com o que dá e o que cobra.')
    if r.get('dorme') == 'até alguém aceitar a tira':
        if not com or not A._presente(E, pid, com): sys.exit('a tira pede alguém, aqui, que a aceite: com=PID. Nada mudou.')
        if gente.opiniao(E, com, pid)[0] < 2: sys.exit(f"{E['gente'][com]['nome']} olha a tira, e não a pega. Nada mudou.")
        return faz([A.pe(iid, 'dorme', None), A.pe(iid, 'ligado', com)], f"{E['gente'][com]['nome']} fecha a mão na tira. A peça acorda.")
    if r.get('bolor') and p['lugar'] == r['bolor'][0]:
        ef = _paga(E, pid, {'sal': 2, 'carvão': 2}); bloco(f"{p['nome']} queima um canto da oficina"); return faz(ef + [A.pe(iid, 'bolor', None)], 'O canto queimado, o bolor se foi.')
    if n == 'candeia-de-cova' and com in E['gente'] and E['gente'][com]['estado'] == 'morto':
        m = E['gente'][com].get('morte') or {}
        if m.get('onde') != p['lugar'] or hoje - m.get('dia', -99) > 30: sys.exit('a chama só fala com o morto daqui, de até 30 dias. Nada mudou.')
        bloco(f"{p['nome']} acende uma luz sobre um morto"); return f"A chama desce até a ferida. {_morte_diz(E, com)}"
    if MAT[n]['vivo']: return _cuida_viva(E, pid, it, r, com, faz, bloco)
    if n in CUIDA:
        q, gasta, dias, junto = CUIDA[n]; c = r.get('calma')
        if n == 'ferro-ouriço':
            import vestes_coro      # (variedade) a Luva de Fole já é a forra: não se gasta a luva de couro
            if 'fole' in vestes_coro.cortes_de(E, pid): q, gasta = 'pega a peça com a Luva de Fole', {}
        if c and (c[0] is None or c[0] > hoje + 1): sys.exit('já está feito. Nada mudou.')
        return faz(_paga(E, pid, gasta) + [A.pe(iid, 'calma', [None if dias is None else hoje + dias, int(junto)])], f"{p['nome']} {q}: ela se cala" + (f' por {dias} dias' if dias else ' até ele desfazer (`solta`)') + (', no que cobra e no que dá.' if junto else ', no que cobra.'))
    if n == 'aço-da-geada': return faz(_paga(E, pid, {'couro:1': 1}) + [A.pe(iid, 'forro', True)], 'Forrada de couro: metade do que se perdia.')
    if n == 'ferro-do-vento': return faz(_paga(E, pid, {'chumbo-manso:1': 1}) + [A.pe(iid, 'lastro', True), A.pe(iid, 'calma', [None, 0])], 'O chumbo no cabo a segura no chão; na primeira rodada da luta, ela ainda não canta.')
    if n == 'cobre-de-raiz': return faz(_paga(E, pid, {'erva:': 1}) + [A.pe(iid, 'bebeu', hoje)], 'O cobre bebe, e esverdeia.')
    if n == 'ferro-de-ceifa': ef = _fere(E, pid, .05); return faz(ef + [A.pe(iid, 'ult', hoje)], f'Uns pingos no gume{_custou(p, ef)}. Ele sossega, como depois de uma luta.')
    if n == 'amieiro-afogado': bloco(f"{p['nome']} põe a peça de molho"); return faz([A.pe(iid, 'molhou', hoje)], 'Uma noite de molho, e a madeira fecha.')
    if n == 'azougue-velho':
        if not (r.get('lembra') or 0) >= hoje: sys.exit('ele não lembra de nada, por ora. Nada mudou.')
        if not com or not A._presente(E, pid, com) or gente.opiniao(E, com, pid)[0] < 3: sys.exit('conta-se a alguém que goste dele, aqui: com=PID. Nada mudou.')
        bloco(f"{p['nome']} conta uma coisa a {E['gente'][com]['nome']}"); return faz([A.pe(iid, 'lembra', None)] + gente.lembra(E, com, pid, 'contou-me o que viu naquela luta', 1), f"{E['gente'][com]['nome']} ouve até o fim. Nesta noite, dorme-se.")
    if n == 'ouro-de-tolo':
        x = max(1, int(p['moedas'] * .05)); q = com if com and A._presente(E, pid, com) else sys.exit('a aposta é contra alguém daqui: com=PID. Nada mudou.')
        if p['moedas'] < 1: sys.exit('não há prata que perder. Nada mudou.')
        return faz([['pessoa', pid, 'moedas', 'soma', -x], ['pessoa', q, 'moedas', 'soma', x], A.pe(iid, 'calma', [hoje + 7, 0])], f"Ele perde {x} de prata de propósito para {E['gente'][q]['nome']}. O azar está pago por 7 dias.")
    if n == 'ouro-dormido':
        x = E['itens']['itens'].get(da) or sys.exit('ele quer uma peça Incomum ou melhor: da=ITEM. Nada mudou.')
        if nao := __import__('forja_alta').ocupada_nao(E, da): sys.exit(nao)
        if x.get('dono') != pid or x.get('uso') or x['cat'] < 1 or x['tipo'] not in ('arma', 'armadura', 'escudo', 'foco', 'amuleto', 'ferramenta') or da == iid.rstrip('~'): sys.exit('essa ele não come: uma peça sua, guardada, Incomum ou melhor. Nada mudou.')
        return faz([['item', da, 'some'], A.pe(iid, 'calma', [hoje + 30, 0])], f"{x['nome']} some no ouro, devagar, como neve. 30 dias de sossego.")
    if n == 'osso-de-alba':
        x = r.get('doentes')
        if not x or x[0] != p['lugar']: sys.exit('não há ninguém esperando. Nada mudou.')
        bloco(f"{p['nome']} atende os doentes"); v = sorted(k for k in A.gente_perto(E, pid) if not E['gente'][k].get('jogador')); k = estado.sorte(E, f'materiais|curado|{iid}').choice(v) if v else None
        return faz([A.pe(iid, 'doentes', None)] + (gente.lembra(E, k, pid, 'atendeu os doentes à porta', 1) if k else []), 'Um por um, até o último. Nem todos melhoram; todos agradecem.')
    if n == 'carvalho-do-raio':
        lid = estado.onde(E, pid)
        if ceu.nome(E, lid, pid=pid) != 'chuva':
            return faz([A.pe(iid, 'calma', [hoje + 1, 1])], 'Enterrada por uma noite: não estala, e não faz mais nada.')
        if r.get('raio'): sys.exit('já há um guardado ali dentro. Nada mudou.')
        if da != 'raio': sys.exit(f'chove, e a madeira zumbe. Erguê-la ao céu (1 bloco) guarda nela um raio para a próxima luta, 5 vezes em 6; na outra, o raio quer a mão: ferida grave. Se é isso, `materiais.py cuida {iid} da=raio`; enterrá-la por uma noite, só com o céu seco. Nada mudou.')
        bloco(f"{p['nome']} ergue uma peça na chuva")
        if estado.sorte(E, f'materiais|guarda-raio|{iid}').random() < 5 / 6: return faz([A.pe(iid, 'raio', True)], 'O cabelo se arrepia, a madeira zumbe, e o clarão entra nela e não sai. Na próxima luta, no primeiro golpe que ferir.')
        return faz([['ferida', pid, 'abre', 'braços', True]], 'O raio veio, e não quis a madeira: quis a mão. Uma ferida grave.')
    sys.exit(f"não há cuidado que a cale: {MAT[n]['anula']}. Nada mudou.")


def _cuida_viva(E, pid, it, r, com, faz, bloco):
    import ceu, estado, gente
    A = _A(); n = it['materia_de']; iid = it['id']; p = E['gente'][pid]; hoje = E['relogio']['dia']; v = r.get('viva') or dict(comeu=hoje, dono=pid, desde=hoje, feito=0, dom=0); f = fase(E, it, r); acorda = f == 'dorme'; ef = []
    if n == 'pele-de-trasgo':
        if acorda: ef = _paga(E, pid, {'comida': 1})
        if v.get('dom') == 1 and p.get('feridas'): ef += [['ferida', pid, 'sara', 0]]; v = dict(v, dom=2); extra = ' Ela se fecha em volta de uma ferida dele, e fica com ela.'
        else: extra = ''
        bloco(f"{p['nome']} apara uma peça"); return faz(ef + [['pessoa', pid, 'carga.couro:0', 'soma', 1], A.pe(iid, 'viva', dict(v, comeu=hoje))], 'Ele apara o que cresceu: rende 1 de couro Comum.' + extra)
    if n == 'boca-do-brejo':
        ef = _fere(E, pid, .05) if acorda else _paga(E, pid, {'comida': 1}); extra = ''
        if v.get('dom') == 1: ef.append(['pessoa', pid, f'carga.{A.chave(n)}', 'soma', 1]); v = dict(v, dom=2); extra = ' E devolve uma coisa: uma muda, inteira.'
        return faz(ef + [A.pe(iid, 'viva', dict(v, comeu=hoje))], (f'Prova o sangue dele{_custou(p, ef)}, e abre.' if acorda else 'Ela come 1 de comida.') + extra)
    if n == 'vespeiro-azul':
        if acorda and M.ESTACOES[((hoje - 1) % M.ANO) // M.ESTACAO] != 'primavera': sys.exit('dorme, e só o sol da primavera o acorda. Nada mudou.')
        return faz(_paga(E, pid, {'erva:': 1}) + [A.pe(iid, 'viva', dict(v, comeu=hoje))], 'Uma flor. O zumbido baixa.')
    if n == 'roseira-da-penha':
        if com:
            if v.get('dom') and (v.get('rosa') or -999) <= hoje - M.ESTACAO and A._presente(E, pid, com): return faz(gente.lembra(E, com, pid, 'deu-me uma rosa que não murcha', 2) + [A.pe(iid, 'viva', dict(v, rosa=hoje))], f"Uma rosa para {E['gente'][com]['nome']}. Enquanto {p['nome']} viver, não murcha.")
            sys.exit('não há rosa para dar agora. Nada mudou.')
        if acorda: ef = _fere(E, pid, .10); return faz(ef + [A.pe(iid, 'viva', dict(v, comeu=hoje))], f'Os espinhos bebem{_custou(p, ef)}, e a madeira esquenta.')
        if E['relogio']['bloco'] in M.ESCUROS or not ceu.aberto(E, estado.onde(E, pid)): sys.exit('quer sol: de dia, a céu aberto. Nada mudou.')
        bloco(f"{p['nome']} fica ao sol"); return faz([A.pe(iid, 'viva', dict(v, comeu=hoje))], 'Um bloco de sol. A roseira se abre.')
    if n == 'avô-da-mata':
        if v.get('dom') and com and com in E['gente'] and E['gente'][com]['estado'] == 'morto' and (v.get('lembrou') or -999) <= hoje - M.ESTACAO:
            faz([A.pe(iid, 'viva', dict(v, lembrou=hoje))], ''); return f'Ele lembra. {_morte_diz(E, com)}'
        if acorda: bloco(f"{p['nome']} fala sozinho, baixo"); return faz([A.pe(iid, 'viva', dict(v, comeu=hoje))], 'Ele conta um segredo à madeira. Ela acorda.')
        sys.exit('quer novidade: uma página nova no caderno, e só isso. Nada mudou.')
    sys.exit('não há o que ele possa fazer por ela agora. Nada mudou.')


# ====================================================================================================== A MATÉRIA CRUA NA MÃO
def _morte_diz(E, k):
    """o que o mundo tem escrito da morte de alguém: onde, quando, e o que ficou com o corpo"""
    import estado
    q = E['gente'][k]; m = q.get('morte') or {}; o = E['lugares'].get(m.get('onde')); v = [E['itens']['itens'][i]['nome'] for i in m.get('vestia') or [] if i in E['itens']['itens']]
    return f"{q['nome']}: {estado.em(E, m['onde']) if o else 'longe daqui'}, no Dia {m.get('dia', '?')}, de {M.BLOCOS[m.get('bloco') or 0]}" + (f"; tinha consigo {', '.join(v[:3])}" if v else '') + (f"; {m['prata']} de prata ficaram com o corpo" if m.get('prata') else '') + '.'


def usa(E, pid, bem, a):
    """o que se faz com a matéria sem forja: a soleira riscada, o chá que leva longe, o adubo, a flor que apaga"""
    import ato, estado
    A = _A(); p = A._pede_marco(E, pid); n = A._bem(E, pid, bem); hoje = E['relogio']['dia']; gasta = [A._gasta(n, 1, pid)]; fim = lambda ef, txt, tipo='esperar', t='usa uma coisa que trazia': (A._aplica(E, pid, tipo, gasta + ef, f"{p['nome']} {t}"), txt)[1]
    if not A.conhece(p, n): sys.exit('ele não sabe para que serve, e adivinhar custa caro. Nada mudou.')
    if n == 'barrilheira': return fim([A.mef(pid, 'soleira', hoje)], 'Uma linha branca na soleira. Esta noite, morto e espírito não passam dali.')
    if n == 'erva-andeja':
        if estado.fora(E, pid) or __import__('sombra').presa(E): sys.exit('daqui a raiz não acha caminho. Nada mudou.')
        v = [k for k, l in sorted(E['lugares'].items()) if l.get('tipo') in M.POVOADOS and k != p['lugar']]; o = E['lugares'][p['lugar']]
        v = sorted(v, key=lambda k: ((E['lugares'][k].get('x', 0) - o.get('x', 0)) ** 2 + (E['lugares'][k].get('y', 0) - o.get('y', 0)) ** 2, k))[:4]; para = estado.sorte(E, f'materiais|andeja|{pid}').choice(v)
        fez, pq = ato.passa(E, pid, 6, 'dormir', dorme='chao', texto=f"{p['nome']} dorme fundo", mais=lambda i: gasta if i == 0 else [], para=False)
        if fez < 6: return f'O sono se partiu no meio, e ele acorda onde estava{": " + pq if pq else ""}.'
        A._aplica(E, pid, 'viagem', [['pessoa', pid, 'lugar', 'poe', para], ['pessoa', pid, 'cansaco', 'soma', 6]], f"{p['nome']} acorda {estado.em(E, para)}"); return f"Ele bebe, e anda dormindo. Acorda {estado.em(E, para)}, com barro até os joelhos e o corpo moído."
    if n == 'chapéu-de-coveiro':
        lid = estado.onde(E, pid); l = E['lugares'][lid]; tt = l.get('veios_teto') or {}; vs = l.get('veios') or {}; ps = [k for k in sorted(tt) if k in MAT and MAT[k]['base'] in ('madeira', 'erva') and (vs.get(k, 0) < max(1, tt[k]))]
        if a: ps = A.quem_atende(E, p, ' '.join(a), ps) or [k for k in ps if A.raso(k) == A.raso(' '.join(a)) and A.sabe_que_ha(E, p, k)]
        if not ps: sys.exit('não há aqui planta que o adubo chame de volta. Nada mudou.')
        k = ps[0]; return fim([['lugar', lid, f'veios.{k}', 'soma', 1]] + ([['lugar', lid, f'veios_teto.{k}', 'poe', 1]] if not tt[k] else []), f"Ele enterra o chapéu ao pé do que falta. {'O que se arrancou volta a ter raiz ali.' if not tt[k] else 'O que se podou volta hoje.'}", 'coletar')
    if n == 'lírio-cego':
        alvo = a[0] if a else pid; it = E['itens']['itens'].get(alvo)
        if it:
            if it.get('dono') != pid or not it.get('encantos'): sys.exit('essa peça não tem encanto que apagar, ou não é dele. Nada mudou.')
            return fim([['item', alvo, 'encanto', 'apaga', i] for i in reversed(range(len(it['encantos'])))], f"A flor se fecha sobre {it['nome']}, e a runa vira risco. Para sempre.", 'encantar')
        q = E['gente'].get(alvo) or sys.exit(f'nem pessoa nem peça: "{alvo}". Nada mudou.')
        if alvo != pid and not A._presente(E, pid, alvo) or not q.get('maldicoes'): sys.exit('não há aqui maldição que apagar. Nada mudou.')
        return fim([['maldicao', alvo, q['maldicoes'][0]['id'], 'quebra', 'a flor cega']], f"A flor se fecha na mão de {q['nome']}, e leva uma coisa com ela.", 'maldicao')
    if n == 'avô-da-mata':
        k = next((k for k, q in E['gente'].items() if a and q['estado'] == 'morto' and (k == a[0] or A.raso(q['nome']) == A.raso(' '.join(a)))), None) or sys.exit('diga o nome de um morto. Nada mudou.')
        pg = sorted(x for x, y in ((p.get('marca') or {}).get('caderno') or {}).items() if y and x != f'mat/{n}'); perde = estado.sorte(E, f'materiais|avô|{pid}').choice(pg) if pg else None; t = _morte_diz(E, k)
        return fim([['pessoa', pid, f'marca.caderno.{perde}', 'poe', None]] if perde else [], f'Amarga, e de repente é outro que lembra. {t} Quando passa, ele procura uma coisa que sabia, e não acha.', 'estudar')
    sys.exit('crua, na mão, ela não faz nada. Nada mudou.')


# ====================================================================================================== A TELA
def peca_diz(E, it, p, q):
    """o que mais se vê da peça: quem ela conhece, o que dorme, o que está posto nela"""
    A = _A(); L = []; n = it['materia_de']; meu = it.get('dono') and E['gente'].get(it['dono']) is p
    if not meu: return L
    if q.get('dorme') and (not isinstance(q['dorme'], int) or q['dorme'] > E['relogio']['dia']): L.append('Dorme' + (f" até o Dia {q['dorme']}." if isinstance(q['dorme'], int) else f" {q['dorme']}."))
    if q.get('calma') and (q['calma'][0] is None or q['calma'][0] >= E['relogio']['dia']): L.append('Está contida' + (f" até o Dia {q['calma'][0]}." if q['calma'][0] else f" (`materiais.py cuida {it['id']} solta` desfaz)."))
    if it.get('ligado') in E['gente'] or q.get('ligado') in E['gente']: L.append(f"Ligada a {E['gente'][q.get('ligado') if q.get('ligado') in E['gente'] else it['ligado']]['nome']}.")
    if it.get('tom'): L.append(f"A nota dela: {it['tom']}.")
    if it.get('promessa'): L.append(f"Prometido a ela: {it['promessa']}.")
    if q.get('par') in E['itens']['itens']: L.append(f"A irmã dela está em {E['itens']['itens'][q['par']]['nome']}.")
    if q.get('raio'): L.append('Guarda um raio.')
    if q.get('voos') is not None: L.append('O que está preso lá dentro ' + ('está longe da borda.' if q['voos'] < 5 else 'está a três dedos da borda.' if q['voos'] < 9 else 'está a dois dedos da borda.' if q['voos'] < 12 else 'já não está.'))
    a = A.alma(it); r = A.da_peca(E, a['id']) if a else {}; hoje = E['relogio']['dia']
    if r.get('dorme') and (not isinstance(r['dorme'], int) or r['dorme'] > hoje): L.append('A alma dorme' + (f" até o Dia {r['dorme']}." if isinstance(r['dorme'], int) else f" {r['dorme']}."))
    if r.get('calma') and (r['calma'][0] is None or r['calma'][0] >= hoje): L.append('A alma está contida' + (f" até o Dia {r['calma'][0]}." if r['calma'][0] else f" (`materiais.py cuida {it['id']}~ solta` desfaz)."))
    if r.get('raio'): L.append('Guarda um raio.')
    return L + avisa(E, it, None)


def avisa(E, it, pid):
    """o que a peça dele pede hoje, numa linha curta, ou nada (a casada: o corpo e a alma)"""
    return [x for y in _A().cobradores(it) for x in _avisa(E, y, pid)]


def _avisa(E, it, pid):
    A = _A(); n = it['materia_de']; r = A.da_peca(E, it['id']); hoje = E['relogio']['dia']; v = r.get('viva')
    if v and MAT[n]['vivo']:
        x = recusa(E, it); f = fase(E, it, r); nome = it['nome']
        if x: return [f"{nome} não o quer: {x}."]
        return [f"{nome} se queixa (pede {VIVOS[n]['pede']}): {VIVOS[n]['queixa']}."] if f == 'queixa' else [f"{nome} murcha: pede {VIVOS[n]['pede']}."] if f == 'murcha' else [f"{nome} dorme. Acorda com {VIVOS[n]['acorda']}."] if f == 'dorme' else []
    if n == 'cobre-de-raiz' and r.get('bebeu') and A.dose(it) and hoje - r['bebeu'] > 7 / A.dose(it) and pid: return [f"{it['nome']} está seca: não faz nada até beber."]
    if n == 'osso-de-alba' and r.get('doentes') and pid: return ['Há doentes à espera na porta.']
    return []


def mestre_diz(E, pid):
    """o que só o Mestre vê: a peça dele que ainda guarda outra voz, e o que ela espera"""
    A = _A(); L = []
    for it in E['itens']['itens'].values():
        n = it.get('materia_de')
        if it.get('dono') != pid or n not in MAT: continue
        s = MAT[n].get('segunda')
        if s and not A.da_peca(E, it['id']).get('segunda'): L.append(f"{it['id']} ({n}) guarda {s}: acorda quando {TM.ACORDA[s][1]}")
    return L
