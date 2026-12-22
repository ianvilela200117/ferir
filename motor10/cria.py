#!/usr/bin/env python3
"""cria.py — MOTOR 10, ETAPA FINAL: O PERSONAGEM NASCE NO MUNDO, DENTRO DE UMA CASA. O mundo já é velho; o personagem é de uma família que existe nele
(com parentes vivos, um lugar, um ofício) e nasce pelo dado do mundo (uma vez): os atributos do berço mais os do povo, o talento e o dom com a inclinação, a idade.
A VIDA É UMA SÓ: em vida, nomeia-se um herdeiro (um parente, um aprendiz, um jurado); morto o personagem, o jogo segue com ele (`herda`), e quem matou vira o nêmesis.

  python3 cria.py ofertas [berco=LETRA]                      os povos, os berços (as famílias do mundo, e quem cria o filho dos outros) com as três builds de cada um, e os caminhos da
                                                             inclinação; com berco=, só as três builds daquele berço
  python3 cria.py ofertas curto                              a mesma oferta ENXUTA, para o Mestre mostrar no celular: uma linha por povo, uma por berço e uma por build (os nomes; o que cada
                                                             coisa faz está na oferta inteira e no `ofertas berco=LETRA`)
  python3 cria.py perguntas                                  abre as perguntas da criação no caderno do turno (o jogador responde por código: "1a.2c.3e.4a.5b")
  python3 cria.py nasce ["1a.2c.3e[.4a][.5b]"] nome=NOME     o personagem nasce pelas respostas: 1 o povo · 2 o berço · 3 a inclinação · 4 a build do berço (não dita, vale a primeira) ·
                                                             5 a segunda inclinação (só do humano). Cada código se lê pela PERGUNTA daquele número; sem códigos, valem as que o `turno.py responde` guardou
  python3 cria.py nasce povo=POVO berco=N inclinacao=CAMINHO [build=a|b|c] [inclinacao2=CAMINHO] nome=NOME       o mesmo, por extenso
  python3 cria.py reabre                                     no mundo em curso em que o personagem morreu: ele deixa a cadeira, as perguntas da criação que estavam abertas saem e as de hoje se
                                                             abrem (com a build), na frente das outras; nada mais muda, e nada rola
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


def bercos(E):
    """os berços tirados do mundo (o acaso do mundo escolhe a família de cada molde): [{molde, chefe, lugar, casa, diz}]"""
    out = []; r = estado.sorte(E, 'cria|bercos')
    for molde, (papel, tipos, sobre, *_rest) in R.BERCOS.items():
        cands = [k for k, p in E['gente'].items() if p.get('papel') == papel and p['estado'] == 'vivo' and not p.get('rival') and not p.get('jogador')
                 and E['lugares'][p['lugar']].get('tipo') in tipos and (molde != 'nobre' or E['lugares'][p['lugar']].get('tipo') != 'capital')]
        if not cands: cands = [k for k, p in E['gente'].items() if p.get('papel') == papel and p['estado'] == 'vivo' and not p.get('rival') and not p.get('jogador')]
        if not cands: continue
        k = r.choice(sorted(cands)); p = E['gente'][k]; casa = p.get('casa'); nc = (E['mundo'].get('casas') or {}).get(casa, {}).get('nome', '')
        parentes = [E['gente'][x]['nome'] for x, t in (p.get('lacos') or {}).items() if E['gente'].get(x, {}).get('estado') == 'vivo']
        out.append(dict(molde=molde, chefe=k, lugar=p['lugar'], casa=casa, povo=estado.povo(p),
                        diz=f"{R.BERCO_FORA[molde][0] if molde in R.BERCO_FORA else 'da casa ' + estado.de_nome(nc) + ', ' if nc else ''}{p['nome']} ({p.get('papel')}) {estado.em(E, p['lugar'])}"
                            + (f"; parentes vivos: {', '.join(parentes)}" if parentes and molde not in R.BERCO_FORA else '') + f" — {sobre}"))
    return out


# ---------- A BUILD DO NASCIMENTO (a etapa do Dia 310, a parte 7; a tabela: tabelas_build.py) ----------
MASC = ('martelo', 'malho', 'machado', 'montante', 'arco', 'comércio', 'arcano', 'encanto', 'pacto', 'verde', 'couro')
def _na(k): return ('no ' if k in MASC else 'na ') + k
CAUDA = {'nobre': ', e inimigos que nunca viu', 'bruxa': ', e nasce devendo', 'druida': ', e o laço com o ermo de casa', 'rua': ', e uma gazua no bolso'}      # o que o berço diz depois da mão, e que nenhuma build muda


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
    fs = [x.rstrip('.') for x in str(u.get('faz') or '').split('. ')]; f = fs[0]      # a primeira frase; e a seguinte, se a primeira é curta demais para dizer o que ela faz (o que é da Firmada e da Plena fica para a mesa)
    if len(f) < 80 and fs[1:] and not re.search(r'\bna (Firmada|Plena)\b', fs[1], re.I): f += '. ' + fs[1]
    f = TB.no_degrau(f)
    return u['nome'], f + ('; tem também o uso dela na luta' if u.get('luta_extra') and u.get('quando') != 'passiva' and not str(u.get('ordem') or '').startswith('fazer') else '')


_TEXTOS = None


def build_linhas(E, b, letra=''):
    """a build em três linhas, para quem lê no celular: quem é e a arma; as duas técnicas (o que fazem); a classe, a única e o ponto fraco"""
    import classe, habilidade as HB
    f = classe.ficha_de(E, b['classe']); nome, faz = _unica(b['classe']); hs = [HB.Nome(h).split(' ', 1)[-1] for h in f['H']]
    return [f"{letra + ') ' if letra else ''}{b['nome'].upper()}, de {b['arma']}: {b['quem']}" + ('' if b.get('luta', True) else ' [de ofício: na luta, a mais fraca das três]'),
            'Luta: ' + ' · '.join(f"{_sem_artigo(HB.nome(k))}, {TB.faz(k, oferta=True)}" for k in TB.tecs(b)),
            f"Classe {_sem_artigo(f['nome'])} (dá {' e '.join(hs)})" + (f", e só dela {nome[:1].upper() + nome[1:]}: {faz[:1].lower() + faz[1:]}" if nome else '') + f". Contra: {b['contra']}" + (f"; {f['fraqueza']}" if f.get('fraqueza') else '')]


def builds(E, molde, recuo='     '):
    return [recuo + ('' if i == 0 else '   ') + x for j, b in enumerate(TB.BUILDS[molde]) for i, x in enumerate(build_linhas(E, b, 'abc'[j]))]


def _berco_letra(E, x):
    """o índice do berço pela letra, pelo número ou pelo nome do molde ('c', 2, 'guarda')"""
    bs = bercos(E)
    if isinstance(x, int): return x
    x = str(x).strip().lower(); i = next((i for i, b in enumerate(bs) if b['molde'] == x), None)
    if i is None and x.isdigit(): i = int(x)
    if i is None and len(x) == 1 and x in LETRAS: i = LETRAS.index(x)
    return i if i is not None and i < len(bs) else sys.exit(f'não há o berço "{x}" (as letras: a a {LETRAS[len(bs) - 1]})')


def ofertas(E):
    import povos
    L = [f'OS POVOS (cada um é o melhor numa coisa (+) e o pior noutra (−). {povos.diz_caminhos()[0].upper() + povos.diz_caminhos()[1:]}. Só o humano tem a segunda inclinação):']
    for i, p in enumerate(POVOS): o = povos.oferta(p); L += [f"  {LETRAS[i]}) {o[0]}"] + ['   ' + x for x in o[1:]]
    L += ['', 'OS BERÇOS (a família onde você nasce: o lugar, o ofício, os parentes, o que você leva) E AS BUILDS (a, b ou c: três jeitos de nascer em cada berço. A arma, duas técnicas de luta e uma '
          'classe com a habilidade que só ela tem, tudo de presente; dita a build, a arma e o que ela muda valem no lugar do que o berço leva):']
    for i, b in enumerate(bercos(E)):
        _, _, _, at, ma, _, pecas, prata, carga, _, mag = R.BERCOS[b['molde']]
        L.append(f"  {LETRAS[i]}) {b['diz']} · leva: {', '.join((q or t) + ' ' + T.CATS[c] for t, q, c, _, _ in pecas)}, {prata} de prata" + (f", {', '.join(f'{v} de {estado.nome_bem(k)}' for k, v in carga.items())}" if carga else '') + f" · na luta, começa {TB.na_luta(b['molde'])}"); L += builds(E, b['molde'])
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
    ops.append(('Que berço? (a família onde você nasce: `cria.py ofertas` conta cada uma)', [f"{LETRAS[i]}={b['diz'].split(' — ')[0]}" for i, b in enumerate(bs)], 'berco'))
    ops.append(('Que inclinação? (o caminho em que o dado do talento rola duas vezes)', [f"{LETRAS[i]}={c}" for i, c in enumerate(TT.CAMINHOS)], 'inclinacao'))
    ops.append((_txt_build(bs), [f"{'abc'[k]}={('a primeira', 'a segunda', 'a terceira')[k]} build do seu berço" for k in range(3)], 'build'))
    ops.append(('Só se é humano: a segunda inclinação? (outro caminho, e ele vale como caminho forte: o dado do talento rola três vezes; quem não é humano não responde)', [f"{LETRAS[i]}={c}" for i, c in enumerate(TT.CAMINHOS)] + [f"{LETRAS[len(TT.CAMINHOS)]}=nenhuma"], 'inclinacao2'))
    for txt, opc, campo in ops:
        turno.pergunta(E, txt, opc); t['perguntas'][-1]['cria'] = campo
    return 'as perguntas da criação estão abertas (e o nome, o jogador diz por extenso).'


def _txt_build(bs):
    """a pergunta da build cabe numa resposta só: ela diz as três de cada berço, pela letra do berço"""
    return 'Que build? (a arma, as duas técnicas e a classe com que você nasce; as três do seu berço: ' + ' · '.join(f"berço {LETRAS[i]}: " + ', '.join(f"{'abc'[k]}) {x['nome']}" for k, x in enumerate(TB.BUILDS[b['molde']])) for i, b in enumerate(bs)) + ')'


def respondeu(E):
    """(o turno.responde chama) dito o berço: a pergunta da build que ainda está aberta passa a dizer as três daquele berço, com o que cada uma faz; a já respondida guarda o nome da build, e não a letra dela"""
    t = E['turno']; feitas = {r.get('cria'): r for r in t.get('respondidas') or []}; r = feitas.get('berco'); bs = bercos(E)
    if not r or len(r['cod']) != 1 or LETRAS.index(r['cod']) >= len(bs): return
    tres = TB.BUILDS[bs[LETRAS.index(r['cod'])]['molde']]; q = next((q for q in t['perguntas'] if q.get('cria') == 'build'), None); f = feitas.get('build')
    if q: q['texto'] = 'Que build? (a arma, as duas técnicas e a classe com que você nasce)'; q['opcoes'] = {'abc'[i]: ' '.join(build_linhas(E, b)) for i, b in enumerate(tres)}
    if f and f['cod'] in 'abc': b = tres['abc'.index(f['cod'])]; f['texto'] = 'Que build?'; f['opcao'] = f"{b['nome']}, de {b['arma']}"


CAMPOS = ('povo', 'berco', 'inclinacao', 'build', 'inclinacao2')


def _campo(c, letra, codigo):
    """a letra da resposta no valor do campo (None: respondeu "nenhuma")"""
    k = LETRAS.index(letra)
    if c == 'povo': return POVOS[k] if k < len(POVOS) else sys.exit(f'o povo "{letra}" não existe (a a {LETRAS[len(POVOS) - 1]})')
    if c == 'berco': return k
    if c == 'build': return letra if letra in 'abc' else sys.exit(f'a build é a, b ou c, as três do berço (veio "{codigo}")')
    if k == len(TT.CAMINHOS) and c == 'inclinacao2': return None
    return TT.CAMINHOS[k] if k < len(TT.CAMINHOS) else sys.exit(f'o caminho "{letra}" não existe')


def _le_codigos(E, codigos=''):
    """'1a.2c.3e.4a.5b' → {povo, berco, inclinacao, build, inclinacao2}. Cada código se lê pela PERGUNTA que tem aquele número (o campo `cria` dela, aberta ou já respondida neste turno), e não
    pela posição: a pergunta aberta antes de haver a build (a 4 era a segunda inclinação) continua valendo o que dizia. O que o jogador já respondeu pelo `turno.py responde` conta sem se
    repetir. Sem pergunta nenhuma aberta, a ordem é a de hoje (1 povo · 2 berço · 3 inclinação · 4 build · 5 segunda)"""
    t = E['turno']; resp = [r for r in t.get('respondidas') or [] if r.get('cria')]; out = {}
    de = {q['n']: q['cria'] for q in t['perguntas'] + resp if q.get('cria') and isinstance(q.get('n'), int)}
    for r in resp:
        if len(r['cod']) == 1: out[r['cria']] = _campo(r['cria'], r['cod'], f"{r['n']}{r['cod']}")
        elif r['cria'] == 'build': out['build'] = r['opcao']      # (turno.py livre) a build pelo nome
    for n, l in re.findall(r'(\d+)\s*([a-zA-Z])', codigos or ''):
        n = int(n); l = l.lower(); c = de.get(n) if de else (CAMPOS[n - 1] if 1 <= n <= len(CAMPOS) else None)
        if c is None: sys.exit(f'o código "{n}{l}" não é de nenhuma pergunta da criação (' + (', '.join(f'{k}: {v}' for k, v in sorted(de.items())) if de else '1 povo · 2 berço · 3 inclinação · 4 build · 5 segunda inclinação') + ')')
        if c == 'build' and l == LETRAS[len(TT.CAMINHOS)] and not de: continue      # o "4r" de antes (nenhuma segunda inclinação), dito sem as perguntas abertas
        out[c] = _campo(c, l, f'{n}{l}')
    return {k: v for k, v in out.items() if v is not None}


def nasce(E, povo, berco, inclinacao, nome, inclinacao2=None, build=None):
    """O PERSONAGEM NASCE (o dado do mundo, uma vez): no lugar da família, nível 5, os atributos do berço + o povo + o dado, o talento e o dom com a inclinação,
    as peças, a prata e a carga do berço, a mão de Iniciante (com o treino que a explica), os laços com os parentes (e a memória deles).
    (a etapa do Dia 310) A BUILD (a, b ou c do berço, ou o nome dela; não dita, vale a primeira): a arma, as duas técnicas e a classe Comum com que ele nasce (tabelas_build.py)."""
    import povos, talento, vila_teste, itens, gente
    if not tem(E): sys.exit('este mundo não tem região: o personagem do mundo novo nasce no mundo do gera.py')
    if any(p.get('jogador') and p['estado'] == 'vivo' for p in E['gente'].values()): sys.exit('o personagem já existe (e está vivo)')
    if povo not in TP.POVOS: sys.exit(f'povo desconhecido: "{povo}" (os que há: {", ".join(POVOS)})')
    if inclinacao not in TT.CAMINHOS: sys.exit(f'inclinação desconhecida: "{inclinacao}"')
    if inclinacao2 is not None and (povo != 'humano' or inclinacao2 not in TT.CAMINHOS or inclinacao2 == inclinacao): sys.exit('a segunda inclinação é só do humano, e é outro caminho')
    if not nome or not nome.strip(): sys.exit('o personagem tem nome: `nome=NOME`')
    bs = bercos(E)
    if not isinstance(berco, int) or not 0 <= berco < len(bs): sys.exit(f'o berço vai de 0 a {len(bs) - 1} (ou a letra, nas respostas)')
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
    paga = min(prata, E['lugares'][lugar]['estoque'].get('prata', 0))      # a prata do berço sai da casa (do lugar): nada novo cria prata
    ef = [['pessoa', 'nasce', pid, reg], ['estoque', lugar, 'prata', 'soma', -paga], ['pessoa', pid, 'moedas', 'soma', paga]]
    volta = {'pai': 'filho', 'mestre': 'aprendiz', 'irmão': 'irmão', 'parente': 'parente'}
    for k, t in lacos.items():
        ef.append(['pessoa', k, f'lacos.{pid}', 'poe', volta.get(t, 'parente')])
    s0 = E['itens']['seq']; miudo = TP.POVOS[povo]['corpo'] == 'miúdo'
    for i, (tipo, qual, cat, cobre, uso) in enumerate(pecas):
        nm = f"{(qual or tipo).capitalize()} de {nome}" if tipo != 'escudo' else f"Escudo de {nome}"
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
    fecha_perguntas(E)
    P = estado.valida(E)
    if P: sys.exit('O PERSONAGEM NASCEU TORTO:\n  ' + '\n  '.join(P))
    p = E['gente'][pid]
    return (f"{nome} nasceu {estado.em(E, lugar)}: {p['idade']} anos, do povo dos {TP.PLURAL[povo]}, {sobre}.\n"
            f"A build:\n" + '\n'.join('  ' + x for x in build_linhas(E, bd)) + "\n"
            f"Atributos: {', '.join(f'{k} {v}' for k, v in p['atributos'].items())} · PV {p['pv']} · {p['moedas']} de prata" + (f' (a casa só tinha isso: o berço dava {prata})' if paga < prata else '') + '.\n'
            f"Família: {_familia_diz(E, lacos)}.\n"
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
    k = bd['classe']; f = cl.ficha_de(E, k)
    if not cl.numero(E['gente'][pid], f): sys.exit(f"a build {bd['nome']} não tem a mão que {f['nome']} pede")      # erro da tabela, não do jogador (a prova BN1)
    ef.append(['pessoa', pid, 'classe', 'toma', dict(chave=k, via='gera', voto=None, linha=[], nome=f['nome'], **cl._extra(k, f))])
    return ef + cl._h_entra(E, pid, k, f, TC.entra(k))


def fecha_perguntas(E):
    """as perguntas da criação saem do caderno (as abertas e as respondidas): ele nasceu, ou elas vão abrir de novo"""
    t = E['turno']; t['perguntas'] = [q for q in t['perguntas'] if not q.get('cria')]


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
    fecha_perguntas(E); t = E['turno']; t['respondidas'] = [r for r in t.get('respondidas') or [] if not r.get('cria')]
    outras = t['perguntas']; t['perguntas'] = []; velhas = t['respondidas']; t['respondidas'] = []      # as da criação primeiro, de 1 em diante; as que já estavam abertas seguem depois, com o número novo
    try: perguntas(E)
    finally:
        t['respondidas'] = velhas; n = len(t['perguntas']); usados = {r['n'] for r in velhas if isinstance(r.get('n'), int)}
        for q in outras:
            n = next(k for k in range(n + 1, n + 1000) if k not in usados); q['n'] = n; t['perguntas'].append(q)
    P = estado.valida(E)
    if P: sys.exit('A CRIAÇÃO NÃO REABRIU, o estado ficou torto:\n  ' + '\n  '.join(P))
    return f"a criação está aberta: as perguntas {', '.join(str(q['n']) for q in t['perguntas'] if q.get('cria'))} (o jogador responde \"1a.2b.3c.4a\", e diz o nome; o humano, também a 5)." + (f" As outras passaram a {', '.join(str(q['n']) for q in outras)}." if outras else '')


def _deixa_cadeira(E, mortos):
    """o que morreu sem herdeiro sai da cadeira do jogador (a vida segue com um estranho)"""
    if mortos: estado.aplica(E, 'heranca', [['pessoa', k, 'jogador', 'poe', None] for k in mortos] + [['pessoa', k, 'herdeiro', 'poe', None] for k in mortos if E['gente'][k].get('herdeiro')],      # (turno 53) o herdeiro morto também sai
                             texto='o personagem morto sai da cadeira do jogador')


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
    if not h or E['gente'].get(h, {}).get('estado') != 'vivo': sys.exit(f"{p['nome']} morreu sem herdeiro vivo: o jogo recomeça com um estranho no mesmo mundo (`cria.py ofertas`, `cria.py nasce`)")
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
    ef += [['pessoa', eu, 'herdeiro', 'poe', None], ['pessoa', eu, 'jogador', 'poe', None], ['pessoa', h, 'jogador', 'poe', True]]
    estado.aplica(E, 'heranca', ef, onde=E['gente'][h]['lugar'], quem=[h], texto=f"{E['gente'][h]['nome']} herda de {p['nome']}: a casa, {len(fica)} peças, e os amigos e os inimigos dele")
    if mat: frentes.nemesis(E, h, mat if mat in E['gente'] else f"esp:{mat}@{onde}", onde or E['gente'][h]['lugar']); L.append(f"Quem matou {p['nome']} vira o nêmesis da casa.")
    return f"O jogo segue com {E['gente'][h]['nome']} ({estado.em(E, E['gente'][h]['lugar'])})." + (' ' + ' '.join(L) if L else '')


# ---------- a MESA antes do personagem: a criação ----------
def ofertas_curta(E):
    """a oferta enxuta, para o celular: cada povo numa linha (o que tem de melhor e de pior), cada berço numa linha (onde, com quem, como começa na luta) e cada build numa linha
    (a arma, as duas técnicas, a classe e a única dela, só os nomes). O que cada coisa FAZ está na oferta inteira (`ofertas`) e no `ofertas berco=LETRA`"""
    import povos, classe, habilidade as HB
    L = ['OS POVOS (1):']
    for i, p in enumerate(POVOS):
        o = povos.oferta(p); mais = next((x.strip()[2:].split(':')[0] for x in o if x.strip().startswith('+')), ''); menos = next((x.strip()[2:].split(':')[0] for x in o if x.strip().startswith('−')), '')
        L.append(f"  {LETRAS[i]}) {p}: + {mais.lower()} · − {menos.lower()}")
    L += ['', 'OS BERÇOS (2) E AS BUILDS DE CADA UM (4):']
    for i, b in enumerate(bercos(E)):
        L.append(f"  {LETRAS[i]}) {b['diz'].split(' — ')[0]} · na luta começa {TB.na_luta(b['molde']).split(':')[0]}")
        for j, bd in enumerate(TB.BUILDS[b['molde']]):
            f = classe.ficha_de(E, bd['classe']); un = _unica(bd['classe'])[0]
            L.append(f"       {'abc'[j]}) {bd['nome']} ({bd['arma']}): {' + '.join(_sem_artigo(HB.nome(k)) for k in TB.tecs(bd))}; classe {_sem_artigo(f['nome'])}" + (f", com {un}" if un else '') + ('' if bd.get('luta', True) else ' [de ofício]'))
    L += ['', 'A INCLINAÇÃO (3; o humano escolhe também a segunda, 5): ' + ' · '.join(f"{LETRAS[i]}) {c}" for i, c in enumerate(TT.CAMINHOS))]
    return '\n'.join(L)


def mesa_criacao(E):
    W = E['mundo']; meta = W.get('meta') or {}; Ls = E['lugares']
    pov = [k for k, l in Ls.items() if l.get('tipo') in M.POVOADOS]
    L = [f"# MESA · a criação · {estado.quando(E)} · ano {meta.get('ano0')} {estado.de_nome((W.get('reinos') or {}).get('r_hoje', {}).get('nome', 'do reino'))}", '',
         f"**O mundo:** {meta.get('nome')}: {len(pov)} lugares de povo ({f'{sum(int(Ls[k].get(chr(112) + chr(111) + chr(112)) or 0) for k in pov):,}'.replace(',', '.')} pessoas em número), {len([g for g in E['gente'].values() if not g.get('rival')])} com nome, "
         + f"{len([g for g in E['gente'].values() if g.get('rival')])} aventureiros rivais, {len([1 for l in Ls.values() if l.get('tipo') == 'masmorra'])} masmorras, {meta.get('anos')} anos de história.",
         'O personagem ainda não nasceu. O jogador escolhe o povo, o berço, a inclinação e a build (e diz o nome); o dado do mundo faz o resto, uma vez.', '', ofertas(E)]
    return L


def mesa(E): return []


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    a = sys.argv[1:]; op = dict(x.split('=', 1) for x in a if '=' in x); pos = [x for x in a if '=' not in x]
    if not pos or pos[0] not in ('ofertas', 'perguntas', 'nasce', 'reabre', 'herdeiro', 'herda'): print(__doc__); sys.exit()
    E = estado.carrega()
    if pos[0] == 'ofertas': print('\n'.join([f"AS BUILDS DO BERÇO {LETRAS[_berco_letra(E, op['berco'])]}"] + builds(E, bercos(E)[_berco_letra(E, op['berco'])]['molde'], '')) if op.get('berco') else ofertas_curta(E) if 'curto' in pos[1:] else ofertas(E))
    elif pos[0] == 'reabre':
        out = reabre(E, 'mesmo' in pos[1:]); estado.grava(E)
        import turno; turno.abre(E); print(ofertas(E) + '\n\n' + '\n'.join(turno.lista_perguntas(E['turno'])) + '\n\n' + turno.retomar_perguntas(E) + '\n' + out)
    elif pos[0] == 'perguntas': print(perguntas(E)); estado.grava(E)
    elif pos[0] == 'nasce':
        d = _le_codigos(E, pos[1] if len(pos) > 1 else '')      # as respostas (as ditas aqui e as que o turno guardou); o que se diz por extenso vale por cima
        d.update({k: op[k] for k in ('povo', 'inclinacao', 'inclinacao2', 'build') if op.get(k)}, **({'berco': _berco_letra(E, op['berco'])} if op.get('berco') else {}))
        out = nasce(E, d.get('povo') or 'humano', d.get('berco'), d.get('inclinacao'), op.get('nome', ''), d.get('inclinacao2'), d.get('build'))
        estado.grava(E)
        import turno; turno.abre(E)
        print(out + '\nA MESA se refez: `turno.py abre`.')
    elif pos[0] == 'herdeiro':
        if len(pos) != 2: sys.exit('use: `cria.py herdeiro PID`')
        print(herdeiro(E, pos[1])); estado.grava(E)
    else: print(herda(E)); estado.grava(E)
