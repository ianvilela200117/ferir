# 09 · O SAVE DE FERROEM (SÓ O MESTRE)

Segredo: traz o inimigo do fio, a herança e as peças altas do mundo. Não citar na mesa nem em arquivo que o jogador lê.
Lido em `motor10/mundo/` no commit 5b65687, Dia 432, bloco 2, turno 133 aberto. Só leitura: nada foi mudado. Os números derivados saíram de uma cópia.
Caminhos: `gente` = `mundo/gente.json`, `itens` = `mundo/itens.json`, `mm` = `mundo/mundo.json`. O gravador inteiro está no mapa 05.

## 0. Em doze linhas
1. O jogador é `gente["eu_3"]` (Ferroem). `eu` (Ferord) e `eu_2` (Fenrir) morreram e continuam no save. `estado.eu(E)` (estado.py:233) devolve o PRIMEIRO com `jogador:true`.
2. Nível 13, PV 163/163, 9 de prata, Mana 12/12, forja 4 (Mestre), malho 2, comércio 2. Classe `temperador` (Incomum, do NUCLEO), `linha:["malhador"]`.
3. 14 peças, 7 habilidades (4 ocupam vaga, 4 vagas: CHEIO), 8 nós de árvore, 1 ponto livre, 3 feitiços.
4. Encomenda: 1, em `gente.eu_3.marca.u_obra.L[0]` (espada Rara para Taskar, 972, até o Dia 470). `itens.obras` está vazio: não há obra na bancada.
5. Perguntas abertas: 2 (o ponto do nível 13; pedir adiantamento a Taskar). Não sobrevivem se um código de expansão as renumerar ou esvaziar.
6. `estado.valida(E)` hoje devolve `[]`. A entrada deve parar se deixar de devolver.
7. A entrada não abre nem fecha turno, não anda o relógio, não rola dado; `relogio.eventos` cresce (36294), `dia/bloco/semente` não.
8. A pessoa inteira pode ser comparada por hash (seção 9). O contrato é: hash igual, ou diferença só em chaves NOVAS declaradas.
9. O risco maior não é o JSON: é o DERIVADO mudar com o JSON igual (tabela que muda efeito, vaga, PV, prumo). Comparar os dois.
10. O outro risco: o calendário. Porta no 433, duelo no 435, oficina atrasada. Compare LOGO após a entrada, nunca depois dos 30 dias.
11. As classes de cerca de 150 pessoas são chaves GERADAS (`C:`, `I:`, `X:`, `L:`): não renomear, tirar ou reordenar os moldes.
12. Porta barata para dado novo por pessoa: `['pessoa',pid,'marca.CHAVE','poe',v]`: o gravador aceita qualquer chave e valor.

## 1. A ficha literal (`gente.eu_3`)
```python
{'nome':'Ferroem','lugar':'vale_do_corvo','grau_oficio':'aprendiz','nivel':13,'moedas':9,'pv':163,'mana':12,'experiencia':25,'pontos':1,'fama':19,
 'estado':'vivo','jogador':True,'povo':'anão','idade':31,'inclinacao':'forja','tradicao':'fé','casa':'c_matos_varzea_brava','pais':['eulalia'],'lacos':{'eulalia':'pai'},
 'sobre':'cresceu na forja da família; tem a mão de Iniciante na forja e no malho (de criação: o sangue é de outro povo)',
 'atributos':{'Força':74,'Agilidade':31,'Vigor':80,'Vontade':66,'Percepção':53,'Afinidade':60,'Inteligência':60,'Sabedoria':56,'Carisma':39,'Astúcia':45,'Empatia':51,'Sorte':47},
 'treino_at':{'Força':248,'Vigor':375,'Percepção':37,'Carisma':24,'Astúcia':21,'Agilidade':9,'Sabedoria':75,'Sorte':15,'Inteligência':20,'Vontade':41,'Empatia':10},
 'maestria':{'forja':4,'malho':2,'comércio':2},'treino':{'forja':274,'malho':59,'comércio':21,'coleta':2,'fé':15,'caça':1},
 'talento':{'haste':-2,'couro':1,'pacto':2},            # Negado, Jeitoso, Prodígio
 'corpo':{'fome':1,'sono':0,'cansaco':0},
 'feridas':[{'parte':'braços','grave':False,'dia':375,'repouso':3.5},{'parte':'tronco','grave':False,'dia':402,'repouso':0}],
 'carga':{'madeira:0':1,'comida':1,'couro:0':7,'metal:0':8},
 'arvore':['peso_tranco','forja_olho','forja_tempera','peso_batida','peso_bigorna','forja_malho','forja_dura','forja_prumo'],
 'feiticos':['remendar','cura','amparo'],'voto':{'qual':'lâmina','santuario':'varzea_brava','dia':329},'vicios':['olho_fogo'],
 'alcunhas':[{'nome':'o Sangue de Urka','boa':True,'dia':379,'tipo':'fio','onde':'varzea_da_nevoa'}],
 'memoria':[{'dia':360,'de':'branca','o_que':'Dia 360: Branca e Danano responderam ao recado: ...','peso':1}],
 'classe':{'chave':'temperador','nome':'o Temperador','rar':'Incomum','desde':390,'via':'oferta','degrau':0,'voto':None,'apagada':None,'linha':['malhador']},
 'habilidades':{...},'marca':{...}}                      # seções 1.1 e 1.3
```
NÃO tem: `dom`, `dom_raro`, `dons_feito`, `juramento`, `trancas`, `classe2`, `afeto`, `guilda`, `papel`, `querer`, `divida`. As 37 chaves acima são todas.
A ordem das chaves do dict não importa (o hash ordena), a das listas sim (`arvore`, `feiticos`, `memoria`).

### 1.1 Habilidades (grau 0 Iniciante a 5 Grão-Mestre)
| chave | literal (`feitos:[]` e `dia_grau:null` salvo nota) | tipo na tabela | ocupa vaga |
|---|---|---|---|
| tranco | `{grau:1,marcas:10,origem:"arvore",desde:310}` | declarada | sim |
| giro_malho | `{grau:1,marcas:15,origem:"mestre",desde:310}` | arte | sim |
| tempera_certa | `{grau:1,marcas:20,origem:"arvore",desde:311,usada:428}` | ativa | sim |
| bigorna | `{grau:1,marcas:10,origem:"arvore",desde:321}` | postura | sim |
| malho_quente | `{grau:2,marcas:36,origem:"arvore",desde:310,classe:true}` | passiva | não |
| paciencia | `{grau:1,marcas:12,origem:"classe:temperador",desde:390,classe:true}` | ativa de classe | não |
| ler_peca | `{grau:1,marcas:16,origem:"classe:temperador",desde:390,classe:true}` | passiva | não |

Vagas: 4 de 4 (`tabelas_arvore.vagas_do_nivel(13)`=4, :29; a quinta vem no nível 25).
Na área 9 (vaga separada para a passiva), a conta dele: nenhuma passiva ocupa vaga hoje, então 4 ativas seguem em 4 e as passivas começam com 2 (malho_quente, ler_peca) isentas por `classe:true`.
Se a vaga de ativa BAIXAR de 4 no nível 13, o save fica torto na hora (estado.py:2599) e ele não aprende (estado.py:1471).
**malho_quente tem `origem:"arvore"` mas `classe:true`** (veio do Malhador e ficou). Quem recalcular "é da classe" pela origem o põe a ocupar vaga: 5 de 4.

### 1.2 Árvore, classe, dons, magia
- Nós: peso_tranco (de nascença, não gasta), peso_batida, peso_bigorna; forja_olho (soma+1), forja_tempera (hab), forja_malho (hab malho_quente; irmão `forja_paciencia`), forja_dura (soma+2; irmão `forja_leve`), forja_prumo (prumo+1).
- `arvore.pontos(p)` (arvore.py:71): `livres (6,5)`, peso `(2,2)`, forja `(4,9)`, comércio `(2,0)`. O ponto livre é o do nó; o `pontos:1` da ficha é o de ATRIBUTO (a pergunta 1).
- Classe `temperador`: NUCLEO (tabelas_classes.py:303). H=(paciencia,ler_peca), P=(brasa_na_cinza), ps=(fogo_certo: +1 prumo em matéria Incomum ou melhor, unica_oficio.py:588), num=[{forja:4}], feito=('exame','obra_mestra').
  A fraqueza é TEXTO LIDO POR CÓDIGO: `unica_oficio.fora_da_propria` (:173-180) procura a string 'o prumo de todas as fontes vale 0' na ficha. Reescrever a frase desliga a fraqueza calado.
- Única: `marca.unicas={"brasa_na_cinza":[411,1]}`, veio `marca.veio_unica={"v":"fundo"}` (veio.py:18).
- Vício `olho_fogo` (tabelas_dons.py:220; lido em oficio.py:1499). Teto por `dons.vagas`; "devido" pela mão de Treinado (estado.py:1690-1700).
- Feitiços: remendar (grau 0), cura (fé g1, mana 3, 1d8), amparo (fé g1, mana 2). Voto `lâmina`: não põe em uso arma de corte ou ponta. **Peça ou família nova que ele usa precisa dizer se é de corte/ponta.**

### 1.3 `gente.eu_3.marca` (o que decide jogo; o resto é diário)
```python
'nascenca':{'build':'ferreiro_batalha','nos':['peso_tranco'],'tec':['tranco','giro_malho']}, 'talento_base':{'peso':40,'forja':50}, 'talento_novos':['manha'],
'postos':{'Percepção':2,'Inteligência':1,'Força':4},      # os 7 pontos de nível já postos: o teto da metade é a razão da pergunta 1
'uso':{'Percepção':6,'Sabedoria':1,'Agilidade':1}, 'par':[['Força','Vigor','Percepção']], 'xp_dia':[432,10], 'desperta':{'pecas':6,'graus':2,'obra3':2,'escuro':2},
'orgulho':{'pecas':{'i1206':[['Vontade',1]]},'cats':[2],'primas':0,'total':1}, 'primeiras':[2],
'laco':{'i1206':{'n':1,'grau':0,'forte':2},'i1147':{'n':1,'grau':0,'forte':2}},      # por ID de peça: trocar o ID perde o laço
'oficina_propria':'vale_do_corvo','oficina_paga':431,'oficina_obra':None,            # atrasada: perde no 459; oficina_propria.virada cobra se houver prata
'prep_receita':2,'prep_ajudante':0,'tempera_certa':428,'paciencia':420,'brasas':None,'malho':None,
'caminho':{'chave':'temperador','campo':'classe','elo':2,'fase':'espera','abre':448,'ate':None,'quem':'inacio','c':'forja','luta':False,'base':{'atos':17,'treino':218},...},
'duelo':{'prox':435,'quem':['martim','aurora'],'seguidas':0},
'porta':{'desde':310,'prox':433,'criou':'eulalia','fio':'cx0001','L':None,'ult':425,'quem':[8],'mods':['vigia','divida','perdido','fera','acompanha','volta'],'fim':[5],'pagos':[2],...},
'encomendas':{'L':[],'prox':445,'quem':['afonso','berareu','baltasar','sancho','nara'],'fim':[5],'soube':430,'ult':'nara'},   # a encomenda COM HISTÓRIA (outro sistema)
'u_obra':{'L':[...]},                                       # a encomenda aberta: seção 3
'missoes':{'constanca':{...},'eulalia':{...},'baltasar':{...}},     # os pedidos: seção 3
'vistos':{'obras':23,'vendas':10,'viagens':40,'colheitas':5,'bencaos':2,'servicos':14,'saidas_ermo':1,'lutas':4},'vistos_ev':36286,
'classe_feito':{'chave':'temperador','dureza':1,'dia':402,...},'unicas':{...},'veio_unica':{...},'reencarnacao':{'de':['Ferord','Fenrir'],'dia':310},
'cama':{'ate':2592,'onde':'vale_do_corvo'},'andou':[13 estradas],'conheceu':[11 lugares],'nao':{'danano':{'dia':378,'degrau':2}},'abates':3,'pesados_dia':428,'pesados':4
```
`conheceu`: castro_branco, castro_do_sal, castro_real, ermida_verde, pedra_velha, pedra_verde, ponte_da_cruz, ribeira_da_nevoa, souto_negro, vale_do_corvo, varzea_da_nevoa.
`vistos_ev` é o id do último evento contado para a classe (classe.py:144): eventos de entrada com `quem:['eu_3']` e tipo de trabalho seriam CONTADOS. Os da entrada não levam `eu_3` em `quem`.

## 2. As 14 peças (`itens.itens[ID]`, `dono:"eu_3"`, `onde:null`; `historia` podada)
```python
i0691 {'tipo':'ferramenta','oficio':'forja','forma':'martelo','cat':1,'nome':'Martelo de Forja de Ferord','dur':[20,20],'efeitos':[],'feito_por':'eu','dia':34,'uso':None}   # SEM teto_efeitos
i0860 {'tipo':'ferramenta','oficio':'forja','forma':'tenaz','cat':1,'nome':'Terceira Tenaz de Ferord','dur':[20,20],'efeitos':[{'chave':'prumo'}],'feito_por':'eu','dia':153,'teto_efeitos':4,'uso':None}
i1147 {'tipo':'armadura','cat':0,'nome':'Couro de Ferroem','dur':[5,10],'efeitos':[],'sob_medida':None,'material':'couro','cobre':['tronco','braços','pernas'],'uso':None}   # sem feito_por, sem teto
i1148 {'tipo':'ferramenta','oficio':'forja','forma':'martelo','cat':1,'nome':'martelo de forja Incomum','dur':[16,20],'efeitos':[{'chave':'afinada'}],'feito_por':'eu_3','dia':315,'teto_efeitos':4,'obra_levou':{'metal:1':2,'madeira:1':1}}
i1149 {'tipo':'armadura','cat':0,'nome':'Elmo de Ferroem','dur':[10,10],'efeitos':[{'chave':'temivel'},{'chave':'robusta'}],'material':'malha','cobre':['cabeça'],'feito_por':'eu_3','dia':315,'teto_efeitos':2,'obra_levou':{'metal:0':1}}
i1157 {'tipo':'arma','cat':0,'nome':'malho Comum','dur':[10,10],'efeitos':[{'chave':'gume'},{'chave':'segundo_golpe'}],'familia':'malho','feito_por':'eu_3','dia':316,'teto_efeitos':2,'obra_levou':{'metal:0':4,'madeira:0':1}}
i1167 {'tipo':'armadura','cat':0,'nome':'elmo de malha Comum','dur':[10,10],'efeitos':[{'chave':'nao_quebra'},{'chave':'temivel'}],'material':'malha','cobre':['cabeça'],'feito_por':'eu_3','dia':323,'teto_efeitos':2,'obra_levou':{'metal:0':1}}
i1168 {'tipo':'ferramenta','oficio':'forja','forma':'tenaz','cat':1,'nome':'Tenaz de Ferroem','dur':[20,20],'efeitos':[{'chave':'remendo'}],'feito_por':'eu_3','dia':324,'teto_efeitos':4,'obra_levou':{'metal:1':1,'madeira:1':1}}
i1169 {'tipo':'armadura','cat':1,'nome':'elmo de malha Incomum','dur':[20,20],'efeitos':[{'chave':'robusta'},{'chave':'nao_quebra'}],'material':'malha','cobre':['cabeça'],'feito_por':'eu_3','dia':328,'teto_efeitos':4,'obra_levou':{'metal:1':1},'uso':'veste'}
i1206 {'tipo':'arma','cat':2,'nome':'malho Raro','dur':[26,30],'efeitos':[{'chave':'segundo_golpe'}],'sob_medida':None,'familia':'malho','feito_por':'eu_3','dia':363,'teto_efeitos':4,'obra_levou':{'metal:1':4,'madeira:1':1},'uso':'arma'}
i1241 {'tipo':'ferramenta','oficio':'forja','forma':'martelo','cat':2,'nome':'martelo de forja Raro','dur':[26,30],'efeitos':[{'chave':'poupa_ferro'},{'chave':'sinete'}],'feito_por':'eu_3','dia':389,'teto_efeitos':4,'obra_levou':{'metal:2':2,'madeira:2':1}}
i1251 {'tipo':'ferramenta','oficio':'forja','forma':'tenaz','cat':2,'nome':'tenaz Rara','dur':[30,30],'efeitos':[{'chave':'mao_de_medida'},{'chave':'recobro'}],'feito_por':'eu_3','dia':395,'teto_efeitos':4,'sinete':'eu_3','obra_levou':{'metal:2':1,'madeira:2':1}}
i1282 {'tipo':'armadura','cat':2,'nome':'armadura de malha Rara','dur':[30,30],'efeitos':[{'chave':'leve'},{'chave':'devolve','cheio':True},{'chave':'regenera'}],'material':'malha','cobre':['tronco','braços','pernas'],'feito_por':'eu_3','dia':426,'teto_efeitos':4,'sinete':'eu_3','obra_levou':{'metal:2':3},'uso':'veste'}
i1290 {'tipo':'ferramenta','oficio':'forja','forma':'picareta','cat':2,'nome':'picareta Rara','dur':[30,30],'efeitos':[{'chave':'insistencia'}],'feito_por':'eu_3','dia':428,'teto_efeitos':4,'sinete':'eu_3','obra_levou':{'metal:2':2,'madeira:2':1}}
```
- Em uso: malho Raro i1206 (`arma`), malha Rara i1282 e elmo Incomum i1169 (`veste`: duas peças no mesmo uso, por partes diferentes). O resto na mochila.
- Nenhuma tem `efeitos_livres` nem `cheios_livres`: nada por escolher. Efeito e sorteio já gravados não rolam de novo.
- Têm teto sobrando (teto 4, 1 efeito: i0860, i1148, i1168, i1206, i1290; 2 efeitos: i1169, i1241, i1251; i1282 com 3): quem reler "falta efeito" pelo teto daria efeito novo. Não fazer.
- A área que mudar o teto: i0691 e i1147 não têm `teto_efeitos` e usam o da categoria (tabelas_oficio.efeitos_max); subir a tabela dá teto a elas, baixar pode torcer peça sem o campo.
- Peças dele em mão alheia (`feito_por:"eu_3"`): i1158 (hugo), i1194 (berareu), i1216 (loja ribeira_da_nevoa), i1217 (lourenco), i1218 (baltasar), i1232 i1233 (simao), i1242 (ursula), i1266 (braggok), i1267 (daninina), i1274 (duarte), i1281 (loja ribeira_da_nevoa).
  `mm.oculto.lamina` as segue por ID. Refazer uma peça com ID novo apaga o feito dela.
- `itens.seq`=1290 (a próxima peça é i1291), `itens.oseq`=83, `itens.obras`={}.

## 3. Carga, encomendas, pedidos, missões, perguntas
- Carga: `metal:0` 8, `couro:0` 7, `madeira:0` 1, `comida` 1. Prata 9. Não tem metal:2 (a encomenda pede 2).
- **A encomenda** (`gente.eu_3.marca.u_obra`), literal:
  `{"L":[{"id":"e1","lugar":"vale_do_corvo","de":"taskar","tipo":"arma","familia":"espada","cat":2,"cobre":null,"prata":972,"ate":470,"falha":-2,"fama":0}]}`; nasceu de `mm.caixa.cx0021`.
  `unica_gente.entrega` (:2085-2099) casa por `tipo`, `cat>=`, `familia==`, `cobre` contido, `lugar==`; exige `feito_por eu_3`, sem uso e nunca vendida; paga `min(prata, bolsa de quem pediu)` (Taskar tem 1177). Vence na virada (`_v_obra`).
  **Família nova de espada (área 1/5): a peça tem de seguir com `familia:"espada"`; o tipo fino vai em outro campo**, senão a entrega recusa.
- Pedidos pessoais (`marca.missoes`): constanca (segredo, alvo vale_do_corvo, até 440), eulalia (segredo, coval_do_vento, até 440), baltasar (visita, rossio_de_castro_do_sal, até 454); 25 de prata cada. O elo 2 da classe abre no 448 (Inácio).
- Quadros com `para:"eu_3"` ainda abertos (`mm.missoes`): m0219 caça 432, m0221 caça 435, m0222 entrega 433, m0223 caça 437, m0224 entrega 434, m0225 entrega 437, m0226 caça 435, m0227 entrega 435, m0228 entrega 437, m0231 caça 442, m0233 entrega 444 (5 madeira:0 para Tisso, 15 de prata).
  Várias vencem em 1 a 5 dias: sumirem no ensaio de 30 dias é o normal.
- No quadro de Vale do Corvo: m0213 (goblins, f18, 258, até 435, Alba), m0229 (cripta_dos_miraves, f03, até 454, Nuno), m0233, m0216 (tomada por nynena, f06).
- **Perguntas abertas** (`turno.perguntas`), literal:
  1. `{"n":1,"texto":"O ponto do nível 13 não pode ir para Força (ela já levou 4 dos 7, e a regra só deixa metade). Vai para onde?","opcoes":{"a":"Percepção (53 → 54; com 55, +1 na bancada)","b":"Vigor (80 → 81)"}}`
  2. `{"n":2,"texto":"Taskar está em Vale do Corvo, com prata de sobra. A espada leva 2 de metal Raro: 565 de prata, e você tem 9. Pede adiantamento?","opcoes":{"a":"manso, falando do ofício: 88% (69% limpo; 19% ele cede com um preço), e não ofende","b":"não pede: junta a prata trabalhando, a encomenda vai até o Dia 470"}}`
  São promessas com números: 55 de Percepção = +1 na bancada; 2 de metal Raro = 565 de prata; 88%. **Se a etapa mudar o limiar, a receita da espada ou o preço da Rara, a pergunta vira mentira**: avisar o jogador na mesa.
- `turno.json`: `{n:133, aberto:{dia:432,bloco:2}, evento0:36294, dados:[], lutas:[], respondidas:[], notas:[]}`. `fecha` (turno.py:364) recusa com menos de 2 perguntas.

## 4. Laços, mestre, desafetos, rivais
- Mãe: Eulália (varzea_brava, ferreira nível 20; `lacos.eu_3="filho"`, afeto 54). O laço dele com ela está gravado `"pai"` (os LACOS não têm conserto automático: não "corrigir").
- Mestre: nenhum vivo gravado. O "mestre" é o antepassado Urka (fio). O temperador foi oferta; Inácio guia o caminho da classe. Simão (Mestre de Molde, Épica, forja 6, vale_do_corvo) foi o mestre de FERORD.
- Aprendiz: nenhum. `grau_oficio:"aprendiz"` é o campo de papel no mundo, não a mão (que é 4). Danano (varzea_da_nevoa, nível 7) é o `irmão` de Fenrir.
- 217 pessoas têm `memoria` com `de:"eu_3"`; 40 têm afeto ou laço com ele. `gente.X.afeto.eu_3 = {a,r,da}`. Bons: Nara 30, Úrsula 32, Daninina 24, Pedro 22, Petronila 18, Jorelada 18, Herorino 16, Baltasar 16, Sebastião 14, Inácio 12, Afonso 10, Louania 10.
- **Rancor:** Simão 24 (deixou pedido sem fazer), Davi 24 e Gilanado 24 (armou a mão que matou Justa), Berareu 24 (com afeto 8), Danano 24 (com afeto 32), Zeno 8, Rute 8, Lucinda 8; Orlando, Terelão, Onofre, Aurora, Martim 2.
- Rivais: Aurora e Martim (duelos recusados; o próximo é olhado no 435). **O inimigo do fio é Vesanado** (nível 38, líder da Mesa do Corvo Branco, em Vale do Corvo, com metal:0 399). O jogador não sabe que o tem de frente.
- **Taskar**, quem encomendou: anão, nível 34, 1177 de prata, espada 4, classe `I:fio:0`, Ordem da Raposa, em Vale do Corvo. Tem de seguir vivo, no lugar e com prata depois da entrada.
- O fio (`mm.oculto['fio/eu_3']`, hash 43c3ce48fa17cb14):
  `{"pid":"eu_3","dia":310,"tipo":"mestre","berco":"forja","antepassado":{"nome":"Urka","ano":1049,"onde":"ermida_verde","peca":"o Martelo do Lobo","cat":5,"classe":"L:urka"},"heranca":{"tipo":"peça","item":"i0654"},"inimigos":["vesanado"],"frente":"f19","camadas":[5],"abertas":4,...}`
  Falta a camada `heranca`: i0654 O Martelo do Lobo (Lendária, cat 5; efeitos sangria, varredura, arrancada, luz, brasa, fio_manso, lenda_lobo) está com Nynena (nível 165, varzea_da_nevoa).
  **`L:urka` é calculada da crônica** (tabelas_classes.py:885, `lendas_da_cronica`): linha nova na crônica com tag de mestre muda as Lendárias. Conferir `TC.existe('L:urka')` depois da entrada.

## 5. A oficina e os números derivados (o que ele vê na mesa)
- Oficina própria em vale_do_corvo (`lugares.vale_do_corvo.oficina`=3, preparo `{fogo:2,bigorna:2}`; mesa, botica 2, runas 2, santuário 3). Bancada: martelo i1241 e tenaz i1251.
- `oficio.valor(E,'eu_3',cat,'forja','vale_do_corvo','acaso',None,peca,None)`, com `peca=oficio.molde(tipo,cat,None,familia,material,cobre,None,None,'forja')`:

| obra | matéria | soma | contra | teto | blocos | chances (None / por categoria) |
|---|---|---|---|---|---|---|
| malho Comum | metal:0 3, madeira:0 1 | 99 | 80 | 1 | 1 | .0005 / 0 .0389 · 1 .9606 |
| elmo de malha Comum | metal:0 1 | 99 | 80 | 1 | 1 | iguais |
| espada Incomum | metal:1 2 | 117 | 120 | 2 | 3 | .0005 / 0 .0128 · 1 .4748 · 2 .5119 |
| **espada Rara (a encomenda)** | metal:2 2 | 137 | 160 | 2 | 9 | .0005 / 0 .0057 · 1 .0473 · **2 .9465** |
| armadura de malha Rara | metal:2 3 | 137 | 160 | 2 | 9 | iguais |
| espada Épica | metal:2 2 + núcleo | 147 | 204 | 3 | 27 | .0005 / 0 .0011 · 1 .0142 · 2 .8054 · 3 .1789 |

  Partes da Rara: matéria 62, processo 30, técnica 33, acaso 12. O malho gasta 3 de metal onde i1157/i1206 gastaram 4 (`poupa_ferro` do martelo Raro).
  Se a Épica passar a fazer-se sem núcleo (o DESENHO: núcleo só na Mítica), a linha da Épica MUDA (cai o termo núcleo 20): é mudança pedida; dizer ao jogador. A Rara não pode mudar.
- Luta (`pessoas.ficha(estado.lutador(E,'eu_3'))`): pvmax 163, folmax 16, esforcos [2], reacoes 1, def_fixa 24.5 (Defesa 32,5 na mesa), firmeza 31.0 (firmeza0 27.0), forca_b 7, vontade_b 6, afin_b 6, percep_b 5, agil_b 3, ini_mod 0, robusta_fol 2, povo_fuga −4;
  arma: mult 11.25, acerto 12.5, aparo 8, fôlego 2, fmult 1.21, 1d12, d4 3, efeitos {segundo_golpe:2}; RD cabeça 3, tronco/braços/pernas 9; fx {robusta:[4,2],nao_quebra:true,leve:true,devolve:0.3,regenera:0.03};
  traços vê no escuro e resiste a veneno; povo_conj {verde:-3}; unicas {brasa_na_cinza:{g:0,q:'ativa',v:'fundo'}}; mana_max 12; arvore.vagas 4.
- PV e Mana estão no TETO. `valida` exige `pv<=pv_max` e `mana<=mana_max`: qualquer baixa no máximo dá save torto; qualquer alta o deixa "ferido" sem golpe.

## 6. Vale do Corvo e o que anda perto
- `lugares.vale_do_corvo`: capital, 3977 almas, reino r_hoje, casa c_astolan (nobre, sede em pedra_verde; caiu na história e vive), x/y 0,0. Estoque: prata 2970, metal:2 7. Vizinho: matagal_de_vale_do_corvo (floresta, perigo 1: corça 14, javali 3/6, ratazana 12, madeira:0 40, erva:0 4/20).
- Vivos lá: gilela (senhora, 29), hilda, nuno (capitão, 64), leandro, herorino, pedro, osoro, simao e tome (ferreiros), urko (coureiro), graca e fausto (mercadores), tisso (taverneiro), agueda, fabio, urraca, grurkok (sacerdotes), nara (maga), ursula (ladina), isabel, josefa, alba (guilda, 68), petronila, duarte, jonas, braggok, rodrigo,
  laura (12, com 4 Épicas: i0637 i0638 i0639 i0643), lourenco, vesanado, tarvok, taskar, mushag (71), gilino, herinada (alquimista), feroria (encantadora), violeta, daninina.
- Estradas: castro_do_sal (2 blocos, FECHADA pela guerra dos Astolan desde 183), varzea_da_nevoa (4 blocos).
- Povoados (16): capital vale_do_corvo; cidades varzea_da_nevoa, ribeira_da_nevoa; vilas castro_real, castro_do_sal, pedra_verde, pedra_velha, varzea_brava; aldeias castro_branco, ponte_da_cruz, pinhal_do_ferro, coval_do_vento, souto_negro; postos ribeira_do_lobo, ermida_verde, penha_das_rosas.
  Quadro: x −9,93 a 9,41 e y −10,11 a 9,05. **Reino novo nasce fora dele** e sem estrada que encurte as de hoje.
- Fonte de Rara: metal:2 em penhascos_das_aguas e grutas_do_vento; madeira/erva:2 em bosque_do_urso; erva:2 em brejo_do_ferro. Se a característica da matéria for sorteada por ermo, não trocar a chave dos estoques que já existem.

## 7. As frentes vivas (`mm.frentes`, `fim:null`) e o mundo
| id | o quê | passo | onde |
|---|---|---|---|
| f03 | os mortos da Cripta dos Miraves | 4 | varzea_da_nevoa |
| f09 | a seca de Pedra Verde | 4 | pedra_verde |
| f13 | a Fome da Serra (dragão ancião) | 1 | ribeira_do_lobo |
| f14 | o herdeiro do erro (lesoril, 24; fio `eu`) | 4 | varzea_da_nevoa |
| f15 | a guerra dos Astolan | 4 | vale_do_corvo |
| f16 | o herdeiro (iria, 32; fio `eu_2`) | 5 | ribeira_da_nevoa |
| f18 | a horda do Souto das Águas | 4 | varzea_da_nevoa |
| **f19** | **o herdeiro (vesanado; fio `eu_3`)** | 1 | vale_do_corvo |
| f20 | a fome de Pedra Verde | 0 | pedra_verde |

- Barradas: f01 f04 f06 f07 f11. Desfecho: f02 f05 f08 f10 f12 f17. `mm.seq={frente:20,missao:233,noticia:413,caixa:21}`: a próxima frente é f21.
- As frentes têm `passos` com exatamente FRENTE_PASSOS textos e tipo em FRENTE_TIPOS (estado.py, `_mundo_forma` :1189): tirar um tipo da lista entorta as fechadas também.
- `mm.meta={nome:'Belogar',ano0:1218,anos:825,semente_historia:5,reino:'r_hoje'}`. Reinos: r_0, r_1, r_2 caídos (Souto Alto 393-524, Ribeira Brava 525-869, Pinhal Seco 870-948) e r_hoje (desde 949, casa c_orirena). `meta.reino` é UM: reino novo não o troca.
- Contagem hoje: 245 pessoas, 1287 itens, 270 linhas de crônica, 94 notícias, prata nas bolsas 37515.
- Notícias dos últimos dias: a horda ataca varzea_da_nevoa (428), Zeno e Estela brigados (429), Duarte matou javali com a maça de Ferroem (431), a carta a Petronila (432).
- Peças altas escondidas (não mover, não refazer, não pôr em loja): i0636-i0655, i0650 i0651 i1144 (mina_da_nevoa_11), i0644 i0653 i0773 (mina_da_nevoa_7), i0642 (toca_do_touro_14), i0646 i0874 (cripta_dos_miraves_3), i0649 i0872 (ruinas_do_urso_34), i0873, i0875, i0871 e i0655 (covil_dos_sinos_3; i0655 Mítica, foco), i0652 (penhascos_das_aguas), i1143.
  Nenhum item `tipo:"nucleo"` no save: a regra nova de núcleo não tem estoque a converter.
- 14 peças do mundo com `efeitos_livres` por sortear: i0740 i0741 i0754 i0771 i0772 i0784-i0788 i0797-i0799 i0807. O catálogo maior muda o que elas vão receber (aceitável; nenhuma é dele).
- Marcos em `mm.oculto`: `entrada/` 1a 35, 1b 46, 2 53, 3 59, atributos/4/peso/5a/magia5 157, 310/mare/bancada/porta/magia/nome/duelo/novas/evolui/ceu/mestres 310; `regra/efeito_sorteado` 323. O da etapa nova não pode repetir nenhum.

## 8. O que dele depende de lista fechada que a expansão toca
| dele | lista | quem recusa ou perde se sumir ou mudar de nome |
|---|---|---|
| prumo, afinada, remendo, poupa_ferro, sinete, mao_de_medida, recobro | `TO.FERRAMENTA_EFEITOS` | `_efeito_erro` estado.py:2127: "não está no catálogo" (:2197); a peça inteira fica torta no valida |
| insistencia | `TO.COLETA_EFEITOS`; forma `picareta` em `FERRAMENTA_COLETA` | idem |
| temivel, robusta, gume, segundo_golpe, nao_quebra, leve, devolve (cheio), regenera | `tabelas_efeitos` → `itens.EFEITOS` (86) | idem; `regenera` e `devolve` também pelo "um apelão": reclassificar qualquer um dos três de i1282 como apelão entorta a armadura |
| a categoria mínima do efeito | `TO.cabe_efeito`, `itens.efeito_erro` | não subir a porta de nenhum efeito acima: gume e segundo_golpe estão em peça COMUM; temivel, robusta, nao_quebra também; devolve/regenera em Rara |
| 7 habilidades | `H.HABILIDADES` (104) e `ORIGEM_TETO` (tabelas_habilidades.py:53) | `_hab_reg_erro` estado.py:1388; origens usadas: arvore, mestre, classe:temperador |
| tranco e giro_malho com malho na mão | campo de armas da habilidade | a área 5 separa gestos: manter `malho` nos dois; recusa calada na luta |
| 8 nós | `tabelas_arvore.ARVORES` → `arvore.NOS` (arvore.py:20-35) | `arvore.tem` (:50) IGNORA em silêncio o nó que sumiu: perda sem erro. Nó novo no mesmo degrau de um dos dele vira `irmao` (forquilha) e fica fechado para ele |
| temperador, malhador | `TC.NUCLEO` (46), `TC.existe` | `_classe_reg_erro` estado.py:1545 |
| brasa_na_cinza, veio fundo, fogo_certo | `tabelas_unicas.HABS`, `veio`, `PASSIVAS` | `unica.valida`, `veio.valida` |
| olho_fogo; lâmina; remendar, cura, amparo; anão | `TD.VICIO_DE`, `M.VOTOS`, `T.FEITICOS` (77), povos | estado.py:1662-1700, :1300 |
| forja, malho, comércio, coleta, fé, caça; haste, couro, pacto | `T.FAMILIAS` (12) + `M.OFICIOS` (13); `TT.CAMINHOS` | treino/maestria/talento: "campo desconhecido" ou talento recusado |
| familia malho; material malha, couro; forma martelo, tenaz, picareta | `T.FAMILIAS`, `T.MATERIAIS`, `TO` formas | `_um` item; receita |
| metal:0, metal:1, metal:2, couro:0, madeira:0-2 | `M.MATERIAS`, `MATERIA_ATE`=2 (tabelas_mundo.py:71), `M.le_materia` | `bem_conhecido` estado.py:458 ("carrega o que não existe"); também nas chaves de `obra_levou` |
| uso arma, veste | `PARTES_VESTE` (:108), `USO_DO_TIPO` (:110), `estado.pecas` :2444 | uso novo sem mexer nos três dá KeyError |
| tipos segredo, visita (pedidos), caça, entrega (quadro) | `MISSAO_TIPOS` e o dos pedidos | `_mundo_forma` |
| Taskar `I:fio:0`; Urka `L:urka` | `MOLDE_INCOMUM`, `lendas_da_cronica` | classe sumida: save torto em cascata (cerca de 150 pessoas) |

## 9. A IMPRESSÃO DIGITAL (o que tem de ficar igual depois da entrada)
`h(o)=sha256(json.dumps(o,ensure_ascii=False,sort_keys=True))[:16]`, sobre o JSON como está gravado.

| o quê | caminho | valor |
|---|---|---|
| a pessoa inteira | gente.eu_3 | a762d09520a03405 |
| nível · PV · prata · Mana | gente.eu_3.nivel · pv · moedas · mana | 13 · 163 · 9 · 12 |
| experiência · pontos · fama | gente.eu_3.experiencia · pontos · fama | 25 · 1 · 19 |
| atributos (12), maestria, treino, treino_at, talento | gente.eu_3.CAMPO | seção 1 |
| carga, corpo, feridas | gente.eu_3.carga · corpo · feridas | seção 1 |
| habilidades (grau, marcas, origem, classe) | gente.eu_3.habilidades.* | seção 1.1 |
| árvore, feitiços, voto, vício, alcunha | gente.eu_3.arvore · feiticos · voto · vicios · alcunhas | seção 1 |
| classe | gente.eu_3.classe | temperador, degrau 0, linha [malhador] |
| lugar, estado, casa, laços, memória | gente.eu_3.* | seção 1 |
| a encomenda | gente.eu_3.marca.u_obra | ccb6303aaa760f1f |
| pedidos, caminho, porta, duelo, oficina | gente.eu_3.marca.missoes · caminho · porta · duelo · oficina_propria · oficina_paga | seção 1.3 |
| as peças: o conjunto de IDs | itens.itens.* com dono eu_3 | 14 ids, seção 2 |
| cada peça | itens.itens.ID | i0691 4db1dae7b21e56db · i0860 d25ed55824152db9 · i1147 b38cdc65ca58e8fb · i1148 a1a353efa4e81c28 · i1149 d34526369987f728 · i1157 2d1e7a1a142cd2d4 · i1167 9127e15ae47de1c4 |
| | | i1168 f2fad6e6c958544f · i1169 4b49cbb2ad4192d8 · i1206 96d204d79cd7e3cb · i1241 118b0be11453ae1a · i1251 6d4e7473f731e71e · i1282 8d6296b59126ae4f · i1290 9529781406ce033e |
| as peças dele em mão alheia | itens.itens.* feito_por eu_3 e dono diferente (inclui as de loja) | f3ffbefed4d66c87 |
| obras na bancada | itens.obras | {} |
| o turno aberto e as 2 perguntas | turno (arquivo inteiro) | ecec9e1e33171180 |
| o relógio | relogio.dia · bloco · semente | 432 · 2 · 5 (`eventos` cresce) |
| o fio | mundo.oculto['fio/eu_3'] | 43c3ce48fa17cb14 |
| o que os outros sentem por ele | gente.*.afeto.eu_3, gente.*.lacos.eu_3, gente.*.memoria[de=eu_3] | 40 e 217 pessoas; comparar pessoa a pessoa |
| quem encomendou | gente.taskar.estado · lugar · moedas | vivo · vale_do_corvo · 1177 |
| derivado: luta | pessoas.ficha(estado.lutador(E,'eu_3')) | seção 5 |
| derivado: oficina | oficio.valor da espada Rara (soma, contra, teto, blocos, chances, matéria) | 137 · 160 · 2 · 9 · 94,65% · metal:2 2 |
| derivado: teto | estado.pv_max(p) · mana_max(p) · arvore.vagas(p) · arvore.pontos(p) | 163 · 12 · 4 · livres (6,5) |
| o save inteiro | estado.valida(E) | [] |
| a prata do mundo | mercado.prata_do_mundo(E) | a mesma de antes (medir na hora) |

**Pode crescer:** `relogio.eventos`; `mundo.oculto['entrada/...']`; notícias, crônica (com cuidado), reinos, lugares, gente nova; chave NOVA na pessoa se o contrato a pedir (compare o resto sem ela).
**Se a peça dele ganhar campo novo** (ex.: característica neutra), o hash muda: comparar o dict sem as chaves novas. Melhor: não escrever nada nas peças dele e tratar a AUSÊNCIA do campo como "sem característica".

## 10. OS GANCHOS
1. **O retrato** (módulo novo, ex. `impressao.py`, 2 funções puras):
   `retrato(E)->dict` = `{'pessoa':copy.deepcopy(E['gente'][eu]), 'pecas':{id:it}, 'alheias':{...}, 'turno':E['turno'], 'afeto':{pid:[afeto,laço]}, 'fio':..., 'taskar':[estado,lugar,moedas], 'dia':[dia,bloco,semente], 'ficha':{...}, 'oficina':{...}, 'tetos':{...}}`;
   `diferencas(a,b,novos=())->[str]` = um caminho por linha, ignorando as chaves de `novos`.
2. **A entrada**: módulo no molde de `etapa310.py` (:34 `das_frentes`, :55 `entrada`), com `MARCO='entrada/variedade'` e `FRENTES=(...)`. Cada área entrega `efeitos_entrada(E)->[(tipo,efeitos,texto,lugar|None)]` e o seu `MARCO`. Ordem: `valida` → `retrato` → prata → `ap('entrada',[['mundo','oculto',MARCO,'poe',dia]],...)` → áreas → `valida` → prata igual → `diferencas(...)==[]` → só então `estado.grava(E)`.
   Entra: `E` carregado. Sai: `(evs, linhas)`. As 2 linhas do retrato vão logo depois do `antes=estado.valida(E)` e do `P=estado.valida(E)`.
   **O retrato do derivado "de antes" tem de sair do motor VELHO**: com o código novo já carregado, antes e depois da entrada são iguais mesmo que a tabela tenha mudado a ficha. Por isso os números da seção 5 e 9 vão escritos na prova (3).
3. **A prova** `provas_variedade.py` (ou a da onda final): copia o save (`shutil.copytree(..., ignore=saidas,lutas)`, como provas_veio.py:640), roda a entrada na cópia com `MOTOR10_MUNDO`, e confere a seção 9 com os valores FIXOS. Deve pular se `relogio.dia` ou `eventos` não forem os deste mapa (o jogo andou): aí só compara antes/depois.
4. **Campo por pessoa**: `marca.CHAVE`. Campo com regra: lista `PESSOA_*` + `*_erro` + `_nasce_pessoa` (:755) + `valida` (mapa 05, 4.1).
5. **Matéria com característica**: `M.le_materia` e `bem_conhecido` (estado.py:458). `metal:0` sem sufixo = sem característica, para a carga, os estoques e `obra_levou`.
6. **Efeito da matéria na peça**: ler `it.get('CAMPO')` com ausência = nada; somar o campo em `bancada.cresceu` (bancada.py:567, a lista copiada no reforço) ou o malho dele perde o campo ao subir.
7. **Vaga de passiva**: 5 lugares contam `not r.get('classe')`: `arvore.habs_ocupam` :66, `habilidade.vagas_usadas` :1513, estado.py:1471 (recusa de aprender), estado.py:2599 (valida), e quem mostra (habilidade.py:1539, :1678). Uma função única em `arvore.py`, `ocupa(p,tipo)`, chamada nos cinco.
8. **O segredo da entrada no RETOMAR**: `turno.da_entrada` (turno.py:289) só reconhece texto que começa com 'a Noite da Maré: ' ou contém ' tem mão de Treinado em coleta'; `secreto` (:297) também aceita '(segredo do Mestre'. **Ponha '(segredo do Mestre)' no texto de todo evento `gera`/`mestre` da entrada que o jogador não deve ler.** Sem isso, a gente nova e as ruínas saem nos "fatos do turno 133", pois `turno.evento0`=36294 é ANTES da entrada.
   Em `fecha` o caminho impresso é fixo: `saidas/entrada_310.txt`; a saída nova tem outro nome (1 linha a mudar), ou ela aponta o arquivo do Dia 310.
9. **Mundo novo do zero**: `gera.py:370/486` chama as frentes; somar a nova lá para o gerado nascer com o marco.

## 11. Armadilhas
- **Ausência não é zero**: i0691 e i1147 vêm sem `teto_efeitos`; i1147 sem `feito_por`; peça sem `uso` em alguns casos. Usar `.get`.
- **`aplica` devolve None quando nada muda**, e o molde trata None como erro: não emitir evento vazio.
- **Verbo ou campo novo de item** fora de `_ITEM_LEVE` (estado.py:2231) copia tudo no ensaio (lento, certo). Mudar campo desconhecido de peça EXISTENTE é recusado (:1102); nascer com campo novo passa.
- **Nada em `quem` do evento da entrada que seja `eu_3`**: `vistos_ev` (36286) e os "fatos" contariam.
- **Crônica**: `classe._CAT` é por (semente, len(crônica)) (classe.py:48). Uma linha a mais recalcula o catálogo e pode mudar Lendárias e nomes gerados (`usados`). Os nomes das classes novas do NUCLEO entram primeiro em `usados` e podem trocar o NOME gerado de uma `X:`; o save guarda `classe.nome`: conferir divergência.
- **Sementes que mudam se a lista cresce**: `oficio.sorteia` (:1765, `choice(sorted(cabem))`): muda toda peça de i1291 em diante; `oficio.jeito` (:1625, `randrange(len(JEITOS))`): um jeito a mais troca o de TODO ferreiro (Simão, Tomé, Eulália); `receita_do_jeito` (:1630) embaralha pela ORDEM do dict de efeitos: pôr efeitos novos no fim ainda muda. Quem quiser estável guarda a lista antiga.
- **`estado.sorte(E,chave)`** depende do dia e do bloco; **`sorte_fixa`** só da semente e da chave: a entrada usa só a segunda.
- **`oficio._MEMO`** (:115): o efeito novo de matéria tem de entrar na chave, senão a segunda conta devolve a primeira.
- **Catálogo mutável por save**: `estado.carrega` chama `tempero.registra` e `evolui.registra`: comparar catálogos depois do carrega.
- **Tomada de lugar por ID**: `lamina`, `laco`, `orgulho` e o fio apontam peça por ID. Nunca nascer de novo.
- **Provas que leem o save real em cópia** (rodam sobre o Ferroem de hoje): provas_build.py:305, provas_caca.py:1441, provas_magia5.py:181, provas_mare.py:304, provas_pecas.py:99, provas_povos.py:678, provas_veio.py:640. A última afirma "ninguém nele tem veio", e Ferroem TEM (`marca.veio_unica`): conferido: `[k com a marca]`=[eu_3], a condição já é falsa hoje; não culpar a expansão, consertar a prova.
- **Listas fechadas em provas**: provas.py:412 (12 a 16 espécies; 8 a 12 traços), provas_4b.py:67, provas_criaturas.py:111, provas_dragoes.py:53, provas_classes.py:311 (TORTOS ≥ 32).
- **O ensaio de 30 dias** muda Ferroem de propósito: 433 (porta), 435 (duelo), 440 (dois pedidos vencem), 445 (encomendas), 448 (elo da classe), 454, 459 (perde a oficina), quadros a vencer. O ensaio mede o MUNDO (valida, prata, tempo por dia), não a impressão.
- **`git`**: o PROGRAMAR manda guardar o save em commit ANTES da entrada. Hoje: 5b65687, sha de gente.json e8977dd1f66afb9f, itens.json 3cd0508636258335, mundo.json 08f0d2bb9a366c51, turno.json d406ff617b3555c0.
