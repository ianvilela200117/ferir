#!/usr/bin/env python3
"""povos.py — MOTOR 10: OS POVOS DO PERSONAGEM (capítulo 19; os números no tabelas_povos.py; o contrato: projeto/etapa_310/DESENHO.md, seção 4).

  Seis povos, cada um com UMA VANTAGEM MUITO GRANDE e UMA DESVANTAGEM MUITO GRANDE (o jogador, Dia 310): o humano (aprende depressa, e tem a segunda inclinação), o anão (a forja
  e a mina; lento), o elfo (o tiro e o olho; frágil), o meio-orc (a força e a fúria; a gente desconfia), o pequenino (sem medo e sem ser visto; miúdo) e o gnomo (o encanto e o
  mecanismo; fraco de braço). O povo mexe nos doze atributos, dá traços, uma coragem, um corpo (gente ou miúdo: a armadura é feita para o corpo), dois caminhos fortes nos talentos
  (e um contra), a vida, e o que soma fora dos atributos. Quem não tem o campo `povo` é humano de antes: nada muda nele. O povo não se troca depois de nascer.
  O NÚCLEO (o gravador, o lutador, o talento, a luta) lê a página tabelas_povos direto; este módulo é o que as outras frentes chamam, o que vai à mesa e o que põe a gente
  de outros povos na vila de teste. A lei, medida no banco (provas_povos.py): cada povo é o melhor na coisa dele e o pior na outra; a arma uma categoria acima ainda decide.

Uso em código (o que as outras frentes chamam; nada aqui grava, a não ser o na_vila):
  mod(p, gancho, ...)                 O PONTO ÚNICO do que o povo soma fora dos atributos (o molde é o arvore.mod): 0 para quem não tem o povo escrito, ou não tem o gancho
  de(p) · tracos(p) (também traços) · ve_no_escuro(p) · coragem(p) · corpo(p) · serve(it, p) · manha(p, teste, pedra=False) · frase(povo) · fortes(povo) · oferta(povo) · diz_ganchos(povo)
  nasce(E, pid, registro, povo) · talhe(povo) · gerado(nome, nivel, povo, molde='guerreiro') · ficha(F, p) (a luta)
  ganchos: pode_vestir(E, pid, iid) · voce(E) · mesa(E) · so_mestre(E) · na_vila(E, vila='vila')
Uso de linha de comando (só olha):
  python3 povos.py lista              os povos, para o jogador escolher: a vantagem, a desvantagem, os números dos doze, os caminhos fortes
  python3 povos.py ver POVO           tudo de um povo: os atributos, os traços, o corpo, os caminhos, a vida, o que ele soma
"""
import sys
import tabelas_povos as TP


def _desconhecido(povo): sys.exit(f'povo desconhecido: "{povo}" (os que há: {", ".join(TP.POVOS)})')


# ---------- ler a pessoa ----------
def de(p):
    """o nome do povo da pessoa ("humano" se ela não tem o campo)"""
    v = p.get('povo') if isinstance(p, dict) else None
    return v if isinstance(v, str) and v in TP.POVOS else TP.HUMANO


def _reg(p): return TP.POVOS[de(p)]
def tracos(p): return list(_reg(p).get('tracos') or [])          # os traços do povo (a lista fechada: tabelas.TRACOS_POVO)
traços = tracos
def ve_no_escuro(p): return 'vê no escuro' in tracos(p)          # fora da luta: anda, procura, abre e desarma sem luz (a regra da masmorra)
def coragem(p): return int(_reg(p).get('coragem') or 0)
def corpo(p): return _reg(p).get('corpo') or 'gente'


def serve(it, p):
    """a peça serve no corpo desta pessoa? (só a armadura tem corpo; a mesma conta do estado.serve)"""
    import estado
    return estado.serve(it, p)


def _quem(p):
    """o povo ESCRITO da pessoa: o campo `povo` (a gente do mundo), ou o `povo_p` (o lutador: ali o `povo` é o corpo das criaturas). Sem nenhum dos dois: None (nada soma)"""
    if not isinstance(p, dict): return None
    return next((v for v in (p.get('povo_p'), p.get('povo')) if isinstance(v, str) and v in TP.POVOS), None)


def mod(p, gancho, oficio=None, metal=None, bem=None, teste=None, pedra=False, familia=None, trad=None, com=None):
    """O PONTO ÚNICO: o que o povo desta pessoa soma (ou tira) num ponto de conta, fora dos atributos. 0 para quem não tem o povo escrito, ou cujo povo não mexe ali.
      'obra' (oficio=, metal=: a obra de metal; sem o metal dito, vale a forja): em CADA uma das três partes de trabalho da obra · 'encanto' · 'coleta' (bem=) · 'rastro' · 'fuga' ·
      'fala' · 'opiniao' (com=: quem ouve; entre gente do mesmo povo, a desconfiança não pesa; a opinião só de quem o conhece: quem conta lê o povos.opiniao) · 'preco' (a fração a mais que a loja cobra) · 'manha' (teste=, pedra=) · 'mana' ·
      'conjura' (trad=) · 'peso_pesado' (a Força a mais que a arma pesada pede) · 'acerto' e 'dano' (familia=; o dano é uma fração) · 'xp' e 'marcas' (a fração a mais) ·
      'furia': (o acerto, a fração do dano, abaixo de que fração do PV)"""
    v = (TP.POVOS.get(_quem(p)) or {}).get('ganchos', {}).get(gancho, 0)
    if com is not None and _quem(com) == _quem(p): return 0
    if not isinstance(v, dict): return v
    if gancho == 'obra': return v.get('metal', 0) if (metal if metal is not None else oficio == 'forja') else v.get('outra', 0)
    if gancho == 'coleta': return v.get((bem or '').split(':')[0], 0)
    if gancho == 'manha': return max(-TP.MANHA_TETO, min(TP.MANHA_TETO, v.get(teste, 0) + (v.get('achar_pedra', 0) if teste == 'achar' and pedra else 0)))
    if gancho == 'conjura': return v.get(trad, 0)
    if gancho in ('acerto', 'dano'):
        import tabelas_talento as TT
        return v.get(TT.caminho_de(familia), 0)
    return 0


def conhece(E, quem, de):
    """`quem` CONHECE `de`? Um laço entre os dois (escrito de um lado ou do outro), ou alguma memória dele guardada (a leitura do gente._conhecido, para qualquer par).
    O estranho não conhece: não tem opinião nenhuma sobre ele"""
    a = E['gente'].get(quem) or {}; b = E['gente'].get(de) or {}
    return bool(de in (a.get('lacos') or {}) or quem in (b.get('lacos') or {}) or any(isinstance(m, dict) and m.get('de') == de for m in a.get('memoria') or []))


def opiniao(E, pid, ouvinte):
    """(o meio-orc; a revisão do Dia 310) quanto a OPINIÃO de `ouvinte` sobre `pid` vale a menos por causa do povo dele: só a de quem o CONHECE (povos.conhece) e não é do mesmo povo.
    O estranho não tem opinião a descontar: dele o meio-orc paga só o gancho 'fala'. Antes, o pedido cobrava os dois de todo ouvinte (−6), e a oferta dizia "−4 em todo pedido" e
    "2 a menos de quem o conhece". O pedido (fala.conta) e o ensino (habilidade.ensino_conta) leem daqui: a oferta e a conta dizem o mesmo"""
    p = E['gente'].get(pid); o = E['gente'].get(ouvinte) if ouvinte else None
    m = mod(p, 'opiniao', com=o) if p and o and conhece(E, ouvinte, pid) else 0
    if m >= 0: return m
    import gente; return -min(-m, max(0, gente.opiniao(E, ouvinte, pid)[0]))      # (o acerto do Mestre) come a opinião boa, até zero: quem gosta um pouco dele não o atende pior do que um estranho


def manha(p, teste, pedra=False):
    """o que o povo soma num teste do ladino (tabelas_manha.TESTES; no achar em lugar de pedra também conta o achar_pedra), entre −MANHA_TETO e MANHA_TETO"""
    return mod(p, 'manha', teste=teste, pedra=pedra)


def fortes(povo):
    """os caminhos fortes do povo (o dado do talento rola a mais, e nunca sai Lerdo nem Negado); o humano não tem: a segunda inclinação dele vale como um, à escolha"""
    return tuple((TP.POVOS.get(povo) or {}).get('fortes') or ())


def ficha(F, p):
    """A LUTA (o pessoas.ficha chama, com o lutador ou a pessoa gerada): o que o povo põe na ficha de quem tem o `povo_p`: o acerto e o dano da mão de arma dele, a fúria
    (furia_p: a luta a lê no golpe) e a Conjuração por tradição (povo_conj: a magia a lê). A Mana entra pela conta da Mana. Quem não tem povo: nada (a ficha de sempre)"""
    pv = _quem(p)
    if pv is None: return
    for w in (F.get('arma'), F.get('arma2'), F.get('punho')):
        fam = ((w or {}).get('item') or {}).get('familia')
        if w and fam: w['acerto'] += mod(p, 'acerto', familia=fam); w['mult'] *= 1 + mod(p, 'dano', familia=fam)
    fu = mod(p, 'furia'); cj = TP.POVOS[pv]['ganchos'].get('conjura')
    if fu: F['furia_p'] = list(fu)
    if cj: F['povo_conj'] = dict(cj)
    if mod(p, 'fuga'): F['povo_fuga'] = mod(p, 'fuga')      # (a equipe, leitura) a ordem `fugir` da luta


def frase(povo):
    """a linha que o jogador lê para escolher o povo"""
    r = TP.POVOS.get(povo) or _desconhecido(povo)
    return f"{povo}: {r.get('frase', '')}"


def talhe(povo):
    """o talhe da armadura que serve neste povo: "miúdo" para o corpo miúdo, None para o de gente (as peças do começo do personagem miúdo nascem miúdas)"""
    r = TP.POVOS.get(povo) or _desconhecido(povo)
    return 'miúdo' if r.get('corpo') == 'miúdo' else None


# ---------- nascer ----------
def nasce(E, pid, registro, povo):
    """o registro de quem nasce com este povo: os seis atributos da luta mais os do povo (nenhum abaixo de ATRIBUTO_MIN), o "povo" e a "idade" (a de adulto do povo mais um d10,
    pelo dado do mundo). Os seis novos ganham os do povo quando se rolam, ao nascer (atributos.novos lê o `povo` do registro).
    Para o personagem: povos.nasce primeiro, depois talento.nasce (os caminhos fortes do povo já estão no registro)."""
    import estado
    r = TP.POVOS.get(povo) or _desconhecido(povo)
    reg = dict(registro); at = dict(reg['atributos'])
    for k, v in (r.get('mods') or {}).items(): at[k] = max(TP.ATRIBUTO_MIN, at[k] + v)
    reg['atributos'] = at; reg['povo'] = povo
    reg['idade'] = r['vida'][0] + estado.sorte(E, f'idade|{pid}').randint(1, TP.IDADE_DADO)
    return reg


def gerado(nome, nivel, povo=TP.HUMANO, molde='guerreiro', **mais):
    """a pessoa GERADA daquele nível e povo, pronta para vestir e lutar (o pessoas.padrao com os doze atributos do povo, os traços, a coragem e o `povo_p`): a mesma
    que o estado.lutador dá de quem nasceu com o povo. O humano é o pessoas.padrao de hoje, sem tirar nem pôr (na luta ele não soma nada)."""
    import pessoas
    r = TP.POVOS.get(povo) or _desconhecido(povo)
    p = pessoas.padrao(nome, nivel, molde=molde, **mais)
    for k, v in list((r.get('mods') or {}).items()) + list((r.get('mods_novos') or {}).items()):
        if k in p['atributos']: p['atributos'][k] = max(TP.ATRIBUTO_MIN, p['atributos'][k] + v)
    if povo != TP.HUMANO: p['povo_p'] = povo
    if r.get('tracos'): p['tracos'] = list(p.get('tracos') or []) + [t for t in r['tracos'] if t not in (p.get('tracos') or [])]
    if r.get('coragem'): p['coragem'] = r['coragem']
    return p


# ---------- o que se diz de um povo ----------
def _sinal(v): return f"+{v}" if v > 0 else f"−{-v}"


def _pct(v): return f"{round(abs(v) * 100)}%"


def diz_ganchos(povo):
    """(as vantagens, as desvantagens) do povo em frases, escritas dos números da página (GANCHOS_DIZ): os traços, a coragem, o corpo, e o que ele soma ou tira"""
    r = TP.POVOS.get(povo) or _desconhecido(povo); bem, mal = [], []
    for g, v in (r.get('ganchos') or {}).items():
        if g == 'furia': bem.append(TP.FURIA_DIZ.format(q='metade' if v[2] == 0.5 else _pct(v[2]), a=v[0], p=_pct(v[1]))); continue
        for q, n in (v.items() if isinstance(v, dict) else [(None, v)]):
            f = f"{_sinal(n)} em {TP.MANHA_DIZ.get(q, q)}" if g == 'manha' else TP.GANCHOS_DIZ[f'{g}.{q}' if q else g].format(s=_sinal(n) if isinstance(n, int) else '', n=abs(n), p=_pct(n))
            (mal if (n < 0) != (g in TP.RUIM) else bem).append(f)
    if r.get('coragem'): bem.append(f"coragem {_sinal(r['coragem'])} diante do que apavora")
    if 'vê no escuro' in (r.get('tracos') or []): bem.append('vê no escuro')
    if 'resiste a veneno' in (r.get('tracos') or []): bem.append('o veneno pega pela metade')
    if r.get('corpo') == 'miúdo': mal.append('a armadura de gente grande não lhe serve até um ferreiro ajustar')
    return bem, mal


def _os_doze(povo):
    r = TP.POVOS[povo]; return ', '.join(f"{k} {_sinal(v)}" for k, v in list((r.get('mods') or {}).items()) + list((r.get('mods_novos') or {}).items()) if v)


def _lado(povo, qual):
    """"NOME: o que é; o que soma" da vantagem ou da desvantagem"""
    nome, livre = TP.POVOS[povo][qual]; fs = diz_ganchos(povo)[0 if qual == 'vantagem' else 1]
    return f"{nome}: " + '; '.join(([livre] if livre else []) + fs)


def _caminho(c):
    import tabelas_talento as TT
    return TT.O_QUE.get(c, c).split(' (')[0]


def oferta(povo):
    """as linhas de um povo na OFERTA DO NASCIMENTO (cria.ofertas; o `povos.py lista`): a frase, a vantagem, a desvantagem, os números dos doze e os caminhos fortes"""
    r = TP.POVOS.get(povo) or _desconhecido(povo)
    fs = ('Caminhos fortes: ' + ' · '.join(_caminho(c) for c in r['fortes']) if r.get('fortes') else 'Caminho forte: o da segunda inclinação, à escolha') + (f" (o contra: {_caminho(r['contra'])})" if r.get('contra') else '')
    return [frase(povo) + '.', f"  + {_lado(povo, 'vantagem')}.", f"  − {_lado(povo, 'desvantagem')}.", f"  Atributos: {_os_doze(povo) or 'os de quem nasce, sem tirar nem pôr'}. {fs}. Vive até {r['vida'][2]} anos."]


def diz_caminhos():
    """o que é o caminho forte e o contra, numa linha (a oferta e o `povos.py lista` a dizem uma vez)"""
    import tabelas_talento as TT
    return f"o caminho forte: o dado do talento rola {1 + TT.FORTE} vezes e vale o melhor, e ali ninguém nasce lerdo; o contra: rola {1 + TT.TENDENCIA} vezes e vale o pior"


def diz(povo):
    """as linhas que contam um povo inteiro ao jogador (o `ver`): a oferta, e o que cada traço, o corpo e a vida querem dizer"""
    r = TP.POVOS.get(povo) or _desconhecido(povo); L = [povo.upper()] + oferta(povo)[1:]; L[0] += f": {r.get('frase', '')}."
    if r.get('tracos'): L.append('  Traços: ' + ' · '.join(f"{t}: {TP.TRACOS[t]}" for t in r['tracos']) + '.')
    if r.get('coragem'): L.append(f"  Coragem {_sinal(r['coragem'])} no teste de coragem (o pavor do dragão, o susto).")
    L.append('  Corpo: ' + ('miúdo. Veste a armadura miúda; a de gente grande só serve depois que um ferreiro a ajusta (1 bloco). A arma e o escudo servem em todo corpo, mas a arma pesada lhe pesa.'
                            if r.get('corpo') == 'miúdo' else 'de gente. Veste a armadura de gente; a miúda só serve depois que um ferreiro a ajusta.'))
    a, v, m = r['vida']; L.append(f"  Vida: adulto aos {a}, velho aos {v}, vive até {m} anos."); L.append(f"  ({diz_caminhos()}.)")
    return L


def _diz_pessoa(p):
    """o que o povo põe na linha de quem é dele (a mesa: o Você): a vantagem e a desvantagem, curtas"""
    pv = de(p); bem, mal = diz_ganchos(pv)
    return [f"{TP.POVOS[pv]['vantagem'][0].lower()}: {'; '.join(bem)}"] + ([f"{TP.POVOS[pv]['desvantagem'][0].lower()}: {'; '.join(mal)}"] if mal else [])


# ---------- os ganchos ----------
def pode_vestir(E, pid, iid):
    """antes de pôr uma peça em uso (o ato.vestir chama): '' se pode; senão, a frase da recusa (a armadura de outro corpo não serve até ser ajustada)"""
    import estado
    p = E['gente'].get(pid); it = E['itens']['itens'].get(iid)
    if not isinstance(p, dict) or not isinstance(it, dict) or estado.serve(it, p): return ''
    de_quem = 'gente miúda' if it.get('talhe') == 'miúdo' else 'gente grande'
    return f"{it['nome'][0].upper() + it['nome'][1:]} é de {de_quem}: não serve no corpo de {p['nome']}. Um ferreiro a ajusta (`oficio.py ajustar {iid} para={pid}`)."


def voce(E):
    """o povo do personagem numa linha (no "Você"), só para quem tem o povo escrito e a idade, ou é de outro povo. O humano de antes (sem o campo): nada (a MESA sai igual)"""
    import estado
    pid = estado.eu(E); p = E['gente'].get(pid) if pid else None
    if not isinstance(p, dict) or p.get('estado') != 'vivo': return []
    pv = de(p); idade = p.get('idade'); anos = f", {idade} anos" if isinstance(idade, int) else ''
    if _quem(p) is None or (pv == TP.HUMANO and not anos): return []
    if __import__('explica').sabe(E, pid, 'povo'): return [f"Povo: {pv}{anos} (o que muda: `povos.py ver {pv}`)."]
    return [f"Do povo dos {TP.PLURAL[pv]}{anos}. " + '. '.join(x[0].upper() + x[1:] for x in _diz_pessoa(p)) + '.']


def mesa(E):
    """quem está aqui e é de outro povo, numa linha (o "Quem está aqui" corta a lista em 12 nomes: esta linha diz todos os de outro povo). Sem ninguém assim aqui: nada"""
    import estado
    pid = estado.eu(E); p = E['gente'].get(pid) if pid else None
    if not isinstance(p, dict) or estado.fora(E, pid): return []
    xs = {}
    for k, q in E['gente'].items():
        if k == pid or q.get('estado') != 'vivo' or q.get('lugar') != p['lugar'] or estado.fora(E, k) or de(q) == TP.HUMANO: continue
        pv = de(q); s = (q.get('sobre') or '').split(';')[0].split(',')[0].strip().lower()
        xs.setdefault(s if s in TP.FORMAS.get(pv, ()) else TP.PLURAL[pv], []).append(q['nome'])      # o "sobre" que começa pelo povo diz se é ele ou ela; os do mesmo povo, juntos
    return ["De outros povos, aqui (" + '; '.join(f"{s}: {', '.join(ns)}" for s, ns in xs.items()) + ').'] if xs else []


def so_mestre(E): return []          # o povo não tem segredo: o que ele dá está na mesa e no `povos.py ver`


# ---------- a vila de teste ----------
def _peca(tipo, qual, cat, cobre, de_quem, dono):
    from itens import item
    nome = dict(arma=qual, escudo='escudo').get(tipo) or ('elmo de ' + qual if cobre == ['cabeça'] else 'armadura de ' + qual)
    return item(tipo, cat, f"{nome.capitalize()} de {de_quem}", familia=qual if tipo == 'arma' else None, material=qual if tipo == 'armadura' else None, cobre=cobre, dono=dono)


def na_vila(E, vila='vila'):
    """ACRESCENTA à vila de teste que já existe (só por eventos "gera"; nada se recria) a gente de outros povos (Durva, Brasco, Ilvena e Nena, com os talentos e os dons
    rolados com a tendência do povo), a gente do lugar (o `povos` de Pedra Rasa) e as armaduras miúdas na prateleira da loja. Recusa, com a frase e antes de gravar
    qualquer coisa, se já foi posto. Devolve as linhas que contam o que pôs."""
    import estado, talento
    from itens import item
    from pessoas import padrao
    from vila_teste import treino_da_mao
    V = TP.VILA; l = E['lugares'].get(vila)
    if not isinstance(l, dict) or l.get('tipo') != 'vila': sys.exit(f'não há a vila "{vila}" neste mundo: a gente de outros povos só se acrescenta à vila de teste')
    ja = [V_[1] for V_ in V['gente'] if V_[0] in E['gente']]
    if l.get('povos') is not None or ja:
        sys.exit(f"{l['nome']} já tem a gente de outros povos" + (f" ({', '.join(ja)})" if ja else '') + ': não se acrescenta duas vezes')
    estado.sem_luta(E); L = []
    # 1 a gente do lugar (as frações de cada povo)
    estado.aplica(E, 'gera', [['lugar', vila, 'povos', 'poe', dict(V['povos'])]], onde=vila, texto=f"a gente {estado.de(E, vila)}: a maioria humana, e alguns de outros povos")
    L.append(f"A gente {estado.de(E, vila)}: em cada 100, " + ', '.join(f"{round(100 * q)} {TP.PLURAL[pv] if round(100 * q) > 1 else pv}" for pv, q in V['povos'].items()) + '.')
    # 2 a gente de outros povos, com o que sabem e o que vestem
    nomes = []
    for pid, nome, pv, idade, sobre, nivel, molde, grau, maestria, prata, pecas in V['gente']:
        r = dict(nome=nome, nivel=nivel, atributos=padrao(nome, nivel, molde=molde)['atributos'], lugar=vila, grau_oficio=grau, maestria=dict(maestria),
                 treino=treino_da_mao(maestria), moedas=prata, sobre=sobre)
        r = nasce(E, pid, r, pv); r['idade'] = idade
        estado.aplica(E, 'gera', [['pessoa', 'nasce', pid, talento.nasce(E, pid, r)]], onde=vila, quem=[pid], texto=f'{nome}, {sobre}')
        if pecas:
            s0 = E['itens']['seq']
            estado.aplica(E, 'gera', [['item', 'nasce', _peca(t, q, c, cb, nome, pid)] for t, q, c, cb, _ in pecas], onde=vila, quem=[pid], texto=f'as peças de {nome}')
            estado.aplica(E, 'gera', [['item', f'i{s0 + k + 1:04d}', 'uso', 'poe', uso] for k, (_, _, _, _, uso) in enumerate(pecas) if uso], onde=vila, quem=[pid], texto=f'{nome} se veste')
        nomes.append(f"{nome} ({sobre.split(';')[0]}, {idade} anos)")
    L.append('Gente de outros povos: ' + ', '.join(nomes) + '.')
    # 3 a prateleira: as armaduras miúdas (só onde há loja: a vila de teste tem)
    if isinstance(l.get('alvo_pecas'), dict):
        evs = [item(t, c, material=m, cobre=cb, talhe='miúdo', onde=vila) for t, m, c, cb in V['loja']]
        estado.aplica(E, 'gera', [['item', 'nasce', x] for x in evs], onde=vila, texto='a loja põe na prateleira armaduras miúdas, para a gente pequena')
        L.append('Na prateleira da loja: ' + ', '.join(x['nome'] for x in evs) + ' (para o corpo miúdo).')
    P = estado.valida(E)
    if P: sys.exit('A GENTE DE OUTROS POVOS ENTROU TORTA NA VILA (não foi gravada):\n  ' + '\n  '.join(P))
    return L


# ---------- o comando ----------
def main(a=None):
    a = sys.argv[1:] if a is None else a
    if a[:1] == ['lista']:
        for k in TP.POVOS: print('\n'.join(oferta(k)))
        print(f'\n({diz_caminhos()}.)\nPara ver um povo inteiro: python3 povos.py ver POVO')
    elif a[:1] == ['ver'] and len(a) > 1: print('\n'.join(diz(a[1])))
    else: print(__doc__)


if __name__ == '__main__':
    main()
