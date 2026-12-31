#!/usr/bin/env python3
"""provas_passivas_ano.py — quanto rendem três combinados juntos (Banco, Bigorna e Meia), numa cópia do save, com a virada inteira e sem repor nada: ninguém ganha prata, o ermo não enche e a ferramenta não se refaz. O save não é tocado.
Uso: python3 provas_passivas_ano.py casa|fora nada|justo|aperto deixa|zela [DIAS] [SEMENTE]      (uma corrida; uns 2 minutos por ano)
     python3 provas_passivas_ano.py julga ARQUIVO...      (as linhas de várias corridas: a média de cada caso contra a de `nada`, e se cabem no que a regra promete)
A conta: a prata dele, mais a matéria a preço de loja do primeiro dia, mais o que lhe devem, mais as peças que o aprendiz lhe deu (a 40% do valor, o que paga uma loja que não a tem). Os 150 da oficina vendida ao inquilino não contam: a linha diz se ela ficou de pé. A corrida `nada` é a mesma vida sem combinado: a diferença entre as duas é o que rendem."""
import contextlib, io, json, os, random, secrets, shutil, sys, tempfile

sys.dont_write_bytecode = True; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); os.chdir(AQUI)
if sys.argv[1:2] == ['julga']:
    X = [json.loads(l) for f in sys.argv[2:] for l in open(f)]; D = {(x['onde'], x['mao'], x['zelo'], x['semente']): x for x in X}; Q = {}; ruim = [x for x in X if not x['prata_igual'] or x['valida'] or x['nao']]
    for (o, m, z, s), x in sorted(D.items()):
        if m != 'nada' and (n := D.get((o, 'nada', False, s))): Q.setdefault((o, m, z), []).append((x['muda'] - n['muda']) * 7 / x['dias'])
    Q = {k: sum(v) / len(v) for k, v in Q.items()}; [print(f"  {k[0]}, {k[1]}, {'zelo em dia' if k[2] else 'sem zelo'}: {v:.1f} de prata por semana") for k, v in Q.items()]; c = lambda m, z: Q['casa', m, z]
    diz = {'em casa, de 3 a 12 por semana': all(3 <= v <= 12 for k, v in Q.items() if k[0] == 'casa'), 'zelar rende mais que deixar quebrar': c('justo', True) >= c('justo', False) and c('aperto', True) >= c('aperto', False), 'contadas as quebras, o aperto rende até 1,5 vez o justo': c('aperto', False) <= 1.5 * c('justo', False) + .05, 'fora, sem cuidar, não dá prejuízo': all(v > 0 for k, v in Q.items() if k[0] == 'fora'), 'a prata do mundo não muda e o mundo vale': not ruim}
    [print(('  passa  ' if v else '  FALHA  ') + k) for k, v in diz.items()]; sys.exit(0 if all(diz.values()) else 1)
_TMP = tempfile.TemporaryDirectory(prefix='provas_passivas_ano_'); PASTA = os.path.join(_TMP.name, 'mundo')
shutil.copytree(os.path.join(AQUI, 'mundo'), PASTA, ignore=shutil.ignore_patterns('saidas', 'eventos.jsonl', '*.md', '*.svg')); os.makedirs(os.path.join(PASTA, 'saidas')); open(os.path.join(PASTA, 'eventos.jsonl'), 'w').close()
os.environ['MOTOR10_MUNDO'] = PASTA
A = sys.argv[1:] + ['casa', 'justo', 'deixa', '364', '1'][len(sys.argv) - 1:]; ONDE, MAO, ZELO, DIAS, SEM = A[0], A[1], A[2] == 'zela', int(A[3]), int(A[4])
_R = random.Random(SEM); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)

import estado, ato, itens, mercado, etapa_variedade, ganchos as G, passivas as P, passivas_renda as PR
json.dump = lambda o, f, **k: f.write(json.dumps(o, ensure_ascii=False))
__import__('porta').mede_caca = lambda *a, **k: (.6, .05, .7)      # o ensaio de caçada do quadro de missões (outra área)
TRIO = tuple(os.environ.get('TRIO', 'banco bigorna_rua meia').split())


def calado(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        try: return fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e.code)


E = calado(estado.carrega)
if not G.vale(E): calado(etapa_variedade.entra, E, frentes=('passivas',))
EU = estado.eu(E); V0 = set(estado.valida(E)); p = E['gente'][EU]; E['relogio']['semente'] = 1000 + SEM
def ap(*ef): estado.aplica(E, 'mestre', list(ef), texto='(segredo do Mestre) da prova')
CASA = p['marca'].get('oficina_propria') or p['lugar']; p['lugar'] = CASA
de = max((k for k, q in E['gente'].items() if q['estado'] == 'vivo' and k != EU), key=lambda k: E['gente'][k]['moedas']); ap(['pessoa', de, 'moedas', 'soma', -400], ['pessoa', EU, 'moedas', 'soma', 400], ['pessoa', EU, 'carga.metal:0', 'soma', 250], ['pessoa', EU, 'carga.madeira:0', 'soma', 12])
forma = next(f for f, b in (('serrote', 'madeira'), ('foice', 'erva'), ('picareta', 'metal')) if any((E['lugares'][e].get('coleta') or {}).get(b + ':0', 0) >= 1 for e in E['lugares'][CASA]['vizinhos']))
fer = []
for _ in range(1 + DIAS // 70):
    it = itens.item('ferramenta', 1, forma=forma, oficio='forja'); it.update(dono=EU, feito_por=EU); ap(['item', 'nasce', it]); fer.append(f"i{E['itens']['seq']:04d}")
__import__('arvore').cabe = lambda p, n: None      # a vaga tem prova própria
PRE = {b: mercado.preco(E, CASA, b) or 0 for b in ('metal:0', 'metal:1', 'madeira:0', 'madeira:1', 'erva:0', 'erva:1', 'comida', 'carvão', 'couro:0')}


TINHA = set(E['itens']['itens'])


def vale():
    p = E['gente'][EU]; R = PR.renda(E, EU); g = [p['marca'].get('oficina_guarda') or {}, p.get('carga') or {}, (R.get('meia') or {}).get('guarda') or {}, (R.get('banco') or {}).get('metal') or {}] + list((R.get('espera') or {}).values())
    vendeu = 150 if 'bigorna_rua' in (R.get('acabou') or {}) and (R.get('venda') or p['marca'].get('oficina_propria') != CASA) else 0      # a oficina vendida não é renda: os 150 trocam uma coisa pela outra
    return p['moedas'] - vendeu + sum(n * PRE.get(b, 0) for x in g for b, n in x.items()) + (R.get('bigorna_rua') or {}).get('deve', 0) + sum((R.get('conta') or {}).values()) + sum(x.get('prata', 0) for x in (R.get('espera') or {}).values()) + (R.get('venda') or {}).get('resta', 0) + sum(.4 * mercado.valor(it) for i, it in E['itens']['itens'].items() if i not in TINHA and it.get('tipo') == 'arma' and (it.get('dono') == EU or i in ((R.get('banco') or {}).get('guardadas') or []) or i in (R.get('pecas') or {})))


v0 = vale(); p0 = mercado.prata_do_mundo(E); nao = []
if MAO != 'nada':
    for K in TRIO:
        t = calado(PR.aceita, E, EU, K, {'mao': MAO}); str(t).startswith('SAIU') and nao.append((K, t))
    r = PR.renda(E, EU); 'banco' in r and calado(PR.c_ensina, E, EU, [r['banco']['com'], 'malho'], {}) and calado(PR.c_deixa, E, EU, ['metal:0'], {'n': '200'})
R = PR.renda(E, EU); inq = (R.get('bigorna_rua') or {}).get('com'); b0 = E['gente'][inq]['moedas'] if inq else 0; cx = E['lugares'][CASA]['estoque'].get('prata', 0); d0 = E['relogio']['dia']
if ONDE == 'fora': E['gente'][EU]['lugar'] = next(x for x in sorted(E['lugares'][CASA]['vizinhos'] + list(E['lugares'])) if x != CASA and E['lugares'][x].get('pop'))
sinais = falta = zelos = 0; visto = {}; teto = 0
while E['relogio']['dia'] < d0 + DIAS:
    p = E['gente'][EU]; p['corpo'].update(fome=0, sono=0, cansaco=0); E['turno']['notas'] = []; d = E['relogio']['dia']
    calado(ato.passa, E, EU, estado.M.BLOCOS_DIA - E['relogio']['bloco'], 'esperar', esforco='nada', dorme='cama', texto='passa', para=False)
    falta += any('não teve com que pagar' in x for x in E['turno']['notas']); R = PR.renda(E, EU); teto = max(teto, (R.get('teto') or [0, 0])[1])
    for K, r in PR.ativos(R).items():
        sinais += max(0, r['passo'] - visto.get(K, 0)); visto[K] = r['passo']
        if K == 'meia' and ONDE == 'casa' and not PR._aguenta(E, r): calado(PR.c_deixa, E, EU, [fer[-1] if len(fer) < 2 else fer.pop()], {})
        if ZELO and r['passo'] == 1 and not str(calado(PR.c_zela, E, EU, [K], {})).startswith('SAIU'): zelos += 1; visto[K] = 0
R = PR.renda(E, EU); sem = DIAS / 7
print(json.dumps(dict(onde=ONDE, mao=MAO, zelo=ZELO, semente=SEM, dias=E['relogio']['dia'] - d0, muda=round((vale() - v0), 1), por_semana=round((vale() - v0) / sem, 2), sinais=sinais, zelos=zelos, acabou=sorted(R.get('acabou') or {}), oficina=E['gente'][EU]['marca'].get('oficina_propria') == CASA, bolsa_inquilino=[b0, E['gente'][inq]['moedas'] if inq else 0], semanas_sem_paga=falta,
                      caixa=[cx, E['lugares'][CASA]['estoque'].get('prata', 0)], teto=teto, prata_igual=mercado.prata_do_mundo(E) == p0, valida=len(set(estado.valida(E)) - V0), nao=nao), ensure_ascii=False))
