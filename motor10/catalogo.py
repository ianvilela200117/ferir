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
  python3 habilidade.py benze [PESSOA ...]               o Benzimento: um bloco leve, uma vez por dia (sem nomes, benze quem o faz e os da casa que estão ali, até onde o grau deixa)
  python3 habilidade.py talho PEÇA [efeito=CHAVE] [chance]      o Risco do Talho: estuda a peça Rara ou melhor que está à mão, três blocos leves por categoria, e no fim rola (com `chance`, só a conta)
  python3 habilidade.py talhos                           o LIVRO DE TALHOS: os efeitos riscados, e quando cada um abre uma obra de novo (`oficio.py forjar ... molde=CHAVE`)
  python3 habilidade.py cumpre PESSOA "o que se fez"     o Penhor: a promessa cumprida (o Mestre viu cumprir, e grava)
  python3 fala.py conta|pede ... penhor= ate= · ouvem= · oferta      o Penhor, a Voz da Praça e o Olho de Avaliador, no pedido (o fala.py diz como)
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
    if E['gente'][pid].get('jogador'): E.setdefault('_disse', []).extend(sb)
    else: E['turno']['notas'].extend(f"{E['gente'][pid]['nome']}: {x}" for x in sb)


def disse(E):
    """(o fim de cada comando: ato.ultima_linha, viagem.main) as linhas do que agiu sozinho, uma vez só. O que ainda não se disse mora no mundo aberto, fora do save, como o treino dos testes (E['_uso']):
    E['_disse'], o grau que subiu; E['_andou'], a Marcha Longa deste comando, {(quem a tem, quem ela poupou): o cansaço}. De quem anda longe do personagem, a mesa não sabe"""
    import estado
    L = []; andou = E.pop('_andou', None) or {}; eu = estado.eu(E); aqui = estado.onde(E, eu) if eu else None
    for h in dict.fromkeys(h for h, _ in andou):
        if h not in E['gente'] or estado.onde(E, h) != aqui: continue
        por = {}
        for (a, q), n in andou.items():
            if a == h: por.setdefault(n, []).append(q)
        L.append(f"A Marcha Longa de {E['gente'][h]['nome']}: o caminho pesou menos (" + '; '.join(f"−{n} de cansaço em {_nomes(E, qs)}" for n, qs in por.items()) + ')')
    return L + (E.pop('_disse', None) or [])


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
    if S.get('var') and any(L.G.algum('luta.barra', S, f, x) for x in range(f['x'] + s, nx + s, s)): return nx, meio, f"não há passagem do outro lado de {e['nome']}"      # (variedade) a parede, o vão, a coisa que barra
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
    x0 = f['x']; f['x'] = nx; f['arte_andou'] = f['turnos_n']; HB._conta(S, 'rompeu')      # (variedade) x0
    if e['estado'] == 'pe': f['costas'] = e['nome']
    L.diz(S, f"    {f['nome']} ROMPE A LINHA: " + (f"está nas costas de {e['nome']} (+{C.COSTAS} no próximo golpe nele)" if e['estado'] == 'pe' else f"passa por cima de {e['nome']}"))
    L._pisou(S, f, x0, f['nome'])      # (variedade)


def romper_robo(S, f, inim, pagou):
    """a gente do mundo rompe para chegar a quem atira ou lança feitiço atrás do homem da frente, e daí vai nele (`cacado`: luta._decide). Quem rompia e seguia batendo no mesmo homem só pagava o golpe livre: −6
    pontos na cena da técnica, medidos; indo ao arqueiro, +4. Guarda o fôlego e a técnica declarada, como nas outras Artes"""
    import luta as L, habilidade as HB
    k = 'romper_linha'; w = L.arma_de(S, f); fo = HB._arte_custo(S, f, k, w)[0]
    if f['fol'] - (0 if pagou else L._peso(S, f)) - fo < H.ARTE_ROBO_FOLEGO or f.get('acesa') == 'roda' or (f.get('decl') and f.get('decl_ok')) or f.get('guarda') or L._ordem_de(S, f) == 'segurar': return None      # (quem recebeu a ordem de segurar não larga a linha)
    atira = lambda o: L.arma_de(S, o)['distancia'] or bool(o.get('feiticos'))
    if any(o['nome'] == f.get('cacado') or atira(o) and L.dist(f, o) <= max(1, w['alcance']) for o in inim): return None      # já foi, ou já o alcança daqui
    melhor = None
    for e in romper_alvos(S, f, HB._arte_ao_alcance(S, f, k, w)):
        s = 1 if e['x'] > f['x'] else -1 if e['x'] < f['x'] else L.frente(f)
        longe = [o for o in inim if o is not e and 0 < (o['x'] - e['x']) * s <= T.PASSO + 2 and atira(o)]
        if longe and (melhor is None or (len(longe), -e['pv'] / e['pvmax']) > melhor[0]): melhor = ((len(longe), -e['pv'] / e['pvmax']), e['nome'], min(longe, key=lambda o: o['pv'])['nome'])
    if melhor: f['cacado'] = melhor[2]
    return (melhor[1], None) if melhor else None


def ver_romper(k):
    """o `habilidade.py ver romper`: a Arte que não é de árvore nenhuma"""
    h = H.ARTES[k]; L_ = ['  uma Arte PEQUENA que não é de árvore nenhuma: vem do estalo, da lição ou de um mestre · alvo: um inimigo ao alcance da arma · com toda arma de perto e com as mãos']
    L_ += [f"  {C.rotulo(k, c)}: " + ' · '.join(f"{H.CURTO[i]} {C.valor(k, c, x)}" for i, x in enumerate(v)) for c, v in h['g'].items() if C.rotulo(k, c)]
    L_ += H.medida_diz(H.HABILIDADES[k])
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
        ks = __import__('evolui').colhe(p, ks)              # (a equipe, evolui) a que já virou trança não volta (o gravador a recusaria, e a luta não fechava), e a trança dos outros não se colhe de um golpe só
        if p['estado'] != 'vivo' or not _tem(p, 'eco_golpe') or not ks or len(ja) >= H.ECO_MAX: continue
        k = max(sorted(ks), key=lambda k: ks[k]); ch = min(1.0, HB.vale(p, 'eco_golpe', 'chance') * (2 if ks[k] >= 2 else 1)); dia = E['relogio']['dia']
        pegou = estado.sorte(E, f'eco|{pid}|{dia}|{k}').random() < ch; mesa = out if p.get('jogador') else None
        E['turno']['notas'].append(f"(só o Mestre) o Eco de Golpe de {p['nome']}: {HB.nome(k)} o feriu {estado.tantos(ks[k], 'vez', 'vezes')} (a chance {_pc(ch)}): {'o corpo guardou' if pegou else 'não guardou'}")
        if not pegou: continue
        if HB.vagas_livres(p, k) < 1:      # (variedade)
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


def conta_da_gravacao(E, pid, cat, un=None, soma=None, lid=None):
    """(a conta da gravação, a chance de falhar por MALDITA_FALHA ou mais): a do `conta`, e a que se diz ao abrir"""
    import oficio, unica_oficio, tabelas_magia_mundo as W
    k = oficio.conta(E, pid, cat, 'encanto', lid or E['gente'][pid]['lugar'])
    if un: unica_oficio.soma_dita(E, dict(quem=pid, un=un), k)
    if soma: k['mais'] += soma; k['soma'] += soma
    k['acerta'], k['pouco'], k['perde'] = oficio.chances(k['soma'], k['contra']); folga_na_conta(E['gente'][pid], k, 'traco_fiel')
    return k, 1 - oficio.chance_de(k['contra'] - k['soma'] - (W.MALDITA_FALHA - 1))


def conta_gravar(E, pid, it, f, g, mat, pede, A, dq):
    """`encanto.py gravar ITEM FEITICO conta`: o que a gravação pede e a chance dela, sem abrir nada (a mesma conta de `conta_da_gravacao`)"""
    import estado, oficio, unica_oficio, tabelas_magia_mundo as W
    p = E['gente'][pid]; k, mal = conta_da_gravacao(E, pid, it['cat'], A['un'] if A else None, dq['soma'] if dq else None); d = estrago(p, W.ESTRAGO); carga = p.get('carga', {})
    ess = 'a essência: ' + ', '.join(f"{n} de {estado.nome_bem(x)} (você tem {carga.get(x, 0)})" for x, n in mat.items()) if mat else __import__('forja_alta').essencia_diz(E, it['cat'])      # (variedade) as duas portas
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


# ============================================================ NA CENA ============================================================
# ---------- o Penhor (fala.py: `penhor="o que prometo" ate=DIA`, no conta e no pede) ----------
def _marca(p, k): v = (p.get('marca') or {}).get(k); return v if isinstance(v, dict) else {}


def segura(p, penhor): return H.num('penhor', 'segura', grau(p, 'penhor')) if penhor and _tem(p, 'penhor') else 0      # a falha por menos disto, a palavra empenhada salva (0: nada empenhado)
def penhor_chave(penhor): return ('penhor', penhor['o_que'], penhor['ate']) if penhor else ()


def penhor_de(E, pid, ouvinte, op):
    """as opções da ordem de fala viram a promessa {o_que, ate}; None, se nada se prometeu"""
    if not op.get('penhor') and not op.get('ate'): return None
    p = E['gente'][pid]; hoje = E['relogio']['dia']; o = E['gente'].get(ouvinte)
    if not _tem(p, 'penhor'): sys.exit(f"{p['nome']} não tem o Penhor: a promessa não pesa no dado (o que se promete na cena, o Mestre guarda)")
    if not (op.get('penhor') or '').strip() or not str(op.get('ate') or '').isdigit(): sys.exit(f'o Penhor diz o que se promete e o dia em que vence: penhor="o conserto do sino" ate={hoje + 7}')
    if not hoje < int(op['ate']) <= hoje + C.PENHOR_ATE: sys.exit(f"a promessa vence entre amanhã e {C.PENHOR_ATE} dias (do Dia {hoje + 1} ao {hoje + C.PENHOR_ATE}); veio o Dia {op['ate']}")
    ja = _marca(p, 'penhor').get(ouvinte)
    if ja: sys.exit(f"{p['nome']} já deve a palavra a {o['nome'] if o else ouvinte}: \"{ja['o_que']}\", até o Dia {ja['ate']} (uma promessa por pessoa; cumprida: `habilidade.py cumpre {ouvinte} \"o que se fez\"`)")
    return dict(o_que=op['penhor'].strip()[:160], ate=int(op['ate']))


def _palavra(p, ouvinte=None, E=None):
    """(o que ele lembra se a palavra se cumpre, e se ela se quebra). Cumprida com a mesma pessoa outra vez no mesmo mês, vale 1, e na mesma semana, nada: a palavra não é moeda (como o +1 do jeito manso,
    que é um por semana). Quem esqueceu a habilidade ainda deve o que empenhou: vale o Iniciante"""
    g = max(0, grau(p, 'penhor')); mais, menos = H.num('penhor', 'cumprida', g), H.num('penhor', 'quebrada', g)
    if E and ouvinte:
        d = E['relogio']['dia'] - _marca(p, 'palavra').get(ouvinte, -C.MES)
        if d < C.MES: mais = 0 if d < C.PALAVRA_SEMANA else 1
    return mais, menos


def penhor_diz(E, c):
    """a linha do Penhor na conta que vai à mesa"""
    pn = c.get('penhor')
    if not pn: return ''
    a, b = _palavra(E['gente'][c['pid']], c['ouvinte'], E); o = E['gente'][c['ouvinte']]['nome']
    return f"\n  o PENHOR (\"{pn['o_que']}\", até o Dia {pn['ate']}): quem falha por menos de {c['segura']} ganha assim mesmo, e o preço é a promessa. Cumprida, {o} lembra {_pt(a)}; vencida sem cumprir, {_pt(b)}"


def penhor_vale(E, pid, ouvinte, penhor, margem): return (f"faltou {-margem}, e a palavra segura: " if margem < 0 else '') + f"ganha, e o preço é a promessa: \"{penhor['o_que']}\", até o Dia {penhor['ate']}"


def cumpre(E, pid, ouvinte, fez):
    """`habilidade.py cumpre PESSOA "o que se fez"`: a promessa cumprida (o Mestre viu cumprir), até o dia em que ela vence"""
    import estado, gente
    p = E['gente'][pid]; x = _marca(p, 'penhor').get(ouvinte)
    if not x: sys.exit(f"{p['nome']} não deve a palavra a {E['gente'][ouvinte]['nome'] if ouvinte in E['gente'] else ouvinte}")
    if (E['gente'].get(ouvinte) or {}).get('estado') != 'vivo': sys.exit(f"{E['gente'][ouvinte]['nome'] if ouvinte in E['gente'] else ouvinte} já não está vivo para lembrar: a promessa acaba na virada do dia")
    if x.get('quando') == estado.agora(E): sys.exit(f"a palavra acabou de ser dada: ela se cumpre com o que se faz depois dela (passe ao menos um bloco), até o Dia {x['ate']}")
    a, _ = _palavra(p, ouvinte, E); o = E['gente'][ouvinte]; dia = E['relogio']['dia']; resto = {k: v for k, v in _marca(p, 'penhor').items() if k != ouvinte}
    ef = gente.lembra(E, ouvinte, pid, f"cumpriu a palavra: {x['o_que']}", a) if a else []
    estado.aplica(E, 'fala', [['pessoa', pid, 'marca.penhor', 'poe', resto or None], ['pessoa', pid, 'marca.palavra', 'poe', dict(_marca(p, 'palavra'), **{ouvinte: dia})]] + ef, onde=estado.onde(E, pid), quem=[pid, ouvinte],
                  texto=f"{p['nome']} cumpre a palavra dada a {o['nome']} ({x['o_que']}): {fez}")
    return f"A palavra se cumpriu: {x['o_que']}, a {o['nome']}, antes do Dia {x['ate']}. {o['nome']} lembra ({_pt(a)})" + ('' if a > 1 else ' (outra na mesma semana não soma)' if not a else ' (a segunda no mesmo mês vale 1)') + '.'


def _cobra(E):
    """(a virada do dia) a promessa que venceu sem se cumprir: quem ouviu lembra, e o fato que passa de 5 conta em dois"""
    import estado, gente
    for pid, p in list(E['gente'].items()):
        ps = _marca(p, 'penhor')
        for q, x in list(ps.items()):
            o = E['gente'].get(q) or {}; vivo = o.get('estado') == 'vivo' and p['estado'] == 'vivo'
            if vivo and x['ate'] >= E['relogio']['dia']: continue
            ps = {k: v for k, v in ps.items() if k != q}; ef = [['pessoa', pid, 'marca.penhor', 'poe', ps or None]]; n = -_palavra(p)[1]
            if vivo:
                for i, k in enumerate((min(n, M.MEMORIA_PESO), n - M.MEMORIA_PESO)):
                    if k > 0: ef += gente.lembra(E, q, pid, f"quebrou a palavra dada: {x['o_que']}" if not i else 'e a palavra era de mestre', -k)
            estado.aplica(E, 'virada', ef, quem=[pid, q], texto=f"a palavra de {p['nome']} a {o.get('nome', q)} venceu: {x['o_que']}")
            if p.get('jogador'): E['turno']['notas'].append(f"(à mesa) A PALAVRA QUEBRADA: \"{x['o_que']}\" venceu no Dia {x['ate']}, e {o['nome']} não esquece ({_pt(-n)})" if vivo else f"(à mesa) {o.get('nome', q)} morreu, e a promessa (\"{x['o_que']}\") acabou ali")


# ---------- o que fica depois do pedido (fala.pede) ----------
def com_medo(E, quem, pid):
    """a Ameaça Surda: o dia até o qual `quem` não pede, não cobra e não arma nada contra pid (0: não pesa nada)"""
    d = _marca(E['gente'].get(pid) or {}, 'medo').get(quem); return d if isinstance(d, int) and d >= E['relogio']['dia'] else 0


def _medo(E, pid, ouvintes, diz):
    p = E['gente'][pid]; dia = E['relogio']['dia']; ate = dia + H.num('ameaca_surda', 'dias', grau(p, 'ameaca_surda'))
    diz.append(f"{_nomes(E, ouvintes)}, até o Dia {ate}: não pede nada a {p['nome']}, não cobra e não arma nada (a Ameaça Surda)")
    return [['pessoa', pid, 'marca.medo', 'poe', {**{k: v for k, v in _marca(p, 'medo').items() if v >= dia}, **{q: ate for q in ouvintes}}]]


def na_fala(E, pid, ouvinte, fx, c, penhor, usadas, diz):
    """o que o pedido deixa: a promessa aberta, o medo de quem foi ameaçado; e as habilidades que agiram entram na marca da cena"""
    import estado
    p = E['gente'][pid]; ef = []; ganhou = fx in ('bem', 'preco')
    if penhor:
        usadas.append('penhor')
        if fx == 'preco': ef.append(['pessoa', pid, 'marca.penhor', 'poe', dict(_marca(p, 'penhor'), **{ouvinte: dict(penhor, desde=E['relogio']['dia'], quando=estado.agora(E))})])
        elif fx == 'bem': diz.append('a palavra nem foi cobrada: nada fica empenhado')
    if ganhou and c['jeito'] == 'duro' and c['ameaca'] and _tem(p, 'ameaca_surda'): ef += _medo(E, pid, [ouvinte], diz)
    if _tem(p, 'avaliador') and 'avaliador' not in usadas: usadas.append('avaliador')
    return ef


# ---------- o Olho de Avaliador (fala.diz_conta, fala.pede, o regateio) ----------
def no_regateio(p, mais):
    """o que ele soma no regateio, junto da Língua de Feira (o teto das habilidades de fala é o mesmo)"""
    n = H.num('avaliador', 'mais', grau(p, 'avaliador')) if _tem(p, 'avaliador') else 0
    if not n: return mais
    v, t, k = mais if mais else (0, '', None)
    return v + n, (t + ' ' if t else '') + f"o Olho de Avaliador +{n}", k, 'avaliador'


def justo(E, pid, q, degrau):
    """o preço mais baixo, em prata, por que q aceita um pedido deste degrau: o salário de um oficial pelo tamanho do pedido, menos o que ele gosta de quem pede; nunca menos que 1% da bolsa dele"""
    import math, gente
    v = M.SALARIO['oficial'] * C.JUSTO[degrau] * (1 - C.JUSTO_OPINIAO * gente.opiniao(E, q, pid)[0])
    return max(1, math.ceil(max(v, .01 * (E['gente'][q].get('moedas') or 0)) - 1e-9))


def prata_justa(E, pid, q, degrau):
    p = E['gente'][pid]; ve = _tem(p, 'avaliador') and grau(p, 'avaliador') >= 2
    return f"c=prata: {justo(E, pid, q, degrau)}, o mais baixo que se aceita (o Olho de Avaliador)" if ve else 'c=prata (o que ele pedir, dentro do justo)'


def _querer(E, q):
    """o querer de q nesta semana (lido, nunca rolado: o mesmo sorteio que a gente.virada fez no primeiro dia dela): (o que se diz, a matéria que o compra)"""
    import estado, tabelas_regiao as R
    p = E['gente'][q]; Q = R.QUERER.get(p.get('papel')); d = E['relogio']['dia']; x = p.get('querer')
    if Q:
        k = estado.sorte(dict(E, relogio=dict(E['relogio'], dia=d - (d - 1) % M.SEMANA, bloco=0)), f'querer|{q}').choices([a for a, _ in Q], [w for _, w in Q])[0]; diz, bem = C.QUERER_DIZ.get(k, ('', 'comida'))
    else: diz, bem = '', 'comida'
    return (x['o_que'] if isinstance(x, dict) and x.get('o_que') else diz), bem


def oferta_de(E, pid, q, degrau):
    """(do Grão-Mestre) o que faria q dizer sim sem dado: a matéria que ele quer, no valor de C.OFERTA_VALE vezes o preço justo; (bem, quantos), ou None (nada compra o pedido absurdo)"""
    import math, tabelas_mercado as TM
    if degrau == 'absurdo': return None
    bem = _querer(E, q)[1]; alvo = C.OFERTA_VALE * justo(E, pid, q, degrau); nome, _, cat = bem.partition(':'); r = None
    for b in [f'{nome}:{c}' for c in range(3)] if cat else [bem]:      # a matéria melhor, quando a Comum seria uma carroça
        v = TM.base(b)
        if v: r = (b, max(1, math.ceil(alvo / v - 1e-9)))
        if r and r[1] <= C.OFERTA_CARGA: break
    return r


def _tres(E, c, g):
    """a chance dos três jeitos, lado a lado (do Aprendiz, com o que ofende); no negócio, também a de um, dois e três passos"""
    import fala
    f = lambda j, d: fala.conta(E, c['pid'], c['ouvinte'], d, j, c['caminho'], c['ameaca'], c['veio']['mais_hab'], c['veio']['vont_ouvinte'], penhor=c.get('penhor')); mal = lambda x: f" (ofende {fala._pct(x['ofende'])})" if g >= 1 and x['ofende'] >= .005 else ''
    L = [' · '.join(f"{j} {fala._pct(x['passa'])}{mal(x)}" for j, x in ((j, f(j, c['degrau'])) for j in H.FALA_JEITOS))]
    if c['caminho'] == 'negocio' and g >= 2: L.append(' · '.join(f"{H.FALA_DIZ[d]} {fala._pct(f(c['jeito'], d)['passa'])}" for d in H.FALA_ORDEM[:3]))
    return L


def avalia(E, c):
    """as linhas que o Olho de Avaliador do personagem põe na conta do pedido: cada grau lê mais uma coisa"""
    p = E['gente'][c['pid']]; q = c.get('ouvinte')
    if not p.get('jogador') or not _tem(p, 'avaliador') or (q and q not in E['gente']): return ''
    import gente
    g = grau(p, 'avaliador'); L = _tres(E, c, g)
    if q:
        o = E['gente'][q]['nome']
        if g >= 2 and not c.get('preco_diz'): L.append(f"um sim com um preço sai, em prata, por {justo(E, c['pid'], q, c['degrau'])}")
        if g >= 3: w = _querer(E, q)[0]; L.append(f"esta semana {o} quer {w}" if w else f"esta semana {o} não quer nada de ninguém")
        if g >= 4: m = gente.opiniao(E, q, c['pid'])[1]; L.append(f"o que mais pesa em {o}: {m[0]}" if m else f"{o} não guarda nada de {p['nome']}")
        x = oferta_de(E, c['pid'], q, c['degrau']) if g >= 5 else None
        if x: L.append(f"diz sim sem dado por {_quanto(x)}: `fala.py pede {q} {c['degrau']} \"o que\" oferta`")
    return '\n  o OLHO DE AVALIADOR: ' + '\n    '.join(L)


def _quanto(x): import estado; return f"{x[1]} de {estado.nome_bem(x[0])}"


def oferta(E, pid, q, degrau, o_que, so_conta=False):
    """a oferta que dispensa o dado (o Olho de Avaliador do Grão-Mestre): o pedido vale "com um preço", e o preço é a matéria, que fica no lugar"""
    import fala, estado
    p = E['gente'][pid]; degrau = fala.degrau_de(degrau)
    if grau(p, 'avaliador') < H.GM: sys.exit('a oferta que dispensa o dado é do Olho de Avaliador do Grão-Mestre')
    p, o = fala._presentes(E, pid, q, degrau); c = fala.conta(E, pid, q, degrau); x = oferta_de(E, pid, q, degrau)
    if c['surdo']: sys.exit(fala.diz_conta(E, c))
    if not x: sys.exit(f"nada compra um pedido absurdo: {o['nome']} só o ouve no dado")
    bem, n = x; tem = (p.get('carga') or {}).get(bem, 0)
    if so_conta: return f"{o['nome']} diz sim sem dado, a um pedido {H.FALA_DIZ[degrau]}, por {_quanto(x)} (você tem {tem:g})."
    if tem < n: sys.exit(f"a oferta é de {_quanto(x)}; {p['nome']} tem {tem:g}")
    lid = estado.onde(E, pid)
    estado.aplica(E, 'fala', [['pessoa', pid, f'carga.{bem}', 'soma', -n], ['estoque', lid, bem, 'soma', n]] + fala._marcas_fala(E, pid, c, ['avaliador']), onde=lid, quem=[pid, q],
                  texto=f"{p['nome']} oferece {_quanto(x)} a {o['nome']}, que diz sim: {o_que} ({H.FALA_DIZ[degrau]})")
    import habilidade as HB
    return '\n'.join([f"{p['nome']} põe {_quanto(x)} na frente de {o['nome']}, que diz sim: {o_que} (pedido {H.FALA_DIZ[degrau]}, sem dado: o preço já foi)."] + HB.sobe_mesa(E, pid))


# ---------- a Voz da Praça (fala.py: `ouvem=ID,ID` ou `ouvem=todos`) ----------
def _praca_quem(E, pid, q, degrau, ouvem):
    import fala, estado, gente
    p = E['gente'][pid]; g = grau(p, 'voz_praca'); n = H.num('voz_praca', 'ouvem', g); lid = estado.onde(E, pid)
    if ouvem.strip() == 'todos':
        m = p.get('marca') or {}; hoje = E['relogio']['dia']; ne = lambda k: (m.get('nao') or {}).get(k) or {}
        cs = [k for k, x in E['gente'].items() if k not in (pid, q) and x.get('estado') == 'vivo' and x.get('papel') not in (None, 'criança') and estado.onde(E, k) == lid and not x.get('jogador') and (m.get('surdo') or {}).get(k) != hoje
              and not (ne(k).get('dia') == hoje and H.FALA_ORDEM.index(degrau) <= ne(k).get('degrau', -1)) and gente.opiniao(E, k, pid)[0] > H.FALA_SURDO]
        ids = [q] + sorted(cs, key=lambda k: (-gente.opiniao(E, k, pid)[0], k))[:n - 1]
    else: ids = list(dict.fromkeys([q] + [x.strip() for x in ouvem.split(',') if x.strip()]))
    if len(ids) > n: sys.exit(f"a voz de {p['nome']} alcança {n} de uma vez (a Voz da Praça no {H.GRAUS[g]}); vieram {len(ids)}")
    if len(ids) < 2: sys.exit('a Voz da Praça é para dois ou mais que ouvem (com um só, é o pedido de sempre)')
    for k in ids: fala._presentes(E, pid, k, degrau)
    return ids


def praca(E, pid, q, degrau, o_que, ouvem, jeito='firme', caminho=None, ameaca=False, so_conta=False):
    """UM DADO SÓ PARA QUANTOS OUVEM: cada um o ouve com a conta dele (a Vontade, a opinião, o que ele sente por quem fala), e a mesa vê a chance de cada um antes. Uma vez por dia; e quem falha com um falha na
    frente de todos"""
    import fala, estado, teste, habilidade as HB, unica_gente
    p = E['gente'][pid]; degrau = fala.degrau_de(degrau); jeito = fala._jeito(jeito); dia = E['relogio']['dia']
    if not _tem(p, 'voz_praca'): sys.exit(f"{p['nome']} não tem a Voz da Praça: pede a uma pessoa de cada vez")
    if p['habilidades']['voz_praca'].get('usada') == dia: sys.exit('a Voz da Praça já saiu hoje (uma vez por dia)')
    ids = _praca_quem(E, pid, q, degrau, ouvem); cs = {k: fala.conta(E, pid, k, degrau, jeito, caminho, ameaca) for k in ids}; mudo_ = [k for k in ids if cs[k]['surdo']]
    if mudo_: sys.exit(f"{_nomes(E, mudo_)}: não ouve pedido nenhum de {p['nome']} (a opinião). Fale aos outros")
    c0 = cs[ids[0]]; chave = fala._chave('praca', degrau, jeito, caminho or '', bool(ameaca), ','.join(ids)); lid = estado.onde(E, pid)
    como = f"fala.py conta {q} {degrau} ouvem={','.join(ids[1:])} jeito={jeito}" + (f' caminho={caminho}' if caminho else '') + (' ameaca' if ameaca else '')
    pre = fala.diz_conta(E, c0) + f"\n  A PRAÇA: um dado só, e {len(ids)} ouvem, cada um com a conta dele: " + ' · '.join(f"{E['gente'][k]['nome']} {fala._pct(x['passa'])}" + (f" (ofende {fala._pct(x['ofende'])})" if x['ofende'] >= .005 else '') for k, x in cs.items()) \
        + f"\n  quem falha com um falha na frente de todos ({_pt(C.PRACA_FALHA)} com quem ouviu); uma vez por dia"
    if so_conta: return fala.mostra(E, pid, chave, c0, pre)
    fala._visto(E, pid, chave, c0, como)
    r = teste.rola(E, f"fala à praça: {o_que} ({H.FALA_DIZ[degrau]}, {jeito})", c0['atributo'], c0['cd'], mais=c0['mais'], quem=pid); fala._treina_jeito(E, pid, c0)
    fx = {}; diz = []
    for k, c in cs.items():
        m = r['total'] - c0['mais'] + c['mais'] - c['cd']; f = fala._faixa(m, jeito, c['pf']); fx[k] = 'nao' if f == 'ofende' and not unica_gente.ofende(E, p, jeito, m) else f
    por = {f: [k for k in ids if fx[k] == f] for f in ('bem', 'preco', 'nao', 'ofende')}; sim = por['bem'] + por['preco']; nao = por['nao'] + por['ofende']; ganhou = len(sim) > len(nao); d = H.FALA_ORDEM.index(degrau); m0 = p.get('marca') or {}
    ef = [['pessoa', pid, 'hab.voz_praca', 'usada', dia]]; manso = {}; fio = _tem(p, 'fio_conversa')
    for k in ids:
        peso = C.PRACA_FALHA if nao else 0
        if fx[k] == 'bem' and jeito == 'manso' and not (isinstance(_marca(p, 'manso').get(k), int) and dia - _marca(p, 'manso')[k] < H.FALA_MANSO_SEMANA): peso += H.FALA_MEMORIA['manso']; manso[k] = dia
        if k in sim and jeito == 'duro': peso += H.FALA_MEMORIA['duro']
        if fx[k] == 'nao' and (degrau in ('grande', 'absurdo') or jeito == 'duro'): peso += H.FALA_MEMORIA['nao_grande']
        if fx[k] == 'ofende': peso += H.FALA_MEMORIA['ofende']
        if fio and c0['fios'] >= H.FIO_DEGRAU: peso -= 1      # (o conferente) o preço do Fio da Conversa é o de sempre: o terceiro fio pesa em cada um, e o que rompe quem disse não lembra
        if fio and c0['fios'] and not ganhou and k in nao: peso -= 1
        ef += fala._memoria(E, pid, k, peso, f"{o_que} ({H.FALA_DIZ[degrau]}, à praça, {'ganhou' if k in sim else 'não'})")
    if fio and c0['fios'] >= H.FIO_DEGRAU: diz.append('o terceiro fio pesa: quem ouviu sente a pressão (−1)' + ('; com 3 fios, o pedido vale um degrau acima (sem subir a CD)' if ganhou else ''))
    if fio and c0['fios'] and not ganhou: diz.append('o fio rompe, e quem disse não lembra (−1)')
    if manso: ef.append(['pessoa', pid, 'marca.manso', 'poe', dict(_marca(p, 'manso'), **manso)])
    if por['ofende']: ef.append(['pessoa', pid, 'marca.surdo', 'poe', dict(_marca(p, 'surdo'), **{k: dia for k in por['ofende']})])
    if por['nao']: ef.append(['pessoa', pid, 'marca.nao', 'poe', dict(_marca(p, 'nao'), **{k: dict(dia=dia, degrau=d) for k in por['nao']})])
    usadas = ['voz_praca'] + [k for k in ('avaliador',) if _tem(p, k)] + (['palavra_firme'] if jeito == 'duro' and _tem(p, 'palavra_firme') else [])
    if jeito == 'duro' and ameaca and _tem(p, 'ameaca_surda'):
        usadas.append('ameaca_surda')
        if sim: ef += _medo(E, pid, sim, diz)
    if _tem(p, 'fio_conversa') and (c0['fios'] or ganhou):      # a praça é uma conversa só: um fio a mais, ou o fio rompe
        usadas.append('fio_conversa'); ef.append(['pessoa', pid, 'marca.fio', 'poe', dict(lugar=lid, dia=dia, n=min(H.num('fio_conversa', 'fios', grau(p, 'fio_conversa')), c0['fios'] + 1)) if ganhou else None])
    ef += fala._marcas_fala(E, pid, dict(c0, passa=sum(c['passa'] for c in cs.values()) / len(cs)), usadas, ganhou, diante=E['gente'][ids[0]]['nome'])
    if sim: ef += _corre(E, pid, lid, o_que, len(sim), len(ids), ef)
    estado.aplica(E, 'fala', ef, onde=lid, quem=[pid] + ids, texto=f"{p['nome']} fala à praça {estado.de(E, lid)}: {o_que} ({H.FALA_DIZ[degrau]}, {jeito}); {len(sim)} de {len(ids)} dizem sim")
    conta_ = [f"{len(por['bem'])} {'diz' if len(por['bem']) == 1 else 'dizem'} sim ({_nomes(E, por['bem'])})"] if por['bem'] else []
    conta_ += [f"{len(por['preco'])} com um preço ({_nomes(E, por['preco'])})"] if por['preco'] else []
    conta_ += [f"{len(por['nao'])} não ({_nomes(E, por['nao'])})"] if por['nao'] else []
    conta_ += [f"{len(por['ofende'])} se ofende{'m' if len(por['ofende']) > 1 else ''} ({_nomes(E, por['ofende'])})"] if por['ofende'] else []
    txt = pre + '\n' + teste.diz(E, r) + f"\n  {len(ids)} ouvem: " + ' · '.join(conta_) + '.' + (f"\n  Falhou na frente de todos: {_pt(C.PRACA_FALHA)} na lembrança de cada um que ouviu." if nao else '') + ''.join(f"\n  {x}." for x in diz) + ('\n  A voz corre: a notícia já chegou uma estrada adiante.' if sim else '')
    if por['preco']:
        import turno
        try: txt += '\n  ' + turno.pergunta(E, f"{_nomes(E, por['preco'])} aceita{'m' if len(por['preco']) > 1 else ''} o pedido ({o_que}), com um preço: qual?", ['a=um favor (cobrado depois)', 'b=um prazo (fica para outro dia)', 'c=prata: ' + str(sum(justo(E, pid, k, degrau) for k in por['preco'])) + ' ao todo' if grau(p, 'avaliador') >= 2 else 'c=prata (o que pedirem, dentro do justo)', 'd=desisto do pedido a eles'])
        except SystemExit: pass
    sb = HB.sobe_mesa(E, pid)
    return txt + ('\n' + '\n'.join(sb) if sb else '')


def _corre(E, pid, lid, o_que, n, de, ja):
    """a notícia da praça anda uma estrada a mais: no mesmo dia, já chegou aos vizinhos"""
    import noticias, regiao, estado
    ef = noticias.nova(E, lid, f"{E['gente'][pid]['nome']} falou à praça {estado.de(E, lid)} ({o_que}), e {n} de {de} disseram sim", 1, ('fala',), ja=ja, quem=pid)
    for x in ef:
        if x[:2] == ['mundo', 'noticias']:
            for y, _, _, aberta in regiao.grafo(E).get(x[4]['onde'], []):
                if aberta: x[4]['chegou'].setdefault(y, [E['relogio']['dia'], 1])
    return ef


def fala_ordem(E, pid, pos, op, jeito, caminho, ameaca, so_conta):
    """(o comando do fala.py) o conta e o pede com `ouvem=` (a Voz da Praça) ou com `oferta` (o Olho de Avaliador do Grão-Mestre)"""
    of = 'oferta' in pos; pos = [x for x in pos if x != 'oferta']; o_que = pos[3] if len(pos) > 3 else ''
    if len(pos) < 3 or not (so_conta or o_que): sys.exit('a ordem: `fala.py conta PESSOA DEGRAU ouvem=PESSOA,PESSOA` (ou ouvem=todos), e depois `fala.py pede PESSOA DEGRAU "o que" ouvem=...`')
    if pos[1] not in E['gente']: sys.exit(f'não há a pessoa "{pos[1]}"')
    if op.get('penhor') and op.get('ouvem'): sys.exit('a palavra se empenha a uma pessoa: o Penhor não vai na Voz da Praça')
    return oferta(E, pid, pos[1], pos[2], o_que, so_conta) if of else praca(E, pid, pos[1], pos[2], o_que, op['ouvem'], jeito, caminho, ameaca, so_conta)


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
    """o rastro já saiu: o nome do que somou, e a marca (na caça de chefe a rolagem é oculta, e a marca não pode contar o que o dado escondeu: vem como a de quem não achou)"""
    if v: nomeia(r, 'faro_trilha', v); usou(E, pid, 'faro_trilha', chance_do(E, r), r['passou'] and not r.get('oculto'), 'seguiu um rastro difícil', diante=_companhia(E, pid))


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
    dia = E['relogio']['dia']; cobre = {}; out = []; andou = E.setdefault('_andou', {})
    for h in hs:
        g = grau(E['gente'][h], 'marcha_longa'); n = H.num('marcha_longa', 'cansaco', g)
        for q in [h] + [q for q in todos if q != h and cobre.get(q, (0,))[0] < n][:H.num('marcha_longa', 'quantos', g)]:
            if cobre.get(q, (0,))[0] < n: cobre[q] = (n, h)
    for q, (n, h) in cobre.items():
        p = E['gente'][q]; m = (p.get('marca') or {}).get('marcha'); u = m['n'] if isinstance(m, dict) and m.get('dia') == dia else 0
        if u >= n or p['corpo']['cansaco'] + sum(x[4] for x in ef if x[:4] == ['pessoa', q, 'cansaco', 'soma']) <= 0: continue
        out += [['pessoa', q, 'cansaco', 'soma', -1], ['pessoa', q, 'marca.marcha', 'poe', dict(dia=dia, n=u + 1)]]; andou[(h, q)] = andou.get((h, q), 0) + 1
    return out


def marchou(E, pid):
    """(ato.passa, no fim do ato de caminho) a marca de quem fez o caminho pesar menos"""
    for h in dict.fromkeys(h for h, _ in E.get('_andou') or {}):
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


def _folha_tira(E, pid, lid, n, L):      # (variedade)
    """(variedade) o caminho desenhado na folha: 1 bloco a menos na ida (a folha errada, 1 a mais); não soma com a Picada"""
    import estado, ganchos as G
    t = estado.da_etapa('terras') if G.vale(E) else None; f = getattr(t.parte('passado') if t else None, 'menos', None); x = f(E, pid, lid, n) if f else 0
    if x: L.append(f"Pela folha: a ida leva {estado.tantos(n - x, 'bloco')}, e não {n}." + ('' if x > 0 else ' O caminho dela estava errado.'))
    return x


def abre_picada(E, pid, lid, n, com, reg, ef, L):
    """(ao sair) a Picada deste caminho: põe em `reg` (o registro da saída) quanto a volta encurta, em `ef` os efeitos do mesmo evento, em `L` a linha da mesa; dá a marca. Devolve os blocos da ida"""
    x = picada(E, pid, lid, n, com)
    if x is None: return n - _folha_tira(E, pid, lid, n, L)      # (variedade) a folha desenhada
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


# ============================================================ NA CASA E NA FORJA ============================================================
# ---------- o Benzimento (estado.firmeza, estado.lutador) ----------
def benzido(E, p):
    """o que o Benzimento soma agora na coragem e na Firmeza contra maldição desta pessoa. Vale até o amanhecer: a virada da noite, que é quando a maldição anda, ainda o leva"""
    import estado
    m = _marca(p, 'benzimento'); return m['n'] if isinstance(m.get('ate'), int) and estado.agora(E) <= m['ate'] else 0


def _da_casa(E, pid):
    """os da casa que estão ali: quem anda com ele, os companheiros, os laços e quem leva o mesmo nome de casa"""
    import estado
    p = E['gente'][pid]; m = p.get('marca') or {}; lid = estado.onde(E, pid); com = next((m[c].get('com') for c in ('caca', 'viagem', 'masmorra') if isinstance(m.get(c), dict)), None) or []
    ids = list(com) + list(p.get('lacos') or {}) + sorted(k for k, q in E['gente'].items() if p.get('casa') and q.get('casa') == p['casa'])
    return [k for k in dict.fromkeys(ids) if k != pid and (E['gente'].get(k) or {}).get('estado') == 'vivo' and estado.onde(E, k) == lid]


def _benze_diz(E, pid, ids):
    """a frase de quem benze: Irania se benze, e benze Onofre e Dalva"""
    os_ = [q for q in ids if q != pid]; eu = E['gente'][pid]['nome']
    return f"{eu} benze {_nomes(E, os_)}" if pid not in ids else f"{eu} se benze" + (f", e benze {_nomes(E, os_)}" if os_ else '')


def benze(E, pid, quem=()):
    """o BENZIMENTO: um bloco leve, uma vez por dia. A marca vem do que se vai enfrentar: a maldição de quem se benze, o perigo do lugar"""
    import estado, ato, habilidade as HB
    p = E['gente'][pid]; estado.sem_luta(E)
    if p['estado'] != 'vivo' or not _tem(p, 'benzimento'): sys.exit(f"{p['nome']} não tem o Benzimento")
    if p['habilidades']['benzimento'].get('usada') == E['relogio']['dia']: sys.exit('o Benzimento já saiu hoje (uma vez por dia)')
    g = grau(p, 'benzimento'); n = H.num('benzimento', 'mais', g); cabem = H.num('benzimento', 'pessoas', g); lid = estado.onde(E, pid); ids = list(dict.fromkeys(quem)) if quem else ([pid] + _da_casa(E, pid))[:cabem]
    for q in ids:
        x = E['gente'].get(q) or sys.exit(f'não há a pessoa "{q}"')
        if x['estado'] != 'vivo' or estado.onde(E, q) != lid: sys.exit(f"{x['nome']} não está ali: benze-se quem está à frente")
    if len(ids) > cabem: sys.exit(f"o Benzimento no {H.GRAUS[g]} alcança {cabem} de uma vez (vieram {len(ids)})")
    com = [q for q in ids if q != pid]; _, pq = ato.passa(E, pid, C.BENZE_BLOCOS, 'rito', esforco='leve', com=com, texto=_benze_diz(E, pid, ids), para=False, uso='prece')
    if E['gente'][pid]['estado'] != 'vivo': return pq or ''
    p = E['gente'][pid]; dia = E['relogio']['dia']; ate = dia * M.BLOCOS_DIA; mal = max([m.get('cat', 0) + 1 for q in ids for m in E['gente'][q].get('maldicoes') or [] if isinstance(m, dict)] + [0])
    fortes = [q for q in ids if benzido(E, E['gente'][q]) > n]      # (o conferente) quem já está sob a bênção mais forte fica com ela, até o amanhecer DELA: a mão fraca não a estica
    ef = [['pessoa', q, 'marca.benzimento', 'poe', dict(ate=ate, n=n)] for q in ids if E['gente'][q]['estado'] == 'vivo' and q not in fortes] + [['pessoa', pid, 'hab.benzimento', 'usada', dia]]
    ef += __import__('ramos_altar').benzeu(E, pid, lid) if __import__('ganchos').vale(E) and __import__('ramos').PARTES else []      # (variedade)
    ef += HB.marca_uso(E, pid, 'benzimento', None, True, 'benzeu os seus antes do pior', dureza=max(1, min(5, max(mal, _perigo(E, lid)))), diante=next((E['gente'][q]['nome'] for q in com), None))
    estado.aplica(E, 'habilidade', ef, onde=lid, quem=ids, texto=f"{_benze_diz(E, pid, ids)} ({_pt(n)} até o amanhecer do Dia {dia + 1})")
    return '\n'.join([f"{_benze_diz(E, pid, ids)}: {_pt(n)} na coragem e na Firmeza contra maldição, até o amanhecer do Dia {dia + 1}." + (f" {_nomes(E, fortes)} já {'estão' if len(fortes) > 1 else 'está'} sob uma bênção mais forte, e {'ficam' if len(fortes) > 1 else 'fica'} com ela até ela acabar." if fortes else '') + (f' PAROU: {pq}' if pq else '')] + HB.sobe_mesa(E, pid))


# ---------- o Risco do Talho (oficio.forjar e oficio.pede: `molde=CHAVE`) ----------
def _nome_ef(k): import tabelas_efeitos as TE; return TE.EFEITOS[k]['nome']


def _riscaveis(it):
    """os efeitos de regra da peça que se deixam riscar (o de número qualquer ferreiro sabe; o defeito e a Sede não se copiam)"""
    import tabelas_efeitos as TE
    return [e['chave'] for e in it.get('efeitos') or [] if isinstance(e, dict) and TE.de_luta(e.get('chave')) and not TE.de_numero(e['chave']) and not TE.escolhe_nao(e['chave'])]


def talho(E, pid, iid, efeito=None, so_conta=False):
    """o RISCO DO TALHO: um dia de estudo por categoria da peça (até C.RISCO_BLOCOS blocos por vez; a conta fica guardada), e no fim um dado: passou, o efeito de regra dela entra no livro. Três tentativas por peça"""
    import estado, ato, oficio, atributos, corpo, teste, habilidade as HB, tabelas_efeitos as TE
    p = estado.presente(E, pid, 'estudar uma peça'); it = E['itens']['itens'].get(iid) or sys.exit(f'não há a peça "{iid}"'); dono = E['gente'].get(it.get('dono')) or {}
    if not _tem(p, 'risco_talho'): sys.exit(f"{p['nome']} não tem o Risco do Talho")
    if it.get('onde') or not (it.get('dono') == pid or dono.get('estado') == 'vivo' and estado.onde(E, it['dono']) == p['lugar']): sys.exit(f"{it['nome']} não está à mão: estuda-se a peça própria, ou a de quem está ali e a empresta")
    if it.get('dono') != pid and __import__('gente').opiniao(E, it['dono'], pid)[0] < C.RISCO_EMPRESTA: sys.exit(f"{dono['nome']} não empresta {it['nome']} a {p['nome']}: estudar pede a peça na mão por um dia ou mais, e quem não gosta de você não a larga (opinião {C.RISCO_EMPRESTA} ou mais)")
    if it['cat'] < C.RISCO_DE: sys.exit(f"o Risco do Talho estuda a peça {oficio.FEM[C.RISCO_DE]} ou melhor ({it['nome']} é {oficio.FEM[it['cat']]})")
    todos = _riscaveis(it); ks = [k for k in todos if k not in (p.get('talhos') or [])]
    if not todos: sys.exit(f"{it['nome']} não tem efeito de regra: não há talho a riscar")
    if not ks: sys.exit(f"o livro de {p['nome']} já guarda o que {it['nome']} ensina ({_lista(_nome_ef(k) for k in todos)})")
    k = TE.chave(efeito) if efeito else ks[0]
    if k not in ks: sys.exit(f"\"{efeito}\" não é talho a riscar de {it['nome']} (os que há: {', '.join(ks)})")
    t = _marca(p, 'talho_tentou').get(iid, 0)
    if t >= C.RISCO_TENTATIVAS: sys.exit(f"{p['nome']} já tentou {C.RISCO_TENTATIVAS} vezes com {it['nome']}: ela não ensina mais nada")
    a = C.RISCO_ATRIBUTO; mais = H.num('risco_talho', 'mais', grau(p, 'risco_talho')) + oficio.mao(p, 'forja') + t * C.RISCO_APRENDE; contra = T.cd(C.RISCO_CD[0] + C.RISCO_CD[1] * it['cat'])
    bl = atributos.estudo(E, pid, C.RISCO_BLOCOS * it['cat']); m = _marca(p, 'talho_estudo'); feito = min(bl, m['n']) if m.get('item') == iid else 0
    ch = lambda: T.chance_teste(contra - T.bonus(E['gente'][pid]['atributos'][a]) - corpo.pena(E['gente'][pid], estado.agora(E)) - mais, E['gente'][pid]['atributos'][a])
    conta = f"{_nome_ef(k)}, de {it['nome']}: {estado.tantos(bl, 'bloco leve', 'blocos leves')} de estudo ({feito} já feitos); depois, 2d20 {_pt(mais)} (a mão de forja e o talho{', e o que já se viu dela' if t else ''}) e a {a}, contra {contra}: {_pc(ch())} de riscar. Tentativa {t + 1} de {C.RISCO_TENTATIVAS}"
    if so_conta: return conta + '.'
    vez = min(C.RISCO_BLOCOS, bl - feito)
    nb, pq = ato.passa(E, pid, vez, 'estudar', esforco='leve', mais=lambda i: [['pessoa', pid, 'marca.talho_estudo', 'poe', dict(item=iid, n=feito + i + 1)]], texto=f"{p['nome']} estuda o talho de {it['nome']}", uso='estudo')
    para = f' PAROU: {pq}' if pq else ''
    if feito + nb < bl or E['gente'][pid]['estado'] != 'vivo': return f"{conta}.\n{p['nome']} estuda {it['nome']}: {feito + nb} de {bl} blocos.{para}"
    pc = ch(); r = teste.rola(E, f"riscar o talho de {it['nome']} ({_nome_ef(k)})", a, contra, mais=mais, quem=pid); p = E['gente'][pid]
    ef = [['pessoa', pid, 'marca.talho_estudo', 'poe', None], ['pessoa', pid, 'marca.talho_tentou', 'poe', {**_marca(p, 'talho_tentou'), iid: t + 1}]] + ([['pessoa', pid, 'talho', 'junta', k]] if r['passou'] else [])
    estado.aplica(E, 'habilidade', ef, onde=p['lugar'], quem=[pid], texto=f"{p['nome']} {'risca' if r['passou'] else 'não acha'} o talho de {it['nome']} ({_nome_ef(k)})")
    usou(E, pid, 'risco_talho', pc, r['passou'], f"riscou o talho de {it['nome']}", diante=dono.get('nome') if it.get('dono') != pid else None)
    fim = f"O LIVRO DE TALHOS ganha {_nome_ef(k)}: `oficio.py forjar PEÇA CATEGORIA molde={k}` abre a obra já com ele, {_vezes_mes(p)} por mês" if r['passou'] else f"o talho não se deixa ler, mas o olho aprende ({_pt(C.RISCO_APRENDE)} na próxima; {estado.tantos(C.RISCO_TENTATIVAS - t - 1, 'tentativa')} ainda com esta peça)" if t + 1 < C.RISCO_TENTATIVAS else 'o talho não se deixa ler, e a peça não ensina mais nada'
    return f"{conta}.\n{p['nome']} estuda {it['nome']}: {bl} de {bl} blocos.{para}\n{teste.diz(E, r)}\n{fim}."


def devolve(mat, parte):
    """a matéria que a obra perdida devolve por esta parte dela, pela conta do recobro (oficio.recobro, que é a metade): para baixo em cada matéria, e a unidade que falta no total (para cima) vem da de maior sobra"""
    import math
    volta = {k: int(n * parte) for k, n in mat.items()}; quer = math.ceil(sum(mat.values()) * parte)
    for k in sorted(mat, key=lambda k: (-(mat[k] * parte % 1), -mat[k])):
        if sum(volta.values()) >= quer: break
        volta[k] += 1
    return {k: n for k, n in volta.items() if n}


def _vezes_mes(p): n = H.num('risco_talho', 'mes', max(0, grau(p, 'risco_talho'))); return 'uma vez' if n == 1 else f'{n} vezes'


def _usos_mes(E, p, k):
    """(os dias deste mês em que o talho k já abriu obra, quantas vezes o grau deixa)"""
    v = _marca(p, 'talhos_mes').get(k); return [d for d in v or [] if E['relogio']['dia'] - d < C.MES], H.num('risco_talho', 'mes', max(0, grau(p, 'risco_talho')))


def talho_abre(E, pid, peca, of, chave):
    """`molde=CHAVE` sem a ferramenta do Molde de Mestre: o efeito do livro que esta obra vai levar (a chave), ou None (não é dele: segue o caminho do molde)"""
    import oficio, tabelas_efeitos as TE
    p = E['gente'][pid]; k = TE.chave(chave)
    if k not in (p.get('talhos') or []) or oficio.efeitos_em_uso(E, pid, of).get('molde'): return None
    if not _tem(p, 'risco_talho'): sys.exit(f"o livro de talhos de {p['nome']} só se abre com o Risco do Talho")
    oficio._molde_ok(E, pid, peca, chave, ferramenta=False); us, n = _usos_mes(E, p, k)
    if len(us) >= n: sys.exit(f"o talho de {_nome_ef(k)} já abriu obra neste mês ({_vezes_mes(p)}): volta no Dia {us[0] + C.MES}")
    return k


def talho_reforco(velho, k, cat):
    """(oficio.forjar, com `reforca=`) o talho numa peça que volta à bigorna: não vale para o efeito que ela já tem, nem para a que já está cheia (ele ocupa um lugar dela; não é a mais, como o molde)"""
    import tabelas_oficio as O
    ks = [e.get('chave') for e in velho.get('efeitos') or [] if not e.get('runa')]; cabe = max(O.efeitos_max(cat), velho.get('teto_efeitos') or 0)
    if k in ks: sys.exit(f"{velho['nome']} já tem {_nome_ef(k)}: o talho não o põe duas vezes. Nada se gastou")
    if len(ks) + (velho.get('efeitos_livres') or 0) >= cabe: sys.exit(f"{velho['nome']} já está cheia ({len(ks) + (velho.get('efeitos_livres') or 0)} de {cabe} efeitos): o talho ocupa um lugar da peça, e não há lugar. Nada se gastou")


def talho_gasta(E, pid, k): p = E['gente'][pid]; return ['pessoa', pid, 'marca.talhos_mes', 'poe', dict(_marca(p, 'talhos_mes'), **{k: _usos_mes(E, p, k)[0] + [E['relogio']['dia']]})]
def talho_diz(k, nome_cat): return f". O LIVRO DE TALHOS: se a peça sair {nome_cat} ou acima, nasce com {_nome_ef(k)}, num dos lugares dela"


def talho_pede(E, pid, peca, of, chave, nome_cat):
    """(oficio.pede) a linha do talho na conta que vai à mesa antes da obra"""
    k = talho_abre(E, pid, peca, of, chave) if chave else None; return [talho_diz(k, nome_cat)[2:]] if k else []


def talho_nasce(o, sai, livres, cheios, teto, do_molde):
    """(oficio._remata_valor) a peça saiu: ({efeito} do talho, os por escolher, os cheios por escolher, a frase). Ele ocupa um dos lugares que a obra deu; se ela não deu nenhum, a peça não sai lisa: sai com ele"""
    k = o.get('talho')
    if not k: return [], livres, cheios, ''
    if sai < o['cat'] or teto < 1 or any(e.get('chave') == k for e in do_molde): return [], livres, cheios, f"o talho de {_nome_ef(k)} não pega" + (' (saiu abaixo da obra)' if sai < o['cat'] else '')
    lisa = livres < 1; livres = max(0, livres - 1); return [{'chave': k}], livres, min(cheios, livres), f"nasce com {_nome_ef(k)}, do livro de talhos" + (' (sem ele, saía lisa)' if lisa else f", num desses lugares ({'nenhum' if not livres else livres} por escolher ainda)")


def talhos(E, pid):
    p = E['gente'][pid]; ks = p.get('talhos') or []
    if not ks and not _tem(p, 'risco_talho'): return f"{p['nome']} não tem o Risco do Talho."
    if not ks: return f"O LIVRO DE TALHOS de {p['nome']} está em branco: `habilidade.py talho PEÇA` estuda uma peça {__import__('oficio').FEM[C.RISCO_DE]} ou melhor, com efeito de regra."
    if not _tem(p, 'risco_talho'): return 'LIVRO DE TALHOS (fechado: só o Risco do Talho o abre): ' + _lista(_nome_ef(k) for k in ks) + '.'
    def um(k): us, n = _usos_mes(E, p, k); return f"{_nome_ef(k)} [{k}]" + (f" (volta no Dia {us[0] + C.MES})" if len(us) >= n else '')
    return 'LIVRO DE TALHOS: ' + ' · '.join(um(k) for k in ks) + f". Cada um abre {_vezes_mes(p)} por mês uma obra que já nasce com ele: `oficio.py forjar PEÇA CATEGORIA molde=CHAVE`."


# ---------- as ordens (habilidade.py) ----------
ORDENS = ('benze', 'talho', 'talhos', 'cumpre')


def ordem(E, pid, pos, op):
    """as ordens do catálogo que o habilidade.py passa para cá: o texto que vai à mesa, ou None (a ordem está torta)"""
    so = 'chance' in pos[1:]; pos = [x for x in pos if x != 'chance'] if so else pos
    if pos[0] == 'benze': return benze(E, pid, pos[1:])
    if pos[0] == 'talhos' and len(pos) == 1: return talhos(E, pid)
    if pos[0] == 'talho' and len(pos) == 2: return talho(E, pid, pos[1], op.get('efeito'), so)
    if pos[0] == 'cumpre' and len(pos) == 3: return cumpre(E, pid, pos[1], pos[2])
    return None


# ============================================================ NAS ÚNICAS ============================================================
def quando_volta(E, pid, o, n):
    """O QUE FALTA para a única da classe valer de novo, no fim da linha dela na mesa e na ficha (unica.linhas): a que volta por LUGAR diz onde está pronta e em quantos dias volta onde ele já a usou (sem isto ela
    parecia gasta no mundo inteiro, e ninguém a levava à vila seguinte); a da estação e a da semana dizem o dia em que a conta vira"""
    import estado, unica, tabelas_mundo as M
    ms = (E['gente'][pid].get('marca') or {}).get('unicas') or {}; k = o['chave']; dia = E['relogio']['dia']; Ls = E['lugares']
    for por, q in unica.limites(n):
        if por == 'descanso ali':
            falta = {c.split('@', 1)[1]: v[0] + q - dia for c, v in ms.items() if c.startswith(k + '@') and v[0] + q > dia}; aqui = estado.onde(E, pid); L = []
            if aqui in Ls and aqui not in falta and (Ls[aqui].get('pop') or 0) > 0: L.append(f'pronta {estado.em(E, aqui)}')
            L += [f"{estado.em(E, l)}, daqui a {estado.tantos(d, 'dia')}" for l, d in sorted(falta.items(), key=lambda x: (x[0] != aqui, x[1])) if l in Ls][:3]
            return ' · ' + '; '.join(L) if L else ''
        if por in ('estacao', 'semana') and unica.PEDE_ALVO.count(por) == 0:
            t = M.ESTACAO if por == 'estacao' else M.SEMANA; m = ms.get(k); vira = (dia - 1) // t * t + t + 1
            if m and m[0] == (dia - 1) // t and m[1] >= q: return f" (volta no Dia {vira}, daqui a {estado.tantos(vira - dia, 'dia')})"
    if k in C.CHEGA:                                        # a que chega sozinha: o dia em que o senhor pode mandar (só com a mão vazia: uma encomenda de cada vez)
        import unica_gente
        if unica_gente._sem_encomenda(E, pid): d = C.CHEGA[k] - dia % C.CHEGA[k]; return f" · a próxima pode chegar no Dia {dia + d}, daqui a {estado.tantos(d, 'dia')}"
    return ''


# ============================================================ O MÓDULO DO MUNDO (tabelas_mundo.MODULOS) ============================================================
def virada(E): _cobra(E)                                    # a palavra que venceu sem se cumprir


def voce(E):
    """a linha do catálogo na mesa, uma só, e só com o que importa hoje: a palavra empenhada, quem está benzido, o livro de talhos (onde há bancada para abrir a obra)"""
    import estado
    pid = estado.eu(E)
    if not pid or E['gente'][pid]['estado'] != 'vivo': return []
    p = E['gente'][pid]; L = []
    for q, x in _marca(p, 'penhor').items():
        a, b = _palavra(p, q, E); L.append(f"PENHOR: {x['o_que']}, a {E['gente'][q]['nome']}, até o Dia {x['ate']} (cumprir {_pt(a)}; quebrar {_pt(b)}): `habilidade.py cumpre {q} \"o que se fez\"`")
    lid = estado.onde(E, pid); bz = [(q, benzido(E, x)) for q, x in E['gente'].items() if (x.get('marca') or {}).get('benzimento') and x.get('estado') == 'vivo' and estado.onde(E, q) == lid]; bz = [(q, n) for q, n in bz if n]
    if bz: L.append(f"BENZIDOS até o amanhecer do Dia {max(_marca(E['gente'][q], 'benzimento')['ate'] for q, _ in bz) // M.BLOCOS_DIA + 1} ({_pt(max(n for _, n in bz))}): " + _lista(['você' if q == pid else E['gente'][q]['nome'] for q, _ in sorted(bz, key=lambda x: x[0] != pid)]))
    if p.get('talhos') and _tem(p, 'risco_talho') and lid == p['lugar']:
        import oficio
        livres = [k for k in p['talhos'] if (lambda u: len(u[0]) < u[1])(_usos_mes(E, p, k))]
        if livres and oficio.banca(E, lid, 'forja') is not None: L.append(f"LIVRO DE TALHOS: {_lista(_nome_ef(k) for k in livres)} (`oficio.py forjar PEÇA CATEGORIA molde={livres[0]}`)")
    return [' · '.join(L)] if L else []
