#!/usr/bin/env python3
"""catalogo.py — MOTOR 10, a etapa do Dia 310 (a equipe), a frente CATÁLOGO: NENHUMA HABILIDADE MUDA (o contrato: projeto/etapa_310/DESENHO_EQUIPE.md, seção 9; a regra escrita:
projeto/etapa_310/regra_catalogo.md; os números: tabelas_catalogo.py; a prova: provas_catalogo.py).

O PORQUÊ. Quatorze habilidades do catálogo não tinham quem as lesse: o jogador gastava a vaga, juntava marcas e nada mudava. Este módulo é quem as lê. Ele entra por cima, por ganchos de uma linha no lugar em
que o dado já rola, e a conta que a mesa mostra é a do dado (uma função só para as duas).
  NA LUTA     o Romper a Linha (golpeia e passa para o outro lado), o Ler a Peça (o que o inimigo veste, na linha dele), o Eco de Golpe (o corpo aprende com o golpe que levou)
  NA CENA     o Olho de Avaliador, o Penhor e a Voz da Praça (o fala.py os chama), o Benzimento (`benze`), o Risco do Talho (`talho`)
  NO CAMINHO  a Picada (corta caminho na estrada e no ermo) e a Marcha Longa (o dia de estrada pesa menos)
  NA BANCADA  a Medida Certa (alquimia.py), o Traço Fiel (encanto.py); o Faro de Trilha (caca.py) e o Passo Manso (manha.py) somam no dado de quem os chama
Quem não tem nenhuma delas não sente nada: cada função devolve o que já era.

Uso:
  python3 habilidade.py benze [PID ...]        o Benzimento: um bloco leve, uma vez por dia (sem nomes, benze os da casa que estão ali, até onde o grau deixa)
  python3 habilidade.py talho PEÇA [chance]    o Risco do Talho: estuda a peça Rara ou melhor que está na sua mão (a chance antes; com `chance`, só a conta)
  python3 habilidade.py talhos                 o LIVRO DE TALHOS: os efeitos riscados e quando cada um abre uma obra de novo
  python3 habilidade.py cumpre "o que se fez"  o Penhor: a promessa cumprida (quem prometeu diz ao Mestre, e o Mestre grava)
"""
import sys
if __name__ == '__main__': sys.modules.setdefault('catalogo', sys.modules[__name__])
import tabelas as T
import tabelas_mundo as M
import tabelas_habilidades as H
import tabelas_catalogo as C


def _pt(x): return f"{x:+g}".replace('-', '−').replace('.', ',')
def _pc(x): return f"{round(100 * x)}%"
def _lista(xs): xs = [str(x) for x in xs]; return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' e ' + xs[-1] if xs else ''
def _nomes(E, ps): return _lista([E['gente'][q]['nome'] for q in ps])
def _tem(p, k): return isinstance(p, dict) and isinstance((p.get('habilidades') or {}), dict) and isinstance((p.get('habilidades') or {}).get(k), dict)


def grau(p, k):
    """o grau da habilidade k nesta pessoa, ou −1"""
    import habilidade as HB
    return HB.grau_de(p['habilidades'][k]) if _tem(p, k) else -1


def usou(E, pid, k, chance, venceu, como, onde=None):
    """a habilidade de ofício k agiu num teste desta pessoa: a marca (a dureza pela chance de falhar; a mais dura do dia) e o feito, num evento 'habilidade' logo depois do dado, e a subida, se ela vem.
    Devolve o texto a juntar (as linhas do grau), só do personagem: a da gente vai ao SÓ O MESTRE"""
    import habilidade as HB, estado
    p = E['gente'].get(pid)
    if not _tem(p, k) or p['estado'] != 'vivo': return ''
    ef = HB.marca_uso(E, pid, k, chance, venceu, como)
    if ef: estado.aplica(E, 'habilidade', ef, onde=onde or p.get('lugar'), quem=[pid], texto=f"{p['nome']} usa {HB.nome(k)}: {como}")
    sb = HB.sobe(E, pid, k)
    if not sb: return ''
    if E['gente'][pid].get('jogador'): return '\n' + '\n'.join(sb)
    E['turno']['notas'].extend(f"{E['gente'][pid]['nome']}: {x}" for x in sb); return ''


# ============================================================ A LUTA ============================================================
# ---------- o Romper a Linha ----------
def passagem(S, f, e):
    """para atravessar e: (a casa do outro lado, quem ele atravessa, por que não dá, ou ''). Ninguém passa por quem é maior, nem onde o corredor não tem lugar para mais um. Em campo aberto a casa do outro lado
    pode ter gente deles (o arqueiro atrás do homem da frente): é em cima dele que se cai, como em quem contorna a linha"""
    import luta as L
    s = 1 if e['x'] > f['x'] else -1 if e['x'] < f['x'] else L.frente(f); nx = e['x'] + s
    meio = [o for o in L.inimigos(S, f) if o is e or min(f['x'], nx) < o['x'] < max(f['x'], nx)]
    maior = next((o for o in meio if o.get('ocupa', 1) > f.get('ocupa', 1)), None); larg = S['lugar'].get('largura')
    if maior: return nx, meio, f"{maior['nome']} é maior que ele"
    if larg and any(sum(o.get('ocupa', 1) for o in L.de_pe(S) if o['x'] == x) + f.get('ocupa', 1) > larg for x in {o['x'] for o in meio}): return nx, meio, f"o corredor não deixa passar por {e['nome']}"
    if larg and sum(o.get('ocupa', 1) for o in L.de_pe(S) if o['x'] == nx) + f.get('ocupa', 1) > larg: return nx, meio, f"o corredor está cheio do outro lado de {e['nome']}"
    return nx, meio, ''


def romper_alvos(S, f, perto): return [e for e in perto if not passagem(S, f, e)[2]]


def romper_nao(S, f, alvo=None):
    """o que o Romper pede além do que toda Arte pede: ('nao' ou 'espera', porquê), ou None (pode)"""
    import luta as L, habilidade as HB
    k = 'romper_linha'; w = L.arma_de(S, f); q = HB.n(f, k, 'usos')
    if w['distancia'] or not HB.arma_ok(S, f, k, w): return 'nao', f"{HB.nome(k)} é de corpo a corpo: pede uma arma de perto na mão"
    if (f.get('usos') or {}).get(k, 0) >= q: return 'nao', f"{HB.nome(k)} já saiu {'uma vez' if q == 1 else f'{q} vezes'} nesta luta: é o que o corpo aguenta"
    if f['chao'] or L._nao_anda(S, f): return 'espera', 'preso no lugar, não atravessa ninguém'
    es = [e for e in L.inimigos(S, f) if alvo is None or e['nome'] == alvo]
    pq = [passagem(S, f, e)[2] for e in es]
    if es and all(pq): return ('nao' if alvo and 'maior' in pq[0] else 'espera'), pq[0] if len(set(pq)) == 1 else 'não há por quem passar'
    return None


def rompe(S, f, e):
    """o golpe do Romper já saiu (acertou ou não): f atravessa para o outro lado de e, leva o golpe livre de quem atravessou, e o próximo golpe dele em e entra pelas costas"""
    import luta as L, habilidade as HB
    f['usos']['romper_linha'] = f['usos'].get('romper_linha', 0) + 1
    if f['estado'] != 'pe' or S['fim']: return
    nx, meio, nao = passagem(S, f, e)
    if e['estado'] != 'pe' and e in meio: meio.remove(e)
    if nao or f['chao'] or L._nao_anda(S, f): L.diz(S, f"    {f['nome']} não passa: {nao or 'está preso no lugar'}"); return
    if meio: L._golpe_livre(S, f, 'ao romper', quem=meio)
    if f['estado'] != 'pe' or S['fim']: return
    if f['chao'] or L._nao_anda(S, f): L.diz(S, f"    o golpe segura {f['nome']} deste lado da linha"); return
    f['x'] = nx; f['arte_andou'] = f['turnos_n']; HB._conta(S, 'rompeu')
    if e['estado'] == 'pe': f['costas'] = e['nome']
    L.diz(S, f"    {f['nome']} ROMPE A LINHA: " + (f"está nas costas de {e['nome']} (+{C.COSTAS} no próximo golpe nele)" if e['estado'] == 'pe' else f"passa por cima de {e['nome']}"))


def romper_robo(S, f, inim, pagou):
    """a gente do mundo rompe quando rende: há quem atire ou lance feitiço logo atrás do homem da frente, ou outro dos seus já segura o da frente. Guarda o fôlego e a técnica declarada, como nas outras Artes"""
    import luta as L, habilidade as HB
    k = 'romper_linha'; w = L.arma_de(S, f); fo = HB._arte_custo(S, f, k, w)[0]
    if f['fol'] - (0 if pagou else L._peso(S, f)) - fo < H.ARTE_ROBO_FOLEGO or f.get('acesa') == 'roda' or (f.get('decl') and f.get('decl_ok')) or f.get('guarda'): return None
    melhor = None
    for e in romper_alvos(S, f, HB._arte_ao_alcance(S, f, k, w)):
        s = 1 if e['x'] > f['x'] else -1 if e['x'] < f['x'] else L.frente(f)
        longe = [o for o in inim if o is not e and 0 < (o['x'] - e['x']) * s <= T.PASSO + 2 and (L.arma_de(S, o)['distancia'] or o.get('feiticos'))]
        junto = any(o is not f and L.dist(o, e) <= 1 for o in L.de_pe(S, f['lado']))
        if (longe or junto) and (melhor is None or (len(longe), -e['pv'] / e['pvmax']) > melhor[0]): melhor = ((len(longe), -e['pv'] / e['pvmax']), e['nome'])
    return (melhor[1], None) if melhor else None


def ver_romper(k):
    """o `habilidade.py ver romper`: a Arte que não é de árvore nenhuma"""
    h = H.ARTES[k]; L_ = ['  uma Arte PEQUENA que não é de árvore nenhuma: vem do estalo ou da lição · alvo: um inimigo ao alcance da arma · com toda arma de perto e com as mãos']
    L_ += [f"  {C.rotulo(k, c)}: " + ' · '.join(f"{H.CURTO[i]} {C.valor(k, c, x)}" for i, x in enumerate(v)) for c, v in h['g'].items() if C.rotulo(k, c)]
    if H.HABILIDADES[k].get('medido'): L_.append(f"  a medida ({h['cena']}; a vitória a mais, em pontos): " + ' · '.join(f"{H.CURTO[i]} {x:+.1f}".replace('.', ',').replace('-', '−') for i, x in enumerate(H.HABILIDADES[k]['medido'])))
    return L_


# ---------- o Ler a Peça ----------
def _peca(it, gr):
    """uma peça como o olho no grau gr a lê: a categoria · quanto resta · os efeitos · os cheios e o sinete · a maldição e o encanto · o poder de lenda"""
    import itens
    f = it.get('familia') or it.get('material') or it.get('forma') or it['tipo']
    fem = it['tipo'] == 'armadura' and f != 'couro' or f in itens.FEMININAS + itens.FORMAS_FEM; t = f"{f} {(itens.FEM if fem else T.CATS)[it['cat']]}"
    if gr >= 1: t += f" ({it['dur'][0]} de {it['dur'][1]})"
    mais = []
    if gr >= 2:
        for e in it.get('efeitos') or []:
            if itens.de_preco(e.get('chave')) and gr < H.GM: continue
            mais.append(itens.curta_efeito(e if gr >= 3 else {x: v for x, v in e.items() if x != 'cheio'}, it['cat']))
    if gr >= 3 and it.get('sinete'): mais.append('com sinete')
    if gr >= 4:
        mais += [f"encanto: {T.nome_feitico(x['feitico'])}" for x in it.get('encantos') or []]
        mo = it.get('maldita')
        if isinstance(mo, dict): mais.append(f"MALDITA: {mo.get('nome')}")
    return t + (f" [{', '.join(mais)}]" if mais else '')


def le_pecas(S, f):
    """o que o inimigo f empunha e veste, na linha dele no quadro da luta, se alguém que o jogador comanda sabe ler a peça (o maior grau entre eles); '' para os outros"""
    if not S.get('hab') or f['estado'] != 'pe' or f.get('bicho'): return ''
    import luta as L, habilidade as HB
    ls = [x for x in S['L'] if x['lado'] != f['lado'] and x.get('controla') and x['estado'] == 'pe' and 'ler_peca' in (x.get('hab') or {})]
    if not ls: return ''
    x = max(ls, key=lambda x: HB.g(x, 'ler_peca')); gr = HB.g(x, 'ler_peca'); vistas = []; tr = (f.get('partes') or {}).get('tronco')
    for pc in (f.get('arma'), f.get('escudo'), tr):
        it = S['itens'].get(pc['item']) if isinstance(pc, dict) and isinstance(pc.get('item'), str) else (pc or {}).get('item')
        if isinstance(it, dict) and it.get('tipo') and _peca(it, gr) not in vistas: vistas.append(_peca(it, gr))
    if not vistas: return ''
    w = L.arma_de(S, x); passa = f": a arma de {x['nome']} não passa bem nela, e mirar a fresta pede −{H.num('ler_peca', 'mira', gr)}" if tr and L.inteiro(S, tr['item']) and tr['cat'] > w['cat'] else ''
    return ' · LÊ: ' + ', '.join(vistas) + passa


# ---------- o Eco de Golpe ----------
def ecoa(e, k):
    """a técnica k (a declarada ou a Arte do golpe) feriu e: o corpo dele a guarda, se é uma que ele não sabe e que se copia"""
    if not k or k in e['hab'] or k not in H.HABILIDADES or H.apelao(k): return
    import habilidade as HB
    x = e.setdefault('eco', {}); x[k] = x.get(k, 0) + 1; HB._usa(e, 'eco_golpe')


def eco(E, S, quem):
    """depois da luta (o evento dela já fechou): O ECO DE GOLPE, uma chance por luta, em segredo, de colher a técnica que feriu a pessoa (a que mais a feriu; ferida duas vezes, o dobro). O dado é do mundo
    (estado.sorte): não se rola de novo. No máximo H.ECO_MAX aprendidas assim, e ela pede vaga. Devolve as linhas da mesa"""
    import estado, habilidade as HB
    out = []
    for f in S['L']:
        pid = f.get('id'); ks = f.get('eco')
        if not ks or pid not in quem or f['estado'] == 'morto': continue
        p = E['gente'][pid]; ja = list((p.get('marca') or {}).get('eco') or []); hb = p.get('habilidades') or {}
        ks = {k: q for k, q in ks.items() if k not in hb and (p.get('copias') or {}).get(k, 0) < H.COPIA['tentativas']}
        if p['estado'] != 'vivo' or not _tem(p, 'eco_golpe') or not ks or len(ja) >= H.ECO_MAX: continue
        k = max(sorted(ks), key=lambda k: ks[k]); ch = min(1.0, HB.vale(p, 'eco_golpe', 'chance') * (2 if ks[k] >= 2 else 1)); dia = E['relogio']['dia']
        pegou = estado.sorte(E, f'eco|{pid}|{dia}|{k}').random() < ch; mesa = out if p.get('jogador') else None
        E['turno']['notas'].append(f"(só o Mestre) o Eco de Golpe de {p['nome']}: {HB.nome(k)} o feriu {estado.tantos(ks[k], 'vez', 'vezes')} (a chance {_pc(ch)}): {'o corpo guardou' if pegou else 'não guardou'}")
        if not pegou: continue
        if HB.vagas_livres(p) < 1:
            if mesa is not None: mesa.append(f"  o corpo de {p['nome']} lembrou do golpe que levou ({HB.nome(k)}), mas não há vaga: esqueça uma (`habilidade.py esquece CHAVE`) antes da próxima luta")
            continue
        ef, _ = HB._origem_nova(p, k, 'copia'); ef[1] = pid
        estado.aplica(E, 'habilidade', [ef, ['pessoa', pid, 'marca.eco', 'poe', ja + [k]]], onde=p.get('lugar'), quem=[pid], texto=f"o corpo de {p['nome']} lembra do golpe que levou: aprende {HB.nome(k)}")
        frase = f"★ O ECO DE GOLPE: o corpo de {p['nome']} lembra do golpe que levou: aprendeu {HB.nome(k)} (no Iniciante; {len(ja) + 1} de {H.ECO_MAX} que o eco ensina)"
        if mesa is not None: mesa.append('  ' + frase)
        else: E['turno']['notas'].append('(só o Mestre) ' + frase)
    return out
