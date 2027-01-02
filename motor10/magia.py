#!/usr/bin/env python3
"""magia.py — MOTOR 10, ETAPA DA MAGIA: A MAGIA NA LUTA (capítulo 11; os números no tabelas_magia.py; o contrato: projeto/ETAPA_MAGIA.md, seção 10).

O luta.py chama daqui o que a magia pede, e SÓ numa luta com magia (S['magia']: alguém traz feitiço, foco, amuleto, encanto, poção, elixir, veneno na lâmina,
traço novo, fases ou pena de maldição). A luta sem nada disso é a de sempre, dado por dado.

  QUEM LANÇA: quem traz feitiços (gente, povo, ou bicho com o traço "lança"). A Conjuração é a mão da tradição, o dom nela, metade do bônus do atributo dela
  e o bônus do foco (o bicho que lança: o instinto e o corpo). O que voa vai contra a Defesa inteira, como um tiro; a área, contra a Defesa sem escudo e sem
  arma; o que prende, assusta ou amaldiçoa, contra a Firmeza (mais o calejo). O dano é o do aço: dado × 4 × valor do foco ÷ guarda × força do feitiço.
  A Mana volta 1 no começo de cada turno de quem lança. O feitiço de grau 2 gasta o turno; o de grau 3 é LONGO: sai no começo do turno seguinte, e quem
  canaliza e apanha testa a concentração. Lançar com o inimigo colado dá a ele um golpe livre. Dois 1 no dado: RETROCHOQUE (no lance forçado, basta um 1).
  Sem Mana, pode-se lançar NO OSSO (só por ordem: cada ponto que falta custa 5% do PV máximo, e o lance é forçado).
  A POÇÃO (1 ação; dar de beber a um aliado colado, também), A PEÇA ENCANTADA (uma vez por luta, um degrau abaixo da peça), OS NOVE TRAÇOS NOVOS e AS FASES DO CHEFE.

Uso em código (o que as outras frentes chamam):
  escolhe(S, f)              o que faz agora quem o jogador não comanda e lança, bebe ou solta um encanto (gente, povo ou bicho): a ação, ou None (luta como sempre)
  tem_magia(f) · prepara(S, f) · guarda(S, e) · firmeza(S, e) · conj(S, f, feitico)      (as contas, para quem quiser ler)
  As ordens de quem o jogador comanda (luta.ordem): lancar FEITICO [cheio] [em ALVO | casa N] [sempre] [osso] [neblina|lama] [dominio] · beber POCAO [em ALIADO] · usar [PECA] [em ALVO | casa N]
  (a equipe, MAGIA) o nome do feitiço e o da poção valem com espaço, com hífen e sem acento; `cheio` (ou cheia): o mesmo feitiço com o turno todo e mais Mana (tabelas_feiticos.CHEIO); o de grau 5 leva `preco=nucleo|anos|mana`
  (A PARTE 2, FASE 1b: os efeitos de foco e de amuleto: a Chama e a Guarda Mágica no dano, o Foco Certeiro na Conjuração, a Firmeza, a Refletora do escudo, o Domínio do foco
  (`dominio` na ordem; o robô o solta no primeiro feitiço de grau 2 ou mais), e o calejo por família: o feitiço de controle que pega soma na resistência à carga da família dele,
  e o controle de arma da mesma família soma na Firmeza contra ele, sem contar duas vezes.)
  (A PARTE 2, FASE 2: as três de lançar, só numa luta em que alguém traz habilidade: A CORRENTE (cada feitiço seguido, +1 na Conjuração no teto de +8 e +5% de dano de feitiço,
  TÉCNICA; golpear, andar ou ser atordoado zera), A MÃO NO RITO (o longo que se perde devolve metade da Mana; do Adepto, o longo sai uma rodada mais cedo uma vez por luta; do
  Mestre, sempre) e A MANA CURTA (o primeiro feitiço da luta custa menos); e o Rito de Veia (+1 dado em cada feitiço; a cura de magia em quem o abriu vale metade).)
"""
import copy, functools, math, re, sys, unicodedata
import tabelas as T
import tabelas_bichos as TB
import tabelas_magia as TM
import tabelas_magia_mundo as W
import tabelas_povos as TP
import tabelas_efeitos as TE
import tabelas_habilidades as HT
import tabelas_dons as TD
import luta as L
import classe
import ganchos as G      # (variedade)
import unica_luta

DANO_LONGE = ('seta', 'lança-de-fogo', 'bola-de-fogo', 'raio')      # quem sabe destes e não tem o que lançar, espera a Mana voltar em vez de ir ao corpo a corpo
ORDEM_ROBO = ('cura-em-roda', 'cura', 'amparo', 'desfazer', 'passo-curto', 'círculo-santo', 'escudo', 'muralha-de-luz', 'casca', 'guarda', 'bênção', 'fio-aceso', 'mordaça', 'mau-olhado', 'nó', 'sono', 'medo', 'afugentar',
              'clarão', 'névoa', 'sombra', 'prender', 'raízes', 'rajada', 'vinha', 'breu', 'esconjuro', 'queda-de-estrela', 'fome-da-cova', 'inverno', 'tremor', 'bola-de-fogo', 'enxame', 'velho-do-ermo', 'chamar', 'cão-de-sombra', 'seiva', 'aguaceiro', '*dano', 'luz')
# (fase 5b, os consertos do robô R2, R3, R6: a névoa entra na ordem; o chamar e a seiva vêm antes do dano, senão não saíam nunca)
DANO_CENA = ('faísca', 'granizo', 'unha-da-noite')      # (a equipe, MAGIA) os que pedem uma cena: antes do de sempre quando ela está armada (_na_cena); fora dela, só de quem não sabe outro
DANO_ROBO = ('raio', 'lança-de-fogo', 'estilhaço', 'sanguessuga') + DANO_CENA + ('seta', 'castigo', 'espinho', 'sangria', 'juízo') + DANO_CENA
HOSTIS = ('dano', 'area', 'poe', 'medo', 'empurra', 'hora', 'chuva', 'divida')
TF = TM.TF                  # (a segunda leva) os números dos feitiços novos
GRAU5 = 5                   # (fase 5b) o grau do apelão (o grau 5: outra regra; nunca forçado, um por luta, fora do Domínio e do encanto, o preço fora da luta)
def grau(k): return T.FEITICOS[k]['grau']


# ---------- quem é quem ----------
def _na_area(al, x, alvo, n):
    """até n na área, os mais perto do meio dela. Se a gente é mais do que a área pega e o alvo dito (`em NOME`) ficaria de fora, ele toma o lugar do último: quem se mira é sempre um dos que ela pega"""
    al = sorted(al, key=lambda o: abs(o['x'] - x)); dito = next((o for o in al[n:] if o['nome'] == alvo), None)
    return al[:n] if dito is None else al[:n - 1] + [dito]


def de_fogo(k): return TM.FEITICOS.get(k, {}).get('elem') == 'fogo'      # (fase 3) os feitiços de fogo (o Lambido do Fogo tira um terço deles, o couro que aprendeu os morde); (a equipe, MAGIA) pelo elemento, e não por uma lista: a faísca, a queda de estrela, a chuva de brasa e o feitiço do seu jeito que ganhou fogo queimam igual
def elem_de(k): return TM.FEITICOS.get(k, {}).get('elem') or ('fogo' if k == 'frasco-fogo' else None)      # (variedade) o elemento que os pontos da luta recebem
def ess_de(k): return elem_de(k) or __import__('elementos').ess(k)      # (variedade) a essência do feitiço que não tem elemento escrito: só os pontos do dano a leem, com S['var']
def _ate(S, k, n): return min(n, __import__('elementos').alcance(S, k)) if S.get('var') else n      # (variedade) o alcance neste céu: a neblina e a chuva o encurtam
def familia(k): k = _b(k); return TE.FEITICO_FAMILIA.get(k) or TF.FAMILIA.get(k)      # (a equipe, MAGIA) a família do controle: os novos têm a deles, e o feitiço do seu jeito tem a do feitiço de que saiu
def tem(f, t): return t in (f.get('tracos') or ())
def ve(f, k): return (f.get('est') or {}).get(k)                     # o estado k (o prazo ou o valor), ou None
def sem_vida(f): return tem(f, 'sem vida')
def nome(k): return HT.ARTES[k]['nome'] if k in HT.ARTES else T.nome_feitico(k)      # (a etapa 310) a Arte grande fere pela mesma conta (fere)
def _b(k): return T.FEITICOS.get(k, {}).get('base') or k      # (o feitiço do seu jeito) o nome do feitiço de que este saiu
def _lista(f, k): return f.setdefault(k, [])
def _s(n): return '' if n == 1 else 's'
def conta(S, k, v=1): c = S.setdefault('conta', {}); c[k] = c.get(k, 0) + v          # os contadores que as provas leem


@functools.lru_cache(maxsize=4096)      # (variedade) a leitura da tela a chama centenas de milhares de vezes, com as mesmas palavras
def _sem_acento(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')


def mana_diz(f):
    """a Mana como vai à mesa: "agora/máxima", sem o dom escondido (quem traz `mana_vista` tem um dom de tradição que ainda não viu: a mesa mostra a conta que ele conhece)"""
    mx = f.get('mana_vista', f.get('mana_max', 0)); return f"{min(f.get('mana', 0), mx)}/{mx}"


def tem_magia(f):
    """este lutador traz magia para a luta? (então a luta inteira é de magia: os outros também podem ser alvo dela)"""
    return bool(f.get('feiticos') or f.get('foco') or f.get('amuleto') or f.get('encantos') or f.get('carga') or f.get('elixires') or f.get('fases') or f.get('benzido') or f.get('males_p')
                or f.get('pena_magia') or f.get('maldito') or f.get('maldicoes') or any(t in T.TRACOS_NOVOS for t in f.get('tracos') or ())
                or any(w and w.get('veneno') is not None for w in (f.get('arma'), f.get('arma2'))) or _arte_grande(f))


def _arte_grande(f):
    """(a etapa 310) traz uma ARTE GRANDE (a magia do guerreiro: paga Mana, e o amuleto e a Firmeza valem contra ela)"""
    return any(k in HT.ARTES and HT.ARTES[k]['porte'] == 'grande' for k in (f.get('hab') or ()))


def prepara(S, f):
    """os campos da luta de magia, em cada lutador de uma luta com magia (quem veio sem a ficha inteira ganha o valor neutro)"""
    f.setdefault('est', {}); f.setdefault('calejo', 0); f.setdefault('canaliza', None)
    for k in ('feiticos', 'tracos', 'fases', 'encantos', 'elixires'): f[k] = list(f.get(k) or [])
    f['carga'] = {b: q for b, q in (f.get('carga') or {}).items() if q}
    for i, x in enumerate(f['elixires']): x.setdefault('id', f"elixir {i + 1} de {f['nome']}")
    at = f.setdefault('atributos', {'Afinidade': 40, 'Vontade': f['vontade_b'] * 10, 'Vigor': 50})
    f.setdefault('m_trad', {t: f.get('maestria', 0) for t in T.TRADICOES}); f.setdefault('cat_corpo', 0); f.setdefault('pena', 0); f.setdefault('afin_b', T.bonus_luta(at.get('Afinidade', 40)))
    f.setdefault('firmeza0', T.FIRMEZA_BASE + f['vontade_b'] / 2 + f.get('maestria', 0) / 2); f.setdefault('doses', 0); f.setdefault('curado', 0)
    if f.get('benzido'): f['est']['benzido'] = TM.PRAZO_SEM_FIM
    if isinstance(f.get('guarda_p'), int) and not isinstance(f['guarda_p'], bool): f['est']['guarda_p'] = max(f['guarda_p'], f['est'].get('guarda_p', -1) if f['est'].get('guarda_p') is not None else -1)      # a poção de guarda bebida antes da luta (marca.guarda)
    for k_, v_ in (f.pop('males_p', None) or {}).items(): f['males'] = {**(f.get('males') or {}), k_: max(v_, (f.get('males') or {}).get(k_, 0))}      # (a bancada inteira) a poção de cinza ou de sapo bebida antes da luta
    if sem_vida(f): f['moral'] = 'firme'                                # quem não tem vida não testa a coragem: não foge
    if f['feiticos']:
        if not f.get('mana_max'): f['mana_max'] = T.mana_max(at.get('Afinidade', 40), at.get('Vontade', 45), f.get('maestria', 0))
        f['mana'] = f['mana_max'] if f.get('mana') is None else max(0, min(f['mana'], f['mana_max']))
    elif _arte_grande(f) and not f.get('mana_max'):         # (a etapa 310) o guerreiro do banco e o que veio sem a conta do estado: a Mana de toda pessoa (a Afinidade e a Vontade; a mão na arma não a dá), cheia
        f['mana'] = f['mana_max'] = T.mana_max(at.get('Afinidade', 40), at.get('Vontade', 45), 0)


# ---------- a conta ----------
def _d4_lance(f, k):
    """(o peso) os d4 do atributo da tradição no dado do lance (o bicho: a Afinidade)"""
    try: atr = 'Afinidade' if f.get('bicho') else T.TRADICOES[trad_de(f, k)]
    except Exception: atr = 'Afinidade'
    return L.d4_de(f, atr)


def trad_de(f, k):
    """a tradição pela qual se lança k: a do feitiço; o truque, a melhor mão de quem lança"""
    de = T.FEITICOS[k]['de']
    if de != 'todas': return de
    mt = f.get('m_trad') or {}
    return max(T.TRADICOES, key=lambda t: (mt.get(t, 0), t == f.get('tradicao')))


def foco(S, f, trad):
    """(a categoria que o foco rende para esta tradição, o que tira da Conjuração, × o valor). Sem foco: Comum, −4. Foco de outra tradição: uma categoria abaixo.
    O bicho que lança: o corpo é o foco."""
    if f.get('bicho'): return f.get('cat_corpo', 0), 0, 1.0
    k = f.get('foco')
    if k and L.inteiro(S, k) and f.get('foco_cat') is not None:
        fo = T.FOCOS[S['itens'][k]['forma']]; c = f['foco_cat'] - (0 if trad in fo['de'] else TM.FOCO_OUTRA)
        if c >= 0: return c, f.get('foco_mais', 0) - f.get('foco_falta', 0), fo['vezes']
    return 0, TM.SEM_FOCO, 1.0


def penas(S, f):
    """as penas da luta na mão de quem lança: o abalo, o braço ferido, o enjoo, e a pior pena de magia (mau-olhado, veneno, maldição: não somam; a da maldição já está na pena do corpo)"""
    pm = f.get('pena_magia', 0) or 0; ol = TM.ESTADOS['olhado']['conj'] if ve(f, 'olhado') else 0; vn = TB.VENENO['acerto'] if f.get('veneno') else 0
    return (L._medo_acerto(f) + (min(0, unica_luta.fixo(S, f, 'acerto')) if f.get('uni') else 0) + sum(T.FERIDAS['braços'][1 if gr else 0] for p, gr in f['feridas'] if p == 'braços')
            + (TM.ESTADOS['enjoo'] if ve(f, 'enjoo') else 0) + min(pm, ol, vn) - pm + (S.get('_vivo') or 0))      # (variedade) o feitiço vivo já sabe o caminho: a mira dele


def conj(S, f, k, fonte=None):
    """(a Conjuração, a categoria do foco, × o valor do foco, o dom que entrou, a força do feitiço) para lançar k agora"""
    at = f.get('atributos') or {}
    if fonte is not None:                                   # a peça encantada: 2 por grau de quem gravou, o bônus de Afinidade do dono ÷ 2, e a peça como foco um degrau abaixo
        e = f['encantos'][fonte]; c = e['cat']
        base = TM.ENCANTO['por_grau'] * e['grau'] + f.get('afin_b', 4) / 2 + T.BON[c]; return base + f.get('pena', 0) + penas(S, f), c, 1.0, 0, T.forca_mult(at.get('Afinidade', 40)) * e.get('forca', 1)      # (a parte 10: a segunda soltura da Runa que Volta vale menos)
    trad = trad_de(f, k); c, mais, vezes = foco(S, f, trad); a = at.get('Afinidade' if f.get('bicho') else T.TRADICOES[trad], 40)
    m = f.get('maestria', 0) if f.get('bicho') else (f.get('m_trad') or {}).get(trad, 0)
    dom = 0 if f.get('bicho') else int((f.get('dom') or {}).get(trad, 0) or 0)
    laco = (f.get('pena_laco') or 0) if trad == 'verde' else 0         # o druida cujo ermo do laço foi caçado até o fim perde a força (magia_mundo.pena_laco: o estado.lutador traz)
    fc = 0 if f.get('bicho') else min(TE.FIXO_TETO, (_fx_foco(S, f, 'foco_certeiro') or 0) + (f.get('corrente') or 0) * HT.CORRENTE_CONJ)       # (fase 1b) o Foco Certeiro do foco; (fase 2) a Corrente (P3: até +8)
    return m + dom + T.bonus_luta(a) / 2 + T.BON[c] + mais + laco + f.get('pena', 0) + penas(S, f) + fc + f.get('arv_conj', 0) + f.get('uni_conj', 0) + (f.get('povo_conj') or {}).get(trad, 0), c, vezes, dom, T.forca_mult(a)


def _fx_foco(S, f, k):
    """(fase 1b) um efeito do foco de quem lança (a Chama, o Foco Certeiro, o Domínio): só o foco inteiro, em uso"""
    fo = f.get('foco')
    if not fo or not L.inteiro(S, fo): return None
    return next((src['efeitos'].get(k) for src in f.get('fontes') or [] if src.get('item') == fo), None)


def falta_mao(f, k, fonte=None):
    """quantos graus de mão faltam para k (abaixo da mão o lance é forçado). A peça encantada e o bicho que lança não forçam."""
    if fonte is not None or f.get('bicho'): return 0
    return max(0, math.ceil((TM.MAO[T.FEITICOS[k]['grau']] - (f.get('m_trad') or {}).get(trad_de(f, k), 0)) / 2))


# (a equipe, MAGIA) CURTO OU CHEIO: o mesmo feitiço, o turno todo e mais Mana (a tabela e as frases: tabelas_feiticos.CHEIO). Só sai por ordem (`lancar seta cheia em NOME`)
def cheio_de(k): return TF.CHEIO.get(_b(k))
def mana_de(k, cheio=False): return T.FEITICOS[k]['mana'] + (cheio_de(k)['mana'] - T.FEITICOS[_b(k)]['mana'] if cheio else 0)
def nome_c(k, cheio=False): return nome(k) + (' ' + cheio_de(k)['pal'] if cheio else '')
def dito(S, f, k, cheio=False):      # (variedade)
    """(variedade) o nome do feitiço que f tem na boca, como a mesa o pode dizer: o que ninguém deste lado sabe nem viu é `uma palavra que você não conhece`, até sair"""
    return S.get('var') and __import__('elementos_var').na_boca(S, f, k) or nome_c(k, cheio)      # (variedade)
def _que(k, cheio=False): n = nome_c(k, cheio); return 'a ' + n if n.startswith('lança') else n      # (a equipe, MAGIA) "lança a lança de fogo", e não "lança lança de fogo"
def ficha(k, cheio=False):
    """a linha do feitiço na luta; no cheio, com o que ele soma e troca"""
    sp = TM.FEITICOS[k]
    if not cheio: return sp
    c = cheio_de(k); return {**sp, **{q: sp.get(q, 0) + v for q, v in c.get('soma', {}).items()}, **c.get('poe', {})}


def custo(f, k, cheio=False):
    if L._jura(f) == 'sangue_feitico': return 0             # (fase 3) a Jura do Sangue no Feitiço paga com o braço
    q = mana_de(k, cheio) + (TM.NO_CUSTO if ve(f, 'no') else 0)
    if f.get('ceu_mana') and trad_de(f, k) == f['ceu_mana'] and q > 1: q -= __import__('tabelas_ceu').MANA_MENOS      # (a equipe, céu) o céu da tradição dele: o feitiço custa menos (nunca abaixo de 1)
    q = max(1, q - unica_luta.mana_menos(f, k)) if f.get('unicas') or f.get('uni_mana') else q      # (a parte 10) a mão que gasta menos; o lugar armado que cobra mais      # (variedade)
    m = (f.get('vs_mana') or {}).get(k, 0); return max(1, q - m) if m and q > 1 else q      # (variedade) vs_mana = {feitiço: quanto a menos}, da roupa (o truque segue de graça)
def _menos(S, f, k, gasta=False):
    """o que este lance custa a menos por ser dos primeiros da luta: a reza curta (o vício da fé: 1, uma vez) e a MANA CURTA (os primeiros, tantos quantos o grau deixa). `gasta` marca o uso (é o lance de verdade); sem ele, só conta"""
    q = 0
    if L._vicio(f, 'reza_curta') and T.FEITICOS[k]['de'] == 'fé' and not f.get('reza_curta'):
        q += 1
        if gasta: f['reza_curta'] = True
    if S.get('hab') and 'mana_curta' in (f.get('hab') or {}) and int(f.get('mana_curta') or 0) < HT.num('mana_curta', 'vezes', f['hab']['mana_curta']):
        q += HT.num('mana_curta', 'menos', f['hab']['mana_curta'])
        if gasta: f['mana_curta'] = int(f.get('mana_curta') or 0) + 1; f.setdefault('hab_usos', {})['mana_curta'] = f['mana_curta']
    return q
def custo_ja(S, f, k, cheio=False): return max(0, custo(f, k, cheio) - _menos(S, f, k))      # (a junção) o que ele custa AGORA: a tela dizia o preço cheio do primeiro da luta, e a ordem que a Mana pagava se recusava
def quantos(S, f, k):
    """quantas vezes a Mana de agora paga o feitiço, contando o que os primeiros da luta custam a menos"""
    c = custo(f, k); g = dict(f, hab_usos=dict(f.get('hab_usos') or {})); m = f.get('mana') or 0; n = 0
    while c and n < 99:
        q = max(0, c - _menos(S, g, k, True))
        if q > m: break
        m -= q; n += 1
    return n
def _ac(k): return TM.FEITICOS[k].get('acoes') or TM.ACOES[T.FEITICOS[k]['grau']]      # (variedade) o feitiço que diz as ações dele
def acoes(ac): return 1 if ac[0] in ('bebe', 'atira') else T.ACOES if ac[4].get('cheio') else _ac(ac[1])


def jogada(bon, forcado=False, certa=False, um=False):
    """o dado do lance: 2d20 que explodem no 20, como o golpe. Dois 1: o retrochoque (no lance forçado, basta um 1). (O conserto da fase 3) `certa`: a Jura da Mão Certa,
    o dado dele nunca explode nem dá crítico, também no feitiço."""
    if certa:
        a, b = L.D.d(20), L.D.d(20)
        return dict(total=a + b + bon, falha=(a, b) == (1, 1) or (forcado and 1 in (a, b)) or (um and a == TM.GRAU5['retro']), crit=False)
    a, b = L.d20x(), L.d20x(); n = (a[0], b[0])      # (fase 5b) `um`: o lance de grau 5, cujo retrochoque é um 1 no primeiro dado (1 em 20)
    return dict(total=sum(a) + sum(b) + bon, falha=n == (1, 1) or (forcado and 1 in n) or (um and n[0] == TM.GRAU5['retro']), crit=max(n) >= 20 and min(n) >= T.CRIT_OUTRO)


def guarda(S, e):
    """(o que DIVIDE o feitiço, a chave do amuleto se foi ele que guardou): o amuleto (ou a guarda do clérigo, ou a poção de guarda), ou 0,6 da armadura do tronco
    (o couro do bicho também; com o traço "resiste", inteira), o que for maior; sem nada disso, um terço. O material e a parte do corpo não contam."""
    g = T.GUARDA_NU; am = None; s = e.get('est') or {}; k = e.get('amuleto')
    if k and L.inteiro(S, k) and e.get('amuleto_cat') is not None: g = T.MULT[e['amuleto_cat']]; am = k
    for c in ((s.get('guarda') or [None])[0], s.get('guarda_p')):
        if c is not None and T.MULT[c] > g: g = T.MULT[c]; am = None
    tr = e['partes'].get('tronco')
    if tr and L.inteiro(S, tr['item']):
        v = T.RD[tr['cat']] * (1 if tem(e, 'resiste') else T.GUARDA_ARMADURA)
        if v > g: g = v; am = None
    return g, am


def firmeza(S, e, k=None, fam=None):
    """a Firmeza na luta: a base (a Vontade, a maior mão, o dom de tradição) e o melhor entre o amuleto (ou a guarda) e metade da armadura do tronco
    (com "resiste", inteira); mais o calejo (cada controle que já pegou). (Fase 1b) Mais o efeito Firmeza do amuleto (P3: até +8); e o calejo POR FAMÍLIA: contra o feitiço k,
    vale o maior entre o calejo de hoje (+4 por controle de feitiço que pegou, geral) e o +4 por controle de arma da mesma família (a carga): os dois caminhos não somam (M21 igual)"""
    s = e.get('est') or {}; b = 0; am = e.get('amuleto')          # (o amuleto tem nome próprio: o `k` é o feitiço, e a família do calejo sai dele)
    if am and L.inteiro(S, am) and e.get('amuleto_cat') is not None: b = T.BON[e['amuleto_cat']]
    for c in ((s.get('guarda') or [None])[0], s.get('guarda_p')):
        if c is not None: b = max(b, T.BON[c])
    tr = e['partes'].get('tronco')
    if tr and L.inteiro(S, tr['item']): b = max(b, T.BON[tr['cat']] * (1 if tem(e, 'resiste') else 0.5))
    fam = fam or familia(k); cf = (e.get('calejo_f') or {}).get(fam, 0) if fam else 0
    if e.get('classe'): b += (e['classe'].get('resist_fam') or {}).get('mana', 0)      # (a Resistência da família mana) o que a classe põe na Firmeza
    return e.get('firmeza0', T.FIRMEZA_BASE) + L.da_mao(S, e, 'firmeza') + b + max(TM.CALEJO * e.get('calejo', 0), TE.CALEJO_FIRMEZA * cf) + min(TE.FIXO_TETO, (L.efeito(S, e, 'firmeza') or 0) + (unica_luta.fixo(S, e, 'firmeza') if e.get('uni') else 0) + (e.get('firmeza_fria') or 0) + (G.soma('luta.firmeza', S, e, k, fam) if S.get('var') else 0))      # (firmeza_fria: a peça da Forja Fria, dentro do mesmo teto)      # (variedade)


def defesa_mais(S, e):
    """o que a magia mexe na Defesa: o escudo do mago, a fúria, o enjoo, o mau-olhado (que não soma com a pena da maldição: vale a pior)"""
    s = e.get('est') or {}; d = 0
    if s.get('guardado'): d += TM.ESTADOS['guardado']['defesa']
    if s.get('furia'): d += TM.ESTADOS['furia']['defesa']
    if s.get('enjoo'): d += TM.ESTADOS['enjoo']
    pm = e.get('pena_magia', 0) or 0
    return d + min(pm, TM.ESTADOS['olhado']['defesa'] if s.get('olhado') else 0) - pm


def defesa(S, a, e, area):
    """a Defesa contra o feitiço que voa (inteira, como contra um tiro) ou contra a área (sem escudo e sem arma, como contra o sopro)"""
    pd = T.POSTURAS.get(e['postura']) or T.POSTURAS['firme']          # (a postura nova `bigorna`, da fase 2, vale pela habilidade: habilidade.defesa_mais)
    df = (e['def_fixa'] + L.da_mao(S, e, 'defesa') if area else L.defesa_de(S, e)) + pd[1] - (T.SEM_FOLEGO if e['fol'] <= 0 else 0) + (T.CHAO if e['chao'] else 0) + (T.PRESO if e['preso'] else 0) + (T.RESGUARDO if e['resguardo'] else 0)
    df += sum(T.TEMPO[k].get('defesa', 0) for k in S['tempo']) + defesa_mais(S, e)
    if S.get('unicas') and not area and (e.get('unicas') or e.get('uni') or S.get('uni_auras')): df += min(TE.FIXO_TETO, unica_luta.fixo(S, e, 'defesa', None, a))      # (a parte 10) o que as únicas somam na Defesa vale contra o feitiço que voa, como contra o tiro
    if a.get('uni') and not area: df -= unica_luta.lobo(S, a, e)
    if S.get('hab'):                                        # (fase 2) como no golpe: a Guarda de Bigorna contra o que voa (no teto de +8; contra a área, não, como o escudo), e o −1 da Sanha
        import habilidade
        if not area and habilidade.defesa_mais(S, e): df += min(TE.FIXO_TETO, habilidade.defesa_mais(S, e)); habilidade.guardou(e)
        df += habilidade.defesa_pena(S, a, e)
    return df - T.FLANCO * min(T.FLANCO_MAX, sum(1 for n, _ in e['golpeado'] if n != a['nome']))


def _minha_sombra(S, a): return any(v.get('poe') == 'escuro' and v['quem'] == a['nome'] for v in (S.get('campo') or {}).values())      # (a conferência) a sombra de sempre ou a do seu jeito: quem a chamou vê nela


def mira(S, a, e, area, limpa=False, elem=None):
    """o que pesa no feitiço que voa, como num tiro: o tempo (o escuro não, para quem é noturno), o alto, a cobertura, a gente no caminho, a cegueira. `limpa` (a seta cheia): só o alto e a cegueira"""
    if limpa: return (T.ALTO['tiro'] if S['lugar'].get('alto') == a['lado'] else 0) + (TM.ESTADOS['cego']['tiro'] if ve(a, 'cego') else 0)
    vs = tem(a, 'noturno') or _minha_sombra(S, a) or elem == 'sombra'      # (a segunda leva) quem pôs a sombra vê dentro dela; (a equipe) o feitiço de sombra não precisa de luz
    b = sum(T.TEMPO[k].get('tiro', 0) for k in S['tempo'] if not (k == 'escuro' and vs))
    if 'escuro' in S['tempo'] and tem(a, 'vê no escuro') and not vs: b -= T.TEMPO['escuro']['tiro'] * (1 - TP.ESCURO_TIRO)      # quem vê no escuro (o povo, etapa 4b): o feitiço que voa é tiro (ESCURO_TIRO: inteiro)
    if S['lugar'].get('alto') == a['lado']: b += T.ALTO['tiro']
    if S['lugar'].get('cobertura') == e['lado']: b += T.COBERTURA
    if not area and L.entre(S, a, e) and S['lugar'].get('alto') != a['lado']: b += T.ENTRE
    if ve(a, 'cego'): b += TM.ESTADOS['cego']['tiro']
    if a.get('areia'): b += __import__('novas').pena(a)      # (a equipe, novas) a areia nos olhos, o braço dormente, a voz: o feitiço que voa também erra mais
    return b


def chance_lance(S, f, k, e, cheio=False):
    """(a equipe, MAGIA) a chance de o feitiço que voa pegar em e agora (2d20, e o 20 rola de novo), com tudo o que pesa neste lance"""
    sp = ficha(k, cheio); hu = copy.copy(e.get('hab_usos')); df = defesa(S, f, e, False)
    if hu is None: e.pop('hab_usos', None)
    else: e['hab_usos'] = hu                                # olhar a chance não conta como uso da guarda de quem se defende
    ceu_ = __import__('ceu').nao_perde(S, sp) if S.get('ceu') and sp.get('elem') else 0      # (a junção) o mesmo que o resolve soma: a chuva não tira a mira do raio
    return T.chance_teste(math.ceil(df - conj(S, f, k)[0] - TM.FORCADO * falta_mao(f, k) - sp.get('conj', 0) - mira(S, f, e, bool(sp.get('linha')), bool(sp.get('limpa')), sp.get('elem')) - ceu_))


# ---------- o que a magia mexe no golpe de aço (o luta.golpe chama) ----------
def no_golpe(S, a, e, w):
    """(no acerto de quem bate, na Defesa de quem apanha): a bênção, a fúria, a cegueira, o enjoo, o escuro de quem é noturno, as penas de magia que não somam"""
    tiro = w['distancia']; sa = a.get('est') or {}; b = 0
    if sa.get('benzido') and not w.get('area'): b += TM.ESTADOS['benzido']['acerto']
    if sa.get('furia') and w['cat'] <= sa['furia'][1]: b += TM.ESTADOS['furia']['acerto']
    if sa.get('cego'): b += TM.ESTADOS['cego']['tiro' if tiro else 'golpe']
    if sa.get('enjoo'): b += TM.ESTADOS['enjoo']
    if (tem(a, 'noturno') or _minha_sombra(S, a) and not tem(a, 'vê no escuro')) and 'escuro' in S['tempo']: b -= T.TEMPO['escuro']['tiro' if tiro else 'acerto']        # o escuro não tira nada de quem é noturno
    pm = a.get('pena_magia', 0) or 0; vn = TB.VENENO['acerto'] if a.get('veneno') else 0; ol = TM.ESTADOS['olhado']['acerto'] if sa.get('olhado') else 0
    b += min(pm, ol, vn) - pm - vn                              # vale a pior (a da maldição já está no acerto; a do veneno, no golpe de sempre)
    if w.get('corpo'): w['queima'] = tem(a, 'ardente')          # a ferida que o corpo ardente abre queima
    return b, defesa_mais(S, e)


def dano_aco(S, a, e, w, dano):
    """os traços novos no golpe de aço que passou: o osso (corte e ponta pela metade) e o imaterial (a arma sem encanto nem bênção conta uma categoria abaixo)"""
    sal = S.get('var') and any(x[0] == 'sal' for x in w.get('ess') or ())      # (variedade) a arma de sal: o osso e o espectro sentem como carne
    if tem(e, 'ossos') and not sal and w['golpe'] in ('corte', 'ponta'): dano = int(dano * TM.OSSOS)      # (variedade) sal
    if tem(e, 'imaterial') and not sal and not w.get('magica') and not w.get('area') and not ve(a, 'acesa'): dano = int(dano / 3 ** TM.IMATERIAL)      # (variedade)
    if ve(e, 'casca') and not w.get('area'): dano = int(dano * (1 - TF.CASCA))      # (a segunda leva) a pele de casca
    if ve(a, 'acesa') and not w.get('area'): dano = int(dano * (1 + TF.ACESA[0]))      # (a segunda leva) a arma acesa
    return dano


def fogo_de_volta(S, a, e, w):
    """o corpo ardente: quem o golpeia de perto leva o fogo de volta (4 por degrau da categoria do corpo: tabelas_magia.ardente_fogo)"""
    if w['distancia'] or w.get('area') or a['estado'] != 'pe' or L.dist(a, e) > 1 or tem(a, 'ardente'): return
    q = TM.ardente_fogo(e.get('cat_corpo', 0))
    if a.get('males'): import unica_oficio; q = unica_oficio.morde(a, 'fogo', q)      # (a bancada inteira) a pele de cinza
    a['pv'] -= q; S['dano_r'] += q / a['pvmax']
    L.diz(S, f"    o fogo de {e['nome']} queima {a['nome']} ({max(a['pv'], 0)}/{a['pvmax']})")
    if a['pv'] <= 0: L._cai(S, a, 0)


def feriu(S, a, e, w, dano, abriu):
    """o golpe de aço tirou PV: a dose da lâmina, o dreno, a maldição de quem amaldiçoa, a concentração de quem canaliza e a fase do chefe"""
    if w.get('veneno') is not None and not w.get('corpo') and not w.get('area'):
        if ((w.get('un') or {}).get('dono') or {}).get('dono', e.get('id')) != e.get('id'): L.diz(S, f"    a dose na lâmina não tem o nome de {e['nome']}: é água")      # (a parte 10) o Veneno com Dono
        elif e['estado'] == 'pe' and not sem_vida(e) and L._jura(e) != 'corpo_pedra' and not (e.get('classe') and classe.aguenta(S, e, 'veneno', 'o veneno')):            # A DOSE NA LÂMINA: a primeira vez que a arma tira sangue envenena; numa lâmina acima da dose, um terço por degrau (fase 3: a Jura do Corpo de Pedra não se envenena)
            fr = TM.VENENO_LAMINA['fracao'] * TM.VENENO_LAMINA['acima'] ** max(0, w['cat'] - w['veneno']) * (TP.VENENO if tem(e, 'resiste a veneno') else 1); q = max(1, int(dano * fr)); vd = (w.get('un') or {}).get('dono'); q = int(q * vd['vezes']) if vd else q; q = __import__('unica_oficio').morde(e, 'veneno', q) if e.get('males') else q; ant = e['veneno'] or [0, 0]      # quem resiste a veneno (o povo): a metade
            e['veneno'] = [max(q, ant[0]), max(1, TM.VENENO_LAMINA['rodadas'] - (unica_luta.menos_mal(S, e) if e.get('unicas') else 0))]; e['veneno_cat'] = max(e.get('veneno_cat', 0), w['veneno'] + bool(vd and vd.get('sem_gosto')))      # (o sem gosto: o antídoto tem de ser uma categoria acima)
            L.diz(S, f"    o veneno da lâmina entra em {e['nome']} ({e['veneno'][0]} por rodada)")
        iid = S['itens'][w['item']].get('id'); w['veneno'] = None; conta(S, 'doses_lamina')
        if iid: _lista(a, 'venenos_gastos').append(iid)
    if ve(a, 'acesa') and dano > 0 and e['estado'] == 'pe' and not w.get('area'): L._filete(S, e, max(1, int(dano * TF.ACESA[1])), TF.ACESA[2], 'fogo', soma=True); L.diz(S, f"    a arma acesa queima {e['nome']}: {max(1, int(dano * TF.ACESA[1]))} por rodada, por {TF.ACESA[2]} rodadas")      # (a segunda leva)
    if tem(a, 'dreno') and w.get('corpo') and a['estado'] == 'pe' and a['pv'] < a['pvmax']:
        g = min(a['pvmax'] - a['pv'], max(1, int(dano * TM.DRENO))); g = L._cura(S, a, g, a, 'corpo', 'dreno'); a['pv'] += g; S['dano_r'] -= g / a['pvmax']      # (variedade)
        if g: L.diz(S, f"    {a['nome']} bebe a vida que tirou (+{g}: {a['pv']}/{a['pvmax']})")      # (variedade)
    if abriu and tem(a, 'amaldiçoa'): amaldicoa(S, a, e)
    apanhou(S, e, dano, abriu)


def apanhou(S, e, dano, abriu):
    """quem levou dano: quem canaliza testa a concentração (ou perde sem teste: caído, no chão, atordoado ou agarrado); o chefe muda de fase"""
    if e.get('dorme') and dano > 0:      # (a segunda leva) a pancada acorda quem dormia: o turno não se perde
        e['dorme'] = False
        if e.get('perde_turno'): e['perde_turno'] = False; L.diz(S, f"    a pancada acorda {e['nome']}")
    if e.get('canaliza'):
        if e['estado'] != 'pe' or e['chao'] or e['atordoado'] or e.get('perde_turno') or L._agarrado(S, e): perde(S, e, 'sem teste')
        elif dano > 0: concentra(S, e, abriu)
    if e.get('fases') and e['estado'] == 'pe': fase(S, e)


def amaldicoa(S, a, e):
    """o traço "amaldiçoa": a ferida que ele abre põe uma maldição da categoria do corpo dele, no passo 1 (volta ao estado em maldicoes_postas)"""
    fonte = a.get('bicho') or a.get('povo') or a['nome']
    if e['estado'] == 'morto' or any(m.get('fonte') == fonte for m in e.get('maldicoes_postas') or []): return
    mo = dict(a.get('maldicao') or TM.MALDICAO_BICHO)
    _lista(e, 'maldicoes_postas').append(dict(nome=TB.contrai(mo['nome'].format(quem=a['nome'])), cat=a.get('cat_corpo', 0), tipo=mo['tipo'], condicao=dict(mo['condicao']), passo=1,
                                             de='bicho' if (a.get('bicho') or a.get('povo')) else 'feitiço', fonte=fonte, quem=a.get('id'), sabe=0))
    conta(S, 'maldicoes')
    L.diz(S, f"    {e['nome']} sente o frio de uma maldição")
    L._para(S, e, f"{e['nome']} levou uma maldição de {a['nome']}", so_controlado=True)


def concentra(S, f, ferida):
    """quem canaliza e leva dano: 2d20 + bônus de Vontade + mão da tradição contra 28 (32 se o golpe abriu ferida). Falhou: perde o feitiço (a Mana já foi)."""
    c = f['canaliza']; m = f.get('maestria', 0) if f.get('bicho') else (f.get('m_trad') or {}).get(c['trad'], 0)
    t = sum(L.d20x()) + sum(L.d20x()) + L.d4_de(f, 'Vontade') + f['vontade_b'] + m; cd = TM.CONCENTRA + (TM.CONCENTRA_FERIDA if ferida else 0); conta(S, 'conc_testes')
    if t >= cd: L.diz(S, f"    {f['nome']} segura o feitiço ({t} contra {cd})"); return True
    conta(S, 'conc_falhas'); perde(S, f, f'{t} contra {cd}'); return False


def perde(S, f, porque):
    """o feitiço que se canalizava se perde (a Mana dele já foi)"""
    c = f['canaliza']; f['canaliza'] = None; conta(S, 'conc_perdidos')
    gr = (f.get('hab') or {}).get('mao_rito', -1) if S.get('hab') else -1
    if gr >= 0 and HT.num('mao_rito', 'devolve', gr) and c.get('fonte') is None and f.get('mana_max') and L._jura(f) != 'sangue_feitico':      # (fase 2) a Mão no Rito: o longo perdido devolve metade da Mana (a equipe, catálogo: a parte sobe com o grau, até a Mana inteira) (a conferência do Dia 59: não a do feitiço pago com o sangue do braço, que Mana não gastou)
        q = int(mana_de(c['nome'], c.get('cheio')) * HT.num('mao_rito', 'devolve', gr)); f['mana'] = min(f['mana_max'], f['mana'] + q); f.setdefault('hab_usos', {})['mao_rito'] = f['hab_usos'].get('mao_rito', 0) + 1
    if porque == 'sem teste': conta(S, 'conc_cortes' if f['estado'] == 'pe' else 'conc_caiu')
    L.diz(S, f"    {f['nome']} PERDE O FEITIÇO ({dito(S, f, c['nome'], c.get('cheio'))}: {porque})")      # (variedade)
    L._para(S, f, f"{f['nome']} perdeu o feitiço ({dito(S, f, c['nome'], c.get('cheio'))})", so_controlado=True)      # (variedade)


def _para_todos(S, txt):
    """a parada que vale para os dois lados (o feitiço longo do outro lado, o campo que muda, o chefe que muda de fase)"""
    if txt not in S['paradas']: S['paradas'].append(txt)
    S['houve_parada'] = True


def _gasta(S, f, k, n, que):
    """o foco ou o amuleto gasta (a zero, não vale)"""
    it = S['itens'][k]
    if it['dur'][0] <= 0: return
    it['dur'][0] = max(0, it['dur'][0] - n)
    if it['dur'][0] == 0: L.diz(S, f"    ✖ {it['nome']} de {f['nome']} se desfaz"); L._para(S, f, f"{it['nome']} de {f['nome']} se desfez")


# ---------- lançar ----------
def dominio_pronto(S, f):
    """(fase 1b) o DOMÍNIO do foco (inteiro, em uso) ainda não saiu nesta luta?"""
    return bool(_fx_foco(S, f, 'dominio')) and f.get('usou', []).count('dominio') < TE.DOMINIO_USOS


def lanca(S, f, k, alvo=None, casa=None, fonte=None, osso=False, campo=None, dominio=False, preco=None, cheio=False):
    """lança k: a Mana sai na hora; com o inimigo colado, ele bate antes (e quem apanhou testa a concentração); o longo começa a canalizar.
    (Fase 1b) Com o DOMÍNIO (uma vez por luta): sem Mana, sem ser longo, e os dados rolados duas vezes ((fase 5b) e TE.DOMINIO_CONJ na Conjuração).
    (Fase 5b) O GRAU 5: nunca forçado, um por luta, nunca pelo Domínio nem pelo encanto; o PREÇO (`preco`: nucleo, anos ou mana) é pago ao lançar, fora da Mana da luta.
    (A equipe, MAGIA) O CHEIO (`cheio`): a Mana dele, o turno todo; o de grau 2 passa a longo."""
    if S.get('nuc'): f.setdefault('var_lance', {})[k] = [fonte, bool(cheio and fonte is None and cheio_de(k)), casa]      # (variedade) como ele lança k agora: quem o olha antes de sair faz a conta certa
    if S.get('var') and (pq := G.primeiro('luta.vai_lancar', S, f, k, L.por_nome(S, alvo) if alvo else None)): L.diz(S, f"  {f['nome']} não lança {dito(S, f, k)}: {pq}"); return      # (variedade) a ação vai, a Mana fica
    f['lancou'] = True                                      # (a equipe, MAGIA) daqui em diante se vê que ele lança (a mordaça e o nó sabem em quem ir)
    g = T.FEITICOS[k]['grau']; forc = falta_mao(f, k, fonte); forcado = forc > 0; cheio = bool(cheio and fonte is None and cheio_de(k)); dominio = dominio and not cheio; nm = dito(S, f, k, cheio)      # (variedade)
    if TM.FEITICOS[k].get('sangra'):      # (o feitiço do seu jeito) o preço em sangue (a conferência: também quando sai de uma peça; gravado, o feitiço ficava só com o ganho)
        pv = max(1, int(TM.FEITICOS[k]['sangra'] * f['pvmax'])); f['pv'] -= pv; S['dano_r'] += pv / f['pvmax']; L.diz(S, f"  {f['nome']} paga {dito(S, f, k)} com {pv} de PV ({max(f['pv'], 0)}/{f['pvmax']})")
        if f['pv'] <= 0: L._cai(S, f, 0); return
    if f['lado'] == 'B' and k not in S.setdefault('mostrou', {}).setdefault(f['nome'], []): S['mostrou'][f['nome']].append(k)      # (a equipe, leitura) o feitiço que o outro lado já mostrou
    if g >= GRAU5:
        pq = pode5(S, f, k, fonte)
        if pq: L.diz(S, f"  {f['nome']} não lança {nome(k)}: {pq}"); return
        dominio = False; paga5(S, f, k, preco)
    if dominio and fonte is None and g < GRAU5 and dominio_pronto(S, f):
        f['usou'].append('dominio'); conta(S, 'dominio'); L.diz(S, f"  {f['nome']} lança {_que(k)} pelo Domínio: sem Mana, de uma vez, +{TE.DOMINIO_CONJ} na Conjuração, os dados rolados duas vezes")
        if f.get('foco') and f['foco'] not in S['usadas']: S['usadas'].append(f['foco'])
    else: dominio = False
    if dominio: pass
    elif fonte is None and f.get('uni_boca') == k and not cheio: f.pop('uni_boca')      # (a parte 10) a palavra que já estava na boca: paga antes
    elif fonte is None and L._jura(f) == 'sangue_feitico':          # (fase 3) a JURA DO SANGUE NO FEITIÇO: o feitiço custa uma ferida leve no braço em vez da Mana
        f['feridas'].append(['braços', False]); conta(S, 'sangue_feitico'); f['_sangue'] = True
        L.diz(S, f"  {f['nome']} paga {dito(S, f, k)} com o sangue do braço (a Jura do Sangue no Feitiço: uma ferida leve, sem Mana)")      # (variedade)
        if f.get('foco') and f['foco'] not in S['usadas']: S['usadas'].append(f['foco'])
    elif fonte is None:
        q = custo(f, k, cheio)
        q = max(0, q - _menos(S, f, k, True))                  # (fase 3) a reza curta (o vício da fé: o primeiro da fé custa 1 a menos); (fase 2) A MANA CURTA: os primeiros feitiços da luta custam menos (a equipe, catálogo: tantos quantos o grau deixa)
        if f['mana'] >= q: f['mana'] -= q; conta(S, 'mana_gasta', q)
        else:                                                    # NO OSSO: o que falta sai do PV, e o lance é forçado
            rb = unica_luta.no_osso(S, f, q - f['mana']) if f.get('unicas') else None      # (a parte 10) o Modo Rubro: o sangue faz o serviço da Mana, a menor preço, e o lance não sai forçado
            pv = math.ceil((q - f['mana']) * f.get('vs_pv', TM.SEM_MANA_PV) * (rb or 1) * f['pvmax']); conta(S, 'mana_gasta', f['mana']); f['mana'] = 0; f['pv'] -= pv; forcado = forcado or not rb; S['dano_r'] += pv / f['pvmax']      # (variedade) vs_pv: a fração do PV por ponto que falta
            L.diz(S, f"  {f['nome']} lança {_que(k, cheio) if nm == nome_c(k, cheio) else nm} {'COM O SANGUE' if rb else 'NO OSSO'}: falta Mana, e paga {pv} de PV ({max(f['pv'], 0)}/{f['pvmax']})")      # (variedade)
            if f['pv'] <= 0: L._cai(S, f, 0); return
        if f.get('foco') and f['foco'] not in S['usadas']: S['usadas'].append(f['foco'])      # o foco perde 1 por luta em que lançou
        if f.get('tradicao') == 'pacto' and T.FEITICOS[k]['de'] == 'pacto' and g in W.DIVIDA_GRAU: f['divida'] = f.get('divida', 0) + W.DIVIDA_GRAU[g]      # o feitiço de pacto soma dívida, como fora da luta (volta ao estado)
        _aviso_mana(S, f)
    else:
        e = f['encantos'][fonte]; iid = S['itens'][e['item']].get('id')
        if e.get('jura') and e['carregado']:                    # (a etapa 310, a parte 10) A JURA GRAVADA: a primeira soltura do dia é da palavra dada, e a carga da runa fica
            for y in f['encantos']: y.pop('jura', None) if y['item'] == e['item'] else None
            _lista(f, 'juras_gastas').append(iid)
            iid = None
        else: e['carregado'] = False
        if iid: _lista(f, 'encantos_gastos').append([iid, e['idx']])
        L.diz(S, f"  {f['nome']} solta " + (f"a {e['nome']}" if e.get('solta') else f"o encanto de {e['nome']}"))
        if e.get('solta'): import bancada; bancada.pedra_foi(S, f, e)      # (a bancada inteira) a pedra de feitiço se parte
        elif S.get('unicas'): unica_luta.encanto(S, f, e)      # (a parte 10) a Runa que Volta
    if fonte is None: rs = f.setdefault('lancou_r', {}).setdefault(trad_de(f, k), []); S['r'] in rs or rs.append(S['r'])      # (a equipe, acertos) as rodadas em que ele lançou, por tradição: o nível e o treino da luta crescem pelo que ele fez (dons.volta, atributos.luta); a runa e a pedra não contam
    if S.get('unicas') and fonte is None: unica_luta.lancou(S, f, k)
    colados = [] if TM.FEITICOS[k]['tipo'] == 'salto' or ficha(k, cheio).get('sem_livre') else [x for x in L.inimigos(S, f) if L.dist(f, x) <= 1]      # (a segunda leva) o passo curto sai de perto antes do golpe; a rajada o empurra antes dele
    if colados:                                                  # lançar com o inimigo colado: ele bate antes
        pv0 = f['pv']; L._golpe_livre(S, f, 'golpe livre: feitiço com o inimigo colado', quem=colados)      # (a equipe, feitiços) dizia "a corça golpeia Folha (lança com o inimigo colado)": parecia a arma da corça
        if f['estado'] != 'pe': return
        if S.get('lenda') and L._calado(S, f): L.diz(S, f"    o silêncio corta a voz de {f['nome']}: o feitiço não sai"); conta(S, 'calado_cortou'); return      # (fase 5a) o silêncio
        if f['pv'] < pv0:
            f['canaliza'] = dict(nome=k, trad=trad_de(f, k), **({'cheio': True} if cheio else {})); ok = concentra(S, f, pv0 - f['pv'] >= f['pvmax'] * T.FERIDA)
            if not ok: return
            f['canaliza'] = None
    if S.get('hab') and f.get('hab'): import habilidade; habilidade.lancou(S, f)      # (fase 2) A Corrente soma depois do feitiço (vale no seguinte)
    lg = TM.FEITICOS[k].get('longo', TM.LONGO.get(g)) or (1 if cheio and TM.ACOES[g] >= T.ACOES else 0)      # (a equipe, MAGIA) o cheio de grau 2 (que já gastava o turno) sai no começo do próximo, como o raio
    cedo = bool(S.get('hab') and lg and not dominio and _cedo(S, f))       # (fase 2) A MÃO NO RITO: o longo sai uma rodada mais cedo
    if lg and not dominio and not cedo and not f.get('vs_soltando'):                         # O LONGO: gasta o turno agora e sai no começo do turno seguinte (o Domínio o solta de uma vez)
        f['canaliza'] = dict(nome=k, alvo=alvo, casa=casa, trad=trad_de(f, k), fonte=fonte, forc=forc, forcado=forcado, r=lg, campo=campo, **({'cheio': True} if cheio else {}))
        L.diz(S, f"  {f['nome']} começa a canalizar {nm}" + (f" em {alvo}" if alvo else '') + (' (sai no começo do próximo turno)' if lg == 1 else f' (sai no começo do turno depois do próximo: {lg} turnos)')); conta(S, 'longos')
        if f['lado'] == 'B': _para_todos(S, f"{f['nome']} começou a canalizar {nm}: sai {'no próximo turno' if lg == 1 else f'em {lg} turnos'}, se ninguém o atrapalhar")
        return
    resolve(S, f, k, alvo, casa, fonte, forc, forcado, campo, dominio, cheio)
    if S.get('var'): S['_lanca'] = dict(fonte=fonte, forcado=bool(forcado)); G.avisa('luta.lancou', S, f, k, L.por_nome(S, alvo) if alvo else None); S.pop('_lanca', None)      # (variedade)


def _cedo(S, f):
    """(fase 2) a Mão no Rito: do Adepto, o longo sai uma rodada mais cedo uma vez por luta; do Mestre, duas (tabelas_catalogo)"""
    gr = (f.get('hab') or {}).get('mao_rito', -1)
    if gr < 2: return False
    if HT.num('mao_rito', 'cedo', gr) <= f.get('rito_cedo', 0): return False
    f['rito_cedo'] = f.get('rito_cedo', 0) + 1; f.setdefault('hab_usos', {})['mao_rito'] = f['hab_usos'].get('mao_rito', 0) + 1
    L.diz(S, f"  a Mão no Rito: o feitiço longo de {f['nome']} sai de uma vez"); return True


def _aviso_mana(S, f):
    if not f.get('controla') or not f.get('mana_max'): return
    if f['mana'] < f['mana_max'] * TM.MANA_AVISO:
        if not f.get('avisou_mana'): f['avisou_mana'] = True; L._para(S, f, f"{f['nome']} está com a Mana abaixo de um terço ({mana_diz(f).replace('/', ' de ')})")
    else: f['avisou_mana'] = False


def _inimigo(S, f, alvo, alc):
    """o alvo hostil: o que veio (se ainda está de pé e ao alcance), senão o inimigo mais perto ao alcance"""
    e = L.por_nome(S, alvo) if alvo else None
    if S.get('_vivo') and e is not None: return e if e['estado'] == 'pe' else None      # (variedade) o feitiço que anda sozinho morde quem está perto, do lado que for: quem o fez não muda de lado para isso
    if e is not None and e['estado'] == 'pe' and e['lado'] != f['lado'] and L.dist(f, e) <= max(alc, 1): return e
    al = [x for x in L.inimigos(S, f) if L.dist(f, x) <= max(alc, 1)]
    return min(al, key=lambda x: L.dist(f, x)) if al else None


def _aliado(S, f, alvo, alc, caido=False):
    """o alvo amigo: o que veio (de pé, ou caído se a cura o alcança) ao alcance; senão, quem lança"""
    a = L.por_nome(S, alvo) if alvo else None
    if a is not None and a['lado'] == f['lado'] and (a['estado'] == 'pe' or (caido and a['estado'] == 'caido')) and L.dist(f, a) <= max(alc, 1): return a
    return f


def _dom_fez(S, f, dom, j, contra):
    if dom and not j['crit'] and j['total'] - dom < contra:      # o dom de tradição decidiu este lance (a luta que volta ao estado faz disto a marca.dom_visto)
        if f.get('controla') and not f.get('dom_fez'): L.diz(S, f"    ({f['nome']} acerta por pouco: sem o dom, errava)")
        f['dom_fez'] = True


def _dano(S, f, e, dado, c, vezes, fm, crit, dominio=False, chama=False):
    """o tamanho do feitiço: dado × 4 × valor do foco ÷ guarda × força (o crítico dobra os dados e corta a guarda pela metade). O amuleto que guardou gasta.
    (Fase 1b) A PILHA no feitiço: a Chama do foco (PEÇAS), o alvo exposto e quem lança amolecido (ESTADOS), a Guarda Mágica do alvo (a couraça do feitiço, em curva);
    o Domínio rola os dados duas vezes (nunca mais de 4); e o teto da pilha (7 vezes o feitiço de hoje, com os mesmos dados)."""
    g, am = guarda(S, e)
    if am:
        if am not in S['usadas']: S['usadas'].append(am)            # o amuleto perde 1 por luta em que guardou...
        if c > e['amuleto_cat']: _gasta(S, e, am, 1, 'amuleto')      # ... e 1 a cada feitiço de foco maior que ele
    vh = 2 if crit else 1; m = 1
    ch = _fx_foco(S, f, 'chama') if (f is not e or chama) and not f.get('bicho') else None      # (no próprio corpo, só o feitiço que a Refletora devolveu leva a Chama de quem lançou; o retrochoque, não)
    if ch: m *= 1 + min(TE.PILHA['pecas'], ch)
    if e.get('exposto', -1) >= S['r']: m *= TE.EXPOSTO
    if f.get('amolecido', -1) >= S['r']: m *= TE.AMOLECIDO
    gm = L.efeito(S, e, 'guarda_magica'); sg = (e.get('est') or {}).get('guarda')
    if sg: gm = max(gm or 0, TE.valor('guarda_magica', sg[0]))      # (fase 5b) quem a guarda da fé guarda tem também a Guarda Mágica da categoria do foco (a couraça do feitiço)
    if gm: m *= 1 - TE.curva(gm)
    hb = S.get('hab') and f.get('hab') and f is not e      # (fase 2) a Corrente (TÉCNICA) e o Rito de Veia (o dado somado) no feitiço de quem as tem
    tec = (f.get('corrente') or 0) * HT.CORRENTE_DANO if hb else 0
    if tec: m *= 1 + min(TE.PILHA['tecnica'], tec)
    import habilidade
    rito = habilidade.rito_dado(f) if hb else 0
    if m == 1 and not dominio and not rito: return int(L.rola(dado, vh) * TM.K * T.MULT[c] * vezes / (g / (2 if crit else 1)) * fm)
    nd, fd = map(int, dado.split('d')); vz = min(TE.DADOS_MAX, vh * 2) if dominio else vh; rolos = [L.D.d(fd) for _ in range(nd * vz)]
    xr = L.D.d(rito) if rito else 0                         # o dado somado: uma vez, sem dobrar no crítico (P2)
    hoje = int(sum(rolos[:nd * vh]) * TM.K * T.MULT[c] * vezes / (g / (2 if crit else 1)) * fm)
    return min(TE.TETO_PILHA * hoje, int((sum(rolos) + xr) * TM.K * T.MULT[c] * vezes / (g / (2 if crit else 1)) * fm * m))      # o dano 0 de hoje segue 0 (P1), com ou sem o dado do Rito


def fere(S, a, e, dano, crit, k, c, queima=False, atordoa=0):
    """o fim de um feitiço que tira PV: a ferida, a queda, a moral, a concentração e a fase (como o fim do golpe de aço)"""
    if S.get('unicas'): dano = unica_luta.feitico(S, a, e, dano, k)      # (a parte 10) a haste que chama o raio, a mão que o fecha, o escudo no caminho
    if dano > 0 and e.get('dons') and de_fogo(k) and L._fdom(e, 'lambido_fogo'): dano = int(dano * TD.LAMBIDO)      # (fase 3) o Lambido do Fogo: o fogo tira dele um terço a menos
    if e.get('males') and a is not e and dano > 0: import unica_oficio; dano = min(unica_oficio.morde(e, 'feitiço', dano), unica_oficio.morde(e, 'fogo', dano) if de_fogo(k) else dano)      # (a parte 10) o couro que aprendeu
    if S.get('da_gente'): import unica_gente; dano = unica_gente.feitico(S, a, e, dano, k)      # (a etapa 310, a parte 10) o santo de pau
    if S.get('var'): corte = dano; dano = max(0, int(G.passa('luta.feitico', dano, S, a, e, k, ess_de(k)))); corte -= dano; fere.corte = corte      # (variedade) o que o ponto tirou: quem chamou desconta também do que rouba, envenena e deixa
    e['pv'] -= dano; e['agressor'] = a['nome']; conta(S, k + '_acertos'); conta(S, k + '_dano', dano); conta(S, k + '_frac', dano / e['pvmax'])
    if dano > 0 and a is not e: L._feriu(a, e)                                # (fase 3) feriram
    if dano > 0 and S.get('mundo'): __import__('desafeto').tirou(S, a, e, dano, k=k)      # (a equipe, duelo) a conta do que tirou PV de quem (o medo e a lição de quem escapa)
    L.diz(S, f"    {nome(k)}: {dano} em {e['nome']} ({max(e['pv'], 0)}/{e['pvmax']})")
    if dano <= 0: return False
    S['dano_r'] += dano / e['pvmax']
    if e.get('funda') is None or e['funda'] < c: e['funda'] = c
    terrivel = dano >= e['pvmax'] * T.FERIDA_GRAVE; abertas = len(e['feridas']); parte = T.ONDE[L.D.d(10)]
    if e['pv'] <= 0: L._cai(S, e, dano)
    elif dano >= e['pvmax'] * T.FERIDA or (crit and dano >= e['pvmax'] * T.FERIDA_MIN): L._ferida(S, e, parte, terrivel, dict(efeitos={}, queima=queima), dano)
    abriu = len(e['feridas']) > abertas
    if abriu and atordoa and e['estado'] == 'pe': e['atordoado'] = max(e['atordoado'], atordoa); L.diz(S, f"    {e['nome']} fica atordoado (perde {L._acoes(atordoa)})")
    if e.get('bicho') and abriu and e['estado'] == 'pe': L._moral(S, e, 'ferido')
    if terrivel:
        for o in L.de_pe(S, e['lado']):
            if o is not e and L.dist(o, e) <= 2: L._moral(S, o, 'golpe_terrivel')
    if e['estado'] == 'pe' and e['pv'] < e['pvmax'] * 0.25: L._moral(S, e, 'ferido_grave')
    apanhou(S, e, dano, abriu)
    if S.get('unicas'): unica_luta.feriu_feitico(S, a, e, dano)      # (a parte 10) quem fere o dono do caderno paga, seja com o ferro ou com a palavra
    if S.get('var'): G.avisa('luta.feiticou', S, a, e, dano, k, ess_de(k)); fere.corte = corte      # (variedade)
    return abriu


fere.corte = 0      # (variedade) quanto o luta.feitico tirou do último fere (só se lê na luta com S['var'])


def retro(S, f, k, j, c, vezes, fm, forcado):
    """o RETROCHOQUE: quem lança vai ao chão e perde 1 ação, e o foco perde 1; no forçado, leva ainda o próprio feitiço contra a própria guarda"""
    if not j['falha']: return False
    conta(S, 'retrochoque'); f['chao'] = True; f['atordoado'] = max(f['atordoado'], 1)
    L.diz(S, f"  {f['nome']} lança {S.get('var') and __import__('elementos_var').na_boca(S, f, k) or _que(k)}: {'um 1 no lance forçado' if forcado else 'dois 1'}, RETROCHOQUE (vai ao chão e perde 1 ação)")
    if f.get('foco') and not f.get('bicho'): _gasta(S, f, f['foco'], 1, 'foco')
    L._para(S, f, f"{f['nome']} sofreu o retrochoque de {nome(k)}", so_controlado=True)
    if forcado and TM.FEITICOS[k].get('dado'): fere(S, f, f, _dano(S, f, f, TM.FEITICOS[k]['dado'], c, vezes, fm, False), False, k, c)
    return True


def maldito(S, e):
    """é maldito? (o castigo fere inteiro): amaldiçoado, com peça maldita, bicho que amaldiçoa, ou imaterial"""
    return bool(e.get('maldicoes') or e.get('maldicoes_postas') or e.get('maldito') or tem(e, 'amaldiçoa') or tem(e, 'imaterial'))


def maldito_visto(e):
    """(a equipe, MAGIA; a mesa) dá para VER que é maldito ou morto-vivo? A maldição escondida de uma pessoa não acende o esconjuro na lista: a ordem escrita vale em qualquer um, e o dado de quem lança é que diz"""
    return bool(sem_vida(e) or tem(e, 'imaterial') or tem(e, 'amaldiçoa') or e.get('maldicoes_postas'))


def _refletora(S, f, e, k):
    """(fase 1b) A REFLETORA: uma vez por luta, o feitiço que voa contra o dono do escudo (inteiro, com a arma de uma mão em uso) volta em quem lançou, e rola de novo, contra a
    defesa dele (o feitiço não chega ao dono: é devolvido antes do dado; com a Chama de quem lançou). A outra leitura, a de gastar a Refletora só no feitiço que pegaria no
    dono, mediu +23,1 no banco (o teto do forte é 20): fica a de devolver o primeiro (+20,0)"""
    if e is f or 'refletora' in e.get('usou', []) or not L.efeito(S, e, 'refletora'): return e
    e['usou'].append('refletora'); conta(S, 'refletora')
    L.diz(S, f"  a Refletora de {e['nome']} devolve {nome(k)} em {f['nome']}" + (f' (o dano a {TE.REFLETORA_DANO:.0%})'.replace('.', ',') if TM.FEITICOS[k]['tipo'] == 'dano' and TE.REFLETORA_DANO < 1 else ''))
    return f


def _alvos(S, f, e, sp):
    """(a segunda leva; a equipe, MAGIA) em quantos cai o que tem mais de um alvo, cada um com o seu lance: `todos`, os da casa do alvo; `linha`, cada inimigo do caminho até ele; `mais_um`, ele e o mais perto dele"""
    ini = L.inimigos(S, f) if not S.get('_vivo') or e is None else [o for o in L.de_pe(S, e['lado']) if o is not f]      # (variedade)
    if e is None or e not in ini: return []
    if sp.get('todos'): return _na_area([o for o in ini if o['x'] == e['x']], e['x'], e['nome'], TM.AREA_ALVOS)
    if sp.get('linha'): a, b = sorted((f['x'], e['x'])); return sorted([o for o in ini if o is not e and a <= o['x'] <= b], key=lambda o: L.dist(f, o))[:TM.AREA_ALVOS - 1] + [e]
    return [e] + sorted([o for o in ini if o is not e and L.dist(o, e) <= sp['mais_um'] and L.dist(f, o) <= max(1, sp['alc']) and (o.get('bicho') or not sp.get('so_bicho'))], key=lambda o: (L.dist(o, e), L.dist(f, o)))[:1]


def resolve(S, f, k, alvo=None, casa=None, fonte=None, forc=0, forcado=False, campo=None, dominio=False, cheio=False):
    """o feitiço sai (o curto, na hora; o longo, no começo do turno seguinte). (Fase 1b) O Domínio: os dados rolados duas vezes (e, fase 5b, TE.DOMINIO_CONJ na Conjuração); a Refletora: o feitiço volta em quem lançou (fase 5b: com TE.REFLETORA_DANO do dano)
    (rola de novo, contra ele; o dano devolvido leva a Chama de quem lançou)"""
    sp = ficha(k, cheio); nm = _que(k, cheio); t = sp['tipo']; bon, c, vezes, dom, fm = conj(S, f, k, fonte); bon += TM.FORCADO * forc + sp.get('conj', 0); conta(S, 'lances')
    if cheio: conta(S, 'cheios')
    if de_fogo(k) or sp.get('veneno'): f.setdefault('soltou', []).append('fogo' if de_fogo(k) else 'veneno')      # (a bancada inteira) o fogo e o veneno que a mesa já viu sair dele (bancada.a_vista)
    if dominio: bon += TE.DOMINIO_CONJ                              # (fase 5b) o Domínio também firma a mão: soma na Conjuração do feitiço que ele solta
    if S.get('ceu') and sp.get('elem'): bon += __import__('ceu').nao_perde(S, sp)      # (a equipe, céu) o raio corre na água: a chuva não lhe tira a mira
    if fonte is None and f.pop('_sangue', None) and T.FEITICOS[k]['grau'] < 4:      # (fase 3) a Jura do Sangue no Feitiço: o feitiço sai um grau acima no efeito (um dado a mais; o prazo, uma rodada a mais), nunca acima do grau 4
        sp = dict(sp, **({'dado': _um_a_mais(sp['dado'])} if sp.get('dado') else {}), **({'dado_outro': _um_a_mais(sp['dado_outro'])} if sp.get('dado_outro') else {}),
                  **({'dur': sp['dur'] + 1} if isinstance(sp.get('dur'), int) and sp.get('dur', 0) < 90 else {}))
    up = unica_luta.grau_mais(S, f, k, fonte) if S.get('unicas') else 0      # (a parte 10) o feitiço que sai um grau acima
    if up:
        for q in ('dado', 'dado_outro'):
            if sp.get(q):
                for _ in range(up): sp = dict(sp, **{q: _um_a_mais(sp[q])})
        if isinstance(sp.get('dur'), int) and sp['dur'] < 90: sp = dict(sp, dur=sp['dur'] + up)
    if t == 'poe' and _b(k) == 'mau-olhado' and L._vicio(f, 'praga_comprida') and isinstance(sp.get('dur'), int): sp = dict(sp, dur=sp['dur'] + 1)      # (fase 3) a praga comprida
    if S.get('var'): sp = __import__('elementos').dura(S, k, sp)      # (variedade) o chão e o céu: a rodada a mais ou a menos, o alcance
    if S.get('var') and (S.get('el') or {}).get('meio'): sp = __import__('elementos_var').ao_meio(S, f, k, sp)      # (variedade) o prego que estalou: o feitiço sai pela metade
    if t == 'var': return __import__('elementos_var').solta(S, f, k, alvo, casa, campo, bon, c, vezes, fm, forcado)      # (variedade) os feitiços da área 7
    if t == 'salto': return salta(S, f, k, sp, casa)
    if (sp.get('todos') or sp.get('linha') or sp.get('mais_um')) and alvo is not None and not S.get('_todos'):      # (a segunda leva) o que pega mais de um: um lance contra cada um
        al = [o['nome'] for o in _alvos(S, f, _inimigo(S, f, alvo, sp['alc']), sp)]; S['_todos'] = True
        if not al: L.diz(S, f"  {f['nome']} lança {nm}, mas não há em quem")
        for i, n_ in enumerate(al):
            if sp.get('linha'): S['_todos'] = sp['linha'] ** i      # cada corpo que ela atravessa tira um tanto da força dela
            if f['estado'] == 'pe' and not f['chao']: resolve(S, f, k, n_, None, fonte, forc, forcado, campo, dominio, cheio)
        S.pop('_todos', None); return
    if t == 'desfaz': return desfaz(S, f, k, sp, alvo, bon, c, forcado, vezes, fm)
    if t in ('dano', 'poe', 'medo', 'empurra'):
        e = _inimigo(S, f, alvo, sp['alc'])
        if e is None: L.diz(S, f"  {f['nome']} lança {nm}, mas não há em quem"); return
        if S.get('unicas'): e = unica_luta.feitico_alvo(S, f, e)      # (a parte 10) o Por Cima de Mim, na Plena
        if S.get('var'): e = __import__('elementos').desvia(S, f, e, k)      # (variedade) no descampado o raio escolhe
        e = _refletora(S, f, e, k); refl = e is f
        if S.get('var'): e = G.passa('luta.feitico_alvo', e, S, f, k)      # (variedade)
        if t == 'dano':
            bn = bon + _d4_lance(f, k) + mira(S, f, e, bool(sp.get('linha')), bool(sp.get('limpa')), sp.get('elem'))      # (variedade)
            j = jogada(bn, forcado, L._jura(f) == 'mao_certa' or bool(ve(f, 'cego'))); df = defesa(S, f, e, False); conta(S, k + '_lances')      # (a equipe, MAGIA) o que atravessa não sente quem está no caminho; a seta cheia não sente nada
            if S.get('var'): j = G.passa('luta.lance', j, S, f, e, k, bn)      # (variedade)
            if e.get('licao'): df += __import__('desafeto').guarda(S, e, None, k)      # (a equipe, duelo) quem já apanhou do feitiço sabe se guardar dele
            if retro(S, f, k, j, c, vezes, fm, forcado): return
            if j['total'] < df and not j['crit']: L.diz(S, f"  {f['nome']} lança {nm} em {e['nome']}: {L._n(j['total'])} contra {L._n(df)}, erra"); return
            _dom_fez(S, f, dom, j, df)
            dado = sp['dado'] if not sp.get('dado_outro') or maldito(S, e) or (_b(k) == 'juízo' and sem_vida(e)) else sp['dado_outro']
            vz, qm, dx, fl = _combina(S, e, sp)      # (a segunda leva) a combinação: molhado e raio, breu e fogo...
            L.diz(S, f"  {f['nome']} lança {nm} em {e['nome']}: {L._n(j['total'])} contra {L._n(df)}" + (', CRÍTICO' if j['crit'] else ''))
            pv0 = max(e['pv'], 0); dano = _dano(S, f, e, dado, c, vezes, fm, j['crit'], dominio, chama=refl)
            if refl: dano = int(dano * TE.REFLETORA_DANO)                   # (fase 5b) o feitiço que a Refletora devolve volta mais fraco (uma fração do dano)
            dano = int(dano * vz * (S.get('_todos') or 1)); fere(S, f, e, dano, j['crit'], k, c, qm, sp.get('atordoa', 0)); dano -= fere.corte if S.get('var') else 0; tirou = min(dano, pv0)      # (variedade)
            if dano > 0: _deixa(S, e, dx, fl, dano)
            if sp.get('tira_turno') and dano > 0 and not _teima(S, e, sp.get('elem')) and tira_turno(S, e) and TM.RAIO.get('expoe'): e['exposto'] = max(e['exposto'], S['r'] + TM.RAIO['expoe'])      # (fase 5b) o raio que tira PV tira o turno inteiro (a família cabeça, com os freios dela); o botão: e o exposto
            if tirou > 0 and sp.get('rouba') and f['estado'] == 'pe' and f['pv'] < f['pvmax']:
                g = min(f['pvmax'] - f['pv'], int(tirou * sp['rouba'])); g = L._cura(S, f, g, f, 'magia', k); f['pv'] += g; S['dano_r'] -= g / f['pvmax']; L.diz(S, f"    {f['nome']} recupera {g} ({f['pv']}/{f['pvmax']})")      # (variedade)
            if tirou > 0 and sp.get('veneno') and e['estado'] == 'pe' and not sem_vida(e) and L._jura(e) != 'corpo_pedra' and not (e.get('classe') and classe.aguenta(S, e, 'veneno', 'o veneno')):      # (fase 3) a Jura do Corpo de Pedra: não se envenena
                if e.get('males'): sp = dict(sp, veneno=(sp['veneno'][0] * (1 - e['males'].get('veneno', 0)), sp['veneno'][1]))      # (a bancada inteira) a pele de sapo
                q = max(1, int(tirou * sp['veneno'][0])); ant = e['veneno'] or [0, 0]; e['veneno'] = [max(q, ant[0]), max(1, sp['veneno'][1] - (unica_luta.menos_mal(S, e) if e.get('unicas') else 0))]; e['veneno_cat'] = max(e.get('veneno_cat', 0), c)
                L.diz(S, f"    o veneno entra em {e['nome']} ({e['veneno'][0]} por rodada)")
            return
        if sp.get('so_maldito') and not (maldito(S, e) or sem_vida(e)): L.diz(S, f"  {f['nome']} lança {nome(k)} em {e['nome']}: só o maldito e o morto-vivo se esconjuram"); return
        if t == 'medo' and sp.get('so_bicho') and not e.get('bicho'): L.diz(S, f"  {f['nome']} lança {nome(k)} em {e['nome']}: só o bicho se afugenta"); return
        bn = bon + _d4_lance(f, k); j = jogada(bn, forcado, L._jura(f) == 'mao_certa'); fz = firmeza(S, e, k); conta(S, k + '_lances')      # (variedade)
        if S.get('var'): j = G.passa('luta.lance', j, S, f, e, k, bn)      # (variedade)
        if retro(S, f, k, j, c, vezes, fm, forcado): return
        if j['total'] < fz and not j['crit']: L.diz(S, f"  {f['nome']} lança {nm} em {e['nome']}: {L._n(j['total'])} contra a Firmeza {L._n(fz)}, não pega"); return S.get('var') and __import__('elementos').solta_outro(S, f, e, k, fonte=fonte, forc=forc, forcado=forcado, campo=campo, dominio=dominio, cheio=cheio) or None      # (variedade) a lua cheia
        _dom_fez(S, f, dom, j, fz); e['calejo'] = e.get('calejo', 0) + 1; conta(S, k + '_acertos')
        fam = familia(k)
        if fam and isinstance(e.get('calejo_m'), dict): e['calejo_m'][fam] += 1        # (fase 1b) o feitiço de controle que pega dá também +4 na resistência à carga da família dele
        L.diz(S, f"  {f['nome']} lança {nm} em {e['nome']}: {L._n(j['total'])} contra a Firmeza {L._n(fz)}, PEGA")
        if S.get('da_gente') and __import__('unica_gente').santo(S, f, e, k): return      # (a etapa 310, a parte 10) o santo de pau fica com ele
        if S.get('var'): sp = __import__('elementos').pegou(S, f, e, k, sp) or sp      # (variedade) o que pega sem ferir também toca
        if S.get('var') and e['estado'] != 'pe': return      # (variedade) o toque o levou
        if t == 'medo':
            i = len(S['log']); L._moral(S, e, 'medo')
            if len(S['log']) == i: L.diz(S, f"    {e['nome']} aguenta o medo, e não cede")      # (a equipe, MAGIA) o lance pegou e a coragem passou: a tela dizia só "PEGA"
            return
        if t == 'empurra': return empurra(S, f, e, k, sp)
        if sp['poe'] == 'sono':
            if sem_vida(e) or not tira_turno(S, e, 'dorme em pé', expoe=False): L.diz(S, f"    {e['nome']} não dorme")
            else: e['dorme'] = True
            return
        s = e.setdefault('est', {}); q = sp['poe']; ja = s.get(q); s[q] = max(s.get(q) or 0, sp['dur'])
        if q == 'no' and not ja and e.get('mana'):                  # (fase 5b) o nó que pega seca metade da Mana que o alvo tem
            sec = int(e['mana'] * TM.NO_SECA); e['mana'] -= sec; L.diz(S, f"    o nó seca {sec} de Mana de {e['nome']} ({mana_diz(e)})")
        if q == 'mudo' and e.get('canaliza'): perde(S, e, 'sem voz')
        txt = dict(cego=f"está CEGO por {sp['dur']} turnos (−4 no golpe, −8 no tiro e no feitiço que voa, e não acerta em cheio)", untado=f"está coberto de BREU por {sp['dur']} turnos: anda 1 casa por ação, e o próximo fogo fere 30% mais e segue ardendo", mudo=f"está SEM VOZ por {sp['dur']} turnos: não lança", preso=f"está PRESO por {sp['dur']} turnos: não anda", olhado='leva o MAU-OLHADO ' + f"({TM.ESTADOS['olhado']['acerto']} no acerto, {TM.ESTADOS['olhado']['defesa']} na Defesa e {TM.ESTADOS['olhado']['conj']} na Conjuração)".replace('-', '−'), no=f"tem a Mana ATADA por {sp['dur']} turnos")[q]; txt = _gen(e, txt)
        L.diz(S, f"    {e['nome']} {txt}" + (' (e não muda nada: não sabe feitiço nenhum)' if q in ('no', 'mudo') and not e.get('feiticos') and not (q == 'no' and e.get('mana')) else '')); L._para(S, e, f"{e['nome']} {txt}", so_controlado=True)      # (a conferência) a dúvida, paga com a Mana, tem resposta
        if sp.get('puxa') and e['estado'] == 'pe' and L.dist(f, e) > 2:      # (a equipe, MAGIA) o prender cheio e as raízes cheias: um puxão para perto, nunca até o lado de quem lançou
            import habilidade; foi = habilidade._desliza(S, e, 1 if f['x'] > e['x'] else -1, sp['puxa']) if habilidade._move(S, f, e) else 0
            if foi: L.diz(S, f"    {e['nome']} é {_gen(e, 'puxado')} {foi} casa{_s(foi)}")
            if S.get('var'): habilidade._bateu(S, f, e, 1 if f['x'] > e['x'] else -1, min(sp['puxa'], foi + L.dist(f, e) - 1), foi)      # (variedade)
        if sp.get('tonteia') and not e.get('perde_turno') and (e.get('firme_cabeca') or 0) <= 0 and not L._chefe(e): e['atordoado'] = max(e['atordoado'], sp['tonteia']); L.diz(S, f"    {e['nome']} fica {_gen(e, 'tonto')} (perde {L._acoes(sp['tonteia'])})")
        return
    if t == 'area':
        x = casa if casa is not None else (L.por_nome(S, alvo) or _inimigo(S, f, None, sp['alc']) or {}).get('x')
        if x is None or abs(x - f['x']) > sp['alc']: L.diz(S, f"  {f['nome']} lança {nm}, mas não alcança"); return
        L.diz(S, f"  {f['nome']} lança {nm} na casa {x}"); feitos = 0
        if sp.get('so_maldito') and not any((maldito(S, o) or sem_vida(o)) and abs(o['x'] - x) <= sp.get('lado', 0) and not (sp.get('poupa') and o['lado'] == f['lado']) for o in L.de_pe(S)): L.diz(S, '    e ninguém sente nada: ali não há maldito nem morto-vivo'); return      # (a equipe, MAGIA) a dúvida, paga com a Mana e o turno, tem resposta
        for e in _na_area([o for o in L.de_pe(S) if abs(o['x'] - x) <= sp.get('lado', 0) and o is not f and not (sp.get('poupa') and o['lado'] == f['lado']) and not (sp.get('so_maldito') and not (maldito(S, o) or sem_vida(o)))], x, alvo, sp.get('alvos', TM.AREA_ALVOS)):   # a área fere amigo e inimigo
            if f['estado'] != 'pe' or e['estado'] != 'pe': continue
            bn = bon + _d4_lance(f, k) + mira(S, f, e, True); j = jogada(bn, forcado, L._jura(f) == 'mao_certa'); df = defesa(S, f, e, True); conta(S, k + '_lances')      # (variedade)
            if S.get('var'): j = G.passa('luta.lance', j, S, f, e, k, bn)      # (variedade)
            if e.get('licao'): df += __import__('desafeto').guarda(S, e, None, k)      # (a equipe, duelo) quem já apanhou do feitiço sabe se guardar dele
            if retro(S, f, k, j, c, vezes, fm, forcado): return
            if j['total'] < df and not j['crit']: L.diz(S, f"    em {e['nome']}: {L._n(j['total'])} contra {L._n(df)}, erra"); continue
            _dom_fez(S, f, dom, j, df); feitos += 1
            L.diz(S, f"    em {e['nome']}: {L._n(j['total'])} contra {L._n(df)}" + (', CRÍTICO' if j['crit'] else ''))
            vz, qm, dx, fl = _combina(S, e, sp); pv0 = max(e['pv'], 0); dano = int(_dano(S, f, e, sp['dado'], c, vezes, fm, j['crit'], dominio) * vz)
            fere(S, f, e, dano, j['crit'], k, c, qm); dano -= fere.corte if S.get('var') else 0; tirou = min(dano, pv0)      # (variedade)
            if dano > 0: _deixa(S, e, dx, fl, dano)
            if tirou > 0 and sp.get('rouba'): _rouba(S, f, tirou, sp['rouba'], k)      # (variedade)
            if tirou > 0 and sp.get('veneno'): _envenena(S, e, tirou, sp['veneno'], c)
            if sp.get('derruba') and dano > 0 and not _teima(S, e, sp.get('elem')) and not e['chao'] and e['estado'] == 'pe':
                if L._derruba(S, f, e): e['chao'] = True; e['calejo_f']['pernas'] += 1; L.diz(S, f"    {e['nome']} vai ao chão"); L._para(S, e, f"{e['nome']} foi ao chão", so_controlado=True); apanhou(S, e, 0, False)
        return
    if t in TIPOS5: return resolve5(S, f, k, sp, alvo, bon, c, vezes, dom, fm)      # (fase 5b) o grau 5 (nunca forçado)
    if forcado and retro(S, f, k, jogada(0, True, L._jura(f) == 'mao_certa'), c, vezes, fm, True): return        # o que não rola contra ninguém, rola só para o retrochoque do lance forçado
    if t == 'escudo':
        a = _aliado(S, f, alvo, sp['alc']); q = sp.get('poe', 'guardado'); al = [a] + [o for o in L.de_pe(S, f['lado']) if o is not a and L.dist(f, o) <= sp['area']] if sp.get('area') else [a]
        if sp.get('dois'): al = [f] + ([a] if a is not f else sorted([o for o in L.de_pe(S, f['lado']) if o is not f and L.dist(f, o) <= sp['alc']], key=lambda o: (bool(ve(o, q)), min([L.dist(o, e) for e in L.inimigos(S, f)] or [0]), L.dist(f, o)))[:1])      # (a equipe, MAGIA) o escudo cheio: em si e no aliado dito (sem nome: o que está sem escudo mais perto do inimigo)
        for o in al:
            s = o.setdefault('est', {}); s[q] = max(s.get(q) or 0, sp['dur'])
            if 'guarda' in sp.get('junto', ()): s['guarda'] = [c, sp['dur']]
            if 'seiva' in sp.get('junto', ()): s['seiva'] = max(s.get('seiva') or 0, sp['dur'])
        if sp.get('area') or q != 'guardado': L.diz(S, f"  {f['nome']} lança {nome(k)}: {', '.join('em si' if o is f else 'em ' + o['nome'] for o in al)} {'até o fim da luta' if sp['dur'] >= TM.PRAZO_SEM_FIM else 'por ' + str(sp['dur']) + ' turnos'} ({TF.ESTADO_DIZ[q]}{', guardado contra feitiço e com seiva' if sp.get('junto') else ''})"); return
        L.diz(S, f"  {f['nome']} ergue o escudo {' e '.join('em si' if o is f else 'em ' + o['nome'] for o in al)} (+{TM.ESTADOS['guardado']['defesa']} na Defesa por {sp['dur']} turnos)")
    elif t == 'bencao':                                         # (fase 5b) em área: todos os aliados ao alcance de quem lança
        al = [o for o in L.de_pe(S, f['lado']) if L.dist(f, o) <= sp['alc']]
        for a in al: a.setdefault('est', {})['benzido'] = TM.PRAZO_SEM_FIM
        conta(S, 'bencaos')
        L.diz(S, f"  {f['nome']} benze {', '.join('a si' if a is f else a['nome'] for a in al)} (+{TM.ESTADOS['benzido']['acerto']} no acerto e +{TM.ESTADOS['benzido']['coragem']} na coragem até o fim da luta)")
    elif t == 'guarda':
        ok = [o for o in L.de_pe(S, f['lado']) if o['x'] == f['x']][:TM.AREA_ALVOS]
        for o in ok: o.setdefault('est', {})['guarda'] = [c, sp['dur']]
        L.diz(S, f"  {f['nome']} guarda {', '.join('a si' if o is f else o['nome'] for o in ok)} (contam como tendo amuleto {T.CATS[c]}, com a Guarda Mágica dele, "
                 + ('até o fim da luta)' if sp['dur'] >= TM.PRAZO_SEM_FIM else f"por {sp['dur']} turnos)"))
    elif t == 'cura' and sp.get('area'):
        for a in [o for o in S['L'] if o['lado'] == f['lado'] and o['estado'] in ('pe', 'caido') and L.dist(f, o) <= sp['area']]:
            g = cura(S, a, sp['dado'], c, de=f, tipo='magia', k=k); conta(S, 'cura_lances'); conta(S, 'cura_pv', g); L.diz(S, f"  a cura em roda de {f['nome']} alcança {'a si' if a is f else a['nome']} (+{g}: {a['pv']}/{a['pvmax']})")      # (variedade)
            if a['estado'] == 'caido': _firma(S, a)
    elif t == 'cura':
        a = _aliado(S, f, alvo, sp['alc'], caido=True); g = cura(S, a, sp['dado'], c, de=f, tipo='magia', k=k); conta(S, 'cura_lances'); conta(S, 'cura_pv', g)      # (variedade)
        L.diz(S, f"  {f['nome']} cura {'a si' if a is f else a['nome']} (+{g}: {a['pv']}/{a['pvmax']})" + ('' if g else ': a cura do dia já chegou ao teto, ou não havia o que curar'))
        if a['estado'] == 'caido': _firma(S, a)
    elif t == 'amparo':
        for a in (precisa_amparo(S, f, sp['roda']) if sp.get('roda') else None) or [_aliado(S, f, alvo, sp['alc'], caido=True)]:      # (a equipe, MAGIA) o amparo cheio: todos os que precisam, a até 2 casas
            feito = []
            if a.get('sangra') or a.get('filetes'): a['sangra'] = None; a.pop('queimando', None); a['filetes'] = []; feito.append('estanca o sangue')      # (fase 1b) todos os filetes, como hoje
            if a.get('veneno') and a.get('veneno_cat', 0) <= c: a['veneno'] = None; feito.append('tira o veneno')
            if a['estado'] == 'caido' and max(a['morte']) < 3: a['morte'][0] = 3; feito.append('firma quem caiu')
            L.diz(S, f"  {f['nome']} ampara {'a si' if a is f else a['nome']}: " + (', '.join(feito) if feito else 'nada a fazer'))
    elif t == 'seiva':                                          # (fase 5b) em área: o alvo e todos os aliados a até `area` casas de quem lança
        a = _aliado(S, f, alvo, sp['alc']); al = [a] + [o for o in L.de_pe(S, f['lado']) if o is not a and L.dist(f, o) <= sp.get('area', 0)]
        for o in al: s = o.setdefault('est', {}); s['seiva'] = max(s.get('seiva') or 0, sp['dur'])
        L.diz(S, f"  {f['nome']} dá a seiva {', '.join('a si' if o is f else 'a ' + o['nome'] for o in al)} ({TM.ESTADOS['seiva']:.0%} do PV por rodada, por {sp['dur']} rodadas)")
    elif t == 'campo': poe_campo(S, f, k, campo)
    elif t == 'chamar': cao(S, f, c, sp) if sp.get('especie') else chama(S, f, c, sp.get('pv', 1))


def magia_a_vista(e): return bool(e.get('foco') or e.get('lancou') or e.get('canaliza'))      # (a equipe, MAGIA) dá para ver que este lança: o foco na mão, o que já lançou nesta luta, o que prepara agora


CAMPO_JA = {'escuro': 'a luta já está no escuro', 'chuva': 'já chove na luta', 'neblina': 'já há neblina na luta', 'lama': 'já há lama na luta'}
def a_toa(S, f, k, a=None, campo=None, cheio=False):
    """(a equipe, MAGIA) POR QUE ESTE FEITIÇO NÃO FARIA NADA AGORA ('' se faria), pelo que qualquer um vê na luta: a mesa não o oferece, e a ordem escrita se recusa antes de gastar a Mana e o
    turno. O que é segredo não se entrega na recusa (a maldição de uma pessoa, a magia de quem ainda não a mostrou): aí a ordem vale, e o dado é que diz"""
    sp = ficha(k, cheio and cheio_de(k)); t = sp['tipo']; q = sp.get('poe'); fim = sp.get('dur', 0) >= TM.PRAZO_SEM_FIM; seus = lambda r: [o for o in L.de_pe(S, f['lado']) if L.dist(f, o) <= max(r, 0)]; x = a or f
    if t == 'var': return __import__('elementos_var').atoa(S, f, k, a, campo)      # (variedade)
    if t == 'amparo' and x not in precisa_amparo(S, f, TM.PRAZO_SEM_FIM) and not (sp.get('roda') and precisa_amparo(S, f, sp['roda'])): return ('ninguém por perto' if sp.get('roda') else x['nome'] + ' não') + ' sangra, nem tem veneno no corpo, nem caiu'
    if t == 'cura':
        al = [o for o in S['L'] if o['lado'] == f['lado'] and o['estado'] in ('pe', 'caido') and (L.dist(f, o) <= sp['area'] or o is a)] if sp.get('area') else [x]      # (a conferência) quem foi dito pelo nome conta de longe também: quem lança anda até ele (a tela dizia que quem sangrava a 3 casas não sangrava)
        if not any(o['estado'] == 'caido' or o['pv'] < o['pvmax'] and int(o['pvmax'] * T.CURA_TETO) > o.get('curado', 0) for o in al): return ('nenhum dos seus por perto tem' if sp.get('area') else x['nome'] + ' não tem') + ' o que curar (o PV está cheio, ou a cura do dia já chegou ao teto)'
    if t == 'bencao' and all((o.get('est') or {}).get('benzido', 0) >= TM.PRAZO_SEM_FIM for o in seus(sp['alc'])): return 'os seus por perto já estão benzidos até o fim da luta'
    if t == 'guarda' and fim and all((o.get('est') or {}).get('guarda') for o in L.de_pe(S, f['lado']) if o['x'] == f['x']): return 'os da sua casa já estão guardados até o fim da luta'
    if t == 'escudo' and fim and q and (x.get('est') or {}).get(q): return f"{x['nome']} já está {TF.ESTADO_DIZ[q]} até o fim da luta"
    if t == 'campo' and not sp.get('tira') and (campo or sp['poe_campo'][0]) in S['tempo']: return CAMPO_JA[campo or sp['poe_campo'][0]]
    if a is None or a['lado'] == f['lado']: return ''
    if t == 'poe' and fim and (a.get('est') or {}).get(q): return f"{a['nome']} já está {TF.ESTADO_DIZ[q]} até o fim da luta"
    if (t == 'poe' and q == 'sono' or t == 'medo') and sem_vida(a): return f"{a['nome']} não tem vida, e não {'dorme' if q == 'sono' else 'sente medo'}"
    if t == 'medo' and sp.get('so_bicho') and not a.get('bicho'): return f"{a['nome']} não é bicho"      # (a conferência) vê-se: a Mana ia embora para dizer isto
    if t == 'empurra' and sp['casas'] < 0 and L.dist(f, a) <= 1: return f"{a['nome']} já está colado em você"
    return ''


def precisa_amparo(S, f, raio):
    """(a equipe, MAGIA) os do lado dele a até `raio` casas que o amparo serve: quem sangra, quem está envenenado, quem caiu e ainda pode morrer"""
    return [x for x in S['L'] if x['lado'] == f['lado'] and L.dist(f, x) <= raio and (x['estado'] == 'pe' and (x.get('sangra') or x.get('filetes') or x.get('veneno')) or x['estado'] == 'caido' and (max(x['morte']) < 3 or x.get('sangra') or x.get('filetes') or x.get('veneno')))]


# ---------- (a segunda leva) OS TRÊS TIPOS NOVOS (empurra, salto, desfaz) E A COMBINAÇÃO ----------
def _cabe(S, f, x): return L._livre(S, f, x, False) == 'sim'      # a casa está livre para quem salta (a mesma lei de quem anda)


def _molhado(S, e): return (any(x in S['tempo'] for x in ('chuva', 'água')) or bool(S.get('var')) and L._rea('molhado', S, e)) and not tem(e, 'ardente')      # (variedade) o encharcado arma o COMBINA


_ELA = re.compile(r'\b(molhad|cobert|pres|ceg|benzid|guardad|tont|puxad|enjoad|abert)o\b', re.I)
def _gen(e, t):
    """a frase de um estado no feminino, se é um bicho fêmea ("a corça está molhada: o gelo a prende"; saía "a corça está molhado") ou gente de nome de mulher (gente._dela: "Branca está coberta de BREU")"""
    dela = L._oa(e) == 'A' or not e.get('bicho') and __import__('gente')._dela(dict(nome=e['nome'], povo=e['povo'] if isinstance(e.get('povo'), str) else None))
    return t if not dela else _ELA.sub(lambda m: m[1] + ('A' if m[0].isupper() else 'a'), t).replace(' o prende', ' a prende')


def _esta(S, e, est): return _molhado(S, e) if est == 'molhado' else 'escuro' in S['tempo'] if est == 'escuro' else ve(e, est)      # o que arma a combinação: o que está no alvo, ou no tempo


def _combina(S, e, sp):
    """a combinação: o que já está no alvo (ou no tempo) muda o feitiço que chega. Devolve (× o dano, queima?, o que deixa, o filete de fogo). Nunca duas a favor."""
    qm, dx, el, vz, fl = sp.get('queima', False), sp.get('deixa'), sp.get('elem'), sp.get('vezes', 1), None      # `vezes`: o feitiço do seu jeito (fundo, raso)
    for est in ('molhado', 'untado', 'casca', 'escuro') if el else ():
        c = TF.COMBINA.get((est, el))
        if not c or not _esta(S, e, est): continue
        v = c.get('vezes', 1); vz = max(vz, v) if vz >= 1 and v >= 1 else vz * v; qm = c.get('queima', qm); dx = ([dx] if dx else []) + [c['deixa']] if c.get('deixa') else dx; fl = c.get('filete', fl); L.diz(S, f"    {e['nome']} está {_gen(e, c['diz'])}"); conta(S, f'combina_{est}_{el}')
        if c.get('gasta'): e['est'].pop(c['gasta'], None)
    if _teima(S, e, el): qm, dx, fl = False, None, None
    if S.get('var'): r = vz / (sp.get('vezes', 1) or 1); S.pop('_cx', None); S.update({'_cx': [max(1, r), min(1, r)]} if r != 1 else {})      # (variedade) a conta do elemento soma isto no mesmo teto
    return vz, qm, dx, fl


def _teima(S, e, el):
    """(variedade) a fera é da mesma essência do feitiço: ele entra pela metade (feras), e o efeito a mais (arder, prender, derrubar, tirar o turno) não pega"""
    return bool(el and S.get('var') and (e.get('fera') or {}).get('ess') == el)


def combina_diz(S, e, k):
    """(a mesa: agora._magia) a frase da combinação que o alvo já arma para este feitiço, ou ''"""
    el = TM.FEITICOS[k].get('elem')
    return '; '.join(_gen(e, c['diz']) for est in ('molhado', 'untado', 'casca', 'escuro') for c in [TF.COMBINA.get((est, el))] if c and e is not None and _esta(S, e, est))


def _deixa(S, e, dx, fl=None, dano=0):
    if e['estado'] != 'pe': return
    if fl: q = max(1, int(dano * fl[0])); L._filete(S, e, q, fl[1], 'fogo', soma=True); L.diz(S, f"    {e['nome']} segue ardendo: {q} por rodada, por {fl[1]} rodadas")
    if not dx: return
    for d in dx if isinstance(dx, list) else [dx]:           # (a conferência) o gelo no molhado prende E deixa quase sem andar: a combinação a favor tirava os 3 turnos do estilhaço e dava 1
        s = e.setdefault('est', {}); s[d[0]] = max(s.get(d[0]) or 0, d[1]); L.diz(S, f"    {e['nome']} fica {_gen(e, TF.ESTADO_DIZ[d[0]])} ({d[1]} turno{_s(d[1])})")


def _rouba(S, f, tirou, fr, k=None):      # (variedade)
    if f['estado'] != 'pe' or f['pv'] >= f['pvmax']: return
    g = min(f['pvmax'] - f['pv'], int(tirou * fr)); g = L._cura(S, f, g, f, 'magia', k); f['pv'] += g; S['dano_r'] -= g / f['pvmax']; L.diz(S, f"    {f['nome']} recupera {g} ({f['pv']}/{f['pvmax']})")      # (variedade)


def _envenena(S, e, tirou, v, c):
    if e['estado'] != 'pe' or sem_vida(e) or L._jura(e) == 'corpo_pedra' or (e.get('classe') and classe.aguenta(S, e, 'veneno', 'o veneno')): return
    if e.get('males'): v = (v[0] * (1 - e['males'].get('veneno', 0)), v[1])      # (a bancada inteira) a pele de sapo
    q = max(1, int(tirou * v[0])); ant = e['veneno'] or [0, 0]; e['veneno'] = [max(q, ant[0]), max(1, v[1] - (unica_luta.menos_mal(S, e) if e.get('unicas') else 0))]; e['veneno_cat'] = max(e.get('veneno_cat', 0), c)
    L.diz(S, f"    o veneno entra em {e['nome']} ({e['veneno'][0]} por rodada)")


def empurra(S, f, e, k, sp):
    """o EMPURRÃO (a Firmeza já perdeu): leva o alvo `casas` casas para longe (ou, negativo, para perto), sem golpe livre; a lei de derrubar: nem quem é maior, nem o firme, nem o imaterial"""
    import habilidade
    if sp.get('elem') == 'vento':
        for q, v in list((S.get('campo') or {}).items()):
            if v.get('poe') == 'neblina': acaba_campo(S, q)
        if S.get('ceu'): __import__('ceu').rajada(S)      # (a equipe, céu) e a neblina do céu também
    n = sp['casas']; dx = (1 if e['x'] > f['x'] else -1 if e['x'] < f['x'] else L.frente(f)) * (1 if n > 0 else -1); q = abs(n) if n > 0 else min(-n, max(0, L.dist(f, e) - 1))
    foi = habilidade._desliza(S, e, dx, q) if habilidade._move(S, f, e) else 0
    L.diz(S, f"    {e['nome']} é {'jogado' if n > 0 else 'arrastado'} {foi} casa{_s(foi)}" if foi else f"    {e['nome']} não sai do lugar")
    if foi: L._para(S, e, f"{e['nome']} foi {'jogado' if n > 0 else 'arrastado'} {foi} casa{_s(foi)}", so_controlado=True)
    if S.get('var'): habilidade._bateu(S, f, e, dx, q, foi)      # (variedade)
    if foi and sp.get('derruba') and not _teima(S, e, sp.get('elem')) and not e['chao'] and L._derruba(S, f, e): e['chao'] = True; e['calejo_f']['pernas'] += 1; L.diz(S, f"    {e['nome']} vai ao chão"); L._para(S, e, f"{e['nome']} foi ao chão", so_controlado=True); apanhou(S, e, 0, False)
    elif e.get('canaliza') and foi: concentra(S, e, False)
    if not _teima(S, e, sp.get('elem')): _deixa(S, e, sp.get('deixa'))


def salta(S, f, k, sp, casa=None):
    """o PASSO CURTO: quem lança some daqui e aparece até `casas` casas adiante (sem casa dita: o mais longe dos inimigos), sem golpe livre; não atravessa parede nem sala cheia"""
    if L._agarrado(S, f): L.diz(S, f"  {f['nome']} lança {nome(k)}, mas quem o segura vai junto: não sai"); return
    n = sp['casas']; x0 = f['x']; al = [x0 + d for d in range(-n, n + 1) if d and _cabe(S, f, x0 + d)]
    ini = L.inimigos(S, f); longe = lambda x: min([abs(x - e['x']) for e in ini] or [0])
    if casa is not None and casa in al: x = casa
    elif al: x = max(al, key=lambda y: (longe(y), -abs(y - x0)))
    else: L.diz(S, f"  {f['nome']} lança {nome(k)}, mas não há para onde"); return
    f['x'] = x; (f.get('est') or {}).pop('preso', None); L.diz(S, f"  {f['nome']} some e aparece na casa {x}"); conta(S, 'saltos'); S.get('var') and __import__('elementos_var').saltou(S, f); L._pisou(S, f, x0, f['nome'])      # (variedade)


def desfaz(S, f, k, sp, alvo, bon, c, forcado, vezes, fm):
    """o DESFAZER: do aliado, tira o que o prende, cega, cala ou amaldiçoa; do inimigo, o que o guarda (contra a Firmeza); sem nada disso, o campo que o outro lado mantém"""
    e = L.por_nome(S, alvo) if alvo else None
    if e is None: e = next((o for o in [f] + L.de_pe(S, f['lado']) if L.dist(f, o) <= sp['alc'] and any(ve(o, q) for q in TF.MAUS)), None)
    if e is not None and e['lado'] == f['lado']:
        if forcado and retro(S, f, k, jogada(0, True, L._jura(f) == 'mao_certa'), c, vezes, fm, True): return
        ts = [q for q in TF.MAUS if ve(e, q)]
        for q in ts: e['est'].pop(q)
        L.diz(S, f"  {f['nome']} desfaz: " + (f"{e['nome']} já não está {_gen(e, ', '.join(TF.ESTADO_DIZ[q] for q in ts))}" if ts else f"não havia o que desfazer em {e['nome']}")); return
    cp = next((q for q, v in (S.get('campo') or {}).items() if (L.por_nome(S, v['quem']) or {}).get('lado') != f['lado']), None)
    if e is None and cp: L.diz(S, f"  {f['nome']} desfaz o campo"); acaba_campo(S, cp); return
    e = e or next((o for o in L.inimigos(S, f) if L.dist(f, o) <= sp['alc'] and any(ve(o, q) for q in TF.BONS)), None)
    if e is None: L.diz(S, f"  {f['nome']} lança {nome(k)}, e não há o que desfazer"); return
    j = jogada(bon + _d4_lance(f, k), forcado, L._jura(f) == 'mao_certa'); fz = firmeza(S, e, k)
    if retro(S, f, k, j, c, vezes, fm, forcado): return
    if j['total'] < fz and not j['crit']: L.diz(S, f"  {f['nome']} lança {nome(k)} em {e['nome']}: {L._n(j['total'])} contra a Firmeza {L._n(fz)}, não pega"); return
    ts = [q for q in TF.BONS if ve(e, q)]
    for q in ts: e['est'].pop(q)
    L.diz(S, f"  {f['nome']} lança {nome(k)} em {e['nome']}: {L._n(j['total'])} contra a Firmeza {L._n(fz)}, PEGA: perde {', '.join(TF.ESTADO_DIZ[q] for q in ts) or 'nada'}")


def desfaria(S, f, k, a=None):
    """(a equipe, MAGIA) o desfazer acharia o que tirar agora? `a`: o alvo dito (a pessoa); sem ele, os seus, o campo do outro lado e os inimigos ao alcance"""
    tem_ = lambda o: any(ve(o, q) for q in (TF.MAUS if o['lado'] == f['lado'] else TF.BONS))
    if a is not None: return tem_(a)
    return any((L.por_nome(S, v['quem']) or {}).get('lado') != f['lado'] for v in (S.get('campo') or {}).values()) or any(tem_(o) and L.dist(f, o) <= TM.FEITICOS[k]['alc'] for o in L.de_pe(S))


def cao(S, f, c, sp):
    """o CÃO DE SOMBRA: a fera feita de sombra (não vem do ermo, nem conta na fartura dele); o corpo da categoria do foco; some se quem chamou cai, ou se há luz de feitiço"""
    import bichos
    from pessoas import ficha
    if sp.get('velho'):                                        # (a equipe, MAGIA) O VELHO DO ERMO: um só por luta (ouve o primeiro que o chama), inteiro, e fica até o fim; não sai da contagem do ermo
        if velho_veio(S): L.diz(S, f"  {f['nome']} chama, e {sp['velho']} já atendeu a um chamado aqui"); return
        b = L._entra(S, ficha(bichos.bicho(sp['especie'], nome=sp['velho'], nivel=TF.CAO_NIVEL[c], cat=c)), f['lado'], f['x']); b['pv'] = b['pv'] if not sp.get('meio') else max(1, b['pvmax'] // 2); L.diz(S, f"  {f['nome']} chama, e o mato se abre: {sp['velho']}, um javali antigo do tamanho de um boi, vem lutar ao lado"); _para_todos(S, f"{sp['velho']} veio ao chamado de {f['nome']}"); return      # (variedade)
    if any(v.get('tira') for v in (S.get('campo') or {}).values()): L.diz(S, f"  {f['nome']} chama, e a luz não deixa a sombra tomar corpo"); return
    n = 1; nm = 'cão de sombra'
    while L.por_nome(S, nm): n += 1; nm = f'cão de sombra {n}'
    b = L._entra(S, ficha(bichos.bicho(sp['especie'], nome=nm, nivel=TF.CAO_NIVEL[c], cat=c)), f['lado'], f['x']); b['pv'] = max(1, int(b['pvmax'] * sp.get('pv', 1))); b['de_sombra'] = f['nome']
    L.diz(S, f"  {f['nome']} chama, e um {nm} toma corpo ao lado"); _para_todos(S, f"um {nm} luta por {f['nome']}")


def velho_veio(S): return any(x['nome'] == TM.FEITICOS['velho-do-ermo']['velho'] for x in S['L'])
def so_no_ermo(k): sp = TM.FEITICOS[k]; return sp['tipo'] in ('chamar', 'ermo') and (not sp.get('especie') or bool(sp.get('velho')))      # (a equipe, MAGIA) o cão de sombra vem em qualquer lugar; o chamar, o Velho e o Ermo em Armas, só no ermo


def chamaria(S, f, k):
    """(a equipe, MAGIA) alguma fera do ermo atenderia agora? O chamar, até a categoria do foco; o Ermo em Armas, até uma abaixo; o Velho vem em qualquer ermo. Antes, a Mana (e o preço do grau 5)
    ia embora e nada respondia"""
    sp = TM.FEITICOS[k]; return bool(S.get('ermo')) and (bool(sp.get('velho')) or bool(ouvem(S, foco(S, f, trad_de(f, k))[0] - sp.get('abaixo', 0))))


def voltariam(S, f):
    """(a equipe, MAGIA) o Chamado de Volta: (quem voltaria a ficar de pé, quem está de pé e recobraria vida)"""
    meus = [x for x in S['L'] if x['lado'] == f['lado']]
    return [x['nome'] for x in meus if x is not f and x['estado'] in ('caido', 'morto') and not x.get('voltou') and not x.get('erguido')], [x['nome'] for x in meus if x['estado'] == 'pe' and x['pv'] < x['pvmax']]


def _um_a_mais(dado):
    """(fase 3) o dado do feitiço um grau acima (a Jura do Sangue no Feitiço): um degrau acima na escada dos dados (1d8 → 2d8 → 2d12 → 3d12; tabelas_dons.SANGUE_DADO);
    o dado fora da escada ganha um dado a mais do mesmo"""
    if dado in TD.SANGUE_DADO: return TD.SANGUE_DADO[dado]
    nd, fd = dado.split('d'); return f"{int(nd) + 1}d{fd}"


def cura(S, a, dado, c, mais=0, vezes=1, de=None, tipo='magia', k=None):      # (variedade)
    """devolve dado × 6 × 3^(categoria da cura − categoria da ferida mais funda), sem passar do PV máximo nem do teto do dia (metade do PV máximo, feitiço e poção somados).
    `mais`: o que soma depois da conta (fase 3: a dose certa, +1)"""
    teto = max(0, int(a['pvmax'] * T.CURA_TETO) - a.get('curado', 0))
    g = max(0, min(a['pvmax'] - a['pv'], teto, int(T.cura(L.rola(dado), c, a.get('funda')) * vezes) + mais))
    if S.get('hab') and (a.get('usos') or {}).get('rito_veia'): g //= 2           # (fase 2) o Rito de Veia: a cura de magia na cena vale metade em quem o abriu
    if a.get('uni_rubro') and unica_luta.rubro(a): g = int(g * unica_luta.rubro(a)[5])      # (a parte 10) o sangue aceso não guarda cura
    g = L._cura(S, a, g, de, tipo, k, teto); a['pv'] += g; a['curado'] = a.get('curado', 0) + g; S['dano_r'] -= g / a['pvmax']      # (variedade)
    return g      # (variedade)


def _firma(S, a):
    """quem caiu e recebe cura (ou poção) fica firme: não morre no chão, mas não se levanta nesta luta"""
    if max(a['morte']) < 3: a['morte'][0] = 3
    L.diz(S, f"    {a['nome']} fica firme no chão: não morre, mas não se levanta nesta luta")


def poe_campo(S, f, k, qual=None):
    """o feitiço de campo: a luz tira o escuro; a névoa põe neblina ou lama. Dura enquanto quem lançou paga 1 de Mana por rodada (e está de pé)."""
    sp = TM.FEITICOS[k]; cp = S.setdefault('campo', {}); v = cp.get(k) or {}
    if v.get('pos') and v['poe'] in S['tempo']: S['tempo'].remove(v['poe'])      # (a conferência) o campo de antes sai antes de entrar o novo do mesmo feitiço (a neblina que vira lama): ficava no tempo até o fim da luta, sem ninguém pagar
    if v.get('tinha') and v['tira'] not in S['tempo']: S['tempo'].append(v['tira'])
    if sp.get('tira'):
        tinha = sp['tira'] in S['tempo']
        if tinha: S['tempo'].remove(sp['tira'])
        cp[k] = dict(quem=f['nome'], tira=sp['tira'], tinha=tinha); txt = f"a luz de {f['nome']} {'tira o escuro' if tinha else 'acende'}"
    else:
        q = qual if qual in sp['poe_campo'] else sp['poe_campo'][0]; poe = q not in S['tempo']
        if poe: S['tempo'].append(q)
        cp[k] = dict(quem=f['nome'], poe=q, pos=poe); txt = f"{f['nome']} chama {'o' if q == 'escuro' else 'a'} {q}"
    L.diz(S, f"  {txt}"); _para_todos(S, f"o campo mudou: {txt}")


def acaba_campo(S, k):
    v = (S.get('campo') or {}).pop(k, None)
    if not v: return
    if v.get('tinha') and v['tira'] not in S['tempo']: S['tempo'].append(v['tira'])
    outro = next((x for x in S['campo'].values() if v.get('pos') and x.get('poe') == v['poe']), None)      # (a conferência) outro alguém ainda sustenta o mesmo tempo (a sombra de sempre e a do seu jeito): fica, por conta dele
    if outro: outro['pos'] = True
    elif v.get('pos') and v['poe'] in S['tempo']: S['tempo'].remove(v['poe'])
    txt = f"{'a luz' if v.get('tira') else ('o ' if v['poe'] == 'escuro' else 'a ') + v['poe']} de {v['quem']} se desfaz"
    L.diz(S, f"  {txt}"); _para_todos(S, f"o campo mudou: {txt}")


def ouvem(S, c):
    """as feras da contagem do ermo onde se luta (S['ermo']) que atendem a um foco da categoria c: [(a categoria dela, a espécie)]"""
    ok = []
    for esp in S.get('ermo') or []:
        e = TB.ESPECIES.get(esp)
        if e is None:
            try:
                import tabelas_criaturas as TC; e = TC.ESPECIES.get(esp)
            except ImportError: e = None
            if e is not None and not e.get('fera'): e = None
        if e is not None and e.get('cat', 9) <= c and not e.get('chefe'): ok.append((e['cat'], esp))
    return ok


def chama(S, f, c, pv=1):
    """o "chamar" do druida: um bicho da contagem do ermo onde se luta (S['ermo']), até a categoria do foco, vem lutar ao lado de quem chamou.
    Só atende o bicho de verdade: os da página dos bichos e as criaturas que são fera (a harpia, o lobisomem); o povo e os mortos não ouvem o druida."""
    import bichos
    from pessoas import ficha
    ok = ouvem(S, c)
    if not ok: L.diz(S, f"  {f['nome']} chama, e nada do ermo responde"); return
    esp = max(ok)[1]; n = 1; q = 'chamada' if TB.ESPECIES.get(esp, {}).get('artigo') == 'a' else 'chamado'; nm = f"{esp} {q}"
    while L.por_nome(S, nm): n += 1; nm = f"{esp} {q} {n}"
    b = L._entra(S, ficha(bichos.bicho(esp, nome=nm)), f['lado'], f['x'])
    if pv < 1: b['pv'] = max(1, int(b['pvmax'] * pv))          # (fase 5b) o bicho do chamar vem com um terço do PV (de longe, ferido da caça); o do Ermo em Armas, inteiro
    S.setdefault('chamados', []).append(dict(especie=esp, nome=b['nome'], lado=f['lado']))
    L.diz(S, f"  {f['nome']} chama, e {'a' if q == 'chamada' else 'o'} {b['nome']} vem do ermo lutar ao lado"); _para_todos(S, f"{b['nome']} veio do ermo ao chamado de {f['nome']}")


# ---------- (a parte 2, fase 5b) O GRAU 5 NA LUTA (o desenho: projeto/etapa_magia5/DESENHO.md, 4; a regra: o capítulo 36) ----------
TIPOS5 = ('hora', 'chuva', 'volta', 'ermo', 'divida')


def tira_turno(S, e, quem='', expoe=True):
    """(fase 5b) a família CABEÇA no feitiço (o raio que tira PV, a Hora Parada): o alvo perde o próximo turno inteiro e fica aberto, com os freios do atordoar da carga (ninguém
    perde mais de 1 turno em cada 3; a cabeça firme de dois turnos); quem perde ganha o calejo de cabeça. O chefe e o bicho grande não perdem o turno: ficam só expostos.
    Devolve True se tirou o turno."""
    if e['estado'] != 'pe' or 'perde_turno' not in e or e.get('perdidos') is None: return False
    if L._chefe(e):
        if expoe: e['exposto'] = max(e['exposto'], S['r'] + 1)
        L.diz(S, f"    {e['nome']} não perde o turno (calejado de saída)" + (': fica exposto' if expoe else '')); return False
    if e['perde_turno'] or e['firme_cabeca'] > 0 or not L._pode_perder(e): return False
    e['perde_turno'] = True; e['aberto'] = S['r'] + 1; e['calejo_f']['cabeca'] += 1; conta(S, 'turno_tirado')
    L.diz(S, f"    {e['nome']} {quem or 'leva o raio na cabeça'}: perde o próximo turno e fica aberto")
    L._para(S, e, f"{e['nome']} perdeu o próximo turno", so_controlado=True)
    return True


def moedas5(f):
    """as moedas do preço que esta pessoa pode pagar agora (do mundo: estado.lutador as põe em g5_moedas); None: a luta do banco (o preço pago fora, sem conta)"""
    m = f.get('g5_moedas')
    return None if m is None else [x for x in m if isinstance(x, dict) and x.get('m') in TM.GRAU5['moedas']]


def pode5(S, f, k, fonte=None):
    """o grau 5 pode sair agora? None, ou o porquê (o encanto, a mão, o segundo, o preço)"""
    if fonte is not None: return 'o grau 5 não se grava em peça'
    if falta_mao(f, k) > 0: return f"o grau 5 não se lança forçado (pede a mão de {T.MAESTRIAS.get(TM.MAO[GRAU5], 'Lendário')} na tradição)"
    if f.get('g5_n', 0) >= TM.GRAU5['por_luta']: return 'um grau 5 por luta'
    m = moedas5(f)
    if m is not None and not m: return 'não há com que pagar o preço (o núcleo Lendário, os anos ou a Mana funda)'
    return None


def paga5(S, f, k, preco=None):
    """O PREÇO do grau 5, pago ao lançar (fora da Mana da luta; o que fica no mundo, a luta devolve ao estado: magia_mundo.volta5). Quem o jogador comanda diz a moeda;
    o robô paga com a primeira que tem, na ordem (o núcleo, os anos que não o matam, a Mana funda)"""
    m = moedas5(f); f['g5_n'] = f.get('g5_n', 0) + 1
    if m is None: x = dict(m='banco')
    elif preco: x = next((y for y in m if y['m'] == preco), m[0])
    else: x = next((y for y in m if not y.get('mata')), m[0])
    c = foco(S, f, trad_de(f, k))[0]
    _lista(f, 'g5_pagos').append(dict(feitico=k, moeda=x['m'], item=x.get('item'), anos=x.get('anos'), cat=c, r=S['r'])); conta(S, 'g5_' + x['m'])
    txt = dict(banco='o preço', nucleo=f"o núcleo {x.get('nome', '')} se desfaz", anos=f"{x.get('anos')} anos de vida", mana=f"a Mana funda (a máxima à metade por {x.get('dias', 28)} dias)")[x['m']]
    L.diz(S, f"  {f['nome']} paga o preço de {nome(k)}: {txt}")


def resolve5(S, f, k, sp, alvo, bon, c, vezes, dom, fm):
    """o feitiço de grau 5 sai (na hora). O lance rola uma vez para o retrochoque (um 1 no primeiro dado); a Dívida usa o mesmo lance contra a Firmeza"""
    t = sp['tipo']; certa = L._jura(f) == 'mao_certa'
    j = jogada(bon + _d4_lance(f, k), False, certa, um=True); conta(S, 'g5_lances'); conta(S, k + '_lances')
    if j['falha']: retro5(S, f, k, sp, c, vezes, fm); return
    if t == 'hora':                       # A HORA PARADA: os outros perdem o próximo turno (a cabeça); os inimigos, expostos até o fim da rodada seguinte; quem lançou age de novo
        L.diz(S, f"  {f['nome']} lança {nome(k)}: a hora para, e só {f['nome']} se move")
        for e in S['L'] if not sp.get('meio') else __import__('elementos_var').metade(S, f, L.de_pe(S)):      # (variedade)
            if e is f or e['estado'] != 'pe': continue
            if e['lado'] != f['lado']: e['exposto'] = max(e['exposto'], S['r'] + sp['expoe'])
            tira_turno(S, e, 'fica parado na hora', expoe=e['lado'] != f['lado'])
        f['_hora_extra'] = sp.get('mais', 0); conta(S, k + '_acertos'); _para_todos(S, f"a hora parou: só {f['nome']} se move")
        return
    if t == 'chuva':                      # A CHUVA DE BRASA: o dado em todo inimigo de três casas seguidas (o fogo escolhe), contra a Defesa sem escudo e sem arma; a ferida queima
        e0 = _inimigo(S, f, alvo, sp['alc'])
        if e0 is None: L.diz(S, f"  {f['nome']} lança {nome(k)}, mas não há em quem"); return
        x = e0['x']; L.diz(S, f"  {f['nome']} lança {nome(k)} sobre as casas {x - sp['casas']} a {x + sp['casas']}")
        for e in [o for o in L.inimigos(S, f) if abs(o['x'] - x) <= sp['casas']]:
            if f['estado'] != 'pe' or e['estado'] != 'pe': continue
            jj = jogada(bon + _d4_lance(f, k) + mira(S, f, e, True), False, certa); df = defesa(S, f, e, True)
            if e.get('licao'): df += __import__('desafeto').guarda(S, e, None, k)      # (a equipe, duelo) quem já apanhou do feitiço sabe se guardar dele
            if jj['total'] < df and not jj['crit']: L.diz(S, f"    em {e['nome']}: {L._n(jj['total'])} contra {L._n(df)}, erra"); continue
            _dom_fez(S, f, dom, jj, df); L.diz(S, f"    em {e['nome']}: {L._n(jj['total'])} contra {L._n(df)}" + (', CRÍTICO' if jj['crit'] else ''))
            vz, qm, dx, fl = _combina(S, e, sp); dano = int(_dano(S, f, e, sp['dado'], c, vezes, fm, jj['crit']) * vz)      # (a equipe, MAGIA) a brasa também pega no breu e apaga na chuva: a mesa já o dizia
            fere(S, f, e, dano, jj['crit'], k, c, qm); dano -= fere.corte if S.get('var') else 0      # (variedade)
            if dano > 0: _deixa(S, e, dx, fl, dano)
        return
    if t == 'volta':                      # O CHAMADO DE VOLTA: quem caiu nesta luta do lado dele, mesmo morto nela, volta de pé, inteiro (uma vez na vida); quem está de pé recobra
        al = [x for x in S['L'] if x['lado'] == f['lado'] and x['estado'] in ('caido', 'morto') and not x.get('voltou') and not x.get('erguido') and x is not f]
        for x in al:
            x.update(estado='pe', pv=x['pvmax'] if not sp.get('meio') else max(1, x['pvmax'] // 2), chao=False, morte=[0, 0], sangra=None, veneno=None, canaliza=None, voltou=True, _voltou_agora=True, filetes=[], perde_turno=False, atordoado=0)      # (variedade)
            x.pop('queimando', None); x['feridas'] = x['feridas'][:x.get('feridas_antes', 0)]
        de_pe = [x for x in L.de_pe(S, f['lado']) if x not in al]
        for x in de_pe: g = min(x['pvmax'] - x['pv'], int(x['pvmax'] * sp['de_pe'])); g = L._cura(S, x, g, f, 'magia', k); x['pv'] += g; S['dano_r'] -= g / x['pvmax']      # (variedade)
        conta(S, k + '_acertos'); conta(S, 'voltaram', len(al))
        txt = f"{f['nome']} chama de volta " + (', '.join(x['nome'] for x in al) if al else 'ninguém (ninguém caiu)') + f"; os de pé recobram {int(sp['de_pe'] * 100)}% do PV"
        L.diz(S, '  ' + txt); _para_todos(S, txt)
        return
    if t == 'ermo':                       # O ERMO EM ARMAS: tantos bichos do ermo, até uma categoria abaixo do foco, vêm lutar ao lado, inteiros
        n0 = len(S['L'])
        for _ in range(sp['bichos']):
            if c - sp['abaixo'] >= 0: chama(S, f, c - sp['abaixo'])
        S.setdefault('ermo5', []).extend(x['nome'] for x in S['L'][n0:]); conta(S, k + '_acertos')
        if len(S['L']) == n0: L.diz(S, f"  {f['nome']} chama o ermo em armas, e nada responde")
        return
    if t == 'divida':                     # A DÍVIDA PASSADA: contra a Firmeza; a dívida de quem lança passa ao alvo (o dano, o mau-olhado, a Conta) e zera nela
        e = _inimigo(S, f, alvo, sp['alc'])
        if e is None: L.diz(S, f"  {f['nome']} lança {nome(k)}, mas não há em quem"); return
        fz = firmeza(S, e, k); pega = j['total'] >= fz or j['crit']; d = max(sp['minimo'], (f.get('divida0') or 0) + (f.get('divida') or 0))
        L.diz(S, f"  {f['nome']} lança {nome(k)} em {e['nome']}: {L._n(j['total'])} contra a Firmeza {L._n(fz)}, " + ('PEGA' if pega else 'pega pela metade') + f" (a dívida: {d})")
        fere(S, f, e, int(e['pvmax'] * sp['por_ponto'] * d * (1 if pega else 0.5)), False, k, c)
        f['divida'] = -(f.get('divida0') or 0); e['divida'] = (e.get('divida') or 0) + d; conta(S, k + '_acertos')
        if pega and e['estado'] == 'pe' and not (S.get('var') and fere.corte and (e.get('fera') or {}).get('pb') == 'come-magia'):
            e.setdefault('est', {})['olhado'] = TM.PRAZO_SEM_FIM; e['calejo'] = e.get('calejo', 0) + 1
            if sp.get('expoe'): e['exposto'] = max(e['exposto'], S['r'] + sp['expoe'])
            L.diz(S, f"    {e['nome']} fica com o MAU-OLHADO e com a dívida")
        if e['estado'] != 'morto' and not any(m.get('fonte') == f"divida:{f['nome']}" for m in e.get('maldicoes_postas') or []):
            _lista(e, 'maldicoes_postas').append(dict(nome='a Conta', cat=c, tipo='míngua', condicao=dict(tipo='divida'), passo=1, de='feitiço', fonte=f"divida:{f['nome']}", quem=f.get('id'), sabe=0))
        return


def retro5(S, f, k, sp, c, vezes, fm):
    """o RETROCHOQUE do grau 5 (um 1 no primeiro dado): o de sempre (ao chão, 1 ação, o foco perde 1) e o feitiço pega quem lançou: a Chuva, nele e nos vizinhos; a Hora, só ele
    perde o turno; a Dívida, a dívida vira dele em dobro. O preço já foi."""
    conta(S, 'retro5'); f['chao'] = True; f['atordoado'] = max(f['atordoado'], 1)
    L.diz(S, f"  {f['nome']} lança {nome(k)}: um 1 no primeiro dado, RETROCHOQUE (vai ao chão e perde 1 ação; o preço já foi)")
    if f.get('foco') and not f.get('bicho'): _gasta(S, f, f['foco'], 1, 'foco')
    L._para(S, f, f"{f['nome']} sofreu o retrochoque de {nome(k)}", so_controlado=True)
    t = sp['tipo']
    if t == 'chuva':
        for e in [o for o in L.de_pe(S) if abs(o['x'] - f['x']) <= sp['casas']]: fere(S, f, e, _dano(S, f, e, sp['dado'], c, vezes, fm, False), False, k, c, sp.get('queima'))
    elif t == 'hora': f['atordoado'] = 0; tira_turno(S, f, 'fica parado na própria hora', expoe=False)
    elif t == 'divida': f['divida'] = (f.get('divida') or 0) + (f.get('divida0') or 0) + (f.get('divida') or 0); L.diz(S, f"    a dívida de {f['nome']} dobra")


def _robo5(S, f, inim, restam):
    """(fase 5b) o grau 5 do robô: uma vez por luta, quando cabe no turno, a Mana paga e há preço; a Hora, a Chuva e a Dívida no inimigo mais perto ao alcance; o Chamado quando
    alguém do lado caiu (ou os de pé do lado perderam mais que ROBO['volta'] do PV de todos); o Ermo, no ermo"""
    if f.get('g5_n') or restam < TM.ACOES[GRAU5] or f.get('canaliza') or f.get('bicho'): return None
    for k in f['feiticos']:
        if grau(k) < GRAU5 or pode5(S, f, k) or f.get('mana', 0) < custo(f, k) or (S.get('var') and k in G.junta('luta.selados', S, f)): continue
        if moedas5(f) is not None and all(y.get('mata') for y in moedas5(f)): continue      # o robô não paga com a vida (os anos que passam do máximo do povo)
        sp = TM.FEITICOS[k]; t = sp['tipo']
        if t in ('hora', 'chuva', 'divida'):
            e = min(inim, key=lambda e: L.dist(f, e))
            if L.dist(f, e) <= max(1, sp['alc']): return ('lanca', k, e['nome'], None, {})
        meus = [x for x in S['L'] if x['lado'] == f['lado']]
        if t == 'volta' and (any(x['estado'] in ('caido', 'morto') and not x.get('voltou') and not x.get('erguido') for x in meus if x is not f)
                             or sum(x['pvmax'] - x['pv'] for x in L.de_pe(S, f['lado'])) > TM.ROBO['volta'] * sum(x['pvmax'] for x in meus)): return ('lanca', k, f['nome'], None, {})
        if t == 'ermo' and S.get('ermo'): return ('lanca', k, None, None, {})
    return None


def moedas_diz(m):
    """o preço do grau 5 que se pode pagar agora, como se escreve na ordem (a recusa que pergunta e a linha da mesa leem daqui)"""
    return '; '.join(dict(nucleo=lambda x: f"preco=nucleo (o núcleo {x.get('nome', '')} se desfaz)", anos=lambda x: f"preco=anos ({x['anos']} anos de vida" + (': PASSA DO MÁXIMO DO POVO, morre no fim da luta)' if x.get('mata') else ')'),
                          mana=lambda x: f"preco=mana (a Mana máxima à metade por {x.get('dias', 28)} dias)")[x['m']](x) for x in m)


def _confere5(S, f, k, fl, pr):
    """(fase 5b) a ordem do grau 5, conferida antes de qualquer dado: nunca forçado, um por luta, nunca pelo Domínio; o preço (preco=nucleo|anos|mana), perguntado se há escolha"""
    pq = pode5(S, f, k)
    if pq: sys.exit(f"{f['nome']} não lança {nome(k)}: {pq}")
    if 'dominio' in fl: sys.exit('o Domínio não solta o grau 5 (o preço não se dispensa)')
    m = moedas5(f); q = _sem_acento(pr[-1]).split('=', 1)[1] if pr else None
    if m is None: return q
    diz = moedas_diz(m)
    if q is None: sys.exit(f"{nome(k)} cobra o preço fora da luta: diga qual ({diz})")
    if q not in [x['m'] for x in m]: sys.exit(f"{f['nome']} não pode pagar com \"{q}\" agora (pode: {diz})")
    return q

# ---------- beber ----------
def _pocao(f, bem):
    """(o tipo, a categoria, o id do elixir) da poção que o lutador leva: 'cura:1' (bem da carga) ou 'elixir:ID'"""
    if bem.startswith('elixir:'):
        x = next((x for x in f.get('elixires') or [] if x['id'] == bem[7:]), None)
        return (x['pocao'], x['cat'], x['id']) if x else (None, None, None)
    n, _, c = bem.partition(':')
    return (n, int(c), None) if (f.get('carga') or {}).get(bem, 0) > 0 and c.isdigit() else (None, None, None)


def pocoes(f, tipo):
    """[(categoria, bem)] das poções deste tipo que o lutador leva, da melhor para a pior"""
    out = [(int(b.partition(':')[2]), b) for b, q in (f.get('carga') or {}).items() if q > 0 and b.partition(':')[0] == tipo and b.partition(':')[2].isdigit()]
    out += [(x['cat'], 'elixir:' + x['id']) for x in f.get('elixires') or [] if x.get('pocao') == tipo]
    return sorted(out, key=lambda t: -t[0])


from tabelas_bancada import BEBER as M_BEBER, NOVAS as M_NOVAS
def nome_pocao(n, c): return f"{('o elixir de ' + n) if c > 2 else ({**{k: ('a ' if v.startswith('poção') else 'o ') + v for k, v in M_NOVAS.items()}, 'antídoto': 'o antídoto', 'cura': 'a poção de cura', 'mana': 'a poção de Mana', 'guarda': 'a poção de guarda', 'fúria': 'a poção de fúria'}.get(n, n))} {T.CATS[c]}"


def bebe(S, f, bem, alvo=None):
    """beber (1 ação): a poção sai da carga (ou o elixir some) na hora; dar de beber a um aliado colado, também. Além do que o corpo aguenta no dia (Vigor ÷ 30),
    cada poção pede Vigor contra 24 + 4 por poção a mais: falhou, não faz nada e enjoa."""
    a = L.por_nome(S, alvo) if alvo else f
    if a is None or a['lado'] != f['lado'] or a['estado'] not in ('pe', 'caido') or L.dist(f, a) > 1: a = f
    n, c, eid = _pocao(f, bem)
    if n is None: return
    if eid: f['elixires'] = [x for x in f['elixires'] if x['id'] != eid]; _lista(f, 'elixires_gastos').append(eid)
    else:
        f['carga'][bem] -= 1; gs = f.setdefault('gastou', {}); gs[bem] = gs.get(bem, 0) + 1
        if f['carga'][bem] <= 0: f['carga'].pop(bem)
    conta(S, 'pocoes'); qp = nome_pocao(n, c); quem = f"{f['nome']} bebe {qp}" if a is f else f"{f['nome']} dá de beber {qp} a {a['nome']}"
    a['doses'] = a.get('doses', 0) + 1; at = a.get('atributos') or {}; lim = T.doses_dia(at.get('Vigor', 50))
    if a['doses'] > lim:
        cd = T.ENJOO[0] + T.ENJOO[1] * (a['doses'] - lim); t = sum(L.d20x()) + sum(L.d20x()) + L.d4_de(a, 'Vigor') + T.bonus_luta(at.get('Vigor', 50))
        if t < cd: a.setdefault('est', {})['enjoo'] = True; L.diz(S, f"  {quem}: o corpo não aguenta mais hoje (Vigor {t} contra {cd}): não faz nada, e enjoa ({TM.ESTADOS['enjoo']} em tudo)".replace('-', '−')); return
        L.diz(S, f"  {a['nome']} já passou do que o corpo aguenta hoje, e aguenta mais esta (Vigor {t} contra {cd})")      # o dado que passou também vai à mesa
    if n == 'cura':
        bo = (f.get('doses_boas') or {}).get(bem); vz = bo[1] if bo and bo[0] > 0 else 1      # (a etapa 310, a parte 10) a dose do meio da fervura cura mais
        if vz != 1: bo[0] -= 1
        g = cura(S, a, TM.POCAO_CURA, c, mais=TD.DOSE_CERTA if L._vicio(f, 'dose_certa') else 0, vezes=vz, de=f, tipo='poção', k='cura'); conta(S, 'pocao_pv', g); L.diz(S, f"  {quem} (+{g}: {a['pv']}/{a['pvmax']})" + (': a cura do dia já chegou ao teto' if not g or a['pv'] < a['pvmax'] and a['curado'] >= int(a['pvmax'] * T.CURA_TETO) else ''))      # (fase 3) a dose certa: quem dá a poção, +1; (a equipe, o jogador de ofício) a poção que o teto cortou no meio também diz      # (variedade)
        if a['estado'] == 'caido': _firma(S, a)
    elif n == 'antídoto':
        ok = bool(a.get('veneno')) and a.get('veneno_cat', 0) <= c
        if S.get('var') and L._rea('doses_de', S, a): L._rea('limpa_doses', S, a); L.diz(S, f"  {quem}: o que dormia no sangue sai"); ok = ok or not a.get('veneno')      # (variedade) as doses que dormem
        if ok: a['veneno'] = None
        L.diz(S, f"  {quem}: " + ('o veneno sai' if ok else 'o veneno é forte demais para ele' if a.get('veneno') else 'não havia veneno'))
    elif n == 'mana':
        g = min(a.get('mana_max', 0) - a.get('mana', 0), TM.POCAO_MANA * (c + 1)) if a.get('mana_max') else 0
        if g: a['mana'] += g
        L.diz(S, f"  {quem} (+{g} de Mana" + (f": {mana_diz(a)})" if a.get('mana_max') else ')'))
    elif n == 'guarda':
        s = a.setdefault('est', {}); s['guarda_p'] = max(c, s.get('guarda_p') if s.get('guarda_p') is not None else -1)
        L.diz(S, f"  {quem}: conta como tendo amuleto {T.CATS[c]} até o fim da luta")
    elif n in M_BEBER: import bancada; bancada.bebeu(S, a, n, c, quem)      # (a bancada inteira) o fôlego, a cinza, o sapo, a coruja
    elif n == 'fúria':
        a.setdefault('est', {})['furia'] = [TM.ESTADOS['furia']['rodadas'], c]
        w = L.arma_de(S, a); L.diz(S, f"  {quem}: " + (f"+{TM.ESTADOS['furia']['acerto']} no acerto e {TM.ESTADOS['furia']['defesa']} na Defesa por {TM.ESTADOS['furia']['rodadas']} rodadas" if w['cat'] <= c else f"a fúria {T.CATS[c]} não alcança quem empunha {w['nome']}").replace('-', '−'))


# ---------- a luta chama no começo e no fim de cada turno, e no fim de cada rodada ----------
def comeco(S, f):
    """o começo do turno: a Mana volta (menos a de quem está com o nó), o campo se paga, o feitiço longo sai (ou se perde sem teste)"""
    if f.get('feiticos') and f.get('mana_max') and not ve(f, 'no') and L._jura(f) != 'sangue_feitico': f['mana'] = min(f['mana_max'], f['mana'] + TM.MANA_LUTA)      # (fase 3) a Jura do Sangue no Feitiço: a Mana não volta sozinha
    for k, v in list((S.get('campo') or {}).items()):
        if v['quem'] == f['nome']:
            q = __import__('elementos').sustenta(S, k) if S.get('var') else TM.SUSTENTA      # (variedade) onde a essência é puxada o chão sustenta; onde é engolida, custa mais
            if f.get('mana', 0) >= q: f['mana'] -= q      # (variedade)
            else: acaba_campo(S, k)
    c = f.get('canaliza')
    if c:
        if f['chao'] or f['atordoado'] or f.get('perde_turno') or L._agarrado(S, f): perde(S, f, 'sem teste'); return
        c['r'] -= 1
        if S.get('var') and c['r'] <= 0 and __import__('elementos').surdo(S, f['x'], True): perde(S, f, 'aqui a magia dorme'); return      # (variedade)
        if c['r'] <= 0:
            f['canaliza'] = None; L.diz(S, f"  {f['nome']} solta {dito(S, f, c['nome'], c.get('cheio'))}"); av = L.por_nome(S, c['alvo']) if c['alvo'] else None; pq = G.primeiro('luta.solta', S, f, c['nome'], av) if S.get('var') else None      # (variedade)
            if pq: L.diz(S, f"    e o feitiço não chega: {pq}")      # (variedade)
            else: resolve(S, f, c['nome'], c['alvo'], c['casa'], c['fonte'], c['forc'], c['forcado'], c.get('campo'), cheio=c.get('cheio', False)); S.get('var') and S.update(_lanca=dict(fonte=c['fonte'], forcado=bool(c['forcado']))); G.avisa('luta.lancou', S, f, c['nome'], av) if S.get('var') else None      # (variedade)
            S.pop('_lanca', None); L._fim(S)      # (variedade)
            o = S['ordens'].get(f['nome'])
            if isinstance(o, dict) and o.get('solta') and not S.get('fim'): o['solta'] = False; L._para(S, f, SEM_ORDEM.format(n=f['nome'], q=nome_c(c['nome'], c.get('cheio'))), so_controlado=True)      # (a equipe, MAGIA) o feitiço longo saiu, e não há outra ordem


def fim_turno(S, f):
    """os prazos que contam em turnos de quem os tem: preso, cego, guardado, nó, a guarda do clérigo"""
    s = f.get('est') or {}
    if sem_vida(f): f['fol'] = f['folmax']
    for k in ('preso', 'cego', 'guardado', 'no') + TF.PRAZOS:
        if s.get(k) and s[k] < TM.PRAZO_SEM_FIM:
            s[k] -= 1
            if s[k] <= 0:
                s.pop(k)
                if k == 'preso' and f['estado'] == 'pe': L.diz(S, f"  {f['nome']} se solta")
    if s.get('guarda'):
        s['guarda'][1] -= 1
        if s['guarda'][1] <= 0: s.pop('guarda')


def fecha_rodada(S):
    """o fim da rodada: a seiva cura, os prazos em rodadas andam (a fúria, o benzido do brado), o campo de quem caiu se desfaz, o chefe muda de fase"""
    for f in L.de_pe(S):
        s = f.get('est') or {}
        if s.get('seiva'):
            teto = max(0, int(f['pvmax'] * T.CURA_TETO) - f.get('curado', 0))
            g = min(f['pvmax'] - f['pv'], teto, max(1, int(f['pvmax'] * TM.ESTADOS['seiva']))); g = L._cura(S, f, g, None, 'magia', 'seiva', teto)      # (variedade)
            if g > 0: f['pv'] += g; f['curado'] = f.get('curado', 0) + g; S['dano_r'] -= g / f['pvmax']; L.diz(S, f"  {f['nome']} se refaz com a seiva (+{g}: {f['pv']}/{f['pvmax']})")
            s['seiva'] -= 1
            if s['seiva'] <= 0: s.pop('seiva')
        if s.get('benzido') and s['benzido'] < TM.PRAZO_SEM_FIM:
            s['benzido'] -= 1
            if s['benzido'] <= 0: s.pop('benzido')
        if s.get('furia'):
            s['furia'][0] -= 1
            if s['furia'][0] <= 0: s.pop('furia')
    for k, v in list((S.get('campo') or {}).items()):
        q = L.por_nome(S, v['quem'])
        if not q or q['estado'] != 'pe': acaba_campo(S, k)
    for f in L.de_pe(S):
        if f.get('de_sombra') and ((L.por_nome(S, f['de_sombra']) or {}).get('estado') != 'pe' or any(v.get('tira') for v in (S.get('campo') or {}).values())): f['estado'] = 'fugiu'; L.diz(S, f"  {f['nome']} se desfaz")
    for f in S['L']:
        if f.get('canaliza') and f['estado'] != 'pe': perde(S, f, 'sem teste')        # quem caiu (pelo sangue, pelo veneno) perde o feitiço que canalizava
        if f.get('fases') and f['estado'] == 'pe': fase(S, f)


def fecha_luta(S):
    """a luta acabou: o campo se desfaz e o feitiço que se canalizava se perde (a Mana dele já foi)"""
    for k in list(S.get('campo') or {}): (S['campo'].pop(k, None))
    for f in S['L']:
        f['canaliza'] = None; f.pop('_restam', None)


# ---------- as fases do chefe ----------
def fase(S, e):
    """o chefe cruzou o limiar do PV: ganha e perde traços, aprende feitiços, recobra Mana, dá o brado (os seus ficam benzidos) e ergue os mortos; a luta para e pergunta.
    A FASE "foge" (etapa 4b, E3 a): se ele está no ar (voa, e não está no chão, preso, agarrado nem num corredor) e o lado dele tem saída (o cenário não diz sem_saida dele),
    foge pelo ar, sem golpe livre; senão, a fase vale como fúria (perde e ganha os traços dela). No covil, quem monta a luta põe sem_saida do lado do dragão."""
    for i, fs in enumerate(e['fases'], 1):
        if e.get('fase', 0) >= i or e['estado'] != 'pe' or e['pv'] > e['pvmax'] * fs.get('abaixo', 0): continue
        e['fase'] = i
        if fs.get('foge') and L._no_ar(S, e) and S['lugar'].get('sem_saida') != e['lado']:
            e['estado'] = 'fugiu'; txt = fs.get('foge_diz') or 'foge pelo ar, ferido'
            L.diz(S, f"  ◆ {e['nome']}: {txt} ({max(e['pv'], 0)}/{e['pvmax']})"); _para_todos(S, f"{e['nome']} fugiu: {txt}"); conta(S, 'fugas')
            if e.get('lider'):
                for o in L.de_pe(S, e['lado']): L._moral(S, o, 'lider_caiu')
            L._fim(S); return
        e['tracos'] = [t for t in e.get('tracos') or [] if t not in (fs.get('perde') or [])] + [t for t in fs.get('ganha') or [] if t not in (e.get('tracos') or [])]
        if sem_vida(e): e['moral'] = 'firme'
        if fs.get('feiticos'):
            e['feiticos'] = list(dict.fromkeys(list(e.get('feiticos') or []) + list(fs['feiticos'])))
            if not e.get('mana_max'): at = e.get('atributos') or {}; e['mana_max'] = T.mana_max(at.get('Afinidade', 40), at.get('Vontade', 45), e.get('maestria', 0)); e['mana'] = 0
        if fs.get('mana') and e.get('mana_max'): e['mana'] = min(e['mana_max'], e.get('mana', 0) + fs['mana'])
        L.diz(S, f"  ◆ {e['nome']}: {fs.get('diz', 'muda')}"); _para_todos(S, f"{e['nome']} mudou: {fs.get('diz', 'muda')}"); conta(S, 'fases')
        if fs.get('brado'):
            for o in L.de_pe(S, e['lado']):
                s = o.setdefault('est', {}); s['benzido'] = max(s.get('benzido') or 0, TM.BRADO)
            L.diz(S, f"    o brado de {e['nome']}: os seus ficam benzidos por {TM.BRADO} rodadas")
        if fs.get('ergue'): ergue(S, e, int(fs['ergue']))


def ergue(S, e, n):
    """levanta até n mortos (os mais perto dele), como "sem vida", do lado de quem os ergue. O corpo que se ergue é outro lutador: o morto segue morto."""
    mortos = sorted([o for o in S['L'] if o['estado'] == 'morto' and not o.get('erguido') and not tem(o, 'imaterial') and o is not e and not (S.get('var') and L._rea('nao_ergue', S, o))], key=lambda o: L.dist(o, e))[:n]      # (variedade) o morto velado não se levanta
    for o in mortos:
        o['erguido'] = True; f = copy.deepcopy(o)
        for k in ('id', 'controla', 'lider', 'guarda', 'gastou', 'elixires_gastos', 'venenos_gastos', 'encantos_gastos', 'maldicoes_postas', 'marcas', 'dom_fez', 'erguido', 'estavel', 'moral_r', 'avisou_fol', 'avisou_mana', 'fase'):
            f.pop(k, None)
        nm = f"{o['nome']}, morto que anda"; i = 1
        while L.por_nome(S, nm): i += 1; nm = f"{o['nome']}, morto que anda ({i})"
        f.update(nome=nm, feridas=[], pv=max(1, int(f['pvmax'] * TM.ERGUE_PV)), moral='firme', papel='frente', est={}, calejo=0, canaliza=None, feiticos=[], mana=0, mana_max=0,
                 carga={}, elixires=[], encantos=[], fases=[], tracos=list(dict.fromkeys(list(f.get('tracos') or []) + ['sem vida'])), funda=None, doses=0, curado=0)
        f = L._entra(S, f, e['lado'], o['x']); f['chao'] = True
        L.diz(S, f"    {o['nome']} SE ERGUE, morto, do lado de {e['nome']}")
    if mortos: conta(S, 'erguidos', len(mortos))


# ---------- o que cada um decide ----------
def decide(S, f, o, pagou):
    """a ação de magia deste lutador agora, ou None (luta como sempre). Quem o jogador comanda só lança, bebe ou solta o encanto por ordem."""
    if f['estado'] != 'pe' or f['chao']: return None
    if f.get('controla'):
        a = o.get('acao')
        if a not in ('lancar', 'beber', 'usar', 'atirar'): return None
        if a == 'lancar' and ve(f, 'mudo'): return _larga(S, f, f"{f['nome']} está sem voz: não lança")      # (a segunda leva) a mordaça
        import bancada                                      # (a bancada inteira) o frasco
        return dict(lancar=_ordem_lancar, beber=_ordem_beber, usar=_ordem_usar, atirar=bancada.vai)[a](S, f, o)
    return escolhe(S, f)


def _da_vez(S, f):
    """a ordem de magia que está valendo, e a que está em cima dela: a do topo (nada em cima), ou o `lancar ... sempre` que segue debaixo da Arte que ainda espera o alcance (luta._viva)"""
    o = S['ordens'].get(f['nome']) or {}; a, cima = o, None
    while a.get('acao') in ('fazer', 'unica') and a.get('antes'): cima, a = a, a['antes']      # (a equipe, acertos) as que esperam em cima podem ser duas (a única e a Arte)
    return (a, cima) if a.get('acao') in ('lancar', 'beber', 'usar', 'atirar') else (o, None)


def _volta(S, f, txt=None):
    """a ordem de magia acabou (ou não pôde): volta a ordem de antes; a frase, se vier, para a luta. A Arte que espera em cima dela fica (a Mana que acabava levava a Arte, e não a seta)"""
    o, cima = _da_vez(S, f); antes = o.get('antes'); antes = None if (antes or {}).get('so_chega') else antes      # (a equipe, leitura) o passo que só levava a Arte até o alvo não é ordem de ninguém
    if cima: cima['antes'] = antes
    elif antes: S['ordens'][f['nome']] = antes
    elif o.get('acao') == 'lancar' and f.get('controla'):   # (a equipe, MAGIA) O MAGO NÃO ANDA SOZINHO: quem só tinha o feitiço por ordem segura onde está (bate em quem chega), e a luta para e pergunta
        S['ordens'][f['nome']] = dict(acao='segurar', solta=bool(f.get('canaliza')))      # (o que ainda canaliza: a pergunta vem quando o feitiço sai, no `comeco`)
        txt = txt or (None if f.get('canaliza') else SEM_ORDEM.format(n=f['nome'], q=nome_c(o['feitico'], o.get('cheio'))) + (__import__('elementos_var').lembra(o['feitico']) if S.get('var') else ''))      # (variedade)
    else: S['ordens'].pop(f['nome'], None)
    if txt: L._para(S, f, txt, so_controlado=True)


SEM_ORDEM = '{n} lançou {q} e não tem outra ordem: segura onde está'
def _larga(S, f, txt):
    """(a equipe, MAGIA) a ordem de lançar caiu (o alvo não está mais de pé, a Mana acabou, a mordaça). Com ordem debaixo dela, segue essa; sem outra, a ação que resta espera a pergunta, em vez de
    virar um passo para o inimigo; com inimigo colado, a arma da mão responde"""
    _volta(S, f, txt); o = S['ordens'].get(f['nome']) or {}
    if S.get('var') and f.get('controla') and o.get('acao') == 'lancar' and not ve(f, 'mudo'): return _ordem_lancar(S, f, o)      # (variedade) debaixo dela há outra palavra: é dela a ação que resta, e não do passo para cima do inimigo
    return ('espera',) if o.get('acao') == 'segurar' and 'solta' in o and not any(L.dist(f, e) <= 1 for e in L.inimigos(S, f)) else None


def de_longe(S, f):
    """(a equipe, MAGIA) quem luta de longe com feitiço: sabe um que fere a 4 casas ou mais, e a arma da mão é o foco (o cajado, a varinha) ou a adaga"""
    i = (f.get('arma') or {}).get('item')
    return bool(f.get('foco') and any(k in TM.FEITICOS and TM.FEITICOS[k]['tipo'] == 'dano' and TM.FEITICOS[k].get('alc', 0) >= 4 for k in f.get('feiticos') or [])
                and (i is None or i == f['foco'] or (S['itens'].get(i) or {}).get('familia') in ('adaga', 'punho')))


def exemplo(arq, nome):
    """(o jogador de magia) a ordem de exemplo do pé da tela que abre a luta: quem luta de longe com feitiço lança; os outros atacam (o mago lia "Siga com: atacar" e ia bater de cajado)"""
    import json, porta
    S = json.load(open(arq, encoding='utf-8')); f = L.por_nome(S, nome)
    return porta.ordem_simples(f) if f and de_longe(S, f) else 'atacar'


def sem_ordem(S, f):
    """(a equipe, MAGIA; luta._decide) o mago que o jogador comanda e que ainda não recebeu ordem nenhuma não vai para cima: segura, e a luta para uma vez para perguntar"""
    if f['nome'] in S['ordens'] or not de_longe(S, f): return
    S['ordens'][f['nome']] = dict(acao='segurar'); L._para(S, f, f"{f['nome']} luta de longe e está sem ordem: segura onde está", so_controlado=True)


def _vai(S, f, x):
    """anda na direção da casa x (para pôr o alvo ao alcance), se pode"""
    if L._nao_anda(S, f) or x == f['x']: return ('espera',)
    dx = 1 if x > f['x'] else -1
    return ('anda', dx, False, None) if L._livre(S, f, f['x'] + dx, True) else ('espera',)


def _guardou(f, r, fonte=None): return f"{r}: {f['nome']} guarda {'a Mana' if fonte is None else 'o encanto'}"
def _ordem_lancar(S, f, o, fonte=None):
    """a ordem de lançar na vez dele: espera, anda até o alcance, lança ou larga. (a equipe, MAGIA) A cena pode ter mudado entre a ordem e a vez (quem a vinha ia puxar já chegou, o sangue já parou): o
    feitiço que não faria mais nada não sai, a Mana fica, e a luta pergunta"""
    k = o['feitico']; ch = bool(o.get('cheio')); sp = ficha(k, ch); t = sp['tipo']
    if (T.ACOES if ch else _ac(k)) > f.get('_restam', 0): return ('espera',)           # não cabe no que sobrou do turno: espera o próximo
    if fonte is None and f['mana'] < custo_ja(S, f, k, ch) and not o.get('osso') and not (o.get('dominio') and dominio_pronto(S, f)) and not (f.get('uni_rubro') and unica_luta.rubro(f)):
        return _larga(S, f, f"{f['nome']} não tem Mana para {nome_c(k, ch)} ({f['mana']} de {custo_ja(S, f, k, ch)}): lançar no osso custa PV{S.get('var') and __import__('elementos_var').osso_diz(k) or ''} (a ordem: lancar {nome_c(k, ch)} osso)" + (f"; {nome(k)}, sem o cheio, custa {custo_ja(S, f, k)}" if ch and f['mana'] >= custo_ja(S, f, k) else ''))
    alvo = o.get('alvo'); casa = o.get('casa')
    if t == 'desfaz' and not desfaria(S, f, k, L.por_nome(S, alvo) if alvo else None): return _larga(S, f, f"não há mais o que desfazer{' em ' + alvo if alvo else ''}: {f['nome']} guarda a Mana")      # (a equipe, MAGIA) o que prendia já se soltou
    if alvo:
        e = L.por_nome(S, alvo)
        if e is None or e['estado'] not in ('pe', 'caido') or (e['estado'] == 'caido' and t not in ('cura', 'amparo')):
            return _larga(S, f, f"o alvo de {f['nome']} ({alvo}) não está mais de pé")
        if (r := a_toa(S, f, k, e, o.get('campo'), ch)): return _larga(S, f, _guardou(f, r, fonte))
        if L.dist(f, e) > max(_ate(S, k, sp['alc']), 1): return _vai(S, f, e['x'])      # (variedade)
    elif casa is not None and t != 'salto':
        if abs(casa - f['x']) > _ate(S, k, sp['alc']): return _vai(S, f, casa)      # (variedade)
    elif t in HOSTIS:
        al = L.inimigos(S, f)
        if not al: return None
        r = {x['nome']: a_toa(S, f, k, x, None, ch) for x in al}; al = [x for x in al if not r[x['nome']]] or al      # (a equipe, MAGIA) sem alvo dito: o mais perto em quem o feitiço faria alguma coisa
        e = min(al, key=lambda x: L.dist(f, x))
        if r[e['nome']]: return _larga(S, f, _guardou(f, r[e['nome']], fonte))
        if L.dist(f, e) > max(_ate(S, k, sp['alc']), 1): return _vai(S, f, e['x'])      # (variedade)
        alvo = e['nome']
    elif (r := a_toa(S, f, k, None, o.get('campo'), ch)): return _larga(S, f, _guardou(f, r, fonte))
    return ('lanca', k, alvo, casa, dict(fonte=fonte, osso=o.get('osso'), campo=o.get('campo'), ordem=True, dominio=o.get('dominio') and fonte is None, preco=o.get('preco'), **({'cheio': True} if ch else {})))


def _ordem_beber(S, f, o):
    bem = o['bem']
    if ':' not in bem or (bem.startswith('elixir:') and _pocao(f, bem)[0] is None) or (not bem.startswith('elixir:') and _pocao(f, bem)[0] is None):
        ps = pocoes(f, bem.partition(':')[0] if not bem.startswith('elixir:') else '')
        if not ps: _volta(S, f, f"{f['nome']} não tem mais {bem.partition(':')[0]} para beber"); return None
        bem = ps[0][1]
    if o.get('alvo'):
        a = L.por_nome(S, o['alvo'])
        if a is None or a['estado'] not in ('pe', 'caido'): _volta(S, f, f"{o['alvo']} não está mais na luta para beber"); return None
        if L.dist(f, a) > 1: return _vai(S, f, a['x'])
    return ('bebe', bem, o.get('alvo'), dict(ordem=True))


def _ordem_usar(S, f, o):
    i = o['encanto']; e = (f.get('encantos') or [])[i] if i < len(f.get('encantos') or []) else None
    if e is None or not e['carregado'] or e['dorme']: _volta(S, f, f"o encanto de {f['nome']} não está pronto (já saiu nesta luta, ou a peça dorme)"); return None
    return _ordem_lancar(S, f, dict(o, feitico=e['feitico']), fonte=i)


def _fim_da_ordem(S, f):
    o = _da_vez(S, f)[0]
    if o.get('acao') in ('lancar', 'beber', 'usar', 'atirar') and not o.get('sempre'): _volta(S, f)
    elif o.get('sempre') and f.get('mana', 0) < custo_ja(S, f, o['feitico'], o.get('cheio')):
        _volta(S, f, f"{f['nome']} ficou sem Mana para seguir lançando {nome_c(o['feitico'], o.get('cheio'))} ({f.get('mana', 0)} de {custo(f, o['feitico'], o.get('cheio'))})")


def faz(S, f, ac):
    """a ação de magia (o luta._turno chama): lançar, soltar o encanto ou beber"""
    if ac[0] == 'bebe': bebe(S, f, ac[1], ac[2]); x = ac[3]
    elif ac[0] == 'atira': import bancada; bancada.atira(S, f, ac[1], ac[2], ac[3].get('alvo')); x = ac[3]      # (a bancada inteira) o frasco
    else:
        x = ac[4]; dm = x.get('dominio') or (not x.get('ordem') and x.get('fonte') is None and 2 <= T.FEITICOS[ac[1]]['grau'] < GRAU5 and dominio_pronto(S, f))      # (fase 1b) o robô solta o Domínio no primeiro feitiço de grau 2 ou mais (o grau 5, não: fase 5b)
        lanca(S, f, ac[1], ac[2], ac[3], fonte=x.get('fonte'), osso=x.get('osso'), campo=x.get('campo'), dominio=dm, preco=x.get('preco'), cheio=x.get('cheio', False))
    if x.get('ordem'): _fim_da_ordem(S, f)


# ---------- O ROBÔ: quem o jogador não comanda ----------
def escolhe(S, f):
    """A REGRA CURTA de quem o jogador não comanda (gente, povo ou bicho que lança, bebe ou solta um encanto). Devolve a ação, ou None (luta como sempre).
    A peça encantada, quando vale; a poção de cura abaixo de metade do PV; cura quem está abaixo de metade; protege, benze e guarda; prende quem ainda vem chegando;
    a área só onde há dois inimigos ou mais e nenhum amigo; o resto, o maior dano que a Mana paga. Quem só fere de longe e não tem o que lançar espera a Mana voltar.
    O bicho que lança, lança enquanto não alcança o inimigo neste turno; ao alcance, usa o corpo (o instinto)."""
    inim = L.inimigos(S, f); restam = f.get('_restam', 0)
    if S.get('var') and (S.get('el') or {}).get('parede'): inim = __import__('elementos_var').deste_lado(S, f, inim)      # (variedade) a parede no meio: a palavra não a atravessa
    if not inim or restam <= 0: return None
    perto = min(inim, key=lambda e: L.dist(f, e)); d = L.dist(f, perto)
    nao = set(G.junta('luta.selados', S, f)) if S.get('var') else set()      # (variedade) o selado e o arrancado saem da escolha: sobra outro feitiço, ou a arma
    if not ve(f, 'mudo') and any(grau(k) >= GRAU5 for k in f.get('feiticos') or [] if k not in nao):      # (fase 5b) o grau 5, quando cabe (uma vez por luta)
        r = _robo5(S, f, inim, restam)
        if r: return r
    for i, e in enumerate(f.get('encantos') or []):                     # a peça encantada (uma vez por luta)
        if e['carregado'] and not e['dorme'] and _ac(e['feitico']) <= restam and e['feitico'] not in nao:
            r = _encanto_robo(S, f, e['feitico'], perto, d, i)
            if r: return r
    r = _bebe_robo(S, f)
    if r: return r
    if f.get('carga'): import bancada; r = bancada.robo(S, f)      # (a bancada inteira) o frasco
    if r: return r
    sabe = [] if ve(f, 'mudo') else [k for k in f.get('feiticos') or [] if k not in nao]
    if not sabe: return None
    if f.get('bicho') and d <= L._passo(S, f) * T.ACOES and not L._nao_anda(S, f): return None      # o bicho que lança, lança enquanto não alcança; ao alcance, usa o corpo
    mana = f.get('mana', 0) + (unica_luta.sangue_vale(f) if f.get('uni_rubro') else 0); pode = lambda k: k in sabe and TM.FEITICOS[k]['tipo'] != 'rito' and grau(k) < GRAU5 and mana >= custo_ja(S, f, k) and _ac(k) <= restam
    for k in ORDEM_ROBO:
        if k == '*dano':
            al = [e for e in inim if L.dist(f, e) <= _ate(S, None, 8)]      # (variedade)
            if not al: continue
            e = min(al, key=lambda e: e['pv'] / e['pvmax'])
            for i, n in (__import__('elementos').fila(S, f, e, DANO_ROBO) if S.get('var') else enumerate(DANO_ROBO)):      # (variedade) quem sabe ler o chão troca de feitiço
                if _b(n) in DANO_CENA and i < len(DANO_ROBO) - len(DANO_CENA) and pode(n) and not _na_cena(S, f, e, n): continue
                if not pode(n) or L.dist(f, e) > _ate(S, n, TM.FEITICOS[n]['alc']) or (_b(n) == 'raio' and d <= 1) or (_b(n) == 'castigo' and not maldito(S, e)) or (_b(n) == 'juízo' and not (maldito(S, e) or sem_vida(e))): continue      # (variedade)
                return ('lanca', n, e['nome'], None, {})
            continue
        if pode(k):
            r = _alvo_robo(S, f, k, inim, perto, d)
            if r: return r
    if any(k in sabe for k in DANO_LONGE) and d > 1 and (any(L.dist(f, e) <= _ate(S, None, 8) for e in inim) or mana < 2): return ('espera',)       # sem o que lançar: espera a Mana voltar      # (variedade)
    return None


def _na_cena(S, f, e, k):
    """(a equipe, MAGIA) a cena do segundo feitiço que fere: a faísca, no breu ou com outro inimigo colado no alvo; o granizo, no molhado ou quando a mira está ruim; a unha da noite, no escuro"""
    if _b(k) == 'faísca': return not _molhado(S, e) and bool(ve(e, 'untado') or len(_alvos(S, f, e, TM.FEITICOS[k])) > 1)
    if _b(k) == 'granizo': return _molhado(S, e) and not e.get('preso') or mira(S, f, e, False, True) - mira(S, f, e, False) >= 4
    return 'escuro' in S['tempo']


def _encanto_robo(S, f, k, perto, d, i):
    """quando a peça encantada vale a pena: prender quem vem chegando sem arma de tiro; ferir de 2 casas para lá; o escudo de perto; a área na casa do mais perto"""
    sp = TM.FEITICOS[k]; t = sp['tipo']; x = dict(fonte=i)
    if t == 'poe' and sp['poe'] == 'preso' and 2 <= d <= sp['alc'] and not L.arma_de(S, perto)['distancia']: return ('lanca', k, perto['nome'], None, x)
    if t in ('dano', 'poe', 'medo', 'empurra') and not (t == 'poe' and sp['poe'] in ('preso', 'mudo')) and not sp.get('so_maldito') and 2 <= d <= sp['alc']: return ('lanca', k, perto['nome'], None, x)
    if t == 'area' and 2 <= d <= sp['alc']: return ('lanca', k, None, perto['x'], x)
    if t == 'escudo' and d <= 3 and not ve(f, sp.get('poe', 'guardado')): return ('lanca', k, f['nome'], None, x)
    if t in ('bencao', 'seiva') and d <= 2 and not ve(f, 'benzido' if t == 'bencao' else 'seiva'): return ('lanca', k, f['nome'], None, x)
    if t == 'cura' and f['pv'] < f['pvmax'] * TM.ROBO['cura']: return ('lanca', k, f['nome'], None, x)
    if t == 'guarda' and any(e.get('feiticos') for e in L.inimigos(S, f)): return ('lanca', k, None, None, x)
    if t == 'campo' and sp.get('tira') in S['tempo'] and not tem(f, 'noturno'): return ('lanca', k, None, None, x)
    return None


def _bebe_robo(S, f):
    """a poção de quem o jogador não comanda: a cura abaixo de metade do PV; a Mana quando não paga nem o mais barato; o antídoto quando o veneno pesa;
    a guarda contra quem lança; a fúria no corpo a corpo. Nunca além do que o corpo aguenta no dia."""
    if f.get('doses', 0) >= T.doses_dia((f.get('atributos') or {}).get('Vigor', 50)): return None
    if not f.get('carga') and not f.get('elixires'): return None
    if f['pv'] < f['pvmax'] * TM.ROBO['bebe'] and f.get('curado', 0) < int(f['pvmax'] * T.CURA_TETO):
        ps = pocoes(f, 'cura')
        if ps: return ('bebe', ps[0][1], None, {})
    if f.get('feiticos') and f.get('mana_max') and f.get('mana', 0) < min(custo_ja(S, f, k) for k in f['feiticos']):
        ps = pocoes(f, 'mana')
        if ps: return ('bebe', ps[0][1], None, {})
    if f.get('veneno') and f['veneno'][0] * f['veneno'][1] >= f['pvmax'] * TM.ROBO['antidoto']:
        ps = [p for p in pocoes(f, 'antídoto') if p[0] >= f.get('veneno_cat', 0)]
        if ps: return ('bebe', ps[0][1], None, {})
    g, _ = guarda(S, f)
    if any(e.get('feiticos') for e in L.inimigos(S, f)) and not ve(f, 'guarda_p'):
        ps = [p for p in pocoes(f, 'guarda') if T.MULT[p[0]] > g]
        if ps: return ('bebe', ps[0][1], None, {})
    if not ve(f, 'furia') and any(L.dist(f, e) <= 1 for e in L.inimigos(S, f)):
        ps = [p for p in pocoes(f, 'fúria') if p[0] >= L.arma_de(S, f)['cat']]
        if ps: return ('bebe', ps[0][1], None, {})
    return None


def _alvo_robo(S, f, k, inim, perto, d):
    """o alvo da regra curta para o feitiço k, ou None (não vale lançar k agora)"""
    sp = TM.FEITICOS[k]; t = sp['tipo']; meus = L.de_pe(S, f['lado']); cal = TM.ROBO['calejo']; ao = lambda e: L.dist(f, e) <= max(_ate(S, k, sp['alc']), 1)      # (variedade)
    if t == 'cura':
        al = [x for x in meus if ao(x) and x['pv'] < x['pvmax'] * TM.ROBO['cura'] and x.get('curado', 0) < int(x['pvmax'] * T.CURA_TETO)]
        if sp.get('area') and len([x for x in meus if ao(x) and x['pv'] < x['pvmax'] * TM.ROBO['seiva']]) < 2: return None      # (a segunda leva) a roda só vale para dois ou mais
        return ('lanca', k, min(al, key=lambda x: x['pv'] / x['pvmax'])['nome'], None, {}) if al else None
    if t == 'amparo':
        al = [x for x in S['L'] if x['lado'] == f['lado'] and x['estado'] == 'caido' and ao(x) and max(x['morte']) < 3]
        al += [x for x in meus if ao(x) and ((x.get('sangra') and x['sangra'][0] * x['sangra'][1] >= x['pvmax'] * TM.ROBO['antidoto']) or (x.get('veneno') and x['veneno'][0] * x['veneno'][1] >= x['pvmax'] * TM.ROBO['antidoto']))]
        return ('lanca', k, al[0]['nome'], None, {}) if al else None
    if t == 'escudo' and (sp.get('poe') or sp.get('area')):                     # (a segunda leva) a arma acesa, na de quem está colado; a casca, em quem apanha; a muralha e o círculo, com dois ou mais por perto
        q = sp.get('poe', 'guardado'); colado = lambda x: any(L.dist(x, e) <= 1 for e in inim)
        if sp.get('area'): return ('lanca', k, None, None, {}) if sum(1 for x in meus if L.dist(f, x) <= sp['area'] and not ve(x, q)) >= 2 and (grau(k) >= 4 or any(L.dist(x, e) <= 2 for x in meus for e in inim)) else None
        al = [x for x in meus if ao(x) and not ve(x, q) and (not L.arma_de(S, x)['distancia'] and not x.get('foco') if q == 'acesa' else True) and (colado(x) or (x is f and d <= 4 and q == 'casca'))]
        return ('lanca', k, max(al, key=lambda x: (x['pvmax'], x['nome']))['nome'], None, {}) if al else None
    if t == 'salto': return ('lanca', k, None, None, {}) if d <= 1 and f.get('mana', 0) >= custo(f, k) + 2 and not L._agarrado(S, f) and any(_cabe(S, f, f['x'] + s * sp['casas']) for s in (-1, 1)) else None
    if t == 'desfaz':
        a = next((x for x in meus if ao(x) and any(ve(x, q) for q in ('no', 'olhado', 'mudo'))), None)
        if a: return ('lanca', k, a['nome'], None, {})
        e = next((x for x in inim if ao(x) and x.get('calejo', 0) < cal and any(ve(x, q) for q in ('guarda', 'seiva', 'acesa'))), None)
        return ('lanca', k, e['nome'], None, {}) if e else None
    if t == 'empurra':
        c = [e for e in inim if ao(e) and e.get('calejo', 0) < cal and (not sp.get('so_maldito') or maldito(S, e) or sem_vida(e))]
        if sp['casas'] > 0: c = [e for e in c if (L.dist(f, e) <= 2 if sp.get('sem_livre') else L.dist(f, e) == 2) and not L.arma_de(S, e)['distancia'] and not e.get('feiticos')]
        else: c = [e for e in c if L.dist(f, e) >= 3 and (L.arma_de(S, e)['distancia'] or e.get('feiticos')) and any(not L.arma_de(S, x)['distancia'] and not x.get('foco') for x in meus)]
        return ('lanca', k, min(c, key=lambda e: L.dist(f, e))['nome'], None, {}) if c else None
    if t == 'escudo':                                       # (fase 5b, R4) o escudo em si quando algum inimigo o alcança no turno dele: o que lança, o que atira, ou o que está a 4 casas
        if not ve(f, 'guardado') and any(e.get('feiticos') or L.arma_de(S, e)['distancia'] or L.dist(f, e) <= TM.ROBO['escudo'] for e in inim): return ('lanca', k, f['nome'], None, {})
        al = [x for x in meus if x is not f and ao(x) and not ve(x, 'guardado') and any(L.dist(x, e) <= 1 for e in inim)]
        return ('lanca', k, max(al, key=lambda x: sum(1 for e in inim if L.dist(x, e) <= 1))['nome'], None, {}) if al else None
    if t == 'guarda':
        c = foco(S, f, trad_de(f, k))[0]; casa = [x for x in meus if x['x'] == f['x']]
        if any(e.get('feiticos') for e in inim) and sum(1 for x in casa if guarda(S, x)[0] < T.MULT[c] and not ve(x, 'guarda')) >= TM.ROBO['guarda']: return ('lanca', k, None, None, {})
        return None
    if t == 'bencao':                                       # (fase 5b) a bênção em área: quando dois ou mais ao alcance (quem lança conta) estão sem ela
        return ('lanca', k, f['nome'], None, {}) if sum(1 for x in meus if L.dist(f, x) <= sp['alc'] and not ve(x, 'benzido')) >= TM.ROBO['bencao'] else None
    if t == 'poe':
        q = sp['poe']; c = [e for e in inim if ao(e) and not ve(e, q) and e.get('calejo', 0) < cal and not (q == 'preso' and e.get('feiticos'))]      # (fase 5b, R1) não prende quem lança: o preso lança igual
        if q in ('no', 'mudo'): c = [e for e in c if e.get('feiticos')]
        if q == 'mudo': c = [e for e in c if e.get('canaliza') or not any(grau(x) in TM.LONGO and TM.FEITICOS[x]['tipo'] != 'rito' for x in e['feiticos'])]      # quem tem feitiço longo: espera ele canalizar
        if q == 'sono': c = [e for e in c if L._pode_perder(e) and not L._chefe(e) and not sem_vida(e) and e.get('firme_cabeca', 0) <= 0 and len(inim) > 1]
        if q == 'cego': c = [e for e in c if L.dist(f, e) <= 2 or L.arma_de(S, e)['distancia'] or e.get('feiticos')]
        if q == 'untado': c = [e for e in c if L.dist(f, e) >= 2 and any(TM.FEITICOS[x].get('elem') == 'fogo' and (grau(x) >= 2 or len(inim) == 1) for x in f.get('feiticos') or [])]      # (a equipe) com a faísca só, em grupo, duas setas valem mais do que o breu e ela
        if q == 'preso': c = [e for e in c if L.dist(f, e) >= 2 and not L.arma_de(S, e)['distancia'] and not e['preso'] and not any(L.dist(o, e) <= max(1, L.arma_de(S, e)['alcance']) for o in meus)]
        return ('lanca', k, min(c, key=lambda e: L.dist(f, e))['nome'], None, {}) if c else None
    if t == 'medo':
        c = [e for e in inim if ao(e) and e.get('moral') != 'firme' and e.get('calejo', 0) < cal and not e.get('controla') and (e.get('bicho') or not sp.get('so_bicho'))]
        return ('lanca', k, min(c, key=lambda e: L.dist(f, e))['nome'], None, {}) if c else None
    if t == 'area':
        casas = {}
        for e in inim:
            if abs(e['x'] - f['x']) <= sp['alc'] and e['x'] != f['x']: casas.setdefault(e['x'], []).append(e)
        ld = sp.get('lado', 0)
        if ld: casas = {x: [e for e in inim if abs(e['x'] - x) <= ld] for x in casas if x != f['x']}      # (a segunda leva) a área larga conta as casas do lado
        boas = {x: v for x, v in casas.items() if len(v) >= 2 and (sp.get('poupa') or not any(abs(o['x'] - x) <= ld for o in meus))}
        if sp.get('so_maldito'): boas = {x: w for x, v in casas.items() if (w := [e for e in v if maldito(S, e) or sem_vida(e)])}
        return ('lanca', k, None, max(boas, key=lambda x: len(boas[x])), {}) if boas else None
    if t == 'seiva':
        al = [x for x in meus if ao(x) and x['pv'] < x['pvmax'] * TM.ROBO['seiva'] and not ve(x, 'seiva')]
        return ('lanca', k, min(al, key=lambda x: x['pv'] / x['pvmax'])['nome'], None, {}) if al else None
    if t == 'campo':
        if sp.get('tira') and sp['tira'] in S['tempo'] and k not in (S.get('campo') or {}) and not all(tem(x, 'noturno') for x in meus): return ('lanca', k, None, None, {})
        if 'escuro' in (sp.get('poe_campo') or ()): return ('lanca', k, None, None, {}) if 'escuro' not in S['tempo'] and all(x is f or tem(x, 'noturno') or tem(x, 'vê no escuro') for x in meus) else None      # (a segunda leva) a sombra, só de quem vê nela
        if 'chuva' in (sp.get('poe_campo') or ()): return ('lanca', k, None, None, {}) if 'chuva' not in S['tempo'] and sum(1 for e in inim if L.arma_de(S, e)['distancia'] or e.get('feiticos')) > sum(1 for x in meus if L.arma_de(S, x)['distancia'] or x.get('feiticos')) else None
        if 'lama' in (sp.get('poe_campo') or ()) and k not in (S.get('campo') or {}) and 'lama' not in S['tempo']:      # (fase 5b, R3) a lama contra quem vem a pé, de 2 casas para lá
            if any(not L.arma_de(S, e)['distancia'] and not e.get('feiticos') and L.dist(f, e) >= TM.ROBO['nevoa'] for e in inim): return ('lanca', k, None, None, dict(campo='lama'))
        return None
    if t == 'chamar':                                       # (fase 5b, R5) chama quando não tem mais gente que o outro lado (era: menos)
        if sp.get('velho'): return ('lanca', k, None, None, {}) if S.get('ermo') and d > 1 and not velho_veio(S) else None      # (a equipe, MAGIA)
        if sp.get('especie'): return ('lanca', k, None, None, {}) if d > 1 and not any(x.get('de_sombra') == f['nome'] for x in meus) else None      # (a segunda leva) o cão de sombra: um de cada vez
        return ('lanca', k, None, None, {}) if S.get('ermo') and len(meus) <= len(inim) and d > 1 else None
    return None


# ---------- a ordem (luta.ordem chama): conferida inteira antes de qualquer dado ----------
PALAVRAS = ('em', 'casa')
FLAGS = ('sempre', 'osso', 'neblina', 'lama', 'dominio')
FLAGS_CHEIO = TF.CHEIO_PALAVRAS      # (a equipe, MAGIA) o feitiço cheio: a palavra vem logo depois do nome, ou no fim


def _confere_cheio(S, f, k, o, fl):
    """(a equipe, MAGIA) a ordem do feitiço CHEIO, conferida antes de qualquer dado: o que não tem cheio, o que o Domínio já solta, e o que não ganharia nada nesta luta"""
    c = cheio_de(k); tem_ = [nome(x) for x in f.get('feiticos') or [] if x in TM.FEITICOS and cheio_de(x)]; sp = TM.FEITICOS[k]; n = nome_c(k, bool(c))
    if not c: sys.exit(f"{nome(k)} só tem o curto: `lancar {nome(k)} ...`, sem a palavra" + (f" (dos seus, têm o cheio: {', '.join(tem_)})" if tem_ else ''))
    if 'dominio' in fl: sys.exit('o Domínio solta o feitiço curto: ou um, ou o outro')
    meus = [x for x in L.de_pe(S, f['lado']) if x is not f]; ini = L.inimigos(S, f)
    if _b(k) in ('escudo', 'bola-de-fogo') and not meus: sys.exit(f"{n} não muda nada aqui: não há outro dos seus de pé. Sem a palavra, custa {custo(f, k)} de Mana")
    if _b(k) in ('medo', 'afugentar', 'lança-de-fogo') and len(ini) < 2: sys.exit(f"{n} não muda nada aqui: há um inimigo só. Sem a palavra, custa {custo(f, k)} de Mana")
    if _b(k) == 'espinho' and o.get('alvo') and sem_vida(L.por_nome(S, o['alvo'])): sys.exit(f"{n} não muda nada em {o['alvo']}: o veneno não pega em quem não tem vida")
    o['cheio'] = True


def _acha_pocao(f, cab):
    """(a equipe, MAGIA) a poção como se diz: "cura", "cura:1", "poção de cura", "pocao de cura Incomum", "elixir de cura". Devolve o bem que a ordem guarda ("cura" serve a melhor que ele leva)"""
    if len(cab) == 1 and (':' in cab[0] or pocoes(f, cab[0])): return cab[0]
    pal = [T.chave_nome(x) for x in cab]; cat = next((i for i, c in enumerate(T.CATS) if pal and pal[-1] in (T.chave_nome(c), T.chave_nome(c)[:-1] + 'a')), None)
    pal = pal[:-1] if cat is not None else pal
    while pal and pal[0] in ('a', 'o', 'uma', 'um', 'pocao', 'elixir', 'de', 'do', 'da'): pal = pal[1:]
    n = next((t for t in {b.partition(':')[0]: 1 for b in f.get('carga') or {}} | {x.get('pocao'): 1 for x in f.get('elixires') or []} if t and T.chave_nome(t) == ' '.join(pal)), None)
    if n is None: return ' '.join(cab)
    return n if cat is None else next((b for c, b in pocoes(f, n) if c == cat), f'{n}:{cat}')


def ordem(S, f, acao, pal):
    """a ordem de magia de quem o jogador comanda, conferida: o feitiço que ele sabe (e que se lança na luta), o alvo de pé, a casa ao alcance; a poção que leva; o encanto carregado"""
    antes = S['ordens'].get(f['nome']); antes = antes.get('antes') if antes and antes.get('acao') in ('lancar', 'beber', 'usar', 'atirar') else antes
    o = dict(acao=acao, antes=antes); fl = []
    pr = [x for x in pal if _sem_acento(x).startswith('preco=')]; pal = [x for x in pal if x not in pr]      # (fase 5b) o preço do grau 5: preco=nucleo|anos|mana
    k = None; n = 0; eh = lambda x: 'cheio' if T.chave_nome(x) in FLAGS_CHEIO else _sem_acento(x) if _sem_acento(x) in FLAGS else None      # (a equipe, MAGIA) "domínio" com acento também
    if acao == 'lancar': k, n = T.acha_feitico(pal, f.get('feiticos') or ()); k, n = (None, 0) if k and T.FEITICOS[k].get('var') and k not in (f.get('feiticos') or ()) else (k, n)      # (variedade) o que ele não sabe, e só a etapa trouxe, não tem nome      # (a equipe, MAGIA) o nome do feitiço primeiro, inteiro: "cura em roda" não se corta no "em"
    cab, pal = pal[:n], pal[n:]
    alguem = lambda: any(' '.join(['em'] + T.chave_nome(x['nome']).split()) == T.chave_nome(' '.join(pal[-len(x['nome'].split()) - 1:])) for x in S['L'])      # (a equipe, MAGIA) o "elemental de lama" não perde o fim do nome
    while pal and eh(pal[-1]) and not alguem(): fl.append(eh(pal.pop()))
    while n and pal and eh(pal[0]): fl.append(eh(pal.pop(0)))
    corte = next((i for i, x in enumerate(pal) if x in PALAVRAS), len(pal)); cab, resto = cab + pal[:corte], pal[corte:]
    if k and cab[n:]:                                        # (a equipe, MAGIA) "lancar seta goblin 1": sem o "em", o que sobra é o nome de alguém, ou nada
        if resto or not any(T.chave_nome(x['nome']) == T.chave_nome(' '.join(cab[n:])) for x in S['L'] if x['estado'] in ('pe', 'caido')): sys.exit(f'não entendi "{" ".join(cab[n:])}" depois de {nome(k)}: diga em quem (`lancar {k} em NOME`), ou a casa (`casa N`)')
        cab, resto = cab[:n], ['em'] + cab[n:]
    if resto:
        if resto[0] == 'casa':
            if len(resto) != 2 or not resto[1].lstrip('-').isdigit(): sys.exit(f'"casa" pede o número da casa (veio "{" ".join(resto)}")')
            o['casa'] = int(resto[1])
        else:
            nm = ' '.join(resto[1:]); e = next((x for x in S['L'] if T.chave_nome(x['nome']) == T.chave_nome(nm) and x['estado'] in (('pe', 'caido', 'morto') if k and TM.FEITICOS[k]['tipo'] == 'volta' else ('pe', 'caido'))), None)      # (a equipe, MAGIA) o Chamado de Volta alcança até o morto
            if not nm or e is None: sys.exit(f'em quem? Na luta: {", ".join(x["nome"] for x in L.de_pe(S))}')
            o['alvo'] = e['nome']
    if acao == 'lancar':
        if not cab: sys.exit(f'lançar o quê? {f["nome"]} sabe: {", ".join(f.get("feiticos") or []) or "nenhum feitiço"}')
        if k is None: sys.exit(f'feitiço desconhecido: "{" ".join(cab)}"{T.quis_dizer(" ".join(cab))}. {f["nome"]} sabe: {", ".join(nome(x) for x in f.get("feiticos") or []) or "nenhum feitiço"}')
        if k in T.TRUQUES: sys.exit(f'{nome(k)} é truque da casa: só fora da luta (`magia_mundo.py lancar {k}`)')      # (a etapa do Dia 310) a luta não os leva
        if k not in (f.get('feiticos') or []): sys.exit(f'{f["nome"]} não sabe {nome(k)} (sabe: {", ".join(f.get("feiticos") or []) or "nenhum feitiço"})')
        _confere_feitico(S, f, k, o, fl)
        if grau(k) >= GRAU5: o['preco'] = _confere5(S, f, k, fl, pr)
        if pr and grau(k) < GRAU5: sys.exit(f'o preço (preco=) é só do feitiço de grau 5; {nome(k)} é de grau {grau(k)}')      # (o conserto) o grau 5 com preço dito era recusado sempre
        if 'dominio' in fl and not dominio_pronto(S, f): sys.exit(f'{f["nome"]} não tem o Domínio pronto (o foco com ele, inteiro, uma vez por luta)')
        o.update(feitico=k, sempre='sempre' in fl, osso='osso' in fl, campo=next((x for x in fl if x in ('neblina', 'lama')), None), dominio='dominio' in fl)
        if 'cheio' in fl: _confere_cheio(S, f, k, o, fl)
    elif 'cheio' in fl: sys.exit('cheio é só do feitiço que você lança (`lancar seta cheia em NOME`): a poção, o frasco e a peça encantada têm um tamanho só')      # (a equipe, MAGIA)
    elif acao == 'atirar': import bancada; bancada.le_ordem(S, f, cab, o)      # (a bancada inteira) o frasco
    elif acao == 'beber':
        if not cab: sys.exit(f'beber o quê? {f["nome"]} leva: {", ".join(_leva(f)) or "nenhuma poção"}')
        import bancada; b = _acha_pocao(f, bancada.o_gole(f, cab)); n = b.partition(':')[0]      # (a bancada inteira; a equipe, MAGIA) a poção como se fala: "poção de fôlego", "folego", "elixir de cura"
        if n in TM.NAO_SE_BEBE: sys.exit(f'{TM.NAO_SE_BEBE[n]}')
        if not pocoes(f, n) or (':' in b and _pocao(f, b)[0] is None): sys.exit(f'{f["nome"]} não leva "{b}" (leva: {", ".join(_leva(f)) or "nenhuma poção"})')
        if o.get('alvo') and L.por_nome(S, o['alvo'])['lado'] != f['lado']: sys.exit('dar de beber, só a quem é do seu lado')
        o['bem'] = b
    else:
        es = [(i, e) for i, e in enumerate(f.get('encantos') or []) if e['carregado'] and not e['dorme']]
        import bancada; cab = bancada.o_encanto(es, cab)      # (a bancada inteira) a pedra como se fala: "a pedra de seta", "pedra seta"
        if cab: es = [(i, e) for i, e in es if _sem_acento(' '.join(cab)) in _sem_acento(e['nome']) or _sem_acento(' '.join(cab)) in ('arma', 'escudo', 'armadura') and _sem_acento(' '.join(cab)) in _sem_acento(e['nome'] + ' ' + _tipo(S, e))]
        if not es: sys.exit(f'{f["nome"]} não tem encanto pronto' + (f' em "{" ".join(cab)}"' if cab else '') + ' (o encanto sai uma vez por luta; a peça que dorme não solta)')
        i, e = es[0]; _confere_feitico(S, f, e['feitico'], o); o['encanto'] = i
    return o


def _tipo(S, e): return S['itens'][e['item']].get('tipo', '') if isinstance(e['item'], str) else e['item'].get('tipo', '')


def _leva(f): return [b for b, q in (f.get('carga') or {}).items() if q > 0 and b.partition(':')[0] not in TM.NAO_SE_BEBE] + ['elixir:' + x['id'] for x in f.get('elixires') or []]


def _confere_feitico(S, f, k, o, fl=()):
    t = TM.FEITICOS[k]['tipo']
    if S.get('var') and (pq := G.primeiro('luta.feitico_ordem', S, f, k, L.por_nome(S, o['alvo']) if o.get('alvo') else (min(L.inimigos(S, f), key=lambda e: L.dist(f, e), default=None) if t in HOSTIS and o.get('casa') is None else None))): sys.exit(f'{nome(k)} não sai agora: {pq}. Nada se gasta')      # (variedade) o lugar ou o foco que a vai recusar, dito antes do turno
    if t == 'var': return __import__('elementos_var').confere(S, f, k, o)      # (variedade)
    if t == 'rito': sys.exit(f'{nome(k)} é rito de 1 bloco: faz-se fora da luta')
    if so_no_ermo(k) and not S.get('ermo'): sys.exit(f'{nome(k)} só vale no ermo (a luta não está num ermo contado)')
    if so_no_ermo(k) and not chamaria(S, f, k): m = foco(S, f, trad_de(f, k))[0] - TM.FEITICOS[k].get('abaixo', 0); sys.exit(f"nada deste ermo atende: {nome(k)}, com o seu foco, chama até o bicho " + (T.CATS[m] if m >= 0 else 'nenhum') + ', e os daqui são mais fortes, ou não são bichos. Nada se gasta')      # (a equipe, MAGIA)
    if t == 'volta':                                         # (a equipe, MAGIA) vale por todos os seus, estejam onde estiverem: não se diz em quem, e não sai à toa (o preço é caro)
        o.pop('alvo', None); o.pop('casa', None)             # (a conferência) nem em que casa: com `casa 5` ele andava, e não chamava ninguém
        if not any(voltariam(S, f)): sys.exit(f'ninguém dos seus caiu nesta luta, nem está ferido: {nome(k)} não teria o que fazer. Nada se gasta')
        return
    if TM.FEITICOS[k].get('velho') and velho_veio(S): sys.exit(f"{TM.FEITICOS[k]['velho']} atende um chamado por luta, e já veio. Nada se gasta")      # (a equipe, MAGIA)
    a = L.por_nome(S, o['alvo']) if o.get('alvo') else None
    if a is not None and t in ('campo', 'chamar', 'ermo'): o.pop('alvo'); a = None      # (a conferência) vale para a luta toda: com um nome dito, quem lança andava até ele, e o feitiço não saía
    if a is not None and t == 'salto': sys.exit(f"{nome(k)} é só para você: `lancar {nome(k)}` leva para longe do inimigo; `lancar {nome(k)} casa N`, à casa que você quer (você está na {f['x']})")
    if a is not None and t == 'guarda':
        if a['lado'] != f['lado']: sys.exit(f"{nome(k)} vai em quem é do seu lado")
        if a['x'] != f['x']: sys.exit(f"{nome(k)} só pega quem está na sua casa, e {a['nome']} está na {a['x']} (você, na {f['x']}). Nada se gasta")
        o.pop('alvo'); a = None
    if a is not None:
        if t in HOSTIS and a['lado'] == f['lado']: sys.exit(f'{nome(k)} vai num inimigo ({a["nome"]} é do seu lado)')
        if t in ('escudo', 'bencao', 'cura', 'amparo', 'seiva') and a['lado'] != f['lado']: sys.exit(f'{nome(k)} vai em quem é do seu lado')
        if a['estado'] == 'caido' and t not in ('cura', 'amparo'): sys.exit(f'{a["nome"]} caiu: só a cura e o amparo vão em quem caiu')
    if t == 'desfaz' and not desfaria(S, f, k, a): sys.exit(f"não há o que desfazer {'em ' + a['nome'] if a is not None else 'agora'}: {nome(k)} tira dos seus o que prende, cega, cala ou amaldiçoa; do inimigo, o escudo, a guarda, a bênção; ou o campo que o outro lado mantém. Nada se gasta")      # (a equipe, MAGIA)
    if (r := a_toa(S, f, k, a, next((x for x in fl if x in ('neblina', 'lama')), None), 'cheio' in fl)):      # (a equipe, MAGIA) a recusa diz por quê, e em quem o feitiço faria alguma coisa
        x = a or f; ch = 'cheio' in fl; b = next((y for y in sorted(S['L'], key=lambda y: L.dist(f, y)) if y is not x and y['lado'] == x['lado'] and (y['estado'] == 'pe' or y['estado'] == 'caido' and t in ('cura', 'amparo')) and not a_toa(S, f, k, y, None, ch)), None) if t in HOSTIS or t in ('cura', 'amparo', 'escudo', 'seiva') and not ficha(k, ch and cheio_de(k)).get('area') else None
        sys.exit(f'{r}: {nome(k)} não teria o que fazer agora. Nada se gasta' + (f". Em {b['nome']}, sim: `lancar {nome_c(k, ch)} em {b['nome']}`" if b is not None else ''))
    if t == 'salto' and o.get('casa') is not None and (abs(o['casa'] - f['x']) > TM.FEITICOS[k]['casas'] or not _cabe(S, f, o['casa'])): sys.exit(f'{nome(k)} leva a até {TM.FEITICOS[k]["casas"]} casas, a uma casa livre (você está na {f["x"]})')
    if o.get('casa') is not None and t not in ('area', 'salto'): sys.exit(f'{nome(k)} não vai numa casa' + (': diga em quem (em NOME)' if t in HOSTIS or t in ('escudo', 'cura', 'amparo', 'seiva', 'desfaz') else f': `lancar {nome(k)}`, sem dizer onde'))
    if o.get('casa') is not None and t == 'area' and abs(o['casa'] - f['x']) > TM.FEITICOS[k]['alc'] and not any(abs(e['x'] - o['casa']) <= max(1, TM.FEITICOS[k].get('lado', 0)) for e in L.inimigos(S, f)): sys.exit(f"não há inimigo perto da casa {o['casa']}, e ela está fora do alcance de {nome(k)} (até {TM.FEITICOS[k]['alc']} casas; você está na {f['x']}). Nada se gasta")      # (a conferência) `casa 99`: quem lança andava para longe da luta, sem parar


# ---------- o que vai ao quadro ----------
def linha(S, f):
    """o que a magia põe na linha do lutador no quadro: a Mana, o que canaliza, os estados com prazo"""
    L_ = []; s = f.get('est') or {}
    if (f.get('feiticos') or (_arte_grande(f) and (f['lado'] == 'A' or any(HT.ARTES.get(k, {}).get('porte') == 'grande' for k in f.get('hab_feitas') or ())))) and f.get('mana_max') and f['estado'] in ('pe', 'caido'): L_.append(f"Mana {mana_diz(f)}")      # (a etapa 310) o guerreiro do outro lado só mostra que tem Arte grande depois de a soltar
    if f['estado'] == 'pe':
        c = f.get('canaliza')
        if c: L_.append(f"CANALIZANDO {dito(S, f, c['nome'], c.get('cheio'))}" + (f" em {c['alvo']}" if c.get('alvo') else ''))      # (variedade)
        for k, txt in (('preso', 'preso pelo feitiço'), ('cego', 'cego'), ('guardado', 'com o escudo'), ('no', 'com a Mana atada'), ('untado', 'coberto de breu'), ('lento', 'quase sem andar'), ('mudo', 'sem voz'), ('acesa', 'com a arma acesa'), ('casca', 'com a pele de casca')):
            if s.get(k): L_.append(_gen(f, txt) + (f" ({s[k]} turno{_s(s[k])})" if s[k] < TM.PRAZO_SEM_FIM else ''))
        if s.get('guarda'): L_.append(f"{_gen(f, 'guardado')} como por amuleto {T.CATS[s['guarda'][0]]} ({s['guarda'][1]} turno{_s(s['guarda'][1])})")
        if s.get('guarda_p') is not None: L_.append(f"com a poção de guarda {T.CATS[s['guarda_p']]}")
        if s.get('benzido'): L_.append(_gen(f, 'benzido') + (f" ({s['benzido']} rodada{_s(s['benzido'])})" if s['benzido'] < TM.PRAZO_SEM_FIM else ''))
        if s.get('olhado'): L_.append('com mau-olhado')
        if s.get('seiva'): L_.append(f"com seiva ({s['seiva']} rodada{_s(s['seiva'])})")
        if s.get('furia'): L_.append(f"com fúria ({s['furia'][0]} rodada{_s(s['furia'][0])})")
        if s.get('enjoo'): L_.append(_gen(f, 'enjoado'))
    return ''.join(' · ' + x for x in L_)


def campo(S):
    """a linha do campo no quadro: o que os feitiços puseram ou tiraram"""
    cp = S.get('campo') or {}
    if not cp: return ''
    return 'CAMPO: ' + ' · '.join((f"a luz de {v['quem']}" if v.get('tira') else f"{'o' if v['poe'] == 'escuro' else 'a'} {v['poe']} de {v['quem']}") + ' (1 de Mana por rodada)' for v in cp.values())


def cura_ao_alcance(S, e):
    """a parada de quem caiu do lado da casa ganha a frase quando há cura ou poção ao alcance, com a ordem escrita: caído quem o jogador leva, a tela não tem mais ORDENS para oferecer"""
    if e['lado'] != 'A': return ''
    fim = '; mas a cura do dia já acabou: só firma quem caiu, não levanta)' if int(e['pvmax'] * T.CURA_TETO) <= e.get('curado', 0) else ')'      # (a equipe, sombra) a tela mandava dar a poção que não levantava ninguém
    for o in L.de_pe(S, 'A'):
        for k in o.get('feiticos') or []:                   # (a equipe, MAGIA) a cura que chega de longe: a em roda, a do seu jeito, a cheia
            if TM.FEITICOS[k]['tipo'] != 'cura' or L.dist(o, e) <= 1 and k == 'cura' or e['lado'] != o['lado']: continue
            if L.dist(o, e) <= max(TM.FEITICOS[k].get('area', 0), TM.FEITICOS[k]['alc'], 1) and o.get('mana', 0) >= custo(o, k): return f" (há cura ao alcance: {o['nome']} sabe {nome(k)}{fim}"
            if o.get('controla') and cheio_de(k) and L.dist(o, e) <= ficha(k, True)['alc'] and o.get('mana', 0) >= custo(o, k, True): return f" (há cura ao alcance: a {nome_c(k, True)} de {o['nome']} chega até lá{fim}"
        if L.dist(o, e) > 1: continue
        if 'cura' in (o.get('feiticos') or []) and o.get('mana', 0) >= custo(o, 'cura'): return f" (há cura ao alcance: {o['nome']} sabe curar, `{o['nome']}: lancar cura em {e['nome']}`{fim}"
        if pocoes(o, 'cura'): return f" (há cura ao alcance: {o['nome']} leva poção de cura, `{o['nome']}: beber cura em {e['nome']}`{fim}"
    return ''
