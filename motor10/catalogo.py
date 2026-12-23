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


def _alguem(E, k): return any(_tem(p, k) for p in E['gente'].values())


def grau(p, k):
    """o grau da habilidade k nesta pessoa, ou −1"""
    import habilidade as HB
    return HB.grau_de(p['habilidades'][k]) if _tem(p, k) else -1


def usou(E, pid, k, chance, venceu, como, onde=None, dureza=None, diante=None):
    """a habilidade de ofício k agiu num teste desta pessoa (ou, sem dado, num caminho que diz a `dureza` dele): a marca (a mais dura do dia) e o feito, num evento 'habilidade' logo depois do ato, e a subida,
    se ela vem. As linhas do grau vão ao fim do comando (disse); as da gente do mundo, ao SÓ O MESTRE"""
    import habilidade as HB, estado
    p = E['gente'].get(pid)
    if not _tem(p, k) or p['estado'] != 'vivo': return
    ef = HB.marca_uso(E, pid, k, chance, venceu, como, dureza=dureza, diante=diante)
    if ef: estado.aplica(E, 'habilidade', ef, onde=onde or estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} usa {HB.nome(k)}: {como}")
    sb = HB.sobe(E, pid, k)
    if not sb: return
    if E['gente'][pid].get('jogador'): DISSE.extend(sb)
    else: E['turno']['notas'].extend(f"{E['gente'][pid]['nome']}: {x}" for x in sb)


DISSE = []                  # o que agiu sozinho neste comando e a mesa lê no fim dele (o grau que subiu)
ANDOU = {}                  # a Marcha Longa deste comando: {(quem a tem, quem ela poupou): o cansaço}


def disse(E):
    """(o fim de cada comando: ato.ultima_linha, viagem.main) as linhas do que agiu sozinho, uma vez só"""
    L = []
    for h in dict.fromkeys(h for h, _ in ANDOU):
        por = {}
        for (a, q), n in ANDOU.items():
            if a == h: por.setdefault(n, []).append(q)
        L.append(f"A Marcha Longa de {E['gente'][h]['nome']}: o caminho pesou menos (" + '; '.join(f"−{n} de cansaço em {_nomes(E, qs)}" for n, qs in por.items()) + ')')
    L += DISSE; ANDOU.clear(); DISSE.clear(); return L


def nomeia(r, k, v):
    """o que a habilidade k somou no dado que já saiu, pelo nome (o teste.diz escreve "(com o Faro de Trilha +2)")"""
    import habilidade as HB
    if v: r['unica'] = list(r.get('unica') or []) + [(HB.nome(k), v)]
    return r


def chance_do(E, r):
    """a chance que este dado tinha de passar, pela conta que a mesa leu antes dele: é dela que sai a dureza da marca"""
    return T.chance_teste(r['contra'] - r['bonus'] - r['pena'] - r['mais'], E['gente'][r['quem']]['atributos'][r['atributo']])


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


# ============================================================ NA BANCADA ============================================================
def folga(p, k):
    """a falha por pouco que a habilidade k (a Medida Certa, o Traço Fiel) ainda salva: por até quanto"""
    import habilidade as HB
    return HB.vale(p, k, 'erra') if _tem(p, k) else 0


def folga_na_conta(p, c, k):
    """a conta do teste (oficio.conta) com a folga da habilidade k: a chance que a mesa lê é a do dado que rola"""
    n = folga(p, k)
    if n:
        import oficio, habilidade as HB
        c['folga'] = n; c['folga_de'] = HB.nome(k); c['acerta'], c['pouco'], c['perde'] = oficio.chances(c['soma'], c['contra'], folga=n)
    return c


def _chance_obra(p, r, k):
    """a chance que este dado de obra tinha (a Lei do Valor: nenhum dado do atributo), com a folga da habilidade k"""
    import oficio
    return oficio.chances(r['bonus'] + r['pena'] + r['mais'], r['contra'], folga=folga(p, k))[0]


# ---------- a Medida Certa (alquimia.py) ----------
def medida(p, pocao, cat, margem):
    """a leva que saiu com esta margem, nas mãos de quem tem (ou não) a Medida Certa: dict(salva= a falha por pouco que ela segura, mais= as doses a mais). A dose a mais é só da poção até a Rara: nunca do
    elixir, nem do remédio"""
    if not _tem(p, 'medida_certa'): return dict(salva=False, mais=0, deu=0)
    import habilidade as HB, tabelas_bancada as TB
    salva = -folga(p, 'medida_certa') <= margem < 0; n = HB.vale(p, 'medida_certa', 'pocoes')
    cabe = n and (margem >= 0 or salva) and cat <= M.POCAO_ATE and pocao != 'remédio' and pocao not in TB.SO_DO_EPICO
    return dict(salva=salva, mais=(n if margem >= C.BEM else n - 1) if cabe else 0, deu=0)


def doses(n, base, mc):
    """as doses da leva (n: com as únicas; base: sem elas), com a dose a mais da Medida Certa: nunca junto da dose a mais de uma única (vale a maior)"""
    t = base + max(n - base, mc['mais']) if n > base else n + mc['mais']; mc['deu'] = t - n; return t


def medida_rende(p, pocao, cat, q, base):
    """o que o `pede` da leva diz a mais: quantas doses saem com a Medida Certa"""
    v, b = (doses(q, base, medida(p, pocao, cat, m)) for m in (0, C.BEM))
    if pocao == 'remédio' or b == q: return ''
    return f" ({v} pela Medida Certa; {b} se passar por {C.BEM} ou mais)" if v > q else f" ({b} se passar por {C.BEM} ou mais, pela Medida Certa)"


def medida_diz(mc, margem):
    return (f" (faltou {-margem}, e a Medida Certa segura a conta: sai da categoria certa)" if mc['salva'] else '') + (f" ({'uma dose' if mc['deu'] == 1 else str(mc['deu']) + ' doses'} a mais pela Medida Certa)" if mc['deu'] else '')


def mediu(E, pid, r, ok):
    """a leva fechou: a marca da Medida Certa, pela chance que ela tinha"""
    if _tem(E['gente'][pid], 'medida_certa'): usou(E, pid, 'medida_certa', _chance_obra(E['gente'][pid], r, 'medida_certa'), ok, 'fechou uma leva que podia desandar')


# ---------- o Traço Fiel (encanto.py e a pedra de feitiço da bancada.py) ----------
def traco(p, margem): return -folga(p, 'traco_fiel') <= margem < 0
def traco_diz(margem, fim='sai inteira'): return f" (faltou {-margem}, e o Traço Fiel segura a letra: {fim})"


def estrago(p, n):
    """a durabilidade que a gravação que falha tira da peça, na mão de quem tem o Traço Fiel (nunca mais do que já tirava)"""
    return min(n, H.num('traco_fiel', 'dur', grau(p, 'traco_fiel'))) if _tem(p, 'traco_fiel') else n


def gravou(E, pid, r, ok):
    """a gravação fechou: a marca do Traço Fiel, pela chance que ela tinha"""
    if _tem(E['gente'][pid], 'traco_fiel'): usou(E, pid, 'traco_fiel', _chance_obra(E['gente'][pid], r, 'traco_fiel'), ok, 'gravou uma letra difícil')


def conta_gravar(E, pid, it, f, g, mat, pede, A, dq):
    """`encanto.py gravar ITEM FEITICO conta`: o que a gravação pede e a chance dela, sem abrir nada"""
    import estado, oficio, unica_oficio, tabelas_magia_mundo as W
    p = E['gente'][pid]; k = oficio.conta(E, pid, it['cat'], 'encanto', p['lugar'])
    if A: unica_oficio.soma_dita(E, dict(quem=pid, un=A['un']), k)
    if dq: k['mais'] += dq['soma']; k['soma'] += dq['soma']
    k['acerta'], k['pouco'], k['perde'] = oficio.chances(k['soma'], k['contra']); folga_na_conta(p, k, 'traco_fiel')
    mal = 1 - oficio.chance_de(k['contra'] - k['soma'] - (W.MALDITA_FALHA - 1)); d = estrago(p, W.ESTRAGO); carga = p.get('carga', {})
    ess = 'a essência: ' + ', '.join(f"{n} de {estado.nome_bem(x)} (você tem {carga.get(x, 0)})" for x, n in mat.items()) if mat else f"um núcleo {T.CATS[it['cat']]}"
    return dict(texto=f"gravar {T.nome_feitico(f)} (grau {g}) em {it['nome']}: {estado.tantos(pede, 'bloco pesado', 'blocos pesados')} na mesa de runas; {ess}.\nO teste, hoje e aqui: {oficio.diz_conta(k, pouco='sai um grau abaixo', perde='se perde', banca='runas')}\n"
                      f"A que se perde " + (f"tira {d} de durabilidade da peça" if d else 'não estraga a peça') + f"; falhar por {W.MALDITA_FALHA} ou mais ({_pc(mal)}) a deixa MALDITA.")


# ---------- o Ler a Peça fora da luta (itens._janela_mundo, ato.vestir): a maldição que ninguém leu ----------
def _le_maldita(E, it, lid):
    """quem, junto da peça, lê nela a maldição (do Mestre em diante): o personagem, ou quem é da casa dele e está ali; None"""
    import estado
    mo = it.get('maldita'); eu = estado.eu(E)
    if not isinstance(mo, dict) or mo.get('lida') or not eu: return None
    fam = E['gente'][eu].get('casa')
    qs = [q for q, x in E['gente'].items() if (q == eu or fam and x.get('casa') == fam) and x['estado'] == 'vivo' and H.num('ler_peca', 'le', grau(x, 'ler_peca')) and grau(x, 'ler_peca') >= H.GM - 1 and estado.onde(E, q) == lid] if _alguem(E, 'ler_peca') else []
    return max(qs, key=lambda q: (q == eu, grau(E['gente'][q], 'ler_peca'))) if qs else None


def _maldita_diz(E, q, it):
    import maldicao, itens
    mo = it['maldita']; return f"O Ler a Peça de {E['gente'][q]['nome']}: {it['nome']} é MALDITA ({mo['nome']}, {itens.FEM[mo['cat']]}, {mo['tipo']}): quem a puser em uso pega a maldição, e a mão não a larga (quebra: {maldicao.diz_condicao(E, mo['condicao'])})"


def janela_lida(E, it):
    """(itens.py janela ID) a linha da maldição que ninguém leu, para quem tem do Mestre em diante e está junto da peça; '' para os outros"""
    import estado
    lid = estado.onde(E, it['dono']) if it.get('dono') in E['gente'] else it.get('onde'); q = _le_maldita(E, it, lid) if lid else None
    return '\n' + _maldita_diz(E, q, it) if q else ''


def le_antes(E, pid, iid):
    """(ato.vestir) a frase que segura a mão antes de a peça maldita entrar na pele, ou '' """
    import estado
    it = E['itens']['itens'][iid]; q = _le_maldita(E, it, estado.onde(E, pid)); return _maldita_diz(E, q, it) + f". Nada mudou. Para pôr assim mesmo: `ato.py vestir {iid} mesmo`" if q else ''


# ============================================================ NO CAMINHO ============================================================
# ---------- o Faro de Trilha (caca.py: as duas somas do rastro, e a conta que a mesa lê) ----------
def faro(E, p, escuro=False, **x):
    """o que o Faro de Trilha soma no rastro: o do grau e, no escuro, o tanto que ele enxerga pelo cheiro (nunca mais do que o escuro tira, com o que as únicas da pessoa já devolveram)"""
    if not _tem(p, 'faro_trilha'): return 0
    import habilidade as HB, tabelas_caca as K, unica_oficio as UO
    v = HB.vale(p, 'faro_trilha', 'mais')
    if escuro: v += min(HB.vale(p, 'faro_trilha', 'noite'), max(0, -K.RASTRO_ESCURO - (UO.rastro(E, p, escuro=True, **x) - UO.rastro(E, p, escuro=False, **x))))
    return v


def rastreou(E, pid, r, v):
    """o rastro já saiu: o nome do que somou, e a marca (a caça de chefe é rolagem oculta: a marca não conta se passou)"""
    if v: nomeia(r, 'faro_trilha', v); usou(E, pid, 'faro_trilha', chance_do(E, r), r['passou'], 'seguiu um rastro difícil', diante=_companhia(E, pid))


def _companhia(E, pid):
    """quem tem nome e anda com ele agora (quem viu): o segundo feito o pede"""
    m = E['gente'][pid].get('marca') or {}; com = next((m[c].get('com') for c in ('caca', 'viagem', 'masmorra') if isinstance(m.get(c), dict) and m[c].get('com')), None) or []
    return next((E['gente'][q]['nome'] for q in com if E['gente'].get(q, {}).get('estado') == 'vivo'), None)


# ---------- o Passo Manso (manha.py: a conta única da chance e do dado; masmorra, viagem e caça: o encontro) ----------
CALADO = ('escondido', 'escutar')


def passo(p, teste): import habilidade as HB; return HB.vale(p, 'passo_manso', 'mais') if teste in CALADO and _tem(p, 'passo_manso') else 0


def pisou(E, r):
    """(manha.testa, depois do dado) o andar escondido e o escutar de quem tem o Passo Manso: o nome na conta, e a marca"""
    if r['teste'] in CALADO and _tem(E['gente'][r['quem']], 'passo_manso'):
        nomeia(r, 'passo_manso', passo(E['gente'][r['quem']], r['teste'])); usou(E, r['quem'], 'passo_manso', chance_do(E, r), r['passou'], 'andou calado onde não podia fazer barulho', diante=_companhia(E, r['quem']))
    return r


def por_pouco(E, r):
    """o teste calado que falhou por até a folga do Passo Manso: não conseguiu, mas também não se entregou"""
    import habilidade as HB
    p = E['gente'][r['quem']]; return bool(r and r.get('teste') in CALADO and not r['passou'] and _tem(p, 'passo_manso') and -r['margem'] <= HB.vale(p, 'passo_manso', 'feio'))


def _mestre_calado(E, pid): import habilidade as HB; return bool(HB.vale(E['gente'][pid], 'passo_manso', 'antes'))


def calado_ali(E, pid, viu, surp, atento, r, L):
    """(masmorra._ve_quem) a sala com gente dentro, para quem vai na frente com o Passo Manso: a surpresa do encontro ('A' o grupo perde o primeiro turno, 'B' eles)"""
    if viu != 'eles': return surp
    if surp == 'A' and r is not None and por_pouco(E, r): L.append('  Ouviram um passo, e não acharam de onde vinha: ninguém é pego desprevenido (o Passo Manso)'); return None
    if surp is None and atento <= 0 and _mestre_calado(E, pid): L.append(f"  Eles não ouviram {E['gente'][pid]['nome']} chegar: perdem o primeiro turno (o Passo Manso)"); return 'B'
    return surp


def calado(E, pid, enc, L):
    """(caca._encontro, viagem.anda) o bicho que daria com ele por acaso: do Mestre do Passo Manso, é ele quem ouve primeiro"""
    if not enc or not _mestre_calado(E, pid): return enc
    novo = dict(enc, viu='caçador') if enc['viu'] == 'bicho' else dict(enc, viu='nós') if enc['viu'] == 'eles' and enc.get('tipo') == 'bicho' else enc
    if novo is not enc: L.append(f"  O bicho não ouviu {E['gente'][pid]['nome']} chegar (o Passo Manso)")
    return novo


# ---------- a Marcha Longa (ato.passa: o bloco de caminho a pé) ----------
def _perigo(E, lid):
    l = E['lugares'].get(lid) or {}; v = l.get('perigo'); return v if isinstance(v, int) and not isinstance(v, bool) else C.PERIGO_MASMORRA if l.get('tipo') in ('masmorra', 'sala') else 1


def dureza_caminho(E, lid, n):
    """a dureza (1 a 5) do caminho, que não tem dado: o perigo dele (1 a 3), +1 no escuro, +1 se é comprido"""
    return max(1, min(5, _perigo(E, lid) + (E['relogio']['bloco'] in M.ESCUROS) + (n >= C.COMPRIDO['estrada' if E['lugares'][lid].get('tipo') == 'estrada' else 'ermo'])))


def marcha(E, todos, ef):
    """(ato.passa: um bloco de caminho a pé, antes do evento dele) o cansaço que a Marcha Longa tira de quem a tem e de quem anda com ele, até a conta do dia de cada um; nunca abaixo de zero"""
    hs = sorted((q for q in todos if _tem(E['gente'][q], 'marcha_longa')), key=lambda q: -grau(E['gente'][q], 'marcha_longa'))
    if not hs: return []
    dia = E['relogio']['dia']; cobre = {}; out = []
    for h in hs:
        g = grau(E['gente'][h], 'marcha_longa'); n = H.num('marcha_longa', 'cansaco', g)
        for q in [h] + [q for q in todos if q != h and cobre.get(q, (0,))[0] < n][:H.num('marcha_longa', 'quantos', g)]:
            if cobre.get(q, (0,))[0] < n: cobre[q] = (n, h)
    for q, (n, h) in cobre.items():
        p = E['gente'][q]; m = (p.get('marca') or {}).get('marcha'); u = m['n'] if isinstance(m, dict) and m.get('dia') == dia else 0
        if u >= n or p['corpo']['cansaco'] + sum(x[4] for x in ef if x[:4] == ['pessoa', q, 'cansaco', 'soma']) <= 0: continue
        out += [['pessoa', q, 'cansaco', 'soma', -1], ['pessoa', q, 'marca.marcha', 'poe', dict(dia=dia, n=u + 1)]]; ANDOU[(h, q)] = ANDOU.get((h, q), 0) + 1
    return out


def marchou(E, pid):
    """(ato.passa, no fim do ato de caminho) a marca de quem fez o caminho pesar menos"""
    for h in dict.fromkeys(h for h, _ in ANDOU):
        lid = __import__('estado').onde(E, h); usou(E, h, 'marcha_longa', None, True, 'atravessou um caminho comprido e perigoso no escuro', onde=lid, dureza=dureza_caminho(E, lid, C.COMPRIDO['estrada'] if (E['lugares'][lid].get('longe') or 1) >= C.COMPRIDO['estrada'] else E['lugares'][lid].get('longe') or 1), diante=_companhia(E, h))


# ---------- a Picada (viagem.ir, caca._abre e volta, masmorra.descer e sair) ----------
def _de_corte(E, pid):
    """a peça de corte que a pessoa leva com ela (a da mão primeiro), ou None"""
    ls = [it for it in E['itens']['itens'].values() if it.get('dono') == pid and not it.get('onde') and it.get('familia') in C.CORTA and (it.get('dur') or [1])[0] > 0]
    return min(ls, key=lambda it: (not it.get('uso'), it['nome'])) if ls else None


def picada(E, pid, lid, n, com=()):
    """a Picada no caminho até `lid`, a n blocos: dict(quem, g, aberta, ida, volta, cansa, dias), com a `ida` e a `volta` em blocos; ou a frase do que falta, se há quem a tenha; ou None (ninguém a tem, ou ela
    não encurta este caminho). Só se conta: quem a abre é o abre_picada"""
    dia = E['relogio']['dia']; todos = [q for q in [pid] + [c for c in com if c != pid] if E['gente'].get(q, {}).get('estado') == 'vivo']; est = E['lugares'][lid].get('tipo') == 'estrada'
    for q in todos:
        ate = ((E['gente'][q].get('marca') or {}).get('picadas') or {}).get(lid)
        if isinstance(ate, int) and ate >= dia and n >= 2: return dict(quem=q, g=grau(E['gente'][q], 'picada'), aberta=ate, ida=n - 1, volta=n - 1, cansa=0, dias=0)
    ts = sorted((q for q in todos if _tem(E['gente'][q], 'picada')), key=lambda q: -grau(E['gente'][q], 'picada'))
    serve = [q for q in ts if n >= (H.num('picada', 'mata', grau(E['gente'][q], 'picada')) if est else 2)]
    if not serve: return None
    q = next((q for q in serve if _de_corte(E, q)), None)
    if q is None: return f"a Picada não abre: falta a {E['gente'][serve[0]]['nome']} uma peça de corte ({', '.join(C.CORTA)})"
    g = grau(E['gente'][q], 'picada'); return dict(quem=q, g=g, aberta=None, ida=n - 1 if est or H.num('picada', 'ida', g) else n, volta=n - 1, cansa=H.num('picada', 'cansa', g), dias=H.num('picada', 'dias', g))


def abre_picada(E, pid, lid, n, com, reg, ef, L):
    """(ao sair) a Picada deste caminho: põe em `reg` (o registro da saída) quanto a volta encurta, em `ef` os efeitos do mesmo evento, em `L` a linha da mesa; dá a marca. Devolve os blocos da ida"""
    x = picada(E, pid, lid, n, com)
    if x is None: return n
    if isinstance(x, str): L.append(x[:1].upper() + x[1:] + '.'); return n
    import estado
    q = x['quem']; nm = E['gente'][q]['nome']; est = E['lugares'][lid].get('tipo') == 'estrada'; reg['picada'] = n - x['volta']; bl = lambda k: estado.tantos(k, 'bloco')
    conta = f"{bl(x['ida'])}, e não {n}" if est else f"a ida leva {bl(x['ida'])} e a volta {x['volta']}, e não {n}"
    if x['aberta']: L.append(f"Pela picada aberta (até o Dia {x['aberta']}): {conta}."); return x['ida']
    dia = E['relogio']['dia']; ef.append(['pessoa', q, 'cansaco', 'soma', x['cansa']])
    if x['dias']: ef.append(['pessoa', q, 'marca.picadas', 'poe', {**{k: v for k, v in ((E['gente'][q].get('marca') or {}).get('picadas') or {}).items() if v >= dia}, lid: dia + x['dias']}])
    L.append(f"{nm} abre uma PICADA: {conta} (+{x['cansa']} de cansaço em {nm}" + (f"; fica aberta até o Dia {dia + x['dias']}" if x['dias'] else '') + ').')
    usou(E, q, 'picada', None, True, f"abriu a picada {estado.em(E, lid)}", dureza=dureza_caminho(E, lid, n), diante=_companhia(E, q) or next((E['gente'][c]['nome'] for c in com if c != q and c in E['gente']), None))
    return x['ida']


def picada_diz(E, pid, lid, n):
    """a distância com a Picada, para a lista dos caminhos (", 4 pela picada aberta"; ", 4 abrindo a picada"; ", 1 na volta"), ou ''"""
    x = picada(E, pid, lid, n)
    if not isinstance(x, dict): return ''
    return f", {x['ida'] if x['ida'] < n else x['volta']}" + ('' if x['ida'] < n else ' na volta') + (' pela picada aberta' if x['aberta'] else ' abrindo a picada')
