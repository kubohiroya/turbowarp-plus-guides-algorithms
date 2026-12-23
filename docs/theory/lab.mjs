import {stairs,parity,inspect} from './model.mjs'
const get = id => document.getElementById(id)
function lab(id,run) {
  const section = get(id), output = section.querySelector('output')
  section.querySelector('button').onclick = () => {
    try { output.textContent = run() }
    catch (error) { output.textContent = error.message }
  }
  section.oninput = () => { output.textContent = '予想してから実行しよう。' }
}
for (let n=0; n<=16; n++) get('n').add(new Option(n,n,false,n===8))
lab('stairs',()=>{
  const s = stairs(Number(get('n').value))
  return [
    `再帰　${s.recursive}通り ／ 呼出し ${s.calls}回`,
    '各段の訪問数　'+s.visits.join('・'),
    `動的計画法　${s.dp}通り ／ 加算 ${Math.max(0,s.table.length-2)}回`,
    '表　'+s.table.join('・'),
    `分割統治　${s.divide}通り ／ 行列積 ${s.products}回`,
    '求めた指数　'+[0,...s.powers].join(' → ')
  ].join('\n')
})
lab('dfa',()=>parity(get('bits').value))
const cases = ['2 + 3 * 4','let x = 2 in (let x = 5 in x * 2) + x','8 / 0','2 @ 3','(2 + 3','x + 1','true + 1']
cases.forEach((source,i)=>get('cases').add(new Option('例'+(i+1)+'　'+source,source)))
get('cases').onchange = () => { get('source').value = get('cases').value }
get('cases').onchange()
lab('expr',()=>inspect(get('source').value))
