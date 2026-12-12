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
  python3 classe.py prova PID CHAVE [chance] [item=IID] [cenario=ARQ] [passou|falhou]     a prova da Rara (uma vez só; a chance antes): a rolada (a primeira
                                                 gravação da peça item=, que o encanto.py gravar fecha), a da luta (declara com o cenário da luta que a fecha) ou a do Mestre
  python3 classe.py entrega PID [item=IID] [como="..."]   a encomenda aceita, no prazo: a peça pedida (ou o conserto da Comum, que o Mestre diz); paga com a prata do lugar
  python3 classe.py degrau PID [campo=classe2]   o degrau seguinte (Firmada, Plena), se as assinaturas e o feito pedem (a luta e a obra marcam o feito sozinhas)
  python3 classe.py feito PID DUREZA [noticia] [campo=classe2]   SÓ O MESTRE: o feito com a classe que o script não vê (a cena, a fala; dureza 3 Firmada, 5 e notícia Plena)
  python3 classe.py quebra PID "motivo"          SÓ O MESTRE: o voto quebrado que o script não vê (a classe apaga)
  python3 classe.py penitencia PID [campo=classe2]   SÓ O MESTRE: o feito de dureza 4 a serviço do voto (acende um degrau abaixo; a luta vencida de dureza 4 já acende)
  python3 classe.py licao PID MESTRE CHAVE       o segredo pela lição (10 blocos juntos; o mestre tem a classe ou a mão de Mestre na mãe, e o estima)
  python3 classe.py estuda PID IID               o segredo pelo escrito (30 blocos; o escrito com classe=CHAVE)
  python3 classe.py torto PID T                  SÓ O MESTRE: o feito torto feito (um dos 12 deste mundo)
  python3 classe.py unica PID CHAVE|MEDIDA       SÓ O MESTRE: o feito único feito (o caçador do único, o gravador do nome, o mata-serpe)
  python3 classe.py cadeia PID CHAVE [como="..."]  abre a cadeia da Lendária (a mão Lendária e o legado; o prazo em rolagem oculta)
  python3 classe.py cadeia PID obra IID LUGAR    a obra da cadeia (a peça Rara ou melhor da forja dele, de hoje ou de ontem)
  python3 classe.py segunda PID CHAVE aceito     o "aceito" da segunda classe (a oferta aberta para ela)
  python3 classe.py visto PID CONTA [N]          SÓ O MESTRE: o trabalho visto que o script não conta (guarda_dias, luta_lugar, negocio, foco, leva, rito)
  python3 classe.py mesa | mestre                as ofertas abertas, com a pergunta · o SÓ O MESTRE das classes, inteiro (os feitos tortos, a conta, a gente toda com o lugar)
"""
import os
import re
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


def _nota(E, txt):
    """a nota de SÓ O MESTRE no turno (o que o mundo tentou e não andou)"""
    t = E.get('turno')
    if isinstance(t, dict): t.setdefault('notas', []).append(f"(só o Mestre) {txt}")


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


VISTO_TREINO = dict(bancada='forja', bancada_couro='couro')      # (fase 4, C) a bancada: o treino do ofício já conta um por bloco de bancada (o oficio.continua)


def _num(x): return x if isinstance(x, (int, float)) and not isinstance(x, bool) else 0


def _visto_n(p, conta):
    """o trabalho visto contado: a marca (o gancho e o Mestre somam) e, na bancada, o treino do ofício (um por bloco de bancada, desde sempre)"""
    v = TC.VISTO.get(conta) or {}; n = _num(_m(p).get(v.get('marca') or f'visto_{conta}'))
    if conta in VISTO_TREINO: n += _num((p.get('treino') or {}).get(VISTO_TREINO[conta]))
    return n


def tem_nome(nm, texto):
    """(o conserto da fase 4) o nome no texto como palavra inteira: Rosa não está em Rosareu, nem Nora em Norado"""
    return bool(nm) and re.search(r'(?<!\w)' + re.escape(nm) + r'(?!\w)', texto or '') is not None


def _noticia(E, pid):
    """o feito do mundo (a Épica): uma notícia com a pessoa nela (quem, a alcunha dela, ou o nome no texto, como palavra inteira), na janela ou de peso PESO_FEITO_EPICA"""
    p = E['gente'][pid]; nm = p.get('nome') or ''
    for x in ((E.get('mundo') or {}).get('noticias') or {}).values():
        if not isinstance(x, dict) or not (x.get('janela') or (x.get('peso') or 0) >= TC.PESO_FEITO_EPICA): continue
        if x.get('quem') == pid or (x.get('alcunha') or {}).get('quem') == pid or tem_nome(nm, x.get('texto')): return True
    return False


def _sinete_fora(E, pid, cat):
    """(o Mestre de Molde, o conserto da fase 4) uma peça da categoria pedida ou melhor, com o sinete dele, nas mãos de outra pessoa viva"""
    for it in E['itens']['itens'].values():
        q = it.get('dono') if isinstance(it, dict) else None
        if it.get('sinete') == pid and (it.get('cat') or 0) >= cat and q not in (None, pid) and (E['gente'].get(q) or {}).get('estado') == 'vivo': return True
    return False


def voto_dias(E, pid):
    """(o Fiador, o conserto da fase 4) os dias do voto mantido: o voto aceso mais velho da pessoa (desde que tomou a classe, ou desde a penitência que o acendeu de novo); 0 sem voto aceso"""
    p = E['gente'][pid]; dias = [0]
    for campo in ('classe', 'classe2'):
        x = _slot(p, campo); v = (x or {}).get('voto')
        if x and not x.get('apagada') and isinstance(v, dict) and isinstance(v.get('desde'), int): dias.append(_hoje(E) - v['desde'])
    return max(dias)


def _cat_f(n):
    """a categoria dita de uma peça (no feminino: a peça Rara, Épica)"""
    import tabelas as T
    c = T.CATS[n] if isinstance(n, int) and 0 <= n < len(T.CATS) else str(n)
    return c[:-1] + 'a' if c.endswith('o') else c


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
    if t == 'sinete_fora': return _sinete_fora(E, pid, c[1])
    if t == 'voto_ano': return voto_dias(E, pid) >= c[1]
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
    if t == 'sinete_fora': return f"uma peça {_cat_f(c[1])} ou melhor com o sinete dele nas mãos de outro"
    if t == 'voto_ano': return f"um voto mantido por um ano ({c[1]} dias sem quebrar)"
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
    if segredo_aberto(E, pid, chave)[0]: sys.exit(f"{p['nome']} já sabe o segredo {estado.de_nome(r['nome'])}")
    if o.get('estado') != 'vivo': sys.exit(f"{o['nome']} não ensina: morreu")
    if estado.onde(E, mestre) != estado.onde(E, pid): sys.exit(f"{o['nome']} não está onde {p['nome']} está")
    tem = any(_slot(o, c) and _slot(o, c)['chave'] == chave and not _slot(o, c).get('apagada') for c in ('classe', 'classe2'))
    if not tem and not any(_mao(o, c) >= 6 for c in r['maes']): sys.exit(f"{o['nome']} não tem {r['nome']} nem a mão de Mestre numa mãe dela ({', '.join(r['maes'])})")
    op = gente.opiniao(E, mestre, pid)[0]
    if op < TC.OPINIAO_SEGREDO: sys.exit(f"{o['nome']} não ensina o segredo a quem não estima (a opinião dele: {op}; pede {TC.OPINIAO_SEGREDO})")
    n = TC.SEGREDO_BLOCOS['licao']
    feitos, pq = ato.passa(E, pid, n, 'estudar', esforco='leve', com=(mestre,), texto=f"{p['nome']} aprende com {o['nome']} o segredo {estado.de_nome(r['nome'])}")
    if feitos < n: return f"A lição parou no bloco {feitos} de {n} ({pq}): o segredo não passou (recomeça inteira)."
    estado.aplica(E, 'estudar', _segredo_ef(E, pid, chave, f'licao:{mestre}'), onde=p['lugar'], quem=[pid, mestre], texto=f"{p['nome']} sabe agora o segredo {estado.de_nome(r['nome'])} (de {o['nome']})")
    return f"{p['nome']} aprendeu com {o['nome']} o segredo {estado.de_nome(r['nome'])} ({n} blocos)."


def estuda(E, pid, iid):
    """o SEGREDO pelo escrito: 30 blocos no escrito que guarda a classe (o escrito com classe=CHAVE, na mão dele)"""
    import ato
    p = E['gente'][pid]; it = E['itens']['itens'].get(iid) or sys.exit(f'não há o item "{iid}"')
    if it.get('dono') != pid or it.get('tipo') != 'escrito' or not it.get('classe'): sys.exit(f"{it.get('nome', iid)} não é um escrito de classe na mão de {p['nome']}")
    chave = it['classe']; r = rec(E, chave) or sys.exit(f'a classe "{chave}" do escrito não existe neste mundo')
    if segredo_aberto(E, pid, chave)[0]: sys.exit(f"{p['nome']} já sabe o segredo {estado.de_nome(r['nome'])}")
    n = TC.SEGREDO_BLOCOS['escrito']
    feitos, pq = ato.passa(E, pid, n, 'estudar', esforco='leve', texto=f"{p['nome']} estuda {it['nome']}")
    if feitos < n: return f"O estudo parou no bloco {feitos} de {n} ({pq}): o segredo não passou (recomeça inteiro)."
    estado.aplica(E, 'estudar', _segredo_ef(E, pid, chave, f'escrito:{iid}'), onde=p['lugar'], quem=[pid], texto=f"{p['nome']} tirou do escrito o segredo {estado.de_nome(r['nome'])}")
    return f"{p['nome']} tirou de {it['nome']} o segredo {estado.de_nome(r['nome'])} ({n} blocos)."


# ---------- O RECONHECIMENTO E A OFERTA (8.2) ----------
def _volta(E, r, dia):
    """quando a oferta recusada (ou vencida) volta: 28 dias (Comum, Incomum, Rara), a estação seguinte (Épica); a secreta, a Única e a Lendária, não (None)"""
    if r.get('secreta'): return None
    v = (TC.ESCADA.get(r['raridade']) or {}).get('volta')
    if isinstance(v, int): return dia + v
    if v == 'estacao': return ((dia - 1) // M.ESTACAO + 1) * M.ESTACAO + 1
    return None


def _oferta_pode(E, pid, chave, r, segunda=False, medida=False, abre=False):
    """a classe pode ser oferecida agora? (não é dele, não fechou, não tem dono vivo, nenhuma oferta aberta, passou a volta). (O conserto da fase 4) medida: a Única que passa na
    medida (o dono velho a guarda até o "aceito" do novo); abre: a classe que abre pelo ato, sem chaves (a Cinza-de-Voto)"""
    p = E['gente'][pid]; dia = _hoje(E)
    if r['raridade'] in ('Mítica', 'Primordial') or not (r.get('chaves') or abre): return False
    if chave in (p.get('classes_fechadas') or []) or chave in _todas_de(p): return False
    W = ((E.get('mundo') or {}).get('classes') or {}).get(chave) or {}
    if W.get('fechada'): return False
    if r['raridade'] in ('Única', 'Lendária') and W.get('dono') not in (None, pid) and not (medida and r['raridade'] == 'Única'): return False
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
    tv = TC.tortos_vale(semente(E))
    if maes:
        forte = max(TT.CAMINHOS, key=lambda c: (_mao(p, c), -TT.CAMINHOS.index(c)))
        out += [f'torto:{t}:{forte}' for t in (_m(p).get('torto') or {}) if t in tv and not TC.TORTOS[t]['nucleo'] and f'torto:{t}:{forte}' in G]
    out += [TC.unica_de(m) for m in tuple(TC.MEDIDAS_UNICAS) + tuple(TC.FEITOS_UNICOS) if TC.unica_de(m) and TC.unica_de(m) not in TC.CLASSES]
    ca = _m(p).get('cadeia')
    if isinstance(ca, dict) and isinstance(ca.get('classe'), str) and ca['classe'] not in out: out.append(ca['classe'])
    return out


def reconhece(E, pid):
    """O MUNDO RECONHECE (no fim de cada ato; idempotente): a classe de raridade mais alta cujas chaves fecharam. O jogador recebe a OFERTA (marca.ofertas, a caixa e a pergunta);
    a gente a toma (aceita_npc). Uma por vez: nunca duas ofertas abertas da mesma classe. → [CHAVE] (vazia: nada)"""
    p = E['gente'].get(pid)
    if not isinstance(p, dict) or p.get('estado') != 'vivo': return []
    if not p.get('jogador'):                                # a gente: a oferta que a prova abriu, ela decide (aceita ou recusa, pela semente)
        for k, o in sorted((_m(p).get('ofertas') or {}).items()):
            if isinstance(o, dict) and o.get('ate', -1) >= _hoje(E) and rec(E, k): _npc_decide(E, pid, k, campo='classe2' if o.get('segunda') else 'classe'); return [k]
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
    else: _npc_decide(E, pid, k, campo='classe2' if sg else 'classe')
    return [k]


# (o conserto da fase 4) o evento da classe que a gente do mundo toma, recusa, perde ou passa sozinha é o mundo andando sozinho (tabelas_mundo.MUNDO_SOZINHO): não vai aos fatos do
# turno (a classe secreta da gente não vaza). Se o personagem está no evento (ele perde a Única, ou a toma), o evento é "classe", e vai aos fatos
MUNDO = 'classe_mundo'
LEVA_EMBORA = ('tropeiro',)          # (D5 2.4) a classe que leva a pessoa embora do lugar: a do voto da Estrada e a do tropeiro (anda com a tropa)


def _tipo(E, quem): return 'classe' if estado.eu(E) in quem else MUNDO


def npc_aceita(E, pid, chave):
    """(o conserto da fase 4; D5 2.4) a gente do mundo aceita ou recusa pela semente: aceita quase sempre (TC.NPC_ACEITA); o rival recusa mais o que não sobe a conta dele (a classe
    sem o campo de batalhar); quem tem família viva no lugar recusa mais a classe que o leva embora. A semente conta as recusas: a oferta que volta pode ter outra resposta → True"""
    import gente
    p = E['gente'][pid]; r = rec(E, chave) or {}; ch = TC.NPC_ACEITA
    # (o Mestre decidiu, junção da fase 4) o rival de tradição (o mago e o clérigo aventureiros: o caminho dele é a tradição) luta lançando e curando: para ele, a classe
    # de lançar ou de curar sobe a conta como a de batalhar. Antes, os 7 rivais que lançam recusavam 3 em 4 das classes da própria tradição
    luta = set(TC.CAMPOS_LUTA_RIVAL) | (set(TC.CAMPOS_LUTA_TRADICAO) if TC.GRUPO.get(_caminho_papel(p)) == 'tradicao' else set())
    if p.get('rival') and not (luta & set(r.get('campos') or ())): ch = TC.NPC_ACEITA_RIVAL_SEM_LUTA
    if 'estrada' in (r.get('voto') or ()) or chave in LEVA_EMBORA:
        aqui = estado.onde(E, pid)
        if any(estado.onde(E, q) == aqui for q in gente.parentes(E, pid)): ch = min(ch, TC.NPC_ACEITA_FAMILIA_ESTRADA)
    n = ((_m(p).get('ofertas') or {}).get(chave) or {}).get('recusas', 0)
    return estado.sorte_fixa(E, f'classe_aceita|{pid}|{chave}|{n}').random() < ch


def _npc_decide(E, pid, chave, campo='classe'):
    """a gente decide a classe que o mundo reconhece nela: aceita (aceita_npc) ou recusa (efeitos_recusa, num evento do mundo) → True se tomou"""
    if npc_aceita(E, pid, chave): aceita_npc(E, pid, chave, campo=campo); return True
    p = E['gente'][pid]
    estado.aplica(E, MUNDO, efeitos_recusa(E, pid, chave), onde=p['lugar'], quem=[pid], texto=f"{p['nome']} recusa {_nome(E, chave)}")
    return False


def _oferta_ef(E, pid, chave, prova=False, segunda=False):
    p = E['gente'][pid]; dia = _hoje(E); of = dict(_m(p).get('ofertas') or {}); velho = of.get(chave) or {}
    of[chave] = dict(dia=dia, ate=dia + 7, recusas=velho.get('recusas', 0), prova=bool(prova or velho.get('prova')), volta=None, **({'segunda': True} if segunda else {}))
    return [['pessoa', pid, 'marca.ofertas', 'poe', of]]


def _letras_voto(r):
    """(o conserto da fase 4) as letras da caixa de uma classe com voto: uma por voto (a, c, d, ...), e o b é sempre o "agora não" → {letra: voto}"""
    vs = tuple(r.get('voto') or ())
    return {l: v for l, v in zip(('a', 'c', 'd', 'e', 'f'), vs)}


def _abre_oferta(E, pid, chave, segunda=False, prova=False):
    """a oferta ao jogador: marca.ofertas (7 dias), a caixa (a = aceito, b = agora não; calar é recusar; a classe com voto tem uma letra por voto) e a pergunta do turno"""
    import caixa
    p = E['gente'][pid]; r = rec(E, chave); dia = _hoje(E)
    ef = _oferta_ef(E, pid, chave, prova=prova, segunda=segunda)
    # (a conferência do Dia 122) a secreta na caixa: "Pedra Velha pede que aceite o que mudou: algo mudou em você" (antes: "Pedra Velha pede algo mudou em você")
    pede = (f"que aceite o que mudou: {TC.SECRETA_FRASE}" if r.get('secreta') else f"que aceite {r['nome']} ({r['raridade']}{', a segunda classe' if segunda else ''}): o mundo o reconhece")
    xid = None
    if caixa.tem(E):
        lv = _letras_voto(r)
        ops = {l: f"aceito, com {TC.VOTOS[v]['nome']}" for l, v in lv.items()} if lv else {'a': 'aceito'}
        ops['b'] = 'agora não'; ops = dict(sorted(ops.items()))
        xid = caixa.nova(E, p['lugar'], pede, dia + 7, ops, {l: [] for l in ops}, 'b', motivo=oferta_texto(E, pid, chave), tipo='classe', mais=ef, classe=chave, votos=lv or None)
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
    um = len(r['assin']) == 1                               # (a conferência do Dia 122) a concordância: "o Malho Quente (entra no Iniciante, sobe até o Perito, e não ocupa vaga)"
    L.append(f"Dá: {', '.join(_assin_nomes(r))} ({'entra' if um else 'entram'} no {H.GRAUS[g]}, {'sobe' if um else 'sobem'} até o {H.GRAUS[topo]}, e não {'ocupa' if um else 'ocupam'} vaga)"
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
    if r['raridade'] == 'Lendária' and r.get('cadeia'): return 'legado'      # (fase 4, pacote D) só a Lendária da cadeia; a secreta Lendária (o Voltado da Cova, as do feito torto) entra pelo feito torto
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
        t = min(TC.teto_assin(r, k, segunda=campo == 'classe2'), H.TETO_TALENTO.get(talento.grau(p, habilidade.caminho_hab(p, k, classe=chave)), H.GM))      # (o conserto da fase 4) o caminho da classe
        ef.append(['pessoa', pid, 'habilidade', 'aprende', dict(chave=k, origem=f'classe:{chave}', **({'grau': min(g0, t)} if min(g0, t) else {}))])
    return ef


def _dono_vivo(E, chave):
    """o dono vivo de uma Única ou Lendária (mundo.classes), que ainda a tem; ou None"""
    dn = ((((E.get('mundo') or {}).get('classes') or {}).get(chave)) or {}).get('dono')
    q = E['gente'].get(dn) if isinstance(dn, str) else None
    if not (isinstance(q, dict) and q.get('estado') == 'vivo'): return None
    return dn if any((_slot(q, c) or {}).get('chave') == chave for c in ('classe', 'classe2')) else None


def _campo_de(p, chave): return next((c for c in ('classe', 'classe2') if (_slot(p, c) or {}).get('chave') == chave), None)


def tocados(ef):
    """as pessoas que os efeitos de classe tocam (o dono velho da Única entra no evento do "aceito")"""
    return list(dict.fromkeys(x[1] for x in ef if isinstance(x, (list, tuple)) and len(x) == 5 and x[0] == 'pessoa' and x[2] in ('classe', 'classe2')))


def _ferramenta_mestre(E, pid, r):
    """(o conserto da fase 4; 8.6, 9.2) o fim da cadeia: a ferramenta do mestre, Lendária, que só aceita o legatário (so_legatario). Só a Lendária da cadeia que tem ofício de
    ferramenta numa mãe (o Legatário: a forja); a outra (o Fiador) não tem ferramenta → [efeitos]"""
    import itens, tabelas_oficio as TO
    of = next((m for m in r['maes'] if m in TO.FERRAMENTA_OFICIOS), None)
    if not (r['raridade'] == 'Lendária' and r.get('cadeia') and of): return []
    it = itens.item('ferramenta', TC.CAT_FERRAMENTA_MESTRE, oficio=of, so_legatario=pid)
    it['nome'] = f"{it['nome']} do mestre"; it['dono'] = pid
    it['historia'] = [f"Dia {_hoje(E)}: a ferramenta do mestre passa a {E['gente'][pid]['nome']}, no fim da cadeia {estado.de_nome(r['nome'])} (só aceita o legatário)"]
    return [['item', 'nasce', it]]


def efeitos_aceita(E, pid, chave, campo=None, voto=None, ja=()):
    """os efeitos do "aceito" (num evento "classe"): deixa a velha (as assinaturas ficam na linha, ou viram comuns), toma a nova, as assinaturas, o dono da Única e da Lendária, a
    fama, o preço da Lendária, a oferta que fecha e a notícia. (O conserto da fase 4) o voto é o que ele escolheu (sem ele, nada entra); a Única que passa na medida sai do dono
    velho aqui, no "aceito" (ele a perde sem fechar); a Lendária da cadeia limpa a cadeia e traz a ferramenta do mestre"""
    import dons, noticias
    p = E['gente'][pid]; r = rec(E, chave); dia = _hoje(E); of = dict(_m(p).get('ofertas') or {}); o = of.get(chave) or {}
    campo = campo or ('classe2' if o.get('segunda') else 'classe')
    vs = tuple(r.get('voto') or ())
    if vs and voto not in vs:
        sys.exit(f"{_g(r['nome'])} pede um voto, escolhido no \"aceito\": " + ' · '.join(f"{v} ({TC.VOTOS[v]['nome']}: {TC.VOTOS[v]['frase']})" for v in vs)
                 + f" (classe.py aceita {pid} {chave} aceito voto=..., ou a letra do voto na caixa)")
    ef = []; linha = []
    if r['raridade'] == 'Única':                            # a Única que passa: o dono velho (vivo) a perde aqui, sem fechar (pode voltar a ela na medida)
        dn = _dono_vivo(E, chave)
        if dn and dn != pid: ef += perde(E, dn, f"{p['nome']} passou na medida", campo=_campo_de(E['gente'][dn], chave), fecha=False)
    velha, em_linha, comuns, somem = _deixa(E, pid, chave, campo)
    if velha:
        x = _slot(p, campo); ef.append(['pessoa', pid, campo, 'deixa', f'troca por {chave}'])
        if em_linha: linha = list(x.get('linha') or []) + [velha]
        ef += [['pessoa', pid, f'hab.{k}', 'comum', str(p['habilidades'][k]['origem']).split(':', 1)[1]] for k in comuns]
        ef += [['pessoa', pid, 'habilidade', 'esquece', k] for k in somem]
        if (rec(E, velha) or {}).get('raridade') in ('Única', 'Lendária'): ef.append(['mundo', 'classes', velha, 'dono', 'poe', None])
    v = voto if vs else None
    ef.append(['pessoa', pid, campo, 'toma', dict(chave=chave, via=_via(E, pid, r, o), voto=v, linha=linha)])
    ef += _ef_assin(E, pid, chave, r, campo)
    if r['raridade'] in ('Única', 'Lendária'): ef.append(['mundo', 'classes', chave, 'dono', 'poe', pid])
    if r['raridade'] == 'Lendária' and r.get('cadeia'):    # o fim da cadeia: a cadeia limpa (a marca e o prazo oculto) e a ferramenta do mestre
        ef += [['pessoa', pid, 'marca.cadeia', 'poe', None], ['mundo', 'oculto', f'cadeia_{pid}', 'poe', None]] + _ferramenta_mestre(E, pid, r)
    if (r.get('fraqueza') or {}).get('mao'):                # o preço da Lendária: a mão de arma da mãe volta um grau
        ma = p.get('maestria') or {}; armas = [m for m in r['maes'] if m in TT.MAOS]
        fams = sorted((f for a in armas for f in TT.MAOS[a] if (ma.get(f) or 0) >= 2), key=lambda f: (-(ma.get(f) or 0), f))
        if fams: ef.append(['pessoa', pid, f'maestria.{fams[0]}', 'soma', TC.PRECO_LENDARIA])
    if TC.FAMA.get(r['raridade']): ef += dons.fama(E, pid, TC.FAMA[r['raridade']])
    if chave in of: of.pop(chave); ef.append(['pessoa', pid, 'marca.ofertas', 'poe', of])
    # (a conferência do Dia 122) a secreta não vira notícia (32.14): o nome dela chegava à mesa do jogador ("Duarte é agora o Talhante da Verdade")
    if TC.RAR_N[r['raridade']] >= TC.RAR_N['Rara'] and not r.get('secreta'):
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
    if not (isinstance(o, dict) and o.get('dia', dia + 1) <= dia <= o.get('ate', -1)): sys.exit(f"{p['nome']} não tem a oferta {estado.de_nome(r['nome'])} aberta")
    campo = vagas_ok(E, pid, chave, campo)
    ef = efeitos_aceita(E, pid, chave, campo, voto)
    xid = _caixa_da(E, chave)
    if xid: ef.append(['mundo', 'caixa', xid, 'fim', 'poe', next((l for l, v in ((E['mundo']['caixa'][xid].get('votos') or {}).items()) if v == voto), 'a')])
    estado.aplica(E, 'classe', ef, onde=p['lugar'], quem=list(dict.fromkeys([pid] + tocados(ef))), texto=f"{p['nome']} aceita: é agora {r['nome']}" + (' (a segunda classe)' if campo == 'classe2' else ''))
    return f"{p['nome']} é agora {r['nome']} ({r['raridade']}). " + linha(E, pid)


def segunda(E, pid, chave, palavra='aceito', voto=None):
    """o "aceito" da SEGUNDA classe (a primeira Rara ou acima, Plena; o tributo: as assinaturas param no Mestre, duas fraquezas, dois votos)"""
    return aceita(E, pid, chave, palavra, voto, campo='classe2')


def aceita_npc(E, pid, chave, campo='classe', tipo=None):
    """a gente toma a classe sem oferta (o mundo a reconhece): esquece antes, pela semente, as comuns de grau mais baixo que passariam das vagas. (O conserto da fase 4) o evento é do
    mundo andando sozinho (classe_mundo), salvo se o personagem está nele (perde a Única para esta pessoa)"""
    p = E['gente'][pid]; r = rec(E, chave)
    comuns_agora, comuns = _vagas_depois(E, pid, chave, campo); sobra = len(comuns_agora) + len(comuns) - H.VAGAS; ef = []
    if sobra > 0:
        rr = estado.sorte_fixa(E, f'classe_esquece|{pid}|{chave}'); hb = p['habilidades']
        ordem = sorted(comuns_agora, key=lambda k: ((hb[k].get('grau', 0) if isinstance(hb[k], dict) else 0), rr.random()))
        ef += [['pessoa', pid, 'habilidade', 'esquece', k] for k in ordem[:sobra]]
    vs = tuple(r.get('voto') or ()); v = estado.sorte_fixa(E, f'classe_voto|{pid}|{chave}').choice(vs) if vs else None
    ef += efeitos_aceita(E, pid, chave, campo, v, ja=ef)
    quem = list(dict.fromkeys([pid] + tocados(ef)))
    estado.aplica(E, tipo or _tipo(E, quem), ef, onde=p['lugar'], quem=quem, texto=f"o mundo reconhece {p['nome']}: é agora {r['nome']}")


def efeitos_recusa(E, pid, chave):
    """a recusa (ou o "agora não"): a oferta fecha; volta no prazo da raridade (a secreta, a Única e a Lendária não voltam para ele; a Lendária conta a oferta e espera outra pessoa)"""
    p = E['gente'][pid]; r = rec(E, chave); of = dict(_m(p).get('ofertas') or {}); o = dict(of.get(chave) or {}); dia = _hoje(E)
    o.update(ate=-1, recusas=o.get('recusas', 0) + 1, volta=_volta(E, r, dia)); of[chave] = o
    ef = [['pessoa', pid, 'marca.ofertas', 'poe', of]]
    if r['raridade'] == 'Lendária': ef.append(['mundo', 'classes', chave, 'ofertas', 'poe', ((((E.get('mundo') or {}).get('classes') or {}).get(chave) or {}).get('ofertas') or 0) + 1])
    return ef


def recusa(E, pid, chave):
    p = E['gente'][pid]; r = rec(E, chave) or sys.exit(f'não há a classe "{chave}"'); o = (_m(p).get('ofertas') or {}).get(chave)
    if not (isinstance(o, dict) and o.get('ate', -1) >= _hoje(E)): sys.exit(f"{p['nome']} não tem a oferta {estado.de_nome(r['nome'])} aberta")
    ef = efeitos_recusa(E, pid, chave); xid = _caixa_da(E, chave)
    if xid: ef.append(['mundo', 'caixa', xid, 'fim', 'poe', 'b'])
    estado.aplica(E, 'classe', ef, onde=p['lugar'], quem=[pid], texto=f"{p['nome']} recusa {r['nome']}")
    v = ef[0][4][chave].get('volta'); seg = depois_da_resposta(E, pid, chave, False)
    return f"{p['nome']} recusou {r['nome']}." + (f" A oferta pode voltar no Dia {v}." if v else ' Ela não volta.') + (f" {seg}" if seg else '')


def depois_da_resposta(E, pid, chave, aceitou):
    """(o conserto da fase 4; a caixa e o recusa chamam, depois do evento) a Única recusada (ou calada) vai ao segundo da medida → a frase, ou ''"""
    r = rec(E, chave) or {}
    if aceitou or r.get('raridade') != 'Única': return ''
    med = _medida_da(r)
    if not med: return ''
    try: return unica_segundo(E, chave, med, pid)
    except SystemExit as x:
        _nota(E, f"a Única {_nome(E, chave)} não passou ao segundo da medida: {x}"); return ''


# ---------- O EXAME (Incomum) E A PROVA (Rara) ----------
def exame(E, pid, chave, quem, iid=None, como=''):
    """o EXAME da Incomum, sem dado: quem examina tem a mão de Mestre numa mãe, não o odeia (−2 ou mais), recebe um bloco do salário dele; a peça, se o exame é de peça.
    Reprovar não fecha."""
    p = E['gente'][pid]; r = rec(E, chave) or sys.exit(f'não há a classe "{chave}"'); q = E['gente'].get(quem) or sys.exit(f'não há a pessoa "{quem}"')
    X = TC.EXAMES.get(chave) or sys.exit(f"{_g(r['nome'])} não tem exame")
    if chave in (_m(p).get('exame') or {}): sys.exit(f"{p['nome']} já passou no exame {estado.de_nome(r['nome'])}")
    if quem == pid: sys.exit(f"{p['nome']} não examina a si mesmo: o exame é diante de outro")       # (o conserto da fase 4) as conferências da lição
    if q.get('estado') != 'vivo': sys.exit(f"{q['nome']} não examina: morreu")
    if estado.onde(E, quem) != estado.onde(E, pid): sys.exit(f"{q['nome']} não está onde {p['nome']} está")
    import gente
    mao = max([_mao(q, c) for c in r['maes']] + [0])
    if mao < 6: sys.exit(f"{q['nome']} não tem a mão de Mestre numa mãe {estado.de_nome(r['nome'])} ({', '.join(r['maes'])})")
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
    estado.aplica(E, 'classe', ef, onde=p['lugar'], quem=[pid, quem], texto=f"{p['nome']} passa no exame {estado.de_nome(r['nome'])} diante de {q['nome']}" + (f" ({como})" if como else ''))
    return f"{p['nome']} passou no exame {estado.de_nome(r['nome'])} (pagou {sal} a {q['nome']}). " + ('As chaves fecharam: o mundo reconhece no fim do ato.' if _fecham(E, pid, chave) else 'Falta: ' + '; '.join(chaves(E, pid, chave)['falta']))


def provas(p):
    """as provas da pessoa: marca.provas = {CHAVE: {dia, chance, item? (a rolada), cenario? e dureza? (a da luta), fim? ('passou' | 'falhou'), dia_fim?}}. (O conserto da fase 4)
    uma por classe: a prova de uma não apaga a de outra"""
    d = _m(p).get('provas')
    return dict(d) if isinstance(d, dict) else {}


def _prova_ef(E, pid, chave, **reg):
    pv = provas(E['gente'][pid]); x = dict(pv.get(chave) or {}); x.update(reg); pv[chave] = x
    return [['pessoa', pid, 'marca.provas', 'poe', pv]]


def _prova_peca(E, pid, iid, P):
    """(o Marcador) a peça da prova: a Incomum ou melhor que ele forjou, na mão dele, ainda sem encanto (a prova é a PRIMEIRA gravação dela)"""
    import encanto
    p = E['gente'][pid]
    if not iid: sys.exit(f"a prova é com a peça ({P['como']}): item=IID")
    it = E['itens']['itens'].get(iid) or sys.exit(f'não há o item "{iid}" no Livro de Itens')
    ch = encanto.chance_primeira(E, pid, iid)               # a peça de outro (ou abaixo da Incomum) é recusada aqui, com a frase
    if it.get('dono') != pid: sys.exit(f"{it['nome']} não está na mão de {p['nome']}")
    if it.get('encantos'): sys.exit(f"{it['nome']} já tem encanto: a prova é a primeira gravação da peça")
    return it, ch


def _prova_cenario(E, pid, cenario):
    """(a prova da luta) a chance e a dureza da luta do cenário, para o lado dele, pela conta rápida (a mesma do conta.py e da dureza da luta), antes de abrir a luta"""
    import ato, conta, tabelas_habilidades as TH
    if not cenario: sys.exit('a prova da luta se declara com o cenário da luta que a fecha: cenario=ARQ (o mesmo do `ato.py luta nova ARQ ...`)')
    C = ato.cenario(cenario); lados = {}
    for lado in ('A', 'B'): lados[lado] = [ato.lutador_do_cenario(E, d, cena=False) for d in C[lado]]
    meu = next((lado for lado in ('A', 'B') if any(isinstance(d, dict) and d.get('id') == pid for d in C[lado])), None)
    if not meu: sys.exit(f"{E['gente'][pid]['nome']} não está no cenário {cenario}: a prova é a luta dele")
    try: pa = conta.chance(lados['A'], lados['B'])
    except (KeyError, ValueError, ZeroDivisionError, TypeError): pa = 0.5
    ch = pa if meu == 'A' else 1 - pa
    return ch, TH.dureza(1 - ch), os.path.basename(cenario)


def prova_chance(E, pid, chave, iid=None, cenario=None):
    """a chance da PROVA, antes de tudo → (p, texto, exata). (O conserto da fase 4) a rolada (o Marcador) é a primeira gravação da peça: a chance exata é a da conta da gravação,
    aqui e hoje (a peça de outro, ou sem peça, é recusada). A da luta: a estimativa da conta rápida para a luta do cenário declarado. A do Mestre: não tem número."""
    P = TC.PROVAS.get(chave) or sys.exit(f"{_nome(E, chave)} não tem prova")
    if P['kind'] == 'rola':
        it, ch = _prova_peca(E, pid, iid, P)
        return ch, f"a chance exata: {round(100 * ch)}% (a primeira gravação de {it['nome']}, aqui e hoje: a conta da gravação; pega inteira, passou)", True
    if P['kind'] == 'luta':
        if not cenario: return None, f"a prova é a luta ({P['como']}): a chance é a da luta declarada (cenario=ARQ), uma estimativa", False
        ch, dz, _ = _prova_cenario(E, pid, cenario)
        return ch, f"a chance de vencer a luta do cenário {os.path.basename(cenario)}: {round(100 * ch)}%, dureza {dz} (a conta rápida, uma estimativa)", False
    if P['kind'] == 'mestre': return None, f"a prova é uma cena ({P['como']}): o Mestre diz se passou", False
    return None, 'a secreta não tem prova: é o feito torto', False


def prova(E, pid, chave, iid=None, passou=None, cenario=None):
    """A PROVA DA RARA: uma vez só, declarada antes (marca.provas), com a chance mostrada. (O conserto da fase 4) a rolada do Marcador é a primeira gravação da peça declarada
    (o encanto.remata a fecha: pegou inteira, passou); a da luta se declara com o cenário, e só a luta dele a fecha (o luta_fecha); a do Mestre, ele diz passou ou falhou.
    Declarada e ainda não feita, pode ser declarada de novo (nada rolou). Passou: a oferta nasce na hora. Falhou: a classe fecha para sempre."""
    p = E['gente'][pid]; r = rec(E, chave) or sys.exit(f'não há a classe "{chave}"'); P = TC.PROVAS.get(chave) or sys.exit(f"{_g(r['nome'])} não tem prova")
    if P['kind'] is None: sys.exit(f"{_g(r['nome'])} não tem prova: abre pelo feito torto")
    x = provas(p).get(chave) or {}
    if x.get('fim') or chave in (p.get('classes_fechadas') or []) or ((_m(p).get('ofertas') or {}).get(chave) or {}).get('prova'): sys.exit(f"a prova {estado.de_nome(r['nome'])} é uma vez só")
    if not all(cond(E, pid, c, chave) for c in r['chaves']['numero']): sys.exit(f"a prova pede antes a mão: {'; '.join(chaves(E, pid, chave)['falta'])}")
    dia = _hoje(E); outra = ' (a declarada antes, que não se fez, sai)' if x else ''
    if P['kind'] == 'luta':
        ch, dz, arq = _prova_cenario(E, pid, cenario); pede = (P.get('luta') or {}).get('dureza', 0)
        if dz < pede: sys.exit(f"a prova {estado.de_nome(r['nome'])} pede uma luta de dureza {pede}: a do cenário {arq} é de dureza {dz} (a chance de vencer: {round(100 * ch)}%)")
        estado.aplica(E, 'classe', _prova_ef(E, pid, chave, dia=dia, chance=round(ch, 4), cenario=arq, dureza=dz, item=None), onde=p['lugar'], quem=[pid],
                      texto=f"{p['nome']} declara a prova {estado.de_nome(r['nome'])}: {P['como']}")
        return (f"A prova {estado.de_nome(r['nome'])} está declarada{outra}: {P['como']}. A chance de vencer a luta do cenário {arq}: {round(100 * ch)}%, dureza {dz} (a conta rápida, "
                f"uma estimativa). Só a luta deste cenário a fecha (`ato.py luta nova {arq} ...`).")
    if P['kind'] == 'rola':
        it, ch = _prova_peca(E, pid, iid, P)
        estado.aplica(E, 'classe', _prova_ef(E, pid, chave, dia=dia, chance=round(ch, 4), item=iid, cenario=None), onde=p['lugar'], quem=[pid],
                      texto=f"{p['nome']} declara a prova {estado.de_nome(r['nome'])}: a primeira gravação de {it['nome']}")
        return (f"A prova {estado.de_nome(r['nome'])} está declarada{outra}: a primeira gravação de {it['nome']} ({iid}). A chance exata: {round(100 * ch)}% (a conta da gravação, aqui e hoje). "
                f"A gravação dela fecha a prova (`encanto.py gravar {pid} {iid} FEITIÇO`): pegou inteira, passou; senão, {r['nome']} fecha para sempre.")
    if passou is None: sys.exit(f"a prova {estado.de_nome(r['nome'])} é do Mestre: classe.py prova {pid} {chave} passou|falhou")
    estado.aplica(E, 'classe', _prova_ef(E, pid, chave, dia=dia, chance=None, fim='passou' if passou else 'falhou', dia_fim=dia) + prova_fecha(E, pid, passou, chave=chave),
                  onde=p['lugar'], quem=[pid], texto=f"a prova {estado.de_nome(r['nome'])}: {'passou' if passou else 'falhou'}")
    if passou and p.get('jogador'): _abre_oferta(E, pid, chave, prova=True)
    return f"{p['nome']} passou na prova {estado.de_nome(r['nome'])}: a oferta está aberta (classe.py aceita {pid} {chave} aceito)." if passou else f"{p['nome']} falhou a prova: {r['nome']} fechou para sempre."


def prova_fecha(E, pid, passou, ja=(), chave=None):
    """o fim da prova (o luta_fecha, a gravação, o Mestre): passou, a oferta nasce (prova=True); falhou, a classe fecha"""
    if not chave: return []
    if passou: return _oferta_ef(E, pid, chave, prova=True)
    return [['pessoa', pid, 'classe', 'fecha', chave]]


def prova_obra(E, pid, iid, pegou):
    """(o encanto.remata, depois do evento da gravação) a prova do Marcador declarada nesta peça: a gravação a fecha (pegou inteira: passou; senão, falhou) → a frase, ou ''"""
    p = E['gente'].get(pid) or {}
    if not vale(E) or p.get('estado') != 'vivo': return ''
    for chave, x in sorted(provas(p).items()):
        if (TC.PROVAS.get(chave) or {}).get('kind') != 'rola' or x.get('fim') or x.get('item') != iid: continue
        nm = (E['itens']['itens'].get(iid) or {}).get('nome', iid); dia = _hoje(E)
        ef = _prova_ef(E, pid, chave, fim='passou' if pegou else 'falhou', dia_fim=dia) + prova_fecha(E, pid, pegou, chave=chave)
        estado.aplica(E, 'classe', ef, onde=p['lugar'], quem=[pid], texto=f"a prova {estado.de_nome(_nome(E, chave))}, a primeira gravação de {nm}: {'passou' if pegou else 'falhou'}")
        if pegou and p.get('jogador'): _abre_oferta(E, pid, chave, prova=True)
        return (f"A PROVA {estado.de_nome(_nome(E, chave))}: passou (a gravação pegou inteira). A oferta está aberta (`classe.py aceita {pid} {chave} aceito`, ou a caixa)." if pegou
                else f"A PROVA {estado.de_nome(_nome(E, chave))}: falhou (a gravação não pegou inteira). {_g(_nome(E, chave))} fechou para sempre.")
    return ''


# ---------- OS DEGRAUS, O VOTO, A PERDA ----------
def _assin_de(p, chave): return {k: g for k, g in (p.get('habilidades') or {}).items() if isinstance(g, dict) and g.get('origem') == f'classe:{chave}'}


def _solta(k): return TC.propria_solta((k, H.HABILIDADES.get(k, {})))


def alvo_solta(p, r, k, n, campo='classe'):
    """(o Mestre decidiu, Dia 122) o grau a que a própria solta (a que o motor não conta) sobe no degrau n: o que o degrau pede, ou o teto dela nesta pessoa (a classe, o talento)
    se é menor"""
    import habilidade
    return min(TC.grau_degrau(r, k, n, segunda=campo == 'classe2'), habilidade.teto_de(p, k))


def _degrau_falta(E, pid, campo='classe'):
    import habilidade
    p = E['gente'][pid]; x = _slot(p, campo); r = rec(E, x['chave']); n = (x.get('degrau') or 0) + 1; falta = []
    if n > 2: return n, ['já é Plena']
    for k, g in _assin_de(p, x['chave']).items():
        if _solta(k): continue                              # (o Mestre decidiu, Dia 122) a própria que o motor não conta não segura o degrau: sobe com ele
        pede = min(TC.grau_degrau(r, k, n, segunda=campo == 'classe2'), habilidade.teto_de(p, k, g))      # (o conserto da fase 4) ou o teto dela nesta pessoa (o talento), se é menor
        if g.get('grau', 0) < pede: falta.append(f"{H.HABILIDADES[k]['nome']} no {H.GRAUS[pede]}")
    fc = _m(p).get(f'feito_{campo}') or {}; dz = TC.FIRMADA['dureza'] if n == 1 else TC.PLENA['dureza']
    if not isinstance(fc, dict) or fc.get('chave', x['chave']) != x['chave']: fc = {}
    if (fc.get('dureza_max') or 0) < dz or (n == 2 and not fc.get('noticia')): falta.append(f"um feito de dureza {dz} com ela" + (' que vire notícia' if n == 2 else ''))
    return n, falta


def degrau(E, pid, campo='classe'):
    """o DEGRAU seguinte (Firmada: as assinaturas no Adepto e um feito de dureza 3; Plena: no Mestre, ou no teto, e um feito de dureza 5 que vira notícia). (O Mestre decidiu,
    Dia 122) a própria que o motor não conta sobe com o degrau, no mesmo evento (no Mestre, com o feito da Plena). (O conserto da fase 4) a fama e a notícia da Plena, uma vez por
    classe (marca.plenas): a que apagou e voltou a subir não paga de novo"""
    import dons, noticias
    p = E['gente'][pid]; x = _slot(p, campo) or sys.exit(f"{p['nome']} não tem classe")
    if x.get('apagada'): sys.exit(f"a classe de {p['nome']} está apagada: não sobe")
    n, falta = _degrau_falta(E, pid, campo)
    if falta: sys.exit(f"{TC.DEGRAUS[min(n, 2)]} pede: {'; '.join(falta)}")
    r = rec(E, x['chave']); dia = _hoje(E); ef = [['pessoa', pid, campo, 'degrau', n]]; sobem = []
    for k, g in sorted(_assin_de(p, x['chave']).items()):
        if not _solta(k): continue
        alvo = alvo_solta(p, r, k, n, campo)
        if alvo <= g.get('grau', 0): continue
        ef.append(['pessoa', pid, f'hab.{k}', 'grau', alvo]); sobem.append(f"{H.HABILIDADES[k]['nome']} no {H.GRAUS[alvo]}")
        if alvo >= 4 and len(g.get('feitos') or []) < alvo - 3: ef.append(['pessoa', pid, f'hab.{k}', 'feito', dict(dia=dia, como=f"{r['nome']} plena: o feito da classe")])
    plenas = _m(p).get('plenas') if isinstance(_m(p).get('plenas'), dict) else {}
    if n == 2 and x['chave'] not in plenas:
        if TC.FAMA.get(r['raridade']): ef += dons.fama(E, pid, TC.FAMA[r['raridade']])
        if not r.get('secreta'):                            # (a conferência do Dia 122) a secreta não vira notícia (32.14); e a concordância: "a Sangradeira plena"
            ef += noticias.nova(E, estado.onde(E, pid), f"{p['nome']} é {r['nome']} {'plena' if r['nome'].startswith('a ') else 'pleno'}", peso=2, tags=('classe',), ja=ef, quem=pid)
        ef.append(['pessoa', pid, 'marca.plenas', 'poe', dict(plenas, **{x['chave']: dia})])
    estado.aplica(E, 'classe', ef, onde=p['lugar'], quem=[pid], texto=f"{p['nome']}: {r['nome']} {TC.DEGRAUS[n]}")
    return f"{p['nome']}: {r['nome']}, agora {TC.DEGRAUS[n]}." + (f" Sobem com ela: {', '.join(sobem)}." if sobem else '')


def quebra(E, pid, motivo, ja=(), campo='classe'):
    """o VOTO QUEBRADO: a classe apaga na hora (as assinaturas dormem, a passiva some) por 28 dias → efeitos (vão no evento que viu: a luta, ou o do Mestre)"""
    p = E['gente'][pid]; x = _slot(p, campo)
    if not x or x.get('apagada') or not (x.get('voto') or (rec(E, x['chave']) or {}).get('voto_fixo')): return []
    return [['pessoa', pid, campo, 'apaga', dict(dia=_hoje(E), motivo=str(motivo))]]


def penitencia(E, pid, campo='classe'):
    """a PENITÊNCIA no prazo (o Mestre confirma o feito de dureza 4 a serviço do voto, ou o luta_fecha o vê): acende um degrau abaixo. (O conserto da fase 4) a penitência custa:
    o feito do degrau volta a zero (subir de novo pede um feito novo), e o voto conta de novo do dia em que acendeu"""
    p = E['gente'][pid]; x = _slot(p, campo) or sys.exit(f"{p['nome']} não tem classe")
    ap = x.get('apagada') or sys.exit(f"a classe de {p['nome']} não está apagada")
    if _hoje(E) > ap.get('ate', 0): sys.exit(f"o prazo da penitência passou (Dia {ap.get('ate')}): a classe se perde na virada")
    estado.aplica(E, 'classe', _acende_ef(pid, campo), onde=p['lugar'], quem=[pid], texto=f"{p['nome']} cumpre a penitência: a classe acende")
    return f"{p['nome']} cumpriu a penitência: {_nome(E, x['chave'])} acende, {TC.DEGRAUS[max(0, (x.get('degrau') or 0) - 1)]}. O feito do degrau volta a zero."


def _acende_ef(pid, campo):
    return [['pessoa', pid, campo, 'acende', {}], ['pessoa', pid, f'marca.feito_{campo}', 'poe', None]]


def perde(E, pid, motivo, ja=(), campo='classe', fecha=True, fora=None):
    """a classe PERDIDA (o voto sem penitência, a Única passada): deixa, as assinaturas viram comuns (o apelão e as próprias somem), fecha, e o mundo tira o dono → efeitos.
    (O conserto da fase 4) a Única passada na medida não fecha (fecha=False: ele pode voltar a ela). As 6 vagas: as que viram comuns e as comuns que ele já tem passam de 6? As
    de grau menor (a que vira comum conta no Perito, onde ela para; o empate pela semente) são esquecidas; os nomes vão para a lista `fora`, se veio"""
    p = E['gente'][pid]; x = _slot(p, campo)
    if not x: return []
    velhas = {x['chave']} | set(x.get('linha') or []); hb = p.get('habilidades') or {}; viram = []; somem = []
    for k, g in sorted(hb.items()):
        if isinstance(g, dict) and g.get('classe') and str(g.get('origem')).split(':', 1)[-1] in velhas:
            (somem if H.apelao(k) or H.HABILIDADES.get(k, {}).get('propria') else viram).append(k)
    comuns = sorted(k for k, g in hb.items() if not (isinstance(g, dict) and g.get('classe')))
    sobra = len(comuns) + len(viram) - H.VAGAS; sai = set()
    if sobra > 0:
        R = estado.sorte_fixa(E, f'classe_perde|{pid}|{x["chave"]}|{_hoje(E)}'); sorte = {k: R.random() for k in comuns + viram}
        gr = lambda k: min((hb[k] or {}).get('grau', 0), 3) if k in viram else ((hb[k] or {}).get('grau', 0) if isinstance(hb[k], dict) else 0)
        sai = set(sorted(comuns + viram, key=lambda k: (gr(k), sorte[k], k))[:sobra])
    ef = [['pessoa', pid, campo, 'deixa', str(motivo)]]
    for k in somem: ef.append(['pessoa', pid, 'habilidade', 'esquece', k])
    for k in viram: ef.append(['pessoa', pid, 'habilidade', 'esquece', k] if k in sai else ['pessoa', pid, f'hab.{k}', 'comum', str(hb[k]['origem']).split(':', 1)[1]])
    for k in comuns:
        if k in sai: ef.append(['pessoa', pid, 'habilidade', 'esquece', k])
    if fecha: ef.append(['pessoa', pid, 'classe', 'fecha', x['chave']])
    if (rec(E, x['chave']) or {}).get('raridade') in ('Única', 'Lendária'): ef.append(['mundo', 'classes', x['chave'], 'dono', 'poe', None])
    if fora is not None: fora.extend(H.HABILIDADES[k]['nome'] for k in sorted(sai))
    return ef


# ---------- AS MARCAS DO MESTRE: o feito torto, o feito único ----------
def torto(E, pid, T):
    p = E['gente'][pid]
    if T not in TC.tortos_vale(semente(E)): sys.exit(f'"{T}" não é um dos 12 feitos tortos deste mundo (classe.py mestre)')
    d = dict(_m(p).get('torto') or {}); d[T] = _hoje(E)
    estado.aplica(E, 'mestre', [['pessoa', pid, 'marca.torto', 'poe', d]], onde=p['lugar'], quem=[pid], texto=f"o Mestre marca um feito torto de {p['nome']}")      # (o conserto da fase 4) o texto não diz qual: o segredo fica no efeito (SÓ O MESTRE)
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
    d = teste.rola(E, f"o prazo da cadeia {estado.de_nome(r['nome'])} (2d20 dias)", 'Vontade', 0, quem=pid, oculto=True)
    dias = sum(d['dados'][0]) + sum(d['dados'][1])
    ef = [['mundo', 'oculto', f'cadeia_{pid}', 'poe', dict(ate=_hoje(E) + dias, classe=chave)],
          ['pessoa', pid, 'marca.cadeia', 'poe', dict(classe=chave, obras=[], faltam=TC.CADEIA_OBRAS, dia=_hoje(E), como=como or 'o legado')]]
    if k0 not in hb: ef.append(['pessoa', pid, 'habilidade', 'aprende', dict(chave=k0, origem=f'legado:{chave}')])
    estado.aplica(E, 'classe', ef, onde=p['lugar'], quem=[pid], texto=f"{p['nome']} abre a cadeia {estado.de_nome(r['nome'])}")
    return f"{p['nome']} abriu a cadeia {estado.de_nome(r['nome'])}: {H.HABILIDADES[k0]['nome']} entra no Iniciante, pelo legado; faltam {TC.CADEIA_OBRAS} obras do mestre (o prazo, rolagem oculta)."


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
    estado.aplica(E, 'classe', ef, onde=lugar or p['lugar'], quem=[pid], texto=f"a obra {len(novo['obras'])} de {TC.CADEIA_OBRAS} da cadeia {estado.de_nome(r['nome'])}: {it['nome']}")
    if novo['faltam'] == 0 and _oferta_pode(E, pid, ca['classe'], r):      # (o conserto da fase 4) a oferta com a caixa e a pergunta, depois do evento (senão, o fim do ato a reconhece)
        if p.get('jogador'): _abre_oferta(E, pid, ca['classe'])
        else: _npc_decide(E, pid, ca['classe'])
    return f"{it['nome']} conta para a cadeia ({len(novo['obras'])} de {TC.CADEIA_OBRAS})." + (" A cadeia fechou: a oferta está aberta." if novo['faltam'] == 0 else '')


# ---------- AS MEDIDAS (8.8): a Única com quem lidera no fim da estação ----------
def _medida_da(r):
    """a medida (ou o feito único) da Única: o ('medida', M) do feito dela"""
    return next((c[1] for c in ((r or {}).get('chaves') or {}).get('feito') or () if c[0] == 'medida'), None)


def _ordem(E, med):
    """quem a medida põe na frente, na ordem dela (o maior valor; o empate pela chave, como o dons.virada escolhe o líder)"""
    v = ((((E.get('mundo') or {}).get('medidas') or {}).get(med)) or {}).get('valores') or {}
    return [k for k in sorted(v, key=lambda k: (v[k], k), reverse=True) if E['gente'].get(k, {}).get('estado') == 'vivo']


def _passa_unica(E, q, k, r):
    """a Única pode ir a q pela medida? (a mão que ela pede, e a oferta que pode abrir; o dono velho a guarda até o "aceito")"""
    return all(cond(E, q, c, k) for c in r['chaves']['numero']) and _oferta_pode(E, q, k, r, medida=True)


def _unica_a(E, q, k, r):
    """a Única vai a q: o jogador recebe a oferta (o dono velho a perde no "aceito"); a gente decide pela semente → 'oferta' | 'tomou' | 'recusou'"""
    if E['gente'][q].get('jogador'): _abre_oferta(E, q, k); return 'oferta'
    return 'tomou' if _npc_decide(E, q, k) else 'recusou'


def unica_segundo(E, chave, med, recusou):
    """(o conserto da fase 4) a Única que quem lidera recusou (ou deixou calar) vai ao SEGUNDO da medida, uma vez: o primeiro na ordem da medida que não é quem recusou. Se o segundo
    é o dono velho (ou não há segundo), ele a guarda. Se o segundo também recusa, ela fica onde está até a estação seguinte → a frase"""
    r = rec(E, chave)
    if not r: return ''
    dn = _dono_vivo(E, chave); top = dons_lider(E, med)
    s = next((q for q in _ordem(E, med) if q not in (recusou, top)), None)
    if s is None or s == dn: return f"{_g(r['nome'])} fica com {E['gente'][dn]['nome']}." if dn else ''
    if not _passa_unica(E, s, chave, r): return ''
    res = _unica_a(E, s, chave, r); nm = E['gente'][s]['nome']
    return {'oferta': f"{_g(r['nome'])} passa ao segundo da medida: a oferta vai a {nm}.", 'tomou': f"{_g(r['nome'])} passa ao segundo da medida: {nm} a toma.",
            'recusou': f"{nm}, o segundo da medida, também recusa: {r['nome']} fica onde está."}[res]


def dons_lider(E, med):
    import dons
    return dons.lider(E, med)


def medidas(E):
    """no fim da estação (depois do dons.virada): a Única das medidas com motor (o ranking e a caça) vai a quem lidera com a mão que ela pede. (O conserto da fase 4) o dono velho
    a guarda até o "aceito" do novo (e a perde sem fechar: ele pode voltar a ela); a recusa (ou o silêncio) do que lidera a passa ao segundo da medida (unica_segundo). Cada Única
    num passo próprio: o erro de uma vai às notas e não para as outras"""
    for med, d in TC.MEDIDAS_UNICAS.items():
        if not d['motor']: continue
        k = TC.unica_de(med); r = rec(E, k); top = dons_lider(E, med)
        if not r or not top or E['gente'].get(top, {}).get('estado') != 'vivo' or _dono_vivo(E, k) == top: continue
        try:
            if not _passa_unica(E, top, k, r): continue
            if _unica_a(E, top, k, r) == 'recusou': unica_segundo(E, k, med, top)
        except SystemExit as x:
            _nota(E, f"a Única {r['nome']} (a medida {med}) não andou: {x}")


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
    c = max(cs, key=lambda c: (_mao(p, c), -TT.CAMINHOS.index(c)))
    if ps in PAPEL_ARMA and _mao(p, c) < 2 and p.get('tradicao') in TT.CAMINHOS: return p['tradicao']      # (a conferência do Dia 122) o de arma sem mão de arma que tem
    return c                                                # tradição (o mago e o clérigo aventureiros): o caminho é a tradição, e o rival novato ganha a Comum dela (8.9)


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
    """(a parte 2, fase 4; 9.5) A ENTRADA DA FASE 4 no mundo que já existe: os 12 feitos tortos do mundo (mundo.oculto), a segunda mão de Treinado dos veteranos e das Lendas
    (8.9) e a classe da gente viva pela semente (o personagem não: o mundo o reconhece no fim do próximo ato). Função pura da semente e da gente de hoje → o que entrou, dito"""
    mao2 = [x for pid in sorted(E['gente']) for x in segunda_mao(E, pid)]
    estado.aplica(E, 'entrada', [['mundo', 'oculto', 'tortos', 'poe', list(TC.tortos_vale(semente(E)))]] + mao2,
                  texto='a entrada da fase 4: os feitos tortos do mundo e a segunda mão de Treinado dos veteranos e das Lendas')
    ef, n, sem = _da_gente(E)
    if ef: estado.aplica(E, 'entrada', ef, texto='a entrada da fase 4: a classe da gente viva, pela semente')
    return 'as classes da gente: ' + _diz_conta(n, sem, len({x[1] for x in mao2}))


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
    p = E['gente'][pid]; d = _ficha_slot(E, p, 'classe'); d2 = _ficha_slot(E, p, 'classe2')
    if d is None:                                           # (o conserto da fase 4) a primeira perdida (o voto): a segunda segue valendo, sozinha
        if d2 is not None: d2['segunda'] = None
        return d2
    d['segunda'] = d2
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


# ---------- OS GANCHOS (a fase 4, pacote C): quando valem, o trabalho visto, a luta, o fim do ato, o ofício ----------


def vale(E):
    """as classes valem neste mundo? (a entrada da fase 4, ou o mundo que nasceu com elas: os feitos tortos estão no oculto). Antes disso os ganchos não contam, não reconhecem
    e não aparecem: o mundo de antes anda igual"""
    return isinstance(((E.get('mundo') or {}).get('oculto') or {}).get('tortos'), list)


def conta_visto(E, pid, conta, n=1):
    """o trabalho visto que um gancho soma (a obra, a luta vencida, o rastro, a erva, o trato, a bênção, o escondido): quem não tem classe conta também (é assim que as chaves da
    Comum fecham). Antes da entrada, nada"""
    return visto(E, pid, conta, n) if n and vale(E) and E['gente'].get(pid, {}).get('estado') == 'vivo' else []


def vagas_ok(E, pid, chave, campo=None):
    """a vaga conferida antes do "aceito" (o aceita e a caixa): as habilidades comuns que ficariam passam das vagas? Recusa com a frase, antes de qualquer efeito → o campo"""
    p = E['gente'][pid]; r = rec(E, chave) or sys.exit(f'não há a classe "{chave}" neste mundo'); o = (_m(p).get('ofertas') or {}).get(chave) or {}
    campo = campo or ('classe2' if o.get('segunda') else 'classe')
    comuns_agora, comuns = _vagas_depois(E, pid, chave, campo); n = len(comuns_agora) + len(comuns)
    if n > H.VAGAS:
        sys.exit(f"{_g(r['nome'])} deixaria {', '.join(H.HABILIDADES[k]['nome'] for k in comuns)} como habilidades comuns, e {p['nome']} ficaria com {n} de {H.VAGAS}: "
                 f"esqueça {n - H.VAGAS} antes (habilidade.py esquece)")
    return campo


def _slots(E, pid, acesa=True):
    """as classes da pessoa na ficha → [(campo, ficha)]; acesa: só as que não estão apagadas (a apagada não dá nada; a fraqueza dela fica)"""
    p = E['gente'][pid]; out = []
    for campo in ('classe', 'classe2'):
        x = _slot(p, campo)
        if x and (not acesa or not x.get('apagada')):
            d = _ficha_slot(E, p, campo)
            if d: out.append((campo, d))
    return out


def _feitas(E, pid, campo_hab, oficio=None, usadas=None, prumo=()):
    """as classes acesas que contam o feito desta cena (a luta: as de batalhar; a obra: as de trabalhar, da mãe do ofício) → [(campo, chave)]. (O conserto da fase 4) usadas: as
    habilidades que a cena usou (None: não confere); a classe entra se uma assinatura dela foi usada, se o prumo dela entrou na obra, ou se a cena não conta nenhuma assinatura
    dela (e, na obra, ela não tem prumo): a classe na cena (TC.USO_LUTA, TC.USO_OBRA)"""
    out = []; p = E['gente'][pid]
    for campo, d in _slots(E, pid):
        r = rec(E, d['chave']) or {}; cs = r.get('campos') or ()
        if (cs and campo_hab not in cs) or (oficio and oficio not in r.get('maes', ())): continue
        if usadas is not None:
            a = set(_assin_de(p, d['chave'])); conta = set(TC.USO_LUTA if campo_hab == 'batalhar' else TC.USO_OBRA if oficio in ('forja', 'couro') else ())
            tem_prumo = campo_hab == 'trabalhar' and oficio in ('forja', 'couro') and bool((d.get('oficio') or {}).get('prumo'))
            if not (a & set(usadas) or d['chave'] in prumo or not (a & conta or tem_prumo)): continue
        out.append((campo, d['chave']))
    return out


def _noticia_no(ef, pid, nome):
    """o evento leva uma notícia com a pessoa nela? (o feito de dureza 5 que vira notícia: a Plena)"""
    for x in ef:
        if isinstance(x, (list, tuple)) and len(x) == 5 and list(x[:2]) == ['mundo', 'noticias'] and x[3] == 'poe' and isinstance(x[4], dict):
            r = x[4]
            if r.get('quem') == pid or (r.get('alcunha') or {}).get('quem') == pid or (nome and tem_nome(nome, r.get('texto') or '')): return True      # (o conserto da fase 4) o nome inteiro
    return False


def _feito_ef(E, pid, campo, chave, dz, noticia):
    """o feito com a classe (o degrau lê): marca.feito_classe (ou feito_classe2) = {chave, dureza_max, dia, noticia}; o da classe velha não conta para a nova"""
    k = f'feito_{campo}'; v = _m(E['gente'][pid]).get(k) or {}
    if not isinstance(v, dict) or v.get('chave') != chave: v = {}
    dm = max(dz, v.get('dureza_max') or 0); nt = bool(v.get('noticia') or (dz >= TC.PLENA['dureza'] and noticia))
    if dm == (v.get('dureza_max') or 0) and nt == bool(v.get('noticia')): return []
    return [['pessoa', pid, f'marca.{k}', 'poe', dict(chave=chave, dureza_max=dm, dia=_hoje(E), noticia=nt)]]


def _grau_c(e):
    """o bicho morto é de grau C ou maior? (a espécie diz o grau: bicho, criatura ou dragão)"""
    import tabelas_bichos as TB
    k = e.get('bicho'); g = ((estado.especie(k) if isinstance(k, str) else None) or {}).get('grau')
    return g in TB.GRAUS and TB.GRAUS.index(g) >= TB.GRAUS.index('C')


def _contra(S, e, tag):
    """o inimigo é do que a prova pede? o maldito (o castigo o fere inteiro), o morto (sem vida, e não o feito de barro ou de fogo, que resiste) ou o espírito (imaterial)"""
    import magia
    if tag == 'maldito': return magia.maldito(S, e)
    if tag == 'espirito': return magia.tem(e, 'imaterial')
    if tag == 'morto': return magia.tem(e, 'sem vida') and not magia.tem(e, 'resiste')
    return False


def _peso_propria(S, f, pid):
    """lutou (golpeou) com arma de peso da própria forja"""
    for w in (f.get('arma'), f.get('arma2')):
        k = w.get('item') if isinstance(w, dict) else None
        it = S['itens'].get(k) if isinstance(k, str) else None
        if it and k in (S.get('usadas') or []) and it.get('feito_por') == pid and it.get('familia') in TT.MAOS['peso']: return True
    return False


def _prova_luta(S, f, pid, P, dz, ganhou):
    """a prova da luta declarada passou? venceu de pé, na dureza pedida, com o que mais ela pede (a arma de peso própria, quase morto, sem voto quebrado, contra o que diz)"""
    pl = P.get('luta') or {}
    if not ganhou or dz < pl.get('dureza', 0): return False
    inimigos = [e for e in S['L'] if e['lado'] != f['lado']]
    for x in pl.get('extra') or ():
        if x == 'peso_propria' and not _peso_propria(S, f, pid): return False
        if x == 'quase' and not f['pv'] < f['pvmax'] * 0.25: return False
        if x == 'sem_voto_quebrado' and f.get('voto_quebrou'): return False
        if isinstance(x, (tuple, list)) and x[0] == 'contra' and not any(_contra(S, e, t) for e in inimigos for t in x[1]): return False
    return True


def volta(E, S, f, pid, ja=()):
    """O QUE A LUTA DEVOLVE DA CLASSE (o ato.luta_fecha; no evento da luta): o trabalho visto (a luta vencida de pé, de dureza 2 ou mais; o bicho de grau C ou maior que ele
    matou), a prova da luta declarada (passou: a oferta; falhou: a classe fecha), o voto quebrado na ordem (a classe apaga), a penitência que a luta cumpre (a classe apagada e uma
    luta vencida de dureza 4: acende um degrau abaixo) e o feito com a classe (o degrau). Sem classe, sem prova e sem voto: só o trabalho visto, sem dado nenhum.
    → (efeitos, linhas, abre: as ofertas que a prova do jogador abre depois do evento)"""
    p = E['gente'][pid]; ef = []; L = []; abre = []
    if f['estado'] == 'morto' or not vale(E): return ef, L, abre
    lado = f['lado']; dz = (S.get('dureza') or {}).get(lado, 0); ganhou = S.get('fim') == lado and f['estado'] == 'pe'; dia = _hoje(E)
    if ganhou and dz >= 2: ef += visto(E, pid, 'vencida')
    n = sum(1 for e in S['L'] if e['lado'] != lado and e['estado'] == 'morto' and e.get('agressor') == f['nome'] and _grau_c(e))
    if n: ef += visto(E, pid, 'caca_c', n)
    pv = provas(p); mexeu = False
    for ch, x in sorted(pv.items()):                         # A PROVA DA LUTA (o conserto da fase 4): só a luta do cenário declarado a fecha
        P = TC.PROVAS.get(ch) or {}
        if P.get('kind') != 'luta' or x.get('fim') or not x.get('cenario') or x['cenario'] != S.get('cenario'): continue
        if dz < (P.get('luta') or {}).get('dureza', 0):
            L.append(f"a luta saiu de dureza {dz}, abaixo da que a prova {estado.de_nome(_nome(E, ch))} pede: não conta, e a prova segue declarada"); continue
        passou = _prova_luta(S, f, pid, P, dz, ganhou); pv[ch] = dict(x, fim='passou' if passou else 'falhou', dia_fim=dia); mexeu = True
        if passou and p.get('jogador'): abre.append((pid, ch)); L.append(f"{p['nome']} passou na prova {estado.de_nome(_nome(E, ch))} ({P['como']})")
        elif passou: ef += _oferta_ef(E, pid, ch, prova=True); L.append(f"passou na prova {estado.de_nome(_nome(E, ch))}")
        else: ef += prova_fecha(E, pid, False, chave=ch); L.append(f"{p['nome'] if p.get('jogador') else ''} falhou a prova {estado.de_nome(_nome(E, ch))}: a classe fechou para sempre".strip())
    if mexeu: ef.append(['pessoa', pid, 'marca.provas', 'poe', pv])
    if f.get('voto_quebrou'):                                # O VOTO QUEBRADO na ordem confirmada: a classe dele apaga na hora
        campo = f.get('voto_campo') or 'classe'; q = quebra(E, pid, f"na luta: {f['voto_quebrou']}", campo=campo)
        if q: ef += q; L.append(f"o voto quebrou ({f['voto_quebrou']}): {_nome(E, _slot(p, campo)['chave'])} apaga; a penitência, até o Dia {dia + TC.DIAS_PENITENCIA}")
    else:
        for campo in ('classe', 'classe2'):                  # A PENITÊNCIA que a luta cumpre (o script não vê o "a serviço do voto": o Mestre a desfaz, se não foi)
            x = _slot(p, campo); ap = (x or {}).get('apagada')
            if isinstance(ap, dict) and dia <= (ap.get('ate') or 0) and ganhou and dz >= TC.DUREZA_PENITENCIA:
                ef += _acende_ef(pid, campo); L.append(f"a penitência: uma luta de dureza {dz} vencida, e {_nome(E, x['chave'])} acende, um degrau abaixo (o feito do degrau volta a zero)")
        if ganhou and dz >= TC.FIRMADA['dureza']:            # O FEITO COM A CLASSE (o degrau): a luta vencida de pé, de dureza 3 ou mais (5 e notícia: a Plena), com a classe na luta
            nt = _noticia_no(list(ja) + ef, pid, p['nome']); usadas = [k for k, v in (f.get('hab_usos') or {}).items() if v]
            for campo, chave in _feitas(E, pid, 'batalhar', usadas=usadas):
                if not any(e_[2] == f'marca.feito_{campo}' and e_[3] == 'poe' and e_[4] is None for e_ in ef if isinstance(e_, list) and len(e_) == 5): ef += _feito_ef(E, pid, campo, chave, dz, nt)
    return ef, L, abre


def depois_da_luta(E, quem, abre=()):
    """(o ato.luta_fecha, depois do evento da luta) a oferta que a prova do jogador abriu (a caixa e a pergunta), a gente que toma a oferta da prova, e o fim do ato do jogador
    (o reconhece e o degrau pronto) → linhas da mesa"""
    if not vale(E): return []
    L = []
    for pid, ch in abre:
        if E['gente'][pid].get('estado') == 'vivo':
            _abre_oferta(E, pid, ch, prova=True); L.append(f"a oferta {estado.de_nome(_nome(E, ch))} está aberta: `classe.py aceita {pid} {ch} aceito` (ou a caixa)")
    for pid in quem:
        p = E['gente'].get(pid) or {}
        if p.get('estado') == 'vivo' and not p.get('jogador') and any(isinstance(o, dict) and o.get('ate', -1) >= _hoje(E) for o in (_m(p).get('ofertas') or {}).values()):
            reconhece(E, pid)
    eu = estado.eu(E)
    return L + (fim_do_ato(E, [eu], degrau=True) if eu in quem else [])


def fim_do_ato(E, quem=None, degrau=False):
    """O FIM DO ATO (o ato.passa, a luta que fecha, a obra que remata): o mundo olha o jogador. Com uma oferta aberta, espera a resposta; senão, o reconhece (a oferta, se as
    chaves fecharam). degrau: diz também o degrau pronto (a luta e a obra, onde o feito acontece) → linhas"""
    eu = estado.eu(E)
    if not eu or not vale(E) or (quem is not None and eu not in quem) or estado.luta_aberta(E): return []
    p = E['gente'][eu]
    if p.get('estado') != 'vivo': return []
    L = []
    if not _abertas(E, eu):
        ks = reconhece(E, eu)
        if ks: L.append(f"O MUNDO RECONHECE {p['nome'].upper()}: a oferta {estado.de_nome(_nome(E, ks[0]))} está aberta até o Dia {_hoje(E) + 7} (a caixa e a pergunta; `classe.py mesa`)")
    if degrau: L += degrau_pronto(E, eu)
    return L


def degrau_pronto(E, pid):
    """a linha do degrau que já pode subir (as assinaturas e o feito fecharam)"""
    p = E['gente'][pid]; L = []
    for campo in ('classe', 'classe2'):
        x = _slot(p, campo)
        if not x or x.get('apagada') or (x.get('degrau') or 0) >= 2: continue
        n, falta = _degrau_falta(E, pid, campo)
        if not falta: L.append(f"{_g(_nome(E, x['chave']))} pode subir a {TC.DEGRAUS[n]}: `classe.py degrau {pid}" + (' campo=classe2`' if campo == 'classe2' else '`'))
    return L


# ---- o ofício: o prumo da classe, a fraqueza do Temperador e a do Malhador, o conserto, o sinete, a Runa na Brasa, a Pedra que Lembra, a cadeia ----
def oficina_dele(E, pid, lid):
    """a própria oficina: o lugar da sede da casa dele. Sem casa com sede, a oficina é a de onde ele trabalha (não há onde ser de fora)"""
    p = E['gente'][pid]; c = ((E.get('mundo') or {}).get('casas') or {}).get(p.get('casa')) or {}
    return not c.get('sede') or c['sede'] == lid


def oficio_classe(E, pid, oficio, cat, lid=None, obra=None):
    """(o oficio.valor) o que a classe põe na obra deste ofício: o prumo das passivas (o Fogo Certo, na matéria Incomum ou melhor; a Peça que Canta, na peça que nasce encantada,
    a da Runa na Brasa) e a fraqueza do Temperador (fora da própria oficina, o prumo de todas as fontes vale 0 e a Paciência não acende) → None (sem classe) ou {prumo, fora, diz}"""
    p = E['gente'][pid]
    if not (_slot(p) or _slot(p, 'classe2')): return None
    lid = lid or p['lugar']; pr = 0; diz = []; fora = None; de = []
    for campo, d in _slots(E, pid, acesa=False):
        r = rec(E, d['chave']) or {}
        if oficio not in r.get('maes', ()): continue
        if (d.get('fraqueza') or {}).get('fora_oficina') and not oficina_dele(E, pid, lid): fora = d['nome']
        if d.get('apagada'): continue
        of = d.get('oficio') or {}; q = of.get('prumo') or 0; cd = of.get('prumo_cond')
        if q and (cd is None or (cd == 'materia_incomum' and cat >= 1) or (cd == 'encantada' and (obra or {}).get('runa'))): pr += q; de.append(d['chave']); diz.append(f"{d['nome']}: prumo {q}")
    if fora: diz.append(f"{fora}, fora da própria oficina: o prumo de todas as fontes vale 0")
    return dict(prumo=pr, fora=bool(fora), diz='; '.join(diz), de=[] if fora else de)      # de: as classes cujo prumo entrou (o feito com a classe na obra)


def longe_povo(E, pid, oficio, lid=None):
    """a fraqueza do Malhador vale aqui? (longe de lugar de povo, o conserto rende a metade e o Malho não esquenta) → o fator (1: não vale)"""
    lid = lid or estado.onde(E, pid)
    if (E['lugares'].get(lid) or {}).get('tipo') in M.POVOADOS: return 1
    fs = [(d.get('fraqueza') or {}).get('longe_povo') for _, d in _slots(E, pid, acesa=False) if oficio in (rec(E, d['chave']) or {}).get('maes', ())]
    return min([x for x in fs if x] + [1])


def conserto(E, pid, oficio, lid=None):
    """(o oficio.conserto_bloco) o conserto da classe: a Mão de Vila e a Mão de Correia (7 por bloco, no ofício da mãe dela) e a fraqueza do Malhador → (por bloco, ou 0; o fator)"""
    if not (_slot(E['gente'][pid]) or _slot(E['gente'][pid], 'classe2')): return 0, 1
    cb = max([(d.get('oficio') or {}).get('conserto_bloco') or 0 for _, d in _slots(E, pid) if oficio in (rec(E, d['chave']) or {}).get('maes', ())] + [0])
    return cb, longe_povo(E, pid, oficio, lid)


def sinete_pct(E, it):
    """(o mercado) o Sinete de Mestre: a peça com o sinete de quem tem a classe acesa vale a mais na loja → a fração (0: nada)"""
    q = it.get('sinete') if isinstance(it, dict) else None
    if not isinstance(q, str) or q not in E['gente'] or not (_slot(E['gente'][q]) or _slot(E['gente'][q], 'classe2')): return 0.0
    return sum((d.get('oficio') or {}).get('sinete_pct') or 0 for _, d in _slots(E, q))


def runa_na_brasa(E, pid):
    """a Runa na Brasa acesa (a própria do Marcador de Runas)?"""
    p = E['gente'][pid]
    return bool(_slot(p) or _slot(p, 'classe2')) and any((d.get('oficio') or {}).get('runa_na_brasa') for _, d in _slots(E, pid))


def blocos_menos(E, pid, grau):
    """a Pedra que Lembra: o feitiço de grau 1 grava com um bloco a menos → quantos a menos"""
    p = E['gente'][pid]
    if grau > 1 or not (_slot(p) or _slot(p, 'classe2')): return 0
    return max([(d.get('oficio') or {}).get('blocos_menos_g1') or 0 for _, d in _slots(E, pid)] + [0])


def cadeia_cd(E, pid, teto):
    """(o oficio.valor) a cadeia da Lendária com o prazo vencido (rolagem oculta): +4 na dureza das obras que faltam (as que podem dar a peça Rara ou melhor: o teto da obra) →
    o que a obra pede a mais (0: nada)"""
    ca = _m(E['gente'][pid]).get('cadeia')
    if teto < 2 or not isinstance(ca, dict) or (ca.get('faltam') or 0) <= 0: return 0
    oc = ((E.get('mundo') or {}).get('oculto') or {}).get(f'cadeia_{pid}') or {}
    return TC.CADEIA_CD if isinstance(oc.get('ate'), int) and _hoje(E) > oc['ate'] else 0


def feito_obra(E, pid, oficio, errar, acertou, nasceu, ja=(), usou=(), prumo=()):
    """(o oficio._remata_valor e o encanto.remata, no evento da obra) o trabalho visto (a obra de forja ou de couro que deu peça; a gravação tentada) e o feito com a classe de
    trabalho da mãe do ofício: a obra que saiu na categoria pedida (a gravação que pegou inteira), de dureza 3 ou mais (a dureza pela chance de errar, a das habilidades).
    (O conserto da fase 4) com a classe na obra: usou (as habilidades que a obra usou) e prumo (as classes cujo prumo entrou nela), pelo _feitas"""
    if not vale(E): return []
    conta = dict(forja='obra', couro='obra_couro', encanto='gravacao').get(oficio)          # a gravação conta tentada (o encanto.remata); a obra de forja e a de couro, a que deu peça
    ef = conta_visto(E, pid, conta) if conta and (nasceu or oficio == 'encanto') else []
    dureza = H.dureza(errar)
    if acertou and dureza >= TC.FIRMADA['dureza']:
        nt = _noticia_no(list(ja) + ef, pid, E['gente'][pid]['nome'])
        for campo, chave in _feitas(E, pid, 'trabalhar', oficio, usadas=list(usou), prumo=tuple(prumo)): ef += _feito_ef(E, pid, campo, chave, dureza, nt)
    return ef


def apelido(E, pid):
    """', o Pelejador,' (a classe acesa no texto do plano do rival e do ferreiro da capital), ou ''"""
    p = E['gente'].get(pid) or {}; x = _slot(p); r = rec(E, x['chave']) if x else None
    return f", {r['nome']}," if r and not x.get('apagada') and not r.get('secreta') else ''      # (o conserto da fase 4) a classe secreta não vai ao texto


# ---- a gente com classe: a segunda mão dos veteranos e das Lendas, a entrada, o gerador ----
def segunda_mao(E, pid):
    """(8.9) o veterano e a Lenda ganham uma SEGUNDA MÃO DE TREINADO, pela semente: no caminho que cruza com o mais forte dele (os pares das Raras feitas à mão, peso 3) ou
    noutra arma (peso 2 se a primeira é arma; 1 se não é); nunca numa tradição que não é a dele, nem onde o talento não deixa. Quem já tem duas mãos de Treinado (ou nenhuma)
    fica como está → efeitos (a maestria e o treino que a explica)"""
    import talento, rivais, vila_teste
    p = E['gente'].get(pid)
    if not (isinstance(p, dict) and p.get('estado') == 'vivo' and not p.get('jogador') and isinstance(p.get('maestria'), dict)) or rivais.faixa(p) not in ('veterano', 'Lenda'): return []
    if sum(1 for c in TT.CAMINHOS if _mao(p, c) >= 4) != 1: return []
    base = max(TT.CAMINHOS, key=lambda c: (_mao(p, c), -TT.CAMINHOS.index(c)))
    pares = {c for k, par in TC.CRUZ_MAO.items() if base in par and not TC.CLASSES.get(k, {}).get('secreta') for c in par if c != base}
    ok = lambda c: c != base and _mao(p, c) < 4 and talento.teto(p, c) >= 4 and (c not in TT.TRADICOES or p.get('tradicao') == c)
    peso = {c: (3 if c in pares else 0) + ((2 if base in TC.ARMAS else 1) if c in TC.ARMAS else 0) for c in TT.CAMINHOS if ok(c)}
    cands = [c for c in TT.CAMINHOS if peso.get(c)]
    if not cands: return []
    r = estado.sorte_fixa(E, f'classe_mao2|{pid}'); c = r.choices(cands, weights=[peso[x] for x in cands])[0]
    if c in TT.MAOS:                                        # a arma: a família que ele já usa (a de maior mão), ou uma pela semente
        ma = p['maestria']; tem = [f for f in TT.MAOS[c] if (ma.get(f) or 0) > 0]
        k = max(tem, key=lambda f: (ma.get(f) or 0, f)) if tem else r.choice(TT.MAOS[c])
    else: k = c
    need = vila_teste.treino_da_mao({k: 4}).get(k, 0); ef = [['pessoa', pid, f'maestria.{k}', 'poe', 4]]
    if ((p.get('treino') or {}).get(k) or 0) < need: ef.append(['pessoa', pid, f'treino.{k}', 'poe', need])
    return ef


def _da_gente(E):
    """a classe da vida para a gente viva sem classe (a Única e a Lendária, uma vez) → (efeitos, {raridade: quantos}, quantos ficam sem)"""
    ef = []; n = {}; sem = 0
    for pid, p in sorted(E['gente'].items()):
        if not (isinstance(p, dict) and p.get('estado') == 'vivo' and not p.get('jogador')) or _slot(p): continue
        k = da_vida(E, pid); r = rec(E, k) if k else None
        if r and r['raridade'] in ('Única', 'Lendária') and (any(x[:3] == ['mundo', 'classes', k] for x in ef) or (((E['mundo'].get('classes') or {}).get(k) or {}).get('dono'))): r = None
        if not r: sem += 1; continue
        ef += efeitos_da_vida(E, pid, k); n[r['raridade']] = n.get(r['raridade'], 0) + 1
    return ef, n, sem


def _diz_conta(n, sem, maos):
    return (', '.join(f'{v} {k}' for k, v in sorted(n.items(), key=lambda kv: TC.RAR_N[kv[0]])) or 'nenhuma') + f"; sem classe: {sem}" + (f"; a segunda mão de Treinado: {maos}" if maos else '')


def gera(E, ap):
    """(o gera.py, no fim do mundo novo: depois do ranking do Dia 1) os feitos tortos, a segunda mão dos veteranos e das Lendas, e a classe da gente → a linha do resumo"""
    mao2 = [x for pid in sorted(E['gente']) for x in segunda_mao(E, pid)]
    ap([['mundo', 'oculto', 'tortos', 'poe', list(TC.tortos_vale(semente(E)))]] + mao2, 'os feitos tortos do mundo e a segunda mão dos veteranos e das Lendas')
    ef, n, sem = _da_gente(E)
    if ef: ap(ef, 'a gente nasce com a classe que a mão e a vida explicam')
    return f"As classes: {_diz_conta(n, sem, len({x[1] for x in mao2}))} (pela semente)."


# ---------- A VIRADA ----------
def virada(E):
    """todo dia: a penitência vencida (a classe se perde e fecha; o Fiel abre a Cinza-de-Voto), a Única e a Lendária de morto sem dono, a cadeia de morto limpa, a encomenda vencida.
    Toda semana: o mundo olha os rivais (a corrida) e a encomenda ao jogador. No fim da estação: as medidas. (O conserto da fase 4) cada passo num evento seu, o da gente do mundo no
    tipo classe_mundo (fora dos fatos do turno); o erro de um vai às notas do Mestre e não para a virada"""
    dia = _hoje(E); W = E.get('mundo') or {}
    for k, x in sorted(((W.get('classes') or {}).items())):
        dn = x.get('dono') if isinstance(x, dict) else None
        if dn and E['gente'].get(dn, {}).get('estado') == 'morto':
            estado.aplica(E, _tipo(E, [dn]), [['mundo', 'classes', k, 'dono', 'poe', None]], quem=[dn], texto=f"{_nome(E, k)} volta sem dono (morreu quem a tinha)")
    for k, x in sorted(((W.get('oculto') or {}).items())):      # (o conserto da fase 4) a cadeia de quem morreu (ou já fechou) sai do oculto
        q = E['gente'].get(k[7:]) if k.startswith('cadeia_') else None
        if k.startswith('cadeia_') and (not isinstance(q, dict) or q.get('estado') != 'vivo' or not isinstance(_m(q).get('cadeia'), dict)):
            estado.aplica(E, MUNDO, [['mundo', 'oculto', k, 'poe', None]], texto='a cadeia de quem não a corre mais sai do oculto')
    for pid, p in sorted(E['gente'].items()):
        if not (isinstance(p, dict) and p.get('estado') == 'vivo'): continue
        for campo in ('classe2', 'classe'):
            x = _slot(p, campo)
            if not (x and x.get('apagada') and dia > (x['apagada'].get('ate') or 0)): continue
            fora = []
            try:
                ef = perde(E, pid, 'o voto quebrado sem penitência', campo=campo, fora=fora)
                estado.aplica(E, _tipo(E, [pid]), ef, onde=p['lugar'], quem=[pid], texto=f"{p['nome']} perde {_nome(E, x['chave'])}: o voto quebrado, sem penitência"
                              + (f"; as vagas: esquece {', '.join(fora)}" if fora else ''))
            except SystemExit as e:
                _nota(E, f"{p['nome']} devia perder {_nome(E, x['chave'])} (o voto sem penitência) e o evento foi recusado: {e}"); continue
            r = rec(E, 'cinza_voto')
            if x['chave'] == 'fiel_santuario' and p.get('jogador') and r and _oferta_pode(E, pid, 'cinza_voto', r, segunda=campo == 'classe2', abre=True):
                try: _abre_oferta(E, pid, 'cinza_voto', segunda=campo == 'classe2')      # (o conserto da fase 4) a Cinza com a caixa e a pergunta, depois da perda
                except SystemExit as e: _nota(E, f"a oferta da Cinza-de-Voto não abriu: {e}")
            p = E['gente'][pid]
    eu = estado.eu(E); enc = _m(E['gente'].get(eu) or {}).get('encomenda') if eu else None
    if isinstance(enc, dict) and not enc.get('fim') and dia > (enc.get('prazo') or 0):      # a encomenda que venceu sem entrega: o freguês procura outro
        estado.aplica(E, 'classe', [['pessoa', eu, 'marca.encomenda', 'poe', dict(enc, fim='vencida', dia_fim=dia)]], quem=[eu], texto='a encomenda venceu sem entrega: o freguês procura outro')
    if not (W.get('meta') and vale(E)): return             # (fase 4, C) a corrida e a encomenda só depois da entrada
    if (dia - 1) % M.SEMANA == 0:
        for pid, p in sorted(E['gente'].items()):
            if isinstance(p, dict) and p.get('rival') and p.get('estado') == 'vivo' and not p.get('jogador'):
                try: reconhece(E, pid)
                except SystemExit as e: _nota(E, f"o mundo não reconheceu {p['nome']}: {e}")
        encomenda(E)
    if (dia - 1) % M.ESTACAO == 0 and dia > 1: medidas(E)


def _encomenda_aberta(p):
    enc = _m(p).get('encomenda')
    return enc if isinstance(enc, dict) and not enc.get('fim') else None


def encomenda(E):
    """(8.9) toda semana, 1 em 4: a encomenda da classe na caixa do jogador (a peça da raridade dela em 14 dias, pelo preço da loja; a Comum, um conserto). (O conserto da fase 4)
    uma por vez (a aceita espera a entrega ou o prazo); a resposta, em 7 dias; a entrega é o `classe.py entrega`"""
    import caixa, tabelas_mercado as C, tabelas as T
    pid = estado.eu(E)
    if not pid or not caixa.tem(E): return None
    p = E['gente'][pid]; x = _slot(p)
    if not x or x.get('apagada') or _encomenda_aberta(p) or any(isinstance(c, dict) and c.get('encomenda') and c.get('fim') is None for c in ((E.get('mundo') or {}).get('caixa') or {}).values()):
        return None
    if estado.sorte(E, f'encomenda|{pid}').random() >= TC.ENCOMENDA_CHANCE: return None
    r = rec(E, x['chave']); cat = TC.ENCOMENDA_CAT.get(r['raridade']); dia = _hoje(E); mao = f"da mão {estado.de_nome(r['nome'])}"
    pede = f"uma peça {T.CATS[cat]} {mao}" if cat is not None else f"um conserto {mao}"
    paga = max(1, int(round(C.valor_peca(cat, 1, 1)))) if cat is not None else 5
    enc = dict(dia=dia, prazo=dia + TC.ENCOMENDA_PRAZO, cat=cat, paga=paga, classe=x['chave'])
    return caixa.nova(E, p['lugar'], pede, dia + 7, {'a': f'aceito (paga {paga}, entrega até o Dia {dia + TC.ENCOMENDA_PRAZO})', 'b': 'recuso'},
                      {'a': [['pessoa', pid, 'marca.encomenda', 'poe', enc]], 'b': []}, 'b', motivo='a classe dele é conhecida', tipo='classe', encomenda=True)


def entrega(E, pid, iid=None, como=''):
    """(o conserto da fase 4) A ENCOMENDA ENTREGUE, no prazo: a peça da categoria pedida (ou melhor), que ele forjou, fora de uso, vai com o freguês (sai do Livro de Itens); a da
    Comum é um conserto (o Mestre diz que foi feito: como=). Paga o preço da encomenda com a prata do lugar (o freguês é dali; o que o lugar não tem, não paga)"""
    import tabelas as T
    p = E['gente'][pid]; enc = _encomenda_aberta(p) or sys.exit(f"{p['nome']} não tem encomenda aceita"); dia = _hoje(E)
    if dia > enc.get('prazo', -1): sys.exit(f"o prazo da encomenda passou (Dia {enc.get('prazo')}): a virada a fecha")
    lid = estado.onde(E, pid); ef = []
    if enc.get('cat') is None:
        if not como: sys.exit('a encomenda da Comum é um conserto: o Mestre diz que foi feito (como="...")')
        o_que = como
    else:
        it = E['itens']['itens'].get(iid) if iid else None
        if not it or it.get('dono') != pid or it.get('feito_por') != pid or (it.get('cat') or 0) < enc['cat'] or it.get('uso') or it.get('so_legatario'):
            sys.exit(f"a encomenda pede uma peça {T.CATS[enc['cat']]} ou melhor que {p['nome']} forjou, na mão dele e fora de uso: item=IID")
        ef.append(['item', iid, 'some']); o_que = it['nome']
    paga = min(int(enc.get('paga') or 0), int(estado.livre(E, lid).get('prata', 0)))
    if paga: ef += [['estoque', lid, 'prata', 'soma', -paga], ['pessoa', pid, 'moedas', 'soma', paga]]
    ef.append(['pessoa', pid, 'marca.encomenda', 'poe', dict(enc, fim='entregue', dia_fim=dia)])
    estado.aplica(E, 'classe', ef, onde=lid, quem=[pid], texto=f"{p['nome']} entrega a encomenda: {o_que}" + (f" (recebe {paga} de prata)" if paga else ' (o lugar não tem prata: sai sem paga)'))
    return f"{p['nome']} entregou a encomenda ({o_que})" + (f" e recebeu {paga} de prata." if paga else ': o lugar não tinha prata para pagar.')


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
            gr = g.get('grau', 0); t += f" · {H.HABILIDADES[k]['nome']} no {H.GRAUS[gr]}"
            if _solta(k): t += ' (sobe com o degrau)'             # (o Mestre decidiu, Dia 122) a própria que o motor não conta não sobe pela marca
            elif gr < H.GM: t += f", {g.get('marcas', 0)} de {habilidade.pede_marcas(p, k, gr + 1)} marcas"
        if x.get('apagada'): t += f" · APAGADA até o Dia {x['apagada'].get('ate')} (a penitência: um feito de dureza {TC.DUREZA_PENITENCIA} a serviço do voto)"
        elif (x.get('degrau') or 0) < 2:
            n, falta = _degrau_falta(E, pid, campo)
            t += f" · para {TC.DEGRAUS[n]}: {', '.join(falta) or 'pronto (classe.py degrau)'}"
        out.append(t)
    if out: return '\n'.join(out)
    if _abertas(E, pid): return "CLASSE: nenhuma ainda (o mundo já reconheceu: a oferta está aberta)"      # (a conferência do Dia 122) com a OFERTA ABERTA logo abaixo
    return "CLASSE: nenhuma (o mundo reconhece quando as chaves fecham)"


def _abertas(E, pid):
    p = E['gente'][pid]; dia = _hoje(E)
    return [(k, o) for k, o in sorted((_m(p).get('ofertas') or {}).items()) if isinstance(o, dict) and o.get('dia', dia + 1) <= dia <= o.get('ate', -1)]


def _mostra(E, pid):
    """a linha da classe aparece? (só com classe ou com oferta aberta: quem não tem nada não ganha linha, e o mundo de antes anda igual)"""
    p = E['gente'][pid]
    return bool(_slot(p) or _slot(p, 'classe2') or _abertas(E, pid))


def voce(E):
    pid = estado.eu(E)
    if not pid or not _mostra(E, pid): return []
    L = [linha(E, pid)]
    for k, o in _abertas(E, pid): L.append(f"OFERTA ABERTA: {_nome(E, k)}, até o Dia {o['ate']} (o que dá e o que custa: na mesa, abaixo)")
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


def so_mestre(E, todos=False):
    """SÓ O MESTRE: as classes da gente, as secretas perto de abrir, o prazo da cadeia, os feitos tortos deste mundo, os donos das Únicas e das Lendárias. Na MESA vai o curto
    (quantos têm classe, os dois de mais raridade aqui, os donos e a dica do comando: a MESA e o RETOMAR do robô cabem nos 22 KB do provas_ano); `todos` (o
    `classe.py mestre`): os feitos tortos deste mundo, a conta por raridade e a gente toda, com o lugar"""
    if not vale(E) and not any(isinstance(p, dict) and _slot(p) for p in E['gente'].values()): return []
    W = (E.get('mundo') or {}); donos = [(k, x.get('dono')) for k, x in sorted((W.get('classes') or {}).items()) if isinstance(x, dict) and x.get('dono')]
    dz = ' · '.join(f"{_nome(E, k)}: {E['gente'].get(d, {}).get('nome', d)}" for k, d in donos)
    gente = [(pid, p) for pid, p in sorted(E['gente'].items()) if isinstance(p, dict) and p.get('estado') == 'vivo' and _slot(p)]
    diz = lambda p: f"{p['nome']}: {_nome(E, _slot(p)['chave'])}" + (' (apagada)' if _slot(p).get('apagada') else '')
    eu = estado.eu(E)
    rar = lambda p: (rec(E, _slot(p)['chave']) or {}).get('raridade', '?')
    if todos:
        n = {}
        for pid, p in gente: n[rar(p)] = n.get(rar(p), 0) + 1
        L = [f"OS FEITOS TORTOS DESTE MUNDO: {', '.join(TC.tortos_vale(semente(E)))}"] + ([f"DONOS: {dz}"] if dz else [])
        L.append(f"A CONTA: {', '.join(f'{v} {k}' for k, v in sorted(n.items(), key=lambda kv: TC.RAR_N.get(kv[0], 9))) or 'ninguém tem classe'}")
        L.append(f"A GENTE COM CLASSE ({len(gente)}): " + ('; '.join(f"{diz(p)}, {estado.em(E, estado.onde(E, pid))}" for pid, p in gente) or 'ninguém'))
    else:                                                   # a linha curta: quantos, os de mais raridade aqui (a cena), os donos
        aqui = estado.onde(E, eu) if eu else None
        aq = sorted((p for pid, p in gente if pid != eu and aqui and estado.onde(E, pid) == aqui), key=lambda p: (-TC.RAR_N.get(rar(p), -1), p['nome']))
        L = [f"AS CLASSES: {len(gente)} pessoas" + (f", {len(aq)} aqui (as mais raras: {' · '.join(diz(p) for p in aq[:2])})" if aq else '') + (f"; donos: {dz}" if dz else '')
             + ' (o resto: `classe.py mestre`)']
    for k, x in sorted((W.get('oculto') or {}).items()):
        q = E['gente'].get(k[7:], {}) if k.startswith('cadeia_') else {}
        if isinstance(x, dict) and q.get('estado') == 'vivo' and ((_m(q).get('cadeia') or {}).get('faltam') or 0) > 0:      # (o conserto da fase 4) só a cadeia que corre
            L.append(f"A CADEIA de {q.get('nome', k[7:])} ({_nome(E, x.get('classe'))}): o prazo vence no Dia {x.get('ate')}")
    if eu:
        perto = []
        for k in _candidatas(E, eu):
            r = rec(E, k)
            tv = TC.tortos_vale(semente(E))
            if r and r.get('secreta') and all(c[1] in tv for c in (r.get('chaves') or {}).get('feito', ()) if c[0] == 'torto'):
                c = chaves(E, eu, k)
                if c['numero'] and not c['feito']: perto.append(f"{r['nome']} ({'; '.join(c['falta'])})")
        if perto: L.append('AS SECRETAS PERTO DE ABRIR (o jogador): ' + ' · '.join(perto))
    return L


def retomar(E):
    pid = estado.eu(E)
    if not pid or not _mostra(E, pid): return []
    return [linha(E, pid)] + [f"oferta aberta: {_nome(E, k)} (até o Dia {o['ate']})" for k, o in _abertas(E, pid)]


def recusa_fecha(E):
    """o turno não fecha com uma oferta de classe aberta sem pergunta (a pergunta da caixa dela, ou uma pergunta que diz a classe)"""
    pid = estado.eu(E)
    if not pid: return []
    qs = (E.get('turno') or {}).get('perguntas') or []; cx = (E.get('mundo') or {}).get('caixa') or {}
    ligadas = {(cx.get(q.get('caixa')) or {}).get('classe') for q in qs} | {q.get('classe') for q in qs}
    return [f"a oferta {estado.de_nome(_nome(E, k))} está aberta e não está nas perguntas: `caixa.py pergunta XID` (ou uma pergunta que a diga)" for k, o in _abertas(E, pid) if k not in ligadas]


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
    if c in ('mesa', 'mestre'): print('\n'.join(mesa(E) if c == 'mesa' else so_mestre(E, todos=True)) or '(nada)'); return
    if c == 'reconhece': ks = reconhece(E, pid_(1)); out = ('o mundo reconhece: ' + ', '.join(_nome(E, k) for k in ks)) if ks else 'nada fechou ainda.'
    elif c == 'aceita' and len(pos) >= 4: out = aceita(E, pid_(1), pos[2], pos[3], op.get('voto'))
    elif c == 'segunda' and len(pos) >= 4: out = segunda(E, pid_(1), pos[2], pos[3], op.get('voto'))
    elif c == 'recusa' and len(pos) >= 3: out = recusa(E, pid_(1), pos[2])
    elif c == 'exame' and len(pos) >= 4: out = exame(E, pid_(1), pos[2], pos[3], op.get('item'), op.get('como', ''))
    elif c == 'prova' and len(pos) >= 3:
        ps = pos[3] if len(pos) > 3 else None
        if ps not in (None, 'passou', 'falhou', 'chance'): sys.exit('a prova do Mestre: passou ou falhou')
        if ps == 'chance': print(prova_chance(E, pid_(1), pos[2], op.get('item'), op.get('cenario'))[1]); return
        out = prova(E, pid_(1), pos[2], op.get('item'), None if ps is None else ps == 'passou', op.get('cenario'))
    elif c == 'entrega': out = entrega(E, pid_(1), op.get('item'), op.get('como', ''))
    elif c == 'degrau': out = degrau(E, pid_(1), op.get('campo', 'classe'))
    elif c == 'quebra' and len(pos) >= 3:
        pid = pid_(1); ef = quebra(E, pid, pos[2])
        if not ef: sys.exit('não há voto aceso para quebrar')
        estado.aplica(E, 'mestre', ef, quem=[pid], texto=f"o voto de {E['gente'][pid]['nome']} quebrou: {pos[2]}"); out = f"a classe de {E['gente'][pid]['nome']} apagou (a penitência: até o Dia {_hoje(E) + TC.DIAS_PENITENCIA})."
    elif c == 'penitencia': out = penitencia(E, pid_(1), op.get('campo', 'classe'))
    elif c == 'feito' and len(pos) >= 3 and pos[2].isdigit():
        pid = pid_(1); campo = op.get('campo', 'classe'); x = _slot(E['gente'][pid], campo) or sys.exit(f"{E['gente'][pid]['nome']} não tem {'a segunda ' if campo == 'classe2' else ''}classe")
        ef = _feito_ef(E, pid, campo, x['chave'], int(pos[2]), 'noticia' in pos[3:])
        if not ef: sys.exit('o feito não passa o que já estava marcado')
        estado.aplica(E, 'mestre', ef, quem=[pid], texto=f"o Mestre marca o feito de {E['gente'][pid]['nome']} com {_nome(E, x['chave'])}: dureza {pos[2]}" + (' (virou notícia)' if 'noticia' in pos[3:] else ''))
        out = "o feito está marcado. " + linha(E, pid)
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
    import ato; dt = ato.ditos(E)                           # (o conserto da fase 4) a linha "O MUNDO RECONHECE" do fim do ato (a lição e o estudo andam o tempo), que antes se perdia
    if dt: print(dt)


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    main(sys.argv[1:])
