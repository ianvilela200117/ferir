#!/usr/bin/env python3
"""oficina_propria.py — A OFICINA PRÓPRIA (o jogador, Dia 398: "vale"; no motor desde o Dia 412; a regra: GUIA_MUNDO.md e REGRAS 38.9).
Ergue-se do zero num povoado: 300 de prata ao lugar, no começo, e 18 blocos pesados. Uma por vez. Mantém-se com 5 de prata por semana, que saem sozinhas da bolsa; 28 dias sem pagar, perde-se.
(Tomar uma forja parada e melhorar a oficina seguem por evento do Mestre.)

  python3 oficina_propria.py ver              a oficina, a obra e a paga da semana
  python3 oficina_propria.py ergue [N]        abre a obra onde o personagem está (paga os 300) e trabalha até N blocos; a obra aberta segue de onde parou
"""
import sys
import tabelas_mundo as M
import estado

PRATA, BLOCOS, SEMANA, PERDE = 300, 18, 5, 28


def _m(E, eu): return E['gente'][eu].get('marca') or {}


def ergue(E, eu, n=None):
    import ato
    p = estado.presente(E, eu, 'erguer a oficina'); lid = p['lugar']; l = E['lugares'][lid]; m = _m(E, eu); o = m.get('oficina_obra'); L = []
    if m.get('oficina_propria'): sys.exit(f"{p['nome']} já tem a oficina dele, {estado.em(E, m['oficina_propria'])}: uma por vez")
    if n is not None and n < 1: sys.exit('os blocos são de 1 em diante')
    if o and o['lid'] != lid: sys.exit(f"a obra está aberta {estado.em(E, o['lid'])}")
    if not o:
        if not l.get('pop'): sys.exit('ergue-se a oficina num povoado')
        if p['moedas'] < PRATA: sys.exit(f"erguer custa {PRATA} de prata, e {p['nome']} tem {p['moedas']}")
        o = dict(lid=lid, feitos=0); L.append(f"{p['nome']} paga {PRATA} de prata e abre a obra da oficina, {estado.em(E, lid)}.")
        estado.aplica(E, 'servico', [['pessoa', eu, 'moedas', 'soma', -PRATA], ['estoque', lid, 'prata', 'soma', PRATA], ['pessoa', eu, 'marca.oficina_obra', 'poe', o]], onde=lid, quem=[eu], texto=L[0].rstrip('.'))
    n = min(n or BLOCOS, BLOCOS - o['feitos']); f0 = o['feitos']
    k, pq = ato.passa(E, eu, n, 'servico', esforco='pesado', texto=f"{p['nome']} levanta a oficina", mais=lambda i: [['pessoa', eu, 'marca.oficina_obra', 'poe', dict(o, feitos=f0 + i + 1)]])
    L.append(f"{p['nome']} trabalha {estado.tantos(k, 'bloco')} na oficina: {f0 + k} de {BLOCOS}" + (f'. PAROU: {pq}' if pq else '.'))
    if f0 + k >= BLOCOS and E['gente'][eu]['estado'] == 'vivo':
        estado.aplica(E, 'servico', [['pessoa', eu, 'marca.oficina_propria', 'poe', lid], ['pessoa', eu, 'marca.oficina_obra', 'poe', None], ['pessoa', eu, 'marca.oficina_paga', 'poe', E['relogio']['dia'] + M.SEMANA]],
                      onde=lid, quem=[eu], texto=f"a oficina de {p['nome']} abre {estado.em(E, lid)}")
        L.append(f"A OFICINA DE {p['nome'].upper()} ESTÁ DE PÉ, {estado.em(E, lid)}. A primeira semana ({SEMANA} de prata) vence no Dia {E['relogio']['dia'] + M.SEMANA}.")
    return '\n'.join(L)


def virada(E):
    """a semana vencida sai da bolsa do dono para o lugar; sem prata, a conta espera, e 28 dias depois de vencida a oficina se perde"""
    eu = estado.eu(E)
    if not eu or E['gente'][eu]['estado'] != 'vivo': return
    m = _m(E, eu); lid = m.get('oficina_propria'); ate = m.get('oficina_paga'); p = E['gente'][eu]; hoje = E['relogio']['dia']
    if not lid or not isinstance(ate, int) or hoje < ate: return
    v = estado.da_etapa('oficina_viva') if estado.G.vale(E) else None      # (variedade) a casa que cresceu cobra a sua paga, e atrasada desce em vez de sumir
    if v and v.paga_semana(E): return      # (variedade)
    n = min((hoje - ate) // M.SEMANA + 1, p['moedas'] // SEMANA)
    if n > 0: estado.aplica(E, 'servico', [['pessoa', eu, 'moedas', 'soma', -SEMANA * n], ['estoque', lid, 'prata', 'soma', SEMANA * n], ['pessoa', eu, 'marca.oficina_paga', 'poe', ate + n * M.SEMANA]], onde=lid, quem=[eu], texto=f"{p['nome']} paga {SEMANA * n} de prata pela oficina, {estado.em(E, lid)}")
    elif hoje - ate >= PERDE: estado.aplica(E, 'servico', [['pessoa', eu, 'marca.oficina_propria', 'poe', None], ['pessoa', eu, 'marca.oficina_paga', 'poe', None]], onde=lid, quem=[eu], texto=f"{p['nome']} perde a oficina {estado.de(E, lid)}: {PERDE} dias sem pagar")


def mesa(E):
    eu = estado.eu(E)
    if not eu: return []
    m = _m(E, eu); o = m.get('oficina_obra'); lid = m.get('oficina_propria')
    if o: return [f"**A sua oficina, em obra** {estado.em(E, o['lid'])}: {o['feitos']} de {BLOCOS} blocos (`oficina_propria.py ergue N`)"]
    if not lid: return []
    a = m.get('oficina_paga'); at = isinstance(a, int) and E['relogio']['dia'] >= a
    v = estado.da_etapa('oficina_viva') if estado.G.vale(E) and isinstance(m.get('oficina_x'), dict) else None      # (variedade)
    if v:      # (variedade)
        n = v.nivel(E, eu) or 1; x = v.T.NIVEL[n]; c = v.custo_semana(E, eu)['total']      # (variedade)
        return [f"**A sua oficina** {estado.em(E, lid)}, {x['nome']}" + (f": {v.atraso_diz(E, eu)} ({c} de prata por semana)" if at else f": {c} de prata no Dia {a}" if isinstance(a, int) else '')]      # (variedade)
    return [f"**A sua oficina** {estado.em(E, lid)}" + (f": ATRASADA desde o Dia {a}; perde-se no Dia {a + PERDE}" if at else f": {SEMANA} de prata no Dia {a}" if isinstance(a, int) else '')]


def main():
    a = sys.argv[1:]; E = estado.carrega(); eu = estado.eu(E)
    if a[:1] == ['ver']: print('\n'.join(mesa(E)) or f"Não há oficina própria. Erguer: {PRATA} de prata e {BLOCOS} blocos pesados."); return
    if a[:1] != ['ergue'] or len(a) > 2 or (len(a) == 2 and not a[1].isdigit()): print(__doc__); return
    t = ergue(E, eu, int(a[1]) if len(a) == 2 else None); estado.grava(E)
    import ato; print(t); print(ato.ultima_linha(E, eu))


if __name__ == '__main__': main()
