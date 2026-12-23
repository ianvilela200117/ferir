#!/usr/bin/env python3
"""cozinha.py — MOTOR 10, O PRATO DO DIA. `python3 ato.py comer PRATO` (caldo, chá, assado, ensopado, pão, bucho, azul, mesa): uma refeição (fome −3) que ainda ajuda no dia.
Um por pessoa e por dia (marca.prato: {prato, dia, ate}). Os números e o que cada um gasta: tabelas_cozinha.py. Quem lê a marca: estado.lutador (o fôlego, o veneno) e corpo.bloco (a fome, a noite)."""
import sys
import tabelas as T
import tabelas_mundo as M
import tabelas_cozinha as K
import estado


def _gasta(carga, leva, mais=None):
    """({chave da carga: quanto}, {o que falta}): a matéria com categoria sai da mais baixa que houver"""
    q = dict(leva); [q.__setitem__(k, q.get(k, 0) + n) for k, n in (mais or {}).items()]; sai = {}; falta = {}
    for b, n in q.items():
        for k in ([b] if b in M.BENS else [M.materia(b, c) for c in range(M.MATERIA_ATE + 1)]):
            u = min(n, carga.get(k, 0))
            if u: sai[k] = sai.get(k, 0) + u; n -= u
        if n: falta[b] = n
    return sai, falta


def hoje(E, p): m = (p.get('marca') or {}).get('prato'); return m if isinstance(m, dict) and m.get('ate', 0) > estado.agora(E) else None
def vale(E, p, chave):
    m = hoje(E, p); return K.PRATOS[m['prato']].get(chave) if m and m['prato'] in K.PRATOS else None


def come(E, pid, prato):
    p = estado.presente_ou_fora(E, pid) if hasattr(estado, 'presente_ou_fora') else E['gente'][pid]; f = estado.fora(E, pid); lid = estado.onde(E, pid); d = E['relogio']['dia']; x = K.PRATOS.get(prato)
    if not x: sys.exit(f"prato desconhecido: \"{prato}\" (os que há: {', '.join(K.PRATOS)})")
    if ((p.get('marca') or {}).get('prato') or {}).get('dia') == d: sys.exit(f"{p['nome']} já teve o prato de hoje ({K.PRATOS[p['marca']['prato']['prato']]['nome']}): um por dia")
    sai, falta = _gasta(p.get('carga') or {}, x['leva'], {'lenha': K.FOGO_FORA} if f else None)
    if falta: sys.exit(f"falta para o {x['nome']}: " + ', '.join(f'{n} de {b}' for b, n in falta.items()) + '. Nada mudou.')
    ate = estado.agora(E) + x['fome'] if x.get('fome') else (d + 1) * 6 + 1
    ef = [['pessoa', pid, 'carga.' + k, 'soma', -n] for k, n in sai.items()] + [['pessoa', pid, 'marca.prato', 'poe', dict(prato=prato, dia=d, ate=ate)]]
    if p['corpo']['fome'] > 0 and not x.get('so_bebe'): ef.append(['pessoa', pid, 'fome', 'soma', M.REFEICAO])
    for k in ('cansaco', 'sono'):
        if x.get(k): ef.append(['pessoa', pid, k, 'soma', x[k]])
    if x.get('mana') and p.get('feiticos'): ef.append(['pessoa', pid, 'mana', 'soma', min(int(estado.mana_max(p) * x['mana']), max(0, estado.mana_max(p) - estado.mana(p)))])
    quem = []
    if x.get('gente'):
        import gente
        if f: sys.exit('a mesa farta se põe na vila, onde há quem chamar. Nada mudou.')
        quem = [k for k in sorted(E['gente'], key=lambda k: (-len([1 for m in E['gente'][k].get('memoria') or [] if m.get('de') == pid]), k)) if k != pid and E['gente'][k].get('estado') == 'vivo' and E['gente'][k]['lugar'] == lid and not estado.fora(E, k)
                and not any(m.get('de') == pid and m.get('o_que') == 'pôs mesa farta e me chamou' and d - m.get('dia', 0) < x['espera'] for m in E['gente'][k].get('memoria') or [])][:x['gente']]
        if not quem: sys.exit('não há quem chamar à mesa agora (cada um lembra uma vez a cada 10 dias). Nada mudou.')
        for k in quem: ef += gente.lembra(E, k, pid, 'pôs mesa farta e me chamou', 1)
    estado.aplica(E, 'comer', ef, onde=lid, quem=[pid] + quem, texto=f"{p['nome']} {'bebe' if x.get('so_bebe') else 'come'} {x['nome']}" + (f" com {', '.join(E['gente'][k]['nome'] for k in quem)}" if quem else ''))
    return f"{p['nome']} {'bebe' if x.get('so_bebe') else 'come'} {x['nome']}: {x['faz']}" + (f" ({', '.join(E['gente'][k]['nome'] for k in quem)})" if quem else '') + f". Fome {E['gente'][pid]['corpo']['fome']}. O prato de hoje já foi."


def mesa(E):
    pid = estado.eu(E)
    if not pid or E['gente'][pid]['estado'] != 'vivo': return []
    p = E['gente'][pid]; m = hoje(E, p)
    if ((p.get('marca') or {}).get('prato') or {}).get('dia') == E['relogio']['dia'] or m: return [f"**O prato de hoje:** {K.PRATOS[(m or p['marca']['prato'])['prato']]['nome']}, {K.PRATOS[(m or p['marca']['prato'])['prato']]['faz']}"]
    da = [k for k, x in K.PRATOS.items() if not _gasta(p.get('carga') or {}, x['leva'], {'lenha': K.FOGO_FORA} if estado.fora(E, pid) else None)[1]]
    return ['**O prato de hoje** (um por dia, `ato.py comer PRATO`): ' + ' · '.join(f"{k} ({K.PRATOS[k]['curto']})" for k in da)] if da else []


if __name__ == '__main__': print(__doc__); print('\n'.join(f"  {k}: {x['nome']}, {x['faz']} (leva {', '.join(f'{n} de {b}' for b, n in x['leva'].items())})" for k, x in K.PRATOS.items()))
