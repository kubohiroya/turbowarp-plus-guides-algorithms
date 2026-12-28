// SPDX-License-Identifier: MPL-2.0
// 英語版のうち、この講座だけのもの：用語索引、発展実習のページ、観察パネルの使い方。会話と実習作品は共通テンプレートが作る。
//   node scripts/locales.mjs   pura-guides build の後に docs/<言語>/ を仕上げる
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import fs from 'node:fs/promises';
import {pathToFileURL} from 'node:url';
import {unzipSync,zipSync,strFromU8,strToU8} from 'fflate';
import YAML from 'yaml';
import {Catalog,current,localizeSvg,readLocales} from '@kubohiroya/turbowarp-plus-guides-template/src/i18n.mjs';
const json=async file=>JSON.parse(await fs.readFile(file,'utf8'));
const read=async file=>YAML.parse(await fs.readFile(file,'utf8'),{uniqueKeys:true});
const esc=s=>s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const folder=locale=>'story/locales/'+locale;
/** 操作結果の図（figures:guide）に使う訳。 */
export async function resultWords(locale,id){
 assert.ok((await readLocales('.')).includes(locale),'No translation: '+locale);
 const at=folder(locale);
 const {strings,lines}=await read(`${at}/${id}.yml`),figures=Object.values(lines).flatMap(l=>l.figure?[l.figure.alt,l.figure.caption]:[]);
 return new Catalog(`${locale}/${id}`,(await read(at+'/common.yml')).strings,strings,figures,(await read(at+'/practice/figures.yml')).results);
}
/** 会話の一行ごとに用語索引からの行き先を付け、用語索引を作る。scripts/glossary.py と同じ内容。 */
async function glossary(locale,docs,course){
 const words=(await read(folder(locale)+'/practice/glossary.yml')).terms,terms=await json('story/glossary.json');
 assert.deepEqual(Object.keys(words),terms.map(([id])=>id),locale+': glossary terms');
 const index=docs+'/talk-lessons/index.html',anchors=new Map(),names=[];
 let page=await fs.readFile(index,'utf8');
 for(const [i,{id}] of course.lessons.entries()){
  const unit=await json(`${docs}/talk-lessons/${id}.json`),start=page.indexOf(`<article id="chapter-${String(i+1).padStart(2,'0')}">`),end=page.indexOf('</article>',start);
  const card=page.slice(start,end),at=card.indexOf('<details><summary>Read the conversation</summary>');
  assert.ok(start>=0&&at>=0,id);
  let before=card.slice(0,at),after=card.slice(at);
  if(['recursion','merge-sort','complexity'].includes(id))before+='<p><a href="../theory.html#stairs">Extra practice: count the ways up the stairs in 3 ways</a></p>';
  if(unit.inspection)before+='<p><strong><a href="../observation-guide.html">How to open the inspector, record and check the result</a></strong></p>';
  for(const step of unit.sections.flatMap(section=>section.steps)){
   const row=`<li><strong>${step.actor==='pura'?'Pura':'Moko'}</strong> ${esc(step.text)}</li>`,anchor=id+'--'+step.id;
   assert.ok(after.includes(row)&&!anchors.has(anchor),anchor);
   after=after.replace(row,()=>row.replace('<li>',`<li id="${anchor}">`));
   anchors.set(anchor,`Unit ${i+1}, "${esc(unit.title)}"`);
  }
  names.push(unit.term);
  page=page.slice(0,start)+before+after+page.slice(end);
 }
 await fs.writeFile(index,page);
 const articles=terms.map(([id,name,,definition,refs])=>`<article id="term-${id}"><h3>${esc(current(locale+' '+id,words[id].name,name))}</h3><p>${esc(current(locale+' '+id,words[id].definition,definition))}</p><ul>`+
  refs.map(ref=>{assert.ok(anchors.has(ref),ref);return `<li>${anchors.get(ref)}: <a href="talk-lessons/index.html#${ref}">read it in the conversation</a></li>`}).join('')+'</ul></article>');
 // 単元の順番で付いた古いリンク先 term-NN も残す。
 for(const [i,{id}] of course.lessons.entries()){
  const term=(await json(`docs/talk-lessons/${id}.json`)).term,k=terms.findIndex(t=>t[1]===term);
  assert.ok(k>=0,term);articles[k]=`<span id="term-${String(i+1).padStart(2,'0')}"></span>`+articles[k];
 }
 const file=docs+'/glossary.html',html=await fs.readFile(file,'utf8');
 assert.match(html,/<dl>.*?<\/dl>/s);
 await fs.writeFile(file,html.replace(/<dl>.*?<\/dl>/s,()=>`<p>${terms.length} terms.</p><p><a href="https://kubohiroya.github.io/turbowarp-plus-packages/glossary.html">Glossary of all courses (Japanese)</a></p>`+articles.join('')));
}
/** 発展実習のページの部品。文言は docs/theory の t('…') と、ブロック作品の名前と背景。 */
async function theory(locale,docs){
 const at=folder(locale)+'/practice/theory.yml',{words,project,picture}=await read(at),to=docs+'/theory';
 await fs.mkdir(to,{recursive:true});
 const used=new Set();
 for(const file of ['lab.mjs','model.mjs']){
  const code=await fs.readFile('docs/theory/'+file,'utf8');await fs.writeFile(to+'/'+file,code);
  // t(…) に直接書いた文字列と、t へ渡る型の名前。
  for(const [,text] of code.matchAll(/'([^']*)'/g))if(/[ぁ-んァ-ヶ一-龥　・]/.test(text))used.add(text);
 }
 const table=Object.fromEntries(words.map(({ja,en})=>[ja,en]));
 assert.deepEqual(Object.keys(table).sort(),[...used].sort(),at+': words of the lab');
 await fs.writeFile(to+'/words.mjs','const words = '+JSON.stringify(table,null,2)+'\nexport const t = (text,...values) => (words[text] ?? text).replace(/\\{(\\d)\\}/g,(_,i)=>values[i])\n');
 // この作品では変数のIDも名前なので、同じ対応で全部を置き換える。
 const names=new Catalog(locale+' lab project',project),files=unzipSync(await fs.readFile('docs/theory/examples.sb3'));
 const visit=v=>typeof v==='string'?names.text(v):Array.isArray(v)?v.map(visit):v&&typeof v==='object'?Object.fromEntries(Object.entries(v).map(([k,x])=>[names.text(k),visit(x)])):v;
 const result=visit(JSON.parse(strFromU8(files['project.json']))),[costume]=result.targets[0].costumes;
 const svg=strToU8(localizeSvg(strFromU8(files[costume.md5ext]),picture,locale+' lab picture')),hash=createHash('md5').update(svg).digest('hex');
 Object.assign(costume,{assetId:hash,md5ext:hash+'.svg'});
 assert.deepEqual(names.unused(project),[],at+': unused names');
 await fs.writeFile(to+'/examples.sb3',zipSync({'project.json':strToU8(JSON.stringify(result)),[hash+'.svg']:svg},{mtime:new Date(1980,0,1)}));
}
async function observation(locale,docs){
 const {observation}=await read(folder(locale)+'/practice/figures.yml');
 for(const [id,words] of Object.entries(observation))await fs.writeFile(`${docs}/observation-${id}.svg`,localizeSvg(await fs.readFile(`story/lessons/figures/${id}.svg`,'utf8'),words,locale+' '+id));
 await fs.copyFile(folder(locale)+'/observation-open.png',docs+'/observation-open.png');
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href)for(const locale of await readLocales('.')){
 assert.equal(locale,'en');
 const docs='docs/'+locale,course=await json('story/course.json');
 await glossary(locale,docs,course);await theory(locale,docs);await observation(locale,docs);
 const file=docs+'/talk-lessons/build-manifest.json',data=await json(file),at=folder(locale);
 const digest=async p=>createHash('sha256').update(await fs.readFile(p)).digest('hex');
 for(const p of ['story/glossary.json','scripts/locales.mjs',...['glossary','theory','figures'].map(n=>`${at}/practice/${n}.yml`),at+'/pages/theory.html',at+'/pages/observation-guide.html',at+'/observation-open.png'])data.sources[p]=await digest(p);
 for(const n of ['glossary.html','talk-lessons/index.html','theory.html','observation-guide.html','observation-open.png','observation-binary-search.svg','observation-bubble-sort.svg',...['examples.sb3','lab.mjs','model.mjs','words.mjs'].map(x=>'theory/'+x)])data.files[docs+'/'+n]=await digest(docs+'/'+n);
 await fs.writeFile(file,JSON.stringify(data,null,2)+'\n');
}
