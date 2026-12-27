# PLANO DA ÁREA 11 · LUTA (a cena, a índole, a fala)

Cópia: `/tmp/claude-0/s/862519917718/scratchpad/wt/a11/motor10` (tudo abaixo é relativo a ela; nunca `/home/user/ferir/motor10`).
O QUE fazer está em `projeto/etapa_variedade/areas/11_luta.md` ("D" + seção: D3.2). Aqui está o COMO. Onde brigam, vale este (marcado **[muda]**, com o motivo).
Segredo: só em `areas/11_SO_O_MESTRE.md` ("SM" + seção). Nada dele em comentário, evento que o jogador lê, prova impressa ou relatório.
Os números de linha foram conferidos no commit `1261294`; se a linha andou, procure o nome da função.

# 0. O QUE VALE PARA AS TRÊS PARTES

## 0.1 Donos
| módulo | parte | `main`? | em MODULOS? | quem o importa |
|---|---|---|---|---|
| `cena.py`, `tabelas_cena.py`, `provas_cena.py` | 1 | sim | já está (`ganchos.py:41`, `tabelas_mundo.py:177`) | o motor |
| `indole.py`, `tabelas_indole.py`, `provas_indole.py` | 2 | sim | já está | o motor |
| `cena_fala.py`, `tabelas_cena_fala.py`, `provas_cena_fala.py` | 3 | **não** | **não** | `cena`, no topo |

- `cena` importa `cena_fala` no topo. `cena_fala` e `indole` importam `cena` **só dentro de função**; `cena` importa `indole` só dentro de função. `indole` e `cena_fala` um ao outro: só dentro de função.
- **`cena_fala` não usa `@G.em` em ponto nenhum.** Quem pendura é a `cena`, que o chama pelos nomes do §0.2. Assim um ponto nunca tem duas respostas da mesma área.
- CLI: `if __name__ == '__main__': import cena; cena.comando(sys.argv[1:])` (o arquivo rodado é uma cópia `__main__`, e `ganchos.em` já ignora os `@G.em` dela). Igual em `indole.py`.
- Nomes que o motor acha sozinho no módulo principal: `virada bloco casa vestiu pode_vestir voce mesa so_mestre retomar recusa_fecha registra`. Só os use para isso. A primeira linha de cada um: `if not G.vale(E): return` (ou `return []`). **`mesa` e `voce` são só da `cena`** (juntam as linhas das três). `virada` e `so_mestre`: cada principal a sua; a da `cena` chama `cena_fala.dia(E)`.
- O `cena.registra(k, dict)` do D3.1 chama-se **`cena.nova_coisa(k, dict)`** (contrato, l.128): `registra(E)` é do quadro.
- **[muda] divisão do D11:** `medir` e a índole ficam em `indole`; `falar, amarrar, acabar, tomar, de chapa`, os vivos e a palavra em `cena_fala`; `mexer, pular, trabalhar, quero` e os objetivos em `cena`. Os nomes públicos combinados com as outras áreas (`indole.destino`, `indole.quebrou`) continuam em `indole`, como passagem: `def destino(*a, **k): import cena_fala; return cena_fala.destino(*a, **k)`.
- Não se edita arquivo de outra área. Em arquivo do motor, só o que o §2.8 manda (`luta.py` 2 linhas, `leitura.py`, `provas_ceu.py`, `provas_leitura.py`), da parte 2.
- Entrega também: `projeto/etapa_variedade/regras/11_luta.md` (o texto da regra e as linhas do GUIA; cada parte escreve a sua seção; sem segredo).

## 0.2 Assinaturas fechadas (mudar uma é avisar as outras duas)
```python
# ===== cena (parte 1) =====
poe(S, coisas)                       # coisas: ['braseiro@1', dict(k='lustre', x=2, x2=0, de='B', sabe=True)...]; preenche S['cena']. O banco e o cenário usam a mesma
coisa(S, id) -> dict | None ;  na(S, x, k=None) -> [coisa]        # as inteiras da casa x
do_lugar(E, LID, tipo=None) -> [dict(k, x, x2, nome, oculta, fixa...)]   # até 4, já com o que mudou
lid_de(E, pid, C=None) -> (LID, tipo)
atras(S, e, dx=None) -> None|'parede'|'vao'|chave                 # feras.py:376 chama com 2 argumentos: dx None = para trás dele
separa(S, a, b) -> bool ;  veda(S, a, b) -> bool                  # não alcança andando · nem golpe, tiro ou feitiço passam (só a porta trancada)
tapa(S, f) -> bool ;  barrado(S, f, dx) -> coisa | None
preve(S, casas, de=None, ess=None, mexeu=(), casas_sai=4, bicho=True) -> (pegos, [(f, nx)])     # PURA: a tela, o robô e a `pega` leem daqui
pega(S, casas, ...os mesmos...) -> pegos                   # move os atentos
peso(S, f, e, m, p, que, queima=False) -> dano                    # lei 2; aplica
mexe(S, f, id, dx=None, alvo=None, longe=False) -> bool           # faz o uso, sem gastar ação nem conferir distância se longe=True
usa_robo(S, f, forca=False) -> ac | None                          # forca: o plano `chao` e o ponto `de='B'`
sem_altar(S, f, limpos) -> limpos                                 # a lista sem quem o altar guarda DESTE f
nova_coisa(k, d)
acordo(S, k, txt)                                                 # S['acordo']=k; S['fim']='impasse'; diz
chama(S, lado, n, em, quem='', nivel=None)                        # reforço: entra em `em` rodadas (chifre, sino, tempo). O dado e a conta do lugar são de quem chama
quer(S, k, lado='A', **mais)                                      # põe S['obj']
chance2(precisa) -> float ;  rola2() -> int                       # 2d20 que explodem: a conta exata e o dado (luta.D)
segue(S, f, ac, diz) ;  vai_ate(S, f, x) -> 'chegou'|'andou'|'nao'
degrau(S) -> int                                                  # S.get('degrau', 9): no banco, tudo aberto
aprende_ef(E, pid, chave, txt) -> [ef]                            # caderno, sem repetir página que já há
# ===== indole (parte 2) =====
poe(S, ind=None, plano=None, obj=None, lado='B', cabo=None, mo='soldo', gesto=None)  # ind: {nome: chave}
de(S, nome) -> chave | None ;  cabo(S, lado='B') -> lutador | None ;  motivo(S) -> chave
fala_resp(S, alvo, jeito, extra) -> 0|1|-1|2|'x'                  # a coluna do RESPONDE já resolvida para AGORA (o avesso calado = 0)
tira(S, f, estado, txt=None, golpe=False, quite=False) -> bool    # a ÚNICA porta de saída da área
vira(S, f, txt=None)                                              # muda de lado
ouviu(S, alvo, jeito, passou, sobra, quem)                        # depois da fala: vira indole (RESPONDE 'x' = +2 de coragem até o fim...)
quer_dinheiro(S, alvo) -> int                                     # 2 por nível, o dobro inteiro (D4)
sabe(E, k) -> bool                                                # página hab/ind-K
sabe_S(S, k) -> bool                                              # S['sabe'] (posto no cenário, sem E)
solto_ef(E, n, ind, mo, onde, como, ja=()) -> [ef]                # entra no rol `soltos` (12, o mais velho sai)
verdade(E, mo, LID) -> str                                        # a frase da verdade do motivo (texto público; o segredo por tabelas_segredo)
destino, quebrou                                                  # passagens para cena_fala
# ===== cena_fala (parte 3): os nomes que a `cena` chama dos ganchos dela =====
cenario(E,S,C) abre(S) turno(S,f) decide(S,f,pagou) ordem(S,f,txt) acao(S,f,ac) recusa(S,f,ac) opcoes(S,f) lugar(S) linha(S,f)
fixo(S,f,qual,w,alvo) dano(d,S,a,e,w) cai(S,e,dano) caiu(S,e) golpeou(S,a,e,w,dano,parte) feiticou(S,a,e,dano,k,el) ato(S,f,ac)
fecha(S) esconde(S,o) volta(E,S,f,pid,ja) depois(E,S) bloco_ef(E,pid,esforco,dorme) chega(E,pid) dia(E) conta_fala(E,pid,ouvinte,degrau,jeito)
linha_mesa(E) linhas_mestre(E) efeitos_entrada(E)
# e os públicos
destino(E, pid, nome, chave, preco=None) -> ([efeitos], [linhas]) ;  quebrou(E, lid) -> bool ;  quebra_palavra(S, f, alvo, por)
c_presos(E,a) c_pergunta(E,a) c_destino(E,a) -> str               # `indole.comando` os chama
sem_olho(S, f) -> bool                                            # o insultado que não olha: a `cena._atento` o conta como quem já agiu
fala(S, f, jeito, alvo, extra=None, robo=False) -> bool ;  conta(S, f, jeito, alvo, extra=None) -> dict | None
```
A `cena` chama os da fala por `_F('ordem', S, f, txt)`: `fn = getattr(cena_fala, nome, None); return fn(*a) if fn else None`. Assim cada parte roda sem a outra. Enquanto o vizinho não chega: arquivo vazio com `poe/de/tira/...` devolvendo `None`/`[]`, só na sua cópia de trabalho, **não entregue**. Na junção, a prova confere que todo nome desta lista existe (CN0).

## 0.3 Os campos
**Na luta (S vira JSON a cada comando: nada de tupla que se compare com `is`, chave int, set, objeto; leia sempre com `.get`; guarde NOMES, nunca o lutador).**
| campo | dono | o que é |
|---|---|---|
| `S['cena']`, `S['parede']={'A':x,'B':x}`, `S['cena_usos']={'A':n,'B':n}`, `S['cena_lid']=[LID,tipo]`, `S['conta']=[[k,quem,id]]` | cena | D3.1; a casa da parede de cada lado (só o que tem `sem_saida`); usos do robô; o que foi quebrado e por quem |
| `S['chega']=[dict(lado,n,r,quem,nivel)]`, `S['obj']`, `S['degrau']`, `S['degrau_novo']`, `S['lutou_gente']` | cena | reforços a caminho; D9; a escada (§1.9) |
| `S['acordo']` | cena.acordo (todos o chamam) | contrato, l.99 |
| `S['ind']=dict(cabo,mo,rende,teme)`, `S['plano']`, `S['fora']=[pessoa]`, `S['cartas']`, `S['sabe']=[chaves]` | indole | D5.1, D6.2; os que esperam fora; quantas cartas o bando já gastou (lei 5: a cena soma 1 quando põe `de='B'`); as páginas que o personagem tem |
| `S['fala']=dict(n={'A':0,'B':0}, ditas=[[r,quem,jeito,alvo,passou]], tregua=None, parou=False, prom=[], bolsa={})`, `S['cena_fala']={nome:{...}}` | cena_fala | a conta das falas; o que se sabe de cada um (D11, 1a linha) |
| `S['rendido_morto']`, `S['poupou']` | cena_fala | listas de `[quem, nome]` (nomes; `marcas_var.py:690` e `lacos_var.py:1995` já leem assim) |
| `f['pende']=[rodada,id]`, `f['olho']`, `f['cena_r']`, `f['cena_andou']=[r,casas]` | cena | |
| `f['ind']=dict(k,ess,visto,moral0,calado,gesto,...)`, `f['lado0']`, `f['quite']`, `f['artes_vistas']` | indole | |
| `f['atado']`, `f['chapa']`, `f['chapa_agora']`, `f['nome_dito']`, `f['hesita']`, `f['refem']` | cena_fala | |

**No mundo (tudo por `estado.aplica`; `mundo.oculto[chave]`, chave sem ponto).**
| campo | dono | prazo |
|---|---|---|
| `cena/fixas` | cena, só na entrada | para sempre |
| `cena/LID = {k:{est,dia,quem}}` | cena | sai com o conserto (`CONSERTA`: porta, sino, estante, lustre, fole, braseiro, farinha, vagoneta 14; ponte 28; altar 28; esteio nunca) |
| `cena/lutas`, `cena/degrau` | cena | contador; 0 a 5 |
| `cena/preparo = {LID:[{k,dia}]}`, `cena/conta=[{k,quem,lid,dia,xid}]`, `cena/caiu=[{n,lid,dia,fundo,ind}]` | cena | 7 dias; até responder (6); 2 blocos |
| `cabo/ESTRADA` | indole | enquanto `bando > 0` |
| `quebrou/LID = dia` | cena_fala | 91 dias |
| `presos = dict(dia,bloco,onde,lid,estrada,mo,L:[...])` | cena_fala | 1 bloco; no caminho da guarda, até chegar |
| `fole/PID` (`{n,ind,desde,ate}`), `soltos` (12), `volta/PID`, `indole/volta_dia`, `indole/jeito`, `indole/rival`, `indole/trapo` | indole | 14 dias; rol; até resolver; 28 dias; etc. |
| `marca.palavra_dada={cumpriu,dia}`, `marca.promessa_oficio` | cena_fala | promessa 28 dias |
| `marca.caderno`: `hab/cena-K`, `hab/ind-K`, `hab/plano-K` | quem ensina | para sempre |

`presos` e `soltos` guardam **gente sem nome no mundo** (texto). Quem tem `id` não entra em `presos`: é da 15 (§3.6).

## 0.4 Os pontos: quem pendura e em que ordem
Ordem de fala = `ordem`, depois índice em MODULOS, depois linha. "F" = a `cena` chama a função de mesmo nome da `cena_fala` dentro da sua.
| ponto | cena | indole | por que nessa ordem |
|---|---|---|---|
| `luta.cenario` | 75 (depois F) | 76 | depois de `terras` (50, `S['terra']`), 60-70 (reinos, armas, casos). A índole lê `S['degrau']` e `S['cena']` já postos |
| `luta.abre` | 40, F | 45 | a coisa no lugar antes do sinal |
| `luta.turno` | 40, F | 45 | o pendurado e o avesso, antes de `atordoado` (a conta vem logo depois: `luta.py:1582`) |
| `luta.decide` | 43, F | **41** | quem vai fugir foge antes de mexer em coisa; bater na porta é o último recurso (dentro da 43, no fim) |
| `luta.alvo` | 51 | 50 | a índole escolhe dentro de `cena.sem_altar(S,f,limpos)`; se ela cala, a cena devolve o de sempre da lista filtrada |
| `luta.ordem` | 40, F | 40 | verbos diferentes. `armas_var` (30) já leva `tomar arma/frasco/dose`; o que chega é nosso |
| `luta.acao`, `luta.opcoes`, `luta.linha`, `luta.lugar`, `luta.ato` | 50, F | 50 | tuplas `('cena',..)`, `('fala',..)` / `('ind',..)` |
| `luta.barra` | 40 | nenhum | **pura**: `_livre` é chamada pela tela |
| `luta.pisou`, `luta.bateu` | 40 | `pisou` 60 (o ladrão que chega à casa 6) | |
| `luta.recusa` | 40, F | nenhum | porta entre os dois, altar, pendurado |
| `luta.fixo` | 50, F | 50 | na `defesa`, `f` é quem apanha e `alvo` é quem bate (`luta.py:583`) |
| `luta.dado`, `luta.lance` | nenhum | 60 | o −4 do Couro Velho |
| `luta.dano`, `luta.feitico`, `luta.vai_lancar` | 60, F | `dano` 65 | porta |
| `luta.cai`, `luta.caiu`, `luta.golpeou`, `luta.feiticou` | 50, F | 55 | de chapa antes da índole |
| `luta.quebra` | F com `ordem=40` (só `S['ind']['rende'] is False`) | 70 | D5.3 |
| `luta.fecha_rodada` | 50, F | 55 | reforço entra na 50; o plano lê depois |
| `luta.esconde` | 50, F | 50 | |
| `luta.volta`, `luta.depois` | 75, F | 80 | depois de `quedas` (70: grava `tramas/rendidos`) |
| `viagem.bloco`, `viagem.chega`, `ermo.entra`, `bloco`, `fala.conta`, `noticia.diz` | 50, F | nenhum | |

Os da luta começam **todos** por: `if S.get('duelo') or not S.get('cena'): return` (ou a chave de que a função vive). Sem a chave, nada se lê nem se rola: é isso que deixa a luta sem cena igual byte a byte.

## 0.5 O que já derrubou as outras áreas (leia antes de escrever)
1. **Dado a mais em fluxo antigo.** Na luta, `L.D`/`rola2()` só DEPOIS do `if` que prova que a coisa está em campo. No mundo, `estado.sorte(E,'cena|...')` (muda com dia e bloco) ou `estado.sorte_fixa(E,'cena|LID|i')` (o que o lugar É). Nunca `random`, nunca o `r` de outro.
2. **A tela muda a luta.** `barra, opcoes, linha, lugar, recusa, fixo, preve, conta, ato, atras, separa, tapa` são perguntas: sem `diz`, sem dado, sem `setdefault`, sem gravar em `S`/`f`. A leitura ainda roda a luta numa CÓPIA dezenas de vezes por parada (`S['ensaio']`): nada de global de módulo.
3. **Comando que só falha no mundo gravado.** A prova roda com `luta.salva`/`json.load` entre um comando e outro: `ac` volta lista, `1` vira `'1'`. Compare `ac[0] == 'cena'`, use `int(ac[1])`, `tuple(...)`.
4. **Ordem de módulo.** A que gasta ação: `S['ordens'][f['nome']] = dict(acao='var', ac=[...], diz='mexer lustre')` e devolver `''`. A que não gasta (de chapa, quero antes da 1a rodada): só devolver a frase. O motor põe `controla`, `acuado=False` e o `antes`. `diz` é obrigatório (`luta._escrita`). O texto chega sem artigos (`_solta_artigo`); `sys.exit` com a lista do que há, **antes** de qualquer dado e sem mudar nada.
5. **`S['ordens']['grupo']`** faz o aliado não comandado pular `luta.decide`: a índole dele não corre nessa luta. É o certo; não contorne.
6. **Robô e postura.** `_decide` repõe `f['postura']='firme'` a cada ação (l.1384) ANTES de chamar `luta.decide`: para o robô lutar agressivo, a sua função grava `f['postura']='agressiva'` e devolve None.
7. **`('anda', dx, recuo, None)` só se `L._livre(S, f, f['x']+dx, not recuo)`** não for `''`. Senão `_anda` devolve 0, o turno acaba (`resguardo`) e a luta vai a impasse. `luta.decide` devolve None se `f['chao']`, sem fôlego (`f['fol'] <= 0`), `L._agarrado(S,f)`, `f.get('pende')`, ou `cacado` posto por outro dono.
8. **`('espera',)` acaba o turno** (break), não só a ação.
9. **Quem sai da luta** sai por `indole.tira`. Escrever `f['estado']` à mão deixa `S['fim']` sem conta, o líder sem o teste, a parada sem aviso.
10. **`S['fila']`** não contém quem está agindo; na 1a rodada, `luta.abre` corre antes de ela nascer.
11. **Referência velha:** depois de `estado.aplica`, `E['gente'][p]` é outro dict. Evento que nada muda devolve None; evento sem efeito é `sys.exit`.
12. **`sys.exit` em `virada`, `luta.*`, `bloco`, `viagem.*`: nunca.** Envolva o `aplica` do mundo sozinho em `_mole(E, ...)` que captura `SystemExit`, conta em `_mole.n` e escreve só no `so_mestre`; a prova exige `_mole.n == 0`.
13. **Campo recusado:** tipo de evento só os de `tabelas_mundo.EVENTOS`; gente nasce só em `mestre`/`gera`; com luta aberta só `luta` e `mestre` gravam. Prata: toda saída tem entrada no mesmo evento; `fama` desce no máximo até 0 (`-min(n, fama)`).
14. **Assinatura dos outros** (conferidas): `reacoes.poe(S,e,estado,rodadas,de_NOME)`, `reacoes.esta(S,e,k)`, `reacoes.tira(S,e,k)`, `reacoes.toca(S,a,e,ess)` → chave ou None, `reacoes.nevoa(S,x,casas,rod)`, `elementos.acende(S,casa,rod)`, `unica_luta._medio(S,f,e)`, `unica_luta._fere(S,f,e,d,que,queima)`, `habilidade._desliza(S,e,dx,n)` e `habilidade._bateu(S,a,e,dx,pediu,foi)`, `L._filete(S,e,q,rod,'fogo',soma=False)`, `caixa.nova(E,de,pede,prazo,opcoes,efeitos,padrao,motivo,tipo,mais)`, `noticias.nova(E,onde,texto,peso,tags,ja=...)`, `gente.lembra(E,pid,de,o_que,peso)`, `lacos_var.farpa_ef(E,pid,k,p=3,ja=())`, `reinos_leis.crime(E,pid,k,viu=,vitima=,lid=)` → linhas (aplica ela mesma), `alma.de(E,pid)` → {} ou dict com `quer teme nunca`.
15. **Área que falta** (8 `ativas`, 9 `passivas`): `m = estado.da_etapa('passivas')`; `getattr(m, 'mao_poupa', None)`. Sem ela, a linha vale sem aquele pedaço, calada.
16. **Texto.** Evento cujo texto o jogador não deve ler começa com `(segredo do Mestre)`. Nome interno de índole, motivo ou plano nunca na tela sem a página. Recusa não conta o que ele não viu ("não há nada assim aqui", e não "há, mas está oculto").
17. **Medida velha.** A força mede-se com o mundo de agora (`var=True`), par a par com a mesma semente e o lado espelhado (§4.1), nunca contra um número anotado antes.

# 1. PARTE 1: `cena.py`, `tabelas_cena.py`

## 1.1 Tabelas
`COISA` do D3.1 vai inteira, com as mudanças: `n` traz só números (é o único lugar onde a força se ajusta); os textos `faz/regra/bicho/...` ficam para `cena.py lugar` e para a página. Mais: `ONDE, SALA, CONTA, FECHA, FIXAS, OBJETIVOS, CONSERTA, PREPARO, FUNDO`.
`FUNDO = {'a janela':1,'o barranco':1,'a sacada':1,'a beira':1,'o poço':2,'a galeria aberta':2,'o penhasco':3}` (pelo nome da coisa); ponte = 2; rio cheio (chuva hoje e nome `o barranco`): +1, até 3.
`tabelas_segredo.py`: trocar `CENA = {}` pelo bloco `CENA = dict(CABOS_DO_SAVE=..., FIXAS_MESTRE=...)` do SM1, **sem comentário** (a parte 1 copia os dois; a 2 lê o primeiro).

**[muda] `FORCA_LIMPA = 85`** no lugar da "Força 60+" do D3.1 (estante, esteio, vagoneta): medi o corpo padrão, e todo guerreiro já nasce com 71 (nível 4), 73 (13), 85 (50). Com 60, a estante nunca barraria ninguém. No atoleiro, "pesa pouco" é só a roupa (couro ou nada): a Agilidade 40+ todos têm.

## 1.2 As casas e quem barra (o coração; copie)
As frentes nascem em volta de 0 (A) e da distância do começo (B: 1, 3 ou 8 casas); por isso as coisas do lugar moram de 0 a 4. A "de trás" para em x menor no lado A e maior no B: `tras = -L.frente(f)`.
```python
def _L(): import luta; return luta
def _U(): import unica_luta; return unica_luta
def _R(nome, *a): import reacoes; return getattr(reacoes, nome)(*a)
def _voa(S, f): return _L()._no_ar(S, f)
def _grande(f): return bool(f.get('bicho')) and f.get('ocupa', 1) >= 3

def _que_barra(S, f, nx):
    """PURA. 'parede', a coisa que não deixa f passar de f['x'] a nx (vizinha), ou None. Quem já está em cima da coisa pode SAIR dela"""
    p = S.get('parede') or {}
    if p.get('A') is not None and nx <= p['A'] or p.get('B') is not None and nx >= p['B']: return 'parede'
    a = f['x']; L = _L()
    for c in S.get('cena') or ():
        k, x, est = c['k'], c['x'], c['est']
        if k == 'porta' and c.get('tranca') and {a, nx} == {x, x + 1}: return c            # nem quem voa
        if _voa(S, f): continue
        if k == 'ponte' and est == 'quebrada' and x <= nx <= x + 2: return c
        if c.get('barra') and nx == x and not (_grande(f) or (f.get('atributos') or {}).get('Força', 0) >= FORCA_LIMPA): return c     # estante tombada, vagoneta parada: o grande e o muito forte passam, e limpam (em pisou)
        if k == 'braseiro' and c.get('ate', 0) >= S['r'] and nx in c['casas'] and f.get('bicho') and not _do_fogo(f): return c
        if k == 'altar' and c.get('ate', 0) >= S['r'] and abs(nx - x) <= 1 and L.tem(f, 'sem vida') and c['guarda'] != f['lado']: return c
    return None

@G.em('luta.barra', 40)
def _barra(S, f, nx):
    if S.get('duelo') or not (S.get('cena') or S.get('parede')): return False
    return _que_barra(S, f, nx) is not None

def barrado(S, f, dx): q = _que_barra(S, f, f['x'] + dx); return q if isinstance(q, dict) else None
def veda(S, a, b): return any(c['k'] == 'porta' and c.get('tranca') and (a['x'] <= c['x']) != (b['x'] <= c['x']) for c in S.get('cena') or ())
def separa(S, a, b): return veda(S, a, b) or any(c['k'] == 'ponte' and c['est'] == 'quebrada' and (a['x'] < c['x'] + 1) != (b['x'] < c['x'] + 1) for c in S.get('cena') or ())
def atras(S, e, dx=None):
    dx = dx or -_L().frente(e); q = _que_barra(S, e, e['x'] + dx)
    if q: return q if q == 'parede' else q['k']
    return 'vao' if na(S, e['x'] + dx, 'vao') else next((c['k'] for c in na(S, e['x'] + dx) if c.get('ate', 0) >= S['r']), None)
def tapa(S, f):                                             # não há por onde fugir: parede, coisa que barra, ou alguém do outro lado na casa de trás
    t = f['x'] - _L().frente(f); return S['lugar'].get('sem_saida') == f['lado'] or _que_barra(S, f, t) is not None or any(e['x'] == t for e in _L().inimigos(S, f))
```
**Parede.** Em `luta.abre`: só se `S['lugar'].get('sem_saida')` é 'A' ou 'B' **e** (`S.get('cena')` ou a luta é do mundo: `S.get('mundo')`): `xs = [f['x'] for f in L.de_pe(S, l)]; S['parede'] = {l: min(xs) - 2 if l == 'A' else max(xs) + 2}`. (Uma casa livre atrás do último; a parede é a seguinte.) No banco sem `cena` não se grava, e a luta fica igual.

## 1.3 A Lei do Olho e o peso (copie)
```python
ATA = ('preso', 'ancorado', 'enraizado', 'cego', 'confuso')
def _atento(S, f, ess, mexeu, bicho=True):
    L = _L()
    if f['chao'] or f.get('pende') or f['perde_turno'] or f['atordoado'] or L._nao_anda(S, f) or not bicho and f.get('bicho'): return False
    if _F('sem_olho', S, f): return False                       # insultado (parte 3)
    if S['r'] == 1 and S['surpresa'] == f['lado'] and not f.get('sono_viu') or any(_R('esta', S, f, k) for k in ATA): return False
    op = essencias.oposta(ess) if ess else None
    if op and any(x[0] == op and x[1] >= 2 for u in ('veste', 'arma') for x in (f.get('ess') or {}).get(u) or ()): return True
    return f['nome'] in S['fila'] or f.get('olho') == S['r'] or f['nome'] in mexeu
def _saida(S, f, casas, de, ate):
    L = _L()
    for d in range(1, ate + 1):
        ok = [f['x'] + dx * d for dx in (1, -1) if f['x'] + dx * d not in casas and all(L._livre(S, dict(f, x=f['x'] + dx * i), f['x'] + dx * (i + 1), False) == 'sim' for i in range(d))]
        if ok: return max(ok, key=lambda x: abs(x - (f['x'] if de is None else de)))
def preve(S, casas, de=None, ess=None, mexeu=(), casas_sai=4, bicho=True):
    casas = set(casas); pegos = []; saem = []
    for f in _L().de_pe(S):
        if f['x'] not in casas: continue
        nx = _saida(S, f, casas, de, casas_sai) if _atento(S, f, ess, mexeu, bicho) else None
        (pegos.append(f) if nx is None else saem.append((f, nx)))
    return pegos, saem
def pega(S, casas, de=None, ess=None, mexeu=(), casas_sai=4, bicho=True):
    pegos, saem = preve(S, casas, de, ess, mexeu, casas_sai, bicho); L = _L()
    for f, nx in saem: era = f['x']; f['x'] = nx; L.diz(S, f"    {f['nome']} sai da frente"); L._pisou(S, f, era, f['nome'])     # anda por si: a beira não o pega
    return [f for f in pegos if f['estado'] == 'pe']
def teto(e): return .08 if _L()._chefe(e) or e.get('ocupa', 1) >= 3 else .20
def quanto(S, f, e, m, p): return max(1, int(min(max(m * _U()._medio(S, f, e), p * e['pvmax']), teto(e) * e['pvmax'])))      # pura: a tela
def peso(S, f, e, m, p, que, queima=False):
    if e['estado'] != 'pe' or S['r'] in (e.get('cena_r'), e.get('el_cena')): return 0       # el_cena: a conta igual da área 7 (elementos._cena)
    e['cena_r'] = e['el_cena'] = S['r']; return _U()._fere(S, f, e, quanto(S, f, e, m, p), que, queima)
```
`essencias.oposta` e as listas `f['ess'][uso] = [[ess, nível], ...]` já existem (`essencias.poe_na_ficha`).
`luta.turno`: grava `f['olho'] = S['r']` se `L._ordem_de(S, f) == 'segurar'` (para quem o jogador comanda: a ordem dele). A índole e o plano gravam o mesmo em quem devolve `('espera',)`.

## 1.4 `luta.pisou`, `luta.bateu`, a beira
```python
def _por_si(S, f):
    q = S.get('anda'); o = _L().por_nome(S, q) if q else None      # '' ou None: levado. Nome de amigo: foi levado junto, e conta como por si
    return bool(o and o['lado'] == f['lado'])
```
`luta.pisou` (True para o passo ali), por coisa da casa, nesta ordem: `barra` (o grande e o de `FORCA_LIMPA` limpam: `c['barra']=False`) · `vao`: se `not _por_si` e não voa: bicho (`f.get('bicho')` e sem `f.get('povo')`) → `_despenca` na hora; senão `f['pende']=[S['r'], c['id']]; f['reac']=0`, frase, `L._para(S,f,...)`, True · `braseiro` aceso, `atoleiro`, `agua` (D3.1; `f['uma_'+k]` para o "uma vez por luta") · destroços do lustre e `atoleiro` leve: True (gasta o passo). **Nada disto roda em `f` que voa.**
`luta.turno` do pendurado: ordem `pular` na mão → `_despenca(..., por_querer=True)`; senão, inimigo de pé colado que não pende → `f['atordoado'] = 99` (perde todas: `luta.py:1591` corta no que há); senão sobe: `f.pop('pende')` e `f['atordoado'] += 2 if placa else 1`.
```python
def _despenca(S, f, fundo, por_querer=False):
    L = _L(); f.pop('pende', None); q = int(f['pvmax'] * COISA['vao']['n']['fundo'][fundo]); f['pv'] -= q; S['dano_r'] += q / f['pvmax']; f['caiu_em'] = fundo      # fora do teto de 20% (a única)
    if f['pv'] <= 0 and not L._salva(S, f): L.diz(S, f"  {f['nome']} despenca, e não se levanta"); L._cai(S, f, 0); return
    import indole; indole.tira(S, f, 'saiu', f"{f['nome']} " + ('salta' if por_querer else 'despenca') + f" e some lá embaixo (−{q} de PV)")
```
Cai: golpe que acerta num pendurado (`luta.golpeou`), `mexer beira em NOME`, ou `luta.fecha_rodada` com `S['r'] > f['pende'][0]`. Puxar aliado: 1 ação, colado, `f.pop('pende')`. Inimigo puxado: `indole.tira(S,e,'rendido')` + `S['poupou'].append([f,e])` + `e['deve_vida']=True`. O personagem do jogador pendurado com inimigo colado que quer puxá-lo: parada "aceitar a mão (render) ou soltar (pular)".
`luta.bateu(S,a,e,casas,dx)`: `q = _que_barra(S,e,e['x']+dx)`; se há: `d = .25*min(2,casas)*_medio(S,a,e)` pelo mesmo `teto`/`cena_r` (`peso(S,a,e,.25*min(2,casas),0,...)`); senão, se há gente em `e['x']+dx`: `reac = 0` nos dois. Só com `S.get('cena') or S.get('parede')`.
Empurrar da cena, sempre assim: `foi = HB._desliza(S, e, dx, n) if L._derruba(S, f, e) and not L._agarrado(S, e) else 0; HB._bateu(S, f, e, dx, n, foi)`. `_desliza` já chama `pisou` com `anda=''`.

## 1.5 Os dezesseis usos: `USA = {k: fn(S, f, c, dx, alvo) -> True}`
`mexe` confere só o que muda o mundo (`c['est']=='inteira'`, `c['n']>0`), marca `c['n'] -= 1`, `c['est']='usada'` com 0, `S['conta'].append([k, f['nome'], c['id']])`, `S['cena_usos']`, chama `USA[k]` e ensina (`S.setdefault('sabe_cena', [])`; vira página em `luta.volta`). `dx` padrão: `L.frente(f)`.
| k | o que a função faz, na ordem | armadilha |
|---|---|---|
| braseiro | `c['casas']=[x, x+dx]; c['ate']=S['r']+2`; `elementos.acende(S, casa, 3)` nas duas; quem está nelas agora queima | a casa acesa é da 7: ela já queima quem entra e quem acaba a rodada (4%, 2 rod). **Não ponha outro filete**: só chame `acende`. Com chuva ela dura 1 |
| lustre | `x2` = corda; colado nela ou tiro ≤ 8: `rola2() + acerto da arma` contra 14 (só de longe); `pega([x], ess='peso', bicho=False)`; `peso(1.2,.12)`, chão; destroços; escuro se `c.get('luz')` e `'escuro' not in S['tempo']` | o escuro entra em `S['tempo']` uma vez só; o de "luz" só nas de taverna, cripta, mina |
| estante | `c['x'] += dx` (tomba na casa ao lado); `pega`; pegos: `reacoes.poe(S,e,'preso',1,f['nome'])`; `c['barra']=True` | quem está preso dentro da casa barrada sai por si (`_que_barra` só nega ENTRAR) |
| porta | sem tranca: `c['tranca']=[f['nome'], f['lado'], 4 ou 8]`. Com tranca, do lado de fora: 1 golpe (`impacto` 2) contra o que resta + 1 por encostado do outro lado; quem trancou abre | fogo: em `luta.feiticou` com `el=='fogo'` e na casa acesa colada, −1 por rodada na de madeira |
| ponte | 2 ações: `c['corte']` soma; 1 com machado ou essência fogo na arma. No corte: atento corre para a ponta mais perto (`pega` com `casas=x..x+2`); pego: `_despenca(S,e,2)` | com `sem_saida` do lado que ficou, não há como fugir: é o certo; grava a conta (§1.8) |
| vao | `mexer beira em NOME [puxar]` | não gasta uso |
| agua | balde (alvo até 2 casas): `elementos_var`/`reacoes.poe('encharcado',3)`, tira filete de fogo; `elementos._apaga(S, x, 1)`; sobre brasa: `c2['ate']=0`; sobre farinha: `ate=0` | chama `reacoes.toca(S,f,e,'água')` ANTES; se voltou chave, não põe o estado |
| atoleiro | nada a mexer: a recusa diz "leva-se alguém até ela" | |
| farinha | `reacoes.nevoa(S,x,1,2)`; `c['ate']=S['r']+1; c['po']=f['nome']`; se há fogo agora (`_fogo_em(S, casas)`), estoura já | o estouro ouve `luta.feiticou` (el 'fogo'): marque `c['est']='quebrada'` **antes** de ferir, senão o próprio estouro se chama de novo |
| fole | 2 casas para `dx`: quem já agiu fica `cego` 1 (quem fez `segurar`, não); todos vão 1 casa; com forja acesa, filete 3% 2 rod em vez do cego; anda `S['rx_nevoa'][0]` e as `casas` da brasa em 2·dx | |
| sino | §1.6 | |
| esteio | 2 ações (1 com impacto ou `FORCA_LIMPA`); `pega([x-1,x,x+1], casas_sai=2)`; `peso(1.5,.18)`, preso 1; `c['barra']=True` até o fim | quem derrubou entra em `mexeu` só se houver casa livre a até 2 |
| mula | corre casa a casa para `dx` até 8: `pega([casa])` e chão; depois metade do bando de carga (`mo in fome, divida, soldo`) faz `L._moral(S,o,'mula',cd=26)`; quem falhou: `indole.tira(S,o,'saiu')` | `_moral` com `cd` é fonte nova: deixa abalado. Role à parte: `rola2()+vontade_b+coragem < 26` |
| vespeiro | `c['ate']=S['r']+2; c['casas']=[x-1,x,x+1]`; em `fecha_rodada` anda 2 até quem mais andou (`f['cena_andou']`, somado em `pisou` só quando por si) | cala feitiço por `luta.vai_lancar`; tira reação em `luta.turno`; −2 em `luta.fixo` |
| altar | `c['guarda']=lado; c['quem']=nome; c['ate']=S['r']+2`; acaba se ele golpeia ou sai da casa (`luta.golpeou`/`luta.errou` pelo `S['gv']`, e em `fecha_rodada` pela casa) | a gente testa 1 vez por rodada por atacante: `f['altar_r']=[r, passou]` |
| vagoneta | 6 casas para `c['desce']`; `pega([casa])` uma a uma; no 1º pego: `peso(1.0,.10)`, empurra 2, `c['x']=casa; c['barra']=True`; grande: metade e para | se ninguém é pego, sai do campo (`est='usada'`, sem barra) |

**Fogo e água de verdade** já têm dono (7 e 2). A cena só pergunta: `_fogo_em(S, casas)` = `S['el']['acesa'][str(casa)] >= S['r']`, ou alguém ali com filete `'fogo'`, ou arma de essência fogo.
**Fôlego:** mexer custa 1 de fôlego (`f['fol'] -= 1`), como andar.

## 1.6 Sino, reforço, impasse
`chama(S, lado, n, em, quem, nivel)` põe em `S['chega']`; em `luta.fecha_rodada`, com `S['r'] >= r`: monta com `pessoas.padrao` + `veste` + `luta.ficha` (molde: `viagem._salteadores`; número seguinte ao último "salteador N"), `L._entra(S, ficha, lado, x)` com x = uma casa atrás do último do lado (no corredor de 1, a casa dele se livre, senão a seguinte). **Nada se desconta do lugar:** o reforço é gente que já está na conta (`bando`, `bichos`), e `viagem.acerta` já tira os mortos do lado B.
De onde sai o `n` (lido em `luta.cenario`, guardado em `S['reserva']={'B':n}`): estrada, `bando − os que estão na luta`; ermo, `bichos[esp]`; sala, a vizinha. Sem reserva, ninguém vem, e a tela diz "ninguém responde".
O sino por lugar: D3.3. `guarda` → `S['chega']` com `quem='guarda'`: ao chegar, `acordo(S,'guarda',...)`. Masmorra: `alarme` +2 em `luta.depois`, só se a sala o tem (`M.ALARME_MAX`).
**`longe`:** em `fecha_rodada`, se todo par A×B está `separa`do por ponte e nenhum dos dois lados tem arma `distancia`, feitiço (`f.get('feiticos')`) ou voa: `acordo(S,'longe',...)`.
```python
def acordo(S, k, txt):
    if S['fim']: return
    S['acordo'] = k; S['fim'] = 'impasse'; _L().diz(S, '  ' + txt)      # luta.passo vê S['fim'], fecha a rodada e a luta
```

## 1.7 O robô
`usa_robo(S, f)`: None se `S['cena_usos'][lado] >= 1` (2 no plano `chao`), se é bicho, `f.get('guardado')`, ou se nenhuma coisa está colada (`abs(x-f.x)<=1`; o lustre, a corda). Para cada uma: `g = Σ inimigos pegos quanto/_medio(f,e) − 1.2·Σ amigos`, mais 0,5 por pego que perde turno (preso, chão, cego). Vai se `g > 1` (passa do golpe médio). As exceções do D3.1 (`robo=`) em `ROBO[k](S,f,c)->bool`. Não rola nada.
**Desbloqueio** (o fim da `luta.decide` 43; copie). Medido num protótipo com este código, 100 lutas em cada: 0 impasses com estante e com porta no meio, 1x1 e 3x3; **sem ele, 60 impasses em 60**.
```python
def _desbloqueia(S, f):
    L = _L(); I = L.inimigos(S, f)
    if not I or f['chao'] or f['fol'] <= 0 or f.get('pende') or L._agarrado(S, f): return None
    if any(not veda(S, f, x[0]) for x in L.alvos(S, f, L.arma_de(S, f))): return None      # há em quem bater
    e = min(I, key=lambda e: L.dist(f, e)); c = barrado(S, f, 1 if e['x'] > f['x'] else -1)
    if not c: return None                                   # longe da coisa: o motor anda até ela
    if c.get('tranca'): return ('cena', c['id'], 'bate', None)
    return ('cena', c['id'], 'limpa', None) if c.get('barra') else ('espera',)      # a ponte caída não se desbloqueia: o `longe` do 1.6 acaba a luta
```
Fera na brasa e morto no altar: `('espera',)` até a coisa acabar (2 ou 3 rodadas).
`luta.alvo` (51): `resto = [x for x in sem_altar(S,f,limpos) if not veda(S,f,x[0])]`; só fala se `resto` encolheu e não está vazio: `min(resto, key=pv/pvmax)`.
`luta.recusa`: `ac[0]=='golpe'` com `veda(S,f,ac[1])`: "há uma porta trancada entre os dois". `luta.dano`, `luta.feitico`: 0 se `veda` (o que escapou da recusa), e conta 1 golpe na porta. `luta.vai_lancar`: idem, com o porquê.

## 1.8 O mundo
**`luta.cenario`(E,S,C):** só se há alguém do lado A com `id`. `LID, tipo = lid_de(E, eu, C)`: `C.get('masmorra')` → `marca.masmorra.sala` (tipo = `SALA` pelo pedaço do nome, senão o `molde`); `marca.caca.ermo` → `habitat`; `marca.viagem.estrada` → 'estrada'; senão o lugar: `C.get('cena_onde')`, ou 'quintal' na noite de guarda (`batida.py:612`: naquela hora o registro que `batida._com` grava na marca do personagem está com `fase='guarda'`; leia-o por `batida._L(E, pid)`), ou o tipo ('posto' = 'estrada'; povoado = 'rua'). Mostra até 3 (`S['lugar'].get('largura') == 1`: 1) menos as `quebrada`s; a oficina própria soma o preparado. `S['terra']` da 13: na geleira a água nasce `gelo=True`.
O bando escolhe: na estrada, com `degrau>=2` e gente no lado B, uma das coisas vira `de='B'` (`sorte_fixa(E,'cena|LID|B')`, ou a de `ela=1`), e `S['cartas'] = 1`.
`do_lugar`: `r = estado.sorte_fixa(E, f'cena|{LID}|{i}')`, um por i (não um `r` só: assim mudar a tabela de uma não muda as outras); chance `ONDE[tipo][1]` para a 1a, 1/3 para as outras, pesos n..1 sem repetir; casas por `sorte_fixa(E, f'cena|{LID}|casa').sample(range(5), 4)`.
**`luta.volta`** (só o personagem): páginas `hab/cena-K` do que se viu usar (`caderno.aprende` devolve efeitos; ele levanta `ValueError` se a chave é torta) e, nesse evento, `cena/lutas` +1 e o degrau (§1.9). **`luta.depois`**: evento `variedade` com `cena/LID` mudado, a estrada `fechada` (`['lugar', est, 'fechada', 'poe', dict(por='a ponte caída', dia=hoje)]`, só se `not l.get('fechada')`), a conta aberta, `cena/caiu`.
**A conta** (D3.6): `caixa.nova` 7 dias, por pessoa com nome do lugar (ou de uma ponta), letras `a` paga em prata (só se `moedas >= n`), `b` paga em ofício, `c` não paga (padrão). `a` e `b` têm efeito fixo na caixa; os BLOCOS do ofício não cabem em efeito: a letra `b` só grava `marca.divida_cena={k,lid,blocos,ate}`, e `cena.py paga` faz os blocos com `ato.passa(E, pid, n, 'trabalhar', texto=...)` e a matéria. `c`: fama −2 (até 0) e `lacos_var.porta_ef` se houver; senão farpa em quem cobrou.
**`cena.virada(E)`** (barata: lê uma vez e sai): conserto vencido (reabre a estrada **só se** `fechada.por == 'a ponte caída'`), preparo vencido, o incidente da noite armada (`estado.sorte(E,'cena|arma|LID')`, 1/20, leve, por `lacos_var.farpa_ef`/`gente.lembra`), a notícia de 463 e 490 (§1.9), `fila.espera_ef` enquanto o degrau espera, `_F('dia', E)`.
**Comandos.** `lugar` (o que há aqui, com "?" do que não sabe) · `prepara COISA` (D3.5: `ato.passa` 1 bloco, matéria antes; recusa fora de casa/tocaia; `corda` é o bem da 8: hoje só há em `M.BENS_VAR`) · `desce` (1 bloco; quem está em `cena/caiu` aqui: vivo por `sorte` 2 em 3, entra em `presos` como `caido`) · `paga`.

## 1.9 A escada e a entrada
```python
def _degrau(E, S):                                          # em luta.cenario, só com gente no lado B
    oc = _oc(E); n = oc.get('cena/lutas') or 0; tem = oc.get('cena/degrau') or 0; quer = 5 if n >= 8 else min(4, n + 1)
    alvo = min(quer, tem + 1)
    if alvo > tem and fila.vez(E, 'cena'): S['degrau_novo'] = alvo; tem = alvo      # marca_ef e o oculto só em luta.volta, no mesmo evento
    elif alvo > tem: S['degrau_espera'] = True                                      # espera_ef em luta.volta
    S['degrau'] = tem
```
1: uma coisa só, nenhuma `de='B'`. 2: índole no cabo, e o inimigo fala. 3: plano. 4: objetivo. 5: trapo. Luta só com bicho ou morto não conta e mostra a coisa se `tem >= 1`. **[muda]** a ordem `falar` escrita antes do degrau 2 é aceita (uma recusa não teria razão no mundo); só a tela não a oferece. `fila.espera_ef` quer ser chamada todo dia: a `virada` a repete enquanto `quer > tem`.
`efeitos_entrada(E)`: um evento `('mestre', ef, '(segredo do Mestre) o chão tem nome', None)` com `cena/fixas` (FIXAS + a oficina onde `oficio.oficina` do personagem fica: `fole braseiro agua farinha`, + `FIXAS_MESTRE`), `cena/lutas`=0, `cena/degrau`=0. LID que não existe neste mundo: pula. As três notícias dos cabos são da índole (§2.7); as dos Dias 463 e 490, da `cena.virada`: a 463 pede `fila.vez(E,'cena')` e abre caixa; a 490 é notícia comum. As duas com `sorte_fixa` de quem (nunca um nome escrito no código) e só se o personagem está a até 2 estradas.

## 1.10 O objetivo (D9)
`OBJETIVOS[k] = dict(cabe=fn(S)->bool, abre=fn(S,f), fecha=fn(S)->'feito'|'perdeu'|None, fim='impasse'|'A'|None, tela=fn(S)->str)`. `fecha` corre em `luta.fecha_rodada`; `feito` com fim `impasse`: `acordo(S,'objetivo',...)`; com `A`: `S['fim']='A'`; `perdeu`: `S['obj']['fim']='perdeu'` e a luta segue como `vencer`.
| k | conta exata |
|---|---|
| passar | A inteiro com `x >= max(x de B)+2` (`_por_si` ou não), ou o último de A com `estado=='saiu'`. Recuar já é do motor; **andar para a frente** atravessando exige `('anda', frente, False, None)`: o robô aliado com `S['obj']` 'passar' avança se `_livre` é 'contorna' ou 'sim'; se não, golpeia |
| segurar | linha = x do seu último na abertura; `rod` +1 por rodada sem B com `x <= linha`; um deles além por 1 rodada: perdeu; 6: feito. `S['obj']['salvos']=rod` |
| guardar | corpo `guardado=True`, `papel='carga'`, ficha por `pessoas.padrao(nome, nivel)` sem arma; `luta.decide` devolve `('espera',)` ou segue quem o guarda. **`moral='firme'`** |
| tirar | `tomar` 2 ações na coisa `alvo`; quem leva: `f['leva']=True`, `luta.passo` → 1; feito quando ele está em `x <= casa0` |
| vivo | `S['obj']['quem']=[nomes]`: todos `rendido` ou presos: feito; um `morto`: perdeu |
| toque | o corredor é um lutador B de `luta.decide` que só anda 1 casa por turno até `x_alvo`; 4 casas |
| obra | `trabalhar`: colado na coisa `obra`; pontos por mão de ofício (`f.get('mao_of')`, posto em `luta.cenario` de `maestria`; no banco, 2): 0-2 → 1, 3-5 → 2, 6+ → 3. Ferida > 25% no turno: −1 (`f['pv_obra']` comparado em `luta.turno`) |

`quero K`: antes da 1a rodada só devolve texto; depois, `ac=['cena','quero',k]`. A tela oferece até 2 `cabe` + `vencer`. `C['obj']` impõe.

## 1.11 A tela
`luta.lugar`: até 3 pedaços de 60 letras; os sinais só com `S['r'] == 0`. `luta.opcoes`: no máximo 1 da cena; `dict(k='cena/ID', nome, ordem='mexer lustre', faz='pega Rui (já agiu); depois fica escuro', preco='1 ação', pode=True, porque='')` a partir de `preve` (pura). Sem a página: `faz='?'`. A soma das três partes por parada é 1 de cena + 1 de fala + 1 de índole/objetivo, **e a tela inteira continua sob `TL.TELA`** (`_cabe` encolhe o resto).
`luta.linha`: só roda em quem está `pe`; o rendido, o amarrado e o caído aparecem por `luta.lugar` ("rendidos: salteador 2 (solto)").
`luta.esconde(X, o)`: na cópia, tira o `de` da coisa ainda não vista e põe `X['cena_usos']['B'] = 9`: o "vão fazer" fica igual com e sem a carta.
`mesa`: até 250 bytes para a área inteira: 1 linha do chão, 1 da `cena_fala.linha_mesa` (preso) ou da índole (`indole.linha_mesa(E)`: quem está à porta).

## 1.12 Ordem de fazer
tabelas e `poe` → 1.2, 1.3 com CN1-CN3 → beira → robô e desbloqueio com CN5 (impasse) → os usos, um a um, cada um com a sua linha de prova → sino/reforço → tela → objetivos → cenário do mundo, volta, depois, virada → comandos → entrada → medidas.

# 2. PARTE 2: `indole.py`, `tabelas_indole.py`; o rival; as falhas antigas

## 2.1 Tabelas
`INDOLES` (12: `nome, ess, sinal, fraco` + números), `PESO`, `RESPONDE`, `QUEBRA`, `MOTIVOS` (8), `PLANOS` (10: `quem, minimo, lugar, sinal, quebra`), `GESTO_DE`, `VOLTAS` (8), `DO_LIMITE`, `DO_MEDO`, `DO_DESEJO` (D5.1, "quem tem nome").

## 2.2 Quem tem (em `luta.cenario`, 76; `poe` faz o mesmo no banco)
Ordem fixa (cada sorteio com a sua chave, para mudar um não mexer no outro):
1. Sem gente nem povo no lado B, ou `S['degrau'] < 2`: não faz nada. Bicho e `sem vida` nunca.
2. Motivo: `motivo_de(E, LID, B)`: o primeiro que serve do D6.1. Frente viva: `not f.get('fim')` e `f['onde'] == LID or f.get('estrada') == LID or LID in ponta`; `f['molde']` em (`bando trono guerra cartel` | `culto mortos` | `fome seca`).
3. Cabo: `cabo/ESTRADA` se existe (entrada, §2.7), senão o `lider`, senão o de maior nível (empate: o primeiro de `S['L']`). **Não escreva `f['lider']`.** Só `S['ind']['cabo'] = nome`.
4. `r = estado.sorte_fixa(E, f"ind|{LID}|{dia}|{nome}")` por pessoa; peso do papel (nome sem o número final) × o motivo. O cabo não tira `cao segundo arrastado primeira`; os outros dois tiram, diferentes entre si. `primeira`: sem `id`, idade não existe: vale; com `id`, só de 16 a 20 (`alma.crianca` nunca).
5. Lado A: só quem tem `id`, não `controla`, e das seis do D5.1.
6. `f['ind'] = dict(k=k, ess=INDOLES[k]['ess'], visto=False)`; `cao`: `f['guarda']=cabo; f['papel']='guarda'`; `firme` (`sem_nada olho_branco`; `cao` com o cabo de pé): em `luta.abre`, `f['ind']['moral0'] = f['moral']; f['moral'] = 'firme'`.
7. `S['ind'] = dict(cabo, mo, teme, rende=not quebrou(E, lid_povoado))`; plano (§2.4) se `degrau >= 3`; gesto (§2.5).
8. `S['sabe']` = as páginas `hab/ind-*` e `hab/plano-*` que o personagem tem, mais as de ofício (D10): só isto a tela lê, porque nela não há E.

## 2.3 O que cada índole faz, em que ponto (não rola dado nenhum além do escrito)
| k | `luta.decide` (41) / outro ponto | cuidado |
|---|---|---|
| pe_leve | (caiu alguém do lado dele depois que `f['ind']['desde']`, ou `pv < .6`) → `('ind','foge',None)` | a ação: `if cena.tapa(S,f): tira(S,f,'rendido')`, senão `tira(S,f,'fugiu',golpe=True)`. Os outros testam `metade_caiu` **uma vez por luta** (`S['ind']['correu']`) |
| de_soldo | `luta.turno`: `Σpv dos dele < .5·Σpv dos outros` → `('ind','sai',None)` | `tira('saiu', quite=True)`; não é `acordo` (a luta segue) |
| cao | cabo caído: `f['cacado']=agressor do cabo`, `f['guarda']=None; f['papel']='frente'`; cabo rendido → ele se rende | `luta.caiu` do cabo e `tira` do cabo chamam os dois a mesma `_sem_cabo(S)` |
| peito | `luta.alvo`: maior `nivel` entre os `pv >= .25`; par: `f['ind']['par']=[nome, r]`; os dele `('espera',)` enquanto `S['r'] - r <= 1` | se só há caído/fraco: None |
| mao_fria | `luta.alvo`: menor `pv`. Caído de A a ≤1 sem aliado colado: `('ind','ferro',nome)`; no turno seguinte `morte[1] += 1` | anuncia por `luta.linha` do caído NÃO sai (não está de pé): use `luta.lugar` e `L._para` |
| sem_nada | `luta.alvo`: maior `carga` (`S['cena_fala'][nome]['bolsa']`); `pv < .5`: grava postura agressiva | |
| primeira | 1º turno `('espera',)`; `luta.golpeou` nele: 1ª ferida → `tira('rendido')`; na 4ª rodada vira `mao_fria`/`cao` pela `S['r']`-paridade de `sorte_fixa` guardada em `f['ind']['vira']` no cenário | não role na luta |
| couro_velho | §abaixo; `fol <= folmax//3` e não colado: `('folego',)`; 2 a 1: propõe termos (chama `cena_fala.fala(S,f,'tregua',...,robo=True)`) | |
| olho_branco | `pv < .25`: agarra o mais perto (`reacoes.poe(S,e,'preso',1,f['nome'])`) e os dois `exposto = S['r']` | `exposto` guarda a rodada até a qual vale |
| conta_certa | `f['cacado']` em `luta.cenario`; −3 na Defesa: `luta.fixo('defesa')` com `alvo['nome'] != f['cacado']` | |
| arrastado | `luta.fixo('acerto')` −4 enquanto não ferido; cabo caído: `f['ind']['vira']` diz `vira(S,f)` ou `tira('saiu',quite=True)` | |
| segundo | cabo `pv < .5`: `('anda',tras,True,None)` uma vez, depois `('espera',)`; cabo caído: `f['ind']` ganha `trato`, e propõe trégua | ele vira o cabo: `S['ind']['cabo']=nome` |

**Couro Velho.** A Arte de cada golpe está em `S['gv']['livre']` (o nome dela, `habilidade.py:915`); feitiço em `luta.lance` (k).
```python
@G.em('luta.dado', 60)
def _dado(j, S, a, e, w, df, bon):
    if S.get('duelo') or not S.get('ind') or (e.get('ind') or {}).get('k') != 'couro_velho' or _calado(S, e): return j
    n = (S.get('gv') or {}).get('livre')
    if not n or n not in {HB.nome(k) for k in HB.artes_de(a)}: return j       # 'no recuo', 'a riposta', 'pelas costas' não são Arte
    v = e['ind'].setdefault('vistas', {}); v[n] = v.get(n, 0) + 1
    return dict(j, total=j['total'] - 4) if v[n] > 1 else j
```
**O avesso:** `luta.golpeou` (`w['ess']`) e `luta.feiticou` (elemento): se a essência que tocou é `essencias.oposta(f['ind']['ess'])` com nível ≥ 2 e `not f['ind'].get('calou')`: `f['ind']['calou'] = S['r'] + 1` e a moral volta a `moral0` por essa rodada. `_calado(S,f) = f['ind'].get('calou', 0) >= S['r']`. Toda leitura de índole passa por `de(S, nome)`, que devolve None se calada.
**Cai o `mao_fria` cabo:** `luta.caiu`: os outros do lado: `tira(S,o,'rendido')` se `cena.tapa` ou `pv<.25`, senão `tira(S,o,'fugiu',golpe=True)`. Percorra uma **lista copiada** e pare se `S['fim']`.
```python
def tira(S, f, estado, txt=None, golpe=False, quite=False):
    L = _L()
    if f['estado'] != 'pe' or S['fim']: return False
    f['estado'] = estado; f.pop('pende', None)
    if quite: f['quite'] = True
    t = txt or f"{f['nome']} " + dict(rendido='SE RENDE', saiu='sai da luta', fugiu='FOGE')[estado]
    L.diz(S, '  ' + t); L._para(S, f, f"{f['nome']} se rendeu" if estado == 'rendido' else t)
    if golpe:
        L._golpe_livre(S, f, 'pelas costas')
        if L._nao_saiu(S, f): return False                  # caiu no golpe: não saiu
    if f.get('lider'): [L._moral(S, o, 'lider_caiu') for o in list(L.de_pe(S, f['lado']))]
    if (S.get('ind') or {}).get('cabo') == f['nome']: _sem_cabo(S)
    L._fim(S); return True
def vira(S, f, txt=None):
    f['lado0'] = f.get('lado0') or f['lado']; f['lado'] = _L().outro(f['lado']); f['lider'] = False; f['guarda'] = None; f['papel'] = 'frente'; f['cacado'] = None; f['agressor'] = None; f['abalado'] = f['acuado'] = False
    for o in S['L']:
        if o.get('cacado') == f['nome']: o['cacado'] = None
        if o.get('guarda') == f['nome']: o['guarda'] = None
    _L().diz(S, '  ' + (txt or f"{f['nome']} larga os dele e se põe do seu lado")); _L()._fim(S)
```
**`luta.quebra` (70):** `k = de(S, f['nome'])`; None se não tem; `pe_leve` com `cena.tapa`: 'rende'; senão a linha do `QUEBRA`. Com `S['ind']['rende'] is False` a cena já respondeu na 40 (`rende` → 'fica', senão 'foge').
**Aliado do jogador** (lado A): `foge`, `cacado` e `guarda` valem; quem tem `controla`, nunca. Se o jogador o passa a comandar (`f['controla']` virou True), a índole dele só fala na tela.

## 2.4 O plano
Em `luta.cenario`: `r = sorte_fixa(E, f'plano|{LID}|{dia}|{bloco}')`; n de gente ≥3: `r.random() < .6`; 2: `.25`; lista dos que servem (D6.2), sai um. `trapo`: `degrau 5`, nível 10+, e `oculto['indole/trapo']` (a conta de lutas em que saiu) a 12+ lutas daqui. Lei 5: se `S['cartas'] >= 2`, sem plano; `S['cartas'] += 1` (`chao`: 2, só se `S['cartas'] == 0`).
`S['plano'] = dict(k, lado='B', passo=0, quem=[...], casa=None, feito=None)`. `passo` anda em `luta.fecha_rodada`; as ações saem em `luta.decide`. `quebra_plano(S, por)`: `feito='quebrado'`, e quem fazia leva `atordoado = max(atordoado, 1)`; ensina a página.
| k | código |
|---|---|
| roda | os de arma leve gravam `f['volta_por']=[r0]` e devolvem `('ind','volta',None)` (anda fora da linha: não ataca; Defesa de sempre; só tiro os alcança: `luta.recusa` de corpo a corpo contra eles; `luta.alvo` os pula). No 3º turno: `f['x'] = (menor x de A) − 1`, `S['lugar']['sem_saida']='A'` e `S['sem_saida0']` guarda o de antes; morto o último, devolve |
| isca | `S['fora']` = 1/3 das PESSOAS (não fichas), tiradas de `S['L']` em `luta.cenario`. **Só se nenhuma tem `id`**, e antes de `S['fila']` nascer. Entram por `luta.ficha` + `L._entra`. Se a luta acaba antes, `S['fora']` conta como quem ficou no bando |
| mao_que_cura | `luta.alvo`: tem cura/feitiço > `distancia` > menor pv; o cabo grava `cacado` |
| cansar, tempo | `('espera',)` para quem não está colado; `cansar`: postura defensiva; `tempo`: na 5ª rodada `cena.chama(S,'B', ceil(reserva/4), 1)` ou só acaba, pelo motivo. O impasse do motor é 8 rodadas sem ferir: `cansar` avança depois de 2 |
| levar | `('ind','rouba',nome)`: `rola2()+agil_b` contra o mesmo. Pegou: `f['levou']=dict(de, prata|iid)`; larga se levar golpe > 25% do PV; a 6 casas de todos, `tira('saiu')`. O estado só muda em `luta.volta` (lado A com `id`), se `f['levou']` e ele `saiu`: prata sai da bolsa e **entra no estoque da estrada**, item: `['item', iid, 'dono', 'poe', None]` + `solto` (molde: `leitura.volta`) |
| ferro_pescoco | `f['refem']=nome` (posto por `cena_fala`); só não comandado ou caído |
| chifre | anda 2 para trás, toca: `cena.chama(S,'B',reserva//2,3)`. `calado`, caído ou empurrado antes: quebrado |
| chao | r 1 e 3: `cena.usa_robo(S, cabo, forca=True)` |
| trapo | `tira` não: `f['trapo']=True`, parece `rendido` na tela, `estado` continua `pe` e `('espera',)`; quem encosta leva `L.golpe(S,f,e,w,livre='o trapo')` com `e['exposto']=S['r']` |

## 2.5 Gesto na mão deles
Até 2 (cabo e quem tem `id`), nível ≥ 8, uma carta. Em `luta.abre`: `f['ind']['gesto'] = k` (chaves de `tabelas_novas.GESTOS`: `hora_certa guarda_fechada`; da arma: `passo_lado cabo_queixo ponta_baixa pancada_elmo tiro_perna soco_seco ponta_cajado`, pelo `armas` da tabela). Depois:
```python
if not S.get('hab'): S['hab'] = True; [HB.prepara(S, o) for o in S['L']]
f['hab'].update(novas.gestos_de(S, f)); S['artes'] = True     # gestos_de já aceita f['ind']['gesto'] (novas.py:229)
```
"A cada 3 rodadas": `luta.recusa` não; use `f['ind']['gesto_r']` e apague `f['hab'][k]` por 2 rodadas em `luta.turno`. Ligar `hab` muda o fluxo da luta: **só** com gesto sorteado.

## 2.6 Medir, tela, quem volta
`medir NOME`: até 4 casas, `ac=['ind','medir',nome]`; `escuro`/neblina no `S['tempo']`: recusa antes. Página em `luta.volta`. Ver agir ensina também: `f['ind']['visto']=True` e `S['ind_viu']=[chaves]`.
`luta.esconde(X,o)`: sem a página: tira `o['ind']`, `X['plano']`, `X['fora']`, o gesto; **devolve `moral0`** e `guarda/papel/cacado` que a índole pôs (senão o "vão fazer" entrega o Cão).
**Quem volta.** `virada(E)`: sai já se `not (soltos or volta aberta or desafeto a ≤3 dias)`. Uma volta aberta por vez; `hoje - indole/volta_dia >= 28`; a primeira de cada chave exige `fila.vez(E,'indole')` + `marca_ef` no mesmo evento.
- Desafeto: `desafeto.todos(E)` com `m['volta'] <= hoje+3 and not m.get('pronto')`; se a volta sorteada não é `estrada`: `desafeto._poe(d, dict(m, fim='outro jeito'))` + `oculto['volta/PID'] = dict(k, dia, xid=None, ind, mo)`.
- Solto do rol: nasce no dia (evento `mestre`; molde: `desafeto.nasce`, l.195-205: `talento.nasce`, atributos de `pessoas.padrao`, `treino` de `vila_teste.treino_da_mao`, moedas 0), sai do rol no mesmo evento.
- Peso: D8 (quem) ×2 na ruim se `como == 'descalca'`. `preco` e `mao_de_ferro` só com desafeto (há a ferida e a arma).
- Escolhas pela caixa: `caixa.nova(E, PID, pede, 7, {'a':..,'b':..,'c':..}, efeitos, padrao)`; guarda o `xid` em `volta/PID.xid`; a virada seguinte lê `mundo.caixa[xid].fim` e resolve o que não cabe em efeito fixo (nascer, luta, dado por `estado.sorte`). `indole.py volta PID LETRA` = `caixa.responde(E, xid, letra)`.
- `mao_de_ferro`: "fazer" manda ao comando que já existe, `tramas.py arrimo PID` (`quedas._c_arrimo`, l.1097); a volta só espera a sequela dele ter `arrimo`. Os 91 dias depois, `sorte`.
- `estrada`: nada muda no `desafeto.py`; "traz um jeito seu" = `licao` que ele já grava. O gesto dele vai por `f['ind']['gesto']`.
- `preco`: `oculto['indole/preco'] = dict(licao, ate=hoje+56, onde=estrada)`; em `luta.cenario` naquela estrada, o cabo ganha `f['licao']`. Uma vez só.
- A cada 91 dias, `noticias.nova` de gente do mundo (`sorte`), sem prata.

## 2.7 A entrada
`efeitos_entrada(E)`: um evento `mestre` `(segredo do Mestre) há quem mande nas estradas`: `cabo/ESTRADA` de `tabelas_segredo.CENA['CABOS_DO_SAVE']` **só** onde o lugar existe e `bando > 0`; as outras estradas com bando: `dict(n=None, ind, mo, teme)` por `sorte_fixa`. Sem gente, sem prata. O cabo nasce pessoa só quando o personagem o encontra: na `luta.volta`/`depois` da primeira luta, evento `mestre`, com o nome do literal; antes, na luta, é "salteador N". Dias 435, 442, 449: uma notícia comum (`boca`) por cabo ainda vivo, `noticias.nova(..., ja=())`, só se ele está a até 2 estradas; não ocupa a vez.

## 2.8 O rival que aprende o jeito de lutar (adiado da 14)
Rival "de luta": `pid = lacos_var.rival_de(E)`, com `not lacos_var._oficio(E, pid)` e papel em (`aventureiro`, `capitão`, `guarda`); `lacos_var.vinc(E, pid)['g'] >= 2` (já copiou uma vez). Nada muda na 14.
1. `luta.volta` com `pid == estado.eu(E)`: a fonte do que ele mais tirou nesta luta: some `o['tirou'][nome]` de todo `o` do outro lado (`desafeto._mais(*lado, de=nome)` já o faz: família da arma, 'fogo' ou 'feitiço'); grava `oculto['indole/jeito'] = {fonte: lutas}` (até 6 fontes).
2. `indole.virada`: maior fonte com ≥ 3 lutas e ≥ metade do total → `oculto['indole/rival'] = dict(pid, licao, dia)`. Só refaz se a fonte mudou **e** há 28+ dias: é a resposta do jogador (trocar de arma vale por um mês).
3. `luta.cenario` (76): o lutador com `id == pid` e sem `licao`: `f['licao'] = ...`. Vale também no duelo (`desafeto.guarda` e `armas_olho.py:56` leem `licao` no duelo de hoje). Número: o `X.LICAO` que já existe; nenhum novo.
4. Uma vez, notícia ou `gente.lembra`: "perguntou como você segura o malho". Sem dizer o número.

## 2.9 As falhas antigas (já diagnosticadas; consertar assim)
| falha | o que é | conserto |
|---|---|---|
| **CE8** `provas_ceu.py:298` | ruído da medida, não regra. O par da torre na chuva, 800 sementes: 65,6% → 49,4% = −16,25 ± 1,74 (com e sem `var`, igual); as primeiras 200 dão −23,5. `tabelas_ceu.py:12` já escreve −16 | o caso que estoura com n é **refeito com 800 sementes** antes de reprovar, com a folga de 800 (3,5). Limite de 15 fica. Nenhum número de regra muda. Custa ~50 s só quando estoura |
| **LE8** | semente 242: `abriu` anuncia a guarda aberta do goblin 1, e no MESMO `luta.passo` a `_fecha_rodada` o derruba (sangue). A parada sai falando de quem já caiu | abaixo |
| **LE14** `provas_leitura.py:186` | a tela diz a verdade, a prova é velha: (a) alvo caído: `cabeca` escreve `atacar agressiva` sem alvo; (b) `segue fazer gancho...` é recusada na cópia só por fôlego 0 | na prova: `alvo` esperado é None se `leitura._alvo_caiu(S, f)`; e na cópia `Y`, antes de `luta.ordem`: `x = luta.por_nome(Y,'Prova'); x['fol'] = x['folmax']` |
| **LE5** | uma parada só (j=75, a 3ª, "Faca de Balcão"): 2.854 bytes = registro 1.445 + quadro 1.272 + rodapé 135. A prova não passa o registro por `leitura.enxuga`, como a partida faz (`ato.py:464`): com ela, 2.718. Ainda sobra 218 | abaixo |

LE8, só tela (não rola, não muda regra; vale sem o marco, porque é a parada que mente):
```python
# luta.passo, última linha:   if not S['fila'] or S['fim']: S['fila'] = []; _fecha_rodada(S); __import__('leitura').fechou(S)
# leitura.abriu, onde põe a parada:   S['abertura_de'] = [e['nome'], S['paradas'][-1]]
def fechou(S):
    """a guarda aberta que se anunciou neste mesmo passo, de quem o sangue derrubou no fechar da rodada: o aviso sai"""
    q = S.pop('abertura_de', None)
    if not q: return
    e = _lt().por_nome(S, q[0])
    if e and _como_abriu(S, e) and e['estado'] == 'pe': return
    if q[1] in S['paradas']: S['paradas'].remove(q[1])
    if not S['paradas']: S['houve_parada'] = False
```
`abertura_de` também tem de sair quando a rodada não fecha: `abriu` começa com `S.pop('abertura_de', None)`. (`por_nome` acha também quem caiu; por isso o teste do `estado`.) Atenção: `_fecha_rodada` já leu `houve_parada` (a conta das três rodadas): tudo bem, ela só atrasa um aviso.
LE5, três passos, nesta ordem, medindo a cada um: (1) `anda()` da prova: `S['log'] = leitura.enxuga(S['log'])` antes de `situacao`; (2) no PAROU PORQUE, por uma `leitura.paradas_diz(S)` chamada em `luta.situacao` (só junta o texto; `S['paradas']` não muda): "abaixo de 50%" sai se há "abaixo de 25%" do mesmo, e "levou uma ferida (tronco) · levou uma ferida (cabeça)" vira "levou feridas (tronco, cabeça)": −62 bytes; (3) o que falta sai da linha "também" pelo `curto` que `_cabe` já tem (l.745): ele hoje desiste porque nem assim cabia. Se ainda passar, `enxuga` ganha um segundo degrau acima de 1.200 bytes: passos iguais seguidos do mesmo ("avança (2 casas)" três vezes) numa linha. Nunca cortar o quadro nem um dado do registro (LE17 confere).
Rodar depois: `provas_leitura.py`, `provas_ceu.py` (em segundo plano), `provas.py`, `provas_luta_cli.py`.

## 2.10 Ordem de fazer
as falhas do 2.9 primeiro (são independentes, e liberam as provas) → tabelas, `poe`, `de`, `tira`, `vira` (a parte 1 e a 3 esperam por estas quatro) → índoles uma a uma → planos → gesto → tela e `esconde` → cenário do mundo → rol e voltas → entrada → rival → medidas.

# 3. PARTE 3: `cena_fala.py`, `tabelas_cena_fala.py`

## 3.1 A conta (pergunta pura; a tela, a ordem e o robô leem a mesma)
Tabelas: `BASE`, `HORA`, `FALA` (10), `FATO` (7, com um `serve(S, f, alvo)->bool` cada), `DESTINOS` (8), `LEI` (por reino), `JURA`, literais do D4 e do D7.
```python
def conta(S, f, jeito, alvo, extra=None):
    """None se não cabe. PURA. dict(precisa, chance, parc=[(n, texto)], sabido) : o que ele não sabe entra na conta e NÃO no texto (aparece '?')"""
    import indole, cena, tabelas
    d = T.FALA[jeito]; L = _L()
    base = T.BASE[jeito] + alvo['vontade_b'] + alvo.get('coragem', 0)
    soma = tabelas.bonus_luta(f['atributos'][d['atr']]); parc = _hora(S, f, jeito, alvo, extra)      # [(chave, n, sabe)]
    r = indole.fala_resp(S, alvo, jeito, extra)                      # 'x' e 2 resolvem-se em `fala`, sem dado
    precisa = base - soma - sum(n for _, n, _ in parc) - (4 * r if r in (1, -1) else 0)
    return dict(precisa=precisa, chance=cena.chance2(precisa), parc=parc, r=r)
```
Conferido com a tabela exata de 2d20 que explodem: Carisma 39 (bônus 3) contra Vontade 50 (bônus 5): oferta precisa 28 → 26%; chefe caído e alvo < 25%: 18 → 66%; e abalado: 15 → 77%. São os três do D4: use-os como prova. `bonus_luta` é o de `tabelas.py:93`.
```python
@functools.lru_cache(None)
def chance2(p):                                          # em cena.py. d20 que explode: 20 soma e rola de novo
    u = {20 * n + v: (1 / 20) ** (n + 1) for n in range(6) for v in range(1, 20)}; t = {}
    for a, x in u.items():
        for b, y in u.items(): t[a + b] = t.get(a + b, 0) + x * y
    return sum(x for k, x in t.items() if k >= p)
def rola2(): L = _L(); return sum(L.d20x()) + sum(L.d20x())      # o mesmo dado da coragem (luta._moral): só dentro da ação
```
Pares da HORA (`alvo_50/25`, `abalado/acuado`): vale o maior. `indole.fala_resp` devolve já resolvido: `2` só quando o caso vale agora (viu cair um dos seus, já foi ferido, ou o oferecido está à vista), antes disso `1`; `'c'` = 2 se o cabo caiu, senão 0; `largar` e `blefe` leem a coluna da ameaça; `semear`: 1 em `segundo` e `arrastado`, 'x' em `cao`, 0 no resto; índole calada ou sem índole: 0. O `4 * r` é o ±4 do D5.3.
O que ele não sabe (medo, motivo, índole sem página): a parcela entra, a tela escreve `58% (?)` calculado **sem** ela. A chance mostrada com página é a exata.

## 3.2 `fala`: a ação, na ordem
1. **Recusas antes de tudo** (`ordem`, `sys.exit`): jeito que não há (lista os 10); alvo que não há, fora de 8 casas, atrás de porta (`cena.veda`, salvo `tregua` e `largar`), bicho fora de `baixo/ameaca`, `calado`; já falou neste turno; 4 do lado na luta; `oferta` acima da bolsa **menos o já prometido** (`S['fala']['prom']`); `semear` sem fato que sirva (diz quais servem **dos que ele pode ver**); `tregua` a quem não comanda ou com < 2 das 4.
2. `S.setdefault('fala', dict(n={'A':0,'B':0}, ditas=[], tregua=None, parou=False, prom=[]))`, conta +1, `ditas.append`. Só aqui nasce, na **ação**.
3. `r == 'x'`: não rola; efeito ruim e `indole.ouviu(...)`. `r == 2`: cede sem dado (sobra 0). `'x'` é falha sempre, e o alvo fica com +2 de coragem até o fim. Senão `t = rola2() + ...`; `t >= precisa` passa; `sobra = t - precisa`.
4. O efeito, por `BOM[jeito](S, f, alvo, sobra, extra)` ou `RUIM[jeito]`. Uma frase de `diz` (alternada por `len(ditas) % 2`, sem dado).

| jeito | BOM | RUIM | armadilha |
|---|---|---|---|
| ameaca | `alvo['medo_fontes']['fala'] = min(29, 20 + sobra//2)` | sobra ≤ −5: `alvo['cacado']=f`, +2 em `luta.fixo('acerto')` por `S['fala']['raiva'][alvo]` | o motor zera `medo_fontes` a cada rodada (l.1902) e testa uma vez: certo |
| oferta | `S['fala']['prom'].append([f, alvo, 'prata', n])`; `indole.tira(S, alvo, 'saiu', quite=True)`; chefe (3x): todos que sobraram, um a um, e `cena.acordo(S,'fala',..)` | `S['fala']['cobica']=f`: `sem_nada` e motivo de carga miram nele | a prata anda em `luta.volta`, não aqui |
| insulto | `alvo['cacado']=f; guarda=None`; `S['fala']['cego_de_raiva'][alvo]=S['r']+1` (+2 acerto, −2 Defesa; a `preve` da cena o trata como não atento: `_atento` pergunta `cena_fala.sem_olho(S, f)`) | um abalado do lado dele deixa de ser | `cacado` de outro dono: não sobrescreve |
| nome | `alvo['reac']=0`; `S['fala']['nome'][alvo]=[f, S['r']+1]` (+6 na próxima) | `S['fala']['sabe_nome']=[f]` | nome só o que ele sabe: `f`/`alvo['nome_dito']`; nome errado: −4 em tudo com ele (`trocado`) |
| largar | `indole.tira(S, alvo, 'rendido')` | `alvo['encurralado']=True`, +2 | `S['ind']['rende'] is False`: passa a `fica` |
| tregua | §3.3 | o mais abalado dos deles sobe um degrau (acuado→abalado→firme) | |
| semear | `S['fala']['duvida'][alvo]=S['r']+2` (não guarda, não obedece `cacado` do plano); `S['fala']['sem_chefe']=lado` : tira o bônus de líder por `luta.fixo('coragem')` = −`T.MORAL_LIDER` enquanto o chefe está de pé | +2 de coragem a todos até o fim (`S['fala']['animo'][lado]`) | sem mexer em `f['lider']` |
| blefe | em todo B que teme a lei: `medo_fontes['fala']=25` | `mentiu`; farpa em `luta.volta` se alguém com `id` o conhece | se já tocou o sino (`S['conta']` tem `sino`): +6 |
| aviso | aliado a ≤8: `cena`/`_anda(S, ali, dx)` 1 casa, sem golpe livre: grave `S['anda']=ali['nome']` em volta e mova por `ali['x'] = nx` depois de `L._livre` + `L._pisou` | − | sem dado, 0 ação; `ali['atordoado'] = min(ali['atordoado'] + 1, ...)`: máximo 1 por turno (`f['aviso_r']`) |
| baixo | todos os do lado dele recuam até 3 e `cena.acordo(S,'bicho',..)` | `cacado = f` | só sem ferida (`pv == pvmax`) nos bichos |

**`luta.fixo` da fala** soma tudo num número só (o teto de +8 é do motor).
**`quem` perde:** falar todo turno perde da pancada: é o desenho; não a barateie.

## 3.3 A trégua, a oferta do inimigo
`S['fala']['tregua'] = dict(r=S['r']+1, ate=S['r']+1, por=f, fez={})`. Durante ela: `luta.decide` (43) devolve `('fala','tregua_faz',que)` uma vez por lado e depois `('espera',)`; ordem nenhuma de golpe é recusada (trair é escolha), mas a tela avisa. Quem golpeia na trégua: `luta.fixo('defesa')` do alvo leva −4 enquanto ela vale (é o "como surpreso"), e `luta.golpeou`/`luta.errou` chamam `quebra_palavra(S, a, e, 'trégua')` e acabam com ela. O fim: `fecha_rodada` com `S['r'] >= ate`; se os dois quiseram ir: `cena.acordo(S,'tregua',..)`. O robô vai embora se `Σpv` dele < 0,6 do outro ou se o motivo é `soldo`/`fome`; senão recolhe o caído, senão bebe.
"Recolher o caído": `estado='saiu'`, `morte[0]=3`, `quite=True`, por `indole.tira` não (não está de pé): escreva em `recolhe(S, e)`, única exceção, e chame `L._fim(S)`.
**O inimigo fala** (`decide`, ordem 43, só com `S.get('ind')` e `cena.degrau(S) >= 2`: assim o banco sem índole não ganha dado nenhum): os quatro momentos do D4.2; `S['r'] - ultima_B >= 2`; escolhe por `conta(...)['chance'] >= .35`. No personagem do jogador: não rola: `S['fala']['pede'] = dict(jeito, de, r, n)`, `L._para(S, ele, ...)` se `not S['fala']['parou']`, e a resposta é a ordem **`falar sim`** ou **`falar nao`** (**[muda]**: dois ouvidos do mesmo verbo, para não criar comando). Qualquer outra ordem é "não"; no `insulto`, "não" = engolir (−2 de coragem). `oferta` e `largar` com "sim": personagem paga (`prom` com `n<0`) e `acordo 'fala'`, ou rende-se pelo que já existe (`luta` → `render`). No robô do lado A (o banco): vale o dado.

## 3.4 De chapa, amarrar, acabar, tomar
- `de chapa [em ALVO]` só escreve `f['chapa']=True` (texto sem ação; `de fio` desfaz). `luta.dano` (60): `if f.get('chapa') and _pode_chapa(a, e, w): a['chapa_agora']=[S['r'], e['nome']]; dano = int(dano*.75)`; `luta.golpeou` limpa `chapa_agora`. `luta.cai` (50): `a = por_nome(S, e['agressor'])`, e `a['chapa_agora'] == [S['r'], e['nome']]` (compare listas) e não `olho_branco` e não `rende is False`: `e['pv']=1; e['chao']=True; indole.tira(S, e, 'rendido')`; devolve True. **Cuidado:** `luta._cai` chama `luta.cai` com o `agressor` já escrito (l.692) e o `golpeou` corre depois: a marca ainda vale. Sangue no fim da rodada: a marca já saiu.
- `amarrar`: colado, estado `rendido`/`caido`; `e['atado']=True`. Não amarrado: em `fecha_rodada`, se o lado dele tem mais de pé: `mao_fria`, `segundo` (e `trapo`): `e['estado']='pe'`, `S['poupou']` não muda, parada. Só quem tem `pv > 0`.
- `acabar`: `e['agressor']=f['nome']`; `e['estado']='morto'; e['pv']=min(e['pv'],0)`; `G.avisa('luta.caiu', S, e)`; se era `rendido` (ou `quite`): `S.setdefault('rendido_morto', []).append([f['nome'], e['nome']])`, `quebra_palavra`. Recusa em `quite` de `tregua` viva? Não: pode, e paga. A tela diz antes: "fama −3, e ninguém mais se rende a você por aqui".
- `tomar`: `rola2() + max(b(Força), b(Agilidade))` contra o mesmo do outro; tira `f['levou']`, `chifre`, símbolo. Nome que seja `arma|frasco|dose`, ou nada depois do verbo que a 5 aceite: devolve None (`armas_var` já leu na 30).
- `S['poupou'].append([f['nome'], e['nome']])` por: puxado da beira; ninguém mais. Quem se rende e é deixado conta pelo `vencido`.

## 3.5 `luta.volta` e `luta.depois`
`volta(E,S,f,pid,ja)`: só efeitos da prata: `prom` de `f` com `id`: `['pessoa',pid,'moedas','soma',-n]` **e no mesmo retorno** a entrada: alvo com `id`: `['pessoa',ALVO,'moedas','soma',n]`; sem: `['estoque', LID_da_estrada_ou_lugar, 'prata','soma', n]`. Teto: `min(n, moedas + o que ja tira)`: some os `ja` de `moedas` antes. Comida, peça: molde `leitura.volta` (l.603). Personagem que **recebe** n<0: sai do estoque, até o que há lá. Páginas: `cena.aprende_ef`. `palavra_dada`. Promessa do conserto com alvo sem `id`: a pessoa nasce em `depois` (evento `mestre`, molde `desafeto.nasce`), com `oculto['promessa/PID']` no formato da 14 (`alma.py:1397`: leia os campos ali); se já há uma promessa com ela, não oferece.
`depois(E,S)`: (a) os vivos **sem `id`** do lado B (`caido`, `rendido`, não `quite`), só se o lado do personagem ficou com o campo, ou `acordo` é `tregua`, `fala` ou `objetivo`: `oculto['presos']`, cada um com `fora = (S['fim'] == 'A')`; linhas "Três vivos: ...". Com `id`: nada (a 15 grava `tramas/rendidos`, ordem 70). (b) `quebrou` se `S['rendido_morto']` tem o personagem, ou trégua quebrada. (c) **a conta do bando**: quem virou de lado: `['lugar', est, 'bando', 'soma', -n]`, com n = `lado0 == 'B'`, menos os que `viagem.acerta` já conta (só `S['acordo']` **e** `estado == 'morto'`), e nunca abaixo de 0. (d) o comando das outras áreas: nada.
`viagem.acerta` tira do bando todo caído e rendido **só quando há campo**; com `acordo`, só os mortos. Por isso o `fora` de cada preso: `fora=True`, `solta` devolve +1 e os outros destinos nada; `fora=False`, `solta` não mexe e os outros tiram 1. Assim a conta nunca passa do que saiu.

## 3.6 Os destinos
`destino(E, pid, nome, chave, preco=None)` **[muda]**: aplica o seu evento (tipo `despojo` no momento, `variedade` na virada), avisa `G.avisa('vencido', E, pid, nome, que, lid)` **depois** dele, e devolve `([], linhas)`: assim ninguém o chama duas vezes por engano; `preco` é da 15. Aceita `nome` com `id`: `troca` → `quedas.leva_preso(E, pid, k)` se está em `tramas/rendidos`, senão recusa clara; `solta`, `mata` com `id` valem aqui (a morte é `['pessoa', k, 'estado', 'poe', 'morto']` num evento `despojo`, como `ato.py:510` e `batida.py:695`; a herança e os parentes já ouvem isso); as outras recusam e dizem o comando da 15.
| chave | contas |
|---|---|
| solta | +1 no `bando` (só `fora=True`) salvo `primeira`, `arrastado`, `fome` com 1 comida dada; `sorte` 1 em 4: `indole.solto_ef` |
| descalca | 1 `metal:0` a cada 2 homens na `carga` de quem levou, em evento `despojo` (é a arma e a bota deles, que o motor não conta como item: o mesmo que o despojo do bicho); não voltam ao `bando` por 28 dias: rol `soltos` com `como='descalca'` e `ate`, e a `indole.virada` devolve +1 no dia; 1 em 3 morre se inverno ou perigo 3 |
| amarra | `sorte` por homem: 50/30/20 (80/15/5 no último bloco antes da vila); resolve na virada seguinte |
| entrega | `presos` ganha `anda=True`; `bloco_ef`: 1 comida/dia cada; `viagem.bloco`: fuga 6%/12%, metade se alguém não dorme (`v` ou `marca`); `ermo.entra` devolve a linha, e a **recusa** vai por `ermo.terra` (ponto que recusa, só no ermo; `cena` o pendura na 50; a masmorra não tem ponto de recusa na descida: ali só a linha, e os presos fogem todos); `viagem.chega`: a LEI do reino (`regiao`/`reinos` da 12: `lugar.reino`), evento, limpa `presos` |
| jura | peça sua (`dono == pid`); `it.historia` ganha a linha; `JURA` (sempre / 1 em 2) por `sorte_fixa`, gravado no rol; vendida (`dono` mudou): a virada acaba com ela |
| fole | um; `fole/PID` 14 dias, comida por dia, 1/3/6% por noite, no 14º `vencido 'poupou'`; `indole.virada` o anda (dono: indole; esta parte só grava) |
| troca | sem `id`: só se `ind` do cabo; 3 a 7 dias no lugar, prata do estoque do bando até metade (entra e sai no mesmo evento); 1 em 4: luta `roda` (o comando que já abre luta; dê-lhe a linha, não abra luta em virada) |
| mata | fama −1 (até 0); rendido: `quebrou`; em povoado com gente viva: `reinos_leis.crime(E, pid, 'rendido', viu=...)`. **Não some** com o que `reinos_leis.py:1562` faz: aquele é só para `S['rendido_morto']` |

Um bloco sem resposta: `dia(E)` e `bloco_ef` os soltam (`solta` sem o `sorte` do rol). `pergunta`: `indole.verdade`; `mao_fria`/`segundo` mentem 1 em 3 por `sorte_fixa(E, 'mente|n|dia')`; a segunda conversa custa 1 bloco e mostra a discórdia.
`quebra_palavra(S,f,alvo,por)`: na luta só marca `S['quebrou_palavra']=[[f,alvo,por]]`; em `depois`, `oculto['quebrou/LID']=dia` (LID = `regiao.povoado` ou o mais perto por `regiao.saltos`), fama −3 (até 0) no lugar do −1, `lacos_var.farpa_ef(... 'palavra')` em quem viu. `quebrou(E, lid)`: verdade se há entrada com ≤91 dias em lid ou a até 2 estradas.

## 3.7 Ordem de fazer
tabelas, `chance2`/`conta` com as três porcentagens → `fala` e os 10 efeitos → chapa/amarrar/acabar → trégua → o inimigo fala → tela, `linha`, `esconde` → `volta`/`depois` → `presos`, destinos, um a um → `quebrou` → `dia`, `bloco_ef`, `chega` → medida dos 10-15%.

# 4. AS PROVAS
Cabeça comum: `sys.path`, `MOTOR10_MUNDO` = pasta temporária sua, mundo por `gera.mundo(semente)` + `etapa_variedade.entra(E, frentes=(...))`; no banco, `luta.nova(..., var=True)`. Cada arquivo ≤ 60 s, amostra; `python3 provas_cena.py grade` roda a tabela inteira. Cada linha `diz(nome, ok, medido)`; devolve código de saída.

## 4.1 Como medir (senão a prova mente)
- Par: mesma semente, com e sem a coisa, **e com os lados trocados**. Diferença média do par; erro padrão = desvio dos pares / raiz(n). Passa se a faixa, alargada em 2 erros, contém a medida; a tabela mostra os dois números. Na amostra de 60 s cabem ~2.500 lutas de 1x1 (5 ms) ou ~900 de 3x3 (17 ms) com a máquina livre: 120 pares por caso, só os casos-chave; as 16 coisas × 2 níveis × 2 formas só na `grade` (n=1000).
- "Bem usada por um lado só": `S['cena_usos'] = {'B': 9}`, e no lado A a política da prova pendurada **no arquivo de provas**:
```python
@G.em('luta.decide', 1)
def _responde(S, f, pagou):                # fora de MODULOS: o nome do arquivo não pode começar com 'cena_' nem 'indole_' (ganchos.py:180): provas_cena.py serve
    k = S.get('prova_faz')
    return POLITICA[k](S, f) if k and f['lado'] == 'A' else None
```
- Impasse vale 0,5 em `luta.duelos`; conte-o à parte.

## 4.2 A tabela (o que falha sem o código)
| id | parte | prova | falha sem |
|---|---|---|---|
| CN0 | junção | todo nome do §0.2 existe e é chamável | módulo faltando |
| **CN1** | 1,2 | 60 lutas `var=False` e 60 `var=True` sem cena: hash de `S['log']`+estados igual com e sem as funções de `cena`/`indole` em `G._REG` (tirar as entradas cujo `nome` é do módulo, repor no fim) | um dado ou `diz` fora do `if` |
| **CN2** | 1 | impasse: beira, estante, porta (trancada), ponte (inteira e cortada) na casa do meio, 1x1 e 3x3, espada e arco, n=100: taxa ≤ a do campo vazio + 1 ponto (ponte cortada: acaba por `longe`, contado à parte) | sem `_desbloqueia`: 60/60 com a estante (protótipo) |
| **IN1** | 2,1 | bando com índole + plano contra 3 do lado A, níveis 4, 8 e 13, vantagem DELE: sem resposta ≤ +12; com uma resposta certa ≤ +4; e nenhuma das três medidas abaixo de −6 (**[muda]**: o D15 quer "nas duas, abaixo de −6"; o crítico, "nunca abaixo de −6": vale o crítico) | índole só com bônus |
| **CN3 / CF1** | 1,3 | cada coisa +3 a +8 por um lado só, os dois ±3; a fala encerra ou tira alguém em 10 a 15% das lutas de gente, nunca > 25% | |
| CN4 | 1 | Lei do Olho: `lustre`: iniciativa pior ganha ≥ 2 pontos sobre a melhor; alvo em `segurar`: ganho 0; `preve` não muda nada (json antes = depois) | |
| CN5 | 1 | beira: anda por ela sem cair; empurrado pende; golpe derruba; sobe; puxado; pule; o contra-golpe também conta (`S['anda']` de outro nome) | `_por_si` errado |
| CN6 | 1 | chefe ≤ 8%, gente ≤ 20%, uma vez por rodada somando `elementos` (`el_cena`); beira fora | |
| CN7 | 1 | porta: tiro, feitiço e golpe dão 0 e batem nela; enxame troca de alvo; farinha com e sem fogo (sem laço); sino em povoado, covil e masmorra | |
| CN8 | 1 | altar: `sem_altar` pura; o altar acaba quando ele golpeia ou sai | |
| CN9 | 1 | `gravado`: 40 lutas em que cada passo passa por `json.loads(json.dumps(S))`: fim igual ao de sem passar | tupla/int/set |
| CN10 | 1 | objetivos: `obra` 45-65%, `passar` 50-70% com menos quedas que `vencer`; `longe`, `guarda`, `objetivo` não levam prata (`viagem.acerta`) | |
| CN11 | 1 | escada: 1ª luta só uma coisa; índole só da 2ª; sem vez, não sobe; `espera_ef` a cada dia | |
| CN12 | 1 | ponte cortada: estrada fechada, rota desvia, reabre em 28 dias; e estrada fechada por frente **não** é reaberta | |
| CN13 | 1 | tela: soma ≤ 2.500 bytes nos piores casos; sem página, nenhum nome; "vão fazer" igual com e sem `ind` na cópia; 200 ordens tortas recusadas sem mudar `S` nem dar dado | |
| CN14 | 1 | `efeitos_entrada`: `estado.valida` limpo; ficha, relógio e prata iguais; a segunda recusa | |
| CN15 | todas | **varredura** (§4.3) | |
| CN16 | 1 | custo: +8% por luta, S +2 KB, +0,01 s por dia, ≤ 1 evento por semana em 364 dias quietos | |
| IN2 | 2 | cada índole faz o que diz por chamada direta (12 casos); o avesso cala uma vez só; `calado` não dura | |
| IN3 | 2 | `tira`: líder → coragem dos outros uma vez; `S['fim']` certo; rendido do lado do jogador nunca por índole se `controla` | |
| IN4 | 2 | `vira`: sai do bando uma vez; a conta do lugar nunca negativa | |
| IN5 | 2 | plano: cada um com e sem quebra (+3 a +9 / −4 a −12); `isca`: ninguém nasce; `levar`: a prata some de um e aparece no outro | |
| IN6 | 2 | frequência em 400 lutas do mundo: D15 | |
| IN7 | 2 | 364 dias em 10 mundos: ≤ 13 voltas, as 8 aparecem; `_mole.n == 0` | |
| IN8 | 2 | rival: 3 lutas com a mesma fonte → `licao`; trocar de fonte só muda depois de 28 dias; sem rival, nada | |
| LE5, LE8, LE14, CE8 | 2 | §2.9 passam com semente e com outra semente; nenhuma das que passavam passa a falhar | |
| CF2 | 3 | as três porcentagens do D4; empate passa; `chance2` contra 40.000 `rola2` (±1 ponto) | |
| CF3 | 3 | cada jeito, bom e ruim; `calado` não fala nem se rende; porta; 4 por lado; segunda com −4 | |
| CF4 | 3 | trégua honesta e quebrada: `quebrou`, fama, e **zero rendições** em 100 lutas ali; fora do raio, volta ao normal | |
| CF5 | 3 | de chapa 6 a 12 pontos; sangue e veneno derrubam como sempre; não vale em bicho, morto, fogo | |
| CF6 | 3 | prata: soma do mundo igual antes e depois de oferta, resgate e conta | |
| CF7 | 3 | cada destino: evento, `vencido` uma vez, `bando` nunca acima do que era | |
| CF8 | 3 | segredo: sem página, `opcoes`, `linha`, recusas e eventos não trazem nome de índole, motivo, plano; nada de SM na tela de `mesa`, `voce`, `lugar`, `presos` | |

## 4.3 A varredura (cada parte faz a sua, a 1 junta)
Mundo em pasta temporária, `E` gravado e relido a cada comando (`MOTOR10_MUNDO`), por **subprocesso** só na amostra (30) e por `main(argv)` nos outros 600:
1. Todo verbo impresso por uma tela (`mesa`, `lugar`, `opcoes`, `presos`, recusas) é extraído por expressão regular e executado: não pode dar "comando desconhecido".
2. Sorteio de comandos: `cena.py lugar|prepara K|desce|paga|mestre`, `indole.py presos|pergunta|destino|soltos|volta|mestre`, `ato.py`/`viagem.py` da pasta de teste para abrir e fechar lutas (**nunca com o save**), com o relógio andando além de 91 dias.
3. Depois de cada um: `estado.valida(E) == []`, nenhuma exceção fora `SystemExit`; recusa não muda o hash do mundo.
4. Lutas abertas à mão com as ordens novas, 200, sorteadas, no meio de um grupo (`S['ordens']['grupo']`).
Os testes antigos que a área toca (em segundo plano): `provas.py`, `provas_luta_cli.py`, `provas_leitura.py`, `provas_ceu.py`, `provas_mundo.py`, `provas_reacoes.py`, `provas_quedas.py`, `provas_reinos_leis.py`, `provas_lacos_var.py`, `provas_marcas_var.py`, os que existirem com esse nome.

# 5. QUEM ESPERA O QUÊ
- **1 espera da 2:** `poe, de, tira, quer_dinheiro`; dá-lhe `sem_altar, usa_robo(forca), tapa, chama, acordo, degrau`.
- **2 espera da 1:** as acima; da **3**: `fala(...)` (o Segundo e o Couro Velho propõem), `linha_mesa`; dá à 3 `fala_resp, ouviu, solto_ef, verdade`.
- **3 espera da 1:** `veda, acordo, chance2, rola2, aprende_ef`; da **2**: `tira, de`. Dá à 1 os nomes do §0.2.
- **Das outras áreas:** 8 (`corda` como bem único; o `ativas` pode chamar `cena.mexe`), 9 (`mao_poupa`, `F['pas']`, aprendiz do `fole`), 15 (`leva_preso`, `tramas/rendidos`), 12 (`crime`, lei do lugar), 14 (alma, farpa), 7 (`elementos.acende`, `el_cena`).
- **Ordem sugerida:** 2 entrega `poe/de/tira/vira` primeiro; 1 e 3 andam com vizinho vazio; a junção roda CN0, CN1, CN2, IN1.

# 6. O QUE NÃO ESTÁ DECIDIDO (o plano segue com a escolha escrita; o integrador pode trocar)
1. `tramas.py prende` (15) vai direto a `quedas.leva_preso` e não chama `indole.destino`: aqui o preso **com** `id` fica com a 15 e o **sem** `id` com a 11.
2. `FORCA_LIMPA = 85` no lugar da Força 60 do desenho.
3. "nas duas, abaixo de −6" (D15) contra "nunca abaixo de −6" (crítico): vale o crítico.
4. CE8 é ruído de medida: muda a prova (800 sementes no caso que estoura), não a regra.
5. `falar` digitado antes da 2ª luta é aceito; `falar sim|nao` responde ao inimigo.
6. O teto de dano do cenário por rodada é um só com a área 7 (`cena_r` e `el_cena`).
7. A lição do rival (2.8) vale também no duelo.
