#!/usr/bin/env python3
"""mestres.py — MOTOR 10 (a obra do Dia 310, a conferência do catálogo): QUEM ENSINA AS TÉCNICAS DE ANTES.
A tela de 53 técnicas diz "origem: ... de um mestre", e no mundo ninguém ensinava a maior parte delas. Aqui cada uma passa a ter ao menos tabelas_novas.ENSINAM pessoas que a ensinam: as de melhor mão no
caminho dela, em lugares diferentes quando há, só quem ainda tem vaga (ninguém esquece nada), e cada pessoa ganha no máximo uma. As 24 Artes das armas são magia de luta, que é de poucos (REGRAS 39.1): um mestre só para
cada uma, e primeiro quem já sabe magia de luta. As apelonas continuam sem mestre: a regra de sempre.
Quem chama: o etapa310.py (a entrada no save) e o gera.py (o mundo novo, pela mesma lista). Sem dado e sem prata: tudo da semente e da gente de hoje.
  python3 mestres.py          (só o Mestre) quem ensina cada técnica de antes, e onde
  python3 mestres.py entra    num save que já existe: põe os mestres, uma vez (a segunda recusa)"""
import sys
import estado, mare, novas, talento, habilidade as HB, tabelas_habilidades as H, tabelas_novas as N

MARCO = 'entrada/mestres'


def antigas(): return [k for k, h in H.HABILIDADES.items() if 'Me' in h['origens'] and k not in N.ARTES_NOVAS and not H.apelao(k) and not h.get('atv')]      # (variedade) as ativas têm porta própria


def quer(k): return 1 if k in H.ARTES_DE_ANTES and H.HABILIDADES[k].get('arte') else N.ENSINAM


def _mao(p, k):
    """a mão que explica que esta pessoa saiba k: a da arma da técnica; sem arma certa, a do caminho dela (na de batalha, só quem vive da luta)"""
    ma = p.get('maestria') if isinstance(p.get('maestria'), dict) else {}; h = H.HABILIDADES[k]
    if h['armas']: return max([ma.get(x, 0) for x in h['armas'] if isinstance(ma.get(x, 0), int)] + [0])
    if h['campo'] == 'batalhar' and p.get('papel') not in HB.VIVE_DA_LUTA: return 0
    return talento.mao_no(p, HB.caminho_hab(p, k))


def ensinam(E, k): return [i for i, p in E['gente'].items() if isinstance(p, dict) and p.get('estado') == 'vivo' and not p.get('jogador') and not p.get('rival') and k in (p.get('habilidades') or {}) and HB.grau_de(p['habilidades'][k]) >= H.ENSINA_DESDE]


def quem_sabe(E):
    """{pessoa: (técnica, grau)}: função pura da semente e da gente de hoje"""
    G = {i: p for i, p in E['gente'].items() if isinstance(p, dict) and p.get('estado') == 'vivo' and not p.get('jogador') and not p.get('rival') and isinstance(p.get('maestria'), dict) and not estado.fora(E, i) and HB.vagas_livres(p) >= 1}
    out = {}; falta = {}
    for k in antigas():
        tem = ensinam(E, k); r = estado.sorte_fixa(E, f'mestres|{k}'); onde = {E['gente'][i].get('lugar') for i in tem}
        fila = sorted(((quer(k) == 1 and mare.sabe_luta(p), _mao(p, k), r.random(), i) for i, p in sorted(G.items()) if k not in (p.get('habilidades') or {})), reverse=True); falta[k] = [len(tem), onde, [(m, i) for _, m, _, i in fila if m >= min(N.ENSINA_GRAU)]]
    for volta in range(N.ENSINAM):                          # uma pessoa por técnica de cada vez, começando pelas que têm menos gente que as possa ensinar: nenhuma fica sem ninguém porque outra levou duas
        for k in sorted(falta, key=lambda k: (len(falta[k][2]), k)):
            n, onde, fila = falta[k]
            if n > volta or volta >= quer(k): continue
            for longe in (True, False):
                m, i = next(((m, i) for m, i in fila if i not in out and not (longe and G[i].get('lugar') in onde) and novas._grau(G[i], k, m) >= H.ENSINA_DESDE), (0, None))
                if i: out[i] = (k, novas._grau(G[i], k, m)); falta[k][0] += 1; onde.add(G[i].get('lugar')); break
    return out


def vale(E): return ((E.get('mundo') or {}).get('oculto') or {}).get(MARCO) is not None


def efeitos_entrada(E):
    """[(tipo, efeitos, texto, lugar)] da entrada (etapa310.FRENTES). Recusa rodar duas vezes"""
    if vale(E): sys.exit('os mestres das técnicas de antes já estão neste mundo: a entrada não roda duas vezes')
    q = quem_sabe(E); ef = [['pessoa', i, 'habilidade', 'aprende', dict(chave=k, origem='mestre', grau=g)] for i, (k, g) in sorted(q.items())]
    return [('mestre', [['mundo', 'oculto', MARCO, 'poe', E['relogio']['dia']]], 'as técnicas de antes voltam a ter quem as ensine (segredo do Mestre: descobre-se na boca do lugar)', None)] + ([('mestre', ef, f'{len(q)} pessoas do mundo sabem e ensinam as técnicas de antes (segredo do Mestre)', None)] if ef else [])


def entra(E):
    """num save que já passou pela entrada da etapa: só esta parte"""
    for tipo, ef, texto, lid in efeitos_entrada(E): estado.aplica(E, tipo, ef, onde=lid, texto=texto)
    P = estado.valida(E)
    if P: sys.exit('nada foi gravado, o estado ficou torto:\n  ' + '\n  '.join(P))
    estado.grava(E); return f"feito: {sum(bool(ensinam(E, k)) for k in antigas())} de {len(antigas())} técnicas de antes têm quem as ensine"


if __name__ == '__main__':
    E = estado.carrega()
    if sys.argv[1:] == ['entra']: print(entra(E)); sys.exit()
    if sys.argv[1:]: sys.exit(__doc__)
    for k in antigas(): print(f"{HB.nome(k)} [{k}]: " + (', '.join(f"{E['gente'][i]['nome']} ({estado.em(E, E['gente'][i]['lugar'])})" for i in ensinam(E, k)) or 'ninguém'))
