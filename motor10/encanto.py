#!/usr/bin/env python3
"""encanto.py — MOTOR 10: O ENCANTO (etapa da magia, capítulo 12). Os números moram no tabelas_magia_mundo.py; a obra é a do oficio.py.

  O OFÍCIO DO ENCANTO trabalha na MESA DE RUNAS do lugar (o campo `runas`, 0 a 4), com a maestria de encanto (sobe pela tabela da forja: 50, 150, 375, 1.000).
  FAZ O FOCO E O AMULETO como a forja faz a adaga: a matéria da peça (a varinha, 2 de madeira e 1 de osso; o cajado, 4 e 1; o símbolo, 3 de metal; o talismã, 2 de osso
    e 1 de couro; o amuleto, 1 de osso; do Épico para cima, matéria Rara e um NÚCLEO; no mundo da variedade, um núcleo OU matéria de nome da categoria, materia=NOME), 3^k blocos pesados e o teste da forja (falhar por pouco: uma categoria abaixo; por 5
    ou mais, a matéria some).
  GRAVA UM FEITIÇO numa arma, armadura ou escudo: quem grava sabe o feitiço (ou tem ao lado quem sabe); a ESSÊNCIA da categoria da peça (até o Raro, 4 de osso e 2 de erva;
    do Épico para cima, um núcleo, nucleo=ID; no mundo da variedade, ou 1 de matéria de nome da categoria, nucleo=NOME); um terço dos blocos da forja (Comum e Incomum 1, Raro 3, Épico 9); e o teste da forja contra 28 + 6 por categoria da peça.
    Falhou por 1 a 4: grava um grau abaixo. Por 5 ou mais: a essência some (o núcleo também) e a peça perde 5 de durabilidade. POR 10 OU MAIS A PEÇA SAI MALDITA
    (é de onde vêm as peças malditas do mundo): quem a puser em uso pega a maldição, e ela só quebra devolvendo a peça à mesa de runas onde se gravou.
  Uma peça leva um encanto; do Único para cima, dois. Na luta, o dono solta o feitiço uma vez (a peça vale foco um degrau abaixo) e ela volta a carregar 1 bloco depois.

Uso (o personagem do jogador, ou quem=ID):
  python3 encanto.py ver                                       a mesa de runas daqui, a sua mão, as obras abertas
  python3 encanto.py pede foco FORMA CATEGORIA | amuleto CATEGORIA       o que a peça pede e a chance, sem abrir nada
      (no mundo da variedade, no `pede` e no `fazer`: materia=NOME [trato=a|b|meu] · nucleo=ID [assenta=no-fogo|frio|na-mao] [com=PESSOA] · reforca=ITEM [troca=materia|nucleo]. Da Épica à Lendária, uma das duas abre a obra)
  python3 encanto.py fazer foco FORMA CATEGORIA ["Nome"] [blocos=N] [nucleo=ID] [materia=NOME] [reforca=ITEM, o foco que cresce com o dono] · fazer amuleto CATEGORIA ["Nome"] ...
  python3 encanto.py gravar ITEM FEITICO [para=DONO] [com=QUEM_SABE] [blocos=N] [nucleo=ID, ou o NOME da matéria]    grava um feitiço numa peça (sua, ou de quem está aqui); com `conta` no fim, só mostra o que pede e a chance
  python3 encanto.py pedra FEITICO CATEGORIA [conta] [com=QUEM_SABE] [blocos=N] [fogo=brando|alto]      (a bancada inteira) a PEDRA DE FEITIÇO: grava o feitiço em pedras de gastar (duas do grau 1, uma do 2 e do 3); `conta` só mostra o que pede e a chance
  python3 encanto.py runa ITEM EFEITO [conta] [nucleo=ID, ou o NOME da matéria: da Épica para cima]                (o turno 77) a RUNA DE OFÍCIO: um efeito de ferramenta a mais na ferramenta própria, fora do teto (uma por ferramenta); `conta` só mostra a chance
  python3 encanto.py continua [OBRA] [blocos=N] · python3 encanto.py larga OBRA
  python3 encanto.py jornal N                                  N blocos a serviço da mesa de runas do lugar (o salário da sua mão, até a jornada)
  (só quem tem a única: `unica.py ver quem=ID`) gravar ... remendo | tinta | jura="a palavra" · arranca de=PEÇA para=PEÇA · verniz ITEM FEITICO · brota ITEM FEITICO · retoca ITEM · penhora OBRA (a que falhou)
  python3 encanto.py quebra ITEM "como foi"                    o Mestre registra que o dono quebrou a palavra gravada na peça (a runa se apaga)
  python3 encanto.py runas NIVEL|nada "como foi"               o Mestre registra a mesa de runas do lugar (0 a 4)
FORMA: varinha cajado símbolo talismã · CATEGORIA: Comum Incomum Raro Épico Único Lendário
"""
import sys
import tabelas as T
import tabelas_mundo as M
import tabelas_oficio as O
import tabelas_magia_mundo as W
import estado, ato, teste, talento, oficio
import ganchos as G      # (variedade)
from itens import rotulo

FEM = oficio.FEM
tantos = estado.tantos
def _nf(f): return T.nome_feitico(f)


def essencia(cat):
    """a essência de gravar numa peça desta categoria: {chave: quanto} até o Raro; do Épico para cima, nada (vai um núcleo)"""
    return {} if O.pede_nucleo(cat) else {M.materia(k, cat): n for k, n in W.ESSENCIA.items()}


def _quem_sabe(E, pid, f, com):
    """quem sabe o feitiço para a gravação: quem grava, ou quem está ao lado dele (com=). Devolve o id."""
    p = E['gente'][pid]
    if f in (p.get('feiticos') or []): return pid
    if com:
        q = E['gente'].get(com) or sys.exit(f'não há a pessoa "{com}"')
        if q['estado'] != 'vivo' or q['lugar'] != p['lugar'] or estado.fora(E, com): sys.exit(f"{q['nome']} não está aqui")
        if f not in (q.get('feiticos') or []): sys.exit(f"{q['nome']} não sabe {_nf(f)}")
        return com
    sys.exit(f"{p['nome']} não sabe {_nf(f)}: grave com quem saiba ao lado (com=PESSOA)")


def gravar(E, pid, iid, f, para=None, com=None, blocos=None, nucleo=None, un=None, so_conta=False):
    """abre a gravação (a essência sai da carga e entra na obra) e trabalha `blocos` blocos (None: até fechar). Com so_conta, só diz o que pede e a chance (a equipe, catálogo): nada se abre"""
    import magia_mundo
    if f not in T.FEITICOS: sys.exit(f'feitiço desconhecido: "{f}" (os que há: {T.os_que_ha()})')
    if T.FEITICOS[f]['grau'] >= 5: sys.exit(f'{_nf(f)} é de grau 5: o grau 5 não se grava em peça (o preço não se dispensa)')      # (fase 5b)
    if __import__('elementos_var').calado(E, pid, f): sys.exit(f'feitiço desconhecido: "{f}" (os que há: {T.os_que_ha()})')      # (variedade)
    if T.FEITICOS[f].get('var'): sys.exit(f'{_nf(f)} não se prende em ferro: pede quem o diga, na hora')      # (variedade) sem Mana e sem boca, o feitiço de situação seria outro
    if f in T.TRUQUES: sys.exit(f'{_nf(f)} é truque da casa: não se grava em peça (a luta não o usa)')      # (a etapa do Dia 310)
    if T.FEITICOS[f].get('perda') == 'caro': sys.exit(f'{_nf(f)} tem o preço na Mana, e a peça não gasta Mana: o feitiço do seu jeito com a perda "caro" não se grava')      # (a conferência) gravado, ficava só com o ganho
    p = oficio._vivo(E, pid); lid = p['lugar']
    if oficio.banca(E, lid, 'encanto') is None: sys.exit(f"{E['lugares'][lid]['nome']} não tem mesa de runas: não se grava aqui")
    it = E['itens']['itens'].get(iid) or sys.exit(f'não há o item "{iid}" no Livro de Itens')
    dono = it.get('dono')
    if dono != pid and dono != para: sys.exit(f"{it['nome']} não é de {p['nome']}" + (f" (é de {E['gente'][dono]['nome']}: grave com para={dono}, com o dono aqui)" if dono in E['gente'] else ''))
    if dono != pid:
        q = E['gente'][dono]
        if q['estado'] != 'vivo' or q['lugar'] != lid or estado.fora(E, dono): sys.exit(f"{q['nome']} não está aqui com a peça")
    if __import__('tabelas_vestes_coro').sem_efeito(it): sys.exit(f"{it['nome']} vai por cima: não leva efeito nem encanto")      # (variedade)
    if it['tipo'] not in estado.COM_ENCANTO: sys.exit(f"{it['nome']} não leva encanto (só arma, armadura e escudo: o foco e o amuleto já são magia)")
    if it['dur'][0] <= 0: sys.exit(f"{it['nome']} está quebrada: conserte antes")
    if len(it.get('encantos') or []) >= M.encantos_max(it['cat']): sys.exit(f"{it['nome']} já tem os encantos que cabem numa peça {T.CATS[it['cat']]} ({M.encantos_max(it['cat'])})")
    if x_ := __import__('forja_alta').ocupada_nao(E, iid): sys.exit(x_)      # (variedade) uma peça, uma obra; e a que está com outro, nenhuma
    if any(o.get('item') == iid for o in E['itens'].get('obras', {}).values()): sys.exit(f"{it['nome']} já está numa obra aberta")
    import unica_gente; dq = unica_gente.decalcado(p, f)     # (a etapa 310, a parte 10) o Decalque: a mão segue o traço, e ninguém precisa saber o feitiço
    sabe = pid if dq else _quem_sabe(E, pid, f, com); s = E['gente'][sabe]; grau = dq['grau'] if dq else min(4, magia_mundo.mao(s, magia_mundo.trad_de(s, f)) // 2); cat = it['cat']
    import unica_oficio; mat, pede = unica_oficio.gravacao(E, pid, grau, essencia(cat), W.blocos_gravar(cat))      # (a etapa 310, a parte 10) as únicas
    A = unica_oficio.abre_teste(E, pid, un, dict(tipo='gravar', it=it, cat=cat, dono=dono, f=f, grau=grau, mat=dict(mat), pede=pede))      # as ditas nesta gravação (remendo, tinta, jura)
    if A: mat, pede = A['mat'], A['pede']
    mat, pede = unica_gente.gravacao(E, pid, f, mat, pede)  # a Pedra que Lembra
    if so_conta: import catalogo; q_ = catalogo.conta_gravar(E, pid, it, f, grau, mat, pede, A, dq); q_['texto'] += __import__('elementos_var').grava_diz(E, pid, f, grau); return q_      # (a equipe, catálogo) a chance antes do dado (`gravar ITEM FEITICO conta`)
    carga = p.get('carga', {}); falta = {k: n - carga.get(k, 0) for k, n in mat.items() if carga.get(k, 0) < n}
    if falta: sys.exit(f"falta essência para gravar: {', '.join(f'{n} de {estado.nome_bem(k)}' for k, n in falta.items())} (pede {', '.join(f'{n} de {estado.nome_bem(k)}' for k, n in mat.items())})")
    nid, alta_ = __import__('forja_alta').essencia_alta(E, pid, cat, nucleo) if O.pede_nucleo(cat) else (None, {})      # (variedade) um núcleo, ou 1 de matéria de nome da categoria
    if alta_: mat = {k: mat.get(k, 0) + alta_.get(k, 0) for k in {**mat, **alta_}}      # (variedade) a matéria de nome entra na matéria da obra
    nome = f"a gravação de {_nf(f)} em {it['nome']}"
    reg = dict(quem=pid, lugar=lid, tipo='gravar', oficio='encanto', item=iid, para=dono, feitico=f, grau=grau, sabe=sabe, cat=cat, blocos=0, pede=pede, materia=mat, nucleo=nid, nome=nome, **(dict(un=A['un']) if A else {}), **({'decalque': dq['soma']} if dq else {}))
    if nao := G.primeiro('obra.recusa', E, pid, reg): sys.exit(nao)      # (variedade) antes de a essência sair da carga
    ef = [['pessoa', pid, 'carga.' + k, 'soma', -n] for k, n in mat.items()] + (A['ef'] if A else []) + [['obra', 'abre', reg]] + unica_gente.leva()
    estado.aplica(E, 'encantar', ef, onde=lid, quem=[pid], texto=f"{p['nome']} abre {nome}")
    oid = f"o{E['itens']['oseq']:04d}"
    R = oficio.continua(E, pid, oid, __import__('forja_alta').abre_parada(E, E['itens']['obras'][oid], blocos))      # (variedade)
    R['texto'] = f"Obra {oid} aberta: {nome} (grau {grau}, de quem sabe o feitiço)." + (f" Entrou a essência: {', '.join(f'{n} de {estado.nome_bem(k)}' for k, n in mat.items())}." if mat else f" Entrou o núcleo {nid}." if nid else '') + (A['diz'].replace('; ', ' Com ', 1) + '.' if A else '') + '\n' + R['texto']
    return R


def conta_runa(E, pid, cat, lid):
    """a conta da runa de ofício, com as quatro saídas: (a conta, passa, falha sem estrago, perde durabilidade, maldita). A MESMA no `conta` e ao abrir"""
    import catalogo
    k = oficio.conta(E, pid, cat, 'encanto', lid); n4 = k.get('d4', 0); catalogo.folga_na_conta(E['gente'][pid], k, 'traco_fiel')      # (a equipe, catálogo)
    passa = oficio.chance_de(k['contra'] - k['soma'] - k.get('folga', 0), n4); estraga = 1 - oficio.chance_de(k['contra'] - k['soma'] - (W.ESTRAGO - 1), n4); maldita = 1 - oficio.chance_de(k['contra'] - k['soma'] - (W.MALDITA_FALHA - 1), n4)
    return k, passa, 1 - passa - estraga, estraga - maldita, maldita


def risco(E, pid, o):      # (variedade)
    """(variedade) a chance da gravação ou da runa aberta, hoje: a mesma conta do `conta`"""
    import catalogo
    d = catalogo.estrago(E['gente'][pid], W.ESTRAGO)
    if o.get('runa'):
        _, passa, sem, dur, mal = conta_runa(E, pid, o['cat'], o['lugar'])
        return f"passa {oficio._pct(passa)} · falha sem estrago {oficio._pct(sem)} · falha e a peça perde {d} de durabilidade {oficio._pct(dur)} · falha e a peça sai MALDITA" + (f" e perde {d} de durabilidade" if d else '') + f" {oficio._pct(mal)}"
    k, mal = catalogo.conta_da_gravacao(E, pid, o['cat'], o.get('un'), o.get('decalque'), o['lugar'])
    return f"pega {oficio._pct(k['acerta'])} · sai um grau abaixo {oficio._pct(k['pouco'])} · se perde {oficio._pct(k['perde'])}" + (f", e a peça perde {d} de durabilidade" if d else '') + f"; dentro disso, falhar por {W.MALDITA_FALHA} ou mais ({oficio._pct(mal)}) a deixa MALDITA"


def runa(E, pid, iid, chave, blocos=None, so_conta=False, nucleo=None):
    """(o turno 77, o pedido do jogador) A RUNA DE OFÍCIO: a mesa de runas grava na FERRAMENTA própria um efeito de ferramenta a mais, da força que a categoria dela abre,
    fora do teto de efeitos (uma por ferramenta). Não pede feitiço: é a mão de encanto de quem grava. A essência e os blocos da gravação; o teste da gravação.
    Falhou: a essência some; por 5 ou mais, a peça perde 5 de durabilidade; por 10 ou mais, sai MALDITA."""
    p = oficio._vivo(E, pid); lid = p['lugar']; L = E['itens']['itens']
    if oficio.banca(E, lid, 'encanto') is None: sys.exit(f"{E['lugares'][lid]['nome']} não tem mesa de runas: não se grava aqui")
    it = L.get(iid) or sys.exit(f'não há o item "{iid}" no Livro de Itens')
    if it.get('dono') != pid: sys.exit(f"{it['nome']} não é de {p['nome']}")
    if it['tipo'] != 'ferramenta': sys.exit(f"a runa de ofício é de ferramenta (a arma, a armadura e o escudo levam feitiço: `encanto.py gravar`)")
    if it['dur'][0] <= 0: sys.exit(f"{it['nome']} está quebrada: conserte antes")
    if any(e.get('runa') for e in it.get('efeitos') or []): sys.exit(f"{it['nome']} já leva a runa de ofício (uma por ferramenta)")
    if chave not in O.FERRAMENTA_EFEITOS: sys.exit(f'efeito de ferramenta desconhecido: "{chave}" (os que há: {", ".join(O.FERRAMENTA_EFEITOS)})')
    if any(e.get('chave') == chave for e in it.get('efeitos') or []): sys.exit(f"{it['nome']} já tem {chave}: a runa grava um efeito que ela não tem")
    x = estado._efeito_erro(it, {'chave': chave, 'runa': True}, novo=True)
    if x: sys.exit(f"a runa não pega em {it['nome']}: {x}")
    if x_ := __import__('forja_alta').ocupada_nao(E, iid): sys.exit(x_)      # (variedade) uma peça, uma obra; e a que está com outro, nenhuma
    if any(o.get('item') == iid for o in E['itens'].get('obras', {}).values()): sys.exit(f"{it['nome']} já está numa obra aberta")
    cat = it['cat']; mat = essencia(cat); import catalogo; k, passa, sem_, dur_, maldita = conta_runa(E, pid, cat, lid); soma = k['soma']
    ess_ = ', '.join(f'{n} de {estado.nome_bem(kk)}' for kk, n in mat.items()) or (__import__('forja_alta').essencia_diz(E, cat) if G.vale(E) else '')      # (variedade) da Épica para cima, as duas portas
    conta_txt = (f"a runa de ofício ({chave}) em {it['nome']}: {estado.tantos(W.blocos_gravar(cat), 'bloco')} na mesa de runas; a essência: {ess_}; "
                 f"o teste: 2d20 + {soma} (maestria {k['maestria']}, Afinidade {k['afinidade']}, runas {k['oficina']}, preparo {k['preparo']}{oficio._diz_resto(k, ', ')}) contra {k['contra']} · passa {oficio._pct(passa)} · "
                 f"falha sem estrago {oficio._pct(sem_)} · perde {catalogo.estrago(p, W.ESTRAGO)} de durabilidade {oficio._pct(dur_)} · MALDITA {oficio._pct(maldita)}")
    if G.vale(E) and (d_ := catalogo.estrago(p, W.ESTRAGO)): conta_txt = conta_txt.replace(f'MALDITA {oficio._pct(maldita)}', f'sai MALDITA e perde {d_} de durabilidade {oficio._pct(maldita)}')      # (variedade)
    if so_conta: return dict(texto=conta_txt)
    carga = p.get('carga', {}); falta = {kk: n - carga.get(kk, 0) for kk, n in mat.items() if carga.get(kk, 0) < n}
    if falta: sys.exit(f"falta essência para a runa: {', '.join(f'{n} de {estado.nome_bem(kk)}' for kk, n in falta.items())}")
    nid, alta_ = __import__('forja_alta').essencia_alta(E, pid, cat, nucleo) if G.vale(E) and O.pede_nucleo(cat) else (None, {}); mat = {**mat, **alta_}      # (variedade) um núcleo, ou 1 de matéria de nome da categoria: nenhuma runa sai de graça
    if nucleo and G.vale(E) and not O.pede_nucleo(cat): sys.exit(f'a runa em peça {FEM[cat]} não leva núcleo nem matéria de nome (só da {FEM[M.MATERIA_ATE + 1]} para cima). Nada mudou.')      # (variedade)
    nome = f"a runa de ofício ({chave}) em {it['nome']}"
    reg = dict(quem=pid, lugar=lid, tipo='gravar', oficio='encanto', item=iid, para=pid, runa=chave, cat=cat, blocos=0, pede=W.blocos_gravar(cat), materia=mat, nucleo=nid, nome=nome)      # (variedade) nid
    if nao := G.primeiro('obra.recusa', E, pid, reg): sys.exit(nao)      # (variedade)
    estado.aplica(E, 'encantar', [['pessoa', pid, 'carga.' + kk, 'soma', -n] for kk, n in mat.items()] + [['obra', 'abre', reg]], onde=lid, quem=[pid], texto=f"{p['nome']} abre {nome}")
    oid = f"o{E['itens']['oseq']:04d}"
    R = oficio.continua(E, pid, oid, __import__('forja_alta').abre_parada(E, E['itens']['obras'][oid], blocos))      # (variedade)
    R['texto'] = f"Obra {oid} aberta: {nome}." + (f" Entrou {', '.join([f'{n} de {estado.nome_bem(kk)}' for kk, n in mat.items()] + ([L[nid]['nome']] if nid else []))}." if G.vale(E) else '') + '\n' + R['texto']      # (variedade)
    return R


def _remata_runa(E, o):
    oid = o['id']; pid = o['quem']; p = E['gente'][pid]; cat = o['cat']; lid = o['lugar']; L = E['itens']['itens']; iid = o['item']; dia = E['relogio']['dia']; ch = o['runa']
    it = L.get(iid)
    if not it or it.get('dono') != pid: sys.exit(f"a peça da obra {oid} mudou de mão ou saiu do Livro: a runa não fecha (largue-a com `larga`)")
    nid = o.get('nucleo')      # (variedade)
    if nid and nid not in L: sys.exit(f'o núcleo da obra {oid} não está mais no Livro de Itens: a runa não fecha (largue-a com `larga`)')      # (variedade)
    k = oficio.conta(E, pid, cat, 'encanto', lid)
    r = teste.rola(E, o['nome'], 'Afinidade', k['contra'], mais=k['mais'], quem=pid, **oficio._bonus_lei(p, k), **({'dom': k['oculto']} if k['oculto'] else {}))
    margem = r['total'] - r['contra']; oficio._faixa_do_dom(r, k, margem); ef = []; fr_n = ''
    import catalogo; tf = catalogo.traco(p, margem)      # (a equipe, catálogo) o Traço Fiel: a runa que errou por pouco pega
    if margem >= 0 or tf:
        ef.append(['item', iid, 'efeito', 'junta', {'chave': ch, 'runa': True}])
        ef.append(['item', iid, 'historia', 'junta', f"Dia {dia}: {p['nome']} gravou nela a runa de ofício ({ch}) {estado.em(E, lid)}"])
        import nivel
        xp = nivel.feito(E, pid, [nivel.nivel_obra(cat, primeira=nivel.primeira_obra(p, cat))], 'encanto', 'a gravação', ja=ef); ef += xp; fr_n = nivel.frase(E, pid, xp)
        if nivel.primeira_obra(p, cat): ef.append(['pessoa', pid, 'marca.primeiras', 'poe', sorted(set(((p.get('marca') or {}).get('primeiras') or []) + [cat]))])
        fim = 'acertou'; txt = f"{p['nome']} grava a runa de ofício ({ch}) em {it['nome']} ({teste.total_visto(r)} contra {r['contra']}): o efeito fica, fora do teto" + (catalogo.traco_diz(margem) if tf else '')
    else:
        fim = 'perdeu'; txt = f"a runa de ofício ({ch}) falha ({teste.total_visto(r)} contra {r['contra']}): some a essência" + (f" ({', '.join([f'{n} de {estado.nome_bem(b)}' for b, n in (o.get('materia') or {}).items()] + ([L[nid]['nome']] if nid else []))})" if G.vale(E) and (o.get('materia') or nid) else '')      # (variedade)
        if margem <= -W.ESTRAGO:
            import dons, tabelas_dons as TD
            estrago = max(0, W.ESTRAGO - (TD.RUNA_PACIENTE if dons.tem_vicio(p, 'runa_paciente') else 0))
            estrago = catalogo.estrago(p, estrago)      # (a equipe, catálogo) 
            if G.vale(E): estrago = min(estrago, it['dur'][0])      # (variedade)
            if estrago: ef.append(['item', iid, 'dur', 'soma', -min(estrago, it['dur'][0])]); txt += f", e {it['nome']} perde {estrago} de durabilidade"
        if margem <= -W.MALDITA_FALHA:
            rr = estado.sorte(E, f'encanto|maldita|{iid}'); tipo = rr.choice(M.MALDICAO_TIPOS)
            ja_ = oficio.G.vale(E) and it.get('maldita')      # (variedade) a maldição que a peça já tinha segue: outra não toma o lugar dela
            if not ja_: ef.append(['item', iid, 'maldita', 'poe', dict(nome=W.NOMES[tipo], cat=cat, tipo=tipo, condicao=dict(tipo='devolver', item=iid, onde=lid))])
            fim = 'maldita'
            txt += f". FALHOU POR {-margem}: a peça já era maldita, e segue com a maldição que tinha" if ja_ else f". FALHOU POR {-margem}: a peça sai MALDITA (quem a puser em uso pega a maldição; quebra devolvendo-a {estado.em(E, lid)})"
    if nid: ef.append(['item', nid, 'some'])      # (variedade)
    ef.append(['obra', oid, 'fecha'])
    if talento.decidiu(r): ef += talento.mostra(E, pid)
    estado.aplica(E, 'encantar', ef, onde=lid, quem=[pid], texto=txt)
    catalogo.gravou(E, pid, r, fim == 'acertou')      # (a equipe, catálogo) a marca do Traço Fiel
    gr = oficio.sobe(E, pid, 'encanto')
    out = oficio._cola(teste.diz(E, r) + f"\n  (o +{k['mais']}: maestria {k['maestria']}, runas {k['oficina']}, preparo {k['preparo']}{oficio._diz_resto(k, ', ')})\n" + txt[0].upper() + txt[1:] + '.', oficio._diz_dom(E, pid, r), gr) + (f"\n{fr_n}" if fr_n else '')
    return dict(obra=oid, fim=fim, item=iid, rolagem=r, texto=out)


encantar = gravar                                           # o nome que o contrato dá (projeto/ETAPA_MAGIA.md, seção 12)


def remata(E, o, fecha=False):
    """os blocos da gravação fecharam: sai o teste (o da forja, com a mão de encanto), e a obra fecha (oficio.remata chama isto)"""
    if o.get('runa'): return _remata_runa(E, o)            # (o turno 77) a runa de ofício
    oid = o['id']; pid = o['quem']; p = E['gente'][pid]; cat = o['cat']; lid = o['lugar']; nid = o.get('nucleo'); L = E['itens']['itens']; iid = o['item']; dia = E['relogio']['dia']
    it = L.get(iid)
    if not it or it.get('dono') != o.get('para'): sys.exit(f"a peça da obra {oid} mudou de mão ou saiu do Livro: a gravação não fecha (largue-a com `larga`)")
    if nid and nid not in L: sys.exit(f'o núcleo da obra {oid} não está mais no Livro de Itens: a gravação não fecha (largue-a com `larga`)')
    k = oficio.conta(E, pid, cat, 'encanto', lid)
    import unica_oficio; unica_oficio.soma_dita(E, o, k)      # (a etapa 310, a parte 10) o que as únicas ditas somam
    k['mais'] += o.get('decalque') or 0                     # (a etapa 310, a parte 10) o Decalque da Firmada em diante
    r = unica_oficio.rola_teste(E, o, k, lambda: teste.rola(E, o['nome'], 'Afinidade', k['contra'], mais=k['mais'], quem=pid, **oficio._bonus_lei(p, k), **({'dom': k['oculto']} if k['oculto'] else {})), fecha)
    if r is None: return dict(obra=oid, fim=None, item=None, rolagem=E['itens']['obras'][oid]['dados'], rubra=True, texto=unica_oficio.mesa_falhou(E, E['itens']['obras'][oid]))      # falhou, e quem grava ainda tem o que tentar
    margem = r['total'] - r['contra']; oficio._faixa_do_dom(r, k, margem); ef = []; f = o['feitico']; fr_n = ''
    import catalogo; tf = catalogo.traco(p, margem)      # (a equipe, catálogo) o Traço Fiel: a gravação que errou por pouco sai inteira
    if margem > -O.POR_POUCO:
        g = o['grau'] if margem >= 0 or tf else max(0, o['grau'] - 1)
        ef.append(['item', iid, 'encanto', 'grava', dict(feitico=f, grau=g, feito_por=pid, dia=dia)])
        ef.append(['item', iid, 'historia', 'junta', f"Dia {dia}: {p['nome']} gravou {_nf(f)} nela {estado.em(E, lid)}"])
        for grau, quer in sorted(O.FEITO_OBRA.items()):
            if cat >= quer and (p.get('marca') or {}).get('feito_encanto', 0) < grau: ef.append(['pessoa', pid, 'marca.feito_encanto', 'poe', grau])
        fim = 'acertou' if margem >= 0 or tf else 'abaixo'
        import nivel                                        # (a parte 2, fase 3) a gravação é obra: a experiência pela categoria da peça
        xp = nivel.feito(E, pid, [nivel.nivel_obra(cat, primeira=nivel.primeira_obra(p, cat))], 'encanto', 'a gravação', ja=ef); ef += xp
        fr_n = nivel.frase(E, pid, xp)                      # (o conserto da fase 3) a frase da subida e do dom que acordou
        if nivel.primeira_obra(p, cat): ef.append(['pessoa', pid, 'marca.primeiras', 'poe', sorted(set(((p.get('marca') or {}).get('primeiras') or []) + [cat]))])
        txt = f"{p['nome']} grava {_nf(f)} em {it['nome']} ({teste.total_visto(r)} contra {r['contra']})" + ('' if margem >= 0 else catalogo.traco_diz(margem) if tf else f": erra por pouco, e o encanto sai um grau abaixo (grau {g})")
    else:
        import dons, tabelas_dons as TD
        po = unica_oficio.poupa(o); estrago = 0 if po else max(0, W.ESTRAGO - (TD.RUNA_PACIENTE if dons.tem_vicio(p, 'runa_paciente') else 0))      # (fase 3) a runa paciente (o vício do encanto): o encanto falho tira 5 a menos
        estrago = catalogo.estrago(p, estrago)      # (a equipe, catálogo) o Traço Fiel: a que se perde estraga menos a peça
        if G.vale(E): estrago = min(estrago, it['dur'][0])      # (variedade) o texto diz a perda que houve
        if estrago: ef.append(['item', iid, 'dur', 'soma', -estrago])
        fim = 'perdeu'
        txt = f"a gravação de {_nf(f)} falha ({teste.total_visto(r)} contra {r['contra']}): some a essência" + (f" ({', '.join(f'{n} de {estado.nome_bem(b)}' for b, n in o['materia'].items())})" if G.vale(E) and o.get('materia') else '') + (f" e o núcleo" if nid else '') + (f", e {it['nome']} perde {estrago} de durabilidade" if estrago else '')
        if margem <= -W.MALDITA_FALHA and not po:
            rr = estado.sorte(E, f'encanto|maldita|{iid}'); tipo = rr.choice(M.MALDICAO_TIPOS)
            ja_ = oficio.G.vale(E) and it.get('maldita')      # (variedade) a maldição que a peça já tinha segue: outra não toma o lugar dela
            if not ja_: ef.append(['item', iid, 'maldita', 'poe', dict(nome=W.NOMES[tipo], cat=cat, tipo=tipo, condicao=dict(tipo='devolver', item=iid, onde=lid))])
            fim = 'maldita'
            txt += f". FALHOU POR {-margem}: a peça já era maldita, e segue com a maldição que tinha" if ja_ else f". FALHOU POR {-margem}: a peça sai MALDITA (quem a puser em uso pega a maldição; quebra devolvendo-a {estado.em(E, lid)})"
    if nid: ef.append(['item', nid, 'some'])
    ef.append(['obra', oid, 'fecha'])
    if talento.decidiu(r): ef += talento.mostra(E, pid)
    txt += unica_oficio.gravou(E, o, k, r, fim, ef)      # (a etapa 310, a parte 10) as únicas
    estado.aplica(E, 'encantar', ef, onde=lid, quem=list(dict.fromkeys([pid, o.get('para') or pid])), texto=txt)
    catalogo.gravou(E, pid, r, fim == 'acertou')      # (a equipe, catálogo) a marca do Traço Fiel
    gr = oficio.sobe(E, pid, 'encanto'); gr_fim = bool(fr_n) and gr.startswith('. ')      # (o conserto F) o grau firma DEPOIS do evento da gravação: com a frase da obra, a do grau (a conta de agora) vem por último
    out = oficio._cola(teste.diz(E, r) + f"\n  (o +{k['mais']}: maestria {k['maestria']}, runas {k['oficina']}, preparo {k['preparo']}{oficio._diz_resto(k, ', ')}{unica_oficio.diz_soma(k)})\n" + txt[0].upper() + txt[1:] + '.', oficio._diz_dom(E, pid, r), '' if gr_fim else gr) + (f"\n{fr_n}" if fr_n else '') + (f"\n{gr[2:]}" if gr_fim else '')      # (a junção ao jogo) o _cola: sem o ponto dobrado; (o conserto H) a frase do dom também
    return dict(obra=oid, fim=fim, item=iid, rolagem=r, texto=out)


def poe_runas(E, lid, nivel, como=''):
    """o Mestre (ou o gerador) registra a mesa de runas de um lugar (0 a 4), ou tira (None)"""
    l = E['lugares'].get(lid) or sys.exit(f'não há o lugar "{lid}"')
    if nivel is not None and not 0 <= nivel < len(W.RUNAS): sys.exit(f'a mesa de runas vai de 0 ({W.RUNAS[0]}) a {len(W.RUNAS) - 1} ({W.RUNAS[-1]}); veio {nivel}')
    txt = f"{l['nome']} " + ('fica sem mesa de runas' if nivel is None else f'tem agora uma {oficio.nome_banca("encanto", nivel)}') + (f': {como}' if como else '')
    if not estado.aplica(E, 'mestre', [['lugar', lid, 'runas', 'poe', nivel]], onde=lid, texto=txt): return f"{l['nome']} já estava assim: nada mudou."
    return txt + '.'


def ver(E, pid):
    p = E['gente'][pid]; lid = p['lugar']; v = oficio.banca(E, lid, 'encanto'); L = []
    if estado.fora(E, pid): return []
    if v is not None: L.append(f"**{E['lugares'][lid]['nome']}:** {oficio.nome_banca('encanto', v)} · faz-se foco e amuleto (`encanto.py pede amuleto Comum`) e grava-se feitiço em peça (`encanto.py gravar ITEM FEITICO`)" + __import__('bancada').pedra_convida(p))      # (a bancada inteira) ... ou em pedra, se ele sabe um que se guarde nela
    if oficio.mao(p, 'encanto') or oficio.bancada(p, 'encanto'): L.append(f"Mão de encanto: {T.MAESTRIAS[oficio.mao(p, 'encanto')]} ({tantos(oficio.bancada(p, 'encanto'), 'bloco')} de runas)")
    for oid, o in oficio.obras_de(E, pid).items():
        if o.get('oficio') == 'encanto': L.append(f"Obra aberta {oid}: {oficio._nome_obra(E, o)}, {o['blocos']} de {o['pede']} blocos (`encanto.py continua {oid}`)")
    return L


def mesa(E):
    pid = estado.eu(E)
    if not pid or E['gente'][pid]['estado'] != 'vivo': return []
    L = ver(E, pid)
    if len(L) == 1 and __import__('explica').sabe(E, pid, 'encanto'): return ['## O encanto', f"{E['lugares'][E['gente'][pid]['lugar']]['nome']}: {oficio.nome_banca('encanto', oficio.banca(E, E['gente'][pid]['lugar'], 'encanto'))} (`encanto.py ver`){__import__('bancada').pedra_convida(E['gente'][pid])}"] if L[0].startswith('**') else ['## O encanto'] + L
    return ['## O encanto'] + L if L else []


@oficio.recusa_diz      # (variedade)
@G.na_tela      # (variedade)
def main(a=None):
    a = sys.argv[1:] if a is None else list(a)
    op = dict(x.split('=', 1) for x in a if '=' in x); pos = [x for x in a if '=' not in x]
    import unica_oficio; ordens = unica_oficio.ORDENS['encanto']      # (a etapa 310, a parte 10) as ordens das únicas da mesa de runas
    cmds = ('ver', 'pede', 'fazer', 'gravar', 'pedra', 'runa', 'continua', 'larga', 'jornal', 'runas', 'quebra') + tuple(ordens)
    if pos and pos[0] not in cmds + ('ajuda', '-h', '--help') and G.vale(estado.carrega()): sys.exit(f'comando desconhecido: "{pos[0]}" (os que há: {", ".join(cmds)}). Nada mudou.')      # (variedade)
    if not pos or pos[0] not in cmds: print(__doc__); return
    falta = lambda o_que, exemplo: sys.exit(f'{o_que}: `python3 encanto.py {exemplo}`')
    E = estado.carrega(); pid = op.get('quem') or estado.eu(E) or sys.exit(estado.falta_pessoa(None))
    if pid not in E['gente']: sys.exit(f'não há a pessoa "{pid}"')
    if pos[0] in ('gravar', 'pedra'): pos = T.feitico_dito(pos, 2 if pos[0] == 'gravar' else 1)      # (a equipe, MAGIA) o nome do feitiço com espaço ou hífen, com acento ou sem
    num = lambda k: int(op[k]) if op.get(k, '').isdigit() else sys.exit(f'{k}= pede um número inteiro (veio "{op[k]}")') if k in op else None
    def peca(i):
        tipo = pos[i] if len(pos) > i else falta('diga a peça: foco FORMA CATEGORIA, ou amuleto CATEGORIA', 'pede amuleto Comum')
        if tipo == 'foco':
            if len(pos) < i + 3: falta('diga a forma e a categoria do foco', 'pede foco varinha Comum')
            __import__('sombra').sobrou('encanto', pos[i + 4:], f'{pos[0]} foco FORMA CATEGORIA [EFEITO]')
            return oficio.molde('foco', pos[i + 2], pos[i + 3] if len(pos) > i + 3 else None, forma=pos[i + 1])
        if tipo == 'amuleto':
            if len(pos) < i + 2: falta('diga a categoria do amuleto', 'pede amuleto Comum')
            __import__('sombra').sobrou('encanto', pos[i + 3:], f'{pos[0]} amuleto CATEGORIA [EFEITO]')
            return oficio.molde('amuleto', pos[i + 1], pos[i + 2] if len(pos) > i + 2 else None)
        sys.exit('o encanto faz foco e amuleto (a arma, a armadura e o escudo são da forja)')
    if pos[0] != 'pedra': pos = __import__('sombra').palavras('encanto', pos, op)      # (o que sobra) a palavra e a opção que o comando não conhece recusam aqui: tabelas_palavras.py
    if pos[0] == 'ver': print('\n'.join(ver(E, pid)) or 'nada de mesa de runas aqui.'); return
    if pos[0] in ('pede', 'fazer', 'gravar', 'runa'): __import__('bancada').fogo_fora(op)      # (a bancada inteira) o fogo brando é da botica e das pedras
    da_porta = ('materia', 'trato', 'nucleo', 'assenta', 'com', 'ligado', 'tom', 'promessa', 'gasta', 'liga', 'jeito', 'troca')      # (variedade) o que a obra de peça aceita em qualquer ofício (tabelas_palavras.OBRA_PORTA)
    if pos[0] in ('pede', 'fazer') and not G.vale(E) and (x_ := next((k for k in da_porta if k in op and not (k == 'nucleo' and pos[0] == 'fazer')), None)): sys.exit(f'não entendi "{x_}={op[x_]}": `encanto.py {pos[0]} foco FORMA CATEGORIA (ou amuleto CATEGORIA)`. Nada mudou.')      # (variedade)
    peca_ = lambda: __import__('forja_alta').na_peca(E, pid, peca(1), op)      # (variedade) materia=, trato=, nucleo=, assenta=, troca=: como no oficio.py
    if pos[0] == 'pede': print(oficio.pede(E, pid, peca_(), reforca=op.get('reforca'))); return
    if pos[0] == 'fazer': out = oficio.forjar(E, pid, peca_(), blocos=num('blocos'), nucleo=op.get('nucleo'), reforca=op.get('reforca'))['texto']      # (a bancada inteira) reforca=ITEM: o foco que cresce com o dono volta à mesa de runas
    elif pos[0] == 'pedra':                                # (a bancada inteira) a pedra de feitiço
        import bancada
        conta = bool(op.get('conta')) or 'conta' in pos; pos = bancada.junta_nome([x for x in pos if x != 'conta'], {f: f'pedra de {f}' for f in T.FEITICOS}); pos = __import__('sombra').palavras('encanto', pos, op)
        if len(pos) < 3: falta('diga o feitiço e a categoria', 'pedra seta Comum')
        if conta: print(bancada.grava_pedra(E, pid, pos[1], pos[2], com=op.get('com'), so_conta=True, fogo=op.get('fogo'))['texto']); return
        out = bancada.grava_pedra(E, pid, pos[1], pos[2], com=op.get('com'), blocos=num('blocos'), fogo=op.get('fogo'))['texto']
    elif pos[0] == 'gravar':
        if len(pos) < 3: falta('diga a peça e o feitiço', 'gravar i0007 prender com=anselmo')
        if op.get('conta') or 'conta' in pos[3:]: print(gravar(E, pid, pos[1], pos[2], para=op.get('para'), com=op.get('com'), so_conta=True)['texto']); return      # (a equipe, catálogo) 
        out = gravar(E, pid, pos[1], pos[2], para=op.get('para'), com=op.get('com'), blocos=num('blocos'), nucleo=op.get('nucleo'), un=unica_oficio.ditas_teste(E, pid, 'gravar', pos[3:], op))['texto']
    elif pos[0] in ordens: out = unica_oficio.ordem(E, pid, 'encanto', pos, op)
    elif pos[0] == 'quebra': out = unica_oficio.quebra_jura(E, pos[1] if len(pos) > 1 else falta('diga a peça', 'quebra i0007 "como foi"'), pos[2] if len(pos) > 2 else '')
    elif pos[0] == 'runa':
        if len(pos) < 3: falta('diga a ferramenta e o efeito', 'runa i1010 prumo [conta]')
        if len(pos) > 3 and pos[3] == 'conta': print(runa(E, pid, pos[1], pos[2], so_conta=True)['texto']); return
        out = runa(E, pid, pos[1], pos[2], blocos=num('blocos'), nucleo=op.get('nucleo'))['texto']      # (variedade) nucleo
    elif pos[0] == 'continua': out = oficio.continua(E, pid, pos[1] if len(pos) > 1 else None, blocos=num('blocos'))['texto']
    elif pos[0] == 'larga': out = oficio.larga(E, pid, pos[1] if len(pos) > 1 else falta('diga qual obra largar', 'larga o0001'))['texto']
    elif pos[0] == 'jornal':
        if len(pos) < 2 or not pos[1].isdigit() or int(pos[1]) < 1: falta('diga quantos blocos, em número inteiro', 'jornal 2')
        out = oficio.jornal(E, pid, int(pos[1]), oficio='encanto')['texto']
    else:
        if len(pos) < 2 or not (pos[1] == 'nada' or pos[1].isdigit()): falta(f'diga o nível da mesa de runas, de 0 a {len(W.RUNAS) - 1}, ou "nada"', 'runas 1 "como foi"')
        out = poe_runas(E, E['gente'][pid]['lugar'], None if pos[1] == 'nada' else int(pos[1]), como=pos[2] if len(pos) > 2 else '')
    out = unica_oficio.ato_fecha(E, pid, out)               # (a etapa 310, a parte 10) o remate do trio
    estado.grava(E)
    print(out)
    print(ato.ultima_linha(E, pid))


if __name__ == '__main__':
    __import__('ganchos').tela_inteira()      # (variedade)
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    if __import__('unica_gente').comando('encanto'): sys.exit()      # (a etapa 310, a parte 10) a ordem de uma única da gente
    main()
