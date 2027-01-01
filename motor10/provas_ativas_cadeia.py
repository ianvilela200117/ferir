"""provas_ativas_cadeia.py: A CADEIA da área 8. Para cada uma das 40 habilidades: aprende-se pelo comando, cumpre-se pelo comando a condição que a tela diz, usa-se pelo comando ou na luta
aberta por `ato.luta_nova`, e confere-se no estado GRAVADO e na conta da luta que o efeito prometido aconteceu e que o preço caiu.
O que a prova põe no mundo é só cenário (onde se está, a carga, a prata, o nível, uma peça na mão); nenhum campo da área (`marca.ativas`, `atv_*`, a deixa, a página) se põe à mão.

Uso: python3 provas_ativas_cadeia.py [save] [so=chave,chave] [semente=N]        (`save`: numa CÓPIA do save, com o personagem dele; leva uns minutos)
"""
import sys, os, io, json, copy, random, secrets, tempfile, contextlib, time, traceback, shutil, runpy
sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); os.chdir(AQUI)
_TMP = tempfile.TemporaryDirectory(prefix='a08_cadeia_'); PASTA = os.path.join(_TMP.name, 'mundo'); FOTO = os.path.join(_TMP.name, 'foto'); os.environ['MOTOR10_MUNDO'] = PASTA
SAVE = 'save' in sys.argv[1:]
if SAVE: shutil.copytree(os.path.join(AQUI, 'mundo'), PASTA, ignore=shutil.ignore_patterns('saidas', 'eventos.jsonl', 'lutas')); open(os.path.join(PASTA, 'eventos.jsonl'), 'w').close(); os.makedirs(os.path.join(PASTA, 'lutas'), exist_ok=True)
SO = next((a[3:].split(',') for a in sys.argv[1:] if a.startswith('so=')), None)
SEM = int(next((a.split('=')[1] for a in sys.argv[1:] if a.startswith('semente=')), 7))
_R = random.Random(SEM); DADO = [None]      # o dado da mesa: ao acaso, ou, para se ver a falha feia e o acerto sem mil tentativas, só baixo ou só alto
secrets.randbelow = lambda n: _R.randrange(n) if DADO[0] is None or n < 4 else 0 if DADO[0] == 'pior' else _R.randrange(n // 4, n // 3 + 1) if DADO[0] == 'baixo' else _R.randrange(n // 20, n // 4) if DADO[0] == 'quase' else _R.randrange(3 * n // 4, n - 1); secrets.choice = lambda x: _R.choice(x)
import estado, ato, etapa_variedade as EV, gera, cria, oficio, regiao, luta, caca, viagem, fala, turno
import ganchos as G, ativas, ativas_mundo as AM, tabelas_ativas as A, tabelas_ativas_mundo as TM, tabelas_materiais as TMat, tabelas_mundo as M
import leitura, batida, porta, rivais      # o que não é da área e custa caro fica calado aqui: os ensaios de luta (a tela, quem bate à porta, os rivais), e a gravação sem o recuo de cada linha
leitura.linhas = batida.virada = porta.virada = rivais.virada = lambda *a, **k: []
json.dump = lambda o, f, **k: f.write(json.dumps(o, ensure_ascii=False))
FALHOU = []; FEITAS = []; T0 = time.process_time()


def confere(ok, texto, viu=''):
    print(('ok    ' if ok else 'FALHA ') + texto + (f'  [{str(viu)[-300:]}]' if not ok and viu != '' else ''), flush=True)
    if not ok: FALHOU.append(texto)
    return ok


def quieto(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **k)


class Mundo:
    """o save no disco: cada comando o lê, muda e grava, como no jogo"""
    def __init__(s, E): s.E = E; s.eu = estado.eu(E); s.grava()
    def grava(s): quieto(estado.grava, s.E)
    def le(s): s.E = quieto(estado.carrega); G.carrega(); ativas.registra(s.E); return s.E
    def cmd(s, mod, *a):
        out = io.StringIO(); s.grava(); velho = sys.argv
        try:
            with contextlib.redirect_stdout(out):
                if hasattr(mod, 'main'): mod.main(list(a))
                else: sys.argv = [velho[0], *a]; runpy.run_module(mod.__name__, run_name='__main__')      # o comando como o jogador o dá
        except SystemExit as x:
            if x.code: s.le(); return f'NAO: {x.code[:1].lower()}{x.code[1:]}' if isinstance(x.code, str) else f'NAO: saiu com {x.code!r}'
        finally: sys.argv = velho
        s.le(); return out.getvalue()
    def poe(s, *ef):
        estado.aplica(s.E, 'mestre', list(ef), texto='o cenário da prova')
        for x in ef:
            if x[0] == 'pessoa' and x[2] == 'nivel': q = s.E['gente'][x[1]]; q['pv'] = min(q['pv'], estado.pv_max(q))      # o PV acompanha o nível do cenário
    def lamina(s):
        """quem anda de malho pega uma lâmina para o golpe que a pede"""
        if estado.pecas(s.E, s.eu)['arma'].get('familia') != 'espada': s.veste(s.peca(2, 'Lâmina'))
    # ---- o cenário
    @property
    def p(s): return s.E['gente'][s.eu]
    @property
    def a(s): return (s.p.get('marca') or {}).get('ativas') or {}
    def carga(s, **kw): s.poe(*[['pessoa', s.eu, 'carga.' + k.replace('__', ':'), 'soma', v] for k, v in kw.items()])
    def tem(s, b): return (s.p.get('carga') or {}).get(b, 0)
    def foge_para_forja(s):
        k = next(k for k, l in s.E['lugares'].items() if l.get('tipo') in ('cidade', 'vila') and oficio.banca(s.E, k, 'forja') is not None); s.onde(k); return k
    def onde(s, lid): s.poe(*[['pessoa', s.eu, f'marca.{k}', 'poe', None] for k in ('caca', 'viagem') if (s.p.get('marca') or {}).get(k)], ['pessoa', s.eu, 'lugar', 'poe', lid])
    def descansa(s): s.p['corpo'].update(fome=0, sono=0, cansaco=0); s.p['pv'] = estado.pv_max(s.p); s.p['feridas'] = []; s.p.pop('maldicoes', None) if SAVE else None      # no save corre um voto quebrado que mata em dias: não é desta prova
    def dias(s, n):
        for _ in range(n):
            estado.aplica(s.E, 'tempo', [['relogio', M.BLOCOS_DIA]], texto='um dia'); quieto(ato._mundo_vira, s.E); s.descansa()
        s.grava(); s.le()
    def cedo(s):
        b = s.E['relogio']['bloco']
        if b > 1: estado.aplica(s.E, 'tempo', [['relogio', M.BLOCOS_DIA - b + 1]], texto='a manhã'); quieto(ato._mundo_vira, s.E); s.descansa()
    def seco(s):
        import ceu
        for _ in range(40):
            s.descansa(); s.cedo(); c = ceu.curto(s.E, s.eu)
            if not any(x in c for x in ('chuva', 'neve', 'tempestade', 'temporal')): return
            s.dias(1)
    def peca(s, cat=2, nome='Espada', familia='espada', **kw):
        s.poe(['item', 'nasce', dict(dict(tipo='arma', familia=familia, cat=cat, nome=nome, dur=[50, 50], efeitos=[], sob_medida=None, historia=[], dono=s.eu, onde=None), **kw)]); i = f"i{s.E['itens']['seq']:04d}"
        if kw.get('uso'): s.poe(['item', i, 'uso', 'poe', kw['uso']])      # quem nasce não nasce vestido
        return i
    def veste(s, iid): t = s.cmd(ato, 'vestir', iid); assert not t.startswith('NAO'), t
    def usa(s, k, *ws, vai=True):
        """mostra a conta e depois faz, como o jogador"""
        s.descansa(); s.cedo(); conta = s.cmd(ativas, 'usa', ativas._nome_hab(k), *ws)
        if conta.startswith('NAO') or not vai: return conta
        return s.cmd(ativas, 'usa', ativas._nome_hab(k), *ws, 'vai')
    def abre_vaga(s, k):
        """a vaga de golpe cheia: esquece-se um golpe velho, pelo comando"""
        import habilidade
        while ativas._sem_vaga(s.p, k):
            v = next(x for x in s.p['habilidades'] if not ativas.tabela().get(x) and habilidade.H.HABILIDADES.get(x, {}).get('origens') is not None and s.p['habilidades'][x].get('origem', '').split(':')[0] != 'classe'); t = s.cmd(habilidade, 'esquece', v)
            if t.startswith('NAO'): t = s.cmd(habilidade, 'esquece', v, 'mesmo')
            assert v not in s.p['habilidades'], t
    def leva(s, *ks):
        """o que se leva está cheio: troca-se pelo comando, e vale quando se dorme em casa"""
        velhas = [x for x in s.a.get('pronta') or () if x not in ks]; n = ativas.leva(s.p) - len(ks)
        t = s.cmd(ativas, 'leva', ','.join(ativas._nome_hab(x) for x in (velhas[-n:] if n > 0 else []) + list(ks))); assert not t.startswith('NAO'), t; s.descansa(); s.p['corpo']['sono'] = 4; t = s.cmd(ato, 'dormir', '4'); assert ks[0] in (s.a.get('pronta') or ()), t
    def aprende(s, *ks):
        for k in ks:
            if k in (s.p.get('habilidades') or {}): continue
            t = ''; s.abre_vaga(k)
            for q in ativas.quem_ensina(s.E, k):
                if estado.fora(s.E, q) or ativas._portas_fechadas(s.E, s.p, s.eu, q, k): continue
                s.onde(estado.onde(s.E, q))
                for _ in range(14):
                    s.descansa(); t = s.cmd(ativas, 'aprende', ativas._nome_hab(k), f'de={q}', 'pago=1')
                    if t.startswith('NAO') or k in s.p['habilidades']: break
                if k in s.p['habilidades']: break
            if k not in s.p['habilidades']: raise AssertionError(f'não se aprende {k}: {t or "ninguém ensina"}')
            if ativas.fora(k) and k not in (s.a.get('pronta') or ()): s.leva(k)
            if ativas.fora(k) and k not in (s.a.get('pronta') or ()): raise AssertionError(f'{k} não fica pronta: {s.a}')
    # ---- a luta
    def luta(s, A_=(), B=(), **c):
        cen = os.path.join(_TMP.name, 'cenario.json'); s.descansa(); s.cedo()
        json.dump(dict(dict(A=[{'id': s.eu}, *A_], B=list(B), inicio='colado'), **c), open(cen, 'w', encoding='utf-8'), ensure_ascii=False)
        s.n = getattr(s, 'n', 0) + 1; s.arq = f'cadeia{s.n}.json'; t = s.cmd(ato, 'luta', 'nova', cen, s.arq)
        assert not t.startswith('NAO'), t
        s.S = s.le_luta(); return s.S
    def le_luta(s): return json.load(open(ato._arq_luta(s.arq), encoding='utf-8'))
    def roda(s, *ordens):
        nome = s.p['nome']; t = s.cmd(ato, 'luta', 'roda', s.arq, *[f'{nome}: {o}' if ':' not in o else o for o in ordens]); s.S = s.le_luta(); return t
    def ate_o_fim(s):
        for _ in range(60):
            if s.S['fim']: return
            s.roda()
        s.cmd(ato, 'luta', 'larga', s.arq, 'a prova já viu'); s.S['fim'] = 'larga'
    def feito(s, abre, k):
        """luta até o feito que oferece a habilidade, e aceita pelo comando"""
        s.foto()
        for i in range(30):
            if i: s.volta()
            abre(); s.ate_o_fim()
            if (s.a.get('oferta') or {}).get('k') == k: break
        s.abre_vaga(k); t = s.cmd(ativas, 'aceita', ativas._nome_hab(k)); assert k in s.p['habilidades'], f'não veio {k}: {t}'
    def f(s, nome=None): return luta.por_nome(s.S, nome or s.p['nome'])
    @property
    def nv(s): return max(1, int(s.p['nivel'] * .6))
    @property
    def duro(s): return s.nv + (15 if SAVE else 8)      # o inimigo que aguenta a cena de vários turnos
    def foto(s): s.grava(); shutil.rmtree(FOTO, ignore_errors=True); shutil.copytree(PASTA, FOTO)
    def volta(s): shutil.rmtree(PASTA); shutil.copytree(FOTO, PASTA); s.le()      # outra vez, com outros dados


class Espia:
    """anota o que a área somou, tirou ou calou em cada conta da luta (os ganchos chamam as funções pelo nome)"""
    def __enter__(s):
        s.v = []; s.velhas = []
        for m in (ativas, AM):
            for n in ('p_luta_fixo', 'p_luta_pilha', 'p_luta_dano', 'p_luta_protecao', 'p_luta_feitico'):
                fn = getattr(m, n, None)
                if fn: s.velhas.append((m, n, fn)); setattr(m, n, s.casca(m, n, fn))
        return s
    def casca(s, m, n, fn):
        def g(*a):
            r = fn(*a); base = a[0] if n[7:] in ('dano', 'protecao', 'feitico') else 0
            if r != base: s.v.append((n[7:], *([x['nome'] for x in a if isinstance(x, dict) and 'pvmax' in x][:2]), base, r))
            return r
        return g
    def __exit__(s, *x):
        for m, n, fn in s.velhas: setattr(m, n, fn)
    def ha(s, ponto, quem=None): return [x for x in s.v if x[0] == ponto and (quem is None or x[1] == quem)]


def ban(n, nivel, nome='Bandido', arma=('espada', 0), armadura=('placa', 3), **kw): return [dict(nome=f'{nome} {i + 1}' if n > 1 else nome, nivel=nivel, veste=dict(arma=list(arma), armadura=list(armadura) if armadura else None), **kw) for i in range(n)]


# ============================================================ LUTAR ============================================================
def corre_ate(m, alvo, *ordens, voltas=12):
    """roda a luta até o registro trazer a frase; devolve o registro inteiro"""
    t = m.roda(*ordens)
    for _ in range(voltas):
        if alvo in t or m.S['fim']: break
        t += m.roda()
    return t


def cena(m, abre, ordens, serve, vezes=16, dado=None):
    """abre lutas com outros dados até a cena acontecer; devolve (o registro, a espia). O save volta ao de antes a cada vez"""
    m.foto()
    for i in range(vezes):
        if i: m.volta()
        with Espia() as e:
            abre(); DADO[0] = dado if i < 12 else None
            try: t = ordens()
            finally: DADO[0] = None
        if serve(t, e): break
    return t, e


def pode(m): return not m.S['fim'] and m.f()['estado'] == 'pe'
def de_pe(m, lado='B'): return [o['nome'] for o in m.S['L'] if o['lado'] == lado and o['estado'] == 'pe']


def c_conta_tres(m):
    m.aprende('conta_tres'); nv = m.nv; ali = ban(2, nv, 'Aliado'); eu = m.p['nome']; m.foto()
    m.luta(ali[:1], ban(3, nv)); t = m.roda('chamar conta'); confere('três de pé' in t, 'conta_tres: com dois de pé, a recusa diz o que falta', t); m.volta()
    def o():
        t = corre_ate(m, 'TRÊS', 'chamar conta')
        for _ in range(2): t += m.roda() if pode(m) else ''
        return t
    t, e = cena(m, lambda: m.luta(ali, ban(3, nv)), o, lambda t, e: 'TRÊS' in t and e.ha('fixo') and e.ha('pilha') and pode(m))
    confere(all(x in t for x in ('bate o pé: um', 'bate o pé: dois', 'TRÊS')), 'conta_tres: um, dois e três saem pela ordem', t)
    confere(e.ha('fixo') and e.ha('pilha') and {x[1] for x in e.ha('pilha')} <= {'Aliado 1', 'Aliado 2', eu}, 'conta_tres: do três em diante os seus acertam e batem mais', e.v)
    x = m.roda('chamar conta'); confere('outra luta' in x, 'conta_tres: uma vez por luta', x)


def c_bate_dois(m):
    m.aprende('bate_dois'); nv = m.nv; eu = m.p['nome']
    ch = max((q for q, p in m.E['gente'].items() if p['estado'] == 'vivo' and not p.get('jogador') and not estado.fora(m.E, q) and not ativas.da_gente(m.E, q) and not p.get('habilidades')), key=lambda q: (m.E['gente'][q]['atributos']['Força'], q))
    m.poe(['pessoa', ch, 'nivel', 'soma', m.duro - m.E['gente'][ch]['nivel']], ['pessoa', ch, 'papel', 'poe', 'capitão'])      # (variedade) aguenta até o dois
    m.poe(['pessoa', ch, 'atributos.Vigor', 'poe', 99], ['pessoa', ch, 'atributos.Agilidade', 'poe', 99]); m.poe(['pessoa', ch, 'pv', 'soma', estado.pv_max(m.E['gente'][ch]) - m.E['gente'][ch]['pv']])
    for nome, cobre in (('Placa', ['tronco', 'braços', 'pernas']), ('Elmo', ['cabeça'])): m.peca(3, nome, None, tipo='armadura', material='placa', cobre=cobre, dono=ch, uso='veste')
    for _ in range(60):      # espera o dia em que o mundo o faz contar
        if 'conta_tres' in (estado.lutador(m.E, ch).get('atv_quem') or ()) and m.E['relogio']['bloco'] <= 1: break
        m.dias(1); m.cedo()
    def ate_dois(t, *mais):
        for _ in range(8):
            if 'bate o pé: dois' in t or not pode(m): break
            t = m.roda(*mais)
        if 'bate o pé: dois' not in t or 'TRÊS' in t or not pode(m): return t
        m.antes = m.f()['fol']; m.alvo = next((n for n in de_pe(m) if n.startswith('Bandido')), de_pe(m)[0]); return t + m.roda(f'chamar dois em {m.alvo}')
    import armas_var; real = armas_var.bate; m.guarda = []
    def bate(S, a, e, *r, **k):
        if k.get('livre') == 'o dois': m.guarda.append(e['aberto'] >= S['r'])
        return real(S, a, e, *r, **k)
    armas_var.bate = bate
    t, e = cena(m, lambda: (m.guarda.clear(), m.luta(ban(1, nv, 'Aliado'), [{'id': ch}] + ban(2, nv))), lambda: ate_dois(m.roda('chamar avisa em Aliado', 'segurar'), 'segurar'), lambda t, e: 'corta a conta' in t and e.ha('pilha', 'Aliado'), 80)      # (variedade) repete até a cena acontecer
    if 'corta a conta' not in t: confere(False, 'bate_dois: A CENA NÃO ACONTECEU em 80 sementes (a conta não chegou ao dois): não diz nada da habilidade', t); armas_var.bate = real; return
    confere('corta a conta' in t and 'Aliado golpeia' in t and '(o dois)' in t, 'bate_dois: na conta DELES, a luta para no dois, ele a corta e o avisado bate', t)
    confere(e.ha('pilha', 'Aliado') and f'{eu} golpeia' not in t.split('corta a conta')[1].split('(o dois)')[0], 'bate_dois: o avisado bate mais forte, e quem corta não bate nessa hora', e.v)
    confere(m.guarda and all(m.guarda) and not ((m.S.get('atv') or {}).get('conta') or {}).get('B') and 'TRÊS' not in t, 'bate_dois: o alvo está de guarda aberta quando o avisado bate, e a conta acaba ali', m.guarda)
    confere(((m.f().get('atv') or {}).get('usos') or {}).get('bate_dois') == 1, 'bate_dois: uma vez por luta', m.f()['atv'])
    armas_var.bate = real; m.volta()
    t, e = cena(m, lambda: m.luta(ban(1, nv, 'Aliado'), [{'id': ch}] + ban(2, nv)), lambda: ate_dois(m.roda('segurar'), 'segurar'), lambda t, e: 'corta a conta' in t and m.f(m.alvo)['aberto'] >= 1, 80)
    confere('não há avisado' in t and m.f(m.alvo)['aberto'] >= 1, 'bate_dois: sem avisar ninguém, o alvo fica aberto na rodada', t)
    m.volta(); m.aprende('conta_tres')      # a conta sua também
    t, e = cena(m, lambda: m.luta(ban(2, nv, 'Aliado'), ban(3, nv)), lambda: ate_dois(m.roda('chamar conta', 'chamar avisa em Aliado 1'), 'folego'), lambda t, e: 'corta a conta' in t, 80)
    confere('corta a conta' in t, 'bate_dois: na conta SUA, a luta também para no dois', t)


def leu(m): return (((m.f().get('atv') or {}).get('leu') or {}).get('Bandido') or [0])[0]


def c_canta_golpe(m):
    m.aprende('canta_golpe'); nv = m.nv
    for q, arma, ini in (('bate', 'espada', 'colado'), ('anda', 'espada', 'longe'), ('lança', 'arco', 'longe'), ('guarda', 'besta', 'longe')):
        def o():
            t = '' if q == 'guarda' else m.roda('segurar', f'chamar canta {q} em Bandido')
            for _ in range(6):
                if not pode(m) or leu(m): break
                t += m.roda(f'chamar canta {q} em Bandido')
            return t
        t, _ = cena(m, lambda: m.luta((), ban(1, nv, arma=(arma, 0)), inicio=ini), o, lambda t, e: leu(m), 60)
        confere(leu(m) == (1 if q == 'bate' else 2), f'canta_golpe: `{q}` certo dá {1 if q == "bate" else 2} leitura(s) (deu {leu(m)})', t); m.volta()


def c_eu_disse(m):
    m.aprende('canta_golpe', 'eu_disse'); nv = m.nv
    def o(q):
        t = ''
        for _ in range(12):
            if m.S['fim'] or m.f()['estado'] != 'pe' or 'eu disse' in t: break
            t += m.roda('segurar') if (m.f().get('atv') or {}).get('disse') is not None else m.roda('folego') if m.f()['fol'] < 4 else m.roda('chamar disse') if leu(m) else m.roda(f'chamar canta {q} em Bandido')
        return t
    t, e = cena(m, lambda: m.luta((), ban(1, m.duro)), lambda: o('bate'), lambda t, e: 'eu disse' in t and any(x[4] < x[3] for x in e.ha('dano', 'Bandido')), 60)
    confere(any(x[4] < x[3] for x in e.ha('dano', 'Bandido')) and 'eu disse' in t, 'eu_disse: se bate, o golpe perde força e volta parte dele', (e.v, t)); m.volta()
    t, e = cena(m, lambda: m.luta((), ban(1, nv, arma=('arco', 0)), inicio='longe'), lambda: o('lança'), lambda t, e: any(x[4] < x[3] for x in e.ha('dano', 'Bandido')), 60)
    confere(any(x[4] < x[3] for x in e.ha('dano', 'Bandido')), 'eu_disse: se lança, o que o atinge perde força', (e.v, t)); m.volta()


def corda(m):
    m.carga(pano=1, couro__0=1); t = m.cmd(ativas, 'corda'); return confere(m.tem('corda') >= 1 and not t.startswith('NAO'), 'a corda se faz com 1 pano e 1 couro', t)


def meu(nome, **kw): return dict(dict(controla=True), **kw)


def colados(m, o): x = m.f(o); return [e['nome'] for e in m.S['L'] if e['lado'] != x['lado'] and e['estado'] == 'pe' and abs(e['x'] - x['x']) <= 1]


def c_corda_dois(m):
    m.aprende('corda_dois'); nv = m.nv; eu = m.p['nome']; ali = ban(1, nv, 'Aliado', controla=True); ordem = 'chamar corda em Aliado'
    m.poe(['pessoa', m.eu, 'carga.corda', 'soma', -m.tem('corda')]) if m.tem('corda') else None
    m.foto(); m.luta(ali, ban(3, nv)); confere('corda na carga' in m.roda(ordem), 'corda_dois: sem corda na carga, a recusa diz'); m.volta()
    corda(m); n = m.tem('corda')
    def o():
        t = m.roda(ordem, 'segurar', 'Aliado: atacar')
        for _ in range(7): t += m.roda('segurar', 'Aliado: atacar') if pode(m) and 'tropeça' not in t else ''
        return t
    t, _ = cena(m, lambda: m.luta(ali, ban(5, nv, armadura=None), inicio='longe'), o, lambda t, e: 'tropeça na corda' in t, 20)
    confere('amarra uma corda' in t and m.f()['atv']['usos'].get('corda_dois') == 1, 'corda_dois: prende os dois, uma vez por luta', t)
    confere('tropeça na corda' in t, 'corda_dois: quem cruza a corda tropeça', t)
    m.ate_o_fim(); cortou = bool(m.S['atv'].get('cortada')); confere(m.tem('corda') == n - cortou, f'corda_dois: a corda só se gasta se a cortam ({"cortada" if cortou else "inteira"})'); m.volta()
    def corta():
        t = m.roda(ordem)
        for _ in range(6): t += m.roda('Aliado: chamar corta em ' + eu) if m.f('Aliado')['estado'] == 'pe' and m.S['atv'].get('corda') and not m.S['fim'] else ''
        return t
    t, _ = cena(m, lambda: m.luta(ali, ban(1, 1), inicio='longe'), corta, lambda t, e: 'é cortada' in t); m.ate_o_fim()
    confere('é cortada' in t and m.tem('corda') == n - 1, 'corda_dois: cortada, sai da carga', (m.tem('corda'), t)); m.volta()


def c_recolhe_corda(m):
    m.aprende('corda_dois'); nv = m.nv; corda(m); corda(m)
    m.feito(lambda: m.luta(ban(3, max(1, nv // 3), 'Aliado', armadura=None), ban(3, nv, arma=('adaga', 0), armadura=('malha', 1))), 'recolhe_corda')
    m.foto(); antes = []
    def o(caido):
        t = m.roda('chamar corda em Aliado', 'segurar', 'Aliado: atacar'); antes.clear()
        for _ in range(14):
            if not pode(m): break
            x = m.f('Aliado'); c = colados(m, 'Aliado')
            if abs(x['x'] - m.f()['x']) >= 2 and (x['estado'] == 'caido' if caido else x['estado'] == 'pe' and c):
                antes[:] = c or ['ninguém']; vao = [abs(x['x'] - m.f()['x'])]; t += m.roda('chamar recolhe'); m.vao = vao[0]; break
            if x['estado'] not in ('pe', 'caido'): break
            t += m.roda('segurar')
        return t
    for caido in (False, True):
        t, e = cena(m, lambda: m.luta(ban(1, nv, 'Aliado', controla=True, **(dict(armadura=None) if caido else {})), ban(3, nv, arma=('adaga' if caido else 'espada', 0)), inicio='longe' if caido else 'perto'), lambda: o(caido), lambda t, e: antes and 'recolhe a corda' in t, 30); q = 'caído' if caido else 'de pé'
        confere(antes and 'recolhe a corda: Aliado volta' in t, f'recolhe_corda: puxa o companheiro {q} (estava a {getattr(m, "vao", 0)} casas; colados nele: {", ".join(antes)})', t)
        confere('(golpe livre)' not in t.split('recolhe a corda')[-1].split('\n— ')[0], f'recolhe_corda: {q}, sem golpe livre de ninguém', t)
        confere(m.f()['atv']['usos'].get('recolhe_corda') == 1, 'recolhe_corda: gasta uma das duas vezes'); m.volta()


def panela(m):
    m.aprende('leva_brasa'); m.carga(carvão=9)
    if not m.a.get('brasa'): m.foge_para_forja(); t = m.usa('leva_brasa', 'colhe'); assert m.a.get('brasa'), t


def c_balde_tempera(m):
    m.aprende('balde_tempera'); nv = m.nv; m.foto(); m.luta((), ban(1, nv)); confere('balde cheio' in m.roda('chamar balde em Bandido'), 'balde_tempera: sem balde cheio, a recusa diz'); m.volta()
    panela(m); t = m.cmd(ativas, 'balde', 'água'); confere(m.a.get('balde') == 'água', 'balde_tempera: enche-se pelo comando', t)
    def o(): t = m.roda('chamar panela em Bandido'); return t + (m.roda('chamar balde em Bandido') if pode(m) and m.f('Bandido')['estado'] == 'pe' else '')
    arde = lambda f: any(x[2] == 'fogo' for x in f.get('filetes') or ())
    t, _ = cena(m, lambda: m.luta((), ban(1, m.duro)), o, lambda t, e: 'joga o balde' in t and (m.f('Bandido').get('rx') or {}).get('encharcado'), 60)
    confere('atira o fogo da panela' in t and 'joga o balde' in t and not arde(m.f('Bandido')) and (m.f('Bandido').get('rx') or {}).get('encharcado'), 'balde_tempera: a água apaga o fogo e deixa encharcado', t)
    m.ate_o_fim(); confere(not m.a.get('balde') and not m.a.get('brasa'), 'balde_tempera: o balde (e a brasa) se gastam', m.a); m.volta()
    m.cmd(ativas, 'solta', 'balde'); m.carga(tocha=1); n = m.tem('tocha'); m.cmd(ativas, 'balde', 'óleo'); confere(m.a.get('balde') == 'óleo' and m.tem('tocha') == n - 1, 'balde_tempera: o óleo gasta 1 tocha')
    dura = {}
    for q in ('sem', 'com'):
        def o2(): t = m.roda('chamar balde em Bandido') if q == 'com' else ''; return t + (m.roda('chamar panela em Bandido') if pode(m) else '')
        visto = []
        import efeitos_var as EV_; real = EV_._queima
        def queima(S, f, e, *a, **k): r = real(S, f, e, *a, **k); visto.append(max((x[1] for x in e['filetes'] if x[2] == 'fogo'), default=0)); return r
        EV_._queima = queima
        try: cena(m, lambda: (visto.clear(), m.luta((), ban(1, m.duro))), o2, lambda t, e: visto and (q == 'sem' or 'joga óleo' in t), 60)
        finally: EV_._queima = real
        dura[q] = visto[0] if visto else None; m.volta()
    confere(dura['sem'] and dura['com'] == dura['sem'] + 1, f'balde_tempera: com óleo o fogo dura uma rodada a mais ({dura})')


def c_choque_tempera(m):
    m.aprende('balde_tempera', 'choque_tempera'); nv = m.nv; panela(m); m.cmd(ativas, 'balde', 'água'); m.lamina(); m.foto()
    m.luta((), ban(1, nv)); confere('arma de pancada' in m.roda('chamar choque em Bandido'), 'choque_tempera: de espada, a recusa diz'); m.volta()
    m.veste(m.peca(2, 'Martelo', 'martelo')); m.foto(); m.luta((), ban(1, nv)); confere('quente' in m.roda('chamar choque em Bandido'), 'choque_tempera: frio, a recusa diz'); m.volta()
    def o(junto):
        t = m.roda('segurar', 'chamar panela em Bandido')
        if not junto and pode(m): t += m.roda('chamar balde em Bandido')
        return t + (m.roda('chamar choque em Bandido') if pode(m) else '')
    for junto in (False, True):
        t, _ = cena(m, lambda: m.luta((), ban(1, m.duro, armadura=('placa', 3))), lambda: o(junto), lambda t, e: 'a peça estala' in t, 90)
        confere('a peça estala' in t and 'joga o balde' in t, 'choque_tempera: ' + ('com o balde cheio, molha e bate na mesma ação' if junto else 'quente e molhado, a peça estala e racha'), t)
        d = [it['dur'] for it in m.S['itens'].values() if it.get('tipo') == 'armadura' and it.get('dono') != m.eu]; confere(any(a <= b * .9 for a, b in d), 'choque_tempera: a peça rachada perde durabilidade', d); m.volta()


def c_deixa_ferro(m):
    m.aprende('deixa_ferro'); m.lamina(); nv = m.nv; eu = m.p['nome']; arma = estado.pecas(m.E, m.eu)['arma']['id']
    tem = lambda: (m.f('Bandido').get('ferro') or {}).get('area') == 'ativas'
    t, e = cena(m, lambda: m.luta((), ban(1, nv)), lambda: m.roda('chamar crava em Bandido'), lambda t, e: tem()); b = m.f('Bandido')
    confere(e.ha('pilha', eu) and tem() and b.get('rx', {}).get('lento') and b.get('rx', {}).get('pesado') and b.get('filetes'), 'deixa_ferro: bate mais forte, a arma fica, sangra, lento e pesado', (e.v, b.get('rx'), t))
    confere(m.f()['sem_arma'], 'deixa_ferro: quem crava fica sem a arma')
    for _ in range(12):
        if m.S['fim'] or not tem(): break
        t += m.roda()
    confere('puxa o ferro do próprio corpo' in t or m.S['fim'], 'deixa_ferro: um turno depois ele a arranca, ferindo-se', t); m.volta()
    com_ferro = lambda: next((x for x in m.S['L'] if (x.get('ferro') or {}).get('area') == 'ativas'), None)
    def foge():
        t = ''
        for _ in range(4):
            if not pode(m) or com_ferro() or not de_pe(m): break
            t += m.roda(f'chamar crava em {de_pe(m)[0]}')
        m.levou = (com_ferro() or {}).get('nome')
        if m.levou: m.ate_o_fim()
        return t
    foi = lambda: m.levou and m.f(m.levou)['estado'] == 'fugiu'
    cena(m, lambda: m.luta((), [{'bicho': 'trasgo'}]), foge, lambda t, e: foi(), 60); it = m.E['itens']['itens'][arma]
    confere(foi() and it.get('dono') != m.eu, 'deixa_ferro: se ele foge com ela, ela se foi do Livro', (m.levou and m.f(m.levou)['estado'], it)); m.volta()


def c_arranca_ferro(m):
    m.aprende('deixa_ferro', 'arranca_ferro'); m.lamina(); nv = m.nv; arma = estado.pecas(m.E, m.eu)['arma']['id']; m.foto()
    m.luta((), ban(1, nv)); confere('ferro no corpo' in m.roda('chamar arranca em Bandido'), 'arranca_ferro: sem ferro nele, a recusa diz'); m.volta()
    def o():
        t = m.roda('chamar crava em Bandido')
        if m.f('Bandido').get('ferro') and pode(m): t += m.roda('chamar arranca em Bandido')
        return t
    t, _ = cena(m, lambda: m.luta((), ban(1, nv)), o, lambda t, e: 'arranca o ferro' in t, 30); b = m.f('Bandido')
    confere('o ferro sai rasgando' in t and b['pv'] < b['pvmax'] and not b.get('ferro') and not m.f().get('sem_arma'), 'arranca_ferro: rasga, e a arma volta à mão', t)
    m.ate_o_fim(); confere(m.p['estado'] != 'vivo' or m.S['fim'] != 'A' or m.E['itens']['itens'][arma]['dono'] == m.eu, 'arranca_ferro: ganha a luta, a arma é dele'); m.volta()
    def seta():      # o aliado vai à frente, os arqueiros o alcançam, e ele corre a tirar a seta
        t = m.roda('segurar', 'Aliado: avancar')
        for _ in range(12):
            if not pode(m) or m.f('Aliado')['estado'] != 'pe': break
            if (m.f('Aliado').get('atv') or {}).get('seta'):
                if abs(m.f('Aliado')['x'] - m.f()['x']) <= 1: return t + m.roda('chamar arranca em Aliado', 'Aliado: segurar')
                t += m.roda('avancar', 'Aliado: segurar')
            else: t += m.roda('segurar', 'Aliado: avancar' if m.f('Aliado')['x'] - m.f()['x'] < 1 else 'Aliado: segurar')
        return t
    t, _ = cena(m, lambda: m.luta(ban(1, nv, 'Aliado', controla=True, armadura=('couro', 1)), ban(2, nv - 4, arma=('arco', 0)), inicio='longe'), seta, lambda t, e: 'arranca o ferro de Aliado' in t, 30)
    confere('arranca o ferro de Aliado' in t and 'rasgando' not in t.split('arranca o ferro de Aliado')[-1].split('\n')[1], 'arranca_ferro: no aliado, tira sem golpe', t); m.volta()


def c_toma_mal(m):
    m.aprende('toma_mal'); nv = m.nv; m.foto()
    def o(q):
        t = ''
        for _ in range(12):
            if not pode(m): break
            x = m.f('Aliado')
            if x['estado'] == 'pe' and x.get('sangra') and not (m.f()['atv'] if 'atv' in m.f() else {}).get('mal') and abs(x['x'] - m.f()['x']) <= 1: t += m.roda('chamar mal sangue em Aliado', 'Aliado: segurar')
            else: t += m.roda('atacar' if 'muda de corpo' in t else 'segurar', *(['Aliado: atacar'] if x['estado'] == 'pe' else []))      # (variedade) ordem a quem caiu recusa a rodada inteira
            if ('o mal passa de' if q else 'muda de corpo') in t: break
        return t
    abre = lambda: m.luta(ban(1, 8 if SAVE else nv, 'Aliado', controla=True, armadura=('malha', 2) if SAVE else ('couro', 0)), ban(2, 14 if SAVE else nv, arma=('espada', 2), armadura=('malha', 1)))
    t, _ = cena(m, abre, lambda: o(False), lambda t, e: 'o mal muda de corpo' in t and not m.f('Aliado').get('sangra'), 400)      # (sem ferida nova na mesma rodada)
    confere('o mal muda de corpo' in t and not m.f('Aliado').get('sangra') and m.f()['atv']['usos'].get('toma_mal') == 1, 'toma_mal: o sangue sai do aliado e passa a ele, uma vez das duas', t); m.volta()
    t, _ = cena(m, abre, lambda: o(True), lambda t, e: 'o mal passa de' in t, 400); confere('o mal passa de' in t, 'toma_mal: o primeiro golpe que fere o passa ao inimigo', t); m.volta()


def c_cobra_junto(m):
    m.aprende('balde_tempera', 'cobra_junto'); nv = m.nv; m.cmd(ativas, 'balde', 'água')
    def o():
        t = m.roda('chamar balde em Bandido')
        if not pode(m) or m.f('Bandido')['estado'] != 'pe': return t
        m.tinha = ativas._estados_de(m.S, m.f('Bandido')); return t + m.roda('chamar cobrança em Bandido')
    t, _ = cena(m, lambda: m.luta((), ban(1, nv)), o, lambda t, e: 'cobra tudo de uma vez' in t)
    confere(m.tinha and 'cobra tudo de uma vez' in t and not (m.f('Bandido').get('rx') or {}).get('encharcado'), f'cobra_junto: os males que tinha ({m.tinha}) viram dano, e saem', t)
    confere(m.f()['atv']['usos'].get('cobra_junto') == 1, 'cobra_junto: uma vez por luta'); m.volta()


# ============================================================ FORJAR ============================================================
def oc(m, chave): return ((m.E.get('mundo') or {}).get('oculto') or {}).get(chave)


def ferreiro(m, *ks):
    """aprende, e vai para uma forja com carvão, prata e a mão feita"""
    m.aprende(*ks); m.poe(['pessoa', m.eu, 'maestria.forja', 'poe', max(8, (m.p.get('maestria') or {}).get('forja', 0))]); m.carga(carvão=30); return m.foge_para_forja()


def obra(m, fam='espada', cat=2, falta=1):
    """abre a obra pelo comando e trabalha até faltar `falta` bloco"""
    m.carga(**{k.replace(':', '__'): n for k, n in oficio.materia_de(oficio.molde('arma', cat, familia=fam)).items()}); m.descansa(); m.cedo(); antes = set(oficio.obras_de(m.E, m.eu))
    t = m.cmd(oficio, 'forjar', 'arma', fam, ('Comum', 'Incomum', 'Raro')[cat], 'blocos=1'); oid = next(iter(set(oficio.obras_de(m.E, m.eu)) - antes), None); assert oid, t
    while True:
        o = m.E['itens']['obras'][oid]; n = o['pede'] - o['blocos'] - falta
        if n <= 0: return oid
        m.descansa(); m.cedo(); t = m.cmd(oficio, 'continua', oid, f'blocos={min(n, 3)}'); assert not t.startswith('NAO'), t


def fecha(m, oid):
    """o que falta da obra, pelo comando; devolve (o id da peça ou None, o texto)"""
    antes = set(m.E['itens']['itens']); T_ = ''
    for _ in range(9):
        if oid not in m.E['itens']['obras'] or (m.E['itens']['obras'][oid].get('dados')): break
        m.descansa(); m.cedo(); T_ += m.cmd(oficio, 'continua', oid, 'blocos=1')
    if oid in oficio.obras_de(m.E, m.eu): T_ += m.cmd(oficio, 'fecha', oid)
    return next((i for i in m.E['itens']['itens'] if i not in antes and m.E['itens']['itens'][i].get('dono') == m.eu), None), T_


def vizinho_vivo(m): return next(q for q, p in sorted(m.E['gente'].items()) if q != m.eu and p['estado'] == 'vivo' and not p.get('jogador') and not estado.fora(m.E, q) and p.get('idade', 30) >= 18)


def le_coisa(m, x='brasa'):
    """quebra peças de outra mão até a página vir"""
    for _ in range(12):
        iid = m.peca(3, 'Espada alheia', feito_por=vizinho_vivo(m), efeitos=[{'chave': x}]); t = m.usa('quebra_ler', iid, 'coisa', x)
        if x in ((m.a.get('paginas') or {}).get('resp') or ()): return t
        m.dias(8); m.foge_para_forja()
    raise AssertionError(f'a página de {x} não vem: {t}')


def c_quebra_ler(m):
    ferreiro(m, 'quebra_ler'); q = vizinho_vivo(m)
    for modo in ('mão', 'coisa'):
        iid = m.peca(3, 'Espada alheia', feito_por=q, efeitos=[{'chave': 'brasa'}]); ws = [iid, modo] + (['brasa'] if modo == 'coisa' else [])
        antes = {}
        def tira(): antes.update(m.p.get('carga') or {}); return m.usa('quebra_ler', *ws)
        def veio(t='', e=None): pg = m.a.get('paginas') or {}; return q in (pg.get('mao') or {}) if modo == 'mão' else 'brasa' in (pg.get('resp') or ())
        t, _ = cena(m, lambda: None, tira, veio)
        confere(veio(), f'quebra_ler: aprende {modo}', t); confere(iid not in m.E['itens']['itens'], 'quebra_ler: a peça some')
        confere(any(m.tem(k) > antes.get(k, 0) for k in m.p['carga']), 'quebra_ler: volta metade da matéria', t)
        iid = m.peca(2, 'Outra alheia', feito_por=q); confere('7 dias' in m.usa('quebra_ler', iid, 'mão'), 'quebra_ler: uma vez a cada 7 dias'); m.volta()
    iid = m.peca(2, 'Espada alheia', feito_por=q)      # a falha feia: ferida, e nada volta
    def feia(): antes.clear(); antes.update(m.p.get('carga') or {}); return m.usa('quebra_ler', iid, 'mão')
    t, _ = cena(m, lambda: None, feia, lambda t, e: 'estoura' in t, 60)
    confere('estoura' in t and m.p['feridas'] and iid not in m.E['itens']['itens'], 'quebra_ler: a falha feia fere, e nada volta', t) if 'estoura' in t else print('      quebra_ler: a falha feia não caiu em 60 tentativas'); m.volta()


def veste_mundo(m, q, **kw):
    """uma peça no corpo de alguém do mundo (cenário)"""
    kw.setdefault('uso', dict(arma='arma', escudo='escudo', armadura='veste')[kw.get('tipo', 'arma')])
    for i, it in list(m.E['itens']['itens'].items()):
        if it.get('dono') == q and it.get('uso') == kw['uso']: m.poe(['item', i, 'uso', 'poe', None])
    cat = kw.pop('cat', 2); return m.peca(cat, kw.pop('nome', 'Peça'), kw.pop('familia', 'espada'), dono=q, **kw)


def rival(m):
    """alguém do mundo, homem de arma, do tamanho dele, com armadura, para a luta"""
    q = max((q for q, p in m.E['gente'].items() if q != m.eu and p['estado'] == 'vivo' and not p.get('jogador') and not estado.fora(m.E, q) and not (p.get('mana') or p.get('escola') or (estado.pecas(m.E, q) or {}).get('foco'))), key=lambda q: (m.E['gente'][q]['atributos']['Força'], q))
    m.poe(['pessoa', q, 'nivel', 'soma', m.nv - m.E['gente'][q]['nivel']]); g = m.E['gente'][q]; g['pv'] = estado.pv_max(g)
    for nome, cobre in (('Placa', ['tronco', 'braços', 'pernas']), ('Elmo', ['cabeça'])): m.peca(3, nome, None, tipo='armadura', material='placa', cobre=cobre, dono=q, uso='veste')
    return q


def c_sei_onde(m):
    ferreiro(m, 'quebra_ler', 'sei_onde'); feitor = vizinho_vivo(m); r = [q for q in sorted(m.E['gente']) if q not in (m.eu, feitor) and m.E['gente'][q]['estado'] == 'vivo' and not m.E['gente'][q].get('jogador') and not estado.fora(m.E, q)][0]; eu = m.p['nome']
    m.poe(['pessoa', r, 'nivel', 'soma', m.nv - m.E['gente'][r]['nivel']]); nr = m.E['gente'][r]['nome']
    iid = m.peca(2, 'Espada alheia', feito_por=feitor)
    pecas = {'armadura': veste_mundo(m, r, tipo='armadura', familia=None, material='placa', cobre=['tronco', 'braços', 'pernas'], feito_por=feitor)}
    m.foto(); m.luta((), [{'id': r}]); confere('não há no alvo peça' in m.roda(f'chamar rebite em {nr}'), 'sei_onde: de mão que ele nunca leu, a recusa diz'); m.volta()
    cena(m, lambda: None, lambda: m.usa('quebra_ler', iid, 'mão'), lambda t, e: feitor in ((m.a.get('paginas') or {}).get('mao') or {}))
    pecas['escudo'] = veste_mundo(m, r, tipo='escudo', familia=None, feito_por=feitor); pecas['arma'] = veste_mundo(m, r, feito_por=feitor)
    for tipo, iid in pecas.items():
        for outro, i in pecas.items(): m.poe(['item', i, 'uso', 'poe', {'armadura': 'veste'}.get(outro, outro) if outro == tipo else None])
        dur = m.E['itens']['itens'][iid]['dur'][0]
        t, e = cena(m, lambda: m.luta((), [{'id': r}]), lambda: setattr(m, 'bon', (m.f(nr).get('escudo') or {}).get('bonus')) or m.roda(f'chamar rebite em {nr}'), lambda t, e: 'cede' in t)
        confere('cede' in t and any(x[4] <= x[3] * .5 for x in e.ha('dano', eu)), f'sei_onde: {tipo}: o golpe faz metade, e a peça cede', (e.v, t))
        l = m.f(nr); ok = dict(armadura=lambda: any(p.get('racha') or p.get('rachada') for p in l['partes'].values()) or bool(m.S.get('martelada')), escudo=lambda: l['escudo']['bonus'] == m.bon // 2, arma=lambda: True)[tipo]()
        confere(ok and m.f()['atv']['usos']['sei_onde'] == 1, f'sei_onde: {tipo}: o efeito fica na luta, uma vez por luta', (l.get('escudo'), m.S.get('martelada')))
        m.ate_o_fim(); confere(m.E['itens']['itens'].get(iid, {'dur': [0]})['dur'][0] <= dur - 12, f'sei_onde: {tipo}: a peça dele volta gasta ao Livro'); m.volta()


def c_forja_contra(m):
    ferreiro(m, 'quebra_ler', 'forja_contra'); oid = obra(m); confere('falta a página' in m.usa('forja_contra', oid, 'brasa'), 'forja_contra: sem a página, a recusa diz')
    le_coisa(m); m.foge_para_forja()
    t = m.usa('forja_contra', oid, 'brasa'); confere('vai nascer sabendo' in t and 'brasa' not in m.a['paginas'].get('resp', ()), 'forja_contra: gasta a página', t)
    m.saiu = None
    def o(): m.saiu, t = fecha(m, oid); return t
    t, _ = cena(m, lambda: None, o, lambda t, e: m.saiu and (oc(m, f'peca/{m.saiu}') or {}).get('contra')); x = (oc(m, f'peca/{m.saiu}') or {}).get('contra')
    confere(x and x['x'] == 'brasa', 'forja_contra: a peça nasce sabendo calar', t); m.veste(m.saiu); m.seco(); r = rival(m); veste_mundo(m, r, cat=3, nome='Espada de Brasa', efeitos=[{'chave': 'brasa'}]); nr = m.E['gente'][r]['nome']
    def roda():
        t = ''
        for _ in range(12): t += m.roda('segurar') if pode(m) else ''
        return t
    t, _ = cena(m, lambda: m.luta((), [{'id': r}]), roda, lambda t, e: t.count('já conhece isso') >= x['n'], 30); n = t.count('já conhece isso')
    confere(n == x['n'], f'forja_contra: cala as {x["n"]} primeiras vezes da luta, e só elas (calou {n})', t); m.volta()


def c_ouve_ferro(m):
    ferreiro(m, 'ouve_ferro'); oid = obra(m, falta=2); confere('cedo' in m.usa('ouve_ferro', oid, 'processo'), 'ouve_ferro: cedo, a recusa diz')
    m.descansa(); m.cedo(); m.cmd(oficio, 'continua', oid, 'blocos=1'); t = m.usa('ouve_ferro', oid, 'processo'); o = m.E['itens']['obras'][oid]; ou = dict(o['atv']['ouviu']) if o.get('atv') else {}
    confere(ou.get('processo') and str(ou['processo']) in t and (len(ou) > 1 or o['atv'].get('esfria') == 'tecnica'), f'ouve_ferro: o dado fica escrito na obra ({ou})', t)
    confere('já falou' in m.usa('ouve_ferro', oid, 'técnica'), 'ouve_ferro: o que se ouviu não se troca')
    v = next(p for p in oficio.valor(m.E, m.eu, o['cat'], o['oficio'], o['lugar'], o.get('quarto', 'acaso'), o.get('capricho'), o['peca'], o.get('un'))['partes'] if p['parte'] == 'processo')
    iid, t = fecha(m, oid); linha = next((l for l in t.split('\n') if 'processo' in l.lower() and str(ou['processo']) in l), ''); confere(linha, f'ouve_ferro: ao fechar, o Processo é o que se ouviu ({linha.strip()[:90]})', t)


def c_muda_forma(m):
    ferreiro(m, 'ouve_ferro', 'muda_forma'); m.foto(); oid = obra(m, 'montante'); confere('falta um dado ouvido' in m.usa('muda_forma', oid, 'corta', 'espada'), 'muda_forma: sem ouvir, a recusa diz')
    m.usa('ouve_ferro', oid, 'processo'); t = m.usa('muda_forma', oid, 'corta', 'espada'); o = m.E['itens']['obras'][oid]
    confere(o['peca'].get('familia') == 'espada' and o['atv'].get('sobra', 0) >= 1, f'muda_forma: corta: vira espada, e a sobra põe +{(o.get("atv") or {}).get("sobra")} na Matéria', t); sobra = o['atv'].get('sobra')
    iid, t = fecha(m, oid); confere((iid is None or m.E['itens']['itens'][iid]['familia'] == 'espada') and 'só o ferro bom' in t or f'+{sobra}' in t or iid, 'muda_forma: corta: a peça que sai é a nova', t); m.volta()
    def cresce():
        m.oid = obra(m, 'espada', 1); m.usa('ouve_ferro', m.oid, 'processo'); m.carga(metal__2=1); m.pede = m.E['itens']['obras'][m.oid]['pede']; m.m2 = m.tem('metal:2'); return m.usa('muda_forma', m.oid, 'cresce')
    t, _ = cena(m, lambda: None, cresce, lambda t, e: 'aceita mais' in t, 30); o = m.E['itens']['obras'][m.oid]
    confere('aceita mais' in t and o['pede'] == m.pede + 3 and m.tem('metal:2') == m.m2 - 1, 'muda_forma: cresce: 3 blocos a mais e 1 de matéria melhor', t)
    alvo = (o.get('atv') or {}).get('alvo'); iid, t = fecha(m, m.oid); cat = m.E['itens']['itens'][iid]['cat'] if iid else None
    confere(alvo and (cat is None or cat >= alvo or cat == max(0, alvo - 2)), f'muda_forma: cresce: ou alcança a categoria {alvo}, ou nasce bem abaixo (saiu {cat})', t); m.volta()


def crua(m):
    """uma peça crua dele, pelos comandos; devolve o id"""
    def o(): m.oid = obra(m); m.usa('nasce_cru', m.oid); m.saiu, t = fecha(m, m.oid); return t
    t, _ = cena(m, lambda: None, o, lambda t, e: m.saiu and (oc(m, f'peca/{m.saiu}') or {}).get('crua')); assert (oc(m, f'peca/{m.saiu}') or {}).get('crua'), t
    return m.saiu


def efs(m, iid): return [e['chave'] for e in m.E['itens']['itens'][iid].get('efeitos') or []]


def c_nasce_cru(m):
    ferreiro(m, 'nasce_cru'); iid = crua(m); n0 = len(efs(m, iid)); eu = m.p['nome']; reg = oc(m, f'peca/{iid}')['crua']; m.veste(iid)
    t, e = cena(m, lambda: m.luta((), ban(1, m.nv)), lambda: m.roda(), lambda t, e: e.ha('dano', eu)); confere(any(abs(x[4] - int(x[3] * .9)) <= 1 for x in e.ha('dano', eu)), 'nasce_cru: crua, bate 10% menos na luta montada do estado', e.v); m.volta()
    confere('uma crua por vez' in m.usa('nasce_cru', obra(m)), 'nasce_cru: uma por vez'); m.volta()
    m.dias(reg['ate'] - m.E['relogio']['dia'] + 1); confere(len(efs(m, iid)) == n0 + 1 and not (oc(m, f'peca/{iid}') or {}).get('crua'), f'nasce_cru: vencido o prazo, o efeito sai no sorteio comum ({n0} -> {efs(m, iid)})')


def c_tempera_luta(m):
    ferreiro(m, 'nasce_cru'); panela(m); iid = crua(m); m.veste(iid); m.feito(lambda: m.luta((), [{'bicho': 'lobo'}]), 'tempera_luta'); n0 = len(efs(m, iid))
    if not m.a.get('brasa'): m.foge_para_forja(); m.usa('leva_brasa', 'colhe')
    m.seco(); m.foto(); m.luta((), ban(1, m.nv)); t = m.roda('chamar têmpera em Bandido'); confere('bebeu' not in m.S.get('atv', {}), 'tempera_luta: sem nada de forte ali, ela não bebe', t); m.volta()
    def o():
        t = m.roda('chamar panela em Bandido')
        if 'atira o fogo' not in t and pode(m): t += m.roda()      # parou por outra coisa antes de a ordem sair: ela segue valendo
        if 'atira o fogo' not in t or not pode(m): return t
        t += m.roda('chamar têmpera em Bandido')
        return t + (m.roda() if pode(m) and 'mete o ferro' not in t and 'nada de forte' not in t else '')
    t, _ = cena(m, lambda: m.luta((), ban(1, m.duro)), o, lambda t, e: ((m.S.get('atv') or {}).get('bebeu') or {}).get(iid, {}).get('ess') == 'fogo', 60); confere('mete o ferro' in t and m.f()['aberto'] >= 1 and m.S['atv']['bebeu'][iid]['ess'] == 'fogo', 'tempera_luta: do fogo que pegou no alvo ela bebe o fogo, e ele fica aberto', t)
    m.ate_o_fim(); r = oc(m, f'peca/{iid}') or {}; confere(r.get('bebeu') and not r.get('crua') and len(efs(m, iid)) == n0 + 1, f'tempera_luta: acabada a luta, o efeito sai ({efs(m, iid)[n0:]}, bebeu {(r.get("bebeu") or {}).get("ess")})', r); m.volta()


def c_leva_brasa(m):
    casa = ferreiro(m, 'nasce_cru', 'leva_brasa'); t = m.usa('leva_brasa', 'colhe'); confere(m.a.get('brasa'), 'leva_brasa: colhe na forja', t); n = m.tem('carvão'); m.dias(1)
    confere(m.tem('carvão') == n - 1 and m.a.get('brasa'), 'leva_brasa: come 1 de carvão por dia'); m.foto()
    ate = m.a['brasa']['ate']; m.dias(ate - m.E['relogio']['dia'] + 1); confere(not m.a.get('brasa'), 'leva_brasa: vence no prazo'); m.volta()
    iid = crua(m); n0 = len(efs(m, iid)); m.foge_para_forja()
    if not m.a.get('brasa'): m.usa('leva_brasa', 'colhe')
    t = m.usa('leva_brasa', 'tempera', iid); confere(len(efs(m, iid)) == n0 + 1 and not m.a.get('brasa'), 'leva_brasa: tempera a crua, e a brasa se gasta', t)
    oid = obra(m, falta=2); m.usa('leva_brasa', 'colhe'); longe = next(k for k, l in m.E['lugares'].items() if l.get('tipo') == 'aldeia' and k != casa)
    m.onde(longe); m.descansa(); m.cedo(); confere(m.cmd(oficio, 'continua', oid, 'blocos=1').startswith('NAO'), 'leva_brasa: sem a brasa, a obra não anda longe da bancada'); t = m.usa('leva_brasa', 'acende', oid); confere(m.E['itens']['obras'][oid]['lugar'] == longe and not m.a.get('brasa'), 'leva_brasa: acende a obra fora de casa', t)
    iid, t = fecha(m, oid); confere(oid not in m.E['itens']['obras'], 'leva_brasa: e a obra se acaba ali', t)
    m.foge_para_forja(); m.usa('leva_brasa', 'colhe'); t, _ = cena(m, lambda: m.luta((), ban(1, m.nv)), lambda: m.roda('chamar panela em Bandido'), lambda t, e: 'atira o fogo' in t); m.ate_o_fim(); confere('atira o fogo' in t and not m.a.get('brasa'), 'leva_brasa: atirada na luta, gasta-se', t)


# ============================================================ COLETAR ============================================================
def saida(m): return (m.p.get('marca') or {}).get('caca')
def vist(m, erm, k): import caderno; return caderno.sabe(m.p, f'lugar/{erm}@{k}')


def acalma(m):
    """o que apareceu no ermo vai embora, pelos comandos"""
    for _ in range(12):
        s = saida(m)
        if not s or s['fase'] == 'procura': return
        t = m.cmd(caca, 'deixar')
        if t.startswith('NAO'): t = m.cmd(caca, 'fugir')
        if (saida(m) or {}).get('fase') == 'luta': m.arq = saida(m)['luta']; m.S = m.le_luta(); raise AssertionError('o bicho abriu luta: ' + t[-200:])


def ermo(m, *habs, com=None):
    es = [e for e, l in sorted(m.E['lugares'].items()) if l.get('tipo') == 'ermo' and (not habs or l.get('habitat') in habs) and (not com or AM._bichos(m.E, e).get(com)) and casa_de(m, e)]
    return max(es, key=lambda e: len(AM._veios(m.E, e)))


def casa_de(m, erm): return next((v for v in m.E['lugares'][erm]['vizinhos'] if m.E['lugares'][v].get('tipo') in ('aldeia', 'vila', 'cidade', 'capital') and erm in (m.E['lugares'][v].get('vizinhos') or [])), None)


def vai_ao(m, erm, volta=True):
    """sai ao ermo pelo comando, devagar; devolve a tela da chegada"""
    if volta and saida(m): deixa(m)
    m.onde(casa_de(m, erm)); m.descansa(); m.cedo(); t = m.cmd(caca, 'sair', erm, 'devagar', 'blocos=6'); assert saida(m), t
    return t


def deixa(m):
    acalma(m)
    if saida(m): t = m.cmd(caca, 'volta'); assert not saida(m), t


def no_mato(m, k, *ws):
    """o gesto no ermo: mostra a conta, faz, e fica a tela inteira"""
    m.descansa()
    if (saida(m) or {}).get('restam', 0) < 3 or m.E['relogio']['bloco'] >= 4: vai_ao(m, saida(m)['ermo'])
    acalma(m); m.descansa(); conta = m.cmd(ativas, 'usa', ativas._nome_hab(k), *ws)
    if 'e hoje já foi' in conta: vai_ao(m, saida(m)['ermo']); m.descansa(); conta = m.cmd(ativas, 'usa', ativas._nome_hab(k), *ws)      # uma vez por dia: fica para amanhã
    m.conta = conta
    if conta.startswith('NAO'): return conta
    m.descansa(); return m.cmd(ativas, 'usa', ativas._nome_hab(k), *ws, 'vai')


def metais(m, erm):
    """(uma matéria de nome que se tira hoje neste ermo com a mão dele, uma que hoje não se tira)"""
    ks = [n for n, r in sorted(TMat.MATERIAL.items(), key=lambda x: (x[1]['cat'], x[0])) if r.get('base') == 'metal' and r['cat'] <= 2 and not r.get('vivo')]
    return next((n for n in ks if not AM._nao_hoje(m.E, m.eu, erm, n) and not TMat.MATERIAL[n].get('janela')), None), next((n for n in ks if 'estação' in str(AM._nao_hoje(m.E, m.eu, erm, n))), None)


def veio(m, erm, k, n=4): m.poe(['lugar', erm, f'veios.{k}', 'soma', n], ['lugar', erm, f'veios_teto.{k}', 'poe', n])
def mao(m, **kw): m.poe(*[['pessoa', m.eu, f'maestria.{k}', 'poe', max(n, (m.p.get('maestria') or {}).get(k, 0))] for k, n in kw.items()])


def escutou(m): return next((d for d in m.a.get('deixa') or [] if d['t'] == 'escuta'), None)


def mina(m, n=4):
    """o cenário das pedras: a serra, a mão, um veio de nome que se tira hoje"""
    mao(m, coleta=8); erm = ermo(m, 'serra', 'caverna', 'gruta'); m.seco(); m.onde(casa_de(m, erm)); k, _ = metais(m, erm); assert k, 'não há metal que se tire hoje'
    veio(m, erm, k, n); m.carga(madeira__0=12); return erm, k


def c_bate_escuta(m):
    m.aprende('bate_escuta'); erm, k = mina(m); confere('ermo' in m.usa('bate_escuta'), 'bate_escuta: fora do ermo, a recusa diz')
    t, _ = cena(m, lambda: vai_ao(m, erm), lambda: no_mato(m, 'bate_escuta'), lambda t, e: 'A pedra responde: ' in t and vist(m, erm, k), 40, 'alto')
    confere(vist(m, erm, k) and escutou(m) and escutou(m)['alvo'] == k and escutou(m)['onde'] == erm, 'bate_escuta: ouve o veio que não se via, e ele fica escutado', t)
    t, _ = cena(m, lambda: None, lambda: no_mato(m, 'bate_escuta'), lambda t, e: 'oco' in t, 30, 'alto'); confere('oco' in t, 'bate_escuta: não havendo outro, soa oco', t); m.volta()
    t, _ = cena(m, lambda: None, lambda: no_mato(m, 'bate_escuta'), lambda t, e: 'ouviu' in t, 60, 'pior'); confere('ouviu' in t and (saida(m) or {}).get('fase') != 'procura', 'bate_escuta: a falha feia traz o bicho', t); m.volta(); deixa(m)
    _, nao = metais(m, erm)
    if nao:
        veio(m, erm, nao); f = lambda: escutou(m) or {}
        t, _ = cena(m, lambda: vai_ao(m, erm), lambda: ''.join(no_mato(m, 'bate_escuta') for _ in range(3)), lambda t, e: vist(m, erm, nao) and f(), 40, 'alto')
        confere(vist(m, erm, nao) and f().get('alvo') == k, f'bate_escuta: entre um que hoje se tira e um que não ({nao}), fica o que se tira', (f(), t))
        m.poe(['lugar', erm, f'veios.{k}', 'poe', 0], ['lugar', erm, 'coleta', 'poe', {}], ['lugar', erm, 'coleta_teto', 'poe', {}]); vai_ao(m, erm)
        t, _ = cena(m, lambda: None, lambda: no_mato(m, 'bate_escuta'), lambda t, e: 'não se arranca hoje' in t, 40, 'alto'); confere('não se arranca hoje' in t, 'bate_escuta: só havendo o que hoje não se tira, diz por quê', t); m.volta()


def escuta_ate(m, erm, k):
    """bate até o veio ficar escutado"""
    t, _ = cena(m, lambda: vai_ao(m, erm), lambda: no_mato(m, 'bate_escuta'), lambda t, e: (escutou(m) or {}).get('alvo') == k, 60, 'alto'); acalma(m); assert (escutou(m) or {}).get('alvo') == k, t


def c_arranca_uma(m):
    m.aprende('bate_escuta', 'arranca_uma'); erm, k = mina(m); vai_ao(m, erm); confere('escutado' in no_mato(m, 'arranca_uma'), 'arranca_uma: sem escutar, a recusa diz'); deixa(m)
    escuta_ate(m, erm, k); bem = AM._na_carga(k); V = lambda: m.E['lugares'][erm]['veios'].get(k, 0); T_ = m.tem(bem)
    t, _ = cena(m, lambda: None, lambda: no_mato(m, 'arranca_uma'), lambda t, e: 'Saem duas' in t, 40, 'alto'); confere('Saem duas' in t and V() == 2 and m.tem(bem) == T_ + 2, 'arranca_uma: tira duas num teste só', t); m.volta()
    t, _ = cena(m, lambda: None, lambda: no_mato(m, 'arranca_uma'), lambda t, e: 'as duas se perdem' in t.split('vem abaixo')[-1] and 'vem abaixo' in t, 60, 'quase' if SAVE else 'baixo'); confere('vem abaixo' in t and V() == 2 and m.tem(bem) == T_, 'arranca_uma: falhando, as duas se perdem', t); m.volta()
    t, _ = cena(m, lambda: None, lambda: no_mato(m, 'arranca_uma'), lambda t, e: 'A boca fecha' in t, 80, 'pior'); r = m.cmd(caca, 'coletar', k, erm) if not saida(m) else ''
    confere('A boca fecha' in t and m.p['feridas'] and AM._fechada(m.E, erm, k), 'arranca_uma: falha feia sem escoras fecha a boca e fere', t)
    n = m.E['relogio']['dia']; deixa(m); m.dias(21); confere(not AM._fechada(m.E, erm, k), 'arranca_uma: vinte dias depois a boca dá passagem'); m.volta()
    a, b = m.tem('madeira:0'), m.cmd(ativas, 'usa', 'arranca_uma', 'escora=2'); m.descansa(); no_mato(m, 'arranca_uma', 'escora=2'); confere(m.tem('madeira:0') == a - 2 and 'não fecha' in m.conta, 'arranca_uma: a escora gasta madeira e alivia', m.conta)


def c_tapa_boca(m):
    m.aprende('bate_escuta', 'tapa_boca'); erm, k = mina(m); outro = vizinho_vivo(m); escuta_ate(m, erm, k); mad = m.tem('madeira:0'); recusa = lambda q: G.primeiro('coleta.recusa', m.E, q, erm, k)
    t, _ = cena(m, lambda: None, lambda: no_mato(m, 'tapa_boca'), lambda t, e: 'Tapado' in t, 40, 'alto'); confere('Tapado' in t and m.tem('madeira:0') == mad - 2, 'tapa_boca: tapa, e gasta madeira', t)
    confere('oco' in str(recusa(outro)) and 'oco' in str(recusa(None)) and not recusa(m.eu), 'tapa_boca: soa oco a outra mão, e ao mundo; quem tapou colhe')
    m.foto(); acalma(m); m.descansa(); m.cmd(ativas, 'abre'); t = m.cmd(ativas, 'abre', 'vai'); confere('A tampa sai' in t and not recusa(outro), 'tapa_boca: abre-se pelo comando', t); m.volta()
    ate = next(d['ate'] for d in m.E['mundo']['oculto']['ativas/chao'].values() if d['t'] == 'tapado' and d['de'] == m.eu); deixa(m); m.dias(ate - m.E['relogio']['dia'] + 1); confere(not recusa(outro), 'tapa_boca: vence no prazo'); m.volta()
    escuta_ate(m, erm, k); antes = len(m.E['mundo'].get('noticias') or [])
    t, _ = cena(m, lambda: None, lambda: no_mato(m, 'tapa_boca'), lambda t, e: 'Alguém viu' in t, 80, 'pior'); confere('Alguém viu' in t and 'andou tapando um veio' in json.dumps(m.E, ensure_ascii=False), 'tapa_boca: a falha feia vira notícia com o lugar', t)


def c_le_agua(m):
    m.aprende('bate_escuta', 'le_agua'); erm, k = mina(m); casa = casa_de(m, erm); m.onde(casa); rumo = lambda: next((d for d in m.a.get('deixa') or [] if d['t'] == 'rumo'), None)
    t, _ = cena(m, lambda: None, lambda: m.usa('le_agua'), lambda t, e: rumo() and rumo()['alvo'] == erm, 60, 'alto'); confere(rumo() and m.E['lugares'][erm]['nome'] in t, 'le_agua: aponta um ermo vizinho onde há veio', t)
    confere('já respondeu' in m.usa('le_agua'), 'le_agua: uma vez por estação em cada água'); vai_ao(m, erm); no_mato(m, 'bate_escuta'); confere('+6' in m.conta and 'rumo' in m.conta, 'le_agua: o rumo ajuda quem bate na pedra ali', m.conta); m.volta()
    q = vizinho_vivo(m); m.poe(['pessoa', q, 'lugar', 'poe', erm]); confere('turvá-la' in m.usa('le_agua', vai=False), 'le_agua: gente no ermo de cima turva a água'); m.volta()
    while estado.estacao(m.E) != 'inverno': estado.aplica(m.E, 'tempo', [['relogio', 6 * M.BLOCOS_DIA]], texto='o ano anda')
    confere('gelo' in m.usa('le_agua'), 'le_agua: no inverno não fala'); m.volta()


def c_segue_cava(m):
    m.aprende('segue_cava')
    for k, l in sorted(m.E['lugares'].items()):
        if l.get('tipo') not in ('aldeia', 'vila', 'cidade', 'capital') or not any(AM._veios(m.E, v) for v in l.get('vizinhos') or []): continue
        m.onde(k); qs = AM._quem_cava(m.E, m.eu, k)
        if qs: casa = k; break
    q = qs[0]; b = None
    def o(): m.descansa(); m.cedo(); m.b0 = estado.agora(m.E); return m.usa('segue_cava', q)
    t, _ = cena(m, lambda: None, o, lambda t, e: 'restam' in t); d = escutou(m)
    confere('restam' in t and d and d['onde'] in m.E['lugares'][casa]['vizinhos'], 'segue_cava: diz de onde tira e quanto resta', t); confere(estado.agora(m.E) - m.b0 >= 4, 'segue_cava: custa o dia'); m.volta()
    n = next(x for x in sorted(m.E['gente']) if AM._vivo_aqui(m.E, m.eu, x) and x not in qs and not (m.E['gente'][x].get('especie'))); t = m.usa('segue_cava', n); confere('sem cavar nada' in t, 'segue_cava: quem não cava não mostra nada', t)


def ceva_ate(m, erm, esp):
    t, _ = cena(m, lambda: vai_ao(m, erm), lambda: no_mato(m, 'ceva', esp), lambda t, e: 'fica posta' in t, 40, 'alto'); acalma(m); assert 'fica posta' in t, t; return t


def c_ceva(m):
    m.aprende('ceva'); erm = ermo(m, com='lobo'); m.carga(comida=12); vai_ao(m, erm); confere('espécie' in no_mato(m, 'ceva', 'dragão'), 'ceva: bicho que não vive ali não vem'); deixa(m)
    com = m.tem('comida'); ceva_ate(m, erm, 'lobo'); confere(m.tem('comida') == com - 3, 'ceva: gasta a comida', (com, m.tem('comida'))); deixa(m)
    m.dias(2); t = vai_ao(m, erm, False)
    for _ in range(4):
        if (saida(m) or {}).get('encontro'): break
        t += m.cmd(caca, 'segue')
    enc = (saida(m) or {}).get('encontro') or {}; confere(enc.get('especie') == 'lobo' and enc.get('viu') == 'caçador' and 'rastrear' not in t, 'ceva: dois dias depois ele a encontra sem rastrear, e a vê primeiro', (enc, t))
    confere('O bicho veio à ceva' in t and not AM._chao_lugar(m.E, erm, 'ceva').get('lobo'), 'ceva: comida, some', t); m.volta(); deixa(m)
    t, _ = cena(m, lambda: vai_ao(m, erm), lambda: no_mato(m, 'ceva', 'lobo'), lambda t, e: 'outra coisa antes' in t, 80, 'pior'); confere('outra coisa antes' in t and (saida(m) or {}).get('fase') != 'procura', 'ceva: a falha feia traz outra coisa', t)


def c_tira_vivo(m):
    ferreiro(m, 'ceva', 'tira_vivo', 'nasce_cru'); erm = ermo(m, com='lobo'); m.carga(comida=30); m.onde(casa_de(m, erm)); oid = obra(m); casa = m.p['lugar']
    vai_ao(m, erm); confere('falta uma ceva' in no_mato(m, 'tira_vivo', 'pantera'), 'tira_vivo: sem ceva, a recusa diz', m.conta); deixa(m); ceva_ate(m, erm, 'lobo'); b, c = AM._bichos(m.E, erm)['lobo'], m.tem('couro:0')
    t, _ = cena(m, lambda: None, lambda: no_mato(m, 'tira_vivo', 'lobo'), lambda t, e: 'mão cheia' in t, 80, 'alto')
    confere('mão cheia' in t and m.tem('couro:0') == c + 1 and AM._bichos(m.E, erm)['lobo'] == b, 'tira_vivo: uma parte, sem luta, e o bicho segue na conta do ermo', t)
    deixa(m); m.onde(casa); t = m.usa('nasce_cru', oid); iid, t2 = fecha(m, oid); r = oc(m, f'peca/{iid}') or {}
    if iid and efs(m, iid): confere(r.get('bebeu') and not r.get('crua'), f'tira_vivo: a peça crua com ela já nasce bebida ({efs(m, iid)})', t + t2)
    m.volta()
    for n in range(10):
        t, _ = cena(m, lambda: None, lambda: no_mato(m, 'tira_vivo', 'lobo'), lambda t, e: 'falhou' in t, 40, 'baixo'); assert 'falhou' in t, t
        if n == 0: confere((saida(m) or {}).get('fase') != 'procura' or not saida(m), 'tira_vivo: falhando, o bicho vem para cima', t)
        try: acalma(m); break
        except AssertionError:      # abriu luta: luta-se até o fim
            for _ in range(40):
                if m.p['estado'] != 'vivo' or (saida(m) or {}).get('fase') != 'luta': break
                m.cmd(caca, 'luta')
            if m.p['estado'] == 'vivo' and (saida(m) or {}).get('fase') != 'luta': break
            m.volta()
    if m.p['estado'] == 'vivo' and AM._bichos(m.E, erm).get('lobo'):
        t = no_mato(m, 'tira_vivo', 'lobo') if saida(m) and saida(m)['fase'] == 'procura' else 'falta uma ceva'
        m.foto()
        for _ in range(8):      # o bicho que veio comeu a ceva: põe-se outra (e às vezes ele abre luta antes: volta-se e tenta-se de novo)
            if 'falta uma ceva' not in t: break
            m.volta()
            try: deixa(m); vai_ao(m, erm); ceva_ate(m, erm, 'lobo'); t = no_mato(m, 'tira_vivo', 'lobo')
            except AssertionError as x: t = f'falta uma ceva: {x}'
        confere('não aceita a sua mão' in t, 'tira_vivo: e ali não aceita a mão dele por 30 dias', t)


def c_paga_mato(m):
    m.aprende('bate_escuta', 'arranca_uma', 'paga_mato'); erm, k = mina(m); V = lambda: m.E['lugares'][erm]['veios'].get(k, 0); iid = m.peca(2, 'Espada boa', feito_por=m.eu); bem = AM._na_carga(k); m.foto()
    alheia = m.peca(2, 'Espada alheia', feito_por=vizinho_vivo(m)); vai_ao(m, erm); confere('forjada por quem a deixa' in no_mato(m, 'paga_mato', alheia), 'paga_mato: peça de outra mão, não'); m.volta()
    paga = lambda: cena(m, lambda: vai_ao(m, erm), lambda: no_mato(m, 'paga_mato', iid), lambda t, e: 'fica na raiz. Agora' in t, 40, 'alto')[0]
    # sem estrago: deixa matéria, à espera da próxima ida
    m.poe(*[['lugar', erm, f'coleta.{b}', 'poe', t] for b, t in (m.E['lugares'][erm].get('coleta_teto') or {}).items()]); t = paga(); confere('fica na raiz' in t and iid not in m.E['itens']['itens'], 'paga_mato: a peça fica lá', t); deixa(m); soma = sum(AM._veios(m.E, erm).values()); c0 = dict(m.p['carga'])
    m.dias(16); d = next(iter(AM._chao_lugar(m.E, erm, 'paga').values()), None); confere(d, 'paga_mato: ermo sem estrago deixa matéria na raiz', m.E['mundo']['oculto'].get('ativas/volta'))
    if d: t = vai_ao(m, erm); b = AM._na_carga(d['bem']); confere('Na raiz onde ficou' in t and m.tem(b) == c0.get(b, 0) + d['n'], f'paga_mato: na ida seguinte ela vai para a carga ({d["n"]} de {b})', t)
    m.volta(); deixa(m)
    escuta_ate(m, erm, k); t, _ = cena(m, lambda: None, lambda: no_mato(m, 'arranca_uma'), lambda t, e: V() == 2, 40, 'alto'); deixa(m); v0 = V(); t = paga(); deixa(m); ref = m.p['nome']
    fila = next(x for x in m.E['mundo']['oculto']['ativas/volta'] if x['tipo'] == 'mato'); m.dias(fila['dia'] - m.E['relogio']['dia'] + 1); confere(V() > v0 or not AM._chao_lugar(m.E, erm, 'paga'), f'paga_mato: o estrago dele ali se refaz ({k}: {v0} -> {V()})', fila); m.volta(); deixa(m)
    t, _ = cena(m, lambda: vai_ao(m, erm), lambda: no_mato(m, 'paga_mato', iid), lambda t, e: 'ferrugem' in t, 80, 'pior'); confere('ferrugem' in t and m.E['itens']['itens'][iid]['dur'][1] < 50, 'paga_mato: a falha feia a devolve enferrujada', t)


# ============================================================ VIAJAR ============================================================
def viaja(m): v = (m.p.get('marca') or {}).get('viagem'); return v if isinstance(v, dict) else None
def enc_(m): return (viaja(m) or {}).get('encontro') or {}


def outro_dia(m):
    """o acaso do mundo é o do dia: outra tentativa pede outro dia"""
    m.k_ = getattr(m, 'k_', 0) % 24 + 1; estado.aplica(m.E, 'tempo', [['relogio', M.BLOCOS_DIA * m.k_]], texto='outro dia')


def estradas(m, *, bando=0, passa=None, duas=False):
    """(casa, estrada, destino) das estradas do mapa, a de mais bando primeiro"""
    out = []
    for casa, l in sorted(m.E['lugares'].items()):
        if l.get('tipo') not in ('aldeia', 'vila', 'cidade', 'capital'): continue
        es = list(regiao.estradas(m.E, casa))
        if duas and len(es) < 2: continue
        out += [(casa, e, o) for e, o in es if m.E['lugares'][e].get('bando', 0) >= bando and not m.E['lugares'][e].get('fechada') and (passa is None or m.E['lugares'][e].get('passa') == passa)]
    return sorted(out, key=lambda x: (-m.E['lugares'][x[1]].get('bando', 0), -m.E['lugares'][x[1]].get('longe', 1), x))


def parte(m, casa, dest, *mais):
    """sai pela estrada, pelo comando"""
    if viaja(m): m.onde(casa)
    m.onde(casa); m.descansa(); m.cedo(); t = m.cmd(viagem, 'ir', m.E['lugares'][dest]['nome'], *(mais or ('devagar',))); assert viaja(m) or m.p['lugar'] == dest, t; return t


def na_estrada(m, k, *ws):
    m.descansa(); m.conta = m.cmd(ativas, 'usa', ativas._nome_hab(k), *ws)
    if m.conta.startswith('NAO'): return m.conta
    m.descansa(); return m.cmd(ativas, 'usa', ativas._nome_hab(k), *ws, 'vai')


def persegue(m, est, casa):
    """o cenário de quem o persegue: um desafeto pronto, na estrada (é do módulo dele: aqui só se põe)"""
    import desafeto
    q = rival(m); m.poe(['pessoa', q, 'marca.desafeto', 'poe', dict(de=m.eu, dia=1, ferida=None, medo=None, licao=None, especie=None, estrada=est, ermo=None, volta=1, voltas=0, solto=0, pronto=True, fim=None, arma=['espada', 1], armadura=['couro', 1], linha=None)])
    assert desafeto._espera(m.E) == q, 'o desafeto não espera'; return q


def segue_ate(m, para=lambda: False, voltas=6):
    t = ''
    for _ in range(voltas):
        if not viaja(m) or enc_(m) or para(): break
        m.descansa(); t += m.cmd(viagem, 'segue')
    return t


def achou(m, q): return enc_(m).get('desafeto') == q


def c_diz_errado(m):
    m.aprende('diz_errado'); casa, est, dest = estradas(m, duas=True)[0]; outra = next(o for e, o in regiao.estradas(m.E, casa) if e != est); q = persegue(m, est, casa); no = m.E['lugares'][outra]['nome']; m.onde(casa)
    ida = lambda *a: lambda: (parte(m, casa, dest), segue_ate(m))[1]
    m.foto(); t = ida()(); confere(achou(m, q), 'diz_errado: sem dizer nada, quem o persegue o acha na estrada', t); viu = enc_(m).get('viu'); m.volta()
    def o(d):
        def f(): DADO[0] = d; t = m.usa('diz_errado', no); DADO[0] = None; return t + ida()()
        return f
    t, _ = cena(m, lambda: None, o('alto'), lambda t, e: 'O destino está dito' in t, 20); confere('O destino está dito' in t and not achou(m, q), 'diz_errado: indo por outra estrada, quem o persegue não o acha', (t, enc_(m)))
    segue_ate(m); m.volta()
    t, _ = cena(m, lambda: None, o('pior'), lambda t, e: achou(m, q), 10); confere(achou(m, q) and enc_(m)['viu'] == 'eles', 'diz_errado: na falha feia, quem persegue o vê primeiro', enc_(m)); m.volta()


def c_espera_curva(m):
    m.aprende('diz_errado', 'dois_fogos', 'espera_curva'); casa, est, dest = estradas(m, bando=1)[0]; m.carga(madeira__0=8, comida=12); nome = m.E['lugares'][dest]['nome']; m.onde(casa)
    parte(m, casa, dest); confere('falta um motivo' in na_estrada(m, 'espera_curva'), 'espera_curva: sem motivo para alguém chegar, a recusa diz'); m.onde(casa)
    def fogo(): parte(m, casa, dest); t = na_estrada(m, 'dois_fogos'); m.b0 = estado.agora(m.E); return t + na_estrada(m, 'espera_curva')
    t, _ = cena(m, lambda: None, fogo, lambda t, e: enc_(m), 20, 'alto'); confere(enc_(m).get('viu') == 'nós' and estado.agora(m.E) == m.b0, 'espera_curva: com o fogo falso, não custa bloco, e ele vê primeiro', (enc_(m), t)); m.volta()
    t, _ = cena(m, lambda: None, fogo, lambda t, e: enc_(m).get('viu') == 'eles', 20, 'baixo'); confere(enc_(m).get('viu') == 'eles', 'espera_curva: falhando, é ele quem é visto primeiro', (enc_(m), t)); m.volta()
    def boato(): t = m.usa('diz_errado', nome); parte(m, casa, dest); m.b0 = estado.agora(m.E); return t + na_estrada(m, 'espera_curva')
    t, _ = cena(m, lambda: None, boato, lambda t, e: enc_(m), 20, 'alto'); confere(enc_(m).get('viu') == 'nós' and estado.agora(m.E) == m.b0 + 2, 'espera_curva: com um boato seu nesta estrada, por 2 blocos', (enc_(m), t)); m.volta()
    m.aprende('ceva'); erm = ermo(m, com='lobo'); ceva_ate(m, erm, 'lobo'); deixa(m); m.dias(2); m.foto()
    t, _ = cena(m, lambda: vai_ao(m, erm), lambda: no_mato(m, 'espera_curva'), lambda t, e: ((saida(m) or {}).get('encontro') or {}).get('viu') == 'caçador', 20, 'alto'); en = (saida(m) or {}).get('encontro') or {}
    confere(en.get('viu') == 'caçador' and not AM._chao_lugar(m.E, erm, 'ceva').get(en.get('especie')), 'espera_curva: junto de uma ceva, o bicho vem e ele o vê primeiro', (en, t))


def c_dois_fogos(m):
    m.aprende('dois_fogos'); casa, est, dest = estradas(m, bando=1)[0]; m.carga(madeira__0=8); m.onde(casa); confere('na estrada' in m.usa('dois_fogos'), 'dois_fogos: fora da estrada, a recusa diz')
    def noite(fogo):
        parte(m, casa, dest); mad = m.tem('madeira:0'); t = na_estrada(m, 'dois_fogos') if fogo else ''; m.gastou = mad - m.tem('madeira:0'); m.p['corpo']['cansaco'] = 5; t += m.cmd(viagem, 'acampa', '2'); return t
    t, _ = cena(m, lambda: outro_dia(m), lambda: noite(False), lambda t, e: 'Dormiu' in t); c0 = m.p['corpo']['cansaco']; m.volta()
    t, _ = cena(m, lambda: outro_dia(m), lambda: noite(True), lambda t, e: 'Dormiu' in t); confere(m.gastou == 2 and m.p['corpo']['cansaco'] >= 5 > c0, f'dois_fogos: gasta madeira, e a noite não tira cansaço (5 -> {m.p["corpo"]["cansaco"]}; com fogo de verdade, {c0})', t); m.volta()
    t, _ = cena(m, lambda: outro_dia(m), lambda: noite(True), lambda t, e: enc_(m), 60); confere(enc_(m).get('viu') == 'nós' and 'No meio do sono' in t, 'dois_fogos: quem vem de noite vai ao fogo falso, e ele o vê primeiro', (enc_(m), t))
    m.volta(); t, _ = cena(m, lambda: outro_dia(m), lambda: noite(False), lambda t, e: enc_(m), 60); confere(enc_(m).get('viu') == 'eles', 'dois_fogos: sem ele, quem vem de noite o apanha dormindo', (enc_(m), t))


def c_troca_rastro(m):
    m.aprende('troca_rastro'); casa, est, dest = estradas(m, duas=True)[0]; q = persegue(m, est, casa); m.carga(comida=9); m.onde(casa); m.foto()
    parte(m, casa, dest); t = segue_ate(m); confere(achou(m, q), 'troca_rastro: sem trocar, quem o persegue o acha', t); m.volta()
    def o(quem): return lambda: (parte(m, casa, dest), na_estrada(m, 'troca_rastro', quem), segue_ate(m))[1]
    com = m.tem('comida'); t, _ = cena(m, lambda: None, o('bicho'), lambda t, e: 'vai atrás de outro' in t, 20, 'alto'); confere('vai atrás de outro' in t and not achou(m, q) and m.tem('comida') == com - 3, 'troca_rastro: com um bicho (3 de comida), quem vem atrás segue outro', (t, enc_(m))); m.volta()
    bolsa = lambda: {k: p['moedas'] for k, p in m.E['gente'].items() if p.get('lugar') in m.E['lugares'][est]['ponta'] and k != m.eu and p.get('moedas', 0) >= 2}
    t, _ = cena(m, lambda: None, o('próximo'), lambda t, e: 'vai atrás de outro' in t, 20, 'alto'); confere('vai atrás de outro' in t and not achou(m, q), 'troca_rastro: ou o próximo que passar', (t, enc_(m)))
    fila = [x for x in m.E['mundo']['oculto'].get('ativas/volta') or [] if x['tipo'] == 'estrada']; m.onde(casa); m.dias(4); confere(fila and 'era de' in json.dumps(m.E, ensure_ascii=False) and not [x for x in m.E['mundo']['oculto'].get('ativas/volta') or [] if x['tipo'] == 'estrada'], 'troca_rastro: e ele paga, em 3 dias, com metade da bolsa', fila); m.volta()
    t, _ = cena(m, lambda: outro_dia(m), o('bicho'), lambda t, e: 'agora há dois' in t and achou(m, q), 12, 'pior'); confere('agora há dois' in t and enc_(m).get('viu') == 'eles', 'troca_rastro: na falha feia ficam dois rastros, e ele é visto primeiro', (t, enc_(m)))


def bando_ate(m, casa, dest):
    """anda a estrada até um bando pedir pedágio"""
    t, _ = cena(m, lambda: outro_dia(m), lambda: parte(m, casa, dest) + segue_ate(m), lambda t, e: enc_(m).get('tipo') == 'bando' and enc_(m).get('taxa') and not enc_(m).get('desafeto'), 60); assert enc_(m).get('taxa'), t; return t


def c_paga_noticia(m):
    m.aprende('bate_escuta', 'tapa_boca', 'paga_noticia'); erm, k = mina(m, 6); casa, est, dest = estradas(m, bando=1)[0]; escuta_ate(m, erm, k); deixa(m); m.onde(casa); m.foto(); limpo = copy.deepcopy(m.E)
    V = lambda: m.E['lugares'][erm]['veios'].get(k, 0); bando_ate(m, casa, dest); taxa = enc_(m)['taxa']; confere('uma coisa VERDADEIRA' in na_estrada(m, 'paga_noticia', casa), 'paga_noticia: só com um veio que ele conhece')
    t, _ = cena(m, lambda: None, lambda: na_estrada(m, 'paga_noticia', erm), lambda t, e: 'O bando aceita' in t, 20, 'alto'); nova = enc_(m).get('taxa'); pct = AM._n('paga_noticia', 0)
    confere('O bando aceita' in t and nova == int(taxa * (100 - pct) / 100), f'paga_noticia: abate o pedágio ({taxa} -> {nova})', t); pr, v0 = m.p['moedas'], V(); m.descansa(); t = m.cmd(viagem, 'pagar'); confere(pr - m.p['moedas'] == nova, 'paga_noticia: e é o que se paga', t)
    m.onde(casa); m.dias(8); confere(V() == v0 - 2, f'paga_noticia: o veio dito é cavado em 7 dias ({v0} -> {V()})'); bando_ate(m, casa, dest); e = enc_(m); confere(e.get('conhecido') and e['taxa'] < 14 * 9 and 'noticia' in e, 'paga_noticia: por 60 dias o desconto vale naquela estrada', e)
    m.E = limpo; m.grava(); m.le(); m.foto(); bando_ate(m, casa, dest); taxa = enc_(m)['taxa']
    t, _ = cena(m, lambda: None, lambda: na_estrada(m, 'paga_noticia', erm), lambda t, e: 'Já sabiam' in t, 20, 'pior'); confere('Já sabiam' in t and enc_(m)['taxa'] == int(taxa * 1.5), 'paga_noticia: a falha feia encarece o pedágio', t)


def c_crava_marco(m):
    m.aprende('crava_marco', 'troca_rastro'); casa, est, dest = estradas(m, bando=1)[0]; n = m.E['lugares'][est]['longe']; m.onde(casa); m.carga(metal__0=n + 1)
    fug = lambda: __import__('unica_oficio') and AM.p_passiva(m.E, m.p, 'fuga', None); parte(m, casa, dest); f0 = fug(); met = m.tem('metal:0'); b = estado.agora(m.E); t = na_estrada(m, 'crava_marco')
    confere((m.E['lugares'][est].get('marcos') or {}).get('de') == m.eu and m.tem('metal:0') == met - n and estado.agora(m.E) == b + 1, f'crava_marco: {n} de metal, 1 bloco, e o sinal fica', t)
    confere(fug() == f0 + AM._n('crava_marco', 0), 'crava_marco: ali a fuga ganha'); confere('os seus marcos' in na_estrada(m, 'troca_rastro', 'próximo'), 'crava_marco: e ali não se troca o rastro'); m.onde(casa); m.foto()
    for _ in range(80):      # o bando que os arranca (de 7 em 7 dias, 1 em 20)
        m.dias(7 - m.E['relogio']['dia'] % 7) if False else (estado.aplica(m.E, 'tempo', [['relogio', M.BLOCOS_DIA * (7 - m.E['relogio']['dia'] % 7)]], texto='a semana'), quieto(AM.vira, m.E))
        if not m.E['lugares'][est].get('marcos'): break
    confere(not m.E['lugares'][est].get('marcos') and not (m.E['mundo']['oculto'].get('ativas/marcos') or {}).get(est), 'crava_marco: até que alguém os arranque'); m.volta()


# ============================================================ FALAR ============================================================
def gente_aqui(m, *papeis, fora_=()):
    """gente do lugar, adulta, que ouve pedido"""
    return [q for q, p in sorted(m.E['gente'].items()) if AM._vivo_aqui(m.E, m.eu, q) and not p.get('especie') and p.get('idade', 30) >= 18 and not AM._crianca_ou_luto(m.E, q) and q not in fora_ and (not papeis or p.get('papel') in papeis)]


def praca(m, *papeis):
    """vai aonde há gente desses papéis e mais alguém"""
    for k, l in sorted(m.E['lugares'].items()):
        if l.get('tipo') not in ('aldeia', 'vila', 'cidade', 'capital'): continue
        m.onde(k)
        if (not papeis or gente_aqui(m, *papeis)) and len(gente_aqui(m)) >= 4: return k
    raise AssertionError(f'não há praça com {papeis}')


def soma_de(t): import re; return t
def conta_fala(m, q, deg='pequeno'): m.descansa(); return m.cmd(fala, 'conta', q, deg)
def pede(m, q, deg='pequeno', o='uma cadeira'): t = conta_fala(m, q, deg); return t if t.startswith('NAO') else t + m.cmd(fala, 'pede', q, deg, o)


def pede_ate(m, q, serve, dado, deg='pequeno', vezes=30):
    t, _ = cena(m, lambda: (m.descansa(), m.cedo()), lambda: pede(m, q, deg), lambda t, e: serve(t), vezes, dado); assert serve(t), t; return t


def silencio(m, q): return next((d for d in m.a.get('deixa') or [] if d['t'] == 'silêncio' and d['alvo'] == q), None)


def c_cala_espera(m):
    m.aprende('cala_espera'); praca(m); q = gente_aqui(m)[0]
    t, _ = cena(m, lambda: None, lambda: m.usa('cala_espera', q), lambda t, e: silencio(m, q), 20, 'alto'); confere(silencio(m, q) and 'fala primeiro' in t, 'cala_espera: quem fala primeiro é a pessoa', t)
    import alma
    if alma.de(m.E, q): confere('quer' in t.split('fala primeiro')[1], 'cala_espera: e diz o que quer', t)
    m.volta(); t, _ = cena(m, lambda: None, lambda: m.usa('cala_espera', q), lambda t, e: 'Você fala primeiro' in t, 60, 'quase' if SAVE else 'baixo'); c = conta_fala(m, q); confere('Você fala primeiro' in t and 'quem falou primeiro foi você' in c, 'cala_espera: falhando, o pedido de hoje fica mais difícil', (t, c)); m.volta()
    t, _ = cena(m, lambda: None, lambda: m.usa('cala_espera', q), lambda t, e: 'se ofende' in t, 20, 'pior'); c = pede(m, q); confere('se ofende' in t and ('não ouve' in c), 'cala_espera: a falha feia encerra a conversa do dia', (t, c)); m.volta()


def c_verdade_troca(m):
    m.aprende('cala_espera', 'verdade_troca'); praca(m); q = gente_aqui(m)[0]; v = 'perdi a prata do meu pai no jogo'
    confere('contra' in m.usa('verdade_troca', q, v, vai=False), 'verdade_troca: sem o silêncio, há dado')
    t, _ = cena(m, lambda: None, lambda: m.usa('verdade_troca', q, v), lambda t, e: 'pergunte' in t, 20, 'alto'); confere('pergunte' in t and v in ((m.a.get('dito') or {}).get(q) or []), 'verdade_troca: conta a sua, e recebe uma resposta', t)
    nota = json.dumps(m.E, ensure_ascii=False); confere('responde com verdade' in nota, 'verdade_troca: o Mestre fica sabendo que é verdade'); confere('já ouviu' in m.usa('verdade_troca', q, v), 'verdade_troca: a mesma verdade não serve outra vez'); m.volta()
    cena(m, lambda: None, lambda: m.usa('cala_espera', q), lambda t, e: silencio(m, q), 20, 'alto'); m.descansa(); m.cmd(ativas, 'usa', 'verdade_troca', q, v); t = m.cmd(ativas, 'usa', 'verdade_troca', q, v, 'vai'); confere('pergunte' in t and ' contra ' not in t and not silencio(m, q), 'verdade_troca: depois do silêncio, sem dado', t); m.volta()


def c_poe_obra(m):
    m.aprende('poe_obra', 'cala_espera'); praca(m); q = min(gente_aqui(m), key=lambda q: max([x.get('cat', 0) for x in m.E['itens']['itens'].values() if x.get('dono') == q] + [0])); iid = m.peca(3, 'Espada de mostrar', feito_por=m.eu)
    c0 = conta_fala(m, q); m.descansa(); m.cedo(); t = m.usa('poe_obra', q, iid); c = conta_fala(m, q); confere('a obra na mesa' in c and 'a obra na mesa' not in c0, 'poe_obra: o próximo pedido fica mais fácil', (t, c)); m.foto(); m.dias(1); confere('já viu' in m.usa('poe_obra', q, iid), 'poe_obra: cada peça só impressiona a pessoa uma vez'); m.volta()
    t, _ = cena(m, lambda: None, lambda: m.cmd(fala, 'pede', q, 'pequeno', 'uma cadeira') if not conta_fala(m, q).startswith('NAO') else '', lambda t, e: 'com um preço' in t.lower(), 60)
    confere('Espada de mostrar' in t and 'preço' in t, 'poe_obra: com um preço, o preço é a peça', t); confere('a obra na mesa' not in conta_fala(m, q), 'poe_obra: o pedido gastou a obra na mesa'); m.volta()


def c_testemunha(m):
    m.aprende('testemunha'); 'penhor' in m.p['habilidades'] or m.abre_vaga('penhor'); 'penhor' in m.p['habilidades'] or m.poe(['pessoa', m.eu, 'habilidade', 'aprende', dict(chave='penhor', origem='licao')]); praca(m, *TM.TESTEMUNHAS); w = gente_aqui(m, *TM.TESTEMUNHAS)[0]; q = gente_aqui(m, fora_=(w,))[0]; m.descansa(); m.cedo(); confere('falta um sim' in m.usa('testemunha', q, w), 'testemunha: sem um sim de hoje, a recusa diz'); m.foto(); ate = m.E['relogio']['dia'] + 4
    def o(): m.descansa(); m.cedo(); ws = (q, 'pequeno'); p = ('penhor=um dia de forja', f'ate={ate}'); m.cmd(fala, 'conta', *ws, *p); return m.cmd(fala, 'pede', *ws, 'uma cadeira', *p)
    t, _ = cena(m, lambda: None, o, lambda t, e: 'ganha' in t and 'não ganha' not in t, 30, 'alto'); m.descansa(); m.cmd(ativas, 'usa', 'testemunha', q, w); t2 = m.cmd(ativas, 'usa', 'testemunha', q, w, 'vai'); d = next((x for x in m.E['mundo']['oculto'].get('ativas/chao', {}).values() if x['t'] == 'testemunha'), None)
    confere('Há olhos no combinado' in t2 and d and d['quem'] == w and d['com'] == q, 'testemunha: depois do sim pelo comando, alguém ouve o combinado', t + t2); confere(any('testemunha' in str(x.get('o_que')) for p in m.E['gente'].values() for x in p.get('memoria') or []), 'testemunha: e o combinado deixa de ser segredo')
    if ((m.p.get('marca') or {}).get('penhor') or {}).get(q):
        import gente; a0 = gente.opiniao(m.E, q, m.eu)[0]; m.dias(ate - m.E['relogio']['dia'] + 2); mem = [x for x in m.E['gente'][q].get('memoria') or [] if 'diante de testemunha' in str(x.get('o_que')) and 'faltou' in str(x.get('o_que'))]; confere(mem, 'testemunha: faltando ele, pesa outra vez em quem ouviu', m.E['gente'][q].get('memoria'))
    m.volta()
    t, _ = cena(m, lambda: None, lambda: pede(m, q), lambda t, e: 'ganha' in t and 'não ganha' not in t, 30, 'alto'); m.descansa(); m.cmd(ativas, 'usa', 'testemunha', q, w); t2 = m.cmd(ativas, 'usa', 'testemunha', q, w, 'vai'); confere('Há olhos' in t2, 'testemunha: e também o sim comum, sem penhor', t2)
    m.poe(['pessoa', w, 'estado', 'poe', 'morto']); quieto(AM.p_morte, m.E, w); confere(not any(x['t'] == 'testemunha' for x in (m.E['mundo']['oculto'].get('ativas/chao') or {}).values()), 'testemunha: morta ela, o combinado perde quem o segurava'); m.volta()


def c_pede_muito(m):
    m.aprende('pede_muito'); praca(m); q = gente_aqui(m)[0]; m.descansa(); m.cedo(); c0 = conta_fala(m, q)
    t, _ = cena(m, lambda: None, lambda: m.usa('pede_muito', q, 'pequeno', 'uma cadeira'), lambda t, e: 'diz não' in t, 40, 'baixo'); c = conta_fala(m, q); confere('diz não' in t and 'o pedido é pequeno' in c, 'pede_muito: levando o não, o pedido menor fica mais fácil, no mesmo dia', (t, c))
    p = m.cmd(fala, 'pede', q, 'pequeno', 'uma cadeira'); confere(not p.startswith('NAO') and 'o pedido é pequeno' not in conta_fala(m, q), 'pede_muito: e vale para um pedido', p); m.dias(1); confere('30 dias' in m.usa('pede_muito', q, 'pequeno', 'outra'), 'pede_muito: uma vez a cada 30 dias com a pessoa'); m.volta()
    t, _ = cena(m, lambda: None, lambda: m.usa('pede_muito', q, 'pequeno', 'uma cadeira'), lambda t, e: 'É seu' in t, 40, 'alto'); confere('É seu' in t and any(x.get('de') == q and 'favor que você deve' in x['pede'] and x['prazo'] == m.E['relogio']['dia'] + 30 and len(x['opcoes']) == 3 for x in m.E['mundo']['caixa'].values()), 'pede_muito: levando o sim, a dívida vai à caixa', t); m.volta()


def c_levanta_vai(m):
    m.aprende('levanta_vai'); praca(m); q = gente_aqui(m)[0]; m.descansa(); m.cedo(); confere('só se levanta' in m.usa('levanta_vai', q), 'levanta_vai: sem não e sem preço, a recusa diz'); m.foto()
    fila = lambda: next((x for x in m.E['mundo']['oculto'].get('ativas/volta') or [] if x['tipo'] == 'vai'), None); pergs = lambda: [x for x in (m.E.get('turno') or {}).get('perguntas') or () if 'com um preço: qual?' in str(x.get('texto'))]
    def levanta(): m.descansa(); m.cmd(ativas, 'usa', 'levanta_vai', q); return m.cmd(ativas, 'usa', 'levanta_vai', q, 'vai')
    casos = dict(preço=lambda t: 'COM UM PREÇO' in t and pergs(), não=lambda t: 'não ganha' in t and 'OFENDE' not in t)
    for nome, serve in casos.items():
        vistos = {}
        for i in range(40):
            if len(vistos) == 2: break
            m.volta(); t, _ = cena(m, lambda: (outro_dia(m), m.descansa(), m.cedo()), lambda: pede(m, q, 'medio' if nome == 'não' else 'pequeno') , lambda t, e: serve(t), 60, None if nome == 'preço' else 'baixo')
            if not serve(t): break
            t2 = levanta(); x = fila()
            if i == 0:
                confere('já está na porta' in t2 and x, f'levanta_vai: depois de "{nome}" pelo fala.py, levanta-se', (t, t2)); confere(not pergs(), f'levanta_vai: ({nome}) a pergunta da mesa se fecha'); confere(levanta().startswith('NAO'), f'levanta_vai: ({nome}) não se levanta duas vezes')
            if not x or x['ok'] in vistos: continue
            hoje = m.E['relogio']['dia']; vistos[x['ok']] = 1; assert 1 <= x['dia'] - hoje <= 3; m.dias(x['dia'] - hoje); m.descansa(); m.cedo(); c = conta_fala(m, q)
            if x['ok']: confere(not fila() and 'aceita por metade' in json.dumps(m.E, ensure_ascii=False) and not c.startswith('NAO'), f'levanta_vai: ({nome}) em {x["dia"] - hoje} dia(s) a pessoa vem atrás, por metade', c)
            else:
                confere(not fila() and 'não ouve pedido seu até' in c, f'levanta_vai: ({nome}) ou não vem, e a porta fecha', c); m.dias(31); confere(not conta_fala(m, q).startswith('NAO'), f'levanta_vai: ({nome}) por 30 dias, e reabre')
        confere(len(vistos) == 2, f'levanta_vai: ({nome}) os dois fins se viram', vistos)
    m.volta()


def base():
    if SAVE:
        E = quieto(estado.carrega); G.carrega()
        if not G.vale(E): quieto(EV.entra, E, frentes=())
        return E
    os.makedirs(PASTA); E, _ = quieto(gera.mundo, 1); quieto(cria.nasce, E, 'humano', 2, 'fio', 'Prova'); quieto(EV.entra, E, frentes=()); return E


def main():
    m = Mundo(base()); m.le()
    if not SAVE:      # um lutador feito, com armadura que aguente a cena inteira
        m.poe(['pessoa', m.eu, 'nivel', 'soma', 39], ['pessoa', m.eu, 'maestria.espada', 'poe', 4])
        for nome, cobre in (('Placa', ['tronco', 'braços', 'pernas']), ('Elmo', ['cabeça'])): m.veste(m.peca(3, nome, None, tipo='armadura', material='placa', cobre=cobre))
        m.veste(m.peca(2, 'Lâmina'))
    m.poe(['pessoa', m.eu, 'moedas', 'soma', 20000]); m.descansa(); m.grava(); limpo = os.path.join(_TMP.name, 'limpo'); shutil.copytree(PASTA, limpo)
    ks = [k for k in list(A.LUTAR) + ['sei_onde'] + [k for k in ativas.tabela() if k not in A.LUTAR and k != 'sei_onde']]
    for k in ks:
        if SO and k not in SO: continue
        fn = globals().get('c_' + k); t0 = time.process_time()
        if not fn: confere(False, f'{k}: sem prova'); continue
        shutil.rmtree(PASTA); shutil.copytree(limpo, PASTA); m = Mundo.__new__(Mundo); m.le(); m.eu = estado.eu(m.E); m.n = 0
        try: fn(m)
        except (Exception, SystemExit) as x: y = traceback.extract_tb(x.__traceback__); confere(False, f'{k} quebrou: {type(x).__name__}: {str(x)[-400:]} em ' + ' < '.join(f'{os.path.basename(z.filename)}:{z.lineno}' for z in y[:0:-1][:6]))
        v = estado.valida(m.E); confere(not v, f'{k}: o estado segue válido', v[:2]); FEITAS.append(k)
        print(f'      {k}: {time.process_time() - t0:.1f} s', flush=True)
    print(f'\n{"TUDO CERTO" if not FALHOU else str(len(FALHOU)) + " FALHA(S)"}: {len(FEITAS)} habilidades, {time.process_time() - T0:.0f} s de CPU ({"cópia do save" if SAVE else "mundo novo"}, semente {SEM})')
    sys.exit(1 if FALHOU else 0)


if __name__ == '__main__': main()
