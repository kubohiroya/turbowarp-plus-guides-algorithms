// SPDX-License-Identifier: MPL-2.0
// 観察パネル付きの単元（二分探索・バブルソート）で図を使えるように、共通テンプレートを補う。
//
// guides-template 0.5.2 までは、観察の選択肢を足した台本を一時フォルダーへ写すときに図を写さず、
// 「Asset ... is missing」で止まる。直した版（turbowarp-plus-guides-template #20）に上げたら、
// このファイルと package.json の build からの呼び出しを消す。
import fs from 'node:fs/promises';
const file='node_modules/@kubohiroya/turbowarp-plus-guides-template/src/build-dsl-lessons.mjs';
const source=await fs.readFile(file,'utf8');
const before='await writeFile(path.join(temporary, sourceName), composed);';
if(!/copyFile/.test(source)){
 if(source.split(before).length!==2)throw Error('共通テンプレートの作りが変わった。scripts/patch-template.mjs を見直す');
 const after=before+`
                const {copyFile} = await import('node:fs/promises');
                const beside = path.dirname(path.join(storyRoot, job.sourcePath));
                for (const {file} of Object.values(JSON.parse(composed).assets ?? {})) if (file) {
                    await mkdir(path.dirname(path.join(temporary, file)), {recursive: true});
                    await copyFile(path.join(beside, file), path.join(temporary, file));
                }`;
 await fs.writeFile(file,source.replace(before,()=>after));
}
