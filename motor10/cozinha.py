#!/usr/bin/env python3
"""cozinha.py — MOTOR 10, O PRATO DO DIA. `python3 ato.py comer PRATO` (caldo, chá, assado, ensopado, pão, bucho, azul, mesa): uma refeição (fome −3) que ainda ajuda no dia.
Um por pessoa e por dia (marca.prato: {prato, dia, ate, pao: até que bloco o pão de estrada segura a fome}). Os números e o que cada um gasta: tabelas_cozinha.py. Quem lê a marca: estado.lutador (o fôlego, o veneno) e corpo.bloco (a fome, a noite)."""
import sys
import tabelas as T
import tabelas_mundo as M
import tabelas_cozinha as K
import estado
import ganchos as G      # (variedade)


def _gasta(carga, leva, mais=None):
    """({chave da carga: quanto}, {o que falta}): a matéria com categoria sai da mais baixa que houver"""
    q = dict(leva); [q.__setitem__(k, q.get(k, 0) + n) for k, n in (mais or {}).items()]; sai = {}; falta = {}
    for b, n in q.items():
        for k in ([b] if b in M.BENS else [M.materia(b, c) for c in range(M.MATERIA_ATE + 1)]):
            u = min(n, carga.get(k, 0))
            if u: sai[k] = sai.get(k, 0) + u; n -= u
        if n: falta[b] = n
    return sai, falta


def qual(dito):
    """o prato pelo nome dito (o acento e a maiúscula não contam; "chá", "cha", "chá de raiz"), ou None"""
    import bancada
    a = bancada.sem_acento(dito); return next((k for k, x in K.PRATOS.items() if a in (bancada.sem_acento(k), bancada.sem_acento(x['nome']))), None)


def _marca(p): m = (p.get('marca') or {}).get('prato'); return m if isinstance(m, dict) and m.get('prato') in K.PRATOS else {}
def hoje(E, p): m = _marca(p); return m if m.get('ate', 0) > estado.agora(E) else None
def _pede(E, pid, x, f):      # (variedade)
    """(variedade) o que o prato leva e o que o fogo do ermo leva a mais: a lenha é de graça para quem traz o fogo consigo (chefes.sem_lenha)"""
    g = getattr(estado.da_etapa('chefes'), 'sem_lenha', None); mais = {'lenha': K.FOGO_FORA} if f else None      # (variedade)
    return ({b: n for b, n in x['leva'].items() if b != 'lenha'}, None) if g and g(E, pid) else (x['leva'], mais)      # (variedade)


def vale(E, p, chave):
    """o que o prato de agora dá nesta chave. A fome que o pão de estrada segura tem o prazo dela (marca.prato.pao): o prato do dia seguinte não o corta"""
    if chave == 'fome': return _marca(p).get('pao', 0) > estado.agora(E)
    m = hoje(E, p); return K.PRATOS[m['prato']].get(chave) if m else None


def _a_chamar(E, pid, x):
    """quem se chama à mesa farta: a gente viva daqui, primeiro quem mais o conhece, e cada um uma vez a cada tantos dias"""
    lid = estado.onde(E, pid); d = E['relogio']['dia']; G = E['gente']; sei = lambda k: [m for m in G[k].get('memoria') or [] if m.get('de') == pid]
    return [k for k in sorted(G, key=lambda k: (-len(sei(k)), k)) if k != pid and G[k].get('estado') == 'vivo' and G[k]['lugar'] == lid and not estado.fora(E, k) and not any(m.get('o_que') == K.MESA_LEMBRA and d - m.get('dia', 0) < x['espera'] for m in sei(k))][:x['gente']]


def porque_nao(E, pid, prato):
    """por que este prato não se faz agora (falta a matéria, ou hoje ele não faria nada), ou None. É a mesma pergunta na mesa (que só oferece o que serve) e na ordem (que recusa antes de gastar)"""
    p = E['gente'][pid]; x = K.PRATOS[prato]; f = estado.fora(E, pid); c = p['corpo']; falta = _gasta(p.get('carga') or {}, *_pede(E, pid, x, f))[1]      # (variedade)
    if falta: return f"falta para o {x['nome']}: " + ', '.join(f'{n} de {b}' for b, n in falta.items())
    if x.get('cansaco') and c['cansaco'] <= 0: return f"{p['nome']} não tem cansaço nenhum (cansaço 0): o {x['nome']} não faria nada"
    if x.get('sono') and c['sono'] <= 0: return f"{p['nome']} não tem sono (sono 0): o {x['nome']} não faria nada"
    if x.get('mana') and (not p.get('feiticos') or estado.mana(p) >= estado.mana_max(p)): return f"{p['nome']} " + ('está com a Mana cheia' if p.get('feiticos') else 'não sabe feitiço nenhum') + f": o {x['nome']} não faria nada"
    if x.get('fome') and vale(E, p, 'fome'): return f"o {x['nome']} de antes ainda segura a fome de {p['nome']}: outro não faria nada"
    if x.get('gente') and f: return 'a mesa farta se põe na vila, onde há quem chamar'
    if x.get('gente') and not _a_chamar(E, pid, x): return f"não há quem chamar à mesa agora (cada um lembra uma vez a cada {x['espera']} dias)"
    return G.primeiro('prato.recusa', E, pid, prato)      # (variedade)


def come(E, pid, prato):
    import ato
    p = ato._vivo(E, pid); f = estado.fora(E, pid); lid = estado.onde(E, pid); d = E['relogio']['dia']; k = qual(prato)
    if not k: sys.exit(f"prato desconhecido: \"{prato}\" (os que há: {', '.join(K.PRATOS)}; `ato.py comer`, sem mais nada, é a refeição do lugar, e `ato.py comer carga` a da bolsa). Nada mudou.")
    prato = k; x = K.PRATOS[k]; velho = _marca(p)
    if velho.get('dia') == d: sys.exit(f"{p['nome']} já teve o prato de hoje ({K.PRATOS[velho['prato']]['nome']}): um por dia. Nada mudou.")
    por = porque_nao(E, pid, k)
    if por: sys.exit(f'{por}. Nada mudou.')
    sai, _ = _gasta(p.get('carga') or {}, *_pede(E, pid, x, f)); t = estado.agora(E); pao = t + x['fome'] if x.get('fome') else velho.get('pao', 0)      # (variedade)
    ef = [['pessoa', pid, 'carga.' + b, 'soma', -n] for b, n in sai.items()] + [['pessoa', pid, 'marca.prato', 'poe', dict(prato=k, dia=d, ate=d * M.BLOCOS_DIA + K.ATE, **({'pao': pao} if pao > t else {}))]]
    if p['corpo']['fome'] > 0 and not x.get('so_bebe'): ef.append(['pessoa', pid, 'fome', 'soma', M.REFEICAO])
    for m in ('cansaco', 'sono'):
        if x.get(m): ef.append(['pessoa', pid, m, 'soma', x[m]])
    if x.get('mana'): ef.append(['pessoa', pid, 'mana', 'soma', min(max(1, int(estado.mana_max(p) * x['mana'])), estado.mana_max(p) - estado.mana(p))])
    quem = _a_chamar(E, pid, x) if x.get('gente') else []
    if quem: import gente; ef += [y for q in quem for y in gente.lembra(E, q, pid, K.MESA_LEMBRA, 1)]
    nomes = ', '.join(E['gente'][q]['nome'] for q in quem)
    estado.aplica(E, 'comer', ef, onde=lid, quem=[pid] + quem, texto=f"{p['nome']} {'bebe' if x.get('so_bebe') else 'come'} {x['nome']}" + (f' com {nomes}' if quem else ''))
    return f"{p['nome']} {'bebe' if x.get('so_bebe') else 'come'} {x['nome']}: {x['faz']}" + (f' ({nomes})' if quem else '') + f". Fome {E['gente'][pid]['corpo']['fome']}. O prato de hoje já foi."


def mesa(E):
    pid = estado.eu(E)
    if not pid or E['gente'][pid]['estado'] != 'vivo': return []
    p = E['gente'][pid]; m = _marca(p); pao = '; o pão de estrada ainda segura a fome' if vale(E, p, 'fome') and m.get('prato') != 'pão' else ''
    if m.get('dia') == E['relogio']['dia']: return [f"**O prato de hoje:** {K.PRATOS[m['prato']]['nome']}, {K.PRATOS[m['prato']]['faz']}{pao}"]
    da = [k for k in K.PRATOS if not porque_nao(E, pid, k)]
    return ['**O prato de hoje** (um por dia, `ato.py comer PRATO`): ' + ' · '.join(f"{k} ({K.PRATOS[k]['curto']})" for k in da) + pao] if da else []


if __name__ == '__main__': print(__doc__); print('\n'.join(f"  {k}: {x['nome']}, {x['faz']} (leva {', '.join(f'{n} de {b}' for b, n in x['leva'].items())})" for k, x in K.PRATOS.items()))
