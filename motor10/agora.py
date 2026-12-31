"""agora.py — MOTOR 10, A ETAPA DO DIA 310, a parte 7: AS ORDENS DE AGORA (o jogador: "só há o ataque básico"). A cada parada da luta, depois do PAROU PORQUE (luta.situacao), quem o jogador
comanda vê o que pode mandar fazer AGORA: uma linha por habilidade, Arte, feitiço, poção, encanto e única, com a ordem exata a escrever, o que faz, o preço e o que resta; e, se não pode, por quê.

  linhas(S)        as linhas do quadro ([] se ninguém é comandado, se ele não traz nada disso, ou se a luta acabou)
  opcoes(S, f)     as mesmas, em dados: [{nome, ordem, faz, preco, pode, porque}] (o robô e a prova BN3 leem daqui)

Nada aqui rola dado nem muda a luta: cada ordem é conferida pelo próprio luta.ordem numa CÓPIA da luta (o que ele recusaria sai com o porquê dele), e é por isso que a ordem escrita aqui é
sempre aceita. O que não serve à arma na mão nem à cena não aparece (o rito, o bem que se usa fora, a cura de quem está inteiro). A ÚNICA da classe entra pelo `unica_luta.agora(S, f)`, no
molde do `habilidade.artes_agora`, quando o módulo existe."""
import pickle, re, sys
import ganchos as G      # (variedade)
import tabelas as T
import tabelas_magia as TM
import tabelas_habilidades as H
import tabelas_build as TB
import bancada as BC

# o que cada feitiço da luta faz, numa frase de leigo (os números vão no `magia_mundo.py ver`)
FEITICO_FAZ = {
    'luz': 'tira o escuro da luta', 'seta': 'fere de longe', 'prender': 'prende no lugar', 'escudo': 'mais Defesa por alguns turnos', 'lança-de-fogo': 'fere fundo, e queima', 'bola-de-fogo': 'fere todos numa casa, seus também',
    'raio': 'no turno seguinte, fere, e quem ele fere perde o turno', 'cura': 'devolve vida, colado', 'bênção': 'os seus por perto acertam mais', 'amparo': 'estanca o sangue, tira veneno e firma quem caiu', 'castigo': 'fere fundo quem é maldito; os outros, pouco',
    'guarda': 'os seus na sua casa ficam guardados contra feitiço', 'raízes': 'prende no lugar', 'espinho': 'fere de longe e envenena', 'névoa': 'põe neblina (ou lama) na luta', 'afugentar': 'o bicho foge, se a coragem falhar',
    'seiva': 'cura aos poucos, a cada rodada, os seus por perto', 'chamar': 'no turno seguinte, um bicho do ermo, já ferido, vem lutar ao seu lado', 'mau-olhado': 'o alvo erra mais e se defende pior', 'medo': 'o alvo fraqueja ou foge, se a coragem falhar', 'sangria': 'fere e devolve a você metade',
    'nó': 'ata a Mana do outro', 'hora-parada': 'todos os outros perdem o próximo turno, seus também, e você age de novo', 'chuva-de-brasa': 'fogo em três casas seguidas: fere fundo todo inimigo nelas, e queima', 'chamado-de-volta': 'todos os seus que caíram nesta luta, até os mortos, voltam de pé, inteiros (uma vez na vida de cada um); quem está de pé recobra vida', 'ermo-em-armas': 'até 3 bichos do ermo, de uma categoria abaixo do seu foco, vêm lutar, inteiros', 'dívida-passada': 'a sua dívida com o pacto passa ao alvo: quanto maior, mais fere; a sua zera',
}
FEITICO_FAZ.update(TM.TF.FAZ)      # (a segunda leva)
POCAO_FAZ = {'fôlego': 'devolve fôlego na hora', 'cinza': 'o fogo fere menos até o fim da luta', 'sapo': 'o veneno pesa menos até o fim da luta', 'coruja': 'o escuro não pesa mais, até o fim da luta', 'cura': 'devolve vida', 'antídoto': 'tira o veneno', 'mana': 'devolve Mana', 'guarda': 'guarda contra feitiço até o fim da luta', 'fúria': 'acerta mais e se defende menos, por algumas rodadas'}
SOZINHAS = ('riposta', 'golpe_quebra', 'teima', 'manter', 'vigilia', 'pe_lebre', 'corrente', 'mao_rito', 'mana_curta', 'eco_golpe')      # as que não têm ordem: valem sem se pedir


def _hb(): import habilidade; return habilidade
def _mg(): import magia; return magia
def _lt(): import luta; return luta


def _curto(s): s = str(s).strip().rstrip('.'); return s if len(s) <= 130 else s[:127].rstrip() + '...'
def _nm(s): s = s.split(' ', 1)[1] if s.split(' ', 1)[0] in ('o', 'a', 'os', 'as') and ' ' in s else s; return s[:1].upper() + s[1:]


def recusa(S, f, ordem):
    """por que o luta.ordem recusaria esta ordem agora, ou None. Numa cópia: nem a luta nem o dado mexem"""
    S2 = pickle.loads(pickle.dumps(S, -1)); S2['quieto'] = True      # (a equipe, leitura) a luta inteira: a cópia de alguns pedaços deixava na luta de verdade a parada que só a prova da ordem fez ("a Sanha apagou")
    try: _lt().ordem(S2, f"{f['nome']}: {ordem}")
    except SystemExit as x: return _curto(x.code if isinstance(x.code, str) else 'a luta recusa')
    return None


def _perto(S, f):
    """o inimigo da ordem: o que ele já mirava, se está de pé; senão, o mais perto"""
    L = _lt(); ini = [e for e in S['L'] if e['lado'] != f['lado'] and e['estado'] == 'pe']; o = S['ordens'].get(f['nome']); al = (o or {}).get('alvo') if isinstance(o, dict) else None
    return next((e for e in ini if e['nome'] == al), None) or min(ini, key=lambda e: (L.dist(f, e), e['nome']), default=None)


def _ferido(S, f, colado, caido=False, serve=None):
    """o mais ferido do seu lado (ele mesmo também), de pé (ou caído), ao alcance; None se ninguém precisa"""
    L = _lt(); xs = [x for x in S['L'] if x['lado'] == f['lado'] and (x['estado'] == 'pe' or caido and x['estado'] == 'caido') and (x['pv'] < x['pvmax'] or x['filetes'] or x['sangra']) and L.dist(f, x) <= colado and (serve is None or serve(x))]
    return min(xs, key=lambda x: (x['estado'] != 'caido', max(0, x['pv']) / x['pvmax'], x is not f), default=None)


def _em(f, x): return '' if x is f else f" em {x['nome']}"


def _habs(S, f, al):
    HB = _hb(); L = _lt(); hb = f.get('hab') or {}; out = []; w = L.arma_de(S, f); us = f.get('usos') or {}; em = f" em {al['nome']}" if al else ''
    def poe(k, ordem, preco, pode=True, porque=''): out.append(dict(k=k, nome=_nm(HB.nome(k)), ordem=ordem, faz=TB.faz(k, HB.g(f, k)), preco=preco, pode=pode, porque=porque))
    for k in hb:
        h = H.HABILIDADES[k]
        if k not in H.LUTA or k in H.ARTES or k in SOZINHAS or k != 'estanca' and not HB.arma_ok(S, f, k, w): continue
        if k in ('tranco', 'varrida'): q = HB.n(f, k, 'usos') - us.get(k, 0); poe(k, f"fazer {h['ordem']}{em}", f"{'restam' if q > 1 else 'resta'} {q} nesta luta", q > 0, 'já foi gasto nesta luta' if k == 'tranco' else 'já foi gasta nesta luta')
        elif k in H.DECLARADAS: poe(k, f"fazer {h['ordem']}{em}", h['custo'])
        elif k == 'roda':
            if f.get('acesa') != 'roda': poe(k, f'fazer roda{em}', h['custo'])
            elif f['batidas'] >= H.RODA_FECHO_DESDE and HB.g(f, 'roda') >= 2: out.append(dict(k=k, nome='O fecho da Roda', ordem='fazer fecho', faz='solta de uma vez o que as batidas juntaram', preco='gasta as batidas', pode=True, porque=''))
        elif k == 'sanha':
            if f.get('acesa') != 'sanha' and not f.get('sanha_arma'): q = HB.n(f, 'sanha', 'usos') - f.get('sanha_vezes', 0); poe(k, f'fazer sanha{em}', f"menos Defesa; {'restam' if q > 1 else 'resta'} {q} nesta luta", q > 0, 'já saiu nesta luta')
        elif k == 'trunfos':
            q = (f.get('trunfos') or [0])[0]; poe(k, f"atacar {al['nome'] if al else ''} trunfo=dano".replace('  ', ' '), f"{'restam' if q != 1 else 'resta'} {q} dado{'s' if q != 1 else ''}", q > 0, 'acabaram nesta luta')
        elif k == 'bigorna':
            if f.get('postura') != 'bigorna': poe(k, f"atacar {al['nome']} bigorna" if al else 'segurar bigorna', 'dura até outra postura')
        elif k == 'golpe_voto':
            m = HB.n(f, 'golpe_voto', 'mana'); tem = f.get('mana') or 0; poe(k, f'fazer voto{em}', f'{m} de Mana, dá para {tem // m if m else 0}', tem >= m, f'pede {m} de Mana, e há {tem}')
        elif k == 'mira_firme': poe(k, 'fazer mira', '1 ação')
        elif k == 'brado': poe(k, 'fazer brado', '1 ação, 1 vez por luta', not us.get(k), 'já saiu nesta luta')
        elif k == 'rito_veia': poe(k, 'fazer rito', f"1 ação e 1d{HB.n(f, k, 'custo')} de vida, 1 vez por luta", not us.get(k), 'já saiu nesta luta')
        elif k == 'ferro_brasa':
            x = _ferido(S, f, 1)
            if HB.g(f, k) >= 2 and x and (x['filetes'] or x['sangra']): poe(k, f'fazer ferro{_em(f, x)}', h['custo'])
        elif k == 'sopro_volta':
            x = next((x for x in S['L'] if x['lado'] == f['lado'] and x['estado'] == 'caido' and L.dist(f, x) <= 1), None)
            if x: out.append(dict(k=k, nome=_nm(HB.nome(k)), ordem=f"fazer sopro em {x['nome']}", faz=TB.faz(k), preco=h['custo'], pode=True, porque=''))
        elif k == 'estanca':
            x = next(iter(HB.caidos_ataveis(S, f)), None) or _ferido(S, f, 1)
            if x: poe(k, 'atar' + ('' if x is f else f" {x['nome']}"), '1 ação')
    return out


def _artes(S, f, al):
    HB = _hb(); out = []; L = _lt(); w = L.arma_de(S, f); vai = next((x for x in L._fila(S, f) if not L.de_uma_vez(x)), {}).get('acao') in (None, 'atacar')      # enquanto a Arte espera o alcance ele segue a ordem que fica: atacando, vai até o alvo; segurando, recuando ou de seta com `sempre`, não
    for a in HB.artes_agora(S, f):
        if not HB.arma_ok(S, f, a['k'], w) or al is None: continue
        if a['k'] == 'hora_certa' and not HB.novas.abertos(S, f): continue      # (a equipe, novas) a Hora Certa só aparece quando há de quem cobrar
        aq, al = al, HB.novas.alvo(S, f, a['k'], al)        # (a equipe, novas) a que pede um estado sugere quem está nele
        o = a['ordem'].replace('em ALVO', f"em {al['nome']}").replace('casa N', f"casa {al['x']}"); pode, porque, nota = a['pode'], a['porque'], ''
        if not pode and not H.ARTES[a['k']]['g'].get('ponta') and recusa(S, f, o) is None: pode = True; nota = (' (longe: ele chega e faz)' if vai else ' (longe: a ordem espera o alvo entrar no alcance)') if 'alcance' in porque else f' (a ordem espera: {porque})'      # o alcance não a recusa: a ordem fica de pé enquanto ele anda até lá
        out.append(dict(k=a['k'], nome=_nm(a['nome']), ordem=o, faz=(TB.faz(a['k'], HB.g(f, a['k'])) or ARTE_GRANDE_FAZ.get(a['k'], '')) + nota, preco=f"{a['preco']}, dá para {a['resta']}", pode=pode, porque=porque))
        if nota.startswith(' (longe: a ordem'): out[-1]['espera'] = nota[2:-1]      # (a equipe, leitura) quem segue de seta, segura ou recua não vai até ele: se na rodada ensaiada ela não sai, a tela não lhe dá a conta da outra ordem
        if HB.novas.minha(a['k']): HB.novas.na_ordem(S, f, a, al, out[-1]); out[-1]['porque'] = _sem_nome(out[-1]['porque'], a['nome'])      # (a equipe, novas) o preço de quem não cobra fôlego nem Mana; como o outro se abriu
        if HB.novas.meia(a['k'], w): out[-1]['preco'] += ' · ' + HB.novas.N.NA_BESTA      # (a equipe, novas) a besta dá um tiro e recarrega: o que esta técnica soma vale a metade
        al = aq
    return out


ARTE_GRANDE_FAZ = {'lamina_vento': 'o corte voa e fere de longe', 'danca_laminas': 'golpes seguidos no mesmo inimigo', 'ciclone': 'gira e corta todos em volta', 'lanca_luz': 'a ponta fere em linha, todos do lado do alvo', 'varrer_terra': 'a haste derruba quem está em volta',
                   'muro_pontas': 'ninguém chega sem levar a ponta', 'martelo_volta': 'o martelo voa, fere e volta', 'trovao_malho': 'o golpe estronda e tonteia em volta', 'golpe_terra': 'o chão treme: fere e desequilibra em volta',
                   'tiro_certo': 'o tiro que quase não erra', 'chuva_setas': 'as setas caem sobre uma casa, em todos dela', 'flecha_prende': 'a flecha prega o alvo no lugar'}


def _cheio(S, f, k, al):
    """(a equipe, MAGIA) o feitiço CHEIO (magia.TF.CHEIO), só quando a cena o pede e a Mana paga: o ' em NOME' da ordem, ou None. A tela do celular não enche: de dia, no limpo, a seta cheia não aparece"""
    MG = _mg(); L = _lt(); b = MG._b(k)
    if k not in TM.FEITICOS or not MG.cheio_de(k) or (f.get('mana') or 0) < MG.custo_ja(S, f, k, True): return None
    sp = MG.ficha(k, True); est = lambda o, q: (o.get('est') or {}).get(q); em = f" em {al['nome']}" if al else ''; perto = bool(al) and L.dist(f, al) <= max(1, sp['alc'])
    if b == 'seta':                                         # o escuro, a chuva, a cobertura, gente no caminho: quando uma cheia acerta mais do que duas curtas juntas, ou quando a Mana já não paga duas
        if not perto or MG.mira(S, f, al, False) >= MG.mira(S, f, al, False, True): return None
        return em if MG.chance_lance(S, f, k, al, True) >= 2 * MG.chance_lance(S, f, k, al) or f['mana'] < 2 * MG.custo(f, k) else None
    if b == 'escudo':
        o = min([o for o in L.de_pe(S, f['lado']) if o is not f and L.dist(f, o) <= sp['alc'] and not est(o, 'guardado')], key=lambda o: min(L.dist(o, e) for e in L.inimigos(S, f)) if L.inimigos(S, f) else 0, default=None)
        return f" em {o['nome']}" if o and not est(f, 'guardado') else None
    if b == 'cura':
        x = _ferido(S, f, sp['alc'], caido=True)
        return _em(f, x) if x and x is not f and L.dist(f, x) > 1 and (x['estado'] == 'caido' or x['pv'] < x['pvmax'] * 0.6) else None
    if b == 'amparo': return '' if len(MG.precisa_amparo(S, f, sp['roda'])) >= 2 else None
    if b in ('medo', 'afugentar', 'lança-de-fogo'):         # o alvo que pega mais gente (a lança: o do fundo da fila); empatados, o que ele já mirava, ou o mais perto
        c = [(len(MG._alvos(S, f, e, sp)), e is al, -L.dist(f, e), e['nome']) for e in L.inimigos(S, f) if L.dist(f, e) <= max(1, sp['alc']) and (e.get('bicho') or not sp.get('so_bicho'))]
        return f' em {max(c)[3]}' if c and max(c)[0] > 1 else None
    if b == 'espinho': return em if perto and not MG.sem_vida(al) and not al.get('veneno') and al['pv'] >= al['pvmax'] * 0.7 and (len(L.inimigos(S, f)) == 1 or al['pvmax'] >= f['pvmax'] * 1.5) else None      # o veneno longo rende em quem ainda vai durar
    if b == 'sangria': return em if perto and f['pv'] < f['pvmax'] * 0.6 else None
    if b in ('prender', 'raízes'): return em if perto and L.dist(f, al) >= 3 and not L.arma_de(S, al)['distancia'] and not est(al, 'preso') and len(L.inimigos(S, f)) > 1 else None      # segurar um por 4 turnos rende quando há outro em quem bater; num duelo, dois curtos rendem mais (medido)
    if b == 'bola-de-fogo':                                 # a casa com mais inimigos em que há também um dos seus
        casas = {e['x']: sum(1 for x in L.inimigos(S, f) if x['x'] == e['x']) for e in L.inimigos(S, f) if abs(e['x'] - f['x']) <= sp['alc'] and any(o['x'] == e['x'] for o in L.de_pe(S, f['lado']))}
        return f' casa {max(casas, key=lambda x: (casas[x], -abs(x - f["x"])))}' if casas else None
    return None


def _caes(S, f): return [o for o in S['L'] if o.get('de_sombra') and o['lado'] != f['lado'] and o['estado'] == 'pe']      # (a equipe, MAGIA) os cães de sombra do outro lado: a luz de um feitiço os desfaz


def _em_quem(S, f, k, al):
    """(a equipe, MAGIA) em quem a mesa escreve o feitiço k: (a pessoa, ' em NOME'), ou None se agora ele não faria nada em ninguém (aí a linha não aparece). Em quem: o de sempre (o inimigo mais
    perto, o seu mais ferido), se nele o feitiço faz alguma coisa; senão, o mais perto em que faria"""
    MG = _mg(); L = _lt(); sp = TM.FEITICOS[k]; t = sp['tipo']; poe = sp.get('poe'); alc = sp.get('alc', 0); serve = lambda o: not MG.a_toa(S, f, k, o)
    if t == 'var': return __import__('elementos_var').em_quem(S, f, k, al)      # (variedade)
    if t in ('cura', 'seiva'): x = _ferido(S, f, max(1, alc), caido=t == 'cura', serve=serve)
    elif t == 'amparo': x = min(MG.precisa_amparo(S, f, max(1, alc)), key=lambda o: (o['estado'] != 'caido', max(0, o['pv']) / o['pvmax'], o is not f), default=None)
    elif t in MG.HOSTIS:
        pega = lambda o: o is not None and serve(o) and (poe not in ('mudo', 'no') or MG.magia_a_vista(o))      # (calar, e atar a Mana, só em quem mostra que lança)
        x = al if t == 'area' or pega(al) else min([o for o in L.inimigos(S, f) if pega(o)], key=lambda o: L.dist(f, o), default=None)
        return None if x is None else (x, f" casa {x['x']}" if t == 'area' else f" em {x['nome']}")
    elif t == 'desfaz': x = next((o for o in S['L'] if o['estado'] == 'pe' and L.dist(f, o) <= alc and any((o.get('est') or {}).get(q) for q in (TM.TF.MAUS if o['lado'] == f['lado'] else TM.TF.BONS))), None)
    elif t == 'escudo' and poe in ('acesa', 'casca'):          # a arma acesa, num do aço (ou na dele, se está só); a casca, em quem está mais perto do inimigo; nunca em quem já a tem
        xs = [o for o in L.de_pe(S, f['lado']) if L.dist(f, o) <= alc and serve(o)]; xs = [o for o in xs if not L.arma_de(S, o)['distancia'] and not o.get('foco')] or [o for o in xs if o is f] if poe == 'acesa' else xs
        x = min(xs, key=lambda o: (L.dist(f, o) if poe == 'acesa' else min([L.dist(o, e) for e in L.inimigos(S, f)] or [0]), o is not f), default=None)
    else: return None if MG.a_toa(S, f, k) else (al, '')
    return None if x is None else (x, _em(f, x))


def _magia(S, f, al):
    if not S.get('magia'): return []
    MG = _mg(); L = _lt(); out = []; mn = f.get('mana') or 0
    for k in f.get('feiticos') or []:
        t = TM.FEITICOS[k]['tipo']; c = MG.custo(f, k); cj = MG.custo_ja(S, f, k); alc = TM.FEITICOS[k].get('alc', 0)
        if t == 'rito' or k in T.TRUQUES or MG.so_no_ermo(k) and not MG.chamaria(S, f, k) or t == 'volta' and not MG.voltariam(S, f)[0] or TM.FEITICOS[k].get('velho') and MG.velho_veio(S) or TM.FEITICOS[k].get('so_maldito') and not (al and MG.maldito_visto(al)) or k == 'luz' and 'escuro' not in (S.get('tempo') or []) and not _caes(S, f) or t == 'medo' and TM.FEITICOS[k].get('so_bicho') and not (al and al.get('bicho')): continue
        onde = _em_quem(S, f, k, al)                            # (a equipe, MAGIA)
        if onde is None: continue
        x, em = onde
        if em.endswith(' MOTIVO') and mn >= cj: continue      # (variedade) a voz tem a linha dela (elementos_var._opcoes)
        ruim = __import__('elementos_var').ressalva(S, f, k) if t == 'var' else ''; perde = __import__('elementos_var').perde(S, f, k) if S.get('var') else ''      # (variedade)
        longe = t in MG.HOSTIS and L.dist(f, x) > alc; segue = t == 'dano'      # o feitiço de ataque sai escrito com `sempre`: sem ele vale UM, e a ordem de antes (o cajado, o avanço) volta no mesmo turno
        out.append(dict(k=k, nome=_nm(T.nome_feitico(k)), ordem=f'lancar {k}{em}' + (' sempre' if segue else '') + (__import__('elementos_var').cauda(S, f, k) if t == 'var' else ''), faz=ruim + FEITICO_FAZ.get(k, '') + (' (o cão de sombra se desfaz nela)' if k == 'luz' and _caes(S, f) else '') + (f' ({cb})' if (cb := MG.combina_diz(S, x, k)) else '') + (' (segue lançando; sem o `sempre`, um só)' if segue else '') + (f' (longe: anda até {alc} casas)' if longe else ''), preco=(f"{f'{cj} de Mana' if cj else 'de graça'}{f' agora, {c} depois' if cj < c else ''}, {f'e {TM.SUSTENTA} por rodada enquanto durar' if t == 'campo' else f'dá para {MG.quantos(S, f, k)}'}" if c else 'sem Mana'), pode=mn >= cj, porque=f'pede {cj} de Mana, e há {mn}', magia=True, **(dict(perde=perde) if perde else {}), **(dict(ruim=True) if ruim.startswith('agora não paga') else {})))      # (variedade) o de 1 ação e a palavra solta deixam turno: a linha já diz o que se faz com ele
        if T.FEITICOS[k]['grau'] >= MG.GRAU5 and MG.moedas5(f): m5 = MG.moedas5(f); out[-1].update(ordem=out[-1]['ordem'] + f" preco={next((x for x in m5 if not x.get('mata')), m5[0])['m']}", preco=f'{c} de Mana, um por luta, e o preço: ' + MG.moedas_diz(m5))      # (a equipe, MAGIA) a ordem do grau 5 sai com o preço dito: sem ele a luta a recusava, e a mesa a dava por "não agora"
    for k in f.get('feiticos') or []:                       # (a equipe, MAGIA) CURTO OU CHEIO: a segunda linha do mesmo feitiço, logo abaixo dele, só quando serve à cena
        em = _cheio(S, f, k, al)
        if em is None: continue
        i = next((i + 1 for i, o in enumerate(out) if o['k'] == k), len(out)); q = MG.custo_ja(S, f, k, True); c = MG.cheio_de(k)
        out.insert(i, dict(k=f'{k} cheio', nome=_nm(MG.nome_c(k, True)), ordem=f"lancar {k} {c['pal']}{em}", faz=c['diz'], preco=f'o turno todo, {q} de Mana' if q else 'o turno todo, sem Mana', pode=True, porque='', magia=True))
    lim = T.doses_dia((f.get('atributos') or {}).get('Vigor', 50)); ja = f.get('doses', 0)
    for n in POCAO_FAZ:
        ps = MG.pocoes(f, n)
        if not ps or n == 'antídoto' and not f.get('veneno') or n == 'mana' and (not f.get('mana_max') or mn >= f['mana_max']) or n == 'fúria' and L.arma_de(S, f)['distancia']: continue
        if n in BC.B.BEBER and not BC.vale_beber(S, f, n): continue
        x = _ferido(S, f, 1, caido=True) if n == 'cura' else f
        if x is None: continue
        c, bem = ps[0]; q = sum((f.get('carga') or {}).get(b, 1) for _, b in ps)
        out.append(dict(k=bem, nome=_nm(MG.nome_pocao(n, c)), ordem=f'beber {n}{_em(f, x)}', faz=POCAO_FAZ[n], preco=f"1 ação, {'tem' if q > 1 else 'só'} {q}" + ('' if (x.get('doses', 0) if x is not f else ja) < lim else '; o corpo já bebeu o do dia: pode enjoar'), pode=True, porque='', magia=True))      # (a ordem pelo nome, `beber cura`, e não pela chave da carga, `beber cura:0`: o magia.ordem pega a melhor dose, que é a desta linha)
    for n, c, bem, q in BC.frascos(f):                      # (a bancada inteira) os frascos de atirar
        if al is None: break
        d = abs(al['x'] - f['x']); meu = [o['nome'] for o in S['L'] if o['lado'] == f['lado'] and o['estado'] == 'pe' and o['x'] == al['x']]
        out.append(dict(k=bem, nome=_nm(BC.nome_frasco(n, c)), ordem=f"atirar {n} em {al['nome']}", faz=BC.B.FRASCOS[n]['faz'] + (f" (pega {', '.join(meu)} também)" if meu else '') + (f" (longe: anda até {BC.B.ATIRA['alc']} casas)" if d > BC.B.ATIRA['alc'] else ''),
                        preco=f"1 ação, um por turno; {'tem' if q > 1 else 'só'} {q}", pode=d > 0, porque='está na mesma casa que você: recue antes', magia=True))
    for e in f.get('encantos') or []:
        if e.get('dorme') or not e.get('carregado') or al is None: continue
        onde = _em_quem(S, f, e['feitico'], al)                 # (a equipe, MAGIA) a peça encantada também só aparece quando faria alguma coisa, e diz em quem
        if onde is None: continue
        em = onde[1]
        out.append(dict(k='encanto', nome=_nm(e['nome']), ordem=f"usar {e['nome']}{em}", faz=f"solta {T.nome_feitico(e['feitico'])}: {FEITICO_FAZ.get(e['feitico'], '')}", preco='gasta a pedra, sem Mana' if e.get('solta') else '1 vez por luta, sem Mana', pode=True, porque='', magia=True))
    return out


def _da_ficha(S, f):
    """a única pela ficha da luta (f['unicas'], DESENHO 10.2), enquanto o unica_luta não tem o `agora`: só a que o motor faz; a que não pode, com o porquê do unica.luta_pode"""
    if not f.get('unicas'): return []
    import unica, tabelas_unicas as U
    al = _perto(S, f); out = []
    for k, u in f['unicas'].items():
        o = U.hab(k)
        if not o or u.get('q') == 'passiva' or not unica.feita(k, 'luta'): continue
        m = unica.luta_pode(S, f, k); nm, preco = _nm(o['nome']), str(o.get('preco') or ''); faz = o['faz']
        if unica.onde_principal(k) != 'luta' and o.get('luta_extra'): nm2, _, faz = o['luta_extra'].partition(': '); nm, preco = (_nm(nm2), '') if faz else (nm, ''); faz = faz or nm2      # a que é de fora da luta tem nela um uso pequeno, com nome próprio
        faz = TB.no_degrau(faz.split('. ')[0].rstrip('.'), u.get('g', 0)); faz = faz[:1].lower() + faz[1:]; preco = TB.no_degrau(preco, u.get('g', 0))
        if u.get('q') == 'ativa' or u.get('pal') and not u.get('gat'):
            od = next((x.strip().split(' (')[0] for x in str(o.get('ordem') or '').split(';') if x.strip().startswith('fazer ')), f"fazer {u['pal'][0]}" if u.get('pal') else '')
            if al: od = od.replace('em ALVO e ALVO', f"em {al['nome']}").replace('em ALVO', f"em {al['nome']}").replace('casa N', f"casa {al['x']}")
            out.append(dict(k=k, nome=nm, ordem=od, faz=faz, preco=preco, pode=not m, porque=_curto(m or '')))
        else: out.append(dict(k=k, nome=nm, ordem='', faz=f"{nm} (só da classe; dispara sozinha): {faz}", preco='', pode=not m, porque=_curto(m or ''), pronta=True))
    return out


def _unicas(S, f):
    """O ENCAIXE DA ÚNICA (DESENHO 10): o unica_luta.agora(S, f), no molde do habilidade.artes_agora ({nome, ordem, preco, resta, pode, porque}, e `faz` se houver), ou linhas prontas"""
    try: import unica_luta
    except ModuleNotFoundError as x:
        if x.name != 'unica_luta': raise
        return []
    fn = getattr(unica_luta, 'agora', None); out = []
    if not fn: return _da_ficha(S, f)
    for a in fn(S, f) or []:
        if isinstance(a, str): out.append(dict(k='unica', nome='', ordem='', faz=a, preco='', pode=True, porque='', pronta=True)); continue
        nm, faz = _faz_unica(f, a)
        if a.get('veio'): faz = f"{faz} · {a['veio']}" if faz else a['veio']      # (a equipe, veio) os números do veio dele, no lugar dos do degrau
        preco = str(a.get('preco', '')) + (f", {'restam' if a['resta'] != 1 else 'resta'} {a['resta']}" if isinstance(a.get('resta'), int) else ''); porte = a.get('porte')
        a = dict(a, porque=_sem_nome(a.get('porque', ''), a['nome']))      # "não agora: Emplastro Mascado, o Emplastro Mascado: ..." diz o nome duas vezes
        if porte in ('armada', 'desarmada'):                # a que dispara sozinha: não é ordem de agora. Armada, a linha diz como desarmar; desarmada, a ordem é a que arma de novo
            pal = str(a.get('ordem', '')).split(' ', 1)[-1]; por = a.get('porque', '')
            if porte == 'desarmada': out.append(dict(k=a.get('k', 'unica'), nome=nm, ordem=f'com {pal}', faz='está desarmada; esta ordem arma de novo' + (f' ({faz})' if faz else ''), preco=preco, pode=por in ('', 'desarmada'), porque=por, unica=True))
            elif a.get('pode', True): out.append(dict(k=a.get('k', 'unica'), nome=nm, ordem='', faz=f"{nm} (armada, dispara sozinha; `sem {pal}` desarma)" + (f': {faz}' if faz else '') + (f' · {preco}' if preco else ''), preco='', pode=True, porque='', pronta=True, unica=True))
            else: out.append(dict(k=a.get('k', 'unica'), nome=nm, ordem='', faz='', preco=preco, pode=False, porque=por, unica=True))
            continue
        ou = [x for x in a.get('ou') or [] if x]; od = a.get('ordem', ''); exata = od != a.get('forma') or not any(c.isupper() for c in od.replace('|', ' ').split(' ', 2)[-1] if c.isalpha()) and '|' not in od and '[' not in od
        if a.get('pode', True) and not exata:               # a que pede uma palavra que só o jogador sabe (um nome, uma técnica, um frasco): a forma, com as maiúsculas a trocar
            out.append(dict(k=a.get('k', 'unica'), nome=nm, ordem='', faz=f"`{od}` {nm} (troque as maiúsculas)" + (f': {faz}' if faz else '') + (f' · {preco}' if preco else ''), preco='', pode=True, porque='', pronta=True, unica=True)); continue
        out.append(dict(k=a.get('k', 'unica'), nome=nm, ordem=od, faz=faz + (f" (em vez de {a['como']}, serve também: {', '.join(ou)})" if ou and a.get('como') else f" (serve também com: {', '.join(ou)})" if ou else ''), preco=preco, pode=bool(a.get('pode', True)), porque=a.get('porque', ''), unica=True, veio=a.get('veio', '')))
    return out


def _sem_nome(por, nome):
    """o porquê sem o nome da única na frente (a linha já o diz)"""
    por = str(por or ''); s = nome.split(' ', 1)[1] if nome.split(' ', 1)[0] in ('o', 'a', 'os', 'as') and ' ' in nome else nome
    return re.sub(r'^(?:[oa]s? )?' + re.escape(s) + r'[:,]?\s+', '', por, flags=re.I) if s else por


def sem_dobro(faz, preco):
    """o preço sem o que a frase já disse junto do "vez por luta" dela (o Rebite dizia "−2 no acerto" duas vezes na mesma linha, e meia tabela "sem gastar ação"). O que a frase diz noutro lugar é o efeito, e não o preço: fica"""
    ja = [x for x in re.split(r'[:.] ', str(faz or '')) if 'por luta' in x]
    tem = lambda p: any(re.search(r'(?<![\d,])' + re.escape(p) + r'(?!\w)', x) or p == 'sem gastar ação' and re.search(r'(?:sem|nenhuma) ação', x) for x in ja)
    return ', '.join(p for p in str(preco or '').split(', ') if p and not tem(p))


def _faz_unica(f, a):
    """o nome e o que a única faz, para a linha da tabela: no degrau dele (um número só, não os três), sem a própria ordem repetida no texto, e curto (os números todos ficam no `corpo.py`)"""
    g = ((f.get('unicas') or {}).get(a.get('k')) or {}).get('g', 0); t = TB.no_degrau(str(a.get('faz') or ''), g).strip(); nm = _nm(a['nome']); pal = (str(a.get('forma') or '').split() + ['', ''])[1]
    m = re.match(r'((?:[OoAa]s? )?[A-ZÀ-Ú][^:`",]{1,32}): (?=[`"]fazer )', t)      # "o Rebite: `fazer rebite em ALVO`, ...": o uso que ela tem na luta traz nome próprio (com maiúscula, sem vírgula)
    if m: nm = f'{_nm(m.group(1))} ({nm})'; t = t[m.end():]
    def tira(x):                                            # a ordem desta linha, escrita de novo no texto com as maiúsculas, sai (a de outro jeito de usar, `fazer rubro apaga`, fica)
        s = x.group(1); minha = pal and (s in (f'fazer {pal}', f'fazer {pal} si', f'fazer {pal} em si') or s.startswith(f'fazer {pal} ') and ('|' in s or any(w.isupper() for w in re.findall(r'[A-Za-zÀ-ú]+', s))))
        return ' ' if minha else x.group(0)
    t = re.sub(r':?\s*[`"](fazer [^`"]*)[`"]\s*', tira, t); t = re.sub(r'\(\s*\)', '', t); t = re.sub(r'\s+([,.;:])', r'\1', t); t = re.sub(r',(?=[,;:.])', '', t); t = re.sub(r'([;:])[,;]+', r'\1', t); t = re.sub(r'\s{2,}', ' ', t).strip()      # (a ordem que saiu do meio da pontuação deixava "no ermo,, sem gastar ação" e "serve de susto,: 1 de Mana")
    t = re.sub(r'^\(([^)]*)\)\s*[:,]\s*', r'\1: ', t).lstrip(' :,;')
    fr = re.split(r'(?<=[.!?]) ', t); out = ''
    for x in fr:
        if out and len(out) + 1 + len(x) > 230: break
        out = (out + ' ' + x).strip()
    out = out.rstrip(' .,;:'); return nm, (out if len(out) <= 260 else out[:257].rstrip() + '...')      # (a equipe, a estrada) a ordem tirada do fim deixava "no ermo,"


def opcoes(S, f):
    """o que este lutador pode mandar fazer agora, em dados; a ordem que o luta.ordem recusaria sai como "não pode", com o porquê dele"""
    if S.get('fim') or f['estado'] != 'pe': return []
    al = _perto(S, f); out = _unicas(S, f) + (_habs(S, f, al) + _artes(S, f, al) if S.get('hab') and f.get('hab') else []) + _magia(S, f, al) + (G.junta('luta.opcoes', S, f) if S.get('var') else [])      # (variedade)
    if S.get('nuc'): __import__('nucleos_luta').nas_ordens(S, f, out)      # (variedade)
    for o in out:
        if o['pode'] and o['ordem']:                        # (a junção da etapa) a única também: a ordem dela sai exata do unica_luta.agora, e confere-se aqui como as outras
            x = re.sub(r' em (o|a|os|as) (?=\S)', lambda m: f' n{m[1]} ', o['ordem']); q = recusa(S, f, x)      # (a junção) "na corça", como se fala, e não "em a corça"
            if q and x != o['ordem']: q = recusa(S, f, o['ordem'])
            elif not q: o['ordem'] = x
            if q: o.update(pode=False, porque=q)
    if f.get('evolui'): __import__('evolui').nas_ordens(S, f, out)      # (a equipe, evolui) a técnica com jeito sai com o nome inteiro
    if S.get('var'): out = G.passa('luta.opcoes_prontas', out, S, f)      # (variedade) quem precisa das outras ordens para acabar a sua (o feitiço que vai junto da voz que não gasta ação)
    return out


def linhas(S):
    """as ORDENS DE AGORA de cada um que o jogador comanda, uma linha por coisa: primeiro o que pode, depois o que não pode e por quê, e o que vale sozinho"""
    out = []
    if S.get('duelo') and (q_ := __import__('duelo').agora(S)): return q_      # (a equipe, duelo) o duelo parado só tem duas ordens: `parar` e `seguir`
    for f in S['L']:
        if f['lado'] != 'A' or not f.get('controla') or f['estado'] != 'pe' or S.get('fim'): continue
        os_ = opcoes(S, f); HB = _hb(); w = _lt().arma_de(S, f); soz = [k for k in (f.get('hab') or {}) if k in SOZINHAS and HB.arma_ok(S, f, k, w) and (f.get('feiticos') or H.HABILIDADES[k]['campo'] != 'lançar')] if S.get('hab') else []
        if not os_ and not soz: continue
        uma = '; o feitiço com `sempre` segue até a Mana acabar, o alvo cair ou vir outra ordem; sem ele, e a poção e o encanto, saem uma vez e volta a ordem de antes (se não há, quem lançou segura onde está, e a luta para)' if any(o.get('magia') for o in os_) else ''      # (a ordem de magia não é "a de antes" que fica: o mago da seta lançava uma e ia bater de cajado)
        out.append(f"ORDENS DE AGORA, {f['nome']} (escreva `{f['nome']}: ORDEM`; sem ordem nova, vale a de antes{uma}):")
        for o in os_:
            if o['pode'] and o.get('unica'): o = dict(o, preco=sem_dobro(o['faz'], o['preco']))
            if o['pode']: out.append('  ' + (o['faz'] if o.get('pronta') else f"`{o['ordem']}`" + (f" e `{o['com']}`" if o.get('junto') else '') + f" {o['nome']}" + (f": {o['faz']}" if o['faz'] else '') + (f" · {o['preco']}" if o['preco'] else '') + (f" · custa também: {o['perde']}" if o.get('perde') else '')))      # (variedade) a voz que não gasta ação e a ordem que vai junto dela; perde
        nao = [o for o in os_ if not o['pode']]
        for o in nao: out.append(f"  não agora: {o['nome']}, {o['porque'] or 'a luta não deixa'}")
        if soz: out.append('  valem sozinhas: ' + ' · '.join(f"{_nm(HB.nome(k))} ({TB.faz(k, HB.g(f, k))})" if k in TB.FAZ else _nm(HB.nome(k)) for k in soz))
    return out
