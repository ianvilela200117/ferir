// node gen.js area_06.js FASE VOLTA -> escreve o pedido em ped/ ; FASE: conserto | jogo | codigo   (arremate: conserto | conferente)
const fs=require('fs'),S=__dirname,[,,arq,fase,vs]=process.argv,v=+vs
let src=fs.readFileSync(`${S}/${arq}`,'utf8').replace(/export const meta/,'const meta').replace('v < 3','v < 9').replace('i <= 2','i <= 9')
const AR=/arremate/.test(arq)
const id=(AR?'c':'a')+arq.match(/\d+/)[0]
const jf=(k,i)=>`${S}/rel/${id}_${k}_${i}.json`, rf=i=>`${S}/rel/${id}_conserto_${i}.md`
const le=f=>fs.existsSync(f)?JSON.parse(fs.readFileSync(f,'utf8')):null
let cont=0,pedido=null
const quer=(l)=>{ if(/conserto|arremate/.test(l))return'conserto'; if(/juiz de o jogo/.test(l))return'jogo'; if(/juiz de o código/.test(l))return'codigo'; return'conferente'}
const agent=async(p,o)=>{ const k=quer(o.label),i=+o.label.match(/(\d+)$/)[1]
  if(k===fase&&i===v){ pedido={p,o}; throw 'ACHEI' }
  if(k==='conserto') return `(leia o arquivo ${rf(i)})`
  return le(jf(k,i)) }
const parallel=async fs_=>{for(const f of fs_) await f()}
const F=Object.getPrototypeOf(async function(){}).constructor
new F('agent','parallel','log','phase',src)(agent,parallel,()=>{},()=>{}).catch(e=>{ if(e!=='ACHEI') throw e }).then(()=>{
  if(!pedido){console.log('NADA A PEDIR (a área fechou, ou falta arquivo)');return}
  let t=pedido.p
  if(fase==='conserto') t+=`\n\nCOMO DEVOLVER: grave o relatório inteiro em ${rf(v)} e responda só com até 8 linhas (o que ficou por fazer, se houver, e o resultado das provas).`
  else t+=`\n\nCOMO DEVOLVER: grave em ${jf(fase,v)} um JSON válido que siga exatamente este esquema: ${JSON.stringify(pedido.o.schema)} . Confira com python3 -m json.tool. Responda só com: a nota, quantos graves, e uma linha por grave.`
  t+=`\n\nLEIA também ${S}/LICOES.md (as lições das outras áreas e a regra do gasto; o gasto ali vale por cima da lista LEIA acima).`+(fase!=='conserto'&&v>1?`\nVOLTA ${v}: a área já foi julgada inteira. Concentre-se em (1) os problemas anteriores, (2) tudo o que mudou desde então, (3) o que a volta anterior disse não ter visto, (4) uma amostra nova sua do resto. A nota é da área inteira, com o mesmo rigor.`:'');
  const n=`${S}/ped/${id}_${fase}_${v}.md`; fs.writeFileSync(n,t); console.log(n,pedido.o.model,t.length) })
