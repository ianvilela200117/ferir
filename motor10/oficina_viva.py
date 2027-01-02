#!/usr/bin/env python3
"""oficina_viva.py — A ETAPA DA VARIEDADE, área 16: A CASA DO FERRO (o módulo principal). Aqui: o ritmo das portas, os níveis, os seis cantos, quem trabalha na casa, quem bate, o balcão e a tela.
  marca_viva.py  o sinal, o que a cidade diz, a falsa, o quebrador, as voltas e as encomendas com dilema.      legado.py  os aprendizes, a escola, a obra pública, a economia, o que fica depois.
Este módulo os importa (se existem), repassa a eles a virada, a mesa e os comandos. Sem o marco, nada fala e nada muda.

Uso (o jogador):
  python3 oficina_viva.py ver                    a casa: o nível, a paga da semana, os cantos, a gente, a parede, o que espera resposta
  python3 oficina_viva.py casa sobe [N]          sobe um nível: primeiro diz o preço; com `sim`, paga e começa (até N blocos); já paga, o mesmo comando segue · casa desce · casa larga
  python3 oficina_viva.py casa canto             os doze lados e o preço · casa canto LADO [sim]  constrói um lado · casa conserta LADO (o canto calado)
  python3 oficina_viva.py casa posto PID POSTO [sim]   chama alguém (sem `sim`, só a chance) · casa solta PID (com trabalho a meio, pede `sim`)
  python3 oficina_viva.py casa vende IID barato|justo|caro [fiado=PID] · casa vende sim|nao · casa tira IID · casa fundos IID [sim] · casa filial LID PID [sim]
  python3 oficina_viva.py casa guarda IID|MATÉRIA=N · casa retira IID|MATÉRIA=N      a arca (a prata: casa conta guarda|tira N)
  python3 oficina_viva.py casa arma · casa mesa · casa mostra · casa acode
  python3 oficina_viva.py casa licao|porta|escola|publica|cuida|escreve|conta|testa ...   (os aprendizes, a escola e o que fica; sem mais nada, `licao`, `escola` e `publica` dizem o preço de cada coisa)
  python3 oficina_viva.py marca · sinal IID poe|tira|costura|segundo|muda [sim] · sinal herda|nova · olha IID · refaz IID [sim] · imitador [RESPOSTA] · entrega [IID] como=PALAVRA · confessa
  python3 oficina_viva.py responde XID LETRA     a resposta a quem está à porta
"""
if __name__ == '__main__':                                  # a linha de comando corre no módulo importado: os pontos se penduram uma vez só
    import signal, sys, importlib; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    importlib.import_module('oficina_viva').main(sys.argv[1:]); sys.exit(0)
import copy, importlib, math, re, sys
import tabelas_oficina_viva as T
import tabelas_mundo as M
import estado
import ganchos as G


def _mod(nome):
    """marca_viva ou legado, se já existe; senão None (o que é dela fica calado)"""
    try: return importlib.import_module(nome)
    except ModuleNotFoundError as e:
        if e.name not in (nome, 'tabelas_' + nome): raise
        return None
marca_viva = _mod('marca_viva'); legado = _mod('legado')


def _de_la(m, f, *a, padrao=None):
    g = getattr(m, f, None) if m is not None else None
    return g(*a) if g else padrao


# ---------- o miúdo (as três partes usam) ----------
def oc(E): return (E.get('mundo') or {}).get('oculto') or {}
def poe(k, v): return ['mundo', 'oculto', k, 'poe', v]
def marca(E, pid, k, v):
    if k == 'oficina_x' and isinstance(v, dict) and v.get('parede') and _lid(E, pid): v['lid'] = _lid(E, pid)      # onde estão as peças que ficaram na casa, também se ela se perder
    return ['pessoa', pid, 'marca.' + k, 'poe', v]
def _dia(E): return E['relogio']['dia']
def _p(E, k): return (E['gente'].get(k) if isinstance(k, str) else None) or {}
def _m(E, k): return _p(E, k).get('marca') or {}
def _vivo(E, k): return _p(E, k).get('estado') == 'vivo'
def _nome(E, k): return _p(E, k).get('nome') or (E['lugares'].get(k) or {}).get('nome') or 'alguém'
def _eu(E): k = estado.eu(E); return k if k and _vivo(E, k) else None
def _nao(t): sys.exit(t + ' Nada mudou.')
def _itens(E): return E['itens']['itens']
def _nota(E, t, mestre=False): E['turno'].setdefault('notas', []).append(('(só o Mestre) ' if mestre else '') + t)
def _crianca(p): return p.get('papel') == 'criança' or (p.get('idade') or 99) < 16
def _na_cela(E, k): d = _m(E, k).get('detido'); return isinstance(d, dict) and d.get('g', 1) >= 2
def _fora(E, k): return bool(estado.fora(E, k)) or _na_cela(E, k)      # a estrada, a descida, a caça, a mão de alguém, longe por uns dias, a cela
def _lid(E, pid=None): return _m(E, pid or estado.eu(E)).get('oficina_propria')
def _prata_de(E, lid): return int((E['lugares'][lid].get('estoque') or {}).get('prata', 0))
def _bem(b): return estado.nome_bem(b)
def _bens_diz(bens): return ', '.join(f'{n} de {_bem(b)}' for b, n in bens.items())
def _oa(p): import gente; return 'a' if gente._dela(p) else 'o'


FALHAS = []                                              # o que o gravador recusou na virada (a prova exige zero)
def _ap_mole(E, ef, texto, tipo='servico', onde=None, quem=()):
    """aplica na virada e nos pontos do dia: nunca derruba o dia. Devolve True se gravou (ou se não havia o que gravar)"""
    if not ef: return True
    try: estado.aplica(E, tipo, ef, onde=onde, quem=[q for q in quem if _vivo(E, q)], texto=texto); return True
    except SystemExit as x: FALHAS.append(str(x)); _nota(E, f'oficina: o gravador recusou ({x})', mestre=True); return False


# ---------- a casa: o que está gravado ----------
def ox(E, pid=None):
    """marca.oficina_x (cópia), ou None: nível 1 sem canto, tudo como hoje"""
    pid = pid or estado.eu(E); x = _m(E, pid).get('oficina_x')
    if not isinstance(x, dict): return None
    x = copy.deepcopy(x); x['parede'] = {i: v for i, v in (x.get('parede') or {}).items() if _dele_ali(E, pid, i)}; return x


# =====================================================================================================================
# DE ONDE SAI, ONDE FICA: a única conta do lugar de cada bem. O que ele carrega (a matéria e as peças da mão) está onde ele está; o que é da casa (a parede, a guarda, a arca) está nela. `parede` lista as peças que
# estão na casa: as de preço, penduradas, e as de modo 'guarda', que a casa fez ou recebeu com ele longe. A prata é uma conta só, como em toda a oficina própria: paga-se e recebe-se por quem vai e vem
def _dele_ali(E, pid, iid): it = _itens(E).get(iid) or {}; return it.get('dono') == pid and not it.get('uso')      # a que se vendeu, se deu ou se vestiu já saiu da parede
def em_casa(E, eu, lid=None):
    """ele está em `lid` (sem dizer, a casa dele) e livre? Só então o que ele carrega está ali: a semana, o dia e quem é da casa não tocam na carga de quem está longe"""
    lid = lid or _lid(E, eu); return bool(lid) and _vivo(E, eu) and _p(E, eu).get('lugar') == lid and not _fora(E, eu) and not isinstance(_m(E, eu).get('viagem'), dict)


def _pecas_da_casa(E, eu):
    """{peça: (em que lugar está, modo)} do que ficou na casa de agora, e na que ele perdeu"""
    x = ox(E, eu) or {}; y = (_m(E, eu).get('oficina_x_perdida') or {}).get('x') or {}
    return {**{i: (y['lid'], v[0]) for i, v in (y.get('parede') or {}).items() if y.get('lid') and _dele_ali(E, eu, i)}, **{i: (_lid(E, eu), v[0]) for i, v in (x.get('parede') or {}).items() if _lid(E, eu)}}


def onde_esta(E, eu, iid):
    """o lugar em que está uma peça dele que não anda com ele (a parede, a guarda da casa, a arca), ou None"""
    a = next((a for _, a in arcas_dele(E, eu) if iid in (a.get('pecas') or [])), None)
    return (a.get('lid') or _lid(E, eu)) if a else (_pecas_da_casa(E, eu).get(iid) or (None,))[0]


def na_parede_longe(E, eu, iid):
    """a frase de quem quer, longe da casa, uma peça que ficou nela; vazia, se ele a tem à mão"""
    lid, modo = _pecas_da_casa(E, eu).get(iid) or (None, None)
    return '' if not lid or em_casa(E, eu, lid) else f"{_itens(E)[iid]['nome']} está na {'guarda da casa' if modo == 'guarda' else 'parede da casa'}, {estado.em(E, lid)}: é lá que se pega"


def fora_da_mao(E, eu, iid):
    """a única pergunta de todo gesto com uma peça dele: por que ela não está à mão (a arca, a casa longe), ou vazio"""
    return (na_arca_diz(E, eu, iid) or na_parede_longe(E, eu, iid)).rstrip('.') if G.vale(E) and iid in _itens(E) else ''


def _fica(E, eu, x, iid, *mais):
    """a peça que a casa fez ou recebeu: com ele ali, vai para a mão dele; com ele longe, fica na guarda (x muda no lugar). Devolve o que se diz"""
    if em_casa(E, eu): return ''
    x['parede'][iid] = ['guarda', _dia(E), *mais]; return ' Fica na guarda da casa até você voltar.'


def _recolhe(E, eu):
    """ele chegou aonde ficaram peças dele: as da guarda (e as da casa perdida) voltam à mão. Devolve as linhas"""
    L = [i for i, (lid, modo) in sorted(_pecas_da_casa(E, eu).items()) if em_casa(E, eu, lid) and (modo == 'guarda' or lid != _lid(E, eu))]
    if not L: return []
    ef = []; x = ox(E, eu); y = copy.deepcopy(_m(E, eu).get('oficina_x_perdida'))
    if x and any(i in x['parede'] for i in L): x['parede'] = {i: v for i, v in x['parede'].items() if i not in L}; ef.append(marca(E, eu, 'oficina_x', x))
    if y and any(i in y['x'].get('parede', {}) for i in L): y['x']['parede'] = {i: v for i, v in y['x']['parede'].items() if i not in L}; ef.append(marca(E, eu, 'oficina_x_perdida', y))
    return ['Ficou guardado para você, e volta à sua mão: ' + ', '.join(f"{_itens(E)[i]['nome']} [{i}]" for i in L) + '.'] if _ap_mole(E, ef, f'{_nome(E, eu)} pega o que ficou guardado', onde=_p(E, eu)['lugar'], quem=(eu,)) else []


def pode_vestir(E, pid, iid): return (t + '. Nada mudou.') if G.vale(E) and (t := fora_da_mao(E, pid, iid)) else None      # (ato.vestir) a peça que ficou na casa não se empunha de longe


def vestiu(E, pid, iid):
    """(ato.vestir) a peça da parede que ele veste ou empunha sai dela na hora"""
    return 'Saiu da parede da casa: já não está à venda.' if G.vale(E) and _da_parede(E, pid, iid) else None


def _da_parede(E, pid, iid):
    """tira do registro a peça que saiu da parede por outra porta (vestida, vendida na loja)"""
    x = copy.deepcopy(_m(E, pid).get('oficina_x'))
    if not isinstance(x, dict) or iid not in (x.get('parede') or {}): return False
    x['parede'].pop(iid)
    if (x.get('fregues') or [None])[0] == iid: x['fregues'] = None
    return _ap_mole(E, [marca(E, pid, 'oficina_x', x)], 'a peça sai da parede', quem=(pid,))


def _novo_ox(): return dict(nivel=1, canto={}, gente={}, calado={}, parede={}, fiado={}, pagou=0, deve={}, desde={}, vendas=[])


def nivel(E, pid=None):
    pid = pid or estado.eu(E); m = _m(E, pid)
    if not m.get('oficina_propria') or isinstance(m.get('emprestada'), dict): return 0
    x = m.get('oficina_x')
    return x.get('nivel', 1) if isinstance(x, dict) else 1


def tem_lado(E, lado, pid=None):
    """o canto está instalado e não está calado hoje"""
    pid = pid or estado.eu(E); x = _m(E, pid).get('oficina_x')
    if not isinstance(x, dict) or not nivel(E, pid) or lado not in (x.get('canto') or {}).values(): return False
    c = (x.get('calado') or {}).get(lado)
    return c is None or (c is not True and _dia(E) >= c)


# ---------- AS PORTAS ÚNICAS ----------
# Cada verdade da casa mora num lugar só, e só uma função a muda: quem é da casa (`da_casa`), quem está nela hoje e pode trabalhar (`na_casa`), quem entra (`entra_ef`), quem sai (`sai_ef`),
# o canto que cai (`_tira_canto`), o nível que desce (`_baixa`), a obra paga que para, segue ou se perde (`_guarda_obra`, `_retoma`, `_perde_obra`) e a casa que se fecha ou volta (`_fecha_casa`, `_volta_casa`)
def _x_de(E, pid, ja=()):
    """a casa (cópia), contado o que já vai no mesmo evento"""
    for f in reversed(list(ja)):
        if f[:4] == ['pessoa', pid, 'marca.oficina_x', 'poe']: return copy.deepcopy(f[4])
    return ox(E, pid)


def _toda_a_gente(E, pid, ja=()):
    """{pessoa: (posto, desde que dia)}, viva ou não, tenha a casa caído ou não. O aprendiz mora em `marca.escola.L`, e só lá; os outros, em `oficina_x.gente`, e só lá"""
    m = _m(E, pid); x = m.get('oficina_x'); y = m.get('escola')
    for f in ja:
        if f[:2] == ['pessoa', pid] and f[3] == 'poe':
            if f[2] == 'marca.oficina_x': x = f[4]
            if f[2] == 'marca.escola': y = f[4]
    x = x if isinstance(x, dict) else {}
    L = [(k, (v, (x.get('desde') or {}).get(k, 0))) for k, v in (x.get('gente') or {}).items()] + [(a['pid'], ('aprendiz', a.get('dia', 0))) for a in (y or {}).get('L') or []]
    return dict(sorted(L, key=lambda t: t[1][1]))


def da_casa(E, pid=None, ja=()):
    """{pessoa: posto} de quem é da casa de pid, vivo, na ordem em que chegou. Sem casa, ninguém"""
    pid = pid or estado.eu(E)
    return {k: v for k, (v, _) in _toda_a_gente(E, pid, ja).items() if _vivo(E, k)} if _lid(E, pid) else {}


def na_casa(E, k, pid=None):
    """está presente e pode trabalhar? Vivo, da casa, no lugar dela, e não fora (viagem, cela, recrutado, sumido): só quem está recebe, faz, aprende, atende, guarda e vê"""
    lid = _lid(E, pid); return bool(lid) and k in da_casa(E, pid) and _p(E, k).get('lugar') == lid and not _fora(E, k)


def _quem_no_posto(E, posto, pid=None): return [k for k, v in da_casa(E, pid).items() if v == posto and na_casa(E, k, pid)]
def _gente_diz(E, eu): return ', '.join(f"{_nome(E, k)} ({v.replace('_', ' ')}{'' if na_casa(E, k, eu) else ', fora'})" for k, v in da_casa(E, eu).items())


def _cabe_mais_um(E, eu, posto):
    """por que a casa não senta mais uma pessoa neste posto, ou None"""
    n = nivel(E, eu); N = T.NIVEL.get(n); G_ = da_casa(E, eu)
    if not N: return 'não há oficina própria onde sentar ninguém'
    if len(G_) >= N['bocas']: return f"a casa de nível {n} dá de comer a {estado.tantos(N['bocas'], 'boca')}"
    if posto == 'aprendiz' and list(G_.values()).count('aprendiz') >= T.VAGAS_APRENDIZ[n]: return 'não há vaga de aprendiz na casa deste tamanho'
    return None


def entra_ef(E, k, posto, motivo='chamado', ja=()):
    """A ÚNICA PORTA DE ENTRADA: k passa a ser da casa do personagem, e mora onde ela é. [] se não cabe"""
    eu = _eu(E); lid = _lid(E, eu) if eu else None
    if not lid or k in da_casa(E, eu) or _cabe_mais_um(E, eu, posto): return []
    x = _x_de(E, eu, ja); ef = []
    if posto == 'aprendiz':
        ef = list(_de_la(legado, 'poe_ef', E, k, motivo, ja, padrao=[]) or [])
        if not ef: return []
        if x is None: ef.append(marca(E, eu, 'oficina_x', _novo_ox()))      # a casa passa a ter boca: a conta da semana é a dela
    else: x = x or _novo_ox(); x['gente'][k] = posto; x['desde'][k] = _dia(E); ef.append(marca(E, eu, 'oficina_x', x))
    return ef + ([['pessoa', k, 'lugar', 'poe', lid]] if _p(E, k).get('lugar') != lid else [])


def sai_ef(E, quem, como='calado', ja=(), lid=None, pid=None):
    """A ÚNICA PORTA DE SAÍDA, por qualquer motivo (mandado embora, sem paga, a casa que desce ou se perde, a guerra, a porta própria, a morte): no mesmo evento deixa de ser da casa em todo registro,
    com o que era só dela (a paga devida, a pergunta do quarto). `como` e `lid` são do aprendiz que abre porta"""
    pid = pid or estado.eu(E); quem = [quem] if isinstance(quem, str) else list(quem); x = _x_de(E, pid, ja); ef = []
    if x:
        antes = copy.deepcopy(x)
        for k in quem:
            for c in ('gente', 'desde', 'deve'): (x.get(c) or {}).pop(k, None)
            if (x.get('pergunta') or [0, None])[1] == k: x['pergunta'] = None
        if x != antes: ef.append(marca(E, pid, 'oficina_x', x))
    return ef + list(_de_la(legado, 'tira_ef', E, pid, quem, como, lid, list(ja) + ef, padrao=[]) or [])


def _longe(E, lid):
    """um povoado que não é este, para quem sai por uns dias: a frente aberta mais perto, ou o povoado mais perto"""
    import regiao
    sal = regiao.saltos(E, lid); fr = {f.get('onde') for f in (E['mundo'].get('frentes') or {}).values() if not f.get('fim')}
    L = [l for l, v in E['lugares'].items() if v.get('pop') and l != lid]
    return min(L, key=lambda l: (l not in fr, sal.get(l, 99), l), default=None)


def sai_por_uns_dias_ef(E, k, dias):
    """quem é da casa se ausenta: some daqui, e o dia da volta mora na mesma marca (`_volta_gente` a lê). Enquanto isso não é `na_casa`"""
    return [['pessoa', k, 'marca.some', 'poe', dict(onde=_longe(E, _p(E, k).get('lugar')) or _p(E, k).get('lugar'), casa=1, volta=_dia(E) + dias)]]


def _volta_gente(E, eu):
    """quem saiu por uns dias volta no dia marcado; quem já não é da casa volta à vida dele, e isso não se conta aqui"""
    out = []
    for k, p in E['gente'].items():
        s = (p.get('marca') or {}).get('some')
        if isinstance(s, dict) and s.get('casa') and s.get('volta', 0) <= _dia(E) and _ap_mole(E, [['pessoa', k, 'marca.some', 'poe', None]], '(segredo do Mestre) quem saiu por uns dias volta', tipo='variedade') and k in da_casa(E, eu): out.append(f'{_nome(E, k)} volta para casa.')
    return out


def _tira_canto(x, canto, ali=True):
    """A ÚNICA PORTA POR ONDE UM CANTO SAI: com ele vai tudo o que era dele (o calado, o conserto em meio, e o que só ele fazia). `ali`: ele está em casa, e as peças da parede voltam à mão; senão ficam na guarda. Devolve o que mais se diz"""
    lado = x['canto'].pop(canto, None); t = ''
    if not lado: return t
    for c in ('calado', 'consertando'): (x.get(c) or {}).pop(lado, None)
    if lado == 'balcao':
        n = sum(1 for v in (x.get('parede') or {}).values() if v[0] != 'guarda'); um = n == 1
        if n: t = f", e {'a peça' if um else f'as {n} peças'} da parede " + (('volta' if um else 'voltam') + ' a você' if ali else ('fica' if um else 'ficam') + ' na guarda da casa')
        x['parede'] = {} if ali else {i: ['guarda', *v[1:]] for i, v in (x.get('parede') or {}).items()}; x['fregues'] = None
    for l_, cs in (('bigorna_carro', ('armada',)), ('sino', ('sino',)), ('quarto_trancado', ('pergunta',)), ('mesa_comprida', ('mesa',)), ('brasa_velha', ('fria',))):
        if l_ == lado: [x.pop(c, None) for c in cs]
    return t


# a obra paga: `obra` é a que está aberta; `guardadas`, as que pararam porque a casa desceu. Nenhuma some sem frase
def _obra_nome(E, o): return T.NIVEL[o['n']]['nome'] if o['k'] == 'nivel' else _nome_lado(o['lado']) if o['k'] == 'canto' else f"a casa de fora, {estado.em(E, o['lid'])}"
def _obra_cmd(o): return 'casa sobe' if o['k'] == 'nivel' else f"casa canto {o['lado']}" if o['k'] == 'canto' else f"casa filial {o['lid']} {o['pid']}"
def _obra_chave(o): return (o['k'], o.get('n') if o['k'] == 'nivel' else o.get('lado') if o['k'] == 'canto' else (o.get('lid'), o.get('pid')))
def _obra_feito(o): return f"{o['feitos']} de {estado.tantos(o['blocos'], 'bloco')}"
def _obra_perde(o): return ' e '.join(([f"{o['prata']} de prata"] if o.get('prata') else []) + ([_bens_diz(o['bens'])] if o.get('bens') else []) + [f"{estado.tantos(o['feitos'], 'bloco')} de trabalho"])
def _obra_parada(E, o): return f"{_obra_nome(E, o)}: {_obra_feito(o)}, tudo pago, parada até a casa voltar ao nível {o['nivel']}"


def _guarda_obra(E, x):
    """a obra aberta que o nível de agora não aguenta fica guardada, com os blocos e a paga. Devolve o que se diz"""
    o = x.get('obra')
    if not o or x.get('nivel', 1) >= o['nivel']: return []
    x['obra'] = None; x['guardadas'] = [g for g in x.get('guardadas') or [] if _obra_chave(g) != _obra_chave(o)] + [o]
    return [f"a obra fica guardada ({_obra_parada(E, o)}; depois, `{_obra_cmd(o)}` segue de onde ficou)"]


def _perde_obra(E, x, o, porque):
    """a obra paga que não se acaba mais: sai do registro, e diz-se o que se perdeu"""
    if x.get('obra') == o: x['obra'] = None
    else: x['guardadas'] = [g for g in x.get('guardadas') or [] if g != o]
    return f'{porque}: a obra ({_obra_nome(E, o)}) não se acaba mais, e perdem-se {_obra_perde(o)}'


def _obras(x): return ([x['obra']] if (x or {}).get('obra') else []) + list((x or {}).get('guardadas') or [])


def _baixa(E, pid, x, ao_menos=1, G_=None):
    """A ÚNICA CONTA DA CASA QUE DESCE UM NÍVEL (x muda no lugar): saem o último canto e a última boca (`ao_menos` um de cada), e o que o nível novo não aguenta; a obra aberta fica guardada.
    Devolve (o que se diz, quem sai da mesa); quem chama tira a gente pela `sai_ef`"""
    n = max(1, x.get('nivel', 1) - 1); N = T.NIVEL[n]; G_ = da_casa(E, pid) if G_ is None else G_; L = []
    def saem(tem, cabe): return tem[::-1][:max(min(ao_menos, len(tem)), len(tem) - cabe)]
    for c in saem(list(x['canto']), N['cantos']): nome = _nome_lado(x['canto'][c]); L.append(f'saiu {nome}' + _tira_canto(x, c, em_casa(E, pid)))
    vao = saem(list(G_), N['bocas']); ap = [k for k, v in G_.items() if v == 'aprendiz' and k not in vao]; vao += ap[::-1][:max(0, len(ap) - T.VAGAS_APRENDIZ[n])]
    x['nivel'] = n; x['pedra'] = None
    return L + [f'{_nome(E, k)} foi embora' for k in vao] + _guarda_obra(E, x), vao


class _Acabou(Exception):
    """a noite levou o objeto do trabalho: para-se no bloco em que se soube"""


def anda(E, eu, n, tipo, mais, vale=None, **k):
    """ato.passa para um trabalho que tem objeto (a obra, o canto, o aluno, a encomenda): `vale()` diz, antes de cada bloco depois do primeiro, por que ele já não existe; então não se gasta mais nenhum.
    (os blocos que passaram, por que parou)"""
    import ato, classe
    foi = [0]; lid = _p(E, eu).get('lugar')

    def passo(i):
        if i and (t := _impedido(E, eu) or (None if _p(E, eu).get('lugar') == lid else f'você já não está {estado.em(E, lid)}') or (vale() if vale else None)): raise _Acabou(t)      # primeiro ele: levado ou preso no meio, o trabalho para
        ef = mais(i); foi[0] = i + 1; return ef
    try: return ato.passa(E, eu, n, tipo, mais=passo, **k)
    except _Acabou as t:
        if classe.vale(E): classe.fim_do_ato(E, eu)
        return foi[0], str(t)


def pedra(E, pid, lid):
    x = ox(E, pid)
    return x.get('pedra') if x and lid == _lid(E, pid) and nivel(E, pid) >= 5 else None


def carroca(E, pid, lid):
    """ali há bancada própria? a bigorna de carroça armada, ou a casa dele num lugar sem forja (nível 2 para cima)"""
    if not G.vale(E): return False
    x = ox(E, pid)
    if not x: return False
    if tem_lado(E, 'bigorna_carro', pid) and x.get('armada') == lid: return True
    return lid == _lid(E, pid) and nivel(E, pid) >= 2


def loja_lembra(E, lid):
    """os pontos de preço que a loja da vila tira de quem lhe faz concorrência com um balcão"""
    r = oc(E).get('oficina/ritmo') or {}
    return 5 if G.vale(E) and lid == _lid(E) and tem_lado(E, 'balcao') and _dia(E) - r.get('vendeu', -999) < 28 else 0


def nas_arcas(E):
    """a prata enterrada: a das arcas de cada pessoa, e as arcas que ninguém herdou"""
    n = 0
    for p in E['gente'].values():
        a = (p.get('marca') or {}).get('arca')
        if isinstance(a, dict): n += int(a.get('prata') or 0)
    for k, a in oc(E).items():
        if k.startswith('oficina/arca/') and isinstance(a, dict): n += int(a.get('prata') or 0)
    return n


def sinal_de(E, iid):
    """que sinal se vê na peça: o id de quem a fez, 'segundo', 'nenhum' (raspado), ou None (nunca teve)"""
    f = getattr(marca_viva, 'sinal_de', None) if marca_viva else None
    if f: return f(E, iid)
    r = oc(E).get(f'peca/{iid}') or {}; s = r.get('sinal')
    if s == 'sinal': return (oc(E).get(f'falsa/{iid}') or {}).get('imita') or (_itens(E).get(iid) or {}).get('feito_por')
    return s


def manso(S, e, w): return bool(_de_la(marca_viva, 'manso', S, e, w, padrao=False))
def sem_cuidado(E, iid): return bool(G.vale(E) and _de_la(legado, 'sem_cuidado', E, iid, padrao=False))


# =====================================================================================================================
# O RITMO: uma porta por vez
def _r(E): return copy.deepcopy(oc(E).get('oficina/ritmo') or {})
_CASA = {'volta': ('oficina/volta', 'aberta'), 'dilema': ('oficina/dilema', 'aberto'), 'visita': ('oficina/visita', 'aberta'), 'passa': ('oficina/visita', 'aberta')}
def _aberta(E, a): k, c = _CASA[a]; return (oc(E).get(k) or {}).get(c)
def poe_aberta(E, area, reg): k, c = _CASA[area]; return poe(f'{k}.{c}', reg)


def vem_ef(E, dia, k, dados, ja=()):
    """agenda o que chega depois: [dia, chave, dados] (até 12)"""
    L = next((copy.deepcopy(f[4]) for f in reversed(list(ja)) if f[:3] == ['mundo', 'oculto', 'oficina/dilema.vem']), None)
    if L is None: L = copy.deepcopy((oc(E).get('oficina/dilema') or {}).get('vem') or [])
    return [poe('oficina/dilema.vem', (L + [[dia, k, dados]])[-T.VEM_MAX:])]


def traz_ef(E, q, lid, ate, ja=()):
    """quem vem de outro lugar tratar de um negócio vem DE VERDADE: fica em `lid` até o dia `ate` (ou até o negócio acabar: `_despede`), e volta para onde mora"""
    casa = _p(E, q).get('lugar')
    return [] if casa == lid or not _vivo(E, q) else [['pessoa', q, 'lugar', 'poe', lid]] + vem_ef(E, ate, 'c:casa', dict(quem=q, de=casa, para=lid), ja=ja)


def _despede(E, quem, lid):
    """o negócio acabou: quem veio de longe por ele volta hoje para casa"""
    L = copy.deepcopy((oc(E).get('oficina/dilema') or {}).get('vem') or []); vai = [v for v in L if v[1] == 'c:casa' and v[2]['quem'] in quem and v[2]['para'] == lid and not (_vivo(E, v[2]['quem']) and _fora(E, v[2]['quem']))]      # quem está preso ou na estrada volta no dia marcado
    if vai: _ap_mole(E, [poe('oficina/dilema.vem', [v for v in L if v not in vai])] + [['pessoa', v[2]['quem'], 'lugar', 'poe', v[2]['de']] for v in vai if _vivo(E, v[2]['quem']) and _p(E, v[2]['quem']).get('lugar') == lid], '(segredo do Mestre) quem veio de longe volta para casa', tipo='variedade')


def passo_pronto(E, k):
    """o passo da entrada com esta chave já pode sair? (mundo sem agenda: sempre)"""
    return all(d <= _dia(E) for d, x in (oc(E).get('oficina/ritmo') or {}).get('agenda') or [] if x == k)


def passo_saiu(E, k):
    """o passo aconteceu por um caminho que já cuidou da fila: só sai da agenda"""
    r = _r(E)
    if not any(x == k for _, x in r.get('agenda') or []): return []
    r['agenda'] = [x for x in r['agenda'] if x[1] != k]; r['ja'] = (r.get('ja') or []) + [k]
    return [poe('oficina/ritmo', r)]


def passo_ef(E, k, miuda=True):
    """o passo que NÃO é porta (uma frase, uma peça falsa, o vento) saiu: tira-o da agenda e ocupa a vez miúda da fila. None: a fila não deixa hoje"""
    import fila
    r = _r(E)
    if not any(x == k for _, x in r.get('agenda') or []): return []
    if not passo_pronto(E, k): return None
    if not fila.vez(E, 'oficina_viva', miuda=miuda): _ap_mole(E, fila.espera_ef(E, 'oficina_viva', miuda=miuda), '(segredo do Mestre) a oficina espera a vez', tipo='variedade'); return None
    r['agenda'] = [x for x in r['agenda'] if x[1] != k]; r['ja'] = (r.get('ja') or []) + [k]
    return [poe('oficina/ritmo', r)] + fila.marca_ef(E, 'oficina_viva', k, miuda=miuda)


def _na_rua(E):
    eu = estado.eu(E); return _fora(E, eu) or isinstance(_m(E, eu).get('viagem'), dict)


def porta_livre(E):
    import caixa
    r = oc(E).get('oficina/ritmo') or {}
    return bool(_eu(E)) and _dia(E) - r.get('ult', -999) >= T.RITMO['porta'] and len(caixa.abertos(E)) < T.RITMO['caixa'] and not _na_rua(E)


def _encomenda_aberta(E):
    import encomendas
    try: return encomendas.aberta(E, estado.eu(E)) is not None
    except (KeyError, TypeError): return False


def _pode(E, a):
    d = _dia(E); r = oc(E).get('oficina/ritmo') or {}
    return not _aberta(E, a) and (a not in ('volta', 'dilema') or d - r.get(a, -999) >= T.RITMO[a]) and (a != 'dilema' or not _encomenda_aberta(E))


_PASSO = [None]
def abre(E, k, area, de, pede, prazo, opcoes, padrao, reg, motivo='', mais=(), passo=None):
    """a porta se abre: um pedido na caixa e o registro, num evento só. None: não abriu, e nada se gravou.
    `prazo` em dias a contar de hoje; `area`: 'volta' | 'dilema' | 'visita' | 'passa'; `mais`: efeitos no mesmo evento"""
    import caixa, fila
    if not G.vale(E): return None
    eu = estado.eu(E); lugar = reg.get('lugar') or (_lid(E, eu) if area == 'visita' else None) or E['gente'][eu]['lugar']; reg = dict(reg, lugar=lugar)      # onde quem bateu espera: a letra vale ali
    motivo = '; '.join(x for x in (motivo, f'espera {estado.em(E, lugar)}: responde-se ali, em pessoa; de outro povoado só vale {padrao}, por recado; o prazo corre também com você na estrada ou preso') if x)
    d = _dia(E); r = _r(E); passo = passo or reg.get('passo') or _PASSO[0] or {'volta': 'volta_boa'}.get(area, area)
    if not passo_pronto(E, passo): return None
    prim = passo not in (r.get('ja') or []) and any(x == passo for _, x in r.get('agenda') or []); ef = []
    if prim:                                             # a PRIMEIRA vez de cada coisa da entrada passa pela fila comum
        if not fila.vez(E, 'oficina_viva'): _ap_mole(E, fila.espera_ef(E, 'oficina_viva'), '(segredo do Mestre) a oficina espera a vez', tipo='variedade'); return None
        ef += fila.marca_ef(E, 'oficina_viva', passo)
    xid = f"cx{((E['mundo'].get('seq') or {}).get('caixa') or 0) + 1:04d}"      # o id que o caixa.nova vai dar: com menos de 5 abertos ninguém vence antes
    r.update(ult=d, **{area: d}); r['agenda'] = [x for x in r.get('agenda') or [] if x[1] != passo]
    if prim: r['ja'] = (r.get('ja') or []) + [passo]
    ef += [poe('oficina/ritmo', r), poe_aberta(E, area, dict(reg, xid=xid, k=k, dia=d, eu=estado.eu(E)))] + list(mais)
    try: return caixa.nova(E, de, pede, d + prazo, opcoes, {l: [] for l in opcoes}, padrao, motivo=motivo, mais=ef)
    except SystemExit as x: FALHAS.append(str(x)); _nota(E, f'oficina: a porta não abriu ({x})', mestre=True); return None


def _fim_com(E, area, reg, letra):
    k = _CASA[area][0]; fim = list((oc(E).get(k) or {}).get('fim') or [])
    if letra is not None:
        x = [reg.get('k'), reg.get('iid'), _dia(E), letra] if area == 'volta' else [reg.get('k'), _dia(E), letra] + ([reg.get('como'), reg.get('de')] if area == 'dilema' else [])      # quem já veio com a mesma coisa fica em `vistas` (visita) e em peca/IID.voltas
        fim = (fim + [x])[-T.FIM_MAX:]
    return poe(f'{k}.fim', fim)


def fecha(E, area, reg, letra):
    """fecha a porta e a guarda no que já houve. Chamada ANTES do efeito: a porta não se resolve duas vezes"""
    _ap_mole(E, [poe_aberta(E, area, None), _fim_com(E, area, reg, letra)], '(segredo do Mestre) a porta da oficina se fecha', tipo='variedade')


def anota(E, area, reg, letra):
    """só guarda no que já houve, sem mexer na porta (a de agora pode já ser outra)"""
    if letra is not None: _ap_mole(E, [_fim_com(E, area, reg, letra)], '(segredo do Mestre) a oficina anota a resposta', tipo='variedade')


def _impedido(E, eu):
    """por que ele não pode agir em povoado nenhum agora (a estrada, a descida, a caça, a mão de alguém, a cela, a luta), ou None"""
    import sombra
    if (f := estado.fora(E, eu)): return f'você está {estado.em(E, f)}'
    if _na_rua(E): return 'você está preso'
    t = estado.luta_diz(E) or sombra.tranca(E); return str(t).replace(' Nada mudou.', '').rstrip('.') if t else None


def _saiu_da_porta(E, reg):
    """por que quem bateu já não espera (morreu, foi morar noutro lugar, levaram-no, já não é da casa), ou None. Quem só saiu por uns dias de estrada ou de caça volta: a letra é que espera por ele"""
    q = reg.get('quem') or reg.get('de')
    if q not in E['gente']: return None
    if not _vivo(E, q): return 'morreu'
    if _na_cela(E, q): return 'está numa cela'
    if (x := estado.preso_ou_sumido(E, q)): return 'caiu na mão de outros' if x[0] == 'cativo' else 'foi para longe'
    if reg.get('lugar') and _p(E, q).get('lugar') != reg['lugar']: return f"está {estado.em(E, _p(E, q)['lugar'])}"
    return 'já não é da casa' if reg.get('k') == 'passa' and legado and not legado.linha(E, q) else None


def _porta_vazia(E, a, reg, por):
    """A ÚNICA SAÍDA DA PORTA SEM QUEM BATEU: fecha sem letra, sem pena para ninguém, e diz-se por quê. O dia do aprendiz volta quando ele voltar"""
    q = reg.get('quem') or reg.get('de'); cx = (E['mundo'].get('caixa') or {}).get(reg['xid']); fecha(E, a, reg, None)
    _ap_mole(E, ([['mundo', 'caixa', reg['xid'], 'fim', 'poe', cx['padrao']]] if cx and cx.get('fim') is None else []) + (_de_la(legado, 'volta_a_porta_ef', E, reg, padrao=[]) if reg.get('k') == 'passa' else []), '(segredo do Mestre) a porta ficou sem quem bateu', tipo='variedade')
    _despede(E, [x for x in (q, reg.get('outro')) if x], reg.get('lugar')); return f"{_nome(E, q)} já não espera resposta ({por}): a porta fecha, e ninguém leva a mal."


# quem mais a letra põe em cena, além de quem bateu: tem de estar ali também (`antigo`, quem perdeu a peça à venda, se ainda vive)
USA = {('dois_filhos', 'a'): 'outro', ('dois_filhos', 'c'): 'outro', ('inocente', 'b'): 'era', ('assinada', 'a'): 'aprendiz', ('assinada', 'c'): 'aprendiz', ('a_venda', 'a'): 'antigo', ('selo', 'b'): 'outro', ('recruta', 'a'): 'rapaz', ('recruta', 'b'): 'rapaz'}


def _longe_da_porta(E, reg, letra):
    """A ÚNICA PERGUNTA DE PRESENÇA de uma letra, para volta, dilema, visita e dia: ele, quem bateu e quem mais a letra põe em cena, todos no lugar da porta e livres. A letra do silêncio vale por recado. A frase, ou None"""
    eu = estado.eu(E); lid = reg.get('lugar'); q = reg.get('quem') or reg.get('de'); cx = (E['mundo'].get('caixa') or {}).get(reg.get('xid')) or {}
    if letra == cx.get('padrao'): return None
    if (t := _impedido(E, eu)): return t
    if not lid: return None                                 # porta posta à mão, sem lugar
    ate = f", até o Dia {cx['prazo']}" if cx.get('prazo') else ''; so = f"; de longe só vale {cx['padrao']}, por recado" if cx.get('padrao') else ''
    if E['gente'][eu]['lugar'] != lid: return f"quem espera está {estado.em(E, lid)}{ate}, e você, {estado.em(E, E['gente'][eu]['lugar'])}{so}"
    outro = reg.get(USA.get((reg.get('k'), letra), ''))
    for k in (q, outro):
        if k not in E['gente'] or k == outro and reg.get('k') == 'a_venda' and not _vivo(E, k): continue
        if not _vivo(E, k): return f'{_nome(E, k)} morreu'
        if _fora(E, k) or _p(E, k).get('lugar') != lid: return f"{_nome(E, k)} não está aqui hoje{', e só com essa pessoa a letra vale' if k == outro else f': espere a volta{ate}'}"
    return None


def resolve(E, xid=None):
    """o que a resposta (ou o prazo) faz. Devolve as linhas"""
    out = []
    for a in ('volta', 'dilema', 'visita'):
        reg = copy.deepcopy(_aberta(E, a))
        if not reg or (xid and reg['xid'] != xid): continue
        if reg.get('letra'): continue                     # o dilema aceito espera a entrega (quem fecha é a marca)
        cx = (E['mundo'].get('caixa') or {}).get(reg['xid']); pad = (cx or {}).get('padrao') or T.RITMO['padrao']['passa' if reg['k'] == 'passa' else a]; fim = cx.get('fim') if cx else pad
        q = reg.get('quem') or reg.get('de'); por = _saiu_da_porta(E, reg)
        if fim is not None and reg.get('eu') != estado.eu(E): fecha(E, a, reg, None); _despede(E, [q, reg.get('outro')], reg.get('lugar')); continue      # morreu quem ouviu
        if por or fim == pad and cx and cx['prazo'] < _dia(E) and q in E['gente'] and _fora(E, q) and (por := 'saiu antes do prazo'): out.append(_porta_vazia(E, a, reg, por)); continue      # também antes da resposta: quem se foi não espera
        if fim is None: continue
        if fim != pad and (f := falta(E, reg, fim)): out.append(f'A letra {fim} já não cabia ({f}): vale {pad}.'); fim = pad      # a letra que não passou por `responde` (o caderno, o prazo) ouve a mesma pergunta
        try:
            if reg['k'] == 'passa': fecha(E, a, reg, fim); out += _de_la(legado, 'resolve', E, reg, fim, padrao=[]) or []
            elif a == 'visita': fecha(E, a, reg, fim); out += _res_visita(E, reg, fim)
            elif a == 'volta': fecha(E, a, reg, fim); out += _de_la(marca_viva, 'resolve', E, a, reg, fim, padrao=[]) or []
            else:      # a porta sai ANTES do efeito: o serviço de vários blocos vira o dia, e o dia não a pode resolver outra vez
                fecha(E, a, reg, None); out += _de_la(marca_viva, 'resolve', E, a, reg, fim, padrao=[]) or []
                x = _aberta(E, a)
                if not x: anota(E, a, reg, fim)      # aceito (a marca anota na entrega) ou só perguntado (a porta voltou): nada a anotar
        except SystemExit as x: FALHAS.append(str(x)); _nota(E, f'oficina: a porta não se resolveu ({x})', mestre=True)
        if not _aberta(E, a): _despede(E, [q, reg.get('outro')], reg.get('lugar'))
    return out


def _portas(E):
    if not porta_livre(E): return []
    C = []
    for f in (lambda: _de_la(legado, 'candidata', E), lambda: _de_la(marca_viva, 'candidata', E), lambda: _visita(E)):
        c = f()
        if c and _pode(E, c['area']) and passo_pronto(E, c.get('passo') or {'volta': 'volta_boa'}.get(c['area'], c['area'])): C.append(c)
    for c in sorted(C, key=lambda c: T.ORDEM.index(c['area'])):
        _PASSO[0] = c.get('passo')
        try:
            if c['area'] == 'visita': x = _abre_visita(E, c)
            else: x = _de_la(legado if c['area'] == 'passa' else marca_viva, 'abre_porta', E, c)
        finally: _PASSO[0] = None
        if x: return [x]
    return []


def falta(E, reg, letra):
    """por que a letra não cabe agora (uma frase), ou None: primeiro quem tem de estar ali, depois o que ela custa"""
    if (t := _longe_da_porta(E, reg, letra)): return t
    if reg.get('k') == 'passa': return _de_la(legado, 'falta', E, reg, letra)
    if reg.get('k') in T.VISITAS: return _falta_visita(E, reg, letra)
    return _de_la(marca_viva, 'falta', E, reg, letra)


# =====================================================================================================================
# A SEMANA: a casa, as bocas, os cantos
def semana(E, pid=None):
    """a paga da casa (a de sempre sem a casa que cresceu)"""
    pid = pid or estado.eu(E); x = _m(E, pid).get('oficina_x')
    if not isinstance(x, dict) or isinstance(_m(E, pid).get('emprestada'), dict) or not _m(E, pid).get('oficina_propria'): return 5
    return T.NIVEL[x.get('nivel', 1)]['semana']


def _penhor(E, pid): return next((n for n in (_m(E, pid).get('nos') or {}).values() if isinstance(n, dict) and n.get('casa') and not n.get('terra')), None)


def _comprou(E, x):
    """quem comprou a casa, enquanto vive: paga a semana, leva parte do balcão, e a obra da casa é dele"""
    q = (x or {}).get('vendida'); return q if q and _vivo(E, q) else None


def _casa_e_dele(E, eu):
    q = _comprou(E, ox(E, eu))
    if q: _nao(f'a casa é de {_nome(E, q)}: nela você não sobe, não troca canto nem abre filial.')


def _acerta_mortos(E, eu):
    """A ÚNICA PORTA POR ONDE UM SÓCIO MORTO SAI DA CASA (quem a comprou, quem tocava a de fora, quem sentava à mesa): chamada na morte, na virada, antes da paga da semana e antes de cada comando. Devolve o que se diz"""
    x = ox(E, eu); G_ = _toda_a_gente(E, eu); morto = lambda k: bool(k) and not _vivo(E, k); out = []
    if x:
        antes = copy.deepcopy(x); f = x.get('filial') or {}
        if morto(f.get('pid')): out.append(f"{_nome(E, f['pid'])}, que tocava a sua casa de fora, {estado.em(E, f['lid'])}, morreu: ela fecha."); x['filial'] = None
        for o in _obras(x):
            if o['k'] == 'filial' and morto(o['pid']): out.append(_perde_obra(E, x, o, f"{_nome(E, o['pid'])} morreu") + '.')
        if morto(x.get('vendida')): out.append(f"{_nome(E, x['vendida'])}, que comprou a sua casa, morreu: a casa volta a ser sua, e a paga da semana também; o que já veio fica."); x['vendida'] = None
        if x != antes and not _ap_mole(E, [marca(E, eu, 'oficina_x', x)], 'o que era com quem morreu', quem=(eu,)): return []
    if (L := [k for k in G_ if morto(k)]) and _ap_mole(E, sai_ef(E, L), 'quem morreu já não é da casa', quem=(eu,)): out += [f'{_nome(E, k)}, {G_[k][0].replace("_", " ")} da sua casa, morreu: o lugar à mesa fica vago.' for k in L]
    return out


def custo_semana(E, pid=None):
    """o que a casa custa por semana: a tela e a cobrança usam ESTA conta"""
    import mercado
    pid = pid or estado.eu(E); x = ox(E, pid) or _novo_ox(); lid = _lid(E, pid); casa = semana(E, pid); credor = carvao = pao = 0; L = []; paga = {}
    if _comprou(E, x): casa = 0; L.append((f'a casa ({_nome(E, x["vendida"])}, que a comprou, paga)', 0))
    elif _penhor(E, pid): credor = max(0, casa - 15); casa = 0; L.append(('a casa de penhor, além dos 15 que ela já tira', credor))
    else: L.append(('a casa', casa))
    if lid and tem_lado(E, 'brasa_velha', pid): carvao = max(1, math.ceil(5 * (mercado.preco(E, lid, 'carvão') or 2))); L.append(('o carvão da brasa', carvao))
    for lado, nome in (('fole_burro', 'a comida do burro'), ('mastim', 'a comida do mastim')):
        if tem_lado(E, lado, pid): pao += 3; L.append((nome, 3))
    n_bocas = 0
    for k, posto in da_casa(E, pid).items():
        if not na_casa(E, k, pid): continue                # quem está fora não come nem recebe
        n_bocas += 1; v = T.POSTO[posto][0]
        if v: paga[k] = v; L.append((f'{_nome(E, k)}, {posto.replace("_", " ")}', v))
    if n_bocas and tem_lado(E, 'mesa_comprida', pid): pao += n_bocas; L.append(('o pão da mesa comprida', n_bocas))
    return dict(total=casa + credor + carvao + pao + sum(paga.values()), casa=casa, credor=credor, carvao=carvao, pao=pao, paga=paga, L=L)


def _casa_ef(E, c, n, pid):
    lid = _lid(E, pid); ef = []
    v = (c['casa'] + c['carvao'] + c['pao']) * n
    if v: ef += [['pessoa', pid, 'moedas', 'soma', -v], ['estoque', lid, 'prata', 'soma', v]]
    if c['credor']:
        import reinos, reinos_leis
        cofre = (E['mundo'].get('fora') or {}).get(reinos_leis.QUI) is not None; q = c['credor'] * n
        ef += [['pessoa', pid, 'moedas', 'soma', -q], reinos.cofre_ef(reinos_leis.QUI, q) if cofre else ['estoque', lid, 'prata', 'soma', q]]
    return ef


def _bocas_ef(E, c, n, pid):
    lid = _lid(E, pid); ef = []; G_ = da_casa(E, pid)
    for k, v in c['paga'].items():
        q = v * n; ef.append(['pessoa', pid, 'moedas', 'soma', -q])
        ef.append(['estoque', lid, 'prata', 'soma', q] if T.POSTO[G_[k]][1] == 'lugar' else ['pessoa', k, 'moedas', 'soma', q])
    return ef


def desce(E, por='atraso', pid=None):
    """a casa desce um nível: grava o que `_baixa` diz. Devolve a frase"""
    pid = pid or estado.eu(E); x = ox(E, pid)
    if not x or x.get('nivel', 1) <= 1: return ''
    L, vao = _baixa(E, pid, x); n = x['nivel']; ef = []
    if por == 'atraso': nova_ = (_m(E, pid).get('oficina_paga') or _dia(E)) + T.QUEDA; x['atrasou'] = nova_; ef.append(['pessoa', pid, 'marca.oficina_paga', 'poe', nova_])
    ef.append(marca(E, pid, 'oficina_x', x)); ef += sai_ef(E, vao, ja=ef, pid=pid)
    t = f"a casa desce para {T.NIVEL[n]['nome']} (nível {n}): {'; '.join(L) or 'nada mais saiu'}"
    return t if _ap_mole(E, ef, f"{_nome(E, pid)}: {t}", onde=_lid(E, pid), quem=(pid,)) else ''


def atraso_diz(E, eu):
    """a paga vencida, na mesma frase em toda tela: desde quando, e o que cai em que dia. Sem atraso, vazio"""
    import oficina_propria
    a = _m(E, eu).get('oficina_paga'); n = nivel(E, eu) or 1
    if not isinstance(a, int) or _dia(E) < a: return ''
    return f'ATRASADA desde o Dia {a}; ' + (f'desce para o nível {n - 1} no Dia {a + T.QUEDA}' + (', e a obra aberta para' if (_m(E, eu).get('oficina_x') or {}).get('obra') else '') if n > 1 else f'perde-se no Dia {a + oficina_propria.PERDE}')


def paga_semana(E):
    """chamada pela oficina_propria.virada na semana vencida. False: vale a regra de hoje"""
    if not G.vale(E): return False
    eu = _eu(E)
    if not eu or not ox(E, eu) or isinstance(_m(E, eu).get('emprestada'), dict): return False
    for t in _acerta_mortos(E, eu): _nota(E, t)
    x = ox(E, eu); ate = _m(E, eu).get('oficina_paga'); hoje = _dia(E); lid = _lid(E, eu)
    c = custo_semana(E, eu); bolsa = E['gente'][eu]['moedas']; k = (hoje - ate) // M.SEMANA + 1; fixo = c['casa'] + c['credor']
    if bolsa >= fixo:
        n = k if c['total'] == 0 else min(k, bolsa // c['total']); so = n == 0; n = 1 if so else n
        if so:
            c2 = dict(c, carvao=0, pao=0, paga={})
            ef = _casa_ef(E, c2, 1, eu); L = []; vao = []
            for lado in ('brasa_velha', 'fole_burro', 'mastim'):
                if tem_lado(E, lado, eu): x['calado'][lado] = True; L.append(f'{_nome_lado(lado)} parou (`casa conserta {lado}`)')
            for b in c['paga']:
                d = x['deve'].get(b, 0) + 1
                if d >= 2:
                    L.append(f"{_nome(E, b)} foi embora: ficaram {d * c['paga'][b]} de prata por pagar"); vao.append(b)
                else: x['deve'][b] = d; L.append(f"{_nome(E, b)} ficou sem a paga ({c['paga'][b]} de prata): mais uma semana assim, vai embora")
            ef.append(marca(E, eu, 'oficina_x', x)); ef += sai_ef(E, vao, ja=ef); pago = fixo
            t = f"a bolsa só deu a casa: {pago} de prata" + (('. ' + '; '.join(L)) if L else '')
        else:
            ef = _casa_ef(E, c, n, eu) + _bocas_ef(E, c, n, eu); pago = c['total'] * n
            if x.get('deve'): x['deve'] = {}; ef.append(marca(E, eu, 'oficina_x', x))
            t = f"a casa: {estado.tantos(n, 'semana')} paga{'s' if n > 1 else ''}, {pago} de prata" + (' (' + ', '.join(f'{nm} {v}' for nm, v in c['L'] if v) + ' por semana)' if len(c['L']) > 1 else '')
        ef.append(['pessoa', eu, 'marca.oficina_paga', 'poe', ate + M.SEMANA * n])
        q = _comprou(E, x); v = min(semana(E, eu) * n, E['gente'][q]['moedas']) if q else 0      # quem comprou paga a semana da casa
        if v: ef += [['pessoa', q, 'moedas', 'soma', -v], ['estoque', lid, 'prata', 'soma', v]]
        if _ap_mole(E, ef, f"{_nome(E, eu)} paga a casa, {estado.em(E, lid)}: {pago} de prata", onde=lid, quem=(eu,)) and pago: _nota(E, t[0].upper() + t[1:] + '.')      # nada pago, nada a dizer
        return True
    if hoje - ate >= T.QUEDA and x['nivel'] > 1:
        t = desce(E, 'atraso', eu)
        if t: _nota(E, f"A paga da casa atrasou {T.QUEDA} dias (faltavam {max(0, fixo - bolsa)} de prata): {t}. Continua {atraso_diz(E, eu)}.")
        return True
    if x.get('atrasou') != ate:                            # o dia em que a paga falha se diz, uma vez por vencimento
        x['atrasou'] = ate
        if _ap_mole(E, [marca(E, eu, 'oficina_x', x)], f'{_nome(E, eu)} não tem a paga da casa', quem=(eu,)): _nota(E, f"A bolsa não deu a paga da casa: faltam {fixo - bolsa} de {fixo} de prata. {atraso_diz(E, eu)}.")
    return x['nivel'] > 1


def _nome_lado(lado): return T.CANTO[T.LADO_DE[lado]][lado][0]
def _par_lado(lado, o, a): return a if _nome_lado(lado).startswith('a ') else o      # a palavra que concorda com o nome do canto


# =====================================================================================================================
# A OBRA DA CASA: subir, o canto, a filial
def _pode_na_casa(E, eu, o_que):
    p = estado.presente(E, eu, o_que); m = _m(E, eu); lid = m.get('oficina_propria')
    if not lid: _nao('não há oficina própria: primeiro `oficina_propria.py ergue`.')
    if isinstance(m.get('emprestada'), dict): _nao('a bancada é emprestada: a casa de outro não se mexe.')
    if p['lugar'] != lid: _nao(f'isto se faz na casa, {estado.em(E, lid)}.')
    return p, lid


TREINADO = 4      # tabelas.MAESTRIAS: o degrau Treinado (o oficial, o caixeiro que se fez na casa e o aprendiz do nível 4)


def feito(E, n):
    """(cumpriu?, o que falta) para subir ao nível n"""
    import nome_lamina
    eu = estado.eu(E); obras = [it for it in _itens(E).values() if it.get('feito_por') == eu]
    maior = max([it['cat'] for it in obras] + [-1])
    if n == 2:
        v = sum(1 for it in obras if (oc(E).get('lamina') or {}).get(it['id'], {}).get('como') == 'comprada' or any('comprou' in h for h in it.get('historia') or []) or it.get('onde') and not it.get('dono'))
        return v >= 5, f'faltam {estado.tantos(max(0, 5 - v), "peça sua vendida", "peças suas vendidas")}'
    if n == 3:
        boca = any(_dia(E) - d >= 28 for k, (_, d) in _toda_a_gente(E, eu).items() if k in da_casa(E, eu))
        return maior >= 2 and boca, ' e '.join((['uma Rara da sua mão'] if maior < 2 else []) + ([] if boca else ['alguém comendo à mesa há 28 dias']))
    if n == 4:
        ok = maior >= 3 or any((_p(E, k).get('maestria') or {}).get('forja', 0) >= TREINADO for k, v in da_casa(E, eu).items() if v == 'aprendiz')
        return ok, 'uma Épica da sua mão, ou um aprendiz Treinado'
    if (E['gente'][eu].get('marca') or {}).get('escola', {}).get('nunca5'): return False, 'nada o abre mais: souberam que você assinou a obra de um aprendiz'
    ok = maior >= 4 or oc(E).get(f'oficina/acima/{eu}') == 'ensinou' or any(f[0] == 'passa' and f[2] == 'a' for f in (oc(E).get('oficina/visita') or {}).get('fim') or [])      # o que ele disse em voz alta não se esquece
    return ok, 'uma Única da sua mão, ou o dia em que alguém que você ensinou o passar e você o disser em voz alta'


def _pedras(E):
    m = _mod('tabelas_materiais'); return getattr(m, 'MATERIAL', None) if m else None


def _falta_bens(p, bens): return {b: n - (p.get('carga') or {}).get(b, 0) for b, n in bens.items() if (p.get('carga') or {}).get(b, 0) < n}


def _paga_obra(E, eu, lid, prata, bens):
    p = E['gente'][eu]
    if p['moedas'] < prata: _nao(f'custa {prata} de prata, e há {p["moedas"]}.')
    f = _falta_bens(p, bens)
    if f: _nao(f'faltam na carga: {_bens_diz(f)}.')
    return ([['pessoa', eu, 'moedas', 'soma', -prata], ['estoque', lid, 'prata', 'soma', prata]] if prata else []) + [['pessoa', eu, 'carga.' + b, 'soma', -n] for b, n in bens.items()]


def _onde_esta(E, eu, o):
    """a obra o, onde estiver hoje: ('aberta' | 'guardada' | 'com a casa perdida' | None, o registro dela)"""
    m = _m(E, eu); x = m.get('oficina_x') or {}; p = (m.get('oficina_x_perdida') or {}).get('x') or {}; c = _obra_chave(o)
    for onde, L in (('aberta', [x.get('obra')]), ('guardada', x.get('guardadas') or []), ('com a casa perdida', _obras(p))):
        for g in L:
            if g and _obra_chave(g) == c: return onde, g
    return None, None


def _trabalha(E, eu, n, texto):
    """anda a obra aberta da casa. Diz PRONTO só do que ficou pronto; se a noite a levou no meio, para no bloco em que se soube e diz onde ela está"""
    o = ox(E, eu)['obra']; f0 = o['feitos']; total = o['blocos']; n = min(n or total - f0, total - f0); foi = [0]; feita = []

    def mais(i):
        y = ox(E, eu); z = y['obra']; z['feitos'] += 1; foi[0] += 1
        if z['feitos'] >= total: _pronta(y, z); feita.append(1)
        return [marca(E, eu, 'oficina_x', y)]
    vale = lambda: None if _onde_esta(E, eu, o)[0] == 'aberta' else 'a casa já não é sua' if not _lid(E, eu) else 'a casa desceu um nível nesta noite'
    k, pq = anda(E, eu, n, 'servico', mais, vale, esforco='pesado', texto=texto); f = f0 + foi[0]; x = ox(E, eu) or {}; niv = nivel(E, eu); onde, g = _onde_esta(E, eu, o); nome = _obra_nome(E, o)
    out = [f"{_nome(E, eu)} trabalha {estado.tantos(k, 'bloco')}: {f} de {total}" + (f". {'O corpo avisa' if feita else 'PAROU'}: {str(pq).rstrip('.')}." if pq else '.')]
    if feita:
        ficou = o['k'] == 'nivel' and niv == o['n'] or o['k'] == 'canto' and niv and o['lado'] in (x.get('canto') or {}).values() or o['k'] == 'filial' and bool(niv and x.get('filial'))
        if not ficou: out.append(f"{nome[0].upper() + nome[1:]} ficou de pé, e na mesma noite " + ('a casa se perdeu.' if not _lid(E, eu) else f"a casa desceu: é agora {T.NIVEL[niv or 1]['nome']} (nível {niv or 1})."))
        else: out.append('PRONTO.' + (f" A casa é agora {T.NIVEL[niv]['nome']} (nível {niv})." if o['k'] == 'nivel' else f' {nome[0].upper() + nome[1:]} está de pé.'))
        out += [f"A obra guardada já pode seguir ({_obra_nome(E, g_)}, {_obra_feito(g_)}): `oficina_viva.py {_obra_cmd(g_)}`." for g_ in x.get('guardadas') or [] if o['k'] == 'nivel' and niv >= g_['nivel']]
    elif onde == 'aberta': out.append(f"{'Falta' if total - f == 1 else 'Faltam'} {total - f}, e o que se fez está guardado: `oficina_viva.py {_obra_cmd(o)}` segue.")
    elif onde == 'guardada': out.append(f'A obra ficou guardada: {_obra_parada(E, g)}.')
    elif onde: out.append(f"A casa já não é sua, e a obra ficou com ela ({nome}, {_obra_feito(g)}): se a casa voltar até o Dia {_m(E, eu)['oficina_x_perdida']['ate']}, a obra volta guardada.")
    else: out.append(f'A obra ({nome}) já não existe: perderam-se {_obra_perde(dict(o, feitos=f))}.')
    return out


def _pronta(x, o):
    if o['k'] == 'nivel':
        x['nivel'] = o['n']
        if o.get('pedra'): x['pedra'] = o['pedra']
    elif o['k'] == 'canto':
        ordem = list(x['canto']) + [o['canto']]; _tira_canto(x, o['canto']); x['canto'][o['canto']] = o['lado']; x['canto'] = {c: x['canto'][c] for c in dict.fromkeys(ordem)}      # o lado trocado fica na vez do velho
        if o['lado'] == 'mesa_comprida': x['mesa'] = o['dia']
    else: x['filial'] = dict(lid=o['lid'], pid=o['pid'])
    x['obra'] = None


def _abre_obra(E, eu, lid, obra, prata, bens, linha, paga_em=None):
    """paga e abre: a obra leva escrito o que custou e o nível da casa que a aguenta"""
    ef = _paga_obra(E, eu, paga_em or lid, prata, bens); x = ox(E, eu) or _novo_ox(); obra = dict(obra, feitos=0, prata=prata, bens=bens, nivel=x.get('nivel', 1))
    x['obra'] = obra; x['pagou'] = x.get('pagou', 0) + prata
    estado.aplica(E, 'servico', ef + [marca(E, eu, 'oficina_x', x)], onde=lid, quem=[eu], texto=linha)
    return [linha + f": {prata} de prata" + (f' e {_bens_diz(bens)}' if bens else '') + f", {estado.tantos(obra['blocos'], 'bloco pesado', 'blocos pesados')}."]


def _retoma(E, eu, x, k, alvo):
    """esta obra já está paga? None: não. Aberta, ou guardada e a casa já a aguenta: as linhas (e ela fica aberta). Outra obra aberta, ou guardada que a casa ainda não aguenta: a recusa diz qual e como"""
    o = (x or {}).get('obra')
    if o and _obra_chave(o) == (k, alvo): return []
    if o: _nao(f"há outra obra aberta na casa ({_obra_nome(E, o)}, {_obra_feito(o)}): termine-a (`{_obra_cmd(o)}`) ou largue-a (`casa larga`).")
    g = next((g for g in (x or {}).get('guardadas') or [] if _obra_chave(g) == (k, alvo)), None)
    if not g: return None
    if x['nivel'] < g['nivel']: _nao(f"essa obra está guardada: {_obra_parada(E, g)}. Suba a casa (`casa sobe`), ou largue-a (`casa larga`).")
    if k == 'canto' and g['canto'] not in x['canto'] and len(x['canto']) >= T.NIVEL[x['nivel']]['cantos']: _nao(f"essa obra está guardada ({_obra_feito(g)}), e a casa já tem os {T.NIVEL[x['nivel']]['cantos']} cantos que aguenta: suba a casa, ou largue-a (`casa larga`).")
    x['obra'] = g; x['guardadas'] = [y for y in x['guardadas'] if y != g]
    estado.aplica(E, 'servico', [marca(E, eu, 'oficina_x', x)], onde=_lid(E, eu), quem=[eu], texto=f'{_nome(E, eu)} volta a uma obra que estava parada')
    return [f"A obra que estava guardada volta a andar: {_obra_nome(E, g)}, {_obra_feito(g)}, sem pagar outra vez."]


def diz_nivel(E, n, lid):
    """o que o nível n muda AQUI, com o preço"""
    import oficio
    N = T.NIVEL[n]; c = N['custa']; b = oficio.banca(E, lid, 'forja'); g = max(0, N['banca'] - (b or 0))
    bens = dict(c['bens'])
    return (f"{N['nome']} (nível {n}): {c['prata']} de prata, {c['blocos']} blocos pesados" + (f', {_bens_diz(bens)}' if bens else ', uma matéria com nome, Épica ou melhor') +
            f"; {estado.tantos(N['cantos'], 'canto')}, {estado.tantos(N['bocas'], 'boca')} à mesa, {N['semana']} de prata por semana; aqui a bancada " +
            (f'ganha +{g}' if g else 'não muda (a do lugar já é tão boa)') + f'. Antes: {N["feito"]}.')


def _com_sim(a):
    """(as palavras sem o `sim`, veio o `sim`?): o que custa caro diz o preço primeiro, e só com `sim` se paga"""
    return [y for y in a if y != 'sim'], 'sim' in a


def _lado_diz(E, eu, t):
    """o que um lado faz, com o número da casa de hoje"""
    n = nivel(E, eu) or 1; return t.format(parede=_vagas_parede(E, eu), sobe='duas categorias' if n >= 4 else 'uma categoria') if t else t


def _lado_preco(E, eu, lado):
    nome, prata, blocos, bens, faz, cobra, cala = T.CANTO[T.LADO_DE[lado]][lado]
    return f"{nome}: {prata} de prata, {estado.tantos(blocos, 'bloco pesado', 'blocos pesados')}, {_bens_diz(bens)}. Faz: {_lado_diz(E, eu, faz)}. Cobra: {_lado_diz(E, eu, cobra)}." + (f' Cala: {cala}.' if cala else '')


def c_sobe(E, eu, a):
    p, lid = _pode_na_casa(E, eu, 'mexer na casa'); _casa_e_dele(E, eu); a, sim = _com_sim(a)
    n = _num(a[0]) if a else None
    x = ox(E, eu)
    alvo = (x or {}).get('nivel', 1) + 1; out = _retoma(E, eu, x, 'nivel', alvo)
    if out is None:
        if alvo > 5: _nao('a casa já é o que pode ser.')
        teto = oc(E).get(f'oficina/teto/{lid}')
        if isinstance(teto, int) and alvo > teto: _nao('aqui a casa não passa do que é: o lugar não aguenta.')
        ok, f = feito(E, alvo)
        if not ok: _nao(f'para {T.NIVEL[alvo]["nome"]} falta: {f}.')
        if not sim: return diz_nivel(E, alvo, lid) + ' Começa com `oficina_viva.py casa sobe sim`. Nada mudou.'
        c = T.NIVEL[alvo]['custa']; obra = dict(k='nivel', n=alvo, blocos=c['blocos']); bens = dict(c['bens'])
        if alvo == 5:
            P = _pedras(E)
            if not P: _nao('falta quem conheça pedra que aguente: ninguém daqui sabe nomeá-la.')
            pedra_ = next((b for b, q in (p.get('carga') or {}).items() if q >= 1 and b.partition(':')[0] in P and int(b.partition(':')[2] or 0) >= 3), None)
            if not pedra_: _nao('falta a pedra: uma matéria com nome, Épica ou melhor, na carga.')
            obra['pedra'] = pedra_.partition(':')[0]; bens[pedra_] = 1
        out = _abre_obra(E, eu, lid, obra, c['prata'], bens, f"{p['nome']} começa {T.NIVEL[alvo]['nome']}")
    return '\n'.join(out + _trabalha(E, eu, n, f"{p['nome']} levanta a casa"))


def c_canto(E, eu, a):
    a, sim = _com_sim(a)
    if not a: return 'Os lados (de cada par, a casa tem um; `casa canto LADO` diz o preço, e com `sim` começa):\n' + '\n'.join(f'  {l}: {_lado_preco(E, eu, l)}' for l in T.LADO_DE)
    if a[0] not in T.LADO_DE: _nao('os lados são: ' + ', '.join(T.LADO_DE) + ' (`casa canto` diz o que cada um custa).')
    p, lid = _pode_na_casa(E, eu, 'mexer na casa'); _casa_e_dele(E, eu); lado = a[0]; canto = T.LADO_DE[lado]; x = ox(E, eu)
    n = _num(a[1]) if len(a) > 1 else None
    nome, prata, blocos, bens, faz, cobra, cala = T.CANTO[canto][lado]
    y = x or _novo_ox(); troca = y['canto'].get(canto); out = None if troca == lado else _retoma(E, eu, x, 'canto', lado)
    if out is None:
        if y['canto'].get(canto) == lado: _nao(f'{nome} já está de pé' + (f' ({_par_lado(lado, "calado", "calada")}: `casa conserta {lado}`)' if y['calado'].get(lado) else '') + '.')
        if canto not in y['canto'] and len(y['canto']) >= T.NIVEL[y['nivel']]['cantos']: _nao(f"a casa de nível {y['nivel']} aguenta {estado.tantos(T.NIVEL[y['nivel']]['cantos'], 'canto')}: suba a casa, ou troque o lado de um que já há.")
        if not sim: return _lado_preco(E, eu, lado) + (f" No lugar {estado.de_nome(_nome_lado(troca))}, que sai{_tira_canto(copy.deepcopy(y), canto)}." if troca else '') + f' Começa com `oficina_viva.py casa canto {lado} sim`. Nada mudou.'
        out = _abre_obra(E, eu, lid, dict(k='canto', canto=canto, lado=lado, blocos=blocos, dia=_dia(E)), prata, bens, f"{p['nome']} começa {nome}")
        out.append(f'O que faz: {_lado_diz(E, eu, faz)}. O que cobra: {_lado_diz(E, eu, cobra)}.')
    return '\n'.join(out + _trabalha(E, eu, n, f"{p['nome']} trabalha num canto da casa"))


def c_larga(E, eu, a):
    p, lid = _pode_na_casa(E, eu, 'largar a obra'); x = ox(E, eu); L = _obras(x)
    if not L: _nao('não há obra aberta nem guardada na casa.')
    o = L[0]; nome = _obra_nome(E, o)
    if a != ['sim']: return f"Largar a obra ({nome}: {_obra_feito(o)}{', guardada' if o != x.get('obra') else ''}) perde {_obra_perde(o)}. Larga-se com `oficina_viva.py casa larga sim`. Nada mudou."
    t = _perde_obra(E, x, o, 'Largada'); estado.aplica(E, 'servico', [marca(E, eu, 'oficina_x', x)], onde=lid, quem=[eu], texto=f"{p['nome']} larga a obra da casa")
    return t + '.'


def c_desce(E, eu, a):
    p, lid = _pode_na_casa(E, eu, 'mexer na casa'); _casa_e_dele(E, eu); x = ox(E, eu)
    if nivel(E, eu) <= 1 or not x: _nao('a casa já está no primeiro degrau.')
    leva = ''.join(' ' + t for k in _baixa(E, eu, copy.deepcopy(x))[1] if (l := _de_la(legado, 'linha', E, k)) and (t := _de_la(legado, 'leva_diz', E, l, True)))
    if a != ['sim']: return f"Descer para {T.NIVEL[x['nivel'] - 1]['nome']} (nível {x['nivel'] - 1}), e nada se devolve: {'; '.join(_baixa(E, eu, copy.deepcopy(x))[0]) or 'nada mais sai'}.{leva} Desce-se com `oficina_viva.py casa desce sim`. Nada mudou."
    t = desce(E, 'querer', eu)
    return t[0].upper() + t[1:] + '. Nada se devolve.' if t else 'A casa não desceu: nada mudou.'


def c_conserta(E, eu, a):
    if not a or a[0] not in T.LADO_DE: _nao('use: `casa conserta LADO`.')
    p, lid = _pode_na_casa(E, eu, 'consertar o canto'); lado = a[0]; x = ox(E, eu); nome = _nome_lado(lado)
    if not x or lado not in x['canto'].values(): _nao('esse lado não está na casa.')
    c = x['calado'].get(lado)
    if c is None or (c is not True and _dia(E) >= c): _nao(f'{nome} não está {_par_lado(lado, "calado", "calada")}.')
    if c is not True: _nao(f'{nome} volta {_par_lado(lado, "sozinho", "sozinha")} no Dia {c}.')
    total, bens = T.CONSERTA[lado]
    f = _falta_bens(p, bens)
    if f: _nao(f'faltam na carga: {_bens_diz(f)}.')
    feito_ = (x.get('consertando') or {}).get(lado, 0); resta = total - feito_; foi = [0]; nao = []; pronto = []
    esta = lambda: nivel(E, eu) and lado in (_m(E, eu).get('oficina_x') or {}).get('canto', {}).values()

    def mais(i):
        y = ox(E, eu); n = feito_ + i + 1; ef = []
        if n >= total and (f_ := _falta_bens(_p(E, eu), bens)): nao.append(f'faltam na carga: {_bens_diz(f_)}'); n = total - 1      # a noite levou a matéria: o último bloco repete-se
        if n < total: y['consertando'] = dict(y.get('consertando') or {}, **{lado: n})
        else:
            y['calado'].pop(lado, None); (y.get('consertando') or {}).pop(lado, None); pronto.append(1)
            if lado == 'mesa_comprida': y['mesa'] = _dia(E)
            ef = [['pessoa', eu, 'carga.' + b, 'soma', -q] for b, q in bens.items()]
        foi[0] = n - feito_; return [marca(E, eu, 'oficina_x', y)] + ef
    k, pq = anda(E, eu, resta, 'servico', mais, lambda: None if esta() else 'a casa já não é sua' if not _lid(E, eu) else 'a casa já não tem esse canto', esforco='leve', texto=f"{p['nome']} conserta {nome}")
    if not esta(): return f"{nome}: " + ('o conserto acabou, e na mesma noite ' if pronto else f"passaram {estado.tantos(k, 'bloco')}, e o conserto ficou sem objeto: nesta noite ") + ('a casa se perdeu, e já não é sua.' if not _lid(E, eu) else 'a casa desceu um nível, e esse canto saiu dela.') + ('' if pronto or not bens else f' A matéria ({_bens_diz(bens)}) não se gastou.')
    if pronto: return f'{nome}: volta a valer.' + (f" O corpo avisa: {str(pq).rstrip('.')}." if pq else '')
    f = feito_ + foi[0]
    return f'{nome}: {f} de {estado.tantos(total, "bloco")}. PAROU: {str(nao[-1] if nao else pq).rstrip(".")}. {"Falta" if total - f == 1 else "Faltam"} {total - f}. Siga com `oficina_viva.py casa conserta {lado}`; a matéria só se gasta no fim.'


def c_filial(E, eu, a):
    p, lid = _pode_na_casa(E, eu, 'abrir a casa de fora'); _casa_e_dele(E, eu)
    a, sim = _com_sim(a)
    if len(a) < 2: _nao('use: `casa filial LUGAR PESSOA`.')
    outro, q = a[0], _acha(E, a[1]); n = _num(a[2]) if len(a) > 2 else None
    x = ox(E, eu)
    aberta = next((o for o in _obras(x) if o['k'] == 'filial'), None)
    if aberta and (outro, q) != (aberta['lid'], aberta['pid']): _nao(f"a casa de fora que você já pagou é {estado.em(E, aberta['lid'])}, com {_nome(E, aberta['pid'])}: `{_obra_cmd(aberta)}` segue, ou `casa larga`.")
    out = _retoma(E, eu, x, 'filial', (outro, q))
    if out is None:
        if nivel(E, eu) < 4: _nao('a casa de fora é para a Forja Falada (nível 4).')
        if (x or {}).get('filial'): _nao('já há uma casa de fora.')
        l = E['lugares'].get(outro)
        if not l or outro == lid or not l.get('pop'): _nao('a casa de fora se abre em outro povoado.')
        o = _p(E, q); import gente
        if not _vivo(E, q) or o.get('jogador') or _crianca(o) or not ((p.get('lacos') or {}).get(q) in ('irmão', 'parente', 'cônjuge', 'aprendiz', 'jurado') or gente.opiniao(E, q, eu)[0] >= 3):
            _nao('ela precisa de UMA pessoa de confiança: irmão, parente, aprendiz formado, ou quem o tem em muito boa conta.')
        if _fora(E, q) or o.get('lugar') not in (lid, outro): _nao(f"{_nome(E, q)} está {estado.em(E, estado.onde(E, q))}: combina-se com essa pessoa aqui, ou por carta se ela já mora {estado.em(E, outro)}.")
        if p['moedas'] < T.FILIAL['prata']: _nao(f"custa {T.FILIAL['prata']} de prata, e há {p['moedas']}.")
        if not sim: return f"A casa de fora, {estado.em(E, outro)}: {T.FILIAL['prata']} de prata e {T.FILIAL['blocos']} blocos pesados; {_nome(E, q)} fica com {round(100 * T.FILIAL['parte'])}% de cada venda dali. Começa com `oficina_viva.py casa filial {a[0]} {a[1]} sim`. Nada mudou."
        out = _abre_obra(E, eu, lid, dict(k='filial', lid=outro, pid=q, blocos=T.FILIAL['blocos']), T.FILIAL['prata'], {}, f"{p['nome']} abre a casa de fora, {estado.em(E, outro)}, com {_nome(E, q)}", paga_em=outro)
        out.append(f"{_nome(E, q)} fica com {round(100 * T.FILIAL['parte'])}% de cada venda dali.")
    return '\n'.join(out + _trabalha(E, eu, n, f"{p['nome']} prepara a casa de fora"))


# =====================================================================================================================
# QUEM TRABALHA ALI
def _serve_posto(E, q, posto, eu):
    """por que a pessoa não serve ao posto, ou None"""
    import oficio
    o = _p(E, q); idade = o.get('idade'); papel = o.get('papel'); mf = max(oficio.mao(o, f) for f in ('forja', 'couro', 'encanto'))
    if not _vivo(E, q) or o.get('jogador'): return 'não há essa pessoa para chamar'
    if posto == 'fogueiro':
        if not ((_crianca(o) and (idade or 0) >= 10) or papel == 'ancião' or (idade or 0) >= 60): return 'fogueiro é criança de 10 para cima, ou ancião'
        if _crianca(o):
            import gente
            pais = [k for k, v in (o.get('lacos') or {}).items() if v in ('pai', 'mãe') and _vivo(E, k)]
            if not pais or any(gente.opiniao(E, k, eu)[0] < 0 for k in pais): return 'os pais não dão licença'
        return None
    if _crianca(o) and posto != 'aprendiz': return 'criança não serve a esse posto'
    if posto == 'aprendiz':
        if not 12 <= (idade or 20) <= 45: return 'aprendiz tem de 12 a 45 anos'
        if oficio.mao(o, 'forja') > 1: return 'quem já tem essa mão não senta para aprender'
    elif posto == 'oficial':
        if mf < TREINADO: return 'oficial é quem já tem mão (Treinado para cima) em forja, couro ou encanto'
        if (o.get('marca') or {}).get('oficina_propria') or papel == 'ferreiro': return 'tem porta própria'
    elif posto == 'caixeiro':
        if papel not in ('mercador', 'taverneiro', 'escriba') and not (o.get('marca') or {}).get('balanca') and not _de_la(legado, 'aprendeu', E, q, 'balança', padrao=False): return 'caixeiro é mercador, taverneiro ou escriba'
    elif posto == 'vigia':
        if papel not in ('guarda', 'aventureiro', 'caçador') or o.get('nivel', 1) < 10: return 'vigia é guarda, aventureiro ou caçador de nível 10 para cima'
    elif posto == 'mao_velha':
        if not (papel == 'ferreiro' and (idade or 0) >= 55): return 'mão velha é ferreiro de 55 anos para cima'
    return None


def c_posto(E, eu, a):
    import fala, gente
    if len(a) < 2 or a[1] not in T.POSTO or (len(a) == 3 and a[2] != 'sim') or len(a) > 3: _nao('use: `casa posto PESSOA aprendiz|oficial|caixeiro|vigia|fogueiro|mao_velha` (e `sim` para pedir).')
    p, lid = _pode_na_casa(E, eu, 'chamar gente'); q = _acha(E, a[0]); posto = a[1];
    if q in da_casa(E, eu): _nao(f'{_nome(E, q)} já come à sua mesa.')
    if _vivo(E, q) and (_fora(E, q) or _p(E, q).get('lugar') != lid): _nao(f"{_nome(E, q)} não está aqui: chama-se em pessoa, {estado.em(E, lid)}.")
    nao = _serve_posto(E, q, posto, eu)
    if not nao and posto == 'aprendiz' and legado and getattr(legado, 'pode_aprender', None): nao = legado.pode_aprender(E, q)
    if nao: _nao(f'{_nome(E, q)}: {nao}'.rstrip('.') + '.')
    if (nao := _cabe_mais_um(E, eu, posto)): _nao(nao + '.')
    v, para, faz, defeito = T.POSTO[posto]; defeito = defeito.format(metal=_metal_do_mes(E, lid)); custo = f"{v} de prata por semana" if v else 'sem paga fixa: 10% de cada venda dele'
    chave = f'oficina|posto|{q}|{posto}'; como = f'oficina_viva.py casa posto {a[0]} {posto}'      # o que a recusa manda fazer primeiro: mostrar, sem o `sim`
    if len(a) != 3:
        c = fala.conta(E, eu, q, 'médio')
        return fala.mostra(E, eu, chave, c, fala.diz_conta(E, c) + f'\n{_nome(E, q)} como {posto.replace("_", " ")}: {custo}. Faz: {faz}. O defeito: {defeito}. Pede-se com `casa posto {a[0]} {posto} sim`.')
    adiantado = v if p['moedas'] >= v else 0
    ef = entra_ef(E, q, posto) + (([['pessoa', eu, 'moedas', 'soma', -adiantado]] + ([['estoque', lid, 'prata', 'soma', adiantado]] if para == 'lugar' else [['pessoa', q, 'moedas', 'soma', adiantado]])) if adiantado else [])
    r, txt = fala.pede(E, eu, q, 'médio', f'que venha trabalhar na casa como {posto.replace("_", " ")}', efeitos_bem=ef, efeitos_preco=ef, chave=chave, como=como,
                       preco_diz=f'a primeira semana adiantada ({adiantado} de prata)' if adiantado else 'a palavra de que a paga não atrasa')
    return txt + (f'\n{_nome(E, q)} fica: {custo}.' if r['ganhou'] else f'\n{_nome(E, q)} não vem.')


def c_solta(E, eu, a):
    if not a: _nao('use: `casa solta PESSOA`.')
    p, lid = _pode_na_casa(E, eu, 'mandar embora'); q = _acha(E, a[0]); x = ox(E, eu) or _novo_ox(); posto = da_casa(E, eu).get(q)
    if not posto: _nao('essa pessoa não é da casa.')
    if posto == 'aprendiz' and getattr(legado, 'c_solta', None): return legado.c_solta(E, a)
    if len(a) > 1: _nao('sobrou palavra em "casa solta".')
    import gente
    devo = x['deve'].get(q, 0) * T.POSTO[posto][0]; aqui = na_casa(E, q, eu); paga = min(devo, p['moedas']) if aqui else 0
    ef = sai_ef(E, q) + ([['pessoa', eu, 'moedas', 'soma', -paga], ['pessoa', q, 'moedas', 'soma', paga]] if paga else [])
    if devo > paga: ef += gente.lembra(E, q, eu, 'mandou-me embora sem pagar o que devia', -2)
    estado.aplica(E, 'servico', ef, onde=lid, quem=[eu, q], texto=f"{_nome(E, q)} sai da casa de {p['nome']}")
    return (f'{_nome(E, q)} sai da casa.' if aqui else f'{_nome(E, q)} não está aqui: quando voltar, já não é da casa.') + (f' Levou {paga} de prata que se devia.' if paga else '') + (f' Ficaram {devo - paga} por pagar, e isso fica na memória.' if devo > paga else '')


# =====================================================================================================================
# O BALCÃO
_VENDE = ('arma', 'armadura', 'escudo', 'ferramenta', 'foco', 'amuleto')


def _vagas_parede(E, eu): return 3 + 2 * nivel(E, eu)
def _na_arca(E, eu): return {i for _, a in arcas_dele(E, eu) for i in a.get('pecas') or []}
def na_arca_diz(E, eu, iid): return f"{_itens(E)[iid]['nome']} está na arca (`casa retira {iid}`)." if iid in _na_arca(E, eu) else ''


def _sua_peca(E, eu, iid):
    it = _itens(E).get(iid)
    if (t := fora_da_mao(E, eu, iid)): _nao(t + '.')
    if not it or it.get('dono') != eu or it.get('tipo') not in _VENDE: _nao('essa peça não é sua, ou não é coisa de balcão.')
    if it.get('uso'): _nao(f"{it['nome']} está em uso: guarde antes (`ato.py tirar {iid}`).")
    if it.get('maldita'): _nao(f"{it['nome']} tem algo de errado: não se põe à venda.")
    if it['dur'][0] <= 0: _nao(f"{it['nome']} está quebrada.")
    if any(o.get('item') == iid for o in E['itens'].get('obras', {}).values()): _nao(f"{it['nome']} está num ajuste aberto.")
    return it


def preco_balcao(E, lid, it, preco):
    import mercado
    return max(1, math.ceil(round(mercado.valor_em(E, lid, it) * T.LOJA[preco][0], 6)))


def _ao_alcance(E, k, lid): import regiao; return regiao.saltos(E, lid).get(_p(E, k).get('lugar'), 99) <= 2      # o freguês vem de até 2 trechos: quem se mudou para mais longe não volta pela peça


def _fregueses(E, lid):
    """quem pode ser freguês ali (a prata e a peça de cada um se olham depois): uma conta por semana"""
    import nome_lamina, regiao, gente
    eu = estado.eu(E); sal = regiao.saltos(E, lid); casa = set(gente.companheiros(E, eu)) | {eu} | set(da_casa(E, eu))
    vivos = [k for k, p in E['gente'].items() if p.get('estado') == 'vivo' and k not in casa and not p.get('jogador') and p.get('papel') and not _crianca(p)
             and sal.get(p.get('lugar'), 99) <= 2 and not _fora(E, k) and not nome_lamina.mestre(E, k) and gente.opiniao(E, k, eu)[0] > -3]
    return vivos, nome_lamina._por_dono(E), casa


def comprador(E, iid, preco, lid=None, base=None):
    """[pid] de quem compraria a peça pela prata `preco`, na ordem de quem vem primeiro"""
    import nome_lamina
    eu = estado.eu(E); it = _itens(E)[iid]; lid = lid or _lid(E, eu); vivos, D, casa = base or _fregueses(E, lid)
    vivos = [k for k in vivos if E['gente'][k].get('moedas', 0) >= preco]
    if not vivos: return []
    melhor = lambda k: max([o['cat'] for o in D.get(k, []) if o.get('tipo') == it['tipo']] + [-1])
    B = [k for k in vivos if melhor(k) < it['cat']]; A = set()
    if not B and it['tipo'] == 'arma': A = {c[2] for c in nome_lamina.compradores(E, lid, it, D, casa) if c[2] in vivos}
    modo = next((m for m in T.LOJA if preco == preco_balcao(E, lid, it, m)), 'justo')
    ordem = T.FREGUES_BARATO if modo == 'barato' else T.FREGUES_CARO if modo == 'caro' else ()
    return sorted(set(B) | A, key=lambda k: (E['gente'][k]['papel'] not in ordem, -E['gente'][k].get('nivel', 1) if modo == 'caro' else 0, k))


def partes_da_venda(E, eu, x, preco, lid, feitor=None, fundos=False):
    """([(quem, quanto, por quê)], o que fica com ele) da venda a `preco` em `lid`: cada parte sai do que as de antes deixaram, na ordem em que se diz. A mesma conta na tela e no evento"""
    L = []; sobra = int(preco); fil = x.get('filial'); fora = bool(fil) and lid == fil['lid']
    def tira(q, n, porque):
        nonlocal sobra
        n = min(int(n), sobra)
        if q and q != eu and n > 0 and _vivo(E, q): L.append((q, n, porque)); sobra -= n
    if fora: tira(fil['pid'], sobra * T.FILIAL['parte'], 'toca a casa de fora')
    elif not fundos: tira(next(iter(_quem_no_posto(E, 'caixeiro', eu)), None), sobra * 10 // 100, 'atende o balcão')      # pelos fundos não passa quem atende o balcão
    tira(feitor, sobra // 2, 'foi quem a bateu')
    tira(_comprou(E, x), sobra // T.DONO_PARTE, 'comprou a casa')
    return L, sobra


def partes_diz(E, L, fica):
    """de cada venda com sócio, quem levou quanto, e o que sobrou para ele"""
    return ': ' + ', '.join(f'{n} para {_nome(E, q)} ({porque})' for q, n, porque in L) + f', e {fica} para você' if L else ''


def _fala_partes(E, eu, x, n, lid, feitor, fundos=False):
    """a frase das partes de n de prata, para dizer ANTES de vender ('' se é tudo dele)"""
    t = partes_diz(E, *partes_da_venda(E, eu, x, n, lid, feitor, fundos)); return f' Dos {n}{t}.' if t else ''


def _do_oficial(E, eu, iid):
    """o oficial da casa que bateu esta peça, ou None: tem parte nela, por qualquer porta que ela saia"""
    q = (_itens(E).get(iid) or {}).get('feito_por'); return q if q in _quem_no_posto(E, 'oficial', eu) else None


def _vende_ef(E, eu, x, iid, k, preco, lid, fiado=False, feitor=None):
    """os efeitos de uma venda do balcão; muda `x` no lugar (quem chama grava)"""
    import nome_lamina
    it = _itens(E)[iid]; p = E['gente'][k]; ef = [['item', iid, 'dono', 'poe', k]]
    if it['tipo'] in ('arma', 'escudo', 'armadura', 'foco', 'amuleto'): ef += nome_lamina._veste(E, k, dict(it, dono=None)) or []
    if fiado: x.setdefault('fiado', {})[k] = [iid, preco, preco, feitor]      # quem bateu a peça recebe a parte dele de cada parcela
    else:
        L, fica = partes_da_venda(E, eu, x, preco, lid, feitor)
        ef += [['pessoa', k, 'moedas', 'soma', -preco]] + [['pessoa', q, 'moedas', 'soma', v] for q, v, _ in L] + ([['pessoa', eu, 'moedas', 'soma', fica]] if fica else [])
    ef.append(['item', iid, 'historia', 'junta', f"Dia {_dia(E)}: {p['nome']} comprou {estado.em(E, lid)}, por {preco} de prata" + (' (fiado)' if fiado else '')])
    if nome_lamina.vale(E) and nome_lamina.mestre(E, it.get('feito_por')):
        ef.append(nome_lamina._poe(iid, dict(nome_lamina._rec(E, iid), dia=_dia(E), onde=lid, como='comprada', quem=k)))
    x.get('parede', {}).pop(iid, None); x['vendas'] = (x.get('vendas') or [])[-11:] + [[_dia(E), preco]]
    r = _r(E); r['vendeu'] = _dia(E); ef.append(poe('oficina/ritmo', r))
    return ef


_BALCAO = []      # as peças que a própria casa está a vender: a parede não as segura


def _no_balcao(E, eu, iid, k):
    """o ponto `venda.recusa` para a venda feita na casa, com ele ali ou não"""
    _BALCAO.append(iid)
    try: return G.primeiro('venda.recusa', E, eu, iid, k)
    finally: _BALCAO.remove(iid)


@G.em('venda.recusa', ordem=80)
def _esta_na_casa(E, pid, iid, a_quem):
    """a peça que ficou na parede ou na guarda da casa não se vende, não se dá e não se entrega de longe"""
    return None if not G.vale(E) or iid in _BALCAO else fora_da_mao(E, pid, iid) or None


@G.em('obra.recusa', ordem=80)
def _obra_na_casa(E, pid, o):
    """nem se conserta, se ajusta ou se encanta"""
    iid = o.get('iid') or o.get('item'); return (t + '. Nada mudou.') if G.vale(E) and isinstance(iid, str) and (_itens(E).get(iid) or {}).get('dono') == pid and (t := fora_da_mao(E, pid, iid)) else None


def _vende(E, iid, k, preco, lid, fiado=False, feitor=None):
    """vende agora (um evento). Devolve a frase, ou '' se não se vendeu"""
    eu = estado.eu(E); it = _itens(E).get(iid)
    if not it or it.get('dono') != eu or it.get('uso') or not _vivo(E, k) or _fora(E, k) or (not fiado and E['gente'][k]['moedas'] < preco): return ''
    if not fiado and not _ao_alcance(E, k, lid): return ''
    if _no_balcao(E, eu, iid, k): return ''
    x = ox(E, eu); x['fregues'] = None; nome = it['nome']; caro = ((x.get('parede') or {}).get(iid) or [''])[0] == 'caro'; partes = partes_diz(E, *partes_da_venda(E, eu, x, preco, lid, feitor)); partes = f', e a cada parcela paga cada um leva o seu{partes}' if fiado and partes else partes
    ef = _vende_ef(E, eu, x, iid, k, preco, lid, fiado, feitor) + [marca(E, eu, 'oficina_x', x)]
    if caro: ef += _de_la(marca_viva, 'negou_ef', E, k, iid, padrao=[]) or []      # preço caro a quem não pode: a praça conta
    if not _ap_mole(E, ef, f"{_nome(E, k)} compra {nome} no balcão de {_nome(E, eu)}, por {preco} de prata", onde=lid, quem=(eu, k)): return ''
    L = G.junta('peca.vendida', E, eu, iid, lid)
    return f"{'O balcão' if lid == _lid(E, eu) else 'A casa de fora'} vendeu {nome} a {_nome(E, k)} por {preco} de prata" + (' fiado' if fiado else '') + partes + '.' + (' ' + ' '.join(L) if L else '')


def vendeu_na_semana(E):
    """1 se o balcão vendeu nos últimos 7 dias (a compra do mundo conta com ela)"""
    r = oc(E).get('oficina/ritmo') or {}
    return 1 if G.vale(E) and isinstance(r.get('vendeu'), int) and _dia(E) - r['vendeu'] < M.SEMANA else 0


def balcao_aberto(E, eu):
    x = ox(E, eu)
    if not x or not tem_lado(E, 'balcao', eu) or x.get('lacre', 0) > _dia(E): return False
    return em_casa(E, eu) or bool(_quem_no_posto(E, 'caixeiro', eu)) or bool(_de_la(legado, 'atende', E, padrao=False))      # o aprendiz com a lição da balança também atende


def _a_mostra(E, eu, x, onde):
    """(iid, preço, quem compraria) das peças da parede com freguês ali: a semana mostra UMA delas"""
    cand = []; base = _fregueses(E, onde)
    for iid in sorted(i for i, v in x['parede'].items() if v[0] != 'guarda'):
        it = _itens(E).get(iid)
        if not it or it.get('dono') != eu or it.get('uso') or it['dur'][0] <= 0: continue
        preco = preco_balcao(E, onde, it, x['parede'][iid][0]); c = comprador(E, iid, preco, onde, base)
        if c: cand.append((iid, preco, c))
    return cand


def _feitor(x, iid):
    """quem bateu a peça da parede para a casa (o oficial), ou None"""
    r = ((x or {}).get('parede') or {}).get(iid) or []; return r[2] if len(r) > 2 else None


def _chance_loja(E, eu, modo, onde):
    """a chance de a peça mostrada sair nesta semana: a mesma conta na tela e no dado"""
    return T.LOJA[modo][1] / (2 if tem_lado(E, 'mastim', eu) and not em_casa(E, eu) and onde == _lid(E, eu) else 1)


def _loja_semana(E, eu):
    """uma rolagem por semana: no máximo uma venda, e ela conta no teto do mundo"""
    x = ox(E, eu)
    if not x or not x.get('parede') or not tem_lado(E, 'balcao', eu): return []
    lid = _lid(E, eu); r = estado.sorte(E, 'oficina|loja'); out = []
    if vendeu_na_semana(E): return []
    ali = em_casa(E, eu)
    lugares = ([lid] if balcao_aberto(E, eu) else []) + ([x['filial']['lid']] if x.get('filial') and _vivo(E, x['filial']['pid']) else [])
    for onde in lugares:
        cand = _a_mostra(E, eu, x, onde)
        if not cand: continue
        iid, preco, c = r.choice(cand); modo, _, feitor = (x['parede'][iid] + [None])[:3]
        if r.random() >= _chance_loja(E, eu, modo, onde): continue
        k = c[0]
        if onde == lid and ali and not _quem_no_posto(E, 'caixeiro', eu):
            x = ox(E, eu); x['fregues'] = [iid, k, preco, _dia(E)]; partes = partes_diz(E, *partes_da_venda(E, eu, x, preco, lid, feitor))
            if _ap_mole(E, [marca(E, eu, 'oficina_x', x)], f"{_nome(E, k)} quer comprar {_itens(E)[iid]['nome']}", onde=lid, quem=(eu,)):
                out.append(f"{_nome(E, k)} quer levar {_itens(E)[iid]['nome']} por {preco} de prata{partes} (`casa vende sim|nao`; calar vende em 7 dias).")
            return out
        t = _vende(E, iid, k, preco, onde, feitor=feitor)
        if t: out.append(t); return out
    return out


def _fiado_semana(E, eu):
    x = ox(E, eu)
    if not x or not x.get('fiado'): return []
    ef = []; L = []
    for k, r_ in list(x['fiado'].items()):
        iid, falta, preco, feitor = (list(r_) + [None])[:4]
        if not _vivo(E, k):
            it = _itens(E).get(iid)
            if it and (it.get('dono') == k or (it.get('solto') and it.get('corpo') == k)):
                t_ = _fica(E, eu, x, iid); ef.append(['item', iid, 'dono', 'poe', eu]); ef += [['item', iid, 'uso', 'poe', None]] if it.get('uso') else []; ef += [['item', iid, 'solto', 'poe', None]] if it.get('solto') else []
                L.append(f"{_nome(E, k)} morreu devendo {falta}: a família traz {it['nome']} de volta.{t_}")
            else: L.append(f"{_nome(E, k)} morreu devendo {falta} de prata, e a peça não volta.")
            x['fiado'].pop(k); continue
        n = min(falta, max(1, math.ceil(preco / T.FIADO_PARTES)), 0 if _fora(E, k) else E['gente'][k]['moedas'])      # quem está preso, na estrada ou longe não vem pagar
        if not n:      # sem prata, a parte não vem: diz-se na primeira vez, e de quatro em quatro semanas
            c_ = x.setdefault('calote', {}); c_[k] = c_.get(k, 0) + 1; muda_ = [marca(E, eu, 'oficina_x', x)]
            if c_[k] % 4 == 1: L.append(f"{_nome(E, k)} não pagou a parte do fiado: {'não está por aqui' if _fora(E, k) else 'ficou sem prata'}, e ainda deve {falta}." + (f" São {c_[k]} semanas sem pagar." if c_[k] > 1 else ''))
            ef += muda_; continue
        (x.get('calote') or {}).pop(k, None)
        # a parte de cada um é a do total já pago, menos a que já levou: parcela pequena não engole a parte de ninguém
        antes = {q: v for q, v, _ in partes_da_venda(E, eu, x, preco - falta, _lid(E, eu), feitor)[0]}; dele = n
        ef.append(['pessoa', k, 'moedas', 'soma', -n])
        for q, v, _ in partes_da_venda(E, eu, x, preco - falta + n, _lid(E, eu), feitor)[0]:
            v = min(max(0, v - antes.get(q, 0)), dele); dele -= v
            if v: ef.append(['pessoa', q, 'moedas', 'soma', v])
        if dele: ef.append(['pessoa', eu, 'moedas', 'soma', dele])
        if falta - n <= 0: x['fiado'].pop(k); L.append(f"{_nome(E, k)} paga o resto do fiado" + (partes_diz(E, *partes_da_venda(E, eu, x, preco, _lid(E, eu), feitor))) + '.')
        else: x['fiado'][k] = [iid, falta - n, preco, feitor]
    if not ef and not L: return []
    if _ap_mole(E, ef + [marca(E, eu, 'oficina_x', x)], f"o fiado da casa de {_nome(E, eu)}", quem=(eu,)): return L
    return []


def c_vende(E, eu, a, op):
    x = ox(E, eu)
    if a and a[0] in ('sim', 'nao'):
        f = (x or {}).get('fregues')
        if not f: _nao('não há freguês esperando.')
        estado.presente(E, eu, 'vender')
        if estado.onde(E, eu) != _lid(E, eu): _nao('o freguês espera na casa.')
        iid, k, preco, _ = f
        if a[0] == 'sim':
            t = _vende(E, iid, k, preco, _lid(E, eu), feitor=_feitor(x, iid))
            if t: return t
            x = ox(E, eu); x['fregues'] = None; estado.aplica(E, 'servico', [marca(E, eu, 'oficina_x', x)], quem=[eu], texto='o freguês vai embora')
            return 'A venda não se fez: a peça já não está à venda, ou quem a queria já não tem a prata, ou já não está por perto.'
        x['fregues'] = None
        estado.aplica(E, 'servico', [marca(E, eu, 'oficina_x', x)] + (_de_la(legado, 'viu_ef', E, 'recusa', padrao=[]) or []) + (_de_la(marca_viva, 'negou_ef', E, k, iid, padrao=[]) or []), quem=[eu], texto=f"{_nome(E, eu)} não vende a {_nome(E, k)}")
        return f'{_nome(E, k)} vai embora de mãos vazias.'
    if len(a) != 2 or a[1] not in T.LOJA: _nao('use: `casa vende PEÇA barato|justo|caro` (ou `casa vende sim|nao`).')
    p, lid = _pode_na_casa(E, eu, 'pôr à venda'); iid, modo = a; it = _sua_peca(E, eu, iid)
    if not tem_lado(E, 'balcao', eu): _nao('a casa não tem balcão (`casa canto balcao`).')
    preco = preco_balcao(E, lid, it, modo)
    if op.get('fiado'):
        k = _acha(E, op['fiado'])
        if not _vivo(E, k) or _p(E, k).get('jogador') or _crianca(_p(E, k)) or _fora(E, k) or estado.onde(E, k) != lid: _nao('fiado é para quem está aqui.')
        if k in ((x or {}).get('fiado') or {}): _nao(f'{_nome(E, k)} já deve à casa.')
        nao = G.primeiro('venda.recusa', E, eu, iid, k)
        if nao: _nao(nao)
        t = _vende(E, iid, k, preco, lid, fiado=True, feitor=_feitor(x, iid) or _do_oficial(E, eu, iid))
        if not t: _nao('a venda não se fez.')
        v = _de_la(legado, 'viu_ef', E, 'fiado', padrao=[])
        if v: _ap_mole(E, v, '(segredo do Mestre) a casa vê o fiado', tipo='variedade')
        return t + f' A dívida anda 1/{T.FIADO_PARTES} por semana, da bolsa de {_nome(E, k)}, que tem hoje {E["gente"][k]["moedas"]} de prata e deve {preco}: sem prata, a parte não vem, e pode nunca vir toda.'
    nao = G.primeiro('venda.recusa', E, eu, iid, lid)
    if nao: _nao(nao)
    if (x['parede'].get(iid) or ['guarda'])[0] == 'guarda' and sum(1 for v in x['parede'].values() if v[0] != 'guarda') >= _vagas_parede(E, eu): _nao(f'a parede aguenta {_vagas_parede(E, eu)} peças (`casa tira PEÇA`).')
    x['parede'][iid] = [modo, _dia(E)] + ([_do_oficial(E, eu, iid)] if _do_oficial(E, eu, iid) else [])      # trocar o preço não tira a parte de quem a bateu
    estado.aplica(E, 'servico', [marca(E, eu, 'oficina_x', x)], onde=lid, quem=[eu], texto=f"{p['nome']} põe {it['nome']} na parede, a preço {modo}")
    n = len(comprador(E, iid, preco, lid)); chance = _chance_loja(E, eu, modo, lid); N_ = max(1, len(_a_mostra(E, eu, ox(E, eu), lid)))
    uma = (f"{round(100 * chance)}% de sair por semana" if N_ == 1 else f"a casa vende no máximo uma por semana, e das {N_} com freguês mostra uma: esta sai com {round(100 * chance / N_)}% por semana ({round(100 * chance)}% quando é a mostrada)")
    return f"{it['nome']} na parede, a {preco} de prata ({modo}): {uma}" + (f", e há {estado.tantos(n, 'pessoa')} por perto com essa prata." if n else ', mas hoje ninguém daqui tem essa prata.') + (' Com o mastim e você fora, a chance cai à metade.' if tem_lado(E, 'mastim', eu) else '') + (f' Dos {preco}{p_}.' if (p_ := partes_diz(E, *partes_da_venda(E, eu, ox(E, eu), preco, lid, _feitor(ox(E, eu), iid)))) else '')


def c_tira(E, eu, a):
    if len(a) != 1: _nao('use: `casa tira PEÇA`.')
    p, lid = _pode_na_casa(E, eu, 'mexer na parede'); x = ox(E, eu)
    if not x or a[0] not in x['parede']: _nao('essa peça não está na parede.')
    x['parede'].pop(a[0])
    if (x.get('fregues') or [None])[0] == a[0]: x['fregues'] = None
    estado.aplica(E, 'servico', [marca(E, eu, 'oficina_x', x)], onde=lid, quem=[eu], texto=f"{_nome(E, eu)} tira uma peça da parede")
    return 'Saiu da parede.'


def _dos_fundos(E, eu, x, preco, lid):
    """sem freguês do balcão, quem mais viria pelos fundos: gente a até T.FUNDOS['longe'] trechos dali, fora da casa e da companhia dele, com a prata na bolsa; o mais perto primeiro"""
    import regiao, gente
    sal = regiao.saltos(E, lid); casa = set(gente.companheiros(E, eu)) | set(da_casa(E, eu))
    return sorted((k for k, q in E['gente'].items() if q.get('estado') == 'vivo' and not q.get('jogador') and k not in casa and q.get('papel') and not _crianca(q) and q.get('moedas', 0) >= preco and not _fora(E, k)
                   and sal.get(q.get('lugar'), 99) <= T.FUNDOS['longe']), key=lambda k: (sal[E['gente'][k]['lugar']], k))


def c_fundos(E, eu, a):
    import mercado
    if len(a) not in (1, 2) or len(a) == 2 and a[1] != 'sim': _nao('use: `casa fundos PEÇA` (mostra o preço e o risco) e `casa fundos PEÇA sim`.')
    p, lid = _pode_na_casa(E, eu, 'abrir a porta dos fundos'); iid = a[0]; it = _sua_peca(E, eu, iid)
    if not tem_lado(E, 'porta_fundos', eu): _nao('a casa não tem porta dos fundos, ou ela está calada.')
    if estado.estacao(E) == 'inverno': _nao('com neve no chão, ninguém vem pelos fundos: a pegada fica.')
    x = ox(E, eu)
    if _dia(E) - x.get('fundos', -999) < T.FUNDOS['cada']: _nao(f"a porta dos fundos já serviu neste mês: de novo no Dia {x['fundos'] + T.FUNDOS['cada']}.")
    preco = max(1, math.ceil(round(mercado.valor_em(E, lid, it) * mercado.parte_peca(p, True) * T.FUNDOS['sobre'], 6)))
    nao = G.primeiro('venda.recusa', E, eu, iid, lid)
    if nao: _nao(nao)
    c = [k for k in comprador(E, iid, preco, lid)] or _dos_fundos(E, eu, x, preco, lid)
    if not c: _nao('hoje não há quem pague isso por baixo do pano.')
    k = c[0]
    feitor = _feitor(x, iid) or _do_oficial(E, eu, iid); L_, fica = partes_da_venda(E, eu, x, preco, lid, feitor, fundos=True)
    vem_ = '' if _p(E, k).get('lugar') == lid else f", que vem de noite {estado.de(E, _p(E, k)['lugar'])} e volta,"
    if len(a) != 2: return f"Por baixo do pano, {_nome(E, k)}{vem_} dá {preco} de prata por {it['nome']}. {round(100 * T.FUNDOS['sabe'])}% de a guarda ficar sabendo.{_fala_partes(E, eu, x, preco, lid, feitor, True)} Vende-se com `oficina_viva.py casa fundos {iid} sim`."
    x['fundos'] = _dia(E); x['parede'].pop(iid, None); x['fundos_n'] = x.get('fundos_n', 0)
    ef = [['item', iid, 'dono', 'poe', k], ['pessoa', k, 'moedas', 'soma', -preco]] + [['pessoa', q, 'moedas', 'soma', v] for q, v, _ in L_] + ([['pessoa', eu, 'moedas', 'soma', fica]] if fica else []) + (_de_la(legado, 'viu_ef', E, 'cala', padrao=[]) or [])
    sabe = estado.sorte(E, f'oficina|fundos|{iid}').random() < T.FUNDOS['sabe']; t = ''
    if sabe:
        import gente
        x['fundos_n'] += 1
        g = next((q for q in sorted(E['gente']) if _vivo(E, q) and _p(E, q).get('papel') in ('guarda', 'capitão') and _p(E, q).get('lugar') == lid), None)
        if g: ef += gente.lembra(E, g, eu, 'vende pelos fundos', -1 if x['fundos_n'] < 2 else -2); t = f' {_nome(E, g)} ficou sabendo.'
        else: t = ' Alguém viu sair.'
    estado.aplica(E, 'venda', ef + [marca(E, eu, 'oficina_x', x)], onde=lid, quem=[eu], texto=f"{p['nome']} vende {it['nome']} pelos fundos, por {preco} de prata")
    if sabe and it['cat'] >= 3:
        import reinos_leis
        t += ''.join(' ' + y for y in reinos_leis.crime(E, eu, 'rol', iid=iid, valor=preco, lid=lid) or [])
    return f"Saiu pelos fundos: {preco} de prata{partes_diz(E, L_, fica)}, sem notícia e sem fama." + t


# =====================================================================================================================
# A ARCA, A CARROÇA, A MESA, O QUARTO, O SINO
# A PEÇA ENTERRADA NÃO TEM DONO NEM LUGAR: quem a enterrou tirou-a da mão, e por isso não a vende, não a dá, não a veste nem a mostra, esteja onde estiver. Só `casa retira` (ou quem sabia da arca,
# depois da morte) a devolve à mão. Se por qualquer caminho ela apareceu na mão de alguém ou num lugar, já não está enterrada: sai da lista sem que se toque nela
def _enterrada(E, iid): it = _itens(E).get(iid); return bool(it) and not it.get('dono') and not it.get('onde')
def so_o_que_la_esta(E, a): return dict(copy.deepcopy(a), pecas=[i for i in dict.fromkeys(a.get('pecas') or []) if _enterrada(E, i)])


def em_arca(E, iid):
    """(estado.valida) a peça sem dono nem lugar está na arca de alguém, vivo ou morto?"""
    return any(iid in ((p.get('marca') or {}).get('arca') or {}).get('pecas', ()) for p in E['gente'].values() if isinstance((p.get('marca') or {}).get('arca'), dict))


def _arca(E, eu): a = so_o_que_la_esta(E, _m(E, eu)['arca']) if isinstance(_m(E, eu).get('arca'), dict) else {}; return dict(dict(pecas=[], bens={}, prata=0, sabem=[], lid=_lid(E, eu)), **a)


def _arca_cheia(a): return bool(a.get('prata') or a.get('pecas') or a.get('bens'))


def arcas_dele(E, eu):
    """[(de quem é o registro, a arca)] do que esta pessoa tem enterrado: a arca dela, e a do morto que lhe contou onde era, se ficou no chão"""
    h = _m(E, eu).get('de_legado'); b = _m(E, h).get('arca') if h else None; L = [(k, so_o_que_la_esta(E, a)) for k, a in ((eu, _m(E, eu).get('arca')), (h, b)) if isinstance(a, dict)]
    return [(k, a) for k, a in L if _arca_cheia(a) and (k == eu or eu in (a.get('sabem') or []))]


def arca_guardar(E, eu, lid):
    """a arca da casa, pronta para receber: pede o canto, e arca com coisa dentro não muda de lugar"""
    if not tem_lado(E, 'arca_funda', eu): _nao('a casa não tem arca (`casa canto arca_funda`).')
    A = _arca(E, eu)
    if (A.get('lid') or lid) != lid:
        if _arca_cheia(A): _nao(f"a sua arca está enterrada {estado.em(E, A['lid'])}, com coisa dentro: esvazie-a lá primeiro.")
        A['sabem'] = []                                  # buraco novo: quem sabia do outro não sabe deste
    A['lid'] = lid
    return A


def arca_tirar(E, eu):
    """(de quem é o registro, a arca que está AQUI, é preciso cavar?). A arca fica onde foi enterrada, tenha ele casa ali ou não"""
    L = arcas_dele(E, eu); aqui = E['gente'][eu]['lugar']; casa = _lid(E, eu)
    if not L: _nao('não há nada enterrado que você saiba.')
    x = next(((k, a) for k, a in L if (a.get('lid') or casa) == aqui), None)
    if not x: _nao(f"a arca está enterrada {estado.em(E, L[0][1].get('lid') or casa)}: é lá que se tira.")
    A = dict(dict(pecas=[], bens={}, prata=0, sabem=[]), **copy.deepcopy(x[1]), lid=aqui) if 'lid' not in x[1] else dict(dict(pecas=[], bens={}, prata=0, sabem=[]), **copy.deepcopy(x[1]))
    return x[0], A, aqui != casa


def arca_mexe(E, eu, dono, A, ef, cava, texto):
    """grava o que saiu da arca: de graça em casa; onde a casa já não é dele, 1 bloco de cava"""
    fim = lambda: ef + [marca(E, dono, 'arca', A)]
    if cava: _um_bloco(E, eu, E['gente'][eu], texto, fim, 'pesado')
    else: estado.aplica(E, 'servico', fim(), onde=E['gente'][eu]['lugar'], quem=[eu], texto=texto)


def arca_tem(E, a):
    L = ([f"{a['prata']} de prata"] if a.get('prata') else []) + ([_bens_diz(a['bens'])] if a.get('bens') else []) + [f"{_itens(E)[i]['nome']} ({i})" if i in _itens(E) else i for i in a.get('pecas') or []]
    return ', '.join(L)


def linhas_arca(E, eu):
    """o que está enterrado, onde, e como se tira"""
    out = []
    for k, a in arcas_dele(E, eu):
        l = a.get('lid') or _lid(E, eu)
        out.append(f"Arca{f' de {_nome(E, k)}' if k != eu else ''}, enterrada {estado.em(E, l) if l in E['lugares'] else 'onde era a casa'}: {arca_tem(E, a)}" + ('' if k != eu or a.get('sabem') else ' (só você sabe dela)') + ('.' if l == _lid(E, eu) else '. A casa ali não é sua: tira-se lá, com 1 bloco pesado de cava (`casa conta tira N`, `casa retira PEÇA|MATÉRIA=N`).'))
    return out


def _peca_e_bem(E, eu, palavras, tira):
    """(comando) o que se disse para a arca: ([peça], {bem: quanto}). O nome do bem pode ter espaços (`ferro do brejo=2`): vale tudo o que vem antes do `=` e não é peça"""
    import porta
    raso = lambda t: ' '.join(porta._raso(x) for x in str(t).split()); bens = {}; nome = []; soltas = []
    ha = [b for a in ([x[1].get('bens') or {} for x in arcas_dele(E, eu)] if tira else [_p(E, eu).get('carga') or {}]) for b, q in a.items() if q >= 1]
    for w in palavras:
        if '=' not in w:
            if w in _itens(E): soltas.append(w)
            else: nome.append(w)
            continue
        nome.append(w.rpartition('=')[0]); q = w.rpartition('=')[2]; dito = ' '.join(nome).strip(); nome = []; t = raso(dito); t = t[3:] if t.startswith('de ') else t
        b = next((b for b in ha if dito == b or t in (raso(b), raso(_bem(b)), raso(_bem(b).partition(' (')[0]))), None) or porta.bem_de(dito.split(), E, eu)
        if not b or b not in ha: _nao(f"{'a arca não tem' if tira else 'você não leva'} {dito}" + (f": há {', '.join(_bem(x) for x in dict.fromkeys(ha))}." if ha else '.'))
        if b in bens: _nao(f'{_bem(b)} foi dito duas vezes.')
        bens[b] = q
    return soltas + nome, bens


def c_guarda(E, eu, a, op, tira=False):
    """peças e matéria na arca (a prata é com `casa conta guarda N` / `casa conta tira N`)"""
    if tira: p = estado.presente(E, eu, 'mexer na arca'); lid = p['lugar']; dono, A, cava = arca_tirar(E, eu)
    else: p, lid = _pode_na_casa(E, eu, 'mexer na arca'); dono = eu; A = arca_guardar(E, eu, lid); cava = False
    ef = []; L = []; a = list(dict.fromkeys(a))             # a mesma peça dita duas vezes é uma só
    for b, q in op.items():
        n = _num(q); tem = A['bens'].get(b, 0) if tira else (p.get('carga') or {}).get(b, 0)
        if n < 1 or n > tem: _nao(f'{_bem(b)}: há {tem}.')
        if not tira and sum(A['bens'].values()) + n > T.ARCA['bens']: _nao(f"a arca leva até {T.ARCA['bens']} de matéria.")
        A['bens'][b] = A['bens'].get(b, 0) + (-n if tira else n)
        if not A['bens'][b]: A['bens'].pop(b)
        ef.append(['pessoa', eu, 'carga.' + b, 'soma', n if tira else -n]); L.append(f'{n} de {_bem(b)}')
    for iid in a:
        if tira:
            if iid not in A['pecas']: _nao('essa peça não está na arca.')
            A['pecas'].remove(iid); ef.append(['item', iid, 'dono', 'poe', eu]); L.append(_itens(E)[iid]['nome'])
        else:
            it = _sua_peca(E, eu, iid)
            if len(A['pecas']) >= T.ARCA['pecas']: _nao(f"a arca leva até {T.ARCA['pecas']} peças.")
            A['pecas'].append(iid); ef.append(['item', iid, 'dono', 'poe', None]); L.append(it['nome'])
            x = ox(E, eu)
            if x and iid in x['parede']: x['parede'].pop(iid); ef.append(marca(E, eu, 'oficina_x', x))
    if not L: _nao('use: `casa guarda PEÇA` ou `casa guarda metal:0=N` (e `casa retira ...` para tirar; a prata é `casa conta guarda N`).')
    arca_mexe(E, eu, dono, A, ef, cava, f"{p['nome']} {'tira da arca' if tira else 'guarda na arca'}")
    return ('Saiu da arca: ' if tira else 'Na arca: ') + ', '.join(L) + '.' + (' Custou 1 bloco de cava.' if cava else '') + ('' if tira or A['sabem'] else ' Ninguém mais sabe onde ela está (`casa conta PESSOA`).')


def _um_bloco(E, eu, p, texto, ef_, esforco='leve'):
    import ato
    k, pq = ato.passa(E, eu, 1, 'servico', esforco=esforco, texto=texto, mais=lambda i: ef_())
    if not k: _nao(f'não deu: {pq}.')


def c_arma(E, eu, a):
    p = estado.presente(E, eu, 'armar a bigorna'); lid = p['lugar']
    if not tem_lado(E, 'bigorna_carro', eu): _nao('a casa não tem a bigorna de carroça (`casa canto bigorna_carro`).')
    if not E['lugares'][lid].get('pop'): _nao('arma-se num povoado.')
    if (ox(E, eu) or {}).get('armada') == lid: _nao('ela já está armada aqui.')
    def ef():
        x = ox(E, eu); x['armada'] = lid; return [marca(E, eu, 'oficina_x', x)]
    _um_bloco(E, eu, p, f"{p['nome']} arma a bigorna de carroça", ef)
    return f'A bigorna está armada {estado.em(E, lid)}: ali há bancada sua, até você pôr o pé na estrada.'


def c_mesa(E, eu, a):
    import alma
    p, lid = _pode_na_casa(E, eu, 'sentar à mesa'); x = ox(E, eu)
    if not x or not tem_lado(E, 'mesa_comprida', eu): _nao('não há mesa comprida (ou ela virou só tábua: `casa conserta mesa_comprida`).')
    gente_ = [k for k in da_casa(E, eu) if na_casa(E, k, eu)]
    if not gente_: _nao('não há ninguém da casa para sentar.')
    if _dia(E) - x.get('sentou', -999) < M.SEMANA: _nao(f"já se sentou esta semana: de novo no Dia {x['sentou'] + M.SEMANA}.")
    k = estado.sorte(E, 'oficina|mesa').choice(sorted(gente_))
    parte = next((y for y in ('quer', 'teme') if alma.de(E, k) and not alma.sabe_parte(E, eu, k, y)), None)

    def ef():
        y = ox(E, eu); y['sentou'] = y['mesa'] = _dia(E)
        return [marca(E, eu, 'oficina_x', y)] + (alma._pagina(E, eu, k, parte) if parte else [])
    _um_bloco(E, eu, p, f"{p['nome']} come com a casa", ef, 'descanso')
    return f"À mesa, {_nome(E, k)} " + (f"deixa escapar o que {parte} (está no caderno)." if parte else 'fala do tempo e do pão.')


def c_mostra(E, eu, a):
    p, lid = _pode_na_casa(E, eu, 'abrir o quarto'); x = ox(E, eu)
    if not x or not x.get('pergunta'): _nao('ninguém perguntou nada.')
    def ef():
        y = ox(E, eu); y['pergunta'] = None; return [marca(E, eu, 'oficina_x', y)]
    _um_bloco(E, eu, p, f"{p['nome']} abre o quarto trancado", ef)
    return 'Você mostra o que há lá dentro. A pergunta acaba ali.'


def c_acode(E, eu, a):
    import gente
    p, lid = _pode_na_casa(E, eu, 'acudir o sino'); x = ox(E, eu)
    if not x or not x.get('sino'): _nao('nenhum sino está tocando.')
    r = estado.sorte(E, 'oficina|acode'); fere = r.random() < 1 / 6
    viz = [k for k in sorted(E['gente']) if _vivo(E, k) and not _p(E, k).get('jogador') and _p(E, k).get('lugar') == lid][:3]

    def ef():
        y = ox(E, eu); y['sino'] = None
        return [marca(E, eu, 'oficina_x', y)] + [e for k in viz[:1] for e in gente.lembra(E, k, eu, 'acudiu quando o sino tocou', 1)] + ([['ferida', eu, 'abre', 'braços', False]] if fere else [])
    _um_bloco(E, eu, p, f"{p['nome']} acode o sino", ef, 'pesado')
    return 'Você vai. ' + ('Volta com o braço ferido.' if fere else 'Volta inteiro, e a rua viu.')


# =====================================================================================================================
# QUEM BATE
def _adultos(E, perto_de, saltos=2, menos=()):
    import regiao, gente
    eu = estado.eu(E); sal = regiao.saltos(E, perto_de); fora_ = set(oc(E).get('oficina/casa_fora') or []) | set(gente.companheiros(E, eu)) | set(da_casa(E, eu)) | set(menos) | {eu}
    return [k for k in sorted(E['gente']) if k not in fora_ and _vivo(E, k) and not _p(E, k).get('jogador') and _p(E, k).get('papel') and not _crianca(_p(E, k)) and sal.get(_p(E, k).get('lugar'), 99) <= saltos and not _fora(E, k)]


def _na_guarda(E, eu):
    """o que o ladrão pode levar: a parede e o que está guardado na casa (a arca, não)"""
    x = ox(E, eu) or _novo_ox(); arca = _na_arca(E, eu); longe = not em_casa(E, eu)
    L = [it for i, it in _itens(E).items() if it.get('dono') == eu and not it.get('uso') and i not in arca and it.get('tipo') in _VENDE and (i in x.get('parede', {}) or not longe)]
    return sorted(L, key=lambda it: (it['id'] not in x.get('parede', {}), -it['cat'], it['id']))


def _chance_teste(E, eu, atributo, cd):
    import corpo, tabelas as TB
    p = E['gente'][eu]; v = p['atributos'][atributo]
    return TB.chance_teste(cd - TB.bonus(v) - corpo.pena(p, estado.agora(E)), a=v)


def _visita_pede(E, eu, k):
    """os dados da visita k, ou None se ela não tem como acontecer hoje"""
    import gente
    lid = _lid(E, eu); x = ox(E, eu); p = E['gente'][eu]; r = estado.sorte(E, f'oficina|visita|{k}'); gente_ = _adultos(E, lid)
    casa = (oc(E).get('oficina/casa_quer') or {}); vistas = set((oc(E).get('oficina/visita') or {}).get('vistas') or [])
    novo = lambda q, alvo='': _visita_chave(k, dict(quem=q, alvo=alvo)) not in vistas      # a mesma pessoa não vem duas vezes com a mesma coisa
    if k not in ('ladrao', 'recruta'): gente_ = [q for q in gente_ if novo(q)]
    if not gente_: return None
    if k == 'ladrao':
        L = _na_guarda(E, eu)
        if not L: return None
        gente_ = [q for q in gente_ if novo(q, L[0]['id'])]
        if not gente_: return None
        pobres = [q for q in gente_ if _p(E, q).get('moedas', 0) < 30] or gente_
        return dict(quem=r.choice(pobres), iid=L[0]['id'], salto=r.random() < 1 / 6)
    if k == 'selo':
        if E['lugares'][lid].get('tipo') != 'capital' or (nivel(E, eu) < 3 and not tem_lado(E, 'balcao', eu)) or len(gente_) < 2: return None
        a, b = r.sample(gente_, 2); v = sum(q for d, q in x.get('vendas') or [] if _dia(E) - d < 28)
        return dict(quem=a, outro=b, taxa=max(3, math.ceil(v * .05)))
    if k == 'recruta':
        ap = _quem_no_posto(E, 'aprendiz', eu)
        frentes = [f for f in (E['mundo'].get('frentes') or {}).values() if not f.get('fim')]
        if not ap or not frentes: return None
        rz = max(ap, key=lambda q: (_p(E, q).get('idade') or 0, q)); gente_ = [q for q in gente_ if novo(q, rz)]
        cap = [q for q in gente_ if _p(E, q).get('papel') == 'capitão'] or gente_
        return dict(quem=r.choice(cap), rapaz=rz, arma=(_arma_para(E, eu) or {}).get('id')) if cap else None
    if k == 'curioso':
        from_ = [c for c in (p.get('marca') or {}).get('caderno') or {} if c.startswith(('liga/', 'nuc/'))]
        if not from_ or tem_lado(E, 'quarto_trancado', eu) or _de_la(legado, 'tem_licao', E, 'nao', padrao=False): return None      # o quarto não deixa ver; o aprendiz que sabe dizer não o barra no balcão
        ricos = [q for q in gente_ if _p(E, q).get('moedas', 0) >= 30]
        return dict(quem=r.choice(ricos), preco=30, pagina=r.choice(sorted(from_))) if ricos else None
    if k == 'fugido':
        precisa = [q for q in gente_ if _p(E, q).get('feridas') or _m(E, q).get('nos') or _p(E, q).get('pv', 9) < estado.pv_max(E['gente'][q]) // 2 or _p(E, q).get('moedas', 9) <= 2]
        return dict(quem=r.choice(precisa)) if precisa else None
    if k == 'comprador':
        if nivel(E, eu) < 3 or x.get('vendida') or x.get('comprador_dia', 0) > _dia(E): return None
        total = 2 * (300 + x.get('pagou', 0)); primeira = total - 2 * (total // 3)
        quer = [q for q in casa.get('comprador') or [] if _vivo(E, q) and novo(q) and _p(E, q).get('moedas', 0) >= primeira]
        quer = quer or [q for q in gente_ if _p(E, q).get('moedas', 0) >= primeira]
        return dict(quem=quer[0], total=total) if quer else None
    if k == 'fumaca':
        if not tem_lado(E, 'brasa_velha', eu) and nivel(E, eu) < 4: return None
        viz = [q for q in gente_ if _p(E, q).get('lugar') == lid]
        return dict(quem=r.choice(viz)) if viz else None
    return None


def _visita_chave(k, d): return '|'.join(str(x) for x in (k, d.get('quem'), d.get('alvo') or d.get('iid') or d.get('rapaz') or ''))


def _pagina_diz(E, eu, c):
    """o que a página diz, do caderno dele"""
    x = (_m(E, eu).get('caderno') or {}).get(c); return (x or {}).get('t') or c.partition('/')[2] if isinstance(x, dict) or x is None else c.partition('/')[2]


def chance_visita(E, eu=None):
    eu = eu or estado.eu(E); n = nivel(E, eu)
    return T.NIVEL[n]['olho'] if n and ox(E, eu) else 0


def _visita(E):
    eu = estado.eu(E); r = oc(E).get('oficina/ritmo') or {}; d = r.get('quer_visita')
    if d is None or _dia(E) - d > 14 or not chance_visita(E, eu) or not _pode(E, 'visita'): return None
    cand = []
    for k, v in T.VISITAS.items():
        dados = _visita_pede(E, eu, k)
        if dados: cand.append((k, v[0] * (2 if k == 'curioso' and tem_lado(E, 'patio', eu) else 1), dados))
    if not cand: return None
    s = estado.sorte(E, 'oficina|qual'); k, peso, dados = s.choices(cand, [c[1] for c in cand])[0]
    return dict(area='visita', k=k, peso=peso, dados=dados, passo='visita')


def _guardas_da_casa(E, eu, dados):
    """o ladrão tem de passar pela guarda: (passou?, quem o segurou)"""
    r = estado.sorte(E, 'oficina|ladrao')
    if tem_lado(E, 'mastim', eu) and not dados.get('salto') and r.random() < .5: return False, 'o mastim'
    if tem_lado(E, 'sino', eu) and em_casa(E, eu) and r.random() < .5: return False, 'o sino'
    for v in _quem_no_posto(E, 'vigia', eu):
        if r.random() >= max(.1, .6 - .02 * (_p(E, v).get('nivel', 10) - 10)): return False, _nome(E, v)
    return True, None


def _rua(E, eu, menos=()):
    """quem sai à porta quando o sino toca: até 3 com nome, do lugar"""
    lid = _lid(E, eu)
    return [k for k in sorted(E['gente']) if k not in (eu, *menos) and _vivo(E, k) and not _fora(E, k) and not _p(E, k).get('jogador') and _p(E, k).get('papel') and not _crianca(_p(E, k)) and _p(E, k).get('lugar') == lid][:3]


def _barrou_diz(E, eu, quem, ladrao):
    """cada guarda tem o seu jeito: o sino traz a rua"""
    if quem != 'o sino': return f'{quem} segurou.'
    rua = _rua(E, eu, (ladrao,))
    return 'o sino tocou' + (f", e a rua veio: {', '.join(_nome(E, k) for k in rua)}." if rua else ', e quem vinha correu.')


def _marcado(E, eu, dados):
    """o mastim que não segurou deixa a perna marcada: o dono fica sabendo o nome (o salto passa longe dele)"""
    return bool(tem_lado(E, 'mastim', eu)) and not dados.get('salto')


def _abre_visita(E, cand):
    import mercado, gente
    eu = estado.eu(E); k = cand['k']; d = dict(cand['dados']); q = d['quem']; lid = _lid(E, eu); nm = _nome(E, q); fmt = {}
    mais = []
    if k == 'ladrao':
        passou, quem = _guardas_da_casa(E, eu, d)
        if not passou:
            r = _r(E); r.update(visita=_dia(E), ult=_dia(E), quer_visita=None)
            if _ap_mole(E, [poe('oficina/ritmo', r)], f"alguém tenta entrar na casa de {_nome(E, eu)} e não passa", onde=lid, quem=(eu,)):
                _nota(E, f"Tentaram entrar na sua casa de noite: {_barrou_diz(E, eu, quem, q)}")
            return 'barrado'
        it = _itens(E)[d['iid']]; x = ox(E, eu); x['parede'].pop(d['iid'], None)
        mais = [['item', d['iid'], 'dono', 'poe', q], marca(E, eu, 'oficina_x', x)]
        d['nome'] = it['nome']; d['terco'] = max(1, math.ceil(mercado.valor(it) / 3))
        fmt = dict(chance=round(100 * _chance_teste(E, eu, 'Percepção', 24)), terco=d['terco'])
        if _marcado(E, eu, d): _nota(E, f'O mastim marcou a perna de quem entrou: foi {nm}.')
        pede = f"que você dê pela falta: {it['nome']} sumiu de noite"; de = lid
    elif k == 'selo': fmt = dict(taxa=d['taxa'], dobro=2 * d['taxa']); pede = f"o selo do que você vendeu ({d['taxa']} de prata), e {_nome(E, d['outro'])} pede o mesmo pela outra casa"; de = q
    elif k == 'recruta':
        d.setdefault('arma', (_arma_para(E, eu) or {}).get('id')); fmt = dict(rapaz=_nome(E, d['rapaz']), peca=_peca_diz(E, d['arma'])); pede = f"levar {_nome(E, d['rapaz'])}: está na lista"; de = q
    elif k == 'curioso':
        d['alvo_dele'] = next((it['id'] for it in _na_guarda(E, eu)), None); fmt = dict(preco=d['preco'], leva=f"para levar {_peca_diz(E, d['alvo_dele'])}, se a guarda da casa não o segurar" if d['alvo_dele'] else 'e hoje não há o que levar', pagina=_cabe(_pagina_diz(E, eu, d['pagina']).rstrip('.'), 90)); pede = 'ver como você faz uma coisa que o lugar não sabe fazer'; de = q
    elif k == 'fugido': pede = 'uma noite debaixo do seu teto'; de = q
    elif k == 'comprador': fmt = dict(total=d['total']); pede = 'comprar a casa inteira'; de = q
    else: pede = 'que veja o menino: tosse desde que a sua chaminé fuma'; de = q
    letras = {l: T.VISITAS[k][1 + i].format(**fmt) for i, l in enumerate(T.LETRAS_VISITA) if ((k, l) != ('fumaca', 'b') or tem_lado(E, 'brasa_velha', eu)) and ((k, l) != ('recruta', 'a') or d.get('arma'))}      # sem brasa acesa não há o que apagar; sem arma guardada não há o que dar
    reg = dict(d, quem=q if de != lid else None)
    ja = []
    for a_ in ([q] + ([d['outro']] if k == 'selo' else [])) if de != lid else []: ja += traz_ef(E, a_, lid, _dia(E) + T.RITMO['prazo']['visita'] + 3, ja=ja)      # quem mora perto vem, e fica até a porta fechar
    mais = mais + ja + [poe('oficina/visita.vistas', list((oc(E).get('oficina/visita') or {}).get('vistas') or []) + [_visita_chave(k, d)])]
    if de == lid: reg['ladrao'] = q
    x_ = abre(E, k, 'visita', de, pede, T.RITMO['prazo']['visita'], letras, T.RITMO['padrao']['visita'], reg, motivo=f'à porta; `oficina_viva.py responde XID LETRA`', mais=mais)
    if x_:
        r = _r(E); r['quer_visita'] = None; _ap_mole(E, [poe('oficina/ritmo', r)], '(segredo do Mestre) a visita veio', tipo='variedade')
        if k == 'ladrao': _nota(E, f"De noite entraram na sua casa: {d['nome']} sumiu.")
    return x_


def _falta_visita(E, reg, letra):
    eu = estado.eu(E); p = E['gente'][eu]; k = reg['k']
    precisa = 0
    if k == 'selo': precisa = {'a': reg['taxa'], 'b': 2 * reg['taxa']}.get(letra, 0)
    if k == 'recruta' and letra == 'b': precisa = 40
    if k == 'fugido' and letra == 'b': precisa = 3
    if k == 'fumaca' and letra == 'a': precisa = 40
    if p['moedas'] < precisa: return f'faltam {precisa - p["moedas"]} de prata'
    if k == 'recruta' and letra == 'a' and not any(it['id'] == reg.get('arma') for it in _armas_guardadas(E, eu)): return 'a arma que se disse à porta já não está guardada'
    if k == 'ladrao' and letra == 'a' and estado.onde(E, eu) != _lid(E, eu): return 'o rastro se segue da casa, e você não está lá'
    return None


def _armas_guardadas(E, eu): x = ox(E, eu) or _novo_ox(); return [it for it in _na_guarda(E, eu) if it['tipo'] == 'arma' and it['dur'][0] > 0 and it['id'] not in x.get('parede', {})]
def _arma_para(E, eu): return min(_armas_guardadas(E, eu), key=lambda it: (it['cat'], it['id']), default=None)      # a mais simples que serve, e nunca a da parede
def _peca_diz(E, iid): return f"{_itens(E)[iid]['nome']} [{iid}]" if iid in _itens(E) else ''      # a peça dele que pode sair, dita antes


def _devolve_ef(E, eu, reg):
    it = _itens(E).get(reg['iid']); q = reg.get('ladrao')
    return [['item', reg['iid'], 'dono', 'poe', eu]] + ([['item', reg['iid'], 'uso', 'poe', None]] if it.get('uso') else []) if it and it.get('dono') == q else []


def _res_visita(E, reg, letra):
    """o que cada letra de cada visita faz. Devolve as linhas"""
    import gente, teste
    eu = estado.eu(E); p = E['gente'][eu]; k = reg['k']; q = reg.get('quem') or reg.get('ladrao'); lid = _lid(E, eu); d = _dia(E); ef = []; t = ''
    if not lid: return ['A casa já não é sua: ninguém espera resposta.']
    nm = _nome(E, q); x = ox(E, eu) or _novo_ox(); muda = False
    f = _falta_visita(E, reg, letra)
    if f and letra != 'c': t = f'Não deu ({f}): vale não fazer nada. '; letra = 'c'
    vivo = _vivo(E, q)
    lembra = lambda quem, txt, v: gente.lembra(E, quem, eu, txt, v) if quem and _vivo(E, quem) else []
    viu = lambda ato: _de_la(legado, 'viu_ef', E, ato, padrao=[]) or []
    paga = lambda para, n: [['pessoa', eu, 'moedas', 'soma', -n], ['pessoa', para, 'moedas', 'soma', n] if _vivo(E, para) else ['estoque', lid, 'prata', 'soma', n]]
    if k == 'ladrao':
        nome = reg.get('nome', 'a peça')
        if letra == 'a':
            r = teste.rola(E, f'segue o rastro de {nome}', 'Percepção', 24, quem=eu)
            if r['passou'] and (e := _devolve_ef(E, eu, reg)): ef += e + lembra(q, 'pegou-me com a peça dele na mão', -2); t += f'O rastro dá em {nm}: {nome} volta.'
            else: t += 'O rastro some na primeira esquina.'
        elif letra == 'b':
            if estado.sorte(E, f"oficina|guarda|{reg['iid']}").random() < 1 / 3 and (e := _devolve_ef(E, eu, reg)):
                n = min(reg['terco'], p['moedas']); ef += e + ([['pessoa', eu, 'moedas', 'soma', -n], ['estoque', lid, 'prata', 'soma', n]] if n else []); t += f'A guarda acha {nome}, e fica com {n} de prata.'
            else: t += 'A guarda não acha nada.'
        else: t += f'{nome} não volta.'
    elif k == 'selo':
        o = reg['outro']; n = reg['taxa']
        if letra == 'a': ef += paga(q, n) + lembra(q, 'pagou o selo à minha casa', 1) + lembra(o, 'pagou o selo à outra casa', -1); t += f'Você paga {n} a {nm}; {_nome(E, o)} não gosta.'
        elif letra == 'b':
            ef += paga(q, n) + paga(o, n); t += f'Os dois saem com {n} de prata cada.'
        else:
            ef += lembra(q, 'não pagou o selo', -1) + lembra(o, 'não pagou o selo', -1); x['selo_nao'] = x.get('selo_nao', 0) + 1; muda = True
            if x['selo_nao'] >= 3: x['lacre'] = d + 7; x['selo_nao'] = 0; t += f'Os dois saem sem nada, e lacram o balcão até o Dia {d + 7}.'
            else: t += 'Os dois saem sem nada, e anotam.'
    elif k == 'recruta':
        rz = reg['rapaz']; nr = _nome(E, rz); dias_fora = 28 + estado.sorte(E, f'oficina|recruta|{rz}|dias').randrange(29)
        if rz not in da_casa(E, eu): return [f'{nr} já não é da casa: {nm} vai embora.']
        if not na_casa(E, rz, eu): return [f'{nr} não está aqui: {nm} vai embora.']
        if letra == 'a':
            it = _itens(E)[reg['arma']]      # a que a porta nomeou, e nenhuma outra
            ef += [['item', it['id'], 'dono', 'poe', rz]] + sai_por_uns_dias_ef(E, rz, dias_fora)
            t += f'{nr} vai com {it["nome"]} na mão, e a peça agora é de {nr}. Volta em 28 a 56 dias; até lá não trabalha nem recebe.'
        elif letra == 'b': ef += paga(q, 40); t += f'Vai outra pessoa no lugar de {nr}. Custou 40 de prata.'
        else:
            if estado.sorte(E, f'oficina|recruta|{rz}').random() < .25:
                ef += sai_ef(E, rz)
                longe = sorted(l for l, v in E['lugares'].items() if v.get('pop') and l != lid)
                ef += [['pessoa', rz, 'lugar', 'poe', estado.sorte(E, f'oficina|recruta|foi|{rz}').choice(longe)]] + lembra(rz, 'deixou-me ir de mãos vazias', -3); t += f'{nr} vai, e não volta para a casa.'
            else: ef += sai_por_uns_dias_ef(E, rz, dias_fora) + lembra(rz, 'deixou-me ir de mãos vazias', -1); t += f'{nr} vai de mãos vazias, e volta em 28 a 56 dias. Até lá não trabalha nem recebe.'
    elif k == 'curioso':
        if letra == 'a':
            n = min(reg['preco'], _p(E, q).get('moedas', 0)); ef += [['pessoa', q, 'moedas', 'soma', -n], ['pessoa', eu, 'moedas', 'soma', n]] + vem_ef(E, d + 28, 'c:copia', dict(quem=q, pagina=reg.get('pagina'))); t += f'{nm} paga {n} de prata e copia a página.'
        elif letra == 'b': ef += viu('cala') + vem_ef(E, d + 28, 'c:curioso', dict(quem=q)); t += f'{nm} sai contente, com a página errada.'
        else:
            if reg.get('alvo_dele') and estado.sorte(E, f'oficina|curioso|{q}').random() < 1 / 3: ef += vem_ef(E, d + 3, 'c:ladrao', dict(quem=q, iid=reg['alvo_dele'], ate=d + 28))
            t += f'{nm} vai embora.'
    elif k == 'fugido':
        if letra == 'a':
            ef += lembra(q, 'escondeu-me uma noite', 2); t += f'{nm} dorme ao pé da brasa e sai antes do dia.'
            if estado.sorte(E, f'oficina|fugido|{q}').random() < 1 / 6:
                g = next((c for c in _adultos(E, lid) if _p(E, c).get('papel') in ('guarda', 'capitão')), None)
                if g: ef += lembra(g, 'escondeu quem se procurava', -1); t += f' {_nome(E, g)} ficou sabendo.'
        elif letra == 'b': ef += paga(q, 3) + lembra(q, 'deu-me de comer e mandou seguir', 1); t += f'{nm} come, agradece e segue.'
        else: ef += lembra(q, 'fechou-me a porta', -1) + viu('cobra'); t += f'{nm} vai embora na chuva.'
    elif k == 'comprador':
        total = reg['total']; resto = total // 3; primeira = total - 2 * resto
        if letra == 'a':
            if not vivo or _p(E, q)['moedas'] < primeira: t += f'{nm} já não tem a primeira parte: não há venda.'
            else:
                x['vendida'] = q; muda = True; ef += paga_de(E, q, eu, primeira) + vem_ef(E, d + 28, 'c:parte', dict(quem=q, n=resto, falta=1))
                t += f'Vendida: {primeira} de prata agora, e duas partes de {resto}, de 28 em 28 dias. Você segue trabalhando nela: {nm} paga a semana da casa, leva 1 de cada {T.DONO_PARTE} de prata do que sobrar de cada venda depois das outras partes, e a obra da casa (subir, canto, filial) agora é com {nm}.'
        elif letra == 'b':
            viz = [c for c in _adultos(E, lid, 0) if c != q][:3]; ef += [e for c in viz for e in lembra(c, 'contou-nos quem anda comprando casas', 1)] + lembra(q, 'andou falando de mim', -1); x['comprador_dia'] = d + 182; muda = True; t += f"Ouvem: {', '.join(_nome(E, c) for c in viz)}." if viz else 'Não havia vizinho para ouvir.'
        else: x['comprador_dia'] = d + 182; muda = True; t += f'{nm} agradece e vai embora.'
    elif k == 'fumaca':
        if letra == 'a': ef += [['pessoa', eu, 'moedas', 'soma', -40], ['estoque', lid, 'prata', 'soma', 40]] + lembra(q, 'subiu a chaminé por causa do meu menino', 3); t += 'A chaminé sobe, e o menino sara.'
        elif letra == 'b':
            if 'brasa_velha' in x['canto'].values(): x['calado']['brasa_velha'] = d + 91; muda = True; t += f'A brasa apaga até o Dia {d + 91}: o preparo do fogo volta a ser o do lugar.'
            else: t += 'A brasa já não está na casa: não há o que apagar.'
        else: ef += lembra(q, 'não fez nada pelo meu menino', -2); t += f'{nm} leva o menino para casa.'
    if muda: ef.append(marca(E, eu, 'oficina_x', x))
    if ef: _ap_mole(E, ef, f"{p['nome']} responde a quem bate: {T.VISITAS[k][1 + 'abc'.index(letra)].split(' (')[0].format(chance=0, terco=0, taxa=reg.get('taxa'), dobro=0, preco=reg.get('preco'), total=reg.get('total'), rapaz=_nome(E, reg.get('rapaz')), peca=(_itens(E).get(reg.get('arma')) or {}).get('nome', 'uma arma'))}", onde=lid, quem=(eu,))
    return [t] if t else []


def paga_de(E, q, eu, n): return [['pessoa', q, 'moedas', 'soma', -n], ['pessoa', eu, 'moedas', 'soma', n]]


def _vem_meu(E, k, d):
    """o que chega depois das visitas: (efeitos, linhas)"""
    import gente
    eu = estado.eu(E); q = d.get('quem'); x = ox(E, eu); nm = _nome(E, q)
    if k == 'c:copia':
        import caderno, oficio
        pag = d.get('pagina'); lid = _lid(E, eu) or _p(E, eu).get('lugar')
        if not _vivo(E, q) or not pag: return [], []
        rival = max((r for r, o in E['gente'].items() if r != eu and _vivo(E, r) and not o.get('jogador') and o.get('papel') == 'ferreiro' and o.get('lugar') == lid), key=lambda r: (oficio.mao(E['gente'][r], 'forja'), r), default=q)      # sem ferreiro ali, quem comprou fica com ela
        ef = caderno.aprende(E, rival, pag, _pagina_diz(E, eu, pag)) + [['pessoa', rival, 'treino.forja', 'soma', 20]]
        return ef, [f'A página que você vendeu a {nm} já anda na mão de {_nome(E, rival)}, que bate melhor com ela.' if rival != q else f'{nm} já trabalha com a página que você vendeu.']
    if k == 'c:curioso': return (gente.lembra(E, q, eu, 'deu-me a página errada', -1), [f'{nm} descobriu que a página era errada.']) if _vivo(E, q) else ([], [])
    if k == 'c:casa':      # quem veio de longe por um negócio volta para onde mora
        if not _vivo(E, q) or _p(E, q).get('lugar') != d['para']: return [], []
        return ([['pessoa', q, 'lugar', 'poe', d['de']]] if not _fora(E, q) else vem_ef(E, _dia(E) + 7, k, d)), []
    if k == 'c:ladrao':
        if not _vivo(E, q): return [], []
        if _fora(E, q): return (vem_ef(E, _dia(E) + 1, k, d) if _dia(E) < d['ate'] else []), []
        if not x or not d.get('iid'): return [], []
        if not any(it['id'] == d['iid'] for it in _na_guarda(E, eu)): return [], ['Mexeram de noite na sua porta, e foram embora: o que procuravam já não estava na guarda.']      # só vem pela peça que a porta nomeou
        if not _pode(E, 'visita') or not porta_livre(E): return (vem_ef(E, _dia(E) + 1, k, d) if _dia(E) < d['ate'] else []), []      # uma porta por vez: espera a noite que der
        _abre_visita(E, dict(k='ladrao', dados=dict(quem=q, iid=d['iid'], salto=False))); return [], []      # é ladrão como os outros: a mesma guarda e as mesmas letras
    if k == 'c:parte':
        if not x and _vivo(E, q): return [], [f'A casa já não é sua: {nm} não paga a parte de {d["n"]} de prata que faltava.']
        if not x or x.get('vendida') != q: return [], []
        if not _vivo(E, q) or _p(E, q)['moedas'] < d['n'] or d.get('cansou'):
            x['vendida'] = None
            return [marca(E, eu, 'oficina_x', x)], [f'A parte de {d["n"]} de prata não veio: a casa volta a ser sua, inteira, e o que já veio fica.']
        ef = paga_de(E, q, eu, d['n'])
        if d['falta']: ef += vem_ef(E, _dia(E) + 28, 'c:parte', dict(q and d, falta=d['falta'] - 1))
        return ef, [f"{nm} paga mais {d['n']} de prata pela casa."]
    return [], []


# =====================================================================================================================
# A VIRADA
ESPERA = 28      # quantos dias a mais espera quem veio trazer ou buscar e não encontrou o outro


def _marcado_com(E, v):
    """A ÚNICA PERGUNTA DE PRESENÇA DO QUE FOI MARCADO E TROCA DE MÃO (a peça resgatada, a parte da casa vendida, a prata emprestada): (o lugar do encontro, quem falta: 'ele', 'outro' ou None). None: não há o que trocar"""
    import regiao
    _, k, d = v; eu = estado.eu(E); q = d.get('quem') or d.get('pid'); x = ox(E, eu) or {}; tem = lambda: _p(E, q)['moedas'] >= d.get('n', 150)
    if not _vivo(E, q) or not (k == 'v:prego' and marca_viva and marca_viva.prego_guardada(E, d) or k == 'c:parte' and x.get('vendida') == q and tem() or k == 'p:paga' and tem()): return None
    aqui = _p(E, eu)['lugar']; lid = {'v:prego': d.get('lid'), 'c:parte': _lid(E, eu)}.get(k) or aqui
    if _fora(E, q) or regiao.saltos(E, lid).get(_p(E, q)['lugar'], 99) > 3: return lid, 'outro'
    longe = k == 'v:prego' and onde_esta(E, eu, d['iid']) or None      # a peça que ficou noutra casa, ou noutra arca, não atravessa a estrada
    return lid, 'ele' if _impedido(E, eu) or aqui != lid else 'peça' if longe and longe != lid else None


def _espera(E, v):
    """o que está marcado para hoje acontece (devolve (True, [])), ou espera os dois se encontrarem: diz-se uma vez, no dia, e não corre pena por isso senão a que a frase avisa"""
    m = _marcado_com(E, v)
    if not m or not m[1]: return True, []
    dia_, k, d = v; lid, quem = m; q = d.get('quem') or d.get('pid'); nm = _nome(E, q); fim = d.setdefault('ate_', _dia(E) + ESPERA)
    if quem == 'peça':
        nova = d.get('dito') != quem; d['dito'] = quem
        if _dia(E) <= fim: return False, [f"{nm} veio buscar a peça que você guarda, e ela está {estado.em(E, onde_esta(E, estado.eu(E), d['iid']))}: espera {estado.em(E, lid)} até o Dia {fim}. Se você não a trouxer, leva a mal, e conta na praça."] if nova else []
    if k != 'p:paga' and _dia(E) > fim and (k == 'v:prego' or quem == 'outro'): d['cansou'] = quem; return True, []
    if d.get('dito') == quem: return False, []
    d['dito'] = quem
    if quem == 'outro': return False, [] if k == 'c:parte' else [f"{nm} ainda não pôde vir {'buscar a peça que você guarda' if k == 'v:prego' else f'''devolver os {d.get('n', 150)} de prata: está {estado.em(E, estado.onde(E, q))}'''}. Fica para quando se encontrarem{f', até o Dia {fim}' if k == 'v:prego' else ''}."]
    return False, [{'v:prego': f"{nm} veio buscar a peça que você guarda, e não o achou {estado.em(E, lid)}: espera ali até o Dia {fim}. Se você não aparecer com ela, leva a mal, e conta na praça.",
                    'c:parte': f"{nm} tem à mão a parte de {d['n']} de prata da casa: paga-a quando você estiver {estado.em(E, lid)}.", 'p:paga': f"{nm} tem os {d.get('n', 150)} de prata que você emprestou: paga quando o encontrar num povoado."}[k]]


def _vens(E):
    out = []
    L = copy.deepcopy((oc(E).get('oficina/dilema') or {}).get('vem') or []); era = copy.deepcopy(L); venc = []; fica = []
    for v in L:
        vai, t = _espera(E, v) if v[0] <= _dia(E) else (False, []); out += t; (venc if vai else fica).append(v)
    if fica == era: return out
    if not _ap_mole(E, [poe('oficina/dilema.vem', fica)], '(segredo do Mestre) o que estava marcado chega', tipo='variedade'): return []
    for v in venc:
        _, k, dados = v; m = _marcado_com(E, v); [dados.pop(c, None) for c in ('ate_', 'dito')]
        if k.startswith('c:'): ef, linhas = _vem_meu(E, k, dados)
        else:
            r = _de_la(legado if k.startswith('p:') else marca_viva, 'vem', E, k, dados, padrao=([], []))
            ef, linhas = r if isinstance(r, tuple) else (r or [], [])
        if m and not m[1] and not dados.get('cansou'): t_ = traz_ef(E, dados.get('quem') or dados.get('pid'), m[0], _dia(E) + 1, ja=ef); ef = t_[:1] + ef + t_[1:]      # quem mora a até 3 trechos vem até ele, e volta no dia seguinte
        if _ap_mole(E, ef, '(segredo do Mestre) o que estava marcado acontece', tipo='variedade'): out += linhas or []
    return out


def _dia_casa(E, eu):
    """o miúdo de cada dia: a brasa, o freguês, o sino, a casa que volta"""
    out = _volta_gente(E, eu) + _volta_casa(E, eu)
    if not _lid(E, eu): _fecha_casa(E, eu)                 # a casa se foi por outra porta que não avisou
    lid = _lid(E, eu); m = _m(E, eu); d = _dia(E); out += _acerta_mortos(E, eu) + _recolhe(E, eu)
    x = ox(E, eu)
    if not x or not lid: return out
    muda = False
    if len(x['parede']) != len(m['oficina_x'].get('parede') or {}): muda = True      # a que já não é dele, ou está em uso, sai do registro
    if x.get('armada') and m.get('viagem') and tem_lado(E, 'bigorna_carro', eu): x['armada'] = None; muda = True
    if tem_lado(E, 'brasa_velha', eu):
        dorme = em_casa(E, eu) or bool(_quem_no_posto(E, 'fogueiro', eu)) or __import__('ramos').vigia(E, eu)      # (variedade)
        if dorme:
            if x.get('fria'): x['fria'] = 0; muda = True
        else:
            x['fria'] = x.get('fria', 0) + 1; muda = True
            if x['fria'] >= 2: x['calado']['brasa_velha'] = True; x['fria'] = 0; out.append('A sua brasa apagou: duas noites sem ninguém dormir perto (`oficina_viva.py casa conserta brasa_velha`, 4 blocos e 2 de carvão).')
    f = x.get('fregues')
    if f and d - f[3] >= M.SEMANA:
        if muda: _ap_mole(E, [marca(E, eu, 'oficina_x', x)], f'a casa de {_nome(E, eu)}', onde=lid, quem=(eu,))      # o que o dia já mudou (a brasa, a parede) grava-se antes: a venda relê a casa
        t = _vende(E, f[0], f[1], f[2], lid, feitor=_feitor(x, f[0]) or _do_oficial(E, eu, f[0])); x = ox(E, eu); x['fregues'] = None; muda = True
        out.append(t or f'{_nome(E, f[1])} cansou de esperar no balcão e foi embora sem comprar.')
    if x.get('sino') and d - x['sino'] > 5:
        import gente
        x['sino'] = None; muda = True
        viz = [k for k in _adultos(E, lid, 0)][:3]
        _ap_mole(E, [e for k in viz for e in gente.lembra(E, k, eu, 'não acudiu quando o sino tocou', -2)], f"{_nome(E, eu)} não acode o sino", onde=lid, quem=(eu,))
        out.append('Você não acudiu o sino: a rua lembra.')
    if muda: _ap_mole(E, [marca(E, eu, 'oficina_x', x)], f'a casa de {_nome(E, eu)}', onde=lid, quem=(eu,))
    return out


def _semana_casa(E, eu):
    out = _loja_semana(E, eu) + _fiado_semana(E, eu)
    ef = _de_la(legado, 'semana', E, padrao=[])
    if ef: _ap_mole(E, ef, f'a semana na casa de {_nome(E, eu)}', quem=(eu,))
    x = ox(E, eu)
    if x and tem_lado(E, 'mesa_comprida', eu) and _dia(E) - x.get('mesa', _dia(E)) >= 56:
        x['calado']['mesa_comprida'] = True; x['mesa'] = _dia(E)
        if _ap_mole(E, [marca(E, eu, 'oficina_x', x)], 'a mesa comprida esfria', quem=(eu,)): out.append('A mesa comprida virou só tábua: você não se senta ali há 56 dias (`casa conserta mesa_comprida`).')
    return out


def _metal_do_mes(E, lid):
    """o que as 2 de metal da peça do oficial custam hoje, Comum e Incomum: a mesma conta do dia em que se cobra"""
    import mercado
    return ' ou '.join(str(math.ceil(2 * (mercado.preco(E, lid, f'metal:{c}') or 0))) for c in (0, 1))


def _oficial_faz(E, eu, x):
    """com o personagem fora, o oficial bate uma peça e a põe na parede (ou guarda)"""
    import itens, mercado, pecas
    lid = _lid(E, eu); out = []
    for o in _quem_no_posto(E, 'oficial', eu):
        if em_casa(E, eu): break
        r = estado.sorte(E, f'oficina|oficial|{o}'); cat = r.randrange(2); bem = f'metal:{cat}'
        custo = math.ceil(2 * (mercado.preco(E, lid, bem) or 0)); tem = (E['lugares'][lid].get('estoque') or {}).get(bem, 0)
        if not custo or tem < 2 or E['gente'][eu]['moedas'] < custo: out.append(f'{_nome(E, o)} não teve metal (ou a bolsa não deu) para a peça do mês.'); continue
        sai = pecas.obra(E, o, cat, lid, r)
        ef = [['estoque', lid, bem, 'soma', -2], ['pessoa', eu, 'moedas', 'soma', -custo], ['estoque', lid, 'prata', 'soma', custo]]
        if sai['cat'] is None:
            if _ap_mole(E, ef, f'{_nome(E, o)} perde uma obra na casa', onde=lid, quem=(eu, o)): out.append(f'{_nome(E, o)} perdeu a peça do mês: {custo} de prata em metal.')
            continue
        fam = r.choice(('adaga', 'espada', 'machado', 'lança', 'maça'))
        it = itens.item('arma', sai['cat'], familia=fam, feito_por=o); it['dono'] = eu
        ef.append(['item', 'nasce', it])
        if _ap_mole(E, ef, f'{_nome(E, o)} bate uma peça na casa de {_nome(E, eu)}', onde=lid, quem=(eu, o)):
            out.append(f"{_nome(E, o)} bateu {it['nome']} na sua ausência ({custo} de prata em metal).")
            iid = max((i for i, v in _itens(E).items() if v.get('dono') == eu and v.get('feito_por') == o), key=lambda i: (len(i), i))
            y = ox(E, eu)
            if tem_lado(E, 'balcao', eu) and sum(1 for v in y['parede'].values() if v[0] != 'guarda') < _vagas_parede(E, eu): y['parede'][iid] = ['justo', _dia(E), o]
            else: out[-1] += _fica(E, eu, y, iid, o)
            _ap_mole(E, [marca(E, eu, 'oficina_x', y)], 'a peça do oficial fica na casa', quem=(eu,))
    return out


def _mes_casa(E, eu):
    lid = _lid(E, eu); x = ox(E, eu); out = []
    if not x or not lid: return out
    out += _oficial_faz(E, eu, x); x = ox(E, eu); import gente, oficio; d = _dia(E); ef = []
    s = estado.sorte(E, 'oficina|mes')
    if tem_lado(E, 'quarto_trancado', eu) and (ap := _quem_no_posto(E, 'aprendiz', eu)):
        a = ap[0]
        if x.get('pergunta'):
            if (a := x['pergunta'][1]) in ap: ef += gente.lembra(E, a, eu, 'fechou a porta na minha cara', -1); x['pergunta'] = None; out.append(f'{_nome(E, a)} não perguntou de novo sobre o quarto, e não esqueceu.')
        else: x['pergunta'] = [d, a]; out.append(f'{_nome(E, a)} perguntou o que há atrás da porta trancada (`casa mostra`, 1 bloco; sem resposta, leva a mal).')
    if tem_lado(E, 'sino', eu) and em_casa(E, eu) and not x.get('sino') and s.random() < .5:
        x['sino'] = d; out.append(f'O sino de um vizinho tocou: `oficina_viva.py casa acode` (1 bloco; 1 em 6 de sair ferido) até o Dia {d + 5}, ou a rua lembra.')
    # a vila cresce em volta da casa grande
    b = oficio.banca(E, lid, 'forja') or 0; dele = T.NIVEL[nivel(E, eu) or 1]['banca']
    if x.get('ergueu') != lid and dele - b >= 2:
        if x.get('acima') is None: x['acima'] = d
        elif d - x['acima'] >= 91:
            if _ap_mole(E, [['lugar', lid, 'oficina', 'poe', b + 1]], f'a oficina {estado.de(E, lid)} cresce em volta da casa', tipo='mestre', onde=lid): x['ergueu'] = lid; out.append(f'Em volta da sua casa, a oficina {estado.de(E, lid)} cresceu.')
    else: x['acima'] = None
    if x.get('ergueu') == lid and nivel(E, eu) <= 1:
        if _ap_mole(E, [['lugar', lid, 'oficina', 'poe', max(0, b - 1)]], f'a oficina {estado.de(E, lid)} volta ao que era', tipo='mestre', onde=lid): x['ergueu'] = None
    _ap_mole(E, ef + [marca(E, eu, 'oficina_x', x)], f'o mês na casa de {_nome(E, eu)}', onde=lid, quem=(eu,))
    ch = chance_visita(E, eu)
    if ch and s.random() * 100 < ch:
        r = _r(E); r['quer_visita'] = d; _ap_mole(E, [poe('oficina/ritmo', r)], '(segredo do Mestre) alguém vem à porta', tipo='variedade')
    return out


def virada(E):
    if not G.vale(E): return
    eu = _eu(E)
    if not eu: return
    out = list(resolve(E))
    out += _vens(E)
    for m in (marca_viva, legado):
        ef = _de_la(m, 'dia', E, padrao=[])
        if ef: _ap_mole(E, ef, '(segredo do Mestre) a oficina: o que tinha data', tipo='variedade')
    out += _dia_casa(E, eu)
    d = _dia(E)
    if (d - 1) % M.SEMANA == 0: out += _semana_casa(E, eu)
    if (d - 1) % 28 == 3:
        ef = (_de_la(marca_viva, 'mes', E, padrao=[]) or []) ; _ap_mole(E, ef, '(segredo do Mestre) o mês da marca', tipo='variedade'); _de_la(marca_viva, 'conserta_mes', E, {f[1] for f in ef if f[0] == 'item'})
        ef = (_de_la(legado, 'mes', E, padrao=[]) or []); _ap_mole(E, ef, '(segredo do Mestre) o mês da casa', tipo='variedade')
        out += _mes_casa(E, eu)
    if estado.estacao(E) == 'inverno' and (d - 1) % M.ESTACAO == 0:
        _ap_mole(E, _de_la(legado, 'ano', E, padrao=[]), '(segredo do Mestre) o ano na casa', tipo='variedade')
    _portas(E)
    for t in out:
        if t: _nota(E, t)


# =====================================================================================================================
# OS PONTOS
@G.em('obra.valor')
def _valor(c, E, pid, o):
    """o que a casa soma na obra batida ali (previa: a mesa pergunta; nada se grava)"""
    import oficio, tabelas_oficio as O
    of = o.get('oficio') or 'forja'
    if of not in ('forja', 'couro') or pid not in E['gente']: return None
    lid = o.get('lugar') or E['gente'][pid]['lugar']
    L = list(_de_la(legado, 'soma_obra', E, pid, o, padrao=[]) or [])
    x = _m(E, pid).get('oficina_x'); perde = 0
    if isinstance(x, dict) and nivel(E, pid):
        na_casa = _lid(E, pid) == lid; armada = tem_lado(E, 'bigorna_carro', pid) and x.get('armada') == lid
        if na_casa or armada:
            b = oficio.banca(E, lid, of) or 0; g = (T.NIVEL[nivel(E, pid)]['banca'] if na_casa else 0) - b
            if g > 0: L.insert(0, ('processo', 'a sua oficina', g))
        if na_casa:
            tem = oficio.preparos(E, pid, lid, of); sobe_ = 2 if nivel(E, pid) >= 4 else 1; usados = c.get('preparo', 0)
            for lado, prep, nome in (('brasa_velha', 'fogo', 'a brasa que não morre'), ('pedra_viva', 'bigorna', 'a bigorna na pedra viva')):
                v = tem.get(prep)
                if not tem_lado(E, lado, pid) or (v is not None and v >= c['cat']) or c['cat'] > min(4, (-1 if v is None else v) + sobe_) or usados + O.PREPARO_CADA > O.PREPARO_MAX: continue
                usados += O.PREPARO_CADA; L.append((O.PREPARO_DA_PARTE[prep], nome, O.PREPARO_CADA))
            if tem_lado(E, 'bigorna_carro', pid) and (tem.get('bigorna') is not None and tem['bigorna'] >= c['cat']): perde = O.PREPARO_CADA
    sobra = T.SOMA['alta' if c['cat'] >= T.SOMA['desde'] else 'baixa']
    for parte, nome, n in L:
        n = min(n, sobra); sobra -= n
        if n > 0: oficio.na_parte(c, 'paciencia' if parte == 'quarto' else parte, nome, n)
    if perde: oficio.na_parte(c, O.PREPARO_DA_PARTE['bigorna'], 'a bigorna é de carroça', -perde)
    return c


@G.em('obra.mostra')
def _mostra(E, pid, o):
    x = _m(E, pid).get('oficina_x')
    if not isinstance(x, dict) or not nivel(E, pid): return []
    L = [_nome_lado(l) for l in (x.get('canto') or {}).values() if l in ('brasa_velha', 'pedra_viva', 'bigorna_carro') and tem_lado(E, l, pid)]
    return [f"A casa: {', '.join(L)}."] if L and pid == estado.eu(E) else []


@G.em('obra.fechou')
def _fechou(E, pid, iid, o):
    eu = estado.eu(E)
    if pid != eu or not isinstance(_m(E, pid).get('oficina_x'), dict): return []
    x = ox(E, pid); lid = _lid(E, pid); out = []
    if not lid or (o.get('lugar') or E['gente'][pid]['lugar']) != lid: return []
    mv = _quem_no_posto(E, 'mao_velha', pid)
    if mv and em_casa(E, pid) and o.get('fim') == 'perdeu' and _dia(E) - x.get('velha', -999) >= 91:
        ja = o.get('volta') or {}; volta = {b: (n // 2) - ja.get(b, 0) for b, n in (o.get('materia') or {}).items()}
        volta = {b: n for b, n in volta.items() if n > 0}
        if volta:
            x['velha'] = _dia(E)
            if _ap_mole(E, [['pessoa', pid, 'carga.' + b, 'soma', n] for b, n in volta.items()] + [marca(E, pid, 'oficina_x', x)], f'{_nome(E, mv[0])} salva matéria de uma obra que se perdia', onde=lid, quem=(pid, mv[0])):
                o['velha'] = True; o['volta'] = {b: ja.get(b, 0) + volta.get(b, 0) for b in set(ja) | set(volta)}
                out.append(f'{_nome(E, mv[0])} manda parar a tempo: voltam {_bens_diz(volta)}.')
    if mv and o.get('nucleo'):
        if _ap_mole(E, sai_por_uns_dias_ef(E, mv[0], 28), f'{_nome(E, mv[0])} larga o avental', onde=lid, quem=(mv[0],)):
            out.append(f'{_nome(E, mv[0])} larga o avental e sai por 28 dias, sem dizer por quê.')
    x = ox(E, pid)
    if iid and tem_lado(E, 'patio', pid) and estado.estacao(E) != 'inverno' and o.get('sai', o.get('cat', 0)) >= 2 and o.get('fim') == 'acertou' and _dia(E) - x.get('patio', -999) >= M.SEMANA:
        import dons
        x['patio'] = _dia(E); fm = dons.fama(E, pid, 1)
        if fm and _ap_mole(E, fm + [marca(E, pid, 'oficina_x', x)], f'a rua vê {_nome(E, pid)} bater no pátio', onde=lid, quem=(pid,)): out.append('A rua viu a obra sair no pátio: fama +1.')
    return out


@G.em('bloco')
def _bloco(E, pid, esforco, dorme):
    if esforco != 'pesado' or dorme or pid != estado.eu(E) or not tem_lado(E, 'fole_burro', pid) or _p(E, pid).get('lugar') != _lid(E, pid) or _fora(E, pid): return []
    m = _m(E, pid)
    if m.get('pesados_dia') == _dia(E) and m.get('pesados'): return []
    return [['pessoa', pid, 'cansaco', 'soma', -(M.ESFORCO['pesado'] - M.ESFORCO['leve'])]]


@G.em('viagem.encontro')
def _encontro(enc, E, pid, v):
    if not enc or enc.get('tipo') != 'bando' or pid != estado.eu(E) or not tem_lado(E, 'bigorna_carro', pid): return None
    return dict(enc, n=enc['n'] + 1)


@G.em('viagem.chega')
def _chega(E, pid):
    if pid != estado.eu(E): return []
    out = _recolhe(E, pid)
    for m in (marca_viva, legado): out += _de_la(m, 'chegou', E, pid, padrao=[]) or []
    return out[:3]


@G.em('morte')
def _morte(E, pid):
    out = []; eu = _eu(E)
    for m in (marca_viva, legado): out += _de_la(m, 'morreu', E, pid, padrao=[]) or []
    return out + (_acerta_mortos(E, eu) if eu and pid != eu else [])


@G.em('peca.vendida', ordem=55)
def _na_loja(E, pid, iid, lid):
    """a peça do oficial vendida na loja da vila também lhe rende a metade (a do balcão, a dos fundos e a fiada já saem repartidas)"""
    if not G.vale(E) or pid != estado.eu(E): return None
    if not (q := _do_oficial(E, pid, iid)): _da_parede(E, pid, iid); return None
    h = re.search(r'vendeu à loja .*, por ([\d.]+) de prata', ((_itens(E)[iid].get('historia') or [''])[-1])); n = int(h.group(1).replace('.', '')) // 2 if h else 0
    n = min(n, E['gente'][pid]['moedas'])
    _da_parede(E, pid, iid)
    if n and _ap_mole(E, [['pessoa', pid, 'moedas', 'soma', -n], ['pessoa', q, 'moedas', 'soma', n]], f'{_nome(E, q)} recebe a metade da peça que bateu', onde=lid, quem=(pid, q)): return [f'{n} para {_nome(E, q)} (foi quem a bateu).']
    return None


@G.em('queda.oficina', ordem=60)
def _perdeu(E, pid, lid, por): _fecha_casa(E, pid, lid)


def _fecha_casa(E, pid, lid=None):
    """A ÚNICA PORTA DA CASA PERDIDA: a gente vai embora; o nível, os cantos, o fiado e a obra paga esperam 182 dias com ela"""
    x = ox(E, pid); G_ = list(_toda_a_gente(E, pid))
    if not x and not G_: return
    ef = sai_ef(E, G_, pid=pid); nomes = [_nome(E, k) for k in G_ if _vivo(E, k)]
    if x: x = _x_de(E, pid, ef); x.update(fregues=None, armada=None, sino=None, pergunta=None, lid=lid or x.get('lid')); ef += [marca(E, pid, 'oficina_x_perdida', dict(x=x, ate=_dia(E) + 182)), marca(E, pid, 'oficina_x', None)]
    if not _ap_mole(E, ef, f'{_nome(E, pid)} perde também o que a casa tinha crescido', tipo='variedade', quem=(pid,)): return
    _nota(E, 'Com a oficina foram-se o nível, os cantos' + (f" e a gente da casa ({', '.join(nomes)})" if nomes else '') + (', e o fiado por receber' if (x or {}).get('fiado') else '') + '.' + (' Se ela voltar em 182 dias, volta um degrau abaixo, sem a gente.' if x else ''))
    ficou = [i for i, (l_, _) in _pecas_da_casa(E, pid).items() if not em_casa(E, pid, l_)]
    if ficou: _nota(E, f"{', '.join(_itens(E)[i]['nome'] for i in ficou)}: {'ficou' if len(ficou) == 1 else 'ficaram'} guardadas lá, {estado.em(E, _pecas_da_casa(E, pid)[ficou[0]][0])}, até você passar." if len(ficou) > 1 else f"{_itens(E)[ficou[0]]['nome']} ficou lá, {estado.em(E, _pecas_da_casa(E, pid)[ficou[0]][0])}, até você passar.")
    for t in _recolhe(E, pid): _nota(E, t)
    for o in _obras(x): _nota(E, f'A obra paga ({_obra_nome(E, o)}, {_obra_feito(o)}) fica com ela: volta guardada, se a casa voltar.')
    for t in linhas_arca(E, pid) if pid == estado.eu(E) else []: _nota(E, t)


def _volta_casa(E, eu):
    """a casa perdida que volta a tempo, um degrau abaixo; ou o prazo que passou, com o que se perdeu de vez. Devolve as linhas"""
    m = _m(E, eu); perd = m.get('oficina_x_perdida')
    if not isinstance(perd, dict): return []
    y = copy.deepcopy(perd['x'])
    if _dia(E) > perd['ate']:
        tem = [_itens(E)[i]['nome'] for i, (_, _) in _pecas_da_casa(E, eu).items() if i in (y.get('parede') or {})]
        if tem and _impedido(E, eu): return []      # o que ainda está lá só lhe chega a um povoado
        if not _ap_mole(E, [marca(E, eu, 'oficina_x_perdida', None)], '(segredo do Mestre) a casa antiga se perdeu de vez', tipo='variedade'): return []
        tinha = [T.NIVEL[y.get('nivel', 1)]['nome']] + [_nome_lado(l) for l in (y.get('canto') or {}).values()]
        return [f"A casa que você perdeu já não volta: foram-se de vez {', '.join(tinha)}."] + ([f"Mandam-lhe pela mão de quem vinha para cá o que tinha ficado nela: {', '.join(tem)}."] if tem else []) + [_perde_obra(E, y, o, 'Com ela') + '.' for o in _obras(y)]
    if not _lid(E, eu) or ox(E, eu) or isinstance(m.get('emprestada'), dict): return []
    L, _ = _baixa(E, eu, y, 0, {})
    if not _ap_mole(E, [marca(E, eu, 'oficina_x', y), marca(E, eu, 'oficina_x_perdida', None)], f'{_nome(E, eu)} volta à casa', onde=_lid(E, eu), quem=(eu,)): return []
    return [f"A casa volta, {'um degrau abaixo' if perd['x'].get('nivel', 1) > 1 else 'no primeiro degrau'} (nível {y['nivel']})" + (f": {'; '.join(L)}" if L else '') + '.']


def herda_casa(E, morto, h):
    """a casa do morto: (quem fica com ela, ou None; a casa como lhe chega, ou None; os aprendizes que ficam com o herdeiro; o que se diz). A mesma conta para a casa e para a gente"""
    x = ox(E, morto); lid = _lid(E, morto); todos = {k: v for k, (v, _) in _toda_a_gente(E, morto).items() if _vivo(E, k) and k != h}; dono = None
    if lid and not isinstance(_m(E, morto).get('emprestada'), dict):
        dono = h
        if legado and getattr(legado, '_herdeiro_de', None):
            import reinos
            dono = legado._herdeiro_de(E, morto, h, 'oficina', legado.T.LEI_DA_TERRA.get(reinos.reino_de(E, _p(E, morto).get('lugar')), 'parente'))
        if _lid(E, dono): dono = None                      # quem já tem a sua não fica com duas
    if dono == h: G_ = {k: v for k, v in todos.items() if v != 'aprendiz' or _de_la(legado, 'fica_com', E, k, morto, padrao=False)}
    else: G_ = {k: v for k, v in todos.items() if k != dono and v != 'aprendiz'}
    L = []; y = None
    if dono:
        y = x or _novo_ox(); L, vao = _baixa(E, morto, y, 0, G_); G_ = {k: v for k, v in G_.items() if k not in vao}
        y['gente'] = {k: v for k, v in (y.get('gente') or {}).items() if k in G_}; y['desde'] = {k: v for k, v in (y.get('desde') or {}).items() if k in y['gente']}; y['deve'] = {k: v for k, v in (y.get('deve') or {}).items() if k in G_}
        y.update(fregues=None, armada=None, sino=None, pergunta=None)
        if not x and not G_: y = None                      # a oficina que nunca cresceu passa como era
    else:
        G_ = {}
        if x: L = [f'a casa cai com quem a ergueu ({_nome(E, morto)})'] + [_perde_obra(E, x, o, 'com ela') for o in _obras(x)]
    return dono, y, [k for k, v in G_.items() if v == 'aprendiz'] if dono == h else [], L


@G.em('heranca', ordem=75)                                # depois da do legado (que diz quem fica com a oficina)
def _heranca(E, morto, herdeiro):
    lid = _lid(E, morto)
    if not lid: return []
    dono, y, _, L = herda_casa(E, morto, herdeiro)
    if L and (dono in (None, herdeiro)): _nota(E, f"A casa de {_nome(E, morto)}: {'; '.join(L)}.")
    ef = [marca(E, morto, 'oficina_x', None), marca(E, morto, 'oficina_propria', None)]
    if not dono: return ef
    return ef + [marca(E, dono, 'oficina_propria', lid)] + ([marca(E, dono, 'oficina_x', y)] if y else []) + [['pessoa', dono, 'marca.oficina_paga', 'poe', _dia(E) + 28]]


# =====================================================================================================================
# A TELA
def _abertas(E):
    """o que espera resposta, sem causa nenhuma"""
    out = []
    for a in ('volta', 'dilema', 'visita'):
        reg = _aberta(E, a)
        if reg and reg.get('eu') == estado.eu(E): out.append(reg)
    return out


def _pede_agora(E, eu):
    x = ox(E, eu) or {}; out = []
    if x.get('fregues'): out.append('um freguês espera (`casa vende sim|nao`)')
    if x.get('sino'): out.append('o sino tocou (`casa acode`)')
    if x.get('pergunta'): out.append('o aprendiz pergunta (`casa mostra`)')
    for c, lado in (x.get('canto') or {}).items():
        if (x.get('calado') or {}).get(lado) is True: out.append(f'{_nome_lado(lado)} {_par_lado(lado, "calado", "calada")} (`casa conserta {lado}`)')
    if x.get('obra'): out.append(f"obra na casa: {x['obra']['feitos']} de {x['obra']['blocos']}")
    if x.get('guardadas'): out.append('obra guardada: ' + ', '.join(f"{_obra_nome(E, o)} ({o['feitos']} de {o['blocos']}, nível {o['nivel']})" for o in x['guardadas']))
    return out


def _cabe(t, n):
    b = t.encode()
    return t if len(b) <= n else b[:n - 3].decode('utf-8', 'ignore') + '...'


def mesa(E):
    if not G.vale(E) or not _eu(E): return []
    eu = _eu(E); L = []; sobra = T.MESA_BYTES
    m = (_de_la(marca_viva, 'linhas_mesa', E, padrao=[]) or []) or (_de_la(legado, 'linhas_mesa', E, padrao=[]) or [])
    if m: L.append(_cabe(m[0], 140)); sobra -= len(L[0].encode()) + 1
    p = _pede_agora(E, eu)
    if _abertas(E): p.insert(0, 'alguém espera resposta')
    if p and sobra > 30: L.append(_cabe('**A casa**: ' + '; '.join(p), sobra))
    return L


def voce(E):
    if not G.vale(E) or not _eu(E): return []
    eu = _eu(E); x = ox(E, eu); out = []
    if x and nivel(E, eu):
        out.append(f"Casa: {T.NIVEL[x['nivel']]['nome']} (nível {x['nivel']})" + (f"; {', '.join(_nome_lado(l) for l in x['canto'].values())}" if x['canto'] else '') + (f"; à mesa: {_gente_diz(E, eu)}" if da_casa(E, eu) else ''))
    out += linhas_arca(E, eu)
    for m in (marca_viva, legado): out += _de_la(m, 'linhas_voce', E, padrao=[]) or []
    return out


def so_mestre(E):
    if not G.vale(E): return []
    r = oc(E).get('oficina/ritmo') or {}; out = [f"oficina: porta em {r.get('ult', '-')}, agenda {r.get('agenda') or '[]'}, visita {chance_visita(E) if _eu(E) else 0}% por mês"]
    for m in (marca_viva, legado): out += _de_la(m, 'linhas_mestre', E, padrao=[]) or []
    return out


def retomar(E):
    if not G.vale(E) or not _eu(E): return []
    cx_ = E['mundo'].get('caixa') or {}; out = [f"oficina: à porta, {estado.em(E, r.get('lugar') or _lid(E, _eu(E)) or _p(E, _eu(E))['lugar'])}, {_nome(E, cx_[r['xid']]['de'])}, {cx_[r['xid']]['pede']} (`oficina_viva.py responde {r['xid']} LETRA`)" for r in _abertas(E) if r['xid'] in cx_ and cx_[r['xid']].get('fim') is None]
    p = _pede_agora(E, _eu(E))
    return out + (['a casa: ' + '; '.join(p)] if p else [])


def ver(E, eu):
    lid = _lid(E, eu); x = ox(E, eu) or _novo_ox(); out = []
    if not lid: return 'Não há oficina própria (`oficina_propria.py ergue`).' + ''.join('\n' + t for t in voce(E))
    n = nivel(E, eu) or 1; c = custo_semana(E, eu); ate = _m(E, eu).get('oficina_paga')
    out.append(f"A CASA {estado.em(E, lid).upper()}: {T.NIVEL[n]['nome']} (nível {n}). Por semana: {c['total']} de prata (" + ', '.join(f'{nm} {v}' for nm, v in c['L']) + ')' + (f"; {atraso_diz(E, eu)}." if atraso_diz(E, eu) else f"; a próxima no Dia {ate}." if isinstance(ate, int) else '.'))
    out.append(f"Atraso: a cada {T.QUEDA} dias sem pagar, a casa desce um nível (no nível 1, perde-se aos 28)." if x['nivel'] > 1 else 'Atraso: 28 dias sem pagar, perde-se a oficina.')
    if x['canto']:
        for canto, lado in x['canto'].items():
            nome, *_, faz, cobra, cala = T.CANTO[canto][lado][0], T.CANTO[canto][lado][4], T.CANTO[canto][lado][5], T.CANTO[canto][lado][6]
            cl = x['calado'].get(lado)
            out.append(f"- {nome} (`{lado}`): {_lado_diz(E, eu, faz)}. Cobra: {_lado_diz(E, eu, cobra)}." + (f' {_par_lado(lado, "CALADO", "CALADA")} (`casa conserta {lado}`).' if cl is True else f' {_par_lado(lado, "Calado", "Calada")} até o Dia {cl}.' if cl and cl > _dia(E) else ''))
    dona = _comprou(E, x)
    if dona: out.append(f"A CASA É DE {_nome(E, dona).upper()}, que a comprou: paga a semana ({semana(E, eu)} de prata), leva 1 de cada {T.DONO_PARTE} do que sobrar de cada venda, e decide o que se constrói nela. Com você ficam a bancada, o balcão, a parede, a arca, a gente que se senta à mesa (a paga dela é sua) e o trabalho.")
    livres = [(c_, l_) for c_, v in T.CANTO.items() for l_ in v if x['canto'].get(c_) != l_] if not dona else []
    s = estado.sorte_fixa(E, f'oficina|casa|{_dia(E) // M.SEMANA}')
    if livres:
        out.append(f"A casa pede (cantos: {len(x['canto'])} de {T.NIVEL[n]['cantos']}; todos os lados e preços: `casa canto`):")
        for c_, l_ in s.sample(livres, min(2, len(livres))):
            out.append(f'- `casa canto {l_}`: {_lado_preco(E, eu, l_)}')
    if n < 5 and not dona and not any(o['k'] == 'nivel' and o['n'] == n + 1 for o in _obras(x)): out.append('Subir (`casa sobe`): ' + diz_nivel(E, n + 1, lid))
    if da_casa(E, eu): out.append('À mesa: ' + _gente_diz(E, eu) + '.' + ('' if all(na_casa(E, k, eu) for k in da_casa(E, eu)) else ' Quem está fora não trabalha nem recebe.'))
    for o in _obras(x): out.append(f"Obra paga: {_obra_nome(E, o)}, {_obra_feito(o)} (`{_obra_cmd(o)}`)." if o == x.get('obra') else f'Obra guardada: {_obra_parada(E, o)}.')
    pend = {i: v for i, v in x['parede'].items() if v[0] != 'guarda'}; guar = [i for i in x['parede'] if i not in pend]
    if guar: out.append('Na guarda da casa, até você voltar: ' + ', '.join(f"{_itens(E)[i]['nome']} [{i}]" for i in guar) + '.')
    if pend:
        out.append(f"Na parede ({len(pend)} de {_vagas_parede(E, eu)}): " + '; '.join(f"{_itens(E)[i]['nome']} [{i}] a {preco_balcao(E, lid, _itens(E)[i], v[0])} ({v[0]})" for i, v in pend.items()) + '.')
    if (g := _na_guarda(E, eu)): out.append(f"Se entrar ladrão, a peça que ele leva é {_peca_diz(E, g[0]['id'])}; na Arca Enterrada ele não a acharia.")
    if x['fiado']: out.append('Fiado: ' + '; '.join(f'{_nome(E, k)} deve {v[1]}' for k, v in x['fiado'].items()) + '.')
    out += linhas_arca(E, eu)
    out += _de_la(legado, 'linhas_licao', E, padrao=[]) or []
    for r in _abertas(E):
        cx = (E['mundo'].get('caixa') or {}).get(r['xid'])
        if not cx or cx.get('fim') is not None: continue
        la = r.get('lugar') or lid; preso = _impedido(E, eu); L_ = {k: v for k, v in cx['opcoes'].items() if em_casa(E, eu, la) and not preso or k == cx['padrao'] and not preso}
        out.append(f"À porta, {estado.em(E, la)} ({r['xid']}, até o Dia {cx['prazo']}): {_nome(E, cx['de'])}, {cx['pede']}. " + (f'Agora não há como responder: {preso}. ' if preso else 'As respostas: ' if len(L_) == len(cx['opcoes']) else 'De longe só vale, por recado: ') + ' · '.join(f'{k}) {v}' for k, v in L_.items()) + ('' if preso else f" — `oficina_viva.py responde {r['xid']} LETRA`") + ('; as outras, só lá, em pessoa' if L_ and len(L_) < len(cx['opcoes']) else '') + f"{'C' if preso else '; c'}alar vale {cx['padrao']}.")
    p = _pede_agora(E, eu)
    if p: out.append('Agora: ' + '; '.join(p) + '.')
    return '\n'.join(out)


# =====================================================================================================================
# OS COMANDOS
def _num(t):
    if not str(t).isdigit(): _nao(f'"{t}" não é um número.')
    return int(t)


def _acha(E, t):
    """o id da pessoa: o próprio id, ou o nome como se escreve (quem está aqui primeiro)"""
    if t in E['gente']: return t
    from tabelas_unicas import sem_acento
    eu = estado.eu(E); aqui = _p(E, eu).get('lugar')
    L = [k for k, p in E['gente'].items() if sem_acento(str(p.get('nome', ''))).lower() == sem_acento(t).lower() and p.get('estado') == 'vivo']
    if not L: _nao(f'não há quem se chame "{t}" por aqui.')
    return min(L, key=lambda k: (E['gente'][k].get('lugar') != aqui, k))


def c_responde(E, eu, a):
    import caixa
    if len(a) != 2: _nao('use: `oficina_viva.py responde XID LETRA`.')
    xid, letra = a; estado.presente(E, eu, 'responder a quem espera, nem por recado')
    reg = next((r for r in _abertas(E) if r['xid'] == xid), None)
    if not reg: _nao('esse pedido não é da sua oficina, ou já se resolveu.')
    cx = (E['mundo'].get('caixa') or {}).get(xid)
    if not cx or cx.get('fim') is not None or reg.get('letra'): _nao('esse pedido já se resolveu.')
    if letra not in cx['opcoes']: _nao(f"as letras são: {', '.join(cx['opcoes'])}.")
    if (por := _saiu_da_porta(E, reg)): return _porta_vazia(E, next(a_ for a_ in _CASA if (_aberta(E, a_) or {}).get('xid') == xid), reg, por)
    f = falta(E, reg, letra)
    if f: _nao(f'essa letra não cabe agora: {f}.')
    longe = letra == cx['padrao'] and _p(E, eu)['lugar'] != (reg.get('lugar') or _p(E, eu)['lugar'])
    caixa._aplica_opcao(E, xid, letra); caixa.quita(E)
    return '\n'.join([f"{xid}: {cx['opcoes'][letra]}. Feito{', por recado' if longe else ''}."] + resolve(E, xid))


def da_caixa(E, xid): return G.vale(E) and any(r['xid'] == xid for r in _abertas(E))
def responde_caixa(E, xid, letra):
    """(caixa.responde) o pedido que é da oficina, respondido pela caixa, passa pela mesma porta"""
    return c_responde(E, _eu(E) or sys.exit('não há personagem vivo. Nada mudou.'), [xid, letra])


_CASA_C = {'sobe': c_sobe, 'canto': c_canto, 'larga': c_larga, 'desce': c_desce, 'conserta': c_conserta, 'filial': c_filial, 'posto': c_posto, 'solta': c_solta, 'tira': c_tira,
           'fundos': c_fundos, 'arma': c_arma, 'mesa': c_mesa, 'mostra': c_mostra, 'acode': c_acode}
_DO_LEGADO = ('licao', 'porta', 'escola', 'publica', 'cuida', 'escreve', 'conta', 'testa')
_DA_MARCA = ('marca', 'sinal', 'olha', 'refaz', 'imitador', 'entrega', 'confessa')


NAO_PODE = dict(responde='responder a quem espera, nem por recado', sinal='mexer no sinal', olha='olhar uma peça com calma', refaz='refazer uma peça', imitador='tratar de quem o copia', entrega='entregar a encomenda, nem desdizer o sim por recado', confessa='falar na praça')
NAO_PODE_CASA = dict(sobe='mexer na casa', canto='mexer na casa', larga='largar a obra', desce='mexer na casa', conserta='consertar o canto', filial='abrir a casa de fora', posto='chamar gente', solta='mandar embora', vende='vender', tira='mexer na parede',
                     fundos='abrir a porta dos fundos', arma='armar a bigorna', mesa='sentar à mesa', mostra='abrir o quarto', acode='acudir o sino', guarda='mexer na arca', retira='mexer na arca', licao='dar uma lição', porta='abrir porta ao aprendiz',
                     escola='cuidar da escola', publica='levantar uma obra', cuida='cuidar', escreve='escrever no livro', conta='mexer na arca', testa='fazer testamento')
def _so_olha(k, pos):
    """os comandos que só mostram: valem de qualquer lugar e em qualquer estado. Todos os outros pedem que ele possa agir"""
    return k == 'ver' or k in ('marca', 'imitador') and len(pos) < 1 or k == 'casa' and (not pos or pos[0] == 'ver' or pos == ['canto'])


def comando(E, a):
    """um comando qualquer da área: o texto (sys.exit no erro, sem mudar nada, e toda recusa o diz)"""
    try: return _comando(E, a)
    except SystemExit as x:
        t = x.code
        if isinstance(t, str) and not re.search(r'Nada (mudou|saiu|foi|se)', t): t = t.rstrip() + ('' if t.rstrip()[-1:] in '.!?' else '.') + ' Nada mudou.'
        raise SystemExit(t) from None


def _comando(E, a):
    import sombra
    if not a: return __doc__.strip()
    if not G.vale(E): sys.exit('este mundo ainda não recebeu a etapa da variedade. Nada mudou.')
    k = a[0]; eu = _eu(E)
    op = {x.split('=', 1)[0]: x.split('=', 1)[1] for x in a[1:] if '=' in x}
    if k == 'casa' and a[1:2] and a[1] in ('guarda', 'retira'):      # a arca aceita qualquer bem que ele leve, ou que esteja nela, pela chave ou pelo nome que a tela mostra
        soltas, bens = _peca_e_bem(E, eu, a[2:], a[1] == 'retira') if eu else (a[2:], {}); pos = sombra.palavras('oficina_viva', [k, a[1]] + soltas, {})[1:]; op = bens
    else: pos = sombra.palavras('oficina_viva', [k] + [x for x in a[1:] if '=' not in x], op)[1:]
    if k not in ('ver', 'casa', 'responde') + _DA_MARCA: _nao(f'não entendi "{k}": `oficina_viva.py` sozinho mostra os comandos.')
    if not eu: sys.exit('não há personagem vivo. Nada mudou.')
    if (L := _volta_casa(E, eu)): return '\n'.join(L + [comando(E, a)])      # a casa que acabou de voltar volta antes de qualquer comando
    if (L := _acerta_mortos(E, eu)): return '\n'.join(L + [comando(E, a)])
    if not _so_olha(k, pos): estado.presente(E, eu, NAO_PODE.get(k) or ('responder ao que a praça e o senhor pedem' if pos[:2] == ['publica', 'preco'] else None) or NAO_PODE_CASA.get(pos[0] if pos else '', 'tratar das coisas da casa'))      # A PORTA DE TODOS OS COMANDOS: quem não pode agir não faz nada, nem manda fazer
    if k == 'ver': return ver(E, eu)
    if k == 'responde': return c_responde(E, eu, pos)
    resto = list(a[1:])
    if k in _DA_MARCA:
        f = getattr(marca_viva, 'c_' + k, None) if marca_viva else None
        if not f: _nao('isso ainda não existe neste mundo.')
        return f(E, resto)
    if not pos or pos[0] == 'ver': return ver(E, eu)
    s = pos[0]
    if s in _DO_LEGADO:
        f = getattr(legado, 'c_' + s, None) if legado else None
        if not f: _nao('isso ainda não existe neste mundo.')
        return f(E, resto[1:])
    if s in ('vende', 'guarda', 'retira'):
        if s == 'vende':
            if set(op) - {'fiado'}: _nao('a venda aceita só `fiado=PESSOA`.')
            return c_vende(E, eu, pos[1:], op)
        return c_guarda(E, eu, pos[1:], op, tira=s == 'retira')
    f = _CASA_C.get(s)
    if not f: _nao(f'não entendi "casa {s}": `oficina_viva.py` sozinho mostra os comandos.')
    if op: _nao(f'"casa {s}" não aceita `{next(iter(op))}=`.')
    maximo = {'sobe': 2, 'canto': 3, 'larga': 1, 'desce': 1, 'conserta': 1, 'filial': 4, 'posto': 3, 'solta': 2, 'tira': 1, 'fundos': 2}.get(s, 0)
    if len(pos) - 1 > maximo: _nao(f'sobrou palavra em "casa {s}".')
    return f(E, eu, pos[1:])


def main(a):
    if not a: print(__doc__.strip()); return
    E = estado.carrega(); G.carrega(); out = comando(E, a); estado.grava(E); print(out)
    import ato
    if _eu(E) and (u := ato.ultima_linha(E, estado.eu(E))): print(u)


# =====================================================================================================================
# A ENTRADA
def _literais(E):
    """o que o arquivo do Mestre diz, só com quem ainda existe e vive"""
    S = copy.deepcopy(getattr(__import__('tabelas_segredo'), 'OFICINA', None) or {}); S.pop('chances', None)
    viva = lambda k: _vivo(E, k)
    for k in ('oficina/fora', 'oficina/casa_fora'):
        if k in S: S[k] = [q for q in S[k] if viva(q)]
    q = S.get('oficina/quer')
    if q:
        for c in ('imitador', 'segundo', 'quebrador'):
            if c in q and not viva(q[c]): q.pop(c)
        if 'primeira' in q and q['primeira'] not in E['lugares']: q.pop('primeira')
        if 'salvou' in q: q['salvou'] = [i for i in q['salvou'] if i in _itens(E)]
        for c in ('inocente', 'do_mestre'):
            if c in q and q[c] not in _itens(E): q.pop(c)
    q = S.get('oficina/casa_quer')
    if q:
        q['sonho'] = {a: b for a, b in q.get('sonho', {}).items() if viva(a)}
        q['comprador'] = [a for a in q.get('comprador', []) if a.startswith('cofre:') or viva(a)]
        q['dorme'] = {a: b for a, b in q.get('dorme', {}).items() if a in E['lugares']}
    return S


def efeitos_entrada(E):
    d = _dia(E)
    ef = [poe(k, v) for k, v in _literais(E).items() if v]
    ef += [poe('oficina/ritmo', dict(agenda=[[d + n, k] for n, k in T.AGENDA])), poe('oficina/desde', d)]
    for m in (marca_viva, legado): ef += _de_la(m, 'entrada', E, padrao=[]) or []
    return [('entrada', ef, '(segredo do Mestre) a oficina passa a ter porta, memória e herança', None)]
