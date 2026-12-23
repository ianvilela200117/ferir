"""leva_magia.py — A SEGUNDA LEVA NO MUNDO: quem aprendeu os feitiços novos, onde se lê, a última lição de quem nasce, e a magia que se vê na rua.

  python3 leva_magia.py ver                 quem ensina cada feitiço novo, por lugar (só olha; é do Mestre)
  python3 leva_magia.py entra               a leva entra no save que já existe, uma vez (o `mundo_novo` não precisa: a gente nova já nasce com os novos)

Quem sabe o quê sai da semente e da pessoa (estado.sorte_fixa): o mesmo mundo, a mesma gente. Nada cria prata: o escrito da loja entra como peça da prateleira, como os do mercado.funda_magia."""
import random, sys, zlib
import estado, tabelas as T, tabelas_magia as TM, tabelas_feiticos as TF, tabelas_magia_mundo as W

MARCO = 'magia2'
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
    if m.get('feitico'): out['feitico'] = [f for f, d in T.FEITICOS.items() if d['de'] == p.get('tradicao') and d['grau'] == 1 and f not in sabe and not d.get('base')]
    return out


def licao(E, pid, f):
    p = E['gente'][pid]; F = licao_falta(E, pid); q = next((k for k, L in F.items() if f in L), None)
    if not F: sys.exit(f"{p['nome']} não tem lição a escolher. Nada mudou.")
    if not q: sys.exit('escolha um de: ' + ' · '.join(', '.join(L) for L in F.values()) + '. Nada mudou.')
    m = {k: v for k, v in p['marca']['licao'].items() if k != q and v}
    estado.aplica(E, 'estudar', [['pessoa', pid, 'feitico', 'aprende', f], ['pessoa', pid, 'marca.licao', 'poe', m or None]], onde=p['lugar'], quem=[pid], texto=f"a última lição de casa: {p['nome']} sabe {_nf(f)}")
    return f"A última lição de casa: {p['nome']} sabe {_nf(f)} ({faz(f)})." + (' Falta escolher ' + ' e '.join(LICAO_DIZ[k] for k in m) + '.' if m else '')


LICAO_DIZ = {'truque': 'um truque da casa', 'feitico': 'um feitiço da sua tradição'}
def faz(f): import agora; return TF.FAZ_CENA.get(f) or TF.FAZ_TRUQUE.get(f) or agora.FEITICO_FAZ.get(f, '')


def pergunta(E, pid):
    """(cria.nasce, no fim) as escolhas viram PERGUNTAS do caderno, com as letras: é a primeira coisa que ele decide no jogo"""
    import turno
    T_ = {'truque': 'A última lição de casa: que truque você aprendeu? (1 de Mana, todo dia, sem foco nem mão)', 'feitico': 'E que feitiço de grau 1 a sua tradição lhe ensinou por último?'}
    for k, L in licao_falta(E, pid).items():
        turno.pergunta(E, T_[k], [f"{'abcdefghijklmnop'[i]}={_nf(f)}: {faz(f)} ({T.FEITICOS[f]['mana']} de Mana)" for i, f in enumerate(L)])
        E['turno']['perguntas'][-1]['licao'] = k


def voce(E, pid):
    """a linha do "Você": o que ele ainda escolhe (o Mestre faz dela a primeira pergunta do jogo, com as letras)"""
    F = licao_falta(E, pid)
    return ['A ÚLTIMA LIÇÃO de casa, à sua escolha (`magia_mundo.py licao FEITIÇO`): ' + ' · e '.join(f"{LICAO_DIZ[k]}: {', '.join(_nf(f) for f in L)}" for k, L in F.items()) + '.'] if F else []


# ---------- NA RUA, AGORA ----------
def rua(E, lid, pid=None):
    """uma linha com a magia que se vê neste lugar, neste bloco: duas pessoas que estão aqui, cada uma fazendo o que SABE (a semente, o lugar, o dia e o bloco escolhem)"""
    if E['relogio']['bloco'] in W.PACTO_BLOCOS: return []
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
    r = random.Random(h); t = r.choice(tuple(T.TRADICOES)); L = [f for f, d in T.FEITICOS.items() if d['de'] == t and d['grau'] == cat + 1 and not d.get('base')]
    if not L: return None
    fs = r.sample(L, min(len(L), 2 if cat < 2 else 1)); return itens.item('escrito', cat, r.choice(TF.NOME_ACHADO[t]), onde=onde, feiticos=fs)


# ---------- A LEVA NO SAVE QUE JÁ EXISTE ----------
def efeitos(E):
    """[(tipo, efeitos, texto)]: quem já seguia tradição acorda sabendo um ou dois dos novos (e os de cena que a mão dele pede), quem sabia truque às vezes ganha outro; nenhum feitiço novo até o
    grau 3 fica sem quem o ensine (se a sorte o esqueceu, vai para quem tem mais mão); e cinco escritos novos nas lojas"""
    if vale(E): sys.exit(f"a segunda leva já entrou neste save (Dia {E['mundo']['oculto'][MARCO]}): não entra duas vezes")
    import itens, mare
    dia = E['relogio']['dia']; ef = []; sabe = {}; n = 0
    G = [(k, p) for k, p in mare._vivos(E)]
    for k, p in G:
        t = p.get('tradicao'); r = estado.sorte_fixa(E, 'magia2|' + k); tem = p.get('feiticos') or []; ganha = []
        if t and any(T.FEITICOS.get(f, {}).get('grau', 0) >= 1 for f in tem):
            m = max(2, mare._mao(p, t)); d = max(x for x in TF.LEVA if x <= m); pode = [f for f in novos() if T.FEITICOS[f]['de'] == t and 1 <= T.FEITICOS[f]['grau'] <= 4 and TM.MAO[T.FEITICOS[f]['grau']] <= m and f not in tem]
            lu = [f for f in pode if f not in TF.CENA]; ce = [f for f in pode if f in TF.CENA]; r.shuffle(lu); r.shuffle(ce)
            ganha += lu[:r.randint(*TF.LEVA[d])] + ce[:r.randint(*W.LISTA_CENA[max(x for x in W.LISTA_CENA if x <= m)])]
        tr = [f for f in TF.TRUQUES_NOVOS if f not in tem]
        if tr and mare.sabe_truque(p) and r.random() < TF.LEVA_TRUQUE: ganha.append(r.choice([f for f in tr if f in W.TRUQUE_PAPEL.get(p.get('papel'), ())] or tr))
        if ganha: sabe[k] = ganha
    for f in novos():                                       # ninguém fica sem mestre
        d = T.FEITICOS[f]
        if not 1 <= d['grau'] <= 3 or any(f in L or f in (E['gente'][k].get('feiticos') or []) for k, L in sabe.items()): continue
        q = [(mare._mao(p, d['de']), -len(sabe.get(k, [])), k) for k, p in G if p.get('tradicao') == d['de'] and mare._mao(p, d['de']) >= TM.MAO[d['grau']]]
        if q: sabe.setdefault(max(q)[2], []).append(f)
    for k, L in sorted(sabe.items()):
        ef += [['pessoa', k, 'feitico', 'aprende', f] for f in L] + [['pessoa', k, 'memoria', 'junta', dict(dia=dia, de=k, o_que=W.MARE_LEMBRA.format(o_que=' e '.join(_nf(f) for f in L)), peso=1)]]; n += len(L)
    out = [('entrada', [['mundo', 'oculto', MARCO, 'poe', dia]], 'a Noite da Maré: a segunda leva de feitiços'), ('mestre', ef, f'a Noite da Maré: {len(sabe)} pessoas acordaram sabendo {n} feitiços que ninguém ensinava')]
    ef = []
    for nm, fs, tipo in TF.ESCRITOS:
        for lid in [k for k, l in E['lugares'].items() if l.get('tipo') == tipo and l.get('feira_magia')][:2]: ef.append(['item', 'nasce', itens.item('escrito', itens.cat_escrito(fs), nm, onde=lid, feiticos=list(fs))])
    if ef: out.append(('gera', ef, f'a Noite da Maré: {len(ef)} escritos novos nas prateleiras'))
    return out


def entra(E):
    n = 0
    for tipo, ef, txt in efeitos(E):
        if ef: estado.aplica(E, tipo, ef, texto=txt); n += len(ef)
    return f"A segunda leva entrou: {n} efeitos."


def ver(E):
    L = []
    for f in novos():
        d = T.FEITICOS[f]; q = [f"{p['nome']} ({E['lugares'].get(p['lugar'], {}).get('nome', p['lugar'])})" for k, p in sorted(E['gente'].items()) if isinstance(p, dict) and p.get('estado') == 'vivo' and f in (p.get('feiticos') or [])]
        e = [f"o escrito {it['nome']} ({E['lugares'].get(it.get('onde'), {}).get('nome', it.get('onde') or it.get('dono'))})" for it in E['itens']['itens'].values() if it.get('tipo') == 'escrito' and f in it['feiticos']]
        L.append(f"{_nf(f)} ({d['de']}, grau {d['grau']}): " + ('; '.join(q[:4] + e[:2]) + (f' e mais {len(q) - 4}' if len(q) > 4 else '') if q or e else 'ninguém: só achando ou inventando'))
    return '\n'.join(L)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] not in (['ver'], ['entra']): print(__doc__); sys.exit()
    E = estado.carrega()
    if a[0] == 'ver': print(ver(E))
    else: out = entra(E); estado.grava(E); print(out)
