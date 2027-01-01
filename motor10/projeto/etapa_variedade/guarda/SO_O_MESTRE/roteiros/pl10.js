const fs=require('fs'),S=__dirname
let src=fs.readFileSync(S+'/area_10_do_zero.js','utf8').replace(/export const meta/,'const meta')
const F=Object.getPrototypeOf(async function(){}).constructor
const MAPA={'plano':'plano','programador 1':'prog_1','programador 2':'prog_2','testador':'teste','juiz de o código 1':'codigo_1','juiz de o jogo 1':'jogo_1'}
const agent=async(p,o)=>{const k=MAPA[o.label.replace('a10 ','')]; if(!k) return null; const f=k.startsWith('codigo')||k.startsWith('jogo')?`${S}/rel/a10_${k}.json`:`${S}/rel/a10_${k}.md`
 p+= o.schema?`\n\nCOMO DEVOLVER: grave em ${f} um JSON válido que siga exatamente este esquema: ${JSON.stringify(o.schema)} . Responda só com: a nota, quantos graves, e uma linha por grave.`: k==='plano'?'':`\n\nCOMO DEVOLVER: grave o relatório inteiro em ${f} e responda só com até 8 linhas.`
 p+=`\n\nLEIA também ${S}/LICOES.md (as lições das outras áreas e a regra do gasto; o gasto ali vale por cima da lista LEIA acima). Cumpra a ordem sem chamar outros agentes. No máximo 2 processos seus ao mesmo tempo.`
 fs.writeFileSync(`${S}/ped/a10_${k}.md`,p); console.log(k,o.model,p.length)
 return o.schema?{nota:9,problemas:[]}:`(leia ${f})`}
const parallel=async l=>{const r=[];for(const f of l)r.push(await f());return r}
new F('agent','parallel','log','phase',src)(agent,parallel,()=>{},()=>{})
