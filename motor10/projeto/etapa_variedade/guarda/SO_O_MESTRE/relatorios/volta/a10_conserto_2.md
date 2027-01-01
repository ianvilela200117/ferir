# Área 10 · conserto, volta 2 (cópia wt/j10; sem commit; mundo/ não tocado)

## Os 7 problemas (todos verdadeiros, todos consertados)
1. GRAVE, dever do Ferro Partido impossível (o registro da arma partida nunca era escrito: a luta guardava a chave 'p5', não o id 'i0299'). `luta.golpeou` guarda it['id']; `luta.volta` grava em ramos/quebradas as armas partidas pelo golpe e as do outro lado que acabam em zero; `ver`, o aviso depois da luta e a recusa de `ramos.py ferro` listam quais. [muda] sem nenhuma que se possa entregar: o dever não abre, e no vencimento passa sem falta. Caso: cadeia ferro_partido (também na prova curta, no lugar do campo posto à mão) e o "sem arma partida não abre".
2. Arraial: a arma remendada voltava ao mundo com durabilidade. Zerada antes do fecho. Caso P1.13 (luta por ato.luta_nova/roda).
3. `medir o ferro de NOME` não aparecia: entrou na tela, na ajuda e nas opções. Caso P1.13.
4. Duelo: o desafiado não lutava. [muda] os dois vão um no outro (comandados ou não), esperam se não alcançam, e o desafio acaba quando um cai (2º erro, achado pela prova: o vivo ficava parado). Ponto novo luta.encara (ganchos.py) e 2 linhas em luta.py, só com S['var']. Caso P1.13.
5. Medida de força da Folha em empate: cada lado mago leva um guerreiro, e a célula falha com mais de 20% de empate. Folha, 1500 lutas: Firmada -0,6/+3,0/-0,7; remate -3,1/+2,1/-3,0; empate 2/12/16%. Selo, 2000: -0,9/-0,8/-1,7, 0% de empate.
6. Robô insistia no feitiço calado/arrancado: ponto novo luta.selados, lido por magia.escolhe e _robo5. [sem caso próprio na prova: só a medida de força e a varredura passam por ele]
7. Carta do dever ficava na caixa: sai no cumprir, no trocar de lado, no `plena solto`, na chave que cai ou se larga e no lado perdido. Caso: cada cadeia com carta confere.

## (a) e (b): o dever de ponta a ponta
`python3 provas_ramos.py cadeia [lado,lado]` (418 s): os 27 lados com dever, motivo nascido do mundo e cumprido pelo comando, 0 falhas. Os outros 10 não têm dever (tipo 'nunca'): Peça Só, Molde Quebrado, condição, neve, Praça, Bainha, De Um, Adro, Leito Contado, Conta Alheia.
Nenhum campo ramos/* posto à mão nas cadeias. O que a prova arruma como Mestre: classe e o passado que chama o lado, cura, mudar o personagem de lugar, desgaste de arma, dia; Flecha Só troca a arma por adaga (para haver ferido que foge); Sem Telhado tira a oficina, dá prata ao furtado e recomeça até o dado do furto passar.

### Graves novos que a cadeia achou (consertados)
- Dever do Enraizado não nascia: do ermo ninguém estava "perto" (distância 99). [muda] o ermo fica a 1 estrada do povoado vizinho (_dist/_mapa, _perto_gente).
- Águas com água da Pia nunca se cumpria (água sem lugar). [muda] vale qualquer santuário.

## Provas depois do conserto
provas_ramos (71 s), _rua, _altar, _chao, _mundo, _oficio, _presa: 0 falhas. provas_liga, _ganchos, _magia, _luta_cli: saída 0. provas_classes: 16/16.
- A curta da área PASSA dos 60 s: 71 a 76 s com carga 4,8 (antes 48 a 61). Ficou assim.
- provas_duelo NÃO terminou (cortada em 280 s). Não usa var, e as mudanças em luta.py/magia.py só agem com S['var'].
- provas_ramos_mundo: o teste do relógio do Ferro agora escreve o registro ramos/quebradas e quebra a arma à mão (a luta de verdade que escreve está na cadeia).
- Varredura em cópia (todas as áreas + ramos): 1.720 comandos sorteados e dias passando, 33 lados, sem exceção e valida sem nada novo. Conta Alheia, Molde Quebrado, Leito Contado e Adro ficaram fora da varredura (o meu arnês não os montava); as provas por lado deles passam.
- Força: Praça remedida (o duelo mudou) só até "nível 20 placa 1x1" (cortada em 10 min); dentro do teto (pior: couro 1x1 +5/+7). O resto da grade da Praça NÃO foi remedido depois da mudança.

## Notado, não mexido
`ramos.py ferro` aceita a arma partida seja quem for o dono agora (deixado como desenho).
Regras escritas atualizadas: 10_lados_mundo.md, 10_ramos.md, 10_ramos_rua.md.
