"""tira do motor (de dentro do motor10, com MOTOR10_MUNDO no save) tudo o que a página da criação mostra, num JSON só"""
import sys, json, re
sys.path.insert(0, '.')
import estado, cria, povos, veio, tabelas as T, tabelas_povos as TP, tabelas_talento as TT, tabelas_build as TB, tabelas_veio as TV, classe as CL, habilidade as HB, gera as R
E = estado.carrega(); num = cria._numeros(E); LET = cria.LETRAS
D = dict(num=num, meta=dict(ano=E['mundo']['meta'].get('ano0'), quando=estado.quando(E)), povos=[], bercos=[], inclinacoes=[], veios=[])
for i, p in enumerate(cria.POVOS):
    o = [x.strip() for x in povos.oferta(p)]; mais = next(x for x in o if x.startswith('+'))[1:].strip(); menos = next(x for x in o if x.startswith('−'))[1:].strip(); at = next(x for x in o if x.startswith('Atributos'))
    a, _, resto = at.partition('. '); D['povos'].append(dict(l=LET[i], n=p, frase=o[0].split(': ', 1)[-1], mais=mais, menos=menos, atr=a[len('Atributos: '):], resto=resto))
for i, b in enumerate(cria.bercos(E)):
    _, _, _, _, _, _, pecas, _, carga, _, _ = cria.R.BERCOS[b['molde']]; fam, _, oque = b['diz'].partition(' — ')
    leva = ', '.join((q or t) + ' ' + T.CATS[c] for t, q, c, _, _ in pecas) + (', ' + ', '.join(f'{v} de {estado.nome_bem(k)}' for k, v in carga.items()) if carga else '')
    bd = []
    for j, x in enumerate(TB.BUILDS[b['molde']]):
        f = CL.ficha_de(E, x['classe']); un, faz = cria._unica(x['classe'])
        bd.append(dict(l='abc'[j], magia=bool((cria._da_build(b['molde'], x)[5] or {}).get('tradicao')), n=x['nome'], arma=x['arma'], quem=x['quem'], oficio=not x.get('luta', True), muda=cria._muda(E, b, x), tec=[dict(n=cria._sem_artigo(HB.nome(k)), f=TB.faz(k, g, oferta=True)) for k, g in TB.ordens(x)],
                       classe=cria._sem_artigo(f['nome']), da=' e '.join(HB.Nome(h).split(' ', 1)[-1] for h in f['H']), un=un, uf=faz, contra=x['contra'], fraq=cria._fraqueza(f)))
    D['bercos'].append(dict(l=LET[i], fam=fam, oque=oque, leva=leva, prata=cria._prata_hoje(E, b), luta=TB.na_luta(b['molde']), builds=bd))
for i, c in enumerate(TT.CAMINHOS): D['inclinacoes'].append(dict(l=LET[i], n=c, o=TT.O_QUE[c]))
_, ops = veio.pergunta()
for o in ops: l, _, t = o.partition('='); D['veios'].append(dict(l=l, t=t))
json.dump(D, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(len(json.dumps(D, ensure_ascii=False).encode()), 'bytes', num)
