#!/usr/bin/env python3
"""diretor.py — MOTOR 10, ETAPA FINAL: O DIRETOR. Só escolhe quais frentes podem entrar em cena no dia (até 3) e dois fatos do mundo que não tocam o personagem
(para a cena ter vida). NÃO GRAVA NADA: não toca em dado, relógio, estoque nem frente — o banco prova que o mundo sai idêntico com ele ligado e desligado.
Depois de uma queda (ferida grave, companheiro morto, a luta perdida), ele não empilha ameaça: prefere a ambição e o mistério; mas também não inventa alívio que não exista.

  python3 diretor.py pauta            a pauta de hoje (SÓ O MESTRE)
"""
import sys
import tabelas_mundo as M
import estado
import ganchos as G      # (variedade)


def tem(E): return bool((E.get('mundo') or {}).get('meta'))


def caiu(E, pid, dias=3):
    """o personagem caiu há pouco? (ferida grave aberta nos últimos dias, ou o PV abaixo de um terço)"""
    p = E['gente'][pid]; hoje = E['relogio']['dia']
    return any(f.get('grave') and hoje - f.get('dia', 0) <= dias for f in p.get('feridas') or []) or p['pv'] < estado.pv_max(p) / 3


def pauta(E):
    """[(fid, por quê)] até 3: as frentes vivas perto do personagem, das que andaram há pouco e das mais adiantadas"""
    import regiao, frentes
    pid = estado.eu(E)
    if not pid or E['gente'][pid]['estado'] != 'vivo': return []
    perto = regiao.saltos(E, regiao_lugar(E, estado.onde(E, pid)), so_abertas=False); hoje = E['relogio']['dia']
    cand = []; import peso
    for fid, f in frentes.ativas(E).items():
        d = perto.get(f['onde'], 99)
        if d > 2: continue
        recente = f.get('ult') is not None and hoje - f['ult'] <= 7
        if peso.vale(E):                                    # (a etapa do peso) O DIRETOR ESCOLHE PELO PESO: o passo, a força, a distância, se andou, e se toca alguém de laço dele
            w, toca = peso.peso_da_frente(E, f, d, recente); cand.append(((-w, fid), recente, d, toca, fid, f))
        else: cand.append((((0 if recente else 1), d, -f['passo'], fid), recente, d, False, fid, f))
    if caiu(E, pid):
        leves = [c for c in cand if c[5]['tipo'] not in ('ameaça', 'calamidade', 'nêmesis')]
        if leves: cand = leves
    cand.sort(key=lambda c: c[0])
    if (x := getattr(sys.modules.get('casos'), 'na_pauta', None)) and G.vale(E): cand = x(E, cand, perto)      # (variedade) o caso aceso do lugar vai à frente de uma frente do mesmo peso
    return [(fid, f"{f['nome']} (passo {f['passo']}, a {d} {'estrada' if d == 1 else 'estradas'} daqui" + (', andou nesta semana' if r else '') + (', toca gente dele' if toca else '') + ')' if 'passo' in f else f['nome']) for _, r, d, toca, fid, f in cand[:3]]


def regiao_lugar(E, lid):
    import noticias
    return noticias.origem(E, lid) or lid


def dois_fatos(E):
    """dois fatos do mundo, de longe, dos últimos dias, que não tocam o personagem (o acaso do dia escolhe; nada é gravado)"""
    pid = estado.eu(E); hoje = E['relogio']['dia']; nome = E['gente'][pid]['nome']      # (a conferência do Dia 59) pelo NOME do personagem: o id 'eu' deixava passar a notícia dele e tirava as de "seu", "deu", "morreu"
    ns = [n for n in (E['mundo'].get('noticias') or {}).values() if hoje - n['dia'] <= 3 and nome not in n['texto'] and 'história' not in (n.get('tags') or [])]
    if not ns: return []
    r = estado.sorte(E, 'diretor|fatos')
    return [_fato(E, pid, n) for n in r.sample(ns, min(2, len(ns)))]      # (variedade) _fato


def _fato(E, pid, n):      # (variedade)
    """(variedade) o texto do fato: o que o ponto 'noticia.diz' conta no lugar onde o personagem está (`saltos`: os que ela andou até ali; 0 se ainda não chegou), ou o texto gravado"""
    if not G.ha('noticia.diz') or not G.vale(E): return n['texto']      # (variedade)
    lid = regiao_lugar(E, estado.onde(E, pid)); nid = next((k for k, x in E['mundo']['noticias'].items() if x is n), None)      # (variedade)
    x = G.primeiro('noticia.diz', E, dict(n, _nid=nid, _lid=lid), ((n.get('chegou') or {}).get(lid) or [0, 0])[1]); return n['texto'] if x is None else x      # (variedade)


def so_mestre(E):
    if not tem(E) or not estado.eu(E): return []
    L = [f"a pauta do diretor (o que pode entrar em cena hoje): " + ' · '.join(t for _, t in pauta(E))] if pauta(E) else []
    df = dois_fatos(E)
    if df: L.append('dois fatos que não tocam o personagem (para a cena): ' + ' · '.join(df))
    return L


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] != ['pauta']: print(__doc__); sys.exit()
    print('\n'.join(so_mestre(estado.carrega())) or 'nada na pauta.')
