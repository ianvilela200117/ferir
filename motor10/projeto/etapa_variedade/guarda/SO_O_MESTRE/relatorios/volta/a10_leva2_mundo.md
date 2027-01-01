# Área 10, segunda leva: a parte "mundo" (FEZ, deveres, inimigo, traição, rua, grupo, lei, mundo)

## Contadores do FEZ (marca.ramo_conta) e quem escreve (conferido por busca no código, no fim)
- ramos_mundo: conserto_alheio, luta_conserto, obra_direta, obra_agua, obra_fora, obra_mesmo_fogo, tipo_igual, sem_repetir, duelo, ganhou_a_vista, saiu_ultimo, vencido_vivo, quebrou_arma, ninguem_de_pe, cobriu, um_golpe, saiu_da_cela, d_ultimo, d_frente, d_toque, d_limpa
- ramos_chao: colheu_ali, noite_ali, dia_ao_lado, pagina_corpo, outro_provou
- ramos_oficio: obra_fria, veste_sua_caca, veste_refeita, desfez, tirou
- ramos_rua: pedido_ok, chegou, ouviu_feitico, lancou_viveu, pagou_caro, tem_quem, provou_quebra
- NINGUÉM escreve (só o Mestre, `ramos.py viu`): promessa_escrita (Condição tem outra via, v:gravacoes), golpe_por (De Um tem outra via). Nenhum lado ligado depende só do Mestre.
- Os demais do desenho (ensinou, saida_junto, manha_para, bencao_*, furto_justo etc.) são de lados não ligados ou tiveram o FEZ trocado.

## O que entrou
- FEZ, DEVERES, RESPOSTA para os 37; TRAI e paga para os 20 pares (TRAI_ALEM). Motivos reais de dever para calor_alheio, todo_leito, raiz, arraial, porta, fogo_so (os módulos dos outros trocam/acrescentam os deles).
- Inimigo: 2º passo próprio de cada lado (boca, arma/veste -3 dur, têmpera, obra, cansaço, companheiro).
- Trair: paga além do preço (2º comprador, melhor peça, favor, fregueses, cidadania), e quem é de um dos lados do par larga o traidor. Sem prata nova (medido).
- Dois lados no grupo (§7.4), lei de reino (§8, `ramos.py lei insiste`), lição (`ramos.py licao`), classe que a rua dá com 4 nomes (`ramos.py dada`), §12: Marés +1, três barris, Orvália compra falta, a cidade comenta o nome.
- Encomenda modelo 'lado': linhas mínimas com # (variedade) em encomendas.py (_candidatos) e tabelas_encomendas.py (PEDE e MODELOS).

## [muda]
- Lei: avisa ao chegar (o desenho: um bloco antes); o ato dorme a partir do dia seguinte.
- Inimigo: resposta mais simples que a do desenho (lista acima); sem o que estragar, vira boca na praça.
- De Um: porta por luta (3 lutas ferido com a mesma pessoa inteira ao lado).
- folha_rasgada saiu de COM_MOTIVO (o dever de 28 dias abre sozinho, como a tela da rua diz).
- §7.5: voto "não recuar" + Porta é só aviso (não há verbo de estado para largar voto).
- Encomenda: texto "uma peça para quem <o que se vê>".

## O que ficou de fora
- Dadas arca, agouro, ferro_fala, resolve (sem fato contável).
- §12: peça de loja e influência na alma. §7.4: os encontros de combate entre dois lados. so_uma é do módulo de ofício.
- Lados não ligados por quem era dono (não meus): adro, altar, batida, chave_casa, flecha_so, molde_quebrado, molde_rua, sem_telhado. Pares fora: altar, chave, molde, presa. 29 de 37 ligados.
- A Força (Firmada +5 / remate +7) não foi medida por mim: minha parte não mexe em acerto, fora a dada "a Frente" (+2 coragem, fora de luta de força medida; sem simulação de 4000 lutas).

## Para dizer ao dono
- A classe da rua não pede lado e vale o que já foi feito: na cópia do save, o personagem ganha um nome da rua logo no primeiro dia.

## Provas (rodadas depois da pausa, 03:56 UTC, numa cópia do save)
- provas_ramos_mundo: 0 falhas, 24 s. Tem: listas, relógio dos deveres, respostas do inimigo, traição em todos os pares ligados, lei, discussão, lição, dadas (na luta também), encomenda, matriz comando x (casa, longe, estrada, masmorra, preso, luta aberta, morto), 40 dias sem prata e sem metal, dado igual sem lado, 240 ordens em 60 dias, sem recusa calada, estado.valida igual.
  Limite honesto: dada/lei/lição são provadas chamando a função; pelo `ramos.comando` passam na matriz e nas ordens sorteadas. O FEZ é forçado quando o que se prova é outra coisa (a conta é provada à parte).
- provas_ramos: 0 falhas (29 s). provas_ganchos: 114/114.
- provas_liga: FALHA 1 (não é meu arquivo): ramos_rua.py:581 `L.d(4)` não existe em luta.py — quebra "arrancar o feitiço" em luta.
- provas_ramos_rua: 2 FALHAS (não meu). O teste marca `preso` no afiançado, e ramos_rua só olha estado.preso_ou_sumido (cativo/some); preso comum não cobra a Fiança.
- provas_ramos_chao: 7 FALHAS (não meu): página inteira, motivo/dever da Raiz, Todo Leito (abre/fecha/gravação), luta que não fecha.
- provas_ramos_oficio: 5 FALHAS (não meu): calor (a que deu cala), calor (peça calada), dever do Calor, veste com pele de lobo, remendo.
  Os outros três podem ainda estar editando: rodar tudo de novo na juntada.

## Linhas a pedir
- ramos_rua.py: trocar `L.d(4)` por um dado que exista em luta (conferir o objeto de dados de S).
- ramos_rua.py (afiançado falhou): acrescentar `or (_g(E, r_).get('marca') or {}).get('preso')` à condição.

Regras: projeto/etapa_variedade/regras/10_lados_mundo.md (refeito). Nada foi escrito em mundo/; sem commit nem push.
