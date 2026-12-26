#!/usr/bin/env python3
"""alma.py — MOTOR 10, A ETAPA DA VARIEDADE, ÁREA 14: A ALMA DE CADA PESSOA (o que quer, o que teme, o que nunca faz, o que esconde, a quem deve, como fala). O desenho: projeto/etapa_variedade/
areas/14_gente.md; a regra: projeto/etapa_variedade/regras/14_alma.md; os moldes: tabelas_alma.py; quem tem o quê, à mão: o bloco ALMA do arquivo do Mestre.

A DIVISÃO ENTRE OS TRÊS MÓDULOS DA ÁREA (só `alma` está em MODULOS; ele importa os outros dois no fim do arquivo e reexporta o que as outras áreas chamam):
  alma.py       o batismo, de(), motivo(), novelos(), pedido(), o desejo que se cumpre, o segredo que sai, a promessa, o pavio, o papel comprado, o novelo na rua, os comandos, a MESA, a entrada.
                Pontos: gente.ver, fala.conta (soma TUDO da área e corta em -6..+6), fala.depois, ficha.gente, luta.fixo (medo, vencido, para_tras), morte, heranca, peca.vendida, missao.trama, missao.fim.
  lacos_var.py  as farpas, o favor, a gratidão, o amor, o mestre, o rival, a trégua, a traição; a semana das almas, o vazamento, a alavanca, o choque (a interface está no docstring dele).
  boca.py       a notícia que muda de boca.

O QUE AS OUTRAS ÁREAS LEEM (tudo cala, sem o marco ou sem a alma): de(E, pid) · motivo(E, pid) · novelos(E, lid) · pedido(E, q, m) · alavanca(E, pid) · choque(E, a, b)
O QUE ESCREVEM (devolvem efeitos para o evento de quem chama; `ja`: os que já vão nele): paga_ef(E, pid) · sabe_ef(E, pid, quem) · novelo_ef(E, lid, n) · desejo_ef(E, pid, k, alvo) · passo_ef(E, pid, r) ·
  cumpre_ef(E, pid) · sai_ef(E, pid, por) · farpa_ef grato_ef porta_ef visto_ef (dos laços)

DO MESTRE (SÓ O MESTRE lê a saída):
  python3 alma.py cena                          antes da cena: até 6 pessoas daqui, com a fala, a frase, o desejo, o limite e o choque
  python3 alma.py ver PID                       a alma inteira, o vínculo e o que corre
  python3 alma.py cumpre PID [medo|saida] "como foi"      o desejo de cena, o medo vencido, a saída de uma traição
  python3 alma.py cruza PID "o pedido" [visto]  o pedido esbarra no limite: a razão na fala dela; `visto`: a pessoa viu o personagem cruzar o limite dela
  python3 alma.py diz PID [mentira]             a frase do jeito dela; `mentira`: a quebra
  python3 alma.py novelo LID [a|b|c "como foi" | ajuda PID]      as três pessoas presas umas nas outras; o fim; ser visto ajudando uma
DO JOGADOR (ele escolhe a letra, o Mestre roda):
  python3 alma.py entre PID                     o que há entre os dois
  python3 alma.py pergunta PID quer|nunca|deve|teme|esconde|voz [de=ALVO] [jeito=manso|firme|duro] [conta]      `voz`: pergunta a PID o que ALVO esconde; `voz` e `esconde` gastam 1 bloco
  python3 alma.py olha PID [conta | prova "como"]       1 bloco de olho nela: a família do que esconde
  python3 alma.py acusa PID SEGREDO             com duas pistas; os três nomes possíveis saem sem o SEGREDO
  python3 alma.py toca PID quer|teme|esconde    antes do `fala.py conta`: promete, aperta ou usa
  python3 alma.py cala PID                      "eu sei, e não conto"
  python3 alma.py solta PID A_QUEM [conta]      conta o segredo dela; `conta`: a chance de ela saber quem foi, sem contar nada
  python3 alma.py compra PID · papel PID cobra|usa|rasga ["o pedido"]      o papel da dívida
  python3 alma.py recebe PID                    a paga do desejo cumprido
  repara favor cobra perdoa mestre tregua sonda (lacos_var) · bocas versao (boca)
"""
if __name__ == '__main__':                                  # a linha de comando corre no módulo importado: assim os pontos se penduram uma vez só
    import signal, importlib; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    import sys; sys.exit(importlib.import_module('alma').main(sys.argv[1:]))
import sys, os, math, re, copy, functools
import estado, ganchos as G, tabelas_alma as T, tabelas_mundo as M


# ---------- ler ----------
def _sm(): return getattr(__import__('tabelas_segredo'), 'ALMA', None) or {}
def _oc(E): return (E.get('mundo') or {}).get('oculto') or {}
def _a(p): return ((p or {}).get('marca') or {}).get('alma') or {}
def _vivo(E, k): p = E['gente'].get(k) if isinstance(k, str) else None; return isinstance(p, dict) and p.get('estado') == 'vivo'
def _i(p): i = p.get('idade'); return i if isinstance(i, int) else T.IDADE_FALTA
def crianca(p): return p.get('papel') == 'criança' or _i(p) < T.CRIANCA
def _hoje(E): return E['relogio']['dia']
def _tx(t): import tabelas_bichos as TB; return TB.contrai(t)
def _mai(t): return t[:1].upper() + t[1:]


@functools.lru_cache(maxsize=1)
def segredos():
    """os quarenta: os da tabela e o que mora no arquivo do Mestre"""
    x = _sm().get('SEGREDO_RESERVADO'); d = dict(T.SEGREDOS)
    if x: l = [c.strip() for c in x.split(' | ')]; d[l[0]] = T.segredo_de(l)
    return d


def reservado(): return next((k for k in segredos() if k not in T.SEGREDOS), None)


def gente_viva(E, lid=None):
    """quem pode ter alma: os vivos com papel, fora o personagem"""
    return [k for k, p in E['gente'].items() if isinstance(p, dict) and p.get('estado') == 'vivo' and not p.get('jogador') and p.get('papel') and (lid is None or p.get('lugar') == lid)]


def nm(E, k, falta='-'):
    """o nome de um alvo: a pessoa, a frente, o bicho; o que não existe mais sai pela palavra do molde"""
    if isinstance(k, str):
        if k in E['gente']: return E['gente'][k]['nome']
        f = ((E.get('mundo') or {}).get('frentes') or {}).get(k)
        if isinstance(f, dict): return f['nome']
        b = estado.especie(k)
        if b: return f"{b.get('artigo', 'o')} {b['nome']}"
    return T.FALTA.get(str(falta).split(';')[0], 'alguém')


def _molde(E, t, **k):
    for x, v in k.items(): t = t.replace('{' + x + '}', str(v))
    return _tx(t)


def _quer_t(E, a):
    k, x = (list(a.get('q') or []) + [None, None])[:2]
    if k == '_seu': return x or 'o que não diz'
    r = T.DESEJOS.get(k)
    return _molde(E, r['t'], alvo=nm(E, x, r['alvo'])) if r else ''


_NELA = (('dele', 'dela'), ('ele', 'ela'), ('Ele', 'Ela'), ('poupá-lo', 'poupá-la'), ('você o soltou', 'você a soltou'), ('sozinho', 'sozinha'), ('foi trocado', 'foi trocada'), ('bêbado', 'bêbada'), ('ser o último', 'ser a última'),
         ('o pega', 'a pega'), ('quem o respeita', 'quem a respeita'), ('quem o elogiava', 'quem a elogiava'), ('e limpo', 'e limpa'), ('parado, para', 'parada, para'))
def _g(p, t):
    """os moldes dizem "ele"; de uma mulher, a tela diz "ela" (em todo molde, "ele" é sempre a própria pessoa)"""
    if not t or not p: return t
    import gente
    if gente._dela(p):
        for a, b in _NELA: t = re.sub(rf'\b{a}\b', b, t)
    return t


def _teme_t(E, a):
    k, x = (list(a.get('m') or []) + [None, None])[:2]
    if k == '_seu': return x or 'o que não diz'
    r = T.MEDOS.get(k)
    if not r: return ''
    y = nm(E, x, T.MEDO_ALVO.get(k, '-')); return _molde(E, r['t'], bicho=y, parente=y, **{'alguém': y})


def _esconde_t(E, a):
    s = a.get('s') or []
    if not s: return ''
    r = segredos().get(s[0]); com = nm(E, s[1] if len(s) > 1 else None, (r or {}).get('com', '-')); x = s[2] if len(s) > 2 else None
    if s[0] == '_seu': return a.get('st') or ''
    if not r: return ''
    return _molde(E, a.get('t') or r['t'], com=com, morto=nm(E, x, 'morto'), filho=nm(E, x, 'filho'))


def _deve_t(E, a):
    k, q, n = (list(a.get('d') or []) + [None] * 3)[:3]; r = T.DIVIDAS.get(k)
    if not r: return ''
    return _molde(E, r['t'], n=n if isinstance(n, int) else '', morto=nm(E, n if isinstance(n, str) else None, 'morto'), parente=nm(E, n if isinstance(n, str) else None, 'parente'))


def de(E, pid):
    """a alma, para quem lê: {} sem o marco ou sem a marca. quer/teme/nunca são as CHAVES; quer_t/teme_t/nunca_t, as frases; quem lê para a tela confere antes o que o personagem sabe (`sabe_parte`)"""
    if not G.vale(E): return {}
    p = E['gente'].get(pid) if isinstance(pid, str) else None; a = _a(p)
    if not a: return {}
    e = a.get('e') or {}; q = a.get('q') or [None, None]; m = a.get('m') or [None, None]; s = a.get('s') or []; d = a.get('d') or []; S = segredos().get(s[0]) if s else None
    out = dict(quer=q[0], quer_t=_g(p, _quer_t(E, a)), quer_alvo=q[1] if q[0] != '_seu' and len(q) > 1 else None, passo=e.get('r', 0), feito=e.get('q'),
               teme=m[0], teme_t=_g(p, _teme_t(E, a)), teme_alvo=m[1] if m[0] != '_seu' and len(m) > 1 else None, venceu=bool(e.get('m')),
               nunca=a.get('n'), nunca_t=_g(p, (T.LIMITES.get(a.get('n')) or {}).get('t', '')), fala=dict(k=a.get('f'), t=_g(p, (T.FALAS.get(a.get('f')) or {}).get('t', ''))), segredo=None, deve=None, guarda=[], novelo=a.get('nv'))
    if s and s[0] and (S or s[0] == '_seu'):
        com = s[1] if len(s) > 1 else None; sb = [com] if com and (S or {}).get('sabe') in ('S', 'D') and com in E['gente'] else []
        out['segredo'] = dict(k=s[0], t=_g(p, _esconde_t(E, a)), com=com, sabe=sb + [x for x in e.get('w') or [] if x not in sb], peso=peso_de(E, pid, s[0]), familia=(S or {}).get('familia', 'lei'), solto=e.get('s') == 'solto', guardado=e.get('s') == 'guardado', usado=e.get('u', 0))
    if d and e.get('d') != 'paga': out['deve'] = dict(k=d[0], a=e.get('d') or d[1], o_que=_g(p, _deve_t(E, a)), n=d[2] if len(d) > 2 and isinstance(d[2], int) else None)
    out['guarda'] = [dict(de=k, k=_a(x)['s'][0], t=_g(x, _esconde_t(E, _a(x)))) for k, x in E['gente'].items() if k != pid and isinstance(x, dict) and pid in _sabem(x)]
    return out


def _sabem(p):
    """quem sabe (ou desconfia de) o segredo de p, só da marca"""
    a = _a(p); s = a.get('s') or []
    if not s: return ()
    w = tuple((a.get('e') or {}).get('w') or ()); r = segredos().get(s[0])
    return w + ((s[1],) if r and r['sabe'] in ('S', 'D') and len(s) > 1 and s[1] else ())


def peso_de(E, pid, k):
    """o peso do segredo; 0 onde o reino da pessoa não o tem por vergonha (tabelas_reinos.REINO_CALA, da área 12), ou se já saiu"""
    if (_a(E['gente'].get(pid)).get('e') or {}).get('s') == 'solto': return 0
    try: cala = getattr(__import__('tabelas_reinos'), 'REINO_CALA', {}) or {}
    except ImportError: cala = {}
    r = E['gente'][pid].get('reino')
    if r and k in (cala.get(r) or ()): return 0
    return 3 if k == '_seu' else (segredos().get(k) or {}).get('peso', 0)


def motivo(E, pid):
    """uma frase sem segredo: por que esta pessoa pede"""
    d = de(E, pid)
    if not d or not d['quer_t'] or d['feito'] == 'feito': return ''
    return f"{E['gente'][pid]['nome']} quer {d['quer_t']}"


def familia_do_sinal(E, pid):
    """a família que o olhar dá: a do segredo; um em cinco dá a do medo. Quem não esconde nada só tem a do medo"""
    a = _a(E['gente'].get(pid)); s = (a.get('s') or [None])[0]; r = segredos().get(s); m = T.SINAL_MEDO.get((a.get('m') or [None])[0], 'lei')
    if not s: return m
    return m if estado.sorte_fixa(E, f'alma|falso|{pid}').randrange(T.SINAL_MENTE) == 0 else (r or {}).get('familia', 'lei')


def sinal_t(E, pid): f = familia_do_sinal(E, pid); return estado.sorte_fixa(E, f'alma|gesto|{pid}').choice(T.SINAL[f])


# ---------- o batismo: o mundo, de um lugar ----------
class _Praca:
    """o que o batismo precisa saber do mundo (lido uma vez): os mortos com nome, as frentes, o caminho, quem já é `com` de quem, os trios que já há"""
    def __init__(s, E):
        s.E = E; g = E['gente']; s.mortos = [k for k, p in g.items() if isinstance(p, dict) and p.get('estado') == 'morto' and p.get('nome') and not p.get('jogador')]
        import frentes, regiao
        try: s.frentes = {k: f for k, f in frentes.ativas(E).items() if f.get('tipo') != 'plano'}
        except (KeyError, AttributeError): s.frentes = {}
        s.regiao = regiao; s._salt = {}; s._mt = {}; s._pm = {}; s._gv = {}; s._cd = {}; s.com = {}; s.trios = set(); s.nov = {}
        for k in gente_viva(E):
            a = _a(g[k])
            if a: s.nota(k, a)
        s.papel_ = _de_papel(E); s.saveiro = _do_save(E)
        if s.saveiro:                                       # os trios postos à mão ficam reservados: quem é sorteado antes não os toma
            for k, r in _sm()['FIXAS'].items():
                if k in g and not _a(g[k]): s.trios.add((r['q'].split(':')[0], r['m'].split(':')[0], r['f']))

    def nota(s, k, a):
        x = (a.get('s') or [None, None]) + [None]
        if x[1]: s.com[x[1]] = s.com.get(x[1], 0) + 1
        s.trios.add((a['q'][0], a['m'][0], a['f']))
        if a.get('nv'): s.nov.setdefault(a['nv'][2], set()).add(a['nv'][0])

    def gente(s, lid):
        if not s._gv:
            for k in gente_viva(s.E): s._gv.setdefault(s.E['gente'][k].get('lugar'), []).append(k)
        return s._gv.get(lid, [])

    def saltos(s, lid):
        if lid not in s._salt:
            try: s._salt[lid] = s.regiao.saltos(s.E, lid, so_abertas=False)
            except (KeyError, TypeError): s._salt[lid] = {lid: 0}
        return s._salt[lid]


def _de_papel(E):
    """a lei dos vinte: os casais com alguém abaixo de 20, ou com 18 anos ou mais de diferença, são casamento de papel e teto: {pessoa: (o par, é o mais velho?)}"""
    g = E['gente']; out = {}
    for k in gente_viva(E):
        c = _conj(E, k)
        if not c or g[c].get('jogador'): continue
        a, b = _i(g[k]), _i(g[c])
        if min(a, b) < T.AMOR or abs(a - b) >= T.PAPEL_DIF: out[k] = (c, (a, k) > (b, c))
    return out


def _conj(E, k): return next((x for x, t in sorted((E['gente'][k].get('lacos') or {}).items()) if t == 'cônjuge' and _vivo(E, x)), None)
def _parentes(E, k): import gente; return sorted(gente.parentes(E, k))
def _casa(p, k): return p.get('casa') or f'_{k}'


def _do_save(E):
    """as linhas postas à mão só valem no mundo em que elas nasceram (os nomes de outro mundo podem repetir os ids): metade delas, pelo menos, tem de existir"""
    F = _sm().get('FIXAS') or {}
    return len(F) and sum(1 for k in F if k in E['gente']) >= 0.75 * len(F) and all(x.split(':')[1] in E['gente'] for r in F.values() for x in (r['q'], r['d']) if ':' in x and x.split(':')[1].startswith('eu_'))


def _pobre(p): return (p.get('moedas') or 0) < 25


def _cond(P, k, c):
    """uma condição do portão (o mundo não muda durante o batismo: cada resposta se guarda)"""
    if (k, c) not in P._cd: P._cd[(k, c)] = _cond_de(P, k, c)
    return P._cd[(k, c)]


def _cond_de(P, k, c):
    E = P.E; p = E['gente'][k]
    if c.isdigit(): return _i(p) >= int(c)
    if c == 'conj': return bool(_conj(E, k))
    if c == 'so': return not _conj(E, k)
    if c == 'filho': return any(t == 'filho' and _vivo(E, x) for x, t in (p.get('lacos') or {}).items())
    if c == 'longe': return any(E['gente'][x].get('lugar') != p.get('lugar') for x in _parentes(E, k))
    if c == 'parente': return bool(_parentes(E, k))
    if c == 'casa': return bool(p.get('casa'))
    if c == 'semcasa': return not p.get('casa')
    if c == 'apr': return any(t == 'mestre' and _vivo(E, x) for x, t in (p.get('lacos') or {}).items())
    if c == 'morto': return bool(_mortos(P, k))
    if c == 'fama': return (p.get('fama') or 0) >= 5 or bool(p.get('alcunha') or p.get('alcunhas'))
    if c == 'pobre': return _pobre(p)
    if c == 'rico': return (p.get('moedas') or 0) >= 80
    if c == 'estrangeiro': return p.get('povo', 'humano') not in (None, 'humano')
    raise KeyError(c)


def pode(P, k, quem):
    """o portão de uma linha"""
    l, *cs = quem.split(';'); p = P.E['gente'][k]; L = l.split()
    if crianca(p): ok = '*C' in L or 'C' in L
    else: ok = '*' in L or '*C' in L or any(p.get('papel') in T.PAPEIS.get(x, ()) for x in L)
    return ok and all(_cond(P, k, c) for c in cs)


def _mortos(P, k):
    """os mortos com nome que são dele: da casa; senão, do lugar"""
    if k not in P._mt: p = P.E['gente'][k]; g = P.E['gente']; P._mt[k] = [m for m in P.mortos if p.get('casa') and g[m].get('casa') == p['casa']] or [m for m in P.mortos if g[m].get('lugar') == p.get('lugar')]
    return P._mt[k]


def _parente_do_morto(P, m):
    if m in P._pm: return P._pm[m]
    g = P.E['gente']; x = g[m]
    P._pm[m] = sorted(k for k in set([a for a, t in (x.get('lacos') or {}).items() if t in ('pai', 'mãe', 'filho', 'irmão', 'cônjuge', 'parente')] + [k for k, p in g.items() if (p.get('lacos') or {}).get(m) in ('pai', 'mãe', 'filho', 'irmão', 'cônjuge', 'parente')
                                              or (x.get('casa') and p.get('casa') == x['casa'])]) if _vivo(P.E, k) and not g[k].get('jogador') and g[k].get('papel')); return P._pm[m]


CARGOS = ('senhor', 'nobre', 'mestre de guilda', 'capitão', 'ancião')


def _alvos(P, k, cod, s=None):
    """os candidatos de um alvo, em ordem de preferência por grupos: [[os melhores], [os seguintes]...]. `s`: o segredo já escolhido (a dívida do silêncio)"""
    E = P.E; g = E['gente']; p = g[k]; lid = p.get('lugar'); c, *cs = cod.split(';')
    aqui = [x for x in P.gente(lid) if x != k]; fora = [x for x in aqui if _casa(g[x], x) != _casa(p, k)]
    perto = lambda ps: [[x for x in aqui if g[x].get('papel') in ps], [x for v in sorted(P.saltos(lid), key=lambda v: (P.saltos(lid)[v], v)) if 0 < P.saltos(lid)[v] <= 2 for x in P.gente(v) if g[x].get('papel') in ps]]
    if c == '-': return []
    if c == 'rico': r = sorted((x for x in fora if not crianca(g[x])), key=lambda x: (-(g[x].get('moedas') or 0), x)); L = [r[:1], r[1:3]]
    elif c == 'perto': L = [[x for x in fora if not crianca(g[x])] if not crianca(p) else fora]
    elif c == 'parente': L = [_parentes(E, k)]
    elif c == 'longe': L = [[x for x in _parentes(E, k) if g[x].get('lugar') != lid]]
    elif c == 'conj': L = [[x for x in (_conj(E, k),) if x]]
    elif c == 'mestre': L = [sorted(x for x, t in (p.get('lacos') or {}).items() if t == 'mestre' and _vivo(E, x))]
    elif c == 'cargo': r = [[x for x in aqui if g[x].get('papel') == q] for q in CARGOS]; L = [next((x for x in r if x), [])]
    elif c == 'rixa':
        op = {}
        for m in p.get('memoria') or []: op[m.get('de')] = op.get(m.get('de'), 0) + (m.get('peso') or 0)
        L = [sorted((x for x, v in op.items() if v < 0 and _vivo(E, x) and not g[x].get('jogador') and g[x].get('papel') and x != k), key=lambda x: (op[x], x))[:1], [x for x in aqui if g[x].get('papel') == p.get('papel')]]
        if crianca(p): L.append([x for x in aqui if crianca(g[x])])
    elif c == 'saber': L = perto(('mago', 'escriba', 'encantador', 'ancião'))
    elif c == 'morto': L = [_mortos(P, k)]
    elif c == 'bicho':
        import caca; L = [sorted({b for e in (E['lugares'].get(lid) or {}).get('vizinhos') or [] if e in E['lugares'] and caca.e_ermo(E, e) for b, n in caca.bichos_de(E, e).items() if n and estado.especie(b)})]
    elif c == 'frente': d = P.saltos(lid); r = sorted((x for x, f in P.frentes.items() if f.get('tipo') == 'ameaça' and x not in (p.get('frente'),)), key=lambda x: (d.get(P.frentes[x].get('onde'), 99), x)); L = [r[:1], r[1:3]]
    elif c == 'querido': L = [_parentes(E, k), fora]
    elif c == 'f_do_lugar': L = perto(T.PAPEIS['F'])
    elif c == 'mestre_oficio': L = [sorted(x for x, t in (p.get('lacos') or {}).items() if t == 'mestre' and _vivo(E, x)), sorted((x for x in aqui if g[x].get('papel') in T.PAPEIS['O' if p.get('papel') in T.PAPEIS['O'] else 'F'] and _i(g[x]) > _i(p)), key=lambda x: (-_i(g[x]), x))[:1]]
    elif c == 'do_segredo': r = segredos().get((s or [None])[0]); L = [[s[1]] if r and r['sabe'] == 'S' and len(s) > 1 and _vivo(E, s[1]) else [], [x for x in fora if not crianca(g[x])]]
    elif c == 'peso3': L = [[x for x in aqui if (r := segredos().get((P.novo.get(x, {}).get('s') or [None])[0])) and r['peso'] == 3]]
    elif c == 'do_morto': L = [sorted({y for m in _mortos(P, k) for y in _parente_do_morto(P, m) if y != k and g[y].get('lugar') == lid}), sorted({y for m in _mortos(P, k) for y in _parente_do_morto(P, m) if y != k})]
    else: raise KeyError(c)
    return [[x for x in l if x != k and all(_cond(P, x, z) for z in cs)] if cs else [x for x in l if x != k] for l in L]


def _de_amor_ok(P, k, x, chave):
    """a lei dos vinte: a linha de amor só entre dois de 20 ou mais, que não são parentes nem mestre e aprendiz, e nenhum preso a um casamento de papel"""
    if chave not in T.DE_AMOR: return True
    g = P.E['gente']
    if _i(g[k]) < T.AMOR or k in P.papel_: return False
    if not x: return True
    if _i(g[x]) < T.AMOR or x in P.papel_: return False
    if chave == 'livre': return True
    if chave == 'filho_fora': return any(t == 'filho' and _vivo(P.E, f) and min(_i(g[k]), _i(g[x])) - _i(g[f]) >= T.AMOR for f, t in (g[k].get('lacos') or {}).items()) and x not in _parentes(P.E, k)
    return x not in _parentes(P.E, k) and k not in (g[x].get('lacos') or {}) and x not in (g[k].get('lacos') or {})


def _terceiro(P, k, chave, com, rs):
    """a terceira ponta do segredo: o morto de quem `com` é parente, ou o filho"""
    g = P.E['gente']; r = segredos()[chave]['t'] + segredos()[chave]['com']
    if 'morto' in r:
        L = [m for m in _mortos(P, k) if com in _parente_do_morto(P, m)]
        return rs.choice(L) if L else None
    if chave == 'filho_fora': L = sorted(f for f, t in (g[k].get('lacos') or {}).items() if t == 'filho' and _vivo(P.E, f) and min(_i(g[k]), _i(g[com])) - _i(g[f]) >= T.AMOR); return rs.choice(L) if L else None


LISTAS = dict(s=lambda: segredos(), q=lambda: T.DESEJOS, m=lambda: T.MEDOS, n=lambda: T.LIMITES, d=lambda: T.DIVIDAS, f=lambda: T.FALAS)
NOME_PARTE = dict(s='segredo', q='desejo', m='medo', n='limite', d='divida', f='fala')
COM_ALVO = dict(s='com', q='alvo', d='a')


def _alvo_cod(parte, chave): return T.MEDO_ALVO.get(chave, '-') if parte == 'm' else '-' if parte in 'nf' else LISTAS[parte]()[chave][COM_ALVO[parte]]


class _Lugar:
    """o batismo de um lugar: quem já tem parte, quantas vezes cada linha já saiu ali, e o sorteio que não repete"""
    def __init__(s, P, lid, novos):
        s.P = P; s.E = P.E; s.lid = lid; s.novos = novos; s.g = P.E['gente']; s.todos = gente_viva(P.E, lid); s.ficou = {}
        P.novo = {k: dict(_a(s.g[k])) for k in s.todos if _a(s.g[k])}      # quem já tem alma conta no "não repetir", e não muda
        for k in novos: P.novo[k] = {}
        s.presas = set(); s._pote = {}

    def reg(s, parte): return {k: a[parte] for k, a in s.P.novo.items() if a.get(parte)}
    def chave(s, v): return v[0] if isinstance(v, (list, tuple)) else v
    def quantos(s, parte):
        c = {}
        for v in s.reg(parte).values(): c[s.chave(v)] = c.get(s.chave(v), 0) + 1
        return c

    def pote(s, k, parte):
        """as linhas que esta pessoa pode ter, com alguém para o alvo (sem olhar quem já tirou)"""
        x = s._pote.get((k, parte))
        if x is not None: return x
        out = []
        for ch, r in LISTAS[parte]().items():
            if not pode(s.P, k, r['quem']) or (ch in T.DE_AMOR and not _de_amor_ok(s.P, k, None, ch)): continue
            cod = _alvo_cod(parte, ch)
            if cod != '-' and cod != 'peso3' and not s.P_alvo(k, parte, ch, livre=True): continue
            out.append(ch)
        s._pote[(k, parte)] = out; return out

    def P_alvo(s, k, parte, ch, livre=False, nao=()):
        """os candidatos ao alvo de uma linha, os menos usados primeiro; `livre`: sem contar uso"""
        cod = _alvo_cod(parte, ch); com = s.P.com; usa = {}
        for a in s.P.novo.values():
            if parte != 's' and a.get(parte) and isinstance(a[parte], (list, tuple)) and a[parte][1:2] and a[parte][0] == ch: usa[a[parte][1]] = usa.get(a[parte][1], 0) + 1
        for L in _alvos(s.P, k, cod, s.P.novo.get(k, {}).get('s')):
            c = [x for x in L if x not in nao and _de_amor_ok(s.P, k, x, ch) and (livre or parte != 's' or com.get(x, 0) < 2) and (ch != 'aprender' or not crianca(s.g[x]))]
            if parte == 's' and c and ('morto' in segredos()[ch]['t']): c = [x for x in c if any(x in _parente_do_morto(s.P, m) for m in _mortos(s.P, k))]
            if c:
                lo = min((com if parte == 's' else usa).get(x, 0) for x in c) if not livre else 0
                return [x for x in c if livre or (com if parte == 's' else usa).get(x, 0) == lo]
        return []

    def cabe(s, k, parte, ch):
        """as leis que olham os outros: na mesma casa, dois segredos nunca da mesma família"""
        if parte != 's': return True
        f = segredos()[ch]['familia']; c = s.g[k].get('casa')
        return not c or all(segredos().get(a['s'][0], {}).get('familia') != f for x, a in s.P.novo.items() if x != k and a.get('s') and s.g[x].get('casa') == c)

    def poe(s, k, parte, ch, rs, nao=(), alvo=None):
        """grava a parte (com o alvo); devolve se coube"""
        if parte in 'nf': s.P.novo[k][parte] = ch; return True
        cod = _alvo_cod(parte, ch); x = alvo
        if cod != '-' and x is None:
            L = s.P_alvo(k, parte, ch, nao=nao)
            if not L: return False
            x = rs.choice(sorted(L))
        v = [ch, x]
        if parte == 's':
            y = _terceiro(s.P, k, ch, x, rs)
            if y: v.append(y)
            elif x and 'morto' in segredos()[ch]['t']: return False
            if x: s.P.com[x] = s.P.com.get(x, 0) + 1
        if parte == 'd': v.append(_quanto(s.P, k, ch, rs))
        s.P.novo[k][parte] = v; return True

    def tira(s, k, parte):
        v = s.P.novo[k].pop(parte, None)
        if parte == 's' and v and len(v) > 1 and v[1]: s.P.com[v[1]] -= 1
        return v

    def peso(s, k, parte, ch, conc):
        p = s.g[k]; a = s.P.novo[k]; w = 1.0; H = T.HISTORIA; est = (s.E['lugares'].get(s.lid) or {}).get('estoque') or {}
        if ch in H['morto'] and _cond(s.P, k, 'morto'): w *= T.HISTORIA_VEZES
        if ch in H['falta'] and (est.get('comida') or 0) < 10 * max(1, len(s.todos)): w *= T.HISTORIA_VEZES
        if ch in H['frente'] and any(s.P.saltos(s.lid).get(f.get('onde'), 9) <= 1 for f in s.P.frentes.values()): w *= T.HISTORIA_VEZES
        if ch in H['pobre'] and p.get('casa') and _pobre(p): w *= T.HISTORIA_VEZES
        if parte == 's' and ch == reservado() and p.get('papel') == 'ancião' and _i(p) < 50: w *= T.HISTORIA_VEZES
        if parte in 'nm' and a.get('s') and ch in T.CAUSA.get(a['s'][0], ()):
            w *= 0 if estado.sorte_fixa(s.E, f'alma|causa|{k}').randrange(T.CAUSA_CONTRA) == 0 else T.CAUSA_VEZES
        if parte == 'q' and p.get('papel') == 'aventureiro':
            import gente
            if ch in T.GANANCIA.get(gente.ganancia(s.E, k)[0], ()): w *= T.GANANCIA_VEZES
        return w / max(1, conc.get(ch, 1)) ** 2

    def ordem(s, parte): return sorted((k for k in s.novos if not s.P.novo[k].get(parte)), key=lambda k: (len(s.pote(k, parte)), k))

    def reparte(s, parte):
        """o segredo e o desejo: ninguém repete enquanto houver linha livre (o pote seco pede a troca com quem já tirou; só depois vale a menos usada, com outro alvo e nunca na mesma casa)"""
        quem = s.ordem(parte)
        if parte == 's': quem = [k for k in quem if not crianca(s.g[k])] + [k for k in quem if crianca(s.g[k])]
        conc = {}
        for k in quem:
            for ch in s.pote(k, parte): conc[ch] = conc.get(ch, 0) + 1
        for k in quem:
            rs = estado.sorte_fixa(s.E, f'alma|{k}|{NOME_PARTE[parte]}'); n = s.quantos(parte); L = [c for c in s.pote(k, parte) if not n.get(c) and s.cabe(k, parte, c)]; pronto = False
            while L and not pronto:
                w = [s.peso(k, parte, c, conc) for c in L]
                if not sum(w): break
                c = rs.choices(L, w)[0]; pronto = s.poe(k, parte, c, rs); L.remove(c)
            if pronto or s._troca(k, parte, set(), 0): continue
            for teto, casa in ((2, True), (2, False), (99, False)):
                n = s.quantos(parte); R = s.reg(parte); L = sorted((c for c in s.pote(k, parte) if n.get(c, 0) < teto and s.cabe(k, parte, c)), key=lambda c: (n.get(c, 0), _alvo_cod(parte, c) == '-', conc.get(c, 0), c))
                if teto == 99 and parte == 's': break       # sem segredo que caiba, a pessoa não esconde nada
                for c in L:
                    donos = [x for x, v in R.items() if v[0] == c]
                    if casa and s.g[k].get('casa') and any(s.g[x].get('casa') == s.g[k]['casa'] for x in donos): continue
                    if s.poe(k, parte, c, rs, nao=[R[x][1] for x in donos if len(R[x]) > 1] if casa else ()): pronto = True; break
                if pronto: break

    def _troca(s, k, parte, vistos, fundo):
        """o caminho que aumenta: k toma a linha de alguém que pode ficar com outra livre"""
        rs = estado.sorte_fixa(s.E, f'alma|{k}|{NOME_PARTE[parte]}|troca')
        L = [c for c in s.pote(k, parte) if c not in vistos]; rs.shuffle(L)
        dono = {}
        for x, v in s.reg(parte).items(): dono.setdefault(s.chave(v), []).append(x)
        L.sort(key=lambda c: bool(dono.get(c)))
        for c in L:
            if c in vistos: continue
            vistos.add(c); ds = dono.get(c) or []
            if not ds:
                if s.cabe(k, parte, c) and s.poe(k, parte, c, rs): return True
                continue
            if len(ds) != 1 or ds[0] not in s.novos or (ds[0], parte) in s.presas or fundo > 6: continue
            d = ds[0]; antes = s.tira(d, parte)
            if s.cabe(k, parte, c) and s.poe(k, parte, c, rs):
                if s._troca(d, parte, vistos, fundo + 1): return True
                s.tira(k, parte)
            s.P.novo[d][parte] = antes
            if parte == 's' and len(antes) > 1 and antes[1]: s.P.com[antes[1]] = s.P.com.get(antes[1], 0) + 1
        return False

    def espalha(s, parte):
        """o medo, o limite, a dívida e a fala: no lugar, no máximo o que a lista pede; nunca o mesmo na mesma casa ou no mesmo papel enquanto houver outro; o trio (desejo, medo, fala) é único no mundo"""
        lista = LISTAS[parte](); teto = max(1, math.ceil(len(s.todos) / len(lista))); quem = s.ordem(parte); conc = {}
        for k in quem:
            for ch in s.pote(k, parte): conc[ch] = conc.get(ch, 0) + 1
        for k in quem:
            rs = estado.sorte_fixa(s.E, f'alma|{k}|{NOME_PARTE[parte]}'); R = s.reg(parte); a = s.P.novo[k]; p = s.g[k]
            for nivel in range(5):
                if nivel == 4 and s._cede(k, parte): break
                n = s.quantos(parte); L = []
                for c in s.pote(k, parte):
                    ds = [x for x, v in R.items() if s.chave(v) == c]
                    if parte == 'f' and (a['q'][0], a['m'][0], c) in s.P.trios: continue
                    if nivel < 4 and n.get(c, 0) >= (teto if nivel < 3 else 2): continue
                    if nivel < 3 and p.get('casa') and any(s.g[x].get('casa') == p['casa'] for x in ds): continue
                    if nivel < 1 and any(s.g[x].get('papel') == p.get('papel') for x in ds): continue
                    if nivel == 1 and sum(s.g[x].get('papel') == p.get('papel') for x in ds) >= 2: continue
                    L.append(c)
                ok = False
                while L and not ok:
                    w = [s.peso(k, parte, c, conc) for c in L]
                    if not sum(w): w = [1] * len(L) if nivel == 4 else w
                    if not sum(w): break
                    if nivel == 4: lo = min(n.get(c, 0) for c in L); w = [x if n.get(c, 0) == lo else 0 for c, x in zip(L, w)]
                    if not sum(w): w = [1] * len(L)
                    c = rs.choices(L, w)[0]; ok = s.poe(k, parte, c, rs); L.remove(c)
                if ok: break
            if parte == 'f' and a.get('f'): s.P.trios.add((a['q'][0], a['m'][0], a['f']))


    def _cede(s, k, parte):
        """o pote de k secou: alguém que tem uma linha dele passa para outra que ainda cabe no lugar"""
        n = s.quantos(parte); R = s.reg(parte)
        for c in s.pote(k, parte):
            for d in sorted(x for x, v in R.items() if s.chave(v) == c and x in s.novos and x != k and (x, parte) not in s.presas and not s.P.novo[x].get('f')):
                for c2 in s.pote(d, parte):
                    if n.get(c2, 0) >= min(2, max(1, math.ceil(len(s.todos) / len(LISTAS[parte]())))) or c2 == c: continue
                    rs = estado.sorte_fixa(s.E, f'alma|{k}|{NOME_PARTE[parte]}|cede'); antes = s.tira(d, parte)
                    if s.poe(d, parte, c2, rs):
                        if s.poe(k, parte, c, rs): return True
                    s.P.novo[d][parte] = antes
        return False


def _quanto(P, k, ch, rs):
    """o tamanho da dívida: a prata (de 15 a 80, até o que ganharia num ano); ou de quem ela fala (o morto, o parente)"""
    p = P.E['gente'][k]
    if ch == 'prata': return rs.randint(T.DIVIDA_N[0], max(T.DIVIDA_N[0], min(T.DIVIDA_N[1], 20 + (p.get('nivel') or 0) * 2)))
    if ch == 'enterro': L = _mortos(P, k); return rs.choice(L) if L else None
    if ch == 'remedio': L = _parentes(P.E, k); return rs.choice(L) if L else None
    return None


def _fixa(P, L, k):
    """as linhas postas à mão: entram por cima dos portões. O alvo que já não vive cai no sorteio do molde; sem ninguém, na palavra do molde"""
    E = P.E; F = _sm().get('FIXAS') or {}; r = F.get(k) if P.saveiro else None; nova = False
    if r is None and _gente_do_reino(k): r = (_sm().get('FIXAS_FORA') or {}).get(k); nova = r is not None
    if not r: return
    a = P.novo[k]; rs = estado.sorte_fixa(E, f'alma|{k}|a_mao')
    for parte in 'sqmdnf':
        v = r.get(parte)
        if not v: continue
        ch, _, x = v.partition(':')
        if parte in 'nf': a[parte] = ch; continue
        cod = _alvo_cod(parte, ch) if ch in LISTAS[parte]() else '-'
        if x == '-' or not x: x = None
        if x is not None and not (_vivo(E, x) or (x in E['gente'] and (cod == 'morto' or x.startswith('eu')))): x = None
        if x is None and cod != '-' and v.partition(':')[2] != '-':
            c = L.P_alvo(k, parte, ch) if cod != 'peso3' else []; x = rs.choice(sorted(c)) if c else None
        reg = [ch, x]
        if parte == 's' and x: P.com[x] = P.com.get(x, 0) + 1
        if parte == 'd': reg.append(_quanto(P, k, ch, estado.sorte_fixa(E, f'alma|{k}|divida')))
        a[parte] = reg; L.presas.add((k, parte))
    if r.get('t'): a['t'] = r['t']
    if nova and not a.get('s'):
        t = _segredo_de_fora(k)
        if t: a['s'] = ['_seu', None]; a['st'] = t; L.presas.add((k, 's'))


def _gente_do_reino(k):
    try: return k in (getattr(__import__('tabelas_reinos'), 'GENTE', {}) or {})
    except ImportError: return False


def _segredo_de_fora(k):
    return ((getattr(__import__('tabelas_segredo'), 'REINOS', None) or {}).get('SEGREDO_DE') or {}).get(k)


def _ja_sabe(P, k):
    """o que o save já diz desta pessoa vira desejo e medo copiados, nunca inventados"""
    E = P.E; p = E['gente'][k]; a = P.novo[k]; q = p.get('querer')
    if isinstance(q, dict) and isinstance(q.get('o_que'), str) and not a.get('q'): a['q'] = ['_seu', q['o_que']]
    d = (p.get('marca') or {}).get('desafeto') or {}
    if d.get('medo') and not a.get('m'): a['m'] = ['_seu', f"o que o feriu daquela vez ({d['medo']})"]
    if not a.get('q'):
        for x, F in _oc(E).items():
            if x.startswith('fio/') and isinstance(F, dict) and k in (F.get('inimigos') or ()): a['q'] = ['_seu', f"que ninguém remexa no que houve com {(F.get('antepassado') or {}).get('nome', 'quem veio antes')}"]; break


def _novelos(P, L):
    """três pessoas do lugar presas umas nas outras: `1 + vivos//10`, sem repetir no lugar (nem na praça vizinha, enquanto houver outro)"""
    E = P.E; lid = L.lid
    if len(L.todos) < T.NOVELO_MIN: return
    quer = 1 + len(L.todos) // T.NOVELO_CADA - len(P.nov.get(lid, ()))
    viz = set().union(*[P.nov.get(v, set()) for v, d in P.saltos(lid).items() if 0 < d <= 1] or [set()])
    for i in range(max(0, quer)):
        ks = list(T.NOVELOS); estado.sorte_fixa(E, f'novelo|{lid}|{i}').shuffle(ks); ja = P.nov.setdefault(lid, set()); ks = [k for k in ks if k not in ja and k not in viz] + [k for k in ks if k not in ja and k in viz]
        for usa in (0, 1):
            t = next(((k, x) for k in ks if (x := _tres(P, L, k, usa))), None)
            if t: break
        if not t: return
        k, x = t; ja.add(k)
        x, N = x
        for papel, pid in x.items():
            for parte, (ch, alvo) in N[papel].items():
                a = P.novo[pid]
                if a.get(parte): continue
                L.poe(pid, parte, ch, estado.sorte_fixa(E, f'alma|{pid}|{NOME_PARTE[parte]}'), alvo=x[alvo] if alvo else None); L.presas.add((pid, parte))
            P.novo[pid]['nv'] = [k, papel, lid]


def _variantes(k):
    """o molde, e o mesmo molde com a outra linha onde ela serve igual"""
    N = T.NOVELOS[k]; out = [N]
    for (k2, papel, parte), chs in T.NOVELO_TROCA.items():
        if k2 == k: out += [dict(N, **{papel: dict(N[papel], **{parte: (c, N[papel][parte][1])})}) for c in chs]
    return out


def _tres(P, L, k, usa):
    """acha A, B e C (backtracking sobre os portões), ou None. `usa`: quantas vezes a linha já pode ter saído no lugar"""
    return next(((S, N) for N in _variantes(k) if (S := _tres_de(P, L, k, N, usa))), None)


def _tres_de(P, L, k, N, usa):
    E = P.E; g = E['gente']; rs = estado.sorte_fixa(E, f'novelo|{L.lid}|{k}|gente'); gen = sorted(x for x in L.novos if not P.novo[x].get('nv')); rs.shuffle(gen); n = {p: L.quantos(p) for p in 'sqmnd'}
    def serve(x, papel, S):
        for parte, (ch, alvo) in N[papel].items():
            tem = P.novo[x].get(parte)
            if tem:
                if L.chave(tem) != ch: return False
                if alvo and S.get(alvo) and isinstance(tem, list) and tem[1] != S[alvo]: return False
                continue
            if not (pode(P, x, LISTAS[parte]()[ch]['quem']) and n[parte].get(ch, 0) <= usa and L.cabe(x, parte, ch) and _de_amor_ok(P, x, S.get(alvo) if alvo else None, ch)
                    and (alvo or _alvo_cod(parte, ch) == '-' or L.P_alvo(x, parte, ch))): return False
        return True
    def alvos_ok(S):
        for papel, x in S.items():
            for parte, (ch, alvo) in N[papel].items():
                if not alvo: continue
                y = S.get(alvo)
                if y is None: continue
                tem = P.novo[x].get(parte)
                if tem and isinstance(tem, list) and tem[1] != y: return False
                if tem: continue
                cod = _alvo_cod(parte, ch); c0, *cs = cod.split(';')
                if y in _parentes(E, x) and parte == 's' and ch not in ('caixa', 'calou'): return False
                if not all(_cond(P, y, z) for z in cs) or not _de_amor_ok(P, x, y, ch) or (parte == 's' and P.com.get(y, 0) >= 2): return False
                if c0 == 'mestre' and (g[x].get('lacos') or {}).get(y) != 'mestre': return False
                if c0 == 'do_morto' and not any(y in _parente_do_morto(P, m) for m in _mortos(P, x)): return False
                if c0 == 'cargo' and g[y].get('papel') not in CARGOS: return False
                if ch == 'filho_fora' and not _terceiro(P, x, ch, y, estado.sorte_fixa(E, 'x')): return False
        if k == 'duas_mesas' and 'C' in S and _conj(E, S['A']) != S['C']: return False
        fam = {}
        for papel in S:
            s = N[papel].get('s'); c = g[S[papel]].get('casa')
            if s and c:
                f = segredos()[s[0]]['familia']
                if f in fam.get(c, ()): return False
                fam.setdefault(c, set()).add(f)
        return True
    for a in gen:
        if not serve(a, 'A', {}): continue
        for b in gen:
            if b == a or not serve(b, 'B', dict(A=a)) or not alvos_ok(dict(A=a, B=b)): continue
            for c in gen:
                if c in (a, b) or not serve(c, 'C', dict(A=a, B=b)): continue
                S = dict(A=a, B=b, C=c)
                if alvos_ok(S): return S
    return None


def batiza(E, lid=None, P=None):
    """as almas de quem ainda não tem, num lugar (ou no mundo): {pessoa: a alma}. Pura: sai da semente e do mundo de hoje; não grava. Quem já tem alma não muda"""
    P = P or _Praca(E); out = {}
    for l in ([lid] if lid else sorted({E['gente'][k].get('lugar') or '' for k in gente_viva(E)})):
        novos = sorted(k for k in gente_viva(E, l or None) if not _a(E['gente'][k]) and (l or not E['gente'][k].get('lugar')))
        if not novos: continue
        L = _Lugar(P, l, novos)
        for k in novos: _fixa(P, L, k)
        for k in novos: _ja_sabe(P, k)
        n = L.quantos('s').get('abrigo', 0)
        for k in sorted(x for x in novos if P.papel_.get(x, (None, False))[1]):      # a lei dos vinte: o segredo do mais velho É o casamento de papel (até dois num lugar)
            if not P.novo[k].get('s') and n < 2 and L.cabe(k, 's', 'abrigo'): L.poe(k, 's', 'abrigo', estado.sorte_fixa(E, f'alma|{k}|segredo'), alvo=P.papel_[k][0]); L.presas.add((k, 's')); n += 1
        _novelos(P, L); L.reparte('s'); L.reparte('q')
        for parte in 'mndf': L.espalha(parte)
        for k in novos:
            a = P.novo[k]; out[k] = _com_base(E, k, {'v': 1, **{x: a[x] for x in ('q', 'm', 's', 'd', 'f', 'n', 'nv', 't', 'st') if a.get(x)}})
    return out


# ---------- escrever a alma (o dict inteiro, sempre; `ja`: os efeitos que já vão no mesmo evento) ----------
def _p(E, k): return (E['gente'].get(k) if isinstance(k, str) else None) or {}
def _poe(chave, v): return ['mundo', 'oculto', chave, 'poe', v]
def _r(E, *k): return estado.sorte(E, 'alma|' + '|'.join(map(str, k)))
def _eu(E): k = estado.eu(E); return k if k and _vivo(E, k) else None
def _ap(E, ef, texto, tipo='laco', onde=None, quem=()):
    if ef: estado.aplica(E, tipo, ef, onde=onde, quem=[q for q in quem if q], texto=texto)
def _ap_s(E, ef, texto): _ap(E, ef, '(segredo do Mestre) ' + texto, tipo='mestre')      # o que a mesa não lê
def _L(): return sys.modules.get('lacos_var') or __import__('lacos_var')
def _aqui(E, lid): return [k for k in gente_viva(E, lid) if not estado.fora(E, k)]


def _ja(E, pid, ja=()):
    a = _a(_p(E, pid))
    for f in ja or ():
        if list(f[:4]) == ['pessoa', pid, 'marca.alma', 'poe']: a = f[4] or {}
    return copy.deepcopy(a)


def _grava(pid, a): return [['pessoa', pid, 'marca.alma', 'poe', a]]


def _muda(E, pid, ja=(), **e):
    """a alma com o `e` mudado (o que vier vazio sai dele). [] sem marco, sem alma, ou se nada muda"""
    a = _ja(E, pid, ja)
    if not G.vale(E) or not a or not _vivo(E, pid): return []
    x = {k: v for k, v in dict(a.get('e') or {}, **e).items() if v}
    if x == (a.get('e') or {}): return []
    a.pop('e', None)
    if x: a['e'] = x
    return _grava(pid, a)


def _pecas(E, pid, cat): return sorted(i for i, it in E['itens']['itens'].items() if isinstance(it, dict) and it.get('dono') == pid and it.get('tipo') in T.PECA_TIPOS and (it.get('cat') or 0) >= cat)


def _base(E, pid, q):
    """de onde se conta o desejo (a fama de hoje, as peças que já tem...): só nos que medem mudança"""
    r = T.DESEJOS.get(q[0]); p = _p(E, pid)
    if not r: return None
    c, _, n = r['cumpre'].partition(':'); x = _p(E, q[1]) if len(q) > 1 else {}
    if c == 'fama': return p.get('fama') or 0
    if c == 'grau': return M.SALARIO.get(p.get('grau_oficio'), 0)
    if c == 'peca': return _pecas(E, pid, int(n))
    if c == 'sai': return p.get('lugar')
    if c == 'some': return [x.get('lugar'), x.get('papel')]
    if c == 'laco': return _lacos_de(E, pid, n)
    return None


def _lacos_de(E, pid, n):
    if n == 'filho': return sorted(x for x, t in (_p(E, pid).get('lacos') or {}).items() if t == 'filho')
    return sorted([x for x, t in (_p(E, pid).get('lacos') or {}).items() if t in ('aprendiz', 'mestre')])


def _com_base(E, pid, a):
    b = _base(E, pid, a.get('q') or [None]); a.pop('b', None)
    if b is not None: a['b'] = b
    return a


def desejo_ef(E, pid, k, alvo=None, ja=()):
    """a pessoa troca de desejo (e começa de novo). O alvo, se não veio, sai do molde; a lei dos vinte vale aqui também: o que não pode vira `quieto`"""
    a = _ja(E, pid, ja)
    if not G.vale(E) or not a or not _vivo(E, pid) or k not in T.DESEJOS: return []
    P = _Praca(E); P.novo = {}; amor = k in T.DE_AMOR
    if amor and (not _de_amor_ok(P, pid, alvo, k) or crianca(_p(E, pid))): k, alvo = 'quieto', None
    if alvo is None and T.DESEJOS[k]['alvo'] != '-':
        L = next((y for l in _alvos(P, pid, T.DESEJOS[k]['alvo']) if (y := [x for x in l if _de_amor_ok(P, pid, x, k)])), []); alvo = _r(E, 'alvo', pid, k).choice(sorted(L)) if L else None
        if not L and amor: k = 'quieto'
    a['q'] = [k, alvo]; e = {x: v for x, v in (a.get('e') or {}).items() if x not in ('q', 'r')}; a.pop('e', None)
    if e: a['e'] = e
    return _grava(pid, _com_base(E, pid, a))


def passo_ef(E, pid, r, ja=()):
    """o passo do desejo (0 a 3). Quem chega ao 2 e está preso num novelo leva o novelo à rua (o primeiro, só do 14º dia em diante e na vez da área)"""
    ef = _muda(E, pid, ja, r=max(0, min(3, int(r)))); nv = _ja(E, pid, ja).get('nv')
    if r >= 2 and nv and nv[2] == _p(E, pid).get('lugar') and f'novelo/{nv[2]}' not in _oc(E):
        N = next((n for n in novelos(E, nv[2]) if n['k'] == nv[0]), None)
        if N: ini = _L()._passo(E, 'novelo', dict(T.CALENDARIO)['novelo']); ef += [] if ini is None else ini + [_poe(f'novelo/{nv[2]}', dict(k=nv[0], pids=[N['papeis'][x] for x in 'ABC'], passo=0, dia=_hoje(E)))]
    return ef


def sabe_ef(E, pid, quem, ja=()):
    """`quem` passa a saber o segredo de pid (o personagem o guarda no caderno; a gente do mundo, na marca do dono)"""
    a = _ja(E, pid, ja)
    if not G.vale(E) or not a.get('s') or quem not in E['gente'] or quem == pid: return []
    if _p(E, quem).get('jogador'): return _pagina(E, quem, pid, 'esconde')
    w = list((a.get('e') or {}).get('w') or []); return [] if quem in w or quem in _sabem(_p(E, pid)) else _muda(E, pid, ja, w=w + [quem])


# ---------- o desejo que se cumpre ----------
def _alvo(E, pid): q = _a(_p(E, pid)).get('q') or []; return q[1] if len(q) > 1 and q[0] != '_seu' else None


def cumpriu(E, pid, pr=None):
    """o desejo desta pessoa já aconteceu? (lê o mundo; `pr`: a promessa do personagem, que conta os dias dela). O de `cena` só o Mestre diz"""
    a = _a(_p(E, pid)); q = a.get('q') or [None]; r = T.DESEJOS.get(q[0]); p = _p(E, pid)
    if not r or (a.get('e') or {}).get('q'): return False
    c, _, n = r['cumpre'].partition(':'); b = a.get('b'); x = _alvo(E, pid); X = _p(E, x); hoje = _hoje(E); d0 = (pr or {}).get('dia', hoje)
    if c == 'prata': return (p.get('moedas') or 0) >= int(n)
    if c == 'peca': return bool(set(_pecas(E, pid, int(n))) - set(b or []))
    if c == 'junta': return bool(pr and pr.get('j')) and hoje - pr['j'] >= 7
    if c == 'sai': import regiao; return p.get('lugar') != b and regiao.saltos(E, p.get('lugar'), so_abertas=False).get(b, 9) >= 3 if b in E['lugares'] else False
    if c == 'some': return bool(x) and (not _vivo(E, x) or [X.get('lugar'), X.get('papel')] != list(b or [None, None]))
    if c == 'grau': return M.SALARIO.get(p.get('grau_oficio'), 0) > (b or 0)
    if c == 'fama': return (p.get('fama') or 0) >= (b or 0) + int(n)
    if c == 'laco': return bool(set(_lacos_de(E, pid, n)) - set(b or []))
    if c in ('barra', 'deixa'):
        f = ((E['mundo'].get('frentes') or {}).get(x) or {}); return f.get('fim') == 'barrada' if c == 'barra' else (f.get('passo') or 0) >= 5
    if c == 'sabe':
        L = [k for k, g in E['gente'].items() if isinstance(g, dict) and k != pid and pid in ((_a(g).get('e') or {}).get('w') or ())]
        return len(L) >= int(n[1:]) if n[0] == '*' else any((_a(E['gente'][k]).get('s') or [None])[0] in n.split(',') for k in L)
    if c == 'divida': return not de(E, pid).get('deve')
    if c == 'bem': return bool(pr) and _remedios(E, pid) > pr.get('c', 0)
    if c == 'calado': return bool(pr) and hoje - d0 >= int(n) and len(_lacos_de(E, pid, 'aprendiz')) <= pr.get('c', 0)
    if c == 'quieto': return bool(pr) and hoje - max(d0, pr.get('ult', 0)) >= int(n)
    return False


BEM_POCAO = 'remédio'
def _remedios(E, pid): return ((_p(E, pid).get('carga') or {}).get(BEM_POCAO) or 0) + sum(1 for i in E['itens']['itens'].values() if isinstance(i, dict) and i.get('dono') == pid and i.get('tipo') in ('poção', 'elixir', 'dose'))


def _cobra_desejo(E, pid):
    """o preço do desejo que custa prata: sai da bolsa dela para o alvo, ou para o lugar"""
    c, _, n = T.DESEJOS[_a(_p(E, pid))['q'][0]]['cumpre'].partition(':'); p = _p(E, pid)
    if c != 'prata': return []
    v = min(int(n), p.get('moedas') or 0); x = _alvo(E, pid)
    return [] if v <= 0 else [['pessoa', pid, 'moedas', 'soma', -v], ['pessoa', x, 'moedas', 'soma', v] if x and _vivo(E, x) else ['estoque', p['lugar'], 'prata', 'soma', v]]


def paga_ef(E, pid, ja=()):
    """o desejo desta pessoa se cumpriu pela mão do personagem: fica cumprido, e ela lhe deve a paga da lista (`recebe`)"""
    d = de(E, pid); eu = _eu(E)
    if not d or not eu or d['feito'] or not _vivo(E, pid) or f'paga/{pid}' in _oc(E): return []
    k = (T.DESEJOS.get(d['quer']) or {}).get('paga', 'sinal')
    return _muda(E, pid, ja, q='feito', r=0) + [_poe(f'paga/{pid}', dict(k=k, de=eu, dia=_hoje(E)))] + ([_poe(f'promessa/{pid}', None)] if f'promessa/{pid}' in _oc(E) else [])


def _povo(E, lid, menos=()): return [x for x in _aqui(E, lid) if x not in menos and x not in _intocaveis(E)]
def _intocaveis(E):
    """a quem a área não tira do lugar: quem anda com o personagem, o cônjuge dele, quem está preso"""
    import gente
    eu = _eu(E); return set(gente.companheiros(E, eu)) | {gente.conjuge(E, eu), eu} if eu else set()


def _foge_ef(E, k, saltos=T.FOGE_SALTOS):
    """a pessoa muda para um povoado a duas estradas (ou a uma). Quem manda no lugar não foge, nem quem anda com o personagem"""
    import regiao
    p = _p(E, k)
    if not _vivo(E, k) or p.get('jogador') or p.get('papel') in CARGOS or k in _intocaveis(E) or estado.fora(E, k) or p.get('lugar') not in E['lugares']: return []
    s = regiao.saltos(E, p['lugar'], so_abertas=True); L = next((l for d in (saltos, 1) if (l := sorted(x for x, n in s.items() if n == d and E['lugares'][x].get('tipo') in M.POVOADOS))), [])
    return [['pessoa', k, 'lugar', 'poe', _r(E, 'foge', k).choice(L)]] if L else []


def _sai_por_ef(E, k, dias): return [['pessoa', k, 'marca.some', 'poe', dict(onde=_p(E, k)['lugar'], alma=1)], _poe(f'alma/some/{k}', _hoje(E) + dias)] if k not in _intocaveis(E) and not estado.fora(E, k) and not (_p(E, k).get('marca') or {}).get('some') else []


def cumpre_ef(E, pid, ja=()):
    """o mundo cumpre o desejo dela, de verdade: a prata sai, a pessoa volta, o laço nasce. [] se não cabe (e então ela recua). A paga não nasce: foi outro"""
    import gente, noticias
    a = _ja(E, pid, ja); q = a.get('q') or [None]; r = T.DESEJOS.get(q[0]); p = _p(E, pid)
    if not G.vale(E) or not r or not _vivo(E, pid) or (a.get('e') or {}).get('q'): return []
    c, _, n = r['cumpre'].partition(':'); x = _alvo(E, pid); X = _p(E, x); lid = p.get('lugar'); ef = None; rs = _r(E, 'cumpre', pid)
    if cumpriu(E, pid): ef = _cobra_desejo(E, pid)
    elif c == 'junta': ef = [] if _vivo(E, x) and X.get('lugar') == lid else [['pessoa', x, 'lugar', 'poe', lid]] if _vivo(E, x) and X.get('papel') not in CARGOS and x not in _intocaveis(E) and not estado.fora(E, x) else None
    elif c == 'sai': ef = _foge_ef(E, pid, 3) or None
    elif c == 'some' and q[0] == 'cair': ef = (_foge_ef(E, x) if x else []) or None
    elif c == 'laco' and n == 'aprendiz':
        if crianca(p): m, y = x, pid
        else:
            m = pid; L = [k for k in _povo(E, lid, (pid,)) if T.CRIANCA <= _i(_p(E, k)) < 20 and 'mestre' not in (_p(E, k).get('lacos') or {}).values() and pid not in (_p(E, k).get('lacos') or {})]; y = rs.choice(L) if L else None
        if _vivo(E, m) and y and y not in (_p(E, m).get('lacos') or {}) and m not in (_p(E, y).get('lacos') or {}) and _p(E, m).get('lugar') == lid: ef = [['pessoa', m, f'lacos.{y}', 'poe', 'aprendiz'], ['pessoa', y, f'lacos.{m}', 'poe', 'mestre']]
    elif c == 'sabe':
        ks = n.split(','); L = [k for k in _povo(E, lid, (pid,)) if (s := _a(_p(E, k)).get('s')) and pid not in _sabem(_p(E, k)) and (n[0] == '*' or s[0] in ks)]
        if L: ef = sabe_ef(E, rs.choice(L), pid)
    elif c == 'divida':
        d = de(E, pid).get('deve') or {}; v = d.get('n') or T.DIVIDA_VALOR.get(d.get('k'))
        if v and (p.get('moedas') or 0) >= v and _vivo(E, d['a']) and not _p(E, d['a']).get('jogador'): ef = [['pessoa', pid, 'moedas', 'soma', -v], ['pessoa', d['a'], 'moedas', 'soma', v]]; a.setdefault('e', {})['d'] = 'paga'
    elif c == 'bem' and (E['lugares'][lid].get('estoque') or {}).get(BEM_POCAO, 0) >= 1 and (p.get('moedas') or 0) >= T.PRECO_REMEDIO: ef = [['estoque', lid, BEM_POCAO, 'soma', -1], ['pessoa', pid, 'moedas', 'soma', -T.PRECO_REMEDIO], ['estoque', lid, 'prata', 'soma', T.PRECO_REMEDIO]]
    elif c == 'cena':
        if q[0] == 'livre': ef = [['pessoa', pid, f'lacos.{x}', 'poe', None], ['pessoa', x, f'lacos.{pid}', 'poe', None]] if _conj(E, pid) == x else None
        elif q[0] == 'perdao': ef = gente.lembra(E, pid, x, 'me perdoou em voz alta', 3) if _vivo(E, x) and not X.get('jogador') else None
        elif not X.get('jogador'): ef = []
    if ef is None: return []
    a['e'] = {k: v for k, v in dict(a.get('e') or {}, q='feito', r=0).items() if v}
    calado = q[0] in T.DE_AMOR + ('perdao', 'saber_morte', 'verdade', 'nome_limpo', 'voz_deus')
    return ef + _grava(pid, a) + ([] if calado else noticias.nova(E, lid, f"{p['nome']} tem o que queria: {_g(p, _quer_t(E, a))}", 1, ('alma',), ja=list(ja or ()) + ef))


# ---------- os novelos ----------
def novelos(E, lid):
    """os nós de três pessoas de um lugar, os que seguem de pé: [{k, papeis:{A,B,C}, rua, passo}] (passo: None, ou de 0 a 3 com ele na rua)"""
    if not G.vale(E): return []
    D = {}; fim = _oc(E).get(f'alma/novelo_fim/{lid}') or []
    for k in gente_viva(E, lid):
        nv = _a(_p(E, k)).get('nv')
        if nv and nv[2] == lid and nv[0] not in fim: D.setdefault(nv[0], {})[nv[1]] = k
    st = _oc(E).get(f'novelo/{lid}') or {}
    return [dict(k=k, papeis=v, rua=_nomes(E, T.NOVELOS[k]['rua'], v), passo=st.get('passo') if st.get('k') == k else None) for k, v in sorted(D.items()) if len(v) == 3]


def _nomes(E, t, papeis): return _molde(E, t, **{x: _p(E, k).get('nome', '?') for x, k in papeis.items()})


def novelo_ef(E, lid, n, ja=()):
    """o novelo que está na rua anda n passos (−1 acalma). [] se não há nenhum na rua"""
    k = f'novelo/{lid}'; r = _oc(E).get(k)
    if not G.vale(E) or not r: return []
    return [_poe(k, dict(r, passo=max(0, min(3, r['passo'] + int(n))), dia=_hoje(E)))]


def _novelo_anda(E, lid):
    """91 dias sem ninguém: fala, prejuízo, sangue"""
    import noticias, gente
    c = f'novelo/{lid}'; r = _oc(E)[c]; N = next((n for n in novelos(E, lid) if n['k'] == r['k']), None)
    if not N: _ap_s(E, [_poe(c, None)], 'o novelo se desfez sozinho'); return
    if _hoje(E) - r['dia'] < T.NOVELO_SOBE: return
    a, b = N['papeis']['A'], N['papeis']['B']; rs = _r(E, 'novelo', lid); ps = r['passo'] + 1; ef = [_poe(c, dict(r, passo=ps, dia=_hoje(E)))]; na, nb = _p(E, a)['nome'], _p(E, b)['nome']
    if ps == 1: x, y = (na, nb) if rs.random() < .5 else (nb, na); _ap(E, ef + noticias.nova(E, lid, f"{_mai(N['rua'])}. Uns dão razão a {x}; outros, a {y}", 1, ('alma', 'novelo'), ja=ef), 'o lugar toma lado', tipo='noticia', onde=lid)
    elif ps == 2:
        k = max((a, b), key=lambda x: _p(E, x).get('moedas') or 0); v = min(_p(E, k).get('moedas') or 0, rs.randint(*T.NOVELO_PREJUIZO)); ef += ([['pessoa', k, 'moedas', 'soma', -v], ['estoque', lid, 'prata', 'soma', v]] if v > 0 else []) + _sai_por_ef(E, k, T.NOVELO_PORTA)
        _ap(E, ef + noticias.nova(E, lid, f"{_p(E, k)['nome']} amanheceu com prejuízo e de porta fechada. {_mai(N['rua'])}", 2, ('alma', 'novelo'), ja=ef), 'o novelo dá prejuízo', tipo='noticia', onde=lid)
    else:
        k = rs.choice((a, b)); o = b if k == a else a; ef = [_poe(c, None), _poe(f'alma/novelo_fim/{lid}', (_oc(E).get(f'alma/novelo_fim/{lid}') or []) + [r['k']])]; vai = _foge_ef(E, k) if rs.random() < .5 else []
        if vai: t = f"{_p(E, k)['nome']} foi embora de noite, e {_p(E, o)['nome']} ficou com a rua"; ef += vai
        else: t = f"{_p(E, o)['nome']} e {_p(E, k)['nome']} foram às mãos, e houve sangue"; pv = _p(E, k).get('pv') or 0; ef += ([['pessoa', k, 'pv', 'soma', -(pv // 2)]] if pv > 3 else []) + _lem(E, k, o, 'tirou sangue de mim na rua', -4) + _lem(E, o, k, 'me levou às mãos na rua', -3)
        _ap(E, ef + noticias.nova(E, lid, t, 2, ('alma', 'novelo'), ja=ef), 'o novelo acaba em sangue', tipo='noticia', onde=lid)


def _lem(E, pid, de_, t, n): import gente; return gente.lembra(E, pid, de_, t, n)


# ---------- o segredo que sai ----------
def _troca_laco(E, a, b, t, volta=None):
    """um laço nasce, dos dois lados, nunca por cima de outro que os dois já têm"""
    if not _vivo(E, a) or not _vivo(E, b) or a == b or b in (_p(E, a).get('lacos') or {}) or a in (_p(E, b).get('lacos') or {}): return []
    return [['pessoa', a, f'lacos.{b}', 'poe', t], ['pessoa', b, f'lacos.{a}', 'poe', volta or t]]


def _rompe(E, a, b): return [['pessoa', x, f'lacos.{y}', 'poe', None] for x, y in ((a, b), (b, a)) if y in (_p(E, x).get('lacos') or {})]
def _guarda(E, lid, menos=()): return next((x for q in ('guarda', 'capitão') for x in sorted(_aqui(E, lid)) if _p(E, x).get('papel') == q and x not in menos), None)
def _fama_ef(E, k, n): f = _p(E, k).get('fama') or 0; n = max(n, -f) if n < 0 else n; return [['pessoa', k, 'fama', 'soma', n]] if n and _vivo(E, k) else []
def _estrada_pior(E, lid): import regiao; L = sorted((x for x, _ in regiao.estradas(E, lid)), key=lambda x: (-(E['lugares'][x].get('bando') or 0), x)); return L[0] if L else None


def sai_ef(E, pid, por=None, ja=()):
    """O SEGREDO SAI: cada marca da linha SE SAI vira efeito de verdade. `por`: quem contou (só fica no texto do Mestre). [] sem segredo, ou se já saiu"""
    import gente, noticias, frentes
    a = _ja(E, pid, ja); s = a.get('s') or []; p = _p(E, pid)
    if not G.vale(E) or not s or not _vivo(E, pid) or (a.get('e') or {}).get('s') == 'solto': return []
    k = s[0]; com = s[1] if len(s) > 1 else None; ter = s[2] if len(s) > 2 else None; lid = p['lugar']; n = p['nome']; C = _p(E, com); vc = _vivo(E, com) and not C.get('jogador'); rs = _r(E, 'sai', pid)
    sai = (segredos().get(k) or {}).get('sai') or ['fama-3', 'noticia']; ef = _muda(E, pid, ja, s='solto'); todos = lambda: list(ja or ()) + ef; af = (p.get('lacos') or {}).get(com) not in (None, 'inimigo', 'rival')
    fato = f'soube o que {n} escondia'
    def vem(q, dias=T.VEM_DIAS): return [_poe(f'alma/vem/{pid}', dict(k=q, dia=_hoje(E) + dias))] if f'alma/vem/{pid}' not in _oc(E) else []
    for t in sai:
        w, _, c = t.partition('|'); num = re.fullmatch(r'(com|fama|lugar|parentes|metade|bando)([+-]\d+)', w)
        if num:
            q, v = num[1], int(num[2])
            if q == 'com':
                if c == 'metade': v = v if rs.random() < .5 else -v
                elif c == 'afeto' and af: v = -v
                ef += gente.lembra(E, com, pid, fato, v) if vc else []
            elif q == 'fama': ef += _fama_ef(E, pid, v)
            elif q == 'bando':
                e = _estrada_pior(E, lid); b = (E['lugares'].get(e) or {}).get('bando') or 0; ef += [['lugar', e, 'bando', 'soma', max(v, -b)]] if e and b else []
            else:
                L = [x for x in (gente.parentes(E, pid) if q == 'parentes' else _aqui(E, lid)) if x not in (pid, com)]
                if q == 'metade': L = L[::2]
                for x in L: ef += gente.lembra(E, x, pid, fato, v)
        elif w == 'rompe conj': c2 = _conj(E, pid); ef += _rompe(E, pid, c2) if c2 and not _p(E, c2).get('jogador') else []
        elif w == 'rompe amigo': ef += _rompe(E, pid, com) if vc and (p.get('lacos') or {}).get(com) in ('amigo', 'jurado') else []
        elif w == 'rompe apr': L = [x for x, z in (p.get('lacos') or {}).items() if z == 'aprendiz' and x in E['gente'] and not _p(E, x).get('jogador')]; ef += [y for x in L if rs.random() < .5 for y in _rompe(E, pid, x)]
        elif w == 'laco com-filho': ef += _troca_laco(E, com, ter, 'filho', 'mãe' if gente._dela(C) else 'pai') if vc and ter else []
        elif w == 'laco:irmao': ef += _troca_laco(E, pid, com, 'irmão') if vc else []
        elif w.startswith('prata:'): v = min(int(w[6:]), p.get('moedas') or 0); ef += [['pessoa', pid, 'moedas', 'soma', -v], ['pessoa', com, 'moedas', 'soma', v]] if vc and v > 0 else []
        elif w == 'noticia': ef += noticias.nova(E, lid, f"{n} escondia: {_g(p, _esconde_t(E, a))}", 2, ('segredo',), ja=todos(), f=dict(m='segredo', k=k, quem=pid, com=com))
        elif w == 'guarda': g = _guarda(E, lid, (pid,)); ef += (gente.lembra(E, g, pid, fato, T.GUARDA_PESO) + vem('guarda', 1)) if g else []
        elif w == 'guarda pergunta': ef += vem('guarda', 1) if _guarda(E, lid, (pid,)) else []
        elif w in ('credor volta', 'cobrador', 'dono vem'): ef += vem(w.split()[0])
        elif w == 'foge': ef += _foge_ef(E, pid)
        elif w == 'com foge': ef += _foge_ef(E, com) if vc else []
        elif w == 'some 28': ef += _sai_por_ef(E, pid, 28)
        elif w == 'cair casa':
            v = max((x for x in _aqui(E, lid) if x != pid and p.get('casa') and _p(E, x).get('casa') == p['casa'] and not crianca(_p(E, x))), key=lambda x: (_i(_p(E, x)), x), default=None); ef += desejo_ef(E, v, 'cair', pid, ja=todos()) if v else []
        elif w == 'cargo vira alvo': L = [x for x in _aqui(E, lid) if x != pid and _p(E, x).get('papel') in T.PAPEIS['N'] + T.PAPEIS['G'] + T.PAPEIS['S']]; ef += desejo_ef(E, rs.choice(L), 'cargo', pid, ja=todos()) if L else []
        elif w == 'preco': v = int((p.get('moedas') or 0) * T.PRECO_PARTE); ef += [['pessoa', pid, 'moedas', 'soma', -v], ['estoque', lid, 'prata', 'soma', v]] if v > 0 else []
        elif w.startswith('perde encomendas'): v = int((p.get('moedas') or 0) * T.ENCOMENDA_PARTE); ef += [['pessoa', pid, 'moedas', 'soma', -v], ['estoque', lid, 'prata', 'soma', v]] if v > 0 else []
        elif w == 'ladrao':
            L = [x for x in _aqui(E, lid) if _p(E, x).get('papel') == 'ladino' and x != pid]; v = int((p.get('moedas') or 0) * rs.uniform(.1, .5)); y = rs.choice(L) if L else None
            if y and v > 0 and rs.random() < .5: ef += [['pessoa', pid, 'moedas', 'soma', -v], ['pessoa', y, 'moedas', 'soma', v]] + gente.lembra(E, pid, y, 'me levou o que estava enterrado', -4)
            elif y: ef += gente.lembra(E, pid, y, 'cavou no meu quintal de noite', -3)
        elif w == 'enganado': y = max((x for x in _aqui(E, lid) if x != pid and _p(E, x).get('casa') != p.get('casa')), key=lambda x: (_p(E, x).get('moedas') or 0, x), default=None); v = min(T.ENGANADO, p.get('moedas') or 0); ef += [['pessoa', pid, 'moedas', 'soma', -v], ['pessoa', y, 'moedas', 'soma', v]] if y and v > 0 else []
        elif w == 'fome sobe': ef += [['mundo', 'frentes', x, 'ult', 'poe', _hoje(E) - T.FOME_SOBE] for x, f in frentes.ativas(E).items() if f.get('onde') == lid and f.get('molde') in ('fome', 'seca', 'sal', 'praga')][:1]
        elif w == 'perde papel': ef += [['pessoa', pid, 'papel', 'poe', 'aventureiro']] if p.get('papel') == 'guarda' else []
        elif w.startswith('vira '): ef += desejo_ef(E, pid, w[5:], ja=todos())
        elif w.startswith('medo '): b = _ja(E, pid, todos()); b['m'] = [w.split()[1], None]; b['e'] = {x: v for x, v in (b.get('e') or {}).items() if x != 'm'}; ef += _grava(pid, b)
        elif w.startswith('nasce '):
            L = [x for x in _aqui(E, lid) if x not in (pid, com) and not crianca(_p(E, x)) and (_a(_p(E, x)).get('q') or [w[6:]])[0] != w[6:] and x not in _intocaveis(E)]
            for x in rs.sample(L, min(2, len(L))): ef += desejo_ef(E, x, w[6:], ja=todos())
        elif w == 'alcunha some': ef += [['pessoa', pid, 'alcunha', 'tira', x['nome']] for x in (p.get('alcunhas') or [])[:1]]
        elif w == 'bando lembra': e = _estrada_pior(E, lid); ef += [['lugar', e, 'bando', 'soma', 1]] if e and 0 < (E['lugares'][e].get('bando') or 0) < TETO_BANDO() else []
        elif w == 'fama troca': v = (p.get('fama') or 0) // 2; ef += [['pessoa', pid, 'fama', 'soma', -v], ['pessoa', com, 'fama', 'soma', v]] if vc and v else []
        elif w == 'casa muda': b = _ja(E, pid, todos()); b['d'] = ['aluguel', com, None]; b['e'] = {x: v for x, v in (b.get('e') or {}).items() if x != 'd'}; ef += _grava(pid, b) if vc else []
        elif w == 'limpa com':
            b = _ja(E, com, todos()) if vc else {}
            if (b.get('q') or [None])[0] == 'nome_limpo' and not (b.get('e') or {}).get('q'): ef += _muda(E, com, todos(), q='feito', r=0)
        elif w == 'pista com':
            eu = _eu(E); ef += _pista(E, eu, com, 'voz', ja=todos()) if vc and eu and estado.onde(E, eu) == lid and _a(C).get('s') else []
        elif w == 'disputa':
            for q in ('mago', 'sacerdote'):
                y = next((x for x in sorted(_aqui(E, lid)) if _p(E, x).get('papel') == q and x != pid), None); ef += gente.lembra(E, y, pid, 'eu o ensinaria, se ele quisesse', 2) if y else []
        elif w in ('destino', 'lugar sabido', 'aparece'):
            D = _sm().get('DESTINO') or {}; ef.append(_poe(f'alma/{w.split()[0]}/{pid}', dict(dia=_hoje(E), lugar=lid, **({'a': D.get(p.get('povo')) or D.get(lid)} if w == 'destino' else {}))))      # o registro que as áreas dos reinos e das terras leem
            tx = {'lugar sabido': f'{n} achou uma coisa no mato e calou: agora há quem vá atrás', 'aparece': f'havia alguma coisa viva no celeiro de {n}'}.get(w); ef += noticias.nova(E, lid, _mai(tx), 1, ('segredo',), ja=todos()) if tx else []
    v = f'alma/pavio/{pid}'; return ef + ([_poe(v, None)] if v in _oc(E) else [])


def TETO_BANDO(): import tabelas_regiao as R; return R.BANDO_TETO


# ---------- o que o personagem sabe (o caderno: gente/PID@parte) ----------
def _chave(pid, parte): return f'gente/{pid}@{parte}'
def sabe_parte(E, eu, pid, parte):
    import caderno
    if not eu: return False
    return caderno.sabe(_p(E, eu), _chave(pid, parte)) or (parte == 'esconde' and (_a(_p(E, pid)).get('e') or {}).get('s') == 'solto' and _p(E, pid).get('lugar') == _p(E, eu).get('lugar'))


def _texto_parte(E, pid, parte):
    """a frase de uma parte, como o caderno a guarda"""
    d = de(E, pid); n = _p(E, pid)['nome']
    if parte == 'quer': return f"{n} já tem o que queria" if d['feito'] == 'feito' else f"{n} quer {d['quer_t']}"
    if parte == 'nunca': r = T.LIMITES.get(d['nunca']) or dict(t='o que não diz', menos='nenhuma', conta='?'); return _g(_p(E, pid), f"{n} nunca {r['t']}" + ('' if r['menos'].startswith('nenhuma') else f" (a exceção: {r['menos']})") + f": {r['conta']}")
    if parte == 'deve': x = d['deve']; return f"{n} deve {x['o_que']}" + (f" a {nm(E, x['a'])}" if x.get('a') else '') if x else f'{n} não deve nada a ninguém'
    if parte == 'teme': r = T.MEDOS.get(d['teme']); return f"{n} teme {d['teme_t']}" + (f" ({_molde(E, r['gatilho'], bicho=nm(E, d['teme_alvo'], 'bicho'), parente=nm(E, d['teme_alvo'], 'parente'))})" if r else '') + (': já o venceu uma vez' if d['venceu'] else '')
    if parte == 'fala': return f"{n}: {d['fala']['t']}"
    if parte == 'esconde': return f"{n} esconde: {d['segredo']['t']}" if d['segredo'] else f'{n} não esconde nada'
    if parte == 'sinal': return f"{n} {sinal_t(E, pid)}: parece coisa de {T.FAMILIAS[familia_do_sinal(E, pid)]}"
    if parte == 'voz': return f"o que contam de {n}: é coisa de {T.FAMILIAS[d['segredo']['familia']]}"
    if parte == 'prova': r = segredos().get(d['segredo']['k']); return _g(_p(E, pid), f"{n}: {r['prova']}") if r else f'{n}: a prova do que esconde'
    raise KeyError(parte)


def _pagina(E, eu, pid, parte, ja=()):
    import caderno
    if not eu or any(f[2] == f'marca.caderno.{_chave(pid, parte)}' for f in ja or () if len(f) > 2): return []
    return caderno.aprende(E, eu, _chave(pid, parte), _texto_parte(E, pid, parte))


def pistas(E, eu, pid): return [x for x in T.PISTAS if sabe_parte(E, eu, pid, x)]


def _pista(E, eu, pid, qual, ja=()):
    """uma das três pistas; com a terceira, o segredo se sabe"""
    ef = _pagina(E, eu, pid, qual, ja)
    if ef and len(set(pistas(E, eu, pid)) | {qual}) >= 3 and de(E, pid).get('segredo'): ef += _pagina(E, eu, pid, 'esconde', ja)
    return ef


def _generico(k): return _molde({}, segredos()[k]['t'], com='outra pessoa', morto='alguém que morreu', filho='uma criança da casa')


# ---------- os comandos do jogador ----------
def _quem(E, pid, junto=None):
    """a pessoa de um comando, conferida: existe, vive, tem alma; `junto`: o personagem, que precisa estar com ela"""
    p = E['gente'].get(pid) or sys.exit(f'não há a pessoa "{pid}" (o id é o nome sem acento: `gente.py quem`). Nada mudou.')
    if p.get('jogador'): sys.exit('essa é a sua própria alma: ela é sua. Nada mudou.')
    if p.get('estado') != 'vivo': sys.exit(f"{p['nome']} {estado.morte_diz(E, p)}. Nada mudou.")
    if not _a(p): sys.exit(f"{p['nome']} ainda não tem alma escrita: ela chega na próxima virada do dia. Nada mudou.")
    if junto:
        estado.presente(E, junto, 'falar'); estado.em_cena(E, pid)
        if estado.onde(E, pid) != estado.onde(E, junto): sys.exit(f"{p['nome']} não está aqui. Nada mudou.")
    return p


def _tranca(E, pid):
    x = _oc(E).get(f'alma/tranca/{pid}') or 0
    if x >= _hoje(E): sys.exit(f"{_p(E, pid)['nome']} se fechou com você: nada sobre si até o Dia {x}. Nada mudou.")


def _uma_por_dia(E, pid, o_que='perg'):
    r = _oc(E).get(f'alma/{o_que}') or {}
    if r.get('dia') == _hoje(E) and pid in r.get('pids', []): sys.exit(f"com {_p(E, pid)['nome']}, isso é uma vez por dia: amanhã. Nada mudou.")
    return [_poe(f'alma/{o_que}', dict(dia=_hoje(E), pids=(r.get('pids', []) if r.get('dia') == _hoje(E) else []) + [pid]))]


PARTE_DIZ = dict(quer='o que quer', nunca='o que nunca faz', deve='a quem deve', teme='o que teme', esconde='o que esconde')


def c_pergunta(E, eu, pos, op):
    """dois passos: `conta` mostra a chance; sem ela, o dado. O amigo conta o que quer sem dado"""
    import fala, gente
    if len(pos) < 2 or pos[1] not in T.PEDE: sys.exit('uso: pergunta PESSOA quer|nunca|deve|teme|esconde|voz [de=ALVO] [jeito=manso|firme|duro] [conta]. Nada mudou.')
    pid, parte = pos[:2]; p = _quem(E, pid, eu); n = p['nome']; so = 'conta' in pos[2:]; jeito = op.get('jeito', 'manso'); alvo = pid; d = de(E, pid)
    if jeito not in ('manso', 'firme', 'duro'): sys.exit('o jeito é manso, firme ou duro. Nada mudou.')
    if parte == 'voz': alvo = op.get('de') or sys.exit(f'diga de quem: `alma.py pergunta {pid} voz de=PESSOA`. Nada mudou.'); _quem(E, alvo)
    if alvo == pid and parte == 'voz': sys.exit('a voz é de outra pessoa: `de=PESSOA`. Nada mudou.')
    _tranca(E, pid)
    if sabe_parte(E, eu, alvo, parte): sys.exit(f"você já sabe: {_texto_parte(E, alvo, parte)}. Nada mudou.")
    dg = gente.degrau(E, pid, eu)[0]; deg = 'grande' if parte == 'esconde' and dg == 'amigo do peito' else T.PEDE[parte]; bloco = parte in T.PERG_BLOCO
    if parte == 'esconde':                                  # de frente, só com um fio na mão; e o não vale por NEGA dias
        if (x := _oc(E).get(f'alma/nega/{pid}') or 0) >= _hoje(E): sys.exit(f'{n} já disse que não: isso não se pergunta outra vez antes do Dia {x + 1}. Nada mudou.')
        if not pistas(E, eu, pid): sys.exit(f'do nada, isso não se pergunta a ninguém: antes, uma pista de {n} (`alma.py olha {pid} conta`, a boca de outro, ou a prova). Nada mudou.')
    perg = _uma_por_dia(E, pid); estado.sem_luta(E)
    o_que = f"que diga {PARTE_DIZ[parte]}" if parte != 'voz' else f"o que sabe de {_p(E, alvo)['nome']}"
    if parte == 'quer' and dg in ('amigo', 'amigo do peito'):
        if so: return f'{n} é seu amigo: conta sem dado. Pergunte: `alma.py pergunta {pid} quer`.'
        _ap(E, perg + _pagina(E, eu, pid, 'quer') + _conversa(E, eu, pid), f"{n} conta a {_p(E, eu)['nome']} o que quer", tipo='fala', quem=(eu, pid), onde=p['lugar']); return _texto_parte(E, pid, 'quer') + '.'
    como = f'alma.py pergunta {pid} {parte}' + (f' de={alvo}' if parte == 'voz' else '') + f' jeito={jeito} conta'
    if so: return fala.conta_pedido(E, eu, pid, deg, jeito) + f'\n  (rolar: `{como[:-6]}`; ' + ('gasta 1 bloco; ' if bloco else '') + 'ganhar por pouco faz a pessoa lembrar que você perguntou, −1' + (f'; se disser não, só torna a ouvir essa pergunta daqui a {T.NEGA} dias' if parte == 'esconde' else f"; se contar, {T.VOZ_AVISA:.0%} de alguém levar a pergunta a {_p(E, alvo)['nome']}, −1" if parte == 'voz' else '') + ')'
    r, txt = fala.pede(E, eu, pid, deg, o_que, jeito, efeitos_preco=gente.lembra(E, pid, eu, f'quis saber {PARTE_DIZ.get(parte, "dos outros")}', -1), como=como, preco_diz=f'{n} lembra que você perguntou (−1)'); ef = list(perg); L = [txt]
    if r['ganhou'] and parte == 'voz': ef2, t = _voz(E, eu, pid, alvo); ef += ef2; L.append(t)
    elif r['ganhou']:
        if parte == 'esconde' and not d['segredo']: L.append(f'"Eu? Nada." E parece que é isso mesmo: {n} não esconde nada.')
        ef += _pagina(E, eu, pid, parte); L.append(_texto_parte(E, pid, parte) + '.')
        x = (d.get('deve') or {}).get('a') if parte == 'deve' else None
        if x and _vivo(E, x) and x != eu and _p(E, x)['lugar'] == p['lugar']: L.append(f"{_p(E, x)['nome']} vai saber que você perguntou."); ef += gente.lembra(E, x, eu, f'anda perguntando o que {n} me deve', -1)
    elif parte == 'esconde': ef.append(_poe(f'alma/nega/{pid}', _hoje(E) + T.NEGA - 1)); L.append(f'{n} não torna a ouvir essa pergunta antes do Dia {_hoje(E) + T.NEGA}.')
    t = f"{_p(E, eu)['nome']} pergunta a {n}"
    if bloco: __import__('ato').passa(E, eu, 1, 'fala', esforco='leve', texto=t, para=False, mais=lambda i: ef)      # chegar ao segredo é conversa comprida: a do balcão e a de frente
    else: _ap(E, ef, t, tipo='fala', quem=(eu, pid), onde=p['lugar'])
    return '\n'.join(L)


def _voz(E, eu, pid, alvo):
    """a segunda boca: quem sabe ou desconfia; e, no mesmo lugar, o taverneiro, a criança e quem anda de madrugada. Uma vez em quatro o dono fica sabendo"""
    import gente
    q = _p(E, alvo); p = _p(E, pid); s = de(E, alvo).get('segredo'); perto = q.get('lugar') == p.get('lugar')
    if not (pid in _sabem(q) or (perto and (p.get('papel') == 'taverneiro' or crianca(p) or de(E, pid)['teme'] == 'sonho'))): return [], f"{p['nome']} não tem o que contar de {q['nome']}: não foi má vontade."
    if not s: return [], f"{p['nome']} pensa, e dá de ombros: {q['nome']} não tem nada que valha o cochicho."
    ef = _pista(E, eu, alvo, 'voz'); t = _texto_parte(E, alvo, 'voz') + '.'
    if _r(E, 'avisa', pid, alvo).random() < T.VOZ_AVISA: ef += gente.lembra(E, alvo, eu, 'anda perguntando de mim pelas costas', -1); t += f" (E alguém levou a pergunta a {q['nome']}.)"
    if any('@esconde' in str(f[2]) for f in ef): t += ' Com três pistas, não há mais dúvida: ' + _texto_parte(E, alvo, 'esconde') + '.'
    return ef, t


def c_olha(E, eu, pos, op):
    import ato, teste, corpo, tabelas as TT
    if not pos: sys.exit('uso: olha PESSOA [conta | prova "como a achou"]. Nada mudou.')
    pid = pos[0]; p = _quem(E, pid); n = p['nome']; s = de(E, pid).get('segredo')
    if pos[1:2] == ['prova']:                               # a coisa da lista, achada em cena: é o Mestre quem diz
        if len(pos) < 3: sys.exit(f'diga como a prova foi achada: `alma.py olha {pid} prova "como"`. Nada mudou.')
        if not s: sys.exit(f'{n} não esconde nada que deixe prova. Nada mudou.')
        ef = _pista(E, eu, pid, 'prova') or sys.exit('essa prova o personagem já tem. Nada mudou.'); _ap(E, ef, f"{_p(E, eu)['nome']} acha uma prova: {pos[2]}", tipo='fala', quem=(eu,))
        return _texto_parte(E, pid, 'prova') + '.' + _tres_diz(E, eu, pid)
    if pos[1:] not in ([], ['conta']): sys.exit('uso: olha PESSOA [conta | prova "como a achou"]. Nada mudou.')
    _quem(E, pid, eu); _tranca(E, pid)
    if sabe_parte(E, eu, pid, 'sinal'): sys.exit(f"você já viu: {_texto_parte(E, pid, 'sinal')}. Nada mudou.")
    vez = _uma_por_dia(E, pid, 'olha'); peso = s['peso'] if s else estado.sorte_fixa(E, f'alma|vazio|{pid}').randint(1, 3); at = _p(E, eu)['atributos']; qual = max(('Percepção', 'Empatia'), key=lambda x: at.get(x, 0))
    if pos[1:]:                                             # a faixa inteira: o número exato diria de graça quanto pesa o que a pessoa guarda
        a, b = (TT.chance_teste(T.OLHA_CD + T.OLHA_PESO * w - TT.bonus(at[qual]) - corpo.pena(_p(E, eu), estado.agora(E)), at[qual]) for w in (3, 1))
        return f'Ficar 1 bloco de olho em {n}: {qual} contra {T.OLHA_CD + T.OLHA_PESO} a {T.OLHA_CD + 3 * T.OLHA_PESO}, conforme o que a pessoa guarda. {a:.0%} a {b:.0%} de ver um gesto; e um sinal em cinco engana.\n  (olhar: `alma.py olha {pid}`)'
    feito, pq = ato.passa(E, eu, 1, 'fala', esforco='leve', texto=f"{_p(E, eu)['nome']} fica um bloco de olho em {n}", para=False, mais=lambda i: vez)
    if not feito: sys.exit(f'não se fez: {pq}')
    r = teste.rola(E, f'fica de olho em {n}', qual, T.OLHA_CD + T.OLHA_PESO * peso, quem=eu); txt = teste.diz(E, r)
    if not r['passou']: return txt + f'\n{n} foi {n} o bloco inteiro: nada de que se possa ter certeza. Outro dia.'
    _ap(E, _pista(E, eu, pid, 'sinal'), f"{_p(E, eu)['nome']} repara em {n}", tipo='fala', quem=(eu,)); return txt + '\n' + _texto_parte(E, pid, 'sinal') + '. (Um sinal em cinco engana.)' + _tres_diz(E, eu, pid)


def _tres_diz(E, eu, pid):
    x = pistas(E, eu, pid)
    if len(x) >= 3 and sabe_parte(E, eu, pid, 'esconde'): return ' Três pistas: ' + _texto_parte(E, pid, 'esconde') + '.'
    return f' Duas pistas: dá para acusar (`alma.py acusa {pid}`), ou procurar a terceira.' if len(x) == 2 else ''


def _nomes_possiveis(E, eu, pid):
    """três segredos que as pistas de agora permitem. Com a boca de outro (a voz), a família é certa: o dela e dois da mesma. Só com o olhar: sempre dois da família que o gesto deu e um de outra,
    e a lista não diz se o gesto mentiu (quando mente, o de outra família é o certo; quando não mente, o de outra é isca)"""
    k = de(E, pid)['segredo']['k']; dela = de(E, pid)['segredo']['familia']; voz = sabe_parte(E, eu, pid, 'voz'); f = dela if voz else familia_do_sinal(E, pid); rs = estado.sorte_fixa(E, f'alma|nomes|{pid}'); c = crianca(_p(E, pid))
    P = [x for x, r in T.SEGREDOS.items() if x != k and (r['quem'].split(';')[0] == 'C') <= c]; da = [x for x in P if T.SEGREDOS[x]['familia'] == f]; de_fora = [x for x in P if T.SEGREDOS[x]['familia'] not in (f, dela)]; n = 1 if f == dela and not voz else 2
    L = rs.sample(da, min(n, len(da))) + [k]
    while len(L) < 3 and (R := [x for x in de_fora if x not in L]): L.append(rs.choice(R))
    rs.shuffle(L); return L


def c_acusa(E, eu, pos, op):
    import gente
    if not pos or len(pos) > 2: sys.exit('uso: acusa PESSOA [SEGREDO]. Nada mudou.')
    pid = pos[0]; p = _quem(E, pid, eu); n = p['nome']; _tranca(E, pid); s = de(E, pid).get('segredo'); x = pistas(E, eu, pid)
    if sabe_parte(E, eu, pid, 'esconde'): sys.exit(f"você já sabe: {_texto_parte(E, pid, 'esconde')}. Nada mudou.")
    if len(x) < 2: sys.exit(f'com {len(x)} pista não se acusa ninguém: faltam duas de três (olhar, ouvir de outra boca, achar a prova). Nada mudou.')
    if s['k'] == '_seu': sys.exit(f'o que {n} esconde não é coisa que se adivinhe: falta a terceira pista. Nada mudou.')
    L = _nomes_possiveis(E, eu, pid)
    if len(pos) == 1: return f'O que as pistas permitem dizer de {n}:\n' + '\n'.join(f'- {k}: {_generico(k)}' for k in L) + f'\nAcusar: `alma.py acusa {pid} NOME`. Certo, abre tudo. Errado, {n} lembra (−3) e se fecha por {T.TRANCA} dias.'
    if pos[1] not in L: sys.exit(f"o que as pistas permitem é: {', '.join(L)}. Nada mudou.")
    if pos[1] != s['k']:
        _ap(E, gente.lembra(E, pid, eu, 'me acusou do que eu não fiz', T.ACUSA_ERRO) + [_poe(f'alma/tranca/{pid}', _hoje(E) + T.TRANCA)], f"{_p(E, eu)['nome']} acusa {n}, e erra", tipo='fala', quem=(eu, pid), onde=p['lugar'])
        return f'{n} olha para você como quem olha um estranho. Não era isso. Não fala mais de si até o Dia {_hoje(E) + T.TRANCA}.'
    _ap(E, _pagina(E, eu, pid, 'esconde'), f"{_p(E, eu)['nome']} acusa {n}, e acerta", tipo='fala', quem=(eu, pid), onde=p['lugar']); return f"{n} não nega. {_texto_parte(E, pid, 'esconde')}."


def _toca(E, pid):
    t = (E.get('turno') or {}).get('alma_toca') or {}; return t.get('parte') if (t.get('pid'), t.get('dia'), t.get('bloco')) == (pid, _hoje(E), E['relogio']['bloco']) else None


def c_toca(E, eu, pos, op):
    if len(pos) != 2 or pos[1] not in tuple(T.TOCA) + ('nada',): sys.exit('uso: toca PESSOA quer|teme|esconde|nada. Nada mudou.')
    pid, parte = pos; p = _quem(E, pid, eu); n = p['nome']; d = de(E, pid)
    if parte == 'nada': E['turno'].pop('alma_toca', None); return f'O pedido a {n} vai sem nada por baixo.'
    if not sabe_parte(E, eu, pid, parte): sys.exit(f'você não sabe {PARTE_DIZ[parte]}: antes, `alma.py pergunta {pid} {parte} conta`. Nada mudou.')
    if parte == 'quer':
        if d['feito']: sys.exit(f'{n} já tem o que queria: não há o que prometer. Nada mudou.')
        if f'promessa/{pid}' in _oc(E): sys.exit(f"você já prometeu a {n}, até o Dia {_oc(E)[f'promessa/{pid}']['ate']}: uma promessa por pessoa. Nada mudou.")
        t = f"se {n} disser sim, é uma PROMESSA: {d['quer_t']}, até o Dia {_hoje(E) + _prazo(d['quer'])}. Faltar vira mágoa"
    elif parte == 'teme': t = f'só no jeito duro: {n} cede, e lembra (−2); quem já lhe quer mal faz o mesmo com você depois'
    else:
        if not d['segredo'] or d['segredo']['solto']: sys.exit(f'o que {n} escondia já não esconde: não há o que usar. Nada mudou.')
        if d['segredo']['guardado']: sys.exit(f'{n} queimou o que provava: agora é a sua palavra contra a dela. Nada mudou.')
        t = f"{n} lembra (−2)" if not d['segredo']['usado'] else f'já é a segunda vez ou mais: {n} pode fugir, queimar a prova ou contar tudo na praça, com o seu nome no meio'
    E['turno']['alma_toca'] = dict(pid=pid, parte=parte, dia=_hoje(E), bloco=E['relogio']['bloco'])
    return f"No próximo pedido a {n}, neste bloco: {dict(quer='você promete o que a pessoa quer', teme='você aperta onde dói', esconde='você usa o que sabe')[parte]} (+{T.TOCA[parte]}). {_mai(t)}. Agora a conta: `fala.py conta {pid} DEGRAU" + (' jeito=duro' if parte == 'teme' else '') + '`.'


def _prazo(k): c, _, n = (T.DESEJOS.get(k) or {}).get('cumpre', '').partition(':'); return int(n) + T.PROMESSA_FOLGA if c in ('calado', 'quieto') else T.PROMESSA


def c_cala(E, eu, pos, op):
    if len(pos) != 1: sys.exit('uso: cala PESSOA. Nada mudou.')
    pid = pos[0]; p = _quem(E, pid, eu); c = f'alma/cala/{pid}'; s = de(E, pid).get('segredo')
    if not sabe_parte(E, eu, pid, 'esconde') or not s: sys.exit(f"você não sabe o que {p['nome']} esconde: não há o que calar. Nada mudou.")
    if s['solto']: sys.exit('isso já anda na rua. Nada mudou.')
    x = _oc(E).get(c)
    if x and x.get('k') == s['k']: sys.exit((f"{p['nome']} já sabe que você cala, e já lhe quis bem por isso: um segredo se cala uma vez só" if x.get('pago') else f"você já disse isso a {p['nome']}") + '. Nada mudou.')
    _ap(E, [_poe(c, dict(dia=_hoje(E), k=s['k']))], f"{_p(E, eu)['nome']} diz a {p['nome']} que sabe, e que não conta", tipo='fala', quem=(eu, pid), onde=p['lugar'])
    return f"{p['nome']} fica um tempo sem dizer nada. Se em {T.CALA_DIAS} dias nada sair, vai lembrar disso."


def c_solta(E, eu, pos, op):
    import gente
    so = 'conta' in pos[2:]; pos = pos[:2] + [x for x in pos[2:] if x != 'conta']
    if len(pos) != 2: sys.exit('uso: solta PESSOA A_QUEM [conta]. Nada mudou.')
    pid, q = pos; p = _quem(E, pid); n = p['nome']; s = de(E, pid).get('segredo')
    if q == pid: sys.exit('a própria pessoa já sabe. Nada mudou.')
    _quem(E, q, eu)
    if not s or not sabe_parte(E, eu, pid, 'esconde'): sys.exit(f'você não sabe o que {n} esconde: não há o que contar. Nada mudou.')
    if s['solto']: sys.exit('isso já anda na rua. Nada mudou.')
    if s['guardado']: sys.exit(f'{n} queimou o que provava: sem a prova, ninguém daqui acredita. Nada mudou.')
    ch = T.SOLTA_SABE[s['peso']]
    if so: return f"Contar a {_p(E, q)['nome']} o que {n} esconde: antes da noite, já não é segredo, e não se desfaz. {ch:.0%} de {n} saber que foi você ({T.SOLTA}, e a farpa que fica).\n  (contar: `alma.py solta {pid} {q}`)"
    ef = sai_ef(E, pid, por=eu); ef += sabe_ef(E, pid, q, ja=ef); sb = _r(E, 'solta', pid).random() < ch; c = f'alma/cala/{pid}'
    if sb: ef += _L().farpa_ef(E, pid, 'segredo_solto', -T.SOLTA, q, ja=ef) or gente.lembra(E, pid, eu, 'espalhou o que eu contei', T.SOLTA)
    if c in _oc(E): ef.append(_poe(c, None))
    _ap(E, ef, f"{_p(E, eu)['nome']} conta a {_p(E, q)['nome']} o que {n} escondia", tipo='mestre', quem=(eu, q), onde=_p(E, q)['lugar'])
    return f"{_p(E, q)['nome']} ouve até o fim. Antes da noite, já não é segredo. " + (f'E {n} sabe quem contou.' if sb else f'{n} ainda não sabe por quem.')


def _valor(E, x): return x.get('n') or T.DIVIDA_VALOR.get(x['k'], 0)


def c_compra(E, eu, pos, op):
    import gente
    if len(pos) != 1: sys.exit('uso: compra PESSOA (o papel da dívida dela). Nada mudou.')
    pid = pos[0]; p = _quem(E, pid); n = p['nome']; x = de(E, pid).get('deve')
    if not sabe_parte(E, eu, pid, 'deve'): sys.exit(f'você não sabe a quem {n} deve: antes, `alma.py pergunta {pid} deve conta`. Nada mudou.')
    if not x: sys.exit(f'{n} não deve nada. Nada mudou.')
    if x['k'] not in T.COMPRA: sys.exit(f"o que {n} deve não se compra ({x['o_que']}). Nada mudou.")
    cr = x['a']
    if cr == eu: sys.exit('esse papel já é seu. Nada mudou.')
    if not _vivo(E, cr): sys.exit('quem tinha o papel já não está entre os vivos: não há de quem comprar. Nada mudou.')
    estado.presente(E, eu, 'comprar'); C = _p(E, cr); v = math.ceil(_valor(E, x) * T.COMPRA_PARTE)
    if estado.onde(E, cr) != estado.onde(E, eu): sys.exit(f"o papel está com {C['nome']}, que não está aqui. Nada mudou.")
    if (_p(E, eu).get('moedas') or 0) < v: sys.exit(f"{C['nome']} quer {v} de prata pelo papel, e você tem {_p(E, eu).get('moedas') or 0}. Nada mudou.")
    L = sorted(set(_oc(E).get('alma/papeis') or []) | {pid}); ef = [['pessoa', eu, 'moedas', 'soma', -v], ['pessoa', cr, 'moedas', 'soma', v], _poe('alma/papeis', L)] + _muda(E, pid, d=eu); t = ''
    if len(L) == T.CREDOR and not _oc(E).get('alma/credor'):
        t = ' É o terceiro papel: na praça, já o chamam de credor.'; ef.append(_poe('alma/credor', _hoje(E)))
        for k in _aqui(E, C['lugar']): ef += gente.lembra(E, k, eu, 'virou o credor da praça', T.CREDOR_PESO) if de(E, k).get('nunca') in ('viuva', 'pao') else []
    _ap(E, ef, f"{_p(E, eu)['nome']} compra de {C['nome']} o papel de {n}", quem=(eu, cr), onde=C['lugar']); return f"{C['nome']} conta a prata ({v}) e empurra o papel. {n} deve a você, agora: `alma.py papel {pid} cobra|usa|rasga`.{t}"


def c_papel(E, eu, pos, op):
    import gente
    if len(pos) < 2 or pos[1] not in ('cobra', 'usa', 'rasga') or (pos[1] == 'usa') != (len(pos) == 3): sys.exit('uso: papel PESSOA cobra|rasga · papel PESSOA usa "o pedido". Nada mudou.')
    pid, q = pos[:2]; p = _quem(E, pid, eu); n = p['nome']; x = de(E, pid).get('deve')
    if not x or x['a'] != eu or x['k'] not in T.COMPRA: sys.exit(f'o papel de {n} não é seu. Nada mudou.')
    L = [y for y in _oc(E).get('alma/papeis') or [] if y != pid] or None; fim = [_poe('alma/papeis', L)]; v = _valor(E, x); c = f'alma/parcela/{pid}'
    if q == 'cobra':
        if c in _oc(E): sys.exit(f'{n} já está pagando. Nada mudou.')
        m = math.ceil(v / T.PARCELAS); _ap(E, [_poe(c, dict(m=m, falta=v, dia=_hoje(E) + 7, vezes=0))], f"{_p(E, eu)['nome']} cobra o papel de {n}", quem=(eu, pid), onde=p['lugar']); return f'{n} vai pagar {v} de prata em {T.PARCELAS} semanas, {m} de cada vez, do que tiver na bolsa.'
    if c in _oc(E): sys.exit(f'{n} já começou a pagar em prata: o papel se cobra até o fim. Nada mudou.')
    if q == 'usa':
        _ap(E, _muda(E, pid, d='paga') + fim + gente.lembra(E, pid, eu, 'comprou o meu papel e me mandou pagar com o corpo', T.USA_PAPEL), f"{n} paga o papel com um serviço: {pos[2]}", quem=(eu, pid), onde=p['lugar'])
        return f'{n} faz: {pos[2]}. Sem dado, até um pedido grande; e o papel morre aqui. (O limite segue de pé: se o pedido o cruza, `alma.py cruza {pid} "..."` antes de narrar.)'
    _ap(E, _muda(E, pid, d='paga') + fim + gente.lembra(E, pid, eu, 'rasgou o meu papel na minha frente', T.RASGA), f"{_p(E, eu)['nome']} rasga o papel de {n}", quem=(eu, pid), onde=p['lugar']); return f'Os pedaços caem entre vocês. {n} não os junta.'


# ---------- a paga (o desejo cumprido pela mão do personagem) ----------
PAGA_DIZ = dict(favor='um favor do ofício dele, sem troco', mestre='uma lição sem prata: `ensina=O_QUÊ`', cofre='91 dias guardando uma peça sua: `peca=ITEM`', testemunha='fala por você no lugar', fiado='até 60 de prata da bolsa dele, por 28 dias: `n=PRATA`',
                porta='apresenta você a alguém: `a=PESSOA` (+6 no próximo pedido)', sinal='uma pista sobre alguém daqui', segredo='conta o que esconde')


def c_recebe(E, eu, pos, op):
    """a paga, uma vez. Sem o que ela pede para ser usada, diz o que é e não gasta"""
    import gente, tabelas_lacos as TL
    if not pos: sys.exit('uso: recebe PESSOA [peca=ITEM] [ensina=O_QUÊ] [n=PRATA] [a=PESSOA] [volta]. Nada mudou.')
    pid = pos[0]; p = _quem(E, pid, eu); n = p['nome']; c = f'paga/{pid}'; r = _oc(E).get(c); lid = p['lugar']
    if 'volta' in pos:
        L = [x for x in _oc(E) if x.startswith('alma/cofre/') and _oc(E)[x]['com'] == pid] or sys.exit(f'{n} não guarda nada seu. Nada mudou.'); i = L[0][11:]
        _ap(E, _devolve_ef(E, i), f"{n} devolve o que guardava", quem=(eu, pid), onde=lid); return f"{n} traz {E['itens']['itens'][i]['nome']} de onde estava. Ninguém tinha achado."
    if not r or r.get('de') != eu: sys.exit(f'{n} não lhe deve paga nenhuma. Nada mudou.')
    k = r['k']; ef = [_poe(c, None)]; quem = (eu, pid); s = de(E, pid).get('segredo')
    if k == 'mestre' and not (p.get('feiticos') or p.get('habilidades')): k = 'favor' if _L()._papel_favor(E, pid) else 'sinal'
    if k == 'favor' and not _L()._papel_favor(E, pid): k = 'sinal'
    if k == 'segredo':
        d = next((g for g in de(E, pid)['guarda'] if _vivo(E, g['de']) and not sabe_parte(E, eu, g['de'], 'esconde')), None)
        if s and not s['solto'] and not sabe_parte(E, eu, pid, 'esconde'): _ap(E, ef + _pagina(E, eu, pid, 'esconde'), f'{n} conta o que esconde', quem=quem, onde=lid); return f"Sem você pedir. {_texto_parte(E, pid, 'esconde')}."
        if d: _ap(E, ef + _pagina(E, eu, d['de'], 'esconde'), f'{n} conta o que guarda de outro', quem=quem, onde=lid); return f"O dele você já sabia. Então {n} conta o de outro. {_texto_parte(E, d['de'], 'esconde')}."
        k = 'sinal'
    if k == 'favor':
        f = _L()._papel_favor(E, pid); import tabelas_lacos_var as V; o = V.FAVORES[f]; op2 = {x: y for x, y in op.items()}; op2['_pos'] = pos[1:]
        if not op and len(pos) == 1 and o[1] and not o[1].startswith('dias'): return f'{n} lhe deve um favor, sem troco: {o[0]}. Diga: `alma.py recebe {pid} {o[1]}`.'
        g = (_p(E, pid).get('marca') or {}).get('vinculo'); t = _L()._faz_favor(E, eu, pid, f, op2, troco=False); mv = (g or {}).get('grato')      # a paga não gasta a gratidão que já havia
        _ap(E, ef + (_L().grato_ef(E, pid, mv['n'], mv['o_que']) if mv and mv.get('n') else []), f'{n} paga com um favor', quem=quem, onde=lid); return t
    if k == 'mestre':
        import ensino, habilidade
        if not op.get('ensina'): return f"{n} ensina uma coisa sem cobrar prata. Sabe: {', '.join([str(x) for x in p.get('feiticos') or []] + [habilidade.nome(x) for x in p.get('habilidades') or {}])}. Diga: `alma.py recebe {pid} ensina=O_QUÊ`."
        x = ensino._acha(E, eu, pid, op['ensina']); diz = []; ef += ensino.caiu(E, eu, pid, x, 'bem', diz); _ap(E, ef, f'{n} ensina sem cobrar', quem=quem, onde=lid); return '; '.join(diz) + '.'
    if k == 'cofre':
        it = E['itens']['itens'].get(op.get('peca') or '')
        if not it: return f"{n} guarda uma peça sua por {T.PAGA_COFRE} dias: ladrão não acha, credor não leva. Diga qual: `alma.py recebe {pid} peca=ITEM`."
        if it.get('dono') != eu or it.get('uso'): sys.exit('a peça tem de ser sua, e não pode estar em uso (`ato.py tirar ITEM`). Nada mudou.')
        ef += [['item', op['peca'], 'dono', 'poe', pid], _poe(f"alma/cofre/{op['peca']}", dict(com=pid, de=eu, ate=_hoje(E) + T.PAGA_COFRE))]; _ap(E, ef, f"{n} guarda uma peça de {_p(E, eu)['nome']}", quem=quem, onde=lid); return f"{n} leva {it['nome']} para dentro e volta de mãos vazias. Até o Dia {_hoje(E) + T.PAGA_COFRE}, só quem a guarda sabe onde está (buscar antes: `alma.py recebe {pid} volta`)."
    if k == 'testemunha':
        L = []
        for x in _aqui(E, lid):
            m = _p(E, x).get('memoria') or []; ruim = [y for y in m if y.get('de') == eu and y['peso'] < 0 and y['o_que'].startswith('ouviu')]
            if ruim and len(L) < T.TESTEMUNHAS and x != pid: L.append(x); rr = gente.afeto(E, x, eu)[1]; q = min(rr, TL.POR_PESO_RUIM * -sum(y['peso'] for y in ruim)); ef += [['pessoa', x, 'memoria', 'poe', [y for y in m if y not in ruim]]] + ([['pessoa', x, f'afeto.{eu}', 'soma', dict(a=0, r=-q)]] if q else [])
        lim = len(L)
        for x in _r(E, 'fala_por', pid).sample(sorted(_aqui(E, lid)), len(_aqui(E, lid))):
            if len(L) < T.TESTEMUNHAS and x not in L and x != pid: L.append(x); ef += gente.lembra(E, x, eu, f'{n} falou bem dele', 1)
        _ap(E, ef, f"{n} fala por {_p(E, eu)['nome']}", quem=quem, onde=lid); return f"{n} para no meio da praça e diz o que viu, sem ninguém perguntar. " + (f"{', '.join(_p(E, x)['nome'] for x in L)} ouviram" if L else 'Quase ninguém ouviu') + (f' ({lim} largaram o que era só de ouvir dizer).' if lim else '.')
    if k == 'fiado':
        v = min(T.PAGA_FIADO[0], p.get('moedas') or 0); q = op.get('n')
        if v < 1: return f'{n} vira a bolsa do avesso: nada, por ora. A paga fica de pé.'
        if not q or not q.isdigit() or not 0 < int(q) <= v: return f'{n} adianta até {v} de prata, por {T.PAGA_FIADO[1]} dias, sem juro. Diga quanto: `alma.py recebe {pid} n=PRATA`.'
        q = int(q); _ap(E, ef + [['pessoa', pid, 'moedas', 'soma', -q], ['pessoa', eu, 'moedas', 'soma', q], _poe(f'alma/fiado/{pid}', dict(n=q, de=eu, ate=_hoje(E) + T.PAGA_FIADO[1]))], f"{n} adianta {q} de prata a {_p(E, eu)['nome']}", quem=quem, onde=lid); return f'{n} põe {q} de prata na sua mão. Até o Dia {_hoje(E) + T.PAGA_FIADO[1]}.'
    if k == 'porta':
        x = op.get('a')
        if not x or not _vivo(E, x) or x == pid or _p(E, x).get('jogador'): return f'{n} apresenta você a quem quiser: o próximo pedido a essa pessoa leva +{T.PAGA_PORTA}. Diga a quem: `alma.py recebe {pid} a=PESSOA`.'
        _ap(E, ef + [_poe('alma/apresenta', dict(de=pid, a=x, ate=_hoje(E) + T.PAGA_COFRE))], f"{n} apresenta {_p(E, eu)['nome']} a {_p(E, x)['nome']}", quem=quem, onde=lid); return f"{n} manda dizer a {_p(E, x)['nome']} quem você é: o próximo pedido seu ali leva +{T.PAGA_PORTA}, até o Dia {_hoje(E) + T.PAGA_COFRE}."
    L = [x for x in _aqui(E, lid) if x != pid and de(E, x).get('segredo') and not de(E, x)['segredo']['solto'] and not sabe_parte(E, eu, x, 'voz') and not sabe_parte(E, eu, x, 'esconde')]
    if not L: return f'{n} não sabe de mais ninguém daqui que você já não saiba. A paga fica de pé.'
    x = max(L, key=lambda x: (pid in _sabem(_p(E, x)), len(pistas(E, eu, x)), estado.sorte_fixa(E, f'alma|pista|{pid}|{x}').random())); _ap(E, ef + _pista(E, eu, x, 'voz'), f'{n} conta uma coisa de outra pessoa', quem=quem, onde=lid); return f"{n} baixa a voz. {_mai(_texto_parte(E, x, 'voz'))}." + _tres_diz(E, eu, x)


def _devolve_ef(E, iid):
    c = f'alma/cofre/{iid}'; r = _oc(E)[c]; it = E['itens']['itens'].get(iid) or {}; ef = [_poe(c, None)]
    return ef + ([['item', iid, 'dono', 'poe', r['de']]] if it and it.get('dono') != r['de'] and _vivo(E, r['de']) and (it.get('dono') == r['com'] or it.get('corpo') == r['com']) else [])


def c_entre(E, eu, pos, op):
    """o que há entre os dois: até 8 linhas, só o que o personagem sabe"""
    import gente
    if len(pos) != 1: sys.exit('uso: entre PESSOA. Nada mudou.')
    pid = pos[0]; p = _quem(E, pid); n = p['nome']; oc = _oc(E); L = [f"{n}: {gente.gesto(E, pid, eu) or T.GESTO_NEUTRO}"] + list(_L().entre(E, pid)); r = oc.get(f'promessa/{pid}')
    if r and r.get('k') != 'conserto': L.append(f"você prometeu, até o Dia {r['ate']}: {de(E, pid)['quer_t']}")
    if oc.get(f'paga/{pid}'): L.append(f"{n} lhe deve uma paga: {_g(_p(E, pid), PAGA_DIZ.get(oc[f'paga/{pid}']['k'], 'uma paga'))} (`alma.py recebe {pid}`)")
    if pid in (oc.get('alma/papeis') or []): L.append(f'o papel do que {n} deve está com você')
    if oc.get(f'alma/fiado/{pid}'): L.append(f"você deve {oc[f'alma/fiado/{pid}']['n']} de prata a {n}, até o Dia {oc[f'alma/fiado/{pid}']['ate']}")
    sb = {x: sabe_parte(E, eu, pid, x) for x in PARTE_DIZ}; com = [_texto_parte(E, pid, x) for x in PARTE_DIZ if sb[x]]; nao = [PARTE_DIZ[x] for x in PARTE_DIZ if not sb[x]]; pt = pistas(E, eu, pid)
    if com: L.append(' · '.join(com))
    if nao: L.append('não sabe: ' + ', '.join(f'{x} (?)' for x in nao) + (f"; pistas do que esconde: {', '.join(pt)} ({len(pt)} de 3)" if pt and not sb['esconde'] else ''))
    return '\n'.join(L[:7] + ([L[-1]] if len(L) > 7 else []))


# ---------- o pedido de confiança, com a coisa dela ----------
def pedido(E, q, m=None):
    """a frase própria do pedido de confiança de q (tipos segredo, recado e vinganca); '' para os outros tipos e sem a etapa. Dois pedidos abertos nunca dizem a mesma coisa"""
    tp = (m or {}).get('tipo'); eu = estado.eu(E)
    if not G.vale(E) or tp not in T.PEDIDOS or q not in E['gente']: return ''
    if T.PEDIDO_DE.get(q, ('',))[0] == tp and _do_save(E): return T.PEDIDO_DE[q][1]
    ab = sorted(k for k, x in ((_p(E, eu).get('marca') or {}).get('missoes') or {}).items() if isinstance(x, dict) and x.get('tipo') == tp); ab += [q] if q not in ab else []; usadas = set()
    for k in ab:                                            # na ordem do id: cada um fica com a primeira da lista dele que ninguém antes pegou
        L = list(T.PEDIDOS[tp]); estado.sorte_fixa(E, f'alma|pedido|{k}|{tp}').shuffle(L); f = next((x for x in L if x not in usadas), L[0]); usadas.add(f)
        if k == q: return f


# ---------- a conversa ----------
def conversas(E, pid): return ((_oc(E).get('alma/conv') or {}).get(pid) or [0, 0])[0]
def _conversa(E, eu, pid):
    """a conversa do dia (uma por dia, por pessoa): conta, e a primeira ensina o jeito de falar"""
    c = dict(_oc(E).get('alma/conv') or {}); n, d = c.get(pid) or (0, 0)
    if not _a(_p(E, pid)): return []
    return ([_poe('alma/conv', dict(c, **{pid: [n + 1, _hoje(E)]}))] if d != _hoje(E) else []) + _pagina(E, eu, pid, 'fala')


@G.em('fala.conta')
def _na_conta(E, pid, ouvinte, degrau, jeito):
    """tudo o que a área soma num pedido do personagem, com o teto de 6 para cima e para baixo; o segredo nunca aparece no texto"""
    if not ouvinte or pid != _eu(E): return []
    L = list(_L().na_conta(E, pid, ouvinte, degrau, jeito)); t = _toca(E, ouvinte); a = _oc(E).get('alma/apresenta')
    if t == 'quer': L.append((T.TOCA[t], 'você promete o que a pessoa quer'))
    elif t == 'teme' and jeito == 'duro': L.append((T.TOCA[t], 'aperta onde dói'))
    elif t == 'esconde': L.append((T.TOCA[t], 'usa o que sabe'))
    if a and a['a'] == ouvinte and _hoje(E) <= a['ate']: L.append((T.PAGA_PORTA, f"a apresentação de {_p(E, a['de']).get('nome', 'um amigo')}"))
    s = sum(n for n, _ in L); c = max(-T.FALA_TETO, min(T.FALA_TETO, s))
    return L + ([(c - s, 'o teto do que há entre as pessoas')] if c != s else [])


@G.em('fala.depois')
def _depois_da_fala(E, pid, ouvinte, ok, jeito):
    """a promessa nasce, o preço do que se tocou se paga, a apresentação se gasta, a conversa do dia conta"""
    import gente
    eu = _eu(E)
    if not eu or not ouvinte: return []
    if ouvinte == eu: _ap_s(E, _conversa(E, eu, pid), 'conversaram'); return []      # a gente do mundo que pede a ele
    if pid != eu: return []
    L = list(_L().falou(E, pid, ouvinte, ok, jeito)); t = _toca(E, ouvinte); p = _p(E, ouvinte); n = p['nome']; d = de(E, ouvinte); ef = _conversa(E, eu, ouvinte); oc = _oc(E); a = oc.get('alma/apresenta'); pr = oc.get(f'promessa/{ouvinte}')
    if a and a['a'] == ouvinte and _hoje(E) <= a['ate']: ef.append(_poe('alma/apresenta', None))
    if pr and pr.get('k') == 'quieto': ef.append(_poe(f'promessa/{ouvinte}', dict(pr, ult=_hoje(E))))
    if t and d and not (t == 'teme' and jeito != 'duro'):
        E['turno'].pop('alma_toca', None)
        if t == 'quer' and ok:
            r = dict(k=d['quer'], dia=_hoje(E), ate=_hoje(E) + _prazo(d['quer'])); c = (T.DESEJOS.get(d['quer']) or {}).get('cumpre', '').partition(':')[0]
            if c == 'bem': r['c'] = _remedios(E, ouvinte)
            if c == 'calado': r['c'] = len(_lacos_de(E, ouvinte, 'aprendiz'))
            ef.append(_poe(f'promessa/{ouvinte}', r)); L.append(f"Está prometido: {d['quer_t']}, até o Dia {r['ate']}.")
        elif t == 'teme' and ok:
            ef += gente.lembra(E, ouvinte, eu, 'apertou onde me dói', T.APERTA); L.append(f'{n} cede. E vai lembrar por onde você entrou.')
            if gente.afeto(E, ouvinte, eu)[1] >= T.APERTA_RANCOR: ef.append(_poe(f'alma/aperto/{ouvinte}', _hoje(E) + 7))
        elif t == 'esconde':
            u = (d['segredo'] or {}).get('usado', 0) + 1; ef += _muda(E, ouvinte, u=u) + gente.lembra(E, ouvinte, eu, 'usou contra mim o que sabia', T.USA_1)
            if u >= 2 and f'alma/pavio/{ouvinte}' not in oc: ef.append(_poe(f'alma/pavio/{ouvinte}', _hoje(E))); L.append(f'{n} não olha mais para você: olha para a porta.')
            else: L.append(f'{n} entendeu o que você não disse.')
    _ap_s(E, ef, 'o que a conversa deixou'); return L


# ---------- a luta: o medo, o medo vencido, quem não deixa ninguém para trás ----------
@G.em('ficha.gente')
def _na_ficha(E, p, F):
    a = _a(p)
    if p.get('papel') in T.PAPEIS['G']: F['farda'] = True
    if not a: return
    e = a.get('e') or {}; m = a.get('m') or []
    if m and (T.MEDOS.get(m[0]) or {}).get('luta'): F.update({'venceu': m[0]} if e.get('m') else {'teme': list(m)})
    if a.get('n') == 'para_tras': F['para_tras'] = True
    L = sorted(k for k, t in (p.get('lacos') or {}).items() if t in ('amigo', 'jurado', 'irmão', 'cônjuge'))
    if L and (F.get('teme')): F['amigos'] = L


def _do_fogo(S, o):
    import tabelas_feiticos as TF, tabelas as TT
    if str(o.get('bicho') or '').startswith('dragão'): return True
    w = o.get('arma') or {}
    return bool(isinstance(w, dict) and (w.get('queima') or (w.get('efeitos') or {}).get('brasa'))) or any((getattr(TF, 'ELEM', {}) or {}).get(k) == 'fogo' for k in o.get('feiticos') or ())


def medo_na_cena(S, f, k, alvo=None):
    """o gatilho do medo está nesta luta?"""
    import luta, tabelas_feiticos as TF
    I = luta.inimigos(S, f); tp = S.get('tempo') or ()
    if k == 'fogo': return any(x[2] == 'fogo' for x in f.get('filetes') or ()) or any(_do_fogo(S, o) for o in I)
    if k == 'escuro': return 'escuro' in tp or bool(S.get('masmorra'))
    if k == 'fechado': return bool(S.get('masmorra') or (S.get('lugar') or {}).get('sem_saida'))
    if k == 'agua': return 'água' in tp or 'agua' in tp
    if k == 'sangue': return bool(f.get('sangra') or f.get('feridas') or f.get('filetes')) or f['pv'] * 2 <= f['pvmax']
    if k == 'bicho': return any(o.get('bicho') == alvo for o in I)
    if k == 'mortos': return any(luta.tem(o, 'sem vida') for o in I)
    if k == 'magia': return any(o.get('feiticos') for o in I)
    if k == 'trovao': return 'chuva' in tp or any((getattr(TF, 'ELEM', {}) or {}).get(x) == 'raio' for o in I for x in o.get('feiticos') or ())
    if k == 'multidao': return len(I) >= 4
    if k == 'so': return len(luta.de_pe(S, f['lado'])) <= 1
    if k == 'gostar': return any(o['lado'] != f['lado'] and o['estado'] != 'pe' and o.get('agressor') == f['nome'] for o in S['L'])
    if k == 'farda': return any(o.get('farda') for o in I)
    return False


def _tem_quem_segure(S, f):
    """a resposta ao medo: o líder, ou um amigo dele, de pé, a até 2 casas"""
    import luta
    ld = luta.lider(S, f['lado']); am = set(f.get('amigos') or ()); return any(o is not f and luta.dist(o, f) <= T.AMIGO_CASAS and (o is ld or o.get('id') in am) for o in luta.de_pe(S, f['lado']))


@G.em('luta.fixo')
def _coragem(S, f, qual, w=None, alvo=None):
    if qual != 'coragem' or not (f.get('teme') or f.get('venceu') or f.get('para_tras')): return 0
    import luta
    v = 0; m = f.get('teme')
    if m and medo_na_cena(S, f, m[0], m[1] if len(m) > 1 else None) and not _tem_quem_segure(S, f):
        n = 1 + sum(1 for o in S['L'] if o is not f and o['lado'] == f['lado'] and (y := o.get('teme')) and medo_na_cena(S, o, y[0], y[1] if len(y) > 1 else None))
        if luta.lider(S, f['lado']) is f and any(o is not f and o['lado'] == f['lado'] for o in S['L']): n += 1      # o medo do líder já pesa em todos: conta como dividido
        v -= max(1, -T.MEDO_CORAGEM // n)                   # o medo que se divide pesa menos em cada um: metade em dois, um terço em três; os que já caíram também contam (é quando um cai que o outro testa a coragem)
    if f.get('venceu') and medo_na_cena(S, f, f['venceu']): v += T.VENCEU_CORAGEM
    if f.get('para_tras') and luta._caido_meu(S, f): v += T.PARA_TRAS_CORAGEM
    return v


# ---------- as missões, a venda, a morte, a herança ----------
@G.em('missao.trama')
def _trama(E, reg):
    q = (reg or {}).get('de'); t = motivo(E, q) if q in E['gente'] else ''; return [('alma', dict(k=de(E, q)['quer'], t=t))] if t else []


@G.em('missao.fim')
def _fim_da_missao(E, mid, pid, ja=()): return list(_L().missao_fim(E, mid, pid, ja))


@G.em('peca.vendida')
def _vendeu(E, pid, iid, lid):
    """a peça que alguém queria: se foi parar na mão dela, a promessa se cumpre na hora"""
    d = (E['itens']['itens'].get(iid) or {}).get('dono'); return _confere(E, d) if d in E['gente'] and pid == _eu(E) else []


@G.em('morte')
def _morreu(E, pid):
    """o segredo passa a quem o guardava; a dívida, a um parente; o que corria com ele acaba. Depois, o que ele deixa (os laços)"""
    p = _p(E, pid); a = _a(p); ef = []; oc = _oc(E); eu = _eu(E)
    if p.get('jogador'): return []
    if a:
        s = a.get('s') or []; e = a.get('e') or {}; d = a.get('d') or []; import gente
        com = s[1] if len(s) > 1 else None
        if com and _vivo(E, com) and not _p(E, com).get('jogador') and com not in _sabem(p) and e.get('s') != 'solto': b = copy.deepcopy(a); b['e'] = dict(e, w=list(e.get('w') or []) + [com]); ef += _grava(pid, b)
        if d and d[0] in T.COMPRA + ('remedio', 'semente') and e.get('d') != 'paga':
            h = next((x for x in sorted(gente.parentes(E, pid)) if _vivo(E, x) and not _p(E, x).get('jogador') and not crianca(_p(E, x)) and _a(_p(E, x)) and not de(E, x).get('deve')), None)
            if h:
                b = _ja(E, h); b['d'] = list(d); b['e'] = {k: v for k, v in dict(b.get('e') or {}, d=e.get('d')).items() if v}; ef += _grava(h, b)
                if pid in (oc.get('alma/papeis') or []): ef.append(_poe('alma/papeis', sorted(set(oc['alma/papeis']) - {pid} | {h})))
    for c in [f'promessa/{pid}', f'paga/{pid}'] + [f'alma/{x}/{pid}' for x in ('pavio', 'parcela', 'vem', 'cala', 'fiado', 'some', 'tranca', 'nega', 'aperto', 'fecha')]:
        if c in oc and not (c.startswith('promessa/') and (oc[c] or {}).get('k') == 'conserto'): ef.append(_poe(c, None))
    for c in [x for x in oc if x.startswith('alma/cofre/') and oc[x]['com'] == pid]: ef += _devolve_ef(E, c[11:])
    for c in [x for x in oc if x.startswith('novelo/') and pid in (oc[x].get('pids') or ())]: ef.append(_poe(c, None))
    _ap_s(E, ef, 'o que passa de quem morreu'); return list(_L().morto(E, pid)) if eu else []


@G.em('heranca')
def _herda(E, morto, h):
    """o herdeiro recebe os papéis, as promessas, as pagas e o que estava guardado; e o que há entre as pessoas (os laços)"""
    ef = list(_L().herda_ef(E, morto, h)); oc = _oc(E)
    for k in oc.get('alma/papeis') or []:
        if (_a(_p(E, k)).get('e') or {}).get('d') == morto: ef += _muda(E, k, ef, d=h) if k != h else _muda(E, k, ef, d='paga')
    for c, r in list(oc.items()):
        if c.startswith(('paga/', 'alma/fiado/', 'alma/cofre/')) and isinstance(r, dict) and r.get('de') == morto: ef.append(_poe(c, None if c.endswith('/' + h) else dict(r, de=h)))
    return ef


# ---------- o dia ----------
def _confere(E, pid):
    """o desejo desta pessoa, prometido ou sabido pelo personagem, aconteceu? Quem prometeu, ou a ajudou neste mês, recebe a paga; senão, ela só o tem"""
    import gente
    eu = _eu(E); c = f'promessa/{pid}'; pr = _oc(E).get(c); pr = pr if (pr or {}).get('k') != 'conserto' else None; p = _p(E, pid); a = _a(p)
    if not eu or not a or not _vivo(E, pid): return []
    if (a.get('e') or {}).get('q'):
        if not pr: return []
        _ap(E, [_poe(c, None)], f"{p['nome']} já tem o que queria", onde=p['lugar']); return [f"{p['nome']} já tem o que queria, e não foi por você"]
    if pr and pr.get('k') != (a.get('q') or [None])[0]: _ap(E, [_poe(c, None)], f"{p['nome']} já não quer aquilo", onde=p['lugar']); return [f"{p['nome']} já não quer o que você lhe prometeu"]
    if pr and T.DESEJOS.get(pr['k'], {}).get('cumpre') == 'junta' and not pr.get('j') and _vivo(E, _alvo(E, pid)) and _p(E, _alvo(E, pid)).get('lugar') == p['lugar']: pr = dict(pr, j=_hoje(E)); _ap_s(E, [_poe(c, pr)], 'estão no mesmo lugar')
    if cumpriu(E, pid, pr):
        if pr or any(m.get('de') == eu and m['peso'] > 0 and _hoje(E) - m['dia'] <= T.PROMESSA for m in p.get('memoria') or []):
            ef = paga_ef(E, pid); _ap(E, ef + _cobra_desejo(E, pid) + (gente.lembra(E, pid, eu, 'me deu o que eu mais queria', 2) if ef else []), f"{p['nome']} tem o que queria, pela mão de {_p(E, eu)['nome']}", quem=(eu, pid), onde=p['lugar']); return [f"{p['nome']} tem o que queria, e sabe por quem"] if ef else []
        _ap_s(E, _muda(E, pid, q='feito', r=0) + _cobra_desejo(E, pid), 'um desejo se cumpriu'); return []
    if pr and pr['ate'] < _hoje(E):
        ef = _L().farpa_ef(E, pid, 'palavra', -T.PROMESSA_FURA) or gente.lembra(E, pid, eu, 'faltou com a palavra', T.PROMESSA_FURA); _ap(E, ef + [_poe(c, None)], f"{_p(E, eu)['nome']} faltou com a palavra a {p['nome']}", quem=(eu, pid), onde=p['lugar']); return [f"venceu o que você prometeu a {p['nome']}"]
    return []


def _v_promessa(E, pid, r, eu): return _confere(E, pid) if (r or {}).get('k') != 'conserto' else []


def _v_pavio(E, pid, r, eu):
    """25 em 100 por semana: foge, queima a prova, ou conta ele mesmo na praça com o nome de quem apertava"""
    d = _hoje(E) - r; s = de(E, pid).get('segredo'); n = _p(E, pid)['nome']; c = _poe(f'alma/pavio/{pid}', None)
    if not s or s['solto'] or s['guardado']: _ap_s(E, [c], 'o pavio apagou'); return []
    if d <= 0 or d % 7 or (rs := _r(E, 'pavio', pid)).random() >= T.PAVIO: return []
    q = rs.choice(('foge', 'queima', 'praca')); f = _foge_ef(E, pid) if q == 'foge' else []
    if f: _ap(E, f + [c], f'{n} foi embora de noite', onde=_p(E, pid)['lugar']); return [f'a casa de {n} amanheceu vazia']
    if q == 'praca': _ap(E, sai_ef(E, pid) + (_fama_ef(E, eu, T.PAVIO_FAMA) if eu else []), f"(segredo do Mestre) {n} contou tudo na praça", tipo='mestre'); return [f'{n} contou tudo na praça, e disse quem o apertava']
    _ap_s(E, _muda(E, pid, s='guardado') + [c], f'{n} queimou a prova'); return [f'houve um fogo pequeno no quintal de {n}, e ninguém perguntou']


def _v_parcela(E, pid, r, eu):
    if _hoje(E) < r['dia'] or not eu: return []
    v = min(r['m'], r['falta'], _p(E, pid).get('moedas') or 0); f = r['falta'] - v; z = r['vezes'] + (v < 1); fim = f <= 0 or z >= T.PARCELA_VEZES; n = _p(E, pid)['nome']; c = f'alma/parcela/{pid}'
    ef = ([['pessoa', pid, 'moedas', 'soma', -v], ['pessoa', eu, 'moedas', 'soma', v]] if v > 0 else []) + [_poe(c, None if fim else dict(r, falta=f, vezes=z, dia=_hoje(E) + 7))]
    if fim: ef += _muda(E, pid, d='paga') + [_poe('alma/papeis', [x for x in _oc(E).get('alma/papeis') or [] if x != pid] or None)]
    _ap(E, ef, f'{n} paga {v} de prata do papel' if v else f'{n} não tem o que pagar esta semana', quem=(eu, pid), onde=_p(E, pid)['lugar']); return [f"{n} acabou de pagar o papel" if f <= 0 else f'{n} não tem mais de onde tirar: o papel morreu'] if fim else []


def _v_vem(E, pid, r, eu):
    """quem vinha atrás do que ela escondia chega. Com o personagem por perto, é pergunta; longe, ela paga ou foge"""
    if _hoje(E) < r['dia']: return []
    import gente
    c = f'alma/vem/{pid}'; p = _p(E, pid); n = p['nome']; rs = _r(E, 'vem', pid); v = rs.randint(*T.VEM_PRATA); lid = p['lugar']; perto = eu and pid not in (eu,) and estado.onde(E, eu) == lid
    if r['k'] == 'guarda':
        if perto and (sabe_parte(E, eu, pid, 'esconde') or pistas(E, eu, pid)) and (g := _guarda(E, lid, (pid,))):
            if _L()._caixa(E, g, 'guarda14', T.VEM['guarda'].format(n=n), {'a': 'digo o que sei', 'b': 'não sei de nada'}, 'b', motivo='o que saiu', mais=[_poe(c, None)], quem=pid) is None and _hoje(E) - r['dia'] < 14: return []
        if c in _oc(E): _ap_s(E, [_poe(c, None)], 'a guarda perguntou')
        return []
    if perto:
        am = next((x for x in sorted(_aqui(E, lid)) if x != pid and _L()._papel_favor(E, x) in ('palheiro', 'leito_calado') and gente.degrau(E, x, eu)[0] in ('amigo', 'amigo do peito')), None)
        op = {'a': f'pago eu ({v} de prata)'} | ({'b': f"escondo, com {_p(E, am)['nome']}"} if am else {}) | {'c': 'digo onde dorme', 'd': 'não é comigo'}
        if (_p(E, eu).get('moedas') or 0) < v: op.pop('a')
        if _L()._caixa(E, pid, 'vem', T.VEM[r['k']].format(n=n) + f': {v} de prata, ou a pessoa', op, 'd', prazo=5, motivo='o que saiu', custos={'a': [['pessoa', eu, 'moedas', 'soma', -v], ['estoque', lid, 'prata', 'soma', v]]} if 'a' in op else None, mais=[_poe(c, None)], n=v, amigo=am): return []
        if _hoje(E) - r['dia'] < 14: return []
    _so_vem(E, pid, v); return []


def _so_vem(E, pid, v):
    """ninguém se meteu: paga do que tem, ou foge; quem manda no lugar entrega metade da bolsa"""
    p = _p(E, pid); b = p.get('moedas') or 0; c = [_poe(f'alma/vem/{pid}', None)] if f'alma/vem/{pid}' in _oc(E) else []; f = [] if b >= v else _foge_ef(E, pid); w = v if b >= v else 0 if f else b // 2
    _ap_s(E, c + f + ([['pessoa', pid, 'moedas', 'soma', -w], ['estoque', p['lugar'], 'prata', 'soma', w]] if w > 0 else []), f"{p['nome']} " + ('foge de quem chegou' if f else 'paga quem chegou'))


def l_vem(E, pid, letra, r):
    import gente
    eu = _eu(E); p = _p(E, pid); n = p['nome']; lid = p['lugar']
    if letra == 'a': _ap(E, gente.lembra(E, pid, eu, 'pagou quem me caçava', 4) + (_L().grato_ef(E, pid, 2, 'pagou quem me caçava') or []), f'quem cobrava {n} foi embora pago', quem=(eu, pid), onde=lid)
    elif letra == 'b':
        am = r.get('amigo'); _ap(E, gente.lembra(E, pid, eu, 'me escondeu', 3) + (gente.lembra(E, am, eu, 'pôs perigo debaixo do meu teto', -1) if _vivo(E, am) else []) + _sai_por_ef(E, pid, 7), f'{n} passa uma semana debaixo de palha', quem=(eu, pid), onde=lid)
    elif letra == 'c': g = _guarda(E, lid, (pid,)); _ap(E, gente.lembra(E, pid, eu, 'me entregou', T.ENTREGA[0]) + (gente.lembra(E, g, eu, 'disse onde procurar', T.ENTREGA[1]) if g else []) + _foge_ef(E, pid), f'acharam {n}', quem=(eu, pid), onde=lid)
    else: _ap(E, gente.lembra(E, pid, eu, 'viu, e não se meteu', -1), f'{n} se arranjou sozinho', quem=(eu, pid), onde=lid); _so_vem(E, pid, r.get('n') or T.VEM_PRATA[0])


def l_guarda14(E, g, letra, r):
    import gente
    eu = _eu(E); q = r.get('quem')
    if letra == 'a': ef = gente.lembra(E, g, eu, 'disse o que sabia', 1) + (gente.lembra(E, q, eu, 'falou de mim à guarda', -3) if _vivo(E, q) else [])
    else: ef = gente.lembra(E, g, eu, 'calou o que sabia', -2)
    _ap(E, ef, 'a guarda ouviu o que havia para ouvir' if letra == 'a' else 'a guarda foi embora sem resposta', quem=(eu, g), onde=_p(E, g)['lugar'])


def _v_cala(E, pid, r, eu):
    s = de(E, pid).get('segredo'); c = [_poe(f'alma/cala/{pid}', None)]
    if not s or s['solto'] or not eu or r.get('k', s['k']) != s['k']: _ap_s(E, c, 'já não há o que calar'); return []
    if r.get('pago') or _hoje(E) - r['dia'] < T.CALA_DIAS: return []
    hoje = _hoje(E); rende = f'paga/{pid}' not in _oc(E) and sum(1 for c_, x in _oc(E).items() if c_.startswith('alma/cala/') and isinstance(x, dict) and hoje - (x.get('rendeu') or -99) < T.CALA_DIAS) < T.CALA_PAGAS
    c = [_poe(f'alma/cala/{pid}', dict(r, k=s['k'], pago=True, **({'rendeu': hoje} if rende else {})))]      # um segredo calado rende uma vez: a marca fica enquanto o segredo for o mesmo
    import gente
    n = _p(E, pid)['nome']; _ap(E, c + gente.lembra(E, pid, eu, 'sabia, e não contou', s['peso'] + 1) + ([_poe(f'paga/{pid}', dict(k='segredo', de=eu, dia=hoje))] if rende else []), f"{_p(E, eu)['nome']} calou, e {n} reparou", quem=(eu, pid), onde=_p(E, pid)['lugar'])
    return [f'{n} esperou {T.CALA_DIAS} dias que você contasse, e você não contou']


def _v_fiado(E, pid, r, eu):
    if _hoje(E) < r['ate'] or not eu: return []
    n = r['n']; c = [_poe(f'alma/fiado/{pid}', None)]; tem = (_p(E, eu).get('moedas') or 0) >= n
    _L()._caixa(E, pid, 'fiado', f'os {n} de prata que adiantou', ({'a': f'pago ({n} de prata)'} if tem else {}) | {'b': 'não pago'}, 'b', prazo=7, motivo='o fiado', custos={'a': [['pessoa', eu, 'moedas', 'soma', -n], ['pessoa', pid, 'moedas', 'soma', n]]} if tem else None, mais=c); return []


def l_fiado(E, pid, letra, r):
    import gente
    eu = _eu(E); _ap(E, gente.lembra(E, pid, eu, 'pagou o fiado no dia', 1) if letra == 'a' else _L().farpa_ef(E, pid, 'palavra', 3) or gente.lembra(E, pid, eu, 'não pagou o que eu adiantei', -3), f"o fiado com {_p(E, pid)['nome']}", quem=(eu, pid), onde=_p(E, pid)['lugar'])


def _v_aperto(E, pid, r, eu):
    """quem foi apertado onde dói, e já queria mal, aperta de volta: onde dói no personagem"""
    if _hoje(E) < r or not eu or estado.onde(E, eu) != _p(E, pid)['lugar']: return []
    import gente
    n = _r(E, 'aperto', pid).randint(*T.APERTO_PRATA); am = next((k for k in _aqui(E, _p(E, pid)['lugar']) if k != pid and gente.degrau(E, k, eu)[0] in ('amigo', 'amigo do peito')), None); tem = (_p(E, eu).get('moedas') or 0) >= n
    _L()._caixa(E, pid, 'aperto', f'{n} de prata, ou ' + (f"vai falar com {_p(E, am)['nome']} de você" if am else 'vai falar de você na praça'), ({'a': f'pago ({n} de prata)'} if tem else {}) | {'b': 'que fale'}, 'b', prazo=7, motivo='aperta onde dói, como você fez',
                custos={'a': [['pessoa', eu, 'moedas', 'soma', -n], ['pessoa', pid, 'moedas', 'soma', n]]} if tem else None, mais=[_poe(f'alma/aperto/{pid}', None)], amigo=am); return []


def l_aperto(E, pid, letra, r):
    import gente
    eu = _eu(E); am = r.get('amigo'); n = _p(E, pid)['nome']
    if letra == 'a': _ap(E, [['pessoa', pid, f'afeto.{eu}', 'soma', dict(a=0, r=-min(8, gente.afeto(E, pid, eu)[1]))]] if gente.afeto(E, pid, eu)[1] > 0 else [], f'{n} guarda a prata e não agradece', quem=(eu, pid)); return
    _ap(E, gente.lembra(E, am, eu, f'soube por {n} como ele consegue as coisas', -2) if _vivo(E, am) else _fama_ef(E, eu, -1), f'{n} falou', quem=(eu, pid), onde=_p(E, pid)['lugar'])


def _v_cofre(E, iid, r, eu):
    if _hoje(E) <= r['ate']: return []
    nome = (E['itens']['itens'].get(iid) or {}).get('nome', 'a peça'); q = _p(E, r['com']).get('nome', 'quem a guardava'); _ap(E, _devolve_ef(E, iid), f'{q} devolve {nome}', quem=(r['com'],)); return [f'{q} devolveu {nome}: o prazo acabou']


def _v_some(E, pid, r, eu):
    if _hoje(E) < r: return []
    m = (_p(E, pid).get('marca') or {}).get('some'); _ap_s(E, [_poe(f'alma/some/{pid}', None)] + ([['pessoa', pid, 'marca.some', 'poe', None]] if isinstance(m, dict) and m.get('alma') else []), f"{_p(E, pid)['nome']} abre a porta de novo"); return []


def _v_prazo(c):
    def f(E, x, r, eu):
        if _hoje(E) > r: _ap_s(E, [_poe(f'alma/{c}/{x}', None)], 'um prazo acabou')
        return []
    return f


TODO_DIA = {'promessa': _v_promessa, 'alma/pavio': _v_pavio, 'alma/parcela': _v_parcela, 'alma/vem': _v_vem, 'alma/cala': _v_cala, 'alma/fiado': _v_fiado, 'alma/aperto': _v_aperto, 'alma/cofre': _v_cofre, 'alma/some': _v_some,
            'alma/tranca': _v_prazo('tranca'), 'alma/nega': _v_prazo('nega'), 'alma/fecha': _v_prazo('fecha'), 'novelo': lambda E, lid, r, eu: _novelo_anda(E, lid) or []}


def virada(E):
    """uma vez por dia: batiza quem chegou ou nasceu; os laços; as bocas; e o que corre com cada alma"""
    if not G.vale(E): return
    novos = {}
    for lid in sorted({E['gente'][k].get('lugar') for k in gente_viva(E) if not _a(E['gente'][k])} - {None}): novos.update({k: a for k, a in batiza(E, lid).items() if not _a(_p(E, k))})
    _ap_s(E, [f for k, a in novos.items() for f in _grava(k, a)], 'uma alma nova')
    _L().virada(E); import boca; boca.virada(E)
    _parte(E); eu = _eu(E); L = []; hoje = _hoje(E)
    for c in sorted(x for x in _oc(E) if x.startswith(('promessa/', 'novelo/', 'alma/'))):
        a, _, x = c.rpartition('/'); f = TODO_DIA.get(a); r = _oc(E).get(c)
        if not f or r is None: continue
        if a not in ('novelo', 'alma/cofre') and not _vivo(E, x): _ap_s(E, [_poe(c, None)], 'já não está entre os vivos'); continue
        try: L += f(E, x, r, eu) or []
        except SystemExit: continue                         # o que hoje não cabe (alguém fora, um lugar que mudou) fica para amanhã
    if eu:
        if (a := _oc(E).get('alma/apresenta')) and hoje > a['ate']: _ap_s(E, [_poe('alma/apresenta', None)], 'a apresentação esfriou')
        if (hoje - 1) % 7 == 3:                             # o desejo que ele leu, e ajudou sem prometer
            livro = (_p(E, eu).get('marca') or {}).get('caderno') or {}
            for k in sorted(x[6:-5] for x in livro if x.startswith('gente/') and x.endswith('@quer')):
                if k in E['gente'] and f'promessa/{k}' not in _oc(E): L += _confere(E, k)
        _um_sinal(E, eu)
        for t in L[:1]: _ap_s(E, _L()._linha(E, t), 'o que a mesa diz hoje')


def _parte(E):
    """(o arquivo do Mestre, CHAMADO) quem guarda o segredo reservado, um por estação, quando a conta de lá passa do número"""
    c = _sm().get('CHAMADO') or {}; oc = _oc(E); n = oc.get(c.get('conta')); n = n.get('n', 0) if isinstance(n, dict) else n
    if not isinstance(n, (int, float)) or n <= c['acima'] or c.get('onde') not in E['lugares'] or _hoje(E) - (oc.get('alma/partiu') or -999) < c['cada']: return
    L = [k for k in gente_viva(E) if (_a(_p(E, k)).get('s') or [None])[0] == reservado() and not estado.fora(E, k) and k not in _intocaveis(E)]
    if not L: return
    import noticias
    k = _r(E, 'parte').choice(L); p = _p(E, k); ef = [['pessoa', k, 'marca.some', 'poe', dict(onde=c['onde'], alma=2)], _poe('alma/partiu', _hoje(E))]; _ap_s(E, ef + noticias.nova(E, p['lugar'], f"{p['nome']} saiu antes de clarear, sem dizer aonde, e deixou a porta aberta", 2, ('alma',), ja=ef), 'um deles partiu')


def _um_sinal(E, eu):
    """o primeiro da fila da área (o 3º dia depois da entrada): um gesto de alguém daqui, sem comentário"""
    if 'sinal' in (_oc(E).get('alma/passos') or []) or _L()._fila(E): return
    L = [k for k in _aqui(E, estado.onde(E, eu)) if _a(_p(E, k))]
    if not L or not (ef := _L()._passo(E, 'sinal', dict(T.CALENDARIO)['sinal'])): return
    k = _r(E, 'sinal').choice(L); _ap_s(E, ef + _L()._linha(E, f"{_p(E, k)['nome']} {sinal_t(E, k)}"), 'o primeiro sinal')


# ---------- a tela ----------
def mesa(E):
    if not G.vale(E): return []
    out = []
    for t in _L().mesa(E)[:1]:
        while len(t.encode()) > T.MESA_BYTES: t = t[:-2].rsplit(' ', 1)[0] + '…'
        out.append(t)
    return out


def so_mestre(E): return []                                 # a alma sai por comando (`cena`, `ver`): zero bytes na MESA


def _alma_linha(E, pid):
    d = de(E, pid)
    if not d: return ''
    s = d['segredo']; x = d['deve']; L = [f"quer {d['quer_t']}" + (' (já tem)' if d['feito'] else f" (passo {d['passo']})" if d['passo'] else ''), f"teme {d['teme_t']}" + (' (venceu)' if d['venceu'] else ''), f"nunca {d['nunca_t']}"]
    if s: L.append(f"ESCONDE [{s['k']}, peso {s['peso']}]: {s['t']}" + (' (já saiu)' if s['solto'] else ' (sem prova)' if s['guardado'] else '') + (f" (sabem: {', '.join(_p(E, y).get('nome', y) for y in s['sabe'])})" if s['sabe'] else ''))
    if x: L.append(f"deve {x['o_que']}" + (f" a {nm(E, x['a'])}" if x.get('a') else ''))
    return '; '.join(L)


@G.em('gente.ver')
def _no_ver(E, pid):
    if _p(E, pid).get('jogador'): return []
    t = _alma_linha(E, pid); return ([f'A ALMA: {t}'] if t else []) + list(_L().ver(E, pid))[:2]


def _frase(E, pid, mente=False):
    a = _a(_p(E, pid)); r = T.FALAS.get(a.get('f')) or {}; return r.get('mente', '') if mente else _molde(E, r.get('frase', ''), nome=_p(E, pid)['nome'])


# ---------- os comandos do Mestre ----------
def m_cena(E, eu, pos, op):
    """antes da cena: até 6 pessoas daqui"""
    if pos: sys.exit('uso: cena. Nada mudou.')
    if not eu: sys.exit('não há personagem vivo: a cena é a de quem está nela. Nada mudou.')
    import gente
    lid = estado.onde(E, eu); L = [k for k in gente_viva(E, _p(E, eu).get('lugar')) if _a(_p(E, k)) and estado.onde(E, k) == lid]; oc = _oc(E); nv = {x for n in novelos(E, lid) for x in n['papeis'].values()}; cp = set(gente.companheiros(E, eu))
    livro = str(sorted(((_p(E, eu).get('marca') or {}).get('caderno') or {}))); L.sort(key=lambda k: (-(k in cp) * 4 - (f'promessa/{k}' in oc or f'paga/{k}' in oc) * 3 - bool(_L().farpas(E, k)) * 3 - (f'gente/{k}@' in livro) * 2 - (k in nv), -len(_p(E, k).get('memoria') or []), k)); L = L[:6]
    if not L: return 'Ninguém com alma escrita aqui.'
    out = [f'SÓ O MESTRE. Quem pode estar em cena {estado.em(E, lid)}:']
    for k in L:
        d = de(E, k); x = next((c for o in L if o != k and (c := _L().choque(E, k, o))), ''); out.append(f"- {_p(E, k)['nome']} ({k}): fala: {d['fala']['t']}; diz {_frase(E, k)} · quer {d['quer_t'] if not d['feito'] else 'nada: já tem'} · nunca {d['nunca_t']}" + (f' · {x}' if x else ''))
    return '\n'.join(out)


def m_ver(E, eu, pos, op):
    if len(pos) != 1: sys.exit('uso: ver PESSOA. Nada mudou.')
    pid = pos[0]; p = _quem(E, pid); d = de(E, pid); s = d['segredo']; oc = _oc(E); L = [f"SÓ O MESTRE. {p['nome']}: {_alma_linha(E, pid)}.", f"Fala: {d['fala']['t']}; diz {_frase(E, pid)}; quando mente: {_frase(E, pid, True)}"]
    r = T.LIMITES.get(d['nunca']); m = T.MEDOS.get(d['teme'])
    if r: L.append(_g(p, f"O limite: nunca {r['t']}; a exceção: {r['menos']}; {r['conta']}"))
    if m: x = {k: nm(E, d['teme_alvo'], k) for k in ('parente', 'bicho')}; L.append(_g(p, f"O medo: {_molde(E, m['gatilho'], **x)}; fora da luta: {_molde(E, m['fora'], **x)}; vence quando {_molde(E, m['vence'], **x)}"))
    if s and segredos().get(s['k']): L.append(f"A prova: {segredos()[s['k']]['prova']}; o sinal que se vê: {sinal_t(E, pid)}" + (' (e o sinal ENGANA)' if familia_do_sinal(E, pid) != s['familia'] else ''))
    if d['guarda']: L.append('Guarda de outros: ' + '; '.join(f"{_p(E, g['de'])['nome']}: {g['t']}" for g in d['guarda']))
    if d['novelo'] and (n := next((x for x in novelos(E, p['lugar']) if x['k'] == d['novelo'][0]), None)): L.append(f"No novelo {n['k']}: {n['rua']}" + (f" (na rua, passo {n['passo']})" if n['passo'] is not None else ''))
    L += list(_L().ver(E, pid)); c = [f"{x[: -len(pid) - 1]}: {oc[x]}" for x in sorted(oc) if x.endswith('/' + pid) and x.startswith(('promessa/', 'paga/', 'alma/'))]
    return '\n'.join(L + (['Corre: ' + ' · '.join(c)] if c else []))


def m_cumpre(E, eu, pos, op):
    import gente
    if len(pos) not in (2, 3) or (len(pos) == 3 and pos[1] not in ('medo', 'saida')): sys.exit('uso: cumpre PESSOA [medo|saida] "como foi". Nada mudou.')
    pid = pos[0]; p = _quem(E, pid); n = p['nome']; como = pos[-1]
    if len(pos) == 2 and como in ('medo', 'saida'): sys.exit(f'diga como foi: `alma.py cumpre {pid} {como} "como foi"`. Nada mudou.')
    if len(pos) == 3 and pos[1] == 'saida': return _L().saida(E, eu, pid, como)
    d = de(E, pid)
    if len(pos) == 3:
        if d['venceu']: sys.exit(f'{n} já venceu esse medo. Nada mudou.')
        r = T.MEDOS.get(d['teme']) or sys.exit(f'o medo de {n} não é dos que se vencem. Nada mudou.'); _ap(E, _muda(E, pid, m='vencido') + (_pagina(E, eu, pid, 'teme') + gente.lembra(E, pid, eu, 'estava comigo quando passou', 2) if eu else []), f'{n} vence o medo: {como}', quem=(eu, pid), onde=p['lugar'])
        return f"{n} venceu o medo ({d['teme_t']})." + (' Na luta, diante daquilo: coragem +2.' if r['luta'] else '')
    if d['feito']: sys.exit(f'{n} já tem o que queria. Nada mudou.')
    c = (T.DESEJOS.get(d['quer']) or {}).get('cumpre', 'cena').partition(':')[0]
    if c not in ('cena', 'bem', 'sabe', 'laco', 'some', 'deixa'): sys.exit(f"o desejo de {n} o mundo mede sozinho ({d['quer_t']}): quando acontecer, a virada do dia o vê. Nada mudou.")
    ef = paga_ef(E, pid)
    if not ef: sys.exit(f'{n} já lhe deve uma paga: antes, `alma.py recebe {pid}`. Nada mudou.')
    _ap(E, ef + gente.lembra(E, pid, eu, 'me deu o que eu mais queria', 2), f'{n} tem o que queria: {como}', quem=(eu, pid), onde=p['lugar']); k = _oc(E)[f'paga/{pid}']['k']; return f"{n} tem o que queria. Deve uma paga: {_g(p, PAGA_DIZ[k])} (`alma.py recebe {pid}`)."


def m_cruza(E, eu, pos, op):
    if len(pos) not in (2, 3) or (len(pos) == 3 and pos[2] not in ('visto', 'quebrou')): sys.exit('uso: cruza PESSOA "o pedido, ou o ato" [visto|quebrou]. Nada mudou.')
    pid = pos[0]; p = _quem(E, pid); n = p['nome']; d = de(E, pid); r = T.LIMITES.get(d['nunca'])
    if not r: sys.exit(f'o limite de {n} é um texto do Mestre: `alma.py ver {pid}`. Nada mudou.')
    if len(pos) == 3 and pos[2] == 'visto':
        import gente
        ef = _L().cruzou_ef(E, pid); ef += gente.lembra(E, pid, eu, f"fez o que eu nunca faço: {pos[1]}", T.CRUZA_VISTO) + _pagina(E, eu, pid, 'nunca'); _ap(E, ef, f"{n} viu {_p(E, eu)['nome']} cruzar o limite: {pos[1]}", quem=(eu, pid), onde=p['lugar']); return f'{n} viu. Não diz nada na hora. (−3; o amigo do peito se afasta.)'
    if len(pos) == 3:                                       # ela mesma quebrou o próprio limite: muda de alma
        if d['nunca'] != 'matar': sys.exit(f'{n} pode ter falhado, mas só quem nunca matou muda de alma por isso. Nada mudou.')
        P = _Praca(E); P.novo = {}; rs = _r(E, 'quebrou', pid); q = rs.choice([k for k, x in T.DESEJOS.items() if k not in T.DE_AMOR and k != d['quer'] and pode(P, pid, x['quem'])] or ['quieto']); m = rs.choice([k for k, x in T.MEDOS.items() if x['luta'] and k not in T.MEDO_ALVO and k != d['teme'] and pode(P, pid, x['quem'])] or ['sangue'])
        ef = desejo_ef(E, pid, q); a = _ja(E, pid, ef); a['m'] = [m, None]; a['e'] = {k: v for k, v in (a.get('e') or {}).items() if k != 'm'}
        if not a['e']: a.pop('e')
        _ap_s(E, _grava(pid, a), f'{n} matou, e mudou: {pos[1]}'); d = de(E, pid); return f"SÓ O MESTRE. {n} já não é a mesma pessoa: agora quer {d['quer_t']}, e teme {d['teme_t']}."
    _ap(E, _pagina(E, eu, pid, 'nunca'), f'{n} diz não: {pos[1]}', quem=(eu, pid), onde=p['lugar']) if eu else None
    return _g(p, f"SÓ O MESTRE. {n} nunca {r['t']}. A cena para aqui: o pedido não rola. A razão, no jeito de falar da pessoa ({d['fala']['t']}; diz {_frase(E, pid)}). A exceção: {r['menos']}. O que isso rende: {r['conta']}. (Se o personagem cruzar o limite na frente dela: `alma.py cruza {pid} \"...\" visto`.)")


def m_diz(E, eu, pos, op):
    if not pos or len(pos) > 2 or pos[1:] not in ([], ['mentira']): sys.exit('uso: diz PESSOA [mentira]. Nada mudou.')
    pid = pos[0]; p = _quem(E, pid); n = p['nome']; d = de(E, pid)
    if len(pos) == 1:
        if eu: _ap_s(E, _conversa(E, eu, pid), f'conversa com {n}')
        return f"SÓ O MESTRE. {n}: {d['fala']['t']}. {_frase(E, pid)}"
    c = conversas(E, pid)
    if c < T.CONVERSAS_MENTE: return f'SÓ O MESTRE. {n} mente, e o jogador ainda não tem como notar ({estado.tantos(c, "conversa")} de {T.CONVERSAS_MENTE}): fale no jeito de sempre ({d["fala"]["t"]}).'
    return f"SÓ O MESTRE. {n} mente, e o jeito quebra, sem comentário: em vez de \"{d['fala']['t']}\", {_frase(E, pid, True)}."


def m_novelo(E, eu, pos, op):
    import gente
    if not pos or pos[0] not in E['lugares']: sys.exit('uso: novelo LUGAR [a|b|c "como foi" | ajuda PESSOA] (o lugar pelo id). Nada mudou.')
    lid = pos[0]; Ns = novelos(E, lid); r = _oc(E).get(f'novelo/{lid}')
    if len(pos) == 1:
        if not Ns: return f"Não há novelo {estado.em(E, lid)}."
        return 'SÓ O MESTRE.\n' + '\n'.join(f"- {n['k']}" + (f" (NA RUA, passo {n['passo']}: {T.NOVELO_PASSOS[n['passo']] or 'começou'})" if n['passo'] is not None else ' (ainda não foi à rua)') + f": {n['rua']}. " + ' · '.join(f"{x} {_p(E, k)['nome']} ({k})" for x, k in sorted(n['papeis'].items())) + f". Os fins: a) {_p(E, n['papeis']['B'])['nome']} vai embora; b) {_p(E, n['papeis']['A'])['nome']} vai; c) {_nomes(E, T.NOVELOS[k_]['terceiro'], n['papeis'])}." for n in Ns for k_ in [n['k']])
    N = next((n for n in Ns if n['passo'] is not None), None) or (Ns[0] if Ns else sys.exit(f'não há novelo {estado.em(E, lid)}. Nada mudou.')); A, B, C = (N['papeis'][x] for x in 'ABC'); nome = lambda k: _p(E, k)['nome']
    if not eu: sys.exit('não há personagem vivo. Nada mudou.')
    if pos[1] == 'ajuda' and len(pos) == 3:
        k = pos[2]
        if k not in (A, B): sys.exit(f'quem puxa o fio são {nome(A)} ({A}) e {nome(B)} ({B}). Nada mudou.')
        o = B if k == A else A; _ap(E, gente.lembra(E, k, eu, 'ficou do meu lado', 1) + gente.lembra(E, o, eu, f'anda com {nome(k)}', -1) + [_poe(f'alma/fecha/{o}', _hoje(E) + T.NOVELO_FECHA)] + novelo_ef(E, lid, 0), f"{_p(E, eu)['nome']} é visto do lado de {nome(k)}", quem=(eu, k), onde=lid)
        return f'{nome(k)} ganhou companhia (+1). {nome(o)} viu (−1), e por {T.NOVELO_FECHA} dias não lhe faz favor.'
    if pos[1] not in ('a', 'b', 'c') or len(pos) != 3: sys.exit('uso: novelo LUGAR [a|b|c "como foi" | ajuda PESSOA]. Nada mudou.')
    f = pos[1]; fim = [_poe(f'alma/novelo_fim/{lid}', (_oc(E).get(f'alma/novelo_fim/{lid}') or []) + [N['k']])] + ([_poe(f'novelo/{lid}', None)] if r else [])
    if f == 'c': ef = gente.lembra(E, A, eu, 'desfez o que me prendia', 2) + gente.lembra(E, B, eu, 'desfez o que me prendia', 2) + gente.lembra(E, C, eu, 'fez o que ninguém fazia', 1); t = f"Os três ficam. O custo, agora, pelo script de cada coisa: {_nomes(E, T.NOVELOS[N['k']]['terceiro'], N['papeis'])}."
    else:
        v, q = (B, A) if f == 'a' else (A, B); s = _foge_ef(E, v)
        if not s: sys.exit(f'{nome(v)} não tem como ir embora agora (quem manda no lugar, quem anda com o personagem e quem já está fora não vão). Nada mudou.')
        ef = s + gente.lembra(E, q, eu, 'me deixou com a rua', 2) + gente.lembra(E, v, eu, 'escolheu o outro lado', -3); t = f'{nome(v)} vai embora, e {nome(q)} fica com a rua.'
    _ap(E, fim + ef, f'o caso {estado.de(E, lid)} acaba: {pos[2]}', quem=(eu, A, B), onde=lid); return t


# ---------- a entrada (§10) ----------
def efeitos_entrada(E):
    """as almas de quem já existe (um evento, segredo), e o que já havia entre as pessoas (os laços). Sem prata, sem gente nova, sem tocar na ficha do personagem"""
    A = batiza(E); L = [('mestre', [f for k, a in A.items() if not _a(_p(E, k)) for f in _grava(k, a)], '(segredo do Mestre) as almas de quem já existia', None)] if A else []
    return L + list(_L().efeitos_entrada(E))


# ---------- a linha de comando ----------
DO_MESTRE = {'cena': (m_cena, 'cena'), 'ver': (m_ver, 'ver PESSOA'), 'cumpre': (m_cumpre, 'cumpre PESSOA [medo|saida] "como foi"'), 'cruza': (m_cruza, 'cruza PESSOA "o pedido" [visto|quebrou]'), 'diz': (m_diz, 'diz PESSOA [mentira]'),
             'novelo': (m_novelo, 'novelo LUGAR [a|b|c "como foi" | ajuda PESSOA]')}
DO_JOGADOR = {'pergunta': (c_pergunta, 'pergunta PESSOA quer|nunca|deve|teme|esconde|voz [de=ALVO] [jeito=manso|firme|duro] [conta]'), 'olha': (c_olha, 'olha PESSOA [conta | prova "como"]'), 'acusa': (c_acusa, 'acusa PESSOA [SEGREDO]'),
              'toca': (c_toca, 'toca PESSOA quer|teme|esconde|nada'), 'cala': (c_cala, 'cala PESSOA'), 'solta': (c_solta, 'solta PESSOA A_QUEM [conta]'), 'compra': (c_compra, 'compra PESSOA'), 'papel': (c_papel, 'papel PESSOA cobra|rasga|usa "o pedido"'),
              'recebe': (c_recebe, 'recebe PESSOA [peca=ITEM] [ensina=O_QUÊ] [n=PRATA] [a=PESSOA] [volta]'), 'entre': (c_entre, 'entre PESSOA')}


def comando(E, a):
    """um comando qualquer da área: o texto (sys.exit no erro, sem mudar nada)"""
    import boca, sombra
    if not a: return __doc__.strip()
    if not G.vale(E): sys.exit('este mundo ainda não recebeu a etapa da variedade. Nada mudou.')
    k = a[0]; eu = _eu(E); f = (DO_MESTRE.get(k) or DO_JOGADOR.get(k) or (None,))[0]
    if f:
        op = {x.split('=', 1)[0]: x.split('=', 1)[1] for x in a[1:] if re.match(r'^[a-z_]+=', x)}; pos = [x for x in a[1:] if not re.match(r'^[a-z_]+=', x)]; pos = sombra.palavras('alma', [k] + pos, op)[1:]
        if k in DO_JOGADOR and not eu: sys.exit('não há personagem vivo. Nada mudou.')
        return f(E, eu, pos, op)
    sombra.palavras('alma', [k] + [x for x in a[1:] if '=' not in x], {x.split('=', 1)[0]: x.split('=', 1)[1] for x in a[1:] if re.match(r'^[a-z_]+=', x)})
    if k == 'favor' and len(a) > 1 and (x := _oc(E).get(f'alma/fecha/{a[1]}')) and x >= _hoje(E): sys.exit(f"{_p(E, a[1]).get('nome', a[1])} viu você do outro lado da rua: até o Dia {x}, nada de favor. Nada mudou.")
    if k in boca.COMANDOS: return boca.COMANDOS[k][0](E, eu, list(a[1:]))
    t = _L().comando(E, eu, list(a))
    if t is None: sys.exit(f"não há o comando \"{k}\". Os da alma: {', '.join([*DO_JOGADOR, *_L().COMANDOS, *boca.COMANDOS])}; do Mestre: {', '.join(DO_MESTRE)}. Nada mudou.")
    return t


def main(a):
    if not a: print(__doc__.strip()); return
    E = estado.carrega(); G.carrega(); out = comando(E, a); estado.grava(E); print(out)
    import ato
    if a[0] not in DO_MESTRE and (u := ato.ultima_linha(E, estado.eu(E))): print(u)


# ---------- os outros dois módulos da área (o que as outras áreas chamam por `alma.X`) ----------
import lacos_var, boca      # noqa: E402
from lacos_var import farpa_ef, tira_farpa_ef, grato_ef, porta_ef, visto_ef, cruzou_ef, trai, alavanca, choque, piso, irmao, escondido      # noqa: E402,F401
from boca import fato      # noqa: E402,F401
lacos_var.LETRAS.update(vem=l_vem, guarda14=l_guarda14, fiado=l_fiado, aperto=l_aperto)
