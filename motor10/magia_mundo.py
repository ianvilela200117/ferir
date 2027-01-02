#!/usr/bin/env python3
"""magia_mundo.py — MOTOR 10: A MAGIA FORA DA LUTA (etapa da magia, capítulo 14). Os números moram no tabelas_magia_mundo.py; os 24 feitiços e o truque, no tabelas.py.

  QUALQUER UM APRENDE MAGIA, como se aprende uma arma. Um feitiço se ESTUDA: blocos leves (truque 3; grau 1, 6; grau 2, 18; grau 3, 54; grau 4, 162), vezes o TALENTO
    na tradição dele, que contam como treino da tradição (a maestria sobe pela tabela das armas: 40, 160, 500, 1.500). Pede uma FONTE: quem o saiba e queira ensinar
    (cobra o salário dele por bloco, e só ensina dentro da jornada dele), um ESCRITO que o ensine, um SANTUÁRIO (os da fé, a quem tem voto) ou o ERMO DO LAÇO (os do verde).
  UMA TRADIÇÃO POR PESSOA: o mago (arcano) entra estudando; o clérigo (fé) faz um VOTO num santuário (da lâmina: não põe em uso arma de corte nem de ponta; da pobreza:
    não guarda mais de 50 de prata na virada; do socorro); o druida (verde) faz o LAÇO com um ermo vizinho; a bruxa (pacto) faz o PACTO no escuro e nasce devendo.
    Quebrar o voto apaga a Mana e deixa uma marca (maldição de juramento). A dívida da bruxa sobe com o feitiço forte e a praga, paga-se em PV ou queimando matéria,
    e acima de Vontade ÷ 10 vira maldição nela.
  A MANA FORA DA LUTA, por bloco: dormindo, um quarto da máxima; descansando, um oitavo; acordado e leve, 1; no bloco pesado, nada. O clérigo só a recobra com a PRECE
    (1 bloco por dia: no santuário enche, fora dele, metade); o druida, em dobro no ermo e a metade entre muros; a bruxa, sozinha só até a metade (o resto, pago).
    A maldição do passo 4 não deixa a Mana voltar.
  LANÇAR FORA DA LUTA: a cura (1d8 × 6 × 3^(categoria do foco − ferida mais funda), dentro do teto do dia), a bênção antes da luta, a seiva (dobra a cura da noite).
    (A conferência do Dia 59) Quem jurou o Sangue no Feitiço não paga Mana nem precisa dela: abre a ferida leve no braço, e a cura sai com 2d8. Os ritos seguem pedindo Mana.
    (A etapa do Dia 310) OS TRUQUES DA CASA (grau 0, 1 de Mana, sem gastar bloco, sem voto, laço, foco nem mão; um de cada por dia em quem recebe; 1 de prata pelo serviço):
    acender (o fogo que pega: dormir no chão descansa como a cama, até um dia), benzedura (meio dia de repouso na ferida leve), conservar (a próxima refeição da carga não a
    gasta), remendar (2 de durabilidade na peça Comum gasta) e aquietar (o bicho de casa dá o leite ou o ovo: tira 1 de fome). Quase todo mundo sabe um, e ensina.
  OS RITOS (1 bloco leve cada): a prece; LER (a maldição, o dom ou a peça: quem sabe "ler", ou a fé de Treinado); quebrar a maldição (maldicao.py rito); a PRAGA
    (a bruxa, pelo toque: Conjuração contra a Firmeza); a água benta e a bênção da arma (no santuário). TRATAR a ferida (o ofício cura: 1 bloco e 1 remédio, um por
    dia: soma um dia de repouso às feridas). O SERVIÇO de pessoa a pessoa: o PERSONAGEM paga a quem presta (a prata muda de mão); a gente do mundo não procura serviço
    sozinha nesta etapa, e o que se faz por ela sai sem cobrança (ninguém fica rico benzendo a vila). O jornal do santuário entra na jornada.

Uso (o personagem do jogador, ou quem=ID):
  python3 magia_mundo.py ver [ID]                           a magia de alguém: a Mana, a tradição, o que sabe, o que estuda, o voto, o laço, a dívida
  python3 magia_mundo.py estudar FEITICO com=PESSOA|escrito=ITEM|santuario|ermo [blocos=N]     estuda um feitiço (sem N: até aprender, ou até o corpo parar)
      (fase 5b) o GRAU 5: só escrito=ITEM ou tumulo=MORTO (o túmulo de um mestre morto que o sabia, onde ele jaz); pede a mão de Lendário e o feito de tradição
      (marca.feito5_TRADICAO, do Mestre); 486 blocos. Na luta, `lancar FEITICO [em ALVO] preco=nucleo|anos|mana`: o preço fica no mundo (o capítulo 36)
  python3 magia_mundo.py voto lâmina|pobreza|socorro       faz o voto da fé, num santuário (1 bloco)
  python3 magia_mundo.py laco ERMO                          faz o laço do verde com um ermo vizinho (1 bloco)
  python3 magia_mundo.py pacto                              faz o pacto (no escuro: madrugada ou noite; 1 bloco): a bruxa nasce devendo
  python3 magia_mundo.py prece                              a prece do clérigo (1 bloco por dia): no santuário a Mana enche; fora dele, metade
  python3 magia_mundo.py paga N pv|divida                   a bruxa paga a Mana acima da metade (2% do PV máximo por ponto, ou 1 de dívida a cada 4)
  python3 magia_mundo.py divida N pv|osso|erva              a bruxa paga a dívida (rito de 1 bloco): em PV, ou queimando matéria da categoria do foco
  python3 magia_mundo.py lancar cura|bênção|seiva [alvo=ID] [paga=N]     lança fora da luta (o personagem ajudado paga a quem lança o preço da tabela, ou o combinado: paga=N)
  python3 magia_mundo.py lancar acender|benzedura|conservar|aquietar [alvo=ID] [paga=N] · lancar remendar alvo=ITEM [paga=N]     o truque da casa (quem=ID: outro o faz)
  python3 magia_mundo.py lancar destrancar|palavra-verdadeira|sonho-emprestado alvo=... conta · praga ALVO conta     a chance, sem rolar nem gastar (`maldicao.py rito ALVO conta quem=ID`, a do rito)
  python3 magia_mundo.py ler maldicao|dom|peca [ALVO|ITEM] [paga=N]       o rito de ler (1 bloco); o mesmo preço nos serviços (só o personagem paga; para os outros sai de graça)
  python3 magia_mundo.py praga ALVO [tipo=míngua] ["Nome"]  a bruxa roga uma praga pelo toque (rito de 1 bloco; a dívida sobe a categoria mais 1)
  python3 magia_mundo.py agua N                             o clérigo benze N de água (num santuário; cada uma: 1 de erva Comum e 2 de Mana)
  python3 magia_mundo.py benzer ARMA [paga=N]               o clérigo benze uma arma (num santuário): conta inteira contra o que não tem corpo por 7 dias
  python3 magia_mundo.py tratar PACIENTE [paga=N] [e=OUTRO] trata as feridas de alguém (1 bloco, 1 remédio; um tratamento por paciente por dia; o Trato de Campo do Perito: dois no bloco)
  python3 magia_mundo.py jornal N                           N blocos a serviço do santuário (o salário da mão de fé, até a jornada)
  python3 magia_mundo.py compra BEM N de=QUEM [preco=P]     compra de pessoa a pessoa o que alguém leva (o veneno de lâmina, que a loja não negocia: é crime)
  python3 magia_mundo.py santuario NIVEL|nada "como foi"    o Mestre registra o santuário do lugar (0 a 4)
  python3 magia_mundo.py improviso COISA TAMANHO [PARA] "o que ele faz" [em=ID] [contra=ID]     a magia de improviso: mostra a chance, sem dado; `improviso rola` rola; sozinho, diz o que ele mexe (improviso.py)
FEITICO: de todos: luz acender benzedura conservar remendar aquietar · arcano: seta prender escudo lança-de-fogo bola-de-fogo raio · fé: cura bênção amparo castigo guarda quebrar-maldição
         · verde: raízes espinho névoa afugentar seiva chamar · pacto: mau-olhado medo sangria ler nó praga
         A SEGUNDA LEVA (o nome vale com espaço ou hífen, com ou sem acento): os de luta e os de cena estão em tabelas_feiticos.py, e a ordem de cada um de cena no magia_cena.py; quem ensina cada um: leva_magia.py ver
"""
import math, secrets, sys
import tabelas as T
import tabelas_mundo as M
import tabelas_magia_mundo as W
import estado, ato, corpo, teste, talento
import ganchos as G      # (variedade)

tantos = estado.tantos
FEM = ['Comum', 'Incomum', 'Rara', 'Épica', 'Única', 'Lendária', 'Mítica', 'Primordial']
def _arred(x): return int(math.floor(x + 0.5))
def _nf(f): return T.nome_feitico(f)
A_TRAD = dict(arcano='o arcano', fé='a fé', verde='o verde', pacto='o pacto')      # (a equipe, MAGIA) "é da fé", e não "é do fé"


# ---------- ler a pessoa ----------
def trad_de(p, f):
    """a tradição de um feitiço para esta pessoa: a da tabela; o truque (de todas), a tradição da pessoa, ou o arcano"""
    d = T.FEITICOS[f]['de']
    return (p.get('tradicao') or W.TRUQUE_TRADICAO) if d == 'todas' else d


def mao(p, t): m = p.get('maestria'); return m.get(t, 0) if isinstance(m, dict) else 0
def mao_trata(p): m = mao(p, 'cura'); return max(m, W.TRATAR_MAO[1]) if m >= W.TRATAR_MAO[0] and not p.get('jogador') and (p.get('nivel') or 0) >= W.TRATA_GRAVE_NIVEL else m      # (a equipe, o jogador de ofício) a mão com que se trata ferida


def foco_de(E, pid):
    """o foco em uso (inteiro), ou None"""
    it = estado.pecas(E, pid)['foco']
    return it if it and it['dur'][0] > 0 else None


def bonus_foco(E, pid, t):
    """o que o foco dá na Conjuração desta tradição: o bônus da categoria; o de outra tradição, uma categoria abaixo; sem foco (ou abaixo do Comum), Comum com −4"""
    it = foco_de(E, pid)
    if not it: return W.SEM_FOCO
    c = it['cat'] - (0 if t in T.FOCOS[it['forma']]['de'] else W.FOCO_OUTRO)
    return T.BON[c] + (1 if __import__('bancada').laco_grau(E['gente'][pid], it['id']) else 0) if c >= 0 else W.SEM_FOCO      # (a bancada inteira) o foco que conhece a mão lança com 1 a mais, aqui como na luta


def cat_foco(E, pid, t):
    """a categoria em que o foco rende para esta tradição (a da cura do feitiço): a dele; de outra tradição, uma abaixo; sem foco, Comum"""
    it = foco_de(E, pid)
    return max(0, it['cat'] - (0 if t in T.FOCOS[it['forma']]['de'] else W.FOCO_OUTRO)) if it else 0


def conjuracao(E, pid, t, visivel=False):
    """a Conjuração fora da luta (a base comum, tabelas.conjuracao): a maestria da tradição, o dom nela (o que a pessoa viu, com `visivel`), metade do bônus do atributo
    da tradição, e o foco. A luta tem a dela (a frente da luta)."""
    p = E['gente'][pid]; dom = talento.dom_visto(p, t) if visivel else talento.dom(p, t)
    import atributos, tabelas_atributos as TA               # (a etapa dos atributos) fora da luta, o atributo novo da tradição soma por cima: o arcano, a Inteligência; a fé e o verde, a Sabedoria
    import arvore, povos                                    # (a etapa do Dia 310) o povo: a Conjuração do verde custa ao anão
    return mao(p, t) + dom + arvore.mod(p, 'conjura') + povos.mod(p, 'conjura', trad=t) + T.bonus(p['atributos'][T.TRADICOES[t]]) / 2 + bonus_foco(E, pid, t) + (atributos.por_cima(E, p, TA.CONJURA[t]) if t in TA.CONJURA else 0)


def mana_vista(p):
    """a Mana como a pessoa a vê: (a de agora, a máxima), sem o dom de tradição que ela ainda não viu (o estado.mana_max soma o dom de verdade; a mesa não pode)"""
    return estado.mana(p, visivel=True), estado.mana_max(p, visivel=True)


def diz_mana(p): a, b = mana_vista(p); return f"{a} de {b}"


VOTO_REGRA = dict(lâmina='não pôr em uso arma de corte nem de ponta', pobreza=f'não guardar mais de {W.VOTO_POBREZA} de prata na virada (o resto vai ao santuário)', socorro='não recusar cura pedida')      # o que cada voto proíbe (o comando do voto, o nascimento e a MESA dizem o mesmo)


def diz_votos(): return 'O voto (1 bloco, num santuário) abre a fé, e é um só: ' + ' · '.join(f'`magia_mundo.py voto {k}`: {v}' for k, v in VOTO_REGRA.items()) + '. Quebrado, apaga a Mana e deixa uma marca. Nada mudou.'      # (o jogador de magia) sozinho, o comando pedia "o voto" e só dizia um


def voto_vale(p): v = p.get('voto'); return isinstance(v, dict) and v.get('quebrado') is None
def laco_vale(E, p): l = p.get('laco'); return isinstance(l, dict) and l.get('ermo') in E['lugares']


def poder(E, p, t):
    """por que esta pessoa não tem o poder da tradição (o voto quebrado, sem laço), ou None"""
    if t == 'fé' and not voto_vale(p): return 'a fé pede um voto inteiro (`magia_mundo.py voto`)' + (' (o voto está quebrado)' if isinstance(p.get('voto'), dict) else '')
    if t == 'verde' and not laco_vale(E, p): return 'o verde pede o laço com um ermo (`magia_mundo.py laco ERMO`)'
    return None


def fartura(E, lid):
    """a fartura de um ermo (0 a 1): a média da contagem ÷ o teto das espécies e da matéria dele"""
    l = E['lugares'].get(lid) or {}; xs = []
    for conta, teto in (('bichos', 'teto'), ('coleta', 'coleta_teto')):
        for k, t in (l.get(teto) or {}).items():
            if isinstance(t, (int, float)) and t > 0: xs.append(min(1.0, (l.get(conta) or {}).get(k, 0) / t))
    return sum(xs) / len(xs) if xs else 1.0


def pena_laco(E, pid):
    """o que o laço tira da Conjuração do druida (a luta lê): a fartura do ermo do laço abaixo de 40%, −2; abaixo de 10%, −4"""
    p = E['gente'][pid]
    if p.get('tradicao') != 'verde' or not laco_vale(E, p): return 0
    f = fartura(E, p['laco']['ermo'])
    return next((v for lim, v in W.FARTURA if f < lim), 0)


def lancador(E, pid, f, fora_ok=False):
    """quem lança `f` fora da luta: presente (no lugar onde mora; com `fora_ok`, também na saída ao ermo: o que não gasta bloco), sabe o feitiço, tem a Mana e o poder da tradição"""
    if fora_ok:
        p = E['gente'].get(pid) or sys.exit(f'não há a pessoa "{pid}"')
        if p['estado'] != 'vivo': sys.exit(f"{p['nome']} não age: {estado.morte_diz(E, p)}")
        estado.sem_luta(E); estado.em_cena(E, pid); p = E['gente'][pid]
    else: p = estado.presente(E, pid, 'lançar aqui')
    if (x := getattr(estado.da_etapa('terras'), 'nao_lanca', lambda *a: None)(E, pid)): sys.exit(x)      # (variedade) sem voz ou sem nome, o feitiço não sai
    if G.vale(E) and (cala := __import__('elementos').cala(E, estado.onde(E, pid))): sys.exit(cala)      # (variedade) o lugar onde a magia dorme
    t = trad_de(p, f)
    if f not in (p.get('feiticos') or []) and (f != 'quebrar-maldição' or pode_quebrar(E, p)): sys.exit(f"{p['nome']} não sabe {_nf(f)}" + (f': {pode_quebrar(E, p)}' if f == 'quebrar-maldição' else ''))
    pq = poder(E, p, t)
    if pq: sys.exit(f"{p['nome']} não tem o poder: {pq}")
    custo = __import__('unica_gente').mana(E, p, f, T.FEITICOS[f]['mana']) if fora_ok else T.FEITICOS[f]['mana']      # (a etapa 310, a parte 10) as únicas: a conta que o lancar cobra
    import dons                                             # (a conferência do Dia 59) o feitiço do `lancar` (fora_ok) de quem jurou o Sangue no Feitiço não pede Mana: paga com o braço. O rito, sim
    if estado.mana(p) < custo and not (fora_ok and dons.jura(p) == 'sangue_feitico'): sys.exit(f"{_nf(f).capitalize()} custa {custo} de Mana; {p['nome']} tem {diz_mana(p)}")
    return p


def sobe(E, pid, t):
    """a maestria de uma tradição (ou da cura) sobe pela tabela das armas (40, 160, 500, 1.500 blocos), vezes o talento, até o teto dele; de Mestre para cima, com um FEITO
    que o Mestre registra (marca.feito_TRADICAO)"""
    p = p0 = E['gente'][pid]; tem = mao(p, t); bl = (p.get('treino') or {}).get(t, 0); txt = ''; sob = ''; gns = []
    for grau in sorted(M.MAESTRIA_BLOCOS):
        quer = talento.pede(p, t, M.MAESTRIA_BLOCOS, grau)
        if grau <= tem: continue
        if quer is None:
            if bl >= M.MAESTRIA_BLOCOS[grau]: txt = f" (a mão não sobe mais em {t}: o talento para em {T.MAESTRIAS[talento.teto(p, t)]})"
            break
        if bl < quer: continue
        if grau >= M.MAESTRIA_FEITO and (p.get('marca') or {}).get(f'feito_{t}', 0) < grau: txt = f' (tem os blocos para {T.MAESTRIAS[grau]} em {t}; falta o feito)'; break
        import nivel                                       # (a parte 2, fase 3) o grau novo é feito: a experiência, o vício do Treinado
        gn = nivel.grau_novo(E, pid, t, grau); gns += gn
        estado.aplica(E, 'treinar', [['pessoa', pid, 'maestria.' + t, 'poe', grau]] + gn, onde=p['lugar'], quem=[pid], texto=f"{p['nome']} chega a {T.MAESTRIAS[grau]} em {t}")
        p = E['gente'][pid]; tem = grau; sob += f'. MAESTRIA: {T.MAESTRIAS[grau]} em {t}'
    fr_n = __import__('nivel').frase_de(E, pid, p0, gns) if gns else ''      # (a conferência do Dia 59) os graus de uma vez: as frases juntas, e a experiência de todos numa frase só (a subida e o dom que acordou)
    return sob + (f' ({fr_n})' if fr_n else '') + txt


def _junto(E, pid, alvo):
    """o alvo de um feitiço ou de um rito: a própria pessoa, ou quem está com ela, vivo"""
    if alvo == 'eu': alvo = estado.eu(E) or alvo            # (a equipe, o jogador de ofício) a tela ensina `tratar eu` e `alvo=eu`, e o id "eu" é o do primeiro personagem: a quem nasceu depois, "Ferord morreu"
    if alvo in (None, pid): return pid
    q = E['gente'].get(alvo) or sys.exit(estado.falta_pessoa(alvo))
    if q['estado'] != 'vivo': sys.exit(f"{q['nome']} {estado.morte_diz(E, q)}")
    if estado.onde(E, alvo) != estado.onde(E, pid): sys.exit(f"{q['nome']} não está com {E['gente'][pid]['nome']}")
    estado.em_cena(E, alvo); return alvo


def preco_dito(v, o_que='paga='):
    """o preço que alguém combina (paga=, preco=): um número inteiro de prata, 0 ou mais. Recusa o resto com uma frase simples, antes de montar o evento."""
    if isinstance(v, bool) or not ((isinstance(v, int) and v >= 0) or (isinstance(v, str) and v.strip().isdigit())):
        sys.exit(f'o preço ({o_que}) é um número inteiro de prata, 0 ou mais (veio "{v}")')
    return int(v)


def _altar(E, f, *a):      # (variedade) os lados do Altar e do Adro
    return getattr(__import__('ramos_altar'), f)(E, *a) if __import__('ganchos').vale(E) and __import__('ramos').PARTES else None


def preco_servico(E, de, para, tabela, paga_=None):
    """O PREÇO DE UM SERVIÇO DE PESSOA A PESSOA, de quem é ajudado (`de`) para quem presta (`para`). SÓ O PERSONAGEM PAGA SERVIÇO: a gente do mundo não procura serviço
    sozinha nesta etapa (REGRAS 14.7 e 16.7), e o que se faz por ela sai sem cobrança (com paga=, recusa). O personagem paga o preço da tabela, ou o combinado (paga=, 0 ou mais)."""
    dito = None if paga_ is None else preco_dito(paga_)
    if de == para: return 0
    if (nao := _altar(E, 'nao_serve', de, para)): sys.exit(nao)      # (variedade) o interdito
    if de != estado.eu(E):
        if dito: sys.exit(f"{E['gente'][de]['nome']} não paga o serviço: a gente do mundo não procura serviço sozinha, e o que se faz por ela sai sem cobrança (tire o paga=)")
        return 0
    return tabela if dito is None else dito


def _paga(E, de, para, preco):
    """a paga de um serviço, de pessoa a pessoa (a prata só muda de mão; o preço sai do preco_servico). Recusa se quem paga não tem."""
    if de == para or not preco: return []
    q = E['gente'][de]
    if q['moedas'] < preco: sys.exit(f"o serviço custa {preco} de prata; {q['nome']} tem {q['moedas']}")
    return [['pessoa', de, 'moedas', 'soma', -preco], ['pessoa', para, 'moedas', 'soma', preco]]


def _rito(E, pid, mais, texto, com=(), esforco='leve'):
    """o bloco do rito (1 bloco leve); recusa se o corpo não deixou fazer"""
    n, pq = ato.passa(E, pid, W.RITO_BLOCOS, 'rito', esforco=esforco, mais=lambda i: mais, com=tuple(c for c in com if c != pid), texto=texto, uso='prece')
    if not n: sys.exit(f"o rito não se fez: {pq}")
    return pq


# ---------- estudar ----------
def _fonte(E, pid, f, t, fonte):
    """confere a fonte do estudo e diz quem ensina (ou None). fonte: {'com': id} | {'escrito': id} | 'santuario' | 'ermo' | (fase 5b, só o grau 5) {'tumulo': id do morto}"""
    __import__('leva_magia').fecha_fonte(E, pid, f, t, fonte)
    p = E['gente'][pid]
    if T.FEITICOS[f].get('var') and fonte in ('santuario', 'ermo'): sys.exit(f"{_nf(f).capitalize()} não se aprende {'em santuário nenhum' if fonte == 'santuario' else 'no ermo do laço'}: só com quem o sabe, por um escrito, ou no lugar dele")      # (variedade)
    if T.FEITICOS[f]['grau'] >= W.GRAU5_GRAU:                 # (fase 5b) O GRAU 5: ninguém vivo ensina; só o escrito achado ou o túmulo de um mestre morto
        if isinstance(fonte, dict) and fonte.get('tumulo'):
            mid = fonte['tumulo']; m = E['gente'].get(mid) or sys.exit(f'não há a pessoa "{mid}"')
            if m.get('estado') != 'morto': sys.exit(f"{m['nome']} vive: o grau 5, ninguém vivo ensina (o túmulo é de um mestre morto)")
            if m.get('lugar') != p['lugar']: sys.exit(f"o túmulo de {m['nome']} não é aqui: estuda-se no lugar dele")
            if f not in (m.get('feiticos') or []): sys.exit(f"{m['nome']} não sabia {_nf(f)}: o túmulo não ensina o que o morto não sabia")
            return None
        if not (isinstance(fonte, dict) and fonte.get('escrito')): sys.exit(f"{_nf(f).capitalize()} é de grau 5: ninguém vivo o ensina (só um escrito achado, escrito=ITEM, ou o túmulo de um mestre morto, tumulo=PESSOA)")
    if isinstance(fonte, dict) and fonte.get('com'):
        mid = fonte['com']; m = E['gente'].get(mid) or sys.exit(f'não há a pessoa "{mid}"')
        if mid == pid: sys.exit('ninguém se ensina: estude por um escrito, num santuário ou no ermo do laço')
        if m['estado'] != 'vivo' or m['lugar'] != p['lugar'] or estado.fora(E, mid): sys.exit(f"{m['nome']} não está aqui para ensinar")
        if f not in (m.get('feiticos') or []): sys.exit(f"{m['nome']} não sabe {_nf(f)}: não ensina o que não sabe")
        if T.FEITICOS[f].get('var') and (pq := __import__('elementos_var').nao_ensina(E, mid, pid, f)): sys.exit(pq)      # (variedade)
        return mid
    if isinstance(fonte, dict) and fonte.get('escrito'):
        it = E['itens']['itens'].get(fonte['escrito']) or sys.exit(f"não há o item \"{fonte['escrito']}\" no Livro de Itens")
        if it.get('dono') != pid or it.get('tipo') != 'escrito': sys.exit(f"{it['nome']} não é um escrito de {p['nome']}")
        if f not in it.get('feiticos', []): sys.exit(f"{it['nome']} não ensina {_nf(f)} (ensina: {', '.join(_nf(x) for x in it['feiticos'])})")
        return None
    if fonte == 'santuario':
        if t != 'fé': sys.exit('o santuário ensina os feitiços da fé')
        if E['lugares'][p['lugar']].get('santuario') is None: sys.exit(f"{E['lugares'][p['lugar']]['nome']} não tem santuário")
        if not voto_vale(p): sys.exit(f"o santuário ensina a quem tem voto: {p['nome']} não tem (`magia_mundo.py voto`)")
        return None
    if fonte == 'ermo':
        if t != 'verde': sys.exit('o ermo do laço ensina os feitiços do verde')
        if not laco_vale(E, p): sys.exit(f"{p['nome']} não tem laço com ermo nenhum (`magia_mundo.py laco ERMO`)")
        e = p['laco']['ermo']; perto = lambda l: [x for x in l.get('vizinhos') or [] if (E['lugares'].get(x) or {}).get('tipo') == 'ermo']
        if e not in perto(E['lugares'][p['lugar']]):                # (o jogador de magia) o mato do laço ensina de perto: estudava-se o verde numa taverna a dias dele
            onde = next((l for k, l in sorted(E['lugares'].items()) if l.get('tipo') not in ('ermo', 'estrada', 'masmorra') and e in perto(l)), None); aqui = perto(E['lugares'][p['lugar']])
            sys.exit(f"{E['lugares'][e]['nome']}, o ermo do laço, está longe daqui: ele ensina a quem está ao pé dele" + (f", em {onde['nome']}" if onde else '') + (f"; ou faça o laço com um ermo daqui (`magia_mundo.py laco {aqui[0]}`, 1 bloco)" if aqui else ''))
        return None
    if fonte == 'lugar' and G.vale(E):      # (variedade) o chão que puxa a essência ensina o feitiço dela
        if not __import__('elementos').ensina(E, p['lugar'], f, pid): sys.exit(f"que se saiba, nem {E['lugares'][p['lugar']]['nome']} nem o ermo ao lado ensina {_nf(f)}: um lugar só ensina a quem já viu o que ele puxa (`elementos.py prova`)")      # (variedade)
        return None      # (variedade)
    sys.exit('diga de onde vem o estudo: com=PESSOA (quem ensina), escrito=ITEM, santuario (a fé) ou ermo (o verde)')


def estudar(E, pid, f, fonte, blocos=None):
    """estuda um feitiço, bloco a bloco (leve): cada bloco conta como treino da tradição; quem ensina cobra o salário dele por bloco, dentro da jornada dele.
    Para quando aprende, quando acabam os blocos pedidos, quando quem ensina não ensina mais hoje, ou quando o corpo pede."""
    if f not in T.FEITICOS: sys.exit(f'feitiço desconhecido: "{f}" (os que há: {T.os_que_ha()})')
    p = estado.presente(E, pid, 'estudar aqui')
    if f in (p.get('feiticos') or []): sys.exit(f"{p['nome']} já sabe {_nf(f)}")
    t = trad_de(p, f); tem_t = p.get('tradicao')
    if tem_t and t != tem_t and T.FEITICOS[f]['de'] != 'todas': sys.exit(f"{p['nome']} segue {A_TRAD[tem_t]}: uma tradição por pessoa ({_nf(f)} é d{A_TRAD[t]})")
    if not tem_t and t != 'arcano' and T.FEITICOS[f]['de'] != 'todas':
        sys.exit(f"{_nf(f).capitalize()} é d{A_TRAD[t]}: entra-se {'nela' if t == 'fé' else 'nele'} " + dict(fé='pelo voto, num santuário (`magia_mundo.py voto`)', verde='pelo laço com um ermo (`magia_mundo.py laco ERMO`)', pacto='pelo pacto (`magia_mundo.py pacto`)')[t])
    pq = poder(E, p, t) if T.FEITICOS[f]['de'] != 'todas' else None
    if pq: sys.exit(f"{p['nome']} não tem o poder: {pq}")
    if T.FEITICOS[f]['grau'] >= W.GRAU5_GRAU:                 # (fase 5b) A PORTA do grau 5: a mão Lendária na tradição e um feito de tradição (o Mestre o registra: marca.feito5_TRADICAO)
        if mao(p, t) < W.GRAU5['mao']: sys.exit(f"{_nf(f).capitalize()} é de grau 5: pede a mão de {T.MAESTRIAS[W.GRAU5['mao']]} no {t} ({p['nome']} tem a de {T.MAESTRIAS.get(mao(p, t), 'Leigo')})")
        if not (p.get('marca') or {}).get(f'feito5_{t}'): sys.exit(f"{_nf(f).capitalize()} é de grau 5: pede um feito de tradição no {t} (o feito que vira notícia, diante de alguém com nome; o Mestre o registra: marca.feito5_{t})")
    mestre = _fonte(E, pid, f, t, fonte); grau = T.FEITICOS[f]['grau']; quer = talento.blocos(p, t, W.ESTUDO[grau])
    import atributos; quer = __import__('unica_gente').estudo(E, pid, t, atributos.estudo(E, pid, quer, mestre)); quer = __import__('elementos').estudo_lugar(quer) if fonte == 'lugar' else quer      # (variedade) no lugar que puxa, mais metade · (a etapa dos atributos) a Inteligência encurta o estudo; com quem ensina, a Empatia também (até 40%)
    preco = M.SALARIO[E['gente'][mestre].get('grau_oficio', 'diarista')] if mestre else 0
    import ensino; lic = ensino.conta(E, pid, mestre, f) if mestre else dict(prata=0, servico=0, diz=''); preco = lic['prata']; serviu = 0      # (a equipe, MAGIA) quem criou o personagem não cobra o primeiro; o pedido ganho na fala vale
    abriu = ''; feitos = 0; pq = None; pagou = 0; alvo = None if blocos is None else int(blocos)
    while alvo is None or feitos < alvo:
        p = E['gente'][pid]; ja = int(((p.get('marca') or {}).get('estudo') or {}).get(f, 0))
        if ja >= quer: break
        if fonte == 'lugar' and (pq := __import__('elementos').so_de_noite(E, pid, f, ja, quer)): break      # (variedade)
        if mestre:
            m = E['gente'][mestre]
            if ato.jornada(E, mestre) >= M.JORNADA: pq = f"{m['nome']} já deu a jornada de hoje ({M.JORNADA} blocos pagos): ensina de novo amanhã"; break
            if p['moedas'] < preco: pq = f"a lição custa {preco} de prata por bloco; {p['nome']} tem {p['moedas']}" + ensino.caminho(E, pid, mestre, f); break
        def mais(i, ja=ja):
            est = dict((E['gente'][pid].get('marca') or {}).get('estudo') or {}); est[f] = ja + 1
            ef = [['pessoa', pid, 'treino.' + t, 'soma', 1], ['pessoa', pid, 'marca.estudo', 'poe', est]]
            if not E['gente'][pid].get('tradicao') and T.FEITICOS[f]['de'] != 'todas': ef.append(['pessoa', pid, 'tradicao', 'poe', t])
            if mestre: ef += [['pessoa', pid, 'moedas', 'soma', -preco], ['pessoa', mestre, 'moedas', 'soma', preco], ['pessoa', mestre, 'marca.jornada_dia', 'poe', E['relogio']['dia']], ['pessoa', mestre, 'marca.jornada', 'poe', ato.jornada(E, mestre) + 1]]
            if fonte == 'lugar': ef += __import__('elementos').noite_ef(E, pid, f)      # (variedade)
            ef += ensino.comeca(E, pid, mestre, f)          # (a equipe, MAGIA) a escolha do primeiro feitiço da casa
            return ef
        n, pq = ato.passa(E, pid, 1, 'estudar', esforco=W.ESTUDO_ESFORCO, mais=mais, com=(mestre,) if mestre else (), texto=f"{p['nome']} estuda {_nf(f)}" + (f" com {E['gente'][mestre]['nome']}" if mestre else ''), uso='estudo')
        feitos += n; pagou += preco * n
        if n and lic['servico'] and E['gente'][pid]['estado'] == 'vivo':      # (a equipe, MAGIA) o combinado em serviço: cada lição se paga com trabalho na casa de quem ensina
            s, pqs = ato.passa(E, pid, lic['servico'], 'trabalhar', esforco='leve', texto=f"{p['nome']} paga a lição em serviço, na casa de {E['gente'][mestre]['nome']}"); serviu += s; pq = pq or pqs
        if not n or pq: break
    p = E['gente'][pid]; ja = int(((p.get('marca') or {}).get('estudo') or {}).get(f, 0)); txt = f"{p['nome']} estuda {_nf(f)} {tantos(feitos, 'bloco')}" + (f" (pagou {pagou} de prata)" if pagou else '')
    if feitos and lic['diz']: txt += f" ({lic['diz']}" + (f"; pagou com {tantos(serviu, 'bloco')} de trabalho" if serviu else '') + ')'      # (a equipe, MAGIA)
    if ja >= quer and p['estado'] == 'vivo':
        est = dict((p.get('marca') or {}).get('estudo') or {}); est.pop(f, None)
        estado.aplica(E, 'estudar', [['pessoa', pid, 'feitico', 'aprende', f], ['pessoa', pid, 'marca.estudo', 'poe', est]] + ensino.acaba(E, pid, f) + (__import__('elementos').sotaque_ef(E, pid, f) if fonte == 'lugar' else []), onde=p['lugar'], quem=[pid], texto=f"{p['nome']} aprende {_nf(f)}")      # (variedade)
        txt += f". APRENDEU {_nf(f).upper()}"; abriu = __import__('elementos_var').aprendeu(E, pid, f)      # (variedade) a página inteira, na hora
    elif p['estado'] == 'vivo': txt += f": {ja} de {quer} blocos"
    if feitos and not tem_t and p.get('tradicao'): txt += f". {p['nome']} ENTRA N{A_TRAD[p['tradicao']].upper()}: uma tradição por pessoa, e as outras três se fecham"      # (a equipe, MAGIA) isto acontecia calado
    return dict(feitos=feitos, aprendeu=ja >= quer, texto=txt + sobe(E, pid, t) + (f'. PAROU: {pq}' if pq else '.') + abriu)      # (variedade)


def aprende(E, pid, f, como=''):
    """o Mestre (ou o gerador) registra que alguém sabe um feitiço (evento "mestre"); quem não segue tradição passa a seguir a do feitiço (o truque não muda a tradição)"""
    if f not in T.FEITICOS: sys.exit(f'feitiço desconhecido: "{f}" (os que há: {T.os_que_ha()})')
    p = E['gente'].get(pid) or sys.exit(f'não há a pessoa "{pid}"'); t = T.FEITICOS[f]['de']
    if p.get('tradicao') and t not in ('todas', p['tradicao']): sys.exit(f"{p['nome']} segue {A_TRAD[p['tradicao']]}: {_nf(f)} é d{A_TRAD[t]}")
    ef = [['pessoa', pid, 'feitico', 'aprende', f]] + ([['pessoa', pid, 'tradicao', 'poe', t]] if not p.get('tradicao') and t != 'todas' else [])
    if not estado.aplica(E, 'mestre', ef, onde=p['lugar'], quem=[pid], texto=f"{p['nome']} sabe {_nf(f)}" + (f': {como}' if como else '')): return f"{p['nome']} já sabia {_nf(f)}."
    return f"{p['nome']} sabe {_nf(f)}." + __import__('elementos_var').aprendeu(E, pid, f)      # (variedade)


# ---------- entrar numa tradição ----------
def _entra(E, p, t):
    if p.get('tradicao') and p['tradicao'] != t: sys.exit(f"{p['nome']} segue {A_TRAD[p['tradicao']]}: uma tradição por pessoa")


def voto(E, pid, qual):
    """o voto da fé, feito num santuário (1 bloco): a pessoa entra na fé (ou renova o voto, se o antigo quebrou e a marca dele já saiu)"""
    if qual not in M.VOTOS: sys.exit(f'o voto é um de: {", ".join(M.VOTOS)}')
    p = estado.presente(E, pid, 'fazer voto aqui'); _entra(E, p, 'fé'); lid = p['lugar']
    if E['lugares'][lid].get('santuario') is None: sys.exit(f"{E['lugares'][lid]['nome']} não tem santuário: o voto se faz num")
    if voto_vale(p): sys.exit(f"{p['nome']} já tem o voto {p['voto']['qual']}")
    if any(m.get('de') == 'juramento' for m in p.get('maldicoes') or [] if isinstance(m, dict)): sys.exit(f"{p['nome']} ainda carrega a marca do voto quebrado: só depois da penitência")
    arma = estado.pecas(E, pid)['arma']; arma2 = estado.pecas(E, pid)['arma2']
    if qual == 'lâmina' and any(a and __import__('armas_var').golpe_de(a) in W.VOTO_LAMINA for a in (arma, arma2)): sys.exit('o voto da lâmina pede as mãos sem fio nem ponta: guarde a arma antes (`ato.py tirar ITEM`)')      # (variedade)
    da = 'do' if qual == 'socorro' else 'da'
    _rito(E, pid, [['pessoa', pid, 'tradicao', 'poe', 'fé'], ['pessoa', pid, 'voto', 'poe', dict(qual=qual, santuario=lid, dia=E['relogio']['dia'])]], f"{p['nome']} faz o voto {da} {qual}")
    return f"{p['nome']} faz o voto {da} {qual} {estado.em(E, lid)}: {VOTO_REGRA[qual]}. Quebrar o voto apaga a Mana e deixa uma marca."


def diz_laco(E, pid):
    """(o jogador de magia) `laco` sozinho: o laço que ele tem e os ermos daqui com que se pode fazer um (a tela dava de exemplo um ermo que não existe)"""
    p = E['gente'][pid]; tem = p['laco']['ermo'] if laco_vale(E, p) else None; perto = [k for k in E['lugares'][p['lugar']].get('vizinhos') or [] if E['lugares'][k].get('tipo') == 'ermo' and k != tem]
    return ((f"{p['nome']} tem laço com {E['lugares'][tem]['nome']} (fartura {fartura(E, tem):.0%}). O laço é um só: fazer outro larga este. " if tem else 'O laço (1 bloco) abre o verde, e a força dele segue a fartura do ermo. ')
            + ('Daqui: ' + ' · '.join(f"`magia_mundo.py laco {k}`: {E['lugares'][k]['nome']} (fartura {fartura(E, k):.0%})" for k in perto) if perto else 'Não há ' + ('outro ' if tem else '') + 'ermo ao pé daqui') + '. Nada mudou.')


def laco(E, pid, ermo):
    """o laço do verde com um ermo vizinho (1 bloco): a Mana do druida volta em dobro no ermo, e a força dele segue a fartura do ermo"""
    p = estado.presente(E, pid, 'fazer o laço'); _entra(E, p, 'verde')
    l = E['lugares'].get(ermo) or sys.exit(f'não há o lugar "{ermo}"')
    if l.get('tipo') != 'ermo': sys.exit(f"{l['nome']} não é ermo: o laço é com o mato, o brejo, a serra")
    if ermo not in (E['lugares'][p['lugar']].get('vizinhos') or []): sys.exit(f"{l['nome']} não é vizinho {estado.de(E, p['lugar'])}")
    if laco_vale(E, p) and p['laco']['ermo'] == ermo: sys.exit(f"{p['nome']} já tem laço com {l['nome']}")
    velho = p['laco']['ermo'] if laco_vale(E, p) else None
    _rito(E, pid, [['pessoa', pid, 'tradicao', 'poe', 'verde'], ['pessoa', pid, 'laco', 'poe', dict(ermo=ermo, dia=E['relogio']['dia'])]], f"{p['nome']} faz o laço com {l['nome']}")
    return f"{p['nome']} faz o laço com {l['nome']} (fartura {fartura(E, ermo):.0%})." + (f" O laço com {E['lugares'][velho]['nome']} acabou." if velho else '') + f" Se o ermo for caçado até o fim, a força do laço cai."


def pacto(E, pid):
    """o pacto (no escuro; 1 bloco): a pessoa entra no pacto, e nasce devendo"""
    p = estado.presente(E, pid, 'fazer o pacto'); _entra(E, p, 'pacto')
    if p.get('tradicao') == 'pacto': sys.exit(f"{p['nome']} já tem o pacto")
    if E['relogio']['bloco'] not in W.PACTO_BLOCOS: sys.exit('o pacto se faz no escuro: na madrugada ou na noite')
    _rito(E, pid, [['pessoa', pid, 'tradicao', 'poe', 'pacto'], ['pessoa', pid, 'divida', 'soma', W.PACTO_ABRE]], f"{p['nome']} faz um rito no escuro")
    return f"{p['nome']} faz o pacto: deve {W.PACTO_ABRE}. A dívida acima de {p['atributos']['Vontade'] // W.DIVIDA_LIMITE} vira maldição."


# ---------- a Mana fora da luta ----------
def bloco(E, pid, esforco, dorme):
    """os efeitos de UM bloco em quem age, vai junto ou espera: a volta da Mana (pela tradição) e a seiva que dobra a cura da noite. Quem tem a Mana cheia não ganha efeito:
    a pessoa comum (sem magia) passa o bloco igual a hoje."""
    p = E['gente'][pid]
    if p.get('estado') != 'vivo': return []
    ef = []; mk = p.get('marca') or {}; t = estado.agora(E)
    sv = mk.get('seiva')
    if dorme and isinstance(sv, int) and not isinstance(sv, bool) and sv >= t:             # a seiva: a cura deste bloco dormido vale em dobro (as mesmas condições da noite)
        dia = E['relogio']['dia']; curou = mk.get('curou', 0) if mk.get('curou_dia') == dia else 0
        if p['corpo']['fome'] < M.LIMIARES['fome'][0] and curou < M.CURA_DIA and p['pv'] < estado.pv_max(p) and corpo.passo_maldicao(p) < M.MALDICAO_SEM_NOITE:
            ef.append(['pessoa', pid, 'pv', 'soma', max(1, int(estado.pv_max(p) * M.CURA_BLOCO)) * (W.SEIVA - 1)])
    fg = mk.get('fogo')
    if dorme == 'chao' and isinstance(fg, int) and not isinstance(fg, bool) and fg > t:      # (a etapa do Dia 310) o fogo aceso: o chão descansa como a cama (nunca mais que ela)
        N = W.TRUQUES['acender']; import tabelas_atributos as TA
        sab = TA.sono(__import__('atributos').le(E, p, 'Sabedoria')) if estado.doze(E) else 0
        if p.get('dom_raro') != 'sono_lebre' and M.SONO_CHAO + N['sono'] >= M.SONO_CAMA: ef.append(['pessoa', pid, 'sono', 'soma', N['sono']])
        if M.SONO_CHAO - sab + N['cansaco'] >= M.CANSACO_CAMA: ef.append(['pessoa', pid, 'cansaco', 'soma', N['cansaco']])
    if p.get('mana') is None or corpo.passo_maldicao(p) >= M.MALDICAO_SEM_SARAR: return ef      # a Mana que não está escrita é a cheia; a maldição do passo 4 não a deixa voltar
    q = _volta(p, estado.mana_max(p), estado.mana(p), esforco, dorme, E['lugares'].get(estado.onde(E, pid), {}).get('tipo'))
    if q > 0: ef.append(['pessoa', pid, 'mana', 'soma', q])
    return ef


def _volta(p, mx, m, esforco, dorme, tipo):
    """a Mana que UM bloco devolve fora da luta, da Mana `m` de agora (máxima `mx`): dormindo um quarto da máxima, descansando um oitavo, acordado e leve 1, pesado nada;
    o druida em dobro no ermo e a metade entre muros (`tipo`: o tipo do lugar onde está); a bruxa, sozinha só até a metade. O clérigo, nunca (só a prece).
    (A parte 2, fase 3: quem jurou o SANGUE NO FEITIÇO, nunca: a Mana dele só volta pela poção e pelo rito, a prece e o rito no escuro, DESENHO 7.8.)"""
    import dons
    tr = p.get('tradicao')
    if m >= mx or tr == 'fé' or dons.jura(p) == 'sangue_feitico': return 0
    q = max(1, _arred(mx * W.MANA_DORME)) if dorme else max(1, _arred(mx * W.MANA_DESCANSO)) if esforco == 'descanso' else W.MANA_ACORDADO.get(esforco, 0)
    if tr == 'verde':
        if tipo == 'ermo': q = _arred(q * W.MANA_ERMO)
        elif tipo in W.MUROS: q = int(q * W.MANA_MUROS)
    if tr == 'pacto': q = max(0, min(q, int(mx * W.PACTO_SOZINHA) - m))
    return q


def casa(E, pid, noites):
    """O DESCANSO EM CASA (o gancho "casa": corpo.casa chama, no evento em que quem NÃO é o personagem volta à cena): a Mana que voltou nas `noites` (dias inteiros) que a pessoa
    passou em casa, fora de cena. Cada dia vale CASA_SONO blocos dormidos e o resto acordado, parado, pela regra de cada bloco (o druida segue o lugar onde mora; a bruxa,
    sozinha, só até a metade); o clérigo de voto inteiro reza a prece do dia em casa (no santuário enche; longe dele, a metade). A maldição do passo 4 não deixa voltar."""
    p = E['gente'][pid]
    if not noites or p.get('mana') is None or corpo.passo_maldicao(p) >= M.MALDICAO_SEM_SARAR: return []
    mx = estado.mana_max(p); m0 = m = estado.mana(p); lid = p['lugar']; tipo = E['lugares'].get(lid, {}).get('tipo')
    for _ in range(noites):
        if m >= mx: break
        if p.get('tradicao') == 'fé':
            if not voto_vale(p): break
            m = mx if E['lugares'].get(lid, {}).get('santuario') is not None else min(mx, m + int(mx * W.PRECE_FORA))
            continue
        for k in range(M.CASA_NOITE):
            m = min(mx, m + _volta(p, mx, m, W.CASA_ESFORCO, k < W.CASA_SONO, tipo))
    if m <= m0: return []
    return [['pessoa', pid, 'mana', 'soma', m - m0]] + ([['pessoa', pid, 'marca.prece_dia', 'poe', E['relogio']['dia']]] if p.get('tradicao') == 'fé' else [])      # a prece de hoje foi a de casa


def prece(E, pid):
    """a prece do clérigo (1 bloco, uma por dia): no santuário a Mana enche; fora dele, volta a metade da máxima"""
    p = estado.presente(E, pid, 'rezar aqui')
    if p.get('tradicao') != 'fé': sys.exit(f"{p['nome']} não segue a fé: a prece é do clérigo")
    pq = poder(E, p, 'fé')
    if pq: sys.exit(f"{p['nome']} não tem o poder: {pq}")
    if (p.get('marca') or {}).get('prece_dia') == E['relogio']['dia']: sys.exit(f"{p['nome']} já rezou hoje: a prece é uma por dia")
    if corpo.passo_maldicao(p) >= M.MALDICAO_SEM_SARAR: sys.exit(f"a maldição de {p['nome']} não deixa a Mana voltar (passo {corpo.passo_maldicao(p)})")
    santo = E['lugares'][p['lugar']].get('santuario') is not None; mx = estado.mana_max(p); m0 = estado.mana(p); antes = diz_mana(p)
    q = mx - m0 if santo else min(mx - m0, int(mx * W.PRECE_FORA))
    _rito(E, pid, [['pessoa', pid, 'marca.prece_dia', 'poe', E['relogio']['dia']], ['pessoa', pid, 'treino.fé', 'soma', 1]] + ([['pessoa', pid, 'mana', 'soma', q]] if q else []), f"{p['nome']} reza")
    return f"{p['nome']} reza {'no santuário' if santo else 'longe do santuário'}: Mana {antes} → {diz_mana(E['gente'][pid])}" + sobe(E, pid, 'fé')


def paga(E, pid, n, com='pv'):
    """a bruxa paga a Mana acima da metade (rito de 1 bloco): 2% do PV máximo por ponto, ou 1 de dívida a cada 4 pontos"""
    p = estado.presente(E, pid, 'pagar a Mana')
    if p.get('tradicao') != 'pacto': sys.exit(f"{p['nome']} não tem pacto: a Mana dela volta sozinha")
    n = int(n); mx = estado.mana_max(p); m0 = estado.mana(p); n = min(n, mx - m0); antes = diz_mana(p)
    if n < 1: sys.exit(f"a Mana de {p['nome']} já está cheia ({antes})")
    if com == 'pv':
        custo = math.ceil(n * W.PACTO_PV * estado.pv_max(p))
        if custo >= p['pv']: sys.exit(f"{n} de Mana custam {custo} de PV; {p['nome']} tem {p['pv']}: o pacto não cobra a vida inteira")
        ef = [['pessoa', pid, 'pv', 'soma', -custo]]; diz = f"{custo} de PV"
    elif com == 'divida': custo = math.ceil(n / W.PACTO_DIVIDA); ef = [['pessoa', pid, 'divida', 'soma', custo]]; diz = f"{custo} de dívida"
    else: sys.exit('paga-se em pv ou em divida')
    _rito(E, pid, ef + [['pessoa', pid, 'mana', 'soma', n]], f"{p['nome']} faz um rito no escuro")
    return f"{p['nome']} paga {diz}: Mana {antes} → {diz_mana(E['gente'][pid])}" + (f" (dívida {E['gente'][pid].get('divida', 0)})" if com == 'divida' else '')


def paga_divida(E, pid, n, com='pv'):
    """a bruxa paga a dívida (rito de 1 bloco): 1 ponto a cada 5% do PV máximo, ou a cada 4 de osso ou de erva da categoria do foco"""
    p = estado.presente(E, pid, 'pagar a dívida'); n = int(n); dv = p.get('divida') or 0
    if n < 1 or not dv: sys.exit(f"{p['nome']} não deve nada" if not dv else 'diga quanto pagar (1 ou mais)')
    n = min(n, dv)
    if com == 'pv':
        custo = n * max(1, math.ceil(W.DIVIDA_PV * estado.pv_max(p)))
        if custo >= p['pv']: sys.exit(f"pagar {n} custa {custo} de PV; {p['nome']} tem {p['pv']}")
        ef = [['pessoa', pid, 'pv', 'soma', -custo]]; diz = f"{custo} de PV"
    elif com in ('osso', 'erva'):
        foco = foco_de(E, pid); c = min(foco['cat'], M.MATERIA_ATE) if foco else 0; chave = M.materia(com, c); custo = n * W.DIVIDA_MATERIA
        if (p.get('carga') or {}).get(chave, 0) < custo: sys.exit(f"pagar {n} queima {custo} de {estado.nome_bem(chave)}; {p['nome']} leva {(p.get('carga') or {}).get(chave, 0)}")
        ef = [['pessoa', pid, 'carga.' + chave, 'soma', -custo]]; diz = f"{custo} de {estado.nome_bem(chave)} queimados"
    else: sys.exit('a dívida paga-se em pv, osso ou erva')
    _rito(E, pid, ef + [['pessoa', pid, 'divida', 'soma', -n]], f"{p['nome']} faz um rito no escuro")
    out = f"{p['nome']} paga {n} da dívida ({diz}): deve {E['gente'][pid].get('divida', 0)}"
    import maldicao
    for x in maldicao.confere(E, pid): out += '\n' + x
    return out


# ---------- lançar fora da luta ----------
def d(lados): return secrets.randbelow(lados) + 1


def lancar(E, pid, f, alvo=None, paga_=None, op=None):
    """lança fora da luta (não gasta bloco): a cura, a bênção (antes da luta) e a seiva (dobra a cura da noite). Os ritos têm comando próprio; o que fora da luta não
    muda número (a luz, o amparo, os de ataque) é recusado antes de gastar."""
    if f not in T.FEITICOS: sys.exit(f'feitiço desconhecido: "{f}"')
    if (op or {}).get('outro'): return __import__('elementos_var').outro(E, pid, f, alvo, op) or sys.exit(f"{_nf(f).capitalize()} não tem segundo uso. Nada se gasta")      # (variedade)
    if (op or {}).get('conta') and f not in __import__('magia_cena').ROLA and (f in __import__('tabelas_feiticos').CENA or f in T.TRUQUES or f in ('cura', 'bênção', 'seiva')): sys.exit(f"{_nf(f).capitalize()} não rola dado: sai sempre, por {T.FEITICOS[f]['mana']} de Mana" + __import__('elementos_var').custa_fora(E, pid, f, alvo))      # (variedade) e o que mais custa
    if f in __import__('tabelas_feiticos').CENA: return __import__('magia_cena').lanca(E, pid, f, alvo, paga_, op) + (__import__('elementos_var').usou_truque(E, pid, f) if f in T.TRUQUES else '')      # (a segunda leva) a magia da cena · (variedade) o segundo uso
    if f in ('quebrar-maldição', 'ler', 'praga'): sys.exit(f"{_nf(f).capitalize()} é rito: `" + {'quebrar-maldição': 'maldicao.py rito ALVO quem=ID', 'ler': 'magia_mundo.py ler maldicao|dom|peca ALVO', 'praga': 'magia_mundo.py praga ALVO'}[f] + '`')
    if f in T.TRUQUES: return truque(E, pid, f, alvo, paga_) + __import__('elementos_var').usou_truque(E, pid, f)      # (variedade)
    if f not in ('cura', 'bênção', 'seiva'): sys.exit(f"{_nf(f).capitalize()} " + ('só se lança na luta' if f in __import__('elementos_var').ROB or __import__('tabelas_elementos_var').NOVOS_EL.get(f, {}).get('onde') == 'L' else 'só muda número na luta') + " (a ordem `lancar`)")
    p = lancador(E, pid, f, fora_ok=True); q = _junto(E, pid, alvo); b = E['gente'][q]; t = trad_de(p, f); dia = E['relogio']['dia']; custo = __import__('unica_gente').mana(E, p, f, T.FEITICOS[f]['mana'])      # (a etapa 310, a parte 10) as únicas
    import dons, tabelas_dons as TD
    sangue = dons.jura(p) == 'sangue_feitico'               # (a conferência do Dia 59) A JURA DO SANGUE NO FEITIÇO fora da luta, como na luta: o feitiço não tira Mana, abre a ferida leve no braço; a cura, um degrau de dado acima
    if f == 'cura' and b['pv'] >= estado.pv_max(b): sys.exit(f"{b['nome']} está com o PV cheio ({b['pv']}/{estado.pv_max(b)}): a cura não faria nada ({'o braço fica' if sangue else 'a Mana fica'})")      # (o conserto F) o jurado não pagaria Mana
    m_ = b.get('marca') or {}                               # (a conferência) o que não faria nada recusa antes: a cura além do teto do dia, a bênção e a seiva por cima da de agora mesmo gastavam a Mana (e a prata) à toa
    if f == 'cura' and int(estado.pv_max(b) * T.CURA_TETO) <= estado.hoje(E, b, 'curado'): sys.exit(f"a cura de hoje em {b['nome']} já chegou ao teto ({T.CURA_TETO:.0%} do PV): outra, só amanhã. Nada se gasta")
    if f == 'bênção' and isinstance(m_.get('bencao'), dict) and m_['bencao'].get('ate', -1) >= estado.agora(E) + W.BENCAO_DURA or f == 'seiva' and isinstance(m_.get('seiva'), int) and m_['seiva'] >= estado.agora(E) + M.BLOCOS_DIA: sys.exit(f"{b['nome']} já está com a {_nf(f)}, posta neste bloco: outra por cima não soma. Nada se gasta")
    if t == 'fé' and f in ('cura', 'bênção'): pq_ = __import__('nucleos').nao_cura(E, pid, q, 'fé'); pq_ and sys.exit(pq_)      # (variedade) o núcleo com fome recusa a mão da fé
    preco = preco_servico(E, q, pid, W.SERVICO['cura' if f == 'cura' else 'bencao'], paga_)
    ef = [['ferida', pid, 'abre', 'braços', False] if sangue else ['pessoa', pid, 'mana', 'soma', -custo], ['pessoa', pid, 'treino.' + t, 'soma', 1]] + _paga(E, q, pid, preco)
    if p.get('tradicao') == 'pacto' and T.FEITICOS[f]['de'] == 'pacto' and T.FEITICOS[f]['grau'] in W.DIVIDA_GRAU: ef.append(['pessoa', pid, 'divida', 'soma', W.DIVIDA_GRAU[T.FEITICOS[f]['grau']]])
    para = '' if q == pid else f" em {b['nome']}"
    if f == 'cura':
        dd = TD.SANGUE_DADO['1d8'] if sangue else '1d8'; nd, fd = (int(x) for x in dd.split('d'))
        import atributos                                    # (a etapa dos atributos) fora da luta, a Sabedoria de quem cura soma por cima no dado da cura (nunca abaixo de 1)
        c = cat_foco(E, pid, t); dado = max(1, sum(d(fd) for _ in range(nd)) + atributos.por_cima(E, p, 'Sabedoria')); bruto = int(T.cura(dado, c, b.get('funda'))); teto = max(0, int(estado.pv_max(b) * T.CURA_TETO) - estado.hoje(E, b, 'curado'))
        rd, rq = f_(E, b, 'magia', t) if (f_ := getattr(estado.da_etapa('passivas'), 'rende_cura', None)) else (1.0, ''); bruto = int(bruto * rd) if rq else bruto      # (variedade) área 9: a Mão que Acaba, na cura da fé
        cura = max(0, min(bruto, teto, estado.pv_max(b) - b['pv']))
        if cura: ef += [['pessoa', q, 'pv', 'soma', cura], ['pessoa', q, 'marca.curado', 'poe', dict(dia=dia, n=estado.hoje(E, b, 'curado') + cura)]]
        import tabelas_atributos as TA; ef += atributos.treina(E, pid, atributos.de(TA.PRECE), ef)      # (a etapa dos atributos) a cura treina a Sabedoria e a Vontade de quem cura
        txt = f"{p['nome']} lança cura{para}: {dd} = {dado}, × 6 × 3^(foco {T.CATS[c]} − ferida {T.CATS[b.get('funda') or 0]}){rq} = {bruto}; cura {cura}" + (' (o teto da cura de hoje)' if cura == teto and cura < bruto else '') + f". PV {b['pv'] + cura}/{estado.pv_max(b)}"      # (variedade) rq
    elif f == 'bênção':
        if (nao := _altar(E, 'nao_pega', q, estado.onde(E, pid))): sys.exit(nao)      # (variedade) o Adro
        ef += _altar(E, 'benzeu', pid, estado.onde(E, pid)) or []      # (variedade)
        ef.append(['pessoa', q, 'marca.bencao', 'poe', dict(ate=estado.agora(E) + W.BENCAO_DURA, por=pid)])
        txt = f"{p['nome']} benze {b['nome']}: a bênção vale na luta que abrir até o fim do bloco seguinte"
    else:
        ef.append(['pessoa', q, 'marca.seiva', 'poe', estado.agora(E) + M.BLOCOS_DIA])
        txt = f"{p['nome']} dá seiva a {b['nome']}: a cura dos próximos blocos dormidos (até um dia) vale em dobro"
    estado.aplica(E, 'servico' if preco else 'lancar', ef, onde=estado.onde(E, pid), quem=list(dict.fromkeys([pid, q])), texto=f"{p['nome']} lança {_nf(f)}{para}" + (f" (por {preco} de prata)" if preco else ''))
    return txt + (f". {p['nome']} paga com o sangue do braço (a Jura do Sangue no Feitiço: uma ferida leve, sem Mana)" if sangue else f". Mana de {p['nome']}: {diz_mana(E['gente'][pid])}{__import__('unica_gente').mana_diz(E, pid, f)}") + (f". {b['nome']} pagou {preco} de prata" if preco else '') + sobe(E, pid, t)


def racao(E, pid):
    """(a etapa do Dia 310) quanto da comida da carga uma refeição gasta: 1; nada se a comida foi conservada (o truque, até um dia). Devolve (quanto, efeitos que gastam o truque)"""
    c = (E['gente'][pid].get('marca') or {}).get('conserva')
    if (x := __import__('ganchos').primeiro('comida.racao', E, pid)) and not (isinstance(c, int) and not isinstance(c, bool) and c >= estado.agora(E)): return x      # (variedade)
    return (0, [['pessoa', pid, 'marca.conserva', 'poe', None]]) if isinstance(c, int) and not isinstance(c, bool) and c >= estado.agora(E) else (1, [])


def truque(E, pid, f, alvo=None, paga_=None):
    """O TRUQUE DA CASA (a etapa do Dia 310): grau 0, 1 de Mana, sem gastar bloco. Pede só saber e ter a Mana: nem voto, nem laço, nem foco, nem mão, e não conta como treino.
    Um de cada por dia em quem recebe (o remendar, um por dia de quem o faz). O personagem paga 1 de prata a quem o ajuda, ou o combinado. Recusa antes de gastar."""
    p = E['gente'].get(pid) or sys.exit(f'não há a pessoa "{pid}"')
    if p['estado'] != 'vivo': sys.exit(f"{p['nome']} não age: {estado.morte_diz(E, p)}")
    estado.sem_luta(E); estado.em_cena(E, pid); p = E['gente'][pid]; dia = E['relogio']['dia']; t = estado.agora(E); N = W.TRUQUES[f]; custo = T.FEITICOS[f]['mana']
    if (x := getattr(estado.da_etapa('terras'), 'nao_lanca', lambda *a: None)(E, pid)): sys.exit(x)      # (variedade) sem voz ou sem nome, o feitiço não sai
    if f not in (p.get('feiticos') or []): sys.exit(f"{p['nome']} não sabe {_nf(f)}")
    if estado.mana(p) < custo: sys.exit(f"{_nf(f).capitalize()} custa {custo} de Mana; {p['nome']} tem {diz_mana(p)}")
    it = None
    if f == 'remendar':
        it = E['itens']['itens'].get(alvo) or sys.exit('diga a peça: `magia_mundo.py lancar remendar alvo=ITEM` (o id dela)')
        if not it.get('dono') or it.get('tipo') == 'nucleo': sys.exit(f"{it['nome']} não é peça em uso de ninguém daqui")
        q = _junto(E, pid, it['dono'])
        if it['cat'] > N['ate']: sys.exit(f"{it['nome']} é {T.CATS[it['cat']]}: o remendo só pega na peça {T.CATS[N['ate']]} (a oficina conserta)")
        if it['dur'][0] <= 0: sys.exit(f"{it['nome']} está quebrada: o remendo não a refaz (a oficina, sim)")
        if it['dur'][0] >= it['dur'][1]: sys.exit(f"{it['nome']} está inteira: não há o que remendar")
        conta = pid                                         # o remendo é um por dia de quem o faz
    else: q = conta = _junto(E, pid, alvo)
    b = E['gente'][q]; feitos = (E['gente'][conta].get('marca') or {}).get('truques'); feitos = dict(feitos) if isinstance(feitos, dict) else {}
    if feitos.get(f) == dia: sys.exit(f"{E['gente'][conta]['nome']} já {'fez' if f == 'remendar' else 'teve'} {_nf(f)} hoje: um por dia")
    if f == 'remendar' and (nao := __import__('oficio').recusa_solta(E, pid, it, min(N['dur'], it['dur'][1] - it['dur'][0]))): sys.exit(nao)      # (variedade) antes de gastar
    preco = preco_servico(E, q, pid, W.SERVICO['truque'], paga_); ef = []
    if f == 'acender':
        ate = t + N['dura']; ef.append(['pessoa', q, 'marca.fogo', 'poe', ate]); txt = f"{p['nome']} acende o fogo com a mão" + ('' if q == pid else f" para {b['nome']}") + ': até amanhã a esta hora, dormir no chão ao pé dele descansa como a cama'
        junto = [k for k, x in E['gente'].items() if k != q and isinstance(x, dict) and x.get('estado') == 'vivo' and estado.fora(E, k) and estado.fora(E, k) == estado.fora(E, q)]
        ef += [['pessoa', k, 'marca.fogo', 'poe', ate] for k in junto]      # na saída ao ermo, o fogo é de todos os que estão nela
    elif f == 'benzedura':
        if not b['feridas']: sys.exit(f"{b['nome']} não tem ferida aberta")
        if any(x['grave'] for x in b['feridas']): sys.exit(f"{b['nome']} tem ferida grave: a reza não chega lá (trate: `magia_mundo.py tratar`)")
        if corpo.passo_maldicao(b) >= M.MALDICAO_SEM_SARAR: sys.exit(f"a maldição não deixa a ferida de {b['nome']} fechar")
        ef += corpo._repouso(b, q, N['repouso']); n = sum(1 for x in ef if x[0] == 'ferida' and x[2] == 'sara')
        txt = f"{p['nome']} benze a ferida de {b['nome']}: meio dia de repouso a mais" + (f"; {tantos(n, 'ferida sara', 'feridas saram')}" if n else '')
    elif f == 'conservar':
        if (b.get('carga') or {}).get('comida', 0) < 1: sys.exit(f"{b['nome']} não leva comida: não há o que conservar")
        ef.append(['pessoa', q, 'marca.conserva', 'poe', t + N['dura']]); txt = f"{p['nome']} conserva a comida de {b['nome']}: a próxima refeição da carga, até amanhã a esta hora, não gasta nada dela"
    elif f == 'remendar':
        n = min(N['dur'], __import__('oficio').falta_solta(E, it)); ef.append(['item', alvo, 'dur', 'soma', n]); txt = f"{p['nome']} remenda {it['nome']}: +{n} de durabilidade ({it['dur'][0] + n}/{it['dur'][1]})" + (f"; {__import__('oficio').solta_diz(E, pid, it, True)}" if n < min(N['dur'], it['dur'][1] - it['dur'][0]) else '')      # (variedade) falta_solta
    else:                                                   # aquietar
        l = E['lugares'].get(estado.onde(E, q)) or {}
        if estado.fora(E, q) or not l.get('pop'): sys.exit('o bicho de casa só há onde há gente: aqui não vem nenhum (o bicho do ermo não ouve este truque)')
        if b['corpo']['fome'] <= 0: sys.exit(f"{b['nome']} não tem fome: a Mana fica")
        ef.append(['pessoa', q, 'fome', 'soma', N['fome']]); txt = f"{p['nome']} chama o bicho de casa, que vem à mão e dá o leite ou o ovo: a fome de {b['nome']} cai para {max(0, b['corpo']['fome'] + N['fome'])}"
    feitos[f] = dia
    ef = [['pessoa', pid, 'mana', 'soma', -custo], ['pessoa', conta, 'marca.truques', 'poe', feitos]] + _paga(E, q, pid, preco) + ef
    estado.aplica(E, 'servico' if preco else 'lancar', ef, onde=estado.onde(E, pid), quem=list(dict.fromkeys([pid, q])), texto=f"{p['nome']} faz o truque de {_nf(f)}" + ('' if q == pid else f" para {b['nome']}") + (f" (por {preco} de prata)" if preco else ''))
    if f == 'remendar': __import__('ganchos').avisa('conserto', E, pid, alvo, n)      # (variedade)
    return txt + f". Mana de {p['nome']}: {diz_mana(E['gente'][pid])}." + (f" {b['nome']} pagou {preco} de prata." if preco else '')


# ---------- os ritos ----------
def pode_ler(E, p):
    """por que a pessoa não lê (ou None): lê quem sabe o feitiço ler, ou a fé de Treinado para cima (com voto inteiro)"""
    if 'ler' in (p.get('feiticos') or []): return None
    if p.get('tradicao') == 'fé' and mao(p, 'fé') >= W.LER_FE and voto_vale(p): return None
    return 'lê quem sabe o feitiço ler (a bruxa), ou quem é da fé com mão de Treinado'


def pode_quebrar(E, p):
    """(o jogador de magia) por que a pessoa não faz o rito de quebrar a maldição (ou None): faz quem sabe o feitiço; e o clérigo que a mão já deixa aprendê-lo (Mestre), de voto inteiro,
    num santuário: lê o rito no livro do altar. O sorteio das listas podia não dar o feitiço a ninguém, e a mesa prometia o rito a quem não tinha onde pedi-lo"""
    if 'quebrar-maldição' in (p.get('feiticos') or []): return None
    if p.get('tradicao') == 'fé' and mao(p, 'fé') >= __import__('tabelas_magia').MAO[T.FEITICOS['quebrar-maldição']['grau']] and voto_vale(p) and (E['lugares'].get(p['lugar']) or {}).get('santuario') is not None: return None
    return 'quebra a maldição quem sabe o feitiço, ou o clérigo de mão de Mestre, num santuário'


def quem_quebra(E, pid):
    """quem faz o rito para pid: os daqui, com a ordem; ou o mais perto; ou que não há (o texto da mesa e do `ler`)"""
    p = E['gente'][pid]; faz = [(k, q) for k, q in sorted(E['gente'].items()) if k != pid and q.get('estado') == 'vivo' and not estado.fora(E, k) and not pode_quebrar(E, q)]
    aqui = [f"{q['nome']} (`maldicao.py rito {pid} quem={k}`)" for k, q in faz if q['lugar'] == p['lugar']]
    if aqui: return 'aqui o faz ' + ', '.join(aqui[:3])
    import regiao, contrato; S = regiao.saltos(E, p['lugar']); m = min(((contrato._volta_dias(E, p['lugar'], q['lugar']), S[q['lugar']], k) for k, q in faz if S.get(q['lugar'], 0) > 0), default=None)
    return f"o mais perto que o faz é {E['gente'][m[2]]['nome']}, {estado.em(E, E['gente'][m[2]]['lugar'])} ({contrato._dias(m[0])} de estrada)" if m else 'hoje, ninguém que se saiba o faz'


def ler(E, pid, o_que, alvo=None, paga_=None):
    """O RITO DE LER (1 bloco leve, 2 de Mana): a MALDIÇÃO de alguém (todas as que andam nele: passa a saber tudo), o DOM de alguém (ele se mostra), ou uma PEÇA
    (a dele, a de quem está com ele, ou uma solta aqui: se é maldita, que maldição, e o que a quebra; e os encantos)"""
    p = estado.presente(E, pid, 'fazer o rito aqui'); pq = pode_ler(E, p)
    if pq: sys.exit(f"{p['nome']} não lê: {pq}")
    custo = T.FEITICOS['ler']['mana']
    if estado.mana(p) < custo: sys.exit(f"o rito de ler custa {custo} de Mana; {p['nome']} tem {estado.mana(p)}")
    L = E['itens']['itens']; ef = []; t = 'pacto' if 'ler' in (p.get('feiticos') or []) else 'fé'
    if o_que == 'peca':
        it = L.get(alvo) or sys.exit(f'diga a peça (o id dela)')
        dono = it.get('dono'); aqui = estado.onde(E, pid)
        if not ((dono and estado.onde(E, dono) == aqui) or (not dono and it.get('onde') == aqui)): sys.exit(f"{it['nome']} não está aqui")
        q = dono or pid
        if isinstance(it.get('maldita'), dict): ef.append(['item', alvo, 'maldita', 'poe', dict(it['maldita'], lida=True)])
    else:
        q = _junto(E, pid, alvo or pid); b = E['gente'][q]
        if o_que == 'maldicao': ef += [['maldicao', q, m['id'], 'sabe', 2] for m in b.get('maldicoes') or [] if isinstance(m, dict) and m.get('sabe', 0) < 2]
        elif o_que == 'dom':
            import dons
            ef += talento.mostra(E, q) + dons.ler(E, q)                # (a parte 2, fase 3) o dom raro escondido também se mostra
        else: sys.exit('lê-se: maldicao, dom ou peca')
    preco = preco_servico(E, q, pid, W.SERVICO['ler'], paga_)
    _rito(E, pid, [['pessoa', pid, 'mana', 'soma', -custo], ['pessoa', pid, 'treino.' + t, 'soma', 1]] + _paga(E, q, pid, preco) + ef, f"{p['nome']} faz o rito de ler" + (f" (por {preco} de prata)" if preco else ''), com=(q,))
    if o_que == 'peca':
        it = L[alvo]; mo = it.get('maldita')
        diz = (f"{it['nome']} é MALDITA: {mo['nome']} ({FEM[mo['cat']]}, {mo['tipo']}): quem a puser em uso pega a maldição, e a mão não a larga. Quebra: " + __import__('maldicao').diz_condicao(E, dict(mo['condicao'], item=alvo))) if isinstance(mo, dict) else f"{it['nome']} não traz maldição."
        enc = it.get('encantos') or []
        return diz + (' Encantos: ' + ', '.join(f"{_nf(e['feitico'])} (grau {e['grau']})" for e in enc) + '.' if enc else '')
    b = E['gente'][q]
    if o_que == 'maldicao':
        import maldicao
        ms = [maldicao.diz(E, q, m) for m in b.get('maldicoes') or [] if isinstance(m, dict)]
        return '\n'.join(ms) if ms else f"{b['nome']} não tem maldição: o que pesa é outra coisa."
    ds = talento.doms(b)
    import dons
    k = dons.raro(b); rr = f"{dons.nome_raro(k)} ({dons.TD.RAROS[k]['faz']}; o fardo: {dons.TD.RAROS[k]['fardo']})" if k else ''
    if rr and ds: return f"{b['nome']} tem um dom: " + '; '.join(talento.frase_dom(c, g) for c, g in ds.items()) + f". E um dom raro: {rr}."
    if rr: return f"{b['nome']} não tem dom de caminho, mas tem um dom raro: {rr}."
    return (f"{b['nome']} tem um dom: " + '; '.join(talento.frase_dom(c, g) for c, g in ds.items())) if ds else f"{b['nome']} não tem dom nenhum."


def praga_contra(E, q):
    """o número da praga: a Firmeza do alvo. (O peso novo) A Firmeza é da luta e conta a Vontade ÷ 10; aqui quem roga rola metade dos dados da Afinidade (a Conjuração conta meio atributo), e quem recebe não rola: entra a
    metade do que o peso daria à Vontade dele (tabelas.passivo; a Firmeza conta só metade da Vontade), e o +3 das dificuldades de fora da luta (tabelas.cd)"""
    import maldicao
    v = E['gente'][q]['atributos']['Vontade']; return T.cd(math.ceil(maldicao.firmeza(E, q) + (T.passivo(v) - v // 10) / 2))


def conta_diz(E, pid, t, contra, o_que, custa, falha=''):
    """(a conferência) `conta` no fim do comando: a chance do dado da Conjuração fora da luta, com a mão, o foco e o corpo de agora: a conta do teste.rola, sem rolar. O dom que ele ainda não viu fica
    de fora. Quem a chama não grava nada"""
    p = E['gente'][pid]; n = T.chance_teste(math.ceil(contra - int(conjuracao(E, pid, t, visivel=True)) - corpo.pena(p, estado.agora(E))), n=T.dados_meia(p['atributos'][T.TRADICOES[t]]))
    return f"{o_que}: {round(100 * n)}% de dar certo (contra {contra:g}). Custa {custa}.".replace('.5)', ',5)') + (f' {falha}' if falha else '') + ' Nada rolou: o mesmo comando, sem `conta`, rola.'


def praga(E, pid, alvo, tipo='míngua', nome=None, so_conta=False):
    """A PRAGA (rito de 1 bloco, 6 de Mana, pelo toque): a bruxa roga uma maldição da categoria do foco dela. 2d20 + metade dos dados da Afinidade + Conjuração do pacto contra a Firmeza do
    alvo e o peso da Vontade dele (praga_contra).
    Pegou: a maldição anda nele (quebra com o perdão dela, ou com a morte dela). A dívida sobe a categoria mais 1, pegue ou não."""
    import maldicao
    if tipo not in M.MALDICAO_TIPOS: sys.exit(f'o tipo da maldição é um de: {", ".join(M.MALDICAO_TIPOS)}')
    p = lancador(E, pid, 'praga'); q = _junto(E, pid, alvo)
    if q == pid: sys.exit('ninguém roga praga em si mesmo')
    b = E['gente'][q]; c = cat_foco(E, pid, 'pacto'); custo = T.FEITICOS['praga']['mana']
    _rito(E, pid, [['pessoa', pid, 'mana', 'soma', -custo], ['pessoa', pid, 'divida', 'soma', c + W.DIVIDA_PRAGA], ['pessoa', pid, 'treino.pacto', 'soma', 1]], f"{p['nome']} faz um rito", com=(q,))
    vis, real = conjuracao(E, pid, 'pacto', visivel=True), conjuracao(E, pid, 'pacto'); p = E['gente'][pid]; atr = T.bonus(p['atributos']['Afinidade'])
    fir = maldicao.firmeza(E, q); contra = praga_contra(E, q)
    if so_conta: return conta_diz(E, pid, 'pacto', contra, f"A praga em {b['nome']}", f"{custo} de Mana, 1 bloco e {c + W.DIVIDA_PRAGA} de dívida, pegue ou não")
    r = teste.rola(E, f"a praga em {b['nome']}", 'Afinidade', contra, mais=int(vis) - atr, quem=pid, rotulo='Conjuração do pacto', n4=T.dados_meia(p['atributos']['Afinidade']), **({'dom': int(real) - int(vis)} if int(real) > int(vis) else {}))
    ef = []; un = ''
    if r['passou']: mol, ef, un = __import__('unica_gente').praga(E, q, dict(nome=nome or W.NOMES[tipo], cat=c, tipo=tipo, condicao=dict(tipo='perdao', quem=pid))); ef += maldicao.poe(E, q, mol, 'feitiço', fonte=pid, quem=pid)      # (a etapa 310, a parte 10) o Santo de Pau toma parte dela
    if talento.decidiu(r): ef += talento.mostra(E, pid)
    if ef: estado.aplica(E, 'rito', ef, onde=estado.onde(E, pid), quem=[pid, q], texto=f"{p['nome']} faz um rito")
    return teste.diz(E, r) + f"\n  (Conjuração do pacto {int(vis)}; contra {contra}: a Firmeza de {b['nome']}, {estado.num(fir)}" + (f", e o peso da Vontade, {estado.num(contra - fir)}" if contra > fir else '') + ')' + ('\nA praga pega: ' + (nome or W.NOMES[tipo]) + f", {FEM[mol['cat']]}, no passo 1 ({b['nome']} ainda não sabe)." if r['passou'] else '\nA praga não pega.') + un + f" A dívida de {p['nome']}: {E['gente'][pid].get('divida', 0)}."


def agua(E, pid, n):
    """o clérigo benze água num santuário (rito de 1 bloco): cada uma pede 1 de erva Comum e 2 de Mana; até 3 por rito"""
    p = lancador(E, pid, 'bênção'); n = max(1, min(int(n), W.AGUA_BENTA_RENDE)); lid = p['lugar']
    if E['lugares'][lid].get('santuario') is None: sys.exit(f"{E['lugares'][lid]['nome']} não tem santuário: a água se benze num")
    erva = n * W.AGUA_BENTA['erva']; mana = n * W.AGUA_BENTA['mana']
    if (p.get('carga') or {}).get('erva:0', 0) < erva: sys.exit(f"{n} de água benta pedem {erva} de erva Comum; {p['nome']} leva {(p.get('carga') or {}).get('erva:0', 0)}")
    if estado.mana(p) < mana: sys.exit(f"{n} de água benta pedem {mana} de Mana; {p['nome']} tem {estado.mana(p)}")
    _rito(E, pid, [['pessoa', pid, 'carga.erva:0', 'soma', -erva], ['pessoa', pid, 'mana', 'soma', -mana], ['pessoa', pid, 'carga.água benta', 'soma', n], ['pessoa', pid, 'treino.fé', 'soma', 1]] + (_altar(E, 'benzeu', pid, lid) or []), f"{p['nome']} benze água no santuário")
    return f"{p['nome']} benze {n} de água: leva agora {(E['gente'][pid].get('carga') or {}).get('água benta', 0)} de água benta."


def benzer(E, pid, iid, paga_=None):
    """o clérigo benze uma arma num santuário (rito de 1 bloco, 2 de Mana): ela conta inteira contra o que não tem corpo por 7 dias"""
    p = lancador(E, pid, 'bênção'); lid = p['lugar']
    if E['lugares'][lid].get('santuario') is None: sys.exit(f"{E['lugares'][lid]['nome']} não tem santuário: a arma se benze num")
    it = E['itens']['itens'].get(iid) or sys.exit(f'não há o item "{iid}" no Livro de Itens')
    if it.get('tipo') != 'arma' or not it.get('dono'): sys.exit(f"{it['nome']} não é uma arma com dono")
    q = _junto(E, pid, it['dono']); preco = preco_servico(E, q, pid, W.SERVICO['benzer'], paga_)
    if (nao := _altar(E, 'nao_pega', q, lid)): sys.exit(nao)      # (variedade) o Adro
    custa = __import__('unica_gente').mana(E, p, 'benzer', W.BENZER_ARMA)      # (a etapa 310, a parte 10) a Mão de Casa
    if estado.mana(p) < custa: sys.exit(f"benzer a arma custa {custa} de Mana; {p['nome']} tem {estado.mana(p)}")
    ate = estado.agora(E) + W.RITO_BLOCOS + M.BENTA_DURA
    _rito(E, pid, [['pessoa', pid, 'mana', 'soma', -custa], ['item', iid, 'benta', 'poe', ate], ['pessoa', pid, 'treino.fé', 'soma', 1]] + (_altar(E, 'benzeu', pid, lid) or []) + _paga(E, q, pid, preco), f"{p['nome']} benze {it['nome']}", com=(q,))
    return f"{p['nome']} benze {it['nome']}: por 7 dias a arma conta inteira contra o que não tem corpo.{__import__('unica_gente').mana_diz(E, pid, 'benzer')}" + (f" {E['gente'][q]['nome']} pagou {preco} de prata." if preco else '')


def tratar(E, pid, paciente, paga_=None, segundo=None):
    """TRATAR (o ofício cura; 1 bloco leve e 1 remédio; um tratamento por paciente por dia): soma 1 dia de repouso a todas as feridas dele (o dom da cura soma meio por grau,
    e se mostra no primeiro tratamento). O remédio sai da carga do paciente, ou da de quem trata (que cobra o preço de base dele); quem é tratado paga o serviço.
    (a parte 2, fase 2) O TRATO DE CAMPO do Perito em diante trata DOIS no mesmo bloco (`segundo`: `tratar PACIENTE e=OUTRO`), cada um com o remédio e o preço dele; a Mão que
    Esquenta anda por paciente (o segundo já leva a do primeiro); a marca é uma por dia (a cena do tratamento)."""
    import tabelas_mercado as C
    import habilidade
    p = estado.presente(E, pid, 'tratar aqui'); dia = E['relogio']['dia']
    tr = habilidade.trato(E, pid)                           # (a parte 2, fase 2) o Trato de Campo: soma repouso; (a equipe, catálogo) do Aprendiz, o bloco não cansa; do Perito, dois por bloco; do Mestre, a ferida grave pede só a mão de Treinado
    qs = [_junto(E, pid, paciente)] + ([_junto(E, pid, segundo)] if segundo else [])
    if segundo and not tr['dois']: sys.exit(f"tratar dois no mesmo bloco pede o Trato de Campo do Perito em diante ({p['nome']} {'não o tem' if not habilidade._reg(E, pid, 'trato') else 'o tem abaixo do Perito'})")
    if len(set(qs)) < len(qs): sys.exit('dois pacientes, duas pessoas')
    if __import__('ganchos').vale(E) and (nao := __import__('ramos').PARTES and __import__('ramos_chao').leito_nega(E, pid, qs)): sys.exit(nao)      # (variedade) o Leito Contado
    esq = habilidade.esquenta_pilha(E, pid); dom = talento.dom(p, 'cura'); ef = []; feitos = []; remedios = {}
    import atributos, tabelas_atributos as TA
    for i, q in enumerate(qs):
        b = E['gente'][q]
        if not b['feridas']: sys.exit(f"{b['nome']} não tem ferida aberta")
        pq_ = __import__('nucleos').nao_cura(E, pid, q, 'ofício'); pq_ and sys.exit(pq_)      # (variedade) o núcleo com fome não deixa que tratem quem o leva
        quer = W.TRATAR_MAO[1] if any(f['grave'] for f in b['feridas']) else W.TRATAR_MAO[0]
        if tr['grave_treinado'] and quer > W.TRATAR_MAO[0]: quer = min(quer, 4)
        if mao_trata(p) < quer: sys.exit(f"tratar {'ferida grave' if quer == W.TRATAR_MAO[1] else 'ferida'} pede mão de cura de {T.MAESTRIAS[quer]}; a de {p['nome']} é de {T.MAESTRIAS[mao(p, 'cura')]}")
        if (b.get('marca') or {}).get('tratado_dia') == dia: sys.exit(f"{b['nome']} já foi tratado hoje: um tratamento por dia")
        tem = lambda x: (E['gente'][x].get('carga') or {}).get('remédio', 0) - remedios.get(x, 0)
        de = q if tem(q) >= 1 else pid if tem(pid) >= 1 else None
        if de is None: sys.exit(f"tratar gasta 1 remédio, e {(p['nome'] + ' não leva nenhum') if p is b else f"nem {p['nome']} nem {b['nome']} levam"} (a loja vende; a botica faz)")
        remedios[de] = remedios.get(de, 0) + 1
        preco = preco_servico(E, q, pid, W.SERVICO['tratar'] + (C.base('remédio') if de == pid else 0), paga_)
        e_ = esq if i == 0 else dict(n=esq['n'] + 1, dias=habilidade.H.ESQUENTA_DIAS * min(habilidade.H.num('esquenta', 'pilha', habilidade.grau_de(habilidade._reg(E, pid, 'esquenta'))), esq['n'] + 1)) if habilidade._reg(E, pid, 'esquenta') else esq
        dias = W.TRATAR + W.TRATAR_DOM * dom + e_['dias'] + tr['dias'] + __import__('arvore').mod(p, 'tratar') + __import__('unica_gente').trata(E, pid, q)      # (a build) os nós do tratar (a Ferida Limpa...); (a parte 10) a classe de quem trata
        sb = atributos.por_cima(E, p, 'Sabedoria')          # (a etapa dos atributos) a Sabedoria de quem trata soma por cima: meio dia de repouso por passo (nunca abaixo de meio dia)
        if sb: dias = max(TA.TRATA_MIN, dias + TA.TRATA_DIA * sb)
        ef += [['pessoa', de, 'carga.remédio', 'soma', -1], ['pessoa', q, 'marca.tratado_dia', 'poe', dia], ['pessoa', pid, 'treino.cura', 'soma', 1]] + _paga(E, q, pid, preco) + corpo._repouso(b, q, dias)
        ef += habilidade.marca_tratar(E, pid, b, e_, tr, marca=(i == 0))
        feitos.append((q, b, preco, dias, e_))
    if __import__('ganchos').vale(E) and any(q != pid and __import__('gente').opiniao(E, q, pid)[0] < 0 for q in qs): ef += __import__('ramos_mundo').soma_ef(E, pid, {'tratou_inimigo': 1}, ef)      # (variedade) o que chama o de Todo Leito
    if dom: ef += talento.mostra(E, pid)
    ef += __import__('unica_gente').leva(feitos[0][3])                  # (a etapa 310, a parte 10) o que a única põe por cima do tratamento, no mesmo evento
    junto = tuple(q for q in qs if q != pid)
    n, pq = ato.passa(E, pid, 1, 'cura', esforco='nada' if tr['leve'] else 'leve', mais=lambda i: ef, com=junto, texto=f"{p['nome']} trata as feridas de " + ' e de '.join(b['nome'] for _, b, _, _, _ in feitos) + (f" (por {sum(x[2] for x in feitos)} de prata)" if any(x[2] for x in feitos) else ''), uso='prece')
    if not n: sys.exit(f"o tratamento não se fez: {pq}")
    partes = []
    for q, b0, preco, dias, e_ in feitos:
        b = E['gente'][q]; sararam = sum(1 for x in ef if x[:2] == ['ferida', q] and x[2] == 'sara')
        t = f"{p['nome']} trata {b['nome']}: as feridas ganham {f'{dias:g}'.replace('.', ',')} {'dia' if dias == 1 else 'dias'} de repouso" + (f"; {tantos(sararam, 'ferida sara', 'feridas saram')}" if sararam else '')
        t += __import__('unica_gente').cura_diz(E, pid, q)      # (a etapa 310, a parte 10) a passiva de quem trata, pelo nome; e o curandeiro do mundo usa a sua
        if e_['dias'] or tr['dias']: t += ' (' + ' e '.join(x for x in (f"a Mão que Esquenta +{f'{e_['dias']:g}'.replace('.', ',')}" if e_['dias'] else '', f"o Trato de Campo +{f'{tr['dias']:g}'.replace('.', ',')}" if tr['dias'] else '') if x) + ')'
        partes.append(t + (f"; {b['nome']} pagou {preco} de prata" if preco else ''))
    out = '. '.join(partes) + (f" (o Trato de Campo: os dois no mesmo bloco)" if segundo else '')
    sb = habilidade.sobe_mesa(E, pid)
    if sb: out += '. ' + '; '.join(sb)
    if dom and talento.visto(E['gente'][pid]): out += f". As mãos de {p['nome']} fecham a ferida mais depressa do que deviam: é um dom."
    fim = sobe(E, pid, 'cura').replace('MAESTRIA:', 'MAESTRIA:' if p.get('jogador') else f"MAESTRIA de {p['nome']}:") + (f'. PAROU: {pq}' if pq else '.')
    return out + (fim[1:] if out.endswith('.') and fim.startswith('.') else fim)      # (o conserto H) a frase do dom já fecha com ponto: o do fim (ou o '. ' do grau, do PAROU) não se repete; antes, 'é um dom..'


def compra(E, pid, bem, n, de, preco=None):
    """a compra de pessoa a pessoa (evento "servico"): o que a loja não negocia (o veneno de lâmina, que é crime) ou o que alguém vende do que leva. Quem vende entrega da carga
    dele; quem compra paga o que se combinou (sem dizer: o preço de base do bem, arredondado para cima). A prata só muda de mão."""
    import tabelas_mercado as C
    p = E['gente'].get(pid) or sys.exit(f'não há a pessoa "{pid}"'); v = E['gente'].get(de) or sys.exit(f'não há a pessoa "{de}"')
    if pid == de: sys.exit('ninguém compra de si mesmo')
    for x in (p, v):
        if x['estado'] != 'vivo': sys.exit(f"{x['nome']} {estado.morte_diz(E, x)}")
    estado.sem_luta(E); estado.em_cena(E, pid); estado.em_cena(E, de); p, v = E['gente'][pid], E['gente'][de]
    if estado.onde(E, pid) != estado.onde(E, de): sys.exit(f"{v['nome']} não está com {p['nome']}")
    if not (isinstance(n, int) and not isinstance(n, bool) or (isinstance(n, str) and n.strip().isdigit())) or int(n) < 1: sys.exit(f'diga quantas unidades, em número inteiro (1 ou mais; veio "{n}")')
    n = int(n); preco = preco_dito(preco, 'preco=') if preco is not None else None
    if (v.get('carga') or {}).get(bem, 0) < n: sys.exit(f"{v['nome']} não leva {n} de {estado.nome_bem(bem)}")
    preco = preco if preco is not None else max(1, math.ceil((C.base(bem) or 1) * n))
    if p['moedas'] < preco: sys.exit(f"{n} de {estado.nome_bem(bem)} por {preco} de prata; {p['nome']} tem {p['moedas']}")
    crime = ' (é crime aqui: quem vir, conta ao guarda)' if M.le_materia(bem)[0] in C.CRIME and E['lugares'][estado.onde(E, pid)].get('pop') else ''
    estado.aplica(E, 'servico', [['pessoa', de, 'carga.' + bem, 'soma', -n], ['pessoa', pid, 'carga.' + bem, 'soma', n], ['pessoa', pid, 'moedas', 'soma', -preco], ['pessoa', de, 'moedas', 'soma', preco]],
                  onde=estado.onde(E, pid), quem=[pid, de], texto=f"{p['nome']} compra de {v['nome']} {n} de {estado.nome_bem(bem)}")
    return f"{p['nome']} compra de {v['nome']} {n} de {estado.nome_bem(bem)} por {preco} de prata{crime}."


def poe_santuario(E, lid, nivel, como=''):
    """o Mestre (ou o gerador) registra o santuário de um lugar (0 a 4), ou tira (None)"""
    l = E['lugares'].get(lid) or sys.exit(f'não há o lugar "{lid}"')
    if nivel is not None and not 0 <= nivel <= M.BANCADA_MAX: sys.exit(f'o santuário vai de 0 a {M.BANCADA_MAX}; veio {nivel}')
    txt = f"{l['nome']} " + ('fica sem santuário' if nivel is None else f'tem agora um santuário (+{nivel})') + (f': {como}' if como else '')
    if not estado.aplica(E, 'mestre', [['lugar', lid, 'santuario', 'poe', nivel]], onde=lid, texto=txt): return f"{l['nome']} já estava assim: nada mudou."
    return txt + '.'


# ---------- o voto que se quebra, a pobreza e a dívida ----------
def quebra_voto(E, pid, como):
    """os efeitos de quebrar o voto: o voto fica quebrado, a Mana se apaga e fica a marca (maldição de juramento, da categoria do santuário)"""
    import maldicao
    p = E['gente'][pid]; v = p['voto']; c = E['lugares'].get(v.get('santuario'), {}).get('santuario') or 0
    return [['pessoa', pid, 'voto', 'quebra', como], ['pessoa', pid, 'mana', 'poe', 0]] + maldicao.poe(E, pid, dict(nome='o Voto Quebrado', cat=min(c, len(T.CATS) - 1), tipo='marca',
            condicao=dict(tipo='cumprir', texto='a penitência de um clérigo Mestre')), 'juramento', fonte=v.get('santuario'))


def vestiu(E, pid, iid):
    """o voto da lâmina: pôr em uso arma de corte ou de ponta é quebrá-lo"""
    p = E['gente'][pid]; it = E['itens']['itens'].get(iid) or {}
    if not voto_vale(p) or p['voto'].get('qual') != 'lâmina' or it.get('tipo') != 'arma' or T.FAMILIAS.get(it.get('familia'), {}).get('golpe') not in W.VOTO_LAMINA: return ''
    estado.aplica(E, 'maldicao', quebra_voto(E, pid, f"pôs em uso {it['nome']}"), onde=estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} quebra o voto da lâmina")
    return f"{p['nome']} QUEBROU O VOTO DA LÂMINA ao pôr em uso {it['nome']}: a Mana se apaga, e fica uma marca (o Voto Quebrado)."


# ---------- (a parte 2, fase 5b) o grau 5: o preço que fica no mundo ----------
def volta5(E, S, f, pid, ja=()):
    """O QUE O GRAU 5 DEIXA NO MUNDO quando a luta volta ao estado (ato.luta_fecha): o preço pago (o núcleo some; a idade soma o décimo do povo, e quem passa do máximo morre no fim
    da luta; a Mana máxima à metade por 28 dias), o lugar maldito por uma estação (se ainda não é), a notícia que corre a todo povoado, a marca de quem lançou; o Ermo em Armas tira a
    fartura de uma estação do ermo, e os chamados que morreram saem da contagem; quem o Chamado de Volta ergueu fica marcado (uma vez na vida). Devolve (efeitos, morre, linhas)."""
    import noticias, maldicao, tabelas_magia as TM
    p = E['gente'][pid]; dia = E['relogio']['dia']; ef = []; morre = False; linhas = []; G = W.GRAU5
    if f.get('_voltou_agora'): ef.append(['pessoa', pid, 'marca.voltou', 'poe', dia])
    for x in f.get('g5_pagos') or []:
        k = x['feitico']; lid = estado.onde(E, pid); l = E['lugares'][lid]
        if x['moeda'] == 'nucleo' and E['itens']['itens'].get(x.get('item'), {}).get('dono') == pid:
            ef.append(['item', x['item'], 'some']); linhas.append(f"{p['nome']} pagou {_nf(k)} com {E['itens']['itens'][x['item']]['nome']}: o núcleo se desfez")
        elif x['moeda'] == 'anos' and isinstance(p.get('idade'), int):
            mx = (estado._povo_reg(p).get('vida') or (0, 0, 90))[2]; n = W.anos_grau5(mx); morre = p['idade'] + n > mx
            ef.append(['pessoa', pid, 'idade', 'poe', min(p['idade'] + n, mx)])
            linhas.append(f"{p['nome']} pagou {_nf(k)} com {n} anos de vida: " + (f"passou do que o povo {estado.povo(p)} vive ({mx}) e MORRE no fim da luta" if morre else f"tem agora {p['idade'] + n} anos"))
        elif x['moeda'] == 'mana':
            ef.append(['pessoa', pid, 'mana_funda', 'poe', dia + G['mana_dias']])
            linhas.append(f"{p['nome']} pagou {_nf(k)} com a Mana funda: a Mana máxima fica à metade até o Dia {dia + G['mana_dias']}")
        else: continue
        if not isinstance(l.get('maldito'), dict):          # O LUGAR fica maldito por uma estação, da categoria do foco (a virada o tira)
            mo = maldicao.molde(f"o rastro {estado.de_nome(W.NOMES5.get(k, _nf(k)))}", x.get('cat') or 0, G['maldito_tipo'], dict(tipo='sair', lugar=lid))
            ef.append(['lugar', lid, 'maldito', 'poe', dict(mo, ate=dia + G['maldito_dias'], grau5=k)])
        ef += noticias.nova(E, lid, f"{p['nome']} lançou {W.NOMES5.get(k, _nf(k))} {estado.em(E, lid)}: o lugar ficou maldito", peso=G['noticia'], tags=('magia', 'grau5'), janela=True, ja=list(ja) + ef, quem=pid)
        ef.append(['pessoa', pid, 'marca.grau5', 'poe', dict(dia=dia, feitico=k, moeda=x['moeda'])])
        if TM.FEITICOS[k]['tipo'] == 'ermo' and isinstance(l.get('bichos'), dict):      # O ERMO EM ARMAS: a fartura de uma estação; os chamados que morreram saem da contagem
            mortos = {}
            for c in S.get('chamados') or []:
                if c['nome'] in (S.get('ermo5') or []) and any(o['nome'] == c['nome'] and o['estado'] == 'morto' for o in S['L']): mortos[c['especie']] = mortos.get(c['especie'], 0) + 1
            for esp, q in sorted(l['bichos'].items()):
                if not isinstance(q, (int, float)) or q <= 0: continue
                perde = min(q, round((l.get('teto') or {}).get(esp, q) * G['fartura']) + mortos.get(esp, 0))
                if perde: ef.append(['lugar', lid, f'bichos.{esp}', 'soma', -perde])
            linhas.append(f"{l['nome']} perdeu a fartura de uma estação" + (f" (e os chamados que morreram: {sum(mortos.values())})" if mortos else ''))
    return ef, morre, linhas


def virada(E):
    """o dia virou: o voto da pobreza leva ao santuário a prata acima de 50; a dívida acima de Vontade ÷ 10 vira maldição em quem deve (a Conta)"""
    import maldicao, unica_gente
    unica_gente.virada(E)                                   # (a etapa 310, a parte 10) as promessas e os prazos das únicas
    for pid in list(E['gente']):
        p = E['gente'][pid]
        if not isinstance(p, dict) or p.get('estado') != 'vivo': continue
        v = p.get('voto')
        if voto_vale(p) and v.get('qual') == 'pobreza' and p['moedas'] > W.VOTO_POBREZA and v.get('santuario') in E['lugares']:
            x = p['moedas'] - W.VOTO_POBREZA
            estado.aplica(E, 'virada', [['pessoa', pid, 'moedas', 'soma', -x], ['estoque', v['santuario'], 'prata', 'soma', x]], onde=v['santuario'], quem=[pid], texto=f"o voto de {p['nome']} leva {x} de prata ao santuário")
        p = E['gente'][pid]; dv = p.get('divida') or 0; lim = p['atributos']['Vontade'] // W.DIVIDA_LIMITE
        if dv > lim and not unica_gente.divida(E, pid, dv, lim) and not any(isinstance(m, dict) and (m.get('condicao') or {}).get('tipo') == 'divida' for m in p.get('maldicoes') or []):
            c = min(len(T.CATS) - 1, (dv - lim - 1) // max(1, lim))
            estado.aplica(E, 'maldicao', maldicao.poe(E, pid, dict(nome='a Conta', cat=c, tipo='míngua', condicao=dict(tipo='divida')), 'juramento', fonte='pacto', sabe=2), onde=estado.onde(E, pid), quem=[pid],
                          texto=f"a dívida de {p['nome']} vira maldição")
        if p.get('mana_funda') is not None and p['mana_funda'] <= E['relogio']['dia']:      # (fase 5b) a Mana funda acabou: a máxima volta inteira
            estado.aplica(E, 'virada', [['pessoa', pid, 'mana_funda', 'poe', None]], onde=estado.onde(E, pid), quem=[pid], texto=f"a Mana de {p['nome']} volta a encher inteira")
    for lid, l in list(E['lugares'].items()):               # (fase 5b) o lugar maldito pelo grau 5 passou a estação: a marca sai
        mo = l.get('maldito') if isinstance(l, dict) else None
        if isinstance(mo, dict) and mo.get('grau5') and isinstance(mo.get('ate'), int) and mo['ate'] <= E['relogio']['dia']:
            estado.aplica(E, 'virada', [['lugar', lid, 'maldito', 'poe', None]], onde=lid, texto=f"o rastro do grau 5 sai de {l['nome']}")


# ---------- a mesa ----------
def diz(E, pid, mestre=False):
    """a linha da magia de alguém (vazia: a pessoa não tem magia nenhuma)"""
    p = E['gente'][pid]; t = p.get('tradicao'); fs = p.get('feiticos') or []; est = (p.get('marca') or {}).get('estudo') or {}
    if not (t or fs or est or p.get('mana') is not None): return ''
    partes = [f"Mana {diz_mana(p)}" + (f" (de verdade, {estado.mana(p)} de {estado.mana_max(p)})" if mestre and mana_vista(p) != (estado.mana(p), estado.mana_max(p)) else '')]
    if t: partes.append(f"{dict(arcano='o arcano', fé='a fé', verde='o verde', pacto='o pacto')[t]}: {T.MAESTRIAS[mao(p, t)]} ({tantos((p.get('treino') or {}).get(t, 0), 'bloco')})")
    if fs: partes.append('sabe: ' + ', '.join(_nf(f) for f in fs))
    for f, n in est.items(): partes.append(f"estuda {_nf(f)} ({n} de {talento.blocos(p, trad_de(p, f), W.ESTUDO[T.FEITICOS[f]['grau']]) if mestre else '?'} blocos)" if mestre else f"estuda {_nf(f)} ({tantos(n, 'bloco')} feito{'' if n == 1 else 's'})")
    v = p.get('voto')
    if isinstance(v, dict): partes.append(f"voto {'do' if v['qual'] == 'socorro' else 'da'} {v['qual']} ({estado.em(E, v['santuario']) if v.get('santuario') in E['lugares'] else ''})" + (f": QUEBRADO no Dia {v['quebrado']}" if v.get('quebrado') is not None else ''))
    if laco_vale(E, p): partes.append(f"laço com {E['lugares'][p['laco']['ermo']]['nome']} (fartura {fartura(E, p['laco']['ermo']):.0%}" + (f"; a força cai {pena_laco(E, pid)}" if pena_laco(E, pid) else '') + ')')
    if p.get('mana_funda') is not None: partes.append(f"a Mana funda (o preço do grau 5): a máxima à metade até o Dia {p['mana_funda']}")
    if t == 'pacto' or p.get('divida'): partes.append(f"dívida {p.get('divida') or 0} (acima de {p['atributos']['Vontade'] // W.DIVIDA_LIMITE} vira maldição)")
    foco = foco_de(E, pid)
    if foco: partes.append(f"foco: {foco['nome']}")
    return f"{p['nome']}: " + ' · '.join(partes)


def compromisso_diz(E, pid):
    """O QUE A TRADIÇÃO COBRA DE QUEM A SEGUE, dito a ele (a revisão da etapa do Dia 310: o voto, o laço e a dívida passaram a vir do berço, e nada dizia o que proíbem; pôr em uso uma
    adaga quebrava o voto da lâmina sem aviso). Uma linha por compromisso: qual é, o que o quebra ou o que custa, e, no voto da lâmina, as peças DELE que o quebram se postas em uso.
    O nascimento (cria.nasce) e o "Você" da MESA leem daqui. [] para quem não tem nenhum"""
    p = E['gente'][pid]; L = []; v = p.get('voto')
    if voto_vale(p):
        q = v['qual']; s = f"O VOTO {'do' if q == 'socorro' else 'da'} {q}" + (f" (feito {estado.em(E, v['santuario'])})" if v.get('santuario') in E['lugares'] else '') + f": {VOTO_REGRA.get(q, q)}."
        if q == 'pobreza': s += f" Não se quebra: na virada do dia, o que passar de {W.VOTO_POBREZA} vai sozinho ao caixa do santuário (hoje você tem {p.get('moedas', 0)})."
        else: s += ' QUEBRAR o voto apaga a Mana, tira a magia da fé e deixa uma marca (o Voto Quebrado), que só sai com a penitência de um clérigo Mestre.'
        if q == 'lâmina':
            ruins = [f"{i} {it['nome']}" for i, it in E['itens']['itens'].items() if it.get('dono') == pid and it.get('tipo') == 'arma' and T.FAMILIAS.get(it.get('familia'), {}).get('golpe') in W.VOTO_LAMINA]
            s += (f" PÔR EM USO quebra na hora, sem volta (`ato.py vestir`): {' · '.join(ruins)}." if ruins else f" Das suas peças de hoje, nenhuma o quebra; quebra a arma de corte ou de ponta ({', '.join(k for k, f in T.FAMILIAS.items() if f['golpe'] in W.VOTO_LAMINA)}): guardar pode, pôr em uso não.")
        if q == 'socorro': s += ' Quem julga a recusa é o Mestre.'
        L.append(s)
    if p.get('tradicao') == 'verde' and laco_vale(E, p):
        e = p['laco']['ermo']; f = sorted(W.FARTURA, reverse=True)
        L.append(f"O LAÇO com {E['lugares'][e]['nome']} (fartura {fartura(E, e):.0%}): a força do verde segue a fartura desse ermo: " + '; '.join(f"abaixo de {lim:.0%}, {v_} na Conjuração" for lim, v_ in f).replace('-', '−')
                 + '. Quem caça e colhe lá até o fim enfraquece o próprio druida. Ao pé dele, o ermo ensina os feitiços do verde, sem cobrar (`magia_mundo.py estudar FEITICO ermo`).')      # (o jogador de magia) o druida pagava a benzedeira pelo que o mato dá
    if p.get('tradicao') == 'pacto':
        lim = p['atributos']['Vontade'] // W.DIVIDA_LIMITE
        L.append(f"A DÍVIDA do pacto: deve {p.get('divida') or 0}. Sobe com o feitiço forte do pacto e com a praga; acima de {lim} (a Vontade ÷ {W.DIVIDA_LIMITE}) vira maldição em você (a Conta). "
                 f"Paga-se num rito de 1 bloco (`magia_mundo.py divida N pv|osso|erva`). A Mana volta sozinha só até a metade: o resto se paga (`magia_mundo.py paga N pv|divida`).")
    return L


def voce(E):
    pid = estado.eu(E); p = E['gente'].get(pid) if pid else None
    if not isinstance(p, dict) or p.get('estado') != 'vivo': return []
    x = diz(E, pid)
    return __import__('ensino').voce(E, pid, x) + __import__('leva_magia').voce(E, pid) + __import__('magia_cena').agora(E, pid) + __import__('tempero').voce(E, pid) + compromisso_diz(E, pid) + __import__('unica_gente').voce(E)      # (a etapa 310, a parte 10) o que ele deve, o que leva pronto, o que vê


def mesa(E):
    """a magia daqui: quem sabe feitiço e ensina (e por quanto), o santuário, os serviços de pessoa a pessoa"""
    pid = estado.eu(E); p = E['gente'].get(pid) if pid else None
    if not isinstance(p, dict) or p.get('estado') != 'vivo' or estado.fora(E, pid): return []
    lid = p['lugar']; l = E['lugares'][lid]; L = []; aqui = [(k, q) for k, q in E['gente'].items() if k != pid and q.get('estado') == 'vivo' and q['lugar'] == lid and not estado.fora(E, k)]
    especial = lambda k: __import__('ensino').a_voce(E, pid, k)      # (a equipe, MAGIA)
    trata = lambda q: mao_trata(q) >= W.TRATAR_MAO[0]; grave = lambda q: mao_trata(q) >= W.TRATAR_MAO[1]; o_que = lambda q: 'ferida, também a grave' if grave(q) else 'ferida leve'      # (a equipe, o jogador de ofício) dizia só "trata ferida", e quem a tinha grave comprava o remédio para ouvir não
    luta = lambda q: [f for f in q.get('feiticos') or [] if T.FEITICOS[f]['grau'] >= 1 or f not in T.TRUQUES]
    naograve = lambda q: any(f['grave'] for f in p['feridas']) and trata(q) and not grave(q)      # (o jogador de guerra) a mesa mandava ao curandeiro quem só tinha ferida grave, e o tratar recusava
    quem = sorted(((k, q) for k, q in aqui if luta(q)), key=lambda kq: (not especial(kq[0]), -len(luta(kq[1]))))      # quem mais sabe, primeiro (a ordem de quem empata é a de sempre); (a equipe, MAGIA) antes de todos, quem ensina a ELE por menos
    ja = __import__('explica').sabe(E, pid, 'servicos'); QUEM = min(5, W.MESA_MAGIA['quem']) if ja else W.MESA_MAGIA['quem']     # (as pequenas coisas) lido uma vez o que cada um sabe, cinco pessoas com três feitiços cada bastam (`gente.py quem` e `magia_mundo.py ver ID` dizem o resto)
    paga = lambda q: M.SALARIO[q.get('grau_oficio', 'diarista')]; ps = [paga(q) for _, q in quem[:QUEM]]; comum = max(set(ps), key=lambda x: (ps.count(x), x), default=None); comum = comum if ps.count(comum) >= 3 else None      # o preço que três ou mais cobram diz-se uma vez, no alto
    for k, q in quem[:QUEM]:                # (a etapa do Dia 310: agora há muita gente de magia) uma linha curta por pessoa, com o teto
        fs = sorted(q['feiticos'], key=lambda f: -T.FEITICOS[f]['grau']); n = 3 if ja else W.MESA_MAGIA['feiticos']
        L.append(f"- {q['nome']}: {', '.join(_nf(f) for f in fs[:n])}" + (f' e mais {len(fs) - n}' if len(fs) > n else '') + ('' if paga(q) == comum else f" · ensina a {paga(q)} de prata por bloco")
                 + (' · lê maldição, dom e peça' if not pode_ler(E, q) else '') + (' · quebra maldição (rito)' if not pode_quebrar(E, q) else '') + (' · cura' if 'cura' in fs[n:] else '') + (f' · trata {o_que(q)}' + (' (a sua, grave, não)' if naograve(q) else '') if trata(q) else '') + especial(k))
    if len(quem) > QUEM: L.append(f"- e mais {len(quem) - QUEM} que sabe{'m' if len(quem) - QUEM > 1 else ''} magia: " + ', '.join(q['nome'] for _, q in quem[QUEM:]))
    so = [(q['nome'], [f for f in q['feiticos'] if f in T.TRUQUES]) for k, q in aqui if q.get('feiticos') and not luta(q)]; vistos = all(q.get('papel') for k, q in aqui if q.get('feiticos') and not luta(q))
    if so:                                                  # (quem tem papel já sai na lista "Quem está aqui" com o truque que sabe: gente.apresenta; não se repete)
        n = W.MESA_MAGIA['truque']
        L.append((f"- um truque da casa ({W.SERVICO['truque']} de prata): " if ja else f"- um truque da casa ({W.SERVICO['truque']} de prata a vez; quem sabe ensina em {W.ESTUDO[0]} blocos, ao salário dele): ") + (f"{len(so)} daqui sabem (quem e qual: {'`gente.py quem`' if ja else '"Quem está aqui"'})" if vistos and len(so) > 1 else
                 ', '.join(f"{a} ({' e '.join(_nf(f) for f in fs)})" for a, fs in so[:n]) + (f' e mais {len(so) - n}' if len(so) > n else '')))
    ts = {}
    for k, q in aqui:
        if not luta(q) and trata(q): ts.setdefault(o_que(q), []).append(q['nome'])
    for o_q, ns in ts.items(): L.append(f"- {', '.join(ns)}: trata{'m' if len(ns) > 1 else ''} {o_q} ({W.SERVICO['tratar']} de prata e um remédio; um tratamento por dia{'' if 'grave' in o_q else f'; a grave pede mão de {T.MAESTRIAS[W.TRATAR_MAO[1]]}'})" + (f". A sua, GRAVE, não: {M.FERIDA_DIAS[1]} dias de repouso, ou a mão que a trate" if 'grave' not in o_q and any(fe['grave'] for fe in p['feridas']) else ''))
    if p.get('feridas') and p['estado'] == 'vivo':          # (o jogador de guerra) o ferido lia quem trata, e não a ordem que o trata
        ja = (p.get('marca') or {}).get('tratado_dia') == E['relogio']['dia']; cura = next((k for k, q in aqui if (grave if any(f['grave'] for f in p['feridas']) else trata)(q)), None)
        if cura and not ja: L.append('- a sua ferida: ' + ('' if (p.get('carga') or {}).get('remédio') or (E['gente'][cura].get('carga') or {}).get('remédio') else '`mercado.py comprar remédio 1` e ') + f'`magia_mundo.py tratar eu quem={cura}`')
    if any(f['grave'] for f in p.get('feridas') or []) and not any(grave(q) for q in [p] + [q for _, q in aqui]):      # (a equipe, o jogador de ofício) como a do coletor da Rara: o ferido não procura às cegas
        import regiao, contrato; S = regiao.saltos(E, lid); m = min(((contrato._volta_dias(E, lid, q['lugar']), S[q['lugar']], k) for k, q in E['gente'].items() if q.get('estado') == 'vivo' and S.get(q['lugar'], 0) > 0 and grave(q) and not estado.fora(E, k)), default=None)
        if m: q = E['gente'][m[2]]; L.append(f"- a sua ferida grave, ninguém daqui a trata: o mais perto é {q['nome']} [`{m[2]}`], {contrato._papel_diz(q, 'gente da terra')}, {estado.em(E, q['lugar'])} ({contrato._dias(m[0])} de estrada)")
    if l.get('santuario') is not None: L.append(f"- o santuário (+{l['santuario']}): o voto, a prece, `magia_mundo.py agua N`, `magia_mundo.py benzer ARMA`, `magia_mundo.py jornal N`" if ja else f"- o santuário (+{l['santuario']}): o voto se faz aqui; a prece enche a Mana; a água benta e a bênção da arma (`magia_mundo.py agua N`, `benzer ARMA`); o jornal (`magia_mundo.py jornal N`)")
    if l.get('santuario') is not None and p.get('tradicao') == 'fé' and voto_vale(p): L.append('- o altar ensina a você os feitiços da fé, sem cobrar: `magia_mundo.py estudar FEITICO santuario`')      # (o jogador de magia) a mesa só mostrava quem cobra
    L = __import__('leva_magia').rua(E, lid, pid) + L                          # (a segunda leva) a magia que se vê, na boca da cena
    if not L: return []
    if ja: return ['## A magia daqui', f"(o preço de cada serviço e de cada lição: `magia_mundo.py ver ID` e `estudar`; cura {W.SERVICO['cura']} o lance, ler {W.SERVICO['ler']}" + (f"; ensina-se a {comum} de prata por bloco, salvo onde se diz outro preço)" if comum else ')')] + L
    return ['## A magia daqui', f"Os serviços, de pessoa a pessoa (o personagem paga a quem presta; o que ele faz pela gente do mundo sai sem cobrança): ler {W.SERVICO['ler']} · cura {W.SERVICO['cura']} o lance · bênção {W.SERVICO['bencao']} por pessoa · "
            f"tratar {W.SERVICO['tratar']} e o remédio · benzer a arma {W.SERVICO['benzer']} · o rito de quebrar: {', '.join(f'{FEM[c]} {W.preco_quebrar(c)}' for c in range(3))} de prata. " + (f"Cada um ensina a {comum} de prata por bloco (quem cobra outro preço, a linha diz), até {M.JORNADA} blocos por dia" if comum else f"Quem ensina dá até {M.JORNADA} blocos por dia")] + L


def so_mestre(E):
    """quem lança, no lugar do personagem: a Mana, a tradição, o que sabe (tudo). (A etapa do Dia 310) Com gente de truque em toda casa: a linha inteira só de quem tem a Mana mexida, ou é o
    personagem, ou estuda; os outros de magia de luta, só o nome e a Mana, numa linha (quem só tem truque já está na mesa: não há o que esconder)"""
    pid = estado.eu(E)
    if not pid: return []
    aqui = estado.onde(E, pid); L = []; curtos = []; ja = __import__('explica').sabe(E, pid, 'mestre')
    for k, q in E['gente'].items():
        if not isinstance(q, dict) or q.get('estado') != 'vivo' or not (k == pid or estado.onde(E, k) == aqui): continue
        x = diz(E, k, mestre=True)
        if not x: continue
        a, b = mana_vista(q); cheia = a >= b and not (q.get('marca') or {}).get('estudo') and not q.get('maldicoes')
        if (k == pid or not cheia) and not (k == pid and cheia and ja): L.append(f"magia de {x}")      # (as pequenas coisas) a dele, de Mana cheia e sem nada escondido, já está no "Você"
        elif q.get('tradicao') and any(T.FEITICOS[f]['grau'] >= 1 for f in q.get('feiticos') or []): curtos.append(f"{q['nome']} ({q['tradicao']}, mão {mao(q, q['tradicao'])}, Mana {b})")
    n = W.MESA_MAGIA['mestre']
    L += __import__('unica_gente').so_mestre(E)             # (a etapa 310, a parte 10) as verdades e os prazos das únicas
    return L + ([f"magia de quem está aqui, de Mana cheia (`magia_mundo.py ver PID`): {', '.join(curtos[:n])}" + (f' e mais {len(curtos) - n}' if len(curtos) > n else '')] if curtos and not ja else [])


# ---------- a linha de comando ----------
@__import__('ganchos').na_tela      # (variedade)
def main(a=None):
    a = sys.argv[1:] if a is None else list(a)
    op = dict(x.split('=', 1) for x in a if '=' in x); pos = [x for x in a if '=' not in x]
    cmds = ('ver', 'estudar', 'voto', 'laco', 'pacto', 'prece', 'paga', 'divida', 'lancar', 'ler', 'praga', 'agua', 'benzer', 'tratar', 'jornal', 'santuario', 'compra', 'licao')
    cmds += ('improviso',)                                  # (a equipe, céu) a magia de improviso
    if not pos or pos[0] not in cmds: print(__doc__); return
    falta = lambda o_que, exemplo: sys.exit(f'{o_que}: `python3 magia_mundo.py {exemplo}`')
    E = estado.carrega(); pos, op = estado.eu_dito(E, pos, op); pid = op.get('quem') or estado.eu(E)
    if pid not in E['gente']: sys.exit(estado.falta_pessoa(pid))
    num = lambda i, ex: int(pos[i]) if len(pos) > i and pos[i].isdigit() and int(pos[i]) >= 1 else falta('diga quantos, em número inteiro (1 ou mais)', ex)
    if pos[0] == 'ver':
        q = pos[1] if len(pos) > 1 else estado.eu(E)
        if q not in E['gente']: sys.exit(f'não há a pessoa "{q}"')
        estado.em_cena(E, q)                                # quem não é o personagem aparece como volta à cena agora (o descanso em casa, com a Mana); este comando só olha: nada é gravado
        print(diz(E, q) or f"{E['gente'][q]['nome']} não tem magia nenhuma (nem tradição, nem feitiço)."); return
    conta = pos[0] in ('lancar', 'praga') and 'conta' in pos[1:]; pos = [x for x in pos if x != 'conta'] if conta else pos      # (a conferência) a chance vai à mesa antes do dado
    if pos[0] in ('estudar', 'lancar', 'licao') and len(pos) > 1: pos = T.feitico_dito(pos, 1, E['gente'][pid].get('feiticos') or () if pos[0] == 'lancar' else ())      # (a equipe, MAGIA) "lança de fogo", "lanca-de-fogo", "cura em roda"
    if pos[0] in ('estudar', 'lancar') and len(pos) > 1 and (pos[1] not in T.FEITICOS or __import__('elementos_var').calado(E, pid, pos[1])):      # (a equipe, MAGIA) o nome errado diz o parecido
        dito = ' '.join(x for x in pos[1:] if x not in ('santuario', 'ermo', 'lugar')); sabe = ', '.join(_nf(f) for f in E['gente'][pid].get('feiticos') or []); sys.exit(f'feitiço desconhecido: "{dito}"{T.quis_dizer(dito)}' + (f". {E['gente'][pid]['nome']} sabe: {sabe or 'nenhum feitiço'}" if pos[0] == 'lancar' else '. Quem ensina aqui, e o quê: a MESA, em "A magia daqui"'))      # (variedade)
    pos = __import__('sombra').palavras('magia_mundo', pos, op)      # (o que sobra) a palavra e a opção que o comando não conhece recusam aqui: tabelas_palavras.py
    if pos[0] == 'estudar':
        if len(pos) < 2: falta('diga o feitiço e a fonte', 'estudar seta com=anselmo')
        fonte = {'com': op['com']} if op.get('com') else {'escrito': op['escrito']} if op.get('escrito') else {'tumulo': op['tumulo']} if op.get('tumulo') else ('santuario' if 'santuario' in pos[2:] else 'ermo' if 'ermo' in pos[2:] else 'lugar' if 'lugar' in pos[2:] else None)      # (variedade) lugar
        out = estudar(E, pid, pos[1], fonte, blocos=op.get('blocos') or next((x for x in pos[2:] if x.isdigit()), None))['texto']      # (a equipe, feitiços) `estudar escudo 2 santuario`, como o `jornal 2`: o número solto era ignorado, e o estudo ia até a fome
    elif pos[0] == 'voto': out = voto(E, pid, pos[1]) if len(pos) > 1 else diz_votos()      # (os acertos) sozinho é leitura: diz os votos e sai bem, que a MESA o oferece
    elif pos[0] == 'laco': out = laco(E, pid, pos[1]) if len(pos) > 1 else diz_laco(E, pid)
    elif pos[0] == 'pacto': out = pacto(E, pid)
    elif pos[0] == 'prece': out = prece(E, pid)
    elif pos[0] == 'licao': out = __import__('leva_magia').licao(E, pid, pos[1]) if len(pos) > 1 else '\n'.join(__import__('leva_magia').voce(E, pid)) or 'não há lição a escolher.'
    elif pos[0] == 'paga': out = paga(E, pid, num(1, 'paga 4 pv'), pos[2] if len(pos) > 2 else 'pv')
    elif pos[0] == 'divida': out = paga_divida(E, pid, num(1, 'divida 1 pv'), pos[2] if len(pos) > 2 else 'pv')
    elif pos[0] == 'lancar': out = lancar(E, pid, pos[1] if len(pos) > 1 else falta('diga o feitiço', 'lancar cura alvo=eu'), alvo=op.get('alvo'), paga_=op.get('paga'), op=dict(op, conta=conta, **{x: True for x in ('outro', 'vai') if x in pos[2:]}))      # (variedade) outro, vai
    elif pos[0] == 'ler': out = ler(E, pid, pos[1] if len(pos) > 1 else falta('diga o que ler', 'ler maldicao eu'), pos[2] if len(pos) > 2 else None, paga_=op.get('paga'))
    elif pos[0] == 'praga': out = praga(E, pid, pos[1] if len(pos) > 1 else falta('diga em quem', 'praga tome'), tipo=op.get('tipo', 'míngua'), nome=pos[2] if len(pos) > 2 else None, so_conta=conta)
    elif pos[0] == 'agua': out = agua(E, pid, num(1, 'agua 2'))
    elif pos[0] == 'benzer': out = benzer(E, pid, pos[1] if len(pos) > 1 else falta('diga a arma', 'benzer i0007'), paga_=op.get('paga'))
    elif pos[0] == 'tratar': out = tratar(E, pid, pos[1] if len(pos) > 1 else falta('diga quem tratar', 'tratar eu'), paga_=op.get('paga'), segundo=op.get('e'))
    elif pos[0] == 'improviso': out = __import__('improviso').comando(E, pid, pos[1:], op)      # (a equipe, céu) a chance antes, o dado depois, uma frase
    elif pos[0] == 'compra':
        if len(pos) < 3 or not op.get('de'): falta('diga o bem, quantos e de quem', 'compra veneno:1 1 de=quiteria preco=40')
        out = compra(E, pid, pos[1], pos[2], op['de'], preco=op.get('preco'))
    elif pos[0] == 'jornal':
        import oficio
        out = oficio.jornal(E, pid, num(1, 'jornal 2'), oficio='fé')['texto']
    else:
        if len(pos) < 2 or not (pos[1] == 'nada' or pos[1].isdigit()): falta('diga o nível do santuário, de 0 a 4, ou "nada"', 'santuario 1 "a capela da vila"')
        out = poe_santuario(E, E['gente'][pid]['lugar'], None if pos[1] == 'nada' else int(pos[1]), como=pos[2] if len(pos) > 2 else '')
    if conta: print(out); return                            # (a conferência) só a chance: nada se grava
    estado.grava(E)
    print(out)
    print(ato.ultima_linha(E, pid))


if __name__ == '__main__':
    __import__('ganchos').tela_inteira()      # (variedade)
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    if __import__('unica_gente').comando('magia_mundo'): sys.exit()      # (a etapa 310, a parte 10) a ordem de uma única da gente
    main()
