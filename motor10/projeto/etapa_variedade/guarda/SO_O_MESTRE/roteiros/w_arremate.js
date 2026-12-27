export const meta = {
  name: 'arremate-das-areas-juntas',
  description: 'Os detalhes que os juízes deixaram abertos em áreas já aprovadas: um conserta, outro confere',
  phases: [{ title: 'Arrematar' }, { title: 'Conferir' }],
}
const C = { type: 'object', required: ['nota', 'restam', 'resumo'], properties: { nota: { type: 'number' }, resumo: { type: 'string' }, restam: { type: 'array', items: { type: 'object', required: ['grave', 'onde', 'o_que', 'conserto'], properties: { grave: { type: 'boolean' }, onde: { type: 'string' }, o_que: { type: 'string' }, conserto: { type: 'string' } } } } } }
return await parallel(args.areas.map(a => async () => {
  const m = `${args.base}/c${String(a.n).padStart(2, '0')}/motor10`, v = `${m}/projeto/etapa_variedade`
  const regra = `Projeto: o Motor 10, um RPG em Python. A SUA CÓPIA é ${m} (worktree). Trabalhe SÓ nela; nunca em /home/user/ferir/motor10.
PROIBIDO: escrever em ${m}/mundo/ ; rodar turno.py, ato.py, viagem.py, fala.py ou outro comando do jogo sobre o save; abrir inteiros mundo/eventos.jsonl ou REGRAS.md; commit, push. Mundo de teste: gera.mundo(semente) + etapa_variedade.entra(E, frentes=(...)) em memória, ou pasta temporária em MOTOR10_MUNDO no scratchpad.
Leia ${v}/CONTRATO.md, o desenho ${v}/areas/${a.arq}.md, as regras escritas da área em ${v}/regras/ e as decisões ${v}/areas/00_DECISOES_SO_O_MESTRE.md.
Rascunhos numa pasta sua (c${a.n}) do scratchpad; nunca apague com curinga nem fora dela. A máquina está cheia: rode só as provas da área e as antigas que a mudança toca, as longas em segundo plano. Segredo do jogo só em arquivo SO_O_MESTRE ou em tabelas_segredo.py, nunca em texto que o jogador lê nem no relatório.`
  let ab = `${args.scratch}/abertos_${a.n}.json`, rel = '', c = null
  for (let i = 1; i <= 2; i++) {
    rel = await agent(`Você é o ARREMATADOR da área ${a.n}, já aprovada e junta. ${regra}\n${c ? `O conferente achou que restam: ${JSON.stringify(c.restam)}` : `Os detalhes que os juízes deixaram abertos estão em ${ab} (dois juízes, há repetidos).`} ${a.extra || ''}\nConserte cada um que for verdade, no menor código que resolve, com uma prova que falharia sem ele quando for regra do jogo; não afrouxe prova; não acrescente nada fora da lista. Atualize o texto das regras. Se a prova da área passa de 60 s de processador, enxugue-a sem perder o que mede. Devolva item por item: consertado, ou não procede e por quê.`, { label: `a${a.n} arremate ${i}`, phase: 'Arrematar', model: c && c.restam.some(x => x.grave) ? 'opus' : 'sonnet' })
    c = await agent(`Você é o CONFERENTE da área ${a.n}. ${regra}\nVocê NÃO conserta. A lista de detalhes: ${ab}. O relatório de quem consertou (para conferir, não acreditar):\n${rel}\nLeia o git diff da cópia, rode as provas da área e provoque você mesmo cada caso. Procure também estrago novo (jogo sem o marco que muda, texto quebrado, prata criada, regra que se contradiz). Dê a nota da área de 0 a 10 com rigor (8,5 é "joga-se hoje sem susto") e o que resta de verdade.`, { label: `a${a.n} conferente ${i}`, phase: 'Conferir', schema: C, model: 'opus' })
    if (!c || (c.nota >= 9 && !c.restam.some(x => x.grave)) || !c.restam.length) break
  }
  return { n: a.n, nota: c && c.nota, restam: c && c.restam, resumo: c && c.resumo, rel }
}))
