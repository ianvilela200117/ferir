#!/usr/bin/env python3
"""manha.py, MOTOR 10, ETAPA 4b: O LADINO (capítulo 18; os números no tabelas_manha.py; o contrato: projeto/ETAPA_4B.md, seção 12).

  A MANHA é o 17º caminho, o ofício do ladino: andar escondido, escutar, achar e desarmar armadilha, abrir fechadura, e a mão na bolsa (o furto, que mora no sombra.py).
  Um caminho só para tudo isso, porque é uma mão só. Sobe por blocos como as armas (40, 160, 500, 1.500, vezes o talento); de Mestre para cima pede um FEITO:
  abrir uma fechadura ou desarmar uma armadilha Rara de verdade (o Lendário, uma Épica), não no treino.
  TODO TESTE DO LADINO é o dado do jogador (teste.rola: declarado e rolado uma vez): 2d20 + os dados e o bônus do atributo (o peso novo: tabelas.py) + a mão de manha (Iniciante +2 ... Lendário +8)
  + o dom escondido ("a mão leve") + o nó da árvore (o Dedo Leve +2 ...) + o povo (com teto) + a única da classe, contra um número: a chance da mesa e o dado somam pela
  MESMA função (_a_mais). A GAZUA É A ARMA, A FECHADURA É A ARMADURA: abrir e desarmar contam
  pela diferença (a categoria da fechadura − a da gazua): 30 no par, 39 uma acima, 61 duas; sem gazua, um degrau abaixo do Comum. Achar é o olho: 23 + 6 por categoria. Arrombar é a Força e a arma de impacto
  em uso (a mão não soma). Falhar por 5 ou mais entorta a gazua (ou gasta a arma de arrombar), e dispara a armadilha em quem desarmava.
  COMO SE APRENDE: na masmorra, cada bloco que fecha lá dentro em que a pessoa andou escondida, escutou, procurou, abriu ou desarmou soma 1 bloco de treino
  (no máximo 1 por bloco: quem conta é a masmorra, pelo `treino`); em casa, `manha.py treinar N`, com uma gazua (a fechadura velha, o passo macio no pátio): bloco pesado.
  O FURTO (sombra.py): a bolsa é de alguém com nome, a vila fica alerta, e quem é pego responde à guarda (a multa ou o cepo). Só no mundo de verdade: a vila de teste recusa.

Uso em código (o que as outras frentes chamam; nenhuma grava sozinha, a não ser na_vila, treinar, sobe e o main: devolvem efeitos, e quem chama os põe no evento dele):
  grau(p) · gazua_de(E, pid) · contra(E, pid, teste, cat) · testa(E, pid, teste, contra=None, cat=None, o_que=None, oculto=False, mais=0, pedra=False)
  mais_barulhento(E, ids, luz=False) · treino(E, pid, blocos=1) · feito(E, pid, cat) · na_vila(E, vila='vila') · voce(E) · so_mestre(E)
  e mais: gasta(r) (o desgaste da ferramenta depois de um teste) · chance(E, pid, teste, ...) (a conta exata, sem rolar) · contra_escutar(material, mortos)
  · sobe(E, pid) (a mão que sobe, gravada) · treinar(E, pid, blocos) (o treino em casa, gravado) · ver(E, pid) (as linhas da mesa do ladino)
Uso de linha de comando (o personagem do jogador, ou quem=ID):
  python3 manha.py ver [ID]                  a mão do ladino: o grau, os blocos, o feito, a gazua, e a chance de cada teste hoje (só olha)
  python3 manha.py chance TESTE CATEGORIA    (só olha) a chance de achar, abrir (gazua), desarmar ou arrombar contra a categoria, com a ferramenta que você leva
  python3 manha.py treinar N                 N blocos de treino em casa, com uma gazua (bloco pesado; a mão sobe quando os blocos chegam)
  python3 manha.py furtar                    (só olha) as bolsas de hoje: a chance de levar e a de ser pego, o alerta da vila; `furtar NOME ver` diz a de uma pessoa só
  python3 manha.py furtar NOME               a mão na bolsa de NOME: 1 bloco, de dia, uma tentativa por pessoa por dia. Pego: `manha.py multa` ou `manha.py cepo` (3 dias)
  python3 manha.py recado | olheiro | achado um bloco de quem não tem prata, um de cada por dia: o honesto (2 de prata), o torto (3, com teste) e a moeda no chão (`manha.py devolve`)
  python3 manha.py solta "por quê"           a mão do Mestre: a cena mudou, e a guarda solta o personagem
TESTE: achar gazua desarmar arrombar · CATEGORIA: Comum Incomum Raro Épico Único Lendário (ou 0 a 7)
"""
import sys
import tabelas as T
import tabelas_mundo as M
import tabelas_manha as TM

FEM = ['Comum', 'Incomum', 'Rara', 'Épica', 'Única', 'Lendária', 'Mítica', 'Primordial']       # a categoria, quando o nome que vem antes é feminino (a fechadura, a armadilha)


# ---------- ler a pessoa ----------
def grau(p):
    """a mão de manha da pessoa (0 Leigo, 2 Iniciante, 4 Treinado, 6 Mestre, 8 Lendário)"""
    m = p.get('maestria') if isinstance(p, dict) else None
    return int(m.get('manha', 0)) if isinstance(m, dict) else 0


def blocos_de(p):
    """os blocos de treino de manha da pessoa"""
    t = p.get('treino') if isinstance(p, dict) else None
    return int(t.get('manha', 0)) if isinstance(t, dict) else 0


def feito_de(p):
    """a maior categoria que a pessoa já abriu ou desarmou de verdade (marca.feito_manha), ou −1 se nenhuma"""
    m = p.get('marca') if isinstance(p, dict) else None
    v = m.get('feito_manha') if isinstance(m, dict) else None
    return v if isinstance(v, int) and not isinstance(v, bool) else -1


def gazua_de(E, pid):
    """a melhor gazua inteira que a pessoa leva (o registro, com o id), ou None"""
    gs = [it for it in E['itens']['itens'].values() if it.get('dono') == pid and it.get('tipo') == 'gazua' and it['dur'][0] > 0]
    return max(gs, key=lambda it: (it['cat'], it['dur'][0]), default=None)


def _arma_de_impacto(E, pid):
    import estado
    w = estado.pecas(E, pid)['arma']
    return w if w and w.get('familia') in TM.ARROMBAR_ARMAS and w['dur'][0] > 0 else None


# ---------- a conta ----------
def _gato(p, teste):
    """(a parte 2, fase 3) o VÍCIO DO PÉ DE GATO (manha): +1 para andar escondido"""
    if teste != 'escondido': return 0
    import dons
    return dons.TD.PE_GATO if dons.tem_vicio(p, 'pe_gato') else 0


def _unica(E, p, teste): return __import__('unica_gente').manha(E, p, teste)      # (a etapa 310, a parte 10) as passivas da classe no teste do ladino


def _povo(p, teste, pedra=False):
    """o que o povo soma (ou tira) no teste do ladino (povos.manha), dentro do teto por teste (tabelas_povos.MANHA_TETO), conferido aqui também"""
    import povos
    try: import tabelas_povos as TP; teto = getattr(TP, 'MANHA_TETO', 2)
    except ModuleNotFoundError: teto = 2
    return max(-teto, min(teto, povos.manha(p, teste, pedra)))


def _degrau(novo, antes, dif): return T.degrau_cd(novo, dif) if T.PESO_NOVO else antes[0] + antes[1] * dif      # o número pela diferença de categoria (a fechadura contra a gazua)


def contra(E, pid, teste, cat):
    """(o número contra o qual se rola, a ferramenta): achar contra 23 + 6 por categoria; abrir e desarmar contra o número da diferença (a categoria − a da gazua; sem gazua, −1:
    tabelas_manha.GAZUA_PESO); arrombar, o da diferença (a categoria da porta − a da arma de impacto em uso; o ombro, −1: ARROMBAR_PESO). Outro teste: None (o número é de quem chama)"""
    if teste == 'achar': return T.cd(TM.ACHAR[0]) + TM.ACHAR[1] * cat, None
    if teste in ('gazua', 'desarmar'):
        g = gazua_de(E, pid); return _degrau(TM.GAZUA_PESO, TM.GAZUA, cat - (g['cat'] if g else TM.SEM_GAZUA)), (g['id'] if g else None)
    if teste == 'arrombar':
        w = _arma_de_impacto(E, pid); return _degrau(TM.ARROMBAR_PESO, TM.ARROMBAR, cat - (w['cat'] if w else TM.OMBRO)), (w['id'] if w else None)
    return None


_contra = contra          # (o nome da função; dentro do testa, `contra` é o número)


def contra_escutar(material='madeira', mortos=False):
    """o número de escutar à porta: pelo material dela (o ferro e a pedra, 4 mais difícil), e mais 6 se quem está do outro lado são mortos (não respiram)"""
    return T.cd(TM.ESCUTAR.get(material, TM.ESCUTAR['madeira'])) + (TM.ESCUTAR['mortos'] if mortos else 0)


def estado_q(): import estado; return estado.da_etapa('quedas')      # (variedade)


def _a_mais(E, p, teste, mais=0, pedra=False):
    """O QUE SE SOMA AO TESTE DO LADINO além do bônus do atributo, da pena do corpo e do dom (esses três, quem os põe é o teste.rola): a mão (se o teste a leva), o nó da árvore, o povo,
    a única da classe, o pé de gato (só no andar escondido), a Astúcia por cima (nos testes dela) e o `mais` de quem chama. UMA CONTA SÓ (a revisão do Dia 310): a chance que a mesa
    mostra (_soma) e o dado (testa) leem daqui. Antes eram duas somas escritas à mão: a mesa contava o nó da árvore e o dado não (a mesa prometia 90% onde o dado dava 85%), e o dado
    contava o pé de gato que a mesa não mostrava"""
    import arvore, atributos, tabelas_atributos as TA       # (a etapa dos atributos) o furto e o engano: a Astúcia soma por cima (os testes que ainda não existem: TA.MANHA_ASTUCIA)
    if teste == 'escondido': mais += __import__('nome_lamina').reconhece(E, p)      # (a equipe, nome) quem usa título é reconhecido: −2 onde o nome já chegou
    if teste == 'escondido' and (x := estado_q()): mais += x.range_(E, p)      # (variedade) a perna de mola range
    import ganchos as G; mais += G.soma('manha.mais', E, p, teste) if G.vale(E) else 0      # (variedade)
    return ((grau(p) if TM.TESTES[teste][1] else 0) + arvore.mod(p, 'manha') + _povo(p, teste, pedra) + _unica(E, p, teste) + _gato(p, teste) + mais + (__import__('magia_cena').acha(E, p) if teste == 'achar' else 0)
            + __import__('catalogo').passo(p, teste)      # (a equipe, catálogo) o Passo Manso
            + (atributos.por_cima(E, p, 'Astúcia') if teste in TA.MANHA_ASTUCIA else 0))


def _soma(E, pid, teste, mais=0, pedra=False, vista=True):
    """o que se soma ao 2d20 neste teste, sem rolar (os dados do atributo vão à parte: T.dados_dist): o bônus do atributo, a pena do corpo, o dom (o que a pessoa já viu; ou o de verdade)
    e o resto (_a_mais: a mão, a árvore, o povo, a única, o pé de gato: a mesma conta do dado)"""
    import estado, corpo, talento
    p = E['gente'][pid]; atr, soma_mao = TM.TESTES[teste]
    dm = (talento.dom_visto(p, 'manha') if vista else talento.dom(p, 'manha')) if soma_mao else 0
    mais += sum(v for _, v in __import__('improviso').no_ladino(E, pid, teste, None, pedra, mais))      # (a equipe, céu) o improviso preparado: na chance, o mesmo do dado
    return T.bonus(p['atributos'][atr]) + corpo.pena(p, estado.agora(E)) + dm + _a_mais(E, p, teste, mais, pedra)


def chance(E, pid, teste, cat=None, contra=None, mais=0, pedra=False, vista=True):
    """(a chance de passar, o número, a ferramenta), sem rolar nada: a conta exata do 2d20 que rola de novo no 20, com os dados do atributo. `vista`: a conta que vai à mesa
    (sem o dom que a pessoa ainda não viu); sem ela, a de verdade"""
    if teste not in TM.TESTES: sys.exit(f'teste do ladino desconhecido: "{teste}" (os que há: {", ".join(TM.TESTES)})')
    ferr = None
    if contra is None:
        c = _contra(E, pid, teste, cat) if cat is not None else None
        if c is None: sys.exit(f'o teste "{teste}" pede o número (contra=)' + ('' if cat is not None else ' ou a categoria (cat=)'))
        contra, ferr = c
    return T.chance_teste(contra - _soma(E, pid, teste, mais, pedra, vista), E['gente'][pid]['atributos'][TM.TESTES[teste][0]]), contra, ferr


def testa(E, pid, teste, contra=None, cat=None, o_que=None, oculto=False, mais=0, pedra=False):
    """O DADO DO LADINO (o do jogador: teste.rola, rolado uma vez e escrito no turno). Dê `cat` (achar, gazua, desarmar, arrombar: a conta sai do contra()) ou `contra`
    (escondido, escutar, atencao: o número de quem vigia, que quem chama faz). Soma o que a chance da mesa soma (_a_mais: a mão, se o teste a leva, o nó da árvore, o povo, a única,
    o pé de gato) e o dom escondido da manha; `mais` é o resto (a armadura e a luz no andar escondido). Devolve o r do teste.rola, com: teste, margem, falhou_feio, ferramenta e efeitos (o que entra no evento de quem chamou:
    o dom que se mostrou). Não grava nada. O desgaste da ferramenta (falhar por 5 ou mais) é o gasta(r)."""
    import estado, teste as dado, talento
    if teste not in TM.TESTES: sys.exit(f'teste do ladino desconhecido: "{teste}" (os que há: {", ".join(TM.TESTES)})')
    p = E['gente'].get(pid) or sys.exit(f'não há a pessoa "{pid}"')
    ferr = None
    if contra is None:
        if cat is None: sys.exit(f'o teste "{teste}" pede o número (contra=) ou a categoria (cat=)')
        c = _contra(E, pid, teste, cat)
        if c is None: sys.exit(f'o teste "{teste}" pede o número (contra=): a conta é de quem chama')
        contra, ferr = c
    atr, soma_mao = TM.TESTES[teste]
    imp = __import__('improviso').no_ladino(E, pid, teste, o_que, pedra, mais); mais += sum(v for _, v in imp)      # (a equipe, céu) o improviso preparado entra no dado, uma vez
    vis = _a_mais(E, p, teste, mais, pedra)                # a mesma conta da chance que a mesa mostrou (_soma): o nó da árvore entra no dado
    r = dado.rola(E, o_que or TM.NOMES.get(teste, teste), atr, contra, mais=vis + (talento.dom_visto(p, 'manha') if soma_mao else 0), quem=pid, oculto=oculto, **(talento.kw(p, 'manha') if soma_mao else {}))
    if p.get('classe'): r['unica'] = __import__('unica_gente').manha_diz(E, p, teste)      # (a etapa 310, a parte 10) o nome do que somou
    if not r['passou'] and p.get('classe'): r = __import__('unica_gente').falhou(E, pid, teste, r)      # (a etapa 310, a parte 10) o teste do ladino que falhou
    __import__('improviso').usou(E, pid, imp, r, teste)     # (a equipe, céu) e some
    r.update(teste=teste, margem=r['total'] - r['contra'], falhou_feio=r['total'] - r['contra'] <= -TM.FALHA, ferramenta=ferr,
             efeitos=talento.mostra(E, pid) if talento.decidiu(r) else [])
    return __import__('catalogo').pisou(E, r)      # (a equipe, catálogo) o Passo Manso: o nome na conta, e a marca


def gasta(r):
    """os efeitos do desgaste da ferramenta depois de um teste (o r do testa): abrir, desarmar ou arrombar que falha por FALHA ou mais tira 1 de durabilidade da gazua
    (ou da arma de arrombar); a zero, ela quebra e não conta mais. Quem chama põe no evento dele, junto do resto ([] se não gasta nada)"""
    if r.get('teste') in ('gazua', 'desarmar', 'arrombar') and r.get('falhou_feio') and r.get('ferramenta'): return [['item', r['ferramenta'], 'dur', 'soma', -1]]
    return []


def mais_barulhento(E, ids, luz=False):
    """(pid, mais): quem do grupo anda pior escondido (o grupo anda no passo do mais barulhento), e o `mais` dele para o testa(..., 'escondido'): a armadura do tronco
    e a luz (se o grupo leva luz e o lugar está escuro)"""
    import estado
    ids = [k for k in ids if k in E['gente']]
    if not ids: sys.exit('o andar escondido pede um grupo de gente que existe')
    def conta(pid):
        p = E['gente'][pid]; mais = TM.ESCONDIDO_LUZ if luz else 0
        tronco = [it for it in estado.pecas(E, pid)['veste'] if 'tronco' in (it.get('cobre') or [])]
        if tronco: mais += min(min(0, TM.ESCONDIDO_ARMADURA.get(it.get('material'), 0) + (__import__('unica_oficio').calada(it) if it.get('unicas') else 0)) for it in tronco)      # (a etapa 310, a parte 10) o forro que não canta tira da pena da armadura, nunca passa dela
        if (p.get('marca') or {}).get('em_curso'): mais += __import__('unica_oficio').escondido(E, p)      # o Chão Calado; a correia que amarra uns aos outros
        return T.media_atr(p['atributos']['Agilidade']) + _a_mais(E, p, 'escondido', mais), mais      # o que ele tem para andar calado (o nó da árvore também); a pena do corpo, que muda de hora em hora, não escolhe quem rola: entra no dado (testa) e na chance (_soma) de quem foi escolhido
    pid = min(ids, key=lambda k: conta(k)[0])
    return pid, conta(pid)[1]


# ---------- a mão: o treino e o feito ----------
def _chega(p, blocos, feito_cat):
    """o grau de manha a que a pessoa chega com estes blocos e este feito (a escada das armas vezes o talento, até o teto dele; de Mestre para cima, o feito),
    e por que não passa dali ('' se não há nada a dizer)"""
    import talento
    tem = grau(p); txt = ''
    for g in sorted(M.MAESTRIA_BLOCOS):
        if g <= tem: continue
        quer = talento.pede(p, 'manha', M.MAESTRIA_BLOCOS, g)
        if quer is None:
            if blocos >= M.MAESTRIA_BLOCOS[g]: txt = f" (a mão não sobe mais em manha: o talento para em {T.MAESTRIAS[talento.teto(p, 'manha')]})"
            break
        if blocos < quer: break
        if g in TM.FEITO and feito_cat < TM.FEITO[g]:
            txt = f" (tem os blocos para {T.MAESTRIAS[g]} em manha; falta o feito: abrir uma fechadura ou desarmar uma armadilha {FEM[TM.FEITO[g]]}, ou melhor, de verdade)"; break
        tem = g
    return tem, txt


def treino(E, pid, blocos=1):
    """os efeitos de `blocos` blocos de treino de manha: o treino.manha e a mão que sobe (pelo talento e pelo feito que a pessoa já tem). Não grava nada.
    Na masmorra, quem chama dá no máximo TREINO_BLOCO por bloco que fecha lá dentro (só a quem andou escondido, escutou, procurou, abriu ou desarmou)"""
    p = E['gente'][pid]; n = int(blocos)
    if n <= 0: return []
    ef = [['pessoa', pid, 'treino.manha', 'soma', n]]
    g, _ = _chega(p, blocos_de(p) + n, feito_de(p))
    if g > grau(p):
        import nivel
        ef.append(['pessoa', pid, 'maestria.manha', 'poe', g]); ef += nivel.grau_novo(E, pid, 'manha', g, ja=ef)      # (a parte 2, fase 3) o grau novo é feito
    return ef


def feito(E, pid, cat):
    """os efeitos do FEITO: se `cat` passa da maior categoria que a pessoa já abriu ou desarmou de verdade (não no treino), a marca.feito_manha sobe, e a mão sobe junto
    se os blocos já estavam lá esperando o feito. [] se não passa. Não grava nada"""
    p = E['gente'][pid]
    if cat is None or not isinstance(cat, int) or cat <= feito_de(p): return []
    ef = [['pessoa', pid, 'marca.feito_manha', 'poe', cat]]
    g, _ = _chega(p, blocos_de(p), cat)
    if g > grau(p):
        import nivel
        ef.append(['pessoa', pid, 'maestria.manha', 'poe', g]); ef += nivel.grau_novo(E, pid, 'manha', g, ja=ef)      # (a parte 2, fase 3) o grau novo é feito
    return ef


def sobe(E, pid):
    """a mão de manha sobe, num evento "treinar", se os blocos e o feito já chegaram (o que ficou para trás). Devolve o texto para a mesa ('' se nada mudou)"""
    import estado
    p = E['gente'][pid]; g, txt = _chega(p, blocos_de(p), feito_de(p))
    if g > grau(p):
        import nivel                                       # (a parte 2, fase 3) o grau novo é feito: a experiência, o vício do Treinado
        gn = nivel.grau_novo(E, pid, 'manha', g); fr_n = nivel.frase(E, pid, gn)      # (o conserto da fase 3) a frase da subida e do dom que acordou
        estado.aplica(E, 'treinar', [['pessoa', pid, 'maestria.manha', 'poe', g]] + gn, onde=estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} chega a {T.MAESTRIAS[g]} em manha")
        return f'. MAESTRIA: {T.MAESTRIAS[g]} em manha' + (f' ({fr_n})' if fr_n else '')
    return txt


def treinar(E, pid, blocos):
    """o treino da manha EM CASA: com uma gazua (a fechadura velha, o passo macio no pátio), bloco pesado, como o treino de arma; cada bloco soma 1 de treino. Grava"""
    import estado, ato
    p = estado.presente(E, pid, 'treinar a manha')
    try: n = int(blocos)
    except (TypeError, ValueError): n = 0
    if n < 1: sys.exit(f'diga quantos blocos de treino, em número inteiro (1 ou mais): `python3 manha.py treinar 2` (veio "{blocos}"). Um bloco são 4 horas.')
    if TM.TREINO_PEDE_GAZUA and not gazua_de(E, pid):
        sys.exit(f"{p['nome']} não leva gazua inteira: o treino da manha em casa pede uma (a fechadura velha, o passo macio no pátio). A loja vende; a forja faz (`oficio.py forjar gazua Comum`).")
    feitos, pq = ato.passa(E, pid, n, 'treinar', esforco=TM.TREINO_ESFORCO, mais=lambda i: [['pessoa', pid, 'treino.manha', 'soma', 1]], texto=f"{p['nome']} treina a manha", uso=('luta', 'manha'))
    return f"{p['nome']} treina a manha {estado.tantos(feitos, 'bloco')}" + sobe(E, pid) + (f'. PAROU: {pq}' if pq else '')


# ---------- a vila de teste: o Quim, a tocha e a gazua na loja ----------
def na_vila(E, vila='vila'):
    """O LADINO DA VILA (o Quim, sobrinho do Lino), a TOCHA na loja (o povo a gasta: a produção no consumo, o estoque no alvo) e UMA GAZUA na prateleira.
    Aplica os eventos (gera) e devolve as linhas que contam o que pôs. Recusa com a frase ANTES de mudar qualquer coisa se já foi posto, ou se a vila não tem loja."""
    import estado, talento, mercado
    from itens import item
    from pessoas import padrao
    q = TM.QUIM
    l = E['lugares'].get(vila) or sys.exit(f'não há o lugar "{vila}": o ladino mora numa vila que existe')
    if q['id'] in E['gente']: sys.exit(f"{E['gente'][q['id']]['nome']} já está no mundo: o ladino da vila não se põe duas vezes")
    if l.get('feira_masmorra'): sys.exit(f"a loja {estado.de(E, vila)} já tem a tocha e a gazua (desde o Dia {l['feira_masmorra']}): não se põem duas vezes")
    if not mercado.tem_mercado(E, vila): sys.exit(f"{l['nome']} não tem mercado: o ladino e a loja da tocha vão a uma vila com povo")
    estado.sem_luta(E)
    r = dict(nome=q['nome'], nivel=q['nivel'], atributos=padrao(q['nome'], q['nivel'], molde=q['molde'])['atributos'], lugar=vila, grau_oficio=q['grau_oficio'],
             maestria=dict(q['maestria']), treino={k: M.MAESTRIA_BLOCOS[g] for k, g in q['maestria'].items() if g in M.MAESTRIA_BLOCOS}, moedas=q['moedas'], sobre=q['sobre'])
    estado.aplica(E, 'gera', [['pessoa', 'nasce', q['id'], talento.nasce(E, q['id'], r)]], onde=vila, quem=[q['id']], texto=f"{q['nome']}, {q['sobre']}")
    s0 = E['itens']['seq']; nome = lambda t, f: (f.capitalize() if t == 'arma' else f'Armadura de {f}' if t == 'armadura' else 'Gazua') + f" de {q['nome']}"      # "Adaga de Quim", como a gente da vila
    its = [item(t, c, nome(t, f), **({} if t == 'gazua' else dict(familia=f) if t == 'arma' else dict(material=f)), dono=q['id']) for t, f, c, _ in q['pecas']]
    estado.aplica(E, 'gera', [['item', 'nasce', it] for it in its], onde=vila, quem=[q['id']], texto=f"as peças de {q['nome']}")
    usos = [['item', f'i{s0 + k + 1:04d}', 'uso', 'poe', uso] for k, (_, _, _, uso) in enumerate(q['pecas']) if uso]
    if usos: estado.aplica(E, 'gera', usos, onde=vila, quem=[q['id']], texto=f"{q['nome']} se veste")
    loja = mercado.funda_masmorra(E, vila, como='o Lino vende a tocha e a gazua')
    return [f"{q['nome']}, {q['sobre']}: nível {q['nivel']}, manha de {T.MAESTRIAS[q['maestria']['manha']]}, " + ', '.join(it['nome'] for it in its) + f", {q['moedas']} de prata "
            f"(o talento e o dom rolados: só o Mestre sabe).", loja]


# ---------- a mesa ----------
def _degraus(p):
    """a escada da manha como a pessoa a conhece: com o talento, se ele já apareceu; senão, a de tabela"""
    import talento
    sabe = talento.aparece(p, 'manha')
    return {g: (talento.pede(p, 'manha', M.MAESTRIA_BLOCOS, g) if sabe else q) for g, q in M.MAESTRIA_BLOCOS.items()}


def _pc(x): return f'{100 * x:.0f}%'


def _linha_chance(E, pid, teste, cats=TM.CHANCE_CATS):
    return ' · '.join(f"{FEM[c]} {_pc(chance(E, pid, teste, cat=c)[0])}" for c in cats)


def ver(E, pid):
    """as linhas da mesa do ladino para esta pessoa: a mão, os blocos, o feito, a gazua, e a chance de cada teste hoje (a conta que a mesa faz: sem o dom que ela não viu)"""
    import estado
    p = E['gente'][pid]; g = grau(p); bl = blocos_de(p); fe = feito_de(p); dg = _degraus(p)
    prox = next(((k, q) for k, q in sorted(dg.items()) if k > g and q is not None), None)
    L = [f"**{p['nome']}**: manha de {T.MAESTRIAS[g]} · {estado.tantos(bl, 'bloco')} de treino" + (f" ({T.MAESTRIAS[prox[0]]} aos {prox[1]}" + (f" e o feito: abrir ou desarmar uma {FEM[TM.FEITO[prox[0]]]} de verdade" if prox[0] in TM.FEITO else '') + ')' if prox else '')
         + (f" · o feito: já abriu ou desarmou uma {FEM[fe]}" if fe >= 0 else '')]
    gs = sorted((it for it in E['itens']['itens'].values() if it.get('dono') == pid and it.get('tipo') == 'gazua'), key=lambda it: -it['cat'])
    a = _arma_de_impacto(E, pid)
    L.append('Gazua: ' + (' · '.join(f"{it['nome']} ({T.CATS[it['cat']]}, {it['dur'][0]}/{it['dur'][1]}" + (', QUEBRADA' if it['dur'][0] <= 0 else '') + ')' for it in gs) if gs else 'nenhuma (sem ela, o grampo conta um degrau abaixo do Comum)')
             + ' · para arrombar: ' + (f"{a['nome']} em uso" if a else 'o ombro (nenhuma maça, martelo ou malho em uso)'))
    L.append(f"A chance hoje (contra a categoria): abrir a fechadura e desarmar a armadilha: {_linha_chance(E, pid, 'gazua')} · achar o escondido: {_linha_chance(E, pid, 'achar')}"
             f" · arrombar: {_linha_chance(E, pid, 'arrombar')}. Falhar por {TM.FALHA} ou mais entorta a gazua e dispara a armadilha em quem desarmava.")
    return L


def voce(E):
    """a mão do ladino do personagem, no "Você" da MESA: só se ele tem manha, treino de manha, feito ou uma gazua (a MESA de quem não tem nada disso sai igual)"""
    import estado
    pid = estado.eu(E); p = E['gente'].get(pid) if pid else None
    if not isinstance(p, dict) or p.get('estado') != 'vivo': return []
    tem_gazua = any(it.get('dono') == pid and it.get('tipo') == 'gazua' for it in E['itens']['itens'].values())
    if not (grau(p) or blocos_de(p) or feito_de(p) >= 0 or tem_gazua): return []
    L = ver(E, pid)
    return [f"**A manha** (o ladino; `manha.py ver` · `manha.py treinar N`" + (' · `manha.py furtar`' if __import__('gente').tem(E) and not estado.fora(E, pid) else '') + '): ' + L[0].split(': ', 1)[1]] + L[1:]      # (a equipe, sombra) a mão na bolsa, onde ela vale


def so_mestre(E):
    """o SÓ O MESTRE: a manha de quem está com o personagem (no mesmo lugar) e tem a mão ou uma gazua: quem é o ladino do grupo"""
    import estado
    pid = estado.eu(E)
    if not pid: return []
    aqui = estado.onde(E, pid); L = []
    for k, x in E['gente'].items():
        if k == pid or not isinstance(x, dict) or x.get('estado') != 'vivo' or estado.onde(E, k) != aqui or not grau(x): continue
        g = gazua_de(E, k)
        L.append(f"{x['nome']}, {T.MAESTRIAS[grau(x)]} ({estado.tantos(blocos_de(x), 'bloco')}; {(g['nome'] if g['nome'].endswith(T.CATS[g['cat']]) else g['nome'] + ' (' + T.CATS[g['cat']] + ')') if g else 'sem gazua'})")
    return ['a manha de quem está aqui: ' + ' · '.join(L)] if L else []


# ---------- a linha de comando ----------
def _cat(x):
    from itens import cat_i
    return cat_i(int(x) if str(x).isdigit() else x)


def main(a=None):
    a = sys.argv[1:] if a is None else list(a)
    op = dict(x.split('=', 1) for x in a if '=' in x); pos = [x for x in a if '=' not in x]
    if pos and pos[0] in __import__('sombra').COMANDOS: return __import__('sombra').comando(pos, op)      # (a equipe, sombra) a mão na bolsa, a multa e o cepo, e o dia de quem não tem prata
    if not pos or pos[0] not in ('ver', 'chance', 'treinar'): print(__doc__); return
    pos = __import__('sombra').palavras('manha', pos, op)      # (o que sobra) a palavra e a opção que o comando não conhece recusam aqui: tabelas_palavras.py
    import estado
    E = estado.carrega(); pid = op.get('quem') or (pos[1] if pos[0] == 'ver' and len(pos) > 1 else None) or estado.eu(E)
    if pid not in E['gente']: sys.exit(estado.falta_pessoa(pid))
    if pos[0] == 'ver': print('\n'.join(ver(E, pid))); return
    if pos[0] == 'chance':
        if len(pos) < 3 or pos[1] not in ('achar', 'gazua', 'desarmar', 'arrombar'):
            sys.exit('diga o teste (achar, gazua, desarmar ou arrombar) e a categoria: `python3 manha.py chance gazua Incomum`')
        c = _cat(pos[2]); ch, n, ferr = chance(E, pid, pos[1], cat=c)
        it = E['itens']['itens'].get(ferr) if ferr else None
        print(f"{E['gente'][pid]['nome']}, {TM.NOMES[pos[1]]} {FEM[c]}: contra {n}" + (f", com {it['nome']}" if it else ', sem ferramenta' if pos[1] != 'achar' else '') + f": {_pc(ch)} (só olha: nada foi rolado)")
        return
    out = treinar(E, pid, pos[1] if len(pos) > 1 else 0)
    estado.grava(E)                                         # grava ANTES de falar: a saída cortada não perde nada
    print(out)
    import ato
    print(ato.ultima_linha(E, pid))


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    if __import__('unica_gente').comando('manha'): sys.exit()      # (a etapa 310, a parte 10) a ordem de uma única da gente
    main()
