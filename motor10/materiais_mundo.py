#!/usr/bin/env python3
"""materiais_mundo.py — MOTOR 10, A ETAPA DA VARIEDADE, área 1, parte 2: o que se FAZ com a matéria de nome fora da peça comum: achar e tirar, a ferramenta de coleta que fala, o casamento, o
cadinho e as catorze ligas, comprar, trocar e roubar, a cobiça, e o que o mundo faz com as mesmas coisas. (O desenho: projeto/etapa_variedade/areas/01_materiais.md; as tabelas:
tabelas_materiais_mundo.py; o que é segredo: tabelas_segredo.MATERIAIS.) Não está em ganchos.MODULOS: quem o importa e o chama é materiais.py.

O QUE materiais.py CHAMA DAQUI:
  efeitos_entrada(E) → [(tipo, efeitos, texto, lugar)]       a entrada (§13): os veios, quem sabe uma liga, as coisas trocadas no estoque
  virada(E)                                                  o dia do mundo: voltas, covas, disputas, encomendas, a semana, a estação, a cobiça, um primeiro contato por vez
  mesa(E), voce(E), so_mestre(E), retomar(E) → [linhas]
  vozes(it) → [(essência, nível)] ou None                    as essências de um casamento (essencias.da_peca pergunta a materiais.vozes)
  colhe(E, pid) → {essência: nível}                          a ferramenta de coleta que fala (a 6 e a 13 leem por materiais.colhe)
  na_peca(E, pid, peca, op) → peca                           o `liga=` do forjar: põe peca['alma']; recusa com a frase
  comando(E, pid, nome, args, op) → texto                    os verbos de COMANDOS (cadinho, ensina, colhe, banca, encomenda, troca, rouba, fia, paga, parente, planta, dado, morto...)
E o caca.py chama `pede_veio`, `abre_veio`, `bloco_veio` (o `coletar` de uma matéria de nome).
Conta de quem manda buscar: `conta_manda` (a função que manda é terras.manda, da área 13)."""
import sys, math, zlib
import estado, teste, talento, caderno, fila, noticias, gente as GT, ganchos as G, tabelas as T, tabelas_mundo as M, tabelas_essencias as TE
import tabelas_materiais as TM, tabelas_materiais_mundo as W, tabelas_segredo as SG
import luta as L

SEG = SG.MATERIAIS
PLANTA = ('madeira', 'erva', 'osso', 'peçonha')


# ---------- o que todos usam ----------
def _m(k): return TM.MATERIAL.get(k)
def bem(k): return f"{k}:{TM.MATERIAL[k]['cat']}"
def _nome_de(b): return str(b).partition(':')[0]
def _r(E, k): return (E['mundo'].get('oculto') or {}).get(k)
def _poe(k, v): return ['mundo', 'oculto', k, 'poe', v]
def _todos(E, pre): return [(k, v) for k, v in (E['mundo'].get('oculto') or {}).items() if k.startswith(pre) and v]
def _sabe_cat(E, pid, k): import materiais; return materiais.cat_sabida(E, estado.eu(E) or pid, k) is not None      # quem lê a tela sabe de que categoria é esta matéria?
def _tela(E, k, p=None): return estado.nome_bem(bem(k), p)
def _sinal(k): return _m(k)['sinal'].partition('|')[0]
def _carga(p, b): return int((p.get('carga') or {}).get(b, 0) or 0)
def _vivos(E): return [(k, p) for k, p in E['gente'].items() if p.get('estado') == 'vivo']
def _npcs(E): return [(k, p) for k, p in _vivos(E) if not p.get('jogador')]
def _dia(E): return E['relogio']['dia']
def _chegou(n): return 'chegou' if n == 1 else 'chegaram'
def _falta(n): return f"{'falta' if n == 1 else 'faltam'} {n}"
def _num(txt, o_que, de=1, ate=None):
    """o número que veio escrito no comando, entre `de` e `ate`; o que não é número, ou passa da conta, é recusa limpa"""
    s = str(txt).strip(); n = int(s) if s.isascii() and s.isdigit() else None
    if n is None or n < de or ate is not None and n > ate: sys.exit(f"{o_que} é um número" + (f' de {de} a {ate}' if ate is not None else f' de {de} para cima') + f', e não "{txt}". Nada mudou.')
    return n
def _e_num(txt): return str(txt).lstrip('+-').replace('.', '', 1).replace(',', '', 1).isdigit()      # tem cara de número (para o -1 e o 1,5 ganharem a recusa certa, e não virarem nome)
def _uid(E, pre):
    n = 1
    while _r(E, f'{pre}/{n}') is not None: n += 1
    return f'{pre}/{n}'
def _mao(p, of): m = p.get('maestria'); return m.get(of, 0) if isinstance(m, dict) else 0
def _conhece(p, k): return caderno.sabe(p, 'mat/' + k)
def _povoados(E): return sorted(k for k, l in E['lugares'].items() if l.get('tipo') in M.POVOADOS)
def _papel(E, lid, papeis): return sorted(k for k, p in _npcs(E) if p.get('lugar') == lid and p.get('papel') in papeis and not estado.fora(E, k))
def _ferreiros(E, mao=4): return sorted(k for k, p in _npcs(E) if max(_mao(p, 'forja'), _mao(p, 'couro')) >= mao)
def _terra(E, lid): return (E['lugares'].get(lid) or {}).get('reino') or 'r_hoje'
def lei(E, lid, k):
    """a lei daquela terra sobre a matéria: 'proibido', 'sagrado', 'taxado' ou ''"""
    x = (_m(k) or {}).get('lei') or {}; t = _terra(E, lid)
    if t in x: return x[t]
    f = getattr(estado.da_etapa('reinos'), 'LEI_ESSENCIA', None); return ((f or {}).get(t) or {}).get((_m(k) or {}).get('essencia'), '') if isinstance(f, dict) else ''


# ---------- a cobiça: quanta gente sabe o que ele tem (o jogador vê os sinais, nunca o número) ----------
def cobica_ef(E, pid, k, n=1):
    if (_m(k) or {}).get('cat', 0) < W.COBICA['desde'] or n <= 0: return []
    return [['mundo', 'oculto', f'cobiça/{pid}.{k}', 'soma', n], _poe(f'cobiça/{pid}._dia', _dia(E))]


# ---------- a ferramenta de coleta que fala (§2.3) ----------
def ferramenta(E, pid):
    """a peça de coleta que fala: a de maior categoria (no empate, a mais inteira), ou None"""
    import tabelas_oficio as O
    L_ = [it for it in E['itens']['itens'].values() if it.get('dono') == pid and it.get('tipo') == 'ferramenta' and it.get('forma') in O.FERRAMENTA_COLETA and it['dur'][0] > 0]
    return max(L_, key=lambda it: (it['cat'], it['dur'][0], it['id'])) if L_ else None


def colhe(E, pid):
    """{essência: nível} da ferramenta de coleta que ele leva. O nível de cima toma o lugar do de baixo; o nível que ainda espera outra parte do jogo (tabelas: COLETA_ESPERA) fala como o de baixo"""
    if not G.vale(E): return {}
    it = ferramenta(E, pid)
    if not it: return {}
    import essencias
    f = getattr(estado.da_etapa('materiais'), 'vista', None); it = f(E, it) if f else it
    return {e: fala_como(e, n) for e, n, _ in essencias.da_peca(it)}


def fala_como(e, n):
    """o nível em que a ferramenta desta essência fala hoje: o dela, ou o primeiro de baixo que já faz alguma coisa"""
    while n > 1 and W.COLETA_ESS[e][n - 1] is None: n -= 1
    return n


def frase_coleta(e, n):
    """(materiais.estuda e as telas) o que uma ferramenta desta essência e deste nível FAZ, em palavras; e, se o nível dela ainda espera, que por ora ela fala mais baixo"""
    m = fala_como(e, n); return W.COLETA_ESS[e][m - 1] + ('' if m == n else ' (mais do que isto, por ora, ela não diz)')


def _fala(E, pid, e, n): return colhe(E, pid).get(e) == n
def _frase(e, n): return W.COLETA_ESS[e][n - 1]
def _sem_conta(e, n): f = _frase(e, n); return f.partition(': ')[2] if (e, n) in W.COLETA_USO else f      # a frase sem o "uma vez por saída: "
def _saida_k(E, pid):
    """a chave da saída aberta (o `uma vez por saída` vale até voltar a um povoado)"""
    s = ((E['gente'][pid].get('marca') or {}).get('caca') or {}); d = (E['gente'][pid].get('marca') or {}).get('masmorra') or {}
    return f"s{s.get('desde')}" if s.get('desde') is not None else f"d{d.get('desde', d.get('dia', 0))}" if d else f"p{_dia(E)}"


def _nesta_saida(E, pid, k):
    """a chave `k` é a desta saída? O que se pediu em casa, no dia em que se saiu, vale para a saída"""
    m = E['gente'][pid].get('marca') or {}; s = m.get('caca') or m.get('masmorra') or {}; return k is not None and k in (_saida_k(E, pid), f"p{s.get('dia')}" if s.get('dia') else None)


def _gasta_fala(E, pid, e):
    """(o efeito que gasta a vez da essência, ou None; o porquê de não poder). None, '' = não custa vez nenhuma"""
    n = colhe(E, pid).get(e); it = ferramenta(E, pid)
    if not n: return None, f'a sua ferramenta não fala de {TE.nome(e) if hasattr(TE, "nome") else e}'
    q = W.COLETA_USO.get((e, n))
    if q == 'S':
        m = (E['gente'][pid].get('marca') or {}).get('colhe_s') or {}; k = _saida_k(E, pid); L_ = m.get('e', []) if _nesta_saida(E, pid, m.get('k')) else []
        return (None, 'nesta saída já falou') if e in L_ else (['pessoa', pid, 'marca.colhe_s', 'poe', dict(k=k, e=L_ + [e])], '')
    if q == 'M':
        r = _r(E, f"peca/{it['id']}") or {}; d = r.get('colhe')
        return (None, f'ela só fala assim uma vez a cada 28 dias (de novo no Dia {d + 28})') if d is not None and _dia(E) - d < 28 else (_poe(f"peca/{it['id']}", dict(r, colhe=_dia(E))), '')
    return None, 'isto ela faz sozinha, sem pedir'


def _age_so(E, pid, e, n):
    """a fala que age sozinha, na primeira ocasião da saída: o efeito que gasta a vez, ou None se não é a dela ou se já falou"""
    return _gasta_fala(E, pid, e)[0] if pid and _fala(E, pid, e, n) else None


PEDIDAS = {('peso', 2), ('som', 1), ('som', 3), ('vida', 3), ('tempo', 2), ('silêncio', 2)}      # as que valem no bloco que vem; as outras de conta agem na hora do pedido, ou sozinhas (W.COLETA_SOZINHA)


def _pede(E, pid):
    """o que ele pediu à ferramenta para o bloco que vem (dict e, n, k, esp), se ainda é a mesma saída; senão {}"""
    m = (E['gente'][pid].get('marca') or {}).get('colhe_pede') or {}; return m if _nesta_saida(E, pid, m.get('k')) else {}


def _ceu_dias(E, lid, pid, dias=3):
    """o céu dos próximos dias naquele lugar, em palavras (o plano do dia já está escrito: ceu)"""
    import ceu
    t0 = estado.agora(E); B = M.BLOCOS_DIA; L_ = []
    if not ceu.nome(E, lid, t0, pid): return ''
    for d in range(dias):
        qs = list(dict.fromkeys(ceu.nome(E, lid, t, pid) for t in range(max(t0, (t0 // B + d) * B), (t0 // B + d + 1) * B))); qs = [q for q in qs if q and q != 'limpo'] or ['limpo']
        L_.append(('hoje', 'amanhã', 'depois de amanhã')[d] + ', ' + ' e '.join(ceu.K.DIZ[q] for q in qs))
    return '; '.join(L_)


def _abre_em(E, k):
    """o primeiro dia (de hoje a um ano) em que a janela da matéria pode abrir, pelo que se conta em dias: a estação, a noite do ano, os primeiros dias do ano. None se ela não tem disso"""
    j = _m(k)['janela'] or {}; d0 = _dia(E)
    if 'noite' in j:
        n = _noite(E, k); return n if n >= d0 else None
    if not j.get('estacao') and not j.get('ano'): return None
    return next((d for d in range(d0, d0 + M.ANO) if (not j.get('estacao') or M.ESTACOES[((d - 1) % M.ANO) // M.ESTACAO] in j['estacao']) and (not j.get('ano') or (d - 1) % M.ANO < j['dias'])), None)


def conta_aqui(E, pid, lid, k=None):
    """o que a ferramenta conta deste lugar sem ninguém pedir (o céu, quantas há, quando volta, quem morreu ali): linhas. `k`: só daquela matéria"""
    c = colhe(E, pid); p = E['gente'][pid]; ks = [k] if k else vistos(E, pid, lid); L_ = []
    if c.get('terra') == 1: L_ += [f"{_tela(E, x, p)}: {veios_de(E, lid).get(x, 0)} aqui" for x in ks]
    if c.get('tempo') == 1:
        for x in ks:
            v = _volta_em(E, lid, x); a = _abre_em(E, x) if not aberta(E, lid, x)[0] else None
            if v: L_.append(f"{_tela(E, x, p)}: a próxima volta em {'uns ' if _m(x)['base'] == 'metal' else ''}{estado.tantos(v, 'dia')}")
            if a and a > _dia(E): L_.append(f"{_tela(E, x, p)}: abre no Dia {a}")
    if c.get('vento') == 1 and (t := _ceu_dias(E, lid, pid)): L_.append(f'o céu: {t}')
    if c.get('podridão') == 1 and not k:
        ms = sorted(((q.get('morte') or {}).get('dia') or 0, q['nome']) for q in E['gente'].values() if q.get('estado') == 'morto' and (q.get('morte') or {}).get('onde') == lid)
        L_.append('ninguém que tenha nome morreu aqui' if not ms else 'morreram aqui: ' + ', '.join(f"{nm} ({'hoje' if d >= _dia(E) else 'há ' + estado.tantos(_dia(E) - d, 'dia')})" for d, nm in ms[-8:]))
    return [f'A ferramenta conta: {x}.' for x in L_]


def _cmd_colhe(E, pid, a, op):
    import caca
    p = E['gente'][pid]; c = colhe(E, pid); lid = estado.onde(E, pid)
    if not a: return '\n'.join(['A ferramenta de coleta não fala.'] if not c else [f"{ferramenta(E, pid)['nome']}: {_frase(e, n)}" + (f" (pede-se: `colhe {e}`)" if (e, n) in W.COLETA_USO and (e, n) not in W.COLETA_SOZINHA else '') for e, n in c.items()] + conta_aqui(E, pid, lid))
    e = next((x for x in TE.E if x == a[0].lower()), None) or sys.exit(f'não há a essência "{a[0]}"'); n = c.get(e)
    if (e, n) in W.COLETA_SOZINHA: sys.exit('Isto ela faz sozinha, na primeira ocasião da saída. Nada mudou.')
    ef, nao = _gasta_fala(E, pid, e)
    if nao: sys.exit(nao[:1].upper() + nao[1:] + '. Nada mudou.')
    if (e, n) in PEDIDAS:
        x = {}; diz = _sem_conta(e, n)
        if (e, n) == ('som', 1):
            s = caca.saida(p) or {}
            if s.get('quer') != 'caça' or s.get('fase') != 'procura' or not s.get('restam'): sys.exit('Chama-se um bicho no meio de uma caçada, com bloco de procura por gastar. Nada mudou.')
            esp = _bicho_dito(E, s['ermo'], ' '.join(a[1:])) or sys.exit(f"Diga um bicho que more ali e não seja chefe nem passe de Raro: `colhe som {'|'.join(_chamaveis(E, s['ermo'])) or 'BICHO'}`. Nada mudou.")
            x = dict(esp=esp); diz = f"a ferramenta canta, e {caca._nome(esp)} vem"
        estado.aplica(E, 'coletar', [ef, ['pessoa', pid, 'marca.colhe_pede', 'poe', dict(e=e, n=n, k=_saida_k(E, pid), **x)]], onde=lid, quem=[pid], texto=f"{p['nome']} pede à ferramenta: {diz}")
        return f"No próximo bloco: {diz}."
    if (e, n) in (('raio', 2), ('mente', 3)):
        s = caca.saida(p) or {}; enc = s.get('encontro') or {}; esp = enc.get('especie')
        if s.get('fase') != 'encontro' or not esp: sys.exit('Isto se usa com um bicho à sua frente, no ermo. Nada mudou.')
        cat = caca._E(esp)['cat']
        if caca._E(esp)['chefe'] or enc.get('toca') or (e == 'raio' and (cat > 1 or enc.get('n', 1) > 1)): sys.exit('Com este a ferramenta não pode. Nada mudou.')
        estado.aplica(E, 'coletar', [ef, ['pessoa', pid, 'marca.caca', 'poe', dict(s, encontro=dict(enc, investe=False, persegue=False))]], onde=lid, quem=[pid], texto=f"a ferramenta de {p['nome']} fala com o bicho que estava à frente")
        R = caca.deixar(E, pid); return ('O raio desce pelo cabo, e o bicho cai atordoado: não há luta.' if e == 'raio' else 'Você pede passagem, e ele ouve.') + '\n' + R['texto']
    if (e, n) == ('terra', 3):
        k = next((k for k, q in sorted(veios_de(E, lid).items()) if _m(k)['base'] == 'metal' and _m(k)['cat'] in W.METAL_VOLTA and q < teto_de(E, lid).get(k, 0) and caderno.sabe(p, f'lugar/{lid}@{k}')), None) or sys.exit('Não há aqui um metal que volte, já visto e já tirado. Nada mudou.')
        estado.aplica(E, 'coletar', [ef, ['lugar', lid, 'veios.' + k, 'soma', 1]], onde=lid, quem=[pid], texto=f"a terra devolve 1 de {_tela(E, k)} {estado.em(E, lid)}")
        return f"A terra devolve 1 de {_tela(E, k)}."
    if (e, n) == ('tempo', 3):
        ks = [k for k in vistos(E, pid, lid) if _prazo(k) and veios_de(E, lid).get(k, 0) < teto_de(E, lid).get(k, 0)] or sys.exit('Não há aqui nada que volte, já visto e já tirado. Nada mudou.')
        estado.aplica(E, 'coletar', [ef] + [['lugar', lid, 'veios.' + k, 'soma', 1] for k in ks], onde=lid, quem=[pid], texto=f"o tempo anda depressa {estado.em(E, lid)}")
        return 'O que volta, voltou: ' + ', '.join(f'1 de {_tela(E, k, p)}' for k in ks) + '.'
    if len(a) < 2: sys.exit('Diga a matéria, uma que esteja no caderno: `colhe sorte NOME`')      # (a sorte, 3: a última das que agem na hora)
    k = _acha_nome(E, p, ' '.join(a[1:]), [x for x in TM.MATERIAL if _conhece(p, x)]) or sys.exit('Essa não está no seu caderno. Nada mudou.')
    if veios_de(E, lid).get(k, 0) > 0:
        estado.aplica(E, 'coletar', [ef] + _pagina_lugar(E, pid, lid, k), onde=lid, quem=[pid], texto=f"{p['nome']} diz um nome, e a ferramenta pende"); return f"Há {_tela(E, k)} aqui: {_sinal(k)}."
    perto = next((x for v in E['lugares'][lid].get('vizinhos') or [] for x in caca.ermos(E, v) if x != lid and veios_de(E, x).get(k, 0) > 0), None)
    estado.aplica(E, 'coletar', [ef], onde=lid, quem=[pid], texto=f"{p['nome']} diz um nome, e a ferramenta fica quieta"); return f"Aqui não há. {'Há ' + estado.em(E, perto) + '.' if perto else 'Nem no ermo vizinho.'}"


def _chamaveis(E, lid): import caca; return sorted(x for x in caca.bichos_de(E, lid) if not caca._E(x)['chefe'] and caca._E(x)['cat'] <= 2)
def _bicho_dito(E, lid, txt):
    import caca, porta
    q = porta._raso(txt.strip()); return next((x for x in _chamaveis(E, lid) if q and q in (porta._raso(x), porta._raso(caca._E(x)['nome']))), None)


# ---- o que a ferramenta faz sozinha, nos pontos do ermo, da masmorra e da mesa
@G.em('ermo.acaso')
def _acaso_do_ermo(x, E, pid, lid):
    """a chance de bicho neste bloco: o barulho de há pouco, que dobra, já vem contado (caca.acaso); à noite, o fogo corta metade; quem trabalha em silêncio não chama nenhum"""
    if not pid: return x
    c = colhe(E, pid)
    if c.get('silêncio') == 1 and ((E['gente'][pid].get('marca') or {}).get('caca') or {}).get('quer') == 'coleta': return 0
    return x / 2 if c.get('fogo') == 1 and E['relogio']['bloco'] in M.ESCUROS else x


@G.em('ermo.certo')
def _bicho_chamado(E, pid, lid, escuro):
    """o bicho que o som chamou no bloco passado chega neste, e é esperado"""
    q = _pede(E, pid); esp = q.get('esp')
    if not esp: return None
    import caca
    estado.aplica(E, 'coletar', [['pessoa', pid, 'marca.colhe_pede', 'poe', None]], onde=lid, quem=[pid], texto=f"o som que {E['gente'][pid]['nome']} tirou da ferramenta correu {estado.em(E, lid)}")
    return dict(especie=esp, n=1, viu='caçador', margem=0, escuro=escuro) if caca.bichos_de(E, lid).get(esp, 0) >= 1 else None


@G.em('ermo.encontro')
def _o_que_aparece(enc, E, pid, L_):
    if enc.get('viu') != 'bicho' or enc.get('toca'): return enc
    c = colhe(E, pid)
    if c.get('sombra') == 1 and estado.sorte(E, f'materiais|{pid}|sombra').random() < .5: L_.append('A sombra da ferramenta é maior que a sua: ele ainda não viu você.'); return {k: v for k, v in dict(enc, viu='caçador', margem=0).items() if k not in ('investe', 'persegue')}
    if c.get('mente') == 1: L_.append(f"A ferramenta lê o bicho: {'vai investir' if enc.get('investe') else 'não vai investir'}, e {'corre atrás de quem foge' if enc.get('persegue') else 'não corre atrás de quem foge'}.")
    return enc


@G.em('ermo.ida')
def _ida_curta(n, E, pid, lid): return max(1, n - 1) if _fala(E, pid, 'passagem', 1) else n


@G.em('masmorra.entrada')
def _entrada_funda(ent, E, pid, mid):
    """a sala vazia mais funda que ele já pisou, e de onde sabe voltar; ou a entrada de sempre"""
    if not _fala(E, pid, 'passagem', 2): return ent
    import masmorra
    v = set((((E['gente'][pid].get('marca') or {}).get('mapa') or {}).get(mid) or {}).get('salas') or [])
    for s in reversed(masmorra.salas(E, mid)):
        if s == ent: break
        if s in v and not masmorra.ocupada(E, s) and masmorra._rota(E, pid, dict(masmorra=mid, sala=s, caminho=[s])) is not None: return s
    return ent


@G.em('sala.entra', ordem=40)
def _luz_no_chao(E, pid, sid):
    import masmorra
    ar = [dict(a) for a in E['lugares'][sid].get('armadilhas') or []]; ix = [i for i, a in enumerate(ar) if a.get('onde', 'chão') == 'chão' and a.get('achada') is None and a.get('feita') is None]; ef = _age_so(E, pid, 'luz', 2) if ix else None
    if not ef: return []
    for i in ix: ar[i]['achada'] = _dia(E)
    estado.aplica(E, 'masmorra', [ef, ['lugar', sid, 'armadilhas', 'poe', ar]], onde=sid, quem=[pid], texto=f"a ferramenta de {E['gente'][pid]['nome']} acende, e mostra o chão {estado.em(E, sid)}")
    return [f"A ferramenta acende e mostra o chão: {', '.join(masmorra._arm_nome(ar[i]) for i in ix)}. Ninguém pisa ali."]


@G.em('sala.viu')
def _guardiao_que_dorme(viu, E, pid, sid, atento, L_):
    if viu != 'eles' or atento >= 0 or not (ef := _age_so(E, pid, 'sombra', 2)): return viu
    estado.aplica(E, 'masmorra', [ef], onde=sid, quem=[pid], texto=f"a sombra da ferramenta de {E['gente'][pid]['nome']} cobre o grupo {estado.em(E, sid)}"); L_.append('A sombra da ferramenta cobre todos: quem dorme aqui não acorda.'); return 'grupo'


@G.em('armadilha.pega')
def _nao_me_pega(pega, E, pid, sid, a, L_):
    if not pega: return pega
    c = colhe(E, pid); runa = a['tipo'] == 'runa'; nm = E['gente'][pid]['nome']
    def gasta(e, t): estado.aplica(E, 'masmorra', [_gasta_fala(E, pid, e)[0]], onde=sid, quem=[pid], texto=f"a ferramenta de {nm} cala uma armadilha {estado.em(E, sid)}"); L_.append(t); return []
    if runa and c.get('vazio') == 3: L_.append('A runa não acha ninguém: a ferramenta engole a luz dela.'); return []
    if runa and _age_so(E, pid, 'vazio', 2): return gasta('vazio', 'A runa se apaga antes de acender, engolida pela ferramenta.')
    if runa and c.get('vazio') == 1 and pid in pega: L_.append(f'A runa passa por {nm} como se ali não houvesse ninguém.'); return [q for q in pega if q != pid]
    if pid in pega and _age_so(E, pid, 'sorte', 2): return gasta('sorte', f'A armadilha emperra debaixo de {nm}.')
    return pega


def _quem_leva(E, pid):
    """de quem é a ferramenta que vale para a refeição desta pessoa: a sua, ou a de quem comanda a saída em que ela vai"""
    m = E['gente'][pid].get('marca') or {}; return next((x['de'] for x in (m.get('caca'), m.get('masmorra')) if isinstance(x, dict) and x.get('de') in E['gente']), pid)


@G.em('comida.racao')
def _come_menos(E, pid):
    """(quanto da comida esta refeição gasta, os efeitos), ou None: o de sempre"""
    if _fala(E, pid, 'fome', 3) or _fala(E, _quem_leva(E, pid), 'fome', 3): return 0, []
    if not _fala(E, pid, 'fome', 1): return None
    meia = (E['gente'][pid].get('marca') or {}).get('racao_meia'); return (0, [['pessoa', pid, 'marca.racao_meia', 'poe', None]]) if meia else (1, [['pessoa', pid, 'marca.racao_meia', 'poe', True]])


def _pid_de(E, p): return next((k for k, q in E['gente'].items() if q is p), None)


@G.em('passiva')
def _ferramenta_no_rastro(E, p, gancho, ctx):
    if E is None or gancho not in ('rastro', 'surpresa'): return 0
    pid = _pid_de(E, p); c = colhe(E, pid) if pid else {}
    if not c: return 0
    if gancho == 'surpresa':
        l = E['lugares'].get(ctx.get('ermo') or estado.onde(E, pid)) or {}; hs = {l.get('habitat')} | {(E['lugares'].get(v) or {}).get('habitat') for v in l.get('ponta') or []}
        return 1 if c.get('espinho') == 1 and hs & {'floresta', 'brejo'} else 0
    return (W.LUZ_RASTRO if c.get('luz') == 1 else 0) + (W.SANGUE_RASTRO if c.get('sangue') == 1 and ctx.get('sangue') else 0) + (4 if c.get('mente') == 2 and ctx.get('escuro') else 0)


@G.em('coleta.chance')
def _os_seus_puxam(E, p, lid, b):
    pid = _pid_de(E, p); n = colhe(E, pid).get('elo') if pid else None
    if n not in W.ELO_AJUDA: return 0
    m = p.get('marca') or {}; com = [q for q in ((m.get('caca') or m.get('masmorra') or {}).get('com') or []) if (E['gente'].get(q) or {}).get('estado') == 'vivo']
    return min(W.ELO_AJUDA[n][1], W.ELO_AJUDA[n][0] * len(com))


@G.em('luta.cenario')
def _espinho_prende(E, S, C):
    """a luta com um bicho até Raro abre com ele preso, na primeira do dia (ou da saída) de quem leva o espinho"""
    import caca
    for f in S['L']:
        pid = f.get('id')
        if pid not in E['gente'] or not (ef := _age_so(E, pid, 'espinho', 2)): continue
        b = next((x for x in S['L'] if x['lado'] != f['lado'] and x.get('bicho') and caca._E(x['bicho'])['cat'] <= 2 and not caca._E(x['bicho'])['chefe'] and not x['preso']), None)
        if b: b['preso'] = True; b['col_preso'] = 2; L.diz(S, f"  um espinho cresce da ferramenta de {f['nome']} e prende {b['nome']}"); estado.aplica(E, 'luta', [ef], onde=estado.onde(E, pid), quem=[pid], texto=f"a ferramenta de {f['nome']} fala na abertura da luta"); return


@G.em('luta.turno')
def _espinho_solta(S, f):
    if f.get('col_preso') and S['r'] > f['col_preso']:
        f.pop('col_preso')
        if not any(p == 'pernas' and g for p, g in f['feridas']): f['preso'] = False


# ---------- os veios ----------
def _conta_lugar(E, lid, campo): return {k: int(n) for k, n in ((E['lugares'].get(lid) or {}).get(campo) or {}).items() if k in TM.MATERIAL}
def veios_de(E, lid): return _conta_lugar(E, lid, 'veios')
def teto_de(E, lid): return _conta_lugar(E, lid, 'veios_teto')


def _noite(E, k):
    """o dia da única noite do ano em que a matéria abre (fixo no ano), ou None"""
    j = _m(k)['janela'] or {}
    if 'noite' not in j: return None
    ano = (_dia(E) - 1) // M.ANO; i = M.ESTACOES.index(j['estacao'][0]); return ano * M.ANO + i * M.ESTACAO + 1 + estado.sorte_fixa(E, f'materiais|{k}|noite|{ano}').randrange(M.ESTACAO)


def _ceu_ha(E, lid, q, dias):
    import ceu
    if not ceu.vale(E) or not ceu.aberto(E, lid): return False
    t = estado.agora(E); z = ceu.terra(E, lid); return any(ceu._em(E, z, x) == q for x in range(max(0, t - dias * M.BLOCOS_DIA), t + 1))      # o ceu.nome de cada bloco, achando a terra uma vez só


def aberta(E, lid, k, pid=None):
    """(a janela da matéria está aberta ali agora?; o porquê de não)"""
    j = _m(k)['janela'] or {}; c = colhe(E, pid) if pid else {}; est = estado.estacao(E); b = E['relogio']['bloco']; antes = 0
    if pid and _pede(E, pid).get('e') == 'tempo': antes = 7
    if j.get('estacao') and est not in j['estacao'] and not (c.get('fogo') == 2 and _m(k)['base'] == 'metal' and 'inverno' in j['estacao']):
        prox = M.ESTACOES[((_dia(E) - 1 + antes) % M.ANO) // M.ESTACAO]
        if prox not in j['estacao']: return False, 'não é a estação dela'
    if j.get('hora') and b not in j['hora'] and c.get('luz') != 3: return False, 'não é a hora dela'
    if 'noite' in j and c.get('luz') != 3:
        d = _noite(E, k)
        if not (d - antes <= _dia(E) <= d and b in M.ESCUROS): return False, 'ela só abre numa noite do ano'
    if j.get('depois_de') and not _ceu_ha(E, lid, j['depois_de'], j['dias']): return False, f"só depois de {j['depois_de']}"
    if j.get('ano') and (_dia(E) - 1) % M.ANO >= j['dias']: return False, 'ela já foi embora, este ano'
    return True, ''


def _pagina_lugar(E, pid, lid, k): return caderno.aprende(E, pid, f'lugar/{lid}@{k}', f"{estado.em(E, lid)[:1].upper() + estado.em(E, lid)[1:]}: {_sinal(k)}. Chama-se {_tela(E, k, E['gente'][pid]).split(' (')[0]}" + (f" (`materiais.py aqui {lid}`)" if E['lugares'][lid].get('tipo') == 'ermo' else ''))
def _anao(p): q = p.get('povo'); return (q.get('povo') if isinstance(q, dict) else q) == 'anão'


def chance_de_ver(E, pid, k):
    p = E['gente'][pid]; c = _m(k)['cat']
    if c not in W.VER: return 0.0
    x = W.VER[c] * (2 if _conhece(p, k) else 1) * (2 if _m(k)['base'] == 'metal' and _anao(p) else 1) * (2 if _m(k)['base'] == 'metal' and _fala(E, pid, 'raio', 1) else 1)
    return min(W.VER_MAX, x)


def procura(E, pid, lid, chave):
    """UM dado para UMA matéria dali: a que ainda não se viu, com a janela aberta. Devolve as linhas do sinal"""
    p = E['gente'][pid]
    if ((p.get('marca') or {}).get('mat.sem_sinal') or 0) > _dia(E): return []      # quem matou a corça branca não acha nada por um tempo
    vs = sorted(k for k, n in veios_de(E, lid).items() if n > 0 and _m(k)['cat'] in W.VER and not caderno.sabe(p, f'lugar/{lid}@{k}') and aberta(E, lid, k, pid)[0])
    if not vs: return []
    rs = estado.sorte(E, f'materiais|{lid}|{chave}|sinal'); k = rs.choice(vs)
    if rs.random() >= chance_de_ver(E, pid, k): return []
    return _mostra_veio(E, pid, lid, k)


def _mostra_veio(E, pid, lid, k, quem=None):
    p = E['gente'][pid]; sala = E['lugares'][lid].get('tipo') != 'ermo'
    estado.aplica(E, 'coletar', _pagina_lugar(E, pid, lid, k), onde=lid, quem=[pid], texto=f"{(E['gente'][quem]['nome'] + ' mostra a ' + p['nome']) if quem else p['nome'] + ' repara em'} uma coisa {estado.em(E, lid)}")
    return [f"UM SINAL: {_sinal(k)}. Chame de {_tela(E, k, p)}: `caca.py coletar \"{_tela(E, k, p).split(' (')[0]}\"" + ('' if sala else f' {lid}') + "`."]


@G.em('coleta.depois')
def _olha_o_chao(E, pid, lid): return procura(E, pid, lid, f"{pid}|bloco")


@G.em('sala.entra')
def _olha_a_sala(E, pid, sid):
    k = f"materiais/sala/{sid}"
    if _r(E, k) or not veios_de(E, sid): return []
    out = procura(E, pid, sid, f'{pid}|sala'); estado.aplica(E, 'coletar', [_poe(k, _dia(E))], onde=sid, quem=[pid], texto='(segredo do Mestre) a sala foi olhada'); return out


def _acha_nome(E, p, txt, ks):
    """a chave de matéria que responde por estas palavras, entre `ks`: a chave (ou o nome), ou o que a tela mostra a ele (materiais.quem_atende: a mesma conta de todo nome digitado); None se nenhuma"""
    import materiais as A
    q = A.raso(txt.partition(':')[0]); ks = list(ks); return next((k for f in (lambda k: k, lambda k: _m(k)['nome']) for k in ks if A.raso(f(k)) == q), None) or next(iter(A.quem_atende(E, p, q, ks)), None)


def vistos(E, pid, lid):
    """os veios dali que ele já viu (a página do lugar)"""
    p = E['gente'][pid]; return sorted(k for k in set(veios_de(E, lid)) | set(teto_de(E, lid)) if caderno.sabe(p, f'lugar/{lid}@{k}'))


# ---------- tirar ----------
def _grupo_de(k): b = _m(k)['base']; return 'metal' if b == 'metal' else 'planta'
def _e_planta(k): return _m(k)['grupo'] == 'planta'
def _eh_bicho(k): return _m(k)['grupo'] == 'parte'
def pede_mao(k): return W.MAO[_m(k)['cat']]


def mao_para(E, pid, k, lid=None):
    """a mão desta pessoa para esta matéria: a de coleta (a de caça, no bicho); a casta que conhece a coisa conta seis"""
    p = E['gente'][pid]; m = _mao(p, 'caça') if _eh_bicho(k) else _mao(p, 'coleta'); q = p.get('papel') or ''; cl = p.get('classe') or ''
    for quem, (de, n) in W.MAO_DE_CASTA.items():
        if quem in (q, cl) and ((de == 'planta' and _e_planta(k)) or (de == 'peçonha' and (_m(k)['base'] == 'peçonha' or (E['lugares'].get(lid) or {}).get('habitat') == 'brejo'))): m = max(m, n)
    return m


def quem_tira(E, pid, com, k, lid):
    """a melhor mão da companhia (no empate, quem comanda)"""
    return max([pid] + [c for c in com if E['gente'].get(c, {}).get('estado') == 'vivo'], key=lambda q: (mao_para(E, q, k, lid), q == pid))


def _nao_se_usa(p, pal):
    return any(x in ' '.join(str(v) for v in (p.get('veste') or {}).values()) for x in pal)


def _sem_nome(E, pid, x):
    """o preparo na tela: sem o nome da matéria que ele ainda não conhece"""
    return x if caderno.sabe(E['gente'][pid], 'mat/couro-de-inverneira@nome') else x.replace(' ou couro de inverneira', '')


def preparo_ok(E, pid, com, lid, nome, k):
    """(o preparo desta planta está feito?; o que ele gasta: {bem: n}; quanto tira do número)"""
    import ceu
    x = W.PREPAROS.get(nome); g = [E['gente'][q] for q in [pid] + list(com)]; p = g[0]
    if not x: return False, {}, 0
    t, a = x[0], x[1] if len(x) > 1 else None; q = ceu.nome(E, lid); n = 0; ok = False
    if t == 'bem': n = x[2]; ok = _carga(p, a) >= max(1, n)
    elif t == 'junto': ok = len(g) > 1
    elif t == 'papel': ok = any(y.get('papel') in a or y.get('classe') in a for y in g[1:]) or p.get('classe') in a
    elif t == 'ceu': ok = q in a
    elif t == 'ceu_ou_rio': ok = q in a or (E['lugares'][lid].get('habitat') == 'brejo')
    elif t == 'nao_ceu': ok = q not in a
    elif t == 'seco': ok = q not in ('chuva', 'lama')
    elif t == 'estacao': ok = estado.estacao(E) in a
    elif t == 'dia': ok = E['relogio']['bloco'] not in M.ESCUROS
    elif t == 'sabe': ok = any(caderno.sabe(y, f'mat/{k}{a}') for y in g)
    elif t == 'veste': ok = any(it.get('dono') == pid and it.get('uso') and (it.get('material') in a or it.get('materia_de') in a) for it in E['itens']['itens'].values()) or any(_carga(p, y) > 0 for y in ('pano', 'couro:0', 'couro:1'))
    elif t == 'arma': ok = any(it.get('dono') == pid and it['tipo'] in ('arma', 'ferramenta') and not it.get('materia_de') for it in E['itens']['itens'].values())
    elif t == 'sem_mana': ok = all(not (y.get('mana') or 0) for y in g)
    elif t == 'nunca_arrancou': ok = not any((y.get('marca') or {}).get('arrancou') for y in g)
    elif t == 'sempre': ok = True
    return ok, ({a: n} if ok and t == 'bem' and n else {}), (x[2] if t != 'bem' and len(x) > 2 and isinstance(x[2], int) else W.PREPARO) if ok else 0


def numero(E, pid, com, lid, k, escoras=0, cat=None):
    """a conta de tirar uma unidade: dict(quem, contra, falta (graus), preparos=[nomes], gasta={bem: n}, atributo, mais). `cat`: como se a matéria fosse desta categoria (a faixa de quem não a sabe)"""
    m = _m(k); cat = cat or m['cat']; q = quem_tira(E, pid, com, k, lid); falta = max(0, math.ceil((W.MAO[cat] - mao_para(E, q, k, lid)) / 2)); base = W.CONTRA[cat]; ps = []; gasta = {}; menos = 0
    if m['base'] == 'metal': menos = W.PREPARO * escoras
    elif _e_planta(k):
        for nm in (m['tira'] or {}).get('preparo') or ():
            ok, g, v = preparo_ok(E, pid, com, lid, nm, k)
            if ok: ps.append(nm); menos += v; gasta.update(g)
    at = 'Força' if m['base'] in ('metal', 'madeira') else 'Agilidade' if _eh_bicho(k) else 'Percepção'
    if _fala(E, q, 'vento', 2) and E['lugares'][lid].get('habitat') == 'serra' and E['gente'][q]['atributos']['Agilidade'] > E['gente'][q]['atributos'][at]: at = 'Agilidade'
    import caca, arvore, povos
    p = E['gente'][q]; b = f"{m['base']}:0"
    mais = mao_para(E, q, k, lid) + arvore.mod(p, 'coleta') + povos.mod(p, 'coleta', bem=b) + talento.dom_visto(p, 'coleta') + caca._vicio(p, 'mao_acha') + caca.ferramenta_coleta(E, p, b) + G.soma('coleta.chance', E, p, lid, bem(k))
    return dict(quem=q, contra=base + W.FALTA * falta - menos, falta=falta, preparos=ps, gasta=gasta, atributo=at, mais=mais)


def chance_de_tirar(E, pid, com, lid, k, escoras=0, cat=None):
    """a chance exata de um teste (a conta da tela)"""
    import caca, corpo
    c = numero(E, pid, com, lid, k, escoras, cat); p = E['gente'][c['quem']]; a = p['atributos'][c['atributo']]
    return sum(w * caca.chance(c['contra'] - c['mais'] - T.bonus(a) - corpo.pena(p, estado.agora(E)) - d) for d, w in T.dados_dist(a).items())


def blocos_de(E, q, k, cat=None): return max(1, W.BLOCOS[cat or _m(k)['cat']] - (1 if _m(k)['base'] == 'metal' and _fala(E, q, 'raio', 3) else 0))


def pode_tirar(E, pid, lid, k):
    """a frase da recusa, ou None"""
    p = E['gente'][pid]; n = veios_de(E, lid).get(k, 0); nm = _tela(E, k, p)
    if not caderno.sabe(p, f'lugar/{lid}@{k}'): return f"{p['nome']} não viu isso {estado.em(E, lid)}"
    if n <= 0: return f"não há mais {nm} {estado.em(E, lid)}" + (': o que se arrancou não volta' if _e_planta(k) and teto_de(E, lid).get(k) == 0 else '')
    if (x := __import__('terras').nao_tira(E, lid, k)): return f"{nm}: {x[:1].lower() + x[1:].rstrip('.')}"
    if x := G.primeiro('coleta.recusa', E, pid, lid, k): return f"{nm}: {x}"      # (variedade)
    ok, pq = aberta(E, lid, k, pid); return None if ok else f"{nm}: {pq}"


ALTURAS = (1, 2, 3, 4, 5)      # as categorias que uma matéria do chão pode ter: a faixa que se mostra a quem não a riscou


def tela_tirar(E, pid, com, lid, k, escoras=0):
    """o que se lê antes de gastar um bloco: a chance, a mão, o preparo, e o que a ferramenta conta. A quem não sabe a categoria, os números saem em faixa: exatos, diriam qual é"""
    p = E['gente'][pid]; c = numero(E, pid, com, lid, k, escoras); q = E['gente'][c['quem']]; b = blocos_de(E, c['quem'], k); ch = chance_de_tirar(E, pid, com, lid, k, escoras)
    if not _sabe_cat(E, pid, k):
        bs = [blocos_de(E, c['quem'], k, x) for x in ALTURAS]; cs = [chance_de_tirar(E, pid, com, lid, k, escoras, x) for x in ALTURAS]
        L_ = [f"{_tela(E, k, p)}: de {min(bs)} a {max(bs)} blocos por unidade, {_faixa(cs)} por teste, conforme o que isto for ({c['atributo']}, pela mão de {q['nome']}); se a mão for curta para isto, falhar estraga 1. O risco na pedra diz a categoria, e com ela o número certo"]
    else: L_ = [f"{_tela(E, k, p)}: {estado.tantos(b, 'bloco')} por unidade, {ch:.0%} por teste ({c['atributo']}, pela mão de {q['nome']})" + (f"; pede {T.MAESTRIAS[pede_mao(k)]}, e a mão que há é curta: falhar estraga 1" if c['falta'] and not _fala(E, c['quem'], 'terra', 2) else '')]
    if _m(k)['base'] == 'metal' and escoras < W.ESCORAS: L_.append(f"Escorar (`escora=1` a {W.ESCORAS}): 1 bloco e 1 de madeira cada, −{W.PREPARO} no número.")
    if _e_planta(k):
        pr = (_m(k)['tira'] or {}).get('preparo') or (); L_.append('Preparo: ' + '; '.join(f"{_sem_nome(E, pid, x)}{' (feito)' if x in c['preparos'] else ''}" for x in pr) + '.') if pr else None
        L_.append('Podar tira 1, e volta. `arranca` leva tudo, e ali nunca mais.')
    return L_ + conta_aqui(E, pid, lid, k)


def _faixa(cs):
    """a chance de quem não sabe o que tem à frente: de quanto a quanto (as duas pontas iguais, uma só)"""
    a, b = (f'{x:.0%}' for x in (min(cs), max(cs))); return a if a == b else f'entre {a} e {b}'


def pede_veio(E, pid, ps, op):
    """(o `coletar` do caca.main) as palavras dizem uma matéria de nome que ele já viu num ermo vizinho, ou onde ele está? → (chave, lugar) ou None. `arranca` e `escora=N` ficam em op"""
    if not G.vale(E): return None
    import caca
    ws = [w for w in ' '.join(ps).split()]
    fora = {x for x in ('arranca', 'conta') if x in ws}; ws = [w for w in ws if w not in fora]
    aqui = estado.onde(E, pid); cand = [aqui] if estado.fora(E, pid) else [aqui] + caca.ermos(E, aqui); p = E['gente'][pid]
    import porta
    raso = lambda x: ' '.join(porta._raso(y) for y in x.replace('_', ' ').split())
    for n in range(len(ws), 0, -1):
        resto = raso(' '.join(ws[n:])); ls = [l for l in cand if not resto or resto in (raso(l), raso(E['lugares'][l]['nome']), raso(E['lugares'][l]['nome'].split(' ', 1)[-1]))]
        for l in ls:
            k = _acha_nome(E, p, ' '.join(ws[:n]), vistos(E, pid, l))
            if k: op.update({x: '1' for x in fora}); return k, l
    return None


def abre_veio(E, pid, k, lid, com=(), blocos=None, op=None):
    """tira uma matéria de nome: no ermo, a saída de coleta de sempre; na sala e no povoado, só os blocos dali"""
    import caca
    s = caca.saida(E['gente'][pid]); s = s if s and s.get('ermo') == lid else None; op = op or {}; esc = _num(op.get('escora') or 0, 'escora=', 0, W.ESCORAS); esc = esc if _m(k)['base'] == 'metal' else 0; p = E['gente'][pid]
    if nao := pode_tirar(E, pid, lid, k): sys.exit(nao[:1].upper() + nao[1:] + '. Nada mudou.')
    ja = _cavado(E, pid, k, lid)      # o que já se cavou ali continua cavado, e a escora posta segura
    if esc and _carga(p, 'madeira:0') < esc - ja.get('feito_esc', 0): sys.exit(f"escorar gasta 1 de madeira por bloco, e {p['nome']} leva {_carga(p, 'madeira:0')}. Nada mudou.")
    v = dict(k=k, esc=max(esc, ja.get('esc', ja.get('feito_esc', 0))), feito_esc=ja.get('feito_esc', 0), feito=ja.get('feito', 0), tirou=ja.get('tirou', 0), arranca=bool(op.get('arranca')) and (_e_planta(k) or 'arranca' in str(_m(k)['tira'] or '') or k == 'pele-da-corça-branca'))
    if s and set(com) - set(s.get('com') or []): sys.exit('Quem está na saída é quem saiu com ele de casa: tire o com=. Nada mudou.')
    com = [c for c in s.get('com') or [] if (E['gente'].get(c) or {}).get('estado') == 'vivo'] if s else com
    sei = _sabe_cat(E, pid, k); falta = _ate_o_teste(E, pid, com, k, lid, v) if sei else 1; ermo = E['lugares'][lid].get('tipo') == 'ermo'; nm = _tela(E, k, p).split(' (')[0]      # quem não a riscou não sabe quantos blocos faltam: a recusa, de graça, diria a categoria
    n = _blocos_ditos(E, pid, com, k, lid, v, s) if blocos in (None, '') else _num(blocos, 'blocos=')
    n = max(1, min(8, n)); curto = f"Com {estado.tantos(n, 'bloco')} não se chega a um teste: {nm} pede {falta}" + (', contando as escoras' if v['esc'] > v['feito_esc'] else '') if n < falta else ''
    if op.get('conta'): return dict(texto='\n'.join(tela_tirar(E, pid, com, lid, k, v['esc']) + [f"Já feito aqui: {x}." for x in [_ja_diz(E, pid, com, k, lid, v)] if x] + ([curto + ('. O que se cavar fica cavado até a volta.' if s else '.')] if curto else []) + ([f"Nesta saída {'resta' if s['restam'] == 1 else 'restam'} {estado.tantos(s['restam'], 'bloco')}."] if s else [])))
    if ermo and estado.fora(E, pid): return _na_saida(E, pid, k, n, v, falta, curto)
    if ermo and curto: sys.exit(f"{curto}, e o que fica em meio se perde na volta: a ida não daria nada. Nada mudou.")
    if ermo: return caca._abre(E, pid, 'coleta', lid, bem(k), n, com, veio=v)
    return dict(texto='\n'.join(([curto + '. O que se cavar fica cavado, enquanto ele não sair daqui.'] if curto else []) + _tira_aqui(E, pid, k, lid, n, v)))


def _blocos_ditos(E, pid, com, k, lid, v, s=None):
    """quantos blocos se trabalha se ele não diz: os que faltam para o teste, com as escoras; a quem não sabe a categoria, os da mais alta que podia ser (o que sobrar dá para outra unidade)"""
    q = quem_tira(E, pid, com, k, lid); sei = _sabe_cat(E, pid, k); n = max(1, (blocos_de(E, q, k) if sei else max(blocos_de(E, q, k, x) for x in ALTURAS)) - v['feito']) + max(0, v['esc'] - v['feito_esc'])
    return n if sei or not s else max(1, min(n, s['restam']))


def _ate_o_teste(E, pid, com, k, lid, v):
    """quantos blocos faltam até o próximo teste neste veio, com as escoras ditas que ainda não estão postas"""
    pede = _pede(E, pid); b = 1 if pede.get('e') == 'som' and not pede.get('esp') else max(1, blocos_de(E, quem_tira(E, pid, com, k, lid), k) - v['feito'])
    return b + max(0, v['esc'] - v['feito_esc'])


def _ja_diz(E, pid, com, k, lid, v): return ' e '.join([f"{v['feito']} de {estado.tantos(blocos_de(E, quem_tira(E, pid, com, k, lid), k), 'bloco')}" if _sabe_cat(E, pid, k) else estado.tantos(v['feito'], 'bloco')] * bool(v['feito']) + [estado.tantos(v['feito_esc'], 'escora')] * bool(v['feito_esc']))


def _cavado(E, pid, k, lid):
    """o que já se cavou desta matéria, ali, sem chegar ao teste: na saída aberta (até a volta), ou no lugar onde ele está (até sair dali). {} se nada"""
    import caca
    s = caca.saida(E['gente'][pid])
    if s and s.get('ermo') == lid:
        if (s.get('veio') or {}).get('k') != k: s = _fecha_veio(E, s)
        v = s.get('veio') or {}; return v if v.get('k') == k else (s.get('cavado') or {}).get(k) or {}
    r = _r(E, f'cavado/{pid}') or {}; return r if (r.get('lid'), r.get('k')) == (lid, k) else {}


def _fecha_veio(E, s):
    """a saída sem o veio que se abriu no meio dela: volta a ser o que era, e o que ficou em meio (os blocos sem teste, as escoras) fica escrito nela, por matéria, para quando ele voltar ao mesmo veio"""
    v = s.get('veio') or {}
    if not v.get('antes'): return s
    c = {x: y for x, y in (s.get('cavado') or {}).items() if x != v['k']}; meio = {x: v[x] for x in ('feito', 'feito_esc') if v.get(x)}
    if meio and veios_de(E, s['ermo']).get(v['k'], 0) > 0: c[v['k']] = meio
    return {x: y for x, y in dict(como_era(s), cavado=c).items() if x != 'cavado' or y}


def _na_saida(E, pid, k, n, v, falta, curto=''):
    """tirar a matéria de nome já estando no ermo: o veio entra na saída que está aberta, e anda pelos blocos dela (a mesma conta de restam, o mesmo acaso, a mesma merenda: `bloco_veio`).
    Acabado o trabalho, a saída volta ao que era, com os blocos que sobraram; o que ficou em meio espera na saída (`cavado`) até a volta"""
    import caca
    p, s = caca._minha(E, pid); lid = s['ermo']; L_ = []
    if s['fase'] == 'luta':
        R = caca.acerta(E, pid)
        if R['fase'] != 'procura': return R
        L_.append(R['texto'].rsplit('\n', 1)[0]); p, s = caca._minha(E, pid)
    if s['fase'] == 'encontro': sys.exit(caca.HA_BICHO)
    r = s['restam']; nm = _tela(E, k, p).split(' (')[0]; so = f"nesta saída só {'resta' if r == 1 else 'restam'} {r}"; casa = lambda: _blocos_ditos(E, pid, s['com'], k, lid, dict(v, feito=0, feito_esc=0))      # de casa, começa-se do começo
    if r <= 0: sys.exit(f"não resta bloco nesta saída: `caca.py volta`, e de casa `caca.py coletar \"{nm}\" {lid} blocos={casa()}`. Nada mudou.")
    if falta > r: sys.exit(f"{nm} pede {estado.tantos(falta, 'bloco')} até o teste, e {so}: {_falta(falta - r)}. O que ficasse em meio se perderia na volta. `caca.py volta`, e de casa `caca.py coletar \"{nm}\" {lid} blocos={casa()}`. Nada mudou.")
    if n > r: sys.exit(f"São {estado.tantos(n, 'bloco')}, e {so}: {_falta(n - r)}. Com `blocos={r}` trabalha-se o que resta. Nada mudou.")
    if (s.get('veio') or {}).get('k') != k: s = _fecha_veio(E, s)
    velho = s.get('veio') or {}; mesmo = velho.get('k') == k; antes = velho.get('antes') if mesmo else {x: s.get(x) for x in ('quer', 'alvo', 'veio')}
    if not mesmo or antes: v.update(ate=r - n, antes=antes)      # sem `antes`, a saída já era deste veio: segue até os blocos dela acabarem, como o `segue`
    if curto and (not mesmo or antes): L_.append(curto + '. O que se cavar fica cavado até a volta.')
    caca._marca(E, pid, dict(s, quer='coleta', alvo=bem(k), veio=v, parou=None), f"{p['nome']} começa a tirar {nm} {estado.em(E, lid)}", tipo='coletar')
    return caca._anda(E, pid, L_)


def como_era(s):
    """(caca.volta) a saída sem o veio em que se trabalhou no meio dela: caça volta a ser caça"""
    a = ((s or {}).get('veio') or {}).get('antes'); return {x: y for x, y in dict(s, **a).items() if x != 'veio' or y} if a else s


def _marca_antes(E, pid): import caca; s = _fecha_veio(E, caca.saida(E['gente'][pid])); caca._marca(E, pid, s, f"o trabalho {estado.em(E, s['ermo'])} acaba", tipo='coletar')


def _torna(E, pid, L_, pq):
    """o trabalho no veio acabou no meio de uma saída que era outra coisa: ela já voltou a ser o que era, e para, para ele decidir"""
    import caca
    s = caca.saida(E['gente'][pid]); return caca._pausa(E, pid, pq, L_) if s['restam'] > 0 else caca.volta(E, pid, L_)


def _tira_aqui(E, pid, k, lid, n, v):
    """na sala da descida e no povoado: só os blocos dali (no ermo, quem anda é a saída: `_na_saida`)"""
    import masmorra, ato
    p = E['gente'][pid]; L_ = []; sala = E['lugares'][lid].get('tipo') == 'sala'; com = []
    if sala:
        if not masmorra.descida(p): sys.exit('Numa sala, tira-se durante a descida. Nada mudou.')
        if masmorra.ocupada(E, lid): sys.exit(f"há quem more {estado.em(E, lid)}: primeiro a sala, depois a picareta. Nada mudou.")
        com = [c for c in masmorra._grupo(E, pid, masmorra.descida(p)) if c != pid]
    elif estado.fora(E, pid): estado.presente(E, pid, 'tirar o que há aqui')      # na estrada, na cela: a frase de sempre
    for _ in range(n):
        if sala:
            if (r := masmorra._bloco(E, pid, L_)): L_.append('O trabalho fica pela metade.'); break
        else:
            _, pq = ato.passa(E, pid, 1, 'coletar', esforco='pesado', texto=f"{p['nome']} trabalha {estado.em(E, lid)}", com=com, uso='coleta')
            if pq: L_.append(f'PAROU: {pq}.')
        if E['gente'][pid]['estado'] != 'vivo': break
        fim = _passo(E, pid, com, lid, v, L_)
        if fim: break
    meio = dict(lid=lid, k=k, **{x: v[x] for x in ('feito', 'feito_esc') if v[x]}) if (v['feito'] or v['feito_esc']) and veios_de(E, lid).get(k, 0) > 0 else None; c = f'cavado/{pid}'
    if _r(E, c) != meio: estado.aplica(E, 'coletar', [_poe(c, meio)], onde=lid, quem=[pid], texto='(segredo do Mestre) o que ficou em meio no trabalho dali')
    return L_


def _cavados(E):
    """quem saiu do lugar perde o que deixou em meio ali"""
    ef = [_poe(c, None) for c, r in _todos(E, 'cavado/') if (E['gente'].get(c[7:]) or {}).get('estado') != 'vivo' or estado.onde(E, c[7:]) != r['lid']]
    if ef: estado.aplica(E, 'variedade', ef, texto='(segredo do Mestre) o que se deixou em meio, e o tempo tapou')


def _cru_ef(E, pid, k, n):
    """o dia em que a unidade foi tirada: o que apodrece, cresce ou tem prazo se conta daqui"""
    d = {x: [list(y) for y in L_] for x, L_ in (_r(E, f'cru/{pid}') or {}).items()}; d.setdefault(k, []).append([_dia(E), n]); return [_poe(f'cru/{pid}', d)]


def _perigo(E, pid, com, q, lid, k, L_):
    """o que acontece a quem falha feio numa planta (ou num bicho vivo). Devolve os efeitos"""
    x = W.PERIGO.get(k); c = colhe(E, pid); pede = _pede(E, pid)
    if x is None or c.get('silêncio') == 3 or pede.get('e') == 'silêncio' or (c.get('água') == 2 and E['lugares'][lid].get('habitat') == 'brejo') or (c.get('veneno') == 1 and _m(k)['base'] in ('erva', 'peçonha')): return []
    p = E['gente'][q]; ef = []; L_.append(f"  O PERIGO: {(_m(k)['tira'] or {}).get('perigo') or 'a coisa se defende'}.")
    if x.get('pv'): ef.append(['pessoa', q, 'pv', 'soma', -max(0, min(p['pv'] - 1, int(estado.pv_max(p) * x['pv'])))])
    if x.get('ferida'): ef.append(['ferida', q, 'abre', x['ferida'], False])
    if x.get('cansaco'): ef.append(['pessoa', q, 'cansaco', 'soma', x['cansaco']])
    if x.get('mana') and estado.mana(p): ef += [['pessoa', q, 'mana', 'soma', -estado.mana(p)]]
    if x.get('noticia'): ef += noticias.nova(E, lid, f"mexeram no que não se mexe {estado.em(E, lid)}, e gente e bicho ouviram", 2, ('materia',))
    if x.get('alarme') and (mid := E['lugares'][lid].get('masmorra')): ef.append(['lugar', mid, 'alarme', 'poe', (E['lugares'][mid].get('alarme') or 0) + x['alarme']])
    return [e for e in ef if not (e[0] == 'pessoa' and e[3] == 'soma' and e[4] == 0)]


def _anda_noticia(E, pid, lid, k, n, dobra=1, certa=False):
    """a unidade Épica (ou acima) que sai do chão pode correr: a notícia, a cobiça e a disputa do que ficou"""
    if _m(k)['cat'] < 3 and not certa: return []
    if _fala(E, pid, 'sombra', 3): return []
    rs = estado.sorte(E, f'materiais|{lid}|{k}|corre')
    if not certa and not any(rs.random() < W.NOTICIA * dobra for _ in range(n)): return []
    ef = noticias.nova(E, lid, f"saiu {_m(k)['visto']} {estado.de(E, lid)}: {_sinal(k)}", 2, ('materia',)) + cobica_ef(E, pid, k)
    if veios_de(E, lid).get(k, 0) - n > 0 and _r(E, f'disputa/{lid}@{k}') is None: ef.append(_poe(f'disputa/{lid}@{k}', _dia(E)))
    return ef


def _parte_do_dono(E, pid, lid, k, n):
    """a `passagem` jurada numa troca: metade do que ele tira do chão (dessa matéria onde for; de qualquer outra, à porta de quem a deu) vai para o dono, por um ano. (quanto vai, os efeitos, a frase)"""
    r = _r(E, f'passagem/{pid}'); q = E['gente'].get((r or {}).get('de')) or {}
    if not r or _dia(E) > r['ate'] or q.get('estado') != 'vivo' or not (k == r['k'] or lid in ((E['lugares'].get(r.get('lid')) or {}).get('vizinhos') or [])): return 0, [], ''
    t = r.get('tirou', 0); parte = (t + n) // 2 - t // 2; ef = [_poe(f'passagem/{pid}', dict(r, tirou=t + n))] + ([['pessoa', r['de'], 'carga.' + bem(k), 'soma', parte]] if parte else [])
    return parte, ef, f" {parte} {'é' if parte == 1 else 'são'} de {q['nome']}: a passagem se paga em metades, até o Dia {r['ate']}." if parte else ''


def _feitos(n): return '1 bloco feito' if n == 1 else f'{n} blocos feitos'


def _passo(E, pid, com, lid, v, L_):
    """um bloco de trabalho já passou: a escora, o avanço, ou o teste. True quando o que se veio fazer acabou"""
    k = v['k']; m = _m(k); p = E['gente'][pid]
    if v['feito_esc'] < v['esc'] and _carga(p, 'madeira:0') > 0:
        v['feito_esc'] += 1; estado.aplica(E, 'coletar', [['pessoa', pid, 'carga.madeira:0', 'soma', -1]], onde=lid, quem=[pid], texto=f"{p['nome']} escora o buraco {estado.em(E, lid)}")
        L_.append(f"  Escora {v['feito_esc']} de {v['esc']}: o número cai {W.PREPARO}."); return False
    if nao := pode_tirar(E, pid, lid, k): L_.append(f'  {nao}.'); return True
    c = numero(E, pid, com, lid, k, v['feito_esc']); q = c['quem']; t = E['gente'][q]; v['feito'] += 1
    pede = _pede(E, pid); pede = {} if pede.get('esp') else pede      # o bicho que o som chamou é da caçada, não do veio
    if v['feito'] < blocos_de(E, q, k) and pede.get('e') != 'som': L_.append(f"  O trabalho anda ({v['feito']} de {estado.tantos(blocos_de(E, q, k), 'bloco')})." if _sabe_cat(E, pid, k) else f"  O trabalho anda ({_feitos(v['feito'])}), e ainda não sai: quanto falta, ele não sabe."); return False
    v['feito'] = 0; ha = veios_de(E, lid)[k]; cat = m['cat']; nm = _tela(E, k, p); fl = colhe(E, pid)
    r = teste.rola(E, f"tirar {nm} {estado.em(E, lid)}", c['atributo'], c['contra'], mais=c['mais'], quem=q, oculto=not _sabe_cat(E, pid, k), **talento.kw(t, 'coleta')); L_.append(teste.diz(E, r)); margem = r['total'] - r['contra']
    ef = [['pessoa', pid, 'carga.' + b, 'soma', -n] for b, n in c['gasta'].items()] + ([['pessoa', pid, 'marca.colhe_pede', 'poe', None]] if pede else []); ef += [['pessoa', q, 'treino.coleta', 'soma', 1]]; quem = list(dict.fromkeys([pid, q])); teto = teto_de(E, lid).get(k, 0)
    if margem >= 0:
        n = 1
        if v['arranca']: n = ha + (1 if cat < 4 and _e_planta(k) else 0) if k != 'pele-da-corça-branca' else W.BICHO[k]['n']
        elif pede.get('e') == 'peso': n = min(2, ha); v['chama'] = True
        elif pede.get('e') == 'som' and m['base'] == 'metal': n = min(3, ha)
        elif pede.get('e') == 'vida' and _e_planta(k): n = ha
        sai = min(n, ha); parte, ef_p, diz_p = _parte_do_dono(E, pid, lid, k, n); ef += [['lugar', lid, 'veios.' + k, 'soma', -sai]] + ([['pessoa', pid, 'carga.' + bem(k), 'soma', n - parte]] + _cru_ef(E, pid, k, n - parte) if n > parte else []) + ef_p + __import__('terras').tirou_ef(E, k)
        if v['arranca']: ef += [['lugar', lid, 'veios_teto.' + k, 'poe', 0], ['pessoa', q, 'marca.arrancou', 'poe', ((t.get('marca') or {}).get('arrancou') or 0) + 1]]
        if v['arranca'] and k == 'pele-da-corça-branca': ef += [['pessoa', pid, 'marca.mat.sem_sinal', 'poe', _dia(E) + 91]]
        elif pede.get('e') == 'vida' and _e_planta(k): ef.append(['lugar', lid, 'veios_teto.' + k, 'poe', 1])
        if (t.get('marca') or {}).get('feito_coleta', -1) < cat: ef.append(['pessoa', q, 'marca.feito_coleta', 'poe', cat])
        ef += _anda_noticia(E, pid, lid, k, n, 1 if q == pid else 2, certa=pede.get('e') == 'som')
        if (f_ := getattr(estado.da_etapa('passivas'), 'veio_tirado', None)): ef += f_(E, q, lid, k, sai, v['arranca'])      # (variedade) área 9: o Deixa Um
        estado.aplica(E, 'coletar', ef, onde=lid, quem=quem, texto=f"{t['nome']} tira {n} de {nm} {estado.em(E, lid)}" + (', e não deixa nada' if v['arranca'] else '')); v['tirou'] += n
        L_.append(f"  {t['nome']} tirou {n} de {nm}" + ('. Ali não nasce mais.' if v['arranca'] else ', podada: volta.' if _e_planta(k) and teto and (m['tira'] or {}).get('volta') else '.') + diz_p)
        return _e_planta(k) or _eh_bicho(k) or ha - sai <= 0
    L_.append('  Não saiu nada.')
    if c['falta'] and fl.get('terra') != 2: ef.append(['lugar', lid, 'veios.' + k, 'soma', -1]); L_.append('  A mão era curta para isto: 1 se perdeu na pedra.' if m['base'] == 'metal' else '  A mão era curta para isto: 1 se estragou.')
    if (_e_planta(k) or _eh_bicho(k)) and margem <= -(W.FUNDO if _e_planta(k) else 5): ef += _perigo(E, pid, com, q, lid, k, L_)
    if m['base'] == 'metal':
        sobra = int(((E['lugares'][lid].get('coleta') or {}).get('metal:0')) or 0)
        if sobra >= 1 and (fl.get('peso') == 1 or fl.get('sorte') == 1 and estado.sorte(E, f'materiais|{lid}|{k}|sobra').random() < .25): ef += [['lugar', lid, 'coleta.metal:0', 'soma', -1], ['pessoa', pid, 'carga.metal:0', 'soma', 1]]; L_.append('  Da pedra solta saiu 1 de metal Comum.')
    estado.aplica(E, 'coletar', ef, onde=lid, quem=quem, texto=f"{t['nome']} trabalha {estado.em(E, lid)}, e não tira nada")
    return veios_de(E, lid).get(k, 0) <= 0


def bloco_veio(E, pid, L_):
    """(o caca._anda) um bloco da saída de coleta de uma matéria de nome. Como os blocos do caca: devolve o que parou a saída, ou None"""
    import caca, ato, unica_gente, unica_oficio
    p = E['gente'][pid]; s = dict(caca.saida(p)); v = dict(s['veio']); lid = s['ermo']; s.update(restam=s['restam'] - 1, parou=None, sangue=None)
    _, pq = ato.passa(E, pid, 1, 'coletar', esforco='pesado', texto=f"{p['nome']} trabalha {estado.em(E, lid)}", com=s['com'], uso='coleta', mais=lambda i: [['pessoa', pid, 'marca.caca', 'poe', s]]); p = E['gente'][pid]
    if p['estado'] != 'vivo': return None
    caca.merenda(E, s['com'], L_); p = E['gente'][pid]
    if pq and caca.ato_caiu(pq, p):
        if v.get('antes') and s['restam'] <= v['ate']: _marca_antes(E, pid)
        return caca._pausa(E, pid, pq, L_) if s['restam'] > 0 else L_.append(f'PAROU: {pq}.')
    fim = _passo(E, pid, [c for c in s['com'] if E['gente'].get(c, {}).get('estado') == 'vivo'], lid, v, L_); p = E['gente'][pid]
    if p['estado'] != 'vivo': return None
    chama = v.pop('chama', False); caca._marca(E, pid, dict(caca.saida(p), veio=v), f"o trabalho de {p['nome']} {estado.em(E, lid)}")
    if not caca._depois_do_bloco(E, pid, lid, L_): return None
    acabou = v.get('antes') and (fim or s['restam'] <= v['ate'])
    if acabou: _marca_antes(E, pid)      # antes do acaso: se vem bicho agora, depois dele a saída segue como era, sem mais um bloco no veio
    if unica_oficio.depois_do_bloco(E, pid, L_): return dict(fase='encontro', encontro=dict(caca.saida(E['gente'][pid])['encontro']), texto='\n'.join(L_))
    rs = estado.sorte(E, f'caca|{pid}|acaso'); B = caca.bichos_de(E, lid)
    if rs.random() < unica_gente.acaso(E, pid, unica_oficio.acaso(E, pid, caca.acaso(E, lid, pid), lid)) or chama and B:      # o mesmo acaso da coleta comum
        esp = caca._sorteia(unica_oficio.quem_vem(E, pid, {e: n * caca.K.indole(e)[0] for e, n in B.items()}), rs)
        if esp: return caca._encontro(E, pid, dict(especie=esp, n=caca._quantos(E, lid, esp, f'caca|{pid}|bando'), viu='bicho', margem=0, escuro=E['relogio']['bloco'] in M.ESCUROS), L_)
    if acabou: return _torna(E, pid, L_, (f'{pq}; ' if pq else '') + (f"não há mais o que fazer {'nesta planta' if _e_planta(v['k']) else 'neste veio'} por agora" if fim else 'os blocos deste trabalho acabaram'))
    if fim: return caca.volta(E, pid, L_)
    if pq and s['restam'] > 0: return caca._pausa(E, pid, pq, L_)
    return None


# ---------- o que volta, o que o céu põe, o que apodrece ----------
def _prazo(k):
    """de quantos em quantos dias volta 1, em média (None: não volta)"""
    m = _m(k)
    if k in W.VOLTA_SEMPRE: return W.VOLTA_SEMPRE[k]
    if k in W.VIVOS_DO_BICHO: return W.VIVOS_DO_BICHO[k][1]
    if m['base'] == 'metal': return W.METAL_VOLTA.get(m['cat'])
    v = (m['tira'] or {}).get('volta'); return v if isinstance(v, int) and v > 0 else None


def _volta_em(E, lid, k):
    d = _prazo(k); u = _r(E, f'volta/{lid}@{k}'); return max(1, (u or _dia(E)) + d - _dia(E)) if d and veios_de(E, lid).get(k, 0) < teto_de(E, lid).get(k, 0) else None


def _voltas(E):
    """o dia da terra: cada veio abaixo do teto conta o prazo dele (a planta, dias certos; o metal, a sorte), e o céu põe o que é do céu"""
    import ceu
    d = _dia(E); eu = estado.eu(E); fala = colhe(E, eu) if eu else {}; mais = 2 if fala.get('vida') == 1 else 3 if fala.get('podridão') == 2 else 1      # a ferramenta dele é uma só: lê-se uma vez
    for lid, l in E['lugares'].items():
        t = l.get('veios_teto')
        if not t: continue
        ef = []
        for k, tt in t.items():
            m = _m(k); n = int((l.get('veios') or {}).get(k, 0))
            if not m or n >= tt: continue
            if k in W.NASCE_NO_CEU or k in W.NASCE_NA_PLANTA:
                q, um = (W.NASCE_NO_CEU[k][0], W.NASCE_NO_CEU[k][2]) if k in W.NASCE_NO_CEU else W.NASCE_NA_PLANTA[k]
                if _ceu_ha(E, lid, q, 1) and estado.sorte(E, f'materiais|{lid}|{k}|volta').random() < 1 / um: ef.append(['lugar', lid, 'veios.' + k, 'soma', 1])
                continue
            pz = _prazo(k)
            if not pz or (k in W.VIVOS_DO_BICHO and not _vive_ali(E, lid, k)): continue
            if m['base'] == 'metal':
                if estado.sorte(E, f'materiais|{lid}|{k}|volta').random() < 1 / pz: ef.append(['lugar', lid, 'veios.' + k, 'soma', 1])
                continue
            c = f'volta/{lid}@{k}'; u = _r(E, c); pz = max(1, pz // mais) if eu and _e_planta(k) and caderno.sabe(E['gente'][eu], f'lugar/{lid}@{k}') else pz
            if u is None: ef.append(_poe(c, d))
            elif d - u >= pz: ef += [['lugar', lid, 'veios.' + k, 'soma', 1], _poe(c, None if n + 1 >= tt else d)]
        if ef: estado.aplica(E, 'variedade', ef, onde=lid, texto=f"(segredo do Mestre) a terra trabalha {estado.em(E, lid)}")


def _vive_ali(E, lid, k):
    import caca
    esp, _, minimo = W.VIVOS_DO_BICHO[k]; return caca.bichos_de(E, lid).get(esp, 0) >= minimo


def _apodrece(E):
    for c, d in _todos(E, 'cru/'):
        pid = c[4:]; p = E['gente'].get(pid)
        if not p: continue
        ef = []; novo = {}; dobra = 2 if _fala(E, pid, 'gelo', 1) else 10 ** 6 if _fala(E, pid, 'sal', 1) else 1; diz = []
        for k, L_ in d.items():
            m = _m(k); tem = _carga(p, bem(k)) if m else 0; L_ = [list(x) for x in L_]
            while sum(x[1] for x in L_) > tem:      # o que já se gastou, gastou-se do mais velho
                f = min(L_[0][1], sum(x[1] for x in L_) - tem); L_[0][1] -= f
                if L_[0][1] <= 0: L_.pop(0)
            pz = W.CRU_PERDE.get(m['base']) if m else None; vai = sum(x[1] for x in L_ if pz and _dia(E) - x[0] > pz * dobra)
            if vai: ef.append(['pessoa', pid, 'carga.' + bem(k), 'soma', -vai]); L_ = [x for x in L_ if _dia(E) - x[0] <= pz * dobra]; diz.append(f"{vai} de {_tela(E, k, p)}")
            if L_: novo[k] = L_
        if novo != d: estado.aplica(E, 'variedade', ef + [_poe(c, novo or None)] + (_novidade(E, f"Apodreceu na carga: {', '.join(diz)}.", pid) if diz else []), onde=p['lugar'], quem=[pid], texto=f"apodreceu na carga de {p['nome']}: {', '.join(diz)}" if diz else '(segredo do Mestre) a conta da matéria crua')


def _disputas(E):
    f = getattr(estado.da_etapa('terras'), 'disputa', None)
    for c, d in _todos(E, 'disputa/'):
        lid, _, k = c[8:].partition('@')
        if lid not in E['lugares'] or veios_de(E, lid).get(k, 0) <= 0: estado.aplica(E, 'variedade', [_poe(c, None)], texto='(segredo do Mestre) acabou o que se disputava'); continue
        if f: estado.aplica(E, 'variedade', [_poe(c, None)], onde=lid, texto='(segredo do Mestre) a disputa abre'); f(E, lid, k); continue
        if (_dia(E) - d) % W.DISPUTA_DIAS or _dia(E) == d or G.primeiro('coleta.recusa', E, None, lid, k): continue      # (variedade) a boca tapada some da escolha dos outros
        v = _povoados(E); perto = sorted(v, key=lambda x: (0 if x in (E['lugares'][lid].get('vizinhos') or []) else 1, x))[0]
        ef = [['lugar', lid, 'veios.' + k, 'soma', -1], ['estoque', perto, bem(k), 'soma', 1]]
        estado.aplica(E, 'variedade', ef + noticias.nova(E, lid, f"mais gente foi buscar {_m(k)['visto']} {estado.em(E, lid)}, e um voltou com a mula carregada", 1, ('materia',), ja=ef), onde=lid, texto=f"alguém tira {_m(k)['visto']} {estado.em(E, lid)}")


# ---------- a matéria do bicho (o ponto despojo) ----------
@G.em('despojo')
def _do_corpo(E, corpos, quem, lid, como):
    quem = [q for q in quem if q in E['gente']]
    if not quem: return []
    ef = []; caiu = {}; inteira = None      # inteira: o gelo da ferramenta já segurou uma parte (uma por saída)
    for c in corpos:
        if not c.get('chefe'): caiu.setdefault((c['especie'], c['cat']), []).append(c)
    for (esp, cat), cs in sorted(caiu.items()):
        for k, x in W.BICHO.items():
            m = _m(k)
            if (m['tira'] or {}).get('de') != esp or m['cat'] != cat + (0 if k not in W.CAT_DO_CORPO else W.CAT_DO_CORPO[k]) or x.get('vivo'): continue
            est = estado.estacao(E); tarde = ((_dia(E) - 1) % M.ESTACAO) >= M.ESTACAO // 2
            if x.get('bando') and len(cs) < x['bando'] or x.get('escuro') and E['relogio']['bloco'] not in M.ESCUROS: continue
            if x.get('estacao') and est not in x['estacao'] and not (x.get('outono_tarde') and est == 'outono' and tarde): continue
            if x.get('sem_fogo') and any(y.get('ardeu') for y in cs): continue
            mao = max(_mao(E['gente'][q], 'caça') for q in quem); eu = quem[0]
            inteira = _age_so(E, eu, 'gelo', 2) if mao < W.MAO_DO_BICHO[m['cat']] and inteira is None else None
            if inteira: ef.append(inteira)
            elif mao < W.MAO_DO_BICHO[m['cat']]:
                if E['gente'][eu].get('jogador'): ef += caderno.aprende(E, eu, f'esp/{esp}@faca', 'Havia ali um pedaço diferente, e a faca o rasgou.')
                continue
            n = x['n'] * (1 if x.get('bando') or x['n'] > 1 else 1); ef += [['pessoa', eu, 'carga.' + bem(k), 'soma', n]] + _cru_ef(E, eu, k, n) + cobica_ef(E, eu, k)
    return ef


@G.em('fala.conta')
def _na_fala(E, pid, ouvinte, degrau, jeito):
    if not ouvinte: return []
    p = E['gente'][pid]; o = E['gente'][ouvinte]; out = []; n = (p.get('marca') or {}).get('arrancou') or 0
    if n and o.get('papel') in ('druida', 'benzedeira'): out.append((max(W.ARRANCOU_FALA[1], W.ARRANCOU_FALA[0] * n), 'você arranca o que devia podar, e isso se sabe'))
    if any(it.get('dono') == pid and it.get('uso') and it.get('liga') == 'couro-de-defunto' for it in E['itens']['itens'].values()): out.append((W.DEFUNTO_FALA, 'alguma coisa em você é fria'))
    return out


# ---------- o casamento (§6.1): duas matérias numa peça só ----------
def relacao(a, b):
    """a relação de duas essências: igual, oposta, vizinha (da mesma família) ou distante"""
    return 'igual' if a == b else 'oposta' if TE.OPOSTA[a] == b else 'vizinha' if TE.DA_FAMILIA[a] == TE.DA_FAMILIA[b] else 'distante'


def casa_recusa(E, pid, peca, nucleo=None, of='forja', previa=False):
    """o porquê de o casamento dito em peca['alma'] não pegar, ou None. `previa`: quem só pergunta não fica sabendo a categoria nem a relação do que não conhece"""
    corpo = _m(peca.get('materia_de')); a = _nome_de(peca['alma']); alma = _m(a); p = E['gente'][pid]
    if not alma: return 'a alma do casamento é uma matéria de nome (`liga=NOME`)'
    if not corpo: return 'casa-se matéria de nome com matéria de nome: diga o corpo (`materia=NOME`)'
    if corpo['de'] == 'liga' or alma['de'] == 'liga': return 'liga não se casa de novo: o que já é dois não vira três'
    if corpo['vivo'] and alma['vivo']: return 'vivo com vivo, nunca: um come o outro'
    if a in TM.SO_SAGA: return 'ninguém vivo sabe por onde se começa a trabalhar isto'
    if a == 'cobre-irmão': return 'esta só vive em par com a outra metade: numa peça já casada, fica muda'
    import materiais
    sei = materiais.cat_sabida(E, pid, a) if previa else alma['cat']
    if sei is not None and sei < corpo['cat'] - 1: return f"a alma tem de ser no máximo uma categoria abaixo do corpo ({_tela(E, peca['materia_de'], p)})"
    if previa and not all(caderno.sabe(p, 'mat/' + x) for x in (a, _nome_de(peca['materia_de']))): return None
    r = relacao(corpo['essencia'], alma['essencia']); c = W.CASAMENTO[r]
    if r != 'igual' and (peca.get('cat') or 0) >= 3 and nucleo: return 'da Épica para cima a obra pede núcleo, e com núcleo dentro a alma não cabe: casa-se até a Rara (duas iguais, em qualquer uma)'
    if nucleo and r != 'igual': return 'duas vozes e um bicho não cabem num ferro só: ou o núcleo, ou a alma'
    if _mao(p, of) < c['mao']: return f"juntar estas duas pede mão de {T.MAESTRIAS[c['mao']]} em {of}"
    return None


def alma_quanto(peca, mat):
    """(quanto entra da alma, quanto sai do corpo): da mesma base, um terço do corpo (metade, na igual); de outra, a parte dela"""
    a = _nome_de(peca['alma']); alma, corpo = _m(a), _m(peca['materia_de']); n = mat.get(bem(peca['materia_de']), 0)
    if alma['base'] == corpo['base']: q = max(1, (n // 2 if relacao(alma['essencia'], corpo['essencia']) == 'igual' else n // 3)); q = min(q, max(0, n - 1)) or 1; return q, (q if n > 1 else 0)
    fam = peca.get('familia') or peca.get('forma') or peca['tipo']; return next((q for q, fs in TM.QUANTO.items() if fam in fs or peca['tipo'] in fs), 2), 0


@G.em('obra.materia', ordem=60)
def _alma_entra(mat, E, pid, peca):
    if peca.get('alma') and _m(_nome_de(peca['alma'])) and _m(peca.get('materia_de')):
        q, tira = alma_quanto(peca, mat); mat = dict(mat); c = bem(peca['materia_de']); mat[c] = mat.get(c, 0) - tira; b = bem(_nome_de(peca['alma'])); mat[b] = mat.get(b, 0) + q; mat = {k: n for k, n in mat.items() if n > 0}
    f = fiado(E, pid)
    if f and f.get('abre') and not peca.get('sem_fiar'): mat = _fia(E, pid, peca, mat)[0]
    return mat


def obra_recusa(E, pid, o):
    """(materiais._recusa pergunta) o casamento que não pega, ou None"""
    peca = o.get('peca') or {}
    if o.get('tipo') == 'forjar' and peca.get('alma'):
        import materiais
        if not o.get('previa') and E['gente'][pid].get('jogador') and _m(_nome_de(peca['alma'])) and materiais.cat_sabida(E, pid, _nome_de(peca['alma'])) is None: return 'ele não sabe de que categoria é a segunda matéria: risque antes (`materiais.py risca`, 1 bloco leve)'
        return casa_recusa(E, pid, peca, o.get('nucleo'), o.get('oficio') or 'forja', previa=bool(o.get('previa')))
    return None


@G.em('obra.nasce', ordem=60)
def _casa_nasce(E, pid, o, it):
    peca = o.get('peca') or {}; k = it.get('materia_de')      # quem trabalha às cegas tira peça muda (materiais._nasce): sem corpo que fale, a alma também não entra
    if not _m(k) or it.get('cat', 0) < 1: return
    if _m(k)['de'] == 'liga': it.update(materia_de=k, liga=k); return
    a = _nome_de(peca.get('alma') or '')
    if not _m(a): return
    corpo, alma = _m(k), _m(a); r = relacao(corpo['essencia'], alma['essencia'])
    if r == 'vizinha':
        if not it.get('efeitos_livres'): it['historia'].append(f"Dia {_dia(E)}: a alma não coube: a peça nasceu sem lugar para ela, e fala só o corpo"); return
        it['efeitos_livres'] -= 1
        if it.get('cheios_livres', 0) > it['efeitos_livres']: it['cheios_livres'] = it['efeitos_livres']
        for x in ('efeitos_livres', 'cheios_livres'):
            if not it.get(x): it.pop(x, None)      # um efeito sorteado a menos; quantos a peça ainda aceita (teto_efeitos) é da categoria, e não muda: abaixo do que ela aceita o estado recusa a peça
    it.update(liga='casa-' + r, liga_de=[corpo['essencia'], alma['essencia']], defeito_de=k if r == 'igual' else a)
    it['historia'].append(f"Dia {_dia(E)}: duas matérias numa peça só")


def vozes(it):
    """as essências que um casamento põe na boca da peça: [(essência, nível)]; None no que não é casamento"""
    x = str((it or {}).get('liga') or '')
    if not x.startswith('casa-') or len(it.get('liga_de') or []) != 2: return None
    import essencias
    n = essencias.nivel(it.get('cat')); a, b = it['liga_de']
    return {'casa-igual': [(a, n)], 'casa-vizinha': [(a, n), (b, max(1, n - 1))], 'casa-distante': [(a, n)], 'casa-oposta': [(a, n), (b, n)]}.get(x)


def peso_da_voz(it, e, r):
    """quanto vale, na rodada `r` da luta, a voz `e` desta peça: 1, metade, ou 0. As áreas 5 e 6 multiplicam por isto a força dela. Da oposta fala uma por vez (o corpo na ímpar, a alma na par). Da vizinha até a Rara, a alma
    não tem nível abaixo do corpo para descer (as duas são sussurro): fala só na rodada par, e vale metade. Sem isto, a peça casada que perde o efeito menos útil passa do teto da categoria (medido)"""
    x = (it or {}).get('liga'); L_ = it.get('liga_de') or [] if x in ('casa-vizinha', 'casa-oposta') else []
    if len(L_) != 2 or e not in L_: return 1
    alma = e == L_[1]
    if x == 'casa-oposta': return int(alma == (r % 2 == 0))
    import essencias
    return 1 if not alma or essencias.nivel(it.get('cat')) > 1 else 0 if r % 2 else .5


def defeitos(it):
    """de quem são os defeitos que esta peça cobra: [chave]. Do casamento: igual, o do corpo; vizinha, os dois; distante, só o da alma; oposta, os dois (o de quem fala)"""
    k = (it or {}).get('materia_de'); x = it.get('liga'); a = it.get('defeito_de')
    return [k] if x in (None, 'casa-igual') or not str(x).startswith('casa-') else [k, a] if x in ('casa-vizinha', 'casa-oposta') else [a]


def na_peca(E, pid, peca, op):
    """(o forjar) `liga=NOME`: a alma do casamento, dita ao abrir"""
    if not op.get('liga') or not G.vale(E): return peca
    p = E['gente'][pid]; k = _acha_nome(E, p, op['liga'], sorted({_nome_de(b) for b, q in (p.get('carga') or {}).items() if q > 0 and _m(_nome_de(b))})) or sys.exit(f"{p['nome']} não leva \"{__import__('materiais').como_disse(op['liga'])}\". {_leva(E, pid)} Nada mudou.")
    return dict(peca, alma=bem(k))


# ---------- o cadinho (§6.2) ----------
def _of_base(b): return 'couro' if b == 'couro' else 'forja'
def _par(a, b): return '+'.join(sorted((a, b)))


def receita_de(a, b):
    """a liga que este par de essências dá, ou None (é segredo: nunca vai à tela)"""
    return next((k for k, (par, _) in (SEG.get('RECEITA') or {}).items() if set(par) == {a, b}), None)


def _gesto(E, pid, g, pares, com):
    """(os efeitos que o gesto gasta, a frase da recusa)"""
    import ceu
    p = E['gente'][pid]; lid = p['lugar']; tira = lambda b, n: ([['pessoa', pid, 'carga.' + b, 'soma', -n]], None) if _carga(p, b) >= n else ([], f"o gesto pede {n} de {b}, e {p['nome']} leva {_carga(p, b)}")
    if g in ('carvão', 'sal'): return tira(g, 2 * pares)
    if g == 'benta': return tira('água benta', pares)
    if g == 'sangue': return [['pessoa', pid, 'pv', 'soma', -max(1, min(p['pv'] - 1, int(estado.pv_max(p) * .10)))]], None if p['pv'] > 1 else 'não há sangue para isto'
    if g == 'noite': return [], None if E['relogio']['bloco'] in M.ESCUROS else 'o gesto pede a noite, e há sol'
    if g == 'céu': return [], None if ceu.nome(E, lid) in ('chuva', 'vento', 'neblina') else 'o gesto pede chuva, vento ou neblina, e o céu está quieto'
    if g == 'sozinho': return [], None if not com else 'o gesto pede ninguém junto'
    if not com: return [], 'o gesto pede duas pessoas: `com=PID`'
    q = E['gente'].get(com) or {}
    return [], None if q.get('estado') == 'vivo' and q.get('lugar') == lid and com != pid else f"{q.get('nome', com)} não está aqui"


def _pessoa(E, pid, txt):
    """a pessoa dita pelo id ou pelo nome: só a que vive, está onde ele está agora, e não é ele. Sem ela, a recusa, com nada gasto: é a única porta dos verbos que levam alguém"""
    import porta, materiais
    q = porta._raso(txt or ''); k = txt if txt in E['gente'] else next((k for k in materiais.gente_perto(E, pid) if q and q in (porta._raso(E['gente'][k]['nome']), porta._raso(E['gente'][k]['nome'].split(' ')[0]))), None)
    if k == pid: sys.exit('Consigo mesmo, não. Nada mudou.')
    if k and materiais._presente(E, pid, k): return k
    sys.exit(f"{E['gente'][k]['nome'] if k else chr(34) + str(txt) + chr(34)} não está aqui. Nada mudou.")


def _leva(E, pid): import materiais; return materiais.leva_diz(E, pid)


def _da_carga(E, pid, txt):
    p = E['gente'][pid]; return _acha_nome(E, p, txt, sorted({_nome_de(b) for b, q in (p.get('carga') or {}).items() if q > 0 and _m(_nome_de(b))})) or sys.exit(f"{p['nome']} não leva \"{__import__('materiais').como_disse(txt)}\". {_leva(E, pid)} Nada mudou.")


def cadinho(E, pid, corpo, alma, gesto, pares=1, com=None):
    """funde duas matérias de nome. Responde sempre: ou a liga, ou o que a escória diz"""
    import oficio, ato
    p = E['gente'][pid]; lid = p['lugar']; g = next((x for x in W.GESTOS if x == gesto), None) or sys.exit(f'não há o gesto "{gesto}" (os que há: {", ".join(W.GESTOS)}). Nada mudou.')
    if not 1 <= pares <= W.CADINHO['pares']: sys.exit(f"pares= vai de 1 a {W.CADINHO['pares']}. Nada mudou.")
    a, b = _m(corpo), _m(alma); of = _of_base(a['base'])
    if estado.fora(E, pid): sys.exit('O cadinho é de oficina. Nada mudou.')
    if oficio.banca_dele(E, pid, lid, of) is None: sys.exit(oficio._sem_banca(E, lid, of) + '. Nada mudou.')
    if corpo == alma: sys.exit('São a mesma matéria: não há o que juntar. Nada mudou.')
    if a['de'] == 'liga' or b['de'] == 'liga': sys.exit('Liga não se funde de novo. Nada mudou.')
    for k in (corpo, alma):
        if _carga(p, bem(k)) < pares: sys.exit(f"{estado.tantos(pares, 'par', 'pares')} pede{'m' if pares > 1 else ''} {pares} de cada, e {p['nome']} leva {_carga(p, bem(k))} de {_tela(E, k, p)}. Nada mudou.")
    import materiais as A
    if x := next((x for k in (corpo, alma) for x in [A.sem_preco(E, pid, bem(k))] if x), None): sys.exit(x + '. Nada mudou.')      # sem o risco, a recusa da mão diria a categoria
    pede = W.CADINHO_MAO[min(5, max(a['cat'], b['cat'], 1))]      # a mão se pede pela matéria mais alta, antes de olhar a receita: a recusa não pode dizer se o par dá liga
    if _mao(p, of) < pede: sys.exit(f"O metal nem amolece direito: matéria desta altura pede mão de {T.MAESTRIAS[pede]} em {of}. Nada mudou.")
    ef_g, nao = _gesto(E, pid, g, pares, com)
    if nao: sys.exit(nao[:1].upper() + nao[1:] + '. Nada mudou.')
    r = relacao(a['essencia'], b['essencia']); K = receita_de(a['essencia'], b['essencia']); lig = _m(K) if K else None; cat = lig['cat'] if lig else max(a['cat'], b['cat']); L_ = []
    if K and g == SEG['RECEITA'][K][1] == 'a-dois' and K in SEG['REGRAS']['liga_nunca']:
        rancor = max(GT.afeto(E, com, pid)[1], GT.afeto(E, pid, com)[1]); op = GT.opiniao(E, com, pid)[0]
        if rancor < SEG['REGRAS']['tregua_rancor'] and op > -4: return _escoria(E, pid, corpo, alma, pares, ef_g, 'faltou a pessoa certa', com, of)
        q = teste.rola(E, f"pedir as mãos de {E['gente'][com]['nome']}", 'Carisma', 30, quem=pid); L_.append(teste.diz(E, q))
        if not q['passou']: L_.append(f"{E['gente'][com]['nome']} ouve, e vai embora. O fogo nem se acendeu."); return '\n'.join(L_)
    ato.passa(E, pid, 1, oficio.evento_de(of), esforco='pesado', texto=f"{p['nome']} funde {estado.em(E, lid)}", para=False, com=[com] if com else [], uso=('bancada', of)); p = E['gente'][pid]
    if p['estado'] != 'vivo': return 'O trabalho parou.'
    if not K: return '\n'.join(L_ + [_escoria(E, pid, corpo, alma, pares, ef_g, None, com, of)])
    if g != SEG['RECEITA'][K][1]: return '\n'.join(L_ + [_escoria(E, pid, corpo, alma, pares, ef_g, f"a escória abriu em flor: há alguma coisa aqui. O que faltou é de {W.GESTOS[SEG['RECEITA'][K][1]]['grupo']}", com, of)])
    if a['base'] != lig['base']: return '\n'.join(L_ + [_escoria(E, pid, corpo, alma, pares, ef_g, 'o avesso pegava: o corpo é que era outro', com, of)])
    if max(a['cat'], b['cat']) < cat or min(a['cat'], b['cat']) < cat - 1: return '\n'.join(L_ + [_escoria(E, pid, corpo, alma, pares, ef_g, 'faltou força: o par é este, e a matéria é pouca para ele', com, of)])
    c = oficio.conta(E, pid, cat, of, lid, contra=W.CADINHO['base'] + W.CADINHO['cat'] * cat)
    q = teste.rola(E, 'o cadinho', 'Afinidade', c['contra'], mais=c['mais'], quem=pid, **oficio._bonus_lei(p, c), **({'dom': c['oculto']} if c['oculto'] else {})); L_.append(teste.diz(E, q)); mg = q['total'] - q['contra']
    bons = pares if mg >= 0 else pares - 1 if mg >= -W.CADINHO['perto'] else 0; sai = 2 * bons - 1 if bons > 0 else 0
    ef = [['pessoa', pid, 'carga.' + bem(k), 'soma', -pares] for k in (corpo, alma)] + ef_g + _aprende_liga(E, pid, K) + ([['pessoa', pid, 'carga.' + bem(K), 'soma', sai]] if sai else [])
    ef2, novo = _descobre(E, pid, K); nm = lig['nome']
    if mg < -W.CADINHO['perto']: e3, t3 = _acidente(E, pid, a['essencia'], corpo, of); ef += e3; L_.append(t3)
    estado.aplica(E, oficio.evento_de(of), ef + ef2, onde=lid, quem=[pid] + ([com] if com else []), texto=f"{p['nome']} funde duas matérias {estado.em(E, lid)}" + (f": saem {sai} de {nm}" if sai else ', e perde o cadinho'))
    L_.append((f"Sa{'em' if sai != 1 else 'i'} {sai} de {nm}: {_sinal(K)}." if sai else 'Do cadinho não saiu nada que preste.') + f" A receita fica no caderno: {nm}." + novo + (f" Mas {espera_diz(K)}." if espera_diz(K) else '')); return '\n'.join(L_)


def espera_diz(k, sempre=False):
    """o que a tela acrescenta à virtude que outra parte do jogo acende (W.ESPERA), enquanto ela não chega; '' se já chegou ou não espera. `sempre`: para o que se escreve no caderno, e fica"""
    x = W.ESPERA.get(k); return x[2] if x and (sempre or not getattr(estado.da_etapa(x[0]), x[1], None)) else ''


def _aprende_liga(E, pid, K):
    m = _m(K); m = dict(m, virtude=m['virtude'] + (f" ({espera_diz(K, True)})" if K in W.ESPERA else '')); return caderno.aprende(E, pid, f'liga/{K}', f"{m['nome']} ({', '.join(SEG['RECEITA'][K][0])}; {W.GESTOS[SEG['RECEITA'][K][1]]['diz']}): {m['virtude']}. O preço: {m['defeito']}." + (f" De {m['por']}." if m['por'] else '')) + caderno.aprende(E, pid, f'mat/{K}', f"{m['nome']}: {m['virtude']}")


def _descobre(E, pid, K):
    """(os efeitos de quem acertou a liga, a frase): sem dono conhecido, a liga é do primeiro do mundo que acertar"""
    p = E['gente'][pid]; r = _r(E, f'liga/{K}'); m = _m(K)
    if r and pid in r.get('sabem', []): return [], ''
    if r: return [_poe(f'liga/{K}', dict(r, sabem=r.get('sabem', []) + [pid]))], f" Achada de novo por {p['nome']}, Dia {_dia(E)}." if r.get('de') != pid else ''
    ef = [_poe(f'liga/{K}', dict(de=m['por'] or pid, dia=_dia(E), sabem=[pid]))]
    if m['por']: return ef, f" Achada de novo por {p['nome']}, Dia {_dia(E)}."
    ef += ([['pessoa', pid, 'fama', 'soma', W.FAMA_LIGA]]) + noticias.nova(E, p['lugar'], f"{p['nome']} acertou uma liga que ninguém conhecia: {m['nome']}", 3, ('obra',), quem=pid, ja=ef); return ef, f" Ninguém a fez antes: é a liga de {p['nome']}."


def _escoria(E, pid, corpo, alma, pares, ef_g, diz, com, of):
    """o par que não deu liga: a relação dos dois vai ao caderno, metade volta (1 par: 1 das duas, a de corpo)"""
    import oficio
    p = E['gente'][pid]; r = relacao(_m(corpo)['essencia'], _m(alma)['essencia']); par = _par(corpo, alma); a, b = (_tela(E, x, p).split(' (')[0] for x in (corpo, alma)); perde = {corpo: pares - (pares + 1) // 2, alma: pares - pares // 2}
    import materiais as A
    ef = [['pessoa', pid, 'carga.' + bem(k), 'soma', -n] for k, n in perde.items() if n] + ef_g + A._reescreve(E, pid, f'comb/{par}', f'{a} e {b}: as essências são {dict(igual="iguais", oposta="opostas", vizinha="vizinhas", distante="distantes")[r]}', r=r)      # r: o que a dedução do caderno lê
    estado.aplica(E, oficio.evento_de(of), ef, onde=p['lugar'], quem=[pid] + ([com] if com else []), texto=f"{p['nome']} funde duas matérias {estado.em(E, p['lugar'])}, e só tira escória")
    fecha = ''.join('\n' + x for n in (corpo, alma) for x in A._fecha_conta(E, pid, n))
    return (f"Escória. {diz[:1].upper() + diz[1:]}." if diz else f"Escória: não dão liga. As essências das duas são {dict(igual='iguais', oposta='opostas', vizinha='vizinhas', distante='distantes')[r]} (está no caderno). Metade volta.") + fecha


PAR = dict(igual='iguais', vizinha='vizinhas', distante='distantes', oposta='opostas')


def casa_diz(E, pid, peca, of):
    """(materiais._obra_mostra) o que se sabe do casamento ANTES da obra: a relação, a regra, o preço e a mão que se pede, a quem conhece as duas ou já fez a contra-prova; a quem não sabe, um "?" no lugar"""
    import materiais as A
    p = E['gente'][pid]; a, b = _nome_de(peca['materia_de']), _nome_de(peca['alma'])
    if not (_m(a) and _m(b)): return []
    pg = A.pagina(p, 'comb/' + '+'.join(sorted((a, b))))
    r = relacao(_m(a)['essencia'], _m(b)['essencia']) if caderno.sabe(p, 'mat/' + a) and caderno.sabe(p, 'mat/' + b) else pg.get('r')
    if not r: return ['O CASAMENTO. O que as duas fazem juntas: ? (diz a contra-prova: `materiais.py confronta`, com 1 de cada, se ele conhece uma delas).']
    x = W.CASAMENTO[r]; return [f"O CASAMENTO: são {PAR[r]}. {x['regra']} O preço: {x['defeito']}." + ('' if r == 'igual' else f" O que a alma cobra: {A.defeito_diz(b).rstrip('.') if A.pagina(p, f'mat/{b}@defeito') else '?'}.") + f" Pede mão de {T.MAESTRIAS[x['mao']]} em {of}; a de {p['nome']} é {T.MAESTRIAS[_mao(p, of)]}."]


def casa_sabida(E, it, pid):
    """quem olha esta peça sabe que par há nela? (quem a fez, ou quem conhece uma das duas); a peça de uma matéria só, sempre"""
    p = E['gente'].get(pid) or {}; return not str(it.get('liga') or '').startswith('casa-') or it.get('feito_por') == pid or any(caderno.sabe(p, 'mat/' + k) for k in defeitos(it) if k)


def _acidente(E, pid, ess, corpo, of):
    """o acidente da família da essência: (efeitos, a frase)"""
    p = E['gente'][pid]; fam = TE.DA_FAMILIA[ess]; ef = []
    if fam == 'céu': ef = cobica_ef(E, pid, corpo)
    elif fam == 'fundo':
        it = next((x for x in E['itens']['itens'].values() if x.get('dono') == pid and x['tipo'] == 'ferramenta' and x.get('forma') in ('martelo', 'jogo') and x['dur'][0] > 0), None); ef = [['item', it['id'], 'dur', 'soma', -min(2, it['dur'][0])]] if it else []
    elif fam == 'brasa': ef = [['ferida', pid, 'abre', 'braços', False]]
    elif fam == 'brejo': ef = [['pessoa', pid, 'cansaco', 'soma', 2]]
    elif fam == 'fado': ef = [['pessoa', pid, 'cansaco', 'soma', 1]]
    elif fam == 'véu' and _carga(p, bem(corpo)) > 1: ef = [['pessoa', pid, 'carga.' + bem(corpo), 'soma', -1]] if _carga(p, bem(corpo)) > W.CADINHO['pares'] else []
    return ef, f"O ACIDENTE: {TM.ACIDENTE[fam]}."


def ligas_de(E, pid): return sorted(k[5:] for k, r in _todos(E, 'liga/') if pid in (r.get('sabem') or []))


def peca_mostra(E, it, pid):
    """(materiais.peca.mostra) o que quem a examina lê do casamento e da liga"""
    p = E['gente'].get(pid) or {}; x = str(it.get('liga') or ''); L_ = []
    if x.startswith('casa-'): L_.append(f"Duas matérias ({PAR[x[5:]]}): {W.CASAMENTO[x[5:]]['regra']} O preço: {W.CASAMENTO[x[5:]]['defeito']}." if casa_sabida(E, it, pid) else 'Há duas matérias nesta peça.')
    elif _m(x) and caderno.sabe(p, 'liga/' + x) and onde_fala(it): L_.append(f"A liga fala nesta peça: {_m(x)['virtude']}{f' ({espera_diz(x)})' if espera_diz(x) else ''}. O preço: {_m(x)['defeito']}.")
    g = (_r(E, f"peca/{it.get('id')}") or {}).get('dado')
    if g: L_.append(f"No martelo está guardado {_diz_guardado(g)}.")
    return L_


def _cmd_cadinho(E, pid, a, op):
    if len(a) < 3: sys.exit(f"`cadinho CORPO ALMA GESTO [pares=1..3] [com=PID]`. Os gestos: {'; '.join(k + ' (' + v['pede'] + ')' for k, v in W.GESTOS.items())}")
    com = _pessoa(E, pid, op['com']) if op.get('com') else None
    g = a[-1]; meio = a[:-1]; c = al = None; p = E['gente'][pid]; leva = sorted({_nome_de(b) for b, q in (p.get('carga') or {}).items() if q > 0 and _m(_nome_de(b))})
    for i in range(1, len(meio)):      # os nomes têm mais de uma palavra: acha-se o corte em que os dois respondem
        c, al = _acha_nome(E, p, ' '.join(meio[:i]), leva), _acha_nome(E, p, ' '.join(meio[i:]), leva)
        if c and al: break
    if not (c and al): sys.exit(f"{p['nome']} não leva essas duas. {_leva(E, pid)} Nada mudou.")
    return cadinho(E, pid, c, al, g, _num(op.get('pares') or 1, 'pares=', 1, W.CADINHO['pares']), com)


def _cmd_ensina(E, pid, a, op):
    """`ensina PID LIGA [PREÇO]`: vende (ou dá) a receita, uma vez por comprador"""
    if len(a) < 2: sys.exit('`ensina PID LIGA [PREÇO]`')
    p = E['gente'][pid]; k = _pessoa(E, pid, a[0]); q = E['gente'][k]; pr = _num(a[-1], 'o preço', 0) if _e_num(a[-1]) else 0; nm = ' '.join(a[1:-1] if _e_num(a[-1]) else a[1:])
    K = _acha_nome(E, p, nm, ligas_de(E, pid)) or next((x for x in ligas_de(E, pid) if _m(x)['nome'] == nm), None) or sys.exit(f"{p['nome']} não sabe essa liga. Nada mudou."); r = _r(E, f'liga/{K}'); m = _m(K)
    if k in r['sabem']: sys.exit(f"{q['nome']} já a sabe. Nada mudou.")
    if _mao(q, _of_base(m['base'])) < W.CADINHO_MAO[m['cat']]: sys.exit(f"{q['nome']} não tem mão para ela: ouviria como quem ouve missa. Nada mudou.")
    import tabelas_mercado as C
    teto = int(10 * (C.base(bem(K)) or 0)); tem = int(q.get('moedas') or 0)
    if pr > min(teto, tem): sys.exit(f"{q['nome']} não paga {pr}: " + ('é mais do que a receita vale' if pr > teto else f'tem {tem}') + '. Nada mudou.')
    ef = [_poe(f'liga/{K}', dict(r, sabem=r['sabem'] + [k]))] + ([['pessoa', k, 'moedas', 'soma', -pr], ['pessoa', pid, 'moedas', 'soma', pr]] if pr else GT.lembra(E, k, pid, f"ensinou-me {m['nome']} sem cobrar", 4) + GT.afeto_ef(E, k, pid, 4))
    if __import__('ganchos').vale(E): ef += __import__('ramos_mundo').soma_ef(E, pid, {'ensinou': 1}, ef)      # (variedade) o que chama o Molde na Rua
    estado.aplica(E, 'servico', ef, onde=p['lugar'], quem=[pid, k], texto=f"{p['nome']} ensina uma liga a {q['nome']}" + (f' por {pr} de prata' if pr else '')); n = len(r['sabem']) + 1
    return f"{q['nome']} sabe agora {m['nome']}" + (f' ({pr} de prata)' if pr else '') + f". Sabem dela {n}." + (' Já é de feira.' if n >= W.VAZA['feira'] else '')


# ---------- as virtudes das ligas que moram no mundo ----------
def _de_liga(E, pid, k, uso=None):
    """a peça de liga `k` que ele leva inteira (em uso; `uso`: também serve guardada, a ferramenta)"""
    return next((it for it in E['itens']['itens'].values() if it.get('dono') == pid and it.get('liga') == k and it['dur'][0] > 0 and (it.get('uso') or it['tipo'] == 'ferramenta')), None)


def _e_martelo(it): return it and it['tipo'] == 'ferramenta' and it.get('forma') in ('martelo', 'jogo')


# o ferro de penhor: forja fiado
def fiado(E, pid): return _r(E, f'penhor/{pid}')


def _fia(E, pid, peca, mat):
    """(a matéria que a obra gasta de verdade, {bem: quanto falta}): até metade, no máximo três, só matéria sem nome, até a Rara"""
    p = E['gente'][pid]; mat = dict(mat); falta = {}; pode = min(W.PENHOR['max'], sum(mat.values()) // 2)
    for b in sorted(mat, key=lambda b: -mat[b]):
        n, c = M.le_materia(b)
        if _m(n) or c is None or c > M.MATERIA_ATE: continue
        q = min(max(0, mat[b] - _carga(p, b)), pode)
        if q: falta[b] = q; mat[b] -= q; pode -= q
        break      # uma matéria só: uma dívida por vez
    return {b: n for b, n in mat.items() if n > 0}, falta


def _cmd_fia(E, pid, a, op):
    """`fia`: a próxima obra abre com até metade da matéria faltando"""
    p = E['gente'][pid]
    if not _e_martelo(_de_liga(E, pid, 'ferro-de-penhor')): sys.exit('Fiar matéria é virtude de um martelo que ele não tem. Nada mudou.')
    f = fiado(E, pid)
    if f: sys.exit('A próxima obra já abre fiada.' if f.get('abre') else 'O martelo não esquece: a dívida velha venceu, e ele não fia mais nada até ela ser paga (`materiais.py paga`). Nada mudou.' if f.get('venceu') else 'Já há uma dívida aberta: uma por vez. Nada mudou.')
    estado.aplica(E, 'servico', [_poe(f'penhor/{pid}', dict(abre=True))], onde=p['lugar'], quem=[pid], texto=f"{p['nome']} promete ao martelo"); return f"A próxima obra abre com até metade da matéria faltando (no máximo {W.PENHOR['max']}). Da peça pronta, {W.PENHOR['dias']} dias para pagar o que faltou, e mais {W.PENHOR['juro']}; até lá ela não se vende nem se dá."


def _fiado_diz(b, n): return f"FIADO: {n} de {estado.nome_bem(b)} fica{'m' if n > 1 else ''} por conta do martelo. Pagam-se {n + W.PENHOR['juro']}, em qualquer forja, até {W.PENHOR['dias']} dias depois de a peça ficar pronta (`materiais.py paga`); até lá ela não se vende nem se dá, e sem pagar ela enferruja."


@G.em('obra.abre')
def _obra_fiada(E, pid, o, ef):
    """a dívida é o que o martelo pôs, e mais nada (o que o poupa-ferro poupou não se deve). O prazo só corre com a peça pronta; e a obra leva a marca, para a dívida não pegar noutra"""
    f = fiado(E, pid)
    if not f or not f.get('abre') or o.get('tipo') != 'forjar': return
    import oficio
    falta = _fia(E, pid, o['peca'], oficio.materia_da_obra(E, pid, dict(o['peca'], sem_fiar=True)))[1]
    if not falta: ef.append(_poe(f'penhor/{pid}', None)); return
    b, n = next(iter(falta.items())); o['fiado'] = dict(bem=b, n=n, diz=_fiado_diz(b, n)); ef.append(_poe(f'penhor/{pid}', dict(bem=b, n=n, ate=None, iid=None, obra=f"o{E['itens']['oseq'] + 1:04d}")))      # o número que o Livro dará a esta obra: a dívida é dela, e de nenhuma outra


@G.em('obra.mostra', ordem=60)
def _fiado_na_tela(E, pid, o):
    """a dívida, dita antes de abrir e enquanto a obra anda"""
    f = fiado(E, pid)
    if o.get('fiado'): return [o['fiado']['diz']] if f and f.get('obra') == o.get('id') else ['O que o martelo fiou nesta obra está pago.']
    if not o.get('previa') or o.get('tipo') != 'forjar' or not f or not f.get('abre'): return []
    import oficio
    falta = _fia(E, pid, o['peca'], oficio.materia_da_obra(E, pid, dict(o['peca'], sem_fiar=True)))[1]
    return [_fiado_diz(b, n) for b, n in falta.items()]


@G.em('venda.recusa')
def _penhorada(E, pid, iid, a_quem):
    """a peça que ainda deve ao martelo não passa adiante"""
    f = fiado(E, pid)
    if not f or f.get('iid') != iid or iid not in E['itens']['itens']: return None
    return f"{E['itens']['itens'][iid]['nome']} ainda deve ao martelo {f['n'] + W.PENHOR['juro']} de {estado.nome_bem(f['bem'])}: paga-se antes, numa forja (`materiais.py paga`)"


def _diz_divida(f): return f"A DÍVIDA: {f['n'] + W.PENHOR['juro']} de {estado.nome_bem(f['bem'])} até o Dia {f['ate']} (`materiais.py paga`, em qualquer forja)."


@G.em('obra.fechou')
def _obra_saiu(E, pid, iid, o):
    L_ = []; f = fiado(E, pid); it = E['itens']['itens'].get(iid) if iid else None; ef = []
    if o.get('fiado') and f and f.get('obra') == o['id'] and f.get('ate') is None: f = dict(f, iid=iid or '-', ate=_dia(E) + W.PENHOR['dias']); ef.append(_poe(f'penhor/{pid}', f)); L_.append(_diz_divida(f))
    if e := _dado_fecha(E, o): ef += e; L_.append(f"O dado do martelo está pronto: {_diz_guardado(e[0][4]['dado'])} (`materiais.py dado usa`).")
    if it and it.get('liga') == 'ferro-gêmeo' and not _r(E, f'gêmeo/{iid}'):
        par = next((k for k, x in sorted(E['itens']['itens'].items(), key=lambda z: -int(''.join(c for c in z[0] if c.isdigit()) or 0)) if k != iid and x.get('liga') == 'ferro-gêmeo' and x.get('feito_por') == pid and not _r(E, f'gêmeo/{k}')), None)
        if par: ef += [_poe(f'gêmeo/{iid}', par), _poe(f'gêmeo/{par}', iid)]; L_.append(f"{it['nome']} e {E['itens']['itens'][par]['nome']} se encostam na bancada: são um par.")
    if it and o.get('liga_segue'): pass
    elif it and str(it.get('liga') or '').startswith('casa-'): L_.append(f"O CASAMENTO: {W.CASAMENTO[it['liga'][5:]]['regra']}")
    elif it and o.get('peca', {}).get('alma') and not it.get('materia_de'): L_.append('Eram duas matérias, e nenhuma fala: juntou-se às cegas o que não se sabia trabalhar.')
    elif it and o.get('peca', {}).get('alma'): L_.append('A alma não coube: a peça nasceu sem efeito nenhum, e fala só o corpo.')
    if ef: estado.aplica(E, 'servico', ef, onde=E['gente'][pid]['lugar'], quem=[pid], texto='(segredo do Mestre) o que a obra deixou preso')
    return L_


def _cmd_paga(E, pid, a, op):
    import oficio
    p = E['gente'][pid]; f = fiado(E, pid)
    if not f or f.get('abre'): sys.exit('Não há dívida com o martelo.')
    if oficio.banca_dele(E, pid, p['lugar'], 'forja') is None: sys.exit('Paga-se numa forja. Nada mudou.')
    n = f['n'] + W.PENHOR['juro']
    if _carga(p, f['bem']) < n: sys.exit(f"A dívida é de {n} de {estado.nome_bem(f['bem'])}, e {p['nome']} leva {_carga(p, f['bem'])}. Nada mudou.")
    estado.aplica(E, 'servico', [['pessoa', pid, 'carga.' + f['bem'], 'soma', -n], _poe(f'penhor/{pid}', None)], onde=p['lugar'], quem=[pid], texto=f"{p['nome']} paga {n} de {estado.nome_bem(f['bem'])} ao martelo"); return f"Pago: {n} de {estado.nome_bem(f['bem'])}. " + ('A peça é dele de vez.' if f.get('iid') in E['itens']['itens'] or f.get('ate') is None else 'O martelo volta a fiar.')


def _penhores(E):
    for c, f in _todos(E, 'penhor/'):
        if f.get('abre') or f.get('venceu') or not f.get('ate') or _dia(E) <= f['ate']: continue
        it = E['itens']['itens'].get(f.get('iid') or ''); ef = [_poe(c, None)]; pid = c[7:]
        if it:
            d = it.get('dono'); ef += [['item', it['id'], 'some']]
            if d and d != pid and d in E['gente']: ef += GT.lembra(E, d, pid, f"{it['nome']} virou ferrugem na minha mão", -5) + GT.afeto_ef(E, d, pid, -5)
            estado.aplica(E, 'variedade', ef + _novidade(E, f"{it['nome']} amanheceu em ferrugem: a dívida com o martelo não foi paga.", pid), onde=E['gente'][pid]['lugar'] if pid in E['gente'] else None, quem=[x for x in (pid, d) if x in E['gente']], texto=f"{it['nome']} amanhece em ferrugem: a dívida não foi paga")
        else:      # a peça se perdeu antes do prazo (a obra falhou, foi derretida): não há o que enferrujar, e o martelo não fia mais até receber
            t = f"O martelo amanhece frio: a dívida venceu, e a peça já não existe. Ele não fia mais nada até receber {f['n'] + W.PENHOR['juro']} de {estado.nome_bem(f['bem'])}."
            estado.aplica(E, 'variedade', [_poe(c, dict(f, venceu=True))], quem=[x for x in (pid,) if x in E['gente']], texto=t)      # na MESA quem o diz é a linha da dívida, até ser paga


# o estanho do dado guardado
def _guardado(E, pid):
    """(a chave da peça, o registro dela, o dado que o martelo guarda ou None) do martelo que ele leva; (None, {}, None) sem martelo"""
    it = _de_liga(E, pid, 'estanho-do-dado-guardado')
    if not it: return None, {}, None
    k = f"peca/{it['id']}"; r = _r(E, k) or {}; return k, r, r.get('dado')


def _cmd_dado(E, pid, a, op):
    """`dado guarda`: a próxima obra leva 1 no acaso, e o dado que rola fica no martelo · `dado usa`: a próxima obra leva o dado guardado. A categoria que o dado alcança é a da obra que levou o 1, e só se
    escreve quando ela fecha: a palavra de quem forja não conta"""
    p = E['gente'][pid]
    if not _e_martelo(_de_liga(E, pid, 'estanho-do-dado-guardado')): sys.exit('Guardar um dado é virtude de um martelo que ele não tem. Nada mudou.')
    k, r, g = _guardado(E, pid)
    if not a or a[0] not in ('guarda', 'usa'): return f"No martelo: {_diz_guardado(g)}. `dado guarda` ou `dado usa`, antes de abrir a obra."
    if _r(E, f'dado/{pid}'): sys.exit('Já está dito para a próxima obra. Nada mudou.')
    if len(a) > 1: sys.exit(f'`dado {a[0]}` não leva mais palavra nenhuma (veio "{a[1]}"): a categoria é a da obra, quando ela fecha. Nada mudou.')
    if a[0] == 'usa':
        if not g: sys.exit('Não há dado guardado. Nada mudou.')
        if g.get('cat') is None: sys.exit('A obra que levou o 1 ainda não fechou: antes disso o dado não sai do martelo. Nada mudou.')
        estado.aplica(E, 'servico', [_poe(k, dict(r, dado=None)), _poe(f'dado/{pid}', dict(n=g['n'], ate=g['cat'] + 1, de=k))], onde=p['lugar'], quem=[pid], texto=f"{p['nome']} solta o dado guardado"); return f"A próxima obra que se abrir, até {T.CATS[min(6, g['cat'] + 1)]} e com o quarto dado no acaso, leva {g['n']} nele."
    if g: sys.exit('O martelo já guarda um. Nada mudou.')
    if r.get('dado_dia') is not None and _dia(E) - r['dado_dia'] < W.DADO['cada']: sys.exit(f"Só uma vez a cada {W.DADO['cada']} dias (de novo no Dia {r['dado_dia'] + W.DADO['cada']}). Nada mudou.")
    d = sum(teste.rola_parte(E, 'o dado que fica no martelo', dict(parte='acaso', nome='o acaso', soma=0), quem=pid))
    estado.aplica(E, 'servico', [_poe(k, dict(r, dado=dict(n=d, cat=None, dia=_dia(E)), dado_dia=_dia(E))), _poe(f'dado/{pid}', dict(n=1, ate=6, de=k, paga=True))], onde=p['lugar'], quem=[pid], texto=f"{p['nome']} guarda a sorte no martelo")
    return f"O dado caiu {d}, e fica no martelo. A próxima obra que se abrir, Incomum ou acima e com o quarto dado no acaso, leva 1 no lugar dele; quando ela fechar, o dado guardado serve em outra, até uma categoria acima da dela. Largada, o dado se perde."


def _diz_guardado(g): return 'nada' if not g else f"um {g['n']}, à espera de que feche a obra que leva o 1" if g.get('cat') is None else f"um {g['n']}, para obra até {T.CATS[min(6, g['cat'] + 1)]}"


def _dado_para(E, pid, o):
    """o dado que esta obra leva ao abrir: o que ele disse (`dado guarda`, `dado usa`), ou o que ficou guardado demais e sai sozinho; None se não é obra que o leve"""
    if o.get('tipo') != 'forjar' or (o.get('quarto') or 'acaso') != 'acaso': return None
    cat = o.get('cat') or 0; d = _r(E, f'dado/{pid}')
    if not d:
        k, _, g = _guardado(E, pid)
        if g and g.get('cat') is not None and _dia(E) - g['dia'] > W.DADO['sai']: d = dict(n=g['n'], ate=g['cat'] + 1, de=k, so=True)
    return d if d and cat <= d['ate'] and not (d.get('paga') and cat < 1) else None


@G.em('obra.abre')
def _dado_abre(E, pid, o, ef):
    """o dado entra na obra que se abre, e é dela até o fim: outra obra não o leva"""
    d = _dado_para(E, pid, o)
    if not d: return
    o['dado'] = d; ef.append(_poe(f'dado/{pid}', None))
    if d.get('so'): ef.append(_poe(d['de'], dict(_r(E, d['de']) or {}, dado=None)))


@G.em('obra.valor')
def _dado_na_obra(c, E, pid, o):
    d = o.get('dado') or (_dado_para(E, pid, o) if o.get('previa') else None)
    if d: c['un_d'] = tuple(c.get('un_d') or ()) + (('fixo', (('acaso', d['n']),)),)
    return c


@G.em('obra.mostra', ordem=61)
def _dado_na_tela(E, pid, o):
    d = o.get('dado') or (_dado_para(E, pid, o) if o.get('previa') else None)
    return [f"O dado do martelo: esta obra leva {d['n']} no acaso" + (', no lugar do que ficou guardado.' if d.get('paga') else '.')] if d else []


def _dado_fecha(E, o, fechou=True):
    """os efeitos do fim da obra que levou o dado: o guardado ganha a categoria dela; largada, ele se perde"""
    d = o.get('dado') or {}; r = _r(E, d.get('de') or '') or {}; g = r.get('dado')
    if not d.get('paga') or not g or g.get('cat') is not None: return []
    return [_poe(d['de'], dict(r, dado=dict(g, cat=o.get('cat') or 1) if fechou else None))]


@G.em('obra.largada')
def _obra_larga(E, pid, o):
    """largar a obra que levou penhor ou dado: sem bloco nenhum, volta tudo ao que era; com o fogo já aceso, a dívida corre sem peça, e o dado se perde"""
    L_ = []; ef = []; f = fiado(E, pid); lid = E['gente'][pid]['lugar']
    if o.get('fiado') and f and f.get('obra') == o['id']:
        if o.get('volta'): ef.append(_poe(f'penhor/{pid}', None)); L_.append('O martelo não pôs nada no fogo: não há dívida.')
        else: f = dict(f, iid='-', ate=_dia(E) + W.PENHOR['dias']); ef.append(_poe(f'penhor/{pid}', f)); L_.append(_diz_divida(f))
    if d := o.get('dado'):
        if not o.get('volta'): ef += _dado_fecha(E, o, False); L_.append('O dado do martelo se perde com ela.')
        elif d.get('so'): ef.append(_poe(d['de'], dict(_r(E, d['de']) or {}, dado=dict(n=d['n'], cat=d['ate'] - 1, dia=_dia(E) - W.DADO['sai'] - 1))))
        elif not _r(E, f'dado/{pid}'): ef.append(_poe(f'dado/{pid}', d)); L_.append('O dado do martelo espera pela próxima.')
        else: ef += _dado_fecha(E, o, False); L_.append('O dado do martelo se perde: já havia outro à espera.')
    if ef: estado.aplica(E, 'servico', ef, onde=lid, quem=[pid], texto='(segredo do Mestre) o que a obra largada deixou')
    return L_


# o ferro-semente: planta
def _cmd_planta(E, pid, a, op):
    """`planta BEM`: enterra 2 no ermo onde ele está. Em 91 dias há ali 3 a 5. O cobre de raiz não precisa da ferramenta: volta para o chão"""
    p = E['gente'][pid]; lid = estado.onde(E, pid); l = E['lugares'][lid]
    if l.get('tipo') != 'ermo': sys.exit('Planta-se num ermo, durante a saída. Nada mudou.')
    if not a: sys.exit('`planta BEM`')
    x = ' '.join(a); k = _acha_nome(E, p, x, sorted({_nome_de(b) for b, q in p['carga'].items() if q > 0 and _m(_nome_de(b))}))
    if k == 'cobre-de-raiz' and _carga(p, bem(k)) >= W.RAIZ['n'] and l.get('habitat') == 'floresta':
        ef = [['pessoa', pid, 'carga.' + bem(k), 'soma', -W.RAIZ['n']], ['lugar', lid, 'veios.' + k, 'soma', W.RAIZ['n']], ['lugar', lid, 'veios_teto.' + k, 'poe', max(teto_de(E, lid).get(k, 0), veios_de(E, lid).get(k, 0) + W.RAIZ['n'])], _poe(f'raiz/{lid}', _dia(E) + W.RAIZ['dias'])]
        estado.aplica(E, 'coletar', ef, onde=lid, quem=[pid], texto=f"{p['nome']} devolve o cobre à raiz {estado.em(E, lid)}"); return 'O cobre volta para o chão. A mata vai agradecer por um ano.'
    it = _de_liga(E, pid, 'ferro-semente')
    if not it or it['tipo'] != 'ferramenta': sys.exit('Isto não nasce de enterrar: pede uma ferramenta que ele não tem. Nada mudou.')
    if any(c.get('quem') == pid for _, c in _todos(E, 'cova/')): sys.exit('Uma cova por vez. Nada mudou.')
    b = bem(k) if k else (x if ':' in x else __import__('porta').bem_de(x.split()) or x); n, c = M.le_materia(b)
    base = _m(k)['base'] if k else n
    if base not in ('metal', 'madeira', 'erva') or c is None or c > (1 if k else 2): sys.exit('Só metal, madeira ou erva: sem nome até o Raro, de nome até o Incomum. Nada mudou.')
    if (teto_de(E, lid) if k else l.get('coleta_teto') or {}).get(k or b, 0) <= 0: sys.exit('Isso não nasce neste chão. Nada mudou.')
    if _carga(p, b) < W.COVA['gasta']: sys.exit(f"Enterram-se {W.COVA['gasta']}, e {p['nome']} leva {_carga(p, b)}. Nada mudou.")
    ef = [['pessoa', pid, 'carga.' + b, 'soma', -W.COVA['gasta']], _poe(_uid(E, 'cova'), dict(quem=pid, ermo=lid, bem=b, dia=_dia(E), sabem=bool(((p.get('marca') or {}).get('caca') or {}).get('com'))))]
    estado.aplica(E, 'coletar', ef, onde=lid, quem=[pid], texto=f"{p['nome']} enterra alguma coisa {estado.em(E, lid)}"); return f"Enterrado. No Dia {_dia(E) + W.COVA['dias']} há ali {W.COVA['da'][0]} a {W.COVA['da'][1]}, se ninguém achar antes."


def _covas(E):
    for c, x in _todos(E, 'cova/'):
        lid = x['ermo']; n, cat = M.le_materia(x['bem']); k = n if _m(n) else None; d = _dia(E) - x['dia']
        if d >= W.COVA['dias']:
            q = estado.sorte(E, f'materiais|{c}|da').randint(*W.COVA['da']); campo, chave = ('veios', k) if k else ('coleta', x['bem']); t = (E['lugares'][lid].get(campo + '_teto') or {}).get(chave, 0); q = max(0, min(q, max(t, W.COVA['da'][1]) - int((E['lugares'][lid].get(campo) or {}).get(chave, 0))))
            ef = [_poe(c, None)] + ([['lugar', lid, f'{campo}.{chave}', 'soma', q]] if q else [])
            ha = (E['lugares'][lid].get(campo) or {}).get(chave, 0) + q
            if t < ha: ef.append(['lugar', lid, f'{campo}_teto.{chave}', 'poe', ha])      # o que a cova deu cabe no chão
            estado.aplica(E, 'variedade', ef, onde=lid, texto='(segredo do Mestre) a cova madurou')
        elif d and d % 7 == 0 and estado.sorte(E, f'materiais|{c}|acham').random() < (W.COVA['sabem'] if x.get('sabem') else W.COVA['acha']):
            v = _perto(E, lid); estado.aplica(E, 'variedade', [_poe(c, None), ['estoque', v, x['bem'], 'soma', W.COVA['gasta']]], onde=lid, texto=f"alguém achou uma cova {estado.em(E, lid)}, e levou o que havia nela")
            if ef := _novidade(E, f"Alguém achou a cova {estado.em(E, lid)}, e levou o que havia nela.", x.get('quem')): estado.aplica(E, 'variedade', ef, texto='(segredo do Mestre) a cova achada chega a quem a fez')


def _perto(E, lid):
    """o povoado mais perto de um ermo ou de uma sala"""
    l = E['lugares'][lid]; vs = l.get('vizinhos') or []
    if l.get('masmorra'): vs = E['lugares'][l['masmorra']].get('vizinhos') or []
    v = next((x for x in vs if E['lugares'].get(x, {}).get('tipo') in M.POVOADOS), None)
    return v or next((y for x in vs for y in E['lugares'].get(x, {}).get('vizinhos') or [] if E['lugares'].get(y, {}).get('tipo') in M.POVOADOS), None) or _povoados(E)[0]


# o osso de responso: uma pergunta ao morto
RESPONSO_DIZ = ('quem', 'pesa', 'esconde')


@G.em('morte')
def _quem_matou(E, pid):
    """a morte que o mundo dá sem luta aberta (o rival): se o evento diz quem mais estava nele, foi quem matou. A da luta já foi escrita por _liga_volta. O osso de responso lê"""
    if _r(E, f'morte/{pid}'): return []
    ev = next((e for e in reversed(E.get('_novos') or []) if any(list(x) == ['pessoa', pid, 'estado', 'poe', 'morto'] for x in e.get('efeitos') or [])), None)
    if not ev or ev['tipo'] not in W.RESPONSO['mata']: return []
    por = next((q for q in ev.get('quem') or [] if q != pid and (E['gente'].get(q) or {}).get('estado') == 'vivo'), None)
    if por: estado.aplica(E, 'variedade', [_poe(f'morte/{pid}', dict(por=por, nome=E['gente'][por]['nome'], dia=_dia(E)))], texto='(segredo do Mestre) um morto sabe quem foi')
    return []


def _pedido_do_morto(E, k):
    """o que o morto pede, e que se pode cumprir: o recado a um dos seus que ainda vive; sem ninguém, a reza"""
    q = E['gente'][k]; v = sorted(x for x, l in (q.get('lacos') or {}).items() if l not in ('inimigo', 'rival') and (E['gente'].get(x) or {}).get('estado') == 'vivo' and not E['gente'][x].get('jogador')) or sorted({m['de'] for m in q.get('memoria') or [] if m.get('peso', 0) >= 3 and (E['gente'].get(m.get('de')) or {}).get('estado') == 'vivo' and not E['gente'][m['de']].get('jogador')})
    return dict(recado=v[0]) if v else dict(reza=True)


def _pedido_diz(E, r):
    q = E['gente'][r['quem']]['nome']; x = E['gente'].get(r.get('recado')) or {}
    return f"{q} pede um recado: que se conte a {x['nome']}, {estado.em(E, x['lugar'])}, como ele acabou" if x.get('estado') == 'vivo' else f"{q} pede uma reza: onde houver sacerdote, com 1 de água benta, ou {W.RESPONSO['esmola']} de prata de esmola"


def _cumpre_morto(E, pid):
    """`morto cumpre`: 1 bloco, e o morto se cala. Vale também depois do prazo, que é quando o sono piora, até cumprir"""
    import ato
    p = E['gente'][pid]; r = _r(E, f'morto/{pid}') or sys.exit('Nenhum morto lhe pede nada. Nada mudou.')
    if estado.fora(E, pid): sys.exit(_pedido_diz(E, r) + '. Aqui, não. Nada mudou.')
    x = r.get('recado'); vivo = (E['gente'].get(x) or {}).get('estado') == 'vivo'; lid = p['lugar']; ef = [_poe(f'morto/{pid}', None)]
    if vivo:
        if E['gente'][x]['lugar'] != lid or estado.fora(E, x): sys.exit(_pedido_diz(E, r) + '. Nada mudou.')
        ef += GT.lembra(E, x, pid, f"veio contar-me como {E['gente'][r['quem']]['nome']} acabou", 3) + GT.afeto_ef(E, x, pid, 3); t = f"{E['gente'][x]['nome']} ouve até o fim, e fecha a porta devagar."
    else:
        s = _papel(E, lid, ('sacerdote',)) or sys.exit(_pedido_diz(E, r) + '. Nada mudou.')
        if _carga(p, 'água benta') >= 1: ef.append(['pessoa', pid, 'carga.água benta', 'soma', -1])
        elif (p.get('moedas') or 0) >= W.RESPONSO['esmola']: ef += [['pessoa', pid, 'moedas', 'soma', -W.RESPONSO['esmola']], ['pessoa', s[0], 'moedas', 'soma', W.RESPONSO['esmola']]]
        else: sys.exit(_pedido_diz(E, r) + '. Nada mudou.')
        t = f"{E['gente'][s[0]]['nome']} diz o nome dele em voz alta, uma vez."
    fez, pq = ato.passa(E, pid, 1, 'servico', esforco='leve', texto=f"{p['nome']} faz o que um morto pediu", para=False)
    if not fez: sys.exit('Não houve bloco para isto' + (f': {pq}' if pq else '') + '.')
    estado.aplica(E, 'servico', ef, onde=lid, quem=[pid] + ([x] if vivo else []), texto=f"{p['nome']} cumpre o que um morto pediu"); return t + ' O morto se cala, e o sono volta a ser sono.'


def _cmd_pergunta(E, pid, a, op):
    """`morto PID quem|pesa|esconde`: uma pergunta a um morto de até três dias, com o corpo ali · `morto cumpre`: faz o que um morto pediu"""
    if a[:1] == ['cumpre']: return _cumpre_morto(E, pid)
    p = E['gente'][pid]; it = _de_liga(E, pid, 'osso-de-responso')
    if not it: sys.exit('Perguntar aos mortos é virtude de uma coisa que ele não tem. Nada mudou.')
    r = _r(E, f"peca/{it['id']}") or {}
    if len(a) < 2 or a[-1] not in RESPONSO_DIZ: sys.exit('`morto PID quem` (quem o matou), `pesa` (o que mais lhe pesava) ou `esconde` (o que guardava); `morto cumpre` faz o que um deles pediu. Nada mudou.')
    if r.get('perguntou') is not None and _dia(E) - r['perguntou'] < W.RESPONSO['cada']: sys.exit(f"De novo só no Dia {r['perguntou'] + W.RESPONSO['cada']}. Nada mudou.")
    import porta
    alvo = porta._raso(' '.join(a[:-1])); k = next((k for k, q in E['gente'].items() if q['estado'] == 'morto' and (k == a[0] or porta._raso(q['nome']) == alvo)), None) or sys.exit('Esse nome não responde. Nada mudou.')
    q = E['gente'][k]; m = q.get('morte') or {}
    if m.get('onde') != estado.onde(E, pid): sys.exit('O corpo não está aqui. Nada mudou.')
    if _dia(E) - (m.get('dia') or 0) > W.RESPONSO['morto']: sys.exit('Já faz dias demais: não há ninguém ali. Nada mudou.')
    mem = sorted((x for x in q.get('memoria') or []), key=lambda x: -abs(x.get('peso', 0))); por = _r(E, f'morte/{k}')
    if a[-1] == 'quem': t = f'"{por["nome"]}"' if por else '"Não sei dizer quem foi, nem se foi alguém"'      # só diz nome quando o mundo o escreveu: a resposta é a verdade dele
    elif a[-1] == 'pesa': t = f"\"{mem[0]['o_que']}\"" + (f" (de {E['gente'][mem[0]['de']]['nome']})" if mem and mem[0].get('de') in E['gente'] else '') if mem else '"Nada que valha a sua viagem."'
    else:
        tem = [f'{n:g} de {estado.nome_bem(b)}' for b, n in (q.get('carga') or {}).items() if n]; pr = m.get('prata') or q.get('moedas') or 0; t = '"' + ('; '.join(([f'{pr:g} de prata'] if pr else []) + tem) or 'Não tinha nada, e era isso que eu escondia') + '"'
    n = r.get('mortos', 0) + 1; ef = [_poe(f"peca/{it['id']}", dict(r, perguntou=_dia(E), mortos=n)), ['pessoa', pid, 'cansaco', 'soma', 1]]; cobra = n % 3 == 0
    r2 = _r(E, f'morto/{pid}') if cobra else None; cobra = cobra and not r2; pede = dict(quem=k, ate=_dia(E) + W.RESPONSO['prazo'], **_pedido_do_morto(E, k)) if cobra else None      # um pedido por vez
    if cobra: ef.append(_poe(f'morto/{pid}', pede))
    estado.aplica(E, 'servico', ef, onde=estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} pergunta a um morto")
    return f"{q['nome']} responde: {t}. Esta noite ele também pergunta, e o sono não descansa." + (f" E pede uma coisa. {_pedido_diz(E, pede)}. Até o Dia {pede['ate']} (`materiais.py morto cumpre`, 1 bloco)." if cobra else '')


@G.em('bloco')
def _sono_do_responso(E, pid, esforco, dorme):
    if not dorme: return []
    r = _r(E, f'morto/{pid}'); ef = [['pessoa', pid, 'cansaco', 'soma', 1]] if r and _dia(E) > r['ate'] and estado.sorte(E, f'materiais|morto|{pid}').random() < .5 and ((E['gente'][pid].get('corpo') or {}).get('cansaco') or 0) < W.RESPONSO['cansa_ate'] else []
    if ef: import materiais_defeito as X, corpo; X._reparte(E, [(dict(nome='O morto que não foi pago', dono=pid), ef[0])], ef, lambda c: sum(x[4] for x in corpo.bloco(E, pid, esforco, dorme) if x[:4] == ['pessoa', pid, c, 'soma']))
    return ef


# ---------- o preço da peça, a venda e o que se descobre depois ----------
def descascou(it): return it['dur'][0] < it['dur'][1]      # o primeiro desgaste mostra o que há embaixo


@G.em('peca.preco')
def _preco_da_mentira(preco, E, lid, it):
    if it.get('liga') != 'ouro-de-feirante' or descascou(it) or it['cat'] >= 3: return preco
    import mercado; return preco * mercado.valor(dict(it, cat=it['cat'] + 1)) / max(1e-9, mercado.valor(it))


@G.em('materia.preco')
def _preco_da_praca(preco, E, lid, b):
    if preco is None: return preco
    est = (E['lugares'].get(lid) or {}).get('estoque') or {}; k = _nome_de(b)
    if est.get(bem('chumbo-manso'), 0) >= W.POVOADO['chumbo-manso'] and not k.startswith('chumbo-manso'): preco *= W.CALADO_PRECO['chumbo-manso']
    if b == 'comida' and estado.estacao(E) == 'verão' and est.get(bem('aço-da-geada'), 0) >= W.POVOADO['aço-da-geada']: preco *= W.CALADO_PRECO['aço-da-geada']
    if k == 'prata-de-salina' and _papel(E, lid, ('mago', 'encantador')): preco *= W.CALADO_PRECO['prata-de-salina']
    if b == 'carvão' and est.get(bem('cobre-de-brasa'), 0) >= W.POVOADO['cobre-de-brasa']: preco *= W.CALADO_PRECO['cobre-de-brasa']
    if k in TM.MATERIAL and _m(k)['de'] == 'liga' and len((_r(E, f'liga/{k}') or {}).get('sabem') or []) >= W.VAZA['feira']: preco /= _m(k)['preco']
    return preco


@G.em('peca.vendida')
def _vendeu(E, pid, iid, lid):
    it = E['itens']['itens'].get(iid)
    if not it: return []
    ef = []; L_ = []
    if it.get('liga') and _m(it['liga']): ef.append(_poe(f'vendida/{iid}', dict(quem=pid, lid=lid, dia=_dia(E), liga=it['liga'])))
    f = next(((c, x) for c, x in _todos(E, 'furtada/') if x['quem'] == pid and _nome_de(x['bem']) == it.get('materia_de') and not str(it.get('liga') or '')), None)
    e, t = quebra_palavra(E, pid, [it.get('materia_de'), it.get('defeito_de')], lid, dita=True); ef += e; L_ += [t] if t else []
    if it.get('materia_de'): ef.append(_poe(f'peca/{iid}.mao', None))      # a loja não é mão: quem a comprar dela não a recebeu dele
    if f and estado.sorte(E, f'materiais|{f[0]}|venda').random() < W.ROUBO_RECONHECE * _m(_nome_de(f[1]['bem']))['cat'] * 2: e, t = _reconhece(E, *f, lid); ef += e; L_.append(t)
    if ef: estado.aplica(E, 'servico', ef, onde=lid, quem=[pid], texto='(segredo do Mestre) o que a venda deixou para trás')
    return L_


def _reconhece(E, c, x, lid):
    pid = x['quem']; p = E['gente'][pid]; ef = [_poe(c, None)] + noticias.nova(E, lid, f"reconheceram na mão de {p['nome']} a matéria que sumiu {estado.de(E, x['lid'])}", 2, ('crime',), quem=pid)
    if x['de'] in E['gente']: ef += GT.lembra(E, x['de'], pid, 'a matéria que me roubaram estava na mão dele', -6) + GT.afeto_ef(E, x['de'], pid, -6)
    return ef, f"Alguém olha a peça tempo demais: aquela matéria tem cara, e tinha dono {estado.em(E, x['lid'])}."


def _vendidas(E):
    """toda semana: o ouro de feirante pode ser descoberto, e a liga vendida pode ser copiada (91 dias, uma vez)"""
    for c, x in _todos(E, 'vendida/'):
        d = _dia(E) - x['dia']; it = E['itens']['itens'].get(c[8:])
        if d <= 0 or d % 7: continue
        if not it: estado.aplica(E, 'variedade', [_poe(c, None)], texto='(segredo do Mestre) a peça vendida sumiu'); continue
        rs = estado.sorte(E, f'materiais|{c}|semana'); pid = x['quem']; p = E['gente'].get(pid)
        if x['liga'] == 'ouro-de-feirante' and p and rs.random() < W.FEIRANTE['descobre']:
            import mercado
            q = it.get('dono'); dif = max(1, int(mercado.valor(dict(it, cat=it['cat'] + 1)) - mercado.valor(it))); paga = min(dif, int(p.get('moedas') or 0)); ef = [_poe(c, None), ['pessoa', pid, 'fama', 'soma', -5]] + ([['pessoa', pid, 'moedas', 'soma', -paga], ['estoque', x['lid'], 'prata', 'soma', paga]] if paga else [])
            if q in E['gente']: ef += GT.lembra(E, q, pid, f"vendeu-me {it['nome']} pelo que não era", W.FEIRANTE['peso']) + GT.afeto_ef(E, q, pid, W.FEIRANTE['peso'])
            ef += _novidade(E, f"{it['nome']} descascou {estado.em(E, x['lid'])}, e a guarda cobrou a diferença: {paga} de prata.", pid)
            estado.aplica(E, 'variedade', ef + noticias.nova(E, x['lid'], f"{it['nome']}, vendida por {p['nome']}, descascou: era ouro de feirante", 2, ('crime',), quem=pid, ja=ef), onde=x['lid'], quem=[pid], texto=f"{it['nome']} descasca {estado.em(E, x['lid'])}, e a guarda cobra a diferença: {paga} de prata"); continue
        if d >= W.VAZA['dias'] and x['liga'] != 'ouro-de-feirante':
            K = x['liga']; r = _r(E, f'liga/{K}') or dict(de=_m(K)['por'], dia=x['dia'], sabem=[]); m = _m(K); ef = [_poe(c, None)]
            f = [k for k in _ferreiros(E) if k not in r['sabem'] and _mao(E['gente'][k], _of_base(m['base'])) >= W.CADINHO_MAO[m['cat']]]
            if f and m['essencia'] not in ('sombra', 'silêncio') and rs.random() < W.VAZA['chance']: ef.append(_poe(f'liga/{K}', dict(r, sabem=r['sabem'] + [rs.choice(f)])))
            estado.aplica(E, 'variedade', ef, texto='(segredo do Mestre) a liga vendida, noventa e um dias depois')


# ---------- obter sem cavar (§8) ----------
def preco_un(E, lid, k):
    """o preço de uma unidade naquela praça (até a Rara, o da loja; acima, o da tabela alta), ou None (o Mítico não se vende)"""
    import mercado, tabelas_mercado as C
    x = mercado.preco(E, lid, bem(k)) if mercado.tem_mercado(E, lid) else None; x = C.base(bem(k)) if x is None else x; return None if x is None else max(1, math.ceil(x))


def _abre_banca(E, lid):
    """os lotes de nome da feira, de catorze em catorze dias. Um em seis é outra coisa, pintada"""
    rs = estado.sorte(E, f'materiais|{lid}|banca'); lotes = []; cap = E['lugares'][lid].get('tipo') == 'capital'
    for _ in range(W.BANCA['lotes'][1 if cap else 0]):
        c = 1 if rs.random() < .75 else 2; ks = sorted(k for k in TM.PROPRIAS if _m(k)['cat'] == c and not _m(k)['vivo'] and lei(E, lid, k) not in ('proibido', 'sagrado') and k not in [x['k'] for x in lotes])
        if not ks: continue
        k = rs.choice(ks); falso = rs.random() < W.BANCA['falso'] and rs.choice(sorted(x for x in TM.PROPRIAS if _m(x)['cat'] == 1 and _m(x)['base'] == _m(k)['base'] and x != k and _m(x)['preco'] <= _m(k)['preco'] * (6 if c == 2 else 1)) or [None])
        lotes.append(dict(k=k, n=rs.randint(*W.BANCA['n'][c]), preco=preco_un(E, lid, k), **({'eh': falso} if falso else {})))
    return [_poe(f'banca/{lid}', dict(dia=_dia(E), lotes=lotes))]


def banca(E, lid):
    r = _r(E, f'banca/{lid}'); return r if r and _dia(E) - r['dia'] < W.BANCA['cada'] else None


def _ha_lote(r): return bool(r) and any(x['n'] > 0 for x in r['lotes'])      # o lote que acabou fica no lugar dele, vazio: o número de cada um é o mesmo até a banca fechar
def _do_lote(x): return x['eh'] if x.get('visto') else x['k']      # o que o lote é aos olhos de quem compra
def _lote_cego(E, pid, x): import materiais; return materiais.sem_preco(E, pid, bem(_do_lote(x)))      # por que o vendedor não diz o preço a quem não sabe o que olha, ou None
def _pede_lote(E, lid, x): return min(x['preco'], preco_un(E, lid, x['eh']) or x['preco']) if x.get('visto') else x['preco']      # descoberta a tinta, paga-se o que a coisa é, e nunca mais do que ele pedia


def _linha_lote(E, pid, i, x): return f"  {i}. {x['n']} de {_tela(E, _do_lote(x), E['gente'][pid])}, a " + ('? (risque o lote antes)' if _lote_cego(E, pid, x) else f"{_pede_lote(E, E['gente'][pid]['lugar'], x)} cada") + (f" (pintado de {_tela(E, x['k'], E['gente'][pid])}: você viu)" if x.get('visto') else '')


def _cmd_banca(E, pid, a, op):
    """`banca` mostra · `banca compra N [QUANTOS]` · `banca risca N`: olha o lote com a pedra antes de pagar"""
    p = E['gente'][pid]; lid = p['lugar']; r = banca(E, lid)
    if estado.fora(E, pid): sys.exit('A banca é da feira. Nada mudou.')
    if not _ha_lote(r): return f"Não há banca de matéria de nome {estado.em(E, lid)} agora."
    if not a: return '\n'.join([f"A banca da feira {estado.de(E, lid)} (até o Dia {r['dia'] + W.BANCA['cada'] - 1}):"] + [_linha_lote(E, pid, i + 1, x) for i, x in enumerate(r['lotes']) if x['n'] > 0] + ['`materiais.py banca compra N` · `materiais.py banca risca N` (1 bloco, antes de pagar)'])
    i = _num(a[1] if len(a) > 1 else '', 'o lote', 1, len(r['lotes'])) - 1
    if r['lotes'][i]['n'] < 1: sys.exit(f'O lote {i + 1} acabou. Nada mudou.')
    x = dict(r['lotes'][i]); troca = lambda y: _poe(f'banca/{lid}', dict(r, lotes=[y if j == i else z for j, z in enumerate(r['lotes'])])); v = [_k for _k in _papel(E, lid, ('mercador',))]
    if a[0] == 'risca':
        import ato, materiais as A
        if x.get('visto') and not _lote_cego(E, pid, x): sys.exit('A tinta deste lote já saiu. Nada mudou.')
        cego = _lote_cego(E, pid, x); fez, pq = ato.passa(E, pid, 1, 'servico', esforco='leve', texto=f"{p['nome']} risca um lote na pedra", para=False)
        if not fez: return f'não houve bloco para isto{": " + pq if pq else ""}'
        c = _m(x['k'])['cat']; of = {'metal': 'forja', 'madeira': 'forja', 'couro': 'couro', 'osso': 'caça'}.get(_m(x['k'])['base'], 'alquimia')
        q = teste.rola(E, 'riscar o lote na pedra', 'Percepção', TM.RISCA[0] + TM.RISCA[1] * c, mais=_mao(p, of), quem=pid, oculto=bool(cego)); t = teste.diz(E, q) + '\n'      # a quem não sabe a categoria, o número a vencer não se mostra: ele a diria
        if not q['passou']: return t + ('O risco não diz nada que se possa jurar.' if cego else 'A pedra não diz nada de estranho.')
        def le(k):      # o que o risco escreve, a quem ainda não sabia: a categoria e a família, como em `risca BEM`
            r = _m(k); f = TE.DA_FAMILIA[r['essencia']]; ef = [] if A.conhece(E['gente'][pid], k) or A.pagina(E['gente'][pid], f'mat/{k}@risco') else A._reescreve(E, pid, f'mat/{k}@risco', f"{r['visto']}, no risco: {A.cat_diz(r['visto'], r['cat'])}, da família {A._da_familia(f)}", f=f, c=r['cat'])
            return ef, f"\nNo risco: {A.cat_diz(r['visto'], r['cat'])}, da família {A._da_familia(f)}." if ef else ''
        if not x.get('eh'):
            ef, y = le(x['k'])
            if ef: estado.aplica(E, 'estudar', ef, onde=lid, quem=[pid], texto=f"{p['nome']} lê o risco na pedra")
            return t + 'O risco sai limpo: o lote é o que parece.' + y + ''.join('\n' + z for z in A._fecha_conta(E, pid, x['k']))
        ef, y = le(x['eh']); ef += [troca(dict(x, visto=True))] + (GT.lembra(E, v[0], pid, 'riscou o meu lote na frente da feira', -3) + GT.afeto_ef(E, v[0], pid, -3) if v else [])
        estado.aplica(E, 'servico', ef, onde=lid, quem=[pid] + v[:1], texto=f"{p['nome']} desmascara um lote pintado {estado.em(E, lid)}"); return t + f"A tinta sai no risco: por baixo é {_tela(E, x['eh'], E['gente'][pid])}, outra coisa." + y + f" O vendedor baixa a voz, e o preço passa a ser o do que ela é: {_pede_lote(E, lid, dict(x, visto=True))} cada. E guarda o seu rosto." + ''.join('\n' + z for z in A._fecha_conta(E, pid, x['eh']))
    if a[0] != 'compra': sys.exit('`banca`, `banca compra N` ou `banca risca N`. Nada mudou.')
    if _lote_cego(E, pid, x): sys.exit(f"O vendedor olha para ele, e não para o lote: a quem não sabe o que compra, não diz o preço. Primeiro o risco (`materiais.py banca risca {i + 1}`, 1 bloco). Nada mudou.")
    n = _num(a[2], 'quantas comprar', 1, x['n']) if len(a) > 2 else x['n']; pr = _pede_lote(E, lid, x) * n
    if (p.get('moedas') or 0) < pr: sys.exit(f"São {pr} de prata, e {p['nome']} tem {int(p.get('moedas') or 0)}. Nada mudou.")
    k = x.get('eh') or x['k']; ve = _tela(E, _do_lote(x), p); x['n'] -= n; ef = [['pessoa', pid, 'moedas', 'soma', -pr], ['estoque', lid, 'prata', 'soma', pr], ['pessoa', pid, 'carga.' + bem(k), 'soma', n]] + _cru_ef(E, pid, k, n) + cobica_ef(E, pid, k)
    estado.aplica(E, 'compra', ef + [troca(x)], onde=lid, quem=[pid], texto=f"{p['nome']} compra {n} de {ve} por {pr} de prata, na banca {estado.de(E, lid)}")
    return f"{n} de {ve}, por {pr} de prata." + (f" ENGANARAM-NO: longe da banca a tinta sai na mão. Não era {ve}: é {_tela(E, k, E['gente'][pid])}, pintado. Riscar o lote antes de pagar o teria dito." if x.get('eh') and not x.get('visto') else '')


def _existe(E, k):
    return any(veios_de(E, l).get(k, 0) > 0 or (E['lugares'][l].get('estoque') or {}).get(bem(k), 0) > 0 for l in E['lugares']) or any(_carga(p, bem(k)) for _, p in _npcs(E))


def _loja_paga(E, c, x, quanto):
    """a loja da encomenda devolve prata a quem encomendou: até onde a gaveta dela vai; o que falta fica escrito como dívida dela (`deve`), que `encomenda`, lá, cobra. (os efeitos, quanto volta, quanto fica devendo)"""
    v = min(quanto, max(0, int((E['lugares'][x['lid']].get('estoque') or {}).get('prata', 0)))); d = quanto - v
    return ([['estoque', x['lid'], 'prata', 'soma', -v], ['pessoa', x['quem'], 'moedas', 'soma', v]] if v else []) + [_poe(c, dict(quem=x['quem'], k=x['k'], lid=x['lid'], deve=d) if d else None)], v, d


def _devolveu(v, d): return f"não há prata na gaveta da loja, e ela fica devendo {d} do sinal (`materiais.py encomenda`, ali, cobra)" if d and not v else f"a loja devolve {v} do sinal" + (f", e fica devendo {d}: não há mais prata na gaveta (`materiais.py encomenda`, ali, cobra)" if d else '')


def _cmd_encomenda(E, pid, a, op):
    """`encomenda BEM N`: o preço, o sinal e o prazo, sem gastar; `encomenda BEM N paga`: 40% adiantado; `encomenda` mostra e recolhe o que chegou"""
    p = E['gente'][pid]; lid = p['lugar']; minhas = [(c, x) for c, x in _todos(E, 'encomenda/') if x['quem'] == pid]
    if not a:
        L_ = []
        for c, x in minhas:
            if x.get('deve'):
                if x['lid'] != lid or estado.fora(E, pid): L_.append(f"A loja {estado.de(E, x['lid'])} deve {x['deve']} de prata de um sinal."); continue
                ef, v, d = _loja_paga(E, c, x, x['deve'])
                if v: estado.aplica(E, 'compra', ef, onde=lid, quem=[pid], texto=f"{p['nome']} cobra {v} de prata do sinal que a loja {estado.de(E, lid)} devia"); p = E['gente'][pid]
                L_.append(f"Do sinal que a loja devia, {v} de prata" + (f"; {_falta(d)}: volte quando ela tiver vendido." if d else ', e está quite.')); continue
            k = x['k']; resta = x['preco'] - x['sinal']
            if x.get('chegou') and x['lid'] == lid and not estado.fora(E, pid):
                veio = f"{'Veio' if x['n'] == 1 else 'Vieram'} {x['n']} de {x['pediu']}: não havia mais no mundo. " if x.get('pediu', x['n']) > x['n'] else ''
                if (p.get('moedas') or 0) < resta: L_.append(f"{x['n']} de {_tela(E, k, p)} {_chegou(x['n'])}, e {'espera' if x['n'] == 1 else 'esperam'} {resta} de prata: {p['nome']} tem {int(p.get('moedas') or 0)}."); continue
                conta, v, d = ([['pessoa', pid, 'moedas', 'soma', -resta], ['estoque', lid, 'prata', 'soma', resta]] * (resta > 0) + [_poe(c, None)], 0, 0) if resta >= 0 else _loja_paga(E, c, x, -resta)
                estado.aplica(E, 'compra', conta + [['pessoa', pid, 'carga.' + bem(k), 'soma', x['n']]] + _cru_ef(E, pid, k, x['n']) + cobica_ef(E, pid, k), onde=lid, quem=[pid], texto=f"{p['nome']} recebe a encomenda {estado.em(E, lid)}: {x['n']} de {_tela(E, k, p)}" + (f", e paga {resta} de prata" if resta > 0 else f', e a loja devolve {v} do sinal' if v else '')); p = E['gente'][pid]
                L_.append(f"{veio}Recebeu {x['n']} de {_tela(E, k, p)}" + (f", e pagou {resta} de prata, o que faltava." if resta > 0 else f": custa {x['preco']}, e o sinal foi {x['sinal']}: {_devolveu(v, d)}." if resta < 0 else ', e o sinal pagou tudo.'))
            else: L_.append(f"{x['n']} de {_tela(E, k, p)}, {estado.em(E, x['lid'])}: " + (_chegou(x['n']) if x.get('chegou') else f"para o Dia {x['ate']}") + '.')
        return '\n'.join(L_) or 'Nenhuma encomenda.'
    if not E['lugares'][lid].get('feira_rara') or estado.fora(E, pid): sys.exit('A encomenda se faz na feira rara. Nada mudou.')
    fecha = a[-1] == 'paga'; a = a[:-1] if fecha else a
    if not a: sys.exit('`encomenda BEM N`, e `encomenda BEM N paga` para fechar. Nada mudou.')
    n = _num(a[-1], 'quantas encomendar', 1, 5) if _e_num(a[-1]) else 1; k = _acha_nome(E, p, ' '.join(a[:-1] if _e_num(a[-1]) else a), [x for x in TM.PROPRIAS if _conhece(p, x)]) or sys.exit('O mercador precisa do nome, e essa não está no seu caderno. Nada mudou.')
    pr = preco_un(E, lid, k); c = _m(k)['cat']
    if pr is None: sys.exit('Isso não tem preço: só se troca. Nada mudou.')
    if sum(not x.get('deve') for _, x in minhas) >= 2: sys.exit('Duas encomendas abertas é o que lhe fiam. Nada mudou.')
    if lei(E, lid, k) == 'proibido': sys.exit('O mercador ri, e muda de assunto. Nada mudou.')
    if not _existe(E, k): return 'O mercador anota, pergunta por aí, e volta: ninguém tem.'
    tot = pr * n; sinal = math.ceil(tot * W.ENCOMENDA['sinal'])
    if not fecha: return f"{n} de {_tela(E, k, p)}: {tot} de prata, {sinal} de sinal agora e o resto quando chegar, para o Dia {_dia(E) + W.ENCOMENDA['dias'] * c}, se a estrada deixar (caravana atrasa, volta de mãos vazias, e às vezes é roubada com o sinal). Fecha-se com `materiais.py encomenda {_tela(E, k, p).split(' (')[0]} {n} paga`. Nada mudou."
    if (p.get('moedas') or 0) < sinal: sys.exit(f"O sinal é de {sinal} de prata, e {p['nome']} tem {int(p.get('moedas') or 0)}. Nada mudou.")
    ate = _dia(E) + W.ENCOMENDA['dias'] * c; estado.aplica(E, 'compra', [['pessoa', pid, 'moedas', 'soma', -sinal], ['estoque', lid, 'prata', 'soma', sinal], _poe(_uid(E, 'encomenda'), dict(quem=pid, k=k, n=n, preco=tot, sinal=sinal, lid=lid, dia=_dia(E), ate=ate))] + cobica_ef(E, pid, k), onde=lid, quem=[pid], texto=f"{p['nome']} encomenda {n} de {_tela(E, k, p)} {estado.em(E, lid)}: {sinal} de sinal")
    return f"Encomendado: {n} de {_tela(E, k, p)}, {tot} de prata ({sinal} agora). Para o Dia {ate}, se a estrada deixar."


def _encomendas(E):
    for c, x in _todos(E, 'encomenda/'):
        if (E['gente'].get(x['quem']) or {}).get('estado') != 'vivo': estado.aplica(E, 'variedade', [_poe(c, None)] + ([['estoque', x['lid'], bem(x['k']), 'soma', x['n']]] if x.get('chegou') else []), texto='(segredo do Mestre) a encomenda de um morto fica na loja'); continue
        if x.get('chegou') or x.get('deve') or _dia(E) < x['ate']: continue
        z = estado.sorte(E, f'materiais|{c}|chega').random(); e = W.ENCOMENDA; k = x['k']; q = E['gente'].get(x['quem']) or {}
        def tira():      # a matéria sai de onde existe: do estoque de outra praça, de um veio, ou da carga de alguém; nunca do nada
            falta = x['n']; ef = []
            for l in sorted(E['lugares']):
                for campo, ha in (('estoque', int((E['lugares'][l].get('estoque') or {}).get(bem(k), 0))), ('veios', 0 if G.primeiro('coleta.recusa', E, None, l, k) else veios_de(E, l).get(k, 0))):      # (variedade)
                    n = min(falta, ha)
                    if n > 0: ef.append(['estoque', l, bem(k), 'soma', -n] if campo == 'estoque' else ['lugar', l, 'veios.' + k, 'soma', -n]); falta -= n
            for g, p in _npcs(E):
                n = min(falta, _carga(p, bem(k)))
                if n > 0: ef.append(['pessoa', g, 'carga.' + bem(k), 'soma', -n]); falta -= n
            return ef, x['n'] - falta
        def nao_veio(): ef, v, d = _loja_paga(E, c, x, x['sinal']); t = f"a encomenda de {q.get('nome')} não veio: {_devolveu(v, d)}"; estado.aplica(E, 'variedade', ef + _novidade(E, t[:1].upper() + t[1:] + '.', x['quem']), onde=x['lid'], quem=[x['quem']], texto=t)
        if z < e['chega'] or (x.get('atrasou') and z < e['chega'] + e['atrasa']):
            ef, n = tira()
            if not n: nao_veio(); continue
            estado.aplica(E, 'variedade', ef + [_poe(c, dict(x, n=n, pediu=x['n'], preco=math.ceil(x['preco'] * n / x['n']), chegou=_dia(E)))], onde=x['lid'], quem=[x['quem']], texto=f"a encomenda de {q.get('nome')} chega {estado.em(E, x['lid'])}" + (f": vieram {n} de {x['n']}" if n < x['n'] else ''))
        elif z < e['chega'] + e['atrasa']: estado.aplica(E, 'variedade', [_poe(c, dict(x, ate=x['ate'] + e['mais'], atrasou=True))], onde=x['lid'], quem=[x['quem']], texto=f"a encomenda de {q.get('nome')} atrasa: mais {e['mais']} dias")
        elif z < e['chega'] + e['atrasa'] + e['volta']: nao_veio()
        else:
            ef, n = tira(); lad = sorted(g for g, p in _npcs(E) if p.get('papel') == 'ladino'); g = estado.sorte(E, f'materiais|{c}|quem').choice(lad) if lad else None
            ef += ([['pessoa', g, 'carga.' + bem(k), 'soma', n]] if g and n else [['estoque', x['lid'], bem(k), 'soma', n]] if n else []) + [_poe(c, None)] + _novidade(E, f"Roubaram a caravana da encomenda {estado.de(E, x['lid'])}: a matéria se foi, e o sinal de {x['sinal']} de prata com ela.", x['quem'])
            estado.aplica(E, 'variedade', ef + noticias.nova(E, x['lid'], f"roubaram a caravana que trazia {_m(k)['visto']} {estado.em(E, x['lid'])}" + (f"; o nome que corre é o de {E['gente'][g]['nome']}" if g else ''), 2, ('crime',), ja=ef), onde=x['lid'], quem=[x['quem']], texto=f"a caravana da encomenda de {q.get('nome')} foi roubada")


def conta_manda(E, k, pid, lid, guia=False, mapa=False, cura=0):
    """a chance de quem vai buscar trazer (e a de morrer): a conta é uma só no jogo, e terras.manda a chama. (chance, morre)"""
    x = W.MANDAR; m = _m(k); per = (E['lugares'].get(lid) or {}).get('perigo') or 1; gr = max(0, (mao_para(E, pid, k, lid) - 4) // 2)
    c = x['base'] + x['mao'] * gr + (x['guia'] if guia else 0) + (x['mapa'] if mapa else 0) + (x['cura'] if cura else 0) + x['perigo'] * max(0, per - 1) + x['cat'] * max(0, m['cat'] - 2)
    return max(x['entre'][0], min(x['entre'][1], c)), x['morre'] * per * (.5 if cura else 1)


def _cmd_manda(E, pid, a, op):
    f = getattr(estado.da_etapa('terras'), 'manda', None)
    if not f: sys.exit('Ninguém aqui leva uma ordem dessas ainda. Nada mudou.')
    if len(a) < 3: sys.exit('`manda PID BEM LUGAR`')
    k = _pessoa(E, pid, a[0]); r = f(E, k, 'buscar', a[-1], bem=' '.join(a[1:-1]), de=pid, **op); return r if isinstance(r, str) else r.get('texto', '') if isinstance(r, dict) else str(r)


MOEDAS = tuple(W.MOEDA)


# ---------- as promessas das trocas: o que se cobra de cada uma ----------
def _fere_palavra(E, d, quem):
    """passar a coisa a `quem` (uma pessoa, ou o lugar da loja) quebra a palavra dada a `d`? À casa jurou-se não a vender a outra casa nobre, nem na praça dela, nem a quem é inimigo dela; ao santuário, a ninguém"""
    q = E['gente'][d]; cs = E['mundo'].get('casas') or {}
    if quem == d: return False
    if W.DONO_DE.get(q.get('papel')) == 'santuário': return True
    outra = lambda c: bool(c) and c != q.get('casa') and (cs.get(c) or {}).get('tipo') == 'nobre' and (cs.get(c) or {}).get('viva') is not False
    x = E['gente'].get(quem)
    if x is None: return outra((E['lugares'].get(quem) or {}).get('casa'))
    return outra(x.get('casa')) or any((a.get('lacos') or {}).get(b) in ('inimigo', 'rival') for a, b in ((q, quem), (x, d)))


def quebra_palavra(E, pid, ks, quem, dita=False):
    """(os efeitos, a frase) de ele ter passado estas matérias (soltas, ou dentro de uma peça) a `quem`: se havia palavra dada, o rancor é da casa inteira. `dita`: quem chama põe a frase na tela do próprio ato (senão, ela vai como novidade)"""
    ef = []; L_ = []
    for c, r in _todos(E, f'palavra/{pid}@') if G.vale(E) and pid in E['gente'] else ():
        d = r['de']; q = E['gente'].get(d) or {}
        if r['k'] not in ks or q.get('estado') != 'vivo' or not _fere_palavra(E, d, quem): continue
        casa = [d] + sorted(x for x, g in _npcs(E) if x != d and (q.get('casa') and g.get('casa') == q['casa'] or W.DONO_DE.get(q.get('papel')) == 'santuário' and g.get('papel') == 'sacerdote'))
        for x in casa: ef += GT.lembra(E, x, pid, f"jurou a {q['nome']} e quebrou a palavra", -6 if x == d else -5) + GT.afeto_ef(E, x, pid, -6 if x == d else -5)
        ef.append(_poe(c, None)); L_.append(f"A palavra dada a {q['nome']} está quebrada, e a casa inteira vai saber.")
    return (ef + _novidade(E, ' '.join(L_), pid) if L_ and not dita else ef), ' '.join(L_)


def vendeu_bem(E, pid, bens, lid):
    """(mercado.vender e vender_cesta) a matéria de nome vendida solta numa loja: (os efeitos, a frase)"""
    ks = [_nome_de(b) for b in bens if _m(_nome_de(b))]; ef, t = quebra_palavra(E, pid, ks, lid, dita=True) if ks else ([], ''); return ef, ' · ' + t if t else ''


def passou(E, de, it, para):
    """(a virada, quando a mão da peça muda) quem deu, apostou ou vendeu a peça a alguém passou a matéria adiante. A tomada à força, e a de quem morreu, não: a palavra não se quebra por roubo"""
    h = (it.get('historia') or [''])[-1]
    if (E['gente'].get(de) or {}).get('estado') != 'vivo' or any(x in h for x in ('tomada', 'tomou', 'roub', 'furt', 'achada', 'corpo')): return []
    return quebra_palavra(E, de, [it.get('materia_de'), it.get('defeito_de')], para)[0]


def promessas(E, pid):
    """o que ele deve por troca: as linhas (`troca`, sem mais nada)"""
    nm = lambda x: (E['gente'].get(x) or {}).get('nome', x); p = E['gente'][pid]; r = _r(E, f'passagem/{pid}')
    L_ = [f"A palavra dada a {nm(x['de'])}: não vender {_tela(E, x['k'], p)} {'a ninguém' if W.DONO_DE.get((E['gente'].get(x['de']) or {}).get('papel')) == 'santuário' else 'a outra casa nobre, nem na praça dela, nem a inimigo dele'}." for _, x in _todos(E, f'palavra/{pid}@')]
    return L_ + ([f"A passagem de {nm(r['de'])}: metade do que tirar, até o Dia {r['ate']} ({_tela(E, r['k'], p)} onde for; o resto, nos ermos {estado.de(E, r['lid'])})."] if r else [])


def _promessas_vencem(E):
    for c, r in _todos(E, 'passagem/'):
        if _dia(E) > r['ate'] or (E['gente'].get(r['de']) or {}).get('estado') != 'vivo': estado.aplica(E, 'variedade', [_poe(c, None)], texto='(segredo do Mestre) a passagem está paga')
    for c, r in _todos(E, 'palavra/'):
        if (E['gente'].get(r['de']) or {}).get('estado') != 'vivo': estado.aplica(E, 'variedade', [_poe(c, None)], texto='(segredo do Mestre) a palavra morreu com quem a ouviu')


def _segredos(p, x): return sorted(k for k, v in ((p.get('marca') or {}).get('caderno') or {}).items() if v and (k == f'gente/{x}' or k.startswith(f'gente/{x}@')))      # as páginas do caderno sobre esta pessoa: a inteira, ou uma parte (gente/PID@parte)


def _cmd_troca(E, pid, a, op):
    """`troca DONO BEM N MOEDA[,MOEDA] [peca=IID] [pagina=CHAVE,...]`: quem tem não quer prata"""
    if not a: return '\n'.join(promessas(E, pid)) or 'Nenhuma promessa de troca em aberto.'
    if len(a) < 4: sys.exit(f"`troca DONO BEM N MOEDA[,MOEDA]` (as moedas: {', '.join(MOEDAS)}). Nada mudou.")
    p = E['gente'][pid]; d = _pessoa(E, pid, a[0]); q = E['gente'][d]; lid = p['lugar']; n = _num(a[-2], 'quanto se pede'); ms = [m for m in a[-1].split(',') if m]; tipo = W.DONO_DE.get(q.get('papel'))
    k = _acha_nome(E, p, ' '.join(a[1:-2]), sorted({_nome_de(b) for b, x in (q.get('carga') or {}).items() if x > 0 and _m(_nome_de(b))})) or sys.exit(f"{q['nome']} não tem isso, ou não diz que tem. Nada mudou.")
    if not ms or any(m not in W.MOEDA for m in ms): sys.exit(f"As moedas: {', '.join(MOEDAS)}. Nada mudou.")
    if len(set(ms)) < len(ms): sys.exit('Cada moeda entra uma vez só: a mesma promessa não paga duas vezes. Nada mudou.')
    if 'favor' in ms and not getattr(estado.da_etapa('tramas'), 'favor', None): sys.exit(f"{q['nome']} não tem hoje o que lhe pedir, e favor que ninguém cobra não é moeda. Nada mudou.")
    if 'palavra' in ms and _r(E, f'palavra/{pid}@{d}@{k}'): sys.exit(f"Essa palavra {q['nome']} já tem. Nada mudou.")
    if 'passagem' in ms and (_r(E, f'passagem/{pid}') or {}).get('ate', 0) >= _dia(E): sys.exit('Já há uma passagem por pagar, e metade da metade ninguém quer. Nada mudou.')
    if _carga(q, bem(k)) < n: sys.exit(f"{q['nome']} não tem tanto. Nada mudou.")
    aceita, ofende = W.DONO[tipo or 'gente comum']; quer = W.VALE_CAT[min(5, max(1, _m(k)['cat']))] * n; vale = 0; pouca = False; ef = []; cd = f'ofendeu/{d}@{pid}'
    if _r(E, cd) and _dia(E) - _r(E, cd) < 30: return f"{q['nome']} ainda não esqueceu a última proposta."
    if ofende in ms:
        estado.aplica(E, 'servico', [_poe(cd, _dia(E))] + GT.lembra(E, d, pid, 'ofereceu-me o que não se oferece', -3) + GT.afeto_ef(E, d, pid, -3), onde=lid, quem=[pid, d], texto=f"{p['nome']} ofende {q['nome']} com uma proposta"); return f"{q['nome']} se levanta. Isso, a gente como ele não se oferece."
    for m in ms:
        if m not in aceita: return f"{q['nome']} não quer {m}. Ouviria outra coisa. Nada mudou."
        if m == 'peça':
            it = E['itens']['itens'].get(op.get('peca') or '') or sys.exit('diga a peça: `peca=IID`. Nada mudou.')
            if it.get('dono') != pid or it.get('uso'): sys.exit('A peça tem de ser sua, e guardada. Nada mudou.')
            if it['cat'] < _m(k)['cat']:      # a quem não a riscou, a recusa de graça diria a categoria: quem recusa é o dono, depois do dado, e a tentativa se gasta
                if _sabe_cat(E, pid, k): sys.exit('A peça tem de ser da categoria do que se pede. Nada mudou.')
                pouca = True
            if nao := G.primeiro('venda.recusa', E, pid, it['id'], d): sys.exit(str(nao).rstrip('.') + '. Nada mudou.')
            ef += [['item', it['id'], 'dono', 'poe', d]] + quebra_palavra(E, pid, [it.get('materia_de'), it.get('defeito_de')], d)[0]
        elif m == 'página':
            ks = list(dict.fromkeys(x for x in (op.get('pagina') or '').split(',') if x))
            if not ks or any(not caderno.sabe(p, x) or caderno.sabe(q, x) for x in ks): sys.exit('diga páginas do seu caderno que ele não tenha: `pagina=CHAVE,CHAVE`. Nada mudou.')
            for x in ks: ef += caderno.aprende(E, d, x, (p['marca']['caderno'][x] or {}).get('t', '')); vale += W.VALE[m]
            vale -= W.VALE[m]
        elif m == 'segredo':
            x = op.get('segredo')
            tem = _segredos(p, x) if x in E['gente'] and x != pid else []
            if not tem: sys.exit('diga de quem: `segredo=PID`, alguém de quem o seu caderno guarde uma página. Nada mudou.')
            if x == d: sys.exit(f"Isso é a vida de {q['nome']}: a ele não se vende, ele já sabe. Nada mudou.")
            y = next((y for y in tem if not caderno.sabe(q, y)), None) or sys.exit(f"{q['nome']} já sabe o que você sabe dessa pessoa. Nada mudou.")
            ef += caderno.aprende(E, d, y, (p['marca']['caderno'][y] or {}).get('t', ''))      # o que se conta, ele guarda: não se vende duas vezes
            if estado.sorte(E, f'materiais|troca|{x}|{d}').random() < W.TROCA_TRAIDO: ef += GT.lembra(E, x, pid, 'vendeu o que sabia de mim', -7) + GT.afeto_ef(E, x, pid, -7)
        elif m == 'palavra': ef.append(_poe(f'palavra/{pid}@{d}@{k}', dict(de=d, k=k, dia=_dia(E))))      # cobra-se em quebra_palavra
        elif m == 'passagem': ef.append(_poe(f'passagem/{pid}', dict(de=d, k=k, lid=lid, tirou=0, ate=_dia(E) + M.ANO)))      # cobra-se em _parte_do_dono
        vale += W.VALE[m]
    r = teste.rola(E, f"propor uma troca a {q['nome']}", 'Carisma', max(16, 26 + 4 * math.ceil(quer - vale) - 2 * GT.opiniao(E, d, pid)[0]), quem=pid, oculto=not _sabe_cat(E, pid, k)); L_ = [teste.diz(E, r)]      # o número a vencer diria a categoria a quem não a sabe
    if pouca or not r['passou']: estado.aplica(E, 'servico', [_poe(cd, _dia(E) - 20)], onde=lid, quem=[pid, d], texto=f"{q['nome']} recusa a troca de {p['nome']}"); return L_[0] + f"\n{q['nome']} pensa, e não. {'Não acha que valha.' if pouca or not _sabe_cat(E, pid, k) else 'O que se ofereceu é pouco.' if vale < quer else 'Hoje não.'} Dez dias, e se tenta outra vez."
    estado.aplica(E, 'servico', ef + [['pessoa', d, 'carga.' + bem(k), 'soma', -n], ['pessoa', pid, 'carga.' + bem(k), 'soma', n]] + cobica_ef(E, pid, k), onde=lid, quem=[pid, d], texto=f"{p['nome']} troca com {q['nome']}: {n} de {_tela(E, k, p)}, por {' e '.join(ms)}")
    if 'favor' in ms: x = estado.da_etapa('tramas').favor(E, d); L_ += [x] if isinstance(x, str) and x else []      # a missão dele nasce agora, com o prazo e a cobrança da área 15
    return L_[0] + f"\n{q['nome']} entrega {n} de {_tela(E, k, p)}." + ''.join(f" Ficou dito: {W.MOEDA[m]}." for m in ms if m in ('palavra', 'passagem', 'favor')) + ''.join('\n' + x for x in L_[1:])


def _cmd_rouba(E, pid, a, op):
    """`rouba banca N|BEM` · `rouba cofre|PID BEM`: a chance e o que se arrisca, sem gastar nada; com `faz` no fim, o teste do ladino, e o que fica marcado"""
    import manha
    faz = a[-1:] == ['faz']; a = a[:-1] if faz else a
    if len(a) < 2: sys.exit('`rouba banca N` (o número do lote), `rouba cofre BEM` ou `rouba PESSOA BEM`: diz a chance; com `faz` no fim, rouba-se. Nada mudou.')
    p = E['gente'][pid]; lid = p['lugar']; dono = None; L_ = []; dito = ' '.join(a[1:]); lote = None
    if estado.fora(E, pid): sys.exit('Rouba-se onde há quem guarde: num povoado. Nada mudou.')
    if a[0] == 'banca':
        bc = banca(E, lid) or sys.exit('Não há banca aqui. Nada mudou.'); lotes = bc['lotes']; tipo = 'banca'; dono = next(iter(_papel(E, lid, ('mercador',))), None)
        if _e_num(dito): i = _num(dito, 'o lote', 1, len(lotes)) - 1
        else: ve = _acha_nome(E, p, dito, [_do_lote(x) for x in lotes if x['n'] > 0]) or sys.exit('Isso não está ali. Nada mudou.'); i = next(i for i, x in enumerate(lotes) if x['n'] > 0 and _do_lote(x) == ve)
        lote = lotes[i]; k = lote.get('eh') or lote['k']; ve = _do_lote(lote); ha = lote['n']; dito = str(i + 1)
        if ha < 1: sys.exit(f'O lote {i + 1} acabou. Nada mudou.')
    else:
        if a[0] == 'cofre': tem = E['lugares'][lid].get('estoque') or {}; tipo = 'cofre'; dono = next(iter(_papel(E, lid, ('senhor', 'nobre', 'capitão', 'ancião'))), None)
        else: dono = _pessoa(E, pid, a[0]); tem = E['gente'][dono].get('carga') or {}; tipo = 'oficina'
        ks = {_nome_de(b): int(n) for b, n in tem.items() if _m(_nome_de(b)) and n >= 1}; k = ve = _acha_nome(E, p, dito, list(ks)) or sys.exit('Isso não está ali. Nada mudou.'); ha = ks[k]; dito = _tela(E, k, p).split(' (')[0]
    tst, mais = W.ROUBO[tipo]; c = _m(k)['cat']; sabe = _sabe_cat(E, pid, ve); n = min(ha, 2 if c <= 2 else 1)
    conta = lambda x: dict(contra=26 + 4 * x) if tst == 'escondido' else dict(cat=min(5, x + mais))      # a guarda é a do que o lote parece: a tinta não se denuncia pelo número
    if not faz:
        ch = [manha.chance(E, pid, tst, **conta(x))[0] for x in ([_m(ve)['cat']] if sabe else range(1, 3 if lote else 6))]; fx = _faixa(ch); nada = max(ch) < .005; quanto = f'de {fx}' if sabe or not fx.startswith('entre') else f'{fx}, conforme o que isto for'
        return (f"Levar {n if sabe else f'até {min(ha, 2)}'} de {_tela(E, ve, p)}: " + ('com o que ele sabe hoje, não há chance' if nada else f'chance {quanto}') + f". Se falhar, veem: a notícia corre com o nome de {p['nome']}, e " + (f"{E['gente'][dono]['nome']} e a guarda não esquecem." if dono else 'a guarda não esquece.')
                + ('' if nada else f" Se der certo, por um ano alguém pode reconhecer o que ele levou. Para fazer: `materiais.py rouba {a[0]} {dito} faz`.") + ' Nada mudou.')
    q = manha.testa(E, pid, tst, **conta(_m(ve)['cat']), o_que='chegar à banca sem que o vejam' if lote else f'abrir {"a oficina" if tipo == "oficina" else "o cofre"}', oculto=not sabe); L_.append(teste.diz(E, q))      # a quem não sabe a categoria, o número não se mostra
    ef = list(q['efeitos']) + manha.gasta(q); v = [dono] if dono else []
    if q['passou']:
        if lote: ef.append(_poe(f'banca/{lid}', dict(bc, lotes=[dict(x, n=x['n'] - n) if x is lote else x for x in lotes])))
        else: ef.append(['estoque', lid, bem(k), 'soma', -n] if tipo == 'cofre' else ['pessoa', dono, 'carga.' + bem(k), 'soma', -n])
        ef += [['pessoa', pid, 'carga.' + bem(k), 'soma', n], _poe(_uid(E, 'furtada'), dict(bem=bem(k), n=n, de=dono, quem=pid, lid=lid, dia=_dia(E)))] + _cru_ef(E, pid, k, n)
        if c >= 3: ef += noticias.nova(E, lid, f"sumiu {_m(k)['visto']} {estado.em(E, lid)}, e quem perdeu paga por um nome", 2, ('crime',), ja=ef)
        estado.aplica(E, 'servico', ef, onde=lid, quem=[pid], texto=f"(segredo do Mestre) {p['nome']} leva {n} de {_m(k)['nome']} {estado.em(E, lid)}"); L_.append(f"Levou {n} de {_tela(E, k, p)}. Matéria de nome tem cara: por um ano, alguém pode reconhecê-la.")
    else:
        ef += noticias.nova(E, lid, f"{p['nome']} foi apanhado com a mão {'na banca' if tipo == 'banca' else 'na fechadura'} {estado.em(E, lid)}", 2 if c >= 3 else 1, ('crime',), quem=pid, ja=ef) + [x for y in v for x in GT.lembra(E, y, pid, 'quis roubar-me', -6) + GT.afeto_ef(E, y, pid, -6)] + [x for y in _papel(E, lid, ('guarda', 'capitão'))[:1] for x in GT.lembra(E, y, pid, 'apanhei-o roubando', -5)]
        estado.aplica(E, 'servico', ef, onde=lid, quem=[pid] + v, texto=f"{p['nome']} é visto tentando roubar {estado.em(E, lid)}"); L_.append('Viram. A guarda vem andando, e não correndo: sabe o seu nome.')
    return '\n'.join(L_)


def _furtadas(E):
    for c, x in _todos(E, 'furtada/'):
        d = _dia(E) - x['dia']; p = E['gente'].get(x['quem'])
        if d > W.ROUBO_ANO or not p or p['estado'] != 'vivo': estado.aplica(E, 'variedade', [_poe(c, None)], texto='(segredo do Mestre) ninguém mais procura'); continue
        k = _nome_de(x['bem'])
        if d % 7 or not d or p['lugar'] != x['lid'] or estado.fora(E, x['quem']): continue
        if not any(it.get('dono') == x['quem'] and it.get('materia_de') == k and not it.get('liga') and it.get('uso') for it in E['itens']['itens'].values()): continue
        if estado.sorte(E, f'materiais|{c}|vista').random() < W.ROUBO_RECONHECE * _m(k)['cat']: ef, t = _reconhece(E, c, x, x['lid']); estado.aplica(E, 'variedade', ef + _novidade(E, t, x['quem']), onde=x['lid'], quem=[x['quem']], texto=t)


# ---------- a cobiça e a lei: um caso por semana, no máximo ----------
# o ferro de ceifa e a roseira com nome: os parentes dos mortos
def _parentes(E, pid): return [(c, r) for c, r in _todos(E, 'parente/') if r.get('quem') == pid and r.get('de') and (E['gente'].get(r['de']) or {}).get('estado') == 'vivo' and (E['itens']['itens'].get(c[8:]) or {}).get('dono') == pid]


@G.em('viagem.chega', 60)
def _o_parente_reconhece(E, pid):
    """quem chega a um povoado com ferro de ceifa em uso pode topar com um parente do morto; e quem traz a roseira com o nome gravado acha ali um amigo. Uma vez por peça em cada lugar"""
    p = E['gente'][pid]; lid = p['lugar']; L_ = []; x = W.PARENTE
    if not p.get('jogador') or (E['lugares'].get(lid) or {}).get('tipo') not in M.POVOADOS: return L_
    for it in [y for y in E['itens']['itens'].values() if y.get('dono') == pid and y.get('uso') and y['dur'][0] > 0 and y.get('materia_de') in ('ferro-de-ceifa', 'roseira-da-penha')]:
        rosa = it['materia_de'] == 'roseira-da-penha'; c = f"parente/{it['id']}"; r = _r(E, c) or {}; foi = r.get('foi') or []
        if lid in foi or r.get('de') or rosa and not (_r(E, f"peca/{it['id']}") or {}).get('gravada'): continue
        ali = [q for q, g in _npcs(E) if g.get('lugar') == lid and not estado.fora(E, q)]; rs = estado.sorte(E, f"materiais|parente|{it['id']}|{lid}")
        if not ali or not rosa and rs.random() >= x['chance']: continue
        q = rs.choice(sorted(ali)); nm = E['gente'][q]['nome']; r = dict(r, quem=pid, foi=foi + [lid])
        if rosa: ef = GT.lembra(E, q, pid, 'traz na peça o nome de um morto meu', x['amigo']); t = f"{nm} lê o nome gravado em {it['nome']}, e passa o dedo por cima. Era gente sua. Dali em diante trata {p['nome']} por amigo."
        else: ef = []; r.update(de=q, lid=lid, ate=_dia(E) + x['dias']); t = f"{nm} para diante de {it['nome']}: aquele ferro foi de um morto da sua casa. Quer de volta. `materiais.py parente devolve`, `paga` ({_paga_parente(E, it)} de prata) ou `nega`, até o Dia {r['ate']}; calar é negar."
        estado.aplica(E, 'variedade', ef + [_poe(c, r)], onde=lid, quem=[pid, q], texto=t); L_.append(t)
    return L_


def _paga_parente(E, it): import tabelas_mercado as TC; return max(10, round((TC.base(bem('ferro-de-ceifa')) or 40) * W.PARENTE['paga']))


def _fecha_parente(E, c, r, como, calou=False):
    """o fim do pedido: devolveu, pagou ou negou (calar é negar: `calou`, o prazo passou, e a tela tem de o dizer)"""
    iid = c[8:]; it = E['itens']['itens'][iid]; pid = r['quem']; q = r['de']; p = E['gente'][pid]; x = W.PARENTE; ef = [_poe(c, dict(quem=pid, foi=r['foi']))]; nm = E['gente'][q]['nome']
    if como == 'devolve': ef += [['item', iid, 'uso', 'poe', None], ['item', iid, 'dono', 'poe', q], ['item', iid, 'historia', 'junta', f"Dia {_dia(E)}: {p['nome']} a devolveu a {nm}, de quem era o morto"]] + GT.lembra(E, q, pid, 'devolveu o ferro do meu morto', x['devolve']) + GT.afeto_ef(E, q, pid, x['devolve']); t = f"{p['nome']} põe {it['nome']} nas mãos de {nm}."
    elif como == 'paga': n = _paga_parente(E, it); ef += [['pessoa', pid, 'moedas', 'soma', -n], ['pessoa', q, 'moedas', 'soma', n]] + GT.lembra(E, q, pid, 'pagou pelo ferro do meu morto', x['pagou']); t = f"{p['nome']} paga {n} de prata a {nm}, e fica com {it['nome']}."
    else: ef += GT.lembra(E, q, pid, 'ficou com o ferro do meu morto', x['nega']) + GT.afeto_ef(E, q, pid, x['nega']); t = f"{nm} não teve de volta o ferro do seu morto, e não vai esquecer quem o usa."
    if calou: ef += _novidade(E, t, pid)
    estado.aplica(E, 'servico', ef, onde=r['lid'], quem=[pid, q], texto=t); return t


def _cmd_parente(E, pid, a, op):
    """`parente [devolve|paga|nega]`: o parente do morto, que reconheceu o ferro de ceifa"""
    ab = _parentes(E, pid); p = E['gente'][pid]
    if not ab: return 'Ninguém reclama ferro nenhum.'
    c, r = ab[0]; it = E['itens']['itens'][c[8:]]
    if not a: return f"{E['gente'][r['de']]['nome']}, {estado.em(E, r['lid'])}, quer {it['nome']} de volta até o Dia {r['ate']}: `parente devolve`, `parente paga` ({_paga_parente(E, it)} de prata) ou `parente nega`."
    if a[0] not in ('devolve', 'paga', 'nega'): sys.exit('`parente devolve`, `parente paga` ou `parente nega`. Nada mudou.')
    if a[0] != 'nega' and (estado.fora(E, pid) or E['gente'][r['de']].get('lugar') != p['lugar']): sys.exit(f"{E['gente'][r['de']]['nome']} não está aqui. Nada mudou.")
    if a[0] == 'paga' and p['moedas'] < _paga_parente(E, it): sys.exit(f"São {_paga_parente(E, it)} de prata, e {p['nome']} tem {p['moedas']}. Nada mudou.")
    if a[0] == 'devolve' and (nao := G.primeiro('venda.recusa', E, pid, it['id'], r['de'])): sys.exit(str(nao).rstrip('.') + '. Nada mudou.')
    return _fecha_parente(E, c, r, a[0])


def _parentes_vencem(E):
    for c, r in _todos(E, 'parente/'):
        it = E['itens']['itens'].get(c[8:])
        if not it: estado.aplica(E, 'variedade', [_poe(c, None)], texto='(segredo do Mestre) o ferro do morto já não existe')
        elif r.get('de') and (it.get('dono') != r['quem'] or (E['gente'].get(r['de']) or {}).get('estado') != 'vivo'): estado.aplica(E, 'variedade', [_poe(c, dict(quem=r['quem'], foi=r['foi']))], texto='(segredo do Mestre) o pedido do parente ficou sem ter a quem se fazer')
        elif r.get('de') and _dia(E) > r['ate']: _fecha_parente(E, c, r, 'nega', calou=True)


def _novidade(E, t, quem=None):
    """(os efeitos) uma novidade que o jogador ainda não ouviu: cada uma com a sua chave, até o primeiro ato gravado a contar (materiais_defeito.na_hora), e dali na MESA até o fim do turno que vem.
    `quem`: de quem é o que aconteceu; o que não é do personagem não vira novidade dele"""
    if quem is not None and quem != estado.eu(E): return []
    return [_poe(f"novidade/{_dia(E)}/{E['relogio']['bloco']}/{zlib.crc32(t.encode())}", dict(t=t))]


def carta_recusa(E, x, letra):
    """(caixa.responde) a carta foi escrita com a conta do dia em que chegou: o que ele prometeria dar com esta letra (a matéria dele, a prata de quem pede) ainda existe? O porquê, em palavras, ou None"""
    if not G.vale(E): return None
    if (nao := __import__('ativas_mundo').devo_recusa(E, x, letra)): return nao      # (variedade) o favor devido
    sai = {}
    for e in x['efeitos'].get(letra) or []:
        if e[0] == 'pessoa' and len(e) == 5 and e[3] == 'soma' and isinstance(e[4], (int, float)) and e[4] < 0 and (e[2] == 'moedas' or str(e[2]).startswith('carga.') and _m(_nome_de(e[2][6:]))): sai[e[1], e[2]] = sai.get((e[1], e[2]), 0) - e[4]
    if not any(c != 'moedas' for _, c in sai): return None      # carta que não é de matéria de nome
    eu = estado.eu(E); p = E['gente'][eu]; q = E['gente'].get(x['de']) or {}
    if q and q['estado'] != 'vivo': return f"{q['nome']} morreu, e ninguém mais quer isso dele."
    if q and not __import__('materiais')._presente(E, eu, x['de']): return f"{q['nome']} não está aqui, e quer isso na mão"
    for (g, c), n in sai.items():
        w = E['gente'].get(g) or {}; tem = int((w.get('moedas') if c == 'moedas' else _carga(w, c[6:])) or 0)
        if tem < n: return f"{w['nome']} já não tem o que {q.get('nome') or 'lhe'} {'quer' if q else 'pedem'}: são {n} de {_tela(E, _nome_de(c[6:]), p)}, e leva {tem}" if c != 'moedas' else f"{w['nome']} já não tem a prata que ofereceu"
    return None


SO_A_QUEM_SABE = 'paga bem (quanto, só diz a quem sabe o que leva)'      # o número da oferta diria a categoria a quem não riscou


def carta_deu(E, x, letra):
    """(caixa.responde) a prata que entrou com a carta da matéria, dita depois do negócio: a carta de quem não riscou não dizia quanto"""
    eu = estado.eu(E); ef = x['efeitos'].get(letra) or []; n = sum(e[4] for e in ef if e[0] == 'pessoa' and list(e[1:4]) == [eu, 'moedas', 'soma'])
    return f" Recebeu {n} de prata." if n > 0 and any(e[0] == 'pessoa' and e[1] == eu and str(e[2]).startswith('carga.') and _m(_nome_de(e[2][6:])) for e in ef) else ''


def _cobicas(E):
    import caixa
    for c, d in _todos(E, 'cobiça/'):
        pid = c[len('cobiça/'):]; p = E['gente'].get(pid)
        if not p or p['estado'] != 'vivo': estado.aplica(E, 'variedade', [_poe(c, None)], texto='(segredo do Mestre) a cobiça de um morto'); continue
        tem = {k: _carga(p, bem(k)) for k in d if _m(k)}; dia = _dia(E); r = dict(d)
        if (dia - d.get('_desce', d.get('_dia', dia))) >= W.COBICA['desce']:
            r = {k: (n - 1 if _m(k) and not tem.get(k) else n) for k, n in d.items()}; r = {k: n for k, n in r.items() if k.startswith('_') or n > 0}; r['_desce'] = dia; r = r if any(_m(k) for k in r) else None
            estado.aplica(E, 'variedade', [_poe(c, r)], texto='(segredo do Mestre) o falatório esfria')
        if not r or dia % 7 or not p.get('jogador'): continue
        ks = sorted((k for k in r if _m(k) and tem.get(k)), key=lambda k: (-r[k], k))
        if not ks: continue
        k = ks[0]; n = r[k]; rs = estado.sorte(E, f'materiais|cobiça|{pid}'); lid = p['lugar']; b = bem(k); q = tem[k]; pr = preco_un(E, lid, k); nm = _tela(E, k, p)
        if rs.random() > .5 or estado.fora(E, pid): continue
        z = min(n, 4) if rs.random() < .6 else rs.randint(1, min(n, 4))
        if z == 1 and pr and (v := _papel(E, lid, ('mercador',))):
            x = int(pr * W.COBICA['oferta']); q1 = min(q, max(1, int(E['gente'][v[0]].get('moedas') or 0) // max(1, x)), 3)
            if (E['gente'][v[0]].get('moedas') or 0) >= x: caixa.nova(E, v[0], f"para comprar {q1} de {nm}: " + (f"dá {x * q1} de prata, agora" if _sabe_cat(E, pid, k) else SO_A_QUEM_SABE), dia + 7, dict(a='vende', b='não'), dict(a=[['pessoa', pid, 'carga.' + b, 'soma', -q1], ['pessoa', v[0], 'carga.' + b, 'soma', q1], ['pessoa', pid, 'moedas', 'soma', x * q1], ['pessoa', v[0], 'moedas', 'soma', -x * q1]] + quebra_palavra(E, pid, [k], v[0])[0], b=[]), 'b', motivo='a matéria que você leva'); continue
        ped = {x: y for x, y in (_r(E, f'pediu/{pid}@{k}') or {}).items() if dia - y < M.ANO}; v0 = _papel(E, lid, ('nobre', 'senhor', 'mestre de guilda', 'ferreiro', 'capitão')) if z == 2 else []; v = [x for x in v0 if x not in ped]
        if v0 and not v: z = 3      # quem pediu uma vez não pede de novo por um ano: se não há outro que peça, a cobiça sobe um degrau
        if v and pr:
            x = int(pr); bols = int(E['gente'][v[0]].get('moedas') or 0); ok = bols >= x
            caixa.nova(E, v[0], f"1 de {nm}, e não vai pedir duas vezes: " + ((f"paga {x} de prata" if _sabe_cat(E, pid, k) else SO_A_QUEM_SABE) + ', e fica devendo um favor' if ok else 'prata que chegue não tem, e fica devendo um favor'), dia + 7, dict(a='cede 1', b='não'), dict(a=[['pessoa', pid, 'carga.' + b, 'soma', -1], ['pessoa', v[0], 'carga.' + b, 'soma', 1]] + ([['pessoa', pid, 'moedas', 'soma', x], ['pessoa', v[0], 'moedas', 'soma', -x]] if ok else []) + GT.lembra(E, v[0], pid, 'cedeu-me o que eu queria', 4) + quebra_palavra(E, pid, [k], v[0])[0], b=GT.lembra(E, v[0], pid, 'disse-me não', -3)), 'b', motivo='a matéria que você leva', mais=[_poe(f'pediu/{pid}@{k}', dict(ped, **{v[0]: dia}))]); continue
        if z >= 3 and z != 4 or (z == 4 and lei(E, lid, k) not in ('proibido', 'sagrado')): _ladrao(E, pid, k, rs); continue
        if z == 4: _guarda_ve(E, pid, k, lid)


def _ladrao(E, pid, k, rs):
    p = E['gente'][pid]; lad = [x for x in _papel(E, p['lugar'], ('ladino',))] or sorted(x for x, q in _npcs(E) if q.get('papel') == 'ladino'); b = bem(k); q = _carga(p, b); v = max(1, int(q * W.COBICA['ladrao']))
    if not lad: return
    g = rs.choice(lad); w = E['gente'][g]
    if _fala(E, pid, 'espinho', 3): contra = -99
    else: contra = 22 + T.passivo(w['atributos'].get('Agilidade', 50)) // 2
    r = teste.rola(E, 'acordar com o passo de alguém no quarto', 'Percepção', max(2, contra), quem=pid, oculto=True)
    if r['passou']: t = f"De noite, um vulto na sua carga. Você acordou, e ele fugiu pela janela: era {w['nome']}."; ef = []
    else: t = f"De manhã, falta{'m' if v > 1 else ''} {v} de {_tela(E, k, p)} na sua carga. No parapeito, a marca de uma bota; {w['nome']} pagou a conta da taverna com prata nova."; ef = [['pessoa', pid, 'carga.' + b, 'soma', -v], ['pessoa', g, 'carga.' + b, 'soma', v]]
    estado.aplica(E, 'variedade', ef + _novidade(E, t), onde=p['lugar'], quem=[pid, g], texto=t)


def _guarda_ve(E, pid, k, lid):
    """a guarda que reconhece o proibido toma; quem reclama o sagrado vem com direito"""
    p = E['gente'][pid]; L_ = lei(E, lid, k); b = bem(k); q = _carga(p, b); nm = _tela(E, k, p)
    if L_ == 'proibido' and (g := _papel(E, lid, ('guarda', 'capitão'))):
        t = f"{E['gente'][g[0]]['nome']}, da guarda, abre a sua carga e reconhece o que há nela: {q} de {nm} fica{'m' if q > 1 else ''} com a guarda."
        estado.aplica(E, 'variedade', [['pessoa', pid, 'carga.' + b, 'soma', -q], ['estoque', lid, b, 'soma', q]] + _novidade(E, t), onde=lid, quem=[pid, g[0]], texto=t)
    elif L_ == 'sagrado' and (g := _papel(E, lid, ('sacerdote', 'ancião'))):
        import caixa
        caixa.nova(E, g[0], f"que devolva {nm}: não é coisa de carga, é de quem morreu, ou de Deus", _dia(E) + 14, dict(a='devolve', b='não'), dict(a=[['pessoa', pid, 'carga.' + b, 'soma', -q], ['estoque', lid, b, 'soma', q]] + GT.lembra(E, g[0], pid, 'devolveu o que era sagrado', 5), b=GT.lembra(E, g[0], pid, 'ficou com o que era sagrado', -5)), 'b', motivo='a lei do sagrado')


def _lei_da_semana(E):
    pid = estado.eu(E)
    if not pid or _dia(E) % 7 != 3 or estado.fora(E, pid) or E['gente'][pid]['estado'] != 'vivo': return
    p = E['gente'][pid]; lid = p['lugar']; ks = sorted({_nome_de(b) for b, n in (p.get('carga') or {}).items() if n > 0 and _m(_nome_de(b)) and lei(E, lid, _nome_de(b)) == 'proibido'})
    if ks and estado.sorte(E, f'materiais|lei|{pid}').random() < W.LEI_VE['comum' if _terra(E, lid) == 'r_hoje' else 'reino']: _guarda_ve(E, pid, ks[0], lid)


# ---------- o que o mundo faz com as mesmas coisas (§9) ----------
def _faminto(E, lid):
    import mercado
    try: return mercado.tem_mercado(E, lid) and mercado.fator(E, lid, 'comida') >= 2
    except (KeyError, ZeroDivisionError): return False


def _semana(E):
    """UM evento para o mundo todo: o que alguém fez com uma matéria, e o que os vizinhos podaram (quem poda deixa sempre a última; só a fome arranca, e nunca a última planta do mundo)"""
    rs = estado.sorte(E, 'materiais|semana'); ef = []; ha = {}; eu = estado.eu(E); viu = lambda l, k: bool(eu) and caderno.sabe(E['gente'][eu], f'lugar/{l}@{k}')
    for lid, l in sorted(E['lugares'].items()):
        for k, n in sorted(veios_de(E, lid).items()):
            c = _m(k)['cat']
            if n > 1 and c in W.SEMANA['poda'] and l.get('tipo') == 'ermo' and not _eh_bicho(k) and aberta(E, lid, k)[0] and rs.random() < W.SEMANA['poda'][c] and not G.primeiro('coleta.recusa', E, None, lid, k):      # (variedade)
                v = _perto(E, lid); arr = _e_planta(k) and _faminto(E, v) and rs.random() < W.SEMANA['arranca'] and any(veios_de(E, o).get(k) for o in E['lugares'] if o != lid); q = n if arr else 1; ef += [['lugar', lid, 'veios.' + k, 'soma', -q], ['estoque', v, bem(k), 'soma', q]] + ([['lugar', lid, 'veios_teto.' + k, 'poe', 0]] if arr else []); ha.setdefault(k, v)
        if l.get('tipo') in M.POVOADOS:
            for b, n in (l.get('estoque') or {}).items():
                k = _nome_de(b)
                if n >= 1 and _m(k): ha.setdefault(k, lid)
    t = '(segredo do Mestre) os vizinhos podam o que é deles'
    if ha:
        k = rs.choice(sorted(ha)); lid = ha[k]; papeis, fr = W.QUER.get(k) or W.QUER_BASE[_m(k)['base']]; g = _papel(E, lid, papeis) or _papel(E, lid, ('mercador', 'ancião', 'taverneiro', 'lavrador'))
        if g: t = fr.format(q=E['gente'][rs.choice(g)]['nome'], m=_m(k)['visto'], l=estado.em(E, lid))
        gasta = (E['lugares'][lid].get('estoque') or {}).get(bem(k), 0) + sum(e[4] for e in ef if e[:3] == ['estoque', lid, bem(k)])
        if gasta >= 1 and g and k not in ('chumbo-manso',): ef.append(['estoque', lid, bem(k), 'soma', -1])      # usou: saiu do estoque
    if ef or ha: estado.aplica(E, 'variedade', ef or [_poe('materiais/semana', _dia(E))], onde=ha and lid or None, texto=t[:1].upper() + t[1:])


def _povoados_usam(E):
    """o que o lugar faz quando junta bastante de uma matéria (W.POVOADO): a soleira volta às portas (resiste 1 a mais por um ano), o sineiro vira sino (resiste 1 a mais enquanto o sino existir). Uma obra por semana no mundo"""
    d = _dia(E)
    for c, r in _todos(E, 'soleira/'):
        if d > r and c[8:] in E['lugares']: estado.aplica(E, 'variedade', [_poe(c, None), ['lugar', c[8:], 'resiste', 'poe', max(0, (E['lugares'][c[8:]].get('resiste') or 0) - 1)]], onde=c[8:], texto='(segredo do Mestre) o ferro das portas já é ferro velho')
    if d % 7 != 2: return
    for lid in _povoados(E):
        l = E['lugares'][lid]; est = l.get('estoque') or {}
        for k, ch, t in (('ferro-sineiro', 'sino', 'fundem um sino {l}, e à noite alguém fica de ouvido nele'), ('ferro-de-soleira', 'soleira', 'as portas ganham ferro velho nas soleiras {l}, casa por casa')):
            n = W.POVOADO[k]
            if est.get(bem(k), 0) < n or _r(E, f'{ch}/{lid}'): continue
            t = t.format(l=estado.em(E, lid)); ef = [['estoque', lid, bem(k), 'soma', -n], ['lugar', lid, 'resiste', 'poe', (l.get('resiste') or 0) + 1], _poe(f'{ch}/{lid}', d if ch == 'sino' else d + M.ANO)]
            estado.aplica(E, 'variedade', ef + noticias.nova(E, lid, t, 1, ('obra',), ja=ef), onde=lid, texto=t[:1].upper() + t[1:]); return


def _noticia_ligeira(E):
    """a notícia que sai de um lugar com ferro do vento no estoque anda dois saltos por dia: o segundo é este, depois do de todas (noticias.virada). Não depende de qual das duas viradas corre primeiro"""
    ls = {lid for lid in _povoados(E) if (E['lugares'][lid].get('estoque') or {}).get(bem('ferro-do-vento'), 0) >= W.POVOADO['ferro-do-vento']}
    ns = {i: n for i, n in (E['mundo'].get('noticias') or {}).items() if n.get('onde') in ls and n.get('chegou')} if ls else {}
    if not ns: return
    import regiao, dons
    g = regiao.grafo(E); d = _dia(E); ef = []
    for i, n in ns.items():
        ch = dict(n['chegou']); novo = [y for x, (q, s) in n['chegou'].items() if n['dia'] < d for y, _, _, ab in g.get(x, []) if ab and y not in ch and not ch.update({y: [d, s + 1]})]
        if novo: ef.append(['mundo', 'noticias', i, 'chegou', 'poe', ch]); ef += dons.ouviu(E, i, dict(n, chegou=ch), novo) if n.get('alcunha') else []
    if ef: estado.aplica(E, 'variedade', ef, texto='(segredo do Mestre) as notícias com vento correm mais')


def _raizes(E):
    """o ermo que recebeu o cobre de volta: a madeira e a erva voltam metade mais depressa, por um ano"""
    for c, ate in _todos(E, 'raiz/'):
        lid = c[5:]; l = E['lugares'].get(lid) or {}
        if _dia(E) > ate or not l: estado.aplica(E, 'variedade', [_poe(c, None)], texto='(segredo do Mestre) a mata já pagou'); continue
        if _dia(E) % 7: continue
        import math, caca, tabelas_caca as K
        ef = []
        for b, t in (l.get('coleta_teto') or {}).items():
            n = _nome_de(b); a = (l.get('coleta') or {}).get(b, 0)
            if n in ('madeira', 'erva') and a < t: q = min(math.floor(t - a), caca._inteiro(E, t * K.COLETA[n]['volta'] * 7 * W.RAIZ['mais'], f'materiais|raiz|{lid}|{b}')); ef += [['lugar', lid, 'coleta.' + b, 'soma', q]] if q > 0 else []
        if ef: estado.aplica(E, 'variedade', ef, onde=lid, texto='(segredo do Mestre) a mata cresce em cima do cobre')


def _peca_do_mundo(E, f, K, lid, rs):
    """uma peça de liga feita por um mestre do mundo, para a prateleira dele: a matéria sai do estoque da praça"""
    import itens, tabelas_oficio as O
    m = _m(K); p = E['gente'][f]; cat = max(2, m['cat']) if m['cat'] <= 2 else m['cat']; est = E['lugares'][lid].get('estoque') or {}
    fam = 'espada' if m['base'] == 'metal' else 'arco' if m['base'] == 'madeira' else None
    if not fam or cat > M.PECA_LOJA_ATE or est.get(f"{m['base']}:{min(2, cat)}", 0) < 2: return []
    it = itens.item('arma', cat, None, dono=None, feito_por=f, dia=_dia(E), familia=fam); it.update(materia_de=K, liga=K, onde=lid); it.pop('dono', None)
    it['historia'].append(f"Dia {_dia(E)}: {p['nome']} forjou {estado.em(E, lid)}"); return [['item', 'nasce', it], ['estoque', lid, f"{m['base']}:{min(2, cat)}", 'soma', -2]]


def _estacao(E):
    """o dado próprio da estação: um mestre redescobre uma liga; uma peça de liga aparece numa prateleira; um ferreiro sem prata empenha o nome"""
    rs = estado.sorte(E, 'materiais|estação'); fs = [f for f in _ferreiros(E, SEG['REGRAS']['liga_rival']['mao'] if SEG.get('REGRAS') else 6)]; x = W.ESTACAO
    if fs and rs.random() < x['liga']:
        f = rs.choice(fs); p = E['gente'][f]; livres = [k for k in W.LIGA if k not in (SEG.get('REGRAS') or {}).get('liga_nunca', ()) and f not in ((_r(E, f'liga/{k}') or {}).get('sabem') or []) and _mao(p, _of_base(_m(k)['base'])) >= W.CADINHO_MAO[_m(k)['cat']]]
        semdono = [k for k in livres if not _m(k)['por'] and not _r(E, f'liga/{k}')]; ks = semdono if semdono and rs.random() < x['sem_dono'] else [k for k in livres if _m(k)['por']]
        if ks:
            k = rs.choice(sorted(ks)); r = _r(E, f'liga/{k}') or dict(de=_m(k)['por'] or f, dia=_dia(E), sabem=[]); novo = not _m(k)['por'] and not r['sabem']; ef = [_poe(f'liga/{k}', dict(r, sabem=r['sabem'] + [f]))]
            estado.aplica(E, 'variedade', ef + (noticias.nova(E, p['lugar'], f"{p['nome']} acertou uma liga que ninguém conhecia: {_m(k)['nome']}", 3, ('obra',), quem=f, ja=ef) if novo else []), onde=p['lugar'], quem=[f], texto=f"{p['nome']} acerta uma liga {estado.em(E, p['lugar'])}" if novo else f"(segredo do Mestre) {p['nome']} redescobre uma liga")
    sab = sorted((f, k) for f in fs for k in ligas_de(E, f) if W.VALE_EM[k][0] in ('arma', 'arco', 'tudo') and not estado.fora(E, f))
    if sab and rs.random() < x['leva'] * 3:
        f, k = rs.choice(sab); ef = _peca_do_mundo(E, f, k, E['gente'][f]['lugar'], rs)
        if ef: estado.aplica(E, 'variedade', ef, onde=E['gente'][f]['lugar'], quem=[f], texto=f"{E['gente'][f]['nome']} põe uma peça nova na prateleira {estado.em(E, E['gente'][f]['lugar'])}")


def _bancas(E):
    if not _r(E, 'materiais/aos_banca'): return
    ef = [x for lid in _povoados(E) if E['lugares'][lid].get('feira_rara') and not ((r := _r(E, f'banca/{lid}')) and _dia(E) - r['dia'] < W.BANCA['cada']) for x in _abre_banca(E, lid)]
    if ef: estado.aplica(E, 'variedade', ef, texto='(segredo do Mestre) as bancas da feira trocam os lotes')


def _aos_poucos(E):
    """o primeiro contato: uma novidade por vez, pela fila, com gente de verdade e no lugar onde ele está"""
    pid = estado.eu(E); a = _r(E, 'materiais/aos') or []; foi = set(range(a)) if isinstance(a, int) else set(a)
    if not pid or len(foi) >= len(W.AOS_POUCOS) or E['gente'][pid]['estado'] != 'vivo' or estado.fora(E, pid): return
    p = E['gente'][pid]; lid = p['lugar']; i = next((i for i, x in enumerate(W.AOS_POUCOS) if i not in foi and _papel(E, lid, x[1])), None)      # pela ordem, a primeira que tem ali quem a conte
    if i is None: return
    ch, papeis, fr, sabe = W.AOS_POUCOS[i]; anda = _poe('materiais/aos', sorted(foi | {i}))
    if ch == 'epico' and not any((_m(k) or {}).get('cat', 0) >= 3 for l in E['lugares'] for k in veios_de(E, l)): estado.aplica(E, 'variedade', [anda], texto='(segredo do Mestre) a fila anda'); return
    g = _papel(E, lid, papeis)
    if not fila.vez(E, 'materiais', miuda=True):
        ef = fila.espera_ef(E, 'materiais', miuda=True)
        if ef: estado.aplica(E, 'variedade', ef, texto='(segredo do Mestre) a fila espera')
        return
    q = estado.sorte(E, f'materiais|aos|{i}').choice(g); t = fr.format(q=E['gente'][q]['nome']) + '.'; ef = [anda] + fila.marca_ef(E, 'materiais', ch, miuda=True)
    if sabe and not _conhece(p, sabe): import materiais; ef += materiais.ensina_ef(E, pid, sabe)
    if ch == 'banca': ef += [_poe('materiais/aos_banca', _dia(E))] + (_abre_banca(E, lid) if E['lugares'][lid].get('feira_rara') else [])
    if ch == 'torrao' and (k := next((k for k in ('chumbo-manso', 'chumbo-doce') if (E['lugares'][lid].get('estoque') or {}).get(bem(k), 0) >= 1), None)): ef += [['estoque', lid, bem(k), 'soma', -1], ['pessoa', pid, 'carga.' + bem(k), 'soma', 1]]; t += ' Deixa um deles na sua mão.'
    estado.aplica(E, 'variedade', ef + _novidade(E, t), onde=lid, quem=[pid, q], texto=t)


@G.em('luta.cenario')
def _o_inimigo_usa(E, S, C):
    """o lagarteiro e o goblin do brejo, o xamã e o capitão de bando trazem a matéria do chão deles, com o defeito junto: vai numa cópia da arma que só esta luta tem"""
    lid = next((x for x in (C.get('ermo'), C.get('onde'), next((estado.onde(E, f['id']) for f in S['L'] if f.get('id') in E['gente']), None)) if isinstance(x, str) and x in E['lugares']), None); hab = (E['lugares'].get(lid) or {}).get('habitat')
    for f in S['L']:
        if f['lado'] != 'B' or not f.get('arma') or f['arma'].get('materia_de'): continue
        esp = f.get('especie') or f.get('povo') or ''; x = W.INIMIGO.get(esp); k = None
        if f.get('feiticos') and esp in W.XAMA[1] and _nasceu_e_ficou(E, lid, W.XAMA[0]): k = W.XAMA[0]
        elif x and hab == 'brejo' and estado.sorte(E, f"materiais|inimigo|{f['nome']}").random() < x[1]: k = x[0]
        elif f.get('lider') and not f.get('bicho') and estado.sorte(E, f"materiais|capitão|{f['nome']}").random() < W.CAPITAO[1]: k = W.CAPITAO[0]
        if k: _na_mao_do_inimigo(S, f, k)


def _nasceu_e_ficou(E, lid, k):
    """a matéria nasceu num ermo a até um caminho daqui, e ninguém foi buscar?"""
    v = [lid] + list((E['lugares'].get(lid) or {}).get('vizinhos') or []); v += [y for x in v[1:] for y in (E['lugares'].get(x) or {}).get('vizinhos') or []]; return any(veios_de(E, x).get(k, 0) > 0 for x in v if x)


def _na_mao_do_inimigo(S, f, k):
    e = _m(k)['essencia']; w = f['arma']; f['arma'].update(materia_de=k, ess=[(e, 1)], ess_fala=(e, 1)); f['var_materia'] = _m(k)['visto']; f.pop('mat_i', None)
    if w.get('item') in S['itens']: S['itens'][w['item']] = dict(S['itens'][w['item']], materia_de=k)      # a cópia: a peça do mundo, se há, não muda
    if k == 'ferro-do-brejo':      # ele pega nas outras: o metal que este inimigo veste já vem comido, e quebra antes
        for c in {x.get('item') for x in list((f.get('partes') or {}).values()) + [f.get('escudo') or {}]} - {None}:
            it = S['itens'].get(c)
            if it and it.get('material') not in ('couro', 'pano') and it['dur'][0] > 1: S['itens'][c] = dict(it, dur=[max(1, it['dur'][0] * W.BREJO_COME // 100), it['dur'][1]])
    S.setdefault('avisos', []).append(f"{f['nome']} traz {w.get('nome') or 'uma arma'} de {_m(k)['visto']}")


# ---------- o dia, a mesa ----------
def virada(E):
    if not G.vale(E): return
    _voltas(E); _apodrece(E); _disputas(E); _covas(E); _penhores(E); _parentes_vencem(E); _promessas_vencem(E); _encomendas(E); _vendidas(E); _cavados(E); _furtadas(E); _cobicas(E); _lei_da_semana(E); _raizes(E); _bancas(E); _povoados_usam(E); _noticia_ligeira(E)
    if _dia(E) % 7 == 1: _semana(E)
    if (_dia(E) - 1) % M.ESTACAO == 0: _estacao(E)
    _aos_poucos(E)


def curto(txt, n): return txt if len(txt) <= n else txt[:n - 1].rsplit(' ', 1)[0] + '…'


def _veios_na_tela(E, pid, lid):
    """[(o nome curto, quantas matérias respondem por ele, aberta?, o porquê de não)] do que ele já viu ali: o que está aberto primeiro. Duas que ele não distingue saem numa linha só"""
    p = E['gente'][pid]; g = {}
    for k in vistos(E, pid, lid):
        if veios_de(E, lid).get(k, 0) > 0: a, pq = aberta(E, lid, k, pid); g.setdefault((not a, _tela(E, k, p).split(' (')[0]), []).append(pq)
    return [(nm, len(v), not fecha, v[0]) for (fecha, nm), v in sorted(g.items())]


def _mesa_veios(E, pid, lid):
    v = _veios_na_tela(E, pid, lid)
    if not v: return []
    n = sum(x[1] for x in v[W.MESA['veios']:]); return ['**Aqui há:** ' + '; '.join(curto(nm, W.MESA['nome']) + (f' (há {q})' if q > 1 else '') + ('' if a else f' ({pq})') for nm, q, a, pq in v[:W.MESA['veios']]) + (f' e mais {n}: `materiais.py aqui`' if n else ': `caca.py coletar NOME`')]


def _cmd_aqui(E, pid, a, op):
    """`aqui [ERMO]`: tudo o que ele já viu onde está, ou no ermo dito, com a chance e o que cada coisa pede; sem dizer lugar, também uma linha por ermo vizinho"""
    import caca, porta
    q = porta._raso(' '.join(a).replace('_', ' ')); perto = [] if estado.fora(E, pid) else caca.ermos(E, E['gente'][pid]['lugar'])
    if q:
        ls = [l for l in [estado.onde(E, pid)] + perto if q in (porta._raso(l.replace('_', ' ')), porta._raso(E['lugares'][l]['nome']), porta._raso(E['lugares'][l]['nome'].split(' ', 1)[-1]))]
        if not ls: sys.exit(f"\"{' '.join(a)}\" não é onde ele está, nem ermo vizinho" + (f" (os que há: {', '.join(perto)})" if perto else '') + '. Nada mudou.')
        return _o_que_viu(E, pid, ls[0]) or f"Nada que ele tenha visto {estado.em(E, ls[0])}."
    longe = [f"{_cap(estado.em(E, l))} [{l}]: {v}: `materiais.py aqui {l}`" for l in perto if (v := visto_no_ermo(E, pid, l, None))]
    return '\n'.join([_o_que_viu(E, pid, estado.onde(E, pid)) or f"Nada que ele tenha visto {estado.em(E, estado.onde(E, pid))}."] + longe)


def _cap(t): return t[:1].upper() + t[1:]


def visto_no_ermo(E, pid, lid, ate=3):
    """(a linha do ermo no `caca.py ver`, na MESA e em `aqui`) o que ele já viu ali, pelo nome de digitar, no máximo `ate` (None: tudo), ou ''"""
    v = _veios_na_tela(E, pid, lid) if G.vale(E) else []; n = sum(x[1] for x in v[ate:]) if ate else 0
    return ', '.join(nm + (f' (há {q})' if q > 1 else '') + ('' if a else f' ({pq})') for nm, q, a, pq in v[:ate]) + (f' e mais {n}' if n else '')


def _o_que_viu(E, pid, lid):
    p = E['gente'][pid]; com = list(((p.get('marca') or {}).get('caca') or {}).get('com') or []); vs = [k for k in vistos(E, pid, lid) if veios_de(E, lid).get(k, 0) > 0]
    return '\n'.join(x for k in vs for x in ([f"{_tela(E, k, p)}: {aberta(E, lid, k, pid)[1]}"] if not aberta(E, lid, k, pid)[0] else tela_tirar(E, pid, com, lid, k)[:1]))


def _conta(E):
    """[(a linha, os registros dela)] o que as peças cobraram dele e o que houve de novo, e o jogador ainda não leu no `abre` de um turno (materiais_defeito.cobrou)"""
    import materiais_defeito as X
    return X.conta_mesa(E) + [(f'**Novidade:** {t}', []) for _, t in X.novidades(E)] if G.vale(E) and estado.eu(E) else []


def _cabe(E):
    """quanto sobra dos 250 bytes da área depois do que as peças dele pedem no VOCÊ (nunca menos que uma linha curta)"""
    return max(100, W.MESA['tudo'] - len('\n'.join(__import__('materiais').voce(E)).encode()))


def conta_coube(E):
    """(turno.fecha) os registros da conta que a MESA mostra inteiros; a primeira linha, mesmo cortada, conta como lida: a frase toda está no RETOMAR"""
    tem = 0; out = []
    for i, (x, de) in enumerate(_conta(E)):
        tem += len(x.encode()) + 1
        if i and tem > _cabe(E): break
        out += de
    return out


def mesa(E):
    """as linhas desta metade na MESA: cabem todas em W.MESA['tudo'] bytes (primeiro o que se cobrou e a novidade, que se corta; o que não coube, a tela própria e o RETOMAR mostram)"""
    L_ = [x for x, _ in _conta(E)] + _mesa(E); out = []; tem = 0; cabe = _cabe(E) if L_ else 0
    for x in L_:
        n = len(x.encode()) + 1
        if tem + n <= cabe: out.append(x); tem += n
        elif not out or cabe - tem > 90: q = cabe - tem - 4; out.append(x.encode()[:q].decode(errors='ignore').rsplit(' ', 1)[0] + '…'); break
        else: break
    return out


def _mesa(E):
    if not G.vale(E): return []
    pid = estado.eu(E); L_ = []
    if not pid: return L_
    p = E['gente'][pid]; lid = estado.onde(E, pid)
    f = fiado(E, pid)
    if f and not f.get('abre'): L_.append(f"**A dívida do martelo:** {f['n'] + W.PENHOR['juro']} de {estado.nome_bem(f['bem'])}, {'vencida, e ele não fia mais' if f.get('venceu') else 'até o Dia ' + str(f['ate']) if f.get('ate') else 'a contar da peça pronta'}.")
    if x := next(iter(_parentes(E, pid)), None): L_.append(f"**{E['gente'][x[1]['de']]['nome']} quer o ferro de volta** até o Dia {x[1]['ate']}: `materiais.py parente`.")
    if r := _r(E, f'morto/{pid}'): L_.append(f"**Um morto espera** até o Dia {r['ate']}: `materiais.py morto cumpre`.")
    L_ += _mesa_veios(E, pid, lid)
    if not estado.fora(E, pid) and _ha_lote(banca(E, lid)): L_.append('**A banca de matéria de nome** está na feira: `materiais.py banca`.')
    if any(x['quem'] == pid and x.get('chegou') and x['lid'] == lid for _, x in _todos(E, 'encomenda/')): L_.append('**A encomenda chegou:** `materiais.py encomenda`.')
    for it in [x for x in E['itens']['itens'].values() if x.get('dono') == pid and x.get('liga') == 'ferro-gêmeo' and x.get('uso')]:
        o = E['itens']['itens'].get(_r(E, f"gêmeo/{it['id']}") or '')
        if o and not any(x.get('dono') == pid and x.get('uso') and (x.get('materia_de') and (_m(x['materia_de']) or {}).get('essencia') == 'vazio') for x in E['itens']['itens'].values()):
            d = E['gente'].get(o.get('dono')); l = (d and estado.onde(E, o['dono'])) or o.get('onde'); L_.append(f"**{it['nome']} sabe da irmã:** {estado.em(E, l) if l in E['lugares'] else 'longe'}, " + ((('com alguém vivo' + (', ferido' if d.get('feridas') or d['pv'] < estado.pv_max(d) * .7 else '')) if d['estado'] == 'vivo' else 'com um morto') if d else 'sem mão que a leve') + '.')
    return L_


def voce(E): return []


def so_mestre(E):
    if not G.vale(E): return []
    pid = estado.eu(E); L_ = []
    c = {k: n for k, n in (_r(E, f'cobiça/{pid}') or {}).items() if _m(k)} if pid else {}
    if c: L_.append('A cobiça: ' + ', '.join(f"{_m(k)['nome']} {n}" for k, n in c.items()))
    if pid and (lid := estado.onde(E, pid)) and (v := veios_de(E, lid)): L_.append(f"Os veios {estado.de(E, lid)}: " + ', '.join(f"{_m(k)['nome']} {n}/{teto_de(E, lid).get(k, 0)}" for k, n in v.items()))
    return L_


def retomar(E):
    pid = estado.eu(E)
    if not G.vale(E) or not pid: return []
    return [x for x, _ in _conta(E)] + [f"**Encomenda:** a loja {estado.de(E, x['lid'])} deve {x['deve']} de prata do sinal" if x.get('deve') else f"**Encomenda:** {x['n']} de {_tela(E, x['k'], E['gente'][pid])}, {estado.em(E, x['lid'])}, " + (_chegou(x['n']) if x.get('chegou') else f"para o Dia {x['ate']}") for _, x in _todos(E, 'encomenda/') if x['quem'] == pid]


# ---------- a entrada (§13) ----------
ONDE_HAB = {'mina': 'serra', 'rio': 'brejo', 'campo de batalha': 'campo', 'campo salgado': 'campo', 'floresta velha': 'floresta', 'o meio de uma floresta': 'floresta', 'encruzilhada': 'campo'}
ONDE_SALA = {'cripta': 'Cripta', 'ruína': 'Ruínas', 'toca': 'Toca', 'mina funda': 'Mina', 'cova antiga': 'Cripta', 'mina': 'Mina'}


def _minimo_no_ermo(E, onde, n):
    """nenhum ermo fica pobre: o que tem menos de `n` matérias Incomuns e Raras ganha, das que nascem num chão como o dele, as mais comuns primeiro (sem isto, há região inteira com uma matéria só)"""
    for lid, l in sorted((k, x) for k, x in E['lugares'].items() if x.get('tipo') == 'ermo'):
        tem = onde.get(lid) or {}; cs = [k for k in TM.PROPRIAS if _m(k)['cat'] <= 2 and k not in tem and k not in W.NASCE_NO_CEU and not _eh_bicho(k) and l.get('habitat') in {ONDE_HAB.get(o, o) for o in _m(k)['onde']}]
        rs = estado.sorte_fixa(E, f'materiais|{lid}|minimo'); rs.shuffle(cs); cs.sort(key=lambda k: _m(k)['cat'])
        for k in cs[:max(0, n - sum(_m(k)['cat'] <= 2 for k in tem))]: t = (_m(k)['tira'] or {}).get('teto'); t = t if isinstance(t, int) else W.TETO_GERADO[_m(k)['cat']]; onde.setdefault(lid, {})[k] = (t, t)
    return onde


def _planta_generico(E):
    """{lugar: {matéria: (quanto, teto)}} para o mundo que não é o do save: cada matéria onde a lista diz que ela nasce, pela semente"""
    out = {}; er = {k: l for k, l in E['lugares'].items() if l.get('tipo') == 'ermo'}; salas = {k: l for k, l in E['lugares'].items() if l.get('tipo') == 'sala'}; fundo = {}
    for l in salas.values(): fundo[l.get('masmorra')] = max(fundo.get(l.get('masmorra'), 1), l.get('nivel', 1))      # o melhor mora no fundo do que houver
    for k in TM.PROPRIAS:
        m = _m(k); c = m['cat']
        if c >= 5 or _eh_bicho(k) and k not in W.VIVOS_DO_BICHO: continue
        rs = estado.sorte_fixa(E, f'materiais|{k}|entrada'); habs = {ONDE_HAB.get(o, o) for o in m['onde']}; ls = sorted(x for x, l in er.items() if l.get('habitat') in habs)
        nm = {ONDE_SALA[o] for o in m['onde'] if o in ONDE_SALA}; ss = sorted(x for x, l in salas.items() if l.get('nivel', 1) >= min(c, fundo[l.get('masmorra')]) and any((E['lugares'].get(l.get('masmorra')) or {}).get('nome', '').replace('a ', '', 1).replace('as ', '', 1).startswith(y) for y in nm))
        if k in ('ferro-de-estrela',) or not (ls or ss): continue
        t = (m['tira'] or {}).get('teto'); t = t if isinstance(t, int) else W.VIVOS_DO_BICHO[k][2] if k in W.VIVOS_DO_BICHO else W.TETO_GERADO[c]; t = 1 if k == 'leite-de-surucucu' else t
        for lid in rs.sample(ls, min(len(ls), {1: 3, 2: 2}.get(c, 1))) if ls else rs.sample(ss, 1): out.setdefault(lid, {})[k] = (0 if k in W.NASCE_NO_CEU else t, t)
    return out


def efeitos_entrada(E):
    """a entrada: os veios (os do save, pelo nome do lugar; noutro mundo, pela semente), quem sabe uma liga, e as coisas que já estavam no estoque sem ninguém saber. A segunda vez é vazia"""
    if any(l.get('veios_teto') for l in E['lugares'].values()): return []
    R = SEG.get('REGRAS') or {}; onde = {}; V = SEG.get('VEIOS_ENTRADA') or {}
    save = 2 * sum(l in E['lugares'] for l in V) > len(V)      # é o mundo do save quando a maior parte destes lugares existe nele: um nome de lugar repetido noutro mundo gerado não basta (e deixava aquele mundo quase sem matéria)
    if save:
        for l, ks in V.items():
            alvo = l
            if l not in E['lugares']:      # a sala que este mundo não tem: a última da mesma masmorra
                mid = l.rpartition('_')[0]; ss = sorted((s for s, x in E['lugares'].items() if x.get('masmorra') == mid), key=lambda s: int(s.rpartition('_')[2]) if s.rpartition('_')[2].isdigit() else 0); alvo = ss[-1] if ss else None
            if alvo: onde.setdefault(alvo, {}).update({k: v if isinstance(v, (tuple, list)) else (v, v) for k, v in ks.items()})
        import caca
        for k, (esp, _, n) in W.VIVOS_DO_BICHO.items():
            ls = sorted(l for l, x in E['lugares'].items() if x.get('tipo') == 'ermo' and caca.bichos_de(E, l).get(esp, 0) >= n)
            for l in ls[:2]: onde.setdefault(l, {}).setdefault(k, (1 if k != 'cálamo-de-grifo' else 0, 1))
        x = R.get('rejeito')
        if x: l = next((y for y in x['lugares'] if y in E['lugares']), None); l and onde.setdefault(l, {}).setdefault(x['mat'], (x['n'], x['n']))
    else: onde = _planta_generico(E)
    _minimo_no_ermo(E, onde, W.MINIMO_NO_ERMO[not save])
    out = []
    for lid, ks in sorted(onde.items()):
        ef = [e for k, (n, t) in sorted(ks.items()) if _m(k) for e in (['lugar', lid, 'veios.' + k, 'poe', n], ['lugar', lid, 'veios_teto.' + k, 'poe', max(n, t)])]
        if ef: out.append(('variedade', ef, f"(segredo do Mestre) os veios {estado.de(E, lid)}", lid))
    com = sorted(k for k in W.LIGA if _m(k)['por'] and k not in R.get('liga_nunca', ())); rs = estado.sorte_fixa(E, 'materiais|entrada|ligas')
    fs = sorted(k for k, p in _npcs(E) if (p.get('papel') == 'ferreiro' or max(_mao(p, 'forja'), _mao(p, 'couro')) >= 4) and p['lugar'] in E['lugares']); ms = sorted(k for k, p in _npcs(E) if p.get('papel') == 'mercador'); dados = []
    for g in rs.sample(fs, min(3, len(fs))) + rs.sample(ms, min(1, len(ms))):
        ks = [k for k in com if k not in [d[1] for d in dados] and (g in ms or _mao(E['gente'][g], _of_base(_m(k)['base'])) >= W.CADINHO_MAO[_m(k)['cat']] or _m(k)['cat'] == 1)]
        if ks: dados.append((g, rs.choice(ks)))
    if dados: out.append(('variedade', [_poe(f'liga/{k}', dict(de=_m(k)['por'], dia=0, sabem=[g])) for g, k in dados], '(segredo do Mestre) quem já sabe uma liga', None))
    t = R.get('telhado'); est = lambda l, b: (E['lugares'][l].get('estoque') or {}).get(b, 0)
    if t:
        lid = t['lugar'] if t['lugar'] in E['lugares'] else next((l for l in _povoados(E) if E['lugares'][l]['tipo'] == 'capital'), None); n = sum(t['poe'].values())
        if lid and est(lid, t['sai']) >= n: out.append(('variedade', [['estoque', lid, t['sai'], 'soma', -n]] + [['estoque', lid, b, 'soma', q] for b, q in t['poe'].items()], '(segredo do Mestre) o que se guardava como outra coisa', lid))
    t = R.get('pote')
    if t:
        ls = [l for l in _povoados(E) if E['lugares'][l]['tipo'] == t['tipo'] and est(l, t['sai']) >= 1]
        if ls: lid = estado.sorte_fixa(E, 'materiais|entrada|pote').choice(ls); out.append(('variedade', [['estoque', lid, t['sai'], 'soma', -1]] + [['estoque', lid, b, 'soma', q] for b, q in t['poe'].items()], '(segredo do Mestre) um pote que ninguém abriu', lid))
    return out


# ---------- os verbos ----------
COMANDOS = {'cadinho': _cmd_cadinho, 'ensina': _cmd_ensina, 'colhe': _cmd_colhe, 'banca': _cmd_banca, 'encomenda': _cmd_encomenda, 'manda': _cmd_manda, 'troca': _cmd_troca, 'rouba': _cmd_rouba, 'fia': _cmd_fia, 'paga': _cmd_paga, 'parente': _cmd_parente, 'planta': _cmd_planta,
            'dado': _cmd_dado, 'morto': _cmd_pergunta, 'aqui': _cmd_aqui}


def comando(E, pid, nome, args=(), op=None):
    """um verbo desta parte, pela boca do materiais.py: o texto. A recusa sai por sys.exit, com nada gasto"""
    if not G.vale(E): sys.exit('Este mundo ainda não conhece essas coisas.')
    if E['gente'][pid]['estado'] != 'vivo': sys.exit(estado.morte_diz(E, E['gente'][pid]))
    estado.sem_luta(E); return COMANDOS[nome](E, pid, list(args), dict(op or {}))


# ---------- as ligas na luta: tudo só com S['var'], e só pela peça em que a virtude fala (W.VALE_EM) ----------
def onde_fala(it):
    """a liga desta peça, se a virtude dela fala numa peça assim; None"""
    k = (it or {}).get('liga'); v = W.VALE_EM.get(k)
    if not v or (it.get('dur') or [1])[0] <= 0: return None
    t = it.get('tipo'); f = it.get('familia')
    ok = 'tudo' in v or t in v or f in v or t == 'armadura' and ('veste' in v or 'cabeça' in v and 'cabeça' in (it.get('cobre') or ())) or t == 'ferramenta' and ('martelo' in v and it.get('forma') in ('martelo', 'jogo') or 'coleta' in v and it.get('forma') not in ('martelo', 'jogo'))
    return k if ok else None


@G.em('ficha.peca')
def _liga_na_ficha(it, w):
    k = onde_fala(it)
    if k: w['liga_fala'] = k
    if k == 'amieiro-de-parteira' and 'dado' in w: w.pop('veneno', None); w.pop('banho', None)      # o veneno passado nele vira água


@G.em('ficha.gente')
def _liga_na_gente(E, p, F):
    """o que a luta precisa do mundo: a lenha à mão (osso de fogueira) e a arma que já não obedece (aço de trégua)"""
    eq = F.get('equip') or {}
    if onde_fala(eq.get('foco')) == 'osso-de-fogueira': F['lenha_var'] = {b: int(n) for b, n in (p.get('carga') or {}).items() if n >= 1 and queima(b)}
    a = eq.get('arma')
    if onde_fala(a) == 'aço-de-trégua' and (_r(E, f"peca/{a.get('id')}") or {}).get('tregua_morta') in (True, F.get('id')): F['tregua_morta'] = True      # a mão que traiu; noutra mão, a arma obedece


def queima(b):
    """quanto de Mana vale uma unidade disto no fogo (só matéria sem nome); 0 no que não queima"""
    if b == 'lenha': return W.FOGUEIRA[0]
    n, _, c = str(b).partition(':'); return W.FOGUEIRA.get(int(c), 0) if n in ('madeira', 'erva', 'osso') and c.isdigit() else 0


def _calou(S, f, chave):      # a peça que a outra metade da área calou (o casamento que dorme, a matéria gasta)
    it = S['itens'].get(chave) or {}; q = (f.get('materia') or {}).get(it.get('id') or it.get('nome')) or {}; return bool(q.get('gasto') or 'liga' in q and not q['liga'])


def _luta_tem(S, f, k):
    """a chave (S['itens']) da peça em uso cuja virtude `k` fala, inteira; None"""
    w = L.arma_de(S, f)
    if w.get('liga_fala') == k and w.get('item') in S['itens'] and L.inteiro(S, w['item']) and not _calou(S, f, w['item']): return w['item']
    if W.VALE_EM[k] == ('arma',): return None
    return next((x['item'] for x in f.get('fontes') or () if x.get('liga_fala') == k and x.get('item') in S['itens'] and L.inteiro(S, x['item']) and not _calou(S, f, x['item'])), None)


def _von(f): return T.bonus_luta((f.get('atributos') or {}).get('Vontade', 50))
def _testa(f): return sum(L.d20x()) + sum(L.d20x()) + _von(f)
def _sem_vida(f): return L.tem(f, 'sem vida')
def _entende(f): return not f.get('bicho') and not _sem_vida(f)
def _na_luta(S, nome): return next((f for f in S['L'] if f['nome'] == nome), None)
def _fere_ac(ac):
    """a ação fere alguém? (o golpe, o sopro, o frasco, o feitiço de ferir)"""
    import tabelas_magia
    return ac[0] in ('golpe', 'sopro', 'atira') or ac[0] == 'lanca' and (tabelas_magia.FEITICOS.get(ac[1]) or {}).get('tipo') in ('dano', 'area', 'poe', 'empurra', 'medo', 'chuva')


def _machuca(S, e, d, de, diz):
    """fere sem golpe nem teste: nunca passa de quem está de pé, e quem cai, cai como em todo dano"""
    d = max(0, int(d))
    if not d or e['estado'] != 'pe': return
    e['pv'] -= d; S['dano_r'] += d / e['pvmax']; e['agressor'] = de; L.diz(S, f"  {diz} ({d}: {max(e['pv'], 0)}/{e['pvmax']})")
    if e['pv'] <= 0: L._cai(S, e, d)


# latão de pregoeiro · aço de trégua · amieiro de parteira · aço anzol: as ordens
@G.em('luta.ordem')
def _ordem_liga(S, f, txt):
    ws = txt.replace(' quebra', '').split(); v = ws[0].lower() if ws else ''; poe = lambda ac, d: S['ordens'].__setitem__(f['nome'], dict(acao='var', ac=ac, diz=d))
    if v == 'pregoar':
        if not _luta_tem(S, f, 'latão-de-pregoeiro'): return None
        if f.get('pregoou'): sys.exit(f"{f['nome']} já bateu nele nesta luta")
        poe(['pregao'], 'pregoar'); return f"{f['nome']} vai bater no latão"
    if v == 'fincar':
        if not _luta_tem(S, f, 'aço-de-trégua'): return None
        if S.get('tregua') or f.get('tregua_morta'): sys.exit('a arma não obedece mais a esta mão' if f.get('tregua_morta') else 'já há uma arma fincada')
        poe(['tregua'], 'fincar'); return f"{f['nome']} vai fincar a arma no chão (o turno todo)"
    if v == 'arrancar':
        if (S.get('tregua') or {}).get('quem') != f['nome']: return None
        poe(['tregua_fim'], 'arrancar'); return f"{f['nome']} vai arrancar a arma do chão: a trégua acaba"
    if v == 'cortar' and ' '.join(ws[1:]).lower() in ('linha', 'a linha'):
        if not f.get('fisga'): return None
        poe(['corta_linha'], 'cortar a linha'); return f"{f['nome']} vai cortar a linha"
    if v == 'partejar':
        if not _luta_tem(S, f, 'amieiro-de-parteira'): return None
        r = ' '.join(ws[1:]); r = r[3:] if r.lower().startswith('em ') else r; a = next((x for x in S['L'] if x['lado'] == f['lado'] and x is not f and x['estado'] in ('pe', 'caido') and L._raso(x['nome']) == L._raso(r)), None) or sys.exit('partejar quem? um dos seus: `partejar NOME`')
        poe(['parteja', a['nome']], f"partejar {a['nome']}"); return f"{f['nome']} vai acertar {a['nome']} de propósito"
    return None


def _alcanca(S, f, a): w = L.arma_de(S, f); return bool(w['distancia'] and not f['recarga'] or L.dist(f, a) <= max(1, w['alcance'])) and not (w['distancia'] and S['lugar'].get('largura') and L.entre(S, f, a))


@G.em('luta.decide')
def _robo_da_liga(S, f, pagou):
    """as regras curtas de quem o jogador não comanda"""
    nome = f['nome']; t = S.get('tregua')
    if f.get('fisga') and f['arma']['distancia'] and any(L.dist(f, e) <= 1 and e['nome'] == f['fisga'][0] for e in L.inimigos(S, f)): return ('corta_linha',)
    if t and t['quem'] == nome:
        meus = L.de_pe(S, f['lado'])      # quem fincou deixa a arma no chão enquanto os seus precisam do tempo
        return ('tregua_fim',) if S['r'] - t['r'] >= 3 or all(x['pv'] > .6 * x['pvmax'] for x in meus) else ('espera',)
    if not f.get('pregoou') and _luta_tem(S, f, 'latão-de-pregoeiro'):
        perto = [e for e in L.inimigos(S, f) if L.dist(f, e) <= W.PREGAO['casas'] and not _sem_vida(e)]
        if len(perto) >= 2 and any(x is not f and x['pv'] / x['pvmax'] < f['pv'] / f['pvmax'] for x in L.de_pe(S, f['lado'])): return ('pregao',)
    if f.get('partejou') != S['r'] and _luta_tem(S, f, 'amieiro-de-parteira'):
        import magia
        a = min((x for x in S['L'] if x is not f and x['lado'] == f['lado'] and x['estado'] == 'pe' and _alcanca(S, f, x)), key=lambda x: x['pv'] / x['pvmax'], default=None)
        if a and a['pv'] < .45 * a['pvmax'] and magia.pocoes(f, 'cura'): return ('parteja', a['nome'])
    if not t and _luta_tem(S, f, 'aço-de-trégua') and not f.get('tregua_morta') and not f.get('fincou') and S['r'] > 1:
        a, b = (sum(max(0, x['pv']) for x in L.de_pe(S, z)) for z in (f['lado'], L.outro(f['lado'])))
        if a < .7 * b and any(x['pv'] < .6 * x['pvmax'] and (x.get('carga') or {}) for x in L.de_pe(S, f['lado'])): return ('tregua',)      # perdendo, e com o que beber: compra tempo
    return None


@G.em('luta.acao')
def _acao_liga(S, f, ac):
    k = ac[0]
    if k == 'pregao':
        f['pregoou'] = True; S['pregoou'] = True; L.diz(S, f"  {f['nome']} bate no latão, e a rua inteira ouve")
        for e in L.inimigos(S, f):
            if L.dist(f, e) > W.PREGAO['casas'] or _sem_vida(e) or (e.get('est') or {}).get('surdo'): continue
            d = _testa(e); cd = 21 + _von(f)
            if d < cd: e['pregao'] = [f['nome'], S['r'] + W.PREGAO['ate']]
            L.diz(S, f"    {e['nome']}: Vontade {d} contra {cd}: " + ('só vê quem bateu' if d < cd else 'não atende'))
        return True
    if k == 'tregua':
        S['tregua'] = dict(quem=f['nome'], x=f['x'], r=S['r'], item=L.arma_de(S, f)['item'], von=_von(f)); f.update(sem_arma=True, atv_fora=True, fincou=True, var_mais=T.ACOES - 1); L.diz(S, f"  {f['nome']} FINCA a arma no chão, e as vozes baixam: a até {W.TREGUA['casas']} casas dela, quem entende palavra não fere")
        L._para(S, f, 'a arma está fincada: há tempo para falar, render, trocar, pagar ou ir embora (`arrancar` desfaz)', so_controlado=True); return True
    if k == 'tregua_fim': S['tregua_dita'] = None if S['tregua'].get('ferida') else dict(quem=f['nome'], lado=f['lado'], item=S['tregua']['item']); _tregua_acaba(S, f"{f['nome']} arranca a arma do chão: acabou a conversa"); return True
    if k == 'corta_linha': f.setdefault('cortou', []).append(f.pop('fisga', [''])[0]); L.diz(S, f"  {f['nome']} corta a linha, e já sabe onde ela pega"); return True
    if k == 'parteja': return _parteja(S, f, ac[1])
    return False


def _parteja(S, f, nome):
    import magia
    a = _na_luta(S, nome); w = L.arma_de(S, f)
    if f.get('partejou') == S['r'] or not a or a['estado'] not in ('pe', 'caido') or not _alcanca(S, f, a): L.diz(S, f"  {f['nome']} não alcança {nome} agora" if a else f'  {nome} não está ali'); return True
    f['partejou'] = S['r']; L.diz(S, f"  {f['nome']} acerta {a['nome']} de propósito, e o corte fecha"); ps = magia.pocoes(f, 'antídoto' if a.get('veneno') and a['pv'] > .6 * a['pvmax'] else 'cura') or magia.pocoes(f, 'cura')
    f['recarga'] = w['recarga'] if w['distancia'] else 0; f['fol'] -= w['folego']
    if ps:
        x = f['x']; f['x'] = a['x']
        try: magia.bebe(S, f, ps[0][1], a['nome'])
        finally: f['x'] = x
    elif a['filetes'] or a['sangra']:
        if a['sangra']: a['sangra'] = None
        else: a['filetes'].remove(max(a['filetes'], key=lambda y: y[0]))
        L.diz(S, '    um sangramento estanca')
    else: L.diz(S, '    e nada mais: não havia poção na lâmina')
    return True


def _tregua_acaba(S, porque):
    t = S.pop('tregua'); f = _na_luta(S, t['quem']); L.diz(S, f'  {porque}')
    if f: f.update(sem_arma=False); f.pop('atv_fora', None)


def _tregua_traida(S, a):
    """`a` acaba de ferir: se a trégua está de pé (ou quem a fincou acaba de a desfazer), o primeiro que fere diz de quem é a culpa. Quem fincou, ou um dos dele: a arma não obedece mais àquela mão"""
    t = S.get('tregua'); d = S.pop('tregua_dita', None) if not t else None
    if t: d = dict(quem=t['quem'], lado=(_na_luta(S, t['quem']) or {}).get('lado'), item=t['item']); d = None if t.get('ferida') else d; t['ferida'] = True
    if not d or a['lado'] != d['lado']: return
    f = _na_luta(S, d['quem']); it = S['itens'].get(d['item']) or {}
    if f and not f.get('traiu_tregua'): f['traiu_tregua'] = it.get('id') or it.get('nome') or d['item']; f['tregua_morta'] = True; L.diz(S, f"    a trégua era de {f['nome']}, e foi {'ele' if a is f else a['nome']} quem feriu primeiro: a arma não obedece mais a esta mão")


def _na_tregua(S, f): t = S.get('tregua'); return bool(t and _entende(f) and abs(f['x'] - t['x']) <= W.TREGUA['casas'])


@G.em('luta.recusa')
def _liga_recusa(S, f, ac):
    if S.get('tregua') and _fere_ac(ac) and _na_tregua(S, f): return f"a arma fincada segura a mão de {f['nome']}"
    alvo = ac[1]['nome'] if ac[0] == 'golpe' else ac[2] if ac[0] == 'lanca' and _fere_ac(ac) and len(ac) > 2 and isinstance(ac[2], str) else None
    if not alvo: return None
    p = f.get('pregao')
    if p and S['r'] <= p[1] and alvo != p[0] and (o := _na_luta(S, p[0])) and o['estado'] == 'pe' and o['lado'] != f['lado'] and any(x['nome'] == alvo and x['lado'] != f['lado'] for x in S['L']): return f"{f['nome']} só tem olhos para {p[0]}"
    e = _na_luta(S, alvo)
    if e and _morto_nao_ve(S, f, e): return f"{f['nome']} passa por {e['nome']} como por um dos seus"
    return None


def _morto_nao_ve(S, f, e): return _sem_vida(f) and not f.get('lider') and not f.get('chefe') and not f.get('feiticos') and not e.get('ja_feriu') and bool(_luta_tem(S, e, 'couro-de-defunto'))


@G.em('luta.alvo')
def _liga_alvo(S, f, limpos):
    p = f.get('pregao')
    if p and S['r'] <= p[1]: return next((x for x in limpos if x[0]['nome'] == p[0]), None)
    if _sem_vida(f) and any(_morto_nao_ve(S, f, x[0]) for x in limpos):
        outros = [x for x in limpos if not _morto_nao_ve(S, f, x[0])]; return min(outros, key=lambda x: x[0]['pv'] / x[0]['pvmax']) if outros else None
    return None


@G.em('luta.turno')
def _liga_turno(S, f):
    if f.get('fisga') and S['r'] > f['fisga'][1]: f.pop('fisga')
    t = S.get('tregua')
    if t and f['nome'] != t['quem'] and _na_tregua(S, f) and not f.get('controla') and f['lado'] != (_na_luta(S, t['quem']) or {}).get('lado') and not f['abalado'] and not f.get('acuado'):
        d = _testa(f); cd = W.TREGUA['contra'] + t['von']
        if d >= cd: _tregua_acaba(S, f"{f['nome']} rompe a trégua (Vontade {d} contra {cd})")
        else: L.diz(S, f"  {f['nome']} quer romper a trégua, e não consegue (Vontade {d} contra {cd})")
    _fogueira(S, f, False)


def _fogueira(S, f, usou):
    """o osso de fogueira: enquanto há o que queimar (uma vez por rodada), o feitiço de fogo custa a menos; sem nada, 1 a mais"""
    era = f.pop('fogd', None) or {}; m = dict(f.get('vs_mana') or {})
    for k, d in era.items():
        m[k] = m.get(k, 0) - d
        if not m[k]: m.pop(k)
    if f.get('feiticos') and _luta_tem(S, f, 'osso-de-fogueira'):
        import magia
        le = f.get('lenha_var') or {}; b = min((x for x in le if le[x] > 0), key=lambda x: (queima(x), x), default=None); molhado = 'chuva' in (S.get('tempo') or ()) or (f.get('est') or {}).get('molhado'); d = -1 if not b or molhado else 0 if usou or f.get('fog_r') == S['r'] else 9; q = {}
        for k in f['feiticos']:
            if magia.elem_de(k) == 'fogo' and d: q[k] = d; m[k] = m.get(k, 0) + d
        if q: f['fogd'] = q
    if era or f.get('fogd'): f['vs_mana'] = m


@G.em('luta.vai_lancar', ordem=90)
def _queima_lenha(S, f, k, alvo):
    if (f.get('fogd') or {}).get(k, 0) <= 0: return None
    import magia
    pede = magia.mana_de(k); le = f['lenha_var']; out = {}
    while pede > 0 and any(n > 0 for n in le.values()):      # do que menos vale para o que mais vale, até pagar
        b = min((x for x in le if le[x] > 0), key=lambda x: (queima(x) < pede, queima(x) if queima(x) >= pede else -queima(x), x)); le[b] -= 1; out[b] = out.get(b, 0) + 1; pede -= queima(b)
    q = f.setdefault('queimou', {}); f['fog_r'] = S['r']
    for b, n in out.items(): q[b] = q.get(b, 0) + n
    if pede > 0: f['fogd'][k] -= pede; f['vs_mana'][k] = max(0, magia.mana_de(k) - pede)
    f['mana'] = min(f.get('mana_max') or 99, f['mana'] + 1) if pede <= 0 else f['mana']      # o feitiço nunca custa menos de 1: a lenha paga também esse
    L.diz(S, f"  {f['nome']} queima " + ', '.join(f'{n} de {estado.nome_bem(b)}' for b, n in out.items()) + ' em vez de Mana'); return None


@G.em('luta.lancou')
def _fogueira_depois(S, f, k, alvo):
    if (f.get('fogd') or {}).get(k, 0) < 0: import materiais_defeito as X; X.tirou(S, f, _luta_tem(S, f, 'osso-de-fogueira'), 'mana', 1)      # nada para queimar: o feitiço de fogo custou 1 a mais
    if f.get('fogd'): _fogueira(S, f, True)


@G.em('luta.golpeou')
def _liga_golpeou(S, a, e, w, dano, parte):
    if dano > 0: a['ja_feriu'] = True; _tregua_traida(S, a)
    gv = S.get('gv') or {}; k = w.get('liga_fala')
    if gv.get('crit'): _oposta_gasta(S, a, e, w)
    if not k or dano <= 0 or not _luta_tem(S, a, k): return
    if k == 'bronze-tardio': S.setdefault('ecos', {})[w['item']] = dict(de=a['nome'], x=e['x'], dano=int(dano * W.ECO), arma=w['nome'])
    elif k == 'aço-anzol' and e['estado'] == 'pe' and a['nome'] not in (e.get('cortou') or ()):      # quem já cortou esta linha não se deixa fisgar de novo na mesma luta
        for x in S['L']:
            if (x.get('fisga') or [None])[0] == a['nome']: x.pop('fisga')
        e['fisga'] = [a['nome'], S['r'] + W.FISGA]
    elif k == 'aço-de-neblina' and (not a.get('nevoou') or gv.get('crit')) and 'calor' not in (S.get('tempo') or ()):
        f = getattr(estado.da_etapa('reacoes'), 'nevoa', None)
        if f: a['nevoou'] = True; L.diz(S, f"  a arma de {a['nome']} sua, e a névoa sobe"); f(S, e['x'], 1, 1)


def _oposta_gasta(S, a, e, w):
    """a peça de duas caras paga cada crítico, dado ou levado, com 1 de durabilidade a mais"""
    import materiais_defeito as X
    if w.get('item') in S['itens'] and S['itens'][w['item']].get('liga') == 'casa-oposta': it = S['itens'][w['item']]; d = it['dur'][0]; L._gasta(S, a, w, 1); X.tirou(S, a, w['item'], 'dur', d - it['dur'][0])
    for x in {p.get('item') for p in (e.get('fontes') or ()) if isinstance(p.get('item'), str)}:
        it = S['itens'].get(x) or {}
        if it.get('liga') == 'casa-oposta' and it.get('tipo') in ('armadura', 'escudo') and it['dur'][0] > 1: it['dur'][0] -= 1; X.tirou(S, e, x, 'dur', 1)


@G.em('luta.feiticou')
def _feiticou(S, a, e, dano, k, elemento):
    if dano > 0 and a is not e: a['ja_feriu'] = True; _tregua_traida(S, a)


@G.em('luta.rodada')
def _ecos(S):
    for c, x in list((S.pop('ecos', None) or {}).items()):
        for e in [o for o in L.de_pe(S) if o['x'] == x['x']]:
            pv = e['pv']; _machuca(S, e, x['dano'], x['de'], f"o som do golpe de {x['de']} chega agora, e fere {e['nome']}")
            if e['nome'] == x['de']: import materiais_defeito as X; X.tirou(S, e, c, 'pv', pv - e['pv'], dito=True)
    L._fim(S)


@G.em('luta.pisou')
def _anzol_leva(S, f, de):
    z = f.get('fisga')
    if not z or f.get('_puxando'): return False
    a = _na_luta(S, z[0])
    if not a or a['estado'] != 'pe' or not _luta_tem(S, a, 'aço-anzol') or L._nao_anda(S, a) or a['chao']: return False
    por_si = S.get('anda') == f['nome']; maior = f.get('ocupa', 1) > a.get('ocupa', 1)
    if por_si and not maior and (S['ordens'].get(a['nome']) or {}).get('acao') in ('recuar', 'segurar'): return False      # quem segura ou recua larga a linha correr
    d = L.dist(a, f) - 1
    if d <= 0: return False
    import habilidade
    a['_puxando'] = True
    try: q = habilidade._desliza(S, a, 1 if f['x'] > a['x'] else -1, d, '')
    finally: a.pop('_puxando')
    if q: L.diz(S, f"  a linha estica, e {a['nome']} vai junto ({q} casa{'s' if q > 1 else ''})")
    return False


@G.em('luta.cura')
def _defunto_cura(g, S, e, de, tipo, k):
    if tipo != 'magia' or not de or not _luta_tem(S, e, 'couro-de-defunto'): return g
    import magia
    if magia.trad_de(de, k) != 'fé': return g
    import materiais_defeito as X; v = int(g * W.DEFUNTO_FE); X.tirou(S, e, _luta_tem(S, e, 'couro-de-defunto'), 'cura', int(g) - v); return v


@G.em('luta.linha')
def _liga_linha(S, f):
    L_ = [f"na mão, {f['var_materia']}"] if f.get('var_materia') else []
    if f.get('fisga') and S['r'] <= f['fisga'][1]: L_.append(f"fisgado por {f['fisga'][0]} (`cortar a linha`: 1 ação)")
    if f.get('pregao') and S['r'] <= f['pregao'][1]: L_.append(f"só ataca {f['pregao'][0]}")
    if (S.get('tregua') or {}).get('quem') == f['nome']: L_.append('fincou a arma')
    return L_


@G.em('luta.lugar')
def _liga_lugar(S):
    L_ = [f"trégua a até {W.TREGUA['casas']} casas da casa {S['tregua']['x']}"] if S.get('tregua') else []
    return L_ + [f"na casa {x['x']} o som ainda vai chegar" for x in (S.get('ecos') or {}).values()]


@G.em('luta.opcoes')
def _liga_opcoes(S, f):
    L_ = []; o = lambda k, nome, ordem, faz, preco, pode=True, pq='': L_.append(dict(k=k, nome=nome, ordem=ordem, faz=faz, preco=preco, pode=pode, porque=pq))
    if _luta_tem(S, f, 'latão-de-pregoeiro'): o('pregoar', 'Bater no latão', 'pregoar', 'quem está a até 2 casas e ouve só pode atacar você até o fim da rodada que vem', '1 ação, uma vez por luta', not f.get('pregoou'), 'já bateu nesta luta')
    if _luta_tem(S, f, 'aço-de-trégua') and not f.get('tregua_morta'): o('fincar', 'Fincar a arma', 'fincar', 'a até 6 casas ninguém que entende palavra fere, nem você', 'o turno todo, e a arma da mão', not S.get('tregua'), 'já está fincada')
    if (S.get('tregua') or {}).get('quem') == f['nome']: o('arrancar', 'Arrancar a arma', 'arrancar', 'acaba a trégua', '1 ação')
    if _luta_tem(S, f, 'amieiro-de-parteira'): o('partejar', 'Acertar um dos seus', 'partejar NOME', 'a poção que está na lâmina entra nele inteira; sem poção, estanca um sangramento', '1 ação, uma vez por rodada', f.get('partejou') != S['r'], 'já nesta rodada')
    if f.get('fisga') and S['r'] <= f['fisga'][1]: o('cortar', 'Cortar a linha', 'cortar a linha', 'ninguém mais vai junto com você', '1 ação')
    return L_


@G.em('luta.volta')
def _liga_volta(E, S, f, pid, ja):
    """o que a luta deixa no mundo: a lenha queimada, o barulho do latão, a arma que não obedece mais"""
    ef = [['pessoa', pid, 'carga.' + b, 'soma', -min(n, _carga(E['gente'][pid], b))] for b, n in (f.get('queimou') or {}).items() if _carga(E['gente'][pid], b)]
    if f.get('pregoou'):
        lid = estado.onde(E, pid); l = E['lugares'].get(lid) or {}; m = l.get('masmorra')
        if m: ef.append(['lugar', m, 'alarme', 'poe', (E['lugares'][m].get('alarme') or 0) + 1])
        elif l.get('tipo') == 'ermo': ef.append(_poe(f'barulho/{lid}', estado.agora(E)))
    if f.get('traiu_tregua') in E['itens']['itens']: ef.append(_poe(f"peca/{f['traiu_tregua']}.tregua_morta", pid))
    if f['estado'] == 'morto' and (a := _na_luta(S, f.get('agressor') or '')): ef.append(_poe(f'morte/{pid}', dict(por=a.get('id') if a.get('id') in E['gente'] else None, nome=a['nome'], dia=_dia(E))))      # quem o matou: é o que o osso de responso lê
    return ef


@G.em('coleta.chance')
def _semente_pesa(E, p, lid, b):
    if not str(b).startswith('metal:'): return 0
    ls = [it for it in E['itens']['itens'].values() if it.get('liga') == 'ferro-semente']
    return W.COVA['coleta'] if any(it.get('dono') in E['gente'] and E['gente'][it['dono']] is p and it.get('liga') == 'ferro-semente' and it['tipo'] == 'ferramenta' and it['dur'][0] > 0 for it in ls) else 0


# ---------- a linha de comando (os verbos das ligas; os outros também respondem por materiais.py) ----------
@G.na_tela
def main(a):
    import materiais      # quem carrega a área é o principal; aqui só se fala
    if not a or a[0] not in COMANDOS: print(__doc__ + '\n\nOs verbos: ' + ' · '.join(COMANDOS)); return
    op = dict(x.split('=', 1) for x in a if '=' in x); pos = [x for x in a if '=' not in x]; E = estado.carrega(); G.carrega(); pid = estado.pessoa_dita(E, op.get('quem')); out = comando(E, pid, pos[0], pos[1:], op); estado.grava(E); print(out)


if __name__ == '__main__':
    import materiais_mundo as _eu; _eu.main(sys.argv[1:])      # o quadro dos ganchos é o do módulo importado
