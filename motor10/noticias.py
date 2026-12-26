#!/usr/bin/env python3
"""noticias.py — MOTOR 10, ETAPA FINAL: A NOTÍCIA. Todo evento que importa vira notícia, que nasce num lugar de povo e anda UMA ESTRADA POR DIA;
do quarto salto em diante é boato ("dizem que..."). O personagem só lê o que chegou aonde ele está. A JANELA DO MUNDO chega a todo lugar no mesmo dia.

  python3 noticias.py ver [LUGAR]        as notícias que chegaram a um lugar (ao do personagem, sem LUGAR)
  python3 noticias.py todas              SÓ O MESTRE: todas, com onde nasceram e até onde andaram
"""
import sys
import tabelas_mundo as M
import tabelas_regiao as R
import estado
import ganchos as G      # (variedade)


def tem(E): return bool((E.get('mundo') or {}).get('meta'))


def origem(E, lid):
    """o lugar de povo de onde uma notícia parte: o próprio (se é de povo), a ponta da estrada, o vizinho do ermo, o vizinho da masmorra da sala"""
    Ls = E['lugares']; l = Ls.get(lid) if isinstance(lid, str) else None
    if not isinstance(l, dict): return None
    if l.get('tipo') in M.POVOADOS: return lid
    if l.get('tipo') == 'estrada': return l['ponta'][0]
    if l.get('tipo') == 'sala': return origem(E, l.get('masmorra'))
    for v in l.get('vizinhos') or []:
        if isinstance(Ls.get(v), dict) and Ls[v].get('tipo') in M.POVOADOS: return v
    for v in l.get('vizinhos') or []:
        o = origem(E, v) if isinstance(Ls.get(v), dict) and Ls[v].get('tipo') not in ('sala', 'masmorra') and v != lid else None
        if o: return o
    return None


def nova(E, onde, texto, peso=1, tags=(), janela=False, ja=(), quem=None, alcunha=None, f=None):      # (variedade) f: o fato em campos, para a boca que conta (boca.fato)
    """os efeitos que fazem nascer uma notícia (vão no evento de quem a causa, ou num evento "noticia"). [] se o mundo não tem região ou o lugar não manda notícia.
    `ja`: os efeitos que vão no mesmo evento antes destes (as outras notícias dele contam no número). (A parte 2, fase 3) `quem`: de quem é o feito (a Jura do Nome Calado: nenhum
    feito dele vira notícia); `alcunha`: {quem, nome, boa, oficio?}, a alcunha que anda com ela (quem tem nome, onde ela chega, lembra "ouviu falar": dons.ouviu)"""
    if not tem(E): return []
    import dons
    if (quem and dons.calado(E, quem)) or (alcunha and dons.calado(E, alcunha.get('quem'))): return []
    o = origem(E, onde)
    if not o: return []
    W = E['mundo']; n = ((W.get('seq') or {}).get('noticia') or 0) + 1 + sum(1 for x in ja if list(x[:3]) == ['mundo', 'seq', 'noticia']); nid = f'n{n:05d}'; dia = E['relogio']['dia']
    chegou = {k: [dia, 0] for k, l in E['lugares'].items() if isinstance(l, dict) and l.get('tipo') in M.POVOADOS} if janela else {o: [dia, 0]}
    reg = dict(dia=dia, onde=o, texto=texto, peso=peso, tags=list(tags), chegou=chegou, janela=bool(janela), **({'alcunha': dict(alcunha)} if alcunha else {}))
    if f and G.viva(E): reg['f'] = dict(f)      # (variedade)
    ef = [['mundo', 'seq', 'noticia', 'soma', 1], ['mundo', 'noticias', nid, 'poe', reg]]
    if alcunha: ef += dons.ouviu(E, nid, reg, list(chegou))     # (fase 3) a alcunha chega com ela onde ela nasce
    return ef


def sinete(E, pid):
    """(a parte 2, fase 1a: o SINETE, contrato 5.8) a notícia de um feito leva o nome de quem forjou a arma em uso de quem o fez, se ela tem o sinete:
    ', com a espada Rara, que leva o sinete de Ferord'; senão ''. (Fase 3) A Jura do Nome Calado: o sinete dele não anda"""
    import dons
    for it in E['itens']['itens'].values():
        if it.get('dono') == pid and it.get('uso') == 'arma' and (s := estado.sinal(E, it)):      # (variedade) estado.sinal
            if dons.calado(E, s): return ''      # (variedade)
            q = E['gente'].get(s); return f", com {it['nome']}, que leva o sinete de {q['nome'] if isinstance(q, dict) else s}"      # (variedade)
    return __import__('nome_lamina').leva(E, pid)            # (a equipe, nome) sem o sinete, a peça da mão do personagem também leva o nome dele ('' sem o marco)


def da(E, onde, texto, peso=1, tags=(), janela=False, tipo='noticia'):
    """faz nascer a notícia num evento só dela"""
    ef = nova(E, onde, texto, peso, tags, janela)
    if ef: estado.aplica(E, tipo, ef, onde=onde, texto=('a janela do mundo: ' if janela else 'notícia: ') + texto)
    return ef


def _marco(E): return G.ha('noticia.fica') and G.vale(E)      # (variedade) alguém separou as terras (na virada, G é o mapa das estradas): sem ninguém no ponto, o evento é o de antes
def _fica(E, n, de, para): return G.primeiro('noticia.fica', E, n, de, para)      # (variedade) esta notícia não passa deste lugar para aquele?


def virada(E):
    """um salto por dia: de cada lugar aonde a notícia chegou antes de hoje, ela vai aos vizinhos pelas estradas abertas; a velha some"""
    if not tem(E): return
    import regiao
    hoje = E['relogio']['dia']; G = regiao.grafo(E); ef = []
    for nid, n in (E['mundo'].get('noticias') or {}).items():
        if hoje - n['dia'] > R.NOTICIA_DURA: ef.append(['mundo', 'noticias', nid, 'poe', None]); continue
        if n.get('parada'): continue      # (variedade) a que ele calou não anda mais
        ch = dict(n['chegou']); novo = False
        for lid, (d, s) in list(n['chegou'].items()):
            if d >= hoje: continue
            for y, e, bl, ab in G.get(lid, []):
                if ab and y not in ch and not _fica(E, n, lid, y): ch[y] = [hoje, s + 1]; novo = True      # (variedade) a conversa que não atravessa
        if novo:
            ef += [['mundo', 'noticias', nid, f'chegou.{y}', 'poe', v] for y, v in ch.items() if y not in n['chegou']] if _marco(E) else [['mundo', 'noticias', nid, 'chegou', 'poe', ch]]      # (variedade) só aonde ela chegou hoje: o mapa inteiro de cada notícia, todo dia, era o que mais pesava
            if n.get('alcunha'):                            # (a parte 2, fase 3) A ALCUNHA ANDA COM A NOTÍCIA: quem tem nome, onde ela chegou agora, lembra "ouviu falar"
                import dons
                ef += dons.ouviu(E, nid, dict(n, chegou=ch), [k for k in ch if k not in n['chegou']])
    if ef: estado.aplica(E, 'noticia', ef, texto='as notícias andam')


def diz(E, n, saltos):
    if (x := G.primeiro('noticia.diz', E, n, saltos)) is not None: return x      # (variedade)
    return _como_antes(E, n, saltos)      # (variedade)


def _como_antes(E, n, saltos):      # (variedade) o texto sem a boca: a cota da MESA mede contra ele
    t = n['texto']
    if saltos < R.BOATO_SALTO or n.get('janela'): return t
    w = t.split(' ', 1)[0]; proprio = any(str(x.get('nome') or '').split(' ', 1)[0] == w for c in ('gente', 'lugares') for x in E[c].values())      # (a junção) o nome de gente e de lugar não se abaixa: "dizem que Isabel conta..."
    return f"dizem que {t if proprio else t[0].lower() + t[1:]}"


def chegadas(E, lid):
    """as notícias que chegaram a um lugar: [(dia em que chegou, saltos, notícia)], das mais novas"""
    out = [(n['chegou'][lid][0], n['chegou'][lid][1], n) for n in (E['mundo'].get('noticias') or {}).values() if lid in n.get('chegou', {})]
    if G.ha('noticia.diz') and G.vale(E): ids = {id(n): k for k, n in E['mundo']['noticias'].items()}; out = [(d, s, dict(n, _nid=ids[id(n)], _lid=lid)) for d, s, n in out]      # (variedade) o ponto precisa saber qual notícia é, e em que lugar se conta: vão na CÓPIA
    return sorted(out, key=lambda x: (-x[0], -x[2]['peso']))


def mesa(E):
    if not tem(E): return []
    pid = estado.eu(E)
    if not pid or E['gente'][pid]['estado'] != 'vivo' or estado.fora(E, pid): return []
    lid = E['gente'][pid]['lugar']; ch = chegadas(E, lid); ch = __import__('boca').enxuga(E, lid, ch) if G.viva(E) else ch      # (variedade)
    ch = _as_da_mesa(E, ch, R.MESA_NOTICIAS - bool(G.viva(E)))      # (variedade) uma a menos: a boca pesa na linha
    if not ch: return []
    linha = lambda d, n, t: f"- Dia {d}" + (f" (de {E['lugares'][n['onde']]['nome']})" if n['onde'] != lid else '') + f": {t}"      # (variedade)
    L = ['**Notícias que chegaram aqui** (as mais novas):'] + [linha(d, n, diz(E, n, s)) for d, s, n in ch]      # (variedade)
    return __import__('boca').mesa_cabe(E, L, [L[0]] + [linha(d, n, _como_antes(E, n, s)) for d, s, n in _as_da_mesa(E, chegadas(E, lid), R.MESA_NOTICIAS)]) if G.viva(E) else L      # (variedade) as bocas, os laços e a alma juntos têm uma cota de bytes na MESA


def _as_da_mesa(E, ch, n):      # (variedade) a mesma escolha para as duas contas: as novas, e uma só das velhas histórias
    hist = [x for x in ch if 'história' in (x[2].get('tags') or [])][1:]; ch = [x for x in ch if x not in hist][:n]; return ch[:2] + [x for x in ch[2:] if E['relogio']['dia'] - x[0] <= R.MESA_NOTICIA_DIAS]      # (as pequenas coisas) a de semanas atrás só entra se não há nova; das velhas histórias que se contam, uma por vez: elas tomavam a metade das linhas


def gera(E, r):
    """as notícias do Dia 1: o que anda sendo contado (o dragão que cobra, as estradas com salteador, a guilda de fama)"""
    if not tem(E): return []
    ef = []
    for lid, l in E['lugares'].items():
        d = l.get('dragao') if isinstance(l, dict) else None
        if isinstance(d, dict) and d.get('vila'): ef += nova(E, d['vila'], f"{d['nome'][0].upper() + d['nome'][1:]}, o dragão da serra, cobra de {E['lugares'][d['vila']]['nome']}: quem não paga, arde", 3, ('dragão',), ja=ef)
    piores = sorted((e for e in E['lugares'] if E['lugares'][e].get('tipo') == 'estrada'), key=lambda e: -E['lugares'][e].get('bando', 0))[:2]
    for e in piores:
        if E['lugares'][e].get('bando', 0) >= 4: ef += nova(E, E['lugares'][e]['ponta'][0], f"salteadores {estado.em(E, e)}: os mercadores andam em grupo", 2, ('estrada',), ja=ef)
    if ef: estado.aplica(E, 'gera', ef, texto='as notícias do Dia 1')
    return [f"As notícias do Dia 1: {len([x for x in ef if x[1] == 'noticias'])}."]


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    a = sys.argv[1:]
    if not a or a[0] not in ('ver', 'todas'): print(__doc__); sys.exit()
    E = estado.carrega()
    if a[0] == 'ver':
        lid = a[1] if len(a) > 1 else (E['gente'][estado.eu(E)]['lugar'] if estado.eu(E) else None)
        if lid not in E['lugares']: sys.exit('diga o lugar: `noticias.py ver LUGAR`')
        for d, s, n in chegadas(E, lid): print(f"- Dia {d}: {diz(E, n, s)}")
    else:
        for nid, n in (E['mundo'].get('noticias') or {}).items(): print(f"- {nid} Dia {n['dia']} em {E['lugares'][n['onde']]['nome']}: {n['texto']} · chegou a {len(n['chegou'])} lugares")
