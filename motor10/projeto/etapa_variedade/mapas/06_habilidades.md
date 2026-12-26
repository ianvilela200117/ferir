# Mapa 06: habilidades, classes e dons (áreas 8, 9 e 10)

Lido no código, sem rodar jogo nem prova. Caminhos relativos a `motor10/`. `arquivo:linha` é a linha do `def` ou da tabela no dia da leitura: confira com grep antes de editar.
Apelidos: `H` tabelas_habilidades · `HB` habilidade · `TC` tabelas_classes (cuidado: dentro de `H`, `H.TC` é o tabelas_catalogo) · `U` tabelas_unicas · `N` tabelas_novas · `V` tabelas_evolui · `CT` catalogo · `A` tabelas_arvore.
O que está marcado **(proposta)** não existe: é a sugestão deste mapa.

## 0. O essencial em dez linhas
1. São **três catálogos separados**: as habilidades que qualquer um aprende (`H.HABILIDADES`, 104 chaves), as **únicas** da classe (`U.HABS`, 359 chaves em `dados/unicas/*.json`) e os **nós** da árvore. Formato, estado e ganchos são diferentes.
2. O registro da pessoa é `p['habilidades'][k]`. O catálogo guarda o número por grau (6 casas); a pessoa guarda só o grau, as marcas e a origem.
3. Quem lê o número é código escrito à mão, chave por chave: **pôr uma linha na tabela não faz nada**. A prova HB17 falha para chave ou número que ninguém lê.
4. Vaga: uma conta só, `4 + faixas de nível`. Habilidade de classe (`reg['classe']`) não ocupa. Não há vaga separada de passiva; a conta está escrita em 4 lugares (seção 4).
5. Passiva que rende por dia não existe hoje. O lugar é um módulo novo com `virada(E)` em `tabelas_mundo.MODULOS` (seção 7).
6. Jeito (pendor) existe para técnica de luta e para 5 chaves fora dela (`V.VIDA`). Trança só existe entre linhas de Arte (e 3 declaradas).
7. Classe: 960 no catálogo da semente 1, calculadas na hora, nunca gravadas. Três degraus fixos (0, 1, 2). Não há ramo; o precedente de escolha dentro da classe é o `veio.py`.
8. `_r(semente, ...)` e `sorte_fixa` com listas: **aumentar uma lista sorteada muda o mundo que já existe** (seção 11).
9. O `evolui.py` embrulha funções do `habilidade.py` no fim do arquivo (antes do CLI, ~:2100): função nova que substitua uma dessas depois do embrulho perde o jeito e a trança.
10. Marca de estado novo: `p['marca']['X']` é livre e não é validada; é onde os módulos guardam o que é deles.

## 1. Formato literal

### 1.1 Habilidade (passiva, ativa, declarada...) · tabelas_habilidades.py:124
```python
'malho_quente': dict(nome='o Malho Quente', campo='trabalhar', tipo='passiva', ritmo='cena',
    custo='+1 de cansaço a cada 2 de calor', caminho='forja', teto='forte', origens=('C','Li'),
    armas=None, ordem=None, g=dict(calor=(2,2,3,4,5,6)), medido=None, mede='c',
    cena='a régua de feitio', licao='fechar no dia uma obra de 9 blocos esquentada', faz='...'),
'tranco': dict(nome='o Tranco de Luta', campo='batalhar', tipo='declarada', ritmo='luta', custo='os usos por luta',
    caminho='peso', teto='forte', origens=('E','Me'), armas=IMPACTO, ordem='tranco',
    g=dict(usos=(1,1,1,2,2,3), acerto=(-2,-1,0,0,0,0)), medido=(3.5,...), mede='m', cena='duelo de martelo', faz='...'),
```
- `campo` (H.CAMPOS :416): batalhar curar convencer trabalhar copiar mover lançar. **Não há "coletar"**: coleta e caça vivem em `trabalhar`/`mover`.
- `tipo`: ativa passiva reacao postura acesa declarada cargas arte. `ritmo`: mao luta dia cena. `teto`: fraco normal forte apelão (o preço do ensino e da cópia sai daqui).
- `caminho`: um dos 17 (fio haste peso tiro forja couro caça coleta comércio cura alquimia encanto manha arcano fé verde pacto), ou `arma`, ou `magia` (a melhor mão).
- `origens`: C classe, Me mestre, Li lição, E estalo, Lv livro, Lg legado (`ORIGEM_CURTA` :54). Li pede a chave `licao` (a tarefa).
- `g`: {campo: tupla de 6, de Iniciante a Grão-Mestre}. Ler: `H.num(k, campo, g)` :451 (embrulhado pelo jeito em evolui.py:110).
- Por cima da tabela entra a segunda camada, `tabelas_catalogo.entra(globals())` (H :489): `NUMEROS` muda ou acrescenta campos de `g`; `FAZ` as frases; `DIZ`/`DE_CADA` como cada número se diz na tela da subida. **Para saber o número de hoje, importar e imprimir; não ler a linha 124.**

### 1.2 Arte (técnica de arma ou de ofício em luta) · H.ARTES :293, N.ARTES_NOVAS, N.GESTOS
```python
'corte_brasa': dict(nome='o Corte de Brasa', arvore='fio', ramo=0, porte='pequena', alvo='um', alc=None, folego=1, acoes=1,
    cena='o duelo de espada', g=dict(acerto=(4,4,5,5,5,5), dano=_G6(1.1), queima=((.30,3),...)), faz='...')
```
- Grande: `porte='grande', mana=4, acoes=2, contra='defesa'|'area'|'firmeza', voa=True` e `g.dado=('1d8',...)`. `alvo`: um colados volta linha casa si.
- Campos de `g` que o executor sabe fazer: acerto dano dado golpes alvos queima sangra pernas cabeca puxa afasta recua anda defesa derruba tonteia turno prende segura ponta planta passa cega quebra (e `tranco`, só na trança). Campo fora daí não faz nada.
- Só nas novas: so_em uma_vez pv escudo mao_livre parte armas degrau recarga devolve abre (lidos por `novas.py`; a lista é `N.CAMPOS`).
- O laço H :390 copia cada Arte para HABILIDADES com `tipo='arte', arte=True`. `ARTES_DE_ANTES` :397 congela as 24 das armas: é delas que `mare.py` e `mestres.py` sorteiam. O gesto (`gesto=True, origens=()`) não se aprende, não tem marca nem vaga.
- **Arte é o único tipo que se acrescenta só com tabela**: o executor (`arte_faz` HB:884, `_arte_lance` :937, `_arte_efeitos` :968) lê a linha. O nó dela na árvore nasce sozinho de `TH.ARTES`.

### 1.3 Única da classe · `dados/unicas/*.json`, lidas por tabelas_unicas.py
```python
{'classe':'bigorna_viva','nome_classe':'a Bigorna-Viva','raridade':'Rara','chave':'ps_couro_grosso','nome':'o Couro Grosso',
 'dominio':'cura','quando':'passiva','preco':'nenhum','limite':'só a ferida leve','faz':'A ferida leve dele fecha na metade do tempo.',
 'numeros':{'recebida':{'dias_vezes':0.75},'firmada':{'dias_vezes':0.5},'plena':{'dias_vezes':0.5}},
 'substitui':'ps_couro_grosso','narra':'No terceiro dia a casca caiu sozinha.'}
```
- Ativa acrescenta `ordem, palavra, palavra_luta, luta_numeros, luta_extra`; reação, `gatilho, gatilho_id, gatilho_luta`. Hoje: 252 ativas, 71 passivas, 36 reações.
- 3 graus (`recebida, firmada, plena`), não 6. Listas fechadas: `QUANDOS` (ativa reação passiva), `DOMINIOS` (luta obra coleta rastro viagem fala preço cura manha estudo magia), `POR` (dia noite saida viagem semana estacao obra lugar pessoa por dia... vida, de cada vez).
- O carregador lê **todo** `*.json` da pasta (3 fixos primeiro, o resto em ordem alfabética; chave repetida entra em `U.REPETIDAS` e o `confere` acusa). Arquivo novo entra sem tocar código.
- Quem recusa: `U.confere_uma(o)` :173 (número fora do `VOC`, limite faltando, nome repetido, palavra repetida na classe, Plena igual à Recebida) e `U.confere()` :209. O `classe` pode ser padrão: `do_padrao` :71 (`'malhador'`, `'X:fio+haste'`, `'S:torto:*'`, `'L:*:fera'`).
- Quem faz: função decorada em unica_luta/unica_oficio/unica_gente (seção 6). Sem ela, `unica.pode` recusa antes de cobrar, e a prova CL-TEXTO (`unica.falta()` :595) acusa.

### 1.4 Classe do núcleo · tabelas_classes.py:275 (`_c(...)`), 46 fichas em `NUCLEO`
```python
{'nome':'o Malhador','rar':'Comum','maes':('forja',),'num':[{'forja':2}],'feito':('visto',(('bancada:forja',50),('obras',20))),
 'H':('malho_quente',),'P':('ultima_martelada',),'ps':('olho_oficina','mao_vila'),'fraqueza':'...','voto':None,'fardo':None,
 'campo':'feitio','fam':('fogo',),'par':None,'teto':{},'secreta':False,'torto':None,'atributo':'Força','pista':None}
```
- `H` habilidades do catálogo geral (entram sem vaga) · `P` próprias (a única primeiro) · `ps` passivas. `P` e `ps` são **reescritos no import** por `proprias_de` (:448, laço :463) a partir dos JSON: mudar aqui não basta.
- `num`: alternativas de mão exigida ([{caminho: mínimo}, ...]). `feito[0]`: visto exame prova mundo legado evento medida torto.
- `fraqueza` é **só texto** (a do Temperador tem código: `unica_oficio.fora_da_propria`). Fraqueza própria com efeito pede campo novo e leitor novo.
- `ESCADA` :29 por raridade (entra, teto de grau, fam, dano, valor, feitio, assin, campos). Raridades: Comum Incomum Rara Épica Única Lendária Mítica Primordial.
- Núcleo: **Comum** malhador riscador guarda_linha pelejador mateiro erveiro tropeiro benzedor esgueiro curtidor · **Incomum** temperador runeiro besteiro estancador pregoeiro anteparo monteiro boticario · **Rara** malheiro marcador fiel sanhudo sangrador espreitador medianeiro lamina_centelha bigorna_viva osseiro insone · **Épica** sangradeira mestre_molde alferes chamador armador cinza_voto eco_ferida soldador · **Única** rei_malhos cacador_unico gravador_nome lamina_mor · **Lendária** legatario fiador voltado · **Mítica** ferreiro_frio · **Primordial** herdeiro_fole.
- Geradas por chave: `C:cam`, `I:cam` (molde), `C:cam:N`, `I:cam:N` (variante), `X:a+b` (Rara), `X:a+b+c` (Épica), `L:slug` (crônica), `U:`, `S:torto:caminho`. A forma da chave é lida por `raridade` :604 e `existe` :617: **prefixo novo sem passar por elas é recusado pelo gravador**.

### 1.5 O que a pessoa guarda
```python
p['habilidades']['malho_quente'] = dict(grau=2, marcas=34, origem='mestre:otelo', desde=41, dia_grau=77, feitos=[{'dia':70,'como':'...'}])
#   opcionais: classe=True (não ocupa vaga) · usada=DIA (a de dia) · pendor='fundo'
p['classe'] = dict(chave, nome, rar, desde, via, degrau=0|1|2, voto, apagada=None|{dia,ate,motivo}, linha=[chaves], [de], [P], [ps])
p['classe2']  p['classes_fechadas']=[...]  p['arvore']=[nós]  p['trancas']=[{chave,nome,de:[k1,k2],dia}]  p['copias']={k:n}
```

## 2. Todas as habilidades do catálogo, por momento
Formato: `chave` tipo/ritmo · teto (T: f fraco, n normal, F forte, A apelão) · [números]. Graus: todas têm os 6; o teto por pessoa sai da origem (classe 3 a 5 pela raridade, mestre 4, lição e estalo 3, livro 4, cópia 4, legado 5, árvore 5) e do talento.

**Lutar, sem ser Arte (22):** roda acesa/mao A [batidas fecho abrir entra guarda] · sanha acesa/luta F [pontos usos] · trunfos cargas/luta F [dados] · tranco declarada/luta F [usos acerto sem_calejo] · corte_fundo declarada/mao n [filete acerto] · rasteira declarada/mao n [carga acerto] · riposta reacao/mao n [margem acerto] · golpe_quebra passiva/mao n [prot] · bigorna postura/mao F [defesa acerto firme] · brado ativa/luta F [cd] · teima passiva/mao n [acerto morte] · varrida ativa/luta n [usos inteiro acerto] · manter reacao/mao n [acerto segura dano] · mira_firme ativa/mao n [acerto fresta cobre] · golpe_voto ativa/mao n [dano mana dobro] · rito_veia acesa/luta F [dado turnos custo] · romper_linha arte/luta n [usos acerto dano passa] (campo `mover`) · pe_lebre passiva/mao F [casas todo livre sai] (campo `mover`; luta e fuga) · estanca ativa/mao F [filetes pilha firma levanta cura] · vigilia reacao/mao n [qualquer casas defesa] · sopro_volta ativa/dia F [pv] · ler_peca passiva/mao n [le mira] (campo `trabalhar`; lida na luta por `HB.fresta`).
**Lutar, lançar (3):** corrente passiva/cena F [pilha fica] · mao_rito passiva/mao n [devolve cedo] · mana_curta passiva/luta n [menos vezes].
**Lutar, Artes de arma (24; p pequena teto n, G grande teto F):** fio: corte_brasa p, lamina_vento G, passo_fantasma p, danca_laminas G, arco_aco p, ciclone G · haste: estocada_longa p, lanca_luz G, gancho p, varrer_terra G, guarda_ponta p, muro_pontas G · peso: giro_malho p, martelo_volta G, empurrao p, trovao_malho G, pele_ferro p, golpe_terra G · tiro: tiro_firme p, tiro_certo G, tiro_andando p, chuva_setas G, flecha_brasa p, flecha_prende G.
**Lutar, Artes novas (19, teto n):** carvao_vivo (forja) correia_pe (couro) bote_tocaia (caça) veia_pedra (coleta) berro_feira (comércio, mana 2) dedo_nervo (cura) dose_ruim (alquimia) sinal_amarra (encanto, mana 3) areia_olhos (manha) dardo_mana (arcano) ajoelha (fé) cipo_espinho (verde) cobranca (pacto) faca_costela (adaga) duas_setas (arco) virote_joga (besta) ombrada (escudo) agarrao cabecada (punho).
**Lutar, gestos (9; sem grau de pessoa, sem vaga):** hora_certa guarda_fechada passo_lado cabo_queixo ponta_baixa pancada_elmo tiro_perna soco_seco ponta_cajado.
**Forjar e bancada (8):** malho_quente passiva/cena F [calor cansa_a_cada] · paciencia ativa/dia n [prumo passiva folga] · tempera_certa ativa/dia F [cheios so_teto salva] · brio passiva/mao F [prumo alivio] · reparo passiva/mao f [bloco] · ajuste_fino passiva/mao f [blocos teste] · traco_fiel passiva/mao n [erra dur] (encanto) · medida_certa passiva/mao n [pocoes erra] (alquimia).
**Coletar e caçar (1):** faro_trilha passiva/mao n [mais noite] (só o rastro). **Não há nenhuma habilidade geral de coleta.** `veia_pedra` é golpe.
**Viajar (3):** picada passiva/mao n [mata ida cansa dias] · marcha_longa passiva/mao f [cansaco quantos] · passo_manso passiva/mao n [mais feio antes] (andar calado: estrada, caça, masmorra).
**Falar (7):** fio_conversa passiva/cena F [fios mais] · lingua ativa/dia n [mais prateleira] · palavra_firme passiva/mao n [duro nao_ofende segura] · voz_praca ativa/dia F [ouvem] · avaliador passiva/mao f [ve mais] · ameaca_surda ativa/mao n [mais dias] · penhor ativa/cena n [cumprida quebrada segura].
**Curar fora da luta (4):** esquenta passiva/cena n [pilha cansa_a_cada] · trato passiva/mao n [dias dois grave_treinado leve] · ferro_brasa ativa/mao n [luta sem_acao grave cansa leve] (também na luta) · benzimento ativa/dia n [mais pessoas].
**Aprender (4):** colher_jeito ativa/cena F [chance] · olho_luta passiva/mao n [estalo] · eco_golpe passiva/mao n [chance] · risco_talho ativa/cena F [mais mes] (livro de talhos: forja).
Soma: 22+3+24+19+9+8+1+3+7+4+4 = 104. Por tipo: arte 53, passiva 24, ativa 16, acesa 3, declarada 3, reacao 3, cargas 1, postura 1. O desequilíbrio é o da REVISAO: cerca de 77 de luta contra 27 de todo o resto.
Listas fechadas a completar ao criar chave: `H.LUTA` :419 (o que não é `batalhar` e age na luta), `H.FALA` :421, `H.TRABALHO` :422, `agora.SOZINHAS` agora.py:27, `HB.FAZ_ACAO` :1135.

## 3. Como a habilidade entra em cada momento (ganchos que já existem)

### 3.1 Luta
- `estado.lutador` (estado.py:2454, cópia por valor em :2479–2524) → `pessoas.ficha` (pessoas.py:326–345), nesta ordem: arvore.ficha → povos → `F['hab']={k: grau}` (`_habs` :353; as da classe apagada saem em `_habs_acesas` :364) → evolui.ficha → dons.ficha → classe.ficha → unica.ficha → unica_oficio.ficha. **Ficha nova de passiva entra aqui com 1 linha.**
- `luta.py` chama por gancho, só se `S['hab']`: `prepara` :190, `comeco` :1483, `golpe_antes` :535, `acerto_mais` :375, `defesa_mais` :385, `coragem` :391, `quebra` :629, `dado_extra` :643, `tecnica` (dano, no grupo TÉCNICA com teto de pilha) :505, `acertou` :673/:685, `errou` :597/:615, `teima` :1774/:1866, `recuo` :1240, `fecha_rodada` :1799, `decide` (o robô) :1318, `faz` :1548, `ordem` :2117, `linha` :1939. Magia: `magia.py:269, :473, :541`.
- A ordem do jogador é `Nome: fazer X em ALVO` → `HB.ordem` :1158 → `_fazer` :1186, corrente de `if k ==` que acaba em `sys.exit`. **Ativa de luta que não é Arte pede ramo em `_fazer`, em `faz` :582, em `decide` :521 e em `agora.opcoes`** (agora.py:64–107, as ORDENS DE AGORA). Por isso: golpe novo, faça como Arte.
- A volta: `ato.luta_fecha` (ato.py:470–539) → `HB.volta` :1392 (marcas, feito) → `HB.estalo` (dado oculto) → `dons.volta` → `unica_luta.volta` → ... → um evento `luta` → `HB.sobe` → `catalogo.eco` → `classe.da_luta`.

### 3.2 Bancada (forja e couro)
- `oficio.conta` (oficio.py:252): o **teste de passar** (ajuste, leva, gravação). Soma em `c['mais']`: maestria, oficina, preparo, ferramenta, árvore (`arvore.mod(p,'soma',oficio=)`), povo, `unica_oficio.soma` (hoje devolve 0: gancho vago, unica_oficio.py:183), título.
- `oficio.valor` :603 (a Lei do Valor; as `partes` técnicas em :572–585): depois delas `c['hab'] = HB.trabalho(E,pid,oficio,lid)` (:625) → `{prumo,tempera,tempera_so_teto,usou,calor,diz,folga,salva}`; o prumo de todas as fontes para em `O.PRUMO_MAX`. **`trabalho` devolve vazio se o ofício não é forja ou couro** (HB:1757).
- Passiva de bancada nova: somar em `trabalho` (prumo, folga, cansaço) e pôr `(k, usos)` em `out['usou']`: `marca_obra` (HB:1782, chamada em oficio.py:1197) dá a marca e o feito sozinha.
- Por bloco: `HB.alivio` e `HB.esquenta` (oficio.py:1065–1070). Conserto: `HB.reparo` (:1501). Ajuste: `HB.ajuste` (:1508, :1547).
- Alquimia: `CT.medida/doses/mediu` (alquimia.py:80–162). Encanto: `CT.traco/estrago/gravou` (encanto.py:114–211). **Cozinha: nenhuma habilidade nem única a lê.**

### 3.3 Coleta e caça · caca.py
- `coleta_conta` :225 (a conta da mesa), `_soma(E,p,'coleta'|'rastro'|'fuga',bem)` :237 (a mesma soma na tela) e o dado (:596 coleta, :506 e :891 rastro) repetem as **mesmas parcelas escritas três vezes**. Habilidade geral de coleta entra nas três, ao lado de `arvore.mod(p,'coleta')`; as provas da caça comparam a conta dita com a rolada. **(proposta)** criar `CT.coleta(E,p,bem)` e chamá-la nos três pontos.
- A unidade a mais: `unica_oficio.rendeu(...)` caca.py:598. O encontro por acaso: `unica_oficio.acaso` → `unica_gente.acaso` (:522, :616). Calado: `CT.calado` :674. Ao sair: `unica_oficio.ermo` e `CT.abre_picada` :407–408.
- Marca: `CT.usou(E,pid,k,chance,venceu,como,...)` CT:44 (evento `habilidade` próprio e subida). **É o gancho certo para toda habilidade fora da luta**: aceita `chance` (dado) ou `dureza` (sem dado).

### 3.4 Estrada
- Bloco: `ato.passa(..., uso='estrada')` (ato.py:59): dentro do bloco, `CT.marcha(E,[pid]+junto,ef)` devolve efeitos do mesmo evento (:83); no fim, `CT.marchou` dá a marca (:125).
- Partida: viagem.py:100–101 (`unica_oficio.parte`, `CT.abre_picada`). Encontro: :127 (chance), :148–150 (`unica_oficio.encontra`, `CT.calado`), :138 (pedágio). Chegada: `unica_oficio.chega` :185. Acampar: `unica_oficio.manto/manheceu` :451–461.

### 3.5 Fala · fala.py
- `fala.conta` :84: `habs` (texto) e `hv` (valor, teto `H.FALA_HAB_TETO` = 8); árvore e povo entram fora do teto em `nv`; as únicas em `un`. Soma nova: `if (g:=_hab(p,'X')) is not None: hv += H.num(...); habs.append(...)` antes da linha 99.
- Depois do dado: `usadas.append(k)` :268–271 e `CT.na_fala` CT:421 (o que o pedido deixa). A marca é por cena de conversa (:221–223, no evento `fala`). Regateio: `CT.no_regateio` CT:435. Loja: `mercado.py:127/138/737/754` (só árvore, povo e única: nenhuma habilidade geral no preço de tabela).

### 3.6 Os ganchos das únicas passivas (o melhor molde que existe)
`unica.mod(E, p, gancho, **ctx)` unica.py:110 soma as passivas de classe registradas com `@unica.passiva(chave, *ganchos)` :47, com regra e teto por gancho (`GANCHOS` :102): prumo conserto coleta rastro surpresa escuro_estrada pedagio fala venda compra escondido achar notar repouso ferida_leve filete doses doses_dia mana_menos divida_espera recuo recarga fresta soltura materia_volta le preco_vizinho encontro estudo. Também usados sem entrada na tabela (soma sem teto): fome sintonia grava nasce ve carcaca soltura_sabor.
Exemplo inteiro: `@unica.passiva('olho_erva','coleta')` + `def f(E,p,n,**ctx): return ...` (unica_oficio.py:1256).
**(proposta)** a área 9 copiar o molde: `passivas.mod(E,p,gancho,**ctx)` com os mesmos nomes de gancho, chamada **dentro de `unica.mod`** (depois do `sum`, antes do teto): uma linha só alcança todos os lugares que já perguntam por gancho. Atenção: `unica.mod` sai na primeira linha se a pessoa não tem classe; a chamada nova vem antes desse `return`.

## 4. As vagas
- Quantas: `arvore.vagas(p)` :63 → `A.vagas_do_nivel(nivel)`: 4 até o nível 24; +1 a cada 25 níveis até o 150 (5 no 25, 6 no 50, 8 no 100, 10 no 150); depois +1 a cada 15 até o 300 (20) e +1 a cada 10 até o 500 (40). O dado é `A.FAIXAS`. **O texto da recusa (estado.py:1472) e um comentário (HB:2036) ainda dizem "+1 a cada 10 níveis": está velho; corrigir junto.**
- Ocupa: todo registro sem `classe=True`. A trança ocupa 1. O gesto, a única e o nó de "+N" não ocupam.
- **A conta está em quatro cópias** (mudar juntas): `HB.vagas_usadas/vagas/vagas_livres` :1513–1515 · `arvore.habs_ocupam` :66 e a recusa do nó :124 · o gravador `estado._pessoa_hab` estado.py:1471 · o validador `estado.valida` :2599 (`max(H.VAGAS=6, arvore.vagas(p))`).
- Usam `vagas_livres`: classe.py:322, evolui.py:1192, catalogo.py:215, novas.py:344, mestres.py (quem_sabe), duelo.py:274/458/613, HB:1489–1539/1678/1724/1944/2036.
- **Como separar a vaga de passiva (proposta, pequena):**
  1. `H.eh_passiva(k)`: `tipo == 'passiva'` (24 hoje), numa função só.
  2. `arvore.vagas(p, passiva=False)` e `arvore.habs_ocupam(p, passiva=False)`; as outras três contas passam a chamá-las com `H.eh_passiva(k)`.
  3. `HB.vagas_livres(p, k=None)`: com `k`, a da espécie de `k`; sem `k`, a de golpe. Quem usa sem `k` conta a pessoa, não a técnica: passar `k` onde ele já existe (duelo, evolui, novas, mestres).
  4. Quem já tem passiva ocupando vaga ganha a vaga de golpe de volta: ninguém perde (regra 7).
- **Risco de semente:** `HB.da_vida` para em `vagas_livres`; `novas.quem_sabe` e `mestres.quem_sabe` filtram por vaga. Soltar vaga muda quem ensina o quê **em mundo novo** (no save que já tem os marcos, nada se refaz). Provas que comparam mundo por semente precisam da referência nova, e isso se diz.
- Provas que fixam a conta: provas_build.py:112 e :218–229 (nasce com 2 de 4; 3 de 4; proíbe `H.VAGAS` em habilidade e classe), provas_arvore.py:164, provas_evolui.py:471, provas_novas.py:399–407. Texto na tela: HB:2036 (`mao`), estado.py:1472, arvore.py:125, duelo.py:458.

## 5. Como sobe: grau, jeito, trança

### 5.1 Grau
- Marcas pedidas: 0, 10, 30, 80, 200, 500 (`H.MARCAS`, vezes o talento: `pede_marcas` :1334). Mão no caminho: 0 0 0 2 4 6 (`MAO_DO_GRAU`). Mestre e Grão-Mestre pedem 1 e 2 feitos de dureza 5. Um grau por dia. Teto: `teto_de` :1321.
- Marca por cena: `marca_cena(dureza, usos, venceu, k, grau)` :1312: dureza 1–5, +1 por usar muito ou por vencer com a de luta/dia, menos `DESCONTO[grau]`; teto 6 (o gravador recusa mais, fora do evento `mestre`).
- Fora da luta: `HB.marca_uso` :92 (por `CT.usou`), uma por habilidade por dia. Subir: `HB.sobe` :1360 (evento `habilidade` próprio), `sobe_mesa` :1379.
- **Eventos aceitos** (estado.py:1351–1360): aprende: habilidade classe mestre gera entrada luta estudar arvore · nascer acima de Iniciante: gera mestre entrada classe arvore · marca: luta forjar fala cura habilidade mestre · grau e jeito: habilidade mestre · feito: luta forjar fala mestre (e `habilidade` se no mesmo evento há marca). **`virada`, `coletar`, `viagem`, `producao` não gravam marca**: use um evento `habilidade` à parte, como o `CT.usou`.

### 5.2 Jeito (pendor) · evolui.py
- Abre no Adepto (`V.GRAU=2`), dois por vez, no caderno do turno (`no_caderno` :477, `no_fecho` :507); o jogador responde; `cumpre` :564 grava `['pessoa',pid,'hab.K','pendor',J]` (`verbo_pendor` :440). Uma vez na vida; `volta` :592 desfaz uma vez.
- `par(k)` :39 diz os dois jeitos: a Arte, pela linha; `V.PAR` as declaradas e ativas de luta; `V.VIDA` (tabelas_evolui.py:36) as de fora da luta: hoje só ameaca_surda, penhor, paciencia, benzimento, risco_talho. O resto (**as 24 passivas**) devolve `()`.
- **Dar jeito a passiva é só tabela**: `V.VIDA['marcha_longa'] = dict(longa=dict(cansaco=('+',1)), larga=dict(quantos=('+',1)))`, mais `V.JEITO` (masculino e feminino) e a frase em `V.FRASE_DE[(k,jeito)]`. O número muda sozinho em `H.num`, porque o jeito viaja dentro do `Grau(int)` (:85–112).
- Cuidado: só vale se o grau vem de `HB.grau_de`/`fala._hab`/`CT.grau`. `int(g)`, `min(g, x)` e `g+1` podem devolver `int` puro, e o jeito se perde calado. Na luta `F['hab']` já é `int`: passiva de luta precisa do outro caminho (`F['pendor']` e `NA`), não do `V.VIDA`.
- A gente do mundo: `da_gente` :392 tira o jeito pela semente (`pendor|pid|k`), sem gravar; hoje quem o lê é a ficha de luta (`leva` :398).

### 5.3 Trança
- Duas no Adepto, juntas em 3 lutas ganhas de dureza 2 (`_conta_par` :1067 em `marca.pares`), 10 blocos de treino (`treina` :1156), `verbo_tranca` :1037: as duas somem para sempre, nasce `tr_K1_K2_PID`. Cabem 1, 2 (nível 30), 3 (nível 60).
- `_pai(k)` :624 só aceita Arte e as de `V.TRADUZ` (corte_fundo, rasteira, tranco); `recusa_par` :760 nega o resto ("não se trança com nada"). Todo o texto (`faz_diz`) e o teto (`V.PESA`) são de golpe.
- **Trança de passivas (proposta):** caminho paralelo, sem passar por `_junta`: (1) conta de par por dia de uso (as duas em `CT.usou` no mesmo dia); (2) a linha nova soma os `g` das duas com um corte; (3) entra por um `poe` próprio que escreve em `H.HABILIDADES`, `HB.NOMES`, `H.APELIDOS` e `H.TC.DIZ` (molde em evolui.poe :849); (4) `registra` :871 varre `p['trancas']` a cada `estado.carrega` e chama `_junta`: a trança de passiva tem de ficar em lista própria ou levar um `tipo` que o `registra` respeite; (5) os leitores perguntam pela chave antiga: o jeito limpo é `HB.vale` e `HB.g` acharem a chave dentro da trança.

## 6. A árvore
- 17 árvores, 3 ramos, 4 degraus (o II bifurca), Artes no II ao IV, selo, 20 cruzamentos. Nó: `dict(chave, nome, ef=[('hab',K)|('mod',GANCHO,N)], diz='')`. Custo 1, 2, 3, 4, selo 5, cruzamento 3. Mão pedida 0 2 4 6.
- "+N": `('mod', gancho, n)`. Ganchos de luta: acerto defesa dano pv folego ini coragem firmeza mana conjura. De fora: soma prumo coleta rastro manha fala venda compra tratar. Teto por gancho em `A.TETO`. Lê-se por `arvore.mod(p,gancho,familia=,oficio=)` arvore.py:263 e, na luta, `arvore.ficha` :289.
- Compra: verbo `['pessoa',pid,'arvore','poe',NÓ]`, evento `arvore`, conferido por `arvore.recusa` :99. **Nada se desfaz** (regra 4a): trocar um nó "+N" por passiva muda quem já o comprou. Para não piorar, o nó velho fica no índice com o efeito velho e sai só da oferta, ou o novo dá o mesmo número e mais a passiva.
- Efeito novo de nó (`('passiva',K)`): tocar `_vale` :251, `_ef_diz` :335, `engole` :236, `nao_serve` :177, `efeitos_poe` :195, `recusa` :118. Mais barato: usar `('hab',K)` com K passiva, que já funciona (e cai na vaga de passiva da seção 4).
- `NOS = _indice()` :35 é calculado no import: nó posto depois não existe. Provas: AR1–AR3 medem o peso do ramo (cerca de +30, +40 e 55%); provas_arvore.py:141 fixa 24 nós de Arte e :188 fixa 17 novos (13 no II, 4 no III).

## 7. Passiva que rende por dia: onde cobrar
- `ato.passa` no último bloco do dia (ato.py:88–94): `corpo.virada` de cada um no evento `virada` com o relógio → `_mundo_vira(E)` :137 → `mod.virada(E)` de cada módulo de `tabelas_mundo.MODULOS` que a tenha.
- **Ordem de hoje:** mercado, oficio, caca, contrato, magia_mundo (chama unica_gente.virada), maldicao, criaturas, masmorra, dragoes, regiao, gente, missoes, rivais, frentes, caixa, noticias, dons, classe, fio, encomendas, porta, oficina_propria, catalogo, nome_lamina, duelo, desafeto, caminho.
- **Gancho recomendado:** módulo novo com `virada(E)` e `MODULOS += ['passivas']` no fim da lista (tabelas_mundo.py, depois da :172). Entra `E`; sai um evento por pessoa que rendeu. Fica depois do mercado (a loja já produziu) e da oficina própria (a semana já foi paga). Molde de 10 linhas: `oficina_propria.virada` (oficina_propria.py:40).
- Vale também sem personagem vivo: `regiao.anda` :160 chama `_mundo_vira`. Rodar para a gente do mundo que tem a passiva (regra 5), mas filtrar por quem a tem antes de qualquer conta: a provas_ano passa anos inteiros.
- O que o evento `virada` aceita: `moedas`, `carga.BEM`, `treino.X`, `fama`, `pv`, `marca.X`, `estoque`. **Não aceita** `experiencia` e `pontos` (`XP_EVENTOS` estado.py:1665) nem marca de habilidade. `treino.X` só com X em `T.FAMILIAS` ou `M.OFICIOS`; somar treino **não sobe a mão sozinho**: depois do evento, chamar `oficio.sobe(E,pid,of)` (oficio.py:924) ou `ato._sobe_maestria(E,pid,arma)` (ato.py:236), que conferem os blocos e gravam a maestria num evento `treinar` (esse, sim, aceita experiência: o freio tem de contar isso).
- **Prata não nasce.** `mercado.prata_do_mundo` tem de fechar (provas_ano AN2 e várias outras): a prata sai do `estoque.prata` do lugar (`[['estoque',lid,'prata','soma',-n],['pessoa',pid,'moedas','soma',n]]`), limitada ao caixa dele. Matéria: preferir tirar do `estoque` do lugar ou do ermo onde ela mora; `carga.X:cat` só existe até `M.MATERIA_ATE`.
- **Freios (proposta):** trava por dia `marca.renda = {'dia': d, 'n': total}`; teto por dia para a soma de todas as passivas da pessoa; precisa estar no lugar certo (`estado.onde`, `estado.fora`); nada para quem está em luta, caído ou dormindo fora; aviso no `voce(E)` do módulo, uma linha.
- Por bloco, e não por dia: `bloco(E,pid,esforco,dorme)` (ato.py:131; hoje magia_mundo, maldicao, atributos) devolve efeitos do mesmo evento: serve a "rende enquanto trabalha" ou "enquanto dorme". Roda também para quem só espera.
- Por ato: `ato.passa` no fim, onde `classe.fim_do_ato` já roda (só o personagem).
- Não usar dado: `estado.sorte(E, f'passiva|{pid}|{k}')` (muda por dia e bloco) dá acaso sem gastar o dado da mesa.

## 8. Classe: oferta, degrau, saída
- Fim de cada ato: `classe.fim_do_ato` :252 → `reconhece` :226: `vistos` :142 (lê a cauda de `eventos.jsonl` desde `marca.vistos_ev`) → `candidatas` :207 (`numero` :65 a mão, `chaves` :168 o feito, `pode_ter` :186) → **uma oferta por vez**, a de raridade mais alta, em `marca.ofertas[k]={dia,pronta,segunda}` → `_degrau_ef` :522 → `_missoes_abrem` :1055 → um evento `classe`.
- `aceita` :345: o verbo `toma` exige a oferta `pronta`; as habilidades `H` entram com `origem='classe:K'` e `classe=True`; se já tinha, a origem passa à classe e o grau não desce. Mesma linha (`_mesma_linha` :279, um caminho em comum): as da classe velha ficam. Fora da linha: viram comuns (lição, até Perito), e sem vaga se perdem (:317).
- Degrau: `_falta_degrau` :507: todas as `H` no grau 2 (Firmada) ou 4 (Plena), e um feito com a classe de dureza 3, ou 5 com notícia (`marca.classe_feito`). `_degrau_ef` aplica `['pessoa',pid,'classe','degrau',d]`, só +1, até 2.
- Apaga: `quebra_voto` :587 e a luta (`da_luta` :752) → `apagada={dia,ate,motivo}`: H, únicas e passivas dormem; `penitencia` :598 acende um degrau abaixo; vencido o prazo, a `virada` :1118 tira a classe e fecha a porta. Morte tira todas.
- Segunda classe: as duas Rara ou mais, a primeira Plena; teto Mestre.
- A gente do mundo: `da_vida` :860 (semente `classe|pid`, raridade por `TC.GENTE`), `efeitos_da_vida` :895, chamadas por gera.py e pela entrada. **Ninguém do mundo sobe de degrau nem muda de classe depois de nascer**, salvo as medidas da semana (`medidas`).
- Números na luta: `classe.ficha` :625 lê `TC.do_registro(c)` e `TC.PASSIVA_LUTA` :419; `unica.ficha` o resto. Teto do dano por raridade.

### 8.1 Como fazer a classe ramificar (proposta)
O precedente é `veio.firmou(E,pid,ef,L)`, chamado em `_degrau_ef` (classe.py:~530) quando `d == 1`: põe uma marca, abre a troca, uma linha no `voce`, um comando que grava.
1. **Dado:** `tabelas_ramos.py` com `RAMOS = {CLASSE: {ramo: dict(nome, pede={contador_visto: n}, ps=[...], numeros={...}, fraqueza=...)}}` e um molde por caminho para as geradas (as ~910 que não são do núcleo).
2. **Guardar:** `marca.ramo = {'classe': k, 'ramo': r, 'dia': d}`. É livre e não toca o gravador. Se for em `p['classe']['ramo']`: `toma` (estado.py:1605) copia só chaves conhecidas; pede verbo novo em `_pessoa_classe` :1571 e em `CLASSE_EVENTOS` :1516, e a regra em `_classe_reg_erro` :1545.
3. **Gancho de abrir:** ao lado do `veio.firmou`, para `d in (1, 2)`: `__import__('ramos').firmou(E, pid, d, ef, L)`. Pelo que a pessoa fez: os contadores de `marca.vistos` (lutas, obras, `bancada:X`...). A escolha a ou b: `turno.pergunta`, com o molde do `evolui.no_caderno`/`cumpre`/`recusa_fecha`.
4. **Ganchos de ler, uma linha cada:** `unica.de(p,E)` :81 (a lista do que a pessoa tem; é ali que o veio entra: passiva de ramo posta ali já vale em `mod`, na ficha e na tela) · `classe.ficha` :625 para número de luta · `classe.linha_classe` :1149 e `oferta_diz` :286 para o texto.
5. **Mais degraus** que 3: caro. O 0–2 está escrito em `_classe_reg_erro`, no verbo `degrau`, em `TC.DEGRAUS`, em `U.GRAUS` (3 números por única, nas 359 linhas), em `max(0,min(2,...))` de unica, classe e veio. Preferir ramo no Firmada e no Plena a um quarto degrau.
6. **Classe que nasce da classe** (subir de Comum a Rara na mesma linha): já existe; é a oferta comum mais `_mesma_linha`. Falta só pesar na escolha quem é continuação (o `sorted` de `reconhece`).

## 9. Dons, talento, nível, caminho, veio (o que as áreas tocam)
- **talento.py**: −2 a 2 por caminho; `teto` do grau da habilidade (−2 para no Adepto; −1 no Mestre) e `vezes` das marcas. `dom`/`dom_visto` :51 somam no dado (o oculto vai no `dom=` do `teste.rola`). `mao_no(p,c)` :97.
- **dons.py**: dom raro (`raro`, estágio `marca.raro_n`), 7 feitos do mundo por semente, jura, vícios (`vagas` :446 são **vagas de vício**), alcunhas. `prumo` :538, `ficha` :600, `volta` :638, `virada` :577, `usos_hoje`/`gasta` :551: molde pronto de "usos por dia" em `marca.usos={k:[dia,n]}`.
- **nivel.py**: `ganho` :114, `feito` :124, `sobe` :164. Experiência só entra nos `XP_EVENTOS`: passiva de treino que dê XP não pode usar `virada`.
- **caminho.py**: a trilha de duelos e provas até a classe (`marca.caminho`), `virada` :280, `da_vez` :43. Classe nova com `feito` do tipo prova ou visto entra sozinha; a de feito raro, não.
- **veio.py**: FUNDO, LARGO, LEVE, COMUM; só do personagem e só na primeira única ativa. Número novo de única tem de estar num grupo do `tabelas_veio` (a provas_veio.py:52 exige um lugar, e um só, para cada número).

## 10. O que recusa ou acusa coisa nova (onde está a validação)
| O que se acrescenta | Quem barra | O que fazer |
|---|---|---|
| habilidade nova | `estado._hab_reg_erro` :1388 (chave no catálogo; origem em `ORIGEM_TETO`) | pôr em `H.HABILIDADES` **antes** do `import habilidade`: `HB.NOMES` :47 é fotografia |
| campo extra na linha da habilidade | nada recusa | livre |
| campo novo em `g` | HB17 (tem leitor?) e HB18 (grau mudo? a tela diz?) | leitor com a chave e o campo escritos em texto; entrada em `tabelas_catalogo.DIZ` |
| habilidade fora da luta | HB17 `sem_cena` | cena em `_cenas_do_mundo` (provas_catalogo.py:754) |
| habilidade de luta | BN2 (provas_build.py:156) e HB17 | frase em `tabelas_build.FAZ` e `CURTA`; cena em `_de_luta` |
| habilidade com origem Me | CT20 | `mestres.antigas()` a pega sozinha em mundo novo; no save, falta entrada (abaixo) |
| campo extra em `reg` da pessoa | não recusa, mas `aprende` só copia os conhecidos | gravar depois por verbo próprio, ou em `marca` |
| origem nova | `ORIGEM_TETO`, `ORIGEM_CURTA`, `ORIGEM_DIZ`, `_hab_kind` | molde: a trança, evolui.py:851 |
| única nova | `U.confere_uma` :173, CL-TEXTO, provas_unicas e provas_veio | JSON novo na pasta, número no `VOC`, função registrada |
| gancho novo de passiva | nenhum (`GANCHOS.get(...,('soma',None))`: **sem teto**) | pôr em `GANCHOS` |
| classe nova | `TC.existe/raridade`, provas_classes CL1–CL12 (nomes únicos, 12 tortos, mínimo de campos e famílias) | seguir `_c(...)` |
| tipo de evento novo | `estado.aplica` :2297 | `M.EVENTOS +=` |
| palavra ou opção nova de comando | `sombra.palavras` | `tabelas_palavras.py` |
| efeito que não muda número | `aplica` devolve None e não grava | não contar com o evento |
| qualquer evento com luta aberta | `aplica` :2299 (só `luta` e `mestre`) | agir depois do `luta_fecha` |
- Entrada no save que já existe: módulo com `MARCO='entrada/x'`, `vale(E)` e `efeitos_entrada(E)`, e `etapa310.FRENTES += ('x',)`; o `gera.mundo` chama a mesma lista. Sem o marco, o módulo cala. Quem ensina as habilidades novas no save: molde inteiro em `mestres.py` (70 linhas).
- As 46 provas `provas*.py` leem o código por `ast`: nome de chave montado por f-string não conta como leitor (exceções listadas em `PELA_VARIAVEL`, `SO_PELO_GRAU`, `PELA_CONSTANTE`, provas_catalogo.py:692–697).

## 11. Armadilhas
1. **Listas sorteadas.** Aumentar qualquer uma muda o que a semente dá: `TC.LISTAS` :221 (as H das cruzadas, variantes, molde e Secretas; `ficha_lendaria` usa `randrange(3)` em `LISTAS['fio']`), `PASSIVAS_CAMINHO` :196, `FARDOS`, `RAIZES`, `LIGAS`; `HB.MAE` :1919, `LUTA_DE_MESTRE`, `H.ESTALO_LISTA`; `TC.GENTE`. O precedente certo é `_PASSIVAS_ANTES` (congelar a lista velha para o sorteio velho) e `ARTES_DE_ANTES`. **As geradas não são gravadas**: mudar `LISTAS` muda as H da classe de quem já a tem no save (o registro guarda só `P` e `ps`), e o degrau passa a pedir habilidade que ele não tem.
2. **Dado a mais.** Um `r.random()` a mais em `_variedade`, `ficha_cruzada`, `da_vida` ou no gerador desloca tudo o que vem depois. Sorteio novo usa chave própria (`_r(semente,'ramo',k)`, `sorte_fixa(E,'x|'+pid)`). Na luta, dado a mais muda a luta de quem não tem a novidade: só rolar dentro do `if` de quem a tem (EV2 e NV4 conferem "a mesma luta, dado por dado").
3. **Cópias da conta.** Coleta e rastro em 3 lugares; vagas em 4; `F` da luta é cópia: mexer em `p` durante a luta não muda nada.
4. **Fotografias no import.** `HB.NOMES`, `H.LUTA/DE_LUTA/ACESAS/DECLARADAS/FALA/TRABALHO`, `HB.ARTES_GOLPE/ARTES_CABECA`, `arvore.NOS`, `TC.NUCLEO[..]['P']`. Tabela nova tem de entrar no fim do `tabelas_habilidades` (junto da linha 396), não de fora.
5. **Caches.** `classe._CAT` (por semente e tamanho da crônica) e `classe._VIDA`, `estado._MODS`, `unica._carregados`. Prova que troca tabela no meio precisa limpá-los.
6. **Embrulho do evolui** (no fim do `habilidade.py`, antes do CLI): n comeco golpe_antes defesa_mais acertou faz ata ordem _arte_custo arte_faz _arte_lance _arte_efeitos linha arte_pode _robo_quer _linha_hab sobe ver _ver_arte volta, grau_de. Mudar a assinatura de uma pede mudar a de `NA` (evolui.py:387).
7. **Chaves iguais nos dois catálogos.** A chave de única não pode ser igual à de habilidade: provas_unicas.py:66 vigia.
8. **Classe apagada:** passiva da classe lida direto de `p['habilidades']` continua valendo. Fora da luta quase todos leem direto; use `pessoas._habs_acesas` ou confira `apagada`.
9. **Teto de pilha:** prumo `O.PRUMO_MAX`, fala 8, dano no grupo TÉCNICA, `GANCHOS`, `A.TETO`. Passiva nova no gancho cheio não faz nada para quem já encheu: a oferta tem de dizer.
10. **Gente do mundo e desempenho:** `reconhece` roda a cada ato e varre 960 classes; passiva por dia roda em toda a gente. Nada de `catalogo(E)` dentro de laço por pessoa.
11. **Peso da tela:** a linha "Você" já tem uma linha por módulo; passiva não ganha linha própria todo turno.

## 12. Resumo dos ganchos para o CONTRATO
| Quem precisa | Linha | Entra | Sai |
|---|---|---|---|
| passiva por dia | módulo em `MODULOS`, `virada(E)` | E | eventos `virada` ou `servico` |
| passiva por bloco | módulo em `MODULOS`, `bloco(E,pid,esforco,dorme)` | pessoa e esforço | lista de efeitos |
| passiva por gancho | dentro de `unica.mod` unica.py:110 | gancho, ctx | número dentro do teto |
| habilidade de bancada | `HB.trabalho` HB:1752 | E, pid, oficio | dict com prumo, têmpera, usou |
| habilidade de coleta | caca.py:232, :244, :596 (mais :598 no que rende) | p, bem | soma |
| habilidade de estrada | ato.py:83, viagem.py:100, :148 | bloco, encontro | efeitos, encontro |
| habilidade de fala | fala.py antes da :99 e CT.na_fala | p, jeito, degrau | `hv`, `habs` |
| marca fora da luta | `CT.usou` CT:44 | k, chance ou dureza | evento e linha da subida |
| golpe novo | tabela de Arte e `tabelas_build.FAZ` | linha | ordem, robô e mesa |
| jeito de passiva | `V.VIDA`, `V.JEITO`, `V.FRASE_DE` | tabela | o número muda em `H.num` |
| vaga | `arvore.vagas`, `arvore.habs_ocupam` | p, espécie | inteiro |
| ramo de classe | classe.py:~530 e `unica.de` :81 | degrau novo | marca e passivas |
| material, elemento e monstro na classe | `**ctx` de `unica.mod` e `classe.luta_dano` (:713, recebe S, a, e, w) | peça, alvo | soma |
| entrada no save | `etapa310.FRENTES` | E | eventos com marco |
