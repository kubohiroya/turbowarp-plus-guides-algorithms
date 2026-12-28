import {stairs,parity,inspect} from './model.mjs'
import {t} from './words.mjs'
const get = id => document.getElementById(id)
function lab(id,run) {
  const section = get(id), output = section.querySelector('output')
  section.querySelector('button').onclick = () => {
    try { output.textContent = run() }
    catch (error) { output.textContent = error.message }
  }
  section.oninput = () => { output.textContent = t('予想してから実行しよう。') }
}
for (let n=0; n<=16; n++) get('n').add(new Option(n,n,false,n===8))
lab('stairs',()=>{
  const s = stairs(Number(get('n').value))
  return [
    t('再帰　{0}通り ／ 呼出し {1}回',s.recursive,s.calls),
    t('各段の訪問数　{0}',s.visits.join(t('・'))),
    t('動的計画法　{0}通り ／ 加算 {1}回',s.dp,Math.max(0,s.table.length-2)),
    t('表　{0}',s.table.join(t('・'))),
    t('分割統治　{0}通り ／ 行列積 {1}回',s.divide,s.products),
    t('求めた指数　{0}',[0,...s.powers].join(' → '))
  ].join('\n')
})
lab('dfa',()=>parity(get('bits').value))
const cases = ['2 + 3 * 4','let x = 2 in (let x = 5 in x * 2) + x','8 / 0','2 @ 3','(2 + 3','x + 1','true + 1']
cases.forEach((source,i)=>get('cases').add(new Option(t('例{0}　{1}',i+1,source),source)))
get('cases').onchange = () => { get('source').value = get('cases').value }
get('cases').onchange()
lab('expr',()=>inspect(get('source').value))
