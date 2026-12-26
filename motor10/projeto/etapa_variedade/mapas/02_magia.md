# MAPA 02 · A MAGIA (para quem programa a Área 7 e para quem encosta nela)

Lido no código, sem rodar prova nenhuma. `arquivo:linha` é do dia da leitura: confira com `grep` pelo nome da função. Siglas do código: `T`=tabelas, `TM`=tabelas_magia, `TF`=tabelas_feiticos, `TE`=tabelas_efeitos, `TB`=tabelas_bichos, `TC`=tabelas_criaturas, `W`=tabelas_magia_mundo, `L`=luta. `S` é a luta, `f` quem lança, `e` o alvo, `E` o save.
O que é proposta minha, e não código que existe, está marcado **PROPOSTA**.

## 0. Em dez linhas
1. Um feitiço são **duas linhas de tabela e uma frase**: o custo (`T.FEITICOS`), o que faz na luta (`TM.FEITICOS`), a frase da mesa (`agora.FEITICO_FAZ`). A porta de entrada barata é `TF.NOVOS`, que alimenta as três.
2. Há 77 feitiços: 35 da primeira leva e 42 da segunda. Graus 3 e 4 têm 1 ou 2 por tradição: é o buraco que o DESENHO manda encher.
3. O elemento é o campo `elem` da linha de luta: `fogo`, `raio`, `gelo`, `vento`, `sombra`. Só 11 feitiços o têm. Não há terra, água, luz, som.
4. O elemento só faz duas coisas hoje: a **combinação** (`TF.COMBINA`: molhado e raio...) e a mira (raio na chuva, sombra no escuro). **Contra espécie, nada.**
5. **Não existe fraqueza nem resistência por elemento**, nem um traço `resiste_magia`: o traço chama-se `resiste` (guarda inteira e Firmeza inteira contra qualquer feitiço).
6. O gancho da fraqueza é `magia._combina` (magia.py:811), e não `magia.fere`. O motivo está no §5.
7. O golpe de aço não tem elemento. O gancho dele é `magia.dano_aco` (magia.py:315), chamado em luta.py:651.
8. Teleporte: `passo-curto` (luta) e `porta-da-torre` (mundo). Antimagia: sete pedaços soltos (§8). Velocidade: só o contrário, `lento`.
9. O robô (todo inimigo e aliado que o jogador não comanda) só lança o que está em `ORDEM_ROBO` ou `DANO_ROBO`, tuplas de ordem fixa.
10. Feitiço novo **muda o sorteio** da gente que nasce em mundo novo (`mare.lista`), e **não chega sozinho** ao save em curso (o marco `entrada/magia` já passou).

## 1. O formato de um feitiço
### 1.1 A linha do custo: `T.FEITICOS` (tabelas.py:243; `update(_TF.T1)` em :285)
```python
'seta': dict(de='arcano', grau=1, mana=2, fora=False)
'cura': dict(de='fé', grau=1, mana=3, fora=True, dado='1d8')      # fora=True: lança-se fora da luta
```
- `de`: chave de `T.TRADICOES` (tabelas.py:211) `{'arcano':'Afinidade','fé':'Vontade','verde':'Percepção','pacto':'Afinidade'}`, ou `'todas'` (os 9 truques, grau 0).
- `grau` 0 a 5. Mana usual: g1 2 a 4 · g2 4 a 6 · g3 6 · g4 8 · g5 10.
- `base`, `nome`, `autor`, `perda`: só no feitiço inventado (tempero.py). Quem tem `base` fica fora de toda lista de ensino e sorteio.
- Nome na tela: `T.nome_feitico(k)` (:288) usa `nome` ou troca hífen por espaço. A chave leva acento e hífen (`'lança-de-fogo'`).

### 1.2 A linha da luta: `TM.FEITICOS` (tabelas_magia.py:49; `update(TF.T2)` em :80; `TF.ELEM` põe `elem` nos velhos em :82; grau 5 em :121)
```python
'seta':          dict(tipo='dano', alc=8, dado='1d8')
'lança-de-fogo': dict(tipo='dano', alc=8, dado='2d10', queima=True, elem='fogo')
'raio':          dict(tipo='dano', alc=8, dado='2d10', tira_turno=True, elem='raio')
'espinho':       dict(tipo='dano', alc=6, dado='1d6', veneno=(0.25, 3))
'castigo':       dict(tipo='dano', alc=6, dado='2d8', dado_outro='1d4')     # inteiro só no maldito
'névoa':         dict(tipo='campo', alc=0, poe_campo=('neblina', 'lama'))
```
### 1.3 A segunda leva: `TF.NOVOS` (tabelas_feiticos.py:24), o molde a copiar
```python
NOVOS = {
  'rajada':    (F('arcano', 1, 2), dict(tipo='empurra', alc=4, casas=3, derruba=True, elem='vento', sem_livre=True), 'o vento joga o inimigo para trás e o derruba...'),
  'estilhaço': (F('arcano', 2, 4), dict(tipo='dano', alc=8, dado='2d8', deixa=('lento', 3), elem='gelo'), 'fere com gelo, e o alvo quase não anda'),
}
T1 = {k: v[0]...}; T2 = {k: v[1]...}; FAZ = {k: v[2] se não é rito}; FAZ_CENA = {k: v[2] se é rito}      # tabelas_feiticos.py:74-77
```
`FAZ` entra em `agora.FEITICO_FAZ` (agora.py:25).

### 1.4 Os tipos que o motor sabe fazer (`magia.resolve`, magia.py:617)
| tipo | rola contra | o que faz | campos próprios |
|---|---|---|---|
| dano | Defesa | fere um | dado, dado_outro, queima, veneno, rouba, deixa, atordoa, tira_turno, linha, mais_um, todos, limpa |
| area | Defesa, sem escudo nem arma | fere a casa, amigo e inimigo | lado (casas de raio), alvos (teto 4), poupa, derruba, rouba, veneno, so_maldito |
| poe | Firmeza | põe um estado | poe, dur, puxa, tonteia, todos |
| medo / empurra | Firmeza | moral / desloca | so_bicho, so_maldito / casas (negativo puxa), derruba, deixa |
| escudo, bencao, guarda, cura, amparo, seiva | nada | nos seus | poe, area, junto, dur, dado, roda, dois |
| campo | nada | muda o tempo da luta | poe_campo, tira |
| chamar | nada | bicho do ermo, ou `especie` | especie, velho, pv |
| salto / desfaz | nada / Firmeza no inimigo | teleporte / tira estados | casas |
| rito | — | não vai à luta: `magia_cena.FAZ` | — |
| hora, chuva, volta, ermo, divida | grau 5 | `resolve5` :1061 (`TIPOS5` :1014) | — |

Campos que valem em muitos: `alc`, `elem`, `sem_livre` (sai sem golpe livre), `vezes` (× no dano), `conj` (+ no lance), `sangra`.
**Campo desconhecido é ignorado em silêncio**: não há validação de `TM.FEITICOS`. Um erro de digitação não recusa, só não faz nada.

### 1.5 O que valida e o que recusa
- luta.py:146: feitiço fora de `T.FEITICOS` na ficha: recusa. Estar em `T` e não em `TM` dá `KeyError` na mesa (`agora._magia` :169). As duas tabelas têm hoje exatamente as mesmas chaves.
- estado.py:1310, :1323 (efeito `['pessoa', pid, 'feitico', 'aprende', f]`), :2093 (escrito), :2084 (encanto de grau menor que 5): só `f in T.FEITICOS`. itens.py:313 (escrito) idem.
- `TF.ESTADO_DIZ[q]`: estado posto por `deixa` ou por escudo sem frase lá dá `KeyError` (`_deixa` :828, `resolve`).
- O texto de cada `poe` é um dict **literal** dentro do `resolve` (magia.py, ramo `poe`, perto da :690): estado novo sem frase quebra.

## 2. O que existe por tradição e grau (Mana)
| | g1 | g2 | g3 | g4 | g5 |
|---|---|---|---|---|---|
| arcano | seta 2, prender 3, escudo 2, clarão 4, rajada 2, breu 2, faísca 2, fio-aceso 2 · ritos destrancar 2, fogo-manso 3 | lança-de-fogo 4, bola-de-fogo 6, estilhaço 4, passo-curto 4, desfazer 4 · rito ver-através 4 | raio 6, tremor 6 | queda-de-estrela 8 · rito porta-da-torre 8 | hora-parada, chuva-de-brasa |
| fé | cura 3, bênção 2, amparo 2, juízo 2 · rito casa-benta 2 | castigo 4, guarda 6, muralha-de-luz 6, cura-em-roda 6 · rito palavra-verdadeira 4 | esconjuro 6 · rito quebrar-maldição 6 | círculo-santo 8 | chamado-de-volta |
| verde | raízes 3, espinho 2, névoa 2, afugentar 3, vinha 2, casca 2, granizo 2, aguaceiro 2 · ritos olho-de-gavião 2, língua-de-bicho 2 | seiva 4, enxame 6 | chamar 6, inverno 6 | velho-do-ermo 8 | ermo-em-armas |
| pacto | mau-olhado 2, medo 3, sangria 2, sombra 3, unha-da-noite 2, sono 3 · rito ler 2 | nó 4, mordaça 4, sanguessuga 4 · ritos fio-de-cabelo 4, sonho-emprestado 4 | cão-de-sombra 6 · rito praga 6 | fome-da-cova 8 | dívida-passada |

Truques (grau 0, 1 de Mana, qualquer um): luz (a única que vai à luta), acender, benzedura, conservar, remendar, aquietar, limpar, achar, vigiar.

**Elementos hoje:** fogo: lança-de-fogo, bola-de-fogo, faísca, queda-de-estrela, chuva-de-brasa · gelo: estilhaço, granizo, inverno · raio: raio · vento: rajada · sombra: unha-da-noite.
Sem `elem`, embora a ficção peça: tremor (terra), aguaceiro (água; põe chuva), espinho, vinha e raízes (planta), sangria (sangue), luz, clarão e muralha-de-luz (luz), névoa.

**Quanto cabe num feitiço novo:** a régua que o motor usou (comentários de `TF.GANHOS`, `TF.CHEIO`): +5 a +20 pontos de vitória contra o par sem ele. Fere-fundo (×1,2) é proibido em área e em quem devolve o dano, porque ia de +21 a +27.

## 3. A conta do dano, em ordem
```
luta (turno) → magia.faz :1465 → magia.lanca :414 (Mana, mão, foco) → magia.resolve :617
  bon, c, vezes, dom, fm = conj(S, f, k, fonte)      :145   a Conjuração, a categoria do foco, × do foco, dom, força
  bon += FORCADO(-4) por grau de mão que falta + sp['conj'] + Domínio + ceu.nao_perde
  j = jogada(bon + mira(S,f,e,area,limpa,elem))      :211, :277   2d20 explosivos
  df = defesa(S,f,e,area)                            :260   (+ desafeto.guarda)
  retro(...) se dois 1                               :577
  vz, qm, dx, fl = _combina(S, e, sp)                :811   ← O ELEMENTO ENTRA AQUI
  dano = _dano(S,f,e,dado,c,vezes,fm,crit,...)       :521   rola o dado do dano
  dano = int(dano * vz * (S['_todos'] ou 1))
  fere(S,f,e,dano,crit,k,c,qm,atordoa)               :549   tira PV
  _deixa (estado, filete de fogo), tira_turno, rouba, veneno      usam o `dano` DESTE nível, não o que o fere reduziu
```
- `_dano`: `int(rola(dado) * TM.K(4) * T.MULT[c] * vezes / guarda * fm * m)`. `T.MULT=[1,3,9,27,81,243,729,2187]`. `m` = (1 + Chama) × exposto 1,5 × amolecido 0,75 × (1 − Guarda Mágica em curva) × (1 + Corrente). Teto: `TE.TETO_PILHA`=7 vezes o dano de hoje com os mesmos dados.
- `conj`: maestria da tradição + dom + bônus do atributo ÷ 2 + `T.BON[c]` + (foco_mais − foco_falta) + laço do verde + penas + min(8, Foco Certeiro + Corrente) + `arv_conj` + `uni_conj` + `povo_conj[trad]`.
- **O foco** (`foco` :127): `T.FOCOS` (tabelas.py:212): varinha (arcano, uma mão), cajado (arcano e verde, duas mãos), símbolo (fé), talismã (pacto). Sem foco: Comum e −4. Foco de outra tradição: uma categoria abaixo. O foco decide `c`, que é o que multiplica por 3 a cada degrau. Efeitos lidos por `_fx_foco(S,f,k)` :159 nas `f['fontes']`: `chama`, `foco_certeiro`, `dominio`. No bicho, o corpo é o foco (`cat_corpo`).
- **A guarda do alvo** (`guarda` :221): o maior entre o amuleto (MULT), a guarda da fé ou poção, e `T.RD` do tronco × 0,6 (× 1 com o traço `resiste`); sem nada, `T.GUARDA_NU`. **O material da armadura não conta contra feitiço**: a Área 1 e a 2 vão querer mudar isso, e o lugar é aqui ou em `elementos.vezes` (§5).
- `firmeza` :235: base + BON do amuleto ou meia armadura + calejo (+4 por controle que já pegou) + efeito Firmeza (até +8).
- `fere` :549, na ordem: `unica_luta.feitico` → Lambido do Fogo (dom) → `unica_oficio.morde` se `e['males']` → `unica_gente.feitico` → PV, ferida, moral. `k` pode **não** ser feitiço: Arte grande (habilidade.py:958) e `'frasco-fogo'`/`'frasco-ácido'` (bancada.py:221).
- `chance_lance` :291 refaz a conta do lance para a mesa. **Bônus novo no lance entra nos dois lugares** (`resolve` e `chance_lance`), senão a mesa mente.

## 4. A combinação (`TF.COMBINA`, tabelas_feiticos.py:97)
```python
COMBINA = {
  ('molhado','raio'):  dict(vezes=1.3, diz='molhado: o raio fere 30% mais'),
  ('molhado','gelo'):  dict(deixa=('preso', 1), diz='molhado: o gelo o prende'),
  ('molhado','fogo'):  dict(vezes=0.7, queima=False, diz='molhado: o fogo fere 30% menos, e não pega'),
  ('untado','fogo'):   dict(vezes=1.3, queima=True, filete=(0.15, 3), gasta='untado', diz='coberto de breu: ...'),
  ('casca','fogo'):    dict(vezes=1.3, diz=...),
  ('escuro','sombra'): dict(vezes=1.3, diz=...),
}
```
- `_combina(S, e, sp)` → `(vezes, queima?, deixa, filete)`. Escreve no registro da luta e conta `combina_{est}_{el}`. Nunca duas a favor: duas maiores que 1 valem a maior; a contra multiplica.
- **Lista fechada em dois lugares**: `('molhado', 'untado', 'casca', 'escuro')` em `_combina` :814 e `combina_diz` :825. Estado novo no COMBINA sem entrar nas duas tuplas não faz nada. **PROPOSTA:** trocar as duas por `TF.ARMAM`, na mesma ordem (a ordem muda o registro).
- `_esta(S,e,est)` :808: molhado = chuva ou água em `S['tempo']` e alvo não `ardente`; escuro = `S['tempo']`; o resto = `e['est'][est]`. "No vento", "na lama", "no calor" e "na ponte" entram aqui com uma palavra cada.
- `S['tempo']` é lista de chaves de `T.TEMPO` (tabelas.py:191): escuro, chuva, vento, neblina, lama, calor, água. **O terreno já está à mão**: raio na chuva existe; fogo no brejo é `('lama','fogo')` ou `('água','fogo')`; vento na ponte depende de `S['lugar']`.
- O céu: `ceu.nao_perde` (ceu.py:323) e `ceu.para_ele` (:154-170) leem `tabelas_ceu.NAO_PERDE_MIRA={'raio':'chuva'}` e `COMBINA[('molhado', e)]`. `_combina` de fogo na chuva e "a água apaga o filete" (luta.py:1778) já se conversam.
- O fogo também anda fora dos feitiços: filete `'fogo'` (`luta._filete` :791), Brasa (luta.py:766), sopro, frasco, óleo, lenda das cinzas, `fogo_de_volta` (magia.py:324).

## 5. COMO PÔR FRAQUEZA E RESISTÊNCIA POR ELEMENTO E ESPÉCIE (o gancho principal)
### 5.1 Onde a espécie está na luta
`pessoas.ficha_bicho` (pessoas.py:181) põe `F['bicho'] = especie` e `F['tracos']`; o povo tem `F['povo'] = especie` (:225), e é também o campo da raça de gente, inclusive a do jogador: a tabela por povo vale para os dois lados da mesa. **A ficha não copia campo novo da espécie**: `bichos.bicho` (bichos.py:83) monta `corpo` com chaves literais e a ficha também. Um campo `fraco=` posto em `TC._corpo(..., **mais)` fica na tabela e nunca chega à luta. Então não se copia: consulta-se por nome.

Espécies: TB (14): corça, ratazana, javali, lobo, surucucu, urso, pantera, aranha, grifo, trasgo, basilisco, serpe, hidra, dragão. TC (19): goblin, orc, ogro, homem-lagarto, gigante, esqueleto, cavaleiro-da-cova, corpo-seco, carniçal, múmia, fogo-fátuo, alma-penada, espectro, golem-de-barro, gárgula, elemental-do-fogo, harpia, lobisomem, vampiro. Dragões: dragão-da-serra, verme-do-brejo e dragão-das-grutas, cada um com -filhote, -jovem, -adulto, -velho, -ancião. Chefes (TC.CHEFES): xamã goblin, senhor da guerra, necromante, bruxa do brejo, vampiro, guardião da cripta.

### 5.2 PROPOSTA: `tabelas_elementos.py` e `elementos.py`
```python
# tabelas_elementos.py
ELEMENTOS = ('fogo','gelo','raio','água','vento','terra','luz','sombra', ...)      # os do CONTRATO, com OPOSTO simétrico
FRACO  = {'trasgo': {'fogo': 1.3}, 'esqueleto': {...}}          # × por espécie; 1 é nada, < 1 resiste, 0 é imune
TRACO  = {'ardente': {'fogo': 0.0, 'água': 1.3}, 'ossos': {...}, 'voa': {'vento': 1.3}}      # pelo traço que já existe: cobre espécie nova de graça
TETO   = (0.0, 1.5)
# elementos.py: função pura, não rola nada, não toca no S
def vezes(S, e, elem): ...      # devolve (número, frase) ; lê e['bicho'] ou e['povo'], e['tracos'], matéria e efeitos das peças
```
### 5.3 Os ganchos
| # | onde | o que entra | linhas |
|---|---|---|---|
| G1 | `magia._combina` :811, depois do laço, antes do `return` | `if el: vz, diz_ = elementos.junta(S, e, el, vz)` e um `L.diz` se mudou | 2 |
| G2 | `magia.combina_diz` :822 | a mesma frase, na mesa, só do que o jogador já sabe do bicho | 1 |
| G3 | `magia.dano_aco` :315, fim, e a condição de luta.py:651 (`or w.get('elem')`) | elemento da arma: `w['elem']`, posto por peça, runa, óleo, matéria | 2 |
| G4 | `luta._filete` :791, ao lado de `morde` (:796) | o fogo que arde em quem é imune | 1 |
| G5 | `magia.escolhe` :1476, o ramo `'*dano'` | o robô deixa de lançar em quem é imune | 1 |
| G6 | `magia.a_toa` :769 | recusa a ordem do jogador contra imune **já visto** | 1 |
| G7 | `bichos.ameaca` :160-185, `criaturas.ameaca` :237, `dragoes.ameaca` | a linha "Teme o fogo; o raio não lhe pesa" | 1 cada |

**Por que G1 e não `fere`:** o que rouba, envenena, arde e deixa estado usa o `dano` calculado no `resolve`. Se a resistência entrar só no `fere`, a sanguessuga devolve o dano que não tirou, o filete arde inteiro, e um imune ainda perde o turno para o raio. No `_combina`, o 0 corta tudo de uma vez (`if dano > 0`), passa por dano, área e chuva-de-brasa, e a regra "nunca duas a favor" cabe na mesma conta. O que não passa por `_combina`: o retrochoque (:584, é em si mesmo), a dívida-passada (:1111), o retro5 (:1131), as Artes, os frascos (bancada.py:221) e o sopro do dragão (golpe `'sopro'` em luta.golpe). Sopro e frasco precisam de uma linha própria se o CONTRATO quiser que contem. **Só o sopro de espécie que começa por `dragão` é fogo** (luta.py:653, :655; provas_bancada.py:83 mede que o da serpe não é): o elemento do sopro tem de sair da espécie, e não do golpe.
**Teto:** `vz` multiplica depois do `TETO_PILHA`. Combinação 1,3 × fraqueza 1,5 × exposto 1,5 já dá 2,9: usar o maior dos dois favores, não o produto.
**Dado:** nada rola. Sem fraqueza na mesa, a luta é a de sempre, dado por dado. Lutas de prova com bicho e elemento mudam de fim.
**Save com luta aberta:** a tabela lida pelo nome da espécie vale na hora em luta já começada; campo copiado na ficha não valeria.

### 5.4 Quem não tem espécie (gente)
A pessoa resiste pelo que veste: `e['partes'][parte]['material']` (nome em `T.MATERIAIS`), `e['fontes'][i]['efeitos']`, `L.efeito(S, e, chave)`. É aí que a essência da peça (Áreas 1 e 2) fala com o elemento. **PROPOSTA:** `elementos.vezes` lê um efeito só, `resiste_elem = {'fogo': 0.3}`, e as Áreas 1 e 2 só enchem esse efeito.
Já existem três resistências ao fogo que não se conhecem: dom Lambido do Fogo (`TD.LAMBIDO`), `e['males']` (`unica_oficio.morde` :2750, males fogo, veneno, feitiço) e `classe.aguenta(S,e,'fogo',...)`. Somar uma quarta sem olhar as três dá quase imunidade. Usar um piso comum.

## 6. COMO CRIAR UM FEITIÇO NOVO (a receita)
1. **Tabela.** Entrada em `TF.NOVOS`, ou em arquivo próprio no mesmo molde:
```python
# tabelas_magia_nova.py  (PROPOSTA)
NOVOS = {'muro-de-terra': (F('verde', 3, 6), dict(tipo='poe', alc=6, poe='preso', dur=2, todos=True, elem='terra'), 'a terra sobe e prende os de uma casa')}
```
   e três `update`: tabelas.py:285 (`T.FEITICOS`), tabelas_magia.py:80 (`TM.FEITICOS`), agora.py:25 (`FEITICO_FAZ`). Fora de `TF.NOVOS`, quatro leitores não o veem: `leva_magia.novos()` :14, `_leva` :152, a FE1 e a FE2. Mais simples é a tabela nova dar `TF.NOVOS.update(...)` **antes** da linha 74.
2. **Robô.** Pôr em `magia.ORDEM_ROBO` :41 (controle, área, cura; a posição é a prioridade) ou em `DANO_ROBO` :45. Fora das duas, o mundo nunca o lança. **Não acrescentar no fim de `DANO_ROBO`**: `escolhe` faz conta com `len(DANO_ROBO) - len(DANO_CENA)` e conta com `DANO_CENA` no fim. Entrar antes de `'seta'`.
3. **Controle.** `TF.FAMILIA[k]` = `'pernas'`, `'cabeca'` ou `'mana'` (:89), para o calejo.
4. **Estado novo.** `TF.PRAZOS` (:90, conta em turnos), `MAUS` ou `BONS` (:91-92, o desfazer), `ESTADO_DIZ` (:93), a frase literal do `resolve`, a lista fechada de `magia.linha` :1754, e o lugar onde pesa: andar em `luta._passo` :1177 (`lento`, `untado`), Defesa em `defesa_mais` :250, acerto em `no_golpe` :301.
5. **Tipo novo.** Ramo em `resolve`, em `_alvo_robo` :1561, em `_encanto_robo` :1523, em `a_toa` :769, em `_confere_feitico` :1723, em `agora._em_quem` (agora.py:147), e `HOSTIS` :46 se mira inimigo. É caro: preferir campo novo em tipo velho.
6. **Fora da luta.** `tipo='rito'`, função em `magia_cena.FAZ` :265 com a assinatura `(E, pid, p, f, alvo, op)`, números em `TF.CENA` :130, frase de quando serve em `magia_cena._serve` :270. O molde: `_custo(E,p,pid,f)` + `_rola(E,pid,f,o_que,contra)` + `estado.aplica(E,'lancar',ef,...)` + `_fim(...)`. Recusar antes de gastar.
7. **Quem ensina** (§7) e `TF.RUA[k]` (:192), se se vê na rua.
8. **Prova.** Função com `@frase('chave')` em provas_feiticos.py que confira a frase da mesa.

**Elemento novo:** basta escrever `elem='terra'`; nada valida. Para ele *fazer* algo: linha em `COMBINA`, em `elementos` (§5) e, se for ganho do feitiço inventado, em `TF.GANHOS` :146 (o GANHO de elemento só serve se houver par no COMBINA).
**Matéria e núcleo mudam o feitiço (Área 7):** o ponto é `magia.ficha(k, cheio)` :177 ou logo depois dela no `resolve`, que já trabalha com cópia (`sp = dict(sp, ...)`). Ler `S['itens'][f['foco']]` e trocar `elem`, `alc`, `deixa`. **Nunca escrever em `TM.FEITICOS`**: é global e vale para o mundo todo.
**O efeito sorteado da peça (Área 2)** que solta feitiço não precisa de máquina nova: `f['encantos']` = `[{feitico, grau, cat, carregado, dorme, forca}]`, uma vez por luta, via `lanca(S, f, k, ..., fonte=i)`.

## 7. Como se aprende e quem ensina
- `magia_mundo.estudar(E, pid, f, fonte, blocos)` :266, `_fonte` :227, `aprende` :316. Uma tradição por pessoa. Fontes: `{'com': id}`, `{'escrito': iid}`, `'santuario'` (fé), `'ermo'` (verde, ao pé do ermo do laço); o grau 5 pede túmulo ou escrito e o feito.
- Blocos: `W.ESTUDO=[3,6,18,54,162,486]` por grau, × o talento. O mestre cobra por bloco; `ensino.py` faz o pedido na fala (graça, serviço, metade, prazo).
- A mão que lança sem forçar: `TM.MAO={0:0,1:2,2:4,3:6,4:8,5:8}`.
- Grau 4: `leva_magia.fecha_fonte` :92 só abre o santuário da capital e o ermo com fartura de 90% ou mais.
- Escritos: `TF.ESCRITOS` :177 (loja), `ESCRITOS_FUNDO` :186 (g3 e g4 no fundo de masmorra), `leva_magia.achado` :104 (15% das peças do tesouro novo; escolhe por crc32 entre os feitiços do grau: **feitiço novo muda qual escrito sai**).
- **O save em curso.** `leva_magia.entrada` recusa rodar duas vezes (marco `mundo.oculto['entrada/magia']`). Os feitiços da etapa precisam de marco próprio (**PROPOSTA:** `'entrada/variedade-magia'`), com `leva_magia._leva` como molde e eventos por `estado.aplica`. Sem isso ninguém os sabe; a fé e o verde ainda os ensinam por santuário e ermo, o arcano e o pacto não. `leva_magia.orfaos` :138 conserta: dá cada feitiço sem mestre a quem tem mais mão.
- **Mundo novo:** `mare.lista` (mare.py:52) sorteia entre todos de `T.FEITICOS` que a mão alcança (`r.shuffle(resto)`): com uma lista maior, **a gente gerada inteira muda** com a mesma semente. `W.LISTA_BASE` garante um da base; `LISTA_QUANTOS` e `LISTA_CENA` dizem quantos.
- O feitiço inventado (tempero.py): `mundo.oculto['feitiço/CHAVE'] = dict(base, ganho, perda, nome, autor, dia)`. `tempero.registra(E)` :25, chamado no `estado.carrega`, escreve em `T.FEITICOS`, `TM.FEITICOS`, `agora.FEITICO_FAZ` e **troca as tuplas** `magia.ORDEM_ROBO` e `DANO_ROBO`. Quem fizer `from magia import ORDEM_ROBO` fica com a velha. O inventado copia a base na hora de carregar: mudar a base muda todos os filhos.
- Peça encantada: `encanto.gravar` :58 (arma, armadura, escudo; grau 1 a 4; não o inventado de perda `caro`; Épico ou mais pede núcleo). `M.encantos_max`: 1, e 2 do Único para cima. Pedra de feitiço: `tabelas_bancada.PEDRA_DE` :60, nove feitiços, lista fechada. Ela é lida em tabelas_mercado.py:51.

## 8. Teleporte, antimagia, velocidade: o que já há para virar caminho
| o quê | onde | como é hoje |
|---|---|---|
| salto na luta | `passo-curto`, `magia.salta` :864 | 8 casas, sem golpe livre, solta o `preso`; o agarrado não sai; `_cabe` :795 confere a casa |
| porta no mundo | `porta-da-torre`, `magia_cena._porta` | uma marca, 1 por semana, até 3 pessoas, a carga não passa |
| cortar estados | `desfazer`, `magia.desfaz` :875 | `TF.MAUS` do aliado, `TF.BONS` do inimigo (contra a Firmeza) |
| calar | `mordaça` (est `mudo`), `luta._calado` :1683 (lenda do silêncio, com aura), `unica_luta.calado` :616 | três caminhos; `luta` :1321 não deixa agir com magia |
| secar Mana | `nó` | custo +2 e tira metade da Mana (`TM.NO_CUSTO`, `NO_SECA`) |
| devolver | Refletora (escudo), `magia._refletora` :598 | o primeiro da luta, a 25% do dano |
| engolir | única `palavra_engolida`, `unica_luta._engole` :2575 | reação de `unica_luta.vai_lancar` :1233 |
| segurar | Guarda Mágica (amuleto), `guarda` da fé, poção, traço `resiste` | na conta da guarda |
| lento | est `lento`, `luta._passo` :1177 | não há o contrário |

- **Gancho da antimagia no ato de lançar:** `unica_luta.vai_lancar(S, f, ac)`, chamado em luta.py:1542 `if not (ac[0]=='lanca' and S.get('unicas') and unica_luta.vai_lancar(...)): magia.faz(...)`. Só roda com `S['unicas']`. Uma peça que cancela feitiço (vaduar) entra com um `or` ali, e não dentro do `lanca`, que já gastou a Mana.
- **Gancho da antimagia na mesa e no robô:** `sabe = [] if ve(f,'mudo') else ...` em `escolhe`. Zona sem magia sem esse aviso faz o inimigo gastar turnos à toa.
- **Velocidade:** `luta._passo` (casas por ação) é seguro. Ação a mais por turno é o que mais desequilibra (`T.ACOES`=2; `f['_hora_extra']` só no grau 5). Começar por passo, iniciativa (`ini_mod`) e `sem_livre`.
- **Teleporte que solta matéria:** `S` tem linha de casas (`x`), sem altura. `luta._livre` decide se a casa cabe.
- **Não criar feitiço com a chave `'teleporte'`**: provas_talento.py:260 a usa como nome que não existe.

## 9. A marca no lugar (DESENHO §7)
- Na luta: `magia.poe_campo` :957, `acaba_campo` :973 e `S['campo'][k]=dict(quem, poe/tira, ...)`. O campo cai com quem o pôs.
- No mundo não há marca de lugar por feitiço. `magia.fecha_luta` :1291 é onde se sabe o que foi lançado (`S['conta'][k + '_lances']`, `S['conta']['combina_*']`), e o `ato.luta_fecha` é onde se grava. **PROPOSTA:** juntar `S['marcas'] = [(elem, grau)]` no `resolve` (sem dado) quando o grau é 3 ou mais, e virar evento de lugar no `luta_fecha`.

## 10. O improviso (`improviso.py`, `tabelas_improviso.py`)
Magia livre fora da luta, por **coisas**, que já são quase as essências: arcano fogo, luz, ferro, ar · verde planta, bicho, água, terra · fé corpo, medo, palavra, mortos · pacto sombra, sono, sangue, osso (`K.COISAS` :17). Tamanhos miúdo, médio, grande (contra 23, 27, ...). O grande muda o começo da próxima luta (`CAMPOS` :57: neblina, lama, luz, limpo), via `improviso.na_luta` :382.
Quem liga coisa e essência: uma tabela `ESSENCIA_DE = {'ar':'vento','ferro':'metal','planta':'espinho','osso':'podridão',...}` no arquivo do CONTRATO. **Não renomear as coisas**: `COISA_DIZ`, `DO_TRUQUE`, `ESTORVOS`, `CAMPOS` e `RECUSA` as usam.

## 11. Armadilhas
**Provas com listas fechadas**
- provas_feiticos.py FE1 (:282): todo feitiço de luta em `TF.NOVOS` precisa de `@frase`. FE2 (:502): o mesmo para os de cena.
- FE3 (:511-541): `ARMA` tem os quatro estados (estado novo no COMBINA: `KeyError`); `de = {'raio','gelo','fogo','sombra'}` (:518; elemento novo no COMBINA: `KeyError`); a `diz` com número tem de casar com `vezes` no molde `30% mais`; todo feitiço com elemento que esteja no COMBINA tem de disparar a combinação **sendo dano ou área** (um `poe` ou `empurra` com `elem` que esteja no COMBINA cai na prova: a `rajada` escapa porque vento não está lá). Logo, `('…','vento')` no COMBINA derruba a FE3 enquanto a rajada não a disparar.
- FE4 (:568): dict literal fogo, raio, gelo: ganho de elemento novo dá `KeyError`.
- :650-692: todo grau 1 aparece na última lição do berço com frase; todo feitiço de grau 1 a 4 tem quem ensine; todo novo de grau 1 e 2 tem **gente** que ensine. A lição do berço usa letras `'abcdefghijklmnop'` (leva_magia.py:51): **no máximo 16 feitiços de grau 1 por tradição** (arcano e verde têm 10).
- provas_criaturas.py:100-115: `set(TC.TRACOS) == set(T.TRACOS_NOVOS)`; criatura não entra em `TB.ESPECIES`. provas.py:412 e provas_4b.py:67: `TB.ESPECIES` entre 12 e 16 (tem 14) e `TB.TRACOS` entre 8 e 12 (tem 10), todos em uso.
- provas_bancada.py:85: todo feitiço com `elem='fogo'` e `dado` tem de aparecer à vista (`bancada.a_vista`): sai de graça por `de_fogo`.
- provas_mare: 70 a 85% da gente com truque, 17 a 23% com magia de luta.

**Traço novo:** `pessoas._tracos` :151 recusa traço fora das listas (`sys.exit`). Entrar em `T.TRACOS_NOVOS` (tabelas.py:327) obriga frase em `TC.TRACOS` e muda o sorteio do `estresse.py` (:270, :298, :305). Por isso a fraqueza vai em tabela por espécie, e não em traço.

**Sementes que mudam**
- Um dado a mais no `resolve`, no `fere` ou no `escolhe` muda **toda** luta de magia de prova. Se um efeito novo precisar de sorte, tirar de `estado.sorte_fixa` ou guardar atrás de uma marca em `S`, como fazem `S['unicas']`, `S['hab']`, `S['ceu']`.
- `estresse.POR_TRAD` (:244) sorteia da lista de feitiços: muda com qualquer feitiço novo.
- `mare.lista` e `leva_magia.achado` (§7).

**Cópias e globais**
- `T.FEITICOS`, `TM.FEITICOS`, `agora.FEITICO_FAZ` são globais do processo; o `tempero.registra` põe e tira. Prova que abre dois mundos depende disso.
- `T._CHAVES` (tabelas.py:290) só guarda a normalização do texto: não é armadilha.
- `agora.recusa` faz `pickle` da luta inteira: nada de função ou módulo dentro de `S`.
- `S` é gravada com o save: chave nova em `S` ou em `f` se lê com `.get`.
- `import elementos` dentro de `magia.py`: `elementos` não pode importar `luta` nem `magia` no topo (há círculo; o motor resolve com import dentro da função).

**O jogador precisa ver**
- A mesa vem de `agora._magia` (agora.py:165): `faz` + `combina_diz`. Se a fraqueza não passar por `combina_diz`, ele não a vê.
- O que o personagem não sabe do bicho não vai à mesa (regra do oculto). A frase do bicho na `ameaca` é pública; a fraqueza rara deve nascer como segredo, aprendida na luta. No log da luta o efeito aparece de todo jeito.
- As quatro tradições leem o mesmo elemento: quem só tem uma delas não pode ficar sem resposta contra um bicho resistente. A Área 3 dá fraqueza a elementos que mais de uma tradição alcança, ou o aço alcança (G3).

## 12. A ordem de fazer (PROPOSTA)
1. `tabelas_elementos.py` e `elementos.py` com as tabelas vazias; G1 a G4 ligados. Provas: nada muda.
2. Fraqueza por **traço** (`ardente`, `voa`, `ossos`, `sem vida`) e depois por espécie. Prova nova: `vezes` pura, e a média de dano por elemento.
3. `elem` em tremor (terra) e nos feitiços que hoje não têm. Cuidado com a FE3 se o par já estiver no COMBINA.
4. Feitiços novos de grau 3 e 4, dois por tradição, medidos na régua de +5 a +20.
5. Marco e entrada no save. 6. Teleporte, antimagia e velocidade nas peças, com a Área 2.
