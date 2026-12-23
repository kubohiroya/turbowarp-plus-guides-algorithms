import assert from 'node:assert/strict'
import {stairs,parity,inspect} from '../docs/theory/model.mjs'
for (const [n,w] of [1,1,2,3,5,8,13,21,34,55,89,144,233,377,610,987,1597].entries()) {
  const s = stairs(n)
  assert.deepEqual([s.recursive,s.dp,s.divide,s.calls],[w,w,w,2*w-1])
}
assert.throws(()=>stairs(17))
for (const bits of ['','0','1','101','1011','111100']) {
  assert.equal(parity(bits).endsWith('　受理'), bits.split('1').length%2===1)
}
assert.throws(()=>parity('102'))
for (const [source,expected] of [
  ['2 + 3 * 4','答え　14'],['(2+3)*4','答え　20'],['8/4/2','答え　1'],
  ['let x = 2 in (let x = 5 in x * 2) + x','答え　12'],
  ['let x = true in x','答え　true'],['let x=x in x','名前エラー'],
  ['(let x=2 in x)+x','名前エラー'],['8/0','ゼロ除算'],['2 @ 3','字句エラー'],
  ['(2+3','構文エラー'],['true+1','型エラー'],['8/0+true','型エラー'],
  ['','構文エラー'],['2 3','構文エラー'],['let in=2 in in','構文エラー']
]) assert.ok(inspect(source).split('\n').at(-1).startsWith(expected),source)
assert.ok(inspect('2+3*4').includes('(+ 2 (* 3 4))'))
