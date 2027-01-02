#!/usr/bin/env python3
"""ritmo.py — MOTOR 10: O RITMO DO MUNDO (REGRAS 52; pedido do jogador no Dia 444). Pelo menos 3 eventos grandes a cada 7 dias.

Conta o que o mundo já fez sozinho na semana; no dia marcado, se falta, o acaso do mundo escolhe um (SÓ O MESTRE):
  anda      uma frente dá um passo (nunca o 6º: o desfecho só vem pelo dado dela)
  nasce     uma frente nova nasce e dá o primeiro sinal
  vira      o lugar reage, e uma frente recua um passo
  caravana  matéria boa muda de praça (nada nasce: sai de uma loja e entra na outra)
  python3 ritmo.py ver       a semana de agora (SÓ O MESTRE)
  python3 ritmo.py entrada   liga neste save (uma vez só)
"""
import sys
import tabelas_mundo as M
import estado

BASE = 'entrada/ritmo'              # o dia em que entrou: a semana conta daqui
PISO = 3                            # eventos grandes por semana
DIAS = (2, 4, 6)                    # os dias da semana (0 a 6) em que se confere: no n-ésimo, já têm de ter acontecido n
PESO = dict(anda=3, nasce=3, vira=2, caravana=2)
VIVAS = 12                          # com tantas frentes vivas (sem o fio), não nasce outra por aqui
CARAVANA = (0.5, ('metal:2', 'madeira:2', 'couro:2', 'osso:2', 'erva:2', 'metal:1', 'madeira:1'))
FORA = ('fio', 'calamidade', 'nêmesis')


def _oc(E): return (E.get('mundo') or {}).get('oculto') or {}
def _hoje(E): return E['relogio']['dia']
def vale(E): return _oc(E).get(BASE) is not None
def _semana(E): b = _oc(E)[BASE]; d = _hoje(E) - b; return _hoje(E) - d % M.SEMANA, d % M.SEMANA


def grandes(E, desde, ate=None):
    """as notícias grandes que nasceram desde este dia: o passo ou o fim de uma frente (menos a do fio, que é só do personagem), a janela do mundo e a caravana"""
    import frentes
    fio = {k for k, f in frentes.todas(E).items() if f.get('tipo') == 'fio'}; out = []
    for n in (E['mundo'].get('noticias') or {}).values():
        tg = n.get('tags') or []
        if n['dia'] >= desde and (ate is None or n['dia'] <= ate) and (n.get('janela') or 'frente' in tg or 'ritmo' in tg) and not fio & set(tg): out.append(n)
    return out


# ---------- os quatro jeitos: cada um devolve [(lugar, o que fazer)] ----------
def _vivas(E):
    import frentes
    return {k: f for k, f in sorted(frentes.ativas(E).items()) if f.get('tipo') not in FORA}


def _anda(E):
    import frentes
    return [(f['onde'], lambda k=k: frentes.passo(E, k, 'o ritmo')) for k, f in _vivas(E).items() if f['passo'] <= M.FRENTE_PASSOS - 2 and _hoje(E) - (f.get('ult') or 0) >= M.SEMANA]


def _vira(E):
    import frentes, noticias
    def faz(k):
        f = frentes.todas(E)[k]; frentes.recua(E, k, 'o lugar reagiu')
        estado.aplica(E, 'noticia', noticias.nova(E, f['onde'], f"A gente {estado.de(E, f['onde'])} reage, e {f['nome']} perde terreno", 2, ('frente', k)), onde=f['onde'], texto=f"o lugar reage contra a frente {k}")
    return [(f['onde'], lambda k=k: faz(k)) for k, f in _vivas(E).items() if f['passo'] >= 2 and _hoje(E) - (f.get('ult') or 0) >= M.SEMANA]


def _nasce(E):
    import frentes, regiao
    V = _vivas(E); L = E['lugares']; G = E['gente']; out = []
    if len(V) >= VIVAS: return []
    ha = {(f['molde'], f['onde']) for f in V.values()}; moldes = {f['molde'] for f in V.values()}
    def poe(molde, dono, onde, **kw):
        if (molde, onde) not in ha: out.append((onde, lambda: frentes.passo(E, frentes.nasce(E, molde, dono, onde, **kw), 'o ritmo')))
    for k in regiao.povoados(E):
        tp = L[k].get('tipo')
        if 'praga' not in moldes and tp in ('vila', 'aldeia'): poe('praga', f'lugar:{k}', k, alvo='couro:0', cat=0)
        if 'sal' not in moldes and tp in ('vila', 'aldeia', 'cidade'): poe('sal', f'lugar:{k}', k, alvo='sal', cat=0)
        if 'mina' not in moldes and tp == 'posto': poe('mina', f'lugar:{k}', k, alvo='ferramenta', cat=0)
        if 'peste' not in moldes: poe('peste', f'lugar:{k}', k, alvo='remédio', cat=0)
        if tp in ('cidade', 'capital'):
            gente = [(x, q) for x, q in sorted(G.items()) if isinstance(q, dict) and q.get('estado') == 'vivo' and q.get('lugar') == k and not q.get('jogador') and not estado.fora(E, x)]
            m = max((x for x in gente if x[1].get('papel') == 'mercador'), key=lambda x: x[1].get('moedas') or 0, default=None)
            if m and 'cartel' not in moldes: poe('cartel', m[0], k, alvo=m[0], cat=1)
            c = [x for x, q in gente if q.get('papel') in ('escriba', 'bardo', 'taverneiro', 'curandeiro')]
            if c and 'culto' not in moldes: x = estado.sorte(E, f'ritmo|culto|{k}').choice(c); poe('culto', x, k, alvo=x, cat=2)
    if 'guilda' not in moldes:
        fundas = [k for k, l in L.items() if isinstance(l, dict) and l.get('tipo') == 'masmorra' and l.get('molde') in ('ruína', 'mina', 'cripta') and not l.get('limpa')]
        for g, v in sorted((E['mundo'].get('guildas') or {}).items()):
            if fundas and (G.get(v.get('lider')) or {}).get('estado') == 'vivo':
                import noticias
                m = estado.sorte(E, f'ritmo|guilda|{g}').choice(sorted(fundas)); o = noticias.origem(E, m)
                if o: poe('guilda', f'guilda:{g}', o, alvo=m, cat=L[m]['niveis'][-1]['cat'])
    return out


def _caravana(E):
    import regiao, noticias
    S = E['lugares']; pv = regiao.povoados(E); out = []
    def leva(a, b, carga):
        ef = [e for k, n in carga.items() for e in (['estoque', a, k, 'soma', -n], ['estoque', b, k, 'soma', n])]
        q = ', '.join(f"{n} de {estado.nome_bem(k)}" for k, n in carga.items())
        estado.aplica(E, 'noticia', ef + noticias.nova(E, b, f"Uma caravana grande chega {estado.de(E, a)} a {S[b]['nome']}, com {q}", 2, ('ritmo',)), onde=b, texto=f"a caravana vai de {S[a]['nome']} a {S[b]['nome']}")
    for b in pv:
        if S[b].get('tipo') not in ('cidade', 'capital'): continue
        d = regiao.saltos(E, b)                              # só pelas estradas abertas
        for a in pv:
            if a == b or d.get(a, 99) > 4: continue
            c = {k: int((S[a].get('estoque') or {}).get(k, 0) * CARAVANA[0]) for k in CARAVANA[1]}; c = dict([(k, n) for k, n in c.items() if n >= 2][:3])
            if c: out.append((b, lambda a=a, b=b, c=c: leva(a, b, c)))
    return out


TIPOS = dict(anda=_anda, nasce=_nasce, vira=_vira, caravana=_caravana)


def faz(E, perto=False):
    """causa um evento grande. O tipo que já saiu nesta semana só volta se não houver outro. `perto`: a até duas estradas do personagem, se der"""
    import peso, tabelas_lacos as TL
    eu = estado.eu(E); d = peso._perto(E, eu) if eu else {}; ini, _ = _semana(E); u = _oc(E).get('ritmo/usou') or [0, []]; usou = u[1] if u[0] == ini else []
    r = estado.sorte(E, f'ritmo|{_hoje(E)}|{len(usou)}'); ops = {t: f(E) for t, f in TIPOS.items()}
    if perto:
        p = {t: [x for x in xs if d.get(x[0], 99) <= TL.PERTO] for t, xs in ops.items()}
        if any(p.values()): ops = p
    tem = [t for t in TIPOS if ops[t]]; novos = [t for t in tem if t not in usou] or tem
    if not novos: return None
    t = r.choices(novos, [PESO[x] for x in novos])[0]; lid = r.choice(sorted({x[0] for x in ops[t]})); r.choice([x for x in ops[t] if x[0] == lid])[1]()
    estado.aplica(E, 'mestre', [['mundo', 'oculto', 'ritmo/usou', 'poe', [ini, usou + [t]]]], texto=f'(segredo do Mestre) o ritmo do mundo: {t}')
    return t


def virada(E):
    eu = estado.eu(E)
    if not vale(E) or not eu or E['gente'][eu]['estado'] != 'vivo': return
    ini, d = _semana(E)
    if d not in DIAS: return
    n = DIAS.index(d) + 1
    for _ in range(PISO):
        if len(grandes(E, ini)) >= n: return
        if not faz(E, perto=n == 1): return


def so_mestre(E):
    if not vale(E): return []
    ini, d = _semana(E); g = grandes(E, ini)
    return [f"o ritmo: {len(g)} de {PISO} eventos grandes na semana que começou no Dia {ini} (cada um merece o seu parágrafo no MUNDO, quando a notícia chega)"]


if __name__ == '__main__':
    a = sys.argv[1:]; E = estado.carrega()
    if a == ['entrada']:
        if vale(E): sys.exit('o ritmo já está ligado neste save. Nada mudou.')
        estado.aplica(E, 'entrada', [['mundo', 'oculto', BASE, 'poe', _hoje(E)]], texto='(segredo do Mestre) o mundo anda mais depressa'); estado.grava(E); print('ligado.')
    elif a == ['ver']: print('\n'.join(so_mestre(E) + ['- ' + n['texto'] for n in grandes(E, _semana(E)[0])]) if vale(E) else 'desligado neste save.')
    else: print(__doc__)
