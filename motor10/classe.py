#!/usr/bin/env python3
"""classe.py — MOTOR 10, A PARTE 2, FASE 4: AS CLASSES (o contrato: projeto/etapa_efeitos/DESENHO.md, seção 8; as fichas inteiras no desenho/D5_classes.md; os números e o
gerador no tabelas_classes.py; o capítulo 32). (O classe.py da raiz da pasta é do Ferir: este é o do Motor 10.)

Uma CLASSE não se escolhe num menu: o MUNDO RECONHECE. Quando as chaves fecham (o número: a mão; o feito: o trabalho visto, o exame, a prova, o feito do mundo, a medida, o
legado, o feito torto; e, da Épica para cima, o segredo), o `reconhece` (no fim de cada ato) abre a OFERTA: a caixa e uma pergunta do turno, dizendo o que dá, o que custa e o que
se deixa. NADA ENTRA SEM O "ACEITO" (`classe.py aceita PID CHAVE aceito`). Uma classe por vez (a segunda, só da Rara Plena para cima, com o tributo); a nova na mesma linha (uma
mãe em comum) guarda as assinaturas da velha; fora da linha, elas viram habilidades comuns (no Perito, ocupando vaga). A classe sobe em três degraus (Recebida, Firmada, Plena);
o voto quebrado APAGA a classe (as assinaturas dormem) por 28 dias: a penitência (um feito de dureza 4 a serviço do voto) acende um degrau abaixo; sem ela, perde e fecha.
As classes geradas (perto de mil) não se gravam: são função da semente e da crônica (o tabelas_classes.gera). O mundo guarda só o que mudou (mundo.classes) e os 12 feitos tortos.

Uso (o personagem, ou quem=ID; os do Mestre dizem o PID):
  python3 classe.py ver [CHAVE]                  a classe de quem joga (a linha, o degrau, o que falta); com CHAVE, a ficha de uma classe (do núcleo ou gerada)
  python3 classe.py reconhece [PID]              o mundo olha a pessoa (o fim do ato já chama): abre a oferta (o jogador) ou a toma (a gente)
  python3 classe.py aceita PID CHAVE aceito [voto=V]     o "aceito" do jogador, lido do código dele (sem a palavra, nada entra)
  python3 classe.py recusa PID CHAVE             a oferta recusada (volta no prazo da raridade; a secreta e a Lendária, não)
  python3 classe.py exame PID CHAVE QUEM [item=IID] [como="..."]   o exame da Incomum diante de quem tem a mão de Mestre (paga um bloco de salário)
  python3 classe.py prova PID CHAVE [item=IID] [passou|falhou]     a prova da Rara (uma vez só; a chance antes): a rolada, a da luta (declara) ou a do Mestre
  python3 classe.py degrau PID                   o degrau seguinte (Firmada, Plena), se as assinaturas e o feito pedem
  python3 classe.py quebra PID "motivo"          SÓ O MESTRE: o voto quebrado que o script não vê (a classe apaga)
  python3 classe.py penitencia PID               SÓ O MESTRE: o feito de dureza 4 a serviço do voto (acende um degrau abaixo)
  python3 classe.py licao PID MESTRE CHAVE       o segredo pela lição (10 blocos juntos; o mestre tem a classe ou a mão de Mestre na mãe, e o estima)
  python3 classe.py estuda PID IID               o segredo pelo escrito (30 blocos; o escrito com classe=CHAVE)
  python3 classe.py torto PID T                  SÓ O MESTRE: o feito torto feito (um dos 12 deste mundo)
  python3 classe.py unica PID CHAVE|MEDIDA       SÓ O MESTRE: o feito único feito (o caçador do único, o gravador do nome, o mata-serpe)
  python3 classe.py cadeia PID CHAVE [como="..."]  abre a cadeia da Lendária (a mão Lendária e o legado; o prazo em rolagem oculta)
  python3 classe.py cadeia PID obra IID LUGAR    a obra da cadeia (a peça Rara ou melhor da forja dele, de hoje ou de ontem)
  python3 classe.py segunda PID CHAVE aceito     o "aceito" da segunda classe (a oferta aberta para ela)
  python3 classe.py visto PID CONTA [N]          SÓ O MESTRE: o trabalho visto que o script não conta (guarda_dias, luta_lugar, negocio, foco, leva, rito)
  python3 classe.py mesa | mestre                as ofertas abertas, com a pergunta · o SÓ O MESTRE das classes
"""
import sys
import tabelas_classes as TC
import tabelas_habilidades as H
import tabelas_talento as TT
import tabelas_mundo as M
import estado


# ---------- o mundo: a semente, a crônica, a ficha ----------
def semente(E): return E['relogio']['semente']
def cronica(E): return TC.cronica_de((E.get('mundo') or {}).get('cronica') or ())
def rec(E, chave): return estado._classe_rec(E, chave)
def existe(E, chave): return rec(E, chave) is not None
def _rar(r): return TC.RAR_N.get((r or {}).get('raridade'), -1)
def _m(p): return p.get('marca') if isinstance(p.get('marca'), dict) else {}
def _nome(E, chave): r = rec(E, chave); return r['nome'] if r else str(chave)
def _hoje(E): return E['relogio']['dia']
def _g(nome): return nome[:1].upper() + nome[1:]


def _slot(p, campo='classe'):
    x = p.get(campo)
    return x if isinstance(x, dict) and x.get('chave') else None


def _todas_de(p):
    """as classes da pessoa e as linhas delas (de onde uma assinatura pode ser)"""
    return estado._classes_de(p)


# ---------- AS CHAVES (8.2): a linguagem curta do tabelas_classes.COND ----------
def _mao(p, c):
    import talento
    return talento.mao_no(p, c)


def _visto_n(p, conta):
    v = TC.VISTO.get(conta) or {}; x = _m(p).get(v.get('marca') or f'visto_{conta}')
    return x if isinstance(x, (int, float)) and not isinstance(x, bool) else 0


def _noticia(E, pid):
    """o feito do mundo (a Épica): uma notícia com a pessoa nela (quem, a alcunha dela, ou o nome no texto), na janela ou de peso PESO_FEITO_EPICA"""
    p = E['gente'][pid]; nm = p.get('nome') or ''
    for x in ((E.get('mundo') or {}).get('noticias') or {}).values():
        if not isinstance(x, dict) or not (x.get('janela') or (x.get('peso') or 0) >= TC.PESO_FEITO_EPICA): continue
        if x.get('quem') == pid or (x.get('alcunha') or {}).get('quem') == pid or (nm and nm in (x.get('texto') or '')): return True
    return False


def segredo_aberto(E, pid, chave):
    """a chave SEGREDO (8.2): quem ensina (a lição) ou o escrito; lê só marca.segredo → (aberto, como)"""
    # TODO 12.7 a MISSÃO OCULTA: abre também por aqui (o lugar: o túmulo, a oficina velha; desenho/D6_missao_oculta.md)
    s = (_m(E['gente'][pid]).get('segredo') or {}).get(chave)
    return (True, s.get('como', '')) if isinstance(s, dict) else (False, '')


def _medida(E, pid, med):
    """o primeiro da medida no fim da estação (mundo.medidas) ou, no feito único, a marca do Mestre (marca.unica)"""
    if med in (_m(E['gente'][pid]).get('unica') or {}): return True
    if med in TC.FEITO_UNICO: return False
    import dons
    return dons.lider(E, med) == pid


def cond(E, pid, c, chave=None):
    """uma condição de chave (TC.COND) para esta pessoa (a chave da classe é o contexto do exame, da prova, do segredo e do legado)"""
    p = E['gente'][pid]; t = c[0]
    if t == 'mao': return _mao(p, c[1]) >= c[2]
    if t == 'mao_arma': return sum(1 for a in TC.ARMAS if _mao(p, a) >= c[2]) >= c[1]
    if t == 'ou': return cond(E, pid, c[1], chave) or cond(E, pid, c[2], chave)
    if t == 'e': return cond(E, pid, c[1], chave) and cond(E, pid, c[2], chave)
    if t == 'visto': return _visto_n(p, c[1]) >= c[2]
    if t == 'exame': return chave in (_m(p).get('exame') or {})
    if t == 'prova': return bool(((_m(p).get('ofertas') or {}).get(chave) or {}).get('prova'))
    if t == 'noticia': return _noticia(E, pid)
    if t == 'segredo': return segredo_aberto(E, pid, chave)[0]
    if t == 'classe':                                       # a linha: só pesa se a classe é a de agora (então pede o degrau)
        for cp in ('classe', 'classe2'):
            x = _slot(p, cp)
            if x and x['chave'] == c[1]: return (x.get('degrau') or 0) >= c[2]
        return True
    if t == 'tem':
        x = _slot(p)
        return bool(x and x['chave'] == c[1] and (x.get('degrau') or 0) >= c[2])
    if t == 'medida': return _medida(E, pid, c[1])
    if t == 'legado':                                       # a Lendária: a cadeia fechada (as 4 obras do mestre); abrir a cadeia pede o legado (o _tem_legado)
        ca = _m(p).get('cadeia')
        return isinstance(ca, dict) and ca.get('classe') == chave and ca.get('faltam') == 0
    if t == 'torto':
        return c[1] in (_m(p).get('torto') or {}) and c[1] in TC.tortos_vale(semente(E))
    return False


def _cond_diz(E, c):
    t = c[0]
    if t == 'mao': return f"a mão de {M.MAESTRIAS_DIZ.get(c[2], c[2]) if hasattr(M, 'MAESTRIAS_DIZ') else _maestria(c[2])} em {c[1]}"
    if t == 'mao_arma': return f"{'uma mão' if c[1] == 1 else f'{c[1]} mãos'} de arma no {_maestria(c[2])}"
    if t in ('ou', 'e'): return f"{_cond_diz(E, c[1])} {'ou' if t == 'ou' else 'e'} {_cond_diz(E, c[2])}"
    if t == 'visto': return f"{c[2]} {TC.VISTO[c[1]]['como']}"
    if t == 'exame': return 'o exame diante de quem tem a mão de Mestre'
    if t == 'prova': return 'a prova (uma vez só)'
    if t == 'noticia': return 'um feito do mundo (a notícia de peso, ou na janela)'
    if t == 'segredo': return 'o segredo (quem ensina, ou o escrito)'
    if t == 'classe': return f"{_nome(E, c[1])} {TC.DEGRAUS[c[2]]}, se é a de agora"
    if t == 'tem': return f"{_nome(E, c[1])} {TC.DEGRAUS[c[2]]}"
    if t == 'medida': return f"o primeiro da medida {c[1]}" if c[1] not in TC.FEITO_UNICO else TC.FEITO_UNICO[c[1]]['como']
    if t == 'legado': return 'o legado e as 4 obras do mestre (a cadeia)'
    if t == 'torto': return 'um feito torto'
    return str(c)


def _maestria(n):
    import tabelas as T
    return T.MAESTRIAS.get(n, str(n))


def chaves(E, pid, chave):
    """as chaves de uma classe para esta pessoa → dict(numero, feito, segredo (None: a classe não pede), falta: [o que falta, dito])"""
    r = rec(E, chave)
    if not r or not r.get('chaves'): return dict(numero=False, feito=False, segredo=None, falta=[(r or {}).get('abre') or 'não abre por chave'])
    ch = r['chaves']; falta = []
    num = all(cond(E, pid, c, chave) for c in ch['numero']); fe = all(cond(E, pid, c, chave) for c in ch['feito'])
    for c in tuple(ch['numero']) + tuple(ch['feito']):
        if not cond(E, pid, c, chave): falta.append(_cond_diz(E, c))
    sg = segredo_aberto(E, pid, chave)[0] if ch.get('segredo') else None
    if sg is False: falta.append('o segredo (quem ensina, ou o escrito)')
    return dict(numero=num, feito=fe, segredo=sg, falta=falta)


def _fecham(E, pid, chave):
    c = chaves(E, pid, chave)
    return c['numero'] and c['feito'] and c['segredo'] is not False


# ---------- o trabalho visto, o segredo (a lição e o escrito) ----------
def visto(E, pid, conta, n=1):
    """o efeito que soma o trabalho visto (a chave FEITO da Comum): marca.visto_CONTA (ou a marca que já existe: abates, graves)"""
    v = TC.VISTO.get(conta) or sys.exit(f'trabalho visto desconhecido: "{conta}" (os que há: {", ".join(TC.VISTO)})')
    return [['pessoa', pid, f"marca.{v['marca'] or f'visto_{conta}'}", 'soma', n]]


def _segredo_ef(E, pid, chave, como):
    s = dict(_m(E['gente'][pid]).get('segredo') or {}); s[chave] = dict(como=como, dia=_hoje(E))
    return [['pessoa', pid, 'marca.segredo', 'poe', s]]


def licao(E, pid, mestre, chave):
    """o SEGREDO pela lição: 10 blocos juntos (o estudo), com quem tem a classe (acesa) ou a mão de Mestre numa mãe dela, está no mesmo lugar e o estima (opinião 3 ou mais)"""
    import ato, gente
    p = E['gente'][pid]; o = E['gente'].get(mestre) or sys.exit(f'não há a pessoa "{mestre}"'); r = rec(E, chave) or sys.exit(f'não há a classe "{chave}"')
    if not (r.get('chaves') or {}).get('segredo'): sys.exit(f"{_g(r['nome'])} não pede segredo")
    if segredo_aberto(E, pid, chave)[0]: sys.exit(f"{p['nome']} já sabe o segredo de {r['nome']}")
    if o.get('estado') != 'vivo': sys.exit(f"{o['nome']} não ensina: morreu")
    if estado.onde(E, mestre) != estado.onde(E, pid): sys.exit(f"{o['nome']} não está onde {p['nome']} está")
    tem = any(_slot(o, c) and _slot(o, c)['chave'] == chave and not _slot(o, c).get('apagada') for c in ('classe', 'classe2'))
    if not tem and not any(_mao(o, c) >= 6 for c in r['maes']): sys.exit(f"{o['nome']} não tem {r['nome']} nem a mão de Mestre numa mãe dela ({', '.join(r['maes'])})")
    op = gente.opiniao(E, mestre, pid)[0]
    if op < TC.OPINIAO_SEGREDO: sys.exit(f"{o['nome']} não ensina o segredo a quem não estima (a opinião dele: {op}; pede {TC.OPINIAO_SEGREDO})")
    n = TC.SEGREDO_BLOCOS['licao']
    feitos, pq = ato.passa(E, pid, n, 'estudar', esforco='leve', com=(mestre,), texto=f"{p['nome']} aprende com {o['nome']} o segredo de {r['nome']}")
    if feitos < n: return f"A lição parou no bloco {feitos} de {n} ({pq}): o segredo não passou (recomeça inteira)."
    estado.aplica(E, 'estudar', _segredo_ef(E, pid, chave, f'licao:{mestre}'), onde=p['lugar'], quem=[pid, mestre], texto=f"{p['nome']} sabe agora o segredo de {r['nome']} (de {o['nome']})")
    return f"{p['nome']} aprendeu com {o['nome']} o segredo de {r['nome']} ({n} blocos)."


def estuda(E, pid, iid):
    """o SEGREDO pelo escrito: 30 blocos no escrito que guarda a classe (o escrito com classe=CHAVE, na mão dele)"""
    import ato
    p = E['gente'][pid]; it = E['itens']['itens'].get(iid) or sys.exit(f'não há o item "{iid}"')
    if it.get('dono') != pid or it.get('tipo') != 'escrito' or not it.get('classe'): sys.exit(f"{it.get('nome', iid)} não é um escrito de classe na mão de {p['nome']}")
    chave = it['classe']; r = rec(E, chave) or sys.exit(f'a classe "{chave}" do escrito não existe neste mundo')
    if segredo_aberto(E, pid, chave)[0]: sys.exit(f"{p['nome']} já sabe o segredo de {r['nome']}")
    n = TC.SEGREDO_BLOCOS['escrito']
    feitos, pq = ato.passa(E, pid, n, 'estudar', esforco='leve', texto=f"{p['nome']} estuda {it['nome']}")
    if feitos < n: return f"O estudo parou no bloco {feitos} de {n} ({pq}): o segredo não passou (recomeça inteiro)."
    estado.aplica(E, 'estudar', _segredo_ef(E, pid, chave, f'escrito:{iid}'), onde=p['lugar'], quem=[pid], texto=f"{p['nome']} tirou do escrito o segredo de {r['nome']}")
    return f"{p['nome']} tirou de {it['nome']} o segredo de {r['nome']} ({n} blocos)."


# ---------- O RECONHECIMENTO E A OFERTA (8.2) ----------
def _volta(E, r, dia):
    """quando a oferta recusada (ou vencida) volta: 28 dias (Comum, Incomum, Rara), a estação seguinte (Épica); a secreta, a Única e a Lendária, não (None)"""
    if r.get('secreta'): return None
    v = (TC.ESCADA.get(r['raridade']) or {}).get('volta')
    if isinstance(v, int): return dia + v
    if v == 'estacao': return ((dia - 1) // M.ESTACAO + 1) * M.ESTACAO + 1
    return None


def _oferta_pode(E, pid, chave, r, segunda=False):
    """a classe pode ser oferecida agora? (não é dele, não fechou, não tem dono vivo, nenhuma oferta aberta, passou a volta)"""
    p = E['gente'][pid]; dia = _hoje(E)
    if r['raridade'] in ('Mítica', 'Primordial') or not r.get('chaves'): return False
    if chave in (p.get('classes_fechadas') or []) or chave in _todas_de(p): return False
    W = ((E.get('mundo') or {}).get('classes') or {}).get(chave) or {}
    if W.get('fechada'): return False
    if r['raridade'] in ('Única', 'Lendária') and W.get('dono') not in (None, pid): return False
    o = (_m(p).get('ofertas') or {}).get(chave)
    if isinstance(o, dict):
        ate = o.get('ate', -1)
        if ate >= dia: return False                         # aberta: nunca duas da mesma
        vt = o.get('volta') if ate == -1 else _volta(E, r, ate)
        if vt is None or dia < vt: return False
    x = _slot(p)
    if segunda: return _rar(r) >= TC.RAR_N['Rara']
    return x is None or _rar(r) > _rar(rec(E, x['chave']))


def _candidatas(E, pid):
    """as classes que o mundo pode reconhecer nesta pessoa: o núcleo, as geradas das mães dela (a mão de Treinado), os feitos tortos marcados, as Únicas, a cadeia"""
    p = E['gente'][pid]; out = [k for k, r in TC.CLASSES.items() if r.get('chaves') and r['raridade'] not in ('Mítica', 'Primordial')]
    G = TC.todas(semente(E), cronica(E)); maes = [c for c in TT.CAMINHOS if _mao(p, c) >= 2]
    out += [f'molde:{c}' for c in maes if f'molde:{c}' in G]
    out += [k for k in (f'cruz:{a}:{b}' for i, a in enumerate(maes) for b in maes[i + 1:]) if k in G]
    out += [k for k in (f'trio:{a}:{b}:{c}' for i, a in enumerate(maes) for j, b in enumerate(maes[i + 1:], i + 1) for c in maes[j + 1:]) if k in G]
    vale = TC.tortos_vale(semente(E))
    if maes:
        forte = max(TT.CAMINHOS, key=lambda c: (_mao(p, c), -TT.CAMINHOS.index(c)))
        out += [f'torto:{t}:{forte}' for t in (_m(p).get('torto') or {}) if t in vale and not TC.TORTOS[t]['nucleo'] and f'torto:{t}:{forte}' in G]
    out += [TC.unica_de(m) for m in tuple(TC.MEDIDAS_UNICAS) + tuple(TC.FEITOS_UNICOS) if TC.unica_de(m) and TC.unica_de(m) not in TC.CLASSES]
    ca = _m(p).get('cadeia')
    if isinstance(ca, dict) and isinstance(ca.get('classe'), str) and ca['classe'] not in out: out.append(ca['classe'])
    return out


def reconhece(E, pid):
    """O MUNDO RECONHECE (no fim de cada ato; idempotente): a classe de raridade mais alta cujas chaves fecharam. O jogador recebe a OFERTA (marca.ofertas, a caixa e a pergunta);
    a gente a toma (aceita_npc). Uma por vez: nunca duas ofertas abertas da mesma classe. → [CHAVE] (vazia: nada)"""
    p = E['gente'].get(pid)
    if not isinstance(p, dict) or p.get('estado') != 'vivo': return []
    if not p.get('jogador'):                                # a gente: a oferta que a prova abriu, ela toma
        for k, o in sorted((_m(p).get('ofertas') or {}).items()):
            if isinstance(o, dict) and o.get('ate', -1) >= _hoje(E) and rec(E, k): aceita_npc(E, pid, k); return [k]
    x = _slot(p); segunda = bool(x and _rar(rec(E, x['chave'])) >= TC.RAR_N['Rara'] and x.get('degrau') == 2 and not _slot(p, 'classe2'))
    melhor = None
    for k in _candidatas(E, pid):
        r = rec(E, k)
        if not r or not _fecham(E, pid, k): continue
        sg = False
        if not _oferta_pode(E, pid, k, r):
            if not (segunda and _oferta_pode(E, pid, k, r, segunda=True)): continue
            sg = True
        chave_ord = (_rar(r), 0 if sg else 1)
        if melhor is None or chave_ord > melhor[0]: melhor = (chave_ord, k, sg)
    if melhor is None: return []
    _, k, sg = melhor
    if p.get('jogador'): _abre_oferta(E, pid, k, segunda=sg)
    else: aceita_npc(E, pid, k, campo='classe2' if sg else 'classe')
    return [k]


def _oferta_ef(E, pid, chave, prova=False, segunda=False):
    p = E['gente'][pid]; dia = _hoje(E); of = dict(_m(p).get('ofertas') or {}); velho = of.get(chave) or {}
    of[chave] = dict(dia=dia, ate=dia + 7, recusas=velho.get('recusas', 0), prova=bool(prova or velho.get('prova')), volta=None, **({'segunda': True} if segunda else {}))
    return [['pessoa', pid, 'marca.ofertas', 'poe', of]]


def _abre_oferta(E, pid, chave, segunda=False, prova=False):
    """a oferta ao jogador: marca.ofertas (7 dias), a caixa (a = aceito, b = agora não; calar é recusar) e a pergunta do turno"""
    import caixa
    p = E['gente'][pid]; r = rec(E, chave); dia = _hoje(E)
    ef = _oferta_ef(E, pid, chave, prova=prova, segunda=segunda)
    pede = (TC.SECRETA_FRASE if r.get('secreta') else f"que aceite {r['nome']} ({r['raridade']}{', a segunda classe' if segunda else ''}): o mundo o reconhece")
    xid = None
    if caixa.tem(E):
        n = (((E.get('mundo') or {}).get('seq') or {}).get('caixa') or 0) + 1; xprev = f'cx{n:04d}'
        kw = {}
        try:
            import inspect
            if 'classe' in inspect.signature(caixa.nova).parameters: kw = dict(classe=chave)
        except (TypeError, ValueError): pass
        mais = ef if kw else ef + [['mundo', 'caixa', xprev, 'classe', 'poe', chave]]
        xid = caixa.nova(E, p['lugar'], pede, dia + 7, {'a': 'aceito', 'b': 'agora não'}, {'a': [], 'b': []}, 'b', motivo=oferta_texto(E, pid, chave), tipo='classe', mais=mais, **kw)
        if xid:
            try: caixa.pergunta(E, xid)
            except SystemExit: pass
    if not xid: estado.aplica(E, 'classe', ef, onde=p['lugar'], quem=[pid], texto=f"{p['nome']}: {pede} (a oferta, até o Dia {dia + 7})")
    return xid


def _assin_nomes(r): return [H.HABILIDADES[k]['nome'] if k in H.HABILIDADES else k for k in r['assin']]


def _deixa(E, pid, chave, campo='classe'):
    """o que a classe nova deixa: (a classe velha, em linha?, [as assinaturas que viram comuns], [as que somem: o apelão e as próprias])"""
    p = E['gente'][pid]; x = _slot(p, campo); r = rec(E, chave)
    if not x or campo == 'classe2': return None, False, [], []
    rv = rec(E, x['chave']); linha = bool(rv and set(rv['maes']) & set(r['maes']))
    velhas = {x['chave']} | set(x.get('linha') or []); comuns = []; somem = []
    if not linha:
        for k, g in sorted((p.get('habilidades') or {}).items()):
            if isinstance(g, dict) and g.get('classe') and str(g.get('origem')).split(':', 1)[-1] in velhas and k not in r['assin']:
                (somem if H.apelao(k) or H.HABILIDADES.get(k, {}).get('propria') else comuns).append(k)
    return x['chave'], linha, comuns, somem


def oferta_texto(E, pid, chave):
    """a oferta em palavras: o que dá, o que custa (a fraqueza, o voto, o fardo, o preço) e o que se deixa"""
    p = E['gente'][pid]; r = rec(E, chave); o = (_m(p).get('ofertas') or {}).get(chave) or {}; sg = bool(o.get('segunda'))
    g = TC.entra_grau(r); topo = TC.teto_assin(r, None, segunda=sg)
    cab = f"{TC.SECRETA_FRASE.upper()}: " if r.get('secreta') else ''
    L = [f"{cab}{_g(r['nome'])} ({r['raridade']}{', a SEGUNDA classe: as assinaturas param no Mestre' if sg else ''}): {r.get('frase') or ''}".rstrip(': ')]
    L.append(f"Dá: {', '.join(_assin_nomes(r))} (entram no {H.GRAUS[g]}, sobem até o {H.GRAUS[topo]}, e não ocupam vaga)"
             + (f"; e {', '.join(TC.PASSIVAS[x]['nome'] + ' (' + TC.PASSIVAS[x]['frase'] + ')' for x in r['passivas'] if x in TC.PASSIVAS)}" if r['passivas'] else '')
             + (f"; {r['liga_frase']}" if r.get('liga_frase') else ''))
    custo = [f"a fraqueza: {(r.get('fraqueza') or {}).get('frase', '—')}"]
    if r.get('voto'): custo.append(f"o voto: {' ou '.join(TC.VOTOS[v]['nome'] + ' (' + TC.VOTOS[v]['frase'] + ')' for v in r['voto'])}" + (', e ' + ', '.join(TC.VOTOS[v]['nome'] for v in r['voto_fixo']) if r.get('voto_fixo') else ''))
    if r.get('fardo'): custo.append(f"o fardo: {r['fardo']}")
    if (r.get('fraqueza') or {}).get('mao'): custo.append('o preço: a mão de arma volta um grau (2 de maestria)')
    L.append('Custa: ' + '; '.join(custo))
    velha, linha, comuns, somem = _deixa(E, pid, chave, 'classe2' if sg else 'classe')
    if velha:
        t = f"Deixa: {_nome(E, velha)}" + (' (na mesma linha: as assinaturas dela ficam, da linha)' if linha else ' (fora da linha)')
        if comuns: t += f"; viram habilidades comuns, no Perito e ocupando vaga: {', '.join(H.HABILIDADES[k]['nome'] for k in comuns)}"
        if somem: t += f"; somem: {', '.join(H.HABILIDADES[k]['nome'] for k in somem)}"
        L.append(t)
    return '\n'.join(L)


def _via(E, pid, r, o):
    if r['raridade'] == 'Lendária': return 'legado'
    if r['raridade'] == 'Única': return 'medida'
    if r['tipo'] == 'torto' or (r.get('chaves') and any(c[0] == 'torto' for c in r['chaves']['feito'])): return 'torto'
    if (o or {}).get('prova'): return 'prova'
    if (r.get('chaves') or {}).get('segredo'): return 'segredo'
    return 'oferta'


def _ef_assin(E, pid, chave, r, campo='classe'):
    """as assinaturas da classe nova: aprende (o grau de entrada; a que ele já tem vira assinatura, no grau maior dos dois), no teto da classe e do talento"""
    import talento, habilidade
    p = E['gente'][pid]; hb = p.get('habilidades') or {}; g0 = TC.entra_grau(r); ef = []
    for k in r['assin']:
        if k not in H.HABILIDADES: continue
        t = min(TC.teto_assin(r, k, segunda=campo == 'classe2'), H.TETO_TALENTO.get(talento.grau(p, habilidade.caminho_hab(p, k)), H.GM))
        ef.append(['pessoa', pid, 'habilidade', 'aprende', dict(chave=k, origem=f'classe:{chave}', **({'grau': min(g0, t)} if min(g0, t) else {}))])
    return ef


def efeitos_aceita(E, pid, chave, campo=None, voto=None, ja=()):
    """os efeitos do "aceito" (num evento "classe"): deixa a velha (as assinaturas ficam na linha, ou viram comuns), toma a nova, as assinaturas, o dono da Única e da Lendária, a
    fama, o preço da Lendária, a oferta que fecha e a notícia"""
    import dons, noticias
    p = E['gente'][pid]; r = rec(E, chave); dia = _hoje(E); of = dict(_m(p).get('ofertas') or {}); o = of.get(chave) or {}
    campo = campo or ('classe2' if o.get('segunda') else 'classe')
    ef = []; linha = []
    velha, em_linha, comuns, somem = _deixa(E, pid, chave, campo)
    if velha:
        x = _slot(p, campo); ef.append(['pessoa', pid, campo, 'deixa', f'troca por {chave}'])
        if em_linha: linha = list(x.get('linha') or []) + [velha]
        ef += [['pessoa', pid, f'hab.{k}', 'comum', str(p['habilidades'][k]['origem']).split(':', 1)[1]] for k in comuns]
        ef += [['pessoa', pid, 'habilidade', 'esquece', k] for k in somem]
        if (rec(E, velha) or {}).get('raridade') in ('Única', 'Lendária'): ef.append(['mundo', 'classes', velha, 'dono', 'poe', None])
    vs = tuple(r.get('voto') or ()); v = voto if voto in vs else (vs[0] if vs else None)
    ef.append(['pessoa', pid, campo, 'toma', dict(chave=chave, via=_via(E, pid, r, o), voto=v, linha=linha)])
    ef += _ef_assin(E, pid, chave, r, campo)
    if r['raridade'] in ('Única', 'Lendária'): ef.append(['mundo', 'classes', chave, 'dono', 'poe', pid])
    if (r.get('fraqueza') or {}).get('mao'):                # o preço da Lendária: a mão de arma da mãe volta um grau
        ma = p.get('maestria') or {}; armas = [m for m in r['maes'] if m in TT.MAOS]
        fams = sorted((f for a in armas for f in TT.MAOS[a] if (ma.get(f) or 0) >= 2), key=lambda f: (-(ma.get(f) or 0), f))
        if fams: ef.append(['pessoa', pid, f'maestria.{fams[0]}', 'soma', TC.PRECO_LENDARIA])
    if TC.FAMA.get(r['raridade']): ef += dons.fama(E, pid, TC.FAMA[r['raridade']])
    if chave in of: of.pop(chave); ef.append(['pessoa', pid, 'marca.ofertas', 'poe', of])
    if TC.RAR_N[r['raridade']] >= TC.RAR_N['Rara']:
        ef += noticias.nova(E, estado.onde(E, pid), f"{p['nome']} é agora {r['nome']}", peso=2 if r['raridade'] in ('Rara', 'Épica') else 3, tags=('classe',),
                            janela=r['raridade'] in ('Única', 'Lendária'), ja=list(ja) + ef, quem=pid)
    return ef


def _vagas_depois(E, pid, chave, campo):
    p = E['gente'][pid]; _, _, comuns, _ = _deixa(E, pid, chave, campo); r = rec(E, chave)
    hb = p.get('habilidades') or {}
    agora = [k for k, g in hb.items() if not (isinstance(g, dict) and g.get('classe')) and k not in r['assin']]
    return agora, comuns


def _caixa_da(E, chave):
    return next((xid for xid, x in ((E.get('mundo') or {}).get('caixa') or {}).items() if isinstance(x, dict) and x.get('classe') == chave and x.get('fim') is None), None)


def aceita(E, pid, chave, palavra, voto=None, campo=None):
    """O "ACEITO" DO JOGADOR (o Mestre o roda depois de ler o código dele): sem a palavra, nada; com a oferta aberta; a vaga conferida antes de qualquer efeito"""
    p = E['gente'].get(pid) or sys.exit(f'não há a pessoa "{pid}"'); r = rec(E, chave) or sys.exit(f'não há a classe "{chave}" neste mundo')
    if palavra != 'aceito': sys.exit(f'nada entra sem o "aceito" (classe.py aceita {pid} {chave} aceito)')
    o = (_m(p).get('ofertas') or {}).get(chave); dia = _hoje(E)
    if not (isinstance(o, dict) and o.get('dia', dia + 1) <= dia <= o.get('ate', -1)): sys.exit(f"{p['nome']} não tem a oferta de {r['nome']} aberta")
    campo = campo or ('classe2' if o.get('segunda') else 'classe')
    comuns_agora, comuns = _vagas_depois(E, pid, chave, campo)
    if len(comuns_agora) + len(comuns) > H.VAGAS:
        sys.exit(f"{_g(r['nome'])} deixaria {', '.join(H.HABILIDADES[k]['nome'] for k in comuns)} como habilidades comuns, e {p['nome']} ficaria com "
                 f"{len(comuns_agora) + len(comuns)} de {H.VAGAS}: esqueça {len(comuns_agora) + len(comuns) - H.VAGAS} antes (habilidade.py esquece)")
    ef = efeitos_aceita(E, pid, chave, campo, voto)
    xid = _caixa_da(E, chave)
    if xid: ef.append(['mundo', 'caixa', xid, 'fim', 'poe', 'a'])
    estado.aplica(E, 'classe', ef, onde=p['lugar'], quem=[pid], texto=f"{p['nome']} aceita: é agora {r['nome']}" + (' (a segunda classe)' if campo == 'classe2' else ''))
    return f"{p['nome']} é agora {r['nome']} ({r['raridade']}). " + linha(E, pid)


def segunda(E, pid, chave, palavra='aceito', voto=None):
    """o "aceito" da SEGUNDA classe (a primeira Rara ou acima, Plena; o tributo: as assinaturas param no Mestre, duas fraquezas, dois votos)"""
    return aceita(E, pid, chave, palavra, voto, campo='classe2')


def aceita_npc(E, pid, chave, campo='classe', tipo='classe'):
    """a gente toma a classe sem oferta (o mundo a reconhece): esquece antes, pela semente, as comuns de grau mais baixo que passariam das vagas"""
    p = E['gente'][pid]; r = rec(E, chave)
    comuns_agora, comuns = _vagas_depois(E, pid, chave, campo); sobra = len(comuns_agora) + len(comuns) - H.VAGAS; ef = []
    if sobra > 0:
        rr = estado.sorte_fixa(E, f'classe_esquece|{pid}|{chave}'); hb = p['habilidades']
        ordem = sorted(comuns_agora, key=lambda k: ((hb[k].get('grau', 0) if isinstance(hb[k], dict) else 0), rr.random()))
        ef += [['pessoa', pid, 'habilidade', 'esquece', k] for k in ordem[:sobra]]
    vs = tuple(r.get('voto') or ()); v = estado.sorte_fixa(E, f'classe_voto|{pid}|{chave}').choice(vs) if vs else None
    ef += efeitos_aceita(E, pid, chave, campo, v, ja=ef)
    estado.aplica(E, tipo, ef, onde=p['lugar'], quem=[pid], texto=f"o mundo reconhece {p['nome']}: é agora {r['nome']}")


def efeitos_recusa(E, pid, chave):
    """a recusa (ou o "agora não"): a oferta fecha; volta no prazo da raridade (a secreta, a Única e a Lendária não voltam para ele; a Lendária conta a oferta e espera outra pessoa)"""
    p = E['gente'][pid]; r = rec(E, chave); of = dict(_m(p).get('ofertas') or {}); o = dict(of.get(chave) or {}); dia = _hoje(E)
    o.update(ate=-1, recusas=o.get('recusas', 0) + 1, volta=_volta(E, r, dia)); of[chave] = o
    ef = [['pessoa', pid, 'marca.ofertas', 'poe', of]]
    if r['raridade'] == 'Lendária': ef.append(['mundo', 'classes', chave, 'ofertas', 'poe', ((((E.get('mundo') or {}).get('classes') or {}).get(chave) or {}).get('ofertas') or 0) + 1])
    return ef


def recusa(E, pid, chave):
    p = E['gente'][pid]; r = rec(E, chave) or sys.exit(f'não há a classe "{chave}"'); o = (_m(p).get('ofertas') or {}).get(chave)
    if not (isinstance(o, dict) and o.get('ate', -1) >= _hoje(E)): sys.exit(f"{p['nome']} não tem a oferta de {r['nome']} aberta")
    ef = efeitos_recusa(E, pid, chave); xid = _caixa_da(E, chave)
    if xid: ef.append(['mundo', 'caixa', xid, 'fim', 'poe', 'b'])
    estado.aplica(E, 'classe', ef, onde=p['lugar'], quem=[pid], texto=f"{p['nome']} recusa {r['nome']}")
    v = ef[0][4][chave].get('volta')
    return f"{p['nome']} recusou {r['nome']}." + (f" A oferta pode voltar no Dia {v}." if v else ' Ela não volta.')


# ---------- O EXAME (Incomum) E A PROVA (Rara) ----------
def exame(E, pid, chave, quem, iid=None, como=''):
    """o EXAME da Incomum, sem dado: quem examina tem a mão de Mestre numa mãe, não o odeia (−2 ou mais), recebe um bloco do salário dele; a peça, se o exame é de peça.
    Reprovar não fecha."""
    p = E['gente'][pid]; r = rec(E, chave) or sys.exit(f'não há a classe "{chave}"'); q = E['gente'].get(quem) or sys.exit(f'não há a pessoa "{quem}"')
    X = TC.EXAMES.get(chave) or sys.exit(f"{_g(r['nome'])} não tem exame")
    if chave in (_m(p).get('exame') or {}): sys.exit(f"{p['nome']} já passou no exame de {r['nome']}")
    import gente
    mao = max([_mao(q, c) for c in r['maes']] + [0])
    if mao < 6: sys.exit(f"{q['nome']} não tem a mão de Mestre numa mãe de {r['nome']} ({', '.join(r['maes'])})")
    if gente.opiniao(E, quem, pid)[0] < TC.OPINIAO_EXAME: sys.exit(f"{q['nome']} não examina quem odeia")
    sal = TC.SALARIO_EXAME[max(k for k in TC.SALARIO_EXAME if k <= mao)]
    if (p.get('moedas') or 0) < sal: sys.exit(f"o exame custa um bloco do salário de {q['nome']}: {sal} (tem {p.get('moedas') or 0})")
    for conta, n in X.get('visto') or ():
        if _visto_n(p, conta) < n: sys.exit(f"o exame pede {n} {TC.VISTO[conta]['como']} (tem {_visto_n(p, conta)})")
    if X.get('item'):
        it = E['itens']['itens'].get(iid) if iid else None; c = X['item']
        if not it or it.get('dono') != pid or (c.get('propria') and it.get('feito_por') != pid) or it.get('cat', 0) < c['cat_min'] or len(it.get('efeitos') or []) < c['efeitos_min']:
            sys.exit(f"o exame pede {X['como']} (item=IID)")
    elif not como: sys.exit(f"o exame pede o ato ({X['como']}): o Mestre o diz com como=\"...\"")
    ex = dict(_m(p).get('exame') or {}); ex[chave] = _hoje(E)
    ef = [['pessoa', pid, 'moedas', 'soma', -sal], ['pessoa', quem, 'moedas', 'soma', sal], ['pessoa', pid, 'marca.exame', 'poe', ex]]
    estado.aplica(E, 'classe', ef, onde=p['lugar'], quem=[pid, quem], texto=f"{p['nome']} passa no exame de {r['nome']} diante de {q['nome']}" + (f" ({como})" if como else ''))
    return f"{p['nome']} passou no exame de {r['nome']} (pagou {sal} a {q['nome']}). " + ('As chaves fecharam: o mundo reconhece no fim do ato.' if _fecham(E, pid, chave) else 'Falta: ' + '; '.join(chaves(E, pid, chave)['falta']))


def prova_chance(E, pid, chave, iid=None):
    """a chance da PROVA, antes de tudo → (p, texto, exata). A rolada (a gravação do Marcador): a chance exata, a mesma que rola. A da luta: a estimativa do conta (uma luta
    pode ser outra). A do Mestre: não tem número."""
    P = TC.PROVAS.get(chave) or sys.exit(f"{_nome(E, chave)} não tem prova")
    if P['kind'] == 'rola':
        try:
            import encanto
            if hasattr(encanto, 'chance_primeira') and iid: ch = encanto.chance_primeira(E, pid, iid, None); return ch, f"a chance exata: {round(100 * ch)}%", True
        except (ImportError, SystemExit, TypeError): pass
        it = E['itens']['itens'].get(iid) if iid else None; cf = P.get('confere') or {}
        ch = cf.get('rara', 0.26) if it and it.get('cat', 0) >= 2 else cf.get('incomum', 0.48)
        return ch, f"a chance exata: {round(100 * ch)}% ({P['como']})", True
    if P['kind'] == 'luta': return None, f"a prova é a luta ({P['como']}): a chance é a da luta (conta.py chance), uma estimativa", False
    if P['kind'] == 'mestre': return None, f"a prova é uma cena ({P['como']}): o Mestre diz se passou", False
    return None, 'a secreta não tem prova: é o feito torto', False


def prova(E, pid, chave, iid=None, passou=None):
    """A PROVA DA RARA: uma vez só, declarada antes (marca.prova). A rolada rola aqui o dado de cem, uma vez, com a chance mostrada; a da luta só se declara (o luta_fecha a
    fecha); a do Mestre, ele diz passou ou falhou. Passou: a oferta nasce na hora. Falhou: a classe fecha para sempre."""
    import teste
    p = E['gente'][pid]; r = rec(E, chave) or sys.exit(f'não há a classe "{chave}"'); P = TC.PROVAS.get(chave) or sys.exit(f"{_g(r['nome'])} não tem prova")
    if P['kind'] is None: sys.exit(f"{_g(r['nome'])} não tem prova: abre pelo feito torto")
    mp = _m(p).get('prova') or {}
    if mp.get('chave') == chave or chave in (p.get('classes_fechadas') or []) or ((_m(p).get('ofertas') or {}).get(chave) or {}).get('prova'): sys.exit(f"a prova de {r['nome']} é uma vez só")
    if not all(cond(E, pid, c, chave) for c in r['chaves']['numero']): sys.exit(f"a prova pede antes a mão: {'; '.join(chaves(E, pid, chave)['falta'])}")
    ch, txt, exata = prova_chance(E, pid, chave, iid)
    marca = ['pessoa', pid, 'marca.prova', 'poe', dict(chave=chave, dia=_hoje(E), chance=ch)]
    if P['kind'] == 'luta':
        estado.aplica(E, 'classe', [marca], onde=p['lugar'], quem=[pid], texto=f"{p['nome']} declara a prova de {r['nome']}: {P['como']}")
        return f"A prova de {r['nome']} está declarada: {P['como']}. {_g(txt)}. A próxima luta de verdade a fecha."
    if P['kind'] == 'rola':
        d = teste.rola_cem(E, f"a prova de {r['nome']} ({P['como']})", ch, quem=pid); passou = d['passou']; pre = f"({txt})\n" + teste.diz(E, d) + '\n'
    else:
        if passou is None: sys.exit(f"a prova de {r['nome']} é do Mestre: classe.py prova {pid} {chave} passou|falhou")
        pre = ''
    estado.aplica(E, 'classe', [marca] + prova_fecha(E, pid, passou, chave=chave), onde=p['lugar'], quem=[pid], texto=f"a prova de {r['nome']}: {'passou' if passou else 'falhou'}")
    if passou and p.get('jogador'): _abre_oferta(E, pid, chave, prova=True)
    return pre + (f"{p['nome']} passou na prova de {r['nome']}: a oferta está aberta (classe.py aceita {pid} {chave} aceito)." if passou else f"{p['nome']} falhou a prova: {r['nome']} fechou para sempre.")


def prova_fecha(E, pid, passou, ja=(), chave=None):
    """o fim da prova (o luta_fecha chama com os efeitos da luta; a prova do Mestre e a rolada, aqui): passou, a oferta nasce (prova=True); falhou, a classe fecha"""
    p = E['gente'][pid]; chave = chave or (_m(p).get('prova') or {}).get('chave')
    if not chave: return []
    if passou: return _oferta_ef(E, pid, chave, prova=True)
    return [['pessoa', pid, 'classe', 'fecha', chave]]


# ---------- OS DEGRAUS, O VOTO, A PERDA ----------
def _assin_de(p, chave): return {k: g for k, g in (p.get('habilidades') or {}).items() if isinstance(g, dict) and g.get('origem') == f'classe:{chave}'}


def _degrau_falta(E, pid, campo='classe'):
    p = E['gente'][pid]; x = _slot(p, campo); r = rec(E, x['chave']); n = (x.get('degrau') or 0) + 1; falta = []
    if n > 2: return n, ['já é Plena']
    for k, g in _assin_de(p, x['chave']).items():
        pede = TC.FIRMADA['grau'] if n == 1 else min(TC.PLENA['grau'], TC.teto_assin(r, k, segunda=campo == 'classe2'))
        if g.get('grau', 0) < pede: falta.append(f"{H.HABILIDADES[k]['nome']} no {H.GRAUS[pede]}")
    fc = _m(p).get('feito_classe') or {}; dz = TC.FIRMADA['dureza'] if n == 1 else TC.PLENA['dureza']
    if (fc.get('dureza_max') or 0) < dz or (n == 2 and not fc.get('noticia')): falta.append(f"um feito de dureza {dz} com ela" + (' que vire notícia' if n == 2 else ''))
    return n, falta


def degrau(E, pid, campo='classe'):
    """o DEGRAU seguinte (Firmada: as assinaturas no Adepto e um feito de dureza 3; Plena: no Mestre, ou no teto, e um feito de dureza 5 que vira notícia)"""
    import dons, noticias
    p = E['gente'][pid]; x = _slot(p, campo) or sys.exit(f"{p['nome']} não tem classe")
    if x.get('apagada'): sys.exit(f"a classe de {p['nome']} está apagada: não sobe")
    n, falta = _degrau_falta(E, pid, campo)
    if falta: sys.exit(f"{TC.DEGRAUS[min(n, 2)]} pede: {'; '.join(falta)}")
    r = rec(E, x['chave']); ef = [['pessoa', pid, campo, 'degrau', n]]
    if n == 2:
        if TC.FAMA.get(r['raridade']): ef += dons.fama(E, pid, TC.FAMA[r['raridade']])
        ef += noticias.nova(E, estado.onde(E, pid), f"{p['nome']} é {r['nome']} pleno", peso=2, tags=('classe',), ja=ef, quem=pid)
    estado.aplica(E, 'classe', ef, onde=p['lugar'], quem=[pid], texto=f"{p['nome']}: {r['nome']} {TC.DEGRAUS[n]}")
    return f"{p['nome']}: {r['nome']}, agora {TC.DEGRAUS[n]}."


def quebra(E, pid, motivo, ja=(), campo='classe'):
    """o VOTO QUEBRADO: a classe apaga na hora (as assinaturas dormem, a passiva some) por 28 dias → efeitos (vão no evento que viu: a luta, ou o do Mestre)"""
    p = E['gente'][pid]; x = _slot(p, campo)
    if not x or x.get('apagada') or not (x.get('voto') or (rec(E, x['chave']) or {}).get('voto_fixo')): return []
    return [['pessoa', pid, campo, 'apaga', dict(dia=_hoje(E), motivo=str(motivo))]]


def penitencia(E, pid, campo='classe'):
    """a PENITÊNCIA no prazo (o Mestre confirma o feito de dureza 4 a serviço do voto, ou o luta_fecha o vê): acende um degrau abaixo"""
    p = E['gente'][pid]; x = _slot(p, campo) or sys.exit(f"{p['nome']} não tem classe")
    ap = x.get('apagada') or sys.exit(f"a classe de {p['nome']} não está apagada")
    if _hoje(E) > ap.get('ate', 0): sys.exit(f"o prazo da penitência passou (Dia {ap.get('ate')}): a classe se perde na virada")
    estado.aplica(E, 'classe', [['pessoa', pid, campo, 'acende', {}]], onde=p['lugar'], quem=[pid], texto=f"{p['nome']} cumpre a penitência: a classe acende")
    return f"{p['nome']} cumpriu a penitência: {_nome(E, x['chave'])} acende, {TC.DEGRAUS[max(0, (x.get('degrau') or 0) - 1)]}."


def perde(E, pid, motivo, ja=(), campo='classe'):
    """a classe PERDIDA (o voto sem penitência, a Única passada): deixa, as assinaturas viram comuns (o apelão e as próprias somem), fecha, e o mundo tira o dono → efeitos"""
    p = E['gente'][pid]; x = _slot(p, campo)
    if not x: return []
    velhas = {x['chave']} | set(x.get('linha') or []); ef = [['pessoa', pid, campo, 'deixa', str(motivo)]]
    for k, g in sorted((p.get('habilidades') or {}).items()):
        if isinstance(g, dict) and g.get('classe') and str(g.get('origem')).split(':', 1)[-1] in velhas:
            ef.append(['pessoa', pid, 'habilidade', 'esquece', k] if H.apelao(k) or H.HABILIDADES.get(k, {}).get('propria')
                      else ['pessoa', pid, f'hab.{k}', 'comum', str(g['origem']).split(':', 1)[1]])
    ef.append(['pessoa', pid, 'classe', 'fecha', x['chave']])
    if (rec(E, x['chave']) or {}).get('raridade') in ('Única', 'Lendária'): ef.append(['mundo', 'classes', x['chave'], 'dono', 'poe', None])
    return ef


# ---------- AS MARCAS DO MESTRE: o feito torto, o feito único ----------
def torto(E, pid, T):
    p = E['gente'][pid]
    if T not in TC.tortos_vale(semente(E)): sys.exit(f'"{T}" não é um dos 12 feitos tortos deste mundo (classe.py mestre)')
    d = dict(_m(p).get('torto') or {}); d[T] = _hoje(E)
    estado.aplica(E, 'mestre', [['pessoa', pid, 'marca.torto', 'poe', d]], onde=p['lugar'], quem=[pid], texto=f"o Mestre marca o feito torto de {p['nome']} ({T})")
    return f"o feito torto de {p['nome']} está marcado ({TC.TORTOS[T]['como']}): o mundo reconhece no fim do ato."


def unica(E, pid, chave):
    p = E['gente'][pid]; med = chave
    r = rec(E, chave)
    if r: med = next((c[1] for c in (r.get('chaves') or {}).get('feito') or () if c[0] == 'medida'), None)
    if med not in TC.FEITO_UNICO and med not in TC.MEDIDAS_UNICAS: sys.exit(f'"{chave}" não é feito único nem medida ({", ".join(TC.FEITOS_UNICOS)})')
    d = dict(_m(p).get('unica') or {}); d[med] = _hoje(E)
    estado.aplica(E, 'mestre', [['pessoa', pid, 'marca.unica', 'poe', d]], onde=p['lugar'], quem=[pid], texto=f"o Mestre marca o feito único de {p['nome']} ({med})")
    return f"o feito único de {p['nome']} está marcado ({med})."


# ---------- A CADEIA DA LENDÁRIA ----------
def _tem_legado(E, pid, r):
    """o legado da lenda ou do mestre: uma peça de legado (legado.classe é a chave, ou legado.de é quem a classe lembra) na mão dele"""
    for it in E['itens']['itens'].values():
        lg = it.get('legado') if it.get('dono') == pid else None
        if isinstance(lg, dict) and (lg.get('classe') == r['chave'] or (r.get('de') and lg.get('de') == r['de'])): return True
    return False


def cadeia(E, pid, chave, como=''):
    """ABRE A CADEIA da Lendária: a mão Lendária na mãe e o legado (a peça, o caderno; ou a palavra do Mestre, como=). A primeira assinatura entra no Iniciante, pelo legado;
    o prazo sai do 2d20 em dias, rolagem oculta (SÓ O MESTRE); as 4 obras do mestre"""
    import teste
    p = E['gente'][pid]; r = rec(E, chave) or sys.exit(f'não há a classe "{chave}"')
    if r['raridade'] != 'Lendária' or not r.get('cadeia'): sys.exit(f"{_g(r['nome'])} não tem cadeia")
    if isinstance(_m(p).get('cadeia'), dict): sys.exit(f"{p['nome']} já corre uma cadeia ({_m(p)['cadeia'].get('classe')})")
    if not _oferta_pode(E, pid, chave, r, segunda=True) and chave in (p.get('classes_fechadas') or []): sys.exit(f"{_g(r['nome'])} fechou para {p['nome']}")
    dn = ((((E.get('mundo') or {}).get('classes') or {}).get(chave)) or {}).get('dono')
    if dn not in (None, pid): sys.exit(f"{_g(r['nome'])} já tem dono")
    if not all(cond(E, pid, c, chave) for c in r['chaves']['numero']): sys.exit(f"a cadeia pede: {'; '.join(_cond_diz(E, c) for c in r['chaves']['numero'] if not cond(E, pid, c, chave))}")
    if not (_tem_legado(E, pid, r) or como): sys.exit('a cadeia pede o legado (a peça, o caderno ou a oficina do mestre), ou a palavra do Mestre: como="..."')
    k0 = r['assin'][0]; hb = p.get('habilidades') or {}
    if k0 not in hb and sum(1 for g in hb.values() if not (isinstance(g, dict) and g.get('classe'))) >= H.VAGAS: sys.exit(f"a primeira assinatura ({H.HABILIDADES[k0]['nome']}) pede uma vaga: esqueça uma antes")
    d = teste.rola(E, f"o prazo da cadeia de {r['nome']} (2d20 dias)", 'Vontade', 0, quem=pid, oculto=True)
    dias = sum(d['dados'][0]) + sum(d['dados'][1])
    ef = [['mundo', 'oculto', f'cadeia_{pid}', 'poe', dict(ate=_hoje(E) + dias, classe=chave)],
          ['pessoa', pid, 'marca.cadeia', 'poe', dict(classe=chave, obras=[], faltam=TC.CADEIA_OBRAS, dia=_hoje(E), como=como or 'o legado')]]
    if k0 not in hb: ef.append(['pessoa', pid, 'habilidade', 'aprende', dict(chave=k0, origem=f'legado:{chave}')])
    estado.aplica(E, 'classe', ef, onde=p['lugar'], quem=[pid], texto=f"{p['nome']} abre a cadeia de {r['nome']}")
    return f"{p['nome']} abriu a cadeia de {r['nome']}: {H.HABILIDADES[k0]['nome']} entra no Iniciante, pelo legado; faltam {TC.CADEIA_OBRAS} obras do mestre (o prazo, rolagem oculta)."


def cadeia_obra(E, pid, iid, lugar=None):
    """A OBRA DA CADEIA (o Mestre a nomeia depois da forja): a peça Rara ou melhor da forja dele, de hoje ou de ontem. +1 grau na assinatura do legado (até o Perito); na quarta,
    a oferta (o jogador) ou a classe (a gente), com o preço"""
    p = E['gente'][pid]; ca = _m(p).get('cadeia')
    if not isinstance(ca, dict): sys.exit(f"{p['nome']} não corre cadeia")
    it = E['itens']['itens'].get(iid) or sys.exit(f'não há o item "{iid}"'); r = rec(E, ca['classe']); dia = _hoje(E)
    if it.get('feito_por') != pid or (it.get('cat') or 0) < 2 or not (isinstance(it.get('dia'), int) and dia - 1 <= it['dia'] <= dia): sys.exit(f"a obra da cadeia é uma peça Rara ou melhor da forja de {p['nome']}, de hoje ou de ontem")
    if iid in (ca.get('obras') or []) or ca.get('faltam', 0) <= 0: sys.exit('esta obra já conta, ou a cadeia já fechou')
    k0 = r['assin'][0]; g = ((p.get('habilidades') or {}).get(k0) or {}).get('grau', 0)
    novo = dict(ca, obras=list(ca.get('obras') or []) + [iid], faltam=ca['faltam'] - 1)
    ef = [['pessoa', pid, 'marca.cadeia', 'poe', novo]]
    if k0 in (p.get('habilidades') or {}) and g < TC.LENDARIA_OBRA_ATE: ef.append(['pessoa', pid, f'hab.{k0}', 'grau', g + 1])
    if novo['faltam'] == 0 and p.get('jogador'): ef += _oferta_ef(E, pid, ca['classe'])
    estado.aplica(E, 'classe', ef, onde=lugar or p['lugar'], quem=[pid], texto=f"a obra {novo['obras'].__len__()} de {TC.CADEIA_OBRAS} da cadeia de {r['nome']}: {it['nome']}")
    if novo['faltam'] == 0 and not p.get('jogador'): aceita_npc(E, pid, ca['classe'])
    return f"{it['nome']} conta para a cadeia ({len(novo['obras'])} de {TC.CADEIA_OBRAS})." + (" A cadeia fechou: a oferta está aberta." if novo['faltam'] == 0 else '')


# ---------- AS MEDIDAS (8.8): a Única com quem lidera no fim da estação ----------
def medidas(E):
    """no fim da estação (depois do dons.virada): a Única das medidas com motor (o ranking e a caça) vai a quem lidera com a mão de Mestre; o dono velho, passado, a perde"""
    import dons
    for med, d in TC.MEDIDAS_UNICAS.items():
        if not d['motor']: continue
        k = TC.unica_de(med); r = rec(E, k); top = dons.lider(E, med)
        if not r or not top or E['gente'].get(top, {}).get('estado') != 'vivo': continue
        dn = ((((E.get('mundo') or {}).get('classes') or {}).get(k)) or {}).get('dono')
        if dn == top: continue
        q = E['gente'][top]
        if not all(cond(E, top, c, k) for c in r['chaves']['numero']): continue
        if dn and E['gente'].get(dn, {}).get('estado') == 'vivo':
            campo = 'classe' if (_slot(E['gente'][dn]) or {}).get('chave') == k else 'classe2'
            ef = perde(E, dn, f'{q["nome"]} passou na medida', campo=campo)
            if ef: estado.aplica(E, 'classe', ef, quem=[dn], texto=f"{E['gente'][dn]['nome']} perde {r['nome']}: {q['nome']} passou na medida")
        if not _oferta_pode(E, top, k, r): continue
        if q.get('jogador'): _abre_oferta(E, top, k)
        else: aceita_npc(E, top, k)


# ---------- A GENTE DO MUNDO (8.9): a classe que a mão e a vida explicam, pela semente ----------
PAPEL_CAMINHO = dict(ferreiro='forja', coureiro='couro', mercador='comércio', taverneiro='comércio', caçador='caça', lenhador='coleta', mineiro='coleta', lavrador='coleta',
                     pescador='coleta', curandeiro='cura', sacerdote='fé', mago='arcano', bruxa='pacto', druida='verde', ladino='manha', escriba='encanto', bardo='comércio',
                     barqueiro='comércio')
PAPEL_ARMA = ('senhor', 'capitão', 'guarda', 'aventureiro', 'nobre')      # (os de arma: a melhor mão de arma; os outros sem caminho, a melhor mão que tiverem)
COMUM_DE = dict(fio='pelejador', forja='malhador', encanto='riscador', caça='mateiro', coleta='erveiro', cura='erveiro', comércio='tropeiro', fé='benzedor', manha='esgueiro',
                couro='curtidor')
INCOMUM_DE = dict(forja='temperador', encanto='runeiro', tiro='besteiro', cura='estancador', comércio='pregoeiro', caça='monteiro', alquimia='boticario')


def _caminho_papel(p):
    ps = p.get('papel')
    if ps in PAPEL_CAMINHO: return PAPEL_CAMINHO[ps]
    if ps == 'criança': return None
    cs = [c for c in TT.CAMINHOS if c in TC.ARMAS] if ps in PAPEL_ARMA else list(TT.CAMINHOS)
    return max(cs, key=lambda c: (_mao(p, c), -TT.CAMINHOS.index(c)))


def _comum(p, c):
    if c in TC.ARMAS and p.get('papel') in ('guarda', 'capitão'): return 'guarda_linha'
    return COMUM_DE.get(c) or (f'molde:{c}' if c in TC.MOLDE_COMUM else None)


def _ok(E, pid, k):
    r = rec(E, k)
    return bool(r and r.get('chaves') and all(cond(E, pid, c, k) for c in r['chaves']['numero'] if c[0] != 'classe'))


def _rara(E, pid, p):
    fortes = sorted((c for c in TT.CAMINHOS if _mao(p, c) >= 4), key=lambda c: (-_mao(p, c), TT.CAMINHOS.index(c)))
    cands = [k for k, r in TC.CLASSES.items() if r['raridade'] == 'Rara' and not r['secreta']]
    for i, a in enumerate(fortes):
        for b in fortes[i + 1:]:
            par = tuple(sorted((a, b), key=TT.CAMINHOS.index))
            k = next((x for x in cands if set(TC.CRUZ_MAO.get(x, ())) == set(par)), None) or f'cruz:{par[0]}:{par[1]}'
            if _ok(E, pid, k): return k
    return next((x for x in ('fiel_santuario', 'sanhudo') if _ok(E, pid, x)), None)


def _epica(E, pid, p):
    cands = [k for k, r in TC.CLASSES.items() if r['raridade'] == 'Épica' and not r['secreta'] and r.get('chaves')]
    fortes = sorted((c for c in TT.CAMINHOS if _mao(p, c) >= 4), key=lambda c: (-_mao(p, c), TT.CAMINHOS.index(c)))
    for k in sorted(cands, key=lambda x: estado.sorte_fixa(E, f'classe_epica|{pid}|{x}').random()):
        if _ok(E, pid, k): return k
    for i, a in enumerate(fortes):
        for j, b in enumerate(fortes[i + 1:], i + 1):
            for c in fortes[j + 1:]:
                t = sorted((a, b, c), key=TT.CAMINHOS.index); k = f'trio:{t[0]}:{t[1]}:{t[2]}'
                if _ok(E, pid, k): return k
    return None


def da_vida(E, pid):
    """A CLASSE QUE A MÃO E A VIDA EXPLICAM (8.9): função pura da semente e da pessoa. Comum a quem tem a mão de Iniciante no caminho do papel; Incomum à metade dos que têm a
    chave; Rara a 1 em 3; Épica a 1 em 2 (só os veteranos e as Lendas). Os rivais pela faixa; o primeiro do ranking, a Lâmina-Mor; o mestre ferreiro da capital, o Temperador ou o
    Mestre de Molde. Ninguém da gente nasce Lendário. → CHAVE ou None"""
    p = E['gente'].get(pid)
    if not isinstance(p, dict) or p.get('jogador') or p.get('estado') != 'vivo' or not isinstance(p.get('maestria'), dict): return None
    r = estado.sorte_fixa(E, f'classe|{pid}'); u = [r.random() for _ in range(4)]
    c = _caminho_papel(p); com = _comum(p, c) if c and _mao(p, c) >= 2 else None; com = com if com and _ok(E, pid, com) else None
    inc = INCOMUM_DE.get(c) if c else None
    if c in TC.ARMAS and not inc: inc = 'anteparo'
    inc = inc if inc and _ok(E, pid, inc) else None
    rk = [k for k, _ in ((E.get('mundo') or {}).get('ranking') or {}).get('lista', [])[:1]]
    if rk == [pid] and _ok(E, pid, 'lamina_mor'): return 'lamina_mor'
    lid = p.get('lugar'); l = E['lugares'].get(lid) or {}
    if p.get('papel') == 'ferreiro' and l.get('tipo') == 'capital':
        fs = [q for q, x in E['gente'].items() if isinstance(x, dict) and x.get('estado') == 'vivo' and x.get('papel') == 'ferreiro' and x.get('lugar') == lid and not x.get('jogador')]
        if pid == max(fs, key=lambda q: (_mao(E['gente'][q], 'forja'), q)):
            for k in (('mestre_molde', 'temperador') if u[0] < 0.5 else ('temperador', 'mestre_molde')):
                if _ok(E, pid, k): return k
    if p.get('rival'):
        import rivais
        fx = rivais.faixa(p)
        if fx == 'Lenda': return _epica(E, pid, p) or _rara(E, pid, p) or inc or com
        if fx == 'veterano': return (_epica(E, pid, p) if u[1] < 0.25 else None) or _rara(E, pid, p) or inc or com
        if fx == 'oficial': return (inc if u[2] < 0.5 else None) or com
        return com
    import rivais
    vet = rivais.faixa(p) in ('veterano', 'Lenda')
    if vet and u[1] < 0.5:
        k = _epica(E, pid, p)
        if k: return k
    if u[2] < 1 / 3:
        k = _rara(E, pid, p)
        if k: return k
    if inc and u[3] < 0.5: return inc
    return com


def efeitos_da_vida(E, pid, chave):
    """os efeitos que dão à gente a classe da vida (o gera e a entrada): toma pela via 'gera', o voto pela semente, as assinaturas no grau de entrada, o dono da Única"""
    p = E['gente'][pid]; r = rec(E, chave)
    if not r: return []
    vs = tuple(r.get('voto') or ()); v = estado.sorte_fixa(E, f'classe_voto|{pid}|{chave}').choice(vs) if vs else None
    ef = [['pessoa', pid, 'classe', 'toma', dict(chave=chave, via='gera', voto=v, linha=[])]] + _ef_assin(E, pid, chave, r)
    if r['raridade'] in ('Única', 'Lendária'): ef.append(['mundo', 'classes', chave, 'dono', 'poe', pid])
    return ef


def entrada(E):
    """(a parte 2, fase 4; 9.5) A ENTRADA DA FASE 4 no mundo que já existe: os 12 feitos tortos do mundo (mundo.oculto) e a classe da gente viva pela semente (o personagem não:
    o mundo o reconhece no fim do próximo ato). (O pacote C completa: a segunda mão dos veteranos, a Única dos líderes de hoje.) → o que entrou, dito"""
    ef = [['mundo', 'oculto', 'tortos', 'poe', list(TC.tortos_vale(semente(E)))]]; n = {}
    for pid, p in sorted(E['gente'].items()):
        if not (isinstance(p, dict) and p.get('estado') == 'vivo' and not p.get('jogador')) or _slot(p): continue
        k = da_vida(E, pid)
        if not k: continue
        r = rec(E, k)
        if r['raridade'] in ('Única', 'Lendária') and any(x[:3] == ['mundo', 'classes', k] for x in ef): continue
        ef += efeitos_da_vida(E, pid, k); n[r['raridade']] = n.get(r['raridade'], 0) + 1
    estado.aplica(E, 'entrada', ef, texto='a entrada da fase 4: a classe da gente viva, pela semente, e os feitos tortos do mundo')
    return 'as classes da gente: ' + (', '.join(f'{v} {k}' for k, v in sorted(n.items(), key=lambda kv: TC.RAR_N[kv[0]])) or 'nenhuma')


# ---------- A FICHA (o estado.lutador põe; o pessoas.ficha lê) ----------
def _ficha_slot(E, p, campo):
    x = _slot(p, campo)
    if not x: return None
    r = rec(E, x['chave'])
    if not r: return None
    graus = {k: g.get('grau', 0) for k, g in _assin_de(p, x['chave']).items()}
    d = TC.ficha_de(r, graus, x.get('degrau') or 0, (x.get('voto') or {}).get('qual'), segunda=campo == 'classe2', apagada=x.get('apagada'))
    d['linha'] = list(x.get('linha') or [])
    return d


def da_ficha(E, pid):
    """a classe na ficha de luta e de ofício: {chave, raridade, nome, degrau, apagada, voto, passivas (os números de luta), oficio, fraqueza, propria_graus, segunda, chama, ...};
    None sem classe. A apagada não dá nada"""
    p = E['gente'][pid]; d = _ficha_slot(E, p, 'classe')
    if d is None: return None
    d['segunda'] = _ficha_slot(E, p, 'classe2')
    return d


def ficha(F, p):
    """(o gancho do pessoas.ficha) F['classe'] = a classe da ficha que o estado.lutador pôs; sem ela, a ficha de antes, igual"""
    if p.get('classe_ficha'): F['classe'] = p['classe_ficha']


def pontos_conta(F):
    """(o conta.py) o valor da classe na conta rápida da luta: o meio da faixa de entrada, nas classes com gancho e número de luta; 0 nas outras"""
    cf = F.get('classe') if isinstance(F, dict) else None
    if not cf or cf.get('apagada') or not cf.get('motor'): return 0.0
    ps = cf.get('passivas') or {}
    if not any((v if isinstance(v, (int, float)) and not isinstance(v, bool) else 0) for v in ps.values()) and not ps.get('robusta_fam') and not cf.get('chama') and cf.get('pendao') is None: return 0.0
    v = (TC.ESCADA.get(cf['raridade']) or {}).get('valor')
    return float((v[0] + v[1]) / 2) if v and v[0] is not None else 0.0


# ---------- A VIRADA ----------
def virada(E):
    """todo dia: a penitência vencida (a classe se perde e fecha; o Fiel abre a Cinza-de-Voto), a Única e a Lendária de morto sem dono. Toda semana: o mundo olha os rivais (a
    corrida) e a encomenda ao jogador. No fim da estação: as medidas"""
    dia = _hoje(E)
    for k, x in sorted((((E.get('mundo') or {}).get('classes') or {}).items())):
        if isinstance(x, dict) and x.get('dono') and E['gente'].get(x['dono'], {}).get('estado') == 'morto':
            estado.aplica(E, 'classe', [['mundo', 'classes', k, 'dono', 'poe', None]], texto=f"{_nome(E, k)} volta sem dono (morreu quem a tinha)")
    for pid, p in sorted(E['gente'].items()):
        if not (isinstance(p, dict) and p.get('estado') == 'vivo'): continue
        for campo in ('classe2', 'classe'):
            x = _slot(p, campo)
            if x and x.get('apagada') and dia > (x['apagada'].get('ate') or 0):
                ef = perde(E, pid, 'o voto quebrado sem penitência', campo=campo)
                if x['chave'] == 'fiel_santuario' and p.get('jogador') and 'cinza_voto' not in (p.get('classes_fechadas') or []): ef += _oferta_ef(E, pid, 'cinza_voto')
                estado.aplica(E, 'classe', ef, onde=p['lugar'], quem=[pid], texto=f"{p['nome']} perde {_nome(E, x['chave'])}: o voto quebrado, sem penitência")
                p = E['gente'][pid]
    if not (E.get('mundo') or {}).get('meta'): return
    if (dia - 1) % M.SEMANA == 0:
        for pid, p in sorted(E['gente'].items()):
            if isinstance(p, dict) and p.get('rival') and p.get('estado') == 'vivo' and not p.get('jogador'): reconhece(E, pid)
        encomenda(E)
    if (dia - 1) % M.ESTACAO == 0 and dia > 1: medidas(E)


def encomenda(E):
    """(8.9) toda semana, 1 em 4: a encomenda da classe na caixa do jogador (a peça da raridade dela, em 14 dias, pelo preço da loja)"""
    import caixa, tabelas_mercado as C
    pid = estado.eu(E)
    if not pid or not caixa.tem(E): return None
    p = E['gente'][pid]; x = _slot(p)
    if not x or x.get('apagada') or estado.sorte(E, f'encomenda|{pid}').random() >= TC.ENCOMENDA_CHANCE: return None
    r = rec(E, x['chave']); cat = TC.ENCOMENDA_CAT.get(r['raridade'])
    import tabelas as T
    pede = f"uma peça {T.CATS[cat]} da mão de {r['nome']}" if cat is not None else f"um conserto da mão de {r['nome']}"
    paga = max(1, int(round(C.valor_peca(cat, 1, 1)))) if cat is not None else 5
    enc = dict(dia=_hoje(E), prazo=_hoje(E) + TC.ENCOMENDA_PRAZO, cat=cat, paga=paga)
    return caixa.nova(E, p['lugar'], pede, _hoje(E) + TC.ENCOMENDA_PRAZO, {'a': f'aceito (paga {paga})', 'b': 'recuso'},
                      {'a': [['pessoa', pid, 'marca.encomenda', 'poe', enc]], 'b': []}, 'b', motivo='a classe dele é conhecida', tipo='classe')


# ---------- A MESA ----------
def linha(E, pid):
    """a linha da classe: 'CLASSE: o Malhador (Comum) · Firmada · o Malho Quente no Adepto, 31 de 80 marcas · para Plena: ...'"""
    import habilidade
    p = E['gente'][pid]; out = []
    for campo in ('classe', 'classe2'):
        x = _slot(p, campo)
        if not x: continue
        r = rec(E, x['chave']) or {}; t = f"{'SEGUNDA CLASSE' if campo == 'classe2' else 'CLASSE'}: {_g(r.get('nome', x['chave']))} ({r.get('raridade', '?')}) · {TC.DEGRAUS[x.get('degrau') or 0]}"
        if x.get('voto'): t += f" · o voto: {TC.VOTOS[x['voto']['qual']]['nome']}"
        for k, g in _assin_de(p, x['chave']).items():
            gr = g.get('grau', 0); t += f" · {H.HABILIDADES[k]['nome']} no {H.GRAUS[gr]}" + (f", {g.get('marcas', 0)} de {habilidade.pede_marcas(p, k, gr + 1)} marcas" if gr < H.GM else '')
        if x.get('apagada'): t += f" · APAGADA até o Dia {x['apagada'].get('ate')} (a penitência: um feito de dureza {TC.DUREZA_PENITENCIA} a serviço do voto)"
        elif (x.get('degrau') or 0) < 2:
            n, falta = _degrau_falta(E, pid, campo)
            t += f" · para {TC.DEGRAUS[n]}: {', '.join(falta) or 'pronto (classe.py degrau)'}"
        out.append(t)
    return '\n'.join(out) if out else f"CLASSE: nenhuma (o mundo reconhece quando as chaves fecham)"


def _abertas(E, pid):
    p = E['gente'][pid]; dia = _hoje(E)
    return [(k, o) for k, o in sorted((_m(p).get('ofertas') or {}).items()) if isinstance(o, dict) and o.get('dia', dia + 1) <= dia <= o.get('ate', -1)]


def voce(E):
    pid = estado.eu(E)
    if not pid: return []
    L = [linha(E, pid)]
    for k, o in _abertas(E, pid): L.append(f"OFERTA ABERTA (até o Dia {o['ate']}): " + oferta_texto(E, pid, k).replace('\n', ' · '))
    return L


def mesa(E):
    """as ofertas abertas do jogador, cada uma com o que dá, custa e deixa, e a pergunta"""
    pid = estado.eu(E)
    if not pid: return []
    L = []
    for k, o in _abertas(E, pid):
        L.append(f"**A oferta** ({_nome(E, k)}, até o Dia {o['ate']}; `classe.py aceita {pid} {k} aceito` ou `classe.py recusa {pid} {k}`):")
        L += ['  ' + x for x in oferta_texto(E, pid, k).split('\n')]
    return L


def so_mestre(E):
    """SÓ O MESTRE: as classes da gente, as secretas perto de abrir, o prazo da cadeia, os feitos tortos deste mundo, os donos das Únicas e das Lendárias"""
    L = [f"OS FEITOS TORTOS DESTE MUNDO: {', '.join(TC.tortos_vale(semente(E)))}"]
    W = (E.get('mundo') or {}); donos = [(k, x.get('dono')) for k, x in sorted((W.get('classes') or {}).items()) if isinstance(x, dict) and x.get('dono')]
    if donos: L.append('DONOS: ' + ' · '.join(f"{_nome(E, k)}: {E['gente'].get(d, {}).get('nome', d)}" for k, d in donos))
    for k, x in sorted((W.get('oculto') or {}).items()):
        if k.startswith('cadeia_') and isinstance(x, dict):
            q = E['gente'].get(k[7:], {}); L.append(f"A CADEIA de {q.get('nome', k[7:])} ({_nome(E, x.get('classe'))}): o prazo vence no Dia {x.get('ate')}")
    gente = [(pid, p) for pid, p in sorted(E['gente'].items()) if isinstance(p, dict) and p.get('estado') == 'vivo' and _slot(p)]
    if gente: L.append('A GENTE COM CLASSE: ' + ' · '.join(f"{p['nome']}: {_nome(E, _slot(p)['chave'])}" + (' (apagada)' if _slot(p).get('apagada') else '') for pid, p in gente[:40])
                       + (f" (e mais {len(gente) - 40})" if len(gente) > 40 else ''))
    eu = estado.eu(E)
    if eu:
        perto = []
        for k in _candidatas(E, eu):
            r = rec(E, k)
            vale = TC.tortos_vale(semente(E))
            if r and r.get('secreta') and all(c[1] in vale for c in (r.get('chaves') or {}).get('feito', ()) if c[0] == 'torto'):
                c = chaves(E, eu, k)
                if c['numero'] and not c['feito']: perto.append(f"{r['nome']} ({'; '.join(c['falta'])})")
        if perto: L.append('AS SECRETAS PERTO DE ABRIR (o jogador): ' + ' · '.join(perto))
    return L


def retomar(E):
    pid = estado.eu(E)
    if not pid: return []
    return [linha(E, pid)] + [f"oferta aberta: {_nome(E, k)} (até o Dia {o['ate']})" for k, o in _abertas(E, pid)]


def recusa_fecha(E):
    """o turno não fecha com uma oferta de classe aberta sem pergunta (a pergunta da caixa dela, ou uma pergunta que diz a classe)"""
    pid = estado.eu(E)
    if not pid: return []
    qs = (E.get('turno') or {}).get('perguntas') or []; cx = (E.get('mundo') or {}).get('caixa') or {}
    ligadas = {(cx.get(q.get('caixa')) or {}).get('classe') for q in qs} | {q.get('classe') for q in qs}
    return [f"a oferta de {_nome(E, k)} está aberta e não está nas perguntas: `caixa.py pergunta XID` (ou uma pergunta que a diga)" for k, o in _abertas(E, pid) if k not in ligadas]


def ver(E, chave):
    r = rec(E, chave) or sys.exit(f'não há a classe "{chave}" neste mundo')
    L = [f"{_g(r['nome'])} [{chave}] · {r['raridade']} · mães: {', '.join(r['maes'])}" + (' · SECRETA' if r.get('secreta') else ''),
         f"assinaturas: {', '.join(_assin_nomes(r))} (entram no {H.GRAUS[TC.entra_grau(r)]}; teto {H.GRAUS[TC.teto_assin(r, None)]})"]
    if r['passivas']: L.append('passivas: ' + ' · '.join(f"{TC.PASSIVAS[x]['nome']}: {TC.PASSIVAS[x]['frase']}" + ('' if TC.PASSIVAS[x].get('motor') else f" {TC.EM_CENA}") for x in r['passivas'] if x in TC.PASSIVAS))
    L.append(f"fraqueza: {(r.get('fraqueza') or {}).get('frase', '—')}")
    if r.get('voto'): L.append('voto: ' + ' ou '.join(TC.VOTOS[v]['nome'] for v in r['voto']))
    if r.get('fardo'): L.append(f"fardo: {r['fardo']}")
    if r.get('chaves'):
        ch = r['chaves']; L.append('chaves: ' + '; '.join(_cond_diz(E, c) for c in tuple(ch['numero']) + tuple(ch['feito'])) + ('; o segredo' if ch.get('segredo') else ''))
    elif r.get('abre'): L.append(f"abre: {r['abre']}")
    if r.get('pista'): L.append(f"a pista: {r['pista']}")
    return '\n'.join(L)


# ---------- a linha de comando ----------
def main(a):
    if not a: print(__doc__); return
    op = dict(x.split('=', 1) for x in a if '=' in x); pos = [x for x in a if '=' not in x]
    E = estado.carrega(); eu = estado.eu(E)
    def pid_(i):
        q = pos[i] if len(pos) > i else (op.get('quem') or eu)
        if q not in E['gente']: sys.exit(f'não há a pessoa "{q}"')
        return q
    c = pos[0]; out = None
    if c == 'ver':
        if len(pos) > 1: print(ver(E, pos[1])); return
        print(linha(E, op.get('quem') or eu)); return
    if c in ('mesa', 'mestre'): print('\n'.join(mesa(E) if c == 'mesa' else so_mestre(E)) or '(nada)'); return
    if c == 'reconhece': ks = reconhece(E, pid_(1)); out = ('o mundo reconhece: ' + ', '.join(_nome(E, k) for k in ks)) if ks else 'nada fechou ainda.'
    elif c == 'aceita' and len(pos) >= 4: out = aceita(E, pid_(1), pos[2], pos[3], op.get('voto'))
    elif c == 'segunda' and len(pos) >= 4: out = segunda(E, pid_(1), pos[2], pos[3], op.get('voto'))
    elif c == 'recusa' and len(pos) >= 3: out = recusa(E, pid_(1), pos[2])
    elif c == 'exame' and len(pos) >= 4: out = exame(E, pid_(1), pos[2], pos[3], op.get('item'), op.get('como', ''))
    elif c == 'prova' and len(pos) >= 3:
        ps = pos[3] if len(pos) > 3 else None
        if ps not in (None, 'passou', 'falhou', 'chance'): sys.exit('a prova do Mestre: passou ou falhou')
        if ps == 'chance': print(prova_chance(E, pid_(1), pos[2], op.get('item'))[1]); return
        out = prova(E, pid_(1), pos[2], op.get('item'), None if ps is None else ps == 'passou')
    elif c == 'degrau': out = degrau(E, pid_(1))
    elif c == 'quebra' and len(pos) >= 3:
        pid = pid_(1); ef = quebra(E, pid, pos[2])
        if not ef: sys.exit('não há voto aceso para quebrar')
        estado.aplica(E, 'mestre', ef, quem=[pid], texto=f"o voto de {E['gente'][pid]['nome']} quebrou: {pos[2]}"); out = f"a classe de {E['gente'][pid]['nome']} apagou (a penitência: até o Dia {_hoje(E) + TC.DIAS_PENITENCIA})."
    elif c == 'penitencia': out = penitencia(E, pid_(1))
    elif c == 'licao' and len(pos) >= 4: out = licao(E, pid_(1), pos[2], pos[3])
    elif c == 'estuda' and len(pos) >= 3: out = estuda(E, pid_(1), pos[2])
    elif c == 'torto' and len(pos) >= 3: out = torto(E, pid_(1), pos[2])
    elif c == 'unica' and len(pos) >= 3: out = unica(E, pid_(1), pos[2])
    elif c == 'cadeia' and len(pos) >= 5 and pos[2] == 'obra': out = cadeia_obra(E, pid_(1), pos[3], pos[4])
    elif c == 'cadeia' and len(pos) >= 3: out = cadeia(E, pid_(1), pos[2], op.get('como', ''))
    elif c == 'visto' and len(pos) >= 3:
        pid = pid_(1); n = int(pos[3]) if len(pos) > 3 and pos[3].lstrip('-').isdigit() else 1
        estado.aplica(E, 'mestre', visto(E, pid, pos[2], n), quem=[pid], texto=f"o Mestre soma o trabalho visto de {E['gente'][pid]['nome']}: {TC.VISTO[pos[2]]['como']} +{n}")
        out = f"{E['gente'][pid]['nome']}: {TC.VISTO[pos[2]]['como']}, {_visto_n(E['gente'][pid], pos[2])}."
    else: print(__doc__); return
    estado.grava(E); print(out)


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    main(sys.argv[1:])
