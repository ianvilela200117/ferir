# MAPA 01 · A LUTA (para quem programa a etapa da variedade)

Lido em `luta.py` (2.319 linhas), `ato.py`, `leitura.py`, `agora.py`, `novas.py`, `habilidade.py`, `unica_luta.py`, `magia.py`, `pessoas.py`, `itens.py`, `oficio.py`, `estado.py`, `tabelas*.py`, `provas*.py`.
Só leitura: nenhum script do jogo e nenhuma prova rodou. `arquivo:linha` vale para o motor de hoje; um gancho novo empurra as linhas de baixo (achar pelo nome da função). `T`=tabelas, `TE`=tabelas_efeitos, `TB`=tabelas_bichos, `TL`=tabelas_leitura, `H`=tabelas_habilidades, `N`=tabelas_novas, `D`=o dado da luta.

## 1. A FORMA GERAL
- A luta é UM dicionário JSON puro, `S`. Lutadores em `S['L']` (lista de dicts), peças em `S['itens']` (`p1`, `p2`...). Um lutador se refere a outro pelo NOME; a uma peça, pela chave.
- Nada é objeto nem classe. Módulo de fora se liga por BANDEIRA em `S`: `hab, artes, magia, unicas, lenda, carga_cabeca, coruja, da_gente, duelo, ceu, masmorra, boca, mundo, desafeto`. Sem ninguém que traga a coisa, a bandeira não existe, o módulo não é chamado e a luta é a de sempre, dado por dado (a prova B0). **Todo gancho novo segue isto: `if S.get('X'): import X; ...`.**
- O caminho do mundo: `caca.py:723 · viagem.py:350 · masmorra.py:1220 · batida.py:624 · duelo.py:487 · ato.py:670` → `ato.luta_nova` (380) → `luta.nova` (150) → `luta.salva` → (cada comando) `ato.luta_roda` (440): `json.load` → `luta.leva` (as ordens) → `luta.corre(interativo=True)` → `luta.salva` → `leitura.enxuga` → `luta.situacao` → se acabou, `ato.luta_fecha` (462) → um evento `estado.aplica(E, 'luta', ef, ...)` (512).
- O caminho do banco: `luta.duelos(faz_a, faz_b, n, **kw)` (1950) → `nova(quieto=True)` → `corre`. Sem mundo, sem parada.

## 2. OS DADOS
### 2.1 `S` (nasce em `luta.py:155`)
```python
dict(r=0, L=[], itens={}, lugar={}, tempo=[], log=[], paradas=['a luta vai começar'], fim=None, ordens={}, surpresa=None, quieto=False,
     fila=[], comecou=False, usadas=[], sem_dano=0, sem_parada=0, dano_r=0, houve_parada=False, fechada=0, avisos=[])
# de uma luta de verdade, já com o mundo: 'ermo':['aranha','ratazana'], 'hab':True, 'artes':True, 'carga_cabeca':True, 'unicas':True, 'magia':True,
# 'ceu':{'q':'','trad':None}, 'dureza':{'A':1,'B':5}, 'mundo':True, 'uni_vez':'NOME', 'uni_fundo':0, 'conta':{'atar':1}, 'luta_fechada':True
```
- `fim`: `'A' | 'B' | 'impasse' | 'empate' | None`. `lugar`: `{'largura':2, 'alto':'A', 'cobertura':'B', 'sem_saida':'B'}` (todos opcionais). `tempo`: lista de chaves de `T.TEMPO`.
- `campo[k] = dict(quem, poe='chuva'|'lama'|'neblina'|'escuro', pos)` ou `dict(quem, tira, tinha)`: tempo posto por feitiço (`magia.poe_campo` 957, `acaba_campo` 973). `uni_chao`: casas armadas (6.4). `uni_auras`: auras. `mostrou`: feitiços já vistos.
### 2.2 O lutador
Vem de `pessoas.ficha` (241; o bicho, `ficha_bicho` 182) e ganha os campos da luta em DOIS lugares iguais: `nova` (165) e `_entra` (211, quem chega no meio: chamado, erguido). Os dois chamam `_campos_1b` (239). **Campo novo de luta entra só em `_campos_1b` (244), que cobre os dois.** Luta aberta e salva antes da mudança não o tem: ler sempre com `.get`.
```python
x=0, estado='pe'|'caido'|'morto'|'fugiu'|'rendido'|'saiu', feridas=[['pernas',False]], sangra=None|[q,rodadas], atordoado=0, chao=False, preso=False, abalado=False,
reac, postura='firme'|'agressiva'|'defensiva', usou=[], testou=[], morte=[ok,mal], agressor=NOME, recarga=0, sem_arma=False, resguardo=False, fugiu=False,
golpeado=[[NOME, de_longe]], ini, pv_visto, veneno=None|[q,rodadas,...], agarrado=None|NOME, encurralado=False, golpes=0, andou_t=0, feriu_t=[], sopro_r=0
# _campos_1b
barra={'cabeca':0,'pernas':0,'mana':0}, calejo_f={..+'animo'}, calejo_m={..}, firme_cabeca=0, perde_turno=False, perdidos=[], filetes=[[q,rodadas,fonte,sem_atar]],
exposto=-1, amolecido=-1, aberto=-1, prazo_r={}, acuado=False, susto_r=0, medo_fontes={}, fx_usos={}, desforra={}, turnos_n=0, efeitos_gastos=[], guardia_r=[0,0]
```
- Prazo de duas espécies: `exposto/amolecido/aberto` guardam a RODADA em que vencem (vale se `>= S['r']`; nascem −1); os de turno guardam `turnos_n` (`f['uni'][i]['ate']`, `f['areia']`). Estados de magia: `f['est']` (`preso, cego, lento, benzido, casca, no, medo...`). Das únicas: `f['uni']=[dict(k,de,ate,c={campo:valor})]`.
- Arma: `{'nome':'malho Raro','cat':2,'dado':'1d12','golpe':'impacto','alcance':1,'distancia':False,'maos':2,'recarga':0,'haste':False,'mult':11.25,'acerto':12.5,'aparo':8,'folego':2,'fmult':1.21,'efeitos':{'segundo_golpe':2},'item':'p1','d4':3,'mao':2}`. **`efeitos` da arma mora na arma**; os das outras peças, em `fontes`: `[{'item':'p4','efeitos':{'robusta':[4,2],'nao_quebra':True}}]` (`escudo:True`, `amuleto:True`, `foco:True`).
- Partes: `{'tronco':{'nome':'Couro de Ferroem','cat':0,'material':'couro','rd':0.7,'item':'p3'}, ...}`. Item: `{'tipo':'arma','cat':2,'dur':[26,30],'efeitos':[{'chave':'segundo_golpe'}],'id':'i1206','familia':'malho','teto_efeitos':4,...}` (é cópia: só `dur` e `efeitos_gastos` voltam ao estado).
### 2.3 O cenário (o arquivo que abre a luta)
```python
{'inicio':'perto','lugar':{},'surpresa':None,'tempo':['escuro'],'luz':False,'ermo':'grutas_do_vento','masmorra':ID?,
 'A':[{'id':'eu_3','controla':True},{'id':'ines'}], 'B':[{'nome':'ratazana 1','nivel':3,'atributos':{},'maestria':0,'equip':{},'moral':'testa','bicho':{'especie':'ratazana','cat':0,'armas':['dente'],'couro':'pelo','tamanho':'pequeno','tracos':['matilha'],'coragem':-2}}]}
```
`ato.luta_nova` lê as chaves UMA A UMA (420): **chave de cenário nova é ignorada calada** até alguém a ler ali. `luta.cenario` (1961) é o irmão do banco.

## 3. A RODADA E O TURNO
`corre` (1871) repete `passo` (1823) até parada ou fim.
1. `_rendem` 1825 → `duelo.responde` → **`_abre_rodada` 1739** (se a fila acabou) → `leitura.foge` → tira o próximo da `fila` → `_turno` (surpreendido não age na 1ª) → paradas de PV (50% e 25%, só quem se controla) → `leitura.abriu` → **`_fecha_rodada` 1760** quando a fila esvazia.
2. `_abre_rodada`: `r+=1`; só na 1ª, Pavor e Temível (1741); `unica_luta.rodada` 1752; `_lendas_rodada` 1753; zera `golpeado`; rola a iniciativa; monta a fila.
3. `_fecha_rodada`: únicas 1763 → sangra e dado da morte 1764 → filetes 1776 (água e chuva apagam o fogo, 1778) → veneno 1786 → regenera 1793 → `magia` 1798 → `habilidade` 1799 → `ceu` 1800 → **as fontes de medo 1801 (um teste só)** → acuado desce → quem recuou 8 casas `saiu` → `_fim` → impasse (8 rodadas sem dano que conte) → "três rodadas sem novidade".
4. `_turno` (1469): zera os do turno, fôlego +1, custos (`T.ACOES`=2 e o esforço), `magia.comeco` 1482, `habilidade.comeco` 1483, `unica_luta.comeco` 1484, dorme, perde_turno 1491, atordoado 1495, e o laço 1498: `ac = _decide(S,f,pagou)` 1507 → freio da ação a mais (só `golpe`) 1509 → `habilidade.acao` 1512 → fôlego da armadura 1516 → despacho por `ac[0]` 1517–1551 → `_fim` 1553.
   As ações: `('folego',) ('levanta',) ('pega',) ('recarrega',) ('espera',) ('anda',dx,recuo,ate) ('golpe',alvo) ('sopro',) ('lanca'|'bebe'|'atira',...) ('unica',...) ('atar',quem) ('animar',) ('sede',) ('hab',k,alvo) ('dobrar',) ('puxar',quem)`. **Tupla desconhecida cai fora do `elif` calada: gasta a ação e não faz nada.**

## 4. A CONTA DO GOLPE: `golpe` (457) → `_golpe` (516–698)
`golpe(S, a, e, w, livre='', extra=None)`: `livre` = o porquê do golpe grátis; `extra` = `None|True|'meio'`. Devolve `None` (não acertou) ou `dict(e, acertou, dano, caiu)`. Depois dele, `_extras` (862), `habilidade.extras`, `_sete`.
| passo | linha | conta |
|---|---|---|
| quem leva de verdade | 518–531 | rei, guarda (`papel`, gasta `reac`), `unica_luta.vai_golpear` → `ux={acerto,defesa,alvo,nega}` |
| ACERTO `bon` | 537–564 | arma + postura − sem fôlego 4 + medo + braço ferido + tempo 539 + escuro 540–551 + alto 552 + cobertura 554 + no meio 555 + haste 556 + `_fixo('acerto')` 559 (**teto +8**) + `ux` 561 + dons + `acerto_pena` 564 |
| DEFESA `df` | 565–573 | `defesa_de` + postura + chão/preso/resguardo + `_fixo('defesa')` 566 (**teto +8**) + aberto −4 568 + tempo 571 − flanco 3 por homem 572 + magia 573 |
| a mira | 574–581 | contra armadura de categoria maior, se compensa |
| O DADO | 585–586 | d4 do atributo, depois `jogada` (dois d20 que explodem); única que rola de novo 592 |
| erro/aparo | 593–618 | falha gasta a arma; aparado gasta o aço pior; `habilidade.errou`, `unica_luta.errou` |
| onde | 623–624 | `T.ONDE[D.d(10)]` (1 cabeça, 2–3 braços, 4–7 tronco, 8–10 pernas); `novas.onde` |
| PROTEÇÃO | 625–637 | `rd × T.MATRIZ[golpe][material]`, metade no crítico; quebra, mira, perfura, lobo, `unica_luta.protecao` |
| OS DADOS | 639–643 | `vh` (crítico 2, especial), `vz` (até 4), `soma_x` |
| dano de base | 644 | `hoje = int(soma × K_DANO(4) × w['mult'] / prot × w['fmult'])` |
| **A PILHA** | 645–648 | `dano = ... × _pilha(...)`; **nunca mais que `TE.TETO_PILHA`(7) × `hoje`** |
| cortes do alvo | 651–657 | magia, dons, males, `unica_luta.dano`, `unica_gente.golpe` (DEPOIS do teto) |
| desgaste | 658–662 | aço gasta aço |
| PV | 663–671 | `pv -= dano`; `_feriu`; `desafeto`; a linha do registro 666; Devolve 667; fogo de volta 671; dano 0 sai em 675 |
| ferida/queda | 678–681 | `_cai` (1023) se zerou; `_ferida` (951) se `dano >= pvmax*T.FERIDA` ou crítico |
| **o que o golpe põe** | 682–697 | `_depois_1b` 682, únicas de ofício, lendas, `habilidade.acertou` 685, `derruba` 687, bichos 689, moral 690–693, `magia.feriu` 694, maré, únicas 696, `unica_gente.feriu` 697 |

`_pilha` (493): `(1+min(1,00; PEÇAS)) × arte<1 × (1+min(0,40; TÉCNICA)) × fúria × (1+min(0,60; DOM)) × 1,5 exposto × 0,75 amolecido × (1−curva(couraça), até 75%) × 0,5 se 'meio'`.
**Onde um número novo entra:** acerto/Defesa/coragem/resistência → dentro de `_fixo` (369–395), nunca solto em `bon`; dano → somar em `pc` dentro de `_pilha` (até 503), no grupo certo; proteção → depois de 637; dano levado (fraqueza ou resistência a elemento) → depois de 657, mas ali já passou o teto de 7×: um multiplicador acima de 1 deve ir em `_pilha`.
Feitiço NÃO passa por aqui: `magia.fere(S,a,e,dano,crit,k,c,queima,atordoa)` (549) e `unica_luta._fere(S,f,e,d,que,queima)` (471). **Efeito "quem fere/é ferido" que valha para tudo precisa dos TRÊS lugares** (`_golpe` 682, `magia.fere`, `unica_luta._fere`), mais os filetes (1776) e o veneno (1786).

## 5. EFEITOS DE PEÇA NA LUTA
- `TE.EFEITOS` (61): 21 de número e 26 de regra. `dict(tipo='numero', pecas=('arma',), valores=GUME, nome='Gume', faz='dano a mais: +{v}', grupo='pecas', medida='...')` · `dict(tipo='regra', forca='normal', pecas=('arma',), nome='Expõe', faz='...', medida='...')`. Opcionais: `familias, golpes, perto, pesada, grupo, familia, fixo, usos('luta'|'dia'), cena, contra, defeito`.
- `forca` abre a porta (`FORCA_PORTA` 20): fraco Comum, normal Incomum, forte Épica(3), apelão Lendária(5). Não há força própria de Rara, Única ou Mítica: criar uma pede mexer em `FORCAS, FORCA_PORTA, FORCA_PONTOS, PISO_PONTOS, forca_da_cat, cabe_forca` (19–30).
- `TE.valor(k,cat,cheio,vidro)` (150): regra → `True`; número → `valores[cat]`. **O número nunca se guarda na peça.** `pessoas._efeitos` (94) monta `{chave: valor}` da peça que não dorme nem quebrou. O efeito que não está em `TE.EFEITOS` vale `e.get('valor', True)`.
- Na luta: arma → `(w.get('efeitos') or {}).get(k)`; o resto → `efeito(S, f, k)` (357: a maior fonte que vale; o escudo só com arma de uma mão; P5), `_fonte` (363: de que peça vem, para gastar).
- Uso por luta: `f['usou'].append(k)` ou `f['fx_usos'][k]=1`. Uso por dia: `e['efeitos_gastos'].append([it['id'], k])` (modelo: `_salva` 1002) → `ato.luta_fecha` → `['item', id, 'efeito', 'gasta', k]`; só aceito se `usos=='dia'` (`estado.py:1062`).

## 6. ESTADOS, CARGA, MEDO, LUGAR
### 6.1 Estado com prazo: `_prazo(S, e, campo, dur)` (780)
Soma uma vez por rodada, até 3 rodadas (`TE.PRAZO_MAX`). Lê `e[campo]` direto: o campo TEM de existir (pôr em `_campos_1b`; em luta velha, `e.setdefault(campo, -1)` antes).
### 6.2 Fogo e sangue: `_filete(S, e, q, rodadas, fonte, soma=True, sem_atar=False)` (791)
`fonte='fogo'` é fogo (a água apaga); até 3 filetes, o quarto toma o lugar do mais fraco; respeita juras e classe. **"Queimar" já existe: é esta chamada.** Veneno: `e['veneno']`. Uma ferida: `_ferida` (951).
### 6.3 Carga e calejo: `_carga(S, e, w, fam, q, pc, vestida, extra)` (828)
Metade se a armadura é de categoria maior, dobro no nu, metade no golpe extra. Cheia (`resistencia` 816: 6 + Vigor/2 + 4 por calejo + 4 chefe + Robusta até 16): `cabeca` = perde o turno e fica aberto; `pernas` = chão; `mana` = atado. Calejo +1: cada vez custa mais. Ninguém perde mais de 1 turno em 3 (`_pode_perder` 823). Tirar turno por fora: `magia.tira_turno` (1017), que respeita isso.
Família nova: `TE.FAMILIAS`+`FAMILIA_DIZ` (247–249) e um ramo depois de `elif fam == 'pernas'`. Cuidado: luta salva tem `barra` sem a chave nova (KeyError).
### 6.4 Medo e moral: `_moral(S, f, motivo, cd=None)` (1046)
Escada: firme → abalado (−2) → acuado (−4, não avança) → quebra (bicho foge; gente foge, ou se rende se PV<25% ou sem saída). Quem o jogador comanda para no abalado. **A forma barata e certa de assustar é `e['medo_fontes']['minha_chave'] = cd`**: um teste só no fim da rodada, contra a maior CD, +1 por fonte a mais (até +2). Motivo escrito novo pede CD em `T.MORAL`/`TB.MORAL` e frase em `SUSTOS` (268). `sem vida` não sente medo.
### 6.5 Casas e movimento
- Uma linha só: `x` inteiro, 1 casa ≈ 3 m; A à esquerda (0), B em `T.INICIO` (longe 8, perto 3, colado 1). `T.PASSO` 2 por ação; lama e água 1. Vários podem estar na mesma casa; com `largura`, cabe a soma de `ocupa`.
- `_livre(S,f,nx,avanca)` (1200): `'sim'|'troca'|'contorna'|''`. **Obstáculo ou parede nova = devolver `''` aqui** (vale para andar, fugir, empurrar e saltar). `_anda` (1235): casa a casa; o passo acontece em **1263** `f['x'] = nx`, e logo depois vêm as armadilhas das únicas e o golpe livre.
- **Empurrar já existe**: `habilidade._move(S,a,e)` (1003: pode? não quem é maior, firme, imaterial ou agarrado) e `habilidade._desliza(S,f,dx,casas)` (1006 → quantas andou, sem golpe livre). Também `unica_luta._empurra` (431) e `magia.empurra` (848). Lado: `1 if e['x']>a['x'] else -1 if e['x']<a['x'] else L.frente(a)`.
- **Empurrar CONTRA algo** = `q = _desliza(...)`; se `q < casas`, algo o parou: aí entra o efeito. Conferir antes o `_move` (quem não se empurra também dá 0) e o que o parou: `_livre` nega por parede, mas também por gente do outro lado na casa ou corredor cheio. `_desliza` não chama armadilha nenhuma.
- Casa armada (das únicas): `S['uni_chao']=[dict(k,de,lado,x=[casas],n={...},ate,todos,ja={})]`, `unica_luta.pisa` (1286). Só quem anda na luta de únicas a dispara: não serve de base ao cenário comum.
- Cerco: 4 à volta e mais 2 de haste (`T.CERCO`, `T.CERCO_HASTE`; o bicho tem o dele em `cerco`) por `_vaga` (428); no corredor não há. Flanco em 572.
### 6.6 Lugar e tempo
- `_confere` (124) recusa ANTES de qualquer dado: só `largura, alto, cobertura, sem_saida` (131) e só chaves de `T.TEMPO` (129). `situacao` (1924) escreve chave que não conhece como `k: v`.
- `T.TEMPO`: `escuro` acerto −4 tiro −8 · `chuva` tiro −4 · `vento` tiro −2 · `neblina` tiro −4, sem tiro a mais de 3 casas · `lama` passo 1 · `calor` fôlego da armadura +1 · `água` passo 1, defesa −2, fôlego 1. Campos lidos: `acerto, tiro, defesa, passo, folego, folego_armadura, sem_tiro_longe`. Mudar no meio: mexer em `S['tempo']` (como `magia.poe_campo`), sempre com quem o tira depois.
- O céu do dia: `ceu.na_luta` (243, escolhe um tempo ao abrir), `ceu.abre` (267), `ceu.fecha_rodada` (296, prazo da neblina e da lama), `ceu.rajada` (318).

## 7. QUEM DECIDE: `_decide(S, f, pagou)` (1302–1390)
Ordem: mago sem ordem 1304 → ordem dele ou do grupo (1305–1308) → `unica_luta.decide` 1309 → `habilidade.decide` **1318** (técnicas e Artes; para o robô, `_robo_arte` hab 1034, `_robo_quer` 1051, `novas.robo` 269) → `magia.decide` **1322** → atar/animar/sede 1329 → Sede do robô → sem fôlego → levanta → ata-se → anima → dons → apanha a arma → recuar → recarrega → atirador que recua → alvo preferido **1356** → sopro → vai até o preferido → **escolha do alvo 1367–1375** → guarda → preso → segurar → acuado → `_rumo` (avança).
- O alvo hoje: o da ordem; senão `f['cacado']` (nome, só robô); senão, entre quem alcança sem penalidade: Voz de Comando, o Mata-X, **o agressor com `D.d(10)<=6`**, ou o de menor PV em proporção. O dado só rola se há agressor ao alcance.
- **Alvo pela índole, sem dado e sem mexer na conta**: gravar `f['cacado'] = NOME` no começo do turno do robô (gancho em 1484). O `cacado` faz ele ANDAR até o alvo, passando pelos outros: para bicho e bandido, bom; para quem guarda, não usar. Já tem um dono: a técnica de romper a linha (`catalogo.py:138–144`) o grava; não passar por cima se ele já existe.
- Alvo pela índole só entre os que alcança: depois de 1372, `if vz is None and S.get('indole') and not f.get('controla'): vz = X.escolhe(S, f, limpos)` (devolve a dupla de `limpos` ou None). Se devolver, o d10 não rola: por isso a bandeira.
- Manobra do robô: em 1318, antes do `habilidade.decide`: `r = X.manobra(S, f, o, pagou)`, que devolve uma das tuplas da seção 3.
- `_decide` roda também NO ENSAIO da leitura (outro dado, cópia de `S`): nada de estado em módulo, arquivo ou `E`.
- Medo e índole: `f['coragem']`, `f['moral']='firme'`, traços em `f['tracos']` (`tem(f,'...')`; traço desconhecido é `sys.exit` em `pessoas._tracos` 153).

## 8. ORDENS E PARADAS
- `ordem(S, 'Nome: ...')` (2076). Guarda `S['ordens'][NOME] = dict(acao, alvo, postura?, antes?, sempre?)`; `S['ordens']['grupo'] = 'atacar'|'segurar'|'recuar'`. Recusa é `sys.exit` antes de qualquer dado.
- `leva` (2219) aceita várias por comando e monta a fila de cada um: única que não gasta ação → as de uma vez → a que fica. `antes` é a de baixo; `_acabou` (1190) devolve a vez.
- Listas fechadas: `_DIRETAS` 2022 (nome logo depois do verbo), `_FECHOS` 2023, `UMA_VEZ` 2192, `_escrita` 2207, `_ACOES` 2270 (o que não está aqui é tratado como nome de técnica), e a recusa final **2176** (`ação desconhecida`), cuja frase lista tudo.
- `_para(S, f, txt, so_controlado=False)` (1167): só para se é do lado A, líder, ou se o texto tem `rendeu`. O texto vai à mesa tal e qual. `estresse.py` tem uma lista de frases de parada (desconhecida vira "outro motivo", não reprova).
- `render` (1121/1134) já existe para o jogador. **Poupar e render o inimigo no meio**: `f['estado']='rendido'; diz; _para(S,f,f"{nome} se rendeu"); líder → _moral dos seus 'lider_caiu'; _fim(S)` (copiar de `_rende` 1121).

## 9. A TELA: leitura, agora, novas
- `luta.situacao` (1920) → `leitura.linhas` (756; engole QUALQUER exceção e cai para a tela seca de `agora.linhas`: **erro em código novo ali some calado**; provar com a chamada direta).
- `leitura.guardado` (32) copia `S` por pickle e troca o dado: ler nunca muda a luta (prova LE1). O ensaio (`SEMENTE` 310000, 100 vezes) roda a luta de verdade com a ordem posta; ação nova entra sozinha na conta de vitória.
- O que o inimigo ainda não mostrou se apaga na cópia: `_esquece_dele` (51), lista fechada `hab, unicas, feiticos, fases, sopro, carga, elixires, encantos, classe, lenda, dons, sede_arma`. **Campo secreto novo de inimigo entra aqui, ou a tela conta o segredo.** Bandeira nova que depende dele, em `_bandeiras` (70).
- "O QUE ELES VÃO FAZER": `_pesa_mais` (161) traduz a tupla da ação numa chave de `TL.ATOS` (tabelas_leitura.py:21, `(singular, plural)` com `{a}` alvo e `{q}` coisa). Tupla desconhecida vira "espera": mentira na tela.
- As ordens que a tela mostra: `leitura.opcoes` (398) = `sempre` (342, molde `_op(k,nome,ordem,faz,...)`) + **`agora.opcoes` (281), linha 284: `out = _unicas(S,f) + (_habs+_artes) + _magia(S,f,al)`**; cada uma é `dict(k,nome,ordem,faz,preco,pode,porque)` e a `ordem` é conferida pelo próprio `luta.ordem` (`recusa` 39, numa cópia). Tela com teto de bytes (`TL.TELA`): o que é bom demais ou fraco demais cai.
- Gestos (`novas.py`): `gestos_de` (227) só dá a quem o jogador comanda, do lado A, que não é bicho; `tem_gesto` (237) liga `S['hab']` e `S['artes']`; `robo` (269) nega gesto na linha **272**.
- Artes e gestos são LINHAS de tabela: `'empurrao': dict(nome='o Empurrão', arvore='peso', ramo=1, porte='pequena', alvo='um', alc=None, folego=1, acoes=1, cena='...', g=dict(acerto=_G6(6), dano=(1.25,...), afasta=_G6(2)), faz='...')`. O executor (`habilidade.arte_faz` 884, `_arte_efeitos` 968) já sabe: `queima, sangra, cabeca, puxa, pernas, afasta, derruba, turno, tonteia, prende, cega`, e `onde` para a parte. Alvo: `um|colados|volta|linha|casa|si`.

## 10. O FIM E O QUE VOLTA
- `_fim` (1729) vê os lados; `_fecha_luta` (1850): 1 de durabilidade em toda peça de `usadas` (menos `nao_quebra`), veneno que sobra, caído do vencedor fica estável, o outro rola a morte (CD 12).
- `ato.luta_fecha` (462): por lutador COM `id` em `E['gente']`: PV (478…), feridas novas, `_magia_volta`, `habilidade.volta`, `dons.volta`, únicas, `unica_gente.volta`, `pecas.volta`, `leitura.volta`, `bancada.volta` 492, morte, cansaço, treino de atributos. Tudo numa lista `ef`, um evento só (512), tranca da luta em 513. Depois: subida de grau, `catalogo.eco`, `classe.da_luta`, `batida.da_luta`, `duelo.fecha`, `desafeto.nasce`.
- **Quem não tem `id` não volta**: bicho e bandido de cena somem. O inimigo que fugiu com nome é obra do `desafeto.nasce` (533).
- Salvar: `salva` (1990) é `json.dump(..., indent=1)`. Ao voltar: tupla vira lista, chave inteira vira texto, `set` e objeto quebram. Cada comando é um processo novo: nada em variável de módulo sobrevive.

## 11. OS GANCHOS (a tabela para o contrato)
| para | onde | entra → sai | a linha |
|---|---|---|---|
| levar coisa do mundo à luta | `ato.py:425–426` | `E,S` (e `C`, o cenário) | `if C.get('cena'): import cena; cena.abre(S, C['cena'])` |
| campo na ficha de cada um | `pessoas.py:334–343` | `p` → `F[...]` | `if p.get('indole'): F['indole'] = p['indole']` |
| ligar o módulo (banco também) | `luta.py:194` (antes da magia, em `nova`) e `_entra` 211 | `S` | `if any(f.get('X') for f in S['L']): S['X'] = True` |
| começo da rodada | `luta.py:1753` | `S` | `if S.get('cena'): cena.rodada(S)` |
| fim da rodada (fogo que se espalha) | `luta.py:1800`, antes do medo | `S` | `if S.get('cena'): cena.fecha_rodada(S)` |
| começo do turno | `luta.py:1484–1488` | `S,f` | `if S.get('indole') ...: indole.comeco(S,f)` |
| manobra do robô | `luta.py:1318`, antes | → tupla ou None | seção 7 |
| alvo do robô | `luta.py:1372`, depois | `limpos` → dupla ou None | seção 7 |
| ação nova | `luta.py:1551`, depois | `ac` | `elif ac[0] == 'cena': cena.faz(S, f, ac)` |
| pisou numa casa | `luta.py:1263`, depois | `S,f,de` → True para o passo | `if S.get('cena') and cena.pisou(S, f, de): break` |
| parede, obstáculo | `luta.py:1204`, no topo de `_livre` | → `''` | `if S.get('cena') and cena.barra(S, f, nx): return ''` |
| empurrado contra algo | `habilidade.py:989` (o `afasta`, em `_arte_efeitos`) | `q`, `v` | `if q < v and S.get('cena') and _move(S, a, e): cena.bateu(S, a, e, v - q)` |
| número fixo no acerto/Defesa | dentro de `_fixo` 375–395 | soma em `v` | respeita o +8 sozinho |
| dano contra tal alvo, elemento | `_pilha` até 503 | soma em `pc` | respeita +100% e 7× |
| resistência do alvo (corta) | `luta.py:657`, depois | `dano` → `dano` | `if S.get('elem'): dano = elem.corta(S,a,e,w,dano)` |
| a arma feriu | `_depois_1b` 753, dentro | `S,a,e,w,dano` | um `if ef.get('chave'):` |
| a armadura foi ferida | `luta.py:682`, linha própria depois | idem | `if efeito(S,e,'chave'): ...` (o `_depois_1b` sai cedo se a ARMA não tem efeito) |
| feitiço feriu | `magia.fere` 549, fim | `S,a,e,dano,k` | espelho do de cima |
| ia cair | `_cai` 1026, antes do `_salva` | → True segura | modelo da linha 1025 |
| opções na tela | `agora.py:284` | lista de dicts | `+ X.agora(S, f)` |
| linha no quadro | `luta.linha_1b` 1903–1917 | `L_.append(...)` | estado novo visível |
| frase do ensaio | `leitura._pesa_mais` 161 + `TL.ATOS` | tupla → chave | sem isto sai "espera" |
| segredo do inimigo | `leitura._esquece_dele` 51 | apaga na cópia | obrigatório para índole/plano |
| volta ao estado | `ato.py:492`, depois | `ef += X.volta(E, S, f, pid, ja=ef)` | efeitos no formato de `estado.aplica` |
| depois da luta (fama, notícia) | `ato.py:533`, depois | linhas | `linhas += [...]` |

## 12. RECEITAS
### 12.1 Um efeito de regra novo, do começo ao fim (ex.: `estilhaca`, na arma, normal)
1. `tabelas_efeitos.py:61+`: a linha, **no fim do grupo** (a ordem do dicionário alimenta sorteios). Número fixo do efeito em constante no mesmo arquivo. `itens.EFEITOS` se monta sozinho (`itens.py:43–54`): `estado`, `itens.efeito_erro` (119) e a mesa passam a aceitá-lo.
2. A regra em `luta.py`: arma → dentro de `_depois_1b`; armadura/escudo/amuleto → linha própria depois de 682; na defesa → `_fixo` ou depois de 657. Sem dado, se der; se rolar, só com o efeito presente.
3. A frase `diz(S, f"    ...")` e o contador `_conta(S, 'estilhaca')`.
4. Quem o escolhe: `TE.JEITO_LUTA` (275) e `TE.RECEITA_PAPEL` (273). Fora delas ele entra só no resto embaralhado (`oficio.py:1639`). A forja filtra por `TE.cabe` e `escolhe_nao` (`oficio.py:1608`).
5. A medida: uma linha no `cenas` de `provas.ef2` (**821**): `'estilhaca': lambda k, q: _pontos(lambda: [_g('com', {'arma': {k: True}})], lambda: [_g('sem')], q, 4123)`. Faixa por força: fraco 0–5, normal 5–10, forte 10–20, apelão 20–40 pontos (folga 1). **Regra sem linha em `cenas` PASSA como "sem vitória a medir": é dívida, não aprovação.**
6. Número novo: lista de 8 valores crescentes, e a EF1 (790) o mede sozinho em 8 categorias contra o teto (Comum 5, Incomum/Rara 10, Épica/Única 20, Lendária+ 40).
7. Apelão novo: um por peça e um acordado por pessoa já saem de graça (`apelao_de_regra` 140); falta passar na EF8 (os freios).
8. Validações que recusam: chave a mais no efeito da peça (`efeito_erro`: só `chave, cheio, emprestado, contra, gasto, vidro`), `contra` fora da Caçadora, `cheio` em regra, tipo de peça, porta, teto de efeitos (`estado.py:2124, 2175`), dois apelões (2198).
### 12.2 Um estado novo (ex.: `encharcado`: o raio pega mais, o fogo menos)
1. `_campos_1b` 244: `encharcado=-1`. 2. Pôr: `_prazo(S, e, 'encharcado', 1)`. 3. Ler: `if e.get('encharcado', -1) >= S['r']` em `_pilha`, `_filete` ou `magia.fere`. 4. Mostrar: `linha_1b` 1903. 5. `estresse.confere_1b` (136): o prazo nunca passa de `r+2`. 6. Se condiciona técnica: `novas.esta` (30) e `ESTADOS`. 7. Nunca somar um segundo turno perdido: usar `magia.tira_turno` ou a carga.
### 12.3 Uma ordem nova (ex.: `ameacar ALVO`)
Barato primeiro: se cabe numa linha de `H.ARTES`/`N.GESTOS`, a ordem é `fazer NOME em ALVO` e tudo (fila, tela, ensaio, recusa, robô) já existe. Só com verbo próprio:
1. `ordem`: ramo ANTES de 2176, copiado do de `sede` (2160–2164): conferir, `antes = S['ordens'].get(nome)` (pulando a da mesma espécie), `f['controla']=True; f['acuado']=False; S['ordens'][nome]=dict(acao='ameacar', alvo=..., antes=antes)`. 2. Frase de 2176 e o texto do topo (40–47). 3. `_ACOES` 2270, `UMA_VEZ` 2192, `_DIRETAS` 2022, `_escrita` 2207 (quem leva alvo sem `em`). 4. `_decide` 1329: `_acabou(S,f,o)`, devolver `('ameacar', alvo)`; conferir se o alvo ainda está lá e, se não, `_para` e não gastar. 5. `_turno` 1551: o ramo; fôlego da armadura (1516) só se mexe o corpo. 6. `leitura._pesa_mais`+`TL.ATOS`; `agora.opcoes`. 7. Prova no molde de `provas_luta_cli.py` (LC1–LC7).
Conversa no meio da luta: a ordem gasta 1 ação e liga-se à moral por `medo_fontes` (ameaçar), a `_rende` do lado de lá (aceitar rendição) ou a `S['fim']='impasse'` com `diz` (acordo: os dois se separam; o que se combinou é evento do ato, depois de `luta_fecha`).
### 12.4 Um evento de cenário (empurrar, queimar, derrubar)
Dono único: módulo `cena.py` e `tabelas_cena.py`; dado em `S['cena'] = [dict(k='braseiro', x=[2], nome='o braseiro', feito=False, ...)]`, separado de `S['lugar']` (assim `_confere` não muda e a luta sem cena é a de sempre).
1. Quem o põe: o cenário (`caca.py:722`, `viagem.py:348`, `masmorra.py:1219`, `batida.py:623`, `duelo.py:487`) com `cena=[...]`, sorteado por característica do lugar com a sorte do mundo; `ato.py:426` o lê. 2. Mostrar: a linha do lugar em `situacao` 1923 (o jogador só usa o que vê). 3. Usar: ordem ou Arte de cena (12.3): `derrubar a estante em RUI`: testa como o golpe (ou `_derruba`), `_carga(...,'pernas')` ou `chao=True`, dano por `unica_luta._fere` ou um par dele (a única via de dano sem golpe pronta). 4. Queimar: `_filete(...,'fogo')` em quem está na casa, no fim da rodada; chuva e água apagam. 5. Empurrar contra: gancho do `afasta`. 6. O robô também usa: `X.manobra`. 7. Cada coisa se gasta (`feito=True`): sem isto vira a melhor ordem de toda rodada. 8. Dano de cena escala com quem usa ou com a categoria do lugar, nunca fixo: PV vai de dezenas a dezenas de milhares.
### 12.5 Gestos na mão do inimigo
`novas.gestos_de` 229 e `tem_gesto` 237: trocar o `controla and lado=='A'` por "ou `S.get('indole')` e é gente"; `robo` 272: em vez de `return False`, a regra (o de condição só com a condição: `novas.esta`); `_esquece_dele` já esconde `hab`. Ligar pela bandeira posta em `ato.luta_nova`, nunca em `nova` (o banco e a B0 não podem ter gesto em robô). Isto endurece toda luta do mundo: remedir com `provas_mundo.py` e com a força dos inimigos de nível baixo.

## 13. PROVAS E ARMADILHAS
- `python3 provas.py [N] [magia|efeitos|efeitos tabela|magia5]` (padrão 600 lutas). `METAS` 46: iguais 50%, cada arma Rara nível 60 entre 35 e 65%, "50 Raro+2 contra 500" 45–75%. EF1/EF2/EF4 (o conjunto Lendário contra o exército)/EF8. Régua do pedido: medir ANTES e DEPOIS o Lendário contra o exército, a Mítica (hoje ninguém a forja) e o nível baixo com peça baixa.
- **B0 (1138; `B0_REF='dbb6c3e'`, 726)**: as mesmas lutas no motor velho e no de hoje, registro igual byte a byte. O script sorteia de `list(...)` de: `T.FAMILIAS, T.MATERIAIS, T.TEMPO, T.MOLDES, T.TRADICOES, T.FEITICOS` (menos `NOVOS`), `TB.ESPECIES, TB.TRACOS, TB.TAMANHOS`. **Chave nova em qualquer uma dessas tabelas muda o sorteio e quebra a B0**: tempo, material, família, espécie ou traço novo vai em tabela à parte (como `T.TRACOS_NOVOS`, `tabelas_criaturas`, `tabelas_feiticos.NOVOS`), ou o script da B0 passa a descontá-lo. Mudar uma frase de `diz` de luta comum também a quebra.
- Outras de semente fixa: `provas_4b.py:110` (B2) e `provas_povos.py:106` (CO2), contra `dados/semente_fixa_sem_magia.txt`. De tela: `provas_leitura.py` (LE1 a regra de ouro, LE2 o segredo). De linha de comando: `provas_luta_cli.py`. Fumaça: `estresse.py` (invariantes: barra ≤ resistência, filetes ≤ 3, prazos, `acuado` só com `abalado` e nunca em quem se comanda; o dono do `campo` está na luta). Artes: `provas_habilidades.py` HB14 mede toda linha de `H.ARTES`. Gestos: `provas_novas.py`.
- **Um dado a mais muda tudo que vem depois.** Um `D.d()` sem bandeira muda a luta inteira. `D` é `luta.D` (nunca `random` direto: o ensaio troca o `D`, e `random` solto vaza dele). `if` antes do dado, sempre.
- Chave nova em `TE.EFEITOS`: os embaralhos `numero|iid` e `efeito|iid` (`oficio.py:1637–1638`) e os de `pecas.py:50, 62, 79` mudam para peça AINDA não escolhida; a peça pronta está gravada e não muda. Provas com efeito esperado por semente (`provas_pecas.py`, `provas_oficio*`) podem pedir remedida.
- `luta._decide`, `luta._turno`, `luta.D` são trocados por nome em provas e no ensaio: chamar por `L._decide`, não guardar referência no import.
- `luta.py` é importada como `__main__` e como `luta` (52, 65): módulo novo importa DENTRO da função (`import cena`), senão há import em círculo.
- Teto que não se fura por engano: +8 fixo, +100/40/60% por grupo, 7× a pilha, 75% de couraça, 4× dados, resistência 16, 3 filetes, 3 rodadas de prazo, 1 turno perdido em 3, 1 salvamento de 1 PV por dia. O que entra depois da linha 648 passa por fora do 7×.
- Dano de feitiço, de filete, de veneno, de Devolve e de única não passa pela pilha: `exposto` vale no feitiço por conta do `magia.py`.
- `_moral` e `_carga` já tratam bicho, sem vida, quem se comanda e o chefe: não reescrever a exceção no módulo novo.
- Dois lugares com a mesma lista de campos (`nova` 165 e `_entra` 211) e dois leitores de cenário (`ato.luta_nova` 420 e `luta.cenario` 1961): mudar um só é defeito que só aparece com chamado ou no banco.
- Documentos que citam a conta "21 de número e 26 de regra": `itens.py`, `tabelas_efeitos.py`, `REGRAS.md`, `GUIA_MUNDO.md`. Só texto, mas a mesa lê.
- Luta aberta na hora da atualização: roda com o código novo e o `S` velho. Todo campo e bandeira novos por `.get`; nada de migrar `S`.
