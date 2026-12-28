#!/usr/bin/env python3
"""marca_viva.py: MOTOR 10, A ETAPA DA VARIEDADE, ÁREA 16, parte 2: A MARCA. O sinal, o que a cidade diz, a falsa e quem a faz, o quebrador, as voltas e as encomendas com dilema.
Os números e os textos: tabelas_marca_viva.py. Sem main e fora de MODULOS: quem importa (e roda os comandos, abre as portas e chama `dia`, `mes`, `vem`, `morreu`, `chegou`) é oficina_viva.py.

OS CAMPOS (tudo em mundo.oculto, sempre com .get)
  peca/IID.sinal .costura .sabem .fatos .nao_mata .olhou .usou · falsa/IID · oficina/praca/LID · oficina/imitador · oficina/quebrador · oficina/quebra_ano · oficina/segundo · oficina/muda
  oficina/volta e oficina/dilema (a parte 1 abre e fecha; aqui só se relê, e o dilema aceito volta a `aberto` com a letra)
"""
import copy
import math
import re
import sys

import ganchos as G
import tabelas_marca_viva as T

PECAS = ('arma', 'escudo', 'armadura')
DESCE = {20: 12, 12: 10, 10: 8, 8: 6, 6: 4}


# ---------- o básico ----------
def _oc(E): return (E.get('mundo') or {}).get('oculto') or {}
def _dia(E): return E['relogio']['dia']
def _vivo(E, k): p = E['gente'].get(k) if isinstance(k, str) else None; return isinstance(p, dict) and p.get('estado') == 'vivo'
def _nm(E, k): return (E['gente'].get(k) or {}).get('nome') or 'alguém'
def _eu(E): import estado; return estado.eu(E)
def _poe(k, v): return ['mundo', 'oculto', k, 'poe', v]
def _ano(d): return (d - 1) // 364
def _O():
    try: import oficina_viva; return oficina_viva
    except ImportError: return None
def _area(nome):
    try: return __import__(nome)
    except ImportError: return None
def _itens(E): return E['itens']['itens']


def do_ja(E, ja, cam, padrao):
    """o valor de `cam` ('chave' ou 'chave.campo' de mundo.oculto) como fica depois dos efeitos `ja` do mesmo evento"""
    for f in reversed(list(ja)):
        if f[:3] == ['mundo', 'oculto', cam] and f[3] == 'poe': return copy.deepcopy(f[4])
    k, _, s = cam.partition('.'); v = _oc(E).get(k)
    if s: v = (v or {}).get(s)
    return copy.deepcopy(v) if v is not None else copy.deepcopy(padrao)


def _peca(E, iid, campo, padrao=None): return (_oc(E).get(f'peca/{iid}') or {}).get(campo, padrao)


def _ap(E, ef, texto, onde=None, quem=(), tipo='variedade'):
    """aplica sem derrubar o dia: a recusa do gravador fica só para o Mestre"""
    if not ef: return None
    import estado
    try: return estado.aplica(E, tipo, ef, onde=onde, quem=list(quem), texto=texto)
    except SystemExit as x:
        E['turno'].setdefault('notas', []).append(f'(só o Mestre) a marca não gravou: {x}'); E.setdefault('_ov_falhas', []).append(str(x)); return None


def _obra(E, it):
    """obra de um personagem do jogador (o de hoje ou um de antes)"""
    import nome_lamina
    return isinstance(it, dict) and it.get('tipo') in PECAS and nome_lamina.mestre(E, it.get('feito_por'))


def _minha(E, iid, eu=None):
    it = _itens(E).get(iid); return it if isinstance(it, dict) and it.get('tipo') in PECAS and it.get('feito_por') == (eu or _eu(E)) else None


def falsa_oculta(E, iid):
    """a ficha da cópia que ele ainda não reconheceu (o `olha` que acerta a marca como `reconhecida`)"""
    f = _oc(E).get(f'falsa/{iid}'); return f if f and not f.get('reconhecida') else None


def vista(E, it):
    """a peça como o jogador a vê: a cópia ainda não reconhecida passa em toda tela por obra dele (quem fez, o dia, o que a janela diz)"""
    f = falsa_oculta(E, it.get('id')) if isinstance(it, dict) else None
    return dict(it, feito_por=f['imita'], **(f.get('cara') or {}).get('campos', {})) if f else it


def _minha_vista(E, iid, eu):
    """dele, até onde ele sabe: a que saiu do martelo dele, ou a cópia que ele ainda toma por sua"""
    it = _itens(E).get(iid); return it if isinstance(it, dict) and it.get('tipo') in PECAS and vista(E, it).get('feito_por') == eu else None


def _da_casa(E, iid):
    """obra dele ou de um dos seus que veio antes, até onde ele sabe (a cópia não reconhecida passa por dele)"""
    it = _itens(E).get(iid); return it if isinstance(it, dict) and _obra(E, vista(E, it)) else None


def _diz(E, it):
    import nome_lamina
    return nome_lamina.diz_peca(E, it, _eu(E))


def _artigo(E, it):
    import nome_lamina
    return nome_lamina._partes_nome(E, it)[0] if isinstance(it, dict) and it.get('nome') else 'a'


def concorda(E, t, q=None, it=None):
    """o texto com os pares resolvidos: [[amassada|amassado]] pela peça `it`; [ele|ela] pela pessoa `q`"""
    if '|' not in t: return t
    import gente
    t = re.sub(r'\[\[([^\[\]|]*)\|([^\[\]|]*)\]\]', lambda m: m[1 if _artigo(E, it) == 'a' else 2], t)
    p = E['gente'].get(q) or {}; dela = p.get('papel') is not None and gente._dela(p)
    return re.sub(r'\[([^\[\]|]*)\|([^\[\]|]*)\]', lambda m: m[2 if dela else 1], t)


def _fama_real(E, n):
    """o que a fama dele mexe de verdade com `n`: não desce de zero, e o Nome Calado não a tem"""
    import dons
    eu = _eu(E); n = max(n, -int(E['gente'][eu].get('fama') or 0))
    return sum(f[4] for f in dons.fama(E, eu, n) if f[2] == 'fama') if n else 0


def _fama_diz(E, n): r = _fama_real(E, n); return f'fama {r:+}' if r else 'a fama fica como está'


def _pobre(E, k):
    p = E['gente'].get(k) or {}
    return bool(p) and (p.get('papel') in ('lavrador', 'criança', 'ancião') or int(p.get('moedas') or 0) < T.NUM['pobre'])


def negou_ef(E, k, iid=None, ja=()):
    """recusou, ou pediu preço caro, a quem não pode: fica na peça (se há peça) e na boca do lugar"""
    if not _pobre(E, k): return []
    lid = E['gente'][k]['lugar']
    return fato_ef(E, iid, 'negou_pobre', lid, k, ja=ja) if iid else dizer_ef(E, lid, 'caro', 1, ja=ja)


def _mao(E, pid, of='forja'):
    m = (E['gente'].get(pid) or {}).get('maestria'); return (m.get(of, 0) if isinstance(m, dict) else 0) or 0


def _saltos(E, lid):
    import regiao
    return regiao.saltos(E, lid)


def _aqui(E): import estado; return estado.onde(E, _eu(E))


def _presente_(E, k):
    return _vivo(E, k) and not _O()._fora(E, k)


# ---------- o sinal ----------
def sinal(E, iid):
    """'sinal' | 'segundo' | 'nenhum' (raspado) | None (nunca mexido: vale o sinete do martelo)"""
    return _peca(E, iid, 'sinal')


def sinal_de(E, iid):
    """o que estado.sinal lê: o id de quem o sinal diz que fez, 'segundo', 'nenhum' ou None"""
    s = sinal(E, iid)
    if s is None: return None
    if s != 'sinal': return s
    f = _oc(E).get(f'falsa/{iid}'); it = _itens(E).get(iid) or {}
    return f.get('imita') if f else it.get('feito_por')


def assinada(E, it):
    """a peça leva o sinal de quem a fez (o punção, ou o martelo)?"""
    s = sinal(E, it.get('id')); return s == 'sinal' or s is None and bool(it.get('sinete'))


def costura(E, iid): return _peca(E, iid, 'costura')


def sabe(E, iid, pid):
    """esta pessoa liga a peça à mão dele?"""
    import nome_lamina
    it = _itens(E).get(iid)
    if not it or sinal(E, iid) == 'nenhum': return False
    if assinada(E, it) or pid in (_peca(E, iid, 'sabem') or []): return True
    if ((_oc(E).get('lamina') or {}).get(iid) or {}).get('quem') == pid: return True
    return pid in E['gente'] and nome_lamina.nome_em(E, it.get('feito_por') or _eu(E), E['gente'][pid]['lugar']) if it.get('feito_por') in E['gente'] else False


# ---------- os fatos e o que a cidade diz ----------
def fato_ef(E, iid, k, onde, quem, contra=None, ja=()):
    """o fato que a obra viveu (guardam-se os últimos; o mesmo fato da mesma peça, uma vez por dia). No lugar onde houve, o dizer nasce na hora"""
    it = _itens(E).get(iid)
    if not G.vale(E) or k not in T.FATOS or not (_obra(E, it) or k.startswith('falsa_') and it and _oc(E).get(f'falsa/{iid}')): return []
    L = do_ja(E, ja, f'peca/{iid}.fatos', [])
    if any(x['k'] == k and x['dia'] == _dia(E) for x in L): return []
    L = (L + [dict(k=k, dia=_dia(E), onde=onde, quem=quem, contra=contra)])[-T.NUM['fatos']:]
    ef = [_poe(f'peca/{iid}.fatos', L)]
    for d, n in T.FATOS[k]['diz'].items():
        if sinal(E, iid) != 'nenhum' and onde in E['lugares']: ef += dizer_ef(E, onde, d, n, ja=list(ja) + ef)
    return ef


def dizer_ef(E, lid, chave, n, ja=()):
    """soma `n` (pode ser negativo) à força do dizer no lugar (0 a 5); o mais novo vai para o fim"""
    if not G.vale(E) or chave not in T.DIZERES or lid not in E['lugares']: return []
    r = do_ja(E, ja, f'oficina/praca/{lid}', {}); d = dict(r.get('diz') or {})
    f = max(0, min(5, d.pop(chave, 0) + n))
    if f: d[chave] = f
    r.update(diz=d, visto=_dia(E))
    return [_poe(f'oficina/praca/{lid}', r)]


def dizer(E, lid):
    """o dizer que manda no lugar (força 2 ou mais; empate, o mais novo), ou None"""
    d = (_oc(E).get(f'oficina/praca/{lid}') or {}).get('diz') or {}; m = None
    for k, f in d.items():
        if f >= 2 and (m is None or f >= d[m]): m = k
    return m


def _pracas(E): return sorted(k[len('oficina/praca/'):] for k in _oc(E) if k.startswith('oficina/praca/'))


# ---------- o que a marca faz no preço, na fala e na estrada ----------
@G.em('passiva')
def _venda(E, p, gancho, ctx):
    if gancho != 'venda' or E is None or not G.vale(E): return None
    it = vista(E, (ctx or {}).get('it')); lid = (ctx or {}).get('lid') or p.get('lugar')
    if not isinstance(it, dict) or it.get('feito_por') != _eu(E) or not assinada(E, it): return None
    d = dizer(E, lid); n = T.DIZERES[d]['parte'] if d else 0
    return n / 100 if n else None


@G.em('peca.preco')
def _preco(preco, E, lid, it):
    if not G.vale(E) or not isinstance(it, dict) or not it.get('id'): return None
    f = 1.0; iid = it['id']; it = vista(E, it)
    if sinal(E, iid) == 'nenhum': f *= .95
    m = _oc(E).get('oficina/muda')
    if m and it.get('feito_por') == _eu(E) and it.get('dia', 0) < m and sinal(E, iid) != 'nenhum': f *= .9
    if it.get('feito_por') == _eu(E):
        g = getattr(_O(), 'loja_lembra', None)
        if g and g(E, lid): f *= 1 - g(E, lid) / 100
    leg = _area('legado')
    for nome in ('escola_preco', 'vento_peca'):
        g = getattr(leg, nome, None)
        if g: f *= g(E, lid, it) or 1.0
    return preco * f if f != 1.0 else None


@G.em('fala.conta')
def _fala(E, pid, ouvinte, degrau, jeito):
    if not G.vale(E) or pid != _eu(E): return None
    lid = E['gente'].get(ouvinte, {}).get('lugar') if ouvinte else E['gente'][pid]['lugar']
    d = dizer(E, lid)
    if not d: return None
    return [(6 * T.DIZERES[d]['abre'], f'aqui dizem: "{T.DIZERES[d]["frase"]}"')]


def chegou(E, pid):
    """ao chegar num povoado: a frase de lá, se mudou"""
    if not G.vale(E) or pid != _eu(E): return []
    lid = E['gente'][pid]['lugar']; d = dizer(E, lid); r = copy.deepcopy(_oc(E).get(f'oficina/praca/{lid}') or {})
    if not d or r.get('ouvida') == d: return []
    r['ouvida'] = d; _ap(E, [_poe(f'oficina/praca/{lid}', r)], 'o que se diz dele ali', lid, [pid])
    return [f'Alguém o diz sem saber que é você: "{T.DIZERES[d]["frase"]}"']


# ---------- a obra que sai, a venda, o exame ----------
@G.em('obra.fechou')
def _fechou(E, pid, iid, o):
    if not G.vale(E) or pid != _eu(E) or not iid or not _minha(E, iid, pid): return None
    como = 'com o seu sinal' if assinada(E, _itens(E)[iid]) else 'sem sinal'
    return [f'Saiu {como}. `oficina_viva.py sinal {iid} poe` ou `tira` muda isso, e `sinal {iid} costura` só antes de ela sair da sua mão.']


@G.em('peca.vendida')
def _vendida(E, pid, iid, lid):
    if not G.vale(E) or pid != _eu(E) or not _minha(E, iid, pid): return None
    it = _itens(E)[iid]; m = None
    for h in reversed(it.get('historia') or []):
        m = re.search(r'por ([\d.]+) de prata', h)
        if m: break
    if m and int(m.group(1).replace('.', '')) >= 600: _ap(E, fato_ef(E, iid, 'vendeu_600', lid, pid), 'a obra se vendeu cara', lid, [pid])
    x = _oc(E).get('oficina/imitador') or {}
    if x.get('fase') == 5 and not x.get('fim') and x.get('cidade') == lid and assinada(E, it):
        r = _area('reinos_leis')
        if r: return [f'Nesta cidade, {_nm(E, pid)} de verdade é outra pessoa: chamaram a guarda.'] + list(r.crime(E, pid, 'selo_falso', iid=iid, lid=lid) or [])
    return None


@G.em('peca.mostra')
def _mostra(E, it, pid):
    if not G.vale(E) or not isinstance(it, dict) or pid != _eu(E): return None
    iid = it.get('id'); out = []
    if _minha_vista(E, iid, pid):
        s = sinal(E, iid); v = vista(E, it); f = falsa_oculta(E, iid)
        if f and s == 'sinal': s = (f.get('cara') or {}).get('sinal', s)
        out.append({'sinal': 'leva o seu sinal', 'segundo': 'leva o seu segundo sinal', 'nenhum': 'o sinal foi raspado', None: 'leva o sinal do seu martelo' if v.get('sinete') else 'sem sinal'}[s])
        if costura(E, iid): out.append('tem costura: você sabe onde abre')
        if _peca(E, iid, 'nao_mata'): out.append('não mata' if _peca(E, iid, 'nao_mata') is True else 'mata uma vez em quatro')
        if it.get('dono') != pid and s != 'nenhum': out.append(f'fora da sua mão: `oficina_viva.py olha {iid}` confere se é sua')
    elif sinal(E, iid) == 'sinal' and sinal_de(E, iid) == pid:
        out.append('tem o seu sinal, e não é sua')
    return ['A marca: ' + '; '.join(out) + '.'] if out else None


# ---------- o gesto na bancada ----------
def _bancada(E, eu):
    import oficio
    return oficio.banca_dele(E, eu, E['gente'][eu]['lugar'])


class _NaoCabe(Exception):
    """no último bloco, o que se ia fazer já não cabe: o porquê, em português, vai à mesa"""


def _trabalha(E, eu, n, ef, texto, chave=None, para=None, esforco='leve', bens=None, antes=(), impede=None):
    """n blocos de serviço; o efeito só entra no último. Com `chave`, os blocos feitos ficam guardados e o mesmo comando segue de onde ficou (e o corpo pode mandar parar, salvo `para=False`).
    `ef` é a FUNÇÃO que monta os efeitos: chamada só no começo do último bloco, com o mundo já virado, e nunca antes (a noite no meio dos blocos cobra, casa, muda e agenda, e o que se leu antes
    dela apagaria o que ela fez). Ela diz que já não cabe com `_NaoCabe`. `antes`: efeitos do primeiro bloco. `bens`: a matéria separada no primeiro bloco, que volta à carga se o trabalho não se
    acaba. `impede()`: por que o que se faz já não tem objeto (quem pediu morreu, a peça se foi), ou None; perguntado antes de cada bloco, para-se naquele em que se soube.
    (fez?, por que não, blocos feitos ao todo)"""
    ja = min((_oc(E).get('oficina/gesto') or {}).get(chave, 0), n - 1) if chave else 0; nao = []
    sai = [['pessoa', eu, f'carga.{b}', 'soma', -q] for b, q in (bens or {}).items() if q]

    def mais(i):
        pre = list(antes) + sai if i == 0 else []; feito = ja + i + 1
        if feito == n:
            try:
                if impede and (t := impede()): raise _NaoCabe(t)
                pre += list(ef())
            except _NaoCabe as x: nao.append(str(x)); feito -= 1      # o último bloco repete-se, se o comando voltar
        if not chave: return pre
        resto = {k: v for k, v in (_oc(E).get('oficina/gesto') or {}).items() if k != chave}
        return pre + [_poe('oficina/gesto', resto if feito == n else {**resto, chave: feito})]
    feitos, porque = _O().anda(E, eu, n - ja, 'servico', mais, impede, esforco=esforco, texto=texto, para=bool(chave) if para is None else para)
    ok = feitos >= n - ja and not nao
    if not ok and feitos and sai: _ap(E, [f[:4] + [-f[4]] for f in sai], 'a matéria separada volta à carga', quem=[eu])
    return ok, nao[0] if nao else porque, ja + feitos - len(nao)


def _calado(E, eu):
    import dons
    return dons.calado(E, eu)


GESTOS = dict(poe=1, tira=1, costura=1, fecha=2, segundo=8, muda=8, mansa=2)


def c_sinal(E, a):
    """sinal IID GESTO [NOME] · sinal herda|nova"""
    import estado
    eu = _eu(E); uso = 'use: `oficina_viva.py sinal ITEM poe|tira|costura|fecha|segundo|muda|mansa` (ou `sinal herda|nova`, quando o sinal de alguém ficar para você)'
    if not a: sys.exit(uso)
    if a[0] in ('herda', 'nova'):
        h = _oc(E).get('oficina/herda')
        if not h or h.get('para') != eu: sys.exit('não há sinal de ninguém esperando por você')
        estado.presente(E, eu, 'cortar um sinal')
        if _bancada(E, eu) is None: sys.exit('não há bancada aqui')
        ef = lambda: [_poe('oficina/herda', None)] + ([_poe('oficina/puncao', dict(de=h.get('de'), dia=_dia(E)))] if a[0] == 'herda' else [_poe(f'oficina/praca/{l}', dict(_oc(E).get(f'oficina/praca/{l}') or {}, diz={}, ouvida=None)) for l in _pracas(E)])      # sinal novo: as praças não têm o que dizer dele
        ok, pq, _ = _trabalha(E, eu, 1, ef, 'o sinal da casa')
        if not ok: return f'Não deu para acabar: {pq}. Nada mudou.'
        return f"Você segue com o sinal de {_nm(E, h.get('de'))}: o que se diz dele passa a ser seu também." if a[0] == 'herda' else 'Você corta um sinal novo. O de antes fica com quem morreu, e com ele tudo o que as praças diziam: ninguém diz nada do novo.'
    if len(a) < 2 or a[1] not in GESTOS: sys.exit(uso)
    sim = len(a) > 2 and a[-1] == 'sim'; a = a[:-1] if sim else a
    iid, g = a[0], a[1]; it = _itens(E).get(iid)
    if (t := _O().fora_da_mao(E, eu, iid)): sys.exit(t)
    if not it or it.get('dono') != eu: sys.exit('essa peça não está na sua mão')
    if not _minha_vista(E, iid, eu): sys.exit('essa peça não saiu do seu martelo')
    estado.presente(E, eu, 'mexer no sinal')
    if _bancada(E, eu) is None: sys.exit('não há bancada aqui')
    n = GESTOS[g]; extra = ''; seg = _oc(E).get('oficina/segundo')
    if g in ('poe', 'segundo') and _calado(E, eu): sys.exit('a sua jura não deixa pôr o nome em obra nenhuma')
    if g == 'poe':
        if sinal(E, iid) == 'sinal': sys.exit('ela já leva o seu sinal')
        ef = lambda: [_poe(f'peca/{iid}.sinal', 'sinal')]
    elif g == 'tira':
        if sinal(E, iid) == 'nenhum' or sinal(E, iid) is None and not it.get('sinete'): sys.exit('não há sinal nenhum nela')
        ef = lambda: [_poe(f'peca/{iid}.sinal', 'nenhum')]
    elif g == 'costura':
        if costura(E, iid): sys.exit('ela já tem costura')
        if (_oc(E).get('lamina') or {}).get(iid) or falsa_oculta(E, iid): sys.exit('ela já saiu da sua mão uma vez: a costura se põe antes')
        ef = lambda: [_poe(f'peca/{iid}.costura', _dia(E)), _poe(f'peca/{iid}.sabem', [])]
    elif g == 'fecha':
        if not costura(E, iid): sys.exit('ela não tem costura')
        ef = lambda: [_poe(f'peca/{iid}.costura', None), _poe(f'peca/{iid}.sabem', [])]
    elif g == 'muda':
        ef = lambda: [_poe('oficina/muda', _dia(E))] + _fim_imitador(E, 'mudou o sinal', so_devoto=True) + [
            _poe(c, dict(f, reconhecida=_dia(E))) for c, f in sorted(_oc(E).items()) if c.startswith('falsa/') and isinstance(f, dict) and not f.get('reconhecida')]
        extra = ' Toda cópia de antes fica conhecida. A obra velha sua perde 10% do preço.'
    elif g == 'mansa':
        import essencias
        if 'obra/nao_mata' not in ((E['gente'][eu].get('marca') or {}).get('caderno') or {}): sys.exit('você ainda não sabe fazer isso')
        if it['tipo'] != 'arma' or it['cat'] < 2: sys.exit('só numa arma Rara ou melhor')
        if not {e for e, *_ in essencias.da_peca(it) or ()} & {'vida', 'elo', 'silêncio', 'tempo'}: sys.exit('a matéria dela não aceita: precisa de vida, elo, silêncio ou tempo')
        if _peca(E, iid, 'nao_mata'): sys.exit('ela já não mata')
        ef = lambda: [_poe(f'peca/{iid}.nao_mata', True)]
    else:      # segundo
        nome = ' '.join(a[2:]).strip('"“” ')[:30]
        if seg: n = 1; nome = seg['nome']
        elif not nome: sys.exit('diga o nome do segundo sinal: `oficina_viva.py sinal ITEM segundo "NOME"`')
        ef = lambda: [_poe(f'peca/{iid}.sinal', 'segundo')] + ([] if seg else [_poe('oficina/segundo', dict(nome=nome, desde=_dia(E), ligaram=None))])
        extra = f' O sinal é o de "{nome}".'
    if n >= 8 and not sim and f'{iid}|{g}' not in (_oc(E).get('oficina/gesto') or {}):
        return f"Cortar punção nova custa {n} blocos de bancada{'. A obra velha sua perde 10% do preço' if g == 'muda' else ''}. Para começar: `oficina_viva.py sinal {' '.join(a)} sim`. Nada mudou ainda."
    ok, pq, f_ = _trabalha(E, eu, n, lambda: ef(), 'o sinal na bancada', chave=f'{iid}|{g}' if n > 1 else None, impede=lambda: None if (_itens(E).get(iid) or {}).get('dono') == eu else 'a peça já não está na sua mão')
    if not ok: return f'{f_} de {estado.tantos(n, "bloco")}. PAROU: {str(pq).rstrip(".")}. O mesmo comando segue de onde ficou.'
    feito = dict(poe='O sinal entrou.', tira='O sinal saiu a lima. A loja paga menos por ela, e quem entende vê a raspa.', costura='A costura está lá, e só você sabe onde.',
                 fecha='A costura está fechada.', segundo='O segundo sinal entrou.', muda='O sinal é outro.', mansa='Ela derruba e não mata.')[g]
    return f'{feito}{extra} ({estado.tantos(n, "bloco", "blocos")} de bancada)'


# ---------- olhar uma peça ----------
def _ao_alcance(E, eu, it):
    lid = E['gente'][eu]['lugar']; d = it.get('dono')
    return d == eu and not _O().fora_da_mao(E, eu, it['id']) or (not d and it.get('onde') == lid) or (d in E['gente'] and E['gente'][d]['lugar'] == lid and _presente_(E, d))


def chance_olha(E, iid):
    eu = _eu(E)
    if _minha_vista(E, iid, eu) and costura(E, iid): return 1.0, 'a costura é sua: você sabe'
    m = _mao(E, eu); base, por, teto = T.NUM['olha']
    return min(teto, base + por * m) / 100, f'{base} + {por} × mão de forja {m}, até {teto}'


def c_olha(E, a):
    import estado, teste
    eu = _eu(E)
    if len(a) != 1: sys.exit('use: `oficina_viva.py olha ITEM`')
    iid = a[0]; it = _itens(E).get(iid)
    if (t := _O().fora_da_mao(E, eu, a[0])): sys.exit(t)
    if not it or it.get('tipo') not in PECAS or not _ao_alcance(E, eu, it): sys.exit('não há essa peça ao seu alcance')
    if sinal_de(E, iid) != eu and vista(E, it).get('feito_por') != eu: sys.exit('não há o seu sinal nela')
    estado.presente(E, eu, 'olhar uma peça com calma')
    vezes = 2 if any(l == 'aprendiz' and _presente_(E, k) and E['gente'][k]['lugar'] == E['gente'][eu]['lugar'] for k, l in (E['gente'][eu].get('lacos') or {}).items()) else 1
    olhou = _peca(E, iid, 'olhou') or []
    if olhou.count(eu) >= vezes: sys.exit('você já olhou essa peça: não vai ver mais do que viu')
    c, conta = chance_olha(E, iid); txt = f'Olhar {_diz(E, it)}: {round(c * 100)}% ({conta}).'
    ok = c >= 1
    if not ok: d = teste.rola_cem(E, 'dizer se a peça é sua', c); ok = d['passou']; txt += '\n' + teste.diz(E, d)
    ef = [_poe(f'peca/{iid}.olhou', olhou + [eu])]; f = _oc(E).get(f'falsa/{iid}')
    if not ok: dito = (f and _segredo().get('olha_erro', {}).get(f.get('de'))) or 'Você vira a peça na mão e não sabe: ?'
    elif f:
        v = f['vestigios'][olhou.count(eu) % len(f['vestigios'])]; dito = f'Não é sua: {T.VESTIGIOS[v]}.'; ef += [_poe(f'falsa/{iid}', dict(f, reconhecida=_dia(E)))] + _prova_ef(E, 'mao', iid, ja=ef)
    else: dito = 'É sua.'
    _ap(E, ef, 'olhou uma peça com o sinal dele', E['gente'][eu]['lugar'], [eu])
    _, pq, _ = _trabalha(E, eu, 1, lambda: [], 'olhar uma peça com calma')
    return f'{txt}\n{dito} (1 bloco)' + (f' O corpo avisa: {str(pq).rstrip(".")}.' if pq else '')      # o bloco já está feito: não parou nada


# ---------- a falsa e quem a faz ----------
def _imitador(E): x = _oc(E).get('oficina/imitador'); return x if isinstance(x, dict) and not x.get('fim') else None


def _prova_ef(E, k, iid=None, ja=()):
    x = do_ja(E, ja, 'oficina/imitador', None)
    if not x or x.get('fim'): return []
    vistas = x.get('vistas') or []
    if k == 'mao':
        if iid not in vistas: vistas = vistas + [iid]
        x['vistas'] = vistas; x['soube'] = x.get('soube') or _dia(E)      # reconheceu uma cópia: soube hoje, por si
        if len(vistas) < 2: return [_poe('oficina/imitador', x)]
    if k not in x.setdefault('provas', []): x['provas'].append(k)
    return [_poe('oficina/imitador', x)]


def _fim_imitador(E, porque, so_devoto=False):
    x = _imitador(E)
    if not x or so_devoto and x['cara'] == 'rancor': return []
    return [_poe('oficina/imitador', dict(x, fim=_dia(E), porque=porque))]


def _suspende_ef(E, k, dias):
    """a mão de forja de k fica parada por `dias` (a guarda lhe fechou a forja); `_solta_maos` a devolve no dia certo"""
    m = _mao(E, k)
    if not m: return []
    r = copy.deepcopy(_oc(E).get('oficina/suspensa') or {}); r[k] = [m, _dia(E) + dias]
    return [['pessoa', k, 'maestria.forja', 'poe', 0], _poe('oficina/suspensa', r)]


def _solta_maos(E):
    r = _oc(E).get('oficina/suspensa') or {}; vence = [k for k, (m, ate) in sorted(r.items()) if ate <= _dia(E) or not _vivo(E, k)]
    if not vence: return []
    return [['pessoa', k, 'maestria.forja', 'poe', max(r[k][0], _mao(E, k))] for k in vence if _vivo(E, k)] + [_poe('oficina/suspensa', {k: v for k, v in r.items() if k not in vence} or None)]


def _soube_desde(E, x):
    """o dia em que ele soube do falsário (o registro antigo só dizia que sim: conta do começo do caso)"""
    s = x.get('soube'); return x['desde'] if s is True else s


def _fora_do_mestre(E):
    return set(_oc(E).get('oficina/fora') or ())


def _candidato_falso(E):
    eu = _eu(E); quer = (_oc(E).get('oficina/quer') or {}); fora = _fora_do_mestre(E); m = _mao(E, eu)
    def serve(k):
        p = E['gente'].get(k) or {}
        return _presente_(E, k) and p.get('papel') == 'ferreiro' and not p.get('jogador') and k not in fora and not (p.get('marca') or {}).get('rival') and not p.get('rival') and 2 <= _mao(E, k) <= max(2, m) and not (p.get('afeto') or {}).get(eu, {}).get('r', 0) >= 60
    if serve(quer.get('imitador')): return quer['imitador']
    if serve(quer.get('segundo')): return quer['segundo']
    L = sorted(k for k in E['gente'] if serve(k))
    import estado
    return estado.sorte_fixa(E, 'oficina|falsario').choice(L) if L else None


def _nasce_imitador(E):
    """o efeito que faz nascer o falsário, ou []"""
    eu = _eu(E); x = _oc(E).get('oficina/imitador')
    if x and (not x.get('fim') or _dia(E) - x['fim'] < T.NUM['entre']): return []
    fora_mao = [i for i, it in _itens(E).items() if it.get('feito_por') == eu and it.get('tipo') in PECAS and it.get('dono') != eu and it['cat'] <= 2 and assinada(E, it)]
    if len(fora_mao) < T.NUM['fora']: return []
    fama = E['gente'][eu].get('fama') or 0
    if not (fama >= T.NUM['fama'] or any(f >= 3 for l in _pracas(E) for f in ((_oc(E).get(f'oficina/praca/{l}') or {}).get('diz') or {}).values())): return []
    k = _candidato_falso(E)
    if not k: return []
    import estado
    quer = _oc(E).get('oficina/quer') or {}
    cara = quer.get('cara') if k == quer.get('imitador') else quer.get('segundo_cara') if k == quer.get('segundo') else None
    cara = cara if cara in T.CARAS else estado.sorte_fixa(E, f'oficina|cara|{k}').choice(sorted(T.CARAS))
    v = quer.get('vestigios') if k == quer.get('imitador') else quer.get('segundo_vestigios') if k == quer.get('segundo') else None
    v = [y for y in (v or ()) if y in T.VESTIGIOS] or estado.sorte_fixa(E, f'oficina|vestigio|{k}').sample(T.CARAS[cara]['vestigios'], 2)
    return [_poe('oficina/imitador', dict(pid=k, cara=cara, vestigios=list(v), fase=1, desde=_dia(E), prox=_dia(E), falsas=[], provas=[], vistas=[], cidade=E['gente'][k]['lugar'], fim=None, respondeu=None))]


def _faz_falsa(E):
    """a peça falsa, pelo caminho normal: a matéria sai da loja de lá, e a prata, da bolsa dele. (efeitos, iid) ou ([], None)"""
    import itens, mercado, tabelas_mercado as C, estado
    x = _imitador(E); eu = _eu(E)
    if not x or not _presente_(E, x['pid']): return [], None
    p = E['gente'][x['pid']]; lid = p['lugar']
    modelos = sorted(i for i, it in _itens(E).items() if it.get('feito_por') == eu and it.get('tipo') in PECAS and it['cat'] <= 1 and assinada(E, it) and not _oc(E).get(f'falsa/{i}'))
    if not modelos: return [], None
    quer = _oc(E).get('oficina/quer') or {}; onde = lid
    if not x['falsas'] and x['pid'] == quer.get('imitador'):      # a primeira: um escudo, onde o Mestre marcou
        onde = quer.get('primeira') if quer.get('primeira') in E['lugares'] else lid
        modelos = [i for i in modelos if _itens(E)[i]['tipo'] == 'escudo' and _itens(E)[i]['cat'] == 1] or modelos
    import oficio
    loja = E['lugares'][lid].get('estoque') or {}; pede = lambda i: oficio.materia_de(_itens(E)[i]); quanto = lambda i: max(1, math.ceil(sum(C.base(b) * n for b, n in pede(i).items())))
    modelos = [i for i in modelos if p['moedas'] >= quanto(i) and all(loja.get(b, 0) >= n for b, n in pede(i).items())]      # a que ele pode fazer: a matéria da peça na loja de lá, e a prata na bolsa
    if not modelos: return [], None
    mid = estado.sorte(E, 'oficina|modelo').choice(modelos); m = _itens(E)[mid]; custo = quanto(mid)
    mais = dict(feito_por=x['pid'], dia=_dia(E), nome=m.get('nome'))
    cara_ = dict(sinal=sinal(E, mid), campos={k: copy.deepcopy(m[k]) for k in ('dia', 'sinete', 'efeitos', 'efeitos_livres', 'materia_de', 'trato', 'liga', 'liga_de', 'segunda', 'tempera') if m.get(k)} | dict(historia=list(m.get('historia') or [])[:1]))      # o que a janela mostra dela, até ele a reconhecer
    if m['tipo'] == 'arma': mais['familia'] = m['familia']
    elif m['tipo'] == 'armadura': mais.update(material=m['material'], cobre=list(m.get('cobre') or []))
    reg = itens.item(m['tipo'], m['cat'], **mais); reg['onde'] = onde
    iid = f"i{E['itens']['seq'] + 1:04d}"
    ef = [['estoque', lid, b, 'soma', -n] for b, n in pede(mid).items()] + [['estoque', lid, 'prata', 'soma', custo], ['pessoa', x['pid'], 'moedas', 'soma', -custo], ['item', 'nasce', reg],
          _poe(f'falsa/{iid}', dict(de=x['pid'], imita=m['feito_por'], modelo=mid, dia=_dia(E), vestigios=list(x['vestigios']), cara=cara_)), _poe(f'peca/{iid}.sinal', 'sinal'),
          _poe('oficina/imitador', dict(x, falsas=(x['falsas'] + [iid])[-12:], prox=_dia(E) + T.NUM['peca'], fase=max(x['fase'], 3 if x['falsas'] else 1)))]
    return ef, iid


def _rola_falsa(E, iid, onde, quem, ja=()):
    """a falha da peça falsa: rola uma vez, no primeiro uso de quem a tem"""
    import estado
    f = do_ja(E, ja, f'falsa/{iid}', None); it = _itens(E).get(iid)
    if not f or f.get('rolou') or not it: return []
    cara = (_oc(E).get('oficina/imitador') or {}).get('cara', 'fome')
    ef = [_poe(f'falsa/{iid}', dict(f, rolou=_dia(E)))]
    if estado.sorte(E, f'oficina|falha|{iid}').random() >= T.CARAS.get(cara, T.CARAS['fome'])['falha']: return ef
    ef.append(['item', iid, 'dur', 'soma', -it['dur'][0]])
    ef += fato_ef(E, iid, 'falsa_quebrou', onde, quem, ja=list(ja) + ef)
    E['turno'].setdefault('notas', []).append(f'Uma peça com o seu sinal abriu na mão de {_nm(E, quem)}, {estado.em(E, onde)}: a durabilidade foi de {it["dur"][0]} a 0, e o que se diz é que a mão foi a sua. Quem responde por ela: `oficina_viva.py refaz {iid}`, com {_nm(E, quem)} à frente.')
    return ef


@G.em('peca.feito')
def _feito(E, iid, que, onde):
    if not G.vale(E) or not _oc(E).get(f'falsa/{iid}'): return
    _ap(E, _rola_falsa(E, iid, onde, (_itens(E).get(iid) or {}).get('dono')), 'a peça que não é dele foi usada', onde)


def _nome_sabido(E):
    x = _imitador(E); return bool(x) and len(x.get('provas') or []) >= 2


def c_imitador(E, a):
    """imitador [caminho|ferro|denuncia|banco|parte|praca|muda|cala]"""
    import estado, mercado
    eu = _eu(E); x = _imitador(E)
    if not x or not (x.get('vistas') or x.get('provas') or x.get('soube')): sys.exit('você não sabe de ninguém que o copie')
    if not a:
        L = [f"- {T.PROVAS[k]}" for k in x.get('provas') or []]
        quem = _nm(E, x['pid']) + f", {estado.em(E, x['cidade'])}" if _nome_sabido(E) else '?'
        return '\n'.join([f'Quem faz: {quem}. Provas ({len(L)} de 2 para o nome):'] + (L or ['- nenhuma']) +
                         ['Juntar: `imitador caminho` (onde a loja vende a cópia, 1 bloco), `imitador ferro` (na cidade do ferro dela, 1 bloco), `imitador medida ITEM` (a obra sua de que copiaram, com quem a tem, 1 bloco), `imitador olho PESSOA` (alguém da cidade certa que viu, 1 bloco), `olha ITEM` em duas cópias.', 'Responder: ' + ' · '.join(f"`imitador {k}` ({v['custo']})" for k, v in T.RESPOSTAS.items() if _nome_sabido(E) or not v['provas'])])
    r = a[0]; lid = E['gente'][eu]['lugar']
    if r in T.PROVAS and r in (x.get('provas') or []): sys.exit('essa prova você já tem')
    if r == 'medida': return _prova_medida(E, eu, x, a[1:])
    if r == 'olho': return _prova_olho(E, eu, x, a[1:])
    if r in ('caminho', 'ferro'):
        estado.presente(E, eu, 'juntar prova')
        if r == 'caminho' and not any((_itens(E).get(i) or {}).get('onde') == lid for i in x['falsas']): sys.exit('não há na loja daqui nada de que perguntar o caminho')
        if r == 'ferro' and lid != x['cidade']: sys.exit('o ferro dela não se explica daqui')
        ok, pq, _ = _trabalha(E, eu, 1, lambda: _prova_ef(E, r), 'juntar prova')
        return f'Prova nova: {T.PROVAS[r]}.' if ok else f'Parou: {pq}. Nada se apurou.'
    if r not in T.RESPOSTAS: sys.exit('use: `oficina_viva.py imitador caminho|ferro|medida ITEM|olho PESSOA|denuncia|banco|parte|praca|muda|cala`')
    if T.RESPOSTAS[r]['provas'] and not _nome_sabido(E): sys.exit('você ainda não sabe quem é: junte mais uma prova')
    if r == 'muda': sys.exit('mudar o sinal é na bancada, com uma peça sua na mão: `oficina_viva.py sinal ITEM muda` (8 blocos)')
    k = x['pid']; cara = x['cara']
    if r == 'cala':
        _ap(E, [_poe('oficina/imitador', dict(x, respondeu='cala'))], 'ele deixa estar', lid, [eu]); return 'Você deixa estar. As peças seguem saindo.'
    estado.presente(E, eu, 'responder a quem o copia')
    if lid != x['cidade'] or not _presente_(E, k): sys.exit(f"é {estado.em(E, x['cidade'])}, com quem faz, que se responde")
    fim = dict(x, fim=_dia(E), respondeu=r); n = 1
    if r == 'denuncia':
        import gente
        ef = [_poe('oficina/imitador', fim)] + gente.lembra(E, k, eu, 'me levou à guarda pelo sinal', -4); dias = T.CARAS[cara]['parado']; nm = _nm(E, k); ef += _suspende_ef(E, k, dias)
        if cara == 'rancor': ef[0] = _poe('oficina/imitador', dict(fim, volta=_dia(E) + dias)); dito = f'{nm} cai: a guarda lhe fecha a forja. A lei [o|a] solta cedo.'
        elif cara == 'fome':
            ferro = {b: n_ for b, n_ in (E['gente'][k].get('carga') or {}).items() if b.startswith('metal:') and n_ > 0}; ef += dizer_ef(E, lid, 'caro', 2)
            for b, n_ in sorted(ferro.items()): ef += [['pessoa', k, f'carga.{b}', 'soma', -n_], ['estoque', lid, b, 'soma', n_]]
            dito = (f'Levam o ferro de {nm} ({sum(ferro.values())} de metal, que ficam na loja daqui), e' if ferro else f'{nm} não tem ferro em casa que levem;') + f' são {dias} dias sem forjar. A casa passa aperto, e a rua sabe por quem.'
        else:
            somem = [i for i in x['falsas'] if (_itens(E).get(i) or {}).get('dono') != eu and i in _itens(E)]
            for i in somem: ef += [['item', i, 'some'], _poe(f'falsa/{i}', None)]
            dito = f'{nm} confessa antes que perguntem, e fica {dias} dias sem forjar.' + (f' As peças que fez com o seu sinal somem do mundo ({len(somem)}).' if somem else '')
    elif r == 'banco':
        n = 0; O = _O(); ef = O.entra_ef(E, k, 'aprendiz', 'o falsário na sua bancada') if O else []
        if not ef: sys.exit('não há vaga na sua bancada para ele')
        ef += [_poe('oficina/imitador', fim)]; dito = f'{_nm(E, k)} vem para a sua bancada.'
    elif r == 'parte':
        n = 0
        if cara == 'devoto':
            ef = [_poe('oficina/imitador', dict(x, respondeu='parte', fase=1))]; dito = 'Recusa a prata: diz que não é por ela que copia. As peças seguem.'
        else:
            ef = [_poe('oficina/imitador', dict(x, fim=_dia(E), respondeu=r, paga=True))]; dito = 'Aceita: para de copiar, e paga a você, todo mês, o que puder (até 3 de prata).'
    else:      # praca
        falsas = [i for i, it in _itens(E).items() if it.get('dono') == eu and _oc(E).get(f'falsa/{i}')]
        minhas = [i for i, it in _itens(E).items() if it.get('dono') == eu and _minha(E, i, eu)]
        if not falsas or not minhas: sys.exit('para a praça é preciso ter na mão uma peça sua e uma das que não são')
        if cara == 'fome':
            ef = [_poe('oficina/imitador', fim)]; dito = 'Não aparece. A praça ri e depois lhe compra pão: parou.'
        elif max(_itens(E)[i]['cat'] for i in falsas) > max(_itens(E)[i]['cat'] for i in minhas):
            ef = dizer_ef(E, lid, 'duvidosa', 2) + [_poe('oficina/imitador', dict(x, respondeu=r))]; dito = 'A peça [dele|dela] é a melhor das duas, e a praça viu.'
        else:
            ef = [_poe('oficina/imitador', fim)] + dizer_ef(E, lid, 'duvidosa', -5); dito = 'As duas lado a lado: a praça vê qual é qual.'
    if n:
        ok, pq, _ = _trabalha(E, eu, n, lambda: ef, 'responder a quem o copia')
        if not ok: return f'Parou: {pq}. Nada mudou.'
    else: _ap(E, ef, 'a resposta a quem o copia', lid, [eu, k], tipo='servico')
    return concorda(E, dito, k) + (f' ({n} bloco)' if n else '')


def _prova_medida(E, eu, x, a):
    """de qual obra dele tiraram a medida, e na mão de quem ela andou: pergunta-se a quem tem a original"""
    import estado
    if len(a) != 1: sys.exit('use: `oficina_viva.py imitador medida ITEM` (a obra sua que você acha que copiaram)')
    iid = a[0]; it = _itens(E).get(iid)
    if not it or not _minha_vista(E, iid, eu) or not _ao_alcance(E, eu, it): sys.exit('não há essa obra sua ao seu alcance')
    vistas = [i for i in x.get('vistas') or [] if (_oc(E).get(f'falsa/{i}') or {}).get('reconhecida')]
    if not vistas: sys.exit('falta ter uma cópia reconhecida com que comparar (`olha ITEM`)')
    estado.presente(E, eu, 'juntar prova')
    certa = any((_oc(E).get(f'falsa/{i}') or {}).get('modelo') == iid for i in vistas)
    ok, pq, _ = _trabalha(E, eu, 1, lambda: _prova_ef(E, 'medida') if certa else [], 'comparar as medidas')
    if not ok: return f'Parou: {pq}. Nada se apurou.'
    return f"Prova nova: {T.PROVAS['medida']}. (1 bloco)" if certa else 'As medidas não batem: não foi desta que copiaram. (1 bloco)'


def _prova_olho(E, eu, x, a):
    """alguém da cidade de quem copia viu a forja acesa: pede-se que conte (a chance antes, e o dado no pedido)"""
    import estado, fala
    if len(a) not in (1, 2) or len(a) == 2 and a[1] != 'sim': sys.exit('use: `oficina_viva.py imitador olho PESSOA` (mostra a chance) e `... sim` (pede)')
    k = _O()._acha(E, a[0]); lid = E['gente'][eu]['lugar']
    if not _adulto(E, k) or E['gente'][k]['lugar'] != lid or not _presente_(E, k) or E['gente'][k].get('jogador'): sys.exit('é com um adulto que esteja aqui')
    estado.presente(E, eu, 'juntar prova')
    if k in (x.get('ouvidos') or []): sys.exit(f'{_nm(E, k)} já lhe disse o que tinha a dizer')
    chave = f'oficina|olho|{k}'; como = f'oficina_viva.py imitador olho {a[0]}'
    if len(a) == 1:
        c = fala.conta(E, eu, k, 'pequeno'); return fala.mostra(E, eu, chave, c, fala.diz_conta(E, c) + f'\nPergunta-se com `{como} sim` (1 bloco).')
    viu = lid == x['cidade'] and k != x['pid']
    ouviu = _poe('oficina/imitador', dict(do_ja(E, [], 'oficina/imitador', {}), ouvidos=(x.get('ouvidos') or []) + [k])); ef = [ouviu]
    if viu: ef += _prova_ef(E, 'olho', ja=ef)
    r, txt = fala.pede(E, eu, k, 'pequeno', 'que conte se viu forja acesa de noite', efeitos_bem=ef, efeitos_preco=ef, chave=chave, como=como, preco_diz='a palavra de não dizer quem contou')
    if not r['ganhou']: return txt + f'\n{_nm(E, k)} não quer dizer.'
    _trabalha(E, eu, 1, lambda: [], 'ouvir quem viu')
    return txt + (f"\nProva nova: {T.PROVAS['olho']}." if viu and 'olho' in ((_imitador(E) or {}).get('provas') or []) else f'\n{_nm(E, k)} não viu nada que sirva.') + ' (1 bloco)'


def c_confessa(E, a):
    """confessa o segundo sinal na praça"""
    import estado
    eu = _eu(E); s = _oc(E).get('oficina/segundo')
    if not s or s.get('ligaram'): sys.exit('não há nada escondido que confessar')
    estado.presente(E, eu, 'falar na praça'); lid = E['gente'][eu]['lugar']
    ok, pq, _ = _trabalha(E, eu, 1, lambda: [_poe('oficina/segundo', dict(s, ligaram=_dia(E), confessou=True))], 'dizer na praça que os dois sinais são dele')
    return f'Você diz na praça que "{s["nome"]}" também é você. Ninguém pode cobrar o que já sabe. (1 bloco)' if ok else f'Parou: {pq}. Nada foi dito.'


# ---------- o quebrador ----------
def _quebrador(E): x = _oc(E).get('oficina/quebrador'); return x if isinstance(x, dict) and not x.get('fim') else None


def _farpa_de(E, k):
    l = _area('lacos_var')
    return any(f.get('k') == 'mao_armada' for f in (l.farpas(E, k) if l else ()))


def _nasce_quebrador(E):
    x = _oc(E).get('oficina/quebrador'); ano = _ano(_dia(E))
    if _quebrador(E) or (x and x.get('fim') and _dia(E) - x['fim'] < T.NUM['entre']) or _oc(E).get('oficina/quebra_ano') == ano: return []
    quer = (_oc(E).get('oficina/quer') or {}).get('quebrador')
    fora_ = _fora_do_mestre(E); quem = next((k for k in ([quer] if quer else []) + sorted(E['gente']) if k not in fora_ and not E['gente'][k].get('jogador') and _farpa_de(E, k) and _presente_(E, k)), None)
    if not quem: return []
    return [_poe('oficina/quebrador', dict(pid=quem, desde=_dia(E), ult=_dia(E), prox=_dia(E) + T.NUM['quebra'], quebradas=[], fase='compra', fim=None)), _poe('oficina/quebra_ano', ano)]


def _anda_quebrador(E):
    """compra a mais barata ao alcance e quebra na praça; sem prata, o pote"""
    import mercado
    x = _quebrador(E)
    if not x or not _vivo(E, x['pid']): return []
    k = x['pid']
    if not _farpa_de(E, k): return [_poe('oficina/quebrador', dict(x, fim=_dia(E)))]
    if _dia(E) < x.get('prox', 0) or not _presente_(E, k): return []
    eu = _eu(E); lid = E['gente'][k]['lugar']; sal = _saltos(E, lid)
    L = sorted((mercado.preco_peca_em(E, it['onde'], it), i) for i, it in _itens(E).items() if it.get('feito_por') == eu and it.get('tipo') in PECAS and it.get('onde') and not it.get('dono') and not it.get('solto') and sal.get(it['onde'], 99) <= 3 and it['dur'][0] > 0)
    if not L: return [_poe('oficina/quebrador', dict(x, prox=_dia(E) + 7))]
    preco, iid = L[0]; tem = E['gente'][k]['moedas']; it = _itens(E)[iid]; onde = it['onde']
    if tem < preco:
        caixa_ = (E['lugares'][lid].get('estoque') or {}).get('prata', 0); n = min(math.ceil(caixa_ * T.NUM['pote'][1]), preco - tem, int(caixa_))
        ef = [['estoque', lid, 'prata', 'soma', -n], ['pessoa', k, 'moedas', 'soma', n]] if n > 0 else []
        return ef + [_poe('oficina/quebrador', dict(x, fase='pote', prox=_dia(E) + T.NUM['pote'][0]))]
    ef = [['pessoa', k, 'moedas', 'soma', -preco], ['estoque', onde, 'prata', 'soma', preco], ['item', iid, 'onde', 'poe', None], ['item', iid, 'dono', 'poe', k], ['item', iid, 'dur', 'soma', -it['dur'][0]],
          ['item', iid, 'historia', 'junta', f"Dia {_dia(E)}: {_nm(E, k)} a comprou e a quebrou na praça"],
          _poe('oficina/quebrador', dict(x, fase='compra', ult=_dia(E), prox=_dia(E) + T.NUM['quebra'], quebradas=(x['quebradas'] + [iid])[-8:]))]
    ef += dizer_ef(E, lid, 'mata', 1)
    if eu and E['gente'][eu]['lugar'] == lid: E['turno'].setdefault('notas', []).append(f'{_nm(E, k)} comprou {_diz(E, it)} por {preco} de prata e a quebrou na praça, com gente olhando.')
    return ef


# ---------- as voltas ----------
def _perto(E, k, dia=None, iid=''):
    """quem pode bater à porta: vivo, por aqui; de longe, só depois de ter tido tempo de vir"""
    import estado
    eu = _eu(E)
    if not _presente_(E, k) or E['gente'][k].get('jogador'): return False
    aqui = E['gente'][eu]['lugar']; l = E['gente'][k]['lugar']
    if l == aqui: return True
    s = _saltos(E, aqui).get(l, 99)
    return s <= 3 and (dia is None or _dia(E) >= dia + estado.sorte_fixa(E, f'oficina|caminho|{k}|{iid}').randint(1, 7))


def _adulto(E, k): p = E['gente'].get(k) or {}; return _vivo(E, k) and p.get('papel') != 'criança' and (not isinstance(p.get('idade'), int) or p['idade'] >= 16)


def _feitos(E, iid): return ((_oc(E).get('lamina') or {}).get(iid) or {}).get('feitos') or []


def _papel_em(E, lid, *papeis):
    return next((k for k in sorted(E['gente']) if E['gente'][k].get('papel') in papeis and E['gente'][k].get('lugar') == lid and _presente_(E, k) and not E['gente'][k].get('jogador')), None)


def _sangue(E, k):
    import gente
    return sorted(a for a in set(gente.parentes(E, k)) | {a for a, l in (E['gente'][k].get('lacos') or {}).items() if l in ('filho', 'cônjuge', 'irmão', 'pai', 'mãe')} if a != k and _adulto(E, a) and not E['gente'][a].get('jogador'))


BEM = re.compile(r'comprou|\bdeu a|entregou|entregue a|passa de|deixou a|recolheu|guarda para|fica com|ficou com|herd|volta a')


def _por_bem(E, iid, d, desde=0):
    """quem tem a peça a comprou, ganhou ou herdou (o registro da lâmina ou a história da peça), do dia `desde` em diante"""
    r = (_oc(E).get('lamina') or {}).get(iid) or {}
    if r.get('quem') == d and r.get('como') in ('dada', 'comprada') and (r.get('dia') or 0) >= desde: return True
    nome = _nm(E, d)
    for h in (_itens(E).get(iid) or {}).get('historia') or []:
        m = re.match(r'Dia (\d+): (.*)', h, re.S)
        if m and int(m[1]) >= desde and re.search(rf'(?<!\w){re.escape(nome)}(?!\w)', m[2]) and BEM.search(m[2]) and not re.search(r'a tomou', m[2]): return True
    return False


def _tomada_por(E, iid, d):
    """o último fato `tomada` da peça, se foi d quem a tomou de outro e nada depois a deu a d por bem"""
    f = next((x for x in reversed(_peca(E, iid, 'fatos') or []) if x.get('k') == 'tomada'), None)
    return f if f and f.get('quem') == d and f.get('contra') not in (None, d) and not _por_bem(E, iid, d, f['dia']) else None


def _cond(E, k, iid, fato):
    """os dados da volta k para esta peça (quem traz e o que mais), ou None"""
    it = _itens(E)[iid]; d = it.get('dono'); eu = _eu(E); aqui = E['gente'][eu]['lugar']
    dono = d if d and d != eu and _presente_(E, d) else None
    if fato:
        fk = fato['k']; dia = fato['dia']
        if k == 'salvou' and fk == 'salvou' and dono and fato.get('quem') in (None, d): return dict(quem=dono, dia=dia)
        if k == 'quebrada' and fk == 'quebrada' and dono and it['dur'][0] == 0: return dict(quem=dono, dia=dia)
        if k == 'bandeira' and fk == 'tomada' and dono and E['gente'][d].get('papel') != 'ladino' and _tomada_por(E, iid, d): return dict(quem=dono, dia=dia)
        if k == 'juizo' and fk == 'crime':
            c = _papel_em(E, aqui, 'capitão', 'guarda'); return dict(quem=c, contra=fato.get('contra'), culpado=fato.get('quem'), dia=dia) if c else None
        if k in ('inocente', 'dois_filhos') and (d == eu or not d and not it.get('onde')): return None      # a peça tem de poder estar na mão de quem a traz
        if k == 'inocente' and fk == 'inocente' and fato.get('contra') in E['gente']:
            L = [a for a in _sangue(E, fato['contra']) if a != d]
            return dict(quem=L[0], morto=fato['contra'], dia=dia) if L else None
        if k == 'dois_filhos' and fk == 'dois_filhos':
            L = [a for a in (fato.get('contra') or []) if _adulto(E, a)]
            return dict(quem=L[0], outro=L[1], dia=dia) if len(L) >= 2 and d in (None, *L[:2]) and all(_presente_(E, a) for a in L[:2]) else None
        return None
    if k == 'no_prego' and dono and E['gente'][d]['moedas'] < 5 and _feitos(E, iid): return dict(quem=dono)
    if k == 'sem_sono' and dono and (len(_oc(E).get(f'alma/arma/{iid}') or ()) >= 3 or it.get('maldita')): return dict(quem=dono)
    if k == 'do_mestre' and dono and it.get('feito_por') != eu and _mao(E, it.get('feito_por')) < _mao(E, eu): return dict(quem=dono)
    if k == 'altar' and not d and it.get('onde') and len(_feitos(E, iid)) >= 3:
        s = None if _peca(E, iid, 'so_ferro') else _papel_em(E, it['onde'], 'sacerdote')      # ele já disse na praça que é só ferro: a fila não volta
        return dict(quem=s, lid=it['onde']) if s else None
    if k == 'assinada':
        a = _oc(E).get(f'oficina/assinou/{iid}')
        if a and dono and _feitos(E, iid): return dict(quem=dono, aprendiz=a.get('de'))
    if k == 'a_venda' and dono and ((_oc(E).get('lamina') or {}).get(iid) or {}).get('bando') is None and E['gente'][d].get('papel') == 'ladino' and it.get('feito_por') == eu and _tomada_por(E, iid, d): return dict(quem=dono)      # só a roubada: a que ele vendeu ou deu a um ladino é dele
    if k == 'ja_chega' and dono and len(_feitos(E, iid)) >= 5 and (E['gente'][d].get('idade') or 0) >= 50: return dict(quem=dono)
    return None


ESTADO_V = ('no_prego', 'sem_sono', 'do_mestre', 'altar', 'assinada', 'a_venda', 'ja_chega')
FATO_V = {'salvou': 'salvou', 'quebrada': 'quebrada', 'tomada': 'bandeira', 'crime': 'juizo', 'inocente': 'inocente', 'dois_filhos': 'dois_filhos'}


def _voltas_prontas(E):
    fim = (_oc(E).get('oficina/volta') or {}).get('fim') or []; d = _dia(E)
    usadas = {x[0] for x in fim if d - x[2] < T.NUM['volta']}
    out = []
    for iid, it in sorted(_itens(E).items()):
        if not _obra(E, it): continue
        tem_fatos = _peca(E, iid, 'fatos') or []
        pares = [(FATO_V[f['k']], f, T.FATOS[f['k']]['peso'] / max(1, (d - f['dia']) // 28)) for f in tem_fatos if not f.get('usado') and f['k'] in FATO_V]
        pares += [(k, None, T.FATOS['quebrada']['peso'] if k == 'ja_chega' else 2) for k in ESTADO_V]
        for k, f, peso in pares:
            if k in usadas: continue
            x = _cond(E, k, iid, f)
            if not x or not all(_perto(E, a, x.get('dia'), iid) for a in [x['quem']] + ([x['outro']] if x.get('outro') else [])): continue
            if not sabe(E, iid, x['quem']) or [k, x['quem']] in (_peca(E, iid, 'voltas') or []): continue      # a mesma pessoa não volta com a mesma peça e a mesma fala
            quer = (_oc(E).get('oficina/quer') or {}).get(k)
            out.append((-peso - (10 if quer and iid in (quer if isinstance(quer, list) else [quer]) else 0), k, iid, x, f))
    return sorted(out, key=lambda y: y[:3])


def _agenda_segura(E, passo):
    """a entrada deixa um dia mais cedo para a primeira vez de cada coisa"""
    return any(p == passo and dia > _dia(E) for dia, p in (_oc(E).get('oficina/ritmo') or {}).get('agenda') or [])


def _ritmo(E, area, padrao):
    t = getattr(_area('tabelas_oficina_viva'), 'RITMO', None) or {}
    return _dia(E) - (_oc(E).get('oficina/ritmo') or {}).get(area, -999) >= t.get(area, padrao)


# ---------- os dilemas: quem pede ----------
def _encomenda_aberta(E, eu):
    import encomendas, unica_gente
    return bool(encomendas.aberta(E, eu)) or not unica_gente._sem_encomenda(E, eu)


def _valor_de(E, q):
    import tabelas_mercado as C, tabelas_mundo as M
    if q['peca']:
        tipos, cat = q['peca']; return C.valor_peca(cat, 1, 1, peso=M.peso_da_peca(tipos[0], None, 'espada' if tipos[0] == 'arma' else None))
    bem, n, _ = q['custo']; return C.base(bem) * n if bem else 40


def _pede_quem(E, k):
    q = T.DILEMAS[k]; eu = _eu(E); aqui = E['gente'][eu]['lugar']; out = []
    for p in sorted(E['gente']):
        x = E['gente'][p]
        if x.get('jogador') or x.get('lugar') != aqui or not _presente_(E, p): continue
        if k == 'do_menino':
            if not (x.get('papel') == 'criança' or isinstance(x.get('idade'), int) and x['idade'] < 15) or (x.get('idade') or 10) < 8: continue
        elif k == 'para_quebrar':
            y = _quebrador(E)
            if not ((y and y['pid'] == p) or _farpa_de(E, p)): continue
        else:
            if not _adulto(E, p) or q['quem'] and x.get('papel') not in q['quem']: continue
        if not _pode_pagar(E, k, p): continue
        if k in ('os_dois', 'terceiro_golpe') and not _um_outro(E, p, aqui): continue      # sem a outra pessoa da história não há o que responder
        if k == 'pagina' and not _pagina_para(E, p): continue
        if (x.get('afeto') or {}).get(eu, {}).get('r', 0) >= 60 and k != 'para_quebrar': continue
        out.append(p)
    return out


def _pagina_para(E, p):
    """a página de ofício do caderno dele que p ainda não sabe, ou None"""
    import caderno
    eu = _eu(E); L = [c for c in sorted((E['gente'][eu].get('marca') or {}).get('caderno') or {}) if c.startswith(('liga/', 'nuc/')) and caderno.sabe(E['gente'][eu], c) and not caderno.sabe(E['gente'][p], c)]
    return L[0] if L else None


def _da_bolsa(E, k, p):
    q = T.DILEMAS[k]
    return min(math.ceil(q['x'] * _valor_de(E, q)), int(.6 * E['gente'][p]['moedas']))


def _do_cofre(E, k, p):
    """o que o cofre do lugar põe na paga da obra cara (COFRE): só o que falta, e nunca mais que NUM['cofre'] do que ele guarda"""
    if k not in T.COFRE: return 0
    q = T.DILEMAS[k]; tem = int((E['lugares'][E['gente'][p]['lugar']].get('estoque') or {}).get('prata', 0))
    return max(0, min(math.ceil(q['x'] * _valor_de(E, q)) - _da_bolsa(E, k, p), int(tem * T.NUM['cofre'])))


def _paga(E, k, p): return _da_bolsa(E, k, p) + _do_cofre(E, k, p)


def _pode_pagar(E, k, p):
    """só pede quem paga ao menos a metade da conta da tabela (da bolsa, até 60%; em COFRE, o lugar completa): paga de esmola não vira porta"""
    q = T.DILEMAS[k]
    return not q['x'] or _paga(E, k, p) >= max(2, math.ceil(q['x'] * _valor_de(E, q)) * T.NUM['paga_min'])


def _dilema_pronto(E):
    import estado
    eu = _eu(E); d = _dia(E); r = _oc(E).get('oficina/dilema') or {}
    if r.get('aberto') or _agenda_segura(E, 'dilema') or not _ritmo(E, 'dilema', 35) or _encomenda_aberta(E, eu): return None
    recentes = {x[0] for x in r.get('fim') or [] if d - x[1] < T.NUM['volta']}; pediram = {(x[0], x[4]) for x in r.get('fim') or [] if len(x) > 4} | {tuple(x) for x in r.get('pediram') or []}      # `fim` só guarda as últimas; `pediram`, todas: a mesma pessoa não pede duas vezes a mesma coisa
    dz = dizer(E, E['gente'][eu]['lugar']); rs = estado.sorte(E, 'oficina|dilema'); L = []
    m = _mao(E, eu)
    for k, q in T.DILEMAS.items():
        if k in recentes or (q['peca'] and q['peca'][1] > max(0, m - 1)): continue      # não se pede o que a mão dele não faz
        P = [p for p in _pede_quem(E, k) if (k, p) not in pediram]
        if P: L.append((k, P[rs.randrange(len(P))], 2 if k in T.DIZER_AFINA.get(dz, ()) else 1))
    if not L: return None
    n = rs.random() * sum(x[2] for x in L)
    for k, p, w in L:
        n -= w
        if n <= 0: break
    return dict(area='dilema', k=k, peso=1, passo='dilema', dados=dict(de=p))


def candidata(E):
    """a melhor porta pronta hoje (volta antes de dilema), ou None; não aplica nem rola o dado de ninguém"""
    if not G.vale(E) or not _eu(E) or not _vivo(E, _eu(E)): return None
    r = _oc(E).get('oficina/volta') or {}
    if not r.get('aberta') and _ritmo(E, 'volta', 21):
        for peso, k, iid, x, f in _voltas_prontas(E):
            passo = 'volta_boa' if k in ('salvou', 'do_mestre') else 'volta_pesada'
            if _agenda_segura(E, passo): continue
            return dict(area='volta', k=k, peso=-peso, passo=passo, dados=dict(x, iid=iid, fato=f))
    return _dilema_pronto(E)


def _ops(E, reg, ops, area):
    """cada letra diz o que leva, pela mesma conta que cobra (`_custo`)"""
    import estado
    for l in 'abc':
        if l not in ops: continue
        b, bens, prata = _custo(E, reg, l, area); L = []
        if prata: L.append(f'{prata} de prata')
        L += [f'{n} de {estado.nome_bem(bem)}' for bem, n in bens.items()]
        if b and 'bloco' not in ops[l]: L.append(estado.tantos(b, 'bloco') + (' de serviço pesado' if (reg['k'], l) in IGUAIS else ''))
        if L: ops[l] += f" [leva {', '.join(L)}]"
        if area == 'dilema' and l in ACEITA[reg['k']] and T.DILEMAS[reg['k']].get('custo'): ops[l] += f" [na entrega, leva {_pedem(reg)}]"      # o que o sim custa depois, dito antes do sim
    for l in ops: ops[l] = concorda(E, _com_par(ops[l], _tira(E, reg, 'V' if area == 'volta' else 'D', l)), reg.get('quem') or reg.get('de'), _itens(E).get(reg.get('iid')))
    return ops


def _com_par(t, L): return t[:-1] + '; ' + _par(L)[2:] if L and t.endswith(')') else t + _par(L)
def _par(L): return f" ({'; '.join(L)})" if L else ''


def _tira(E, reg, porta, l, w=None):
    """A ÚNICA CONTA DO QUE A LETRA TIRA (além do que `_custo` cobra), dito antes de responder: a lista de frases. `porta`: 'V' volta · 'D' dilema à porta · 'E' a palavra `w` da bigorna"""
    k = reg['k']; L = []
    if porta == 'D' and l in ACEITA[k]:      # o prazo e a pena de faltar, numa frase só com o que a letra já tira de quem pediu
        L.append(f"{(n_ := _estado().tantos(T.DILEMAS[k]['dias'], 'dia'))} para entregar; " + T.LEVA_A_MAL.get((k, l), 'sem entrega, quem pediu leva a mal').format(dias=n_))
    if w == 'recusa': return ['quem pediu leva a mal; de outro povoado, vale por recado']
    if w: t = T.TIRA.get(f'E {k} {l} {w}') or T.TIRA.get(f'E {k} * {w}')
    else: t = T.TIRA.get(f'{porta} {k} {l}')
    if porta == 'D' and not t and l in 'cz' and l not in ACEITA[k]: t = 'quem pediu leva a mal' + (', e {caro}' if reg.get('careiro') else '')
    return L + ([t.format(o=_nm(E, reg.get('outro')), a=_nm(E, reg.get('aprendiz')), **{d: x['mal'] for d, x in T.DIZERES.items() if 'mal' in x})] if t else [])


def _careiro(E, k, p):
    """quem fica sem a obra diz que ele cobra caro? Só quem não pode pagar, e nunca por trabalho sujo"""
    return k not in T.SUJO and _pobre(E, p)


def abre_porta(E, cand):
    """monta o que se vê à porta e chama O.abre. O id do pedido, ou None"""
    O = _O()
    if not O or not cand: return None
    import estado
    k = cand['k']; x = cand['dados']; mais = []
    if cand['area'] == 'volta':
        q = T.VOLTAS[k]; iid = x['iid']; it = _itens(E)[iid]
        fecha_ = lambda t: concorda(E, t, x['quem'], it)
        porta = fecha_(q['porta'].format(Q='', P=_diz(E, it), O=_nm(E, x.get('outro')))).strip(' ,')
        reg = {a: b for a, b in x.items() if a != 'fato'}
        if k == 'quebrada': reg['motivo_'] = estado.sorte(E, f'oficina|quebrou|{iid}').choice(['uso', 'uso', 'obra', 'outro'])
        f = x.get('fato')
        if f:
            L = copy.deepcopy(_peca(E, iid, 'fatos') or [])
            for y in L:
                if y['k'] == f['k'] and y['dia'] == f['dia']: y['usado'] = True
            mais = [_poe(f'peca/{iid}.fatos', L)]
        mais.append(_poe(f'peca/{iid}.voltas', (_peca(E, iid, 'voltas') or []) + [[k, x['quem']]]))
        if it: reg['preco'] = _preco_it(E, it)      # a prata dita à porta é a que se cobra
        reg['lugar'] = aqui = E['gente'][_eu(E)]['lugar']; ja = []      # quem mora a até 3 trechos vem de verdade, com a peça na mão, e fica até a porta fechar
        for a_ in [x['quem']] + ([x['outro']] if k == 'dois_filhos' else []): ja += O.traz_ef(E, a_, aqui, _dia(E) + 17, ja=ja)
        mais += ja
        if k == 'inocente': reg['era'] = it.get('dono')
        if k in ('inocente', 'dois_filhos') and it.get('dono') != x['quem']: mais += _passa_ef(it, x['quem'])
        if k == 'a_venda': reg['antigo'] = _antigo(E, iid)
        casa = _tem_parede(E); c_ = q['c'] if casa or 'c_sem' not in q else q['c_sem']
        ops = _ops(E, dict(reg, k=k), {l: fecha_(t) for l, t in dict(a=q['a'], b=q['b'], c=c_, z=T.Z_VOLTA).items() if ((k, l) not in IGUAIS or _outra(E, it)) and _tem_quem(E, dict(reg, k=k), l)}, 'volta')
        if k == 'assinada': ops['a'] += f' ({_fama_diz(E, -4)})'
        if k == 'juizo': ops['b'] += f" ({_em(T.NUM['visto_juizo'])} de {_nm(E, x['quem'])} ver que é mentira, e levar a mal: {_fama_diz(E, -2)})"
        if k == 'quebrada': ops['c'] += f" (se a falha foi sua, {_em(T.NUM['contam'])} de alguém contar: {_fama_diz(E, -3)}, e {T.DIZERES['duvidosa']['mal']})"
        return O.abre(E, k, 'volta', x['quem'], 'uma resposta: ' + porta, 14, ops, 'z', reg, motivo='?', mais=mais)
    q = T.DILEMAS[k]; p = x['de']; paga = _paga(E, k, p)
    curta = paga and paga < math.ceil(q['x'] * _valor_de(E, q))
    do_cofre = _do_cofre(E, k, p)
    pag = _pagina_para(E, p) if k == 'pagina' else None
    porta = _porta_diz(E, k, p, pag) + (f' · paga {paga} de prata' + (f' ({paga - do_cofre} da bolsa e {do_cofre} do cofre do lugar' + (': é o que há)' if curta else ')') if do_cofre else ' (é o que a bolsa dá)' if curta else '') if paga else ' · não paga em prata')
    care = _careiro(E, k, p); ops = _ops(E, dict(k=k, prata=paga, de=p, careiro=care), {l: t for l, t in _letras_diz(E, k, p).items() if _oferece(E, k, l)}, 'dilema'); triplo = _triplo(E) if k == 'prego' and 'b' in ops else 0
    if triplo: ops['b'] += f' (o tropeiro paga {triplo} de prata)'
    if k == 'nome_alheio' and 'b' in ops: ops['b'] += f" (na entrega, {T.NUM['convence']}% de [ele|ela] aceitar o seu nome; senão paga só a peça)"
    if 'b' in ops: ops['b'] = concorda(E, ops['b'], p)
    return O.abre(E, k, 'dilema', p, 'uma obra: ' + porta, 7, ops, 'z', dict(de=p, lugar=E['gente'][p]['lugar'], prata=paga, cofre=do_cofre, careiro=care, **(dict(triplo=triplo) if triplo else {}), **(dict(pagina=pag) if pag else {})), motivo='isto não acaba na entrega',
                  mais=[_poe('oficina/dilema.pediram', list((_oc(E).get('oficina/dilema') or {}).get('pediram') or []) + [[k, p]])])


def _passa_ef(it, k):
    """a peça passa à mão de k, venha de outra mão ou do chão"""
    i = it['id']; return ([['item', i, 'uso', 'poe', None]] if it.get('uso') else []) + ([['item', i, 'solto', 'poe', None]] if it.get('solto') else []) + ([['item', i, 'onde', 'poe', None]] if it.get('onde') else []) + [['item', i, 'dono', 'poe', k]]


def _antigo(E, iid):
    """de quem a peça foi tomada"""
    return (next((x for x in reversed(_peca(E, iid, 'fatos') or []) if x.get('k') == 'tomada'), None) or {}).get('contra')


def _tem_quem(E, reg, l):
    """a letra que põe outra pessoa em cena só aparece se essa pessoa está ali, ou veio junto (a quem perdeu a peça, morta, não se devolve nada: a peça fica com ele)"""
    k = reg['k']; q = reg.get(_O().USA.get((k, l), ''))
    return q not in E['gente'] or k == 'dois_filhos' or k == 'a_venda' and not _vivo(E, q) or _presente_(E, q) and E['gente'][q]['lugar'] == reg['lugar']


def _tem_parede(E):
    """ele tem oficina sua, onde pendurar uma peça?"""
    m = (E['gente'].get(_eu(E)) or {}).get('marca') or {}; return bool(m.get('oficina_propria')) and not isinstance(m.get('emprestada'), dict)


def _triplo(E):
    """(prego, letra b) o que o tropeiro paga hoje pelo ferro, da prata que há no lugar"""
    return min(T.NUM['triplo'], int((E['lugares'][E['gente'][_eu(E)]['lugar']].get('estoque') or {}).get('prata', 0)))


def _oferece(E, k, l):
    """a letra que hoje não se pode cumprir não aparece: sem ferro (ou sem prata no lugar) não há o que vender ao tropeiro; a jura do nome calado não deixa assinar"""
    if (k, l) == ('prego', 'b'): return _falta_custo(E, dict(k=k), l) is None and _triplo(E) > 0
    return not ((k, l) == ('nome_alheio', 'b') and _calado(E, _eu(E)))


def _porta_diz(E, k, p, pag=None): return concorda(E, T.DILEMAS[k]['porta'], p).format(Q='', pagina=_O()._cabe(_O()._pagina_diz(E, _eu(E), pag).rstrip('.'), 90) if pag else 'de ofício').strip(' ,')
def _letras_diz(E, k, p): q = T.DILEMAS[k]; return {l: concorda(E, t, p) for l, t in dict(a=q['a'], b=q.get('b'), c=q['c'], z=T.Z_DILEMA).items() if t}      # `dote` não tem b


# ---------- os custos ----------
def _na_virada():
    f = sys._getframe(1)
    while f:
        if f.f_code.co_name in ('_mundo_vira', 'virada'): return True
        f = f.f_back
    return False


def _bem(it):
    """a matéria principal da peça, a mesma que o conserto dela gasta (o arco é madeira; a armadura de couro, couro), até a categoria Rara"""
    import oficio
    return oficio._materia_conserto(it) or f"metal:{min(it['cat'], 2)}"


IGUAIS = {('salvou', 'c'), ('dois_filhos', 'c')}      # as letras em que nasce outra peça, da mão dele


def _outra(E, it):
    """(blocos, {bem: n}) da obra de uma peça igual a esta: a matéria inteira e os blocos da categoria dela, como na bancada. None: igual não se faz, por ser Épica ou melhor, ter matéria com
    nome, efeito ou obra-prima, ou por pedir mais mão do que a dele"""
    import oficio, tabelas_oficio as TO
    if not it or it.get('tipo') not in PECAS or it['cat'] > 2 or it.get('materia_de') or it.get('efeitos') or it.get('efeitos_livres'): return None
    if oficio.mao(E['gente'][_eu(E)], oficio.oficio_de(it)) < TO.MAO_DA_OBRA[it['cat']]: return None
    return TO.blocos(it['cat']), dict(oficio.materia_de(it))


def _custo(E, reg, letra, area):
    """(blocos, {bem: n}, prata) que a letra cobra dele"""
    k = reg['k']; b = 0; bens = {}; prata = 0
    if area == 'volta':
        it = _itens(E).get(reg.get('iid')) or {}; preco = _preco_reg(E, reg, it) if it else 0
        b = {('salvou', 'a'): 2, ('salvou', 'b'): 3, ('dois_filhos', 'a'): 2, ('quebrada', 'a'): 3, ('quebrada', 'b'): 1, ('bandeira', 'a'): 2, ('bandeira', 'b'): 2, ('sem_sono', 'b'): 6,
             ('do_mestre', 'a'): 3, ('do_mestre', 'b'): 1, ('altar', 'a'): 1, ('assinada', 'c'): 2, ('a_venda', 'a'): 4, ('ja_chega', 'a'): 2, ('ja_chega', 'b'): 1, ('ja_chega', 'c'): 4, ('inocente', 'c'): 1}.get((k, letra), 0)
        if (k, letra) in IGUAIS: b, bens = _outra(E, it) or (0, {})
        if k == 'no_prego' and letra in 'ab': prata = math.ceil(preco / 3) if letra == 'a' else preco
        if k == 'do_mestre' and letra == 'c': prata = preco
        if k == 'a_venda' and letra in 'ab': prata = math.ceil(preco / 2)
    elif (k, letra) in (('ferros', 'b'), ('cadafalso', 'b')): b = 1
    elif k == 'santo' and letra == 'b': b = 4; bens = {'metal:1': 2}
    elif k == 'pagina' and letra == 'b': b = 4
    elif k == 'prego' and letra == 'b': bem, n, b = T.DILEMAS[k]['custo']; bens = {bem: n}      # o mesmo ferro e o mesmo serviço, para outra mão
    elif k == 'do_marido' and letra == 'b': b = 1
    return b, bens, prata


def _preco_reg(E, reg, it): return reg.get('preco') or _preco_it(E, it)


def _preco_it(E, it):
    import mercado
    return mercado.preco_peca_em(E, E['gente'][_eu(E)]['lugar'], it)


def falta(E, reg, letra):
    """o porquê de a letra não caber agora (antes de gastar), ou None. O `b` que só pergunta é resposta como as outras: custa o que diz e a porta volta"""
    return _falta_custo(E, reg, letra)


NAO_ASSINA = 'a sua jura não deixa pôr o nome em obra nenhuma'
CONSERTAM = {('salvou', 'a'), ('salvou', 'b'), ('quebrada', 'a'), ('quebrada', 'b'), ('quebrada', 'c'), ('bandeira', 'a'), ('bandeira', 'b'), ('do_mestre', 'a')}


def _falta_custo(E, reg, letra, separado=False):
    """`separado`: a matéria já saiu da carga, no primeiro bloco"""
    area = 'volta' if reg['k'] in T.VOLTAS else 'dilema'; eu = _eu(E)
    if letra in ('z', None): return None
    if (reg['k'], letra) == ('nome_alheio', 'b') and _calado(E, eu): return NAO_ASSINA
    if (reg['k'], letra) in IGUAIS:
        if not _outra(E, _itens(E).get(reg.get('iid'))): return 'outra igual a essa não sai da sua mão'
        if _bancada(E, eu) is None: return 'não há bancada aqui'
    _, bens, prata = _custo(E, reg, letra, area); p = E['gente'][eu]
    if prata > p['moedas']: return f'falta prata: são {prata}'
    for bem, n in ({} if separado else bens).items():
        if (p.get('carga') or {}).get(bem, 0) < n:
            import estado
            return f'falta matéria: {n} de {estado.nome_bem(bem)}'
    it = _itens(E).get(reg.get('iid'))
    if it and (reg['k'], letra) in CONSERTAM and it['dur'][1] > it['dur'][0]:      # toda letra que conserta pergunta antes, como a bancada
        import oficio
        nao = oficio.recusa_conserto(E, eu, it, it['dur'][1] - it['dur'][0])
        if nao: return str(nao).rstrip('.')
    return None


# ---------- o que cada letra faz ----------
class _R:
    """o rascunho de uma resposta: os efeitos de um evento só, e o que a mesa lê"""
    def __init__(s, E, reg, lid=None): s.E = E; s.reg = reg; s.ef = []; s.L = []; s.eu = _eu(E); s.q = reg.get('quem') or reg.get('de'); s.lid = lid or E['gente'][s.eu]['lugar']; s.consertos = []      # `lid`: onde a coisa se passa (a porta), que nem sempre é onde ele está
    reabre = separado = False      # separado: a matéria saiu da carga no primeiro bloco, e não se gasta outra vez
    def nm(s, k=None): return _nm(s.E, k or s.q)
    def avisa(s):
        """o aviso `conserto`, depois de gravado: um por peça que recobrou durabilidade"""
        for iid, n in s.consertos:
            if iid in _itens(s.E): G.avisa('conserto', s.E, s.eu, iid, n)
    def tx(s, t): return concorda(s.E, t, s.q, _itens(s.E).get(s.reg.get('iid')))
    def diz(s, t): s.L.append(s.tx(t))
    def lembra(s, k, txt, peso):
        import gente
        if _vivo(s.E, k): s.ef += gente.lembra(s.E, k, s.eu, s.tx(txt), peso)
    def bolsa(s, k): return s.E['gente'][k]['moedas'] + sum(f[4] for f in s.ef if f[:3] == ['pessoa', k, 'moedas'])
    def recebe(s, k, n):
        n = min(int(n), s.bolsa(k)) if _vivo(s.E, k) else 0
        if n > 0: s.ef.extend([['pessoa', k, 'moedas', 'soma', -n], ['pessoa', s.eu, 'moedas', 'soma', n]]); s.diz(f'Recebe {n} de prata.')
    def paga(s, k, n):
        n = min(int(n), s.bolsa(s.eu))
        if n <= 0: return
        s.ef.append(['pessoa', s.eu, 'moedas', 'soma', -n])
        s.ef.append(['pessoa', k, 'moedas', 'soma', n] if k and _vivo(s.E, k) else ['estoque', s.lid, 'prata', 'soma', n]); s.diz(f'Paga {n} de prata.')
    def gasta(s, bem, n):
        if n > 0 and not s.separado: s.ef.append(['pessoa', s.eu, f'carga.{bem}', 'soma', -n])
    def fama(s, n):
        import dons
        p = s.E['gente'][s.eu]; n = max(n, -int(p.get('fama') or 0))
        if not n: return
        ef = dons.fama(s.E, s.eu, n)      # o nome calado não tem fama: então nada se diz
        if ef: s.ef.extend(ef); s.diz(f'Fama {sum(f[4] for f in ef if f[2] == "fama"):+}.')
    def dizer(s, d, n, lid=None): s.ef.extend(dizer_ef(s.E, lid or s.lid, d, n, ja=s.ef))
    def viu(s, ato):
        f = getattr(_area('legado'), 'viu_ef', None)
        if f: s.ef.extend(f(s.E, ato, ja=s.ef) or [])
    def laco(s, fn, *a):
        f = getattr(_area('lacos_var'), fn, None)
        if f: s.ef.extend(f(s.E, *a, ja=s.ef) or [])
    def dono(s, iid, k):
        it = _itens(s.E)[iid]
        if it.get('uso'): s.ef.append(['item', iid, 'uso', 'poe', None])
        if k and not _vivo(s.E, k): k = None
        if not k and not it.get('onde'): s.ef.extend([['item', iid, 'dono', 'poe', None], ['item', iid, 'onde', 'poe', s.lid]]); return
        if it.get('onde') and k: s.ef.append(['item', iid, 'onde', 'poe', None])
        s.ef.append(['item', iid, 'dono', 'poe', k])
    def some(s, iid): s.ef.append(['item', iid, 'some'])
    def conta(s, iid, t): s.ef.append(['item', iid, 'historia', 'junta', f'Dia {_dia(s.E)}: {t}'])
    def inteira(s, iid):
        it = _itens(s.E)[iid]; n = it['dur'][1] - it['dur'][0]
        if n > 0: s.ef.append(['item', iid, 'dur', 'soma', n]); s.consertos.append((iid, n))
        return n
    def igual(s, iid, k):
        """outra peça igual, da sua mão, para k; o id dela"""
        import itens
        if not _vivo(s.E, k): return None
        it = _itens(s.E)[iid]; mais = dict(feito_por=s.eu, dia=_dia(s.E))
        if it['tipo'] == 'arma': mais['familia'] = it['familia']
        elif it['tipo'] == 'armadura': mais.update(material=it['material'], cobre=list(it.get('cobre') or []), talhe=it.get('talhe'))
        reg = itens.item(it['tipo'], it['cat'], **mais); reg['dono'] = k
        novo = f"i{s.E['itens']['seq'] + 1:04d}"; s.ef.append(['item', 'nasce', reg]); return novo
    def fato(s, iid, k): s.ef.extend(fato_ef(s.E, iid, k, s.lid, s.q, ja=s.ef))
    def vem(s, dias, chave, **dados):
        O = _O()
        if O: s.ef.extend(O.vem_ef(s.E, _dia(s.E) + dias, chave, dados, ja=s.ef) or [])


def _v_salvou(r, l, iid, it):
    if l == 'a': r.inteira(iid); r.recebe(r.q, _preco_it(r.E, it) // 5); r.conta(iid, f'guarda {_nm(r.E, r.q)}: a marca do golpe ficou'); r.lembra(r.q, 'desamassou e deixou a marca do golpe', 2); r.diz('A marca fica. [Ele|Ela] passa o dedo nela antes de agradecer.')
    elif l == 'b': r.inteira(iid); r.recebe(r.q, 2 * (_preco_it(r.E, it) // 5)); r.lembra(r.q, 'apagou a marca do golpe', -1); r.diz('Fica como [[nova|novo]]. [Ele|Ela] olha como quem perdeu uma coisa.')
    elif l == 'c': [r.gasta(b, n) for b, n in _outra(r.E, it)[1].items()]; r.dono(iid, r.eu); r.igual(iid, r.q); r.dizer('aguenta', 2); r.lembra(r.q, 'me deu outra pela que me salvou', 1); r.diz('[[A amassada|O amassado]] vai para a parede. Quem entra pergunta [[dela|dele]].' if _tem_parede(r.E) else '[[A amassada|O amassado]] fica com você, e a história do golpe corre.')
    else:
        n = min(5, it['dur'][0])
        if n: r.ef.append(['item', iid, 'dur', 'soma', -n])
        r.diz(f"{r.nm()} leva {_diz(r.E, it)} a outro ferreiro, que conserta mal: a peça perde {n} de durabilidade.")


def _v_inocente(r, l, iid, it):
    d = r.reg['era'] if 'era' in r.reg else it.get('dono')
    if l == 'a': r.some(iid); r.laco('tira_farpa_ef', r.q, 'mao_armada'); r.lembra(r.q, 'quebrou a arma diante de mim', 2); r.lembra(d, 'quebrou a minha arma', -3); r.diz('A peça se parte na bancada. Quem a usava vai cobrar.')
    elif l == 'b': r.dono(iid, d); r.dizer('mata', 2); r.lembra(r.q, 'devolveu a arma a quem matou', -3); r.diz('[Ele|Ela] vê de que lado você ficou.')
    elif l == 'c': r.dono(iid, r.eu); r.lembra(r.q, 'ficou com a arma e perguntou como foi', 1); r.diz(f"A história vem inteira, e com ela um nome: {_nm(r.E, d) if d else 'alguém que você conhece'} não disse tudo.")
    else: r.lembra(r.q, 'calou diante da arma', -2); r.diz(f'{r.nm()} pega {_diz(r.E, it)} e vai embora com [[ela|ele]].'); r.dono(iid, r.q)


def _v_dois_filhos(r, l, iid, it):
    o = r.reg['outro']
    if l == 'a': r.some(iid); r.ef.extend([['pessoa', k, f'carga.{_bem(it)}', 'soma', 1] for k in (r.q, o) if _vivo(r.E, k)]); r.lembra(r.q, 'partiu a peça do meu sangue', -1); r.lembra(o, 'partiu a peça do meu sangue', -1); r.diz('1 da matéria dela para cada um. Os dois saem juntos, e nenhum lhe agradece.')
    elif l == 'b': r.dono(iid, r.q); r.laco('farpa_ef', o, 'tomou', 3); r.lembra(r.q, 'disse que era minha', 2); r.diz(f'É de {_nm(r.E, r.q)}. {_nm(r.E, o)} sai sem olhar para trás.')
    elif l == 'c': [r.gasta(b, n) for b, n in _outra(r.E, it)[1].items()]; r.dono(iid, r.q); n = r.igual(iid, o); r.conta(n, 'uma de duas iguais') if n else None; r.lembra(r.q, 'me entregou a do meu pai', 1); r.lembra(o, 'me entregou a do meu pai', 1); r.diz('Saem os dois achando que têm a verdadeira.')
    else: r.dono(iid, r.q); r.lembra(o, 'não disse de quem era', -1); r.diz(f'{r.nm()} fica com {_diz(r.E, it)}. {r.nm(o)} vai embora.')


def _v_quebrada(r, l, iid, it):
    m = r.reg.get('motivo_', 'uso'); n = _preco_it(r.E, it) // 5
    if l == 'a': r.inteira(iid); r.fato(iid, 'culpa_assumida'); r.lembra(r.q, 'refez de graça, sem perguntar', 2); r.viu('refaz'); r.diz('[[Refeita|Refeito]], sem paga. [Ele|Ela] sai dizendo que você responde.')
    elif l == 'b':
        if m == 'obra': r.inteira(iid); r.fato(iid, 'culpa_assumida'); r.lembra(r.q, 'disse na minha cara que a falha era dele', -2); r.viu('refaz'); r.diz('Era falha sua, e você diz isso a quem quase morreu.')
        else: r.inteira(iid); r.recebe(r.q, n); r.lembra(r.q, 'me disse a verdade sobre a quebra', -1 if m == 'uso' else 1); r.diz('O que o ferro diz: uso ruim.' if m == 'uso' else 'O que o ferro diz: mexeu [[nela|nele]] outra mão.')
    elif l == 'c':
        r.inteira(iid); r.recebe(r.q, 2 * n); r.viu('cala'); r.diz('[Ele|Ela] paga. Você não diz nada.')
        import estado
        if m == 'obra' and estado.sorte(r.E, f'oficina|conta|{iid}').random() < T.NUM['contam']: r.fama(-3); r.dizer('duvidosa', 2); r.diz('Alguém do ofício olhou a peça, e conta.')
    else: r.dizer('caro', 1); r.lembra(r.q, 'não respondeu pela peça', -2); r.diz(f'{r.nm()} leva os pedaços ({_diz(r.E, it)}) a outro ferreiro, que diz o que quer.')


def _v_no_prego(r, l, iid, it):
    p = _preco_reg(r.E, r.reg, it)
    if l in 'ab':
        v = math.ceil(p / 3) if l == 'a' else p; r.paga(None, v); r.dono(iid, r.eu)
        if l == 'a': r.vem(28, 'v:prego', iid=iid, quem=r.q, n=v, lid=r.lid); r.lembra(r.q, 'resgatou a minha peça e guarda para mim', 2); r.diz(f'Fica guardada com você até o Dia {_dia(r.E) + 28}, {_estado().em(r.E, r.lid)}: nesse dia, se [ele|ela] tiver os {v} de prata, paga e leva; se não tiver, a peça volta à loja, e a sua prata não. Se você não estiver, [ele|ela] espera mais 28 dias.')
        else: r.lembra(r.q, 'ficou com a minha peça', -1); r.diz('É [[sua|seu]] de novo. [Ele|Ela] [[a|o]] vê na ' + ('sua parede' if _tem_parede(r.E) else 'sua mão') + ', e lembra.')
    else: r.dono(iid, None); r.ef.append(['item', iid, 'onde', 'poe', r.lid]); r.lembra(r.q, 'deixou a minha peça ir', -1); r.diz(f'A loja põe à venda {_diz(r.E, it)}. {r.nm()} fica sem ferro.')


def _v_bandeira(r, l, iid, it):
    n = _preco_it(r.E, it) // 5
    if l == 'a': r.inteira(iid); r.recebe(r.q, n); r.dizer('dois_lados', 1); r.lembra(r.q, 'consertou sem perguntar de onde veio', 1); r.diz('Ofício é ofício.')
    elif l == 'b': r.inteira(iid); r.recebe(r.q, n); r.ef.extend([_poe(f'peca/{iid}.costura', _dia(r.E)), _poe(f'peca/{iid}.sabem', [])]); r.lembra(r.q, 'consertou a minha peça', 1); r.diz('Leva o conserto, e um ponto que só você sabe.')
    elif l == 'c': r.dono(iid, r.eu); r.lembra(r.q, 'me tomou a arma na bancada', -4); r.vem(28, 'v:bandeira', quem=r.q); r.diz('[Ele|Ela] vai embora sem [[ela|ele]], devagar.')
    else: r.dizer('dois_lados', -1); r.lembra(r.q, 'não me quis atender', -1); r.diz(f'{r.nm()} leva {_diz(r.E, it)} a outro ferreiro.')


def _v_sem_sono(r, l, iid, it):
    if l == 'a': r.dono(iid, r.eu); r.ef.append(['pessoa', r.eu, 'sono', 'soma', 2]); r.lembra(r.q, 'ficou com a peça que não me deixava dormir', 2); r.diz('O que a peça lembra passa a ser seu. Você dorme mal (sono +2).')
    elif l == 'b':
        if it.get('maldita'): r.ef.append(['item', iid, 'maldita', 'poe', None])
        if _oc(r.E).get(f'alma/arma/{iid}'): r.ef.append(_poe(f'alma/arma/{iid}', None))      # quieta: ela já não lembra a ninguém
        r.lembra(r.q, 'foi comigo ao lugar da morte', 3); r.fama(1); r.conta(iid, 'devolveram à família uma coisa do morto'); r.diz('A peça fica quieta.')
    elif l == 'c': r.lembra(r.q, 'disse que era coisa da minha cabeça', -1); r.vem(14, 'v:sono', iid=iid, quem=r.q); r.diz('[Ele|Ela] recolhe a peça, sem resposta.')
    else: r.dono(iid, None); r.ef.extend([['item', iid, 'onde', 'poe', r.lid], ['item', iid, 'solto', 'poe', True]]); r.diz(f'{r.nm()} larga {_diz(r.E, it)} no chão, para quem passar.')


def _v_do_mestre(r, l, iid, it):
    n = _preco_it(r.E, it) // 5
    if l == 'a': r.inteira(iid); r.recebe(r.q, n); r.conta(iid, 'corrigida por outra mão'); r.fato(iid, 'conserto_contado'); r.viu('refaz'); r.lembra(r.q, 'deu corte ao ferro antigo', 1); r.diz('[[Corrigida|Corrigido]]. Fica dito na história [[dela|dele]] que outra mão a corrigiu.')
    elif l == 'b': r.ef.append(['pessoa', r.eu, 'treino.forja', 'soma', 2]); r.lembra(r.q, 'me explicou por que o ferro foi feito assim', 1); r.diz('[Ele sai convencido|Ela sai convencida], e você aprendeu com a outra mão (+2 de treino de forja).')
    elif l == 'c': r.paga(r.q, _preco_reg(r.E, r.reg, it)); r.dono(iid, r.eu); r.diz('Coisa antiga não se conserta: é [[sua|seu]].')
    else: r.lembra(r.q, 'não quis mexer na peça antiga', -1); r.diz(f'{r.nm()} segue com {_diz(r.E, it)} como está.')


def _v_altar(r, l, iid, it):
    lid = r.reg.get('lid') or r.lid
    if l == 'a': r.dizer('da_gente', -2, lid); r.lembra(r.q, 'disse na praça que é só ferro', -2); r.ef.append(_poe(f'peca/{iid}.so_ferro', _dia(r.E))); r.diz('As velas se apagam. O ferido vai ao curandeiro, e a fila não volta.')
    elif l == 'b': r.vem(14, 'v:altar', lid=lid, iid=iid); r.lembra(r.q, 'deixou a casa em paz', 1); r.diz('A fila segue.')
    elif l == 'c': r.fama(1); r.lembra(r.q, 'ajudou o ferido a beber', 2); r.vem(28, 'v:remedio', lid=lid, quem=r.q); r.diz('O ferido bebe, e melhora.')
    else: r.vem(14, 'v:altar', lid=lid, iid=iid); r.diz(f'{r.nm()} fica sem resposta, e a fila por {_diz(r.E, it)} segue.')


def _v_assinada(r, l, iid, it):
    a = r.reg.get('aprendiz')
    if l == 'a': r.fama(-4); r.laco('grato_ef', a, 2, 'disse de quem era a mão'); r.ef.append(_poe(f'oficina/assinou/{iid}', None)); r.viu('refaz'); r.lembra(r.q, 'me disse de quem era a mão', 1); r.diz('[Ele|Ela] atravessa a oficina e aperta a mão certa.')
    elif l == 'b': r.fama(1); r.lembra(a, 'recebeu o aperto de mão pela minha obra', -2); r.viu('cala'); r.ef.append(_poe(f'oficina/assinou/{iid}', None)); r.diz('Você aperta a mão. No fole, alguém ouviu.')
    elif l == 'c': r.ef.extend([_poe(f'oficina/assinou/{iid}', None), _poe(f'peca/{iid}.sinal', 'sinal')]); r.conta(iid, f'rebatida a quatro mãos, com {_nm(r.E, a)}'); r.fama(1); r.lembra(a, 'bateu comigo, diante do dono', 3); r.diz('O seu sinal fica na peça, e a história dela diz as quatro mãos.')
    else: r.ef.append(_poe(f'oficina/assinou/{iid}', None)); r.lembra(a, 'deixou o meu nome de fora', -2); r.viu('cala'); r.diz(f'{r.nm()} conta na taverna quem fez {_diz(r.E, it)}, com o nome errado.')


def _v_juizo(r, l, iid, it):
    import estado
    c = r.reg.get('culpado')
    if l == 'a': r.fama(2); r.lembra(c, 'o ferro que ele fez me entregou', -4); r.lembra(r.q, 'disse o que o corte dizia', 2); r.conta(iid, 'o corte foi lido diante do capitão'); r.diz('Você diz o que o corte diz. O culpado ouviu, e pode ser um freguês.')
    elif l == 'b':
        if estado.sorte(r.E, f'oficina|juizo|{iid}').random() < T.NUM['visto_juizo']: r.fama(-2); r.lembra(r.q, 'sabia e disse que não dava para saber', -3); r.diz(f'{_nm(r.E, r.q)} também conhece ferro, e viu que você mentiu.')
        else: r.diz(f'{_nm(r.E, r.q)} guarda o pano e sai.')
    elif l == 'c':
        outro = next((k for k in sorted(r.E['gente']) if _adulto(r.E, k) and k not in (r.q, c) and not r.E['gente'][k].get('jogador') and r.E['gente'][k]['lugar'] == r.lid), None)
        r.lembra(outro, 'disse o meu nome ao capitão, e era mentira', -5); r.viu('cala'); r.vem(56, 'v:mentira', quem=outro); r.diz(f"Você diz um nome{f': {_nm(r.E, outro)}' if outro else ''}. [Ele|Ela] anota.")
    else: r.dizer('mata', 1); r.diz(f'{r.nm()} decide sem você o que {_diz(r.E, it)} fez.')


def _v_a_venda(r, l, iid, it):
    antigo = _antigo(r.E, iid); v = math.ceil(_preco_reg(r.E, r.reg, it) / 2)
    if l == 'a':
        r.paga(r.q, v)
        if _vivo(r.E, antigo) and antigo != r.eu: r.dono(iid, antigo); r.lembra(antigo, 'comprou a minha peça roubada e veio trazê-la', 4); r.laco('grato_ef', antigo, 2, 'trouxe a peça roubada'); r.diz(f'Volta a {_nm(r.E, antigo)}.')
        else: r.dono(iid, r.eu); r.diz('Não há mais a quem levar: fica com você.')
    elif l == 'b': r.paga(r.q, v); r.dono(iid, r.eu); r.lembra(antigo, 'ficou com a peça que era minha', -2); r.diz('É [[sua|seu]] de novo.' + (f' {_nm(r.E, antigo)} soube onde a peça ficou, e leva a mal.' if _vivo(r.E, antigo) and antigo != r.eu else ''))
    elif l == 'c': r.lembra(r.q, 'perguntou onde achei, com o martelo na mão', -1); r.dizer('da_gente', 1); r.diz(f"[Ele|Ela] diz onde: {'na mão de ' + _nm(r.E, antigo) + ', que não [[a|o]] deu' if _vivo(r.E, antigo) else 'com um corpo, na beira da estrada'}; e a fome em casa.")
    else: r.dono(iid, None); r.ef.append(['item', iid, 'onde', 'poe', r.lid]); r.diz(f'{r.nm()} vende {_diz(r.E, it)} na loja daqui.')


def _v_ja_chega(r, l, iid, it):
    if l == 'a': r.some(iid); r.ef.extend([['pessoa', r.q, f'carga.{_bem(it)}', 'soma', 1]] if _vivo(r.E, r.q) else []); r.dizer('responde', 1); r.lembra(r.q, 'desfez a peça quando eu pedi', 2); r.diz('Não há mais aquela peça no mundo. A praça sente.')
    elif l == 'b':
        ali = lambda k: _presente_(r.E, k) and r.E['gente'][k]['lugar'] == r.lid      # passa-se de mão a mão
        h = next((k for k in _sangue(r.E, r.q) if ali(k)), None) or next((k for k in sorted(r.E['gente']) if _adulto(r.E, k) and ali(k) and k != r.q and not r.E['gente'][k].get('jogador')), None)
        if h: r.dono(iid, h); r.lembra(h, 'me escolheu para a peça', 2); r.lembra(r.q, 'me ajudou a passá-la adiante', 1); r.conta(iid, f'passa de {_nm(r.E, r.q)} a {_nm(r.E, h)}'); r.diz(f'Passa a {_nm(r.E, h)}, com os feitos e os inimigos.')
        else: r.diz('Não há a quem passar: [ele|ela] [[a|o]] leva.')
    elif l == 'c': r.some(iid); r.lembra(r.q, 'refundiu a arma em ferro de trabalho', 2); r.vem(91, 'v:refundida', lid=r.lid, quem=r.q); r.diz('Vira ferro de trabalho.')
    else: r.some(iid); r.diz(f'{r.nm()} enterra {_diz(r.E, it)}: não há mais essa peça no mundo.')


RES_V = {k: globals()[f'_v_{k}'] for k in T.VOLTAS}


def _vai_a_outro(r, k, calou=False):
    """quem pediu fica sem a obra, por recusa ou por silêncio: as duas pesam igual (e a porta o disse)"""
    r.lembra(r.q, 'não me respondeu ao que pedi' if calou else 'não me quis fazer', T.PESA.get(k, -1))
    if r.reg.get('careiro'): r.dizer('caro', 1, r.E['gente'][r.q]['lugar'])
    if calou: r.diz(f'{r.nm()} ficou sem resposta ao que pediu, leva a mal, e vai a outro ferreiro.'); return
    r.viu('recusa'); r.diz(f'{r.nm()} leva a mal, e vai a outro ferreiro, que faz do jeito pedido. Você ouve depois.'); r.vem(14, 'd:recusa', k=k, quem=r.q)


ACEITA = {k: ('a', 'b') for k in T.DILEMAS}
ACEITA.update(os_dois=('a', 'b', 'c'), prego=('a', 'c'), santo=('a',), pagina=('a',), dote=('a',))
ACEITA.update({k: ('a',) for k in T.PERGUNTAM})
def _segredo(): return getattr(_area('tabelas_segredo'), 'OFICINA_RESPOSTAS', None) or {}


def _ouve(E, reg):
    """o que a pergunta ouve, fixo no pedido (com as chances do Mestre onde há). '' sem o arquivo do Mestre"""
    import estado
    k = reg['k']; L = _segredo().get(k)
    if not L: return ''
    p = ((getattr(_area('tabelas_segredo'), 'OFICINA', None) or {}).get('chances') or {}).get(k)
    if isinstance(p, (int, float)): p = (p, 1 - p)
    r = estado.sorte_fixa(E, f"oficina|dilema|{reg['xid']}")
    return r.choices(L, weights=p)[0] if p and len(p) == len(L) else r.choice(L)


def _um_outro(E, p, lid):
    """o outro da história (o adversário, o segundo freguês): um adulto do lugar, fixo no pedido"""
    return next((x for x in sorted(E['gente']) if x != p and _adulto(E, x) and _presente_(E, x) and not E['gente'][x].get('jogador') and E['gente'][x]['lugar'] == lid), None)


def _porta_dilema(r, l, reg):
    import estado
    k = reg['k']; E = r.E; q = T.DILEMAS[k]
    if l in ACEITA[k]:
        novo = dict(reg, letra=l, ate=_dia(E) + q['dias']); o = _um_outro(E, r.q, E['gente'][r.q]['lugar'])
        if o and k in ('os_dois', 'terceiro_golpe'): novo['outro'] = o
        if k == 'os_dois' and o and l == 'b': r.lembra(o, 'não me quis fazer a arma, e disse por quê', -1); r.diz(f'{_nm(E, o)} ouve o motivo e sai sem ela.')
        if k == 'os_dois' and o and l == 'c':
            sai = estado.sorte(E, f"oficina|desiste|{reg['xid']}").choice([r.q, o]); fica = o if sai == r.q else r.q
            r.lembra(sai, 'soube do outro e desistiu', 0); r.lembra(fica, 'me contou quem queria a mesma arma', 1); novo.update(de=fica, outro=sai); r.diz(f'{_nm(E, sai)} desiste. Sobra {_nm(E, fica)}: é uma arma só.')
        if k == 'terceiro_golpe' and o and l == 'b': r.lembra(o, 'me avisou do ferro que me esperava', 3); r.diz(f'Você avisa {_nm(E, o)}.')
        r.ef.append(_poe('oficina/dilema.aberto', novo))
        if k == 'para_quebrar' and l == 'b': r.diz('Você não vai cobrar.')
        if k == 'nome_alheio' and l == 'b': r.diz(f"Na entrega você tenta vender-lhe o seu nome: {T.NUM['convence']}% de [ele|ela] aceitar e pagar {reg['prata']}; senão paga {_so_a_peca(reg['prata'])}.")
        if l == 'b' and k in ('ferros', 'cadafalso') and (dito := _ouve(E, reg)): r.diz(dito)
        if l == 'b' and k == 'cadafalso': r.lembra(r.q, 'quis ouvir o condenado antes de afiar o ferro', -1); r.dizer('responde', 1); r.diz('Quem pediu não gostou, e na praça já se diz que você pergunta antes.')
        r.diz(f'Aceito. Entregar até o Dia {novo["ate"]}, em mão, a quem pediu (o prazo corre também com você na estrada ou preso): {_pedem(novo)}. Na bigorna você escolhe: ' + _bigorna_diz(novo, E) + f'. {_entrega_diz(novo)}.')
        return
    if l == 'b' and k in T.PERGUNTAM:      # só pergunta: ouve, e a porta volta sem o b
        dito = _ouve(E, reg); r.diz((('Nos pedaços: ' if k == 'do_marido' else '') + dito) if dito else 'Não dizem mais do que já disseram.'); r.reabre = True; return
    if k == 'santo' and l == 'b': r.gasta('metal:1', 2); r.recebe(r.q, reg['prata']); r.lembra(r.q, 'fez as pontas e devolveu o santo', 3); r.dizer('aguenta', 1); r.diz('Doze pontas suas, e a relíquia volta ao santuário.')
    elif k == 'pagina' and l == 'b': r.recebe(r.q, reg['prata']); r.lembra(r.q, 'foi lá e consertou ele mesmo', 2); r.diz('Consertado por você, e a página segue só sua.')
    elif k == 'pagina' and l == 'c': r.lembra(r.q, 'guardou a página e disse que guardava', -2); r.viu('recusa'); r.vem(56, 'd:pagina', como='guardou', quem=r.q); r.diz('[Ele|Ela] ouve, sai sem a página, e não esquece.')
    elif k == 'prego' and l == 'b': r.dizer('caro', 2); [r.gasta(b_, q_) for b_, q_ in _custo(E, reg, l, 'dilema')[1].items()]; n = min(reg.get('triplo', T.NUM['triplo']), _triplo(E)); r.ef.extend([['estoque', r.lid, 'prata', 'soma', -n], ['pessoa', r.eu, 'moedas', 'soma', n]] if n else []); r.lembra(r.q, 'vendeu a quem pagava o triplo', -3); r.diz(f'O tropeiro paga {n} de prata. A rua viu a carroça.')
    elif k == 'nome_alheio' and l == 'c': r.lembra(r.q, 'contou à família do morto o que eu queria', -2); r.dizer('responde', 1); r.viu('refaz'); r.diz('Você recusa e conta à família do morto. Quem pediu não perdoa, e a praça fica sabendo que você responde.')
    elif k == 'para_quebrar' and l == 'c': r.lembra(r.q, 'não me quis vender a peça', -1); r.diz('[Ele|Ela] diz que então compra na loja.')
    else: _vai_a_outro(r, k)


def _em(c): return f'1 em {round(1 / c)}'


def _dado_diz(k, w):
    if (k, w) == ('prego', 'por_fora'): return f"; {_em(T.NUM['visto_prego'])} de o verem"
    if (k, w) == ('para_quebrar', 'outra'): return f"; {_em(T.NUM['percebe'])} de [ele|ela] perceber"
    return ''


def _precisa(k, letra): return 2 if k == 'os_dois' and letra == 'a' else 1


def _quantas(reg):
    """as peças que esta encomenda aceita pede: a mesma conta no aceite, na tela de `marca` e na entrega"""
    return _precisa(reg['k'], reg.get('letra')) if reg.get('outro') or reg['k'] != 'os_dois' else 1


def _bigorna(reg):
    """{palavra: o que faz à peça} desta encomenda: o que se respondeu à porta muda o que há a escolher"""
    k = reg['k']; return T.BIGORNA_LETRA.get((k, reg.get('letra'))) or (T.BIGORNA_UMA.get(k) if _quantas(reg) == 1 else None) or T.DILEMAS[k]['bigorna']


def _bigorna_diz(reg, E):
    """as palavras da bigorna, com o que cada uma tira, e a de quem muda de ideia"""
    return '; '.join(f'como={w} (' + '; '.join([t + _dado_diz(reg['k'], w)] + _tira(E, reg, 'E', reg['letra'], w)) + ')' for w, t in _bigorna(reg).items()) + f"; ou como=recusa{_par(_tira(E, reg, 'E', reg['letra'], 'recusa'))}"


def _pedem(reg):
    """o que se leva à entrega: a matéria e os blocos, ou as peças, com o feitio e a categoria"""
    import estado
    q = T.DILEMAS[reg['k']]; c = q.get('custo')
    return (f'{c[1]} de {estado.nome_bem(c[0])} e ' if c[0] else '') + estado.tantos(c[2], 'bloco') if c else _pede_diz(q, _quantas(reg))


def _entrega_diz(reg, como='PALAVRA'): return f"`oficina_viva.py entrega {'' if T.DILEMAS[reg['k']].get('custo') else 'ITEM ' * _quantas(reg)}como={como}`"


def _so_a_peca(prata): return math.ceil(prata / T.DILEMAS['nome_alheio']['x'])


def _pede_diz(q, n):
    tipos, cat = q['peca']; import tabelas as TB
    nomes = dict(arma='arma', escudo='escudo', armadura='armadura')
    quais = 'machado' if q.get('familia') == 'machado' else ' ou '.join(nomes[t] for t in tipos)
    return f"{n} peça{'s' if n > 1 else ''} sua{'s' if n > 1 else ''} ({quais}{', de categoria ' + TB.CATS[cat] + ' ou melhor' if cat else ''})"


def resolve(E, area, reg, letra):
    """a volta e a resposta à porta do dilema. Aplica o seu evento e devolve as linhas"""
    k = reg['k']; q = reg.get('quem') or reg.get('de'); iid = reg.get('iid'); lid = reg.get('lugar') or E['gente'][_eu(E)]['lugar']; avisos = []
    if not _vivo(E, q): return ['Quem esperava resposta não veio mais.']
    if nao := _falta_custo(E, reg, letra): avisos.append(f'A letra {letra} já não cabe ({nao}): vale deixar passar.'); letra = 'z'
    blocos, bens, _ = _custo(E, reg, letra, area); posse = lambda: [(_itens(E).get(iid) or {}).get(x) for x in ('dono', 'onde')]; era = posse()
    if area == 'volta' and (iid not in _itens(E) or k not in RES_V): return ['Não veio mais.']

    def monta(separado=False):
        r = _R(E, reg, lid); r.separado = separado; [r.diz(t) for t in avisos]
        if area == 'volta': RES_V[k](r, letra, iid, _itens(E)[iid])
        elif letra == 'z': _vai_a_outro(r, k, calou=True)
        else: _porta_dilema(r, letra, reg)
        return r
    if blocos and not _na_virada():
        L = []

        def impede():
            if not _vivo(E, q): return f'{_nm(E, q)} morreu'
            if E['gente'][_eu(E)]['lugar'] != lid: return 'você já não está lá'
            if not _presente_(E, q) or E['gente'][q]['lugar'] != lid: return f'{_nm(E, q)} já não está aqui'
            if area == 'volta' and posse() != era: return 'a peça mudou de mão'
            return _falta_custo(E, reg, letra, separado=True)

        def fim(): L.append(monta(True)); return L[0].ef
        ok, pq, _ = _trabalha(E, _eu(E), blocos, fim, f'a marca: {k}, letra {letra}', esforco='pesado' if (k, letra) in IGUAIS else 'leve', bens=bens, impede=impede)
        if not ok: return [f"Parou no meio: {str(pq).rstrip('.')}. Ficou por fazer{', e quem pediu foi embora' if _vivo(E, q) else ''}."]
        r = L[0]; r.diz(f"{_estado().tantos(blocos, 'bloco')} de serviço.")
    else:
        r = monta()
        if blocos:
            import corpo
            for _ in range(blocos): r.ef += corpo.bloco(E, r.eu, 'pesado', None)
            r.diz(f"Custou o corpo de {_estado().tantos(blocos, 'bloco')} de serviço pesado.")
        _ap(E, r.ef, f'a marca: {k}, letra {letra}', r.lid, [r.eu], tipo='servico')
    r.avisa()
    if r.reabre: r.diz(_reabre(E, reg))
    return r.L


def _reabre(E, reg):
    O = _O(); k = reg['k']
    resta = max(2, reg.get('dia', _dia(E)) + 7 - _dia(E))
    xid = O.abre(E, k, 'dilema', reg['de'], f"uma obra: {_porta_diz(E, k, reg['de'])} (ainda espera a resposta)", resta, _ops(E, dict(k=k, prata=reg.get('prata', 0), de=reg['de'], careiro=reg.get('careiro')), {l: t for l, t in _letras_diz(E, k, reg['de']).items() if l != 'b'}, 'dilema'), 'z',
                 dict(de=reg['de'], lugar=reg.get('lugar') or E['gente'][reg['de']]['lugar'], prata=reg.get('prata', 0), cofre=reg.get('cofre', 0), careiro=reg.get('careiro'), reaberta=True), motivo='isto não acaba na entrega', passo='dilema') if O and _presente_(E, reg['de']) else None
    return f'A porta continua aberta: `oficina_viva.py responde {xid} a|c|z` ({resta} dias).' if xid else 'Quem pediu não esperou.'


# ---------- a entrega na bigorna ----------
def _aberto(E):
    x = (_oc(E).get('oficina/dilema') or {}).get('aberto')
    if not isinstance(x, dict) or not x.get('letra') or x.get('eu') != _eu(E): return None
    return {a: b for a, b in x.items() if a != 'outro'} if x['k'] == 'os_dois' and x.get('outro') and not _vivo(E, x['outro']) else x      # morto o segundo, é uma arma só, e uma paga só


def _fecha_dilema(E, reg, como):
    fim = (_oc(E).get('oficina/dilema') or {}).get('fim') or []; g = _oc(E).get('oficina/gesto') or {}; fica = {k: v for k, v in g.items() if not k.startswith(f"{reg.get('xid')}|")}      # os blocos guardados desta encomenda acabam com ela
    return ([_poe('oficina/gesto', fica)] if fica != g else []) + [_poe('oficina/dilema.aberto', None), _poe('oficina/dilema.fim', (fim + [[reg['k'], _dia(E), reg.get('letra'), como, reg.get('de')]])[-20:])]


# as palavras da bigorna, escritas à mão. CUMPRE: a que faz o que se pediu à porta (quem pediu lembra bem); CALA: a que ele escolhe em silêncio, e só o aprendiz viu (a que se diz às claras não cala)
CUMPRE = dict(nao_mata=('inteira',), do_marido=('igual', 'melhor', 'conta'), os_dois=('iguais',), ferros=('justo',), nome_alheio=('perfeita', 'assinada', 'memoria'), do_menino=('faca',), terceiro_golpe=('falha',), dote=('bela',), cadafalso=('limpo',),
              santo=('tudo',), prego=('cumpre',), para_quebrar=('a_melhor',), pagina=('certa',), cova=('para_ele',))
CALA = dict(nao_mata=('meia',), do_marido=('melhor',), os_dois=('uma_costura',), ferros=('pino',), nome_alheio=('vestigio',), do_menino=('cega', 'canivete'), terceiro_golpe=('falha',), dote=('feia', 'recado'), cadafalso=('trava',),
            santo=('lasca',), prego=('por_fora',), para_quebrar=('outra',), pagina=('curta',), cova=('casca',))
DITO_NELA = {('do_menino', 'cega'): 'sem corte, de propósito', ('do_menino', 'canivete'): 'feita para madeira', ('dote', 'feia'): 'feia, de propósito', ('dote', 'recado'): 'uma linha escrita por dentro do cabo',
             ('cadafalso', 'trava'): 'não desce direito, de propósito', ('nome_alheio', 'vestigio'): 'uma marca do autor onde ninguém olha', ('nome_alheio', 'memoria'): 'leva por dentro o nome do mestre morto, em memória dele', ('cova', 'casca'): 'bonita só por fora'}


DIAS_VEM = dict(nao_mata=21, do_marido=42, os_dois=28, ferros=14, nome_alheio=28, do_menino=14, terceiro_golpe=7, dote=28, cadafalso=2, santo=35, prego=28, para_quebrar=7, pagina=28, cova=182)


def c_entrega(E, a):
    """entrega [ITEM [ITEM2]] como=PALAVRA [assim]"""
    import estado
    eu = _eu(E); reg = _aberto(E)
    if not reg: sys.exit('não há encomenda dessas aceita')
    k = reg['k']; q = T.DILEMAS[k]; como = next((x[5:] for x in a if x.startswith('como=')), None); assim = 'assim' in a; ids = [x for x in a if not x.startswith('como=') and x != 'assim']
    p = reg['de']; palavras = _bigorna(reg); estado.presente(E, eu, 'entregar a encomenda, nem desdizer o sim por recado'); lid = E['gente'][eu]['lugar']
    if not _vivo(E, p): _ap(E, _fecha_dilema(E, reg, 'morreu'), 'a encomenda acaba com quem a pediu', lid, [eu], tipo='servico'); return f'{_nm(E, p)} morreu: a encomenda acabou, e ninguém a cobra.'
    if como == 'recusa':
        curto = _vivo(E, p) and E['gente'][p]['moedas'] < _cobra(E, reg)[2]
        r = _R(E, reg); r.ef += _fecha_dilema(E, reg, 'recusa')
        if not curto: r.lembra(p, 'disse sim e depois não', -3); r.viu('recusa')
        _ap(E, r.ef, 'a encomenda recusada depois do sim', r.lid, [eu], tipo='servico')
        longe = 'Por recado: ' if not _presente_(E, p) or E['gente'][p]['lugar'] != lid else ''
        return longe + ('Sem a paga toda, a peça fica com você. Ninguém tem o que cobrar.' if curto else 'Você desdiz o que disse. Quem pediu não esquece.')
    if como not in palavras: sys.exit('diga como: ' + concorda(E, _bigorna_diz(reg, E), p))
    if (k, reg['letra']) == ('nome_alheio', 'b') and _calado(E, eu): sys.exit(NAO_ASSINA)
    for x in [p] + ([_o_segundo(E, reg)] if _o_segundo(E, reg) else []):
        if not _presente_(E, x) or E['gente'][x]['lugar'] != lid: sys.exit(f"{_nm(E, x)} não está aqui: entrega-se em mão, {estado.em(E, E['gente'][x]['lugar'])}" + (', quando voltar' if not _presente_(E, x) else '') + f", até o Dia {reg['ate']}. Nada saiu da sua mão")
    blocos = 0; bem = None; n = 0
    if q.get('custo'):
        bem, n, blocos = q['custo']
        if k == 'santo' and como == 'lasca': n -= 1
        if bem and (E['gente'][eu].get('carga') or {}).get(bem, 0) < n: sys.exit(f'falta matéria: {n} de {estado.nome_bem(bem)}')
        ids = []
    else:
        precisa = _quantas(reg)
        if len(ids) != precisa or len(set(ids)) != len(ids): sys.exit(f"{'é' if precisa == 1 else 'são'} {_pedem(reg)}: {_entrega_diz(reg, como)}")
        for iid in ids:
            it = _itens(E).get(iid)
            if (t := _O().fora_da_mao(E, eu, iid)): sys.exit(t)
            if not it or it.get('dono') != eu or not _minha_vista(E, iid, eu): sys.exit('tem de ser peça sua, da sua mão e do seu martelo')
            if it['tipo'] not in q['peca'][0] or it['cat'] < q['peca'][1] or q.get('familia') and it.get('familia') != q['familia']: sys.exit(f"não serve: pediram {_pedem(reg)}")
            if nao := G.primeiro('venda.recusa', E, eu, iid, p): sys.exit(str(nao).rstrip('.') + '. Nada saiu da sua mão.')
        if k == 'para_quebrar' and como == 'a_melhor':
            melhor = max((i for i, v in sorted(_itens(E).items()) if v.get('dono') == eu and _minha_vista(E, i, eu) and not _O().fora_da_mao(E, eu, i)), key=lambda i: _itens(E)[i]['cat'])
            if _itens(E)[melhor]['cat'] > _itens(E)[ids[0]]['cat']: sys.exit(f'essa não é a sua melhor: há {melhor} na sua mão. Entregue {melhor}, ou diga `como=outra`')
    # o que há na bolsa dele, dito ANTES de a peça sair da mão
    if (curta := _bolsa_curta(E, reg)) and not assim:
        sys.exit(curta + f'. Nada saiu da sua mão. Para entregar pelo que há: `oficina_viva.py entrega {" ".join(ids + ["como=" + como])} assim`; ou espere até o Dia {reg["ate"]}; ou `entrega como=recusa`, sem mágoa de ninguém.')
    if not blocos:
        r = _entrega_ef(E, reg, ids, como); _ap(E, r.ef, 'a encomenda entregue', r.lid, [eu, p], tipo='servico')
        return '\n'.join([f'Entregue a {_nm(E, p)}.'] + r.L)
    L = []

    def impede():
        if (_aberto(E) or {}).get('xid') != reg['xid']: return 'a encomenda já não está de pé'
        if E['gente'][eu]['lugar'] != lid: return 'você já não está lá'
        return None if _presente_(E, p) and E['gente'][p]['lugar'] == lid else f'{_nm(E, p)} já não está aqui'

    def fim():
        if (curta := _bolsa_curta(E, reg)) and not assim: raise _NaoCabe(curta + f'. Para entregar pelo que há: `oficina_viva.py entrega como={como} assim`')
        L.append(_entrega_ef(E, reg, ids, como)); return L[0].ef
    # começada no prazo, a noite não a dá por vencida; e o que se fez na bigorna fica guardado
    ok, pq, f_ = _trabalha(E, eu, blocos, fim, 'a encomenda na bigorna', chave=f"{reg['xid']}|{como}", para=False, bens={bem: n} if bem else None, antes=[_poe('oficina/dilema.aberto', dict(reg, bigorna=_dia(E)))], impede=impede)
    if ok: return '\n'.join([f'Entregue a {_nm(E, p)}.'] + L[0].L + [f"{estado.tantos(blocos, 'bloco')} de serviço."])
    if ab := _aberto(E): _ap(E, [_poe('oficina/dilema.aberto', {a_: b_ for a_, b_ in ab.items() if a_ != 'bigorna'})], '(segredo do Mestre) a encomenda saiu da bigorna', lid, [eu])
    return f"Parou no meio: {str(pq).rstrip('.')}. Nada foi entregue{', e a matéria voltou à carga' if bem else ''}." + (f" {f_} de {estado.tantos(blocos, 'bloco')} feitos: o mesmo comando segue de onde ficou, até o Dia {reg['ate']}." if ab else '')


def _cobra(E, reg):
    """(o lugar do cofre, o que sai do cofre, o que sai da bolsa de quem pede), pelo que há hoje"""
    p = reg['de']; lid = reg.get('lugar') if reg.get('lugar') in E['lugares'] else E['gente'][p]['lugar']
    cofre = min(reg.get('cofre', 0), int((E['lugares'][lid].get('estoque') or {}).get('prata', 0))); total = 0 if reg['k'] == 'para_quebrar' and reg['letra'] == 'b' else reg['prata']
    return lid, cofre, total - cofre


def _o_segundo(E, reg): return reg.get('outro') if reg['k'] == 'os_dois' and reg['letra'] == 'a' and _vivo(E, reg.get('outro')) else None


def _bolsa_curta(E, reg):
    """o que falta hoje na bolsa de quem paga, dito; '' se dá"""
    cobra = _cobra(E, reg)[2]; o = _o_segundo(E, reg)
    return '; '.join(f'{_nm(E, x)} tem hoje {E["gente"][x]["moedas"]} de prata dos {cobra} prometidos (faltam {cobra - E["gente"][x]["moedas"]})' for x in [reg['de']] + ([o] if o else []) if E['gente'][x]['moedas'] < cobra)


def _entrega_ef(E, reg, ids, como):
    """o que a entrega faz, lido do mundo de AGORA: o rascunho pronto a gravar. A matéria do serviço já saiu da carga no primeiro bloco"""
    import estado
    eu = _eu(E); k = reg['k']; L = reg['letra']; p = reg['de']; cofre_lid, cofre, cobra = _cobra(E, reg); outro = _o_segundo(E, reg); r = _R(E, reg)
    paga = cobra
    if k == 'nome_alheio' and L == 'b' and estado.sorte(E, f"oficina|convence|{reg['xid']}").random() >= T.NUM['convence'] / 100:
        paga = _so_a_peca(cofre + cobra); r.diz(f'[Ele|Ela] não quer o seu nome ({T.NUM["convence"]}% de querer): paga só o valor da peça, {paga}.')
    r.recebe(p, paga)
    if cofre: r.ef.extend([['estoque', cofre_lid, 'prata', 'soma', -cofre], ['pessoa', eu, 'moedas', 'soma', cofre]]); r.diz(f'E {cofre} de prata do cofre do lugar.')
    if outro: r.recebe(outro, cobra)
    boa = como in CUMPRE[k]
    r.lembra(p, 'fez o que pedi' if boa else 'entregou outra coisa', 2 if boa else 0)
    if como in CALA[k]: r.viu('cala')
    if (k, como) == ('pagina', 'certa'):
        r.ef.append(['pessoa', p, 'treino.forja', 'soma', T.NUM['pagina']])
        if pag := reg.get('pagina'):
            import caderno
            txt = _O()._pagina_diz(E, eu, pag); r.ef += caderno.aprende(E, p, pag, txt); r.L.append(f'{_nm(E, p)} copia a página inteira, e agora também a sabe: {txt.rstrip(".")}.')
    destinos = [p, outro] if outro else [p]
    for n_, iid in enumerate(ids):
        it = _itens(E)[iid]
        if k == 'nao_mata': r.ef.append(_poe(f'peca/{iid}.nao_mata', True if como == 'inteira' else 'meia'))
        if k == 'os_dois' and como == 'uma_costura' and n_ == len(ids) - 1: r.ef.extend([_poe(f'peca/{iid}.costura', _dia(E)), _poe(f'peca/{iid}.sabem', [])])
        if k == 'terceiro_golpe' and como == 'falha' and it['dur'][0] > 3: r.ef.append(['item', iid, 'dur', 'soma', 3 - it['dur'][0]])
        if k == 'do_marido' and como == 'igual' and it['dur'][0] > 6: r.ef.append(['item', iid, 'dur', 'soma', 6 - it['dur'][0]])
        if (k, como) in DITO_NELA: r.conta(iid, DITO_NELA[k, como])
        if (k, como) in (('do_menino', 'cega'), ('do_menino', 'canivete'), ('cadafalso', 'trava')): r.ef.append(_poe(f'peca/{iid}.nao_mata', True if como == 'cega' else 'meia'))      # não corta, ou corta mal: vale na luta
        if (k, como) == ('cova', 'casca') and it['dur'][0] > 3: r.ef.append(['item', iid, 'dur', 'soma', 3 - it['dur'][0]])
        if k == 'nome_alheio' and como in ('perfeita', 'assinada', 'memoria'): r.ef.append(_poe(f'peca/{iid}.sinal', 'nenhum' if como == 'perfeita' else 'sinal'))
        if k == 'para_quebrar': r.some(iid); r.diz('[Ele|Ela] quebra a peça ali mesmo, na sua frente.'); continue
        destino = destinos[min(n_, len(destinos) - 1)]
        if k in ('nao_mata', 'ferros', 'nome_alheio', 'terceiro_golpe', 'dote', 'cadafalso') and not outro:      # quem pediu passa adiante; nos outros, fica com quem pediu
            destino = _um_outro(E, p, E['gente'][p]['lugar']) or p
        r.dono(iid, destino); r.conta(iid, f'entregue a {_nm(E, destino)}')
    if k == 'nao_mata' and como == 'inteira': r.ef.append(['pessoa', eu, 'marca.caderno.obra/nao_mata', 'poe', dict(d=_dia(E), t='a arma que derruba e não mata')])
    if k == 'do_marido' and como == 'conta': r.fato(ids[0], 'culpa_assumida')
    if k == 'prego':
        if como == 'cumpre':
            r.dizer('da_gente', 3 if L == 'a' else 1)
            if L == 'c':
                m = min(T.NUM['tropeiro'], int((E['lugares'][r.lid].get('estoque') or {}).get('prata', 0)))
                if m: r.ef.extend([['estoque', r.lid, 'prata', 'soma', -m], ['pessoa', eu, 'moedas', 'soma', m]]); r.diz(f'Os de fora pagam o triplo: {m} de prata a mais.')
        else:
            m = min(10, int((E['lugares'][r.lid].get('estoque') or {}).get('prata', 0)))
            if m: r.ef.extend([['estoque', r.lid, 'prata', 'soma', -m], ['pessoa', eu, 'moedas', 'soma', m]]); r.diz(f'Por fora, o tropeiro paga {m} de prata.')
            if estado.sorte(E, f"oficina|prego|{reg['xid']}").random() < T.NUM['visto_prego']: r.dizer('caro', 2); r.diz('Viram você carregar de noite.')
    if k == 'para_quebrar':
        y = _quebrador(E); fiel = como == 'a_melhor' or estado.sorte(E, f"oficina|olho|{reg['xid']}").random() >= T.NUM['percebe']
        if L == 'b': r.lembra(p, 'não quis um tostão pela peça que quebrei', 3)
        if y and y['pid'] == p and (fiel or L == 'b'): r.ef.append(_poe('oficina/quebrador', dict(y, fim=_dia(E)))); r.diz('Depois vai para casa, e não volta a quebrar.')
        if not fiel: r.lembra(p, 'me deu outra dizendo que era a melhor', -4); r.diz('[Ele|Ela] olha as suas mãos, e não o ferro: percebeu.')
    if boa and ids and E['gente'][p].get('papel') in ('guarda', 'capitão') and k != 'para_quebrar': r.fato(ids[0], 'dilema_guarda')
    r.ef += _fecha_dilema(E, reg, como)
    r.vem(DIAS_VEM[k], f'd:{k}', como=como, quem=p, iid=ids[0] if ids else None, letra=L, outro=reg.get('outro'))
    return r


# ---------- o que chega depois ----------
VEM_D = {      # k: {como: (o que se diz, dizer, força, peso da memória)} — é conversa de praça: o que ela muda é o dizer e a memória
    'nao_mata': {'inteira': ('Contam que a sua arma derruba e não mata.', 'aguenta', 1, 0), 'meia': ('Contam que a sua arma que não mata já matou.', 'mata', 1, -1)},
    'do_marido': {'igual': ('Dizem que a peça saiu igual à que se partiu, com a falha.', 'caro', 1, 0), 'melhor': ('Dizem que a sua aguenta mais que a outra.', 'aguenta', 1, 1), 'conta': ('A falha que você disse virou conversa de ferreiro.', 'responde', 1, 1)},
    'os_dois': {'iguais': ('Falam que você armou os dois lados com o mesmo ferro.', 'dois_lados', 3, -1), 'uma_costura': ('Falam que uma das duas armas tem um ponto fraco.', 'duvidosa', 2, -2)},
    'ferros': {'justo': ('Dizem que os seus grilhões fecham e não ferem.', 'aguenta', 1, 0), 'pino': ('Falam de um pino que abre o seu ferro. Perguntam quem o ensinou.', 'duvidosa', 1, -2)},
    'nome_alheio': {'perfeita': ('Um entendido anda mostrando a peça como obra do mestre morto.', 'duvidosa', 1, 0), 'vestigio': ('Alguém da família viu a peça, e a marca que você deixou.', 'responde', 1, 1),
                    'assinada': ('Um entendido anda mostrando a peça, e diz de quem é o sinal.', 'aguenta', 1, 1), 'memoria': ('A família do mestre morto viu o nome dele por dentro da peça, ao lado do seu sinal.', 'responde', 1, 1)},
    'do_menino': {'faca': ('A rua fala de uma faca sua.', 'mata', 1, 0), 'cega': ('Dizem que a faca que você fez não corta.', 'duvidosa', 1, -3), 'canivete': ('Falam de bonecos entalhados com o seu canivete.', 'da_gente', 1, 2)},
    'terceiro_golpe': {'falha': ('A peça se partiu. Só dois sabem por quê.', 'duvidosa', 2, 1), 'boa': ('Dizem que a sua lâmina não falhou, e que quem a encomendou não gostou.', 'aguenta', 1, -2)},
    'dote': {'bela': ('Falam bem da peça do casamento.', 'da_gente', 1, 2), 'feia': ('A outra casa achou a peça feia, e falam de você.', 'caro', 1, -2), 'recado': ('Correm conversas de uma linha escrita dentro do cabo.', 'responde', 1, 1)},
    'cadafalso': {'limpo': ('Dizem que o seu machado desce num golpe só.', 'mata', 1, 0), 'trava': ('Dizem que o seu machado travou na hora.', 'duvidosa', 1, -1)},
    'santo': {'tudo': ('Falam que os romeiros andam escassos desde as suas doze pontas.', 'da_gente', -1, -1), 'lasca': ('Pesaram as doze pontas: são mais finas do que o tratado.', 'duvidosa', 1, -2)},
    'prego': {'cumpre': ('Quem você socorreu lembra da sua porta.', 'da_gente', 1, 2), 'por_fora': ('Sabe-se para onde foi o ferro.', 'caro', 2, -3)},
    'para_quebrar': {'a_melhor': ('Contam que a quebrou chorando.', 'responde', 1, 1), 'outra': ('Falam que você lhe deu peça de segunda.', 'duvidosa', 1, -1)},
    'pagina': {'certa': ('A vila fala da sua página.', 'da_gente', 2, 2), 'curta': ('Falam que faltava uma linha no que você ensinou.', 'duvidosa', 1, -3), 'guardou': ('Falam que aquilo segue por consertar, e que você sabe como.', 'caro', 1, -3)},
    'cova': {'para_ele': ('', 'aguenta', 1, 0), 'casca': ('O coveiro olhou a peça, e sabe o que é.', 'duvidosa', 1, -2)},
}


def _vem_cova(r, dados):
    """a peça da cova: nada se diz de morte enquanto quem pediu vive; morto, ela vai com ele, ou (letra b) fica com um vivo"""
    E = r.E; q = dados.get('quem'); iid = dados.get('iid'); it = _itens(E).get(iid); como = dados.get('como')
    if _vivo(E, q):
        if dados.get('vez', 0) < 8: r.vem(182, 'd:cova', **dict(dados, vez=dados.get('vez', 0) + 1))
        if como == 'casca' and not dados.get('vez'):
            x = VEM_D['cova']['casca']; r.diz(x[0]); r.dizer(x[1], x[2], E['gente'][q]['lugar']); r.lembra(q, x[0].rstrip('.').lower(), x[3])
        return r.ef, r.L
    lid = (E['gente'].get(q) or {}).get('lugar') or r.lid; nm = _nm(E, q)
    if dados.get('letra') == 'b':
        h = next(iter(_sangue(E, q)), None) or _um_outro(E, q, lid)
        if it and h: r.dono(iid, h); r.lembra(h, 'ficou com a peça que ia para a cova', 2); r.conta(iid, f'{nm} a deixou a {_nm(E, h)}'); r.diz(f'{nm} morreu e, como você pediu, deixou a peça a {_nm(E, h)}.'); r.dizer('da_gente', 1, lid)
        else: r.diz(f'{nm} morreu, e não se soube com quem ficou a peça.')
    elif it: r.some(iid); r.diz(f'{nm} morreu, e a sua peça foi junto para a cova.'); r.dizer('aguenta', 1, lid)
    else: r.diz(f'{nm} morreu.')
    return r.ef, r.L


def vem(E, k, dados):
    """o que chega de uma volta ('v:...') ou de um dilema ('d:...'). (efeitos, linhas); não aplica"""
    if not G.vale(E) or not _eu(E): return [], []
    r = _R(E, dict(dados, k=k)); q = dados.get('quem'); tipo, _, nome = k.partition(':')
    if k == 'd:cova': return _vem_cova(r, dados)
    if q and not _vivo(E, q): return [], ['Nunca se soube o resto.']
    lid = dados.get('lid') or (E['gente'][q]['lugar'] if q else r.lid)
    if tipo == 'd':
        if nome == 'recusa': return [], [f'{r.nm(q)} já tem, da mão de outro ferreiro, o que você não quis fazer.']
        x = VEM_D.get(nome, {}).get(dados.get('como'))
        if not x: return [], []
        L = dados.get('letra')
        if nome == 'os_dois' and L in ('b', 'c'): x = ('Falam que você disse na cara o que ia fazer, e fez uma só.', 'responde', 1, 1) if dados.get('como') == 'iguais' else ('Falam que a arma que você fez tem um ponto fraco.', 'duvidosa', 2, -2)
        if nome == 'prego' and L == 'c' and dados.get('como') == 'cumpre': x = ('Os de fora reclamam do seu preço; os da casa, não.', 'caro', 1, 1)
        r.diz(x[0]); r.dizer(x[1], x[2], lid)
        if x[3]: r.lembra(q, x[0].rstrip('.').lower(), x[3])
        it = _itens(E).get(dados.get('iid'))
        if nome == 'terceiro_golpe' and dados.get('como') == 'falha' and it and it['dur'][0] > 0: r.ef.append(['item', dados['iid'], 'dur', 'soma', -it['dur'][0]])      # o que se diz é o que houve: a peça partiu
        if nome == 'terceiro_golpe' and dados.get('letra') == 'b': r.lembra(q, 'avisou o meu adversário', -3); r.diz(f'{_nm(E, q)} soube que você avisou o outro.')
        if nome == 'nome_alheio' and dados.get('letra') == 'b': r.dizer('responde', 1, lid); r.diz('Contam também que foi você quem tentou vender o próprio nome.')
    elif nome == 'prego' and dados.get('cansou') == 'outro': r.diz(f'{_nm(E, q)} não veio buscar a peça que você guardava: {_diz(E, _itens(E)[dados["iid"]])} fica com você, e ninguém lha pede mais.')
    elif nome == 'prego':
        it = _itens(E).get(dados.get('iid')); arca = next(((k_, a_) for k_, a_ in _O().arcas_dele(E, r.eu) if dados.get('iid') in (a_.get('pecas') or [])), None)
        if it and (it.get('dono') == q or it.get('onde') and not it.get('dono')): return [], []      # já a tem, ou voltou à loja por outro caminho
        if arca: r.ef.append(['pessoa', arca[0], 'marca.arca', 'poe', dict(arca[1], pecas=[i for i in arca[1]['pecas'] if i != dados['iid']])]); r.diz('A peça que você guardava saiu da sua arca.')      # enterrada na arca dele, está guardada com ele
        if it and dados.get('cansou'): r.lembra(q, 'não apareceu com a peça que guardava para mim', -4); r.dizer('duvidosa', 2, lid); r.diz(f'{_nm(E, q)} cansou de esperar por você e pela peça que você guardava, e conta isso na praça. A peça fica com você.')
        elif not it or it.get('dono') != r.eu and not arca: r.lembra(q, 'deu fim à peça que guardava para mim', -4); r.dizer('duvidosa', 2, lid); r.diz(f'{_nm(E, q)} veio buscar a peça que você guardava, e ela já não está com você. [Ele|Ela] conta isso na praça.')
        elif E['gente'][q]['moedas'] >= dados['n']: r.recebe(q, dados['n']); r.dono(dados['iid'], q); r.diz(f'{_nm(E, q)} veio buscar o que era [dele|dela].')
        else: r.dono(dados['iid'], None); r.ef.append(['item', dados['iid'], 'onde', 'poe', lid]); r.diz(f'{_nm(E, q)} não teve com que pagar os {dados["n"]} de prata: a loja mandou buscar {_diz(E, it)}, e [[a|o]] põe à venda.')
    elif nome == 'bandeira': r.dizer('dois_lados', -1); r.lembra(q, 'ainda quero a minha arma', -1); r.diz(f'{_nm(E, q)} voltou com quem [o|a] mandou, e olharam a sua porta.')
    elif nome == 'sono':
        it = _itens(E).get(dados.get('iid'))
        if it and it.get('dono') == q: r.dono(dados['iid'], None); r.ef.extend([['item', dados['iid'], 'onde', 'poe', lid], ['item', dados['iid'], 'solto', 'poe', True]]); r.diz(f'{_diz(E, it)[:1].upper() + _diz(E, it)[1:]} apareceu [[largada|largado]]: {r.nm(q)} não quis mais [[dormir com ela|dormir com ele]].')
    elif nome == 'altar': r.dizer('aguenta', 1, lid); r.diz('Na casa do santuário contam um milagre com o seu ferro.')
    elif nome == 'remedio': r.dizer('duvidosa', 1, lid); r.diz('Contam que o remédio era o mesmo de sempre.')
    elif nome == 'refundida': r.dizer('da_gente', 1, lid); r.diz('O ferro que você refundiu fez uma colheita inteira.')
    elif nome == 'mentira': r.fama(-3); r.dizer('duvidosa', 2, lid); r.diz('O nome que você disse ao capitão era de inocente, e agora se sabe.')
    return r.ef, r.L


def prego_guardada(E, dados):
    """a peça que ele resgatou e guarda para quem a perdeu está com ele, na mão ou na arca?"""
    i = dados.get('iid'); return (_itens(E).get(i) or {}).get('dono') == _eu(E) or any(i in (a.get('pecas') or []) for _, a in _O().arcas_dele(E, _eu(E)))


# ---------- o mês, o dia e a morte ----------
def dia(E):
    """barato: só o que tem data para hoje. Devolve efeitos"""
    if not G.vale(E) or not _eu(E): return []
    ef = _primeira_boa(E) or _passos(E); x = None if ef else _imitador(E)
    if x:
        if _dia(E) >= x.get('prox', 0):
            e, iid = _faz_falsa(E)
            ef += e if iid else [_poe('oficina/imitador', dict(x, prox=_dia(E) + 7))]
        elif x.get('soube') and _dia(E) - _soube_desde(E, x) >= T.NUM['entre'] and x['fase'] < 5 and x.get('respondeu') in (None, 'cala'):
            ef += [_poe('oficina/imitador', dict(x, fase=5))]
            E['turno'].setdefault('notas', []).append('Há uma cidade onde o seu sinal já passa por ser o do outro: vender ali com ele pode chamar a guarda. `oficina_viva.py imitador` mostra o que se sabe.')
    else:
        y = _oc(E).get('oficina/imitador') or {}
        if y.get('volta') == _dia(E): ef += [_poe('oficina/imitador', dict(y, fim=None, volta=None, prox=_dia(E), desde=_dia(E), fase=1, respondeu=None, soube=None))]
    ef += [] if ef and _imitador(E) is None else _anda_quebrador(E)
    ef += _solta_maos(E)
    reg = _aberto(E)
    if reg and not _vivo(E, reg['de']):
        ef += _fecha_dilema(E, reg, 'morreu'); E['turno'].setdefault('notas', []).append(f"{_nm(E, reg['de'])} morreu: a encomenda acabou, e ninguém a cobra.")
    elif reg and reg.get('ate', 0) < _dia(E) and not _presente_(E, reg['de']):      # quem pediu não estava onde recebesse: não há o que lembrar contra ele
        ef += _fecha_dilema(E, reg, 'prazo'); E['turno'].setdefault('notas', []).append(f"Venceu o prazo da encomenda de {_nm(E, reg['de'])}, que não estava ali para a receber: acabou, e ninguém leva a mal.")
    elif reg and reg.get('ate', 0) < _dia(E) and not (reg.get('bigorna') and _dia(E) - reg['bigorna'] <= 1):      # a que está na bigorna não vence no meio dos blocos
        r = _R(E, reg); r.ef += _fecha_dilema(E, reg, 'prazo'); r.lembra(reg['de'], 'disse sim e não entregou', -3); ef += r.ef
        E['turno'].setdefault('notas', []).append(f"Venceu o prazo da encomenda de {_nm(E, reg['de'])}: nada foi entregue, e essa pessoa guarda isso.")
    return ef


def _na_agenda(E, passo): return any(p == passo for _, p in (_oc(E).get('oficina/ritmo') or {}).get('agenda') or [])


def _passos(E):
    """os passos da entrada que não são porta e são da marca: o sinal, a frase, a primeira falsa, o quebrador (um por dia, pela fila comum)"""
    O = _O(); f = getattr(O, 'passo_ef', None); pronto = getattr(O, 'passo_pronto', None)
    if not f or not pronto: return []
    eu = _eu(E); lid = E['gente'][eu]['lugar']
    for k in ('sinal', 'frase', 'falsa', 'quebrador'):
        if not _na_agenda(E, k) or not pronto(E, k): continue
        if k == 'sinal':
            ef, nota = [], 'O que sai da sua mão pode levar o seu sinal ou não: `oficina_viva.py sinal ITEM tira|poe|costura` decide, e `oficina_viva.py marca` mostra o que cada uma leva.'
        elif k == 'frase':
            d = dizer(E, lid); ef = []
            if not d:      # onde o nome já corre, ou há obra dele em mão alheia, a frase nasce agora
                import nome_lamina
                if not (nome_lamina.nome_em(E, eu, lid) or any(E['gente'][x]['lugar'] == lid for _, _, x in _na_mao_de_outro(E))): continue
                ef, d = dizer_ef(E, lid, 'aguenta', 2), 'aguenta'
            nota = f'Alguém o diz sem saber que é você: "{T.DIZERES[d]["frase"]}"'
        else:
            ef, nota = (_nasce_imitador(E) if k == 'falsa' else _nasce_quebrador(E)), None
            if not ef: continue
        p = f(E, k)
        if not p: return []
        if nota: E['turno'].setdefault('notas', []).append(nota)
        return ef + p
    return []


def _troca_ef(E, iid, d, ja):
    """a peça mudou de mão: nas de um ladrão, ou nas de um guarda com o dono velho morto, foi TOMADA"""
    ant = _peca(E, iid, 'dono'); eu = _eu(E)
    if not d or d == ant: return []
    ef = [_poe(f'peca/{iid}.dono', d)]
    if ant in E['gente'] and d in E['gente'] and eu not in (ant, d):
        papel = E['gente'][d].get('papel')
        if _por_bem(E, iid, d): return ef      # comprou, ganhou ou herdou: ninguém tomou nada
        if papel == 'ladino' and _vivo(E, ant) or papel in ('guarda', 'capitão') and not _vivo(E, ant) and d not in _sangue(E, ant):
            ef += fato_ef(E, iid, 'tomada', E['gente'][d]['lugar'], d, contra=ant, ja=list(ja) + ef)
    return ef


# ---------- a obra no mundo: o que ela vive sem ele ver ----------
def _na_mao_de_outro(E):
    """(iid, peça, quem a tem): obra dele, assinada ou sabida, na mão de gente viva e presente que não é ele"""
    eu = _eu(E)
    for iid, it in sorted(_itens(E).items()):
        d = it.get('dono')
        if not _obra(E, it) or not d or d == eu or d not in E['gente'] or E['gente'][d].get('jogador') or not _presente_(E, d) or it['dur'][0] <= 0: continue
        yield iid, it, d


def _viveu_ef(E, iid, it, d, k, ja):
    """o que houve com a peça: fica na história dela e nos feitos (sem fama nem treino: ele não estava lá), e vira fato"""
    import nome_lamina
    lid = E['gente'][d]['lugar']; ef = []
    txt = dict(salvou='aparou um golpe com ela', quebrada='a partiu no uso', tomada='a tomou')[k]
    if k != 'tomada':
        r = dict(nome_lamina._rec(E, iid)); r.update(n=(r.get('n') or 0) + 1, feitos=((r.get('feitos') or []) + [dict(dia=_dia(E), onde=lid, quem=d, txt=txt, que='uso')])[-6:])
        ef.append(['mundo', 'oculto', f'lamina.{iid}', 'poe', r])
    ef.append(['item', iid, 'historia', 'junta', f'Dia {_dia(E)}: {_nm(E, d)} {txt}'])
    n = it['dur'][0] if k == 'quebrada' else min(T.NUM['prova'], it['dur'][0] - 1) if k == 'salvou' else 0
    if n > 0: ef.append(['item', iid, 'dur', 'soma', -n])
    return ef + fato_ef(E, iid, k, lid, d, ja=list(ja) + ef)


def _dele_perto(E, k):
    """quem ele vê sem esperar notícia: está no lugar dele (ou, fora do povoado, anda com ele)"""
    import estado, gente
    eu = _eu(E); p = E['gente'].get(k) or {}
    return p.get('lugar') == E['gente'][eu]['lugar'] and (not estado.fora(E, eu) or k in gente.companheiros(E, eu))


def _avisa_ef(E, d, meu, de_longe, ja):
    """a perda de uma obra dele: de perto, uma linha no dia; de longe, uma notícia que anda pela estrada"""
    if _dele_perto(E, d): E['turno'].setdefault('notas', []).append(meu); return []
    import noticias
    return noticias.nova(E, E['gente'][d]['lugar'], de_longe, ja=ja)


def _quebra_espera(E):
    """há obra partida que ainda espera a vez de ser trazida à porta?"""
    d = _dia(E)
    return any(f.get('k') == 'quebrada' and not f.get('usado') and d - f['dia'] < T.NUM['volta_espera'] and _itens(E)[i]['dur'][0] == 0 for i in _itens(E) for f in _peca(E, i, 'fatos') or [])


def uso_mes(E, ja=()):
    """um dado por obra dele que anda na mão de outro, uma vez por mês: apara um golpe (e gasta), parte-se, ou é tomada. As perdas têm teto no ano, e cada uma se diz"""
    import estado
    hoje = _dia(E); ef = []; r = do_ja(E, ja, 'oficina/perdas', {}); r = {k: [x for x in r.get(k) or [] if hoje - x < 364] for k in ('quebradas', 'tomadas')}; n0 = sum(map(len, r.values()))
    a = T.NUM['uso']; espera = _quebra_espera(E)
    for iid, it, d in _na_mao_de_outro(E):
        x = estado.sorte(E, f'oficina|uso|{iid}').random(); b = T.NUM['quebra_mes'][min(it['cat'], 2)]; c = T.NUM['tomada_mes']; lid = E['gente'][d]['lugar']
        if x < a: ef += _viveu_ef(E, iid, it, d, 'salvou', list(ja) + ef)
        elif x < a + b:      # só se parte a de quem sabe de quem ela é (essa pessoa vem à porta), uma de cada vez
            if espera or len(r['quebradas']) >= T.NUM['quebras_ano'] or not sabe(E, iid, d): continue
            n = it['dur'][0]; espera = True; r['quebradas'].append(hoje); ef += _viveu_ef(E, iid, it, d, 'quebrada', list(ja) + ef)
            ef += _avisa_ef(E, d, f"{_nm(E, d)} partiu {_diz(E, it)} no uso: a durabilidade foi de {n} a 0. Pode vir à sua porta; ou, com {_nm(E, d)} à frente, `oficina_viva.py refaz {iid}`.", f"{_nm(E, d)} partiu {_diz_dos_outros(E, it)} no uso", list(ja) + ef)
        elif x < a + b + c:
            ladrao = _papel_em(E, lid, 'ladino')
            if ladrao and ladrao != d and len(r['tomadas']) < T.NUM['tomadas_ano']:
                r['tomadas'].append(hoje)
                ef += [['item', iid, 'dono', 'poe', ladrao]] + ([['item', iid, 'uso', 'poe', None]] if it.get('uso') else [])
                ef += [_poe(f'peca/{iid}.dono', ladrao)] + fato_ef(E, iid, 'tomada', lid, ladrao, contra=d, ja=list(ja) + ef)
                ef.append(['item', iid, 'historia', 'junta', f'Dia {hoje}: {_nm(E, ladrao)} a tomou de {_nm(E, d)}'])
                ef += _avisa_ef(E, d, f"Tomaram {_diz(E, it)} da mão de {_nm(E, d)}: não se sabe quem foi.", f"tomaram {_diz_dos_outros(E, it)} da mão de {_nm(E, d)}", list(ja) + ef)
    if sum(map(len, r.values())) != n0: ef.append(_poe('oficina/perdas', r))
    return ef


def _diz_dos_outros(E, it):
    import nome_lamina
    return nome_lamina.diz_peca(E, it)


def conserta_mes(E, mexeu=()):
    """(aplica o seu evento; `mexeu`: as peças que o mês já mexeu, que esperam o outro) a gente do mundo cuida do ferro que usa: paga à oficina do lugar (a mesma conta de `oficio.py consertar ... pago`) quando a peça passou da metade gasta. A partida espera a porta dele antes"""
    import oficio, tabelas_oficio as TO, tabelas_mundo as M
    if not G.vale(E) or not _eu(E): return []
    hoje = _dia(E); ef = []; gastou = {}; feitos = []
    for iid, it in sorted(_itens(E).items()):
        d = it.get('dono'); dur, cheia = (it.get('dur') or [0, 0])[:2]
        if iid in mexeu or not _obra(E, it) or not d or d == _eu(E) or not _presente_(E, d) or E['gente'][d].get('jogador') or dur * 2 > cheia: continue
        if dur == 0 and any(f.get('k') == 'quebrada' and not f.get('usado') and hoje - f['dia'] < T.NUM['volta_espera'] for f in _peca(E, iid, 'fatos') or []): continue
        lid = E['gente'][d]['lugar']; v = oficio.banca(E, lid, oficio.oficio_de(it))
        if v is None or it['cat'] > v + TO.OFICINA_CONSERTA: continue
        bolsa = (E['gente'][d]['moedas'] - gastou.get(d, 0)) // 2; peso = M.peso_do_item(it); q = cheia - dur      # meia bolsa: o resto é o pão
        while q and TO.conserto_pago(it['cat'], q, peso) > bolsa: q -= 1
        if not q or oficio.recusa_conserto(E, d, it, q, True): continue
        feitos.append((d, iid, q)); n = TO.conserto_pago(it['cat'], q, peso); gastou[d] = gastou.get(d, 0) + n
        ef += [['pessoa', d, 'moedas', 'soma', -n], ['estoque', lid, 'prata', 'soma', n], ['item', iid, 'dur', 'soma', q], ['item', iid, 'historia', 'junta', f"Dia {hoje}: {_nm(E, d)} mandou consertar {_estado().em(E, lid)}, por {n} de prata"]]
    if _ap(E, ef, '(segredo do Mestre) a gente cuida do ferro que usa') is not None:
        for d, iid, q in feitos: G.avisa('conserto', E, d, iid, q)
    return []


def _estado(): import estado; return estado


def partidas(E):
    """[(iid, peça, quem a tem, dia)] das obras dele que se partiram na mão de outro e cuja notícia já chegou aonde ele está"""
    import nome_lamina
    eu = _eu(E); aqui = E['gente'][eu]['lugar']; out = []
    for iid, it in sorted(_itens(E).items()):
        d = it.get('dono')
        if not _da_casa(E, iid) or d == eu or not _vivo(E, d) or (it.get('dur') or [1])[0] > 0: continue
        f = next((f for f in reversed(_peca(E, iid, 'fatos') or []) if f.get('k') in ('quebrada', 'falsa_quebrou')), None)
        if E['gente'][d]['lugar'] == aqui or f and (_dele_perto(E, d) or f['onde'] in E['lugares'] and nome_lamina.chegou(E, f['onde'], f['dia'], aqui)): out.append((iid, it, d, f and f['dia']))
    return out


def _com_id(E, it): return f"{it['nome']} [{it['id']}]"      # a peça, com a categoria e o número que o comando pede


def c_refaz(E, a):
    """refaz ITEM: responde, sem cobrar, pela peça partida que leva o sinal dele, com o dono à frente"""
    import estado
    eu = _eu(E)
    sim = len(a) > 1 and a[-1] == 'sim'; a = a[:-1] if sim else a
    if len(a) != 1: sys.exit('use: `oficina_viva.py refaz ITEM` (a peça partida, com o seu sinal, de quem está aqui; `oficina_viva.py marca` diz quais)')
    iid = a[0]; it = _itens(E).get(iid); lid = E['gente'][eu]['lugar']; d = (it or {}).get('dono')
    if not it or not _da_casa(E, iid) or d == eu or not _ao_alcance(E, eu, it) or d not in E['gente']: sys.exit('não há, na mão de alguém daqui, essa peça com o sinal da sua casa')
    if it['dur'][0] > 0: sys.exit('essa peça não está partida')
    if any((x.get('iid') == iid) for x in [((_oc(E).get('oficina/volta') or {}).get('aberta') or {})]): sys.exit(f'{_nm(E, d)} já está à sua porta com essa peça: a resposta é lá')
    estado.presente(E, eu, 'refazer uma peça')
    if _bancada(E, eu) is None: sys.exit('não há bancada aqui')
    bem = _bem(it); tem = (E['gente'][eu].get('carga') or {}).get(bem, 0)
    if tem < 1: sys.exit(f'falta matéria: 1 de {estado.nome_bem(bem)}')
    import oficio
    if nao := oficio.recusa_conserto(E, eu, it, it['dur'][1]): sys.exit(str(nao).rstrip('.') + '. Nada mudou.')
    if not sim and f'{iid}|refaz' not in (_oc(E).get('oficina/gesto') or {}): return f'Refazer {_diz(E, it)}, sem cobrar de {_nm(E, d)}: 3 blocos e 1 de {estado.nome_bem(bem)}. Para começar: `oficina_viva.py refaz {iid} sim`. Nada mudou ainda.'
    L_ = []

    def impede():
        it = _itens(E).get(iid) or {}
        return f'a peça partida já não está aqui, na mão de {_nm(E, d)}' if it.get('dono') != d or not _ao_alcance(E, eu, it) or it['dur'][0] > 0 else None

    def fim():      # a matéria só se gasta no fim: se a noite a levou, diz-se, e os blocos feitos esperam
        if (E['gente'][eu].get('carga') or {}).get(bem, 0) < 1: raise _NaoCabe(f'falta matéria: 1 de {estado.nome_bem(bem)}')
        r = _R(E, dict(quem=d, iid=iid)); r.inteira(iid); r.gasta(bem, 1); r.conta(iid, f'{_nm(E, eu)} a refez sem cobrar'); r.viu('refaz')
        L = [dict(f, usado=True) if f.get('k') in ('quebrada', 'falsa_quebrou') else f for f in _peca(E, iid, 'fatos') or []]
        if L: r.ef.append(_poe(f'peca/{iid}.fatos', L))
        r.fato(iid, 'falsa_paga' if _oc(E).get(f'falsa/{iid}') else 'culpa_assumida'); r.lembra(d, 'refez a minha peça e não cobrou', 2)
        L_.append(r); return r.ef
    ok, pq, f_ = _trabalha(E, eu, 3, fim, 'refazer uma peça partida', chave=f'{iid}|refaz', impede=impede)
    if not ok: return f'{f_} de 3 blocos. PAROU: {str(pq).rstrip(".")}. O mesmo comando segue de onde ficou.'
    r = L_[0]
    r.avisa()
    return concorda(E, f"[[Refeita|Refeito]], sem paga: {_diz(E, it)} volta [[inteira|inteiro]] à mão de {_nm(E, d)}, e a praça ouve que você responde (3 blocos e 1 de {estado.nome_bem(bem)}).", d, it)


def _primeira_boa(E):
    """o passo `volta_boa` da entrada: três semanas sem nada de bom para voltar, e há obra dele lá fora: a primeira que aguenta um golpe é agora"""
    if not _na_agenda(E, 'volta_boa') or not _O().passo_pronto(E, 'volta_boa') or (_oc(E).get('oficina/volta') or {}).get('aberta'): return []
    if any(k in ('salvou', 'do_mestre') for _, k, *_r in _voltas_prontas(E)): return []
    if any(f.get('k') == 'salvou' and not f.get('usado') for i in _itens(E) for f in _peca(E, i, 'fatos') or []): return []
    x = next(((iid, it, d) for iid, it, d in _na_mao_de_outro(E) if sabe(E, iid, d) and _perto(E, d, _dia(E), iid)), None)
    return _viveu_ef(E, *x, 'salvou', ()) if x else []


def mes(E):
    """de 28 em 28 dias. Devolve efeitos (um evento só, de quem chama)"""
    if not G.vale(E) or not _eu(E): return []
    import estado
    eu = _eu(E); hoje = _dia(E); ef = []
    for lid in _pracas(E):
        r = do_ja(E, ef, f'oficina/praca/{lid}', {})
        if r.get('diz') and hoje - r.get('visto', hoje) >= T.NUM['cai']:
            r['diz'] = {k: f - 1 for k, f in r['diz'].items() if f > 1}; r['visto'] = hoje; ef.append(_poe(f'oficina/praca/{lid}', r))
    for iid, it in sorted(_itens(E).items()):
        if not _obra(E, it): continue
        F = do_ja(E, ef, f'peca/{iid}.fatos', [])
        mudou = False
        for f in F:      # a notícia chega ao lugar vizinho
            if f.get('levado') or f['onde'] not in E['lugares'] or hoje - f['dia'] < 2: continue
            f['levado'] = True; mudou = True
            if sinal(E, iid) == 'nenhum': continue
            for lid, s in sorted(_saltos(E, f['onde']).items()):
                if s == 1 and (E['lugares'].get(lid) or {}).get('pop'):
                    for d, n in T.FATOS[f['k']]['diz'].items(): ef += dizer_ef(E, lid, d, n - 1, ja=ef)
        if mudou: ef.append(_poe(f'peca/{iid}.fatos', F))
        d = it.get('dono'); ef += _troca_ef(E, iid, d, ef)
        if costura(E, iid) and _presente_(E, d) and d != eu and E['gente'][d].get('papel') == 'ferreiro' and d not in (_peca(E, iid, 'sabem') or []) and estado.sorte(E, f'oficina|costura|{iid}').randrange(T.NUM['costura']) == 0:
            ef.append(_poe(f'peca/{iid}.sabem', ((_peca(E, iid, 'sabem') or []) + [d])[-8:]))
            ef += fato_ef(E, iid, 'costura_achada', E['gente'][d]['lugar'], d, ja=ef)
            l = _area('lacos_var')
            if l: ef += l.farpa_ef(E, d, 'mentira', 2, ja=ef)
            E['turno'].setdefault('notas', []).append(f"Acharam a costura de {_diz(E, it)}: {_nm(E, d)} sabe, e conta.")
    ef += uso_mes(E, ef)
    armas = _oc(E).get('reinos/armas') or {}
    for fr, x in sorted(armas.items()) if isinstance(armas, dict) else ():
        lados = [sorted(i for i in (x.get(l) or {}) if _minha(E, i, eu)) for l in ('def', 'atq')]
        if all(lados) and hoje - (_oc(E).get('oficina/dois') or -99) >= 28:
            ef += fato_ef(E, lados[0][0], 'armou_dois', E['gente'][eu]['lugar'], eu, ja=ef) + [_poe('oficina/dois', hoje)]
    s = _oc(E).get('oficina/segundo')
    if s and not s.get('ligaram'):
        por = {}
        for i, it in _itens(E).items():
            if it.get('feito_por') == eu and it.get('onde'): por.setdefault(it['onde'], []).append(sinal(E, i) or ('sinal' if it.get('sinete') else None))
        for lid, L in sorted(por.items()):
            if L.count('sinal') >= 2 and L.count('segundo') >= 2 and estado.sorte(E, f'oficina|liga|{lid}').randrange(T.NUM['segundo']) == 0:
                ef.append(_poe('oficina/segundo', dict(s, ligaram=hoje))); ef += dizer_ef(E, lid, 'duvidosa', 2, ja=ef)
                E['turno'].setdefault('notas', []).append(f'Alguém ligou os dois sinais: "{s["nome"]}" é você.'); break
    y = _oc(E).get('oficina/imitador') or {}
    if y.get('paga') and _vivo(E, y.get('pid')):
        chega = not estado.fora(E, eu) and _presente_(E, y['pid']); n = min(3 * (1 + y.get('atras', 0)), E['gente'][y['pid']]['moedas']) if chega else 0      # vem pela mão de quem passa, a um povoado; com um dos dois na estrada ou preso, junta-se para o outro mês
        if bool(chega) == bool(y.get('atras')) or not chega: ef.append(_poe('oficina/imitador', dict(y, atras=0 if chega else y.get('atras', 0) + 1)))
        if n: ef += [['pessoa', y['pid'], 'moedas', 'soma', -n], ['pessoa', eu, 'moedas', 'soma', n]]; E['turno'].setdefault('notas', []).append(f"{_nm(E, y['pid'])} mandou a sua parte pela mão de quem vinha para cá: {n} de prata.")
    ef += _nasce_imitador(E) if not _na_agenda(E, 'falsa') else []
    ef += _nasce_quebrador(E) if not _na_agenda(E, 'quebrador') else []
    q = _quebrador(E)
    if q and hoje // 364 != q['desde'] // 364: ef.append(_poe('oficina/quebra_ano', _ano(hoje)))
    x = _imitador(E)
    if x and x['falsas'] and not x.get('soube') and (x['fase'] >= 2 or hoje - x['desde'] >= 28):      # a primeira vez que ele sabe, em qualquer fase, é cena; os 91 dias correm deste dia
        ef.append(_poe('oficina/imitador', dict(x, fase=max(2, x['fase']), soube=hoje)))
        E['turno'].setdefault('notas', []).append('Alguém lhe agradece por uma peça que você não vendeu. O sinal era o seu. `oficina_viva.py imitador` mostra o que se sabe.')
    return ef


def morreu(E, pid):
    """(o ponto `morte` é da parte 1) a peça de quem morreu com dois do sangue vivos"""
    if not G.vale(E) or pid not in E['gente'] or E['gente'][pid].get('jogador'): return []
    L = _sangue(E, pid); ef = []
    if len(L) >= 2:
        for iid, it in sorted(_itens(E).items()):
            if it.get('dono') == pid and _obra(E, it): ef += fato_ef(E, iid, 'dois_filhos', E['gente'][pid]['lugar'], pid, contra=L[:2], ja=ef)
    _ap(E, ef, 'a peça de quem morreu', E['gente'][pid]['lugar'])
    return []


# ---------- na luta (só com S['ov']) ----------
def _chave_de(S, f): return (_L().arma_de(S, f) or {}).get('item')
def _L(): import luta; return luta
def _ov(S, k): return (S.get('ov') or {}).get(k) or {}


@G.em('luta.cenario')
def _cenario(E, S, C):
    ov = {}; eu = _eu(E)
    for k, it in S['itens'].items():
        r = _oc(E).get(f"peca/{it.get('id')}") or {}
        x = {c: r[c] for c in ('costura', 'nao_mata', 'sabem') if r.get(c)}
        if it.get('feito_por'): x['de'] = it['feito_por']
        if it.get('id'): x['id'] = it['id']
        if x.keys() - {'de', 'id'} or x.get('de') == eu: ov[k] = x
    if ov: S['ov'] = ov


def _conhece(S, f, k):
    x = _ov(S, k); return bool(x.get('costura')) and (x.get('de') == f.get('id') or f.get('id') in (x.get('sabem') or ()))


@G.em('luta.fixo')
def _fixo(S, f, qual, w, alvo):
    if not S.get('ov') or qual != 'defesa' or not w or not f.get('id'): return None
    return 2 if _ov(S, w.get('item')).get('de') == f['id'] else None


def manso(S, e, w):
    """a peça que não mata: o golpe que mataria deixa caído e vivo"""
    n = _ov(S, (w or {}).get('item')).get('nao_mata')
    if not n or 'sem vida' in e.get('tracos', ()) or e.get('estado') != 'pe': return False
    return n != 'meia' or _L().D.d(4) != 1


@G.em('luta.golpeou')
def _golpeou(S, a, e, w, dano, parte):
    if (S.get('ov') or {}) and _ov(S, (w or {}).get('item')).get('nao_mata') is True: e['sangra'] = None      # a peça que não mata não abre corte que sangre


def _pecas_de(e, k):
    """(as armas, as fontes, as partes) de e que são a peça k"""
    return ([w for w in (e.get('arma'), e.get('arma2')) if w and w.get('item') == k], [s for s in e.get('fontes') or () if s.get('item') == k],
            [p for p in (e.get('partes') or {}).values() if p.get('item') == k] + ([e['escudo']] if (e.get('escudo') or {}).get('item') == k else []))


def _alvo_costura(S, f, e):
    """a chave da peça de e que f sabe abrir e que ainda não levou martelada, ou None"""
    for w in [e.get('arma'), e.get('arma2'), e.get('escudo')] + list((e.get('partes') or {}).values()):
        k = (w or {}).get('item')
        if k is not None and _conhece(S, f, k) and not (S.get('martelada') or {}).get(k): return k
    return None


@G.em('luta.ordem', ordem=20)
def _ordem(S, f, txt):
    p = txt.lower().split()
    if p[:2] != ['chamar', 'costura']: return None
    if not S.get('ov'): sys.exit('não há aqui obra cuja costura você conheça')
    resto = p[2:]
    while resto and resto[0] in ('em', 'no', 'na', 'contra'): resto = resto[1:]
    L = _L(); vivos = [o for o in L.inimigos(S, f) if o['estado'] == 'pe']
    e = L._quem_e(vivos, ' '.join(resto)) if resto else next((o for o in vivos if _alvo_costura(S, f, o) is not None), None)
    if not e: sys.exit('diga em quem: chamar costura em NOME')
    k = _alvo_costura(S, f, e)
    if k is None: sys.exit(f"não há em {e['nome']} peça cuja costura {f['nome']} conheça (ou ela já levou a martelada desta luta)")
    if L.dist(f, e) > 1: sys.exit(f"é preciso estar colado em {e['nome']}")
    S['ordens'][f['nome']] = dict(acao='var', ac=['ov_costura', e['nome'], k], diz=f"chama a costura de {e['nome']}"); return ''


@G.em('luta.decide')
def _decide(S, f, pagou):
    if not S.get('ov') or f.get('controla') or f.get('ov_tentou'): return None
    for e in _L().inimigos(S, f):
        k = _alvo_costura(S, f, e) if _L().dist(f, e) <= 1 else None
        if k is not None: f['ov_tentou'] = True; return ('ov_costura', e['nome'], k)
    return None


@G.em('luta.acao')
def _acao(S, f, ac):
    if ac[0] != 'ov_costura': return False
    L = _L(); e = L.por_nome(S, ac[1]); w = L.arma_de(S, f); k = ac[2]
    if not e or e['estado'] != 'pe' or L.dist(f, e) > 1 or (S.get('martelada') or {}).get(k): L._para(S, f, 'a costura não está ao alcance', so_controlado=True); return True
    f['golpeou_t'] = True; f['ov_meia'] = 1
    try: r = L.golpe(S, f, e, w, extra='costura')
    finally: f.pop('ov_meia', None)
    if r and r['acertou'] and r['e'] is e:
        _abre(S, e, k); S.setdefault('martelada', {})[k] = 'costura'; L.diz(S, f"    a costura abre: a peça de {e['nome']} perde o que tinha, e o dado desce")
    return True


@G.em('luta.dano')
def _meia(d, S, a, e, w): return d // 2 if a.get('ov_meia') else None


def _abre(S, e, k):
    """os efeitos daquela peça calam até o fim da luta, o dado dela desce um degrau, e a proteção cai à metade"""
    armas, fontes, partes = _pecas_de(e, k); vistos = set()
    for w in armas:
        if id(w) in vistos: continue
        vistos.add(id(w)); w['efeitos'] = {}
        m = re.match(r'(\d+)d(\d+)$', str(w.get('dado') or ''))
        if m: w['dado'] = f"{m[1]}d{DESCE.get(int(m[2]), int(m[2]))}"
    for s in fontes: s['efeitos'] = {}
    for p in partes:
        if id(p) in vistos: continue
        vistos.add(id(p))
        if 'rd' in p: p['rd'] = p['rd'] / 2
        if 'bonus' in p: p['bonus'] = p['bonus'] // 2
        if p.get('efeitos'): p['efeitos'] = {}


@G.em('luta.opcoes')
def _opcoes(S, f):
    if not S.get('ov'): return None
    L = _L(); out = []
    for e in L.inimigos(S, f):
        if _alvo_costura(S, f, e) is None: continue
        perto = L.dist(f, e) <= 1
        out.append(dict(k='ov:costura', nome='a costura', ordem=f"chamar costura em {e['nome']}", faz='um golpe de meio dano; se acertar, a peça dele cala e o dado desce', preco='1 ação', pode=perto, porque='' if perto else 'é preciso estar colado'))
    return out


@G.em('luta.volta')
def _volta(E, S, f, pid, ja):
    if not S.get('var'): return None
    ef = []; L = _L(); lid = E['gente'][pid]['lugar']
    pcs = [w.get('item') for w in [f.get('arma'), f.get('arma2'), f.get('escudo')] + list((f.get('partes') or {}).values()) if w]
    ferido = 0 < f.get('pv', 0) <= f.get('pvmax', 1) * .25
    for k in dict.fromkeys(pcs):
        it = S['itens'].get(k) or {}; iid = it.get('id')
        if iid not in _itens(E): continue
        if (S.get('martelada') or {}) and any(x == 'costura' for x in [(S.get('martelada') or {}).get(k)]): ef.append(_poe(f'peca/{iid}.usou', dict(dia=_dia(E), como='costura')))
        if _oc(E).get(f'falsa/{iid}'): ef += _rola_falsa(E, iid, lid, pid, ja=list(ja) + ef); continue
        if not _obra(E, _itens(E)[iid]): continue
        if ferido and it.get('tipo') != 'arma' and it.get('dur', [0])[0] > 0 and it.get('feito_por') != pid: ef += fato_ef(E, iid, 'salvou', lid, pid, ja=list(ja) + ef)
        if it.get('dur', [1])[0] == 0 and it.get('feito_por') != pid: ef += fato_ef(E, iid, 'quebrada', lid, pid, ja=list(ja) + ef)
    return ef


@G.em('luta.depois')
def _depois(E, S):
    if not S.get('var') or not S.get('ov'): return None
    L = _L(); eu = _eu(E); out = []; ef = []
    for e in S['L']:
        a = L.por_nome(S, e.get('agressor')) if e.get('agressor') else None
        if not a: continue
        k = _chave_de(S, a); x = _ov(S, k); iid = x.get('id')
        if x.get('de') != eu or iid not in _itens(E): continue
        if e['estado'] == 'morto' and e.get('id') in E['gente'] and a.get('id') != eu:
            q = E['gente'][e['id']]; onde = q.get('lugar')
            sem_arma = e.get('sem_arma') or (L.arma_de(S, e) or {}).get('item') is None
            if q.get('papel') in ('criança', 'ancião', 'lavrador'): ef += fato_ef(E, iid, 'crime', onde, a.get('id'), contra=e['id'], ja=ef)
            elif sem_arma: ef += fato_ef(E, iid, 'inocente', onde, a.get('id'), contra=e['id'], ja=ef)
        if e.get('id') == eu and a.get('id') != eu: out.append(f'Quem o feriu usa obra sua: {_diz(E, _itens(E)[iid])}.')
    _ap(E, ef, 'o que a obra dele fez na luta', E['gente'][eu]['lugar'] if eu else None)
    return out or None


# ---------- a entrada, a mesa e o comando `marca` ----------
def entrada(E):
    """o que a obra de antes já viveu, e o que se diz onde o nome chegou. Só mundo.oculto"""
    if not G.vale(E): return []
    import nome_lamina
    ef = []
    for iid, it in sorted(_itens(E).items()):
        if not _obra(E, it): continue
        L = [dict(k='salvou', dia=x['dia'], onde=x.get('onde'), quem=x.get('quem'), contra=None) for x in _feitos(E, iid) if it['tipo'] != 'arma' and x.get('onde') in E['lugares']][-T.NUM['fatos']:]
        if L: ef.append(_poe(f'peca/{iid}.fatos', L))
    eu = _eu(E)
    if eu:
        for lid in sorted(E['lugares']):
            if not (E['lugares'][lid] or {}).get('pop') or not nome_lamina.nome_em(E, eu, lid): continue
            n = sum(1 for it in nome_lamina.obras(E) for x in _feitos(E, it['id']) if x.get('onde') == lid)
            ef += dizer_ef(E, lid, 'aguenta', max(1, min(3, n)), ja=ef)
    return ef


def c_marca(E, a):
    """o que ele sabe da própria marca"""
    import estado
    eu = _eu(E); lid = E['gente'][eu]['lugar']; d = dizer(E, lid)
    out = [f'Aqui dizem: "{T.DIZERES[d]["frase"]}"' if d else 'Aqui ainda não dizem nada do seu ferro.']
    for l in _pracas(E):
        x = _oc(E)[f'oficina/praca/{l}']
        if l != lid and x.get('ouvida'): out.append(f'{estado.em(E, l).capitalize()} ouviu: "{T.DIZERES[x["ouvida"]]["frase"]}"')
    mm = sorted(i for i, it in _itens(E).items() if it.get('dono') == eu and _minha_vista(E, i, eu))
    for i in mm: out.append(f"- {_com_id(E, _itens(E)[i])}: {dict(sinal='com sinal', segundo='segundo sinal', nenhum='sinal raspado').get(sinal(E, i), 'sinal do martelo' if _itens(E)[i].get('sinete') else 'sem sinal')}{', com costura' if costura(E, i) else ''}")
    for i, it, k, dd in partidas(E): out.append(f"- PARTIDA: {_com_id(E, it)}, na mão de {_nm(E, k)}" + (f', desde o Dia {dd}' if dd else '') + f" (`oficina_viva.py refaz {i}`, com {_nm(E, k)} à frente: 3 blocos e 1 de {_estado().nome_bem(_bem(it))})")
    reg = _aberto(E)
    if reg:
        out.append(concorda(E, f"Aceito para {_nm(E, reg['de'])}, até o Dia {reg['ate']}: {_pedem(reg)}. {_entrega_diz(reg)}: {_bigorna_diz(reg, E)}.", reg['de']))
    if _imitador(E) and (_imitador(E).get('soube') or _imitador(E).get('vistas')): out.append('Há quem venda com o seu sinal: `oficina_viva.py imitador`.')
    return '\n'.join(out + ['Comandos: `oficina_viva.py sinal ITEM GESTO` · `olha ITEM` · `refaz ITEM` · `marca`.'])


def linhas_mesa(E):
    if not G.vale(E) or not _eu(E): return []
    d = dizer(E, E['gente'][_eu(E)]['lugar']); reg = _aberto(E); p = []
    if d: p.append(f'aqui: "{T.DIZERES[d]["frase"]}"')
    if reg: p.append(f"obra de {_nm(E, reg['de'])} até o Dia {reg['ate']}")
    x = _imitador(E)
    if x and x.get('soube'): p.append('há cópia sua por aí')
    return ['SUA MARCA: ' + ' · '.join(p)] if p else []


def linhas_voce(E):
    if not G.vale(E) or not _eu(E): return []
    s = _oc(E).get('oficina/segundo')
    return [f'Seu segundo sinal: "{s["nome"]}".'] if s else []


def linhas_mestre(E):
    if not G.vale(E): return []
    out = []; x = _imitador(E)
    if x: out.append(f"falsário: {_nm(E, x['pid'])} ({x['cara']}, fase {x['fase']}, {len(x['falsas'])} peças)")
    y = _quebrador(E)
    if y: out.append(f"quebrador: {_nm(E, y['pid'])} ({y['fase']}, {len(y['quebradas'])} quebradas)")
    return out
