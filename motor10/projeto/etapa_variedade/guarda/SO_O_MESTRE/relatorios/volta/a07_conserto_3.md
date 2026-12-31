# Área 7, conserto 3 — relatório

Cópia: /tmp/claude-0/s/431089497192/scratchpad/wt/a07/motor10. Nada escrito em mundo/, nenhum commit. Rascunhos: v/a07_conserto3/.

## Os problemas dos juízes

**1. Perda calada fora da luta (grave): PROCEDIA. CONSERTADO.**
OUTRO CAMINHO: nos consertos anteriores a perda era dita ao lado da ordem e no fim da luta; a que cai depois não passava por ali. Agora há uma conta só da meia-noite (`elementos_var._noite`), usada pela tela de antes E pelo que a noite faz; não podem mais dizer coisas diferentes.
- Antes: `PASSOU DA CONTA. À meia-noite, dormindo ou não: ...` com o que se perde pelo nome (no véu, a carga item a item) e como evitar. Sai no fim da luta, em `elementos.py resto`, no RETOMAR, no `conta` do feitiço fora da luta, na bigorna que falha, no sal preto e no gravar.
- No comando em que a noite chega: o ato para (`PAROU: a meia-noite cobrou`; ligado em `ato.passa`) e a última linha conta o que se foi, item a item, e aonde se foi parar. A mesa do dia também o diz.
- Véu na estrada, em saída ou preso: a carga se perde e o corpo não muda de lugar; dito antes e contado. Fado: a página da magia que se sabe não conta (ela se reescreve sozinha).

**2. "custa 1 de resto" errado com mão menor: PROCEDIA. CONSERTADO.** O número sai da mesma conta do lance (`_resto_de`): forçado, osso, nódoa, o contrário que se come. Se não cabe, a linha diz `passa da conta` e o que a noite leva. Dito = cobrado em 64 casos (mão 2, 4, 6, 8; com e sem osso; com e sem nódoa; corpo vazio, cheio, com o contrário).

**3. Obra do santuário e o ferreiro: PROCEDIA. CONSERTADO tirando.** Nada no jogo cobrava nenhuma das duas; saíram do texto, da marca e das regras.

**4. Dívida só nos novos: PROCEDIA. CONSERTADO.** `_divida_de` lê a tradição na tabela: os 15 feitiços de pacto que somam dívida a dizem na luta, no `conta` e no fim. O rito não deixa resto: a página e a regra dizem isso.

**5. Trovoada: PROCEDIA. CONSERTADO.** O primeiro raio desceu de 1d6 para 1d5. Na célula suspeita, 3000 lutas novas com a mão `oferta`: +19,0 (erro 1,2). Nas outras duas mãos: +17,2 (erro 2,5, 750 lutas). Está no fim de `07_grade_SO_O_MESTRE.txt`; as linhas antigas dela, ali, são do dado velho. Nenhuma outra medida foi refeita.

**6. A pergunta da volta para casa: PROCEDIA. CONSERTADO.** Desconta o que já se gastou na luta e devolve a linha inteira, com o `e depois ORDEM`. Prova da área: 50 s de conta (era 67,5), com a máquina cheia.

## Toda conta da área que cobra depois (EV15, novo)
| O que cobra | Quando cai | O que tira | Dito antes em | Contado |
|---|---|---|---|---|
| céu passou da conta | 1ª meia-noite | 3 dias de temporal | todas as telas do item 1 | no ato, e para |
| fundo | idem | a estrada, 3 dias; em viagem, cansaço +3 | idem | idem |
| brasa | idem | 10% do PV dele e dos de casa | idem | idem, PV de cada um |
| brejo | idem | cansaço +3 nele e nos de casa | idem | idem |
| véu | idem | a carga toda, e muda de povoado | idem, item a item | idem, item a item |
| fado | idem | uma página do caderno | idem | idem |
| o companheiro que passou da conta | idem | o mesmo, dele | `elementos.py resto` | idem |
| cheio de brasa / de brejo | cada noite | 1 de fome / 1 de comida | `resto`, fim da luta | última linha |
| sal preto na carga | 7º dia | volta ao corpo | `resto`, com a data | no ato, e para |
| dois pregos cheios | cada noite | 1 de resto | `resto` | última linha |
| peça remendada | meia-noite | a peça | na pergunta que pede `vai` | última linha |
| moeda quente descoberta | até 91 dias | opinião, e crime | no `conta` | no ato, e para |
| raiz, carrapicho, parede, estrada, forro, estacas, soleira | o prazo de cada um | o efeito | no comando que o fez, ou na página da peça | última linha |

Caminhos provados: esperar, dormir, trabalhar e viajar para cada família; saída e prisão no véu; vários dias num comando só (uma linha, com a soma). As seis famílias também por `ato.py esperar` como comando de verdade, em pasta temporária.

## Achados meus, consertados
- A volta para casa de quem não tem carga e já mora lá gravava evento vazio e o motor recusava.
- O fado podia sortear página vazia do caderno.
- Em viagem, a família do fundo faz outra coisa (cansaço, não a estrada): a tela agora diz as duas.
- `magia._sem_acento` guarda o que já calculou: a leitura da tela o chamava centenas de milhares de vezes. Mesmo resultado.

## A varredura
- Nomes (symtable) nos módulos da área: nenhum que não exista.
- 560 comandos do mundo com gravação e relógio além dos 91 dias (300 acompanhado, 260 sozinho) e 64 lutas pela tela: nenhuma exceção, `valida` vazio, prata do mundo constante no mesmo dia, nada caro sem aviso antes.
- A curta está em EV8, EV9, EV14 e EV15.

## O que a prova curta deixou de fazer, para caber em 60 s
- As viradas do EV9 e do EV15 correm sem batizar almas e sem encher o quadro de serviços (outras áreas, caro). No `fundo`, tudo ligado; a varredura do EV15 inteiro correu assim.
- EV4 condena com 200 lutas em vez de 400, e a célula mais alta da hora-surda ficou só no `fundo` (a força dela não mudou). EV14 deixou três feitiços que só deixam resto para o `fundo`. EV8 tem 24 lutas em vez de 26, com semente fixa.
- O `fundo` inteiro NÃO foi refeito (mais de uma hora; nenhuma força mudou além da trovoada).

## Arquivos tocados
elementos_var, tabelas_elementos_var, ato (uma linha), luta (2), magia (3), magia_cena, encanto, provas_elementos_var, provas_elementos_grade; regras 07_magia_var.md e 07_grade_SO_O_MESTRE.txt.

## Provas
- Área: `provas_elementos_var.py` 40 de 40, 48 s de processador. `provas_elementos.py` 106 de 106.
- Antigas tocadas, todas certas: ganchos 112, luta_cli 7, magia 17, magia5 3, feiticos 18, mare 11, estrada 24.
- Antigas com falha, as MESMAS que o relatório do conserto 2 já registrava: leitura (LE5, LE8, LE14; as três linhas com os mesmos números de antes: 2382 bytes em média, 2854 a maior), reacoes (5 linhas do RE8 e RE9: "a tela mexeu na luta"), estados_var (EV4, EV7, EV10), ceu (CE8, −23,5), acertos (AC7, `duelo.py desafia`, de outra área). Nenhuma falha nova.
- `provas_mundo.py`: NÃO TERMINADA. Ela roda a bateria inteira por dentro, que é do integrador; parei-a depois de uns 27 minutos. Até ali, 115 linhas passaram e nenhuma falhou (o corpo e o relógio, o alicerce, o mercado, o ofício); a caça em diante não foi vista por ela.
