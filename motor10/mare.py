#!/usr/bin/env python3
"""mare.py — MOTOR 10: O MUNDO MÁGICO (a etapa do Dia 310; o contrato: projeto/etapa_310/DESENHO.md, seção 6; a regra: projeto/etapa_310/regra_mundo.md).

O jogador disse: "esse save é muito medieval e pouco mágico, não se tem poção de cura, muitos magos, muitas classes diferentes". Este módulo põe a magia na gente do mundo, e é o mesmo
código nos dois caminhos:
  O MUNDO NOVO: o gera.py chama `gente_nova` (a gente da magia que falta em cada lugar), `magia_da_vida` (os truques, o voto, o laço, a dívida) e `pocoes` (a curandeira do lugar
    sem botica) logo depois dos rivais, com a sorte própria (a semente e a pessoa): o acaso do gerador não anda por causa delas.
  O MUNDO QUE JÁ EXISTE: A MARÉ. Na noite em que a Mana subiu nas pedras, quem tinha jeito acordou sabendo um truque, as boticas aprenderam a cura, e a gente dos ermos desceu à
    estrada. `efeitos_entrada_magia(E)` devolve os eventos, na ordem; a gente que o personagem conhecia segue quem era: só ganha o truque, a classe que lhe serve se não tinha e,
    quem já seguia uma tradição sem voto, laço ou dívida escritos, o que faltava escrever. A de quem ele nunca viu pode acordar com outra classe, se a dela era a de meio mundo (nomes_novos).
A prata não nasce: a de quem chega sai do estoque do lugar. Quem sabe o quê sai da semente e da pessoa (estado.sorte_fixa): o mesmo mundo, a mesma gente.

  python3 mare.py ver              quanta gente viva sabe truque e magia de luta, por lugar (não grava nada)
"""
import copy, re, sys
import tabelas as T
import tabelas_mundo as M
import tabelas_magia as TM
import tabelas_magia_mundo as W
import tabelas_regiao as R
import tabelas_povos as TP
import nomes as NM
import estado


def vale(E): return ((E.get('mundo') or {}).get('oculto') or {}).get(W.MARCO_MARE) is not None
def _r(E, *chave): return estado.sorte_fixa(E, 'mare|' + '|'.join(str(x) for x in chave))
def _mao(p, c): m = p.get('maestria'); return (m.get(c, 0) or 0) if isinstance(m, dict) else 0
def _vivos(E): return sorted((k, p) for k, p in E['gente'].items() if isinstance(p, dict) and p.get('estado', 'vivo') == 'vivo' and not p.get('jogador'))


# ---------- o que uma pessoa sabe ----------
def sabe_truque(p): return any(T.FEITICOS.get(f, {}).get('grau') == 0 for f in p.get('feiticos') or [])


def arte_de(p):
    """as Artes que a pessoa sabe (a magia do guerreiro: a habilidade do catálogo com `arte`; a lista é vazia onde o catálogo não as tem)"""
    import tabelas_habilidades as H
    return [k for k in p.get('habilidades') or {} if k in H.ARTES_DE_ANTES and (H.HABILIDADES.get(k) or {}).get('arte')]      # (a equipe, novas e catálogo) as 24 das árvores de arma: a técnica de ofício, o gesto e o Romper a Linha (que vem da classe de manha) não são a magia do guerreiro, e quem os sabe não entra nesta conta nem perde a vez no sorteio da Arte


def de_mestre(p):
    """das Artes que sabe, todas vêm de ser ele o mestre delas (mestres.py: um por Arte no mundo): fora da conta de 'uma em cinco'"""
    A = arte_de(p); return bool(A) and not p.get('rival') and all((p['habilidades'][a] or {}).get('origem') == 'mestre' for a in A) and not any(T.FEITICOS.get(f, {}).get('grau', 0) >= 1 for f in p.get('feiticos') or [])


def sabe_luta(p):
    """sabe magia que serve na luta: um feitiço de grau 1 ou mais, ou uma Arte"""
    return any(T.FEITICOS.get(f, {}).get('grau', 0) >= 1 for f in p.get('feiticos') or []) or bool(arte_de(p))


def lista(E, pid, trad, mao, n=None):
    """A LISTA DE FEITIÇOS de quem segue uma tradição: função pura da semente e da pessoa. Um da base da tradição, sempre; os outros, sorteados entre os que a mão alcança (ninguém
    nasce sabendo o que teria de lançar forçado); a luz, quase sempre. `n`: quantos de grau 1 para cima (o aprendiz: um)."""
    r = _r(E, 'lista', pid, trad); mao = max(2, mao); degrau = max(k for k in W.LISTA_QUANTOS if k <= mao)
    cabem = [f for f, d in T.FEITICOS.items() if d['de'] == trad and 1 <= d['grau'] < W.GRAU5_GRAU and TM.MAO[d['grau']] <= mao and not d.get('base') and not d.get('var')]      # (variedade) var: o feitiço da etapa tem lugar certo, e não cai em sorteio
    cena = [f for f in cabem if f in TM.TF.CENA]; cabem = [f for f in cabem if f not in cena]      # (a segunda leva) os de cena, à parte
    out = [r.choice([f for f in W.LISTA_BASE[trad] if f in cabem])]; resto = [f for f in cabem if f not in out]; r.shuffle(resto)
    quer = n if n is not None else r.randint(*W.LISTA_QUANTOS[degrau])
    if n is not None: resto = [f for f in resto if T.FEITICOS[f]['grau'] == 1]; out = [r.choice([f for f in cabem if T.FEITICOS[f]['grau'] == 1])] if n == 1 else out
    out += resto[:max(0, quer - len(out))]
    if n is None: r.shuffle(cena); out += cena[:r.randint(*W.LISTA_CENA[degrau])]
    luz = r.random() < W.LUZ_CHANCE.get(degrau, 1.0)
    return (['luz'] if luz else []) + [f for f in T.FEITICOS if f in out]


def truques(E, pid, p):
    """OS TRUQUES DA CASA que esta pessoa sabe (grau 0): função pura da semente e da pessoa; o papel puxa o dele. [] para quem não tem jeito"""
    r = _r(E, 'truque', pid); C = W.TRUQUE_CHANCE
    ch = C['tradição'] if p.get('tradicao') else C['criança'] if p.get('papel') == 'criança' else C['rival'] if p.get('rival') else C['gente']
    if r.random() >= ch: return []
    puxa = W.TRUQUE_PAPEL.get(p.get('papel'), ()); peso = {f: W.TRUQUE_PUXA if f in puxa else 1 for f in T.TRUQUES}; out = []
    for _ in range(2 if r.random() < W.TRUQUE_DOIS else 1):
        f = r.choices(list(peso), list(peso.values()))[0]; out.append(f); peso.pop(f)
    return [f for f in T.TRUQUES if f in out]


def compromisso(E, pid, trad, lid, luta=False, ermo=None, fio=False, novo=False):
    """O QUE A TRADIÇÃO PEDE de quem a segue: a fé, o voto (num santuário: o do lugar, ou o mais perto); o verde, o laço (com o ermo mais perto, ou `ermo`); o pacto, a dívida.
    `luta`: quem vive dela não faz o voto da pobreza; `fio`: quem anda com arma de corte ou de ponta não faz o da lâmina;
    `novo`: quem acaba de entrar no pacto (o berço do personagem) deve o que o pacto abre.
    Devolve {campo: valor} (vazio no arcano, que só pede estudo). A gente de antes nascia sem isto, e a lei da magia (magia_mundo.poder) não a deixava lançar."""
    r = _r(E, 'compromisso', pid); dia = E['relogio']['dia']; L = E['lugares']; l = L[lid]
    perto = lambda xs: min(sorted(xs), key=lambda k: (L[k].get('x', 0) - l.get('x', 0)) ** 2 + (L[k].get('y', 0) - l.get('y', 0)) ** 2) if xs else None
    if trad == 'fé':
        s = perto([k for k, x in L.items() if x.get('santuario') is not None and x.get('pop')]) or lid
        vs = [x for x in W.VOTO_DE if not (luta and x[0] == 'pobreza') and not (fio and x[0] == 'lâmina')]
        return dict(voto=dict(qual=r.choices([a for a, _ in vs], [b for _, b in vs])[0], santuario=s, dia=dia))
    if trad == 'verde':
        e = ermo or perto([k for k, x in L.items() if x.get('tipo') == 'ermo'])
        return dict(laco=dict(ermo=e, dia=dia)) if e else {}
    if trad == 'pacto': return dict(divida=W.PACTO_ABRE if novo else r.randint(*W.DIVIDA_GENTE))
    return {}


def _de_fio(E, pid): return any(it.get('dono') == pid and it.get('tipo') == 'arma' and it.get('uso') and T.FAMILIAS.get(it.get('familia'), {}).get('golpe') in W.VOTO_LAMINA for it in E['itens']['itens'].values())


def artes_do_catalogo():
    import tabelas_habilidades as H
    return sorted(k for k, h in H.HABILIDADES.items() if h.get('arte') and k in H.ARTES_DE_ANTES)      # (a equipe, novas) as 24 das árvores de arma: o rival que já tem a dele não a troca


def arte(E, pid, p):
    """A ARTE do guerreiro (o gancho com a parte das Artes): o rival de arma com a mão que ela pede (ARTE_MAO), uma vez em ARTE_FRACAO, sabe uma das do catálogo.
    Devolve os efeitos ([] sem Artes no catálogo, ou sem uma que sirva)."""
    import habilidade, talento, tabelas_habilidades as H
    ks = artes_do_catalogo()
    if not ks or not p.get('rival') or p.get('tradicao') or arte_de(p): return []
    r = _r(E, 'arte', pid)
    if r.random() >= W.ARTE_FRACAO: return []
    serve = []
    for k in ks:
        c = habilidade.caminho_hab(p, k)
        org = habilidade._origem_de(k, ('mestre', 'licao', 'livro', 'estalo', 'arte'))
        if org and talento.mao_no(p, c) >= W.ARTE_MAO.get(H.HABILIDADES[k].get('porte'), max(W.ARTE_MAO.values())): serve.append((k, org))
    if not serve: return []
    k, org = r.choice(serve)
    return [['pessoa', pid, 'habilidade', 'aprende', dict(chave=k, origem=org, grau=min(1, H.ORIGEM_TETO.get(org, 1)))]]


def magia_da_vida(E):
    """a magia que cada um traz da vida, em quem está vivo e não é o personagem: {pid: efeitos} (os truques; o voto, o laço ou a dívida que falta a quem já segue uma tradição)"""
    out = {}
    for pid, p in _vivos(E):
        ef = []; tem = p.get('feiticos') or []
        if not any(f in T.TRUQUES for f in tem): ef += [['pessoa', pid, 'feitico', 'aprende', f] for f in truques(E, pid, p) if f not in tem]
        t = p.get('tradicao')
        if t:
            falta = {'fé': not isinstance(p.get('voto'), dict), 'verde': not isinstance(p.get('laco'), dict), 'pacto': not p.get('divida')}.get(t)
            if falta: ef += [['pessoa', pid, c, 'poe', v] for c, v in compromisso(E, pid, t, p['lugar'], luta=bool(p.get('rival')), fio=_de_fio(E, pid)).items()]
        if ef: out[pid] = ef
    return out


# ---------- a gente nova ----------
class Povoa:
    """a gente da magia que falta em cada lugar. `ap(ef, texto, onde, quem)` aplica um evento "gera" (o do gerador, ou o da Maré, que os guarda)"""
    def __init__(self, E, ap, usados=()):
        self.E = E; self.ap = ap; self.r = _r(E, 'gente'); self.novos = []
        usados = set(usados) | {NM._sem_acento(p['nome'].split()[0]) for p in E['gente'].values() if isinstance(p, dict)} | {NM._sem_acento(p['nome']) for p in E['gente'].values() if isinstance(p, dict)}
        self.N = NM.Nomes(self.r, usados)

    def nome(self, povo, mulher=None):
        """um nome que ninguém tem; `mulher`: a bruxa e a benzedeira do povo humano levam nome de mulher (o texto diz "a bruxa")"""
        if povo == 'humano' and mulher is not None:
            i = NM.HUMANO_DADO.index('Alba'); L = NM.HUMANO_DADO[i:] if mulher else NM.HUMANO_DADO[:i]
            return self.N._novo(lambda: self.r.choice(L))
        return self.N.gente(povo)

    def povo_de(self, lid):
        x = self.r.random(); soma = 0
        for k, f in (self.E['lugares'][lid].get('povos') or {}).items():
            soma += f
            if x < soma: return k
        return 'humano'

    def nasce(self, papel, lid, trad=None, mao=None, sobre=None, mestre=None, ermo=None, nivel=None, querer=None, mulher=None):
        """uma pessoa nova: o registro do papel (tabelas_regiao.PAPEL), com a tradição e a mão dadas, a lista de feitiços da semente, o voto, o laço ou a dívida, as peças e a prata
        (que sai do lugar). `mestre`: de quem é aprendiz. `sobre`: o dizer, ou {True: o da mulher, False: o do homem}. Devolve o id."""
        import gera, gente, pessoas, vila_teste, talento, dons
        from itens import item
        E, r = self.E, self.r; nv, molde, grau, ma, prata, pecas, mag = R.PAPEL[papel]; l = E['lugares'][lid]
        povo = self.povo_de(lid); nome = self.nome(povo, mulher); pid = gera.slug(nome.split()[0], set(E['gente'])); nivel = nivel or r.randint(*nv); ma = dict(ma)
        if mag and trad is None: trad = mag['tradicao']
        if trad:
            for t in T.TRADICOES:
                if t != trad: ma.pop(t, None)
            ma[trad] = mao or ma.get(trad, 2)
            molde = {'arcano': 'mago', 'fé': 'clérigo', 'verde': 'druida', 'pacto': 'bruxa'}[trad]
            pecas = [x for x in pecas if x[0] != 'foco'] + ([('foco', R.FOCO_DE[trad], (0, 1) if ma[trad] >= 4 else (0, 0), None, 'foco')] if not any(x[0] == 'foco' and x[1] == 'varinha' and trad == 'arcano' for x in pecas)
                                                            else [x for x in pecas if x[0] == 'foco'])
        at = pessoas.padrao(nome, nivel, molde=molde)['atributos']
        for k, v in (TP.POVOS[povo].get('mods') or {}).items(): at[k] += v
        tem = l['estoque'].get('prata', 0); leva = min(r.randint(*prata), int(tem * R.CHEGA_PRATA))      # a prata não nasce: a de quem chega sai do lugar, e nunca mais que a fração dele
        vida = TP.POVOS[povo]['vida']; moco = mestre is not None
        dela = gente._dela(dict(nome=nome, povo=povo))
        if isinstance(sobre, dict): sobre = sobre[dela]
        elif sobre is None and dela: sobre = R.SOBRE_ELA.get(papel)
        reg = dict(nome=nome, nivel=nivel, atributos=at, lugar=lid, grau_oficio=grau, maestria=ma, treino=vila_teste.treino_da_mao(ma), moedas=0,
                   sobre=sobre or R.SOBRE.get(papel, papel).format(lugar=l['nome'], casa=''), papel=papel, idade=vida[0] + round((vida[1] - vida[0]) * r.uniform(*R.IDADE_MAGIA['aprendiz' if moco else 'mestre'])))
        if povo != 'humano': reg['povo'] = povo
        if trad:
            reg.update(tradicao=trad, feiticos=lista(E, pid, trad, ma[trad], n=W.LISTA_APRENDIZ if moco else None))
            reg.update(compromisso(E, pid, trad, lid, ermo=ermo, fio=any(x[0] == 'arma' and T.FAMILIAS[x[1]]['golpe'] in W.VOTO_LAMINA for x in pecas)))
        if querer: reg['querer'] = dict(o_que=querer)
        if mestre: reg['lacos'] = {mestre: 'mestre'}
        reg = dons.nasce(E, pid, talento.nasce(E, pid, reg)); ef = [['pessoa', 'nasce', pid, reg]]
        if leva: ef += [['estoque', lid, 'prata', 'soma', -leva], ['pessoa', pid, 'moedas', 'soma', leva]]
        if mestre: ef.append(['pessoa', mestre, f'lacos.{pid}', 'poe', 'aprendiz'])
        s0 = E['itens']['seq']; usos = []; miudo = TP.POVOS[povo]['corpo'] == 'miúdo'
        for tipo, qual, cr, cobre, uso in pecas:
            c = r.randint(*cr); kw = dict(familia=qual) if tipo == 'arma' else dict(forma=qual) if tipo == 'foco' else dict(material=qual, cobre=cobre, **({'talhe': 'miúdo'} if miudo else {})) if tipo == 'armadura' else {}
            dito = {'arma': (qual or '').capitalize(), 'foco': (qual or '').capitalize(), 'armadura': f'Armadura de {qual}'}.get(tipo, tipo.capitalize())
            ef.append(['item', 'nasce', item(tipo, c, f'{dito} de {nome}', dono=pid, **kw)]); usos.append(uso)
        ef += [['item', f'i{s0 + i + 1:04d}', 'uso', 'poe', u] for i, u in enumerate(usos) if u]
        self.ap(ef, f"{nome}, {reg['sobre']}", lid, [pid]); self.novos.append(pid); return pid

    def aprendiz(self, mestre, querer=None):
        """um aprendiz de magia: a mão de Iniciante na tradição do mestre, um feitiço de grau 1 e o laço com ele"""
        m = self.E['gente'][mestre]; t = m['tradicao']; nv, mao = R.APRENDIZ_MAGIA
        return self.nasce('aprendiz', m['lugar'], trad=t, mao=mao, sobre=f"aprendiz de {m['nome']}; estuda {dict(arcano='o arcano', fé='a fé', verde='o verde', pacto='o pacto')[t]}",
                          mestre=mestre, nivel=self.r.randint(*nv), ermo=(m.get('laco') or {}).get('ermo'), querer=querer)

    def tudo(self):
        E, r = self.E, self.r; L = E['lugares']; ermos = [k for k, l in L.items() if l.get('tipo') == 'ermo']
        aqui = lambda lid, papel: [k for k, p in _vivos(E) if p.get('lugar') == lid and p.get('papel') == papel]
        for lid, l in list(L.items()):
            if not l.get('pop'): continue
            for papel, q in R.MAGIA_LUGAR.get(l.get('tipo'), []):
                for _ in range(q - len(aqui(lid, papel))):
                    trad = mao = None; mulher = True if papel == 'benzedeira' else None; sobre = None
                    if papel == 'benzedeira' or (papel == 'curandeiro' and r.random() < W.CURANDEIRO_MAGO):
                        trad = 'verde' if r.random() < R.VERDE_NO_LUGAR_DA_FE and ermos else 'fé'; mao = r.choice(R.MAO_LUGAR[trad]) if len(R.MAO_LUGAR[trad]) > 1 else R.MAO_LUGAR[trad][0]
                    if papel == 'mago': mulher = r.random() < R.MAGA_CHANCE; sobre = {k: v.replace('de {lugar}', estado.de_nome(l['nome'])) for k, v in R.SOBRE_TORRE.items()}
                    self.nasce(papel, lid, trad=trad, mao=mao, mulher=mulher, sobre=sobre)
            if l.get('tipo') in R.TORRE:                    # a torre: os aprendizes do mago do lugar
                for mg in aqui(lid, 'mago')[:1]:
                    if E['gente'][mg].get('tradicao') != 'arcano': continue
                    n = sum(1 for k, t in (E['gente'][mg].get('lacos') or {}).items() if t == 'aprendiz' and (E['gente'].get(k) or {}).get('estado') == 'vivo')
                    for _ in range(R.TORRE_APRENDIZES - n): self.aprendiz(mg)
        usados = set()
        for papel, q, habs in R.MAGIA_ERMO:                 # a gente dos ermos: mora no lugar de povo colado no ermo dela
            tem = [k for k, p in _vivos(E) if p.get('papel') == papel]
            livres = sorted((e for e in ermos if e not in usados and self.colado(e)), key=lambda e: (habs.index(L[e].get('habitat')) if L[e].get('habitat') in habs else 9, _r(E, 'ermo', papel, e).random()))
            for e in livres[:max(0, q - len(tem))]:
                usados.add(e); lid = self.colado(e); trad = 'pacto' if papel == 'bruxa' else 'verde'; mulher = papel == 'bruxa'
                qs = R.QUERER_ERMO[papel]
                m = self.nasce(papel, lid, trad=trad, mao=R.MAO_ERMO, sobre=R.SOBRE_ERMO[papel].format(ermo=estado.de_nome(L[e]['nome'])), ermo=e, mulher=mulher, querer=r.choice(qs).format(ermo=L[e]['nome'], em=estado.em(E, e)))
                self.aprendiz(m)
        return self.novos

    def colado(self, e):
        """o lugar de povo colado no ermo (a aldeia, o posto ou a vila antes da cidade), ou None"""
        L = self.E['lugares']; xs = [k for k in L[e].get('vizinhos') or [] if (L.get(k) or {}).get('pop')]
        return min(xs, key=lambda k: (('aldeia', 'vila', 'posto', 'cidade', 'capital').index(L[k]['tipo']) if L[k].get('tipo') in ('aldeia', 'vila', 'posto', 'cidade', 'capital') else 9, xs.index(k))) if xs else None


def gente_nova(E, ap, usados=()):
    """a gente da magia que falta em cada lugar (tabelas_regiao.MAGIA_LUGAR, TORRE, MAGIA_ERMO), por eventos "gera". Devolve os ids, na ordem"""
    return Povoa(E, ap, usados).tudo()


# ---------- as poções ----------
def pocoes(E, lid):
    """os efeitos que põem A POÇÃO DE CURA no lugar: a botica do tipo dele (LUGARES), com a produção das que ela faz para o povo e o estoque no alvo; no lugar sem botica (a aldeia, o
    posto), a curandeira faz a Comum na panela, e guarda umas poucas (PANELA_TEM). O que já há de mais fica. [] se o lugar já está assim."""
    import mercado, tabelas_mercado as C
    l = E['lugares'][lid]; pop = mercado.povo(E, lid); est = l.get('estoque') or {}; prod = l.get('produz') or {}; ef = []
    if not pop or l.get('tipo') not in R.LUGARES: return []
    bot = R.LUGARES[l['tipo']][4]; tem = l.get('botica'); r = _r(E, 'pocoes', lid)
    if bot is not None:
        if (tem if isinstance(tem, int) else -1) < bot: ef.append(['lugar', lid, 'botica', 'poe', bot])
        faz = W.BOTICA_FAZ[max(bot, tem if isinstance(tem, int) else 0)]
        quer = {M.materia(n, c): max(C.ALVO_MIN, round(C.alvo_dias(M.materia(n, c)) * pop * C.consumo(M.materia(n, c)))) for n in W.POVO_POCOES for c in range(faz + 1) if C.consumo(M.materia(n, c))}
    else: quer = {M.materia(n, 0): r.randint(*W.PANELA_TEM[n]) for n in W.PANELA_FAZ}
    for bem, q in quer.items():
        c = round(pop * C.consumo(bem) * (1 if bot is not None else W.PANELA_SOBRA), 4)
        if c and prod.get(bem, 0) < c: ef.append(['lugar', lid, 'produz.' + bem, 'poe', c])      # a botica (ou a panela) repõe o que o povo gasta
        if q > est.get(bem, 0): ef.append(['estoque', lid, bem, 'soma', q - est.get(bem, 0)])
    return ef


# ---------- A MARÉ: a entrada no save que já existe ----------
def efeitos_entrada_magia(E):
    """A MARÉ. Devolve [(tipo de evento, efeitos, texto)], na ordem em que se aplicam: o marco; a gente que desceu à estrada (os "gera", segredo do Mestre até a cena); a gente viva que
    acordou sabendo um truque, com a memória; as poções; as classes e as habilidades da gente nova e de quem estava sem classe; e a notícia, que todo mundo ouviu.
    Os eventos se montam numa CÓPIA de E, um sobre o outro (E não muda): quem os aplica os aplica logo, nesta ordem e sem outro que crie item no meio (as peças levam o número da vez).
    Recusa rodar duas vezes."""
    if not (E.get('mundo') or {}).get('meta'): sys.exit('este mundo não tem região: a Maré é do mundo novo')
    if vale(E): sys.exit(f"a Maré já subiu neste save (Dia {E['mundo']['oculto'][W.MARCO_MARE]}): não roda duas vezes")
    import classe, habilidade, dons, noticias
    F = copy.deepcopy(E); dia = F['relogio']['dia']; out = []
    def ap(ef, texto, onde=None, quem=(), tipo='gera'):
        if ef and estado.aplica(F, tipo, copy.deepcopy(ef), onde=onde, quem=list(quem), texto=texto) is not None: out.append((tipo, ef, texto))
    ap([['mundo', 'oculto', W.MARCO_MARE, 'poe', dia]], 'a Noite da Maré: a Mana subiu nas pedras (o mundo mágico entra neste save)', tipo='entrada')
    seg = lambda ef, texto, onde=None, quem=(): ap(ef, 'a Noite da Maré: ' + texto, onde, quem)      # o segredo da Maré leva o nome dela no texto: o `turno.py fecha` o tira dos fatos do jogador por aí (turno.da_entrada)
    velhos = [pid for pid, _ in _vivos(F)]; novos = gente_nova(F, seg); novos += magos_na_estrada(F, seg)
    mv = magia_da_vida(F); ef = []
    for pid, xs in mv.items():
        ef += xs; ts = [x[4] for x in xs if x[2] == 'feitico']
        if ts and pid in velhos: ef.append(['pessoa', pid, 'memoria', 'junta', dict(dia=dia, de=pid, o_que=W.MARE_LEMBRA.format(o_que=' e '.join(T.nome_feitico(f) for f in ts)), peso=1)])
    ap(ef, f"a Noite da Maré: {sum(1 for xs in mv.values() if any(x[2] == 'feitico' for x in xs))} pessoas acordaram sabendo um truque da casa", tipo='mestre')
    ef = [x for lid in F['lugares'] for x in pocoes(F, lid)]
    ap(ef, 'a Noite da Maré: as boticas das vilas aprenderam a cura, e a curandeira da aldeia e do posto guarda poção', tipo='entrada')
    ef = [x for pid in novos for x in habilidade.efeitos_da_vida(F, pid) + dons.efeitos_da_vida(F, pid)]
    ap(ef, 'a Noite da Maré: a gente nova traz da vida as habilidades e os vícios do ofício')
    ef = []; fora = []
    for pid, p in _vivos(F):
        xs = arte(F, pid, p)
        if xs: ef += xs; fora.append(pid)
    if ef: ap(ef, f'a Noite da Maré: {len(fora)} guerreiros acordaram com uma Arte')
    ef, n = nomes_novos(F)                                  # a classe que meio mundo tinha: quem o personagem não conhece acorda com outra, a que lhe serve
    ap(ef, f'a Noite da Maré: {n} pessoas largaram a classe que meio mundo tinha')
    ef = classe.gente_entra(F, 'entrada')[0]
    ap(ef, 'a Noite da Maré: quem vivia do ofício sem nome para ele ganhou a classe que lhe serve', tipo='entrada')
    cap = __import__('ganchos').passa('capital', next((k for k, l in F['lugares'].items() if l.get('tipo') == 'capital'), next(iter(F['lugares']))), F)      # (variedade)
    ap(noticias.nova(F, cap, W.MARE_NOTICIA['texto'], W.MARE_NOTICIA['peso'], ('magia', 'maré'), janela=True), 'a Noite da Maré corre a região', onde=cap, tipo='noticia')
    return out


BOATO = ('ouviu falar de ', 'ouvi que ')        # a lembrança que é só boato (a fama que correu: dons.ouviu; o que se contou na taverna): quem só ouviu falar não CONHECE


def do_jogador(E):
    """todo personagem que já foi do jogador neste mundo, vivo ou morto: quem tem a cadeira agora, e os que a deixaram (o cria.nasce dá os ids "eu", "eu_2", ...; o morto perde o
    `jogador` quando o seguinte nasce ou a criação reabre, e o `_deixa_cadeira` não deixa outra marca nele: o id é o que fica)"""
    return [k for k, q in E['gente'].items() if isinstance(q, dict) and (q.get('jogador') or k == 'eu' or re.fullmatch(r'eu_\d+', k))]


def conhece(E, p):
    """a pessoa CONHECE um personagem do jogador (o de agora ou um que já morreu): guarda lembrança direta dele, tem laço com ele ou afeto por ele. O boato não conta (a fama de Ferord
    chegou a quase todo mundo: se contasse, a regra dos nomes repetidos não trocaria ninguém).
    (a revisão da etapa do Dia 310) Antes só valia quem tinha a cadeira AGORA: quem tratou com o personagem morto de antes acordava com outra classe."""
    J = do_jogador(E)
    return (any(m.get('de') in J and not str(m.get('o_que') or '').startswith(BOATO) for m in p.get('memoria') or [])
            or any(j in (p.get(c) or {}) for j in J for c in ('lacos', 'afeto')))


def nomes_novos(E):
    """(só a Maré) A CLASSE QUE MEIO MUNDO TEM: até a etapa do Dia 310 a classe saía sempre a primeira que servia (no save do jogador, 22 Guarda-Linhas em 133). De cada classe Comum ou Incomum com mais
    de MARE_REPETE vivos, os que passam disso, e que o personagem nunca conheceu, largam a classe (com as habilidades dela); a de agora vem no evento seguinte, pela mesma regra do mundo novo.
    Devolve (efeitos, quantos)"""
    import classe
    ef = []; n = 0; de = {}
    for pid, p in _vivos(E):
        c = p.get('classe')
        if isinstance(c, dict) and c.get('rar') in ('Comum', 'Incomum') and not isinstance(p.get('classe2'), dict): de.setdefault(c['chave'], []).append((pid, p))
    for k, xs in sorted(de.items()):
        sai = [(pid, p) for pid, p in xs if not conhece(E, p)]; sai.sort(key=lambda x: _r(E, 'classe', x[0]).random())
        for pid, p in sai[:max(0, len(xs) - W.MARE_REPETE)]:
            ef += [['pessoa', pid, 'habilidade', 'esquece', h] for h in classe._h_da(p, k)] + [['pessoa', pid, 'classe', 'deixa', None]]; n += 1
    return ef, n


def magos_na_estrada(E, ap):
    """"a gente dos ermos desceu à estrada": os aventureiros de magia que chegam com a Maré, um de cada tradição, enquanto a região não passa dos 40 rivais (rivais.um_novo)"""
    import rivais
    vagas = max(0, 40 - len(rivais.rivais(E))); out = []; r = _r(E, 'estrada')
    for t in r.sample(sorted(T.TRADICOES), len(T.TRADICOES))[:vagas]:
        pid = rivais.um_novo(E, r, NM.Nomes(r, [p['nome'] for p in E['gente'].values()]), trad=t, faixa=R.MARE_NIVEL, ap=ap)
        if pid: out.append(pid)
    return out


# ---------- a conta (o Mestre e as provas) ----------
def conta(E):
    """quanta gente viva (sem o personagem) sabe truque e magia de luta: dict(n, truque, luta) em número"""
    G = [p for _, p in _vivos(E)]
    return dict(n=len(G), truque=sum(map(sabe_truque, G)), luta=sum(map(sabe_luta, G)), mestre=sum(map(de_mestre, G)))      # mestre: dos de luta, os que só o são por ensinarem uma Arte (mestres.py)


def ver(E):
    c = conta(E); n = max(1, c['n']); L = [f"{c['n']} pessoas vivas com nome: {c['truque']} sabem um truque ({c['truque'] / n:.0%}), {c['luta']} sabem magia que serve na luta ({c['luta'] / n:.0%}; {c['mestre']} deles só por serem o mestre de uma Arte)."]
    for lid, l in E['lugares'].items():
        if not l.get('pop'): continue
        G = [p for _, p in _vivos(E) if p.get('lugar') == lid]
        L.append(f"- {l['nome']} ({l.get('tipo')}): {len(G)} com nome, {sum(map(sabe_truque, G))} de truque, {sum(map(sabe_luta, G))} de luta · cura Comum no lugar: {l['estoque'].get('cura:0', 0):g}, Incomum: {l['estoque'].get('cura:1', 0):g}")
    return '\n'.join(L)


if __name__ == '__main__':
    if sys.argv[1:] != ['ver']: print(__doc__); sys.exit()
    print(ver(estado.carrega()))
