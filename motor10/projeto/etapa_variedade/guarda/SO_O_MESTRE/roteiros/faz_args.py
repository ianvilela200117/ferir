"""python3 faz_args.py 1,2,3 > args_A1.json : os argumentos do w_prog para um grupo de áreas."""
import json, sys
B = '__SCRATCH__/wt'
cr = json.load(open('__SCRATCH__/critico.json'))[1]
A = {
 1: dict(arq='01_materiais', mapa='04_materia.md', partes=[
   'materiais.py e tabelas_materiais.py: as listas (§3, §4, §5), as regras gerais e o trato (§2), a matéria dentro da peça, o saber e a prova do desconhecido (§7, com o segundo poder), a tela e os comandos (§10), provas_materiais.py',
   'materiais_mundo.py (importado e chamado por materiais.py, com a tabela própria em tabelas_materiais_mundo.py): achar, tirar e a ferramenta que fala (§2.2, §2.3), o casamento, o cadinho e as 14 ligas (§6), obter sem cavar e a cobiça (§8), o que o mundo faz (§9), a entrada (§13), e as provas disso em provas_materiais_mundo.py']),
 2: dict(arq='02_efeitos', mapa='01_luta.md e 04_materia.md', partes=[
   'reacoes.py e tabelas_efeitos_var.py: os 24 efeitos (§2) e as combinações (§6), com o que a peça mostra (§7), as linhas de luta.py e caca.acaso que as decisões deram à área 2, provas_reacoes.py',
   'estados_var.py (importado e chamado por reacoes.py; os dicts dos estados e reações em tabelas_estados_var.py): os 12 estados, as 18 reações e as quatro ordens (§5), e as provas em provas_estados_var.py',
   'marcas_var.py (importado e chamado por reacoes.py; dicts em tabelas_marcas_var.py): a marca de cada categoria (§3: lembrança, nome, decreto, presença), o sorteio que a matéria puxa (§4), o mundo usando igual (§9), a entrada (§12), e as provas em provas_marcas_var.py']),
 3: dict(arq='03_monstros', mapa='01_luta.md, 03_oficio.md e 07_mundo.md', partes=[
   'feras.py e tabelas_feras.py: a quebra (§2.1), as 33 de hoje e os dragões (§2.2), as 14 espécies novas (§2.3), como se descobre (§3), os pontos do mundo delas (§4), provas_feras.py',
   'chefes.py e tabelas_chefes.py (importado e chamado por feras.py): as partes e o jeito de matar (§2.4), os 14 chefes, o que deixam e os conjuntos (§2.5, §2.6), os quatro fins (§2.7), a entrada (§7), provas_chefes.py',
   'nucleos.py e tabelas_nucleos.py: as leis do núcleo (§2.8), os 22 (§2.9), os cinco destinos (§2.10), nucleos.desperta_ef já com a assinatura do desenho, provas_nucleos.py']),
 12: dict(arq='12_reinos', mapa='07_mundo.md e 05_estado.md', partes=[
   'reinos.py e tabelas_reinos.py: os registros, as cidades, as casas e a gente de peso (§2 a §5), a história e o descobrir (§16, §17), os comandos (§18), a entrada (§21), provas_reinos.py; e a ordem do §23 para as quatro fatias',
   'reinos_leis.py e tabelas_reinos_leis.py (importado e chamado por reinos.py): as leis e a lei da vez (§6), o tom, o cordão, a letra de obra e as moedas (§7), Grundar (§8) e Marés (§9), provas_reinos_leis.py',
   'reinos_mesa.py e tabelas_reinos_mesa.py (importado e chamado por reinos.py): a mesa dos cinco e a semana (§10), Belogar no meio (§11), a guerra e a arma dele nela (§12), provas_reinos_mesa.py',
   'reinos_vida.py e tabelas_reinos_vida.py (importado e chamado por reinos.py): o que se pode virar (§13), as pontes e a cidade que acorda (§14), a matéria própria (§15), as ligações (§19), provas_reinos_vida.py']),
 14: dict(arq='14_gente', mapa='08_gente.md', partes=[
   'alma.py e tabelas_alma.py: as listas da alma (§2), a forma e a regra que casa (§3), a tela e os comandos (§7), a entrada e o batismo dos que já existem (§10), provas_alma.py',
   'lacos_var.py e tabelas_lacos_var.py (importado e chamado por alma.py): os laços (§4: farpa, favor, traição com sinais, volta do inimigo), o mundo usando também (§5), CORTE_IDADE de 16 para 20, provas_lacos_var.py',
   'boca.py e tabelas_boca.py (importado e chamado por alma.py): a notícia que muda de boca (§6) e as linhas marcadas em noticias.py e gente.py, provas_boca.py']),
 13: dict(arq='13_lugares', mapa='07_mundo.md e 03_oficio.md', partes=[
   'terras.py e tabelas_terras.py: a lei do aviso (§2), os 18 lugares (§3), o Mar Aberto (§4), como se descobre (§11), os comandos, a entrada (§15), a prata e o custo por dia, provas_terras.py; é o módulo principal, chama os outros dois',
   'terras_veios.py e tabelas_terras_veios.py (importado e chamado por terras.py): os veios da matéria alta (§5), o soterrado (§6), mandar alguém no lugar (§9), os achados de estrada (§10), provas_terras_veios.py',
   'terras_passado.py e tabelas_terras_passado.py (importado e chamado por terras.py): as oito masmorras com passado (§7: marcas, concluir, bocas, fins, o risco na parede), a folha que o jogador desenha (§8), as leituras de `entrada` em masmorra.py que passam a estado.boca, provas_terras_passado.py']),
 15: dict(arq='15_tramas', mapa='08_gente.md e 07_mundo.md', partes=[
   'tramas.py e tabelas_tramas.py: as missões (§2: fins, motivos, contas, complicações, cenas pedidas), o pedido repetido (§3), as linhas em missoes.py, caixa.py e classe.py, a tela e os comandos (§8, §9.3), a entrada (§13), provas_tramas.py; é o módulo principal e chama os outros dois. O motivo erva_em_dobro NÃO entra em lugar nenhum: no lugar dele vai herda_a_briga, como mandam as decisões do integrador',
   'quedas.py e tabelas_quedas.py (importado e chamado por tramas.py): CAIR SEM MORRER (§7 inteiro: o cativo, a cela, a dívida em Belogar, a sequela e o arrimo, sem oficina, o degredo), provas_quedas.py',
   'casos.py e tabelas_casos.py (importado e chamado por tramas.py): os casos (§4), a marca do mestre (§5), quem paga (§6), o caso na diretor.pauta, provas_casos.py']),
 4: dict(arq='04_oficios', mapa='03_oficio.md e 04_materia.md', partes=[
   'forja_alta.py e tabelas_forja_alta.py: A OBRA QUE PERGUNTA (§3 inteiro: as duas portas, a obra que para, os apuros, assentar o núcleo, as falhas, a peça de nome), as peças altas que mudam de rumo (§5), as mudanças em oficio.py (§9), a tela e os comandos (§7), a entrada (§12), provas_forja_alta.py; é o módulo principal e chama os outros dois',
   'forja_saga.py e tabelas_forja_saga.py (importado e chamado por forja_alta.py): A SAGA DA MÍTICA (§4 inteiro: portas, saberes, preços, palavras, fogos, lugares, a obra, o que nasce, desfazer, o mundo percebe), provas_forja_saga.py; usa chefes.fogo e nucleos_mundo.dado_ef (regras/03_INTEGRADOR.md)',
   'forja_outros.py e tabelas_forja_outros.py (importado e chamado por forja_alta.py): OS OUTROS OFÍCIOS (§6 inteiro) e o mundo com as mesmas mãos (§8), provas_forja_outros.py']),
 5: dict(arq='05_armas', mapa='01_luta.md e 03_oficio.md', partes=[
   'armas_var.py e tabelas_armas_var.py: as regras gerais e as quatro ordens (§2), os 12 jeitos (§3), os 8 tipos finos (§4), a tela, as páginas, os comandos (§7), a entrada (§12), provas_armas_var.py; é o módulo principal e chama os outros dois',
   'armas_olho.py e tabelas_armas_olho.py (importado e chamado por armas_var.py): o que o inimigo faz ao reconhecer a arma e a arma com nome (§5), a assinatura na ferida (§7.2), a decisão do robô com cada jeito, provas_armas_olho.py',
   'armas_ess.py e tabelas_armas_ess.py (importado e chamado por armas_var.py): as 24 essências na arma (§6), jeito com essência (§8), a soma do corpo, provas_armas_ess.py']),
 6: dict(arq='06_equipamentos', mapa='01_luta.md, 03_oficio.md e 08_gente.md', partes=[
   'vestes.py e tabelas_vestes.py: as leis (§2), a veste (§3.1), a tela, como se descobre (§4), onde entra no código (§5), a entrada (§8), provas_vestes.py; é o módulo principal e chama os outros dois',
   'vestes_foco.py e tabelas_vestes_foco.py (importado e chamado por vestes.py): o foco (§3.2, §3.3), a ferramenta (§3.4), o que deixa atravessar (§3.8), provas_vestes_foco.py',
   'vestes_coro.py e tabelas_vestes_coro.py (importado e chamado por vestes.py): o coro e os 24 coros (§3.5, §3.6), as dez vestes (§3.7), os sete conjuntos de gente (§3.9), o que a roupa diz (§3.10), provas_vestes_coro.py']),
 7: dict(arq='07_magia', mapa='02_magia.md e 01_luta.md', partes=[
   'elementos.py e tabelas_elementos.py: a conta do elemento (§2), o chão (§3), o céu (§4), os lugares que puxam (§5), a porta é uma balança (§10), como se descobre (§12), a entrada (§16), provas_elementos.py; é o módulo principal e chama o outro',
   'elementos_var.py e tabelas_elementos_var.py (importado e chamado por elementos.py): cortar a palavra (§6), os 27 feitiços (§7), o preço da magia forte (§8), o que se forja (§9), o segundo uso do truque (§11), os feitiços na mão do inimigo e do robô, provas_elementos_var.py']),
 8: dict(arq='08_ativas', mapa='06_habilidades.md e 01_luta.md', partes=[
   'ativas.py e tabelas_ativas.py: as regras gerais (§2), LUTAR (§3), o registro das habilidades, as portas e o "?" (§8), criar a sua (§9), a tela e os comandos, a entrada (§14), o robô usando (§10), provas_ativas.py; é o módulo principal e chama o outro',
   'ativas_mundo.py e tabelas_ativas_mundo.py (importado e chamado por ativas.py): FORJAR (§4), COLETAR, VIAJAR e FALAR (§5), as deixas (§6), o que se encadeia, briga e fecha (§7), o mundo usando (§10), provas_ativas_mundo.py']),
 9: dict(arq='09_passivas', mapa='06_habilidades.md e 08_gente.md', partes=[
   'passivas.py e tabelas_passivas.py: as regras gerais (§2), as 14 que mudam uma regra (§3), as 12 que a vida faz (§4), a vaga própria (§6), a tela (§7), a entrada (§12), provas_passivas.py; é o módulo principal e chama o outro',
   'passivas_renda.py e tabelas_passivas_renda.py (importado e chamado por passivas.py): os 10 combinados (§5 inteiro: portas, semana, braços dados, FICA, VEM, ACHADO, QUEBRA, mexer na alça dos outros), o mundo com a mesma coisa (§9), provas_passivas_renda.py']),
 10: dict(arq='10_classes', mapa='06_habilidades.md', partes=[
   'ramos.py e tabelas_ramos.py: as regras de todos (§2), quem recebe qual pergunta (§3), os 37 lados (§4), as listas do ferreiro (§6), a tela (§11), a entrada (§16), provas_ramos.py; é o módulo principal e chama o outro',
   'ramos_mundo.py e tabelas_ramos_mundo.py (importado e chamado por ramos.py): o que já foi feito (§5), o dever e o inimigo (§7), perder (§8), trair (§9), a classe que a rua dá (§10), o mundo com a mesma coisa (§12), provas_ramos_mundo.py']),
 11: dict(arq='11_luta', mapa='01_luta.md e 07_mundo.md', partes=[
   'cena.py e tabelas_cena.py: as seis leis (§2), o cenário (§3 inteiro), o objetivo que não é matar (§9), a tela e os comandos (§10, §11), a entrada (§14), provas_cena.py; é o módulo principal da cena',
   'indole.py e tabelas_indole.py: a índole (§5), o motivo e o plano (§6), quem volta (§8), provas_indole.py. E o rival que aprende o jeito de lutar, adiado da área 14. Conserte também, só com o marco se for regra, as falhas antigas CE8 (provas_ceu.py) e LE5, LE8, LE14 (provas_leitura.py): estas já falham na partida',
   'cena_fala.py e tabelas_cena_fala.py (importado e chamado por cena.py): falar no meio da luta (§4), poupar, prender e render, os vivos, a lei do lugar, a palavra (§7), provas_cena_fala.py']),
 16: dict(arq='16_oficina', mapa='03_oficio.md, 08_gente.md e 05_estado.md', partes=[
   'oficina_viva.py e tabelas_oficina_viva.py: o que se grava e o ritmo (§3), A CASA DO FERRO: níveis, cantos, gente, visitas, a loja (§10 a §14), os comandos e a tela (§19, §20), a entrada (§23), provas_oficina_viva.py; é o módulo principal e chama os outros dois',
   'marca_viva.py e tabelas_marca_viva.py (importado e chamado por oficina_viva.py): A MARCA: o sinal, o que a cidade diz, a falsa, o quebrador, as 14 voltas, as 14 encomendas (§4 a §9), provas_marca_viva.py',
   'legado.py e tabelas_legado.py (importado e chamado por oficina_viva.py): os aprendizes (§15), a escola e a obra pública (§16), a economia (§17), o legado (§18), provas_legado.py']),
}
JA = sys.argv[2] if len(sys.argv) > 2 else ''
EXTRA = (f'As áreas {JA} JÁ ESTÃO nesta cópia: ligue-se a elas de verdade e não mude as regras delas. ' if JA else '') + 'Antes de devolver, VARRA a sua parte como o jogador a usaria (os defeitos graves das outras áreas sempre escaparam da prova em memória): confira que nenhum nome chamado não existe; num mundo em pasta temporária, centenas de comandos DE VERDADE sorteados, com gravação e relógio, com o tempo passando além do maior prazo que grava, sem exceção, sem campo recusado, com estado.valida vazio; todo verbo que a tela manda digitar existe; toda recusa e todo erro calam o que o jogador não sabe. Os módulos que não são o principal da área não entram em MODULOS: o principal os importa e chama. Quem precisa de outra área que ainda não existe usa importação protegida e a coisa fica calada até ela chegar. Dois módulos da mesma área nunca penduram a mesma resposta no mesmo ponto. O que o crítico mandou medir primeiro (entra na prova): '
ns = [int(x) for x in sys.argv[1].split(',')]
print(json.dumps(dict(base=B, scratch=B.rsplit('/', 1)[0], areas=[dict(n=n, **A[n], extra=EXTRA + ' | '.join(cr[str(n)]['primeiro_medir'])) for n in ns]), ensure_ascii=False))
