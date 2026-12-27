export const meta = {
  name: 'programar-areas-da-variedade',
  description: 'Cada área: programadores na própria cópia, dois juízes independentes e conserto até a nota 8,5',
  phases: [{ title: 'Planejar', model: 'opus' }, { title: 'Programar', model: 'sonnet' }, { title: 'Julgar', model: 'opus' }, { title: 'Consertar' }],
}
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
  const m = `${args.base}/a${String(a.n).padStart(2, '0')}/motor10`
  const des = `O DESENHO a cumprir: ${V(m)}/areas/${a.arq}.md (e ${V(m)}/areas/${a.arq.slice(0, 2)}_SO_O_MESTRE.md, se houver). Mapa: ${a.mapa}. Dono de quê: contrato §4, área ${a.n}. ${a.extra || ''}`
  const n = a.partes.length
  // quem faz o quê (pedido do jogador): opus planeja, julga e resolve o difícil; sonnet programa o que está planejado. O modelo vai dito em cada agente.
  const plano = `${args.scratch}/plano_${a.n}.md`
  await agent(`Você é o PLANEJADOR da área ${a.n}. ${regra(m)}\n${des}\nVocê NÃO programa. As partes, uma por programador: ${a.partes.map((p, i) => `(${i + 1}) ${p}`).join(' | ')}. Leia o desenho, as decisões, o contrato e o código que a área toca, e escreva em ${plano} o plano que um programador competente, mas que não conhece o projeto, segue sem ter de adivinhar. Para cada parte: os arquivos e as funções com a assinatura; onde encaixa (arquivo:linha e o ponto de ganchos que usa); os campos que grava, com dono e prazo; os números e de onde saem; as contas difíceis já resolvidas, com o trecho de código pronto quando errar for fácil; as armadilhas que já derrubaram outras áreas (dado a mais em fluxo antigo, tela que muda a luta, comando que só falha no mundo gravado, campo recusado, assinatura de função de outra área, estado que pede nome de gente, medida velha); a ordem de fazer; e a lista de provas, cada uma com o que tem de falhar sem o código. Diga também o que cada parte espera da outra. Curto e exato: nada de repetir o desenho. Devolva só o caminho e as dúvidas que ficaram.`, { label: `a${a.n} plano`, phase: 'Planejar', model: 'opus' })
  const feitos = await parallel(a.partes.map((p, i) => () => agent(`Você é PROGRAMADOR. ${regra(m)}\n${des}
O PLANO a seguir, lido inteiro antes de escrever: ${plano}. Onde o plano e o código não baterem, vale o código; diga no fim onde foi.
A SUA PARTE (${i + 1} de ${n}): ${p}.${n > 1 ? ` Os outros programadores desta área estão na MESMA cópia agora, com: ${a.partes.filter((_, j) => j !== i).join(' | ')}. Cada um só edita os arquivos da parte dele; o que precisar do outro, chame pelo nome combinado no desenho e no contrato, e confira no fim que existe.` : ''}
Entregue o CONTRATO §9 inteiro para a sua parte: código que funciona, o defeito e a resposta no código, o mundo usando também, o caderno e o "?", a prova (medida de força com luta.duelos(..., var=True) onde houver luta), e o texto das regras em ${V(m)}/regras/. Se um item do desenho não couber bem feito, tire-o inteiro e diga. Se faltar um ponto no quadro, acrescente em ganchos.PONTOS e chame em uma linha "# (variedade)".
Devolva: arquivos, o que ficou de fora, provas rodadas com o resultado real, o que o integrador precisa saber.`, { label: `a${a.n} programador ${i + 1}`, phase: 'Programar', model: 'sonnet' })))
  let rel = feitos.map((x, i) => `### parte ${i + 1}\n${x || 'NÃO VOLTOU: a parte pode estar incompleta'}`).join('\n')
  const teste = await agent(`Você é o TESTADOR da área ${a.n}, e conserta o que achar. ${regra(m)}\n${des}\nOs programadores devolveram isto (confira, não acredite):\n${rel}\nAntes de os juízes verem a área, jogue-a pelo comando de verdade num mundo em pasta temporária e cace os defeitos que reprovaram as outras áreas, um por um: (1) todo ato longo termina com o corpo comum, pelo ato.passa de verdade; nenhuma prova troca relógio, corpo ou ato.passa por função de mentira; (2) a prova de equilíbrio conta TODO custo que o código cobra; (3) força medida em GRADE (níveis 20/50/100/200, 1x1, 2x2, 3x3, couro/malha/placa, robô e ordem escrita dada na primeira vez que a tela oferece), não só na cena do autor, com o boneco tendo força para o que veste; (4) o que já estava aberto ou em curso no mundo ANTES de a etapa entrar não trava; (5) nada multiplica valor ou preço sem custo; (6) toda promessa da tela acontece e todo custo dito é cobrado, um a um; (7) a tela não oferece o que o jogo recusa; (8) a chance dita antes é a que rola; (9) o nome do que o jogador não conhece não aparece em tela nenhuma, nem na recusa; (10) olhar a tela não muda a luta; (11) toda perda diz o que levou e quanto; (12) nenhuma opção domina as outras, nenhuma cena se repete com a mesma pessoa e o mesmo texto; (13) sem o marco, tudo igual, dado por dado; (14) gênero e pronome só pela ficha.\nConserte pela raiz o que achar, procure os irmãos de cada defeito, e deixe na prova da área um caso para cada um. Não acrescente nada novo. Rode a prova da área e as antigas tocadas. Devolva: item por item da lista, o que rodou, o que achou, o que consertou e o que ficou.`, { label: `a${a.n} testador`, phase: 'Programar', model: 'sonnet' })
  if (teste) rel += `\n### testador\n${teste}`
  const hist = []; let v = 0
  while (v < 3) {
    const js = []   // um juiz por vez: se o primeiro reprova, o segundo não gasta; para passar, os DOIS dão 8,5
    for (const [k, t] of [
      ['o código', 'Leia o git diff da cópia (e os arquivos novos). Tente QUEBRAR: rode a prova da área e as antigas que ela toca; escreva testes seus; procure dado a mais em fluxo antigo, mundo sem o marco que muda, luta sem var que muda, chance dita diferente da rolada, prata criada, KeyError em save velho, gancho que nunca dispara, campo recusado pelo gravador, lentidão na virada, prova que passa sem medir.'],
      ['o jogo', 'Compare item por item com o desenho e com as DECISÕES do jogador no DESENHO.md. Cada coisa muda uma decisão? O defeito e a resposta acontecem de verdade no código (provoque-os)? O mundo usa também? A força está no teto do contrato §3 (meça)? O texto na tela é português simples, sem segredo, com "?" no que não se sabe? Há item que só dá número, ou dois iguais com nome diferente?'],
    ]) {
      const r = await agent(`Você é JUIZ independente de ${k}. ${regra(m)}\n${des}\nVocê NÃO conserta nada: só julga, com prova na mão (rode, não suponha). ${t}
Nota de 0 a 10 com rigor: 8,5 é "o jogador pode jogar isto hoje sem susto". Qualquer problema grave põe a nota abaixo de 8,5.${hist.length ? ` Rodada ${v + 1}. Os problemas já apontados (confira se sumiram mesmo): ${JSON.stringify(hist[hist.length - 1])}` : ''}\nO relatório de quem fez, para conferir e não para acreditar:\n${rel}`, { label: `a${a.n} juiz de ${k} ${v + 1}`, phase: 'Julgar', schema: NOTA, model: 'opus' })
      if (r) js.push(r)
      if (r && (r.nota < 8.5 || r.problemas.some(x => x.grave))) break
    }
    v++
    if (!js.length) { hist.push([{ o_que: 'nenhum juiz voltou' }]); continue }
    const nota = Math.min(...js.map(x => x.nota)); const pr = js.flatMap(x => x.problemas)
    hist.push(pr); a.nota = js.length < 2 ? Math.min(nota, 8.4) : nota
    log(`área ${a.n}: rodada ${v}, nota ${a.nota} (${pr.filter(x => x.grave).length} graves de ${pr.length})`)
    if (a.nota >= 8.5 && !pr.some(x => x.grave)) break
    if (v >= 3) break
    rel = await agent(`Você é o CONSERTADOR. ${regra(m)}\n${des}\nOs juízes acharam estes problemas:\n${JSON.stringify(pr, null, 1)}\nConfira cada um, conserte todos os que forem verdade (os graves primeiro), sem afrouxar prova e sem deixar coisa pela metade; o que não for verdade, diga por quê, com a evidência. Rode a prova da área e as antigas tocadas. Devolva problema por problema: consertado, ou não procede. Se um destes problemas já foi consertado antes e voltou, NÃO repita o mesmo remédio: tente outro caminho, e escreva na devolução uma linha começada por OUTRO CAMINHO: dizendo o que mudou.`, { label: `a${a.n} conserto ${v}`, phase: 'Consertar', model: v > 1 && pr.some(x => x.grave) ? 'opus' : 'sonnet' }) || 'o consertador não voltou'
  }
  return { n: a.n, nota: a.nota, rodadas: v, abertos: hist[hist.length - 1], rel }
}
return await parallel(args.areas.map(a => () => uma(a)))
