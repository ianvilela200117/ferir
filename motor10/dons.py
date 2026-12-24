#!/usr/bin/env python3
"""dons.py — MOTOR 10, A PARTE 2, FASE 3: OS DONS, AS JURAS, AS ALCUNHAS, OS VÍCIOS E AS MEDIDAS (o contrato: DESENHO 7.5 a 7.10 e 8.8; o capítulo 31; os números no tabelas_dons.py).

O DOM RARO (um por pessoa): nasce com a pessoa (o d1000 pela semente: até 20; os rivais e o personagem rolam dois e vale o melhor), ou DESPERTA por um feito dela (a conta em marca.desperta;
  uma vez na vida, só em quem não tem dom raro: "algo acordou em você"). Quem já existe rola uma vez, num evento "talento", em rolagem oculta (SÓ O MESTRE). Fica ESCONDIDO até decidir
  (entra no dado, não na conta da mesa); os que mudam o que se vê (o Sangue Largo, o Peso, o pé, o Olho de Liga) se mostram na primeira vez que agem; o `ler` e o clérigo o leem.
O DOM DE FEITO PRIMEIRO: os 7 que valem neste mundo saem da semente (nada se grava; o SÓ O MESTRE os mostra); o primeiro do mundo a fazer ganha, e ninguém mais (mundo.feitos); até dois
  por pessoa (o terceiro dá a experiência e a alcunha). A JURA: escolhida, uma por pessoa, em cena, diante de um santuário ou de uma testemunha com nome; a luta para e pergunta antes da
  ordem que a quebraria. A ALCUNHA nasce de um feito público que vira notícia e anda com ela (quem tem nome, onde ela chegou, lembra "ouviu falar"). O VÍCIO DE OFÍCIO: um por caminho no
  Treinado, três vagas (+1 no primeiro Mestre); trocar leva um dia. AS MEDIDAS: o script conta toda semana as feridas graves vividas e as estradas andadas; quem lidera no fim da estação
  leva o SINAL da seguinte.

Uso (o personagem, ou quem=ID):
  python3 dons.py ver                        o que a pessoa sabe de si: o dom (se já se mostrou), os dons de feito, a jura, as alcunhas, os vícios
  python3 dons.py jura CHAVE [testemunha=PID]    jura em cena (diante do santuário do lugar ou de uma testemunha com nome): `dons.py juras` lista as seis
  python3 dons.py juras                      as juras, com o que dão e o preço
  python3 dons.py desfaz ano|nucleo=ID       desfaz a jura por vontade, pagando no mesmo evento: um ano de vida (a idade +1) ou um núcleo seu, Épico ou melhor (some)
  python3 dons.py vicio CHAVE[,CHAVE...]     os vícios postos (a troca leva um dia na oficina do caminho)
  python3 dons.py alcunha tira NOME          recusa uma alcunha boa (a ruim não se recusa)
  python3 dons.py titulo NOME                a alcunha boa que passa a valer na luta ou no ofício (uma por vez; troca-se uma vez por semana, num povoado; `titulo nenhum` larga)
  python3 dons.py desejo CAMINHO "a frase"   a Fome de Crescer: o desejo declarado (trocar apaga o dom para sempre)
  python3 dons.py talento                    SÓ O MESTRE: o evento "talento" do dom raro de quem já existe (rolagem oculta, pela semente; a entrada da fase 3 já o faz)
  python3 dons.py mestre [todos]             SÓ O MESTRE: os feitos que valem neste mundo (o que cada um pede), os dons raros da gente (de quem está com o personagem; `todos`: de todo vivo),
                                             as medidas, e a pista de cada dom raro (para o boato)
"""
import math, sys
import tabelas as T
import tabelas_dons as TD
import tabelas_talento as TT
import tabelas_mundo as M


# ---------- ler a pessoa ----------
def _m(p): return p.get('marca') if isinstance(p.get('marca'), dict) else {}
def raro(p): return p.get('dom_raro') if isinstance(p, dict) and p.get('dom_raro') in TD.RAROS else None
def visto(p): return bool(_m(p).get('raro_visto'))
def raro_visto(p): return raro(p) if visto(p) else None
def raro_n(p): v = _m(p).get('raro_n'); return v if isinstance(v, int) and not isinstance(v, bool) else 0
def feitos(p): return [k for k in p.get('dons_feito') or [] if k in TD.FEITOS] if isinstance(p, dict) else []
def jura(p):
    j = p.get('juramento') if isinstance(p, dict) else None
    return j['chave'] if isinstance(j, dict) and j.get('chave') in TD.JURAS and not j.get('quebra') and not j.get('desfeita') else None
def vicios(p): return [k for k in p.get('vicios') or [] if k in TD.VICIO_DE] if isinstance(p, dict) else []
def alcunhas(p): return [a for a in p.get('alcunhas') or [] if isinstance(a, dict) and a.get('nome')] if isinstance(p, dict) else []
def calado(E, pid): p = E['gente'].get(pid) if isinstance(pid, str) else None; return isinstance(p, dict) and jura(p) == 'nome_calado'
def fama(E, pid, n): return [] if calado(E, pid) else [['pessoa', pid, 'fama', 'soma', n]]      # (o conserto da fase 3) a Jura do Nome Calado: nunca tem fama
def tem_vicio(p, k): return k in vicios(p)
def usos_hoje(E, p, k): u = (_m(p).get('usos') or {}).get(k); return u[1] if isinstance(u, list) and len(u) == 2 and u[0] == E['relogio']['dia'] else 0
def nome_raro(k): return TD.RAROS[k]['nome'] if k in TD.RAROS else k
def nome_feito(k): return TD.FEITOS[k]['dom'] if k in TD.FEITOS else k
def nome_jura(k): return TD.JURAS[k]['nome'] if k in TD.JURAS else k
def nome_vicio(k): c = TD.VICIO_DE.get(k); return f"{TD.VICIOS[c]['nome']} ({c})" if c else k


def _vive_da_luta(p):
    ma = p.get('maestria') if isinstance(p.get('maestria'), dict) else {}
    return bool(p.get('rival')) or p.get('papel') in TD.VIVE_DA_LUTA or max([v for f, v in ma.items() if f in T.FAMILIAS and f != 'punho'] + [0]) >= 4


def _de_oficio(p):
    ma = p.get('maestria') if isinstance(p.get('maestria'), dict) else {}
    return ma.get('forja', 0) >= 2 or ma.get('couro', 0) >= 2 or p.get('papel') in ('ferreiro', 'coureiro')


# ---------- O DOM RARO pela semente (7.10) ----------
def dados_de(p): return TD.RARO_DADOS['jogador' if p.get('jogador') else 'rival' if p.get('rival') else 'povo']


def rola_raro(E, pid, p=None):
    """o dom raro desta pessoa pela semente (FUNÇÃO PURA da semente e do id: rolar de novo dá o mesmo): o d1000 (os rivais e o personagem, dois dados, vale o melhor); até 20, um dom
    raro, com peso 3 no que combina com ela. Devolve a chave, ou None"""
    import estado
    p = p if p is not None else E['gente'][pid]; r = estado.sorte_fixa(E, f'dom_raro|{pid}')
    d = min(r.randint(1, 1000) for _ in range(max(1, dados_de(p))))
    if d > TD.RARO_ATE * sorte_vezes(E, p): return None      # (a etapa dos atributos) com Sorte 70 ou mais, a chance do dom raro vezes 1,5
    luta_, ofi = _vive_da_luta(p), _de_oficio(p)
    ks = sorted(TD.RAROS); w = [TD.RARO_PESO if (TD.RAROS[k]['combina'] == 'luta' and luta_) or (TD.RAROS[k]['combina'] == 'oficio' and ofi) else 1 for k in ks]
    return r.choices(ks, weights=w)[0]


def sangue_ordem(p, nivel=None):
    """O SANGUE LARGO DE QUEM NASCE COM ELE (D4 2.5): os pontos a mais do nível que já tem, até +20, pelo molde (contados como pontos de subida), UM A UM,
    na ordem em que entram (cada passo dentro da metade, contando os pontos de subida que a pessoa já tem, e do teto 100). Devolve [atributo, ...]"""
    import nivel as NV
    n = min(TD.SANGUE_TETO, max(0, (nivel or p['nivel']) - 1)); w = NV.molde_de(p); out = []; at = dict(p['atributos']); po = dict(NV.postos(p)); po0 = dict(po)
    for _ in range(n):
        cands = [a for a in T.ATRIBUTOS[:6] if at[a] + 1 <= TD.TETO_ATRIBUTO and TD.metade_ok(po, a)]      # (a etapa dos atributos) o Sangue Largo segue como é: nos seis de antes
        if not cands: break
        meus = {k: v - po0.get(k, 0) for k, v in po.items()}
        a = max(cands, key=lambda x: (w.get(x, 0) - meus.get(x, 0) / (sum(meus.values()) + 1), x)); at[a] += 1; po[a] = po.get(a, 0) + 1; out.append(a)
    return out


def sangue_nasce(p, nivel=None):
    """os pontos a mais do Sangue Largo de quem nasce com ele (sangue_ordem), somados: {atributo: n}"""
    out = {}
    for a in sangue_ordem(p, nivel): out[a] = out.get(a, 0) + 1
    return out


def nasce(E, pid, reg):
    """o registro de quem nasce agora, com o dom raro pela semente (e o Sangue Largo do nível que já tem): o gera, o cria e o rival novo chamam"""
    r = dict(reg); k = rola_raro(E, pid, r)
    if not k: return r
    r['dom_raro'] = k
    if k == 'sangue_largo':
        mais = sangue_nasce(r)
        if mais:
            r['atributos'] = {a: v + mais.get(a, 0) for a, v in r['atributos'].items()}
            r['marca'] = dict(r.get('marca') or {}, postos=dict(mais), raro_n=sum(mais.values()))
    return r


def talento_ef(E):
    """O EVENTO "TALENTO" DE QUEM JÁ EXISTE (7.10; 9.5): cada pessoa viva sem dom raro rola o dela, pela semente (o personagem e os rivais, dois dados); o Sangue Largo traz os pontos a
    mais do nível que a pessoa já tem (até +20, contados como de subida), com o PV que o Vigor a mais dá. A rolagem é oculta: o resultado só vai ao SÓ O MESTRE. Rolar de novo não muda nada"""
    ef = []; quem = []
    for pid, p in sorted(E['gente'].items()):
        if not isinstance(p, dict) or p.get('estado') != 'vivo' or raro(p): continue
        k = rola_raro(E, pid, p)
        if not k: continue
        ef.append(['pessoa', pid, 'dom_raro', 'poe', k]); quem.append((pid, k))
        if k == 'sangue_largo':
            ordem = sangue_ordem(p)                         # (o conserto da fase 3) UM PONTO POR EFEITO, na ordem em que o molde os escolheu: cada passo cabe na metade que o gravador confere
            for a in ordem: ef.append(['pessoa', pid, f'atributos.{a}', 'soma', 1])
            if ordem: ef.append(['pessoa', pid, 'marca.raro_n', 'poe', len(ordem)])
            if ordem.count('Vigor'): ef.append(['pessoa', pid, 'pv', 'soma', 2 * ordem.count('Vigor')])
    return ef, quem


def talento(E):
    """aplica o evento "talento" do dom raro de quem já existe (uma vez: rolar de novo não muda nada). O resultado vai às notas do SÓ O MESTRE."""
    import estado
    ef, quem = talento_ef(E)
    if not ef: return 'ninguém vivo rola dom raro de novo (ou já rolou): nada mudou.'
    estado.aplica(E, 'talento', ef, texto='o dom raro de quem já existe (rolagem oculta, pela semente)')
    nota = '(só o Mestre) o dom raro de quem já existe: ' + ', '.join(f"{E['gente'][pid]['nome']} ({nome_raro(k)})" for pid, k in quem) + ' (a lista fica no `dons.py mestre todos`)'
    E['turno']['notas'].append(nota)
    return f"o evento talento: {len(quem)} pessoas com dom raro (rolagem oculta: o SÓ O MESTRE diz quem)."


def sorte_vezes(E, p):
    """(a etapa dos atributos, a porta da Sorte) O RARO DO MUNDO: quem tem Sorte 70 ou mais tem a chance do dom raro e do dom que desperta vezes 1,5 (no mundo dos doze); os outros, 1"""
    import atributos, tabelas_atributos as TA
    return TA.SORTE_RARO_VEZES if isinstance(p, dict) and estado_doze(E) and atributos.le(E, p, 'Sorte') >= TA.SORTE_RARO else 1


def estado_doze(E):
    import estado
    return estado.doze(E)


def desperta_n(E, p, k):
    """quantos feitos o dom desperto pede desta pessoa: o da tabela; com Sorte 70 ou mais, dividido por 1,5 (a chance vezes 1,5), arredondado para cima"""
    n = TD.RAROS[k]['desperta']['n']; v = sorte_vezes(E, p)
    return n if v == 1 else max(1, math.ceil(n / v))


# ---------- O DOM DESPERTO (7.5) ----------
def _desperta_de(conta):
    return next((k for k, d in TD.RAROS.items() if d['desperta']['conta'] == conta), None)


def desperta(E, pid, conta, n=1, dureza=None, ja=()):
    """A CONTA DO FEITO QUE DESPERTA (marca.desperta, só em quem não tem dom raro): soma n; fechou, o dom DESPERTA ("algo acordou em você"), uma vez na vida, já mostrado.
    `dureza`: a da luta (as contas que pedem dureza só contam nela). Devolve os efeitos."""
    p = E['gente'].get(pid)
    k = _desperta_de(conta)
    if not isinstance(p, dict) or not k or n <= 0 or p.get('estado') != 'vivo': return []
    if raro(p) or any(isinstance(x, list) and x[:4] == ['pessoa', pid, 'dom_raro', 'poe'] for x in ja): return []
    d = TD.RAROS[k]['desperta']
    if d.get('dureza') and (dureza or 0) < d['dureza']: return []
    cont = dict(_m(p).get('desperta') or {})
    for x in ja:
        if isinstance(x, list) and x[:3] == ['pessoa', pid, 'marca.desperta'] and isinstance(x[4], dict): cont = dict(x[4])
    cont[conta] = cont.get(conta, 0) + n
    ef = [['pessoa', pid, 'marca.desperta', 'poe', cont]]
    if cont[conta] >= desperta_n(E, p, k): ef += [['pessoa', pid, 'dom_raro', 'poe', k], ['pessoa', pid, 'marca.raro_visto', 'poe', E['relogio']['dia']], ['pessoa', pid, 'marca.desperto', 'poe', E['relogio']['dia']]]
    return ef


def acordou(E, pid, ef):
    """a frase da mesa se o dom despertou nestes efeitos (ou '')"""
    k = next((x[4] for x in ef if isinstance(x, list) and x[:4] == ['pessoa', pid, 'dom_raro', 'poe']), None)
    return f"algo acordou em {E['gente'][pid]['nome']}: {nome_raro(k)} ({TD.RAROS[k]['faz']}; o fardo: {TD.RAROS[k]['fardo']})" if k else ''


# ---------- O DOM DE FEITO PRIMEIRO (7.7) ----------
def feitos_vale(E): return TD.feitos_vale(E['relogio']['semente'])
def feitos_mundo(E): d = (E.get('mundo') or {}).get('feitos'); return d if isinstance(d, dict) else {}


def feito_aberto(E, k):
    """o feito primeiro vale neste mundo e ninguém o fez ainda (nem a crônica)?"""
    return k in feitos_vale(E) and k not in feitos_mundo(E) and k not in TD.feitos_cronica(E['relogio']['semente'])


def feito(E, pid, k, onde=None, ja=()):
    """O FEITO PRIMEIRO: o primeiro do mundo a fazer ganha o dom (até dois por pessoa; o terceiro dá a experiência e a alcunha, não o dom). A notícia anda; a alcunha também.
    Devolve os efeitos (no evento do feito), ou []"""
    import estado, nivel as NV
    p = E['gente'].get(pid)
    if not isinstance(p, dict) or p.get('estado') != 'vivo' or not feito_aberto(E, k): return []
    if any(isinstance(x, list) and x[:3] == ['mundo', 'feitos', k] for x in ja): return []
    tem = feitos(p) + [x[4] for x in ja if isinstance(x, list) and x[:4] == ['pessoa', pid, 'dons_feito', 'junta']]
    ef = [['mundo', 'feitos', k, 'poe', dict(quem=pid, dia=E['relogio']['dia'], ev=E['relogio']['eventos'] + 1, dom=len(tem) < TD.FEITOS_POR_PESSOA)]]
    if len(tem) < TD.FEITOS_POR_PESSOA: ef.append(['pessoa', pid, 'dons_feito', 'junta', k])
    onde = onde or estado.onde(E, pid)
    ef += alcunha(E, pid, 'feito', onde, ja=list(ja) + ef, alcunha=TD.FEITOS[k]['alcunha'], texto=f"{p['nome']} foi o primeiro do mundo a {TD.FEITOS[k]['o_que']}")
    ef += NV.feito(E, pid, [TD.CANONE[TD.FEITO_PRIMEIRO]], 'canone', f"o feito primeiro: {TD.FEITOS[k]['o_que']}", ja=list(ja) + ef)
    return ef


def mudou(E, pid, ef):
    """a frase da mesa do feito primeiro ganho nestes efeitos (ou '')"""
    for x in ef:
        if isinstance(x, list) and x[:2] == ['mundo', 'feitos'] and isinstance(x[4], dict) and x[4].get('quem') == pid:
            k = x[2]; d = TD.FEITOS[k]
            return f"algo mudou em {E['gente'][pid]['nome']}: foi o primeiro do mundo a {d['o_que']}" + (f" — {d['dom']} ({d['faz']})" if x[4].get('dom') else ' (já tem dois dons de feito: fica a fama e a alcunha)')
    return ''


# ---------- AS JURAS (7.8) ----------
def quebra_jura(f, acao):
    """a ordem `acao` quebraria a jura deste lutador (o arquivo da luta)? Devolve a chave da jura, ou None. A da Última Guarda só com um caído vivo do lado dele."""
    k = (f.get('dons') or {}).get('jura')
    if not k or f.get('jura_quebrou') or acao not in TD.JURAS[k]['quebra']: return None
    return k


def quebra(E, pid, como, viram=(), ja=()):
    """A JURA QUEBRADA: o ganho acaba, quem viu lembra −2, e aquela jura não se faz de novo; a alcunha ruim ("o Perjuro"). Devolve os efeitos. (O conserto E) quem viu não ganha
    também o "ouviu falar" da alcunha (o `viram` da notícia)"""
    import gente
    p = E['gente'][pid]; k = jura(p)
    if not k: return []
    ef = [['pessoa', pid, 'juramento', 'quebra', como]]; lembram = []
    for q in viram:
        x = gente.lembra(E, q, pid, f"quebrou {nome_jura(k)} ({como})", TD.JURA_VIU) if q != pid and E['gente'].get(q, {}).get('estado') == 'vivo' else []
        ef += x; lembram += [q] if x else []
    ef += alcunha(E, pid, 'jura', p['lugar'], ja=list(ja) + ef, texto=f"{p['nome']} quebrou {nome_jura(k)}", viram=lembram)
    return ef


def quebra_grupo(E, grupo, sim, acao, quebro, fico, como):
    """(a conferência do Dia 59) A ORDEM DO GRUPO QUE QUEBRARIA O CORPO DE PEDRA FORA DA LUTA (a fuga da estrada e da caça, o recuo da masmorra), de quem comanda ou de quem vai
    junto: sem `sim` (o "quebro"), PARA e pergunta antes de qualquer dado (nada rolou); com ele, os efeitos da quebra de cada um que jurou (quem viu: o resto do grupo), para o
    mesmo evento. Devolve (os efeitos, os nomes de quem quebrou)"""
    jq = [q for q in grupo if jura(E['gente'].get(q) or {}) == 'corpo_pedra']
    if not jq: return [], []
    nomes = [E['gente'][q]['nome'] for q in jq]; quem = nomes[0] if len(nomes) == 1 else ', '.join(nomes[:-1]) + ' e ' + nomes[-1]
    if not sim:
        de = '' if jq == list(grupo[:1]) else f" (a jura de {quem} quebra)" if len(jq) == 1 else f" (as juras de {quem} quebram)"
        sys.exit(f"{quem} jur{'aram' if len(jq) > 1 else 'ou'} {nome_jura('corpo_pedra')} ({TD.JURAS['corpo_pedra']['preco']}): {acao} QUEBRA A JURA (o ganho acaba, quem vê lembra −2, "
                 f"a jura não se faz de novo, e a alcunha ruim). (a) quebro: `{quebro}`{de} · (b) fico: {fico}. Nada rolou.")
    ef = []
    for q in jq: ef += quebra(E, q, como, viram=[x for x in grupo if x != q], ja=ef)
    return ef, nomes


def juras_quebradas(p):
    j = p.get('juramento'); fechadas = list(_m(p).get('juras_fechadas') or [])
    return fechadas + ([j['chave']] if isinstance(j, dict) and j.get('quebra') and j.get('chave') not in fechadas else [])


def jura_faz(E, pid, k, testemunha=None):
    """JURA-SE EM CENA (um evento "jura"): diante de um santuário (o lugar tem santuário) ou de uma testemunha com nome no mesmo lugar; uma por pessoa; a que já se quebrou não se faz
    de novo"""
    import estado
    p = estado.presente(E, pid, 'jurar')
    if k not in TD.JURAS: sys.exit(f'jura desconhecida: "{k}" (`dons.py juras` lista as seis)')
    if jura(p): sys.exit(f"{p['nome']} já tem {nome_jura(jura(p))}: uma jura por pessoa (desfazer custa {TD.JURA_DESFAZ}: `dons.py desfaz ano` ou `dons.py desfaz nucleo=ID`)")
    if k in juras_quebradas(p): sys.exit(f"{p['nome']} já quebrou {nome_jura(k)}: aquela jura não se faz de novo")
    lid = p['lugar']; t = None
    if testemunha:
        q = E['gente'].get(testemunha) or sys.exit(f'não há a pessoa "{testemunha}"')
        if q.get('estado') != 'vivo' or q.get('lugar') != lid or estado.fora(E, testemunha): sys.exit(f"{q['nome']} não está {estado.em(E, lid)} para testemunhar")
        t = testemunha
    elif not E['lugares'][lid].get('santuario'): sys.exit(f"{estado.em(E, lid).capitalize()} não há santuário: jura-se diante de uma testemunha com nome (`testemunha=PID`)")
    fechadas = juras_quebradas(p); ef = []
    if fechadas != list(_m(p).get('juras_fechadas') or []): ef.append(['pessoa', pid, 'marca.juras_fechadas', 'poe', fechadas])
    ef.append(['pessoa', pid, 'juramento', 'poe', dict(chave=k, dia=E['relogio']['dia'], onde=lid, **({'testemunha': t} if t else {}))])
    estado.aplica(E, 'jura', ef, onde=lid, quem=[pid] + ([t] if t else []), texto=f"{p['nome']} jura {nome_jura(k)}" + (f" diante de {E['gente'][t]['nome']}" if t else ' no santuário'))
    d = TD.JURAS[k]
    return f"{p['nome']} jura {nome_jura(k)}: {d['da']}. O preço: {d['preco']}. Quebrar: o ganho acaba, quem viu lembra −2, e esta jura não se faz de novo."


def pagamento_desfaz(E, pid, como):
    """(o conserto da fase 3) O PREÇO DE DESFAZER A JURA, cobrado no mesmo evento: `ano` (um ano de vida: a idade sobe 1, até a que o povo vive) ou `nucleo=ID` (um núcleo da
    pessoa, Épico ou melhor, que some). Devolve (os efeitos, a frase); recusa com a frase do preço"""
    p = E['gente'][pid]; como = (como or '').strip()
    if como == 'ano':
        if not isinstance(p.get('idade'), int): sys.exit(f"{p['nome']} não tem idade na ficha: pague com o núcleo (`dons.py desfaz nucleo=ID`), ou o Mestre cobra o ano à mão")
        return [['pessoa', pid, 'idade', 'poe', p['idade'] + 1]], f"um ano de vida ({p['idade']} → {p['idade'] + 1} anos)"
    if como.startswith('nucleo='):
        iid = como.split('=', 1)[1].strip(); it = E['itens']['itens'].get(iid)
        if not isinstance(it, dict) or it.get('tipo') != 'nucleo': sys.exit(f'não há o núcleo "{iid}" no Livro de Itens')
        if it.get('dono') != pid: sys.exit(f"{it['nome']} ({iid}) não é de {p['nome']}: paga-se com o núcleo que se carrega")
        if (it.get('cat') or 0) < 3: sys.exit(f"{it['nome']} é {T.CATS[it.get('cat') or 0]}: desfazer a jura pede um núcleo Épico ou melhor")
        ob = next((k for k, o in sorted(E['itens'].get('obras', {}).items()) if o.get('nucleo') == iid), None)      # (a conferência do Dia 59) o núcleo de uma obra aberta não paga (a obra quebraria)
        if ob: sys.exit(f"{it['nome']} ({iid}) está dentro da obra {ob}: largue-a antes (`oficio.py larga {ob}`; a peça rubra, já de dados caídos, não o devolve), ou pague com outro núcleo, ou com o ano. Nada mudou.")
        return [['item', iid, 'some']], f"{it['nome']} ({iid}), que some"
    sys.exit(f'desfazer a jura custa {TD.JURA_DESFAZ}: `dons.py desfaz ano` (a idade sobe um ano) ou `dons.py desfaz nucleo=ID` (um núcleo seu, Épico ou melhor, some). Nada mudou.')


def desfaz(E, pid, como):
    """DESFAZER A JURA POR VONTADE (um evento "jura"): custa um ano de vida ou um núcleo Épico ou melhor, cobrado NO MESMO EVENTO (pagamento_desfaz); sem o preço, recusa"""
    import estado
    p = E['gente'][pid]; k = jura(p)
    if not k: sys.exit(f"{p['nome']} não tem jura a desfazer")
    paga, diz = pagamento_desfaz(E, pid, como)
    ef = [['pessoa', pid, 'juramento', 'desfaz', diz]] + paga
    estado.aplica(E, 'jura', ef, onde=p['lugar'], quem=[pid], texto=f"{p['nome']} desfaz {nome_jura(k)}, pagando com {diz}")
    return f"{p['nome']} desfaz {nome_jura(k)}, pagando com {diz}: o ganho acaba, sem a vergonha da quebra."


# ---------- AS ALCUNHAS (7.9) ----------
def alcunha(E, pid, tipo, onde, ja=(), texto=None, viram=(), **fmt):
    """A ALCUNHA de um feito público: o nome sai do molde (tabelas_dons.ALCUNHAS), entra na pessoa (até 3: a quarta boa tira a boa mais velha; a ruim não sai por conta própria) e anda
    com a notícia (quem tem nome, onde ela chega, lembra "ouviu falar"). A Jura do Nome Calado: nunca tem alcunha. Devolve os efeitos (a alcunha e a notícia). (O conserto E)
    `viram`: quem ganhou, no mesmo evento, a memória de quem viu; vai na alcunha da notícia, e o `ouviu` não lhe dá também o "ouviu falar" dela"""
    import noticias
    p = E['gente'].get(pid)
    if not isinstance(p, dict) or tipo not in TD.ALCUNHAS or calado(E, pid): return []
    boa, molde = TD.ALCUNHAS[tipo]
    try: nome = molde.format(**{k: v for k, v in fmt.items() if isinstance(v, str)})
    except (KeyError, IndexError): return []
    nome = nome[:1].upper() + nome[1:] if nome[:1].islower() and not nome.startswith(('o ', 'a ')) else nome
    atual = alcunhas(p)
    for x in ja:
        if isinstance(x, list) and x[:4] == ['pessoa', pid, 'alcunha', 'junta']: atual.append(x[4])
        if isinstance(x, list) and x[:4] == ['pessoa', pid, 'alcunha', 'tira']: atual = [a for a in atual if a['nome'] != x[4]]
    if any(a['nome'] == nome for a in atual): return []
    ef = []; boa_b = boa == 'boa'; dia = E['relogio']['dia']; o = noticias.origem(E, onde)
    if boa_b and o:                                         # (o conserto da fase 3, 7.9) a boa no MESMO LUGAR apaga a ruim que nasceu ali
        for a in [a for a in atual if not a.get('boa') and a.get('onde') == o]: ef.append(['pessoa', pid, 'alcunha', 'tira', a['nome']]); atual.remove(a)
    if len(atual) >= TD.ALCUNHA_MAX:                        # no máximo 3: a nova (boa ou ruim) tira a boa mais velha; com as três ruins, a ruim nova toma o lugar da ruim mais velha (fica a mais nova)
        velha = next((a for a in sorted(atual, key=lambda a: a.get('dia', 0)) if a.get('boa')), None)
        if velha is None and not boa_b: velha = sorted(atual, key=lambda a: a.get('dia', 0))[0]
        if velha is None: return []                         # (as três ruins não saem por uma boa de outro lugar: o ano ou a boa de lá)
        ef.append(['pessoa', pid, 'alcunha', 'tira', velha['nome']])
    reg = dict(nome=nome, boa=boa_b, dia=dia, tipo=tipo, **({'onde': o} if o else {}), **({'oficio': fmt['oficio']} if fmt.get('oficio') else {}))
    ef.append(['pessoa', pid, 'alcunha', 'junta', reg])
    t = texto or f"{p['nome']} ganha um nome"
    ef += noticias.nova(E, onde, f"{t}: agora o chamam de {nome}", 2 if boa_b else 1, ('alcunha',), ja=list(ja) + ef, alcunha=dict(quem=pid, nome=nome, boa=boa_b, **({'oficio': fmt['oficio']} if fmt.get('oficio') else {}),
                                                                                                                        **({'viram': sorted(set(viram))} if viram else {})))
    return ef


def alvo_mata(qual, nome):
    """(a conferência do Dia 59) o nome da alcunha "Mata-...": o substantivo de quem morreu, não a última palavra ("Mata-Cripta"). O campo `alcunha` do chefe (tabelas_criaturas.CHEFES:
    o senhor da guerra orc, o senhor vampiro), ou a primeira palavra do nome, depois do artigo: o guardião da cripta → Guardião, a bruxa do brejo → Bruxa, o xamã goblin → Xamã"""
    import tabelas_criaturas as TC
    a = (TC.CHEFES.get(qual) or {}).get('alcunha') if isinstance(qual, str) else None
    if a: return a
    ps = str(nome or qual).split(); ps = ps[1:] if len(ps) > 1 and ps[0] in ('o', 'a', 'os', 'as') else ps
    w = ps[0] if ps else str(qual)
    return w[:1].upper() + w[1:]


def alcunha_de_lenda(feito_txt, r):
    """a alcunha que a crônica dá à Lenda pelo feito dela (tabelas_dons.LENDA_FEITO), ou uma de veterano"""
    for chave, molde in TD.LENDA_FEITO:
        if chave in (feito_txt or ''):
            fera = next((x for x in ('dragão', 'verme', 'grifo', 'basilisco', 'orc', 'necromante', 'lobisomem', 'gigante', 'hidra') if x in feito_txt), 'Fera')
            return molde.format(fera=fera.capitalize())
    return r.choice(TD.VETERANOS)


def ouviu(E, nid, n, lugares):
    """A ALCUNHA ANDA COM A NOTÍCIA (22.3): quem tem nome, nos lugares aonde a notícia chegou agora, ganha a memória "ouviu falar" (+2; como boato, +1; a ruim, −2 e −1), uma vez por
    alcunha. (O conserto E) quem viu (o `viram` da alcunha da notícia: lembra o que viu) não ouve falar. Devolve os efeitos."""
    import tabelas_regiao as R
    a = n.get('alcunha') if isinstance(n, dict) else None
    if not isinstance(a, dict) or a.get('quem') not in E['gente']: return []
    alvo = E['gente'][a['quem']]; ef = []; boa = TD.ALCUNHA_MEMORIA['boa' if a.get('boa') else 'ruim']; viram = set(a.get('viram') or [])
    for lid in lugares:
        saltos = (n.get('chegou') or {}).get(lid, [0, 0])[1]; peso = boa[1] if saltos >= R.BOATO_SALTO and not n.get('janela') else boa[0]
        o_que = f"ouviu falar de {alvo['nome']}, {a['nome']}"
        for q, p in E['gente'].items():
            if q == a['quem'] or q in viram or not isinstance(p, dict) or p.get('estado') != 'vivo' or p.get('jogador') or p.get('lugar') != lid or not p.get('papel'): continue
            if any(isinstance(m, dict) and m.get('o_que') == o_que for m in p.get('memoria') or []): continue
            ef.append(['pessoa', q, 'memoria', 'junta', dict(dia=E['relogio']['dia'], de=a['quem'], o_que=o_que, peso=peso)])
    return ef


def loja_paga(E, pid, lid, propria=True, vista=False):
    """os pontos a mais (ou a menos) que a loja deste lugar paga pelas PEÇAS desta pessoa: o Olho de Liga (−2,5, em toda peça; na conta da MESA, `vista`, só depois de mostrado:
    o escondido entra no negócio, não na mesa); e, só nas peças da PRÓPRIA forja (`propria`), a alcunha de ofício cuja notícia chegou aqui (+2,5) e o Nome de Praça (+5).
    A Jura do Nome Calado: como a um estranho (nada a mais)."""
    p = E['gente'].get(pid)
    if not isinstance(p, dict): return 0.0
    v = 0.0
    if raro(p) == 'olho_liga' and (visto(p) or not vista): v -= TD.LIGA
    if calado(E, pid) or not propria: return v
    if 'nome_praca' in feitos(p): v += TD.FEITOS['nome_praca']['paga']
    nots = (E.get('mundo') or {}).get('noticias') or {}
    for a in alcunhas(p):
        if a.get('oficio') and a.get('boa') and any(isinstance(n, dict) and (n.get('alcunha') or {}).get('quem') == pid and (n.get('alcunha') or {}).get('nome') == a['nome'] and lid in (n.get('chegou') or {}) for n in nots.values()):
            v += TD.ALCUNHA_LOJA; break
    return v


def leitura(E, it):
    """(o conserto da fase 3) O OLHO DE LIGA: o que ele lê de uma peça só de olhar (a categoria, os efeitos, quem a fez)"""
    import tabelas_efeitos as TE
    efs = [e.get('chave') for e in it.get('efeitos') or [] if isinstance(e, dict)]
    nomes = ', '.join(((TE.EFEITOS.get(k) or TE.LEGADO.get(k) or {}).get('nome') or k) for k in efs if k)
    q = E['gente'].get(it.get('feito_por')) if isinstance(it.get('feito_por'), str) else None
    return (f"{it['nome']}: {T.CATS[it['cat']]}" + (f", com {nomes}" if nomes else ', sem efeito') + (f" e {it['efeitos_livres']} por escolher" if it.get('efeitos_livres') else '')
            + (f"; feita por {q['nome']}" if isinstance(q, dict) else '; de mão que ele não conhece'))


def olho_liga(E, pid, it):
    """(o conserto da fase 3, DESENHO 7.6 e 7.10) o Olho de Liga no negócio de uma peça: (os efeitos, a frase). O escondido SE MOSTRA no primeiro olhar (e daí a cara o entrega:
    o fardo, que já pesa no negócio, passa a pesar também na conta da mesa); o mostrado lê a peça toda vez"""
    p = E['gente'][pid]
    if raro(p) != 'olho_liga' or not isinstance(it, dict): return [], ''
    if visto(p): return [], f" (o Olho de Liga lê: {leitura(E, it)})"
    return ([['pessoa', pid, 'marca.raro_visto', 'poe', E['relogio']['dia']]],
            f". Há alguma coisa nos olhos de {p['nome']}: {nome_raro('olho_liga')} ({TD.RAROS['olho_liga']['faz']}: {leitura(E, it)}; o fardo: {TD.RAROS['olho_liga']['fardo']})")


def tira(E, pid, nome):
    """o jogador recusa uma alcunha BOA (a ruim não se recusa)"""
    import estado
    p = E['gente'][pid]; a = next((x for x in alcunhas(p) if x['nome'].lower() == nome.lower()), None)
    if not a: sys.exit(f"{p['nome']} não tem a alcunha \"{nome}\" (tem: {', '.join(x['nome'] for x in alcunhas(p)) or 'nenhuma'})")
    if not a.get('boa'): sys.exit(f"\"{a['nome']}\" é alcunha ruim: não se recusa (sai com um feito bom no mesmo lugar, ou depois de um ano)")
    estado.aplica(E, 'mestre', [['pessoa', pid, 'alcunha', 'tira', a['nome']]], onde=p['lugar'], quem=[pid], texto=f"{p['nome']} recusa a alcunha {a['nome']}")
    return f"{p['nome']} recusa \"{a['nome']}\": o nome não pega."


def ruins_velhas(E):
    """(o conserto da fase 3, 7.9) A RUIM SAI DEPOIS DE UM ANO: os efeitos que tiram, da gente viva, as alcunhas ruins de um ano ou mais (a virada da semana as tira; a boa no
    mesmo lugar tira a de lá na hora, no dons.alcunha)"""
    dia = E['relogio']['dia']; ef = []
    for pid, p in sorted(E['gente'].items()):
        if not isinstance(p, dict) or p.get('estado') != 'vivo': continue
        for a in alcunhas(p):
            if not a.get('boa') and isinstance(a.get('dia'), int) and dia - a['dia'] >= TD.ALCUNHA_ANO: ef.append(['pessoa', pid, 'alcunha', 'tira', a['nome']])
    return ef


# ---------- OS VÍCIOS DE OFÍCIO (7.9) ----------
def vagas(p):
    ma = p.get('maestria') if isinstance(p.get('maestria'), dict) else {}
    return TD.VICIO_VAGAS + (TD.VICIO_MESTRE if any(v >= 6 for v in ma.values() if isinstance(v, int)) else 0)


def caminhos_treinados(p):
    """os caminhos em que a pessoa tem a mão de Treinado ou mais (a mão das armas pela família: o fio pela maior mão de fio)"""
    import talento
    return [c for c in TT.CAMINHOS if talento.mao_no(p, c) >= TD.VICIO_DESDE]


def devidos(p):
    """os vícios que a pessoa pode ter (um por caminho no Treinado)"""
    return [TD.VICIOS[c]['chave'] for c in caminhos_treinados(p)]


def vicio_novo(E, pid, caminho, grau, ja=()):
    """o caminho chegou ao Treinado (ou mais): o vício dele entra, se há vaga (o Treinado de agora; quem chega a Mestre ganha uma vaga a mais). Devolve os efeitos."""
    p = E['gente'].get(pid)
    if not isinstance(p, dict) or grau < TD.VICIO_DESDE: return []
    c = TT.caminho_de(caminho)
    if c not in TD.VICIOS: return []
    k = TD.VICIOS[c]['chave']; tem = vicios(p)
    for x in ja:
        if isinstance(x, list) and x[:4] == ['pessoa', pid, 'vicio', 'poe']: tem = list(x[4])
    if k in tem: return []
    ma = dict(p.get('maestria') or {}); ma[caminho] = max(ma.get(caminho, 0), grau)
    vg = TD.VICIO_VAGAS + (TD.VICIO_MESTRE if any(v >= 6 for v in ma.values() if isinstance(v, int)) else 0)
    if len(tem) >= vg: return []
    return [['pessoa', pid, 'vicio', 'poe', tem + [k]]]


def vicio(E, pid, chaves):
    """OS VÍCIOS POSTOS (um evento "vicio"): só os dos caminhos no Treinado, nas vagas; trocar leva um dia na oficina do caminho (o dia de jornada: os blocos passam)"""
    import estado, ato
    p = estado.presente(E, pid, 'trocar o vício')
    novos = []
    for c in chaves:
        k = c.strip(); k = TD.VICIOS[k]['chave'] if k in TD.VICIOS else k
        if k not in TD.VICIO_DE: sys.exit(f'vício desconhecido: "{c}" (pelo caminho ou pela chave: ' + ', '.join(f"{cc} ({v['chave']})" for cc, v in TD.VICIOS.items()) + ')')
        if k not in devidos(p): sys.exit(f"{nome_vicio(k)}: {p['nome']} não tem a mão de Treinado em {TD.VICIO_DE[k]}")
        if k not in novos: novos.append(k)
    if len(novos) > vagas(p): sys.exit(f"{p['nome']} tem {vagas(p)} vagas de vício (três; +1 no primeiro Mestre)")
    if sorted(novos) == sorted(vicios(p)): return 'os vícios já são esses: nada mudou.'
    troca = [k for k in vicios(p) if k not in novos]
    if troca: ato.passa(E, pid, M.JORNADA, 'vicio', esforco='leve', texto=f"{p['nome']} passa o dia na oficina, trocando o jeito")
    estado.aplica(E, 'vicio', [['pessoa', pid, 'vicio', 'poe', novos]], onde=E['gente'][pid]['lugar'], quem=[pid], texto=f"{p['nome']}: os vícios de ofício são {', '.join(nome_vicio(k) for k in novos) or 'nenhum'}")
    return f"Os vícios de {p['nome']}: {', '.join(nome_vicio(k) + ': ' + TD.VICIOS[TD.VICIO_DE[k]]['faz'] for k in novos) or 'nenhum'}" + (' (a troca levou o dia)' if troca else '') + '.'


# ---------- A FOME DE CRESCER: o desejo declarado ----------
def desejo(E, pid, caminho, frase):
    """a Fome de Crescer: o desejo declarado (uma frase e um caminho, na ficha). Trocar o desejo apaga o dom para sempre."""
    import estado
    p = E['gente'][pid]
    if raro(p) != 'fome_crescer': sys.exit(f"{p['nome']} não tem a Fome de Crescer")
    if caminho not in TT.CAMINHOS: sys.exit(f'caminho desconhecido: "{caminho}" (os 17: {", ".join(TT.CAMINHOS)})')
    d = _m(p).get('desejo')
    if isinstance(d, dict) and d.get('apagou'): sys.exit('a Fome de Crescer já apagou: não volta')
    ef = [['pessoa', pid, 'marca.desejo', 'poe', dict(caminho=caminho, frase=frase, dia=E['relogio']['dia'])]]
    if isinstance(d, dict) and d.get('caminho'): ef = [['pessoa', pid, 'marca.desejo', 'poe', dict(d, apagou=E['relogio']['dia'], troca=frase)]]
    estado.aplica(E, 'mestre', ef, onde=p['lugar'], quem=[pid], texto=f"{p['nome']} declara o desejo: {frase} ({caminho})")
    return f"o desejo de {p['nome']}: {frase} ({caminho})." if not (isinstance(d, dict) and d.get('caminho')) else f"{p['nome']} troca o desejo: a Fome de Crescer apaga para sempre."


def fome_ativa(p):
    """o caminho do desejo da Fome de Crescer, se o dom está aceso (ou None)"""
    d = _m(p).get('desejo')
    return d.get('caminho') if raro(p) == 'fome_crescer' and isinstance(d, dict) and not d.get('apagou') else None


def talento_fome(p, caminho, g):
    """o talento que vale para os blocos deste caminho com a Fome de Crescer (um degrau acima, nunca além do Prodígio; na forja e no couro, não: lá ela dá prumo)"""
    if fome_ativa(p) == TT.caminho_de(caminho) and TT.caminho_de(caminho) not in ('forja', 'couro'): return min(2, g + 1)
    return g


# ---------- o prumo dos dons na forja e no couro (só nos efeitos: nunca no total) ----------
def _prumo_raro(p, oficio):
    """o prumo do DOM RARO nesta obra (a Mão de Ourives +2; a Fome de Crescer +2 com o desejo aceso NESTE ofício): (n, o nome), ou (0, None)"""
    if oficio not in ('forja', 'couro'): return 0, None
    if raro(p) == 'mao_ourives': return TD.OURIVES, f"a Mão de Ourives +{TD.OURIVES}"
    if fome_ativa(p) == oficio: return TD.FOME_PRUMO, f"a Fome de Crescer +{TD.FOME_PRUMO}"      # (a conferência do Dia 59) o prumo é o ganho no lugar do degrau: só quando o caminho do desejo é este ofício
    return 0, None


def prumo_oculto(E, pid, oficio):
    """(o conserto da fase 3, DESENHO 7.10) o prumo do dom raro AINDA ESCONDIDO: entra no dado (na conta dos efeitos da obra), não na conta da mesa. Devolve (n, o nome)"""
    p = E['gente'][pid]
    return _prumo_raro(p, oficio) if not visto(p) else (0, None)


def prumo(E, pid, oficio):
    """o prumo dos dons nesta obra que A MESA VÊ (soma com o das ferramentas e das habilidades, até 5): a Mão de Ourives +2 e a Fome de Crescer +2 (o desejo aceso neste ofício), já mostradas
    (a escondida vai no prumo_oculto), a Jura do Ferro Dado +4, o Fogo Guardado +5 (uma obra por dia). Devolve (prumo, [nomes], usa_fogo)"""
    p = E['gente'][pid]; n = 0; quem = []; fogo = False
    if oficio not in ('forja', 'couro'): return 0, [], False
    nr, qr = _prumo_raro(p, oficio)
    if nr and visto(p): n += nr; quem.append(qr)
    if jura(p) == 'ferro_dado': n += TD.JURAS['ferro_dado']['prumo']; quem.append(f"a Jura do Ferro Dado +{TD.JURAS['ferro_dado']['prumo']}")
    if 'fogo_guardado' in feitos(p) and usos_hoje(E, p, 'fogo_guardado') < TD.FEITOS['fogo_guardado']['usos'][1]:
        n += TD.FEITOS['fogo_guardado']['prumo']; quem.append(f"o Fogo Guardado +{TD.FEITOS['fogo_guardado']['prumo']}"); fogo = True
    return n, quem, fogo


def gasta(E, pid, k, ja=()):
    """o uso do dia de um dom de feito (marca.usos.CHAVE = [dia, n])"""
    p = E['gente'][pid]; u = dict(_m(p).get('usos') or {})
    for x in ja:
        if isinstance(x, list) and x[:3] == ['pessoa', pid, 'marca.usos'] and isinstance(x[4], dict): u = dict(x[4])
    hoje = u.get(k) if isinstance(u.get(k), list) and u[k][0] == E['relogio']['dia'] else [E['relogio']['dia'], 0]
    u[k] = [E['relogio']['dia'], hoje[1] + 1]
    return [['pessoa', pid, 'marca.usos', 'poe', u]]


# ---------- AS MEDIDAS (8.8: as feridas graves vividas e as estradas andadas) ----------
def valor_medida(E, pid, med):
    p = E['gente'][pid]
    if med == 'feridas': return _m(p).get('graves') if isinstance(_m(p).get('graves'), int) else 0
    if med == 'estradas': return len(_m(p).get('andou') or [])
    return 0


def lider(E, med):
    d = ((E.get('mundo') or {}).get('medidas') or {}).get(med)
    return d.get('lider') if isinstance(d, dict) else None


def sinal(E, pid, med): return bool(pid) and lider(E, med) == pid and E['gente'].get(pid, {}).get('estado') == 'vivo'


def virada(E):
    """TODA SEMANA o script conta as medidas (um evento "medida"); NO FIM DA ESTAÇÃO, quem lidera leva o SINAL da estação seguinte (o boato conta)"""
    import estado, noticias
    if not (E.get('mundo') or {}).get('meta'): return
    dia = E['relogio']['dia']
    if (dia - 1) % M.SEMANA: return
    ef = ruins_velhas(E); fim_estacao = (dia - 1) % M.ESTACAO == 0 and dia > 1      # (o conserto da fase 3) a alcunha ruim de um ano sai na virada da semana
    for med, d in TD.MEDIDAS.items():
        vals = {pid: valor_medida(E, pid, med) for pid, p in E['gente'].items() if isinstance(p, dict) and p.get('estado') == 'vivo'}
        vals = {k: v for k, v in vals.items() if v > 0}
        velho = ((E.get('mundo') or {}).get('medidas') or {}).get(med) or {}
        reg = dict(valores=vals, lider=velho.get('lider'), desde=velho.get('desde'))
        if fim_estacao and vals:
            top = max(vals, key=lambda k: (vals[k], k))
            if top != velho.get('lider'):
                reg.update(lider=top, desde=dia)
                txt = f"dizem que {E['gente'][top]['nome']} é agora {d['sinal']} ({d['nome']}: {vals[top]})"
                ef += noticias.nova(E, E['gente'][top]['lugar'], txt, 1, ('medida', med), ja=ef)
        if reg != velho: ef.append(['mundo', 'medidas', med, 'poe', reg])
    if ef: estado.aplica(E, 'medida', ef, texto='as medidas do mundo (a semana)' + (' e o sinal da estação' if fim_estacao else '') + (' (e as alcunhas ruins de um ano saem)' if any(x[2] == 'alcunha' for x in ef) else ''))


# ---------- a ficha de luta (pessoas.ficha chama) ----------
def ficha(F, p):
    """(o gancho do pessoas.ficha) o que os dons, a jura, os vícios e os dons de feito põem na ficha de luta: F['dons'] (o que a luta lê) e o que é fixo (o Fôlego de Mula, a pele do
    Couro de Bigorna, o Punho de Malho, a arma da própria forja). Quem não tem nada disto: a ficha de antes, igual."""
    k = raro(p); fs = feitos(p); j = jura(p); vc = vicios(p)
    if not (k or fs or j or vc or p.get('sinal')): return
    d = dict(raro=k, visto=visto(p), raro_n=raro_n(p), jura=j, feitos=fs, vicios=vc)
    for x in ('osso_dia', 'voz_dia', 'maos_dia', 'sinal', 'salvo_dia'):
        if p.get(x): d[x] = p[x]
    F['dons'] = d
    if k == 'folego_mula': F['folmax'] += TD.FOLEGO_MULA; F['fol'] = F['folmax']
    if k == 'couro_bigorna':
        corpo = dict(tipo='corpo', cat=0, nome=f"a pele de {p['nome']}", dur=[1, 1], efeitos=[dict(chave='nao_quebra')])
        mat = T.MATERIAIS['couro']; nuas = list(F.get('nuas') or [])
        for parte in nuas: F['partes'][parte] = dict(nome='a pele (couro Comum)', cat=0, material='couro', rd=T.RD[0] * mat['rd'], item=corpo)
        if nuas: F['nuas'] = []; F['fontes'].append(dict(item=corpo, efeitos={'nao_quebra': True}))
    if 'mao_que_fez' in fs and p.get('id'):                # (a arma da própria forja: o luta.py soma +2 no acerto, no teto de +8)
        for w in (F.get('arma'), F.get('arma2')):
            it = (w or {}).get('item') if isinstance((w or {}).get('item'), dict) else None
            if it and it.get('feito_por') == p['id']: w['propria'] = True


# ---------- O QUE A LUTA DEVOLVE AO ESTADO (ato.luta_fecha chama, num evento só com a luta) ----------
def magia_da_luta(S, f):
    """(a equipe, acertos) CRESCE PELO QUE FAZ: (a tradição em que ele mais lançou nesta luta, em quantas rodadas lançou), ou (None, 0)"""
    d = {t: rs for t, rs in (f.get('lancou_r') or {}).items() if rs}; return (max(d, key=lambda t: (len(d[t]), t)), len({r for rs in d.values() for r in rs})) if d else (None, 0)


def _caminho_luta(S, f):
    import nivel as NV
    t, n = magia_da_luta(S, f)
    if t and 2 * n >= (S.get('r') or 1): return t            # (a equipe, acertos) quem lançou em metade das rodadas, ou mais, lutou de magia: o caminho é o da tradição (era sempre o da arma, e o cajado é maça: quem vencia de feitiço crescia no braço)
    w = f.get('arma') or {}; it = S['itens'].get(w.get('item')) if isinstance(w.get('item'), str) else w.get('item')
    return NV.caminho_da_arma((it or {}).get('familia') or (it or {}).get('forma'))


def _vivos_do_lado(S, f): return [o for o in S['L'] if o['lado'] == f['lado']]


def volta(E, S, f, pid, ja=()):
    """O QUE A LUTA DEVOLVE DOS DONS E DO NÍVEL (9.4; num evento só com a luta): a experiência de quem feriu um inimigo vencido; o cansaço do Peso; a fuga que conta (o pé, a alcunha
    da terceira fuga vista); a jura quebrada; o Osso Duro do dia; os usos dos dons de feito; o dom que se mostrou; as contas do dom desperto; as feridas graves vividas (a medida);
    os feitos primeiros da luta. Devolve (os efeitos, as linhas da mesa)."""
    import nivel as NV
    p = E['gente'][pid]; ef = []; L = []; dia = E['relogio']['dia']; morto = f['estado'] == 'morto'; ja = list(ja)
    if morto: return ef, L
    lado = f['lado']; dureza = (S.get('dureza') or {}).get(lado, 0); venceu = S.get('fim') == lado
    inimigos = [e for e in S['L'] if e['lado'] != lado]
    # a EXPERIÊNCIA: cada inimigo vencido (caiu, morreu, fugiu, rendeu-se) que ele feriu
    vencidos = [e for e in inimigos if e['estado'] in ('caido', 'morto', 'fugiu', 'rendido') and f['nome'] in (e.get('feriram') or [])]
    niveis = [NV.nivel_vencido(e, f) for e in vencidos]; x = []
    if niveis: tr = magia_da_luta(S, f)[0]; x = NV.feito(E, pid, niveis, _caminho_luta(S, f), 'a luta', ja=ja + ef, mais=(T.TRADICOES[tr],) if tr else ()); ef += x      # (a frase dela sai com a do feito primeiro, abaixo)
    if p.get('jogador') and not x and not S.get('duelo') and (niveis or venceu and inimigos): L += [y for y in [NV.sem_xp(E, p, niveis)] if y]      # (o jogador de guerra) por que não veio
    # o PESO DA MÃO: +1 de cansaço por peso que havia no fim
    if f.get('peso'): ef.append(['pessoa', pid, 'cansaco', 'soma', int(f['peso'])])
    # (o conserto da fase 3, 7.9) AS ALCUNHAS DA LUTA: o dono de uma frente e o dragão mortos por ele (boas); alguém da guarda morto por ele (ruim); o Peito de Carvalho rendido (ruim)
    ef += _alcunhas_da_luta(E, S, f, pid, inimigos, ja + ef)
    # a JURA quebrada na luta (a ordem confirmada): quem viu lembra
    if f.get('jura_quebrou') and jura(p):
        viram = [o.get('id') for o in S['L'] if o.get('id') and o.get('id') != pid]
        ef += quebra(E, pid, f"na luta: {f['jura_quebrou']}", viram=viram, ja=ja + ef)
    # o OSSO DURO do dia; os usos dos dons de feito; o sangue quente que apagou (o cansaço)
    if f.get('osso_usou'): ef.append(['pessoa', pid, 'marca.osso', 'poe', dia])
    for k, campo in (('ferro_nao_matou', 'ferro_usou'), ('voz_dobra', 'voz_usos'), ('maos_puxam', 'maos_usos')):
        for _ in range(int(f.get(campo) or 0)): ef += gasta(E, pid, k, ja=ja + ef)
    if f.get('sq_cansa'): ef.append(['pessoa', pid, 'cansaco', 'soma', int(f['sq_cansa'])])
    # o dom raro que se mostrou (decidiu ou agiu)
    k = raro(p)
    if k and f.get('raro_fez') and not visto(p) and not any(x[:3] == ['pessoa', pid, 'marca.raro_visto'] for x in ja + ef):
        ef.append(['pessoa', pid, 'marca.raro_visto', 'poe', dia]); L.append(f"há alguma coisa em {p['nome']}: {nome_raro(k)} ({TD.RAROS[k]['faz']})")
    # A FUGA QUE CONTA: saiu da luta ou fugiu pela moral, de uma luta em que corria perigo; uma por dia
    perigo = any(NV.nivel_vencido(e, f) * 3 >= 2 * max(1, f.get('nivel') or 1) for e in inimigos) or f['pv'] < f['pvmax'] * 0.5
    if f['estado'] in ('saiu', 'fugiu') and perigo: ef += fuga_conta(E, pid, dureza, vista=True, ja=ja + ef)
    # as feridas graves vividas (a medida das feridas; o Osso Duro desperto)
    graves = sum(1 for _, g in f['feridas'][f.get('feridas_antes', 0):] if g)
    if graves:
        ef.append(['pessoa', pid, 'marca.graves', 'poe', (_m(p).get('graves') or 0) + graves])
        ef += desperta(E, pid, 'grave', graves, ja=ja + ef)
    # AS CONTAS DO DOM DESPERTO (só em quem não tem dom raro)
    if not k:
        if f.get('tecnicas'): ef += desperta(E, pid, 'tecnica', int(f['tecnicas']), dureza, ja=ja + ef)
        if f.get('levou'): ef += desperta(E, pid, 'levou', int(f['levou']), dureza, ja=ja + ef)
        if f['estado'] == 'pe': ef += desperta(E, pid, 'firme', 1, dureza, ja=ja + ef)
        if S.get('surpresa') == lado: ef += desperta(E, pid, 'surpresa', 1, ja=ja + ef)
        if venceu and 'escuro' in (S.get('tempo') or []): ef += desperta(E, pid, 'escuro', 1, ja=ja + ef)
        if venceu and S['r'] >= 6: ef += desperta(E, pid, 'longa', 1, ja=ja + ef)
        if venceu and f['estado'] == 'pe' and f['pv'] < f['pvmax'] * 0.25: ef += desperta(E, pid, 'quase', 1, ja=ja + ef)
        meus = _vivos_do_lado(S, f)
        if venceu and len(meus) >= 3 and all(o['estado'] == 'pe' for o in meus): ef += desperta(E, pid, 'tropa', 1, ja=ja + ef)
    a = acordou(E, pid, ef)
    if a: L.append(a)
    # OS FEITOS PRIMEIROS DA LUTA
    ef_f = _feitos_da_luta(E, S, f, pid, inimigos, ja + ef); ef += ef_f
    if p.get('jogador') and any(isinstance(y, list) and y[:3] == ['pessoa', pid, 'experiencia'] for y in x + ef_f): L.insert(0, NV.diz_subida(E, pid, x + ef_f))      # (a conferência do Dia 59) UMA frase sobre toda a experiência da luta (a do vencido e a do feito primeiro); diz_subida: o acordou já saiu
    t = mudou(E, pid, ef_f)
    if t: L.append(t)
    return ef, [x for x in L if x]


def _alcunhas_da_luta(E, S, f, pid, inimigos, ja):
    """(o conserto da fase 3, DESENHO 7.9) as alcunhas que a luta faz nascer, no evento dela (cada uma com a notícia): quem ele matou (o último golpe é o dele) e era dono de uma
    frente viva (Mata-NOME) ou dragão (Mata-Serpe); quem ele matou e era da guarda (o Matador da Guarda, ruim); ele mesmo rendido com o Peito de Carvalho (o que se Rendeu, ruim,
    e −2 na memória de quem viu). O chefe de masmorra morto é da masmorra.acerta. (A conferência do Dia 59) o dono que é bicho: a frente de dono "esp:BICHO@LUGAR" (os sumiços,
    o nêmesis bicho), com o bicho morto por ele no lugar da luta. Devolve os efeitos"""
    import estado, frentes, gente
    p = E['gente'][pid]; ef = []; onde = estado.onde(E, pid)
    donos = {fr.get('dono') for fr in frentes.ativas(E).values()} if frentes.tem(E) else set()
    for e in inimigos:
        if e['estado'] != 'morto' or e.get('agressor') != f['nome']: continue
        q = E['gente'].get(e.get('id')) if isinstance(e.get('id'), str) else None
        if str(e.get('bicho') or '').startswith('dragão'): ef += alcunha(E, pid, 'dragao', onde, ja=list(ja) + ef, texto=f"{p['nome']} matou {e['nome']}")
        elif isinstance(q, dict) and e.get('id') in donos: ef += alcunha(E, pid, 'frente', onde, ja=list(ja) + ef, texto=f"{p['nome']} matou {q['nome']}", alvo=q['nome'].split()[0])
        elif isinstance(e.get('bicho'), str) and f"esp:{e['bicho']}@{onde}" in donos:
            ef += alcunha(E, pid, 'frente', onde, ja=list(ja) + ef, texto=f"{p['nome']} matou {e['nome']}", alvo=alvo_mata(e['bicho'], (estado.especie(e['bicho']) or {}).get('nome') or e['bicho']))
        elif isinstance(q, dict) and q.get('papel') == 'guarda': ef += alcunha(E, pid, 'guarda', onde, ja=list(ja) + ef, texto=f"{p['nome']} matou {q['nome']}, da guarda")
    if f['estado'] == 'rendido' and raro(p) == 'peito_carvalho':          # o fardo do Peito de Carvalho: quem se rende paga a alcunha ruim e −2 na opinião de quem viu
        lembram = []
        for o in S['L']:
            q = o.get('id'); x = gente.lembra(E, q, pid, 'viu render-se quem tem peito de carvalho', -2) if isinstance(q, str) and q != pid and E['gente'].get(q, {}).get('estado') == 'vivo' else []
            ef += x; lembram += [q] if x else []
        ef += alcunha(E, pid, 'rendeu', onde, ja=list(ja) + ef, texto=f"{p['nome']} se rendeu", viram=lembram)      # (o conserto E) quem viu não ouve falar
    return ef


def fuga_conta(E, pid, dureza=0, vista=True, ja=()):
    """A FUGA QUE CONTA (7.5): uma por dia. O Pé que Cresce soma (e se mostra); a conta do pé desperto (de lutas de dureza 4 ou mais); a terceira fuga VISTA dá a alcunha ruim
    ("o Pé-de-Vento"). Devolve os efeitos."""
    p = E['gente'][pid]; dia = E['relogio']['dia']; ef = []
    if _m(p).get('fuga_dia') == dia or any(x[:3] == ['pessoa', pid, 'marca.fuga_dia'] for x in ja if isinstance(x, list)): return []
    ef.append(['pessoa', pid, 'marca.fuga_dia', 'poe', dia])
    if raro(p) == 'pe_ligeiro':
        ef.append(['pessoa', pid, 'marca.raro_n', 'poe', raro_n(p) + 1])
        if not visto(p): ef.append(['pessoa', pid, 'marca.raro_visto', 'poe', dia])
    else: ef += desperta(E, pid, 'fuga', 1, dureza, ja=list(ja) + ef)
    if vista:
        n = (_m(p).get('fugas') or 0) + 1; ef.append(['pessoa', pid, 'marca.fugas', 'poe', n])
        if n == TD.PE_ALCUNHA: ef += alcunha(E, pid, 'fuga', p['lugar'], ja=list(ja) + ef, texto=f"{p['nome']} fugiu de novo")
    return ef


def _feitos_da_luta(E, S, f, pid, inimigos, ja):
    """os feitos primeiros que a luta pode fechar (só os que valem neste mundo e estão abertos)"""
    import nivel as NV
    ef = []; lado = f['lado']; meus = [o for o in S['L'] if o['lado'] == lado]; vivo = f['estado'] != 'morto'
    if not vivo: return ef
    def tenta(k):
        nonlocal ef
        if feito_aberto(E, k): ef += feito(E, pid, k, ja=list(ja) + ef)
    arma = f.get('arma') or {}; it = S['itens'].get(arma.get('item')) if isinstance(arma.get('item'), str) else arma.get('item')
    mortos = [e for e in inimigos if e['estado'] == 'morto' and f['nome'] in (e.get('feriram') or [])]
    if len(meus) == 1 and any(e.get('bicho') and (e.get('cat_corpo') or 0) >= 2 for e in mortos) and (it or {}).get('feito_por') == pid: tenta('mao_que_fez')
    if any(NV.conjunto(e) >= NV.conjunto(f) + 2 and e['nome'] in (f.get('feriram') or []) for e in inimigos): tenta('ferro_nao_matou')      # (o conserto) quem o feriu tinha o conjunto duas acima
    if len(inimigos) >= 3 and all(e['estado'] == 'rendido' for e in inimigos) and (any(f['nome'] in (e.get('feriram') or []) for e in inimigos) or f.get('voz_usos')): tenta('voz_dobra')      # (o conserto) foi ele que os dobrou
    if (it or {}).get('familia') == 'punho' or arma.get('nome') == 'as mãos':
        if any(e['estado'] != 'pe' and f['nome'] in (e.get('feriram') or []) and (e.get('arma') or {}).get('cat', 0) >= 2 and not e.get('bicho') for e in inimigos): tenta('punho_malho')
    if any(str(e.get('bicho') or '').startswith(('dragão', 'verme-do')) and f['nome'] in (e.get('feriram') or []) for e in inimigos): tenta('lambido_fogo')
    if (f.get('firmou') or 0):
        p = E['gente'][pid]; fm = _m(p).get('firmou'); n = (fm[1] if isinstance(fm, list) and fm[0] == E['relogio']['dia'] else 0) + f['firmou']
        ef.append(['pessoa', pid, 'marca.firmou', 'poe', [E['relogio']['dia'], n]])
        if n >= 3: tenta('maos_puxam')
    return ef


# ---------- A ENTRADA DA FASE 3 e a gente do mundo (7.10, 9.5) ----------
def da_vida(E, pid, p=None):
    """OS VÍCIOS, AS ALCUNHAS E A JURA QUE A VIDA EXPLICA (a função da semente; o gera e a entrada da fase 3): quem tem Treinado nasce com um vício por caminho, até 3 (pela semente,
    se passam das vagas); as Lendas, 1 ou 2 alcunhas da crônica; os veteranos, uma, metade das vezes; os que lutam, a jura em 1 de cada 100. Devolve {vicios, alcunhas, jura}"""
    import estado, rivais
    p = p if p is not None else E['gente'][pid]; r = estado.sorte_fixa(E, f'dons_vida|{pid}'); out = {}
    dv = devidos(p)
    if dv:
        r.shuffle(dv); out['vicios'] = sorted(dv[:vagas(p)])
    if p.get('rival') and isinstance(p.get('nivel'), int):
        fx = rivais.faixa(p)
        feito_txt = _feito_da_cronica(E, p)
        if fx == 'Lenda': out['alcunhas'] = [alcunha_de_lenda(feito_txt, r)] + ([r.choice(TD.VETERANOS)] if r.random() < 0.5 else [])
        elif fx == 'veterano' and r.random() < TD.ALCUNHA_VETERANO: out['alcunhas'] = [r.choice(TD.VETERANOS)]
    if _vive_da_luta(p) and r.random() < TD.JURA_GENTE:
        out['jura'] = r.choice(['mao_certa', 'corpo_pedra', 'ultima_guarda', 'nome_calado'])
    return out


def _feito_da_cronica(E, p):
    """o feito que a crônica conta da Lenda (a linha com o nome dela), ou ''"""
    for c in (E.get('mundo') or {}).get('cronica') or []:
        if isinstance(c, dict) and p['nome'] in (c.get('texto') or '') and 'lenda' in (c.get('tags') or []): return c['texto']
    return ''


def efeitos_da_vida(E, pid, dia=None):
    """os efeitos que dão à pessoa o que a vida explica (vícios, alcunhas, jura): o gera e a entrada"""
    p = E['gente'][pid]; v = da_vida(E, pid, p); ef = []; dia = dia if dia is not None else E['relogio']['dia']
    if v.get('vicios') and not vicios(p): ef.append(['pessoa', pid, 'vicio', 'poe', v['vicios']])
    if v.get('alcunhas') and not alcunhas(p):
        for nm in v['alcunhas']: ef.append(['pessoa', pid, 'alcunha', 'junta', dict(nome=nm, boa=True, dia=dia, tipo='cronica')])
    if v.get('jura') and not p.get('juramento'): ef.append(['pessoa', pid, 'juramento', 'poe', dict(chave=v['jura'], dia=dia, onde=p['lugar'])])
    return ef


def entrada(E):
    """(DESENHO 9.5 e 11) A ENTRADA DA FASE 3 no mundo que já existe: a gente viva recebe, pela semente, os vícios e as alcunhas (e a jura, em 1 de cada 100 dos que lutam), e todos
    começam com experiência 0 no nível que têm (o campo ausente vale 0: o que já fizeram não conta para trás). O personagem recebe o vício do caminho em que é Treinado (a forja, se é o
    de Ferord), nas vagas. Os feitos primeiros que a crônica fecha entram em mundo.feitos (o morto que o fez primeiro) e na crônica. O dom raro de quem existe vem no evento "talento"
    (talento_ef)."""
    ef = []
    for pid, p in sorted(E['gente'].items()):
        if not isinstance(p, dict) or p.get('estado') != 'vivo': continue
        if p.get('jogador'):
            dv = devidos(p)
            if dv and not vicios(p): ef.append(['pessoa', pid, 'vicio', 'poe', sorted(dv)[:vagas(p)]])
            continue
        ef += efeitos_da_vida(E, pid)
    return ef + feitos_da_cronica(E)


def feitos_da_cronica(E):
    """OS FEITOS PRIMEIROS QUE A CRÔNICA FECHA (1 ou 2, pela semente): o morto que o fez primeiro, num ano da história, e a linha da crônica que o conta. O gera e a entrada da
    fase 3 chamam; um feito que já está em mundo.feitos não se fecha de novo (rodar duas vezes não muda nada). O acaso é da semente (não anda o do gerador)."""
    import nomes, random as _r
    sem = E['relogio']['semente']; W = E.get('mundo') or {}; ef = []
    if not W.get('meta'): return ef
    usados = [g.get('nome') for g in E['gente'].values() if isinstance(g, dict)] + [x.get('nome') for c in (W.get('casas') or {}).values() if isinstance(c, dict) for x in c.get('ramo') or [] if isinstance(x, dict)]
    r = _r.Random(f'feitos_mortos|{sem}'); N = nomes.Nomes(r, usados=[u for u in usados if isinstance(u, str)]); ano0 = (W.get('meta') or {}).get('ano0', 0)
    for k in TD.feitos_cronica(sem):
        morto = N.gente('humano'); ano = ano0 - r.randint(20, 300)
        if k in (W.get('feitos') or {}): continue
        ef.append(['mundo', 'feitos', k, 'poe', dict(quem=None, morto=morto, ano=ano, cronica=True)])
        ef.append(['mundo', 'cronica', 'junta', dict(ano=ano, texto=f"{morto} foi o primeiro do mundo a {TD.FEITOS[k]['o_que']}: o que vier depois dele não ganha o dom", onde=None, tags=['feito'])])
    return ef


# ---------- ler o dom (o feitiço `ler`, o clérigo) ----------
def ler(E, pid):
    """os efeitos que mostram o dom raro escondido (quem o leu viu)"""
    p = E['gente'][pid]
    return [['pessoa', pid, 'marca.raro_visto', 'poe', E['relogio']['dia']]] if raro(p) and not visto(p) else []


# ---------- a mesa ----------
def linha(E, pid):
    """A LINHA DOS DONS (a MESA, em "Você"): o dom que já se mostrou (com o contador dos que crescem), os dons de feito, a jura, as alcunhas, os vícios"""
    p = E['gente'][pid]; L = []
    k = raro_visto(p)
    if k:
        t = f"DOM: {nome_raro(k)} ({TD.RAROS[k]['faz']}; o fardo: {TD.RAROS[k]['fardo']})"
        if k == 'sangue_largo': t += f" · +{raro_n(p)} de {TD.SANGUE_TETO}"
        if k == 'pe_ligeiro': c, te, lv, es = TD.pe_degrau(raro_n(p)); t += f" · {raro_n(p)} fugas que contam: +{c} casa{'s' if c > 1 else ''} no recuo, +{te} no teste de fuga" + (f", o golpe livre contra você {lv}" if lv else '') + (', e o salteador a pé não o alcança' if es else '')
        if k == 'fome_crescer':
            d = _m(p).get('desejo'); t += (f" · o desejo: {d.get('frase')} ({d.get('caminho')})" if isinstance(d, dict) and d.get('caminho') and not d.get('apagou') else ' · sem desejo declarado (`dons.py desejo CAMINHO "a frase"`)')
        L.append(t)
    for x in feitos(p): L.append(f"DOM DE FEITO: {nome_feito(x)} ({TD.FEITOS[x]['faz']})")
    j = jura(p)
    if j: L.append(f"JURA: {nome_jura(j)} ({TD.JURAS[j]['da']}; o preço: {TD.JURAS[j]['preco']})")
    al = alcunhas(p)
    if al: L.append('ALCUNHAS: ' + ', '.join(a['nome'] + ('' if a.get('boa') else ' (ruim)') for a in al) + (' (a boa se recusa: `dons.py alcunha tira NOME`)' if any(a.get('boa') for a in al) and p.get('jogador') else ''))
    L += __import__('nome_lamina').linha_titulo(E, pid)      # (a equipe, nome) o título que vale, com o que dá e o que custa
    vc = vicios(p); dv = devidos(p)
    if vc or dv: L.append('VÍCIOS DE OFÍCIO (' + f"{len(vc)} de {vagas(p)} vagas): " + (', '.join(f"{nome_vicio(x)}: {TD.VICIOS[TD.VICIO_DE[x]]['faz']}" for x in vc) or 'nenhum') + (f" · por pôr: {', '.join(nome_vicio(x) for x in dv if x not in vc)} (`dons.py vicio {','.join((vc + [x for x in dv if x not in vc])[:vagas(p)])}`)" if [x for x in dv if x not in vc] and len(vc) < vagas(p) else ''))
    for med, d in TD.MEDIDAS.items():
        if sinal(E, pid, med): L.append(f"O SINAL: {d['sinal']} ({d['faz']})")
    return L


def voce(E):
    import estado
    pid = estado.eu(E)
    if not pid or E['gente'][pid].get('estado') != 'vivo': return []
    return linha(E, pid)


def so_mestre(E, todos=False, pistas=False):
    """o SÓ O MESTRE: os feitos primeiros que valem neste mundo ("(aberto)" nos abertos, e o dono dos fechados), os dons raros escondidos de quem está com o personagem, o líder de cada
    medida. `todos` (o conserto da fase 3): todo vivo com dom raro, com o dom, se está escondido e onde está (a lista do evento talento não depende da nota do turno). `pistas` (a
    conferência do Dia 59; o `dons.py mestre` as pede): o que pede cada aberto ("o primeiro a ..."), o que pediam os feitos já fechados, e a pista de cada dom raro, para o Mestre usar
    como boato (o feito que falta anda como pista, nunca como lista: DESENHO 7.5 e 7.10). A MESA leva só os nomes, com a dica do comando (o conserto E: a MESA cabe no teto de 8.000
    bytes do provas_caca, e a MESA e o RETOMAR do robô, nos 22 KB do provas_ano)"""
    import estado
    sem = E['relogio']['semente']; vale = TD.feitos_vale(sem); fm = feitos_mundo(E)
    dono = lambda k: f" (de {E['gente'].get(fm[k].get('quem'), {}).get('nome') or fm[k].get('morto') or 'a crônica'})"
    if pistas: out = ['os feitos primeiros deste mundo (a semente): ' + '; '.join(TD.FEITOS[k]['dom'] + (dono(k) if k in fm else f", o primeiro a {TD.FEITOS[k]['o_que']} (aberto)") for k in vale)]      # (a conferência do Dia 59) o "o primeiro a ..." de cada aberto
    else: out = ['os feitos primeiros ainda abertos neste mundo: ' + ', '.join(TD.FEITOS[k]['dom'] for k in vale if k not in fm) + ' (o que cada um pede: `dons.py mestre`)'] if any(k not in fm for k in vale) else []      # (o Dia 310: a MESA cresceu) os já feitos saem no comando; (o conserto E) a MESA: os nomes, como antes do D2, e a dica; o "o primeiro a ..." só no comando
    fechados = [k for k in vale if k in fm]
    if pistas and fechados: out.append('o que pediam os feitos primeiros já fechados: ' + '; '.join(f"{TD.FEITOS[k]['dom']}, o primeiro a {TD.FEITOS[k]['o_que']}{dono(k)}" for k in fechados))
    if todos:
        rs = [f"{p['nome']} [{k_}]: {nome_raro(raro(p))}" + ('' if visto(p) else ' (escondido)') + f", {estado.em(E, estado.onde(E, k_))}" for k_, p in sorted(E['gente'].items())
              if isinstance(p, dict) and p.get('estado') == 'vivo' and raro(p)]
        out.append(f'os dons raros da gente viva ({len(rs)}): ' + ('; '.join(rs) or 'nenhum'))
    pid = estado.eu(E); ja = bool(pid) and not todos and not pistas and __import__('explica').sabe(E, pid, 'mestre')      # (as pequenas coisas) os feitos abertos e o líder de cada medida, lidos uma vez, ficam no comando
    if ja: out = []
    if pid:
        aqui = estado.onde(E, pid)
        raros = [f"{p['nome']}: {nome_raro(raro(p))}" + ('' if visto(p) else ' (escondido)') for k_, p in E['gente'].items() if isinstance(p, dict) and p.get('estado') == 'vivo' and raro(p) and (k_ == pid or estado.onde(E, k_) == aqui)]
        if raros: out.append('dons raros aqui: ' + ', '.join(raros))
        mk = _m(E['gente'][pid]).get('desperta')
        if mk: out.append('a conta do dom desperto do personagem: ' + ', '.join(f"{c} {n}" for c, n in mk.items()))
    for med, d in TD.MEDIDAS.items():
        l = lider(E, med)
        if l and (not ja or l == pid): out.append(f"{d['sinal']} ({d['nome']}): {E['gente'].get(l, {}).get('nome', l)}")
    if pistas: out += ['as pistas do dom desperto (o Mestre as usa como boato, uma de cada vez: nunca a lista):'] + [f"- {d['nome']}: {d['pista']}" for k, d in TD.RAROS.items() if d.get('pista')]
    return out


def punho(p):
    """(o Punho de Malho) a categoria da maça que as mãos valem (a da melhor peça que veste, até Rara), ou None"""
    if 'punho_malho' not in feitos(p): return None
    eq = p.get('equip') or {}
    return min(TD.PUNHO_ATE, max([x.get('cat', 0) for x in [eq.get('escudo')] + list(eq.get('armaduras') or []) if isinstance(x, dict)] + [0]))


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit()
    if a[0] == 'juras':
        for k, d in TD.JURAS.items(): print(f"- {k}: {d['nome']}: {d['da']}. O preço: {d['preco']}.")
        sys.exit()
    import estado, ato
    op = dict(x.split('=', 1) for x in a if '=' in x); pos = [x for x in a if '=' not in x]
    pos = __import__('sombra').palavras('dons', pos, op) if pos else sys.exit(__doc__)      # (o que sobra) a palavra e a opção que o comando não conhece recusam aqui: tabelas_palavras.py
    E = estado.carrega(); pid = op.get('quem') or estado.eu(E) or sys.exit(estado.falta_pessoa(None))
    if pid not in E['gente']: sys.exit(f'não há a pessoa "{pid}"')
    if pos[0] == 'ver' and __import__('nome_lamina').diz_boato(E, sempre=True): print('O QUE SE CONTA: ' + __import__('nome_lamina').diz_boato(E, sempre=True))      # (a equipe, nome) o boato deste mês
    if pos[0] == 'ver': print('\n'.join(linha(E, pid)) or f"{E['gente'][pid]['nome']} não sabe de dom, jura, alcunha nem vício em si."); sys.exit()
    if pos[0] == 'mestre': print('\n'.join(so_mestre(E, todos='todos' in pos[1:], pistas=True))); sys.exit()
    if pos[0] == 'jura' and len(pos) == 2: out = jura_faz(E, pid, pos[1], op.get('testemunha'))
    elif pos[0] == 'desfaz': out = desfaz(E, pid, f"nucleo={op['nucleo']}" if op.get('nucleo') else ' '.join(pos[1:]))
    elif pos[0] == 'vicio' and len(pos) == 2: out = vicio(E, pid, pos[1].split(','))
    elif pos[0] == 'vicio': sys.exit(f"diga os que ficam postos: `dons.py vicio CHAVE[,CHAVE...]` (os que {E['gente'][pid]['nome']} pode ter: {', '.join(devidos(E['gente'][pid])) or 'nenhum ainda: o vício vem com a mão de Treinado'}; {vagas(E['gente'][pid])} vagas). Nada mudou.")      # (a equipe, acertos)
    elif pos[:2] == ['alcunha', 'tira'] and len(pos) == 3: out = tira(E, pid, pos[2])
    elif pos[0] == 'titulo' and len(pos) >= 2: out = __import__('nome_lamina').troca(E, pid, ' '.join(pos[1:]))      # (a equipe, nome)
    elif pos[0] == 'desejo' and len(pos) == 3: out = desejo(E, pid, pos[1], pos[2])
    elif pos[0] == 'talento': out = talento(E)
    else: print(__doc__); sys.exit()
    estado.grava(E); print(out); print(ato.ultima_linha(E, pid))

