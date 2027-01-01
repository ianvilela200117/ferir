#!/usr/bin/env python3
"""provas_troca.py — A ETAPA DA VARIEDADE, PROVA DE CONJUNTO: DOIS MUNDOS NO MESMO PROCESSO (ganchos.py, regra 6).      (variedade)

A mesma história (luta, caça, viagem, forja, fala, virada de 10 dias), com semente fixa, num mundo gerado: VELHO → NOVO → VELHO → NOVO no mesmo processo, com todas as frentes de verdade.
  TR1 a história anda: cada trecho faz alguma coisa (senão a prova passa sem provar)
  TR2 o velho da 1ª vez é o do processo que nunca viu o novo, trecho por trecho (o mundo, o que a mesa leu, os dados)
  TR3 o velho DEPOIS do novo é o mesmo
  TR4 o novo é igual a si mesmo (da 1ª à 2ª vez)
  TR5 o novo de um processo que nunca abriu mundo velho é o mesmo novo
  TR6 as tabelas do motor voltam ao que eram quando o mundo velho volta

Nada é gravado no save: pasta temporária. Uso: python3 provas_troca.py
"""
import ast, contextlib, copy, hashlib, io, json, os, random, re, runpy, secrets, shutil, subprocess, sys, tempfile, time, traceback

AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); os.chdir(AQUI); sys.dont_write_bytecode = True
if __name__ == '__main__' and os.environ.get('PYTHONHASHSEED') != '0': os.execve(sys.executable, [sys.executable, *sys.argv], dict(os.environ, PYTHONHASHSEED='0'))      # a ordem dos conjuntos não pode ser a diferença entre dois processos
_TMP = None
if __name__ == '__main__': _TMP = tempfile.mkdtemp(prefix='provas_troca_'); os.environ['MOTOR10_MUNDO'] = _TMP

import estado, ato, gera, cria, peso, luta, viagem, caca, oficio, fala, regiao, itens, etapa_variedade
import tabelas as T, tabelas_habilidades as H, tabelas_mundo as M

SEM = 7


def frentes():
    """as frentes de verdade: provas_cena_fala.TODAS, mais a área 10 (ramos) sozinha quando o arquivo existir, no lugar dela (depois das passivas)"""
    # a lista é lida do texto de provas_cena_fala.py, sem importar: o import dele registra o banco (G.registra_banco), e o "mundo velho que nunca viu o novo" já o teria visto
    t = open(os.path.join(AQUI, 'provas_cena_fala.py'), encoding='utf-8').read()
    f = [m for m in ast.literal_eval(re.search(r'^TODAS = (\(.*\))$', t, re.M).group(1)) if os.path.exists(os.path.join(AQUI, m + '.py'))]
    if 'ramos' not in f and os.path.exists(os.path.join(AQUI, 'ramos.py')): f.insert(f.index('passivas') + 1 if 'passivas' in f else len(f), 'ramos')
    return tuple(f)


def q(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        try: return fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e)


def comando(arq, *a):
    """o comando de verdade (python3 arq ...), neste processo: a saída inteira"""
    era = sys.argv, sys.stdout, sys.stderr; b = io.StringIO(); sys.argv = [arq, *a]; sys.stdout = sys.stderr = b
    try: runpy.run_path(os.path.join(AQUI, arq), run_name='__main__')
    except SystemExit as e:
        if e.code not in (None, 0): return 'SAIU ' + str(e.code)
    finally: sys.argv, sys.stdout, sys.stderr = era
    return b.getvalue()


def res(x): return hashlib.sha1(re.sub(r'0x[0-9a-f]+', '', json.dumps(x, sort_keys=True, ensure_ascii=False, default=repr)).replace(_TMP, '@').encode()).hexdigest()[:12]


_R = random.Random(SEM)
secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)
_BASE = {}


def base(novo):
    if not _BASE:
        _R.seed(SEM); random.seed(SEM); E = gera.mundo(1); E = E[0] if isinstance(E, tuple) else E
        q(cria.nasce, E, 'humano', next(i for i, b in enumerate(cria.bercos(E)) if b['molde'] == 'guarda'), 'fio', 'Prova'); q(peso.entrada, E); _BASE[False] = E
    if novo and True not in _BASE:
        E = copy.deepcopy(_BASE[False]); _R.seed(SEM); random.seed(SEM); q(etapa_variedade.entra, E, frentes=frentes()); _BASE[True] = E
    return copy.deepcopy(_BASE[novo])


def _vilas(E): return [l for l in sorted(E['lugares']) if E['lugares'][l].get('pop') and regiao.estradas(E, l)]


def _inteiro(E, pid):
    p = E['gente'][pid]; p['corpo'] = dict(fome=0, sono=0, cansaco=0); p['pv'] = estado.pv_max(p); p['feridas'] = []


def historia(novo):
    """a história inteira; devolve [(trecho, o mundo, o que a mesa leu, os dados)], e o que cada trecho fez"""
    shutil.rmtree(_TMP, ignore_errors=True); os.makedirs(_TMP)
    E = base(novo); estado.da_etapa_registra(E)
    _R.seed(SEM); random.seed(SEM); luta.semente(SEM)
    pid = estado.eu(E); X = []; out = []; fez = {}
    p = E['gente'][pid]; p['nivel'] = 60; p['atributos'].update({k: 90 for k in p['atributos']}); p['maestria'].update(espada=6); p['moedas'] = 400
    estado.aplica(E, 'gera', [['item', 'nasce', dict(itens.item('arma', 2, familia='espada', efeitos=[]), dono=pid)]], texto='(segredo do Mestre) prova'); estado.aplica(E, 'gera', [['item', f"i{E['itens']['seq']:04d}", 'uso', 'poe', 'arma']], texto='(segredo do Mestre) prova') if not estado.pecas(E, pid)['arma'] else None; _inteiro(E, pid)
    def g(fn, *a, **k):
        r = q(fn, *a, **k); X.append([fn.__name__, r]); return r
    def fecha(nome, n):
        d = json.loads(json.dumps(E, default=str)); d.pop('versao', None); d.pop('_casos_dia', None)      # a memória de casos.virada (id() do mundo na memória; não vai ao save)
        out.append((nome, res(d), res(X), res([repr(luta.D.r.getstate()), repr(_R.getstate())]))); fez[nome] = n; X.clear()
    def ok(r): return not (isinstance(r, str) and r.startswith('SAIU'))

    # 1. a luta, aberta como o mundo a abre
    estado.grava(E); cen = os.path.join(_TMP, 'cena.json')
    json.dump(dict(A=[dict(id=pid, controla=True)], B=[dict(nome='o ladrão', nivel=2, veste=dict(arma=['adaga', 'Comum']))], inicio='perto', luz=True), open(cen, 'w'))
    r = g(ato.luta_nova, E, cen, 'l0.json'); n = 0
    while ok(r) and n < 60 and E['turno']['lutas'] and not E['turno']['lutas'][-1]['fim']:
        r = g(ato.luta_roda, E, E['turno']['lutas'][-1]['arq'], []); n += 1
    fecha('luta', n)
    # 2. a caça
    _inteiro(E, pid); n = 0
    ermos = [(v, x) for v in _vilas(E) for x in sorted(E['lugares'][v].get('vizinhos') or []) if isinstance((E['lugares'].get(x) or {}).get('bichos'), dict) and any(c >= 1 for c in E['lugares'][x]['bichos'].values())]
    if ermos:
        v, erm = ermos[0]; E['gente'][pid]['lugar'] = v
        g(caca.sair, E, pid, erm)
        for _ in range(12):
            s = caca.saida(E['gente'][pid])
            if not s or E['gente'][pid]['estado'] != 'vivo': break
            n += 1
            r = g(caca.atacar if s['fase'] == 'encontro' else caca.luta_roda if s['fase'] == 'luta' else caca.volta, E, pid)
            if not ok(r): break
    fecha('caça', n)
    # 3. a viagem
    _inteiro(E, pid); n = 0; de = next((v for v in _vilas(E) if regiao.estradas(E, v)), None); E['gente'][pid]['lugar'] = de
    for e, _ in regiao.estradas(E, de): E['lugares'][e].update(perigo=3, bando=30)
    if ok(g(viagem.ir, E, pid, regiao.estradas(E, de)[0][1])):
        for passo in range(30):
            p = E['gente'][pid]; v = (p.get('marca') or {}).get('viagem')
            if p['estado'] != 'vivo' or not isinstance(v, dict): break
            n += 1
            g(viagem.fugir, E, pid) if v['fase'] == 'encontro' else g(viagem.luta, E, pid, []) if v['fase'] == 'luta' else g(viagem.segue, E, pid)
    fecha('viagem', n)
    # 4. a forja
    n = 0; p = E['gente'][pid]
    if p['estado'] == 'vivo' and not (p.get('marca') or {}).get('viagem'):
        _inteiro(E, pid); p['lugar'] = lid = next(k for k, l in sorted(E['lugares'].items()) if l.get('tipo') == 'capital')
        p['maestria'].update(forja=6, couro=6); p['moedas'] = 9000; E['lugares'][lid]['estoque']['prata'] = 60000
        for m in M.MATERIAS:
            for c in range(3): p['carga'][f'{m}:{c}'] = 200
        for c in (0, 1):
            r = g(oficio.forjar, E, pid, oficio.molde('arma', c, familia='espada'), blocos=1); n += ok(r)
            for _ in range(20):
                _inteiro(E, pid)
                if isinstance(r, dict) and r.get('obra') in E['itens']['obras']: g(oficio.continua, E, pid, r['obra'])
    fecha('forja', n)
    # 5. a fala
    n = 0; p = E['gente'][pid]
    if p['estado'] == 'vivo':
        _inteiro(E, pid)
        for o in sorted(k for k, x in E['gente'].items() if k != pid and x.get('estado') == 'vivo' and x.get('lugar') == p['lugar'])[:12]:
            estado.grava(E); r = g(comando, 'fala.py', 'conta', o, 'pequeno'); r2 = g(comando, 'fala.py', 'pede', o, 'pequeno', 'um favor'); E = estado.carrega(); n += ok(r2)
            if n >= 2: break
    fecha('fala', n)
    # 6. a virada de 10 dias
    for d in range(10): estado.aplica(E, 'tempo', [['relogio', M.BLOCOS_DIA]], texto='um dia'); g(ato._mundo_vira, E)
    e = estado.valida(E); X.append(['valida', e[:3]]); fecha('10 dias', 10)
    return out, fez, e


def tabelas():
    """o retrato das tabelas do motor em memória: as chaves de cada tabela e registro dos módulos `tabelas*`, e os nomes de habilidade e feitiço"""
    import habilidade
    out = {'habilidade.NOMES': sorted(habilidade.NOMES), 'T.FEITICOS': sorted(T.FEITICOS), 'H.HABILIDADES': sorted(H.HABILIDADES), 'H.APELIDOS': sorted(H.APELIDOS)}
    for nm, m in list(sys.modules.items()):
        if not nm.startswith('tabelas'): continue
        for k, v in list(vars(m).items()):
            if k.isupper() and not k.startswith('_') and isinstance(v, (dict, list, set, tuple)): out[f'{nm}.{k}'] = sorted(repr(x) for x in v)
    return out


def um(novo):
    try: return historia(novo)
    except Exception: return [('ERRO', traceback.format_exc()[-1500:], '', '')], {}, []


def difere(a, b):
    for x, y in zip(a, b):
        if x != y: return f"1º trecho diferente: {x[0]}: " + ', '.join(n for n, i in (('o mundo', 1), ('o texto', 2), ('os dados', 3)) if x[i] != y[i]) + (f' · {x[1]}' if x[0] == 'ERRO' else '')
    return '' if len(a) == len(b) else f'número de trechos: {len(a)} e {len(b)}'


def main():
    t0 = time.time()
    if sys.argv[1:2] and sys.argv[1] in ('so-velho', 'so-novo'):
        h, fez, e = um(sys.argv[1] == 'so-novo'); print('@@' + json.dumps(h)); return 0
    falhas = []
    def diz(nome, ok, mais=''):
        print(('ok     ' if ok else 'FALHA  ') + nome + (f'   {mais}' if mais else ''), flush=True); ok or falhas.append(nome)
    def fora(arg):
        r = subprocess.run([sys.executable, os.path.abspath(__file__), arg], capture_output=True, text=True, env=dict(os.environ))
        l = [x for x in r.stdout.splitlines() if x.startswith('@@')]
        return [tuple(x) for x in json.loads(l[0][2:])] if l else [('ERRO', (r.stderr or r.stdout)[-800:], '', '')]
    print('frentes:', ', '.join(frentes()))
    v1, f1, e1 = um(False); tab1 = tabelas()
    n1, fn1, en1 = um(True)
    v2, f2, e2 = um(False); tab2 = tabelas()
    n2, fn2, en2 = um(True)
    for nome, h, fez, e in (('velho', v1, f1, e1), ('novo', n1, fn1, en1)):
        vazio = [k for k, v in fez.items() if not v]
        diz(f'TR1 a história do mundo {nome} anda em todo trecho', h[0][0] != 'ERRO' and not vazio and not e, f'{fez}' + (f' · torto: {e[:3]}' if e else '') + (h[0][1] if h[0][0] == 'ERRO' else ''))
    so = fora('so-velho'); diz('TR2 velho 1ª vez = processo que nunca viu o novo', not difere(so, v1), difere(so, v1))
    diz('TR3 velho depois do novo = velho antes', not difere(v1, v2), difere(v1, v2))
    diz('TR3 velho depois do novo = processo que nunca viu o novo', not difere(so, v2), difere(so, v2))
    diz('TR4 novo 2ª vez = novo 1ª vez', not difere(n1, n2), difere(n1, n2))
    son = fora('so-novo'); diz('TR5 novo no mesmo processo (depois do velho) = novo de processo próprio', not difere(son, n1), difere(son, n1))
    # as tabelas: só as que os dois retratos têm (o novo importa módulos que o primeiro velho não tinha)
    d = [k for k in tab1 if k in tab2 and tab1[k] != tab2[k]]
    diz('TR6 as tabelas do motor voltam ao que eram no mundo velho', not d, '; '.join(f'{k}: +{len(set(tab2[k]) - set(tab1[k]))} −{len(set(tab1[k]) - set(tab2[k]))} (ex.: {sorted(set(tab2[k]) ^ set(tab1[k]))[:3]})' for k in d[:6]))
    mudou = [x[0] for x, y in zip(v1, n1) if x[1] != y[1]]
    print(f'       (o novo difere do velho em: {", ".join(mudou) or "NADA"}) ({time.time() - t0:.0f} s)')
    print(f'{len(falhas)} falha(s)')
    return 1 if falhas else 0


if __name__ == '__main__':
    try: rc = main()
    finally: shutil.rmtree(_TMP, ignore_errors=True)
    sys.exit(rc)
