export const meta = {
  name: 'fechar-areas-da-variedade',
  description: 'Cada área: conserto do que os juízes deixaram aberto e dois juízes de novo, até a nota 8,5',
  phases: [{ title: 'Consertar' }, { title: 'Julgar' }],
}
const ARGS = {"base": "__SCRATCH__/wt", "scratch": "__SCRATCH__", "areas": [{"n": 7, "arq": "07_magia", "mapa": "02_magia.md e 01_luta.md", "extra": "As áreas 2, 3, 12 e 14 JÁ ESTÃO nesta cópia: ligue-se a elas e não mude as regras delas. Quem precisa de área que ainda não existe usa importação protegida.\nOUTRO CAMINHO OBRIGATÓRIO (decisão do integrador): três rodadas consertaram a força de voz-de-dentro e trovoada cena por cena, e a cada vez o excesso reapareceu numa cena que o autor não tinha medido. Não ajuste mais número para caber numa cena. (1) Primeiro monte a GRADE: um gerador de cenas para medir os 27 feitiços, cruzando nível 20 e 50; 1x1, 2x2, 3x3; inimigos de couro, malha, placa, mortos e misturados; mesma categoria e uma acima; começo perto e longe; e três mãos: o robô, a ordem escrita, e quem lança na primeira vez que a tela oferece. Passada larga e barata (poucas lutas por célula) para achar suspeitas, passada funda só nas suspeitas. (2) Depois conserte pela REGRA, de modo que o teto valha por construção em qualquer cena: quem ouve voz-de-dentro tem defesa (Firmeza, com desconto quando o motivo está certo; quem é de nível ou categoria acima só hesita um turno) e ela vale uma vez por luta; a trovoada tem um dano total que não cresce com o número de corpos (dado menor no segundo e no terceiro raio em QUALQUER corpo, ação perdida só no primeiro); o risco-de-sal é um só por vez, e o morto cruza pagando. O feitiço continua mudando a decisão de quem luta: não o esvazie, e no lado de baixo nenhum fique inútil na cena dele. Teto +20 pontos em toda a grade, em cada uma das três mãos (dentro de dois erros, com pelo menos 400 lutas nas células suspeitas). Vale igual na mão do inimigo contra o jogador. (3) A grade entra na prova: versão curta na prova comum (até 60 s de processador), a inteira no `fundo`, com a saída guardada.\nFeitiço que ninguém do lado do jogador sabe nem viu aparece como `uma palavra que você não conhece` até sair. ATENÇÃO: o último conserto foi interrompido no meio por uma pausa: comece lendo o git diff da cópia e rodando a prova da área; o que estiver pela metade, termine ou desfaça.", "jogo1": true, "dificil": true}]}
// args: { base: '/…/wt', areas: [{n, arq, partes:[..], provas:'…', extra:'…'}] }
const V = m => `${m}/projeto/etapa_variedade`
const NOTA = { type: 'object', required: ['nota', 'problemas', 'resumo'], properties: {
  nota: { type: 'number' }, resumo: { type: 'string' },
  problemas: { type: 'array', items: { type: 'object', required: ['grave', 'onde', 'o_que', 'conserto'], properties: { grave: { type: 'boolean' }, onde: { type: 'string' }, o_que: { type: 'string' }, conserto: { type: 'string' } } } } } }
const regra = m => `Projeto: o Motor 10, um RPG em Python. A SUA CÓPIA é ${m} (uma worktree só desta área). Trabalhe SÓ nela: nunca leia nem escreva código em /home/user/ferir/motor10.
PROIBIDO: escrever em ${m}/mundo/ ; rodar turno.py, ato.py, viagem.py, fala.py ou outro comando do jogo sobre o save; abrir inteiros mundo/eventos.jsonl ou REGRAS.md; commit, push, trocar de ramo. Mundo de teste: gera.mundo(semente) em memória + etapa_variedade.entra(E, frentes=(...)), ou pasta temporária em MOTOR10_MUNDO dentro do scratchpad.
LEIA: ${V(m)}/CONTRATO.md inteiro, ${V(m)}/areas/00_DECISOES_SO_O_MESTRE.md inteiro (as decisões do integrador valem por cima do desenho), ${V(m)}/PROGRAMAR.md, ${m}/ganchos.py, ${m}/tabelas_essencias.py, ${m}/essencias.py, e o mapa da área em ${V(m)}/mapas/.
A máquina tem 4 processadores divididos com outras equipes: a prova da área em até 60 s; teste antigo que passa de 2 minutos, em segundo plano, e só os que a área toca (a bateria inteira é do integrador). Nada de laço de espera.
Rascunhos e temporários só numa pasta sua, com o nome da área e da parte, dentro do scratchpad; nunca apague com curinga nem fora dela: a pasta é dividida com outras equipes.
Segredo do jogo só em arquivo com SO_O_MESTRE no nome ou no bloco da área em tabelas_segredo.py (você tem licença de copiar para lá a seção de código do NN_SO_O_MESTRE.md); nunca em comentário, em texto de evento que o jogador lê, nem no relatório.`
const uma = async a => {
  const m = `${ARGS.base}/a${String(a.n).padStart(2, '0')}/motor10`
  const des = `O DESENHO a cumprir: ${V(m)}/areas/${a.arq}.md (e ${V(m)}/areas/${a.arq.slice(0, 2)}_SO_O_MESTRE.md, se houver). Mapa: ${a.mapa}. Dono de quê: contrato §4, área ${a.n}. ${a.extra || ''}`
  const varre = `Antes de devolver, VARRA a área como o jogador a usaria, porque os defeitos graves desta área sempre escaparam da prova por cena em memória: (1) confira com symtable (ou pyflakes, se houver) que nenhum módulo da área chama nome que não existe; (2) monte um mundo em pasta temporária e sorteie centenas de comandos DE VERDADE (a função comando do módulo, com gravação e relógio), em todos os lugares/casos/quedas/missões, sozinho e acompanhado, com e sem preparo, deixando o tempo passar além do maior prazo que a área grava; nenhuma exceção, nenhum campo recusado, estado.valida vazio, prata constante, nada caro sem aviso num comando ANTERIOR. Ponha uma versão curta dessa varredura na prova da área (a prova inteira em até 60 s de processador).`
  let ab = `${ARGS.scratch}/abertos_${a.n}.json`, pr = null, rel = '', v = 0
  while (v < 3) {
    v++
    rel = await agent(`Você é o CONSERTADOR. ${regra(m)}\n${des}\n${pr ? `Dois juízes acharam estes problemas:\n${JSON.stringify(pr, null, 1)}` : `Os problemas que dois juízes deixaram abertos estão em ${ab} (há repetidos entre os dois).`}\nConfira cada um, conserte pela RAIZ todos os que forem verdade (os graves primeiro; ache os irmãos do mesmo defeito no resto da área), sem afrouxar prova e sem deixar coisa pela metade; não acrescente nada novo. O que não for verdade, diga por quê, com a evidência. ${varre}\nRode a prova da área e as antigas tocadas; ponha as regras escritas em dia. Devolva problema por problema: consertado, ou não procede. Se um destes problemas já foi consertado antes e voltou, NÃO repita o mesmo remédio: tente outro caminho, e escreva na devolução uma linha começada por OUTRO CAMINHO: dizendo o que mudou.`, { label: `a${a.n} conserto ${v}`, phase: 'Consertar', model: (a.dificil && v === 1) || (v > 1 && pr && pr.some(x => x.grave)) ? 'opus' : 'sonnet' }) || 'o consertador não voltou'
    const js = []   // um juiz por vez: se o primeiro reprova, o segundo não gasta; para passar, os DOIS dão 8,5
    const duas = [
      ['o código', 'Leia o git diff da cópia (e os arquivos novos). Tente QUEBRAR pelo comando de verdade num mundo em pasta temporária: rode a prova da área e as antigas que ela toca; escreva testes seus; deixe o tempo passar além dos prazos; procure nome que não existe, dado a mais em fluxo antigo, mundo sem o marco que muda, luta sem var que muda, chance dita diferente da rolada, prata criada, campo recusado pelo gravador, gancho que nunca dispara, lentidão na virada, prova que passa sem medir.'],
      ['o jogo', 'Compare com o desenho e com as DECISÕES do jogador no DESENHO.md. Jogue a área pelo comando de verdade num mundo em pasta temporária. Cada coisa muda uma decisão? O defeito e a resposta acontecem (provoque-os)? O mundo usa também? A força está no teto do contrato §3? O texto na tela é português simples, sem segredo, com "?" no que não se sabe?'],
    ]
    for (const [k, t] of a.jogo1 ? duas.reverse() : duas) {
      const r = await agent(`Você é JUIZ independente de ${k}. ${regra(m)}\n${des}\nVocê NÃO conserta nada: só julga, com prova na mão (rode, não suponha). ${t}
Nota de 0 a 10 com rigor: 8,5 é "o jogador pode jogar isto hoje sem susto". Qualquer problema grave põe a nota abaixo de 8,5. Os problemas já apontados (confira se sumiram mesmo): ${pr ? JSON.stringify(pr) : ab}\nO relatório de quem consertou, para conferir e não para acreditar:\n${rel}`, { label: `a${a.n} juiz de ${k} ${v}`, phase: 'Julgar', schema: NOTA, model: 'opus' })
      if (r) js.push(r)
      if (r && (r.nota < 8.5 || r.problemas.some(x => x.grave))) break
    }
    if (!js.length) continue
    const nota = Math.min(...js.map(x => x.nota)); pr = js.flatMap(x => x.problemas)
    a.nota = js.length < 2 ? Math.min(nota, 8.4) : nota
    log(`área ${a.n}: rodada ${v}, nota ${a.nota} (${pr.filter(x => x.grave).length} graves de ${pr.length})`)
    if (a.nota >= 8.5 && !pr.some(x => x.grave)) break
  }
  return { n: a.n, nota: a.nota, rodadas: v, abertos: pr, rel }
}
return await parallel(ARGS.areas.map(a => () => uma(a)))
