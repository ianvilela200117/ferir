"""leva_magia.py — A SEGUNDA LEVA NO MUNDO: quem aprendeu os feitiços novos, onde se lê, a última lição de quem nasce, e a magia que se vê na rua.

  python3 leva_magia.py ver                 quem ensina cada feitiço novo, por lugar (só olha; é do Mestre)
  python3 leva_magia.py entrada             a leva sozinha, uma vez, num save em que a etapa do Dia 310 já entrou (o `etapa310.py entrada` e o mundo novo já a chamam)
  python3 leva_magia.py orfaos              o feitiço que ninguém ensina passa a quem tem mais mão naquela tradição (um evento; sem órfão, recusa)

Quem sabe o quê sai da semente e da pessoa (estado.sorte_fixa): o mesmo mundo, a mesma gente. Nada cria prata: o escrito da loja entra como peça da prateleira, como os do mercado.funda_magia."""
import random, sys, zlib
import estado, tabelas as T, tabelas_magia as TM, tabelas_feiticos as TF, tabelas_magia_mundo as W

MARCO = 'entrada/magia'      # (a equipe) o marco, no mundo.oculto: o dia em que a segunda leva passou a valer neste mundo; sem ele, a rua fica calada
_nf = T.nome_feitico
def vale(E): return ((E.get('mundo') or {}).get('oculto') or {}).get(MARCO) is not None
def novos(): return [f for f in T.FEITICOS if f in TF.NOVOS]


# ---------- A ÚLTIMA LIÇÃO: o que ele escolhe ao nascer ----------
def licao_de(mag): return dict(truque=1, feitico=1 if (mag or {}).get('tradicao') else 0)      # (cria.nasce) todo berço ensina um truque à escolha; o de uma tradição, também um feitiço de grau 1 dela


def licao_falta(E, pid):
    """{o que falta escolher: [as opções]}"""
    p = E['gente'][pid]; m = (p.get('marca') or {}).get('licao'); sabe = p.get('feiticos') or []; out = {}
    if not isinstance(m, dict): return out
    if m.get('truque'): out['truque'] = [f for f in T.TRUQUES if f not in sabe]
    if m.get('feitico'): out['feitico'] = [f for f, d in T.FEITICOS.items() if d['de'] == p.get('tradicao') and d['grau'] == 1 and f not in sabe and not d.get('base') and not d.get('var')]      # (variedade) var
    return out


def licao(E, pid, f):
    p = E['gente'][pid]; F = licao_falta(E, pid); q = next((k for k, L in F.items() if f in L), None)
    if not F: sys.exit(f"{p['nome']} não tem lição a escolher. Nada mudou.")
    if not q: sys.exit('escolha um de: ' + ' · '.join(', '.join(_nf(x) for x in L) for L in F.values()) + '. Nada mudou.')
    m = {k: v for k, v in p['marca']['licao'].items() if k != q and v}; t = E['turno']
    for x in [x for x in t.get('perguntas') or [] if x.get('licao') == q]:      # a escolha dita pelo comando fecha a pergunta dela
        c = next((c for c, y in (x.get('chaves') or {}).items() if y == f), 'livre'); t['perguntas'].remove(x); t['respondidas'].append(dict(n=x.get('n'), texto=x['texto'], cod=c, opcao=x['opcoes'].get(c, _nf(f)) + FEITO))
    estado.aplica(E, 'estudar', [['pessoa', pid, 'feitico', 'aprende', f], ['pessoa', pid, 'marca.licao', 'poe', m or None]], onde=p['lugar'], quem=[pid], texto=f"a última lição de casa: {p['nome']} sabe {_nf(f)}")
    return f"A última lição de casa: {p['nome']} sabe {_nf(f)} ({faz(f)})." + (' Falta escolher ' + ' e '.join(LICAO_DIZ[k] for k in m) + '.' if m else '')


FEITO = ' (feito: aprendeu)'
LICAO_DIZ = {'truque': 'um truque da casa', 'feitico': 'um feitiço da sua tradição'}
def faz(f): import agora; return TF.FAZ_CENA.get(f) or TF.FAZ_TRUQUE.get(f) or TF.FAZ_RITO.get(f) or agora.FEITICO_FAZ.get(f, '')


def pergunta(E, pid):
    """(cria.nasce, no fim) as escolhas viram PERGUNTAS do caderno, com as letras: é a primeira coisa que ele decide no jogo"""
    import turno
    T_ = {'truque': 'A última lição de casa: que truque você aprendeu? (1 de Mana, todo dia, sem foco nem mão)', 'feitico': 'E que feitiço de grau 1 a sua tradição lhe ensinou por último?'}
    for k, L in licao_falta(E, pid).items():
        turno.pergunta(E, T_[k], [f"{'abcdefghijklmnop'[i]}={_nf(f)}: {faz(f)} ({T.FEITICOS[f]['mana']} de Mana)" for i, f in enumerate(L)])
        E['turno']['perguntas'][-1].update(licao=k, chaves={'abcdefghijklmnop'[i]: f for i, f in enumerate(L)})      # (a equipe, MAGIA) a letra guarda o feitiço: a resposta já o aplica (respondeu)


def respondeu(E, pares, abertas, dito=None):
    """(turno.responde e turno.livre) a resposta à última lição se aplica na hora, com o mesmo comando que a marca: nada rola, o relógio não anda, e não sobra o que cumprir. `dito`: o que o jogador
    escreveu em vez da letra (o nome do feitiço serve). Devolve as linhas do que ele passou a saber"""
    out = __import__('ensino').respondeu(E, pares, abertas); t = E['turno']      # (a equipe, MAGIA) a letra da troca do ensino também vale na hora
    for n, letra in pares:
        q = abertas[n]; C = q.get('chaves') or {}; frase = ' ' + ' '.join(''.join(c if c.isalnum() else ' ' for c in T.chave_nome(str(dito))).split()) + ' ' if dito else ''
        f = C.get(letra) or next((x for x in sorted(C.values(), key=len, reverse=True) if frase and f' {T.chave_nome(x)} ' in frase), None)      # "quero o de vigiar", "fio aceso", "BREU": o nome em qualquer lugar da frase
        if q.get('licao') and dito and not f and q['licao'] in licao_falta(E, estado.eu(E)): out.append('Nada se aplicou: isso não é um dos que ele pode ter aprendido em casa. ' + ' '.join(voce(E, estado.eu(E)))); continue      # (a conferência) a escolha fechava calada, sem feitiço nenhum
        if not q.get('licao') or not f: continue
        out.append(licao(E, estado.eu(E), f)); r = next(r for r in reversed(t['respondidas']) if r.get('n') == n); r['opcao'] += FEITO
    return out


def voce(E, pid):
    """a linha do "Você": o que ele ainda escolhe (o Mestre faz dela a primeira pergunta do jogo, com as letras)"""
    F = licao_falta(E, pid); ab = [str(q['n']) for q in E['turno'].get('perguntas') or [] if q.get('licao') in F and q.get('chaves')]
    if F and len(ab) == len(F): return [f"A ÚLTIMA LIÇÃO de casa está por escolher: {'as perguntas' if len(ab) > 1 else 'a pergunta'} {' e '.join(ab)} (a letra já a aplica; vale também o nome do feitiço)."]      # (a equipe, MAGIA) a lista inteira está na pergunta
    return ['A ÚLTIMA LIÇÃO de casa, à sua escolha (`magia_mundo.py licao FEITIÇO`): ' + ' · e '.join(f"{LICAO_DIZ[k]}: {', '.join(_nf(f) for f in L)}" for k, L in F.items()) + '.'] if F else []


# ---------- NA RUA, AGORA ----------
def rua(E, lid, pid=None):
    """uma linha com a magia que se vê neste lugar, neste bloco: duas pessoas que estão aqui, cada uma fazendo o que SABE (a semente, o lugar, o dia e o bloco escolhem)"""
    if not vale(E) or E['relogio']['bloco'] in W.PACTO_BLOCOS: return []
    g = [(k, [f for f in q.get('feiticos') or [] if f in TF.RUA]) for k, q in sorted(E['gente'].items()) if isinstance(q, dict) and k != pid and q.get('estado') == 'vivo' and q.get('lugar') == lid and not estado.fora(E, k)]
    g = [(k, L) for k, L in g if L]
    if not g: return []
    r = estado.sorte_fixa(E, f"rua|{lid}|{E['relogio']['dia']}|{E['relogio']['bloco']}"); r.shuffle(g); vistos = []; out = []
    for k, L in g:
        L = [f for f in L if f not in vistos]
        if not L: continue
        f = r.choice(L); vistos.append(f); out.append(TF.RUA[f].format(n=E['gente'][k]['nome']))
        if len(out) == 2: break
    return ['- Na rua, agora: ' + '; '.join(out) + '.']


# ---------- o estudo e o achado ----------
def fecha_fonte(E, pid, f, t, fonte):
    """(magia_mundo._fonte) o que o santuário e o ermo NÃO ensinam: o feitiço que alguém inventou, e o grau 4 fora da capital ou do ermo farto"""
    import magia_mundo as MM
    if fonte not in ('santuario', 'ermo'): return
    d = T.FEITICOS[f]
    if d.get('base'): sys.exit(f"{_nf(f)} é um feitiço que alguém inventou: só quem o sabe, ou um escrito dele, ensina")
    if d['grau'] != 4: return
    p = E['gente'][pid]
    if fonte == 'santuario' and E['lugares'][p['lugar']].get('tipo') != TF.SANTUARIO_GRAU4: sys.exit(f"{_nf(f).capitalize()} é de grau 4: só o santuário da capital o ensina (ou quem o sabe, ou um escrito)")
    if fonte == 'ermo' and MM.fartura(E, p['laco']['ermo']) < TF.ERMO_GRAU4: sys.exit(f"{_nf(f).capitalize()} é de grau 4: o ermo só o ensina com a fartura em {TF.ERMO_GRAU4:.0%} ou mais (a de hoje: {MM.fartura(E, p['laco']['ermo']):.0%}). Deixe o ermo encher, ou ache quem o saiba")


def achado(onde, cat):
    """(masmorra._peca) no tesouro NOVO, um escrito no lugar da peça, em ESCRITO_ACHADO de 100: um ou dois feitiços do grau que a categoria pede, de uma tradição só. None: fica a peça"""
    h = zlib.crc32(f'escrito|{onde}|{cat}'.encode())
    if h % 100 >= TF.ESCRITO_ACHADO or cat > 3: return None
    import itens
    r = random.Random(h); t = r.choice(tuple(T.TRADICOES)); L = [f for f, d in T.FEITICOS.items() if d['de'] == t and d['grau'] == cat + 1 and not d.get('base') and not d.get('var')]      # (variedade) var: o feitiço da etapa tem lugar certo
    if not L: return None
    fs = r.sample(L, min(len(L), 2 if cat < 2 else 1)); return itens.item('escrito', cat, r.choice(TF.NOME_ACHADO[t]), onde=onde, feiticos=fs)


# ---------- A ENTRADA: a leva no mundo (o etapa310.das_frentes a chama, no save que já existe e no mundo que nasce) ----------
def nasceu_hoje(E):
    """o mundo acabou de sair do gerador? (todo marco de entrada é de hoje) A gente dele já nasce com os feitiços novos (mare.lista): a leva não se dá outra vez"""
    m = [v for k, v in ((E.get('mundo') or {}).get('oculto') or {}).items() if k.startswith('entrada/')]
    return bool(m) and all(v == E['relogio']['dia'] for v in m)


def fontes(E, f, sabe=None):
    """de onde se aprende este feitiço neste mundo, hoje: os ids de quem o sabe (e de quem o `sabe` vai ensinar), os ids dos escritos que o trazem, e 'santuario' ou 'ermo' (a porta da tradição)"""
    d = T.FEITICOS[f]; g = d['grau']; L = E['lugares'].values()
    out = [k for k, p in sorted(E['gente'].items()) if isinstance(p, dict) and p.get('estado') == 'vivo' and not p.get('jogador') and g < W.GRAU5_GRAU and (f in (p.get('feiticos') or []) or f in (sabe or {}).get(k, ()))]
    out += [i for i, it in sorted(E['itens']['itens'].items()) if it.get('tipo') == 'escrito' and f in (it.get('feiticos') or []) and (it.get('onde') or it.get('dono'))]
    if d.get('base') or d.get('var') or g >= W.GRAU5_GRAU: return out      # (variedade) var: o santuário e o ermo não o ensinam
    if d['de'] == 'fé' and any(l.get('santuario') is not None and (g < 4 or l.get('tipo') == TF.SANTUARIO_GRAU4) for l in L if isinstance(l, dict)): out.append('santuario')
    if d['de'] == 'verde' and any(l.get('tipo') == 'ermo' for l in L if isinstance(l, dict)): out.append('ermo')
    return out


def _orfaos(E, sabe=None):
    """(o jogador de magia) os feitiços dos graus 1 a 4 que hoje ninguém ensina: nem pessoa, nem escrito, nem santuário, nem ermo. Eram três no save (a bola de fogo, ler e o nó): a entrada
    só olhava os novos, e os fundos das masmorras acabavam antes dos graus baixos"""
    return [f for f, d in T.FEITICOS.items() if d['de'] in T.TRADICOES and 1 <= d['grau'] <= 4 and not d.get('base') and not d.get('var') and not fontes(E, f, sabe)]      # (variedade) var


def orfaos(E):
    """SÓ O MESTRE, num save que já existe: cada feitiço que ninguém ensina passa a quem tem mais mão naquela tradição (o caderno velho que ele enfim leu). Num evento; sem órfão, recusa"""
    import mare
    sabe = {}; sem = []
    for f in _orfaos(E):
        d = T.FEITICOS[f]; q = [(mare._mao(p, d['de']), -len(sabe.get(k, [])), k) for k, p in mare._vivos(E) if p.get('tradicao') == d['de'] and mare._mao(p, d['de']) >= TM.MAO[d['grau']]]
        if q: sabe.setdefault(max(q)[2], []).append(f)
        else: sem.append(f)
    if not sabe: sys.exit('nenhum feitiço está sem quem o ensine' if not sem else f"ninguém vivo tem mão para ensinar: {', '.join(_nf(f) for f in sem)}. Nada mudou.")
    ditos = [f"{E['gente'][k]['nome']} ({estado.em(E, E['gente'][k]['lugar'])}): {', '.join(_nf(f) for f in L)}" for k, L in sorted(sabe.items())]
    estado.aplica(E, 'mestre', [['pessoa', k, 'feitico', 'aprende', f] for k, L in sorted(sabe.items()) for f in L], texto='os feitiços que ninguém ensinava voltam a ter quem os ensine (segredo do Mestre)')
    return 'SÓ O MESTRE: aprenderam, e agora ensinam: ' + '; '.join(ditos) + (f". Sem mão que os alcance: {', '.join(_nf(f) for f in sem)}" if sem else '')


def _leva(E):
    """{pessoa: [o que ela acorda sabendo]}: no save que já existe, quem seguia tradição ganha dos novos pela mão que tem, e quem sabia truque, às vezes outro (quem a Maré já fez acordar com um dos
    novos não ganha mais); e, nos dois mundos, o feitiço novo que ninguém saiba vai para quem tem mais mão nele (só a quem o lança sem forçar)"""
    import mare
    G = [(k, p) for k, p in mare._vivos(E)]; sabe = {}
    for k, p in G if not nasceu_hoje(E) else ():
        t = p.get('tradicao'); r = estado.sorte_fixa(E, 'magia2|' + k); tem = p.get('feiticos') or []; ganha = []
        if t and any(T.FEITICOS.get(f, {}).get('grau', 0) >= 1 for f in tem) and not any(f in TF.NOVOS and T.FEITICOS[f]['grau'] for f in tem):
            m = max(2, mare._mao(p, t)); d = max(x for x in TF.LEVA if x <= m); pode = [f for f in novos() if T.FEITICOS[f]['de'] == t and 1 <= T.FEITICOS[f]['grau'] <= 4 and TM.MAO[T.FEITICOS[f]['grau']] <= m and f not in tem]
            lu = [f for f in pode if f not in TF.CENA]; ce = [f for f in pode if f in TF.CENA]; r.shuffle(lu); r.shuffle(ce)
            ganha += lu[:r.randint(*TF.LEVA[d])] + ce[:r.randint(*W.LISTA_CENA[max(x for x in W.LISTA_CENA if x <= m)])]
        tr = [f for f in TF.TRUQUES_NOVOS if f not in tem]
        if len(tr) == len(TF.TRUQUES_NOVOS) and mare.sabe_truque(p) and r.random() < TF.LEVA_TRUQUE: ganha.append(r.choice([f for f in tr if f in W.TRUQUE_PAPEL.get(p.get('papel'), ())] or tr))
        if ganha: sabe[k] = ganha
    for f in novos() + [f for f in _orfaos(E, sabe) if f not in TF.NOVOS]:      # nenhum feitiço novo sem alguém que o saiba, se há mão que o lance
        d = T.FEITICOS[f]
        if not 1 <= d['grau'] <= 4 or any(f in L for L in sabe.values()) or any(f in (p.get('feiticos') or []) for _, p in G): continue
        q = [(mare._mao(p, d['de']), -len(sabe.get(k, [])), k) for k, p in G if p.get('tradicao') == d['de'] and mare._mao(p, d['de']) >= TM.MAO[d['grau']]]
        if q: sabe.setdefault(max(q)[2], []).append(f)
    return sabe


def _fundos(E):
    """as salas do fundo das masmorras que ainda não guardam escrito nenhum (os de grau 5 têm as deles: magia5), na ordem da semente: é onde dorme o que ninguém vivo ensina"""
    import magia5
    tem = {it.get('onde') for it in E['itens']['itens'].values() if it.get('tipo') == 'escrito'}
    L = [s for s in (magia5._fundo(E, ss) for _, ss in sorted(magia5._salas(E).items())) if s not in tem]
    estado.sorte_fixa(E, 'magia2|fundos').shuffle(L); return L


def efeitos_entrada(E):
    """[(tipo, efeitos, texto, lugar ou None)] da entrada: o marco; quem acorda sabendo o quê (`_leva`); os escritos novos nas lojas; e, do que ninguém vivo pode ensinar (o grau 3 e o 4, onde não
    há mão que alcance), um escrito por tradição e grau no fundo de uma masmorra. Nada mexe na prata nem na matéria. Recusa rodar duas vezes"""
    if vale(E): sys.exit(f"a segunda leva de feitiços já vale neste mundo (desde o Dia {E['mundo']['oculto'][MARCO]}): não entra duas vezes")
    import itens
    dia = E['relogio']['dia']; novo = nasceu_hoje(E); sabe = _leva(E); n = sum(len(L) for L in sabe.values()); ef = []
    out = [('entrada', [['mundo', 'oculto', MARCO, 'poe', dia]], 'a segunda leva de feitiços: os feitiços novos, a combinação dos elementos, o feitiço do seu jeito e a última lição de casa passam a valer', None)]
    for k, L in sorted(sabe.items()):
        ef += [['pessoa', k, 'feitico', 'aprende', f] for f in L]
        if not novo: ef.append(['pessoa', k, 'memoria', 'junta', dict(dia=dia, de=k, o_que=W.MARE_LEMBRA.format(o_que=' e '.join(_nf(f) for f in L)), peso=1)])
    if ef: out.append(('mestre', ef, f'a Noite da Maré: {estado.tantos(len(sabe), "pessoa acordou", "pessoas acordaram")} sabendo {estado.tantos(n, "feitiço", "feitiços")} que ninguém ensinava', None))
    na_loja = set()
    for nm, fs, tipo in TF.ESCRITOS:
        for lid in [k for k, l in E['lugares'].items() if l.get('tipo') == tipo and l.get('feira_magia')][:2]:
            out.append(('gera', [['item', 'nasce', itens.item('escrito', itens.cat_escrito(fs), nm, onde=lid, feiticos=list(fs))]], f"a Noite da Maré: {nm} na prateleira de {E['lugares'][lid]['nome']}", lid)); na_loja.update(fs)
    orfaos = {}
    for f, d in T.FEITICOS.items():
        if d['de'] in T.TRADICOES and 1 <= d['grau'] <= 4 and not d.get('base') and not d.get('var') and f not in na_loja and not fontes(E, f, sabe): orfaos.setdefault((d['de'], d['grau']), []).append(f)      # (variedade) var
    for ((t, g), fs), sala in zip(sorted(orfaos.items(), key=lambda x: (-x[0][1], x[0][0])), _fundos(E)):
        nm = TF.ESCRITOS_FUNDO.get((t, g)) or TF.NOME_ACHADO[t][0]
        out.append(('gera', [['item', 'nasce', itens.item('escrito', itens.cat_escrito(fs), nm, onde=sala, feiticos=fs)]], f"a Noite da Maré: {nm} dorme no fundo {estado.de(E, E['lugares'][sala]['masmorra'])}", sala))
    return out


def entrada(E):
    """a leva sozinha, num save em que a etapa já entrou antes dela (o `etapa310.py entrada` já a chama no caminho de sempre). O estado inteiro e a prata igual, ou nada se grava"""
    import mercado
    antes = estado.valida(E)
    if antes: sys.exit('O SAVE JÁ ESTÁ TORTO ANTES DA ENTRADA (nada foi feito):\n  ' + '\n  '.join(antes[:8]))
    prata = mercado.prata_do_mundo(E); ditos = []
    for tipo, ef, txt, lid in efeitos_entrada(E):
        if estado.aplica(E, tipo, ef, onde=lid, texto=txt) is None: sys.exit(f'A ENTRADA PAROU (nada foi gravado): o evento "{txt}" não mudou nada ou foi recusado')
        ditos.append(txt)
    P = estado.valida(E)
    if P: sys.exit('A ENTRADA NÃO FOI GRAVADA, o estado ficou torto:\n  ' + '\n  '.join(P[:8]))
    if mercado.prata_do_mundo(E) != prata: sys.exit('A ENTRADA NÃO FOI GRAVADA: a prata do mundo mudou')
    return f"a segunda leva de feitiços entrou (Dia {E['relogio']['dia']}); a prata do mundo é a mesma ({prata}). SÓ O MESTRE:\n  " + '\n  '.join(ditos[1:])


def ver(E):
    """quem ensina cada feitiço novo, e onde (SÓ O MESTRE)"""
    G = E['gente']; I = E['itens']['itens']; Lu = E['lugares']; nl = lambda l: Lu.get(l, {}).get('nome', l) + (f", no fundo {estado.de(E, Lu[l]['masmorra'])}" if Lu.get(l, {}).get('masmorra') in Lu else '')
    onde = lambda i: nl(I[i]['onde']) if I[i].get('onde') else G[I[i]['dono']]['nome'] if I[i].get('dono') in G else '?'
    O = [] if vale(E) else ['(a segunda leva ainda não entrou neste mundo: `python3 leva_magia.py entrada`, ou o `etapa310.py entrada`)']
    for f in novos():
        d = T.FEITICOS[f]; F = fontes(E, f); q = [k for k in F if k in G]; e = [i for i in F if i in I]
        diz = [f"{G[k]['nome']} ({nl(G[k]['lugar'])})" for k in q[:4]] + ([f'e mais {len(q) - 4}'] if len(q) > 4 else []) + [f"o escrito {I[i]['nome']} ({onde(i)})" for i in e[:2]]
        diz += ['o santuário' + (' da capital' if d['grau'] == 4 else '')] if 'santuario' in F else []
        diz += ['o ermo do laço' + (' (farto)' if d['grau'] == 4 else '')] if 'ermo' in F else []
        O.append(f"{_nf(f)} ({d['de']}, grau {d['grau']}): " + ('; '.join(diz) or 'NINGUÉM'))
    return '\n'.join(O)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] not in (['ver'], ['entrada'], ['orfaos']): print(__doc__); sys.exit()
    E = estado.carrega()
    if a[0] == 'ver': print(ver(E))
    else: out = (orfaos if a[0] == 'orfaos' else entrada)(E); estado.grava(E); print(out)
