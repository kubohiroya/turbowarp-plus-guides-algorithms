// 英語版：日本語版と同じ結果を出す作品か、講座だけのページと図に日本語が残っていないか。
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import {unzipSync,strFromU8} from 'fflate';
import {parity,inspect,stairs} from '../docs/en/theory/model.mjs';
const text=file=>fs.readFile(file,'utf8'),json=async file=>JSON.parse(await text(file));
const japanese=/[ぁ-んァ-ヶ一-龥、。「」　]/,course=await json('story/course.json');
const project=async file=>JSON.parse(strFromU8(unzipSync(await fs.readFile(file))['project.json']));
const strings=x=>typeof x==='string'?[x]:x&&typeof x==='object'?Object.entries(x).flat().flatMap(strings):[];
test('en: glossary links reach the lines of the conversations',async()=>{
 const ids=new Set([...(await text('docs/en/talk-lessons/index.html')).matchAll(/ id="([^"]+)"/g)].map(m=>m[1])),page=await text('docs/en/glossary.html');
 for(const [id,,,,refs] of await json('story/glossary.json')){
  assert.ok(page.includes(`id="term-${id}"`),id);
  for(const ref of refs)assert.ok(ids.has(ref)&&page.includes('talk-lessons/index.html#'+ref),ref);
 }
 for(let i=1;i<16;i++)assert.ok(page.includes(`id="term-${String(i).padStart(2,'0')}"`));
});
test('en: the units link to the extra pages',async()=>{
 const card=async n=>(await text('docs/en/talk-lessons/index.html')).split(`<article id="chapter-${n}">`)[1].split('</article>')[0];
 for(const n of ['11','14','15'])assert.ok((await card(n)).includes('href="../theory.html#stairs"'),n);
 for(const n of ['04','05'])assert.ok((await card(n)).includes('href="../observation-guide.html"'),n);
 const guide=await text('docs/en/observation-guide.html');
 for(const word of ['Inspect the array','Open inspector','Record','End recording','Practice','numbers','chapter-04','chapter-05'])assert.ok(guide.includes(word),word);
 for(const id of ['binary-search','bubble-sort']){
  const unit=await json(`docs/en/talk-lessons/${id}.json`);
  assert.deepEqual([unit.inspection.target,unit.inspection.name,unit.language],['Practice','numbers','en']);
  assert.ok((await project(`docs/en/work/${id}-4.0.sb3`)).targets.some(t=>t.name==='Practice'));
 }
});
test('en: the lab explains in English and gives the same answers',()=>{
 assert.deepEqual([stairs(8).dp,stairs(8).calls],[34,67]);
 assert.equal(parity('101'),'even → odd → odd → even: accepted');assert.ok(parity('1').endsWith(': rejected'));
 assert.throws(()=>parity('102'),/Not in the alphabet/);assert.throws(()=>stairs(17),/0 to 16/);
 for(const [source,last] of [['2 + 3 * 4','Answer: 14'],['let x = 2 in (let x = 5 in x * 2) + x','Answer: 12'],['8/0','Division by zero (character 2): the denominator is 0'],
  ['2 @ 3','Lexical error (character 3): @ cannot be used'],['(2+3','Syntax error (character 5): ) is needed'],['x','Name error (character 1): x is out of scope'],
  ['true+1','Type error (character 5): both sides must be numbers'],['true','Answer: true'],['','Syntax error (character 1): a number, true, false, a name or a parenthesis is needed']]){
  const log=inspect(source);assert.equal(log.split('\n').at(-1),last);assert.ok(!japanese.test(log),log);
 }
 assert.ok(inspect('true').includes('Type: boolean'));
});
test('en: the lab project has the same blocks and no Japanese',async()=>{
 const ja=await project('docs/theory/examples.sb3'),en=await project('docs/en/theory/examples.sb3');
 const blocks=p=>p.targets.map(t=>Object.entries(t.blocks).map(([id,b])=>[id,b.opcode,b.next,b.parent]));
 assert.deepEqual(blocks(en),blocks(ja));assert.deepEqual(strings(en).filter(s=>japanese.test(s)),[]);
});
test('en: result figures come from the English editor and show the same values',async()=>{
 const guide=await json('story/guide.json');assert.deepEqual(Object.keys(guide).sort(),course.lessons.map(l=>l.id).sort());
 const values=svg=>[...svg.matchAll(/>(-?\d+)</g)].map(m=>m[1]);
 for(const [id,steps] of Object.entries(guide))for(const i of steps.keys()){
  const name=`figures/guide/${id}-${i+1}.svg`,en=await text('story/locales/en/'+name),ja=await text('story/lessons/'+name);
  assert.ok(!japanese.test(en),name+': npm run figures:guide -- '+id+' --locale=en');
  assert.deepEqual(values(en).sort(),values(ja).sort(),name);
 }
});
