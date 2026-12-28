#!/usr/bin/env python3
"""legado.py — MOTOR 10, A ETAPA DA VARIEDADE, área 16, parte 3: OS APRENDIZES, A ESCOLA E A OBRA PÚBLICA, A ECONOMIA E O LEGADO (as tabelas: tabelas_legado.py).      (variedade)

Sem `main`: quem o importa e chama é oficina_viva.py (a virada, a porta, os comandos, a tela); daqui saem EFEITOS e LINHAS. Os pontos que são só desta parte se penduram aqui
(luta.depois, heranca, obra.fechou, peca.vendida, fala.conta, materia.preco, frente.contra, gente.ver). Nada é gravado em tela nem em pergunta: ler não muda nada.

Onde mora: `marca.escola` = {L: os aprendizes em casa, fora: os que abriram porta ou saíram, casa: a escola, obra: a escola em obra}, `marca.obra_publica`, `marca.arca`, `marca.livro`,
`marca.testa`, e em mundo.oculto: oficina/viu/PID, oficina/vento, oficina/publica/LID, oficina/assinou/IID, oficina/linha/PID, oficina/sono, legado.
"""
import copy, re, sys
import tabelas_mundo as M
import tabelas_legado as T
import ganchos as G
import estado


# ---------- ler e escrever ----------
def _O():
    import oficina_viva
    return oficina_viva


def _oc(E): return (E.get('mundo') or {}).get('oculto') or {}
def _dia(E): return E['relogio']['dia']
def _poe(k, v): return ['mundo', 'oculto', k, 'poe', v]
def _marca(pid, k, v): return ['pessoa', pid, 'marca.' + k, 'poe', v]
def _p(E, k): return (E['gente'].get(k) if isinstance(k, str) else None) or {}
def _vivo(E, k): return _p(E, k).get('estado') == 'vivo'
def _nm(E, k): return _p(E, k).get('nome') or str(k)
def _m(E, pid): return _p(E, pid).get('marca') or {}
def _eu(E): return estado.eu(E)
def _meu(E):
    """o personagem vivo, ou None"""
    eu = _eu(E); return eu if eu and _vivo(E, eu) else None


def _do_ja(E, ja, chave, padrao):
    """o valor de uma chave de mundo.oculto, contado o que já vai no mesmo evento (o segundo `poe` não apaga o primeiro)"""
    for f in reversed(list(ja)):
        if f[:3] == ['mundo', 'oculto', chave] and f[3] == 'poe': return copy.deepcopy(f[4])
    k, _, s = chave.partition('.'); v = _oc(E).get(k)
    if s: v = (v or {}).get(s)
    return copy.deepcopy(padrao if v is None else v)


def _esc(E, pid=None, ja=()):
    pid = pid or _eu(E)
    for f in reversed(list(ja)):
        if f[:3] == ['pessoa', pid, 'marca.escola'] and f[3] == 'poe': return copy.deepcopy(f[4])
    v = copy.deepcopy(_m(E, pid).get('escola') or {}); v.setdefault('L', []); v.setdefault('fora', []); return v


def _esc_ef(E, v): return _marca(_eu(E), 'escola', v)
def _nota(E, t): E['turno'].setdefault('notas', []).append(t)
def _mai(t): return t[:1].upper() + t[1:]
def _sorte(E, *k): return estado.sorte(E, 'oficina|' + '|'.join(map(str, k)))
def _fama(E, pid, n):
    """o efeito de fama, sem descer abaixo de zero; quem jurou o Nome Calado não tem fama que mexer"""
    import dons
    n = n if n >= 0 else -min(-n, _p(E, pid).get('fama') or 0)
    return dons.fama(E, pid, n) if n else []


FEM = {'Sai calado': 'Sai calada', 'ele': 'ela', 'dele': 'dela', 'Ele': 'Ela', 'nele': 'nela', 'sozinho': 'sozinha', 'ferreiro ruim': 'ferreira ruim', 'homem amargo': 'mulher amarga', 'o mandar embora': 'a mandar embora', '"o rapaz"': '"a moça"', 'foi morto': 'foi morta', 'feito no que': 'feita no que', 'ferido': 'ferida', 'quem o ensinou': 'quem a ensinou'}


def _quem_e(E, pid, t):
    """a frase da tabela, escrita no masculino, dita da aprendiz quando é mulher"""
    import gente
    return re.sub('|'.join(rf'(?<!\w){re.escape(k)}(?!\w)' for k in sorted(FEM, key=len, reverse=True)), lambda m: FEM[m[0]], t) if gente._dela(_p(E, pid)) else t


def _fama_de(ef): return sum(f[4] for f in ef if f[0] == 'pessoa' and f[2] == 'fama')
def fama_no_texto(E, eu, t):
    """a escolha promete a fama que vai mexer de verdade: `fama -2` de quem tem 1 é `fama -1`, e a de quem não tem o que mexer diz isso"""
    return re.sub(r'fama ([+-]\d+)', lambda m: _fama_diz(_fama(E, eu, int(m[1])), 'fama {:+}') or 'fama igual', t)


def _fama_diz(ef, forma=' Fama {:+}.'):
    """o que a fama mexeu de verdade, pela conta do efeito; nada mexeu, nada se diz"""
    n = _fama_de(ef); return forma.format(n) if n else ''


def _lembra(E, pid, de, o_que, peso):
    import gente
    return gente.lembra(E, pid, de, o_que, max(-5, min(5, peso)))


def _ap(E, ef, texto, onde=None, quem=(), tipo='variedade'):
    """aplica sem derrubar a virada: a recusa do gravador vai só ao Mestre (a prova conta: tem de dar zero)"""
    if not ef: return False
    try: estado.aplica(E, tipo, ef, onde=onde, quem=list(quem), texto=texto); return True
    except SystemExit as x:
        E['_oficina_moles'] = E.get('_oficina_moles', 0) + 1; _nota(E, f'(só o Mestre) legado: {x}'); return False


def _adulto(p): return p.get('estado') == 'vivo' and p.get('papel') != 'criança' and not p.get('jogador') and (p.get('idade') is None or p['idade'] >= 12)
def _mao(p, oficio='forja'): m = p.get('maestria'); return m.get(oficio, 0) if isinstance(m, dict) else 0
def _pratica(p): t = p.get('treino'); return t.get('forja', 0) if isinstance(t, dict) else 0
def _povoado(E, lid): l = E['lugares'].get(lid) or {}; return l.get('tipo') in M.POVOADOS
def _junto(E, a, b): return _vivo(E, a) and _vivo(E, b) and estado.onde(E, a) == estado.onde(E, b) and not any(estado.preso_ou_sumido(E, k) or _O()._na_cela(E, k) for k in (a, b))      # preso no mesmo lugar não é estar junto
def _aqui(E, pid): return _O().na_casa(E, pid)              # presente e pode trabalhar: a mesma conta da casa inteira (oficina_viva.na_casa)


def _quem(E, txt, L):
    """o id da lista L dito pelo id ou pelo nome"""
    if txt in L: return txt
    return next((k for k in L if _nm(E, k).lower() == str(txt).lower()), None)


def _casa_de(E, pid=None):
    pid = pid or _eu(E); return _m(E, pid).get('oficina_propria')


def _nivel(E, pid=None):
    O = _O(); return O.nivel(E, pid)


# ---------- o que ele faz, e o aprendiz vê (D15.1) ----------
def viu_ef(E, ATO, ja=()):
    """soma um ato do mestre: na conta dele e no `viu` de cada aprendiz que está na casa. Uma escrita de cada campo por evento"""
    ATO = 'da' if ATO == 'fiado' else ATO                      # vender fiado é o mesmo gesto de dar
    if not G.vale(E) or ATO not in T.ATOS: return []
    eu = _meu(E)
    if not eu: return []
    d = _dia(E); ch = f'oficina/viu/{eu}'; v = _do_ja(E, ja, ch, {})
    _soma_viu(v, ATO, d); ef = [_poe(ch, v)]
    x = _esc(E, eu, ja)
    if x['L']:
        for a in x['L']:
            if not (_aqui(E, a['pid']) or _junto(E, eu, a['pid'])): continue      # quem está fora não vê
            w = dict(n=a.get('viu') or {}, u=a.get('vu') or {}); _soma_viu(w, ATO, d); a['viu'], a['vu'] = w['n'], w['u']
        ef.append(_esc_ef(E, x))
    return ef


def _soma_viu(v, ATO, d):
    n = v.setdefault('n', {}); n[ATO] = n.get(ATO, 0) + 1; u = v.setdefault('u', {}); u[ATO] = d + sum(n.values()) / 10000.


def _conta_viu(E, pid):
    if pid == _eu(E): v = _oc(E).get(f'oficina/viu/{pid}') or {}; return v.get('n') or {}, v.get('u') or {}
    x = linha(E, pid) or next((f for f in _esc(E)['fora'] if f['pid'] == pid), None) or {}
    return x.get('viu') or {}, x.get('vu') or {}


def conduta(E, pid):
    """o ato mais visto, com 5 ou mais ao todo; no empate, o mais recente. None: ferreiro de vila como os outros"""
    n, u = _conta_viu(E, pid)
    if sum(n.values()) < T.NUM['viu']: return None
    return max(n, key=lambda a: (n[a], u.get(a, 0)))


# ---------- os aprendizes (§15) ----------
def linha(E, pid):
    """a linha do aprendiz em casa, ou None (cópia)"""
    eu = _eu(E)
    if not eu: return None
    return next((copy.deepcopy(a) for a in (_m(E, eu).get('escola') or {}).get('L') or [] if a['pid'] == pid), None)


def em_casa(E): return [a for a in _esc(E)['L'] if _vivo(E, a['pid'])] if _eu(E) and _casa_de(E) else []      # os aprendizes da casa, estejam nela hoje ou não (`_aqui` diz quem está)
def tem_licao(E, k): return bool(G.vale(E)) and any(k in (a.get('licoes') or []) and _aqui(E, a['pid']) for a in em_casa(E))


def atende(E):
    """há em casa, hoje, um aprendiz com a lição da balança: o balcão abre com ele"""
    return bool(G.vale(E)) and tem_licao(E, 'balança')


def aprendeu(E, pid, k):
    """esta pessoa levou a lição de casa (esteja ainda nela ou já fora)"""
    eu = _eu(E)
    if not G.vale(E) or not eu: return False
    x = _esc(E, eu); return any(a.get('pid') == pid and k in (a.get('licoes') or []) for a in x['L'] + x['fora'])


def _casa_quer(E):
    """o que o Mestre quer da casa: já no mundo, ou (na entrada, antes de gravar) no arquivo dele"""
    return _oc(E).get('oficina/casa_quer') or (getattr(__import__('tabelas_segredo'), 'OFICINA', None) or {}).get('oficina/casa_quer') or {}


def sonho_de(E, pid):
    """o sonho: o segredo de não querer vence; depois o `quer` da alma; sem alma, o que a casa do Mestre pôs; sem nada, a semente"""
    import alma
    a = alma.de(E, pid)
    if (a.get('segredo') or {}).get('k') == 'nao_quer': return 'nao_quer'
    if a.get('quer') in T.SONHO_DE: return T.SONHO_DE[a['quer']]
    s = _casa_quer(E).get('sonho') or {}
    return s.get(pid) or estado.sorte_fixa(E, f'oficina|sonho|{pid}').choice(sorted(T.SONHOS))


def pode_aprender(E, pid, ja_ferreiro=False):
    """None se esta pessoa pode ser aprendiz hoje; senão, o porquê (frase para a tela). `ja_ferreiro`: quem vem para a bancada sem ser por idade nem por mão (o falsário)"""
    eu = _eu(E); p = _p(E, pid)
    if not _vivo(E, pid) or pid == eu: return 'não há essa pessoa para o lugar'
    if not ja_ferreiro and not 12 <= (p.get('idade') or 20) <= 45: return f'{p["nome"]} não está em idade de aprender (12 a 45)'
    if not ja_ferreiro and _mao(p) > 2: return f'{p["nome"]} já tem mão feita: não é aprendiz'
    x = _esc(E, eu)
    if any(a['pid'] == pid for a in x['L']): return f'{p["nome"]} já é seu aprendiz'
    return _O()._cabe_mais_um(E, eu, 'aprendiz')


def poe_ef(E, pid, motivo='', ja=()):
    """a linha do aprendiz que entra ([] se não cabe): só a porta de entrada (oficina_viva.entra_ef) a chama. `motivo` é só do Mestre. Quem já aprendeu aqui e volta traz as lições que tinha"""
    eu = _meu(E)
    outro = motivo not in ('', 'chamado')
    if not G.vale(E) or not eu or pode_aprender(E, pid, outro): return []
    x = _esc(E, eu, ja)
    if any(a['pid'] == pid for a in x['L']): return []
    v = next((f for f in x['fora'] if f['pid'] == pid), {})
    x['L'].append(dict(pid=pid, dia=_dia(E), sonho=sonho_de(E, pid), licoes=list(v.get('licoes') or []), viu=v.get('viu') or {}, vu=v.get('vu') or {}, perto=0, visto=0, mot=motivo or '', **{k: copy.deepcopy(v[k]) for k in ('passou', 'meia', 'obra', 'pediu') if v.get(k) or k == 'obra' and v.get(k) is not None}))
    x['fora'] = [f for f in x['fora'] if f['pid'] != pid]
    return [_marca(eu, 'escola', x), ['pessoa', pid, f'lacos.{eu}', 'poe', 'mestre'], ['pessoa', eu, f'lacos.{pid}', 'poe', 'aprendiz']]


def _linha_fora(E, a, como='calado', lid=None):
    """a linha de quem saiu: o que aprendeu e viu, e o que ficou por acabar com ele (as lições a meio, a peça de quem morreu), que segue se ele voltar à casa"""
    return dict(pid=a['pid'], lid=lid or _p(E, a['pid']).get('lugar'), dia=_dia(E), como=como, viu=a.get('viu') or {}, vu=a.get('vu') or {}, sonho=a.get('sonho'), licoes=a.get('licoes') or [], passou=a.get('passou'),
                **({k: a[k] for k in ('meia', 'obra') if a.get(k) or k == 'obra' and a.get(k) is not None} if _vivo(E, a['pid']) else {}), **(dict(pediu=a['pediu']) if a.get('obra') is not None and a.get('pediu') else {}))


def _por_acabar(a):
    """o trabalho a meio com um aprendiz, por extenso: [(o que é, os blocos)]"""
    return [(T.LICOES[k][0], f'{q} de {T.NUM["licao"]} blocos') for k, q in (a.get('meia') or {}).items()] + ([('a peça de quem morreu', f'{a["obra"]} de {T.NUM["obra"]} blocos, com o metal Raro já gasto')] if a.get('obra') is not None else [])


def leva_diz(E, a, vai=False):
    """o que fica por acabar quando este aprendiz sai (`vai`: antes de sair), ou '' se nada está a meio. A mesma frase no aviso e na saída, seja qual for a porta"""
    L = '; '.join(f'{o} ({q})' for o, q in _por_acabar(a)); n = _nm(E, a['pid'])
    if not L: return ''
    return f'Com {n} {"fica" if vai else "ficou"} por acabar: {L}. Só segue se {n} voltar à casa.' if _vivo(E, a['pid']) else f'Com {n} perdem-se, por acabar: {L}.'


def tira_ef(E, eu, quem, como='calado', lid=None, ja=()):
    """a linha dos aprendizes que saem passa da casa para `fora`: só a porta de saída (oficina_viva.sai_ef) a chama"""
    x = _esc(E, eu, ja); saem = [a for a in x['L'] if a['pid'] in quem]
    if not saem: return []
    x['L'] = [a for a in x['L'] if a['pid'] not in quem]
    x['fora'] = ([f for f in x['fora'] if f['pid'] not in quem] + [_linha_fora(E, a, como, lid) for a in saem])[-12:]
    for a in saem:
        if eu == _eu(E) and (t := leva_diz(E, a)): _nota(E, t)
    return [_marca(eu, 'escola', x)]


def _sai(E, y, pid, ef, como='calado', lid=None):
    """a saída, pela porta única, de quem está na escola `y` que este mesmo evento ainda mexe: `ef` ganha os efeitos, e `y` fica como eles a deixam"""
    ef.append(_esc_ef(E, y)); ef += _O().sai_ef(E, pid, como, ja=ef, lid=lid); novo = _esc(E, _eu(E), ef); y.clear(); y.update(novo)


def _preso(E, a):
    """até que dia o aprendiz deu a palavra de ficar: None (nada o segura), um dia, ou 'fica' (até o mandarem embora)"""
    if a.get('fica'): return 'fica'
    return a['fica_ate'] if (a.get('fica_ate') or 0) >= _dia(E) else None


def _quer_ir(E, y, a, ef):
    """o aprendiz vai embora por si (mexe em y e em ef). Quem deu a palavra a cumpre antes. Devolve o fim da frase"""
    pid = a['pid']; ate = _preso(E, a)
    if ate == 'fica': return 'mas deu a palavra de ficar, e fica'
    if ate: ef += list(_O().vem_ef(E, ate + 1, 'p:vai', dict(pid=pid), ef)); return f'mas deu a palavra de ficar até o Dia {ate}: vai depois'
    _sai(E, y, pid, ef); return ''


def _melhor_peca(E, pid):
    L = [(i, it) for i, it in E['itens']['itens'].items() if it.get('feito_por') == pid and it.get('tipo') != 'nucleo']
    return max(L, key=lambda x: (x[1]['cat'], x[0])) if L else (None, None)


def _maior_do_mestre(E):
    eu = _eu(E); return max((it['cat'] for it in E['itens']['itens'].values() if it.get('feito_por') == eu), default=-1)


def chance_dia(E, a):
    """a chance por semana de o dia chegar: a mesma conta para a virada e para SÓ O MESTRE"""
    eu = _eu(E); p = _p(E, a['pid'])
    if a.get('passou') or 'nome' not in (a.get('licoes') or []) or _mao(p) < 4 or a.get('perto', 0) < T.NUM['fim_perto'] or a.get('sonho') == 'ficar': return 0
    _, it = _melhor_peca(E, a['pid'])
    if it and it['cat'] > _maior_do_mestre(E): return 1.0
    return T.NUM['dia'] * (2 if a.get('paz') else 1) if _mao(p) >= _mao(_p(E, eu)) else 0


def _talento_diz(E, pid):
    import talento
    return {-2: 'não leva jeito: para em Iniciante', -1: 'leva pouco jeito', 0: 'tem um jeito comum', 1: 'leva jeito', 2: 'é um prodígio: aprende na metade do tempo'}.get(talento.grau(_p(E, pid), 'forja'), 'tem um jeito comum')


def _nasce_peca(E, pid, lid, x_gasta, dono, semente, historia, mais_dur=0, tipo='arma'):
    """a peça Comum da mão de um aprendiz, pela Lei do Valor. Devolve (efeito, nome). `tipo`: 'arma', ou 'ferramenta' (quem não faz arma)"""
    import itens, pecas
    r = _sorte(E, semente, pid)
    fam = r.choice(('espada', 'lança', 'machado', 'faca')); fam = fam if fam in itens.FAMILIAS else 'espada'
    lei = pecas.obra(E, pid, 0, lid, r, teto=0) if pecas.vale(E) else dict(cat=0, livres=0, cheios=0, teto=None, tosca=False)
    if lei.get('cat') is None: return None, None
    if tipo == 'ferramenta': it = itens.item('ferramenta', 0, f'{(fo := r.choice(("martelo", "tenaz")))} de {_nm(E, pid)}', oficio='forja', forma=fo, dono=dono, historia=[historia])
    else: it = itens.item('arma', 0, f'{fam} de {_nm(E, pid)}', familia=fam, dono=dono, historia=[historia])
    it['feito_por'] = pid
    if lei.get('teto') is not None: it['teto_efeitos'] = lei['teto']
    if lei.get('livres'): it['efeitos_livres'] = lei['livres']
    if lei.get('cheios'): it['cheios_livres'] = lei['cheios']
    if mais_dur: it['dur'] = [it['dur'][0] + mais_dur, it['dur'][1] + mais_dur]
    elif lei.get('tosca') and 'erro' not in (linha(E, pid) or {}).get('licoes', []): it['dur'][0] = max(1, it['dur'][0] // 2)
    return ['item', 'nasce', it], it['nome']


def _assina(E, pid):
    """a lição do nome: a última peça desta mão leva o sinal de quem a fez"""
    iid = max((i for i, it in E['itens']['itens'].items() if it.get('feito_por') == pid), key=lambda i: (len(i), i), default=None)
    if iid: _ap(E, [_poe(f'peca/{iid}.sinal', 'sinal')], f'{_nm(E, pid)} assina a própria obra', quem=[pid])


# ---------- a semana, o mês, o ano, o dia ----------
def semana(E):
    """a semana dos aprendizes, da conduta de quem saiu, da escola e do segredo assinado. Devolve efeitos (o que mexe na bolsa ou na carga já vai aplicado, em evento próprio)"""
    eu = _meu(E); O = _O()
    if not G.vale(E) or not eu: return []
    _assinado_semana(E, eu); _escola_semana(E, eu); _requisicao_semana(E, eu)              # primeiro: aplicam os seus eventos, e o que vem abaixo lê já mudado
    d = _dia(E); lid = _casa_de(E, eu); x = _esc(E, eu); ef = []; mudou = False; aqui = O.em_casa(E, eu)      # o que ele carrega só está na casa com ele ali
    for a in x['L']:
        pid = a['pid']; p = _p(E, pid)
        if not _aqui(E, pid): continue                       # quem está fora não treina, não faz peça, não pede nem diz não
        if a.get('erra', 0) >= d or a.get('amargo'): continue
        q = T.NUM['blocos_semana'] + T.NUM['por_bloco'] * sum(1 for k in ('fogo', 'segredo') if k in a['licoes'])
        ef.append(['pessoa', pid, 'treino.forja', 'soma', q]); mudou = True
        if 'malho' in a['licoes'] and lid:
            if not aqui:
                if not a.get('espera_ferro'): a['espera_ferro'] = d; _nota(E, f'{p["nome"]} não bate peça enquanto você está longe: o seu ferro anda com você.')
            elif (_p(E, eu).get('carga') or {}).get('metal:0', 0) >= 2:
                a.pop('espera_ferro', None)
                nasce, nome = _nasce_peca(E, pid, lid, None, eu, 'faz', f'Dia {d}: feita por {p["nome"]}, na casa de {_nm(E, eu)}', 2 if conduta(E, pid) == 'refaz' else 0, 'ferramenta' if a.get('sonho') == 'arado' else 'arma')
                if nasce and _ap(E, [['pessoa', eu, 'carga.metal:0', 'soma', -2], nasce], f'{p["nome"]} faz {nome} na oficina (2 de metal comum)', onde=lid, quem=[eu, pid]):
                    if 'nome' in a['licoes']: _assina(E, pid)
                    _nota(E, f'{p["nome"]} fez {nome} com 2 de metal comum da sua carga. A peça é sua{", e leva o sinal de quem a fez" if "nome" in a["licoes"] else ""}.')
        if aqui and a.get('visto', 0) < T.SINAL_VIU and _sorte(E, 'sinal', pid).random() < .34:
            a['visto'] = a.get('visto', 0) + 1; _nota(E, _quem_e(E, pid, f'{p["nome"]} {T.SONHOS[a["sonho"]][0]}.'))
        if not a.get('pediu') and not a.get('pede') and T.SONHOS[a['sonho']][1] and d - a['dia'] >= T.NUM['pede'] and not a.get('drama'): a['pede'] = d
        if 'nao' in a['licoes'] and not a.get('nao_dito') and not a.get('nao_pede') and not a.get('drama') and _sorte(E, 'nao', pid).random() < .03: a['nao_pede'] = d
        if 'nome' in a['licoes'] and _mao(p) >= 4 and not a.get('passou') and a.get('drama') in (None, 'perto') and a.get('sonho') != 'ficar':
            if a.get('perto', 0) < T.NUM['fim_perto']:
                if d - a.get('perto_dia', 0) >= T.NUM['perto']:
                    a['drama'] = 'perto'; frase = _quem_e(E, a['pid'], T.NUM_PERTO[a.get('perto', 0)]); a['perto'] = a.get('perto', 0) + 1; a['perto_dia'] = d
                    if aqui: _nota(E, f'{p["nome"]}: {frase}.')
            elif not a.get('pronto') and _sorte(E, 'dia', pid).random() < chance_dia(E, a): a['pronto'] = d
    if mudou or x['L']: ef.append(_esc_ef(E, x))
    ef += _fora_semana(E, eu, x, ef)
    return ef


def _fora_semana(E, eu, x, ja):
    """quem abriu porta age: uma ação por semana para todos juntos"""
    L = [f for f in x['fora'] if f.get('como') != 'calado' and _vivo(E, f['pid']) and not _O()._fora(E, f['pid']) and conduta(E, f['pid']) and f.get('lid') in (None, _p(E, f['pid']).get('lugar'))]      # só age quem está livre, e à sua porta
    if not L: return []
    r = _sorte(E, 'conduta'); f = r.choice(sorted(L, key=lambda y: y['pid'])); pid = f['pid']; lid = f.get('lid') or _p(E, pid).get('lugar'); c = conduta(E, pid); d = _dia(E)
    if not _povoado(E, lid): return []
    import noticias
    n = _nm(E, pid)
    if c == 'da' and d - f.get('ato', -99) >= 28 and ((E['lugares'][lid].get('estoque') or {}).get('metal:0', 0) >= 2):
        pobre = next((k for k in sorted(E['gente']) if _adulto(_p(E, k)) and _p(E, k).get('lugar') == lid and _p(E, k).get('papel') in ('guarda', 'lavrador', 'lavradora')), None)
        if pobre:
            nasce, nome = _nasce_peca(E, pid, lid, None, pobre, 'da', f'Dia {d}: dada por {n}, que não cobrou')
            if nasce:
                y = _esc(E, eu, ja); [z.update(ato=d) for z in y['fora'] if z['pid'] == pid]
                return [['estoque', lid, 'metal:0', 'soma', -2], nasce, _esc_ef(E, y)] + noticias.nova(E, lid, f'{n} armou {_nm(E, pobre)} sem cobrar nada') + _lembra(E, pobre, pid, 'me armou sem cobrar', 3)
    if c == 'cobra' and _guerra_perto(E, lid): return [_poe(f'oficina/caro/{lid}', dict(ate=d + 28))]
    if c == 'recusa' and r.random() < .2: return noticias.nova(E, lid, f'{n} recusou uma encomenda na frente de todos: "essa eu não faço"')
    if c == 'cala' and r.random() < .33:
        ef = noticias.nova(E, lid, f'uma lâmina de {n} apareceu na mão de quem não devia')
        if r.random() < .3 and (fm := _fama(E, eu, -1)): ef += fm; _nota(E, _quem_e(E, pid, f'A guarda perguntou a {n} quem o ensinou.') + _fama_diz(fm))
        return ef
    if c == 'mata' and r.random() < .01 and not _p(E, pid).get('jogador'):
        _nota(E, _quem_e(E, pid, f'{n} foi morto por quem comprou uma lâmina dele.'))
        return [['pessoa', pid, 'estado', 'poe', 'morto']] + noticias.nova(E, lid, _quem_e(E, pid, f'{n} foi morto por uma lâmina que ele mesmo vendeu'), 2)
    return []


def _guerra_perto(E, lid):
    import regiao
    perto = {lid} | {o for o, *_ in regiao.grafo(E).get(lid, [])}
    return any(f.get('molde') == 'guerra' or 'guerra' in str(f.get('tipo')) or 'guerra' in str(f.get('molde')) for f in ((E.get('mundo') or {}).get('frentes') or {}).values() if not f.get('fim') and f.get('onde') in perto and f.get('passo', 0) >= 2)


def _assinado_semana(E, eu):
    """o sinal posto na obra do aprendiz: 2% por semana de se saber, e certo quando ele tiver nome"""
    for k, v in sorted(_oc(E).items()):
        if not (k.startswith('oficina/assinou/') and isinstance(v, dict) and not v.get('saiu') and v.get('mestre') == eu): continue
        pid = v['de']
        if not _vivo(E, pid): continue
        if (_p(E, pid).get('fama') or 0) < T.NUM['fama'] and _sorte(E, 'assinou', k).random() >= T.NUM['segredo']: continue
        x = _esc(E, eu)
        ficam = [a['pid'] for a in x['L'] if _preso(E, a)]; vao = [a['pid'] for a in x['L'] if a['pid'] not in ficam]
        x['nunca5'] = _dia(E)
        fm = _fama(E, eu, -6); ef = [_poe(k, dict(v, saiu=_dia(E))), _poe(f'oficina/acima/{eu}', 'olha_mao'), _esc_ef(E, x)] + fm + _lembra(E, pid, eu, 'pôs o sinal dele na minha obra', -5)
        ef += _O().sai_ef(E, vao, ja=ef)
        import noticias
        lid = _casa_de(E, eu) or _p(E, eu)['lugar']
        if _ap(E, ef + noticias.nova(E, lid, f'{_nm(E, eu)} assinou a obra de {_nm(E, pid)} como se fosse dele', 3), f'sabe-se de quem era a obra que {_nm(E, eu)} assinou', onde=lid, quem=[eu, pid]):
            _nota(E, f'Soube-se de quem era a peça que você assinou.{_fama_diz(fm)}' + (f' Vai embora: {", ".join(_nm(E, k_) for k_ in vao)}.' if vao else '') + (f' Fica, pela palavra dada: {", ".join(_nm(E, k_) for k_ in ficam)}.' if ficam else ''))


def mes(E):
    """a cada 28 dias: os ventos, a prata que dorme, a paga de quem atende o balcão"""
    eu = _meu(E)
    if not G.vale(E) or not eu: return []
    ef = _ventos_nascem(E) + _sono_anda(E)
    lid = _casa_de(E, eu)
    for a in em_casa(E):
        if not _aqui(E, a['pid']) or 'balança' not in a.get('licoes', []) or not _O().tem_lado(E, 'balcao', eu): continue      # sem balcão de pé não há o que atender, nem o que pagar
        pid = a['pid']
        if _p(E, eu)['moedas'] >= 3:
            if _ap(E, [['pessoa', eu, 'moedas', 'soma', -3], ['pessoa', pid, 'moedas', 'soma', 3]], f'{_nm(E, eu)} paga 3 de prata a {_nm(E, pid)}, que atende o balcão', onde=lid, quem=[eu, pid]):
                _nota(E, f'{_nm(E, pid)} atende o balcão e já sabe quanto você ganha: levou 3 de prata neste mês.')
        else:
            ef += _lembra(E, pid, eu, 'não me pagou o que o balcão vale', -1); _nota(E, f'{_nm(E, pid)} esperava 3 de prata pelo balcão, não veio, e guardou isso.')
    return ef


def ano(E):
    """no primeiro dia do inverno: o Fogo Novo (se ele o faz), os mestres do mundo, as cartas de quem saiu bem"""
    eu = _meu(E)
    if not G.vale(E) or not eu: return []
    d = _dia(E); ef = []; lid = _casa_de(E, eu); import noticias
    if _m(E, eu).get('fogo_novo') == (d - 1) // M.ANO + 1 and lid: ef += _fogo_novo(E, eu, lid)
    ef += _mestres_do_mundo(E)
    for f in _esc(E, eu)['fora']:
        pid = f['pid']
        if f.get('como') == 'calado' or not _vivo(E, pid): continue
        sabe = _m(E, eu).get('caderno') or {}; tem = _m(E, pid).get('caderno') or {}
        k = next((k for k in sorted(tem) if tem[k] and not sabe.get(k)), None)
        if k:
            import caderno
            ef += caderno.aprende(E, eu, k, (tem[k] or {}).get('t', '')); _nota(E, f'Chegou carta de {_nm(E, pid)}, com uma página para o seu caderno.')
        else: _nota(E, f'Chegou carta de {_nm(E, pid)}: vai bem {estado.em(E, f["lid"]) if f.get("lid") in E["lugares"] else "onde está"}.')
    return ef


def _fogo_novo(E, eu, lid):
    n = T.NUM['fogo_novo']; p = _p(E, eu)
    if not _O().em_casa(E, eu): _nota(E, 'O Fogo Novo passou sem você em casa: a mesa não se pôs, e a prata ficou.'); return []
    if p['moedas'] < n: _nota(E, f'O Fogo Novo passou sem a sua mesa: faltavam {n - p["moedas"]} de prata.'); return []
    gente_ = sorted(k for k in E['gente'] if _adulto(_p(E, k)) and _p(E, k).get('lugar') == lid)[:12]
    ef = [['pessoa', eu, 'moedas', 'soma', -n], ['estoque', lid, 'prata', 'soma', n]]
    for k in gente_: ef += _lembra(E, k, eu, 'comi à mesa dele no Fogo Novo', 1)
    import lacos_var
    for k in gente_:
        f = next((f['k'] for f in lacos_var.vinc(E, k)['farpas']), None) if lacos_var.farpas(E, k) else None
        if f: ef += lacos_var.tira_farpa_ef(E, k, f); _nota(E, f'No Fogo Novo, {_nm(E, k)} sentou-se à sua frente, e a mágoa ficou na mesa.'); break
    if _ap(E, ef, f'{p["nome"]} faz a mesa do Fogo Novo {estado.em(E, lid)}: {n} de prata em comida e bebida', onde=lid, quem=[eu]):
        _nota(E, f'O Fogo Novo: {n} de prata em comida e bebida, e a rua inteira à sua mesa.')
    return []


def _mestres_do_mundo(E):
    """todo ferreiro de mão 6 ou mais toma um aprendiz por ano (no máximo três no mundo), e um deles passa o mestre"""
    import noticias
    d = _dia(E); ano_ = (d - 1) // M.ANO; ef = []; feitos = 0; r = _sorte(E, 'mundo_aprendiz', ano_)
    M_ = sorted(k for k, p in E['gente'].items() if p.get('estado') == 'vivo' and not p.get('jogador') and _mao(p) >= 6)
    for k in M_:
        p = _p(E, k)
        if feitos >= 3 or any(t == 'aprendiz' for t in (p.get('lacos') or {}).values()): continue
        cand = sorted(q for q, x in E['gente'].items() if _adulto(x) and x.get('lugar') == p.get('lugar') and q != k and 12 <= (x.get('idade') or 30) <= 25 and not _mao(x) and k not in (x.get('lacos') or {}))
        if not cand: continue
        a = r.choice(cand); ef += [['pessoa', a, f'lacos.{k}', 'poe', 'mestre'], ['pessoa', k, f'lacos.{a}', 'poe', 'aprendiz']]; feitos += 1
    com = [k for k in M_ if _povoado(E, _p(E, k).get('lugar')) and any(t == 'aprendiz' and _vivo(E, a) for a, t in (_p(E, k).get('lacos') or {}).items())]
    if com:
        k = r.choice(com); a = sorted(a for a, t in _p(E, k)['lacos'].items() if t == 'aprendiz' and _vivo(E, a))[0]
        ef += noticias.nova(E, _p(E, k)['lugar'], f'{_nm(E, a)} já bate melhor que {_nm(E, k)}, que o ensinou')
    return ef


def dia(E):
    """barato, todo dia: o degrau da mão do aprendiz, a turma da escola, a ponte que se abre, a vila que acorda"""
    eu = _meu(E)
    if not G.vale(E) or not eu: return []
    x = _m(E, eu).get('escola') or {}
    for a in x.get('L') or []:
        pid = a['pid']
        if _vivo(E, pid) and _pratica(_p(E, pid)) >= 50:
            import oficio
            oficio.sobe(E, pid, 'forja')
    ef = _escola_dia(E, eu)
    for k, v in _oc(E).items():
        if k.startswith('oficina/publica/') and isinstance(v, dict) and v.get('estrada') in E['lugares'] and E['lugares'][v['estrada']].get('fechada'):
            ef.append(['lugar', v['estrada'], 'fechada', 'poe', None]); l = E['lugares'][v['estrada']]
            if estado.onde(E, eu) in l['ponta']: _nota(E, f'A Ponte Ferrada aguentou: a estrada fica aberta.')
    s = _oc(E).get('oficina/sono') or {}
    for lid, v in s.items():
        if v.get('acordou') and not v.get('feito') and _dia(E) - v['acordou'] >= T.NUM['acorda'] and _povoado(E, lid):
            import noticias
            n = max(1, round(E['lugares'][lid].get('pop', 0) * .05)); novo = dict(s); novo[lid] = dict(v, feito=_dia(E))
            ef += [['lugar', lid, 'pop', 'soma', n], _poe('oficina/sono', novo)] + noticias.nova(E, lid, f'{E["lugares"][lid]["nome"]} voltou a gastar: chegou gente nova, e um ofício que não havia')
            break
    return ef


def vem(E, k, dados):
    """o que chega depois (vem_ef). Devolve (efeitos, linhas)"""
    eu = _meu(E)
    if not G.vale(E) or not eu: return [], []
    pid = dados.get('pid'); n = _nm(E, pid); O = _O(); d = _dia(E)
    if not _vivo(E, pid): return [], []
    if k == 'p:vai':
        x = _esc(E, eu); a = next((a for a in x['L'] if a['pid'] == pid), None); ef = []
        if not a: return [], []
        t = _quer_ir(E, x, a, ef)
        return ef + [_esc_ef(E, x)], [f'{n} quis ir embora, {t}.' if t else f'{n} foi embora sem despedida.']
    if k == 'p:paga':
        q = dados.get('n', 150)
        if _p(E, pid)['moedas'] >= q: return [['pessoa', pid, 'moedas', 'soma', -q], ['pessoa', eu, 'moedas', 'soma', q]], [f'{n} devolveu os {q} de prata que você emprestou.']
        return list(O.vem_ef(E, d + 91, 'p:paga', dados)), [f'{n} ainda não tem os {q} de prata: pede mais uma estação.']
    if k == 'p:volta': fm = _fama(E, eu, 1); return _lembra(E, pid, eu, 'me deixou ir ser outra coisa', 5) + fm, [_quem_e(E, pid, f'{n} voltou, feito no que queria ser, e diz a quem ouve que deve isso a você.') + _fama_diz(fm)]
    if k == 'p:cai':
        if _sorte(E, 'cai', pid).random() < .5: return _lembra(E, pid, eu, 'me deu o ferro que quase me matou', -2) + [['ferida', pid, 'abre', 'braços', False]], [_quem_e(E, pid, f'{n} voltou ferido da briga para onde levou a lâmina.')]
        import noticias
        l = _p(E, pid)['lugar']; morre = [['lugar', l, 'pop', 'soma', -1]] if (E['lugares'].get(l) or {}).get('pop', 0) > 1 else []
        return morre + noticias.nova(E, l, f'um homem caiu pela primeira lâmina de {n}') + viu_ef(E, 'mata'), [f'Um homem morreu pela primeira lâmina de {n}.']
    return [], []


def chegou(E, pid):
    """a chegada a um povoado: no máximo uma linha (a porta que um aprendiz abriu, o ditado vivo, a frase de um ferreiro morto)"""
    if not G.vale(E) or pid != _meu(E): return []
    lid = _p(E, pid).get('lugar')
    if not _povoado(E, lid): return []
    ouviu = dict(_oc(E).get('oficina/ouviu') or {}); d = _dia(E)
    herd = _m(E, pid).get('de_legado')
    if herd and not ouviu.get(f'porta_{lid}'):
        f = next((f for f in ((_m(E, herd).get('escola') or {}).get('fora') or []) if f.get('lid') == lid and f.get('como') != 'calado' and _vivo(E, f['pid'])), None)
        if f:
            ouviu[f'porta_{lid}'] = d
            _ap(E, [_poe('oficina/ouviu', ouviu)], '(segredo do Mestre) uma porta aberta', onde=lid, quem=[pid])
            return [f'{_nm(E, f["pid"])} mora aqui, e aprendeu com {_nm(E, herd)}: há cama, bancada e uma verdade para você.']
    n, _ = _conta_viu(E, pid); c = conduta(E, pid)
    if c and sum(n.values()) >= T.NUM['ouve'] and not ouviu.get('vivo'):
        ouviu['vivo'] = d; _ap(E, [_poe('oficina/ouviu', ouviu)] + _passo_saiu(E, 'ditado'), '(segredo do Mestre) o ditado vivo', onde=lid, quem=[pid])
        ac = _oc(E).get(f'oficina/acima/{pid}'); frase = T.ACIMA[ac][0] if ac in T.ACIMA else T.ATOS[c][1]
        return [f'Na praça, um desconhecido diz, sem olhar para você: "{frase}".']
    desde = _oc(E).get('oficina/desde')
    if isinstance(desde, int) and d >= desde + 45 and not ouviu.get('morto') and E['lugares'][lid].get('tipo') == 'vila':
        L = _oc(E).get('legado') or {}
        for mid, v in sorted(L.items()):
            if mid != pid and v.get('ditado') in T.ATOS:
                ouviu['morto'] = d; _ap(E, [_poe('oficina/ouviu', ouviu)] + _passo_saiu(E, 'ditado'), '(segredo do Mestre) a frase de um ferreiro morto', onde=lid, quem=[pid])
                return [f'Uma criança repete, como quem não sabe de quem é: "{T.ATOS[v["ditado"]][1]}".']
    return []


# ---------- a porta: o dia, o pedido do sonho, o "não" ----------
def candidata(E):
    eu = _meu(E)
    if not G.vale(E) or not eu: return None
    d = _dia(E)
    for tipo, k in (('passa', 'pronto'), ('passa', 'mede'), ('sonho', 'pede'), ('nao', 'nao_pede')):
        for a in em_casa(E):
            v = a.get(k)
            if v and v <= d and _junto(E, eu, a['pid']) and (k != 'pede' or T.SONHOS[a['sonho']][1]):
                return dict(area='passa', k='passa', passo='passa', peso=1, dados=dict(pid=a['pid'], tipo=tipo, mede=k == 'mede'))
    return None


def _chance_prova(E, pid):
    """a chance de o mestre vencer a prova, pela mesma conta que rola: os quatro dados de cada lado, com a soma de cada um. Empate é do mestre"""
    eu = _eu(E); import oficio, teste
    lid = _p(E, eu)['lugar']
    def dist(q):
        c = oficio.valor(E, q, 0, 'forja', lid)
        t = {0: 1.0}
        for x in c['partes']:
            d = {}
            if x.get('fixo'): d = {x['fixo']: 1.0}
            elif x.get('seco'):
                d = {v: .05 for v in range(1, 21)}
            else:
                p = 1.0
                for k in range(5):
                    for v in range(1, 20): d[20 * k + v] = d.get(20 * k + v, 0) + p / 20
                    p /= 20
            if x.get('duas') and not x.get('fixo'):
                ac = 0; m = {}
                for v in sorted(d):
                    m[v] = (ac + d[v]) ** 2 - ac ** 2; ac += d[v]
                d = m
            u = {}
            for a, pa in t.items():
                for b, pb in d.items(): u[a + b + x['soma']] = u.get(a + b + x['soma'], 0) + pa * pb
            t = u
        return t
    A, B = dist(eu), dist(pid)
    ac = 0.0; acum = {}
    for v in sorted(B): ac += B[v]; acum[v] = ac
    import bisect
    chaves = sorted(acum); tot = 0.0
    for v, p in A.items():
        i = bisect.bisect_right(chaves, v); tot += p * (acum[chaves[i - 1]] if i else 0)
    return min(1.0, max(0.0, tot))


def falta(E, reg, letra):
    """o que impede a letra hoje (frase), ou None"""
    eu = _eu(E); p = _p(E, eu); tipo = reg.get('tipo'); a = linha(E, reg.get('quem'))
    if tipo == 'passa' and letra == 'd' and (p.get('carga') or {}).get('metal:0', 0) < 4: return 'a prova pede 4 de metal comum, e você não os tem'
    if tipo == 'passa' and letra == 'd' and reg.get('aposta') and (E['itens']['itens'].get(reg['aposta']) or {}).get('dono') != eu: return 'a ferramenta que se apostou já não está com você'
    if tipo == 'sonho' and letra == 'a' and a:
        if a['sonho'] == 'porta' and p['moedas'] < 150: return f'emprestar pede 150 de prata, e você tem {p["moedas"]}'
        if a['sonho'] == 'obra' and (p.get('carga') or {}).get('metal:2', 0) < 1: return 'refazer pede 1 metal Raro, e você não o tem'
        if a['sonho'] == 'ferro_de_matar' and (p.get('carga') or {}).get('metal:0', 0) < 2: return 'a primeira arma pede 2 de metal comum, e você não os tem'
    return None


def _chave_da_porta(reg): return {'passa': 'mede' if reg.get('mede') else 'pronto', 'sonho': 'pede', 'nao': 'nao_pede'}[reg['tipo']]


def volta_a_porta_ef(E, reg):
    """o aprendiz saiu antes da resposta (levaram-no, foi chamado): a porta dele fica por abrir, e volta quando ele voltar"""
    eu = _meu(E)
    if not eu or not linha(E, reg.get('quem')) or not _vivo(E, reg['quem']): return []
    y = _esc(E, eu)
    for z in y['L']:
        if z['pid'] == reg['quem']: z.pop('aberto', None); z[_chave_da_porta(reg)] = _dia(E)
    return [_esc_ef(E, y)]


def abre_porta(E, cand):
    eu = _meu(E); x = cand.get('dados') or {}; pid = x.get('pid'); tipo = x.get('tipo'); a = linha(E, pid)
    if not eu or not a or not _vivo(E, pid): return None
    n = _nm(E, pid); reg = dict(quem=pid, tipo=tipo, mede=bool(x.get('mede')))
    if tipo == 'passa':
        reg['aposta'] = (_aposta(E, eu) or [None])[0]      # a ferramenta que se diz é a única que ele pode perder
        op = dict(a=T.DIA['a'], b=T.DIA['b'], c=T.DIA['c'], d=f'{T.DIA["d"].format(aposta="vai " + _O()._peca_diz(E, reg["aposta"]) + ", e " if reg["aposta"] else "")} (você vence em {round(100 * _chance_prova(E, pid))}%)')
        pede = f'que você levante o pano: {n} fez uma peça' if not x.get('mede') else f'medir-se com você, à vista de todos: {n}'
        if x.get('mede'): op = dict(b=T.DIA['b'], d=op['d'])
        motivo = T.PANO if not x.get('mede') else ''
    elif tipo == 'sonho':
        s = T.SONHOS[a['sonho']]; pede = s[1]; op = dict(a=s[2], b=s[3]); motivo = f'{n} {s[0]}'
    else:
        pede = f'não fazer o que você mandou: {n} disse não, na frente do freguês'; op = dict(a='obrigar (ele leva a mal: -4)', b='ceder (fama +1, e todos ouviram)'); motivo = ''
    y = _esc(E, eu)
    for z in y['L']:
        if z['pid'] == pid: z['aberto'] = _dia(E); z.pop(_chave_da_porta(reg), None)
    padrao = 'b'; op = {l: _quem_e(E, pid, fama_no_texto(E, eu, t)) for l, t in op.items()}; pede = _quem_e(E, pid, pede); motivo = _quem_e(E, pid, motivo)
    return _O().abre(E, 'passa', 'passa', pid, pede, 7, op, padrao, reg, motivo=motivo, mais=[_esc_ef(E, y)])


def resolve(E, reg, letra):
    """cumpre a letra (o padrão é o b). Aplica o seu evento e devolve as linhas"""
    eu = _meu(E); pid = reg.get('quem'); tipo = reg.get('tipo')
    if not G.vale(E) or not eu or not _vivo(E, pid): return []
    y = _esc(E, eu); a = next((z for z in y['L'] if z['pid'] == pid), None)
    if not a: return [f'{_nm(E, pid)} já não está na casa.']
    n = _nm(E, pid); d = _dia(E); ef = []; L = []
    q = falta(E, reg, letra)
    if q: L.append(f'Não deu: {q}.'); letra = 'b'
    O = _O(); a.pop('aberto', None)
    if tipo == 'passa':
        a['drama'] = None; a['passou'] = letra
        if letra == 'a':
            fm = _fama(E, eu, -2); ef += fm + _lembra(E, pid, eu, 'disse na praça que a minha era melhor', 5) + [['pessoa', eu, 'treino.forja', 'soma', 20]]
            sabe = _m(E, eu).get('caderno') or {}; tem = _m(E, pid).get('caderno') or {}
            k = next((k for k in sorted(tem) if tem[k] and not sabe.get(k)), None)
            if k:
                import caderno
                ef += caderno.aprende(E, eu, k, (tem[k] or {}).get('t', ''))
            ef += [_poe(f'oficina/acima/{eu}', 'ensinou')]
            L.append(f'Você levanta o pano na praça: "é melhor do que a minha".{_fama_diz(fm)} {n} passa a ensinar você (20 de prática{", e uma página" if k else ""}).')
        elif letra == 'b':
            import lacos_var
            ef += lacos_var.farpa_ef(E, pid, 'tomou') + list(O.vem_ef(E, d + _sorte(E, 'vai', pid).randint(28, 91), 'p:vai', dict(pid=pid)))
            L.append(f'"Está boa. Faz outra." {n} faz que sim e torna a cobrir a peça.')
        elif letra == 'c':
            iid, it = _melhor_peca(E, pid)
            fm = _fama(E, eu, 3); ef += fm
            if iid:
                ef += [['item', iid, 'dono', 'poe', eu], ['item', iid, 'historia', 'junta', f'Dia {d}: leva o sinal de {_nm(E, eu)}'], _poe(f'oficina/assinou/{iid}', dict(de=pid, mestre=eu, dia=d))]
            else: ef += [_poe(f'oficina/assinou/obra_{pid}', dict(de=pid, mestre=eu, dia=d))]
            L.append(f'O seu sinal vai na peça de {n}.{_fama_diz(fm)} Ninguém mais sabe.')
        else:
            L += _prova(E, eu, pid, ef, a, reg.get('aposta'))
    elif tipo == 'sonho':
        a['pediu'] = d; L += _sonho(E, eu, pid, a, y, letra, ef)
    else:
        a['nao_dito'] = d
        if letra == 'a': ef += _lembra(E, pid, eu, 'me obrigou a fazer o que eu não faria', -4); L.append(f'{n} faz o que você mandou, sem olhar para você.')
        else: fm = _fama(E, eu, 1); ef += fm; L.append(f'Você cede, e todos ouviram {n}.{_fama_diz(fm)}')
    ef.append(_esc_ef(E, y))
    _ap(E, ef, f'{_nm(E, eu)} responde a {n}', onde=_p(E, eu)['lugar'], quem=[eu, pid])
    if tipo == 'passa' and letra == 'a':
        import oficio
        oficio.sobe(E, eu, 'forja')
    return [_quem_e(E, pid, t) for t in L]


def _sonho(E, eu, pid, a, y, letra, ef):
    """o sim e o não do pedido do sonho. Mexe em a, y e ef; devolve linhas"""
    n = _nm(E, pid); d = _dia(E); s = a['sonho']; O = _O(); p = _p(E, eu); sim = letra == 'a'; ferro = (p.get('carga') or {}).get('metal:0', 0) >= 2 and _junto(E, eu, pid)      # o ferro da carga dele só se gasta com ele ali
    sem_ferro = 'não há 2 de metal comum na sua carga' if _junto(E, eu, pid) else 'o seu ferro anda com você, longe dali'
    if s == 'passar':
        if sim: a['perto'] = min(T.NUM['fim_perto'], a.get('perto', 0) + 1); a['paz'] = True; return [f'Você olha a obra e diz a verdade. {n} respira.']
        a['erra'] = d + 56; return [f'"Está boa." {n} começa a errar, de propósito, para ver se você nota: 8 semanas sem render.']
    if s == 'porta':
        if sim:
            ef += [['pessoa', eu, 'moedas', 'soma', -150], ['pessoa', pid, 'moedas', 'soma', 150]] + list(O.vem_ef(E, d + M.ANO, 'p:paga', dict(pid=pid, n=150)))
            a['pode_porta'] = d; return [f'Você empresta 150 de prata. {n} pode abrir porta quando quiser (`oficina_viva.py casa porta {pid} LUGAR`).']
        t = _quer_ir(E, y, a, ef); return [f'{n} quer ir com quem emprestar, {t}.' if t else f'{n} vai embora com quem emprestar.']
    if s == 'obra':
        if sim:
            ef.append(['pessoa', eu, 'carga.metal:2', 'soma', -1]); a['obra'] = 0
            return [f'O metal Raro vai para o fogo. Faltam os {T.NUM["obra"]} blocos pesados dos dois, na bancada: `oficina_viva.py casa licao {pid} obra`. Feita a peça, {n} fica até você o mandar embora.']
        a['erra'] = d + 28; ef.append(['ferida', pid, 'abre', 'braços', False]); return [f'{n} faz sozinho, queima os braços, e passa 4 semanas sem render.']
    if s == 'nao_quer':
        if sim:
            _sai(E, y, pid, ef); ef += list(O.vem_ef(E, d + 182, 'p:volta', dict(pid=pid))); return [f'Você diz à família que {n} não serve. Ele vai ser outra coisa.']
        a['amargo'] = True; ef += _lembra(E, pid, eu, 'não teve coragem de me mandar embora', -2); return [f'Você cala. {n} fica, e nunca mais aprende nada.']
    if s == 'ferro_de_matar':
        if sim:
            nasce, nome = _nasce_peca(E, pid, p['lugar'], None, pid, 'primeira', f'Dia {d}: a primeira arma de {n}, para uso próprio')
            ef += [['pessoa', eu, 'carga.metal:0', 'soma', -2]] + ([nasce] if nasce else []) + list(O.vem_ef(E, d + 28, 'p:cai', dict(pid=pid)))
            return [f'{n} faz e leva a primeira arma, afiada: {nome} (2 de metal comum da sua carga).' if nasce else f'{n} estraga 2 de metal comum da sua carga, e vai para a briga com ferro emprestado.']
        nasce, nome = _nasce_peca(E, pid, p['lugar'], None, pid, 'escondida', f'Dia {d}: feita às escondidas por {n}, na bancada de {_nm(E, eu)}') if ferro else (None, None)
        if not nasce: ef += _lembra(E, pid, eu, 'não me deixou fazer a arma', -1); return [f'{n} procura ferro às escondidas, e não acha: {sem_ferro}. Fica com raiva de você.']
        fm = _fama(E, eu, -1); ef += [['pessoa', eu, 'carga.metal:0', 'soma', -2], nasce] + fm; return [f'{n} faz assim mesmo, às escondidas, e leva: {nome} (2 de metal comum da sua carga). O cabo mostra a sua mão.{_fama_diz(fm)}']
    if s == 'nome_limpo':
        aqui = sorted(k for k in E['gente'] if _adulto(_p(E, k)) and _p(E, k).get('lugar') == _p(E, eu)['lugar'] and k != pid)[:8]
        if sim:
            for i, k in enumerate(aqui): ef += _lembra(E, k, pid, 'pôs o nome de verdade na peça', 1 if i % 2 else -1)
            ef += _lembra(E, pid, eu, 'deixou a peça levar o meu nome', 4); return [f'A peça da feira leva o nome de verdade da família de {n}. Metade de quem está aqui vira a cara para {n}; a outra metade passa a gostar mais de {n}.']
        fm = _fama(E, eu, -1); ef += fm; return [f'{n} assina assim mesmo, com o seu sinal embaixo.{_fama_diz(fm)}']
    if s == 'arado':
        if sim:
            lid = _casa_de(E, eu)
            v = (E['lugares'].get(lid, {}).get('produz') or {}).get('comida') if lid else None
            if v: ef.append(['lugar', lid, 'produz.comida', 'poe', round(v * 1.02, 4)])
            ef += _lembra(E, pid, eu, 'não me fez fazer arma', 4); return [f'{n} não fará arma. Faz ferramenta como ninguém, e a vila come melhor.']
        nasce, nome = _nasce_peca(E, pid, p['lugar'], None, eu, 'ultima', f'Dia {d}: a única arma de {n}', 2) if ferro else (None, None)
        if nasce: ef += [['pessoa', eu, 'carga.metal:0', 'soma', -2], nasce]
        t = _quer_ir(E, y, a, ef)
        return [(f'{n} faz uma, sem defeito: {nome}, sua (2 de metal comum da sua carga). ' if nasce else f'{n} não faz nenhuma: {sem_ferro}. ') + (f'Quis ir embora, {t}.' if t else 'No dia seguinte não volta.')]
    return []


def _aposta(E, k):
    """a melhor ferramenta de k, a que se entrega quando se perde a prova: (id, peça), ou None"""
    import oficio
    f = oficio.ferramentas(E, k, 'forja'); return f.get('martelo') or f.get('tenaz')


def _prova(E, eu, pid, ef, a, aposta=None):
    """os dois, a mesma peça: quatro dados de cada lado, pela conta da bancada; o empate é do mestre"""
    import oficio, teste
    lid = _p(E, eu)['lugar']; n = _nm(E, pid)
    c1 = oficio.valor(E, eu, 0, 'forja', lid); c2 = oficio.valor(E, pid, 0, 'forja', lid)
    r1 = teste.rola_partes(E, 'a prova de ferro: você', c1['partes'], c1['contra'], quem=eu, pena=c1.get('pena', 0))
    r2 = teste.rola_partes(E, f'a prova de ferro: {n}', c2['partes'], c2['contra'], quem=pid, pena=c2.get('pena', 0))
    ef.append(['pessoa', eu, 'carga.metal:0', 'soma', -4]); ganhou = r1['total'] >= r2['total']
    perde, ganha = (pid, eu) if ganhou else (eu, pid)
    f = _aposta(E, pid) if perde == pid else (aposta, E['itens']['itens'][aposta]) if aposta else None
    ent = ''
    if f: ef.append(['item', f[0], 'dono', 'poe', ganha]); ent = f' {_nm(E, perde)} entrega {f[1]["nome"]}.'
    if ganhou:
        a['fica_ate'] = _dia(E) + M.ANO
        meia = a.get('meia') or {}; ex = next((k for k in [*meia, 'erro', 'malho', 'fogo'] if k not in a['licoes'] and k != 'segredo'), None)      # o segredo é página: só se dá na lição
        if ex and (ex in meia or len(a['licoes']) + len(meia) < T.NUM['max_licoes']): a['licoes'].append(ex); meia.pop(ex, None)
        else: ex = None
        return [f'Você vence ({r1["total"]} a {r2["total"]}). {n} fica um ano' + (f', e aprende {T.LICOES[ex][0]}' if ex else '') + f'.{ent}']
    fm = _fama(E, eu, -2); ef += fm + _lembra(E, pid, eu, 'provou na frente de todos', 3) + [_poe(f'oficina/acima/{eu}', 'ensinou')]
    a['passou'] = 'a'
    return [f'{n} vence ({r2["total"]} a {r1["total"]}). Ninguém ri.{_fama_diz(fm)}{ent}']


# ---------- os comandos ----------
def _recusa(t): sys.exit(t + ' Nada mudou.')


def _ja_presente(E, o_que):
    eu = _eu(E)
    if not G.vale(E) or not eu: _recusa('não há o que fazer aqui.')
    estado.presente(E, eu, o_que); return eu


def _achar_aprendiz(E, txt):
    L = [a['pid'] for a in em_casa(E)]
    pid = _quem(E, txt, L)
    if not pid: _recusa(f'não há aprendiz seu chamado "{txt}".' if L else 'você não tem aprendiz.')
    return pid


def _dois(E, eu, pid, total, ler, por, texto, tipo='treinar'):
    """blocos pesados dos dois, guardados um a um na linha do aprendiz: o corpo manda parar, e o mesmo comando segue de onde ficou.
    ler(linha) -> os já feitos; por(linha, n) grava n nela. Devolve (os feitos ao todo, por que parou)"""
    ja = min(total, ler(linha(E, pid)))

    def mais(i):
        y = _esc(E, eu); z = next(z for z in y['L'] if z['pid'] == pid)
        por(z, ja + i + 1); return [_esc_ef(E, y)]
    vale = lambda: None if linha(E, pid) and _junto(E, eu, pid) else f'{_nm(E, pid)} já não está aqui'      # quem saiu na noite do meio não trabalha os blocos que faltam
    n, pq = _O().anda(E, eu, total - ja, tipo, mais, vale, esforco='pesado', texto=texto, com=(pid,)) if ja < total else (0, None)
    return ja + n, pq


def _faltam(o_que, feitos, total, pq, comando):
    """a mesma linha para toda obra que o corpo interrompe: quanto foi, por que parou, quanto falta e como se segue"""
    return f'{o_que}: {feitos} de {estado.tantos(total, "bloco")}. PAROU: {(pq or "o corpo não aguentou").rstrip(".")}. {"Falta" if total - feitos == 1 else "Faltam"} {total - feitos}, e o que se fez está guardado. Siga com `oficina_viva.py casa {comando}`.'


def _obra_dos_dois(E, eu, pid):
    """a peça de quem morreu, refeita com o aprendiz: o metal já saiu no sim; aqui vão os blocos, e no fim a palavra dele"""
    n = _nm(E, pid); a = linha(E, pid)
    if a.get('obra') is None: _recusa(f'não há obra aberta com {n}.')
    if not _junto(E, eu, pid): _recusa(f'{n} não está aqui.')
    tot = T.NUM['obra']
    f, pq = _dois(E, eu, pid, tot, lambda z: z.get('obra') or 0, lambda z, k: z.update(obra=k), f'{_nm(E, eu)} e {n} refazem a peça de quem morreu')
    if not linha(E, pid) or not _vivo(E, eu): return f'{n} já não está na casa: a peça de quem morreu ficou por fazer, com {f} de {tot} blocos.'
    if f < tot: return _faltam(f'A peça de quem morreu, com {n}', f, tot, pq, f'licao {pid} obra')
    y = _esc(E, eu)
    for z in y['L']:
        if z['pid'] == pid: z.pop('obra', None); z['fica'] = True
    estado.aplica(E, 'servico', [_esc_ef(E, y)] + _lembra(E, pid, eu, 'refez comigo a peça de quem morreu', 5), onde=_p(E, eu)['lugar'], quem=[eu, pid], texto=f'{n} leva a peça refeita à cova de quem morreu')
    return _quem_e(E, pid, f'A peça de quem morreu está refeita, e {n} a deixa na cova. Fica até você o mandar embora.')


def c_licao(E, a):
    """casa licao PID LIÇÃO — 6 blocos dos dois (o que se fez fica guardado: o mesmo comando segue) | casa licao PID obra"""
    eu = _ja_presente(E, 'dar uma lição')
    if len(a) == 2 and a[1] == 'obra': return _obra_dos_dois(E, eu, _achar_aprendiz(E, a[0]))
    if len(a) != 2 or a[1] not in T.LICOES: _recusa(f'use: casa licao QUEM LIÇÃO ({T.NUM["licao"]} blocos pesados dos dois; o que se fez fica guardado). As lições:\n' + '\n'.join(f'  {k}: {v[0]}: {v[1]}. Custa: {v[2]}.' for k, v in T.LICOES.items()) + '\n')
    pid = _achar_aprendiz(E, a[0]); k = a[1]; x = linha(E, pid); n = _nm(E, pid); meia = x.get('meia') or {}
    if not _junto(E, eu, pid): _recusa(f'{n} não está aqui.')
    if k in x['licoes']: _recusa(f'{n} já aprendeu isso.')
    if x.get('amargo'): _recusa(f'{n} já não quer aprender nada.')
    if len(x['licoes']) + len([m for m in meia if m != k]) >= T.NUM['max_licoes']: _recusa(f'{n} já leva {estado.tantos(len(x["licoes"]), "lição", "lições")}' + (f' e tem por acabar: {", ".join(T.LICOES[m][0] for m in meia)}' if meia else '') + f': não cabe mais (até {T.NUM["max_licoes"]}).')
    if k == 'nome' and len(x['licoes']) < 3: _recusa(f'o nome só se ensina a quem já levou três lições ({n} leva {len(x["licoes"])}).')
    if k == 'segredo':
        sabe = _m(E, eu).get('caderno') or {}; tem = _m(E, pid).get('caderno') or {}
        if not any(sabe[c] and not tem.get(c) for c in sabe): _recusa(_quem_e(E, pid, 'não há página no seu caderno que ele não tenha.'))
    feitos, pq = _dois(E, eu, pid, T.NUM['licao'], lambda z: (z.get('meia') or {}).get(k, 0), lambda z, q: z.update(meia={**(z.get('meia') or {}), k: q}), f'{_nm(E, eu)} ensina {n}')
    if not _vivo(E, pid) or not _vivo(E, eu) or not linha(E, pid): return f'A lição não se completou: {n} já não está na casa.'
    if feitos < T.NUM['licao']: return _faltam(f'A lição ({T.LICOES[k][0]}, a {n})', feitos, T.NUM['licao'], pq, f'licao {pid} {k}')
    y = _esc(E, eu); ef = []; L = []
    for z in y['L']:
        if z['pid'] == pid:
            z['licoes'] = z['licoes'] + ([k] if k not in z['licoes'] else []); z['lic_dia'] = _dia(E); z['meia'] = {m: q for m, q in (z.get('meia') or {}).items() if m != k}
    nome, faz, custa = T.LICOES[k]
    if k == 'segredo':
        import caderno
        sabe = _m(E, eu).get('caderno') or {}; tem = _m(E, pid).get('caderno') or {}
        c = next((c for c in sorted(sabe) if sabe[c] and not tem.get(c)), None)      # entre um bloco e outro ele pode ter achado a página por si
        if c: ef += caderno.aprende(E, pid, c, sabe[c].get('t', '')); L.append(f'{n} agora sabe: {sabe[c].get("t") or c.partition("/")[2]}.')
        else: L.append(_quem_e(E, pid, f'{n} já achou sozinho a página que você ia dar.'))
    if k == 'erro':
        import caderno
        ef += caderno.aprende(E, pid, 'obra/a_que_lamenta', f'a peça que {_nm(E, eu)} mais lamenta')
    if k == 'malho': L.append(f'{n} {_talento_diz(E, pid)}.')
    ef += [_esc_ef(E, y)] + _lembra(E, pid, eu, f'me ensinou {nome}', 2)
    estado.aplica(E, 'treinar', ef, onde=_p(E, eu)['lugar'], quem=[eu, pid], texto=f'{n} aprende {nome}')
    return _quem_e(E, pid, f'{n} aprende {nome}: {faz}. O que custa: {custa}.') + (' ' + ' '.join(L) if L else '') + f' ({len(y["L"] and next(z for z in y["L"] if z["pid"] == pid)["licoes"])} de {T.NUM["max_licoes"]} lições)'


def c_solta(E, a):
    """casa solta PID — manda o aprendiz embora"""
    eu = _ja_presente(E, 'mandar o aprendiz embora'); sim = a[1:] == ['sim']
    if len(a) != 1 and not sim: _recusa('use: casa solta QUEM.')
    pid = _achar_aprendiz(E, a[0]); n = _nm(E, pid); aqui = _aqui(E, pid)
    if not sim and (t := leva_diz(E, linha(E, pid), True)): return f'{t} Manda-se embora com `oficina_viva.py casa solta {pid} sim`. Nada mudou.'
    estado.aplica(E, 'servico', _O().sai_ef(E, pid) + _lembra(E, pid, eu, 'me mandou embora', -2), onde=_p(E, eu)['lugar'], quem=[eu, pid], texto=f'{_nm(E, eu)} manda {n} embora')
    return _quem_e(E, pid, f'{n} junta as coisas e vai. Sai calado, e lembra disso.') if aqui else f'{n} não está aqui: quando voltar, já não é da casa, e lembra disso.'


def c_porta(E, a):
    """casa porta PID LUGAR [brasa|prata|martelo] — o aprendiz abre porta própria"""
    eu = _ja_presente(E, 'abrir porta ao aprendiz')
    sim = 'sim' in a; a = [y for y in a if y != 'sim']
    if len(a) not in (2, 3) or len(a) == 3 and a[2] not in ('brasa', 'prata', 'martelo'): _recusa('use: casa porta QUEM LUGAR [brasa|prata|martelo] (prata: 150 seus; martelo: o seu melhor martelo).')
    pid = _achar_aprendiz(E, a[0]); x = linha(E, pid); n = _nm(E, pid); p = _p(E, pid)
    lid = a[1] if a[1] in E['lugares'] else next((k for k, l in E['lugares'].items() if str(l.get('nome', '')).lower() == a[1].lower()), None)
    if not lid or not _povoado(E, lid): _recusa('a porta abre-se num povoado.')
    if not _junto(E, eu, pid): _recusa(f'{n} não está aqui.')
    if x['sonho'] == 'ficar' and x.get('visto', 0) >= T.SINAL_VIU: _recusa(f'{n} não quer porta: quer ficar.')
    if not (x.get('passou') or x.get('pode_porta') or _mao(p) >= 4): _recusa(f'{n} ainda não tem mão para porta própria (pede Treinado, ou o dia em que passar).')
    if x['sonho'] == 'ficar': _recusa(f'{n} diz que ainda não.')      # o que ele ainda não viu, a recusa não conta
    como = a[2] if len(a) == 3 else 'calado'; ef = []
    if como == 'prata':
        if _p(E, eu)['moedas'] < 150: _recusa(f'o empurrão custa 150 de prata, e você tem {_p(E, eu)["moedas"]}.')
        ef += [['pessoa', eu, 'moedas', 'soma', -150], ['pessoa', pid, 'moedas', 'soma', 150]]
    if como == 'martelo':
        import oficio
        m = oficio.ferramentas(E, eu, 'forja').get('martelo')
        if not m: _recusa('você não tem um martelo para dar.')
        ef.append(['item', m[0], 'dono', 'poe', pid])
    if como in ('prata', 'martelo') and not sim: return f'{n} abre porta {estado.em(E, lid)} e leva ' + ('150 de prata seus' if como == 'prata' else f'o seu martelo ({m[1]["nome"]})') + '. ' + (t + ' ' if (t := leva_diz(E, x, True)) else '') + f'Vai-se com `oficina_viva.py casa porta {" ".join(a)} sim`. Nada mudou.'
    if not sim and (t := leva_diz(E, x, True)): return f'{n} abre porta {estado.em(E, lid)}. {t} Vai-se com `oficina_viva.py casa porta {" ".join(a)} sim`. Nada mudou.'
    ef += _O().sai_ef(E, pid, como, ja=ef, lid=lid)
    if p.get('lugar') != lid: ef.append(['pessoa', pid, 'lugar', 'poe', lid])
    ef.append(['pessoa', pid, 'papel', 'poe', 'ferreiro'])
    if (E['lugares'][lid].get('oficina') or 0) < 1: ef.append(['lugar', lid, 'oficina', 'poe', 1])
    if 'erro' not in x.get('licoes', []):
        import dons
        ef += dons.vicio_novo(E, pid, 'forja', _mao(p))      # quem abre porta antes de Treinado (o empréstimo do sonho) ainda não tem vício de ofício a herdar
    ef += _lembra(E, pid, eu, 'me abriu a porta', 3 if como != 'calado' else 1)
    estado.aplica(E, 'mestre', ef, onde=lid, quem=[eu, pid], texto=f'{n} abre porta {estado.em(E, lid)}')
    c = conduta(E, pid)
    return f'{n} abre porta {estado.em(E, lid)}' + (f', e leva {dict(brasa="a brasa da sua forja", prata="150 de prata", martelo="o seu martelo")[como]}: escreverá' if como != 'calado' else ', sem nada seu') + ('. Fará como viu você fazer.' if c else '.')


def _sono_lugares(E):
    return [k for k, l in E['lugares'].items() if l.get('tipo') in M.POVOADOS and l.get('pop')]


def sono(E, lid):
    l = E['lugares'].get(lid) or {}; return (l.get('estoque') or {}).get('prata', 0) / (4 * max(1, l.get('pop') or 1))


def _sono_anda(E):
    s = copy.deepcopy(_oc(E).get('oficina/sono') or {}); antes = copy.deepcopy(s); d = _dia(E)
    for lid in _sono_lugares(E):
        v = sono(E, lid)
        if lid not in s:
            if v >= T.NUM['sono'][0]: s[lid] = dict(de=round(v, 2), dia=d)
        elif not s[lid].get('acordou') and v <= s[lid]['de'] / 2: s[lid]['acordou'] = d
    return [_poe('oficina/sono', s)] if s != antes else []


def _artesaos(E, lid, menos=()):
    L = sorted(k for k, p in E['gente'].items() if _adulto(p) and p.get('lugar') == lid and k not in menos and p.get('papel') in ('ferreiro', 'coureiro', 'carpinteiro', 'pedreiro', 'oleiro', 'tecelã', 'tecelão', 'artesão'))
    return L or sorted(k for k, p in E['gente'].items() if _adulto(p) and p.get('lugar') == lid and k not in menos and p.get('papel'))[:6]


def _paga_gente(E, lid, total, menos=()):
    """`total` de prata repartido entre a gente de ofício do lugar; o que não se reparte fica no caixa do lugar. Devolve efeitos (quem chama já tirou o total de alguém)"""
    L = _artesaos(E, lid, menos); ef = []; q = total // len(L) if L else 0
    for k in L:
        if q: ef.append(['pessoa', k, 'moedas', 'soma', q])
    resto = total - q * len(L)
    if resto: ef.append(['estoque', lid, 'prata', 'soma', resto])
    return ef


def c_publica(E, a):
    """casa publica K LUGAR — a obra pública (e `casa publica` sozinho segue a que está aberta)"""
    if a[:1] == ['preco']: return c_vento(E, a[1:])                # o preço da praça: o mesmo gesto, à vista de todos
    eu = _ja_presente(E, 'levantar uma obra'); p = _p(E, eu); o = _m(E, eu).get('obra_publica'); sim = 'sim' in a; a = [y for y in a if y != 'sim']
    if a[:1] == ['ver'] or not a and not o:
        return 'As obras (casa publica K, no lugar):\n' + '\n'.join(f'  {k}: {v[0]} — {v[1]} de prata, {", ".join(f"{n} {estado.nome_bem(b)}" for b, n in v[2].items())}, {v[3]} blocos; {v[4]}; perde: {fama_no_texto(E, eu, v[5]).replace('você: fama igual', 'nada hoje (você não tem fama a perder)')}' for k, v in T.PUBLICA.items())
    lid = p['lugar']
    if o:
        if a and a[0] != o['k']: _recusa(f'há uma obra aberta ({T.PUBLICA[o["k"]][0]}, {estado.em(E, o["lid"])}): acabe-a primeiro (casa publica).')
        if o['lid'] != lid: _recusa(f'a obra aberta está {estado.em(E, o["lid"])}.')
        k = o['k']; pago = ''
    else:
        if len(a) not in (1, 2) or a[0] not in T.PUBLICA: _recusa('use: casa publica K (as obras: ' + ', '.join(T.PUBLICA) + ').')
        k = a[0]
        if len(a) == 2 and a[1] != lid: _recusa('a obra levanta-se onde você está.')
        l = E['lugares'][lid]; nome, P, mat, blocos, muda, perde = T.PUBLICA[k]
        if not _povoado(E, lid): _recusa('obra pública é de povoado.')
        if f'oficina/publica/{lid}' in _oc(E): _recusa('este lugar já tem uma obra com o seu nome.')
        if k == 'poco' and not (l.get('produz') or {}).get('comida'): _recusa('aqui não se planta: um poço não mudaria a mesa de ninguém.')
        if k == 'ponte' and not _estrada_ponte(E, lid): _recusa('nenhuma estrada daqui tem o que encurtar.')
        if k == 'forja_povo' and (l.get('oficina') or 0) >= 2: _recusa('aqui já há forja melhor que a do povo.')
        fm = [f'{n - (p.get("carga") or {}).get(b, 0)} de {estado.nome_bem(b)}' for b, n in mat.items() if (p.get('carga') or {}).get(b, 0) < n]
        if fm: _recusa('falta matéria: ' + ', '.join(fm) + '.')
        dorme = sono(E, lid) >= T.NUM['sono'][0]; lugar = int(round(P * T.LUGAR_PAGA)) if dorme else 0; meu = P - lugar
        if lugar and (l.get('estoque') or {}).get('prata', 0) < lugar: lugar, meu, dorme = 0, P, False
        if p['moedas'] < meu: _recusa(f'a sua parte é {meu} de prata, e você tem {p["moedas"]}.')
        if not sim: return f'{_mai(nome)}, {estado.em(E, lid)}: {meu} de prata seus' + (f' (o lugar põe {lugar}, e paga {T.POR_BLOCO} a você por bloco, até {min(lugar, T.POR_BLOCO * blocos)})' if dorme else '') + f', {", ".join(f"{n} {estado.nome_bem(b)}" for b, n in mat.items())}, {blocos} blocos pesados. Muda: {muda}. Perde: {fama_no_texto(E, eu, perde).replace('você: fama igual', 'nada hoje (você não tem fama a perder)')}. Começa com `oficina_viva.py casa publica {k} sim`. Nada mudou.'
        ef = [['pessoa', eu, 'carga.' + b, 'soma', -n] for b, n in mat.items()]
        ef += [['pessoa', eu, 'moedas', 'soma', -meu], ['estoque', lid, 'prata', 'soma', meu]]
        if dorme:
            minha = min(lugar, T.POR_BLOCO * blocos); ef += [['estoque', lid, 'prata', 'soma', -lugar], ['pessoa', eu, 'moedas', 'soma', minha]] + _paga_gente(E, lid, lugar - minha, (eu,))
        o = dict(k=k, lid=lid, feitos=0, pagou=meu)
        estado.aplica(E, 'servico', ef + [_marca(eu, 'obra_publica', o)], onde=lid, quem=[eu], texto=f'{p["nome"]} abre {nome} {estado.em(E, lid)}')
        pago = f'Pago: {meu} de prata' + (f' (o lugar põe {lugar})' if dorme else '') + f' e {", ".join(f"{n} {estado.nome_bem(b)}" for b, n in mat.items())}. '
    nome, P, mat, blocos, muda, perde = T.PUBLICA[k]; f0 = o['feitos']
    n, pq = _O().anda(E, eu, blocos - f0, 'servico', lambda i: [_marca(eu, 'obra_publica', dict(o, feitos=f0 + i + 1))], esforco='pesado', texto=f'{_nm(E, eu)} levanta {nome}')
    if f0 + n < blocos or not _vivo(E, eu): return pago + _faltam(_mai(nome), f0 + n, blocos, pq, 'publica')
    return pago + _fecha_obra(E, eu, k, lid, o)


def _estrada_ponte(E, lid):
    return next((eid for eid, l in sorted(E['lugares'].items()) if l.get('tipo') == 'estrada' and lid in l.get('ponta', []) and l.get('longe', 1) >= 2), None)


def _fecha_obra(E, eu, k, lid, o):
    nome, P, mat, blocos, muda, perde = T.PUBLICA[k]; l = E['lugares'][lid]; d = _dia(E); reg = dict(k=k, dia=d, de=eu, perde=perde); ef = []; L = [f'{_mai(nome)} está de pé {estado.em(E, lid)}, com o seu nome. {_mai(muda)}.']
    if k == 'poco': ef.append(['lugar', lid, 'produz.comida', 'poe', round((l.get('produz') or {}).get('comida', 0) * 1.08, 4)])
    if k == 'portao': ef.append(['lugar', lid, 'resiste', 'poe', (l.get('resiste') or 0) + 1])
    if k == 'forja_povo': ef.append(['lugar', lid, 'oficina', 'poe', (l.get('oficina') or 0) + 1])
    if k == 'ponte':
        eid = _estrada_ponte(E, lid)
        if eid: ef.append(['lugar', eid, 'longe', 'poe', max(1, E['lugares'][eid]['longe'] - 1)]); reg['estrada'] = eid; n_ = E["lugares"][eid]["nome"]; L.append(f'{n_[0].upper()}{n_[1:]} fica 1 bloco mais curta.')
    aqui = sorted(q for q, p in E['gente'].items() if _adulto(p) and p.get('lugar') == lid)
    if k == 'balanca':
        for q in [q for q in aqui if _p(E, q).get('papel') in ('mercador', 'taverneiro')]: ef += _lembra(E, q, eu, 'a balança dele comeu o meu lucro', -4)
    elif k == 'muro':
        fm = _fama(E, eu, -2); ef += fm; L.append('Agora todos sabem contar os mortos.' + _fama_diz(fm))
        import lacos_var
        for q in aqui:
            if any(f['k'] == 'mao_armada' for f in lacos_var.farpas(E, q)): ef += lacos_var.tira_farpa_ef(E, q, 'mao_armada') + _lembra(E, q, eu, 'o nome dos meus está no muro', -1); L.append(f'{_nm(E, q)} passa a mão no muro e fica calado.')
    else:
        seca = [q for q in aqui if k == 'poco' and _p(E, q).get('papel') == 'taverneiro']
        for q in aqui[:10]: ef += _lembra(E, q, eu, f'levantou {nome}', 2) if q not in seca else []
        for q in seca: ef += _lembra(E, q, eu, 'o poço dele levou os fregueses da minha água', -2)
    ef += [_marca(eu, 'obra_publica', None), _poe(f'oficina/publica/{lid}', reg)]
    estado.aplica(E, 'mestre', ef, onde=lid, quem=[eu], texto=f'{nome} está de pé {estado.em(E, lid)}')
    return ' '.join(L) + f" Quem perde: {perde.split(': fama')[0]}."


def c_escola(E, a):
    """casa escola funda PID ENTRA ENSINA JURA | casa escola"""
    eu = _ja_presente(E, 'cuidar da escola'); sim = 'sim' in a; a = [y for y in a if y != 'sim']; p = _p(E, eu); x = _esc(E, eu); c = x.get('casa')
    if a[:1] != ['funda']:
        if x.get('obra') and not a: return _escola_obra(E, eu)
        if not c: return f'Não há escola. Fundar: nível 4, um aprendiz que já abriu porta, {T.ESCOLA["prata"]} de prata, {T.ESCOLA["blocos"]} blocos e um mestre de mão Treinado que fique.\n  casa escola funda QUEM paga|precisa tudo|porta nada|casa'
        return f'A escola {estado.em(E, c["lid"])}, com {_nm(E, c["prof"])}: {"; ".join(T.LEIS_DIZ[v] for v in c["leis"].values())}. Turma de {len(c.get("alunos") or [])}; formados: {c.get("formados", 0)}.' + ('' if _ha_mestre(E, c) else f' PARADA: {_nm(E, c["prof"])} não está lá para ensinar; a turma espera, e o pão não se cobra.')
    if x.get('obra'): return _escola_obra(E, eu)      # a mesma ordem segue a obra aberta
    if c: _recusa('a escola já existe (casa escola).')
    if len(a) != 5: _recusa('use: casa escola funda QUEM paga|precisa tudo|porta nada|casa.')
    prof = next((k for k in E['gente'] if (k == a[1] or _nm(E, k).lower() == a[1].lower()) and _vivo(E, k) and k != eu), None)
    leis = dict(entra=a[2], ensina=a[3], jura=a[4])
    if any(v not in T.LEIS[k] for k, v in leis.items()): _recusa('as leis: paga|precisa, tudo|porta, nada|casa.')
    lid = p['lugar']
    if _nivel(E, eu) < 4: _recusa('a escola pede a casa no quarto nível.')
    if not [f for f in x['fora'] if f.get('como') != 'calado']: _recusa('a escola pede um aprendiz seu que já abriu porta.')
    if not prof or _mao(_p(E, prof)) < T.ESCOLA['mao'] or not _adulto(_p(E, prof)): _recusa('falta quem fique: um mestre de mão Treinado ou mais, vivo, que não seja você.')
    if estado.onde(E, prof) != lid or _O()._fora(E, prof): _recusa(f'{_nm(E, prof)} não está aqui.')
    if lid != _casa_de(E, eu): _recusa('a escola funda-se onde é a sua casa.')
    total = T.ESCOLA['prata']; lugar = total // 2 if sono(E, lid) >= T.NUM['sono'][0] and (E['lugares'][lid].get('estoque') or {}).get('prata', 0) >= total // 2 else 0; meu = total - lugar
    if p['moedas'] < meu: _recusa(f'a escola custa {meu} de prata a você, e você tem {p["moedas"]}.')
    if not sim: return f'A escola {estado.em(E, lid)}, com {_nm(E, prof)}: {meu} de prata seus' + (f' (o lugar põe {lugar})' if lugar else '') + f', {T.ESCOLA["blocos"]} blocos pesados; {"; ".join(T.LEIS_DIZ[v] for v in leis.values())}. Começa com `oficina_viva.py casa escola {" ".join(a)} sim`. Nada mudou.'
    ef = [['pessoa', eu, 'moedas', 'soma', -meu]] + ([['estoque', lid, 'prata', 'soma', -lugar]] if lugar else []) + _paga_gente(E, lid, total, (eu, prof))
    x['obra'] = dict(lid=lid, feitos=0, prof=prof, leis=leis, pagou=meu)
    estado.aplica(E, 'servico', ef + [_esc_ef(E, x)], onde=lid, quem=[eu, prof], texto=f'{p["nome"]} começa a escola {estado.em(E, lid)}')
    return f'Você paga {meu} de prata' + (f' (o lugar põe {lugar})' if lugar else '') + '. ' + _escola_obra(E, eu)


def _escola_perde(o): return f'perdem-se {o.get("pagou", T.ESCOLA["prata"])} de prata e {estado.tantos(o["feitos"], "bloco")} de trabalho'


def _escola_obra(E, eu):
    x = _esc(E, eu); o = x['obra']; lid = o['lid']; p = _p(E, eu)
    if p['lugar'] != lid: _recusa(f'a obra da escola está {estado.em(E, lid)}.')
    f0 = o['feitos']; tot = T.ESCOLA['blocos']; prof = o['prof']

    def fecha(): z = _esc(E, eu); z.pop('obra', None); _ap(E, [_esc_ef(E, z)], 'a escola não abre', onde=lid, quem=[eu]); return f'{_nm(E, prof)}, que ia ficar com a escola, morreu: ela não abre, e {_escola_perde(o)}.'
    if not _vivo(E, prof): return fecha()
    def passo(i):
        y = _esc(E, eu); y['obra']['feitos'] = f0 + i + 1; return [_esc_ef(E, y)]
    n, pq = _O().anda(E, eu, tot - f0, 'servico', passo, lambda: None if _vivo(E, prof) else f'{_nm(E, prof)} morreu', esforco='pesado', texto=f'{p["nome"]} levanta a escola')
    o = _esc(E, eu).get('obra') or o
    if _vivo(E, eu) and not _vivo(E, prof): return f'A escola: {f0 + n} de {tot} blocos. ' + fecha()
    if f0 + n < tot or not _vivo(E, eu): return _faltam('A escola', f0 + n, tot, pq, 'escola')
    y = _esc(E, eu); o = y.pop('obra')
    y['casa'] = dict(lid=lid, leis=o['leis'], prof=prof, formados=0, alunos=[], turma=_dia(E))
    ef = [_esc_ef(E, y)]
    velho = next((k for k, q in sorted(E['gente'].items()) if _vivo(E, k) and q.get('papel') == 'ferreiro' and _mao(q) >= 6 and k != prof), None)
    if velho: ef += _lembra(E, velho, eu, 'ensina de graça o que a guilda cobrava', -3)
    ef += _turma(E, eu, y['casa']); ef[0] = _esc_ef(E, y)
    estado.aplica(E, 'servico', ef, onde=lid, quem=[eu, prof], texto=f'abre a escola de {p["nome"]} {estado.em(E, lid)}')
    return f'A ESCOLA ABRE {estado.em(E, lid)}, com {_nm(E, prof)}. A primeira turma: {", ".join(_nm(E, k) for k in y["casa"]["alunos"]) or "ninguém hoje quer vir"}.' + (' O ferreiro mais velho da capital não gostou.' if velho else '')


def _turma(E, eu, c):
    """três alunos da gente do lugar e da vizinhança, sem mão de forja. Mexe em c; devolve efeitos (a paga, se é quem paga)"""
    import regiao
    lid = c['lid']; perto = {lid} | {o for o, *_ in regiao.grafo(E).get(lid, [])}
    cand = sorted(k for k, q in E['gente'].items() if _adulto(q) and q.get('lugar') in perto and not _mao(q) and k != c['prof'] and (q.get('idade') or 30) <= (60 if c['leis']['entra'] == 'precisa' else 30)
                  and (q.get('moedas', 0) >= T.ESCOLA['paga'] if c['leis']['entra'] == 'paga' else True))
    r = _sorte(E, 'turma'); L = r.sample(cand, min(T.ESCOLA['alunos'], len(cand))); ef = []
    if c['leis']['entra'] == 'paga':
        for k in L: ef += [['pessoa', k, 'moedas', 'soma', -T.ESCOLA['paga']], ['pessoa', eu, 'moedas', 'soma', T.ESCOLA['paga']]]
    c['alunos'] = L; c['turma'] = _dia(E)
    return ef


def _ha_mestre(E, c):
    """quem ensina está na escola, vivo e livre?"""
    return _vivo(E, c['prof']) and _p(E, c['prof']).get('lugar') == c['lid'] and not _O()._fora(E, c['prof'])


def _escola_semana(E, eu):
    x = _esc(E, eu); c = x.get('casa')
    if not c or c['leis']['entra'] != 'precisa' or not c.get('alunos') or not _ha_mestre(E, c): return      # sem mestre livre, a turma para e não come à custa dele
    comem = [q for q in c['alunos'] if _vivo(E, q) and not _O()._fora(E, q)]; n = T.ESCOLA['pao'] * len(comem); lid = c['lid']
    if not n: return
    if _p(E, eu)['moedas'] >= n:
        _ap(E, [['pessoa', eu, 'moedas', 'soma', -n], ['estoque', lid, 'prata', 'soma', n]], f'o pão dos alunos {estado.em(E, lid)}: {n} de prata', onde=lid, quem=[eu]); _nota(E, f'A escola: {n} de prata de pão para {estado.tantos(len(comem), "aluno")}.')
    else:
        c['alunos'] = []
        if _ap(E, [_esc_ef(E, x)], 'os alunos vão embora sem pão', onde=lid, quem=[eu]): _nota(E, f'Sem os {n} de prata do pão, os alunos da escola foram embora.')


def _escola_dia(E, eu):
    x = _m(E, eu).get('escola') or {}; c = x.get('casa')
    if not c: return []
    d = _dia(E); prof = c['prof']; lid = c['lid']
    if not _ha_mestre(E, c):
        y = _esc(E, eu)
        if not c.get('sem'): y['casa']['sem'] = d; _nota(E, f'A escola ficou sem quem ensine ({_nm(E, prof)} {"morreu" if not _vivo(E, prof) else "não está livre" if _p(E, prof).get("lugar") == lid else "está longe"}): a turma para, o pão não se cobra, e em {T.ESCOLA["sem_mestre"]} dias ela fecha.'); return [_esc_ef(E, y)]
        if d - c['sem'] >= T.ESCOLA['sem_mestre']:
            y.pop('casa'); _nota(E, f'A escola {estado.em(E, lid)} fechou: ficou {T.ESCOLA["sem_mestre"]} dias sem mestre.'); return [_esc_ef(E, y)]
        return []
    if c.get('sem'): y = _esc(E, eu); y['casa']['turma'] = c['turma'] + d - y['casa'].pop('sem'); _nota(E, f'{_nm(E, prof)} voltou à escola: a turma segue de onde parou.'); return [_esc_ef(E, y)]      # quem ensina voltou: a conta dos dias sem mestre recomeça do zero
    if d - c['turma'] < T.ESCOLA['turma']: return []
    y = _esc(E, eu); k = y['casa']; ef = []; grau = 4 if k['leis']['ensina'] == 'tudo' else 2; fez = 0
    for q in k.get('alunos') or []:
        if not _vivo(E, q) or _O()._fora(E, q) or _mao(_p(E, q)) >= grau: continue
        ef.append(['pessoa', q, 'maestria.forja', 'poe', grau]); fez += 1
    k['formados'] = k.get('formados', 0) + fez
    ef += _turma(E, eu, k); ef.append(_esc_ef(E, y))
    if fez: _nota(E, f'A turma da escola saiu: {fez} com ofício na mão. Formados ao todo: {k["formados"]}.')
    if fez and k['leis'].get('jura') == 'casa': ef += _turma_jura(E, eu, k, lid, ef)
    elif fez: _turma_arma(E, k)
    return ef


def _turma_jura(E, eu, c, lid, ja):
    """(a lei `casa`) a turma jura diante da praça, que diz que ele responde; e às vezes um quebra a frase, e vêm cobrar dele. Efeitos"""
    import marca_viva
    r = _sorte(E, 'jura', lid); ef = list(marca_viva.dizer_ef(E, lid, 'responde', 1, ja=ja) or [])
    if r.random() >= T.ESCOLA['quebra']: return ef
    q = next((k for k in sorted(E['gente'], key=lambda k: (_p(E, k).get('papel') != 'guarda', k)) if _adulto(_p(E, k)) and _p(E, k).get('lugar') == lid and not _p(E, k).get('jogador') and k not in c['alunos'] and k != c['prof']), None)
    fm = _fama(E, eu, -1); ef += fm + (_lembra(E, q, eu, 'um da escola dele quebrou a jura', -2) if q else [])
    _nota(E, f'Alguém que saiu da sua escola {estado.em(E, lid)} quebrou a jura da casa' + (f', e {_nm(E, q)} veio perguntar o que você vai fazer.' if q else ', e a praça fala nisso.') + _fama_diz(fm))
    return ef


def _turma_arma(E, c):
    """(a lei `nada`) os formados fazem arma para quem paga: havendo guerra, três lanças Comuns, com metal da loja de lá, para o lado de caixa mais cheio (na conta da guerra, valem 1)"""
    import reinos, itens, mercado, tabelas_lacos as TL
    if not reinos.vale(E): return
    import reinos_mesa as RM; F_ = RM.T.MUNDO_FORJA; lid = c['lid']; est = E['lugares'][lid].get('estoque') or {}
    if (est.get('metal:0') or 0) < F_['n'] * F_['metal']: return
    for W in RM.guerras(E):
        F = RM.Folha(E); L = []
        for l in ('def', 'atq'):
            q = RM._campeao(E, W, l)
            if q in E['gente'] and _vivo(E, q) and not _p(E, q).get('jogador'): cx = RM._caixa_do_lado(E, W, l, q); L.append((F.tem(cx), l, q, cx))
        if not L: continue
        tem, l, q, cx = max(L); its = [itens.item('arma', 0, familia='lança', dono=q) for _ in range(F_['n'])]
        if F.move(cx, lid, min(int(mercado.valor(its[0]) * TL.GUERRA_PAGA) * F_['n'], int(tem * RM.T.PAGA_METADE))) < 1: continue
        s0 = E['itens']['seq']; F.ef += [['estoque', lid, 'metal:0', 'soma', -F_['n'] * F_['metal']]] + [['item', 'nasce', it] for it in its]; A = RM._armas(E, F, W['fr'])
        for i in range(F_['n']): A[l][f'i{s0 + i + 1:04d}'] = [0, _dia(E)]
        F.poe(f"reinos/armas.{W['fr']}", dict((_oc(E).get('reinos/armas') or {}).get(W['fr']) or {}, **A)); F.quem = [q]
        F.aplica(f'os formados da escola {estado.em(E, lid)} entregam três lanças a {_nm(E, q)}, que pagou', onde=lid)
        _nota(E, f'Os formados da sua escola {estado.em(E, lid)} fizeram três lanças para quem pagou: {_nm(E, q)}, na guerra.'); return


def escola_preco(E, lid, it):
    """o fator que a escola põe no preço da peça Comum e Incomum da região dela (nunca abaixo de 0,85)"""
    if not G.vale(E) or not it or (it.get('cat') or 0) > 1: return 1.0
    eu = _eu(E); c = (_m(E, eu).get('escola') or {}).get('casa') if eu else None
    if not c: return 1.0
    import reinos
    if reinos.reino_de(E, lid) != reinos.reino_de(E, c['lid']): return 1.0
    return 1.0 - min(T.ESCOLA['teto'], T.ESCOLA['passo'] * (c.get('formados', 0) // T.ESCOLA['por_formados']))


# ---------- a economia: os ventos, o cuidado do ano ----------
def _ventos(E): return {k: v for k, v in (_oc(E).get('oficina/vento') or {}).items() if v.get('ate', 0) >= _dia(E)}


def vento_de(E, lid): return _ventos(E).get(lid)


def _ventos_nascem(E):
    import mercado, regiao
    d = _dia(E); desde = _oc(E).get('oficina/desde'); vivos = _ventos(E)
    if not isinstance(desde, int) or d < desde + 60 or len(vivos) >= T.NUM['ventos']: return []
    eu = _eu(E); aqui = _p(E, eu).get('lugar')
    lugares = [aqui] + [o for o, *_ in regiao.grafo(E).get(aqui, [])] + sorted(_sono_lugares(E))
    cand = []
    for lid in dict.fromkeys(lugares):
        if lid not in E['lugares'] or not mercado.tem_mercado(E, lid) or lid in vivos: continue
        est = E['lugares'][lid].get('estoque') or {}; o = None
        k = None
        if _guerra_perto(E, lid):      # com guerra ao lado, ou falta ferro na praça, ou o senhor vem buscá-lo
            k = _sorte(E, 'guerra', lid).choice(('fome_de_ferro', 'requisicao'))
        elif est.get('metal:0', 0) < mercado.alvo(E, lid, 'metal:0') / 2: k = 'fome_de_ferro'
        if not k and est.get('carvão', 0) < mercado.alvo(E, lid, 'carvão') / 2: k = 'carvao_caro'
        if not k and any(f.get('passo', 0) >= 3 and f.get('tipo') == 'ameaça' for f in ((E.get('mundo') or {}).get('frentes') or {}).values() if f.get('onde') == lid): k = 'sucata'
        if not k:
            fam = _moda(E)
            if fam: k, o = 'moda', fam
        if k: cand.append((lid, k, o))
    if not cand: return []
    import fila
    if not fila.vez(E, 'oficina_viva', miuda=True): return list(fila.espera_ef(E, 'oficina_viva', miuda=True))
    lid, k, o = _sorte(E, 'vento').choice(cand)
    todos = dict(vivos); todos[lid] = dict(k=k, dia=d, ate=d + T.NUM['vento_dias'], o=o)
    if estado.onde(E, eu) == lid: _nota(E, f'Na praça: {T.VENTOS[k][0]}.')
    if k == 'requisicao' and lid == _casa_de(E, eu): _nota(E, f'O senhor manda buscar metal: 1 em cada 10 do que você leva, e ao menos 1. {_requisicao_diz(E, eu, lid)} Quem não responde em uma semana entrega, e ninguém lhe fica devendo.')
    return [_poe('oficina/vento', todos)] + list(fila.marca_ef(E, 'oficina_viva', k, miuda=True)) + _passo_saiu(E, 'vento')


def _passo_saiu(E, k):
    f = getattr(__import__('oficina_viva'), 'passo_saiu', None); return list(f(E, k)) if f else []


def _leva_metal(E, eu, lid, vezes=1):
    """o que o senhor leva: 1 em cada 10 do metal dele (achado escondido, o dobro), do mais baixo para cima: (efeitos, frase)"""
    metais = sorted((k, q) for k, q in (_p(E, eu).get('carga') or {}).items() if k.startswith('metal:') and q)
    if not metais: return [], 'Não há metal para levarem: o homem do senhor vai embora de mãos vazias.'
    falta = vezes * max(1, sum(q for _, q in metais) // 10); ef = []; L = []
    for k, q in metais:
        n = min(falta, q); falta -= n
        if n: ef += [['pessoa', eu, 'carga.' + k, 'soma', -n], ['estoque', lid, k, 'soma', n]]; L.append(f'{n} de {estado.nome_bem(k)}')
    return ef, ' e '.join(L)


def _senhor_daqui(E, lid):
    """quem manda no lugar e assina o papel da requisição, ou None"""
    import quedas
    return quedas._senhor(E, lid)


def _requisicao_diz(E, eu, lid):
    """o que cada resposta à requisição custa e dá, antes de responder"""
    q = _senhor_daqui(E, lid); fm = _fama_diz(_fama(E, eu, 1), ' (fama {:+})')
    return ('`oficina_viva.py casa publica preco RESPOSTA`: entregar (levam o metal, e ' + (f'{_nm(E, q)} fica lhe devendo um favor: um degrau a menos no próximo pedido a essa pessoa' if q else 'não há aqui quem fique devendo por ele') +
            f'); esconder (1 em {round(1 / T.NUM_ACHA)} de acharem, e então levam o dobro); forjado ({T.NUM_FORJA} blocos pesados na bancada, levam o metal já batido, e o seu nome corre{fm}).')


def _requisicao_semana(E, eu):
    """calar entrega: passada uma semana sem resposta, o senhor leva"""
    lid = _casa_de(E, eu); v = (_oc(E).get('oficina/vento') or {}).get(lid); d = _dia(E)
    if not v or v.get('k') != 'requisicao' or v.get('resp'): return
    if not _O().em_casa(E, eu):      # o metal anda com ele: na casa não há o que levar (a arca, ninguém sabe dela), e quem está longe não responde
        novo = dict(v, espera=d) if v.get('ate', 0) >= d else dict(v, resp='passou')
        t = 'O homem do senhor veio buscar metal à sua casa, e o seu anda com você. Volta quando você voltar: terá então uma semana para responder.' if novo.get('espera') and not v.get('espera') else 'A requisição do senhor passou com você longe: ninguém levou nada.' if not novo.get('espera') or novo.get('resp') else ''
        if _ap(E, [_poe('oficina/vento', {**(_oc(E).get('oficina/vento') or {}), lid: novo})], '(segredo do Mestre) a requisição espera', onde=lid, quem=[eu]) and t: _nota(E, t)
        return
    if v.get('ate', 0) < d: return
    if v.get('espera'):      # ele voltou: a semana prometida conta de agora
        if _ap(E, [_poe('oficina/vento', {**(_oc(E).get('oficina/vento') or {}), lid: {**{k: y for k, y in v.items() if k != 'espera'}, 'dia': d}})], '(segredo do Mestre) a requisição volta a contar', onde=lid, quem=[eu]): _nota(E, 'O homem do senhor soube que você voltou: quer o metal, ou a sua resposta, em uma semana (`casa publica preco`).')
        return
    if d - v.get('dia', 0) < 7: return
    ef, t = _leva_metal(E, eu, lid); todos = dict(_oc(E).get('oficina/vento') or {}); todos[lid] = dict(v, resp='entregar')
    if _ap(E, ef + [_poe('oficina/vento', todos)], f'o senhor leva metal da casa de {_nm(E, eu)}', onde=lid, quem=[eu]):
        _nota(E, f'O senhor não esperou resposta e levou {t} da sua casa.' if ef else t)


def _moda(E):
    d = _dia(E); lam = _oc(E).get('lamina') or {}
    for iid, r in sorted(lam.items()):
        if isinstance(r, dict) and any(d - f.get('dia', -999) <= 28 for f in r.get('feitos') or []):
            it = E['itens']['itens'].get(iid)
            if it and it.get('familia'): return it['familia']
    return None


def c_vento(E, a):
    """casa publica preco [resposta] — ver o preço da praça, ou responder ao que ele pede"""
    eu = _ja_presente(E, 'responder ao preço da praça'); lid = _p(E, eu)['lugar']; v = vento_de(E, lid)
    if not v: _recusa('nada de estranho no preço daqui.')
    nome = T.VENTOS[v['k']][0]; L = T.RESPOSTAS_VENTO.get(v['k'])
    if not a: return f'Aqui: {nome}.' + (' Você já respondeu.' if L and v.get('resp') else f' {_requisicao_diz(E, eu, lid)}' if v['k'] == 'requisicao' else f' Você pode: {", ".join(f"{x} ({T.CUSTA_VENTO[x]})" for x in L)} (casa publica preco RESPOSTA).' if L else '')
    if not L or a[0] not in L or len(a) != 1: _recusa(('as respostas: ' + ', '.join(L) + '.') if L else 'aqui não há o que responder: é o preço.')
    if v.get('resp'): _recusa('você já respondeu a este.')
    r = a[0]; todos = dict(_ventos(E)); todos[lid] = dict(v, resp=r); ef = [_poe('oficina/vento', todos)]; txt = ''
    aqui = sorted(k for k, q in E['gente'].items() if _adulto(q) and q.get('lugar') == lid and k != eu)[:10]
    if v['k'] == 'fome_de_ferro':
        if r == 'segurar':
            todos[lid]['ate_seg'] = _dia(E) + T.NUM['segura']
            for k in aqui: ef += _lembra(E, k, eu, 'segurou o preço na falta', 2)
            ef += viu_ef(E, 'da', ef)
            import marca_viva; ef += marca_viva.dizer_ef(E, lid, 'da_gente', 3, ja=ef)      # quem segura o preço na falta é dos nossos
            txt = f'Você segura o preço velho por {T.NUM["segura"]} dias. A praça lembra.'
        elif r == 'subir':
            for k in aqui: ef += _lembra(E, k, eu, 'subiu o preço na falta', -2)
            ef += viu_ef(E, 'cobra', ef)
            txt = 'Você sobe mais 15%. O lugar vai lembrar disso em toda paz.'
        else: txt = 'Você acompanha o preço dos outros.'
    else:
        leva, t = _leva_metal(E, eu, lid)
        if not leva: txt = t
        elif r == 'esconder':
            if _sorte(E, 'esconde').random() >= T.NUM_ACHA: txt = 'O metal vai para baixo da terra, e não o acham.'
            else: leva, t = _leva_metal(E, eu, lid, 2); ef += leva; txt = f'Acharam o que estava escondido, e levam o dobro: {t}.'
        elif r == 'forjado':
            import oficio
            if oficio.banca_dele(E, eu, lid) is None: _recusa('não há bancada aqui para bater o metal.')
            estado.aplica(E, 'servico', ef, onde=lid, quem=[eu], texto=f'{_nm(E, eu)}: {nome}, {r}'); fm = []      # respondido: a semana não vence no meio dos blocos
            sai, entra = [f for f in leva if f[0] == 'pessoa'], [f for f in leva if f[0] != 'pessoa']

            def mais(i):      # o metal separa-se no primeiro bloco (a semana no meio não o gasta), e chega ao senhor no último
                if i == T.NUM_FORJA - 1: fm.extend(_fama(E, eu, 1))
                return (sai if i == 0 else []) + (entra + fm if i == T.NUM_FORJA - 1 else [])
            n, pq = _O().anda(E, eu, T.NUM_FORJA, 'servico', mais, esforco='pesado', para=False, texto=f'{_nm(E, eu)} bate o metal do senhor')
            if n < T.NUM_FORJA and n: _ap(E, [f[:4] + [-f[4]] for f in sai], 'o metal separado volta à carga', quem=[eu])
            return f'Você entrega já batido: {t} ({T.NUM_FORJA} blocos pesados), e o seu nome vai com ele.{_fama_diz(fm)}' if n >= T.NUM_FORJA else f'Parou no meio: {str(pq).rstrip(".")}. Nada foi entregue.'
        else:
            q = _senhor_daqui(E, lid); ef += leva; txt = f'O senhor leva {t}' + (f', e {_nm(E, q)} assina: deve-lhe um favor (um degrau a menos no próximo pedido a essa pessoa).' if q else '.')
            if q: ef.append(_marca(eu, 'favor', {**(_m(E, eu).get('favor') or {}), q: _dia(E)}))
    estado.aplica(E, 'servico', ef, onde=lid, quem=[eu], texto=f'{_nm(E, eu)}: {nome}, {r}')
    return txt


def _fator_vento(E, lid, bem):
    """o fator do vento (ou de quem cobra, na guerra) sobre este bem aqui; 1.0 sem nada"""
    v = vento_de(E, lid); f = 1.0
    if v:
        _, alvo, x = T.VENTOS[v['k']]
        if alvo and (bem == alvo or alvo == 'metal' and bem.startswith('metal')): f = x
    c = _oc(E).get(f'oficina/caro/{lid}')
    if c and c.get('ate', 0) >= _dia(E) and bem.startswith('metal') and abs(1.1 - 1) > abs(f - 1): f = 1.1
    return f


def _balanca(E, lid): return (_oc(E).get(f'oficina/publica/{lid}') or {}).get('k') == 'balanca'


@G.em('materia.preco', ordem=90)
def _preco(preco, E, lid, bem):
    """o vento e a balança: valem o fator mais longe de 1 (nunca os dois), sempre entre 0,6 e 1,8 contando o da praça"""
    if not G.vale(E): return None
    v = _fator_vento(E, lid, bem); bal = _balanca(E, lid)
    if not preco or (v == 1.0 and not bal): return None
    import mercado, reinos
    base = mercado.C.base(bem)
    if not base: return None
    f = reinos.fator_de(E, lid, bem)
    if v != 1.0:
        x = v if abs(v - 1) > abs(f - 1) else f
        preco = preco / f * min(T.NUM['vento'][1], max(T.NUM['vento'][0], x))
    if bal: preco = min(1.7 * base, max(.6 * base, preco))
    return preco


def vento_peca(E, lid, it):
    """o fator do vento no preço de uma peça (o dono do ponto peca.preco é a marca, que pergunta aqui)"""
    if not G.vale(E) or not it: return 1.0
    v = vento_de(E, lid); eu = _eu(E)
    if not v: return 1.0
    k = v['k']; arma = it.get('tipo') == 'arma'; f = 1.0
    if k == 'fome_de_ferro' and arma:
        f = 1.15
        if it.get('feito_por') == eu and v.get('resp') == 'segurar' and v.get('ate_seg', 0) >= _dia(E): f = 1.0
        elif it.get('feito_por') == eu and v.get('resp') == 'subir': f = 1.3
    if k == 'sucata' and arma and (it.get('cat') or 0) == 0: f = .8
    if k == 'moda' and it.get('familia') == v.get('o'): f = 1.15 if _dia(E) - v['dia'] < 28 else .85
    return f


def sem_cuidado(E, iid):
    """a peça alta que passou da época sem cuidado. Só vale quando há quem leve a falta à luta (a área dos materiais): sem ela, calada"""
    if not G.vale(E) or not getattr(estado.da_etapa('materiais'), 'vista', None): return False
    return _atraso(E, iid) > 0


def _nasceu(E, it):
    h = (it.get('historia') or [''])[0]
    if h.startswith('Dia '):
        n = h[4:].split(':')[0]
        if n.isdigit(): return int(n)
    return None


def _atraso(E, iid):
    """os dias além do prazo de cuidado (<= 0: em dia; -999: a peça não pede)"""
    it = E['itens']['itens'].get(iid)
    if not it or (it.get('cat') or 0) < 3 or not _vivo(E, it.get('dono')): return -999
    base = _oc(E).get('oficina/item0')
    if not isinstance(base, int) or not iid[1:].isdigit() or int(iid[1:]) <= base: return -999
    import essencias
    if not essencias.da_peca(it): return -999
    ref = max(_nasceu(E, it) or _oc(E).get('oficina/desde') or 0, (_oc(E).get(f'peca/{iid}') or {}).get('cuidado') or 0)
    return _dia(E) - ref - T.NUM['cuidado']


def _materia_cuidado(E, it):
    """o bem que o cuidado gasta: a matéria de nome da peça, na categoria dela (a tabela da área dos materiais), ou a matéria principal dela, Rara (o arco é madeira)"""
    import oficio
    nome = it.get('materia_de'); q = __import__('tabelas_materiais').MATERIAL.get(nome); return f"{nome}:{q['cat']}" if q else oficio._materia_conserto(it) or 'metal:2'


def c_cuida(E, a):
    """casa cuida IID (a peça) | casa cuida fogo (o Fogo Novo deste ano)"""
    eu = _ja_presente(E, 'cuidar'); p = _p(E, eu); d = _dia(E)
    if a == ['fogo']:
        ano_ = (d - 1) // M.ANO + 1
        if not _casa_de(E, eu): _recusa('o Fogo Novo faz-se à porta da sua casa.')
        estado.aplica(E, 'servico', [_marca(eu, 'fogo_novo', ano_)], quem=[eu], texto=f'{p["nome"]} promete o Fogo Novo')
        return f'No primeiro dia do inverno, você põe a mesa do Fogo Novo ({T.NUM["fogo_novo"]} de prata, se os tiver então e estiver em casa).'
    if len(a) != 1: _recusa('use: casa cuida PEÇA (ou casa cuida fogo).')
    iid = a[0]; it = E['itens']['itens'].get(iid)
    if (t := _O().fora_da_mao(E, eu, iid)): _recusa(t + '.')
    if not it or not it.get('dono') or it['dono'] != eu and not _junto(E, eu, it['dono']): _recusa('a peça tem de estar na sua mão, ou na de quem está aqui.')
    if _atraso(E, iid) == -999 or not getattr(estado.da_etapa('materiais'), 'vista', None): _recusa('essa peça não pede cuidado.')
    mat = _materia_cuidado(E, it); blocos = it['cat']
    if (p.get('carga') or {}).get(mat, 0) < 1: _recusa(f'o cuidado pede 1 de {estado.nome_bem(mat)}.')
    def vale(): d_ = (E['itens']['itens'].get(iid) or {}).get('dono'); return None if d_ and (d_ == eu or _junto(E, eu, d_)) else 'a peça já não está aqui'
    ja = min(blocos, (_oc(E).get(f'peca/{iid}') or {}).get('meio_cuidado') or 0)
    n, pq = _O().anda(E, eu, blocos - ja, 'servico', lambda i: [_poe(f'peca/{iid}.meio_cuidado', ja + i + 1)], vale, esforco='leve', texto=f'{p["nome"]} cuida de {it["nome"]}') if ja < blocos else (0, None)
    p = _p(E, eu); it = E['itens']['itens'].get(iid); dono = (it or {}).get('dono')
    if ja + n < blocos: return _faltam(f'O cuidado de {it["nome"]}', ja + n, blocos, pq, f'cuida {iid}') + ' A matéria só se gasta no fim.'
    if not _vivo(E, eu) or not dono or dono != eu and not _junto(E, eu, dono) or (p.get('carga') or {}).get(mat, 0) < 1: return f'O serviço está feito, e falta a peça à mão ou 1 de {estado.nome_bem(mat)}: com os dois, `oficina_viva.py casa cuida {iid}` fecha.'
    ef = [['pessoa', eu, 'carga.' + mat, 'soma', -1], _poe(f'peca/{iid}.cuidado', _dia(E)), _poe(f'peca/{iid}.meio_cuidado', None)]; L = []
    if dono != eu:
        import mercado
        q = max(1, int(mercado.C.base(mat) * .1)) if mercado.C.base(mat) else 1
        q = min(q, _p(E, dono)['moedas'])
        if q: ef += [['pessoa', dono, 'moedas', 'soma', -q], ['pessoa', eu, 'moedas', 'soma', q]]; L.append(f'{_nm(E, dono)} paga {q} de prata.')
    estado.aplica(E, 'servico', ef, quem=[eu], texto=f'{p["nome"]} cuida de {it["nome"]}')
    return f'{_mai(it["nome"])} volta a falar; o próximo cuidado, em {T.NUM["cuidado"]} dias.' + (' ' + ' '.join(L) if L else '')


# ---------- o legado em vida: o testamento, o livro, a arca ----------
def c_testa(E, a):
    """casa testa oficina|livro|martelo PID — deixar, em vida, a quem"""
    eu = _ja_presente(E, 'fazer testamento'); p = _p(E, eu)
    if len(a) != 2 or a[0] not in T.TESTA: _recusa('use: casa testa oficina|livro|martelo QUEM.')
    pid = next((k for k in E['gente'] if (k == a[1] or _nm(E, k).lower() == a[1].lower()) and _vivo(E, k) and k != eu), None)
    if not pid: _recusa('não há essa pessoa, viva.')
    test = next((k for k, q in sorted(E['gente'].items()) if k not in (eu, pid) and _adulto(q) and _junto(E, eu, k)), None)
    if not test: _recusa('falta uma testemunha viva aqui.')
    reg = dict(pid=pid)
    if a[0] == 'martelo':
        import oficio
        m = oficio.ferramentas(E, eu, 'forja').get('martelo')
        if not m: _recusa('você não tem um martelo de forja para deixar.')
        reg['iid'] = m[0]
    import ato
    n, pq = ato.passa(E, eu, 1, 'servico', texto=f'{p["nome"]} deixa {T.TESTA[a[0]]} a {_nm(E, pid)}', com=())
    if n < 1: return f'Não deu tempo ({pq}).'
    t = dict(_m(E, eu).get('testa') or {}); t[a[0]] = reg
    estado.aplica(E, 'servico', [_marca(eu, 'testa', t)], quem=[eu, pid, test], texto=f'{p["nome"]} deixa {T.TESTA[a[0]]} a {_nm(E, pid)}, com {_nm(E, test)} por testemunha')
    return f'Está dito, e {_nm(E, test)} ouviu: {T.TESTA[a[0]]} é de {_nm(E, pid)} quando você morrer.'


def c_escreve(E, a):
    """casa escreve — 1 bloco, 4 páginas do caderno no livro"""
    eu = _ja_presente(E, 'escrever no livro'); p = _p(E, eu); cad = _m(E, eu).get('caderno') or {}; livro = list(_m(E, eu).get('livro') or [])
    if a: _recusa('use: casa escreve.')
    novas = [k for k in sorted(cad, key=lambda k: ((cad[k] or {}).get('d', 0), k)) if cad[k] and k not in livro][:T.NUM['paginas']]
    if not novas: _recusa('não há página nova para escrever.')
    import ato
    n, pq = ato.passa(E, eu, 1, 'estudar', texto=f'{p["nome"]} escreve no livro')
    if n < 1: return f'Não deu tempo ({pq}).'
    estado.aplica(E, 'estudar', [_marca(eu, 'livro', livro + novas)], quem=[eu], texto=f'{p["nome"]} escreve {len(novas)} páginas no livro')
    resto = sum(1 for k in cad if cad[k] and k not in livro + novas)
    return f'{estado.tantos(len(novas), "página")} no livro ({len(livro) + len(novas)} ao todo).' + (f' {"Falta" if resto == 1 else "Faltam"} {resto}.' if resto else ' Está tudo escrito.')


def c_conta(E, a):
    """casa conta QUEM (onde está a arca) | casa conta guarda N | casa conta tira N"""
    eu = _ja_presente(E, 'mexer na arca'); p = _p(E, eu); arca = _O().so_o_que_la_esta(E, _m(E, eu).get('arca') or {'prata': 0, 'sabem': []})
    lid = _casa_de(E, eu)
    if len(a) == 2 and a[0] in ('guarda', 'tira'):
        if not a[1].isdigit() or int(a[1]) < 1: _recusa('diga quanta prata, de 1 em diante.')
        n = int(a[1]); O = _O(); teto = O.T.ARCA['prata']
        if a[0] == 'guarda':
            O._pode_na_casa(E, eu, 'mexer na arca'); arca = O.arca_guardar(E, eu, lid); dono, cava = eu, False
            if p['moedas'] < n: _recusa(f'você tem {p["moedas"]} de prata.')
            if arca.get('prata', 0) + n > teto: _recusa(f'a arca leva até {teto} de prata, e tem {arca.get("prata", 0)}.')
        else:
            dono, arca, cava = O.arca_tirar(E, eu)
            if arca.get('prata', 0) < n: _recusa(f'a arca tem {arca.get("prata", 0)} de prata.')
        s = 1 if a[0] == 'guarda' else -1; arca['prata'] = arca.get('prata', 0) + s * n
        O.arca_mexe(E, eu, dono, arca, [['pessoa', eu, 'moedas', 'soma', -s * n]], cava, f'{p["nome"]} mexe na arca')
        return f'Você {"guarda" if s > 0 else "tira"} {n} de prata. A arca tem {arca["prata"]} de prata.' + (' Custou 1 bloco de cava.' if cava else '') + ('' if arca.get('sabem') or not O._arca_cheia(arca) else ' Só você sabe onde ela está: se você morrer sem contar, fica no chão.')
    if len(a) != 1: _recusa('use: casa conta QUEM | casa conta guarda N | casa conta tira N.')
    pid = next((k for k in E['gente'] if (k == a[0] or _nm(E, k).lower() == a[0].lower()) and k != eu and _junto(E, eu, k)), None)
    if not pid: _recusa('quem vai saber tem de estar aqui com você.')
    if not arca.get('lid') or not _O()._arca_cheia(arca): _recusa('não há nada enterrado: casa conta guarda N.')
    if pid in (arca.get('sabem') or []): _recusa(f'{_nm(E, pid)} já sabe.')
    arca['sabem'] = (arca.get('sabem') or []) + [pid]
    estado.aplica(E, 'servico', [_marca(eu, 'arca', arca)], onde=p['lugar'], quem=[eu, pid], texto=f'{p["nome"]} conta a {_nm(E, pid)} um segredo')
    return f'{_nm(E, pid)} agora sabe onde está a arca.'


# ---------- o que o mundo lembra ----------
def ditado(E, pid):
    """(chave, a frase) que se diz desta pessoa: o do morto de quem ela é herdeira; senão o dela, se já tem conduta"""
    if not G.vale(E) or pid not in E['gente']: return None
    h = _m(E, pid).get('de_legado')
    if h:
        k = ((_oc(E).get('legado') or {}).get(h) or {}).get('ditado')
    else: k = _oc(E).get(f'oficina/acima/{pid}') or conduta(E, pid)
    if k in T.ACIMA: return k, T.ACIMA[k][0]
    if k in T.ATOS: return k, T.ATOS[k][1]
    return None


@G.em('fala.conta')
def _fala(E, pid, ouvinte, degrau, jeito):
    if not G.vale(E) or not ouvinte or not _m(E, pid).get('de_legado'): return None
    d = ditado(E, pid); q = _p(E, ouvinte)
    if not d or q.get('casa') and q.get('casa') == _p(E, pid).get('casa'): return None
    k = d[0]; bem, mal = (T.ACIMA[k][1], T.ACIMA[k][2]) if k in T.ACIMA else (T.ATOS[k][2], T.ATOS[k][3])
    if q.get('papel') in bem: return [(2, f'do sangue de quem "{d[1]}"')]
    if q.get('papel') in mal: return [(-2, f'do sangue de quem "{d[1]}"')]
    return None


def morreu(E, pid):
    """a morte de quem tinha nome: o que o personagem deixa (o `legado`), e o aprendiz que se foi"""
    if not G.vale(E) or pid not in E['gente']: return []
    p = _p(E, pid)
    eu = _eu(E)
    if eu and eu != pid and linha(E, pid):
        ef = list(_O().sai_ef(E, pid))
        for k, t in (p.get('lacos') or {}).items():
            if t in ('pai', 'mãe') and _vivo(E, k): ef += _lembra(E, k, eu, 'ensinava o meu filho quando ele morreu', -2)
        _ap(E, ef, f'{p["nome"]} não volta à oficina', quem=[eu, pid])
        return [f'{p["nome"]}, seu aprendiz, morreu.'] if estado.onde(E, eu) == p.get('lugar') else []
    if not p.get('jogador'): return []
    L = dict(_oc(E).get('legado') or {})
    if pid in L: return []
    obras = sorted((it for it in E['itens']['itens'].values() if it.get('feito_por') == pid), key=lambda it: -it.get('cat', 0))[:4]
    lam = _oc(E).get('lamina') or {}; esc = p.get('marca', {}).get('escola') or {}
    linhas = [f'fez {it["nome"]}' for it in obras[:3]]
    fora = [f['pid'] for f in esc.get('fora') or [] if f.get('como') != 'calado']
    linhas += [f'{_nm(E, k)} abriu porta' for k in fora[:2]]
    pubs = [k.split('/')[-1] for k, v in _oc(E).items() if k.startswith('oficina/publica/') and isinstance(v, dict) and v.get('de') == pid]
    linhas += [f'levantou {T.PUBLICA[_oc(E)[f"oficina/publica/{x}"]["k"]][0]} em {E["lugares"][x]["nome"]}' for x in pubs[:2] if x in E['lugares']]
    if esc.get('casa'): linhas.append(f'abriu uma escola em {E["lugares"][esc["casa"]["lid"]]["nome"]}')
    feitos = sorted((f for it in obras for f in (lam.get(it.get('id') or '') or {}).get('feitos') or []), key=lambda f: -f.get('dia', 0))
    d = _oc(E).get(f'oficina/acima/{pid}') or conduta(E, pid)
    L[pid] = dict(nome=p['nome'], ano=(_dia(E) - 1) // M.ANO + 1, linhas=linhas[:8], ditado=d, fora=fora[:6], obras=pubs[:4])
    _ap(E, [_poe('legado', L)], f'o que se guarda de {p["nome"]}', quem=[pid])
    return []


def morto_perde(E, pid):
    """o que se levantava em nome do morto, e ninguém acaba por ele: a obra pública e a escola, abertas ou por abrir"""
    m = _m(E, pid); o = m.get('obra_publica'); x = m.get('escola') or {}; e = x.get('obra'); c = x.get('casa'); L = []
    if o: L.append(f'{_mai(T.PUBLICA[o["k"]][0])} {estado.em(E, o["lid"])} fica por acabar: perdem-se {o["pagou"]} de prata, {", ".join(f"{n} {estado.nome_bem(b)}" for b, n in T.PUBLICA[o["k"]][2].items())} e {estado.tantos(o["feitos"], "bloco")} de trabalho.')
    if e: L.append(f'A escola {estado.em(E, e["lid"])} não abre: {_escola_perde(e)}.')
    if c: L.append(f'A escola {estado.em(E, c["lid"])} fecha com a morte de quem a fundou.')
    return L


def _herdeiro_de(E, morto, h, coisa, lei):
    """quem fica com a coisa: o testamento (se vivo), senão a lei da terra"""
    t = (_m(E, morto).get('testa') or {}).get(coisa)
    if t and _vivo(E, t['pid']): return t['pid']
    if lei == 'mao':
        L = [f['pid'] for f in (_m(E, morto).get('escola') or {}).get('fora') or [] if _vivo(E, f['pid'])]
        if L: return max(L, key=lambda k: (_mao(_p(E, k)), k))
    if lei == 'presente':
        lid = (_p(E, morto).get('morte') or {}).get('onde') or _p(E, morto).get('lugar')
        L = sorted(k for k, q in E['gente'].items() if _adulto(q) and q.get('lugar') == lid and k != morto)
        if L: return L[0]
    return h


def fica_com(E, pid, morto):
    """o aprendiz do morto fica com quem herda a casa? Só se o sonho era ficar, ou se gostava dele"""
    import gente
    a = next((a for a in (_m(E, morto).get('escola') or {}).get('L') or [] if a['pid'] == pid), {}); q = gente.afeto(E, pid, morto)
    return a.get('sonho') == 'ficar' or ((q[0] if isinstance(q, tuple) else q) or 0) >= 40


@G.em('heranca', ordem=70)
def _heranca(E, morto, h):
    """SÓ EFEITOS (o evento é o da herança): o testamento ou a lei da terra, o livro, o martelo, a arca, a gente da casa, a última obra"""
    if not G.vale(E): return []
    import reinos, caderno, gente
    pm = _p(E, morto); mm = pm.get('marca') or {}; d = _dia(E); ef = [_marca(h, 'de_legado', morto), _poe('oficina/herda', dict(de=morto, para=h))]
    lei = T.LEI_DA_TERRA.get(reinos.reino_de(E, pm.get('lugar')), 'parente')
    dono_livro = _herdeiro_de(E, morto, h, 'livro', lei)
    cad = mm.get('caderno') or {}
    for k in mm.get('livro') or []:
        x = cad.get(k)
        if x and _vivo(E, dono_livro): ef += caderno.aprende(E, dono_livro, k, x.get('t', ''))
    t = (mm.get('testa') or {}).get('martelo')
    if t:
        it = E['itens']['itens'].get(t.get('iid'))
        if it and _vivo(E, t['pid']) and not _O().em_arca(E, t['iid']) and (not it.get('dono') or it['dono'] == morto or it.get('corpo') == morto):
            ef += [['item', t['iid'], 'dono', 'poe', t['pid']], _marca(t['pid'], 'martelo_herdado', dict(iid=t['iid'], de=morto))]
    # o testamento tudo a um: os esquecidos lembram
    ts = [v['pid'] for v in (mm.get('testa') or {}).values()]
    if len(ts) == 3 and len(set(ts)) == 1:
        for k, t in (pm.get('lacos') or {}).items():
            if t in ('irmão', 'cônjuge', 'aprendiz') and k != ts[0] and _vivo(E, k): ef += gente.lembra(E, k, ts[0], f'{pm["nome"]} deixou tudo a um só', -3)
    arca = _O().so_o_que_la_esta(E, mm.get('arca') or {})      # o que já passou de mão em vida não volta: só se herda o que ainda está enterrado, e enterrado fica até quem sabe o tirar
    if (arca.get('prata') or arca.get('pecas') or arca.get('bens')) and h in (arca.get('sabem') or []):
        velha = _m(E, h).get('arca') or {}
        if not _O()._arca_cheia(velha):                    # a arca fica onde está, e passa a ser dele; se ele já tem a sua com coisa dentro, a do morto fica no registro do morto (oficina_viva.arcas_dele acha as duas)
            ef += [_marca(h, 'arca', dict(copy.deepcopy(arca), sabem=[])), _marca(morto, 'arca', None)]
        ef += caderno.aprende(E, h, f'lugar/{arca.get("lid")}@arca', f'{pm["nome"]} deixou uma arca enterrada')
    obra = next((o for o in (E['itens'].get('obras') or {}).values() if o.get('quem') == morto), None)
    if obra: ef.append(_marca(h, 'ultima_obra', dict(tipo=(obra.get('peca') or {}).get('tipo') or obra.get('tipo'), cat=obra.get('cat', 0), de=morto, ate=d + 182)))
    jeito = (mm.get('escola') or {}).get('jeito')
    if _oc(E).get(f'oficina/linha/{morto}') or jeito: ef.append(_poe(f'oficina/linha/{h}', _oc(E).get(f'oficina/linha/{morto}') or jeito))
    for t in morto_perde(E, morto): _nota(E, t)
    # a gente da casa: cada um decide, e a casa que o herdeiro recebe diz quantos cabem
    L = [copy.deepcopy(a) for a in (mm.get('escola') or {}).get('L') or [] if _vivo(E, a['pid']) and a['pid'] != h]
    _, _, sentam, _ = _O().herda_casa(E, morto, h); dela = _esc(E, h); ficam = [a for a in L if a['pid'] in sentam]
    fora = [*copy.deepcopy((mm.get('escola') or {}).get('fora') or []), *dela['fora']]
    for a in L:
        if a not in ficam:
            fora.append(_linha_fora(E, a))
            if (t := leva_diz(E, a)): _nota(E, t)
    if ficam:
        m_ = max(ficam, key=lambda a: (_pratica(_p(E, a['pid'])), a['pid']))
        if _mao(_p(E, m_['pid'])) >= 4: m_['mede'] = d + 28
    if L or fora:
        ef.append(_marca(h, 'escola', dict(L=dela['L'] + ficam, fora=fora[-12:])))
        for a in ficam: ef += [['pessoa', a['pid'], f'lacos.{h}', 'poe', 'mestre'], ['pessoa', h, f'lacos.{a["pid"]}', 'poe', 'aprendiz']]
    return ef


def soma_obra(E, pid, o):
    """[(parte, nome, n)] que o legado põe na obra de pid: o martelo herdado (a primeira obra) e a última obra do morto"""
    if not G.vale(E): return []
    m = _m(E, pid); L = []
    mh = m.get('martelo_herdado')
    if mh and not mh.get('usado') and (E['itens']['itens'].get(mh.get('iid')) or {}).get('dono') == pid: L.append(('tecnica', f'o martelo de {_nm(E, mh["de"])}', 5))
    u = m.get('ultima_obra')
    if u and u.get('ate', 0) >= _dia(E) and u.get('tipo') == ((o.get('peca') or {}).get('tipo') or o.get('tipo')) and u.get('cat') == o.get('cat'): L.append(('processo', f'a última obra de {_nm(E, u["de"])}', 5))
    return L


@G.em('obra.fechou')
def _fechou(E, pid, iid, o):
    if not G.vale(E) or pid != _meu(E): return None
    ef = []; L = []; m = _m(E, pid); fim = o.get('fim'); d = _dia(E)
    mh = m.get('martelo_herdado')
    if mh and not mh.get('usado'): ef.append(_marca(pid, 'martelo_herdado', dict(mh, usado=d))); L.append(f'O martelo de {_nm(E, mh["de"])} bateu a primeira obra: agora é ferramenta.')
    u = m.get('ultima_obra')
    if u and u.get('ate', 0) >= d and u.get('tipo') == ((o.get('peca') or {}).get('tipo') or o.get('tipo')) and u.get('cat') == o.get('cat'): ef.append(_marca(pid, 'ultima_obra', None))
    chave = [(o.get('peca') or {}).get('tipo') or o.get('tipo'), o.get('cat')]
    if fim == 'perdeu': ef.append(_marca(pid, 'obra_perdida', dict(t=chave, dia=d)))
    perdida = m.get('obra_perdida')
    if fim == 'acertou' and perdida and list(perdida.get('t') or []) == chave and d - perdida['dia'] <= 28: ef += [_marca(pid, 'obra_perdida', None)] + viu_ef(E, 'refaz', ef)
    if ef: _ap(E, ef, 'o que ficou na casa', onde=_p(E, pid).get('lugar'), quem=[pid])
    return L


@G.em('peca.vendida')
def _vendida(E, pid, iid, lid):
    if not G.vale(E) or pid != _meu(E): return None
    it = E['itens']['itens'].get(iid)
    if it and it.get('feito_por') == pid and not estado.sinal(E, it): _ap(E, viu_ef(E, 'cala'), 'vendida sem sinal', onde=lid, quem=[pid])
    return None


@G.em('luta.depois')
def _depois(E, S):
    if not G.vale(E): return None
    eu = _meu(E)
    if not eu: return None
    L = S.get('L') or []
    meu = next((f for f in L if f.get('id') == eu), None)
    if not meu or meu.get('estado') == 'morto': return None
    if any(f.get('estado') == 'morto' and f.get('lado') != meu.get('lado') and f.get('id') in E['gente'] for f in L): _ap(E, viu_ef(E, 'mata'), 'o que se viu numa luta', quem=[eu])
    return None


@G.em('frente.contra')
def _frente(E, fid, f):
    if not G.vale(E): return 0
    lid = f.get('onde'); v = _oc(E).get(f'oficina/publica/{lid}') or {}; s = 0
    if v.get('k') == 'poco' and (f.get('tipo') == 'falta' or any(x in str(f.get('molde')) for x in ('seca', 'fome'))): s += 2
    if (f.get('molde') == 'guerra' or 'guerra' in str(f.get('tipo'))):
        for k, x in _oc(E).items():
            if k.startswith('oficina/publica/') and isinstance(x, dict) and x.get('estrada') in E['lugares'] and lid in E['lugares'][x['estrada']].get('ponta', []): s -= 1; break
    return s


@G.em('gente.ver')
def _ver(E, pid):
    if not G.vale(E): return None
    a = linha(E, pid)
    if not a: return None
    return [f'aprendiz dele: sonho {a["sonho"]}, lições {", ".join(a["licoes"]) or "nenhuma"}, perto {a.get("perto", 0)}, o dia {round(100 * chance_dia(E, a))}% por semana']


# ---------- a entrada e a tela ----------
def entrada(E):
    """só mundo.oculto: a peça mais alta que já existia (dali para trás nada pede cuidado) e o que se guarda dos dois de antes"""
    n = E['itens'].get('seq') or 0
    ef = [_poe('oficina/item0', n)]
    dit = _casa_quer(E).get('ditado') or {}
    L = dict(_oc(E).get('legado') or {})
    for k, v in sorted(dit.items()):
        p = E['gente'].get(k)
        if not p or p.get('estado') == 'vivo' or k in L or v not in T.ATOS: continue
        obras = sorted((it for it in E['itens']['itens'].values() if it.get('feito_por') == k), key=lambda it: -it.get('cat', 0))[:3]
        L[k] = dict(nome=p['nome'], ano=(p.get('morte') or {}).get('dia', 0) // M.ANO + 1, linhas=[f'fez {it["nome"]}' for it in obras], ditado=v, fora=[], obras=[])
    if L: ef.append(_poe('legado', L))
    return ef


def linhas_mesa(E):
    """no máximo duas, só com coisa aberta: a porta que espera, o cuidado perto, o vento que pede"""
    eu = _meu(E)
    if not G.vale(E) or not eu: return []
    L = []; d = _dia(E); lid = _casa_de(E, eu)
    for a in em_casa(E):
        if a.get('pronto'): L.append(f'{_nm(E, a["pid"])}: {T.PANO}.')
    o = _m(E, eu).get('obra_publica')
    if o: L.append(f'{_mai(T.PUBLICA[o["k"]][0])} em obra {estado.em(E, o["lid"])}: {o["feitos"]} de {T.PUBLICA[o["k"]][3]} blocos (`oficina_viva.py casa publica`)')
    x = (_m(E, eu).get('escola') or {}).get('obra')
    if x: L.append(f'A escola em obra {estado.em(E, x["lid"])}: {x["feitos"]} de {T.ESCOLA["blocos"]} blocos (`oficina_viva.py casa escola`)')
    v = vento_de(E, _p(E, eu).get('lugar'))
    if v and v['k'] in T.RESPOSTAS_VENTO and not v.get('resp'): L.append(f'{_mai(T.VENTOS[v["k"]][0])} (`oficina_viva.py casa publica preco`)')
    if getattr(estado.da_etapa('materiais'), 'vista', None):
        for iid, it in E['itens']['itens'].items():
            if it.get('dono') == eu and (it.get('cat') or 0) >= 3:
                at = _atraso(E, iid)
                if at > 0: L.append(f'{_mai(it["nome"])} emudeceu por falta de cuidado (`oficina_viva.py casa cuida {iid}`)'); break
                if -T.NUM['aviso'] <= at <= 0: L.append(f'{_mai(it["nome"])} pede cuidado em {1 - at} dias (`oficina_viva.py casa cuida {iid}`)'); break
    return L[:2]


def linhas_licao(E):
    """o que está por acabar com cada aprendiz (os blocos guardados), e o que ainda cabe ensinar"""
    if not G.vale(E) or not _meu(E): return []
    L = []; tot = T.NUM['licao']
    for a in em_casa(E):
        n = _nm(E, a['pid']); meia = a.get('meia') or {}
        for k, q in meia.items(): L.append(f'Com {n}, por acabar: {T.LICOES[k][0]}, {q} de {tot} blocos (`oficina_viva.py casa licao {a["pid"]} {k}`).')
        if a.get('obra') is not None: L.append(f'Com {n}, por acabar: a peça de quem morreu, {a["obra"]} de {T.NUM["obra"]} blocos (`oficina_viva.py casa licao {a["pid"]} obra`).')
        cabe = T.NUM['max_licoes'] - len(a['licoes']) - len(meia)
        if cabe > 0 and not a.get('amargo') and not meia: L.append(f'A {n} cabe ensinar: {estado.tantos(cabe, "lição", "lições")}, {tot} blocos pesados dos dois cada (`oficina_viva.py casa licao` diz quais).')
    return L


def linhas_voce(E):
    eu = _meu(E)
    if not G.vale(E) or not eu: return []
    L = []
    for a in em_casa(E):
        s = a['sonho'] if a.get('visto', 0) >= T.SINAL_VIU else '?'
        nome = {'passar': 'passar de você', 'porta': 'ter a própria porta', 'obra': 'refazer uma obra', 'nao_quer': 'não queria estar aqui', 'ferro_de_matar': 'ferro de matar', 'nome_limpo': 'limpar um nome', 'ficar': 'ficar', 'arado': 'ferro que não fere'}.get(s, '?')
        L.append(f'aprendiz {_nm(E, a["pid"])}: {T.LICOES and ", ".join(T.LICOES[k][0] for k in a["licoes"]) or "sem lição ainda"}; o que quer: {nome}')
    L += linhas_licao(E)
    fora = [f for f in _esc(E, eu)['fora'] if f.get('como') != 'calado' and _vivo(E, f['pid'])]
    for f in fora[:3]: L.append(f'{_nm(E, f["pid"])} tem porta {estado.em(E, f["lid"]) if f.get("lid") in E["lugares"] else ""}')
    dit = ditado(E, eu)
    if dit and _m(E, eu).get('de_legado'): L.append(f'do sangue de quem "{dit[1]}"')
    return L


def linhas_mestre(E):
    if not G.vale(E): return []
    eu = _meu(E)
    if not eu: return []
    L = [f'{_nm(E, a["pid"])}: sonho {a["sonho"]}, perto {a.get("perto", 0)}, dia {round(100 * chance_dia(E, a))}%/sem, conduta {conduta(E, a["pid"]) or "nenhuma"}' for a in em_casa(E)]
    L.append(f'conduta do mestre: {conduta(E, eu) or "nenhuma"} · ventos: ' + (', '.join(f'{k}={v["k"]}' for k, v in _ventos(E).items()) or 'nenhum'))
    return L
