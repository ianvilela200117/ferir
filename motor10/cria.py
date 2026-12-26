#!/usr/bin/env python3
"""cria.py — MOTOR 10, ETAPA FINAL: O PERSONAGEM NASCE NO MUNDO, DENTRO DE UMA CASA. O mundo já é velho; o personagem é de uma família que existe nele
(com parentes vivos, um lugar, um ofício) e nasce pelo dado do mundo (uma vez): os atributos do berço mais os do povo, o talento e o dom com a inclinação, a idade.
A VIDA É UMA SÓ: em vida, nomeia-se um herdeiro (um parente, um aprendiz, um jurado); morto o personagem, o jogo segue com ele (`herda`), e quem matou vira o nêmesis.

  python3 cria.py ofertas [berco=LETRA]                      os povos, os berços (as famílias do mundo, e quem cria o filho dos outros) com as três builds de cada um, e os caminhos da
                                                             inclinação; com berco=, só as três builds daquele berço
  python3 cria.py ofertas curto                              a mesma oferta ENXUTA, para o Mestre mostrar no celular: uma linha por povo, uma por berço e uma por build (os nomes; o que cada
                                                             coisa faz está na oferta inteira e no `ofertas berco=LETRA`)
  python3 cria.py perguntas                                  abre as perguntas da criação no caderno do turno (o jogador responde por código: "1a.2c.3e.4a.5b")
  python3 cria.py nasce ["1a.2c.3e.4a[.5b]"] nome=NOME       o personagem nasce pelas respostas: 1 o povo · 2 o berço · 3 a inclinação · 4 a build do berço · 5 a segunda inclinação (só do
                                                             humano, que a diz sempre: um caminho, ou "5r", nenhuma). Cada código se lê pela PERGUNTA daquele número; sem códigos, valem as que o
                                                             `turno.py responde` guardou. NÃO COMPLETA CALADO: sem o povo, o berço, a inclinação ou a build, recusa e diz o que falta
  python3 cria.py nasce povo=POVO berco=LETRA inclinacao=CAMINHO build=a|b|c [inclinacao2=CAMINHO|nenhuma] nome=NOME       o mesmo, por extenso (o que se diz por extenso vale por cima do caderno)
  python3 cria.py reabre                                     no mundo em curso em que o personagem morreu: ele deixa a cadeira, as perguntas da criação que estavam abertas saem e as de hoje se
                                                             abrem (com a build), na frente das outras; mostra a oferta ENXUTA; nada mais muda, e nada rola
(a etapa do Dia 310) No save que tem região e ainda não recebeu a etapa, `perguntas`, `reabre` e `nasce` recusam: `python3 etapa310.py entrada` primeiro (os berços e a gente mudam com ela).
  python3 cria.py herdeiro PID                               nomeia o herdeiro (um parente, aprendiz ou jurado, vivo)
  python3 cria.py herda                                      morto o personagem: o jogo passa ao herdeiro (a casa, as peças que o matador não levou, a memória pela metade)
"""
import json, os, re, sys
import tabelas as T
import tabelas_mundo as M
import tabelas_regiao as R
import tabelas_povos as TP
import tabelas_talento as TT
import tabelas_build as TB
import estado

LETRAS = 'abcdefghijklmnopqrstuvwxyz'
POVOS = list(TP.POVOS)


def tem(E): return bool((E.get('mundo') or {}).get('meta'))


def _papel_diz(p):
    """o papel como se diz de quem o tem: a ferreira, a maga, a senhora (tabelas_regiao.PAPEL_ELA, pelo nome: gente._dela)"""
    import gente
    pap = p.get('papel'); return R.PAPEL_ELA.get(pap, pap) if gente._dela(p) else pap


def bercos(E):
    """os berços tirados do mundo (o acaso do mundo escolhe a família de cada molde): [{molde, chefe, lugar, casa, diz}]. O acaso é o do dia e do bloco: a letra de um berço só vale para a
    pergunta que a mostrou (o `pedido` confere a família contra o texto guardado no caderno antes de nascer)"""
    out = []; r = estado.sorte(E, 'cria|bercos')
    for molde, (papel, tipos, sobre, *_rest) in R.BERCOS.items():
        cands = [k for k, p in E['gente'].items() if p.get('papel') == papel and p['estado'] == 'vivo' and not p.get('rival') and not p.get('jogador')
                 and E['lugares'][p['lugar']].get('tipo') in tipos and (molde != 'nobre' or E['lugares'][p['lugar']].get('tipo') != 'capital')]
        if not cands: cands = [k for k, p in E['gente'].items() if p.get('papel') == papel and p['estado'] == 'vivo' and not p.get('rival') and not p.get('jogador')]
        if not cands: continue
        k = r.choice(sorted(cands)); p = E['gente'][k]; casa = p.get('casa'); nc = (E['mundo'].get('casas') or {}).get(casa, {}).get('nome', '')
        parentes = [E['gente'][x]['nome'] for x, t in (p.get('lacos') or {}).items() if E['gente'].get(x, {}).get('estado') == 'vivo']
        out.append(dict(molde=molde, chefe=k, lugar=p['lugar'], casa=casa, povo=estado.povo(p),
                        diz=f"{R.BERCO_FORA[molde][0] if molde in R.BERCO_FORA else 'da casa ' + estado.de_nome(nc) + ', ' if nc else ''}{p['nome']} ({_papel_diz(p)}) {estado.em(E, p['lugar'])}"
                            + (f"; parentes vivos: {', '.join(parentes)}" if parentes and molde not in R.BERCO_FORA else '') + f" — {sobre}"))
    return out


# ---------- A BUILD DO NASCIMENTO (a etapa do Dia 310, a parte 7; a tabela: tabelas_build.py) ----------
MASC = ('martelo', 'malho', 'machado', 'montante', 'arco', 'comércio', 'arcano', 'encanto', 'pacto', 'verde', 'couro')
def _na(k): return ('no ' if k in MASC else 'na ') + k
CAUDA = {'nobre': ', e a arma da família', 'bruxa': ', e nasce devendo', 'druida': ', e tem o laço com o ermo de casa', 'rua': ', e uma gazua no bolso'}      # o que o berço diz depois da mão, e que nenhuma build muda


def _e(xs): xs = list(xs); return ', '.join(xs[:-1]) + (' e ' if len(xs) > 1 else '') + xs[-1] if xs else ''
def _sem_artigo(s): return s.split(' ', 1)[1] if s.split(' ', 1)[0] in ('o', 'a', 'os', 'as') and ' ' in s else s


def _da_build(molde, b):
    """o berço com a build por cima: (sobre, a mão, as peças, a prata, a carga, a magia). O começo do `sobre` não muda (o fio.berco e o atributos.papel_de reconhecem o berço por ele)"""
    _, _, sobre, _, ma, _, pecas, prata, carga, _, mag = R.BERCOS[molde]; mg = dict(mag) if mag else None
    if b.get('feiticos') is not None: mg = dict(mg or {}, feiticos=list(b['feiticos']))
    if b.get('tradicao'): mg = dict(mg or {}, tradicao=b['tradicao'])
    if b.get('ma') or b.get('feiticos') is not None:        # a mão e os feitiços que o berço dizia já não são os dele
        ks = list((b.get('ma') or ma)); fs = [T.nome_feitico(f) for f in (mg or {}).get('feiticos') or []]
        sobre = f"{sobre.split(';')[0]}; tem a mão de Iniciante {_e(_na(k) for k in ks)}" + (f", sabe {_e(fs)}" if fs else '') + CAUDA.get(molde, '')
    return sobre, dict(b.get('ma') or ma), list(b['pecas'] if b.get('pecas') is not None else pecas), prata if b.get('prata') is None else b['prata'], dict(carga if b.get('carga') is None else b['carga']), mg


# ---------- A PRATA DO BERÇO, E O QUE A BUILD MUDA NO QUE ELE LEVA (a revisão da etapa do Dia 310: a oferta prometia prata que o nascimento não dava) ----------
def prata_do_berco(E, b, bd=None):
    """A PRATA QUE O BERÇO DÁ HOJE, com a build `bd` (None: a primeira): sai primeiro da bolsa de quem cria o personagem (o chefe do berço) e, o que faltar, do caixa do lugar; nada cria
    prata. Devolve (o que ele leva, o que sai da bolsa do chefe, o que sai do caixa, o que o berço daria). A oferta, a pergunta e o nascimento leem TODOS daqui: o número é o mesmo."""
    daria = _da_build(b['molde'], bd)[3] if bd else R.BERCOS[b['molde']][7]
    do_chefe = min(daria, max(0, int(E['gente'][b['chefe']].get('moedas') or 0))); do_lugar = min(daria - do_chefe, max(0, int(E['lugares'][b['lugar']]['estoque'].get('prata', 0))))
    return do_chefe + do_lugar, do_chefe, do_lugar, daria


def _prata_diz(leva, daria): return f"{leva} de prata" + (f" (a casa está apertada: daria {daria})" if leva < daria else '')
def _prata_hoje(E, b, bd=None): leva, _, _, daria = prata_do_berco(E, b, bd); return _prata_diz(leva, daria)      # a prata que este berço dá HOJE, como a oferta e a pergunta a dizem


def _peca_diz(x):
    """a peça do berço numa palavra: a arma pela família, o foco pela forma, a armadura pelo material (a da cabeça é o elmo, de malha, ou o capuz, de couro); a categoria, só acima da Comum"""
    tipo, qual, cat, cobre, _ = x
    n = {'malha': 'elmo', 'couro': 'capuz'}.get(qual, f'{qual} na cabeça') if tipo == 'armadura' and cobre == ['cabeça'] else (qual or tipo)
    return n + (f' {T.CATS[cat]}' if cat else '')


def _muda(E, b, bd, pecas_=True):
    """O QUE A BUILD MUDA NO QUE O BERÇO LEVA, curto, para a linha dela na oferta: as peças (a lista inteira, se não é a do berço; sem `pecas_`, ficam de fora: a linha curta já diz
    entre parênteses tudo o que a build leva), a prata (a que ele VAI levar hoje: a conta do nascimento), a carga e os feitiços (só o que muda). '' se ela leva o que o berço leva"""
    _, _, _, _, _, _, pecas0, prata0, carga0, _, mag0 = R.BERCOS[b['molde']]; _, _, pecas, prata, carga, mag = _da_build(b['molde'], bd); L = []
    if pecas_ and sorted(map(_peca_diz, pecas)) != sorted(map(_peca_diz, pecas0)): L.append('as peças são ' + _e(map(_peca_diz, pecas)))
    if prata != prata0:
        leva, _, _, daria = prata_do_berco(E, b, bd); L.append(f"{leva} de prata (não {prata0})" if leva == daria else f"{leva} de prata (a casa está apertada: daria {daria}, e não {prata0})")
    for k in list(carga0) + [k for k in carga if k not in carga0]:
        a, z = carga0.get(k, 0), carga.get(k, 0)
        if a != z: L.append(f"sem {estado.nome_bem(k)}" if not z else f"{z:g} de {estado.nome_bem(k)}" + (f" (não {a:g})" if a else ''))
    f0 = list((mag0 or {}).get('feiticos') or []); f1 = list((mag or {}).get('feiticos') or [])
    L += [f"perde o feitiço {T.nome_feitico(f)}" for f in f0 if f not in f1] + [f"ganha o feitiço {T.nome_feitico(f)}" for f in f1 if f not in f0]      # "o feitiço": "não sabe escudo" lia-se como não saber usar o escudo
    return '; '.join(L)


def _unica(classe):
    """(o nome, o que faz numa frase) da habilidade única da classe. O ENCAIXE da junção: do unica.py quando ele existe (a interface do DESENHO 10.2: `unica.da_classe`, a única primeiro);
    enquanto não, do texto do contrato (projeto/etapa_310/classes/comuns.json). ('', ''): a classe sem texto nenhum"""
    try: import unica
    except ModuleNotFoundError as x:
        if x.name != 'unica': raise
        global _TEXTOS
        if _TEXTOS is None:
            arq = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'projeto', 'etapa_310', 'classes', 'comuns.json')
            _TEXTOS = json.load(open(arq, encoding='utf-8')) if os.path.exists(arq) else []
        import tabelas_classes as TC; cat = TC.catalogo(1); irmas = [classe] + [k for k, c in cat.items() if c['rar'] == 'Comum' and c['maes'] == cat[classe]['maes']]      # a variante sem texto usa a da Comum de base, como o unica.py
        u = next((x for k in irmas for x in _TEXTOS if x.get('classe') == k and x.get('quando') != 'passiva'), None)
    else: u = (unica.da_classe(classe) or [None])[0]
    if not u: return '', ''
    fs = [x.rstrip('.') for x in str(u.get('faz') or '').split('. ')]; f = re.sub(r' \((?:na|Na) (?:Firmada|Plena)\b[^)]*\)', '', fs[0])      # a primeira frase, sem o parêntese do que só vem na Firmada ou na Plena
                                                            # (o Sangue nos Olhos saía cortado no parêntese, sem dizer o que faz); e a seguinte, se a primeira é curta demais para dizer o que ela faz
    if len(f) < 80 and fs[1:] and not re.search(r'\bna (Firmada|Plena)\b', fs[1], re.I): f += '. ' + fs[1]
    f = TB.no_degrau(f)
    return u['nome'], f + ('; tem também o uso dela na luta' if u.get('luta_extra') and u.get('quando') != 'passiva' and not str(u.get('ordem') or '').startswith('fazer') else '')


_TEXTOS = None


def _fraqueza(f):
    """a fraqueza da classe como a oferta a diz ao JOGADOR: a nota que é do Mestre ("o preço no SÓ O MESTRE": linha que não existe) vira o que ela quer dizer"""
    return (f.get('fraqueza') or '').replace('(o preço no SÓ O MESTRE)', '(quando, e quanto, só o Mestre sabe)')


def build_linhas(E, b, letra='', berco=None):
    """a build em três linhas, para quem lê no celular: quem é e a arma (com `berco`, o berço de hoje: o que ela muda no que ele leva); as duas técnicas (o que fazem); a classe, a única
    e o ponto fraco"""
    import classe, habilidade as HB
    f = classe.ficha_de(E, b['classe']); nome, faz = _unica(b['classe']); hs = [HB.Nome(h).split(' ', 1)[-1] for h in f['H']]; muda = _muda(E, berco, b) if berco else ''
    return [f"{letra + ') ' if letra else ''}{b['nome'].upper()}, de {b['arma']}: {b['quem']}" + ('' if b.get('luta', True) else ' [de ofício: na luta, a mais fraca das três]') + (f" · muda o que o berço leva: {muda}" if muda else ''),
            'Luta: ' + ' · '.join(f"{_sem_artigo(HB.nome(k))}, {TB.faz(k, g, oferta=True)}" for k, g in TB.ordens(b)),      # (a equipe, novas) e o lance do berço
            f"Classe {_sem_artigo(f['nome'])} (dá {' e '.join(hs)})" + (f", e só dela {nome[:1].upper() + nome[1:]}: {faz[:1].lower() + faz[1:]}" if nome else '') + f". Contra: {b['contra']}" + (f"; {_fraqueza(f)}" if f.get('fraqueza') else '')]


def builds(E, molde, recuo='     ', berco=None):
    return [recuo + ('' if i == 0 else '   ') + x for j, b in enumerate(TB.BUILDS[molde]) for i, x in enumerate(build_linhas(E, b, 'abc'[j], berco))]


def _berco_letra(E, x):
    """o índice do berço pela letra, pelo número ou pelo nome do molde ('c', 2, 'guarda')"""
    bs = bercos(E)
    if isinstance(x, int): return x
    x = str(x).strip().lower(); i = next((i for i, b in enumerate(bs) if b['molde'] == x), None)
    if i is None and x.isdigit(): i = int(x)
    if i is None and len(x) == 1 and x in LETRAS: i = LETRAS.index(x)
    return i if i is not None and i < len(bs) else sys.exit(f'não há o berço "{x}": os de hoje vão de a a {LETRAS[len(bs) - 1]} (`cria.py ofertas curto`)')


def _berco_cheio(E, i, b):
    """a linha inteira do berço: a família, o que ele é, o que leva (a prata é a que ele VAI levar hoje: a conta do nascimento, e não a da tabela) e como começa na luta"""
    _, _, _, _, _, _, pecas, _, carga, _, _ = R.BERCOS[b['molde']]
    return (f"  {LETRAS[i]}) {b['diz']} · leva: {', '.join((q or t) + ' ' + T.CATS[c] for t, q, c, _, _ in pecas)}, {_prata_hoje(E, b)}" + (f", {', '.join(f'{v} de {estado.nome_bem(k)}' for k, v in carga.items())}" if carga else '')
            + f" · na luta, começa {TB.na_luta(b['molde'])}")


def ofertas(E):
    import povos
    L = [f'OS POVOS (cada um é o melhor numa coisa (+) e o pior noutra (−). {povos.diz_caminhos()[0].upper() + povos.diz_caminhos()[1:]}. Só o humano tem a segunda inclinação):']
    for i, p in enumerate(POVOS): o = povos.oferta(p); L += [f"  {LETRAS[i]}) {o[0]}"] + ['   ' + x for x in o[1:]]
    L += ['', 'OS BERÇOS (a família onde você nasce: o lugar, o ofício, os parentes, o que você leva) E AS BUILDS (a, b ou c: três jeitos de nascer em cada berço. A arma, duas técnicas de luta (em dez builds, três) e uma '
          'classe com a habilidade que só ela tem, tudo de presente; dita a build, a arma e o que ela muda valem no lugar do que o berço leva):']
    for i, b in enumerate(bercos(E)): L.append(_berco_cheio(E, i, b)); L += builds(E, b['molde'], berco=b)
    L += ['', 'A INCLINAÇÃO (o caminho em que o dado do talento rola duas vezes e vale o melhor):']
    L += [f"  {LETRAS[i]}) {c}: {TT.O_QUE[c]}" for i, c in enumerate(TT.CAMINHOS)]
    return '\n'.join(L)


def perguntas(E):
    """abre as perguntas da criação no caderno do turno (as que já estão abertas não se abrem de novo)"""
    import turno
    t = E['turno']
    if any(q.get('cria') for q in t['perguntas']): return 'as perguntas da criação já estão abertas.'
    bs = bercos(E); ops = []
    ops.append(('Que povo? (cada um é o melhor numa coisa e o pior noutra: `cria.py ofertas` conta tudo)', [f"{LETRAS[i]}={p}" + (f" (+ {TP.POVOS[p]['vantagem'][0].lower()} · − {TP.POVOS[p]['desvantagem'][0].lower()})") for i, p in enumerate(POVOS)], 'povo'))
    ops.append(('Que berço? (a família onde você nasce, e a prata que ela lhe dá hoje: `cria.py ofertas` conta cada uma)', [f"{LETRAS[i]}={_familia(b)} · leva {_prata_hoje(E, b)}" for i, b in enumerate(bs)], 'berco'))
    ops.append(('Que inclinação? (o caminho em que o dado do talento rola duas vezes)', [f"{LETRAS[i]}={c}" for i, c in enumerate(TT.CAMINHOS)], 'inclinacao'))
    ops.append((_txt_build(bs), [f"{'abc'[k]}={('a primeira', 'a segunda', 'a terceira')[k]} build do seu berço" for k in range(3)], 'build'))
    ops.append(('Só se é humano: a segunda inclinação? (outro caminho, e ele vale como caminho forte: o dado do talento rola três vezes; quem não é humano não responde)', [f"{LETRAS[i]}={c}" for i, c in enumerate(TT.CAMINHOS)] + [f"{LETRAS[len(TT.CAMINHOS)]}=nenhuma"], 'inclinacao2'))
    ops.append(__import__('veio').pergunta() + ('veio',))      # (a equipe, veio) a sexta, a única que não é obrigatória: em que veio nasce a única dele
    for txt, opc, campo in ops:
        turno.pergunta(E, txt, opc); t['perguntas'][-1]['cria'] = campo
    return 'as perguntas da criação estão abertas (e o nome, o jogador diz por extenso).'


def _familia(b): return b['diz'].split(' — ')[0]         # a família do berço como a pergunta a mostra ("da casa dos Matos, Eulália (ferreira) em Várzea Brava"): é por ela que o `pedido` confere a letra


def _txt_build(bs):
    """a pergunta da build cabe numa resposta só: ela diz as três de cada berço, pela letra do berço"""
    return 'Que build? (a arma, as duas técnicas e a classe com que você nasce; as três do seu berço: ' + ' · '.join(f"berço {LETRAS[i]}: " + ', '.join(f"{'abc'[k]}) {x['nome']}" for k, x in enumerate(TB.BUILDS[b['molde']])) for i, b in enumerate(bs)) + ')'


def respondeu(E):
    """(o turno.responde chama) dito o berço: a pergunta da build que ainda está aberta passa a dizer as três daquele berço, com o que cada uma faz; a já respondida guarda o nome da build, e não a letra dela"""
    t = E['turno']; feitas = {r.get('cria'): r for r in t.get('respondidas') or []}; r = feitas.get('berco'); bs = bercos(E)
    if not r or len(r['cod']) != 1 or LETRAS.index(r['cod']) >= len(bs): return
    k = LETRAS.index(r['cod']); tres = TB.BUILDS[bs[k]['molde']]; q = next((q for q in t['perguntas'] if q.get('cria') == 'build'), None); f = feitas.get('build')
    if q: q['texto'] = 'Que build? (a arma, as duas técnicas e a classe com que você nasce)'; q['opcoes'] = {'abc'[i]: '. '.join(build_linhas(E, b, berco=bs[k])) for i, b in enumerate(tres)}; q['do_berco'] = k
    if f and f['cod'] in 'abc': b = tres['abc'.index(f['cod'])]; f['texto'] = 'Que build?'; f['opcao'] = f"{b['nome']}, de {b['arma']}"


CAMPOS = ('povo', 'berco', 'inclinacao', 'build', 'inclinacao2')
ORDEM = CAMPOS + ('veio',)      # (a equipe, veio) a sexta é à escolha: quem não a responde nasce com a única de todo mundo


def _campo(c, letra, codigo):
    """a letra da resposta no valor do campo (None: respondeu "nenhuma")"""
    k = LETRAS.index(letra)
    if c == 'povo': return POVOS[k] if k < len(POVOS) else sys.exit(f'o povo "{letra}" não existe (a a {LETRAS[len(POVOS) - 1]})')
    if c == 'berco': return k
    if c == 'build': return letra if letra in 'abc' else sys.exit(f'a build é a, b ou c, as três do berço (veio "{codigo}")')
    if c == 'veio': return __import__('tabelas_veio').LETRA.get(letra) or sys.exit(f'o veio da única é a, b, c ou d (e não "{codigo}")')      # (a equipe, veio)
    if k == len(TT.CAMINHOS) and c == 'inclinacao2': return None
    return TT.CAMINHOS[k] if k < len(TT.CAMINHOS) else sys.exit(f'o caminho "{letra}" não existe')


NOMES = dict(povo='o povo', berco='o berço', inclinacao='a inclinação', build='a build', inclinacao2='a segunda inclinação')      # como se diz cada campo ao Mestre (a recusa não fala em chave de programa)
POR_EXTENSO = dict(povo='`povo=anão`', berco='`berco=c`', inclinacao='`inclinacao=forja`', inclinacao2='`inclinacao2=peso`, ou `inclinacao2=nenhuma`')
NOMES['veio'] = 'o veio da única'; POR_EXTENSO['veio'] = '`veio=fundo`, `veio=largo`, `veio=leve` ou `veio=comum`'      # (a equipe, veio)


def _livre(E, r):
    """a resposta LIVRE do jogador (turno.py livre) no valor do campo: o povo e o caminho pelo nome; o berço pelo molde ou pelo nome de quem cria; "nenhuma" na segunda inclinação.
    (o valor, None) ou (None, a frase da recusa): antes a resposta livre sumia calada, e quem dizia "anão" nascia humano"""
    liso = lambda x: ' ' + ' '.join(re.sub(r'[^\w ]', ' ', str(x).lower()).split()) + ' '
    c = r['cria']; t = liso(r.get('opcao') or ''); tem_ = lambda nome: liso(nome) in t
    if c == 'povo': ms = [x for x in POVOS if tem_(x)]
    elif c == 'berco': ms = [i for i, b in enumerate(bercos(E)) if tem_(b['molde']) or tem_(E['gente'][b['chefe']]['nome'])]
    elif c == 'veio': ms = [v for v in ('fundo', 'largo', 'leve') if tem_(v)] or (['comum'] if tem_('todo mundo') or tem_('comum') else [])      # (a equipe, veio)
    else:
        ms = [x for x in TT.CAMINHOS if tem_(x)]
        if c == 'inclinacao2' and not ms and (tem_('nenhuma') or tem_('nenhum')): return None, None
    if len(ms) == 1: return ms[0], None
    return None, f'a resposta livre da pergunta {r.get("n")} ("{r.get("opcao")}") não diz {NOMES[c]} de um jeito que eu leia: diga por extenso no `cria.py nasce` ({POR_EXTENSO[c]}). Nada nasceu.'


def _lido(E, codigos=''):
    """o que foi DITO da criação: ({campo: valor}, {campo: de onde veio: 'caderno' ou 'código'}, {campo: a recusa da resposta livre que não se leu}). O valor None é a segunda inclinação
    respondida "nenhuma" (dita, e não esquecida: o humano que não a diz não nasce). Cada código se lê pela PERGUNTA que tem aquele número (o campo `cria` dela, aberta ou já respondida
    neste turno), e não pela posição: a pergunta aberta antes de haver a build (a 4 era a segunda inclinação) continua valendo o que dizia. O que o jogador já respondeu pelo
    `turno.py responde` conta sem se repetir; o código dito aqui vale por cima. Sem pergunta nenhuma aberta, a ordem é a de hoje (1 povo · 2 berço · 3 inclinação · 4 build · 5 segunda)"""
    t = E['turno']; resp = [r for r in t.get('respondidas') or [] if r.get('cria')]; out = {}; fonte = {}; ruins = {}
    de = {q['n']: q['cria'] for q in t['perguntas'] + resp if q.get('cria') and isinstance(q.get('n'), int)}
    for r in resp:
        c = r['cria']
        if len(r['cod']) == 1: out[c] = _campo(c, r['cod'], f"{r['n']}{r['cod']}"); fonte[c] = 'caderno'
        elif c == 'build': out[c] = r['opcao']; fonte[c] = 'caderno'      # (turno.py livre) a build pelo nome
        else:
            v, nao = _livre(E, r)
            if nao: ruins[c] = nao
            else: out[c] = v; fonte[c] = 'caderno'
    for n, l in re.findall(r'(\d+)\s*([a-zA-Z])', codigos or ''):
        n = int(n); l = l.lower(); c = de.get(n) if de else (ORDEM[n - 1] if 1 <= n <= len(ORDEM) else None)
        if c is None: sys.exit(f'o código "{n}{l}" não é de nenhuma pergunta da criação (' + (', '.join(f'{k}: {NOMES[v]}' for k, v in sorted(de.items())) if de else '1 povo · 2 berço · 3 inclinação · 4 build · 5 segunda inclinação · 6 o veio da única') + ')')
        if c == 'build' and l == LETRAS[len(TT.CAMINHOS)] and not de: continue      # o "4r" de antes (nenhuma segunda inclinação), dito sem as perguntas abertas
        out[c] = _campo(c, l, f'{n}{l}'); fonte[c] = 'código'; ruins.pop(c, None)
    return out, fonte, ruins


def _le_codigos(E, codigos=''):
    """'1a.2c.3e.4a.5b' → {povo, berco, inclinacao, build, inclinacao2}: só o que tem valor (a segunda inclinação "nenhuma" fica de fora). O que foi dito, de onde, e a recusa: `_lido`"""
    return {k: v for k, v in _lido(E, codigos)[0].items() if v is not None}


def _lista_velha(E, bs, i=None):
    """A LETRA DO BERÇO (a revisão da etapa do Dia 310): a pergunta do berço que o jogador leu tem de ser a de HOJE (os berços saem do acaso do dia, e a entrada da etapa os muda). A pergunta
    ABERTA confere-se INTEIRA: as mesmas letras, cada uma com a mesma família (a de antes da etapa ia só até a letra f: pedir a h nascia calado no berço h de hoje, que o jogador nunca leu).
    A já RESPONDIDA confere-se pela letra que ele deu: é a testemunha de que a lista não mudou. `i`: o berço pedido agora (a recusa fala dele primeiro). Devolve a frase da recusa, ou ''
    (sem pergunta do berço no caderno não há o que conferir)"""
    t = E['turno']; q = next((q for q in t['perguntas'] if q.get('cria') == 'berco'), None); so = lambda v: str(v).split(' · leva ')[0]
    mudou = 'o mundo mudou desde que as perguntas abriram (outro dia, ou a entrada da etapa no meio).'
    if q:
        ops = q['opcoes']
        if i is not None:
            viu = ops.get(LETRAS[i])
            if viu is None: return f'o berço {LETRAS[i]} de hoje é "{_familia(bs[i])}", e a pergunta aberta não mostrava essa letra (ela vai de a a {list(ops)[-1]}): {mudou}'
            if not viu.startswith(_familia(bs[i])): return f'o berço {LETRAS[i]} de hoje é "{_familia(bs[i])}", e a pergunta mostrava "{so(viu)}": {mudou}'
        if len(ops) != len(bs): return f'a pergunta do berço aberta mostra {len(ops)} berços (de a a {list(ops)[-1]}), e hoje há {len(bs)} (de a a {LETRAS[len(bs) - 1]}): {mudou}'
        k = next((k for k, b in enumerate(bs) if not str(ops.get(LETRAS[k]) or '').startswith(_familia(b))), None)      # outra letra mudou: a oferta que ele leu não é a de hoje
        return f'os berços de hoje já não são os que a pergunta aberta mostra (o {LETRAS[k]} de hoje é "{_familia(bs[k])}", e ela mostra "{so(ops.get(LETRAS[k]))}"): {mudou}' if k is not None else ''
    r = next((r for r in t.get('respondidas') or [] if r.get('cria') == 'berco'), None)
    if r and len(r.get('cod') or '') == 1:
        k = LETRAS.index(r['cod'])
        if k >= len(bs): return f'o berço respondido ({r["cod"]}: {so(r["opcao"])}) não tem letra hoje (os de hoje vão de a a {LETRAS[len(bs) - 1]}): {mudou}'
        if not str(r.get('opcao') or '').startswith(_familia(bs[k])): return f'o berço respondido ({r["cod"]}: {so(r["opcao"])}) já não é o da letra {r["cod"]} de hoje ("{_familia(bs[k])}"): {mudou}'
    return ''


def nome_serve(E, nome):
    """(o jogador de ofício) O NOME É DE UM SÓ ENTRE OS VIVOS. A gente do mundo já nasce sem repetir nome; o jogador podia pôr o de um vizinho (a Dora alquimista, na vila da outra Dora),
    e a primeira conta de luta entre os dois ("nome repetido") parava o mundo: nenhum dia passava mais. A recusa vem antes de tudo e diz a saída"""
    if ':' in nome or nome.lower() == 'grupo': sys.exit(f'"{nome}" não serve de nome: a ordem da luta usa os dois-pontos e a palavra "grupo". Diga outro. Nada nasceu.')
    q = next((p for p in E['gente'].values() if p['estado'] != 'morto' and p['nome'].lower() == nome.lower()), None)
    if q: sys.exit(f"já vive alguém chamado {q['nome']}, em {E['lugares'][q['lugar']]['nome']}: na luta e na mesa, cada um tem um nome só dele. Diga outro nome, ou junte um segundo (\"{nome} {estado.de_nome(E['lugares'][q['lugar']]['nome'])}\"). Nada nasceu.")


def _pode_nascer(E):
    """as duas recusas que vêm ANTES de ler o que se pediu: o mundo sem região, e o personagem que já vive (com ele vivo, o `pedido` mandava responder de novo, ou reabrir as perguntas)"""
    if not tem(E): sys.exit('este mundo não tem região: o personagem do mundo novo nasce no mundo do gera.py')
    if any(p.get('jogador') and p['estado'] == 'vivo' for p in E['gente'].values()): sys.exit('o personagem já existe (e está vivo)')


def pedido(E, codigos='', op=None):
    """O QUE O JOGADOR PEDIU PARA NASCER, CONFERIDO (a revisão da etapa do Dia 310: o nascimento não completa calado). Junta o que o caderno guardou (`turno.py responde`, `livre`), os
    códigos ditos aqui e o que veio por extenso (`povo=`, `berco=`, `inclinacao=`, `build=`, `inclinacao2=`: vale por cima de tudo), e RECUSA, dizendo o quê:
      · se falta o povo, o berço, a inclinação ou a build (antes: sem povo nascia humano; sem build, a primeira);
      · se o humano não disse a segunda inclinação (a 5: um caminho, ou "5r", nenhuma), ou repetiu nela o caminho da primeira (a recusa diz a saída);
      · se a letra do berço já não aponta para a família que a pergunta mostrava (o mundo mudou: outro dia, ou a entrada da etapa no meio): manda reabrir as perguntas;
      · se a build respondida era de outro berço (a letra da build é a das três do berço escolhido).
    Quem não é humano e respondeu a 5: a resposta fica de lado, e o aviso o diz. O que valeu por cima do caderno entra nele: a MESA e o RETOMAR dizem o que nasceu, e não a resposta
    desfeita. Devolve (dict(povo, berco, inclinacao, inclinacao2, build), os avisos)"""
    _pode_nascer(E); op = op or {}
    if (op.get('nome') or '').strip(): nome_serve(E, ' '.join(op['nome'].split()))      # (o jogador de ofício) aqui, na porta do jogador: as provas põem o nome que querem nos mundos delas
    d, fonte, ruins = _lido(E, codigos); avisos = []; t = E['turno']
    for c in ('povo', 'inclinacao', 'build'):
        if op.get(c): d[c] = op[c].strip(); fonte[c] = 'extenso'; ruins.pop(c, None)
    if op.get('berco'): d['berco'] = _berco_letra(E, op['berco']); fonte['berco'] = 'extenso'; ruins.pop('berco', None)
    if 'inclinacao2' in op:                                 # `inclinacao2=` (vazio) e `inclinacao2=nenhuma` LIMPAM a que o caderno guardou: o que se diz por extenso vale de verdade
        v = op['inclinacao2'].strip(); d['inclinacao2'] = None if v.lower() in ('', 'nenhuma', 'nenhum', 'r', '-') else v; fonte['inclinacao2'] = 'extenso'; ruins.pop('inclinacao2', None)
    if op.get('veio'): d['veio'] = __import__('veio').le(op['veio']) or sys.exit(f'o veio da única é {POR_EXTENSO["veio"]} (e não "{op["veio"]}"). Nada nasceu.'); fonte['veio'] = 'extenso'; ruins.pop('veio', None)      # (a equipe, veio)
    if ruins: sys.exit(' '.join(ruins.values()))
    num = {q['cria']: q['n'] for q in t['perguntas'] + [r for r in t.get('respondidas') or []] if q.get('cria') and isinstance(q.get('n'), int)}
    falta = [c for c in ('povo', 'berco', 'inclinacao', 'build') if d.get(c) is None]
    if falta:
        ja = [f"{q['n']}{q['ja']}" for q in t['perguntas'] if q.get('cria') and len(q.get('ja') or '') == 1]      # o que ele respondeu num turno já fechado voltou a ser pergunta aberta (volta_ao_caderno): a recusa diz como repetir
        sys.exit('falta dizer ' + _e(NOMES[c] + (f' (a pergunta {num[c]})' if c in num else '') for c in falta) + ': o nascimento não completa sozinho. Responda (`turno.py responde`), ou diga no próprio '
                 '`cria.py nasce` (os códigos, ou por extenso: `povo=` `berco=` `inclinacao=` `build=`).' + (f' O jogador já respondeu num turno anterior: `turno.py responde "{".".join(ja)}"` repete o que ele disse.' if ja else '') + ' Nada nasceu.')
    n5 = num.get('inclinacao2', 5)
    if d['povo'] == 'humano':
        if 'inclinacao2' not in d:
            sys.exit(f'o humano diz também a segunda inclinação: responda a {n5} (um caminho que não seja {d["inclinacao"]}), ou "{n5}{LETRAS[len(TT.CAMINHOS)]}": nenhuma (vale no próprio nasce: '
                     f'`cria.py nasce "{n5}{LETRAS[len(TT.CAMINHOS)]}" nome=NOME`). Nada nasceu.')
        if d['inclinacao2'] is not None and d['inclinacao2'] == d['inclinacao']:
            sys.exit(f'a segunda inclinação tem de ser OUTRO caminho (a primeira já é {d["inclinacao"]}). A saída: diga a {n5} de novo no próprio nasce, com outra letra (`cria.py nasce "{n5}{next(l for l, c in zip(LETRAS, TT.CAMINHOS) if c != d["inclinacao"])}" nome=NOME`), '
                     f'ou "{n5}{LETRAS[len(TT.CAMINHOS)]}": nenhuma. Nada nasceu.')
    elif d.get('inclinacao2') is not None:
        avisos.append(f"a segunda inclinação respondida ({d['inclinacao2']}) ficou de lado: só o humano a tem, e ele nasce {d['povo']}."); d['inclinacao2'] = None
    d.setdefault('inclinacao2', None)
    bs = bercos(E); i = d['berco']
    if not isinstance(i, int) or not 0 <= i < len(bs):
        sys.exit(f'não há o berço {LETRAS[i] if isinstance(i, int) and 0 <= i < len(LETRAS) else i}: os de hoje vão de a a {LETRAS[len(bs) - 1]} (`cria.py ofertas curto`). Nada nasceu.')
    nao = _lista_velha(E, bs, i)                            # A LETRA DO BERÇO: a família de hoje tem de ser a que a pergunta mostrou
    if nao: sys.exit(nao + ' `python3 cria.py reabre` abre as de hoje, e o jogador escolhe de novo. Nada nasceu.')
    r = next((r for r in t.get('respondidas') or [] if r.get('cria') == 'build'), None)      # A LETRA DA BUILD é a das três do berço ESCOLHIDO: a resposta guardada com o nome da build de outro berço não vale
    if r and fonte.get('build') == 'caderno' and len(r.get('cod') or '') == 1:
        dita = str(r.get('opcao') or '').split(', de ')[0]; tres = TB.BUILDS[bs[i]['molde']]; b = TB.acha(bs[i]['molde'], d['build']); todas = {x['nome'] for tb in TB.BUILDS.values() for x in tb}
        if dita in todas and (b is None or b['nome'] != dita):
            dele = ', '.join(f"{'abc'[k]}) {x['nome']}" for k, x in enumerate(tres))
            sys.exit(f'a build respondida foi {dita}, que não é do berço {LETRAS[i]} (as dele: {dele}): diga a build de novo no próprio nasce (`cria.py nasce "{num.get("build", 4)}a" nome=NOME`). Nada nasceu.')
    if d.setdefault('veio', None) and TB.acha(bs[i]['molde'], d['build']): m_, nao = __import__('veio').ao_nascer(TB.acha(bs[i]['molde'], d['build'])['classe'], d['veio']); d['veio'] = m_['v']; avisos += [nao] if nao else []      # (a equipe, veio) o que não serve à única desta build não se finge: o aviso diz
    cad = _lido(E)[0]; acha = lambda x: (TB.acha(bs[i]['molde'], x) or {}).get('nome', x); valeu = dict(d, berco=_familia(bs[i]), build=acha(d['build']), inclinacao2=d['inclinacao2'] or 'nenhuma', veio=__import__('tabelas_veio').NOME[d['veio'] or 'comum'])
    for r in t.get('respondidas') or []:                    # O CADERNO DIZ O QUE VALEU: quem trocou no nascimento a 5 que a recusa barrou (forja e forja → peso) seguia com "segunda inclinação → forja" na MESA e no RETOMAR
        c = r.get('cria')
        if c and (cad.get(c) != d[c] if c != 'build' else cad.get('berco', i) != i or acha(cad.get(c)) != valeu[c]): r.update(cod='ao nascer', opcao=f"{valeu[c]} (antes: {r['opcao']})")
    return d, avisos


def nasce(E, povo, berco, inclinacao, nome, inclinacao2=None, build=None, veio=None):
    """O PERSONAGEM NASCE (o dado do mundo, uma vez): no lugar da família, nível 5, os atributos do berço + o povo + o dado, o talento e o dom com a inclinação,
    as peças, a prata e a carga do berço, a mão de Iniciante (com o treino que a explica), os laços com os parentes (e a memória deles).
    (a etapa do Dia 310) A BUILD (a, b ou c do berço, ou o nome dela): a arma, as duas técnicas e a classe Comum com que ele nasce (tabelas_build.py). Quem chama a função sem a build
    recebe a primeira (as provas); o COMANDO não completa calado: passa pelo `pedido`, que recusa o que falta.
    (a revisão da etapa) A PRATA do berço sai da bolsa de quem o cria e, o que faltar, do caixa do lugar (`prata_do_berco`: a mesma conta da oferta); nada cria prata."""
    import povos, talento, vila_teste, itens, gente
    _pode_nascer(E)
    if povo not in TP.POVOS: sys.exit(f'povo desconhecido: "{povo}" (os que há: {", ".join(POVOS)})')
    if inclinacao not in TT.CAMINHOS: sys.exit(('falta dizer a inclinação' if inclinacao is None else f'não há a inclinação "{inclinacao}"') + f' (os caminhos: {", ".join(TT.CAMINHOS)})')
    if inclinacao2 is not None and (povo != 'humano' or inclinacao2 not in TT.CAMINHOS or inclinacao2 == inclinacao): sys.exit('a segunda inclinação é só do humano, e é outro caminho')
    if not nome or not nome.strip(): sys.exit('o personagem tem nome: `nome=NOME`')
    nome = ' '.join(nome.split())                           # o nome entra aparado (o espaço a mais ia parar no nome das peças: "Martelo de   Borin ")
    bs = bercos(E)
    if not isinstance(berco, int) or not 0 <= berco < len(bs): sys.exit(f'não há esse berço: os de hoje vão de a a {LETRAS[len(bs) - 1]} (`cria.py ofertas curto`)')
    b = bs[berco]; fora = b['molde'] in R.BERCO_FORA; papel, _, _, at0, _, grau, _, _, _, laco, _ = R.BERCOS[b['molde']]
    bd = TB.acha(b['molde'], build) or sys.exit(f'não há a build "{build}" neste berço (a, b ou c: {", ".join(x["nome"] for x in TB.BUILDS[b["molde"]])})')
    sobre, ma, pecas, prata, carga, mag = _da_build(b['molde'], bd)
    _deixa_cadeira(E, [k for k, p in E['gente'].items() if p.get('jogador')])
    pid = 'eu' if 'eu' not in E['gente'] else next(f'eu_{k}' for k in range(2, 1000) if f'eu_{k}' not in E['gente'])      # (turno 53) o morto sem herdeiro guarda o id dele (a memória, as peças, a crônica): o estranho nasce com o primeiro livre
    r = estado.sorte(E, 'cria|nasce'); at = dict(at0)
    for _ in range(2):                                      # o dado do mundo: dois pares de atributos trocam 5 pontos (a soma não muda)
        a, c = r.sample(T.ATRIBUTOS[:6], 2); at[a] += 5; at[c] -= 5      # (a etapa dos atributos) só entre os seis de antes: os novos nascem à parte (atributos.nasce)
    lugar = b['lugar']; chefe = b['chefe']; ch = E['gente'][chefe]
    reg = dict(nome=nome.strip(), nivel=R.NIVEL_PERSONAGEM, atributos=at, lugar=lugar, grau_oficio=grau, maestria=dict(ma), treino=vila_teste.treino_da_mao(ma),
               marca=dict({'prep_receita': 0} if b['molde'] == 'forja' else {}, nascenca=dict(build=bd['chave'], nos=TB.nos(bd), tec=TB.tecs(bd))), carga=dict(carga), moedas=0, jogador=True,
               sobre=sobre + (' (de criação: o sangue é de outro povo)' if povo != b['povo'] and not fora else ''), casa=b['casa'] if not fora else None,
               pais=[chefe] if laco == 'pai' else [])
    reg = povos.nasce(E, pid, reg, povo)
    if mag: reg['feiticos'] = list(mag['feiticos'])
    reg['marca']['veio_unica'], sem_veio = __import__('veio').ao_nascer(bd['classe'], veio)      # (a equipe, veio) em que veio nasce a única dele (sem resposta: o de todo mundo, e a escolha fica para a Firmada)
    reg['marca']['licao'] = __import__('leva_magia').licao_de(mag)      # (a segunda leva) a última lição de casa: o truque (e, na tradição, o feitiço) que ele escolhe
    if mag and mag.get('tradicao'):                         # (a etapa do Dia 310) o berço de uma tradição: ela, e o laço ou a dívida que ela pede (do ermo de quem o criou, se é do verde)
        import mare
        reg['tradicao'] = mag['tradicao']; reg.update(mare.compromisso(E, pid, mag['tradicao'], lugar, luta=bool(bd.get('tradicao')), ermo=(ch.get('laco') or {}).get('ermo'), novo=True))      # (a build que abre a fé vive da luta: o voto dela não é o da pobreza)
    reg = talento.nasce(E, pid, reg, inclinacao, inclinacao2, berco=papel)      # (a etapa dos atributos) os seis novos pelo dado do mundo, com o berço puxando
    import dons
    reg = dons.nasce(E, pid, reg)                          # (a parte 2, fase 3) o dom raro pela semente (o personagem, dois dados: vale o melhor), escondido até agir
    if reg.get('casa') is None: reg.pop('casa')
    lacos = {chefe: laco}
    for k, t in (ch.get('lacos') or {}).items():               # a família do chefe é a sua: os filhos dele são seus irmãos; o cônjuge, também da casa
        if E['gente'].get(k, {}).get('estado') == 'vivo' and t in ('filho', 'cônjuge', 'irmão') and laco == 'pai': lacos[k] = 'irmão' if t == 'filho' else 'parente'
    reg['lacos'] = lacos
    leva, do_chefe, do_lugar, daria = prata_do_berco(E, b, bd)      # a prata do berço: primeiro da bolsa de quem o cria, o resto do caixa do lugar (a conta que a oferta mostrou); nada novo cria prata
    ef = ([['pessoa', 'nasce', pid, reg]] + ([['pessoa', chefe, 'moedas', 'soma', -do_chefe]] if do_chefe else []) + ([['estoque', lugar, 'prata', 'soma', -do_lugar]] if do_lugar else [])
          + [['pessoa', pid, 'moedas', 'soma', leva]])
    volta = {'pai': 'filho', 'mestre': 'aprendiz', 'irmão': 'irmão', 'parente': 'parente'}
    for k, t in lacos.items():
        ef.append(['pessoa', k, f'lacos.{pid}', 'poe', volta.get(t, 'parente')])
    s0 = E['itens']['seq']; miudo = TP.POVOS[povo]['corpo'] == 'miúdo'
    for i, (tipo, qual, cat, cobre, uso) in enumerate(pecas):
        nm = f"{_peca_diz((tipo, qual, 0, cobre, uso)).capitalize()} de {nome}" if tipo != 'escudo' else f"Escudo de {nome}"      # o elmo e o capuz pelo nome deles (saíam "Malha de X" e "Couro de X", iguais à armadura do corpo)
        kw = dict(familia=qual) if tipo == 'arma' else dict(forma=qual) if tipo == 'foco' else dict(material=qual, cobre=cobre, **({'talhe': 'miúdo'} if miudo else {})) if tipo == 'armadura' else {}
        it = itens.item(tipo, cat, nm, dono=pid, historia=[f"Dia {E['relogio']['dia']}: da casa {estado.de_nome(E['mundo']['casas'].get(b['casa'], {}).get('nome', 'da família'))}" if b['casa'] and (not fora or b['molde'] == 'templo') else f"Dia {E['relogio']['dia']}: {R.BERCO_FORA.get(b['molde'], R.BERCO_FORA['templo'])[2]}"], **kw)
        ef.append(['item', 'nasce', it])
        if uso: ef.append(['item', f"i{s0 + i + 1:04d}", 'uso', 'poe', uso])
    estado.aplica(E, 'gera', ef, onde=lugar, quem=[pid], texto=f"{nome} nasce para o jogo: {sobre} (do povo dos {TP.PLURAL[povo]})")
    estado.aplica(E, 'gera', _nasce_sabendo(E, pid, bd), onde=lugar, quem=[pid], texto=f"{nome} nasce {bd['nome']}: {' e '.join(_sem_artigo(_hb().nome(k)) for k in TB.tecs(bd))}, e a classe {_sem_artigo(_cl().ficha_de(E, bd['classe'])['nome'])}")
    mem = []
    for k, t in lacos.items(): mem += gente.lembra(E, k, pid, 'é do meu sangue' if t in ('pai', 'irmão', 'parente') else R.BERCO_FORA.get(b['molde'], R.BERCO_FORA['templo'])[1], 4 if t in ('pai', 'mestre') else 2)
    if mem: estado.aplica(E, 'gera', mem, onde=lugar, quem=[pid], texto=f"a família de {nome}")
    import peso
    peso.nasce_fio(E, pid)                                 # (a etapa do peso) no mundo que já passou pela entrada, o personagem nasce com o fio (segredo do Mestre)
    fecha_perguntas(E); __import__('leva_magia').pergunta(E, pid)
    __import__('porta').nasce(E, pid)                      # (a equipe, porta) o primeiro dia: o pedido do fio, o quadro de perto, a conta de quando a porta bate
    P = estado.valida(E)
    if P: sys.exit('O PERSONAGEM NASCEU TORTO:\n  ' + '\n  '.join(P))
    p = E['gente'][pid]; import magia_mundo
    de_onde = (f", {do_chefe} da bolsa de {ch['nome']} e {do_lugar} do caixa {estado.de(E, lugar)}" if do_chefe and do_lugar else f", da bolsa de {ch['nome']}" if do_chefe else f", do caixa {estado.de(E, lugar)}" if do_lugar else '')
    return (f"{nome} nasceu {estado.em(E, lugar)}: {p['idade']} anos, do povo dos {TP.PLURAL[povo]}, {sobre}.\n"
            f"A build:\n" + '\n'.join('  ' + x for x in build_linhas(E, bd)) + "\n"
            + ''.join(x + '\n' for x in __import__('veio').nasceu_diz(E, pid) + ([sem_veio] if sem_veio else [])) +      # (a equipe, veio) o veio da única, com os números dele
            f"Atributos: {', '.join(f'{k} {v}' for k, v in p['atributos'].items())} · PV {p['pv']} · {p['moedas']} de prata{de_onde}" + (f' (a casa está apertada: daria {daria})' if leva < daria else '') + '.\n'
            + ''.join(x + '\n' for x in magia_mundo.compromisso_diz(E, pid))      # o voto, o laço ou a dívida que ele traz do berço: qual é, e o que o quebra (ele SABE o dele)
            + ''.join(x + '\n' for x in __import__('leva_magia').voce(E, pid))
            + f"Família: {_familia_diz(E, lacos)}.\n"
            f"Inclinação: {inclinacao}" + (f" e {inclinacao2}" if inclinacao2 else '') + ". O talento e o dom foram rolados (ninguém sabe ainda o que tem: aparece fazendo).")


def _hb(): import habilidade; return habilidade
def _cl(): import classe; return classe


def _origem(k):
    """de onde vem a técnica de nascença que não é nó: de quem o criou (de um mestre: até o Mestre), ou, se ela não se ensina, da lição ou do livro"""
    import tabelas_habilidades as H
    L = H.letras_origem(k); return next(o for o in ('mestre', 'licao', 'livro', 'estalo') if o in L)


def _nasce_sabendo(E, pid, bd):
    """os efeitos (de um evento "gera") que dão à pessoa que acaba de nascer as duas técnicas e a classe da build. O nó entra na árvore (marca.nascenca: sem gastar ponto); a outra técnica vem
    de quem o criou; as duas no Aprendiz. A classe, Recebida, com a habilidade que ela dá (essa não ocupa vaga). A única é da classe: o unica.py a conhece por ela"""
    import tabelas_classes as TC
    cl = _cl(); ef = []
    for x in bd['tec']:
        k = TB._hab(x)
        if isinstance(x, tuple): ef.append(['pessoa', pid, 'arvore', 'poe', x[1]])
        ef.append(['pessoa', pid, 'habilidade', 'aprende', dict(chave=k, origem='arvore' if isinstance(x, tuple) else _origem(k), grau=TB.GRAU)])
    if bd.get('lance'): ef.append(['pessoa', pid, 'habilidade', 'aprende', dict(chave=bd['lance'], origem=_origem(bd['lance']), grau=TB.LANCE_GRAU)])      # (a equipe, novas) o lance do berço, na terceira vaga
    k = bd['classe']; f = cl.ficha_de(E, k)
    if not cl.numero(E['gente'][pid], f): sys.exit(f"a build {bd['nome']} não tem a mão que {f['nome']} pede")      # erro da tabela, não do jogador (a prova BN1)
    ef.append(['pessoa', pid, 'classe', 'toma', dict(chave=k, via='gera', voto=None, linha=[], nome=f['nome'], **cl._extra(k, f))])
    return ef + cl._h_entra(E, pid, k, f, TC.entra(k))


def fecha_perguntas(E):
    """as perguntas da criação saem do caderno: ele nasceu, ou elas vão abrir de novo. A respondida fica só para se ler (`cria` vira `nasceu`): já deu no que tinha de dar. Quem nascia e
    morria no MESMO turno deixava as respostas dele ao próximo: o RETOMAR as dava como do jogador ("já respondeu") e abria a criação outra vez, até com um herdeiro vivo"""
    t = E['turno']; t['perguntas'] = [q for q in t['perguntas'] if not q.get('cria')]
    for r in t.get('respondidas') or []:
        if r.get('cria'): r['nasceu'] = r.pop('cria')


def reabre(E, mesmo=False):
    """REABRIR A CRIAÇÃO num mundo em curso cujo personagem morreu: o morto deixa a cadeira do jogador (a MESA passa a ser a da criação), as perguntas da criação que estavam abertas (as de antes da
    build) saem, e as de hoje se abrem NA FRENTE das outras, de 1 a 5: é com esses números que o jogador responde ("1a.2b.3c.4a"). O mundo não anda, nada rola"""
    if not tem(E): sys.exit('este mundo não tem região: a criação é do mundo do gera.py')
    v = next((p for p in E['gente'].values() if p.get('jogador') and p['estado'] == 'vivo'), None)
    if v: sys.exit(f"{v['nome']} está vivo: a criação só reabre depois da morte")
    mortos = [k for k, p in E['gente'].items() if p.get('jogador')]
    h = next((E['gente'][E['gente'][k]['herdeiro']] for k in mortos if E['gente'].get(E['gente'][k].get('herdeiro') or '', {}).get('estado') == 'vivo'), None)
    if h and not mesmo: sys.exit(f"há um herdeiro vivo, {h['nome']}: `cria.py herda` passa o jogo a ele. Para deixar o herdeiro e nascer um estranho, `cria.py reabre mesmo`")
    _deixa_cadeira(E, mortos)
    fecha_perguntas(E); t = E['turno']; t['respondidas'] = [r for r in t.get('respondidas') or [] if not r.get('nasceu')]
    outras = t['perguntas']; t['perguntas'] = []; velhas = t['respondidas']; t['respondidas'] = []      # as da criação primeiro, de 1 em diante; as que já estavam abertas seguem depois, com o número novo
    try: perguntas(E)
    finally:
        t['respondidas'] = velhas; n = len(t['perguntas']); usados = {r['n'] for r in velhas if isinstance(r.get('n'), int)}
        for q in outras:
            n = next(k for k in range(n + 1, n + 1000) if k not in usados); q['n'] = n; t['perguntas'].append(q)
    P = estado.valida(E)
    if P: sys.exit('A CRIAÇÃO NÃO REABRIU, o estado ficou torto:\n  ' + '\n  '.join(P))
    return (f"a criação está aberta: as perguntas {', '.join(str(q['n']) for q in t['perguntas'] if q.get('cria'))} (o jogador responde \"1a.2b.3c.4a\", e diz o nome; o humano, também a 5: um caminho, ou \"5r\", nenhuma; a 6, o veio da única, é à escolha)."
            + (f" As outras passaram a {', '.join(str(q['n']) for q in outras)}: a que o jogador já decidiu fecha-se com a resposta dele (`turno.py responde`), ou volta a ser a 1 depois do nascimento." if outras else ''))


def _deixa_cadeira(E, mortos):
    """o que morreu sem herdeiro sai da cadeira do jogador (a vida segue com um estranho)"""
    if mortos: estado.aplica(E, 'heranca', [['pessoa', k, 'jogador', 'poe', None] for k in mortos] + [['pessoa', k, 'herdeiro', 'poe', None] for k in mortos if E['gente'][k].get('herdeiro')],      # (turno 53) o herdeiro morto também sai
                             texto='o personagem morto sai da cadeira do jogador'); __import__('encomendas').orfas(E); __import__('caixa').do_morto(E)      # (a bancada inteira) o pedido que esperava a resposta dele sai da caixa


def _familia_diz(E, lacos):
    import gente
    return ', '.join(f"{E['gente'][k]['nome']} ({gente.laco_diz(t)})" for k, t in lacos.items())


def herdeiro(E, pid):
    eu = estado.eu(E) or sys.exit('não há personagem'); p = E['gente'][eu]
    if p['estado'] != 'vivo': sys.exit('o herdeiro se nomeia em vida')
    q = E['gente'].get(pid) or sys.exit(f'não há a pessoa "{pid}"')
    t = (p.get('lacos') or {}).get(pid)
    if t not in M.HERDA_LACOS: sys.exit(f"{q['nome']} não é parente, aprendiz nem jurado de {p['nome']} (os laços: {', '.join(f'{E['gente'][k]['nome']} ({v})' for k, v in (p.get('lacos') or {}).items() if k in E['gente'])})")
    estado.aplica(E, 'herdeiro', [['pessoa', eu, 'herdeiro', 'poe', pid]], onde=p['lugar'], quem=[eu, pid], texto=f"{p['nome']} nomeia {q['nome']} herdeiro")
    return f"{q['nome']} é o herdeiro de {p['nome']}."


def _matador(E, eu):
    """quem matou o personagem: o lado vencedor da última luta em que ele morreu (a pessoa com ficha, ou o bicho, ou o bando da estrada), ou None"""
    for l in reversed(E['turno'].get('lutas') or []):
        try: S = json.load(open(estado.arq_abre(l['arq']), encoding='utf-8'))
        except (OSError, ValueError): continue
        me = next((f for f in S['L'] if f.get('id') == eu), None)
        if not me or me['estado'] != 'morto': continue
        vivos = [f for f in S['L'] if f['lado'] != me['lado'] and f['estado'] == 'pe']
        if not vivos: return None
        f = max(vivos, key=lambda x: x.get('nivel', 0))
        return f.get('id') or f.get('bicho') or f.get('povo') or f['nome']
    return None


def herda(E):
    """o personagem morreu: o herdeiro assume (a casa; as peças do morto que o matador não levou; a memória dos outros pela metade); quem matou vira o nêmesis"""
    import gente, frentes
    eu = next((k for k, p in E['gente'].items() if p.get('jogador')), None) or sys.exit('não há personagem')
    p = E['gente'][eu]
    if p['estado'] == 'vivo': sys.exit(f"{p['nome']} está vivo: não há o que herdar")
    h = p.get('herdeiro')
    if not h or E['gente'].get(h, {}).get('estado') != 'vivo': sys.exit(f"{p['nome']} morreu sem herdeiro vivo: o jogo recomeça com um estranho no mesmo mundo (`cria.py reabre` abre as perguntas da criação)")
    m = p.get('morte') or {}; onde = m.get('onde'); mat = _matador(E, eu); ef = []; L = []
    vestia = set(m.get('vestia') or [])
    if mat and vestia:                                       # o matador fica com o que o morto vestia
        for iid in vestia:
            it = E['itens']['itens'].get(iid)
            if not it or it.get('dono'): continue
            if mat in E['gente'] and E['gente'][mat]['estado'] == 'vivo': ef.append(['item', iid, 'dono', 'poe', mat])
            elif it.get('solto'): ef.append(['item', iid, 'solto', 'poe', None])        # o bicho, o bando: a peça fica guardada onde ele mora
    levou = vestia if mat else set()                         # sem matador (a fome, a maldição, a queda), nada foi levado
    fica = [i for i, it in E['itens']['itens'].items() if it.get('corpo') == eu and it.get('solto') and not it.get('dono') and i not in levou]
    ef += [['item', i, 'dono', 'poe', h] for i in fica]
    for k, q in E['gente'].items():                          # a memória que os outros têm do morto passa ao herdeiro, pela metade
        if k in (eu, h) or q.get('estado') != 'vivo': continue
        v, _ = gente.opiniao(E, k, eu)
        if abs(v) >= 2: ef += gente.lembra(E, k, h, f"é do sangue de {p['nome']}", v // 2)
    if p.get('casa') and E['gente'][h].get('casa') != p['casa']: ef.append(['pessoa', h, 'casa', 'poe', p['casa']])
    ef += __import__('ganchos').junta('heranca', E, eu, h)      # (variedade)
    ef += [['pessoa', eu, 'herdeiro', 'poe', None], ['pessoa', eu, 'jogador', 'poe', None], ['pessoa', h, 'jogador', 'poe', True]]
    estado.aplica(E, 'heranca', ef, onde=E['gente'][h]['lugar'], quem=[h], texto=f"{E['gente'][h]['nome']} herda de {p['nome']}: a casa, {len(fica)} peças, e os amigos e os inimigos dele")
    __import__('encomendas').orfas(E); __import__('caixa').do_morto(E)                       # (a bancada inteira) o pedido que esperava a resposta do morto sai da caixa; a obra entregue segue o caminho dela
    if mat: frentes.nemesis(E, h, mat if mat in E['gente'] else f"esp:{mat}@{onde}", onde or E['gente'][h]['lugar']); L.append(f"Quem matou {p['nome']} vira o nêmesis da casa.")
    return f"O jogo segue com {E['gente'][h]['nome']} ({estado.em(E, E['gente'][h]['lugar'])})." + (' ' + ' '.join(L) if L else '')


# ---------- a MESA antes do personagem: a criação ----------
def _numeros(E):
    """o número com que cada pergunta da criação está no caderno ({campo: n ou None}); sem pergunta nenhuma, a ordem de hoje (1 povo · 2 berço · 3 inclinação · 4 build · 5 segunda)"""
    t = E['turno']; num = {q['cria']: q['n'] for q in list(t.get('respondidas') or []) + t['perguntas'] if q.get('cria') and isinstance(q.get('n'), int)}
    return {c: num.get(c) if num else k + 1 for k, c in enumerate(ORDEM)}


def _n(*ns): ns = [str(x) for x in ns if x]; return f" ({'; '.join(ns)})" if ns else ''


def _povos_cheios():
    import povos
    L = [f'OS POVOS (cada um é o melhor numa coisa (+) e o pior noutra (−). {povos.diz_caminhos()[0].upper() + povos.diz_caminhos()[1:]}. Só o humano tem a segunda inclinação):']
    for i, p in enumerate(POVOS): o = povos.oferta(p); L += [f"  {LETRAS[i]}) {o[0]}"] + ['   ' + x for x in o[1:]]
    return L


def _escolhido(E, bs):
    """o índice do berço que o jogador já respondeu neste turno, se a letra ainda aponta para a família que a pergunta mostrava; None se não respondeu (ou se o mundo mudou)"""
    r = next((r for r in E['turno'].get('respondidas') or [] if r.get('cria') == 'berco' and len(r.get('cod') or '') == 1), None)
    k = LETRAS.index(r['cod']) if r else None
    return k if k is not None and k < len(bs) and str(r.get('opcao') or '').startswith(_familia(bs[k])) else None


def _bercos_curtos(E, num, escolhido=None):
    """os berços e as builds, enxutos: o berço numa linha (a família, a prata que ela dá HOJE, como começa na luta) e a build numa linha (entre parênteses, as peças que ela leva, TODAS,
    e a magia de quem segue uma tradição; as duas técnicas, a classe e a única dela, só os nomes; e o que ela MUDA na prata, na carga e nos feitiços do berço). Com `escolhido` (o berço já
    respondido): as três builds DELE por inteiro, e as dos outros ficam para o `cria.py ofertas curto`.
    (a revisão da etapa) Entre parênteses ia só a arma ("espada"), e quem escolhia o Duelista de Taverna não lia que ficava sem o couro do berço: agora a lista é a do nascimento"""
    import classe, habilidade as HB
    ditas = set(); tec = lambda k: _sem_artigo(HB.nome(k)) + ('' if k in ditas else ditas.add(k) or f' ({TB.curta(k)})')      # (a equipe, novas) o que a técnica faz, dito uma vez: a MESA da criação cabe inteira no celular
    L = [f"OS BERÇOS{_n(num['berco'])} E AS BUILDS DE CADA UM{_n(num['build'], None if escolhido is not None else 'entre parênteses, tudo o que ela leva e, na primeira vez, o que a técnica faz; no fim, a classe e a única dela')}" + ('' if escolhido is None else f"; o berço {LETRAS[escolhido]} foi o respondido: as três builds dele por inteiro (as dos outros: `cria.py ofertas curto`)") + ':']
    for i, b in enumerate(bercos(E)):
        L.append(f"  {LETRAS[i]}) {_familia(b)} · leva {_prata_hoje(E, b)} · na luta: {TB.na_luta(b['molde']).split(':')[0]}")
        if escolhido == i: L += builds(E, b['molde'], berco=b)
        if escolhido is not None: continue
        for j, bd in enumerate(TB.BUILDS[b['molde']]):
            f = classe.ficha_de(E, bd['classe']); un = _unica(bd['classe'])[0]; muda = re.sub(r' \(não \d+\)', '', _muda(E, b, bd, pecas_=False)); da = _da_build(b['molde'], bd)      # (a equipe, novas) o que o berço dava está na linha dele, em cima
            leva = _e(map(_peca_diz, da[2])) + (', e magia' if (da[5] or {}).get('tradicao') else '')
            L.append(f"    {'abc'[j]}) {bd['nome']} ({leva}): {' + '.join(tec(k) for k, _ in TB.ordens(bd))}; {_sem_artigo(f['nome'])}" + (f", com {un}" if un else '') + ('' if bd.get('luta', True) else ' [de ofício]')
                     + (f" · muda: {muda}" if muda else ''))
    return L


def _inclinacao_curta(num):
    n2 = num['inclinacao2']
    return [f"A INCLINAÇÃO{_n(num['inclinacao'], f'o humano escolhe também a segunda, {n2}' if n2 else None)}: " + ' · '.join(f"{LETRAS[i]}) {c}" for i, c in enumerate(TT.CAMINHOS))]


def ofertas_curta(E):
    """a oferta enxuta, para o celular: cada povo numa linha (o que tem de melhor e de pior), cada berço numa linha (onde, com quem, a prata de hoje, como começa na luta) e cada build
    numa linha (o que ela leva, as duas técnicas, a classe e a única dela, só os nomes, e o que ela muda na prata, na carga e nos feitiços do berço). O que cada coisa FAZ está na oferta
    inteira (`ofertas`) e no `ofertas berco=LETRA`"""
    import povos
    num = _numeros(E); L = [f"OS POVOS{_n(num['povo'])}:"]
    for i, p in enumerate(POVOS):
        o = povos.oferta(p); mais = next((x.strip()[2:].split(':')[0] for x in o if x.strip().startswith('+')), ''); menos = next((x.strip()[2:].split(':')[0] for x in o if x.strip().startswith('−')), '')
        L.append(f"  {LETRAS[i]}) {p}: + {mais.lower()} · − {menos.lower()}")
    return '\n'.join(L + [''] + _bercos_curtos(E, num) + [''] + _inclinacao_curta(num))


def mesa_criacao(E):
    """A MESA DA CRIAÇÃO, ENXUTA (a revisão da etapa do Dia 310: eram 34 KB, que o Mestre lê inteiros a cada `abre`): os povos por inteiro; os berços e as builds no formato curto (uma
    linha por berço e por build; dito o berço, as três builds DELE por inteiro); a inclinação numa linha. A oferta inteira não mora mais aqui: `cria.py ofertas` e `ofertas berco=LETRA`"""
    W = E['mundo']; meta = W.get('meta') or {}; Ls = E['lugares']; num = _numeros(E)
    pov = [k for k, l in Ls.items() if l.get('tipo') in M.POVOADOS]
    L = [f"# MESA · a criação · {estado.quando(E)} · ano {meta.get('ano0')} {estado.de_nome((W.get('reinos') or {}).get('r_hoje', {}).get('nome', 'do reino'))}", '',
         f"**O mundo:** {meta.get('nome')}: {len(pov)} lugares de povo ({f'{sum(int(Ls[k].get(chr(112) + chr(111) + chr(112)) or 0) for k in pov):,}'.replace(',', '.')} pessoas em número), {len([g for g in E['gente'].values() if not g.get('rival')])} com nome, "
         + f"{len([g for g in E['gente'].values() if g.get('rival')])} aventureiros rivais, {len([1 for l in Ls.values() if l.get('tipo') == 'masmorra'])} masmorras, {meta.get('anos')} anos de história.",
         'O personagem ainda não nasceu: o jogador escolhe o povo, o berço, a inclinação e a build, e diz o nome; o dado do mundo faz o resto, uma vez. '
         'A oferta inteira (o que cada técnica e cada classe faz): `cria.py ofertas`, ou `cria.py ofertas berco=LETRA`.', '']
    return L + _povos_cheios() + [''] + _bercos_curtos(E, num, _escolhido(E, bercos(E))) + [''] + _inclinacao_curta(num)


_ONDE = dict(povo='as letras de OS POVOS', berco='as letras de OS BERÇOS', inclinacao='as letras de A INCLINAÇÃO', build='a, b ou c: as três builds do berço escolhido',
             inclinacao2=f'as letras de A INCLINAÇÃO, ou {LETRAS[len(TT.CAMINHOS)]}: nenhuma')


def pergunta_curta(q):
    """a pergunta da criação numa linha, para a MESA da criação e a saída do `reabre`: as opções são as letras da oferta que está logo acima (o RETOMAR.md guarda a lista inteira, opção por opção)"""
    return f"{q['n']}. {q['texto'].split('?')[0]}? → {_ONDE[q['cria']]}, acima"


def para_nascer(E):
    """a linha "Para nascer" da MESA da criação, com os números que as perguntas têm hoje no caderno"""
    num = _numeros(E); cod = '.'.join(f"{num[c]}{l}" for c, l in (('povo', 'a'), ('berco', 'c'), ('inclinacao', 'e'), ('build', 'b')) if num[c]); n5 = num['inclinacao2'] or 5
    return (f'**Para nascer:** `turno.py responde "{cod}"` e `cria.py nasce nome=NOME`, ou de uma vez `cria.py nasce "{cod}" nome=NOME`. Nada se completa sozinho: o que faltar (o povo, o berço, '
            f'a inclinação, a build), o nascimento recusa e diz; o humano diz também a {n5} (um caminho, ou "{n5}{LETRAS[len(TT.CAMINHOS)]}": nenhuma).'
            + (f' A {num["veio"]} (o veio da única) é à escolha: sem ela, a única nasce como a de todo mundo.' if num.get('veio') else ''))      # (a equipe, veio)


def perguntas_linhas(E):
    """as perguntas abertas para a página da criação: as da criação, curtas; as outras, inteiras"""
    import turno
    t = E['turno']; return [pergunta_curta(q) if q.get('cria') in _ONDE else x for q, x in zip(turno.numera(t), turno.lista_perguntas(t))]


# ---------- os códigos num turno, o nome no outro (a revisão da etapa do Dia 310) ----------
def volta_ao_caderno(E):
    """(o turno.fecha chama, enquanto não há personagem vivo) O `fecha` zera as respondidas, e as respostas da criação sumiam com elas: o jogador dizia "1a.2c.3e.4b", o turno fechava à
    espera do nome, e no turno seguinte o nascimento não achava resposta nenhuma (e as perguntas que sobravam trocavam de número). Aqui as perguntas da criação VOLTAM todas à lista das
    abertas, NA FRENTE, com os números de sempre (1 a 5) e o texto de hoje; a que estava respondida guarda a letra (`ja`) e o que ela dizia (`ja_diz`). O SÓ O MESTRE do RETOMAR e da
    MESA dizem o que o jogador já respondeu (`ja_respondeu`); no turno do nome, o Mestre repete o `responde` com os mesmos códigos e nasce. O berço guarda a letra da FAMÍLIA respondida
    na oferta de hoje (se o mundo andou e ela saiu da oferta, fica sem letra: o jogador escolhe de novo). True se havia resposta a guardar"""
    t = E['turno']; resp = {r['cria']: r for r in t.get('respondidas') or [] if r.get('cria')}; antes = {q['cria']: q for q in t['perguntas'] if q.get('cria')}
    if not resp and not any(q.get('ja_diz') for q in antes.values()): return False
    outras = [q for q in t['perguntas'] if not q.get('cria')]; velhas = [r for r in t.get('respondidas') or [] if not r.get('cria')]
    t['perguntas'] = []; t['respondidas'] = []
    try: perguntas(E)                                       # as cinco de hoje, de 1 em diante
    finally:
        for q in t['perguntas']:
            r = resp.get(q['cria']); a = antes.get(q['cria']) or {}
            letra, disse = (r['cod'] if len(r['cod']) == 1 else 'livre', r['opcao']) if r else (a.get('ja'), a.get('ja_diz'))
            if not disse: continue
            if q['cria'] == 'berco' and letra != 'livre': letra = next((k for k, v in q['opcoes'].items() if v.split(' · leva ')[0] == str(disse).split(' · leva ')[0]), None)
            q['ja'] = letra; q['ja_diz'] = disse
        t['perguntas'] += outras; t['respondidas'] = velhas
    return True


def ja_respondeu(E):
    """a linha do SÓ O MESTRE (o RETOMAR e a MESA da criação): o que o jogador já respondeu da criação num turno anterior, o que falta, e como repetir. '' se não há nada guardado"""
    qs = {q['cria']: q for q in E['turno']['perguntas'] if q.get('cria')}; ja = [q for q in qs.values() if q.get('ja_diz')]
    if not ja: return ''
    cods = [f"{q['n']}{q['ja']}" for q in ja if len(q.get('ja') or '') == 1]
    L = ['o jogador já respondeu (num turno anterior): ' + ' · '.join((f"{q['n']}{q['ja']}" if len(q.get('ja') or '') == 1 else f"{q['n']} (livre)" if q.get('ja') == 'livre' else f"{q['n']}?") + f" {str(q['ja_diz']).split(' · leva ')[0]}" for q in ja)]
    falta = [f"a {q['n']} ({NOMES[c]})" for c in ('povo', 'berco', 'inclinacao', 'build') for q in [qs.get(c)] if q and not q.get('ja_diz')]
    humano = (qs.get('povo') or {}).get('ja') == LETRAS[POVOS.index('humano')]
    if humano and qs.get('inclinacao2') and not qs['inclinacao2'].get('ja_diz'): falta.append(f"a {qs['inclinacao2']['n']} (a segunda inclinação: o humano a diz, ou \"{qs['inclinacao2']['n']}{LETRAS[len(TT.CAMINHOS)]}\", nenhuma)")
    L.append('falta ' + _e(falta + ['o nome']))
    sem = [q for q in ja if not q.get('ja')]
    if sem: L.append('ATENÇÃO: ' + _e(f"a {q['n']} ({NOMES[q['cria']]}) pede resposta nova, porque a família respondida já não está na oferta de hoje" for q in sem))
    livres = [q for q in ja if q.get('ja') == 'livre']
    L.append('no turno do nome: ' + _e(([f"`turno.py responde \"{'.'.join(cods)}\"`"] if cods else []) + [f"`turno.py livre {q['n']} \"{q['ja_diz']}\"`" for q in livres] + ['`cria.py nasce nome=NOME`']))
    return '; '.join(L) + '.'


SEM_ETAPA = 'a etapa do Dia 310 não entrou neste save: `python3 etapa310.py entrada` primeiro'


def _etapa_falta(E):
    """True no save que tem região e ainda NÃO recebeu a etapa do Dia 310 (o mundo do gera.py já nasce com ela): a entrada muda os berços e a gente, e a criação aberta antes dela
    fazia o jogador escolher um berço e nascer em outro"""
    import etapa310
    return tem(E) and not etapa310.vale(E)


def so_mestre(E):
    """o que a criação diz só ao Mestre, na MESA (a do personagem e a da criação): o save sem a entrada da etapa; a pergunta do berço (aberta ou respondida) que já não é a de hoje;
    o que o jogador já respondeu num turno anterior"""
    if _etapa_falta(E): return [f"ATENÇÃO: {SEM_ETAPA} (os berços, a gente e as regras mudam com ela; sem ela, `cria.py perguntas`, `reabre` e `nasce` recusam)."]      # só este: os outros dois mandam ao `reabre` e ao `nasce`, que recusam enquanto ela não entra
    if estado.eu(E) and E['gente'][estado.eu(E)]['estado'] == 'vivo': return []
    L = []
    velha = _lista_velha(E, bercos(E))                      # a pergunta do berço (aberta ou respondida) que não é a de hoje: a sessão caiu entre a entrada e o `reabre`, ou o relógio andou
    if velha: L.append(f"ATENÇÃO: {velha} Antes de o jogador responder (ou nascer): `python3 cria.py reabre` abre as perguntas de hoje.")
    if ja_respondeu(E): L.append(ja_respondeu(E))
    cs = {q.get('cria') for q in E['turno']['perguntas'] + list(E['turno'].get('respondidas') or [])}
    if 'build' in cs and 'veio' not in cs: L.append('estas perguntas da criação são de antes do veio da única (a sexta, à escolha): `python3 cria.py reabre` abre as de hoje, ou diga `veio=fundo` (largo, leve ou comum) no `cria.py nasce`.')      # (a equipe, veio)
    return L


def mesa(E): return []


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    a = sys.argv[1:]; op = dict(x.split('=', 1) for x in a if '=' in x); pos = [x for x in a if '=' not in x]
    if not pos or pos[0] not in ('ofertas', 'perguntas', 'nasce', 'reabre', 'herdeiro', 'herda'): print(__doc__); sys.exit()
    E = estado.carrega()
    if pos[0] in ('perguntas', 'reabre', 'nasce') and _etapa_falta(E): sys.exit(SEM_ETAPA + ' (os berços e a gente mudam com ela). Nada mudou.')
    if pos[0] == 'ofertas':
        if op.get('berco'): k = _berco_letra(E, op['berco']); b = bercos(E)[k]; print('\n'.join([f"O BERÇO {LETRAS[k]} E AS TRÊS BUILDS DELE:", _berco_cheio(E, k, b)] + builds(E, b['molde'], berco=b)))
        else: print(ofertas_curta(E) if 'curto' in pos[1:] else ofertas(E))
        if _etapa_falta(E): print(f'\nATENÇÃO: {SEM_ETAPA}: esta oferta é a do mundo de antes dela (os berços e a gente mudam com a entrada).')
    elif pos[0] == 'reabre':
        out = reabre(E, 'mesmo' in pos[1:]); estado.grava(E)
        import turno; turno.abre(E); print(ofertas_curta(E) + '\n\n' + '\n'.join(perguntas_linhas(E)) + '\n\n' + turno.retomar_perguntas(E) + '\n' + out + '\nA oferta inteira (o que cada técnica e cada classe faz): `cria.py ofertas`, ou `cria.py ofertas berco=LETRA`.')
    elif pos[0] == 'perguntas': print(perguntas(E)); estado.grava(E)
    elif pos[0] == 'nasce':
        d, avisos = pedido(E, pos[1] if len(pos) > 1 else '', op)      # o que o jogador pediu, conferido: o caderno, os códigos ditos aqui e o que veio por extenso (que vale por cima); recusa o que falta
        out = nasce(E, d['povo'], d['berco'], d['inclinacao'], op.get('nome', ''), d['inclinacao2'], d['build'], d['veio'])
        estado.grava(E)
        import turno; turno.abre(E)
        print(out + ''.join('\n' + x for x in avisos) + '\nA MESA se refez: `turno.py abre`.')
    elif pos[0] == 'herdeiro':
        if len(pos) != 2: sys.exit('use: `cria.py herdeiro PID`')
        print(herdeiro(E, pos[1])); estado.grava(E)
    else: print(herda(E)); estado.grava(E)
