# プラとモコのアルゴリズムとデータ構造講座

[講座の目次](https://kubohiroya.github.io/turbowarp-plus-guides-algorithms/talk-lessons/)
・[学習パス](https://kubohiroya.github.io/turbowarp-plus-guides-algorithms/learning-path.html)
・[英語版](https://kubohiroya.github.io/turbowarp-plus-guides-algorithms/en/)
・[全講座一覧](https://kubohiroya.github.io/turbowarp-plus-packages/courses.html)

全15単元。予想 → しくみ → 実行 → 説明の4場面で、学習者が実際のブロックを編集し、
結果と操作数を確認する。前編では標準リスト（1始まり）と構造化データのJSON配列
（0始まり）を区別する。実習の条件や入力を変え、独力での実装と完成例の利用を
区別して評価する。

| 編 | 単元 |
|---|---|
| 前編 | 1 アルゴリズム、2 配列とリスト、3 線形探索、4 二分探索、5 バブルソート |
| 中編 | 6 スタック、7 リングキュー、8 連結リスト、9 二分探索木、10 ヒープ |
| 後編 | 11 再帰、12 グラフ、13 BFS/DFS、14 マージソート、15 計算量 |

## 実習と環境

単元のSB3をTurboWarp Plus Editorで開き、会話をクリックして進める。
右上の「ステージ」に切り替え、実習スプライトの「実習スタートを送る」をクリックして
計算を実行（入力等を編集した後も同じブロックで再実行）。確認問題15件と実操作・説明課題
15件を、共通の活動ページで扱う。

4・5では共通テンプレートの「観察を開く」機能を使用。対応する公開Editorが必要。
開かない場合は「パネル → データ構造の観察」、それも利用できなければ紙で追う。
観察の記録・描画は任意。初期化の書込を含めた回数と探索のみの書込0回を区別する。
会話付き作品では上部の「変数」を押して変数一覧を開く。4・5の result もここで確認し、
数列の変化は「データ構造の観察」で追う。「会話に戻る」で続きを読める。
実習単体のSB3では従来どおりステージに値が表示される。木・グラフの専用観察表示や
名前付き関数の呼出し履歴は未統合であり、学習者の独力実装の評価も今後の課題。
関連: [#245](https://github.com/kubohiroya/turbowarp-plus-packages/issues/245)
・[#253](https://github.com/kubohiroya/turbowarp-plus-packages/issues/253)
・[#279](https://github.com/kubohiroya/turbowarp-plus-packages/issues/279)
・[#303](https://github.com/kubohiroya/turbowarp-plus-packages/issues/303)。

## 操作の案内と結果の図

操作や編集を頼むときは、台詞だけで終わらせません。「使い方」の場面で、次の二つを1組にします。

1. **プラが頼む**: `ask` の台詞と同時に、とびだすガイドが `point` の場所を指します。
2. **モコが結果を見せる**: `see` の台詞に、変更後のブロックと実行後のステージの図を添えます。

定義は `story/guide.json` です。各単元で、いちばん大事な操作と、間違えやすい操作（更新の忘れ、片方だけの修正など）を選びます。

- ブロックは `{"block": 命令, "field": 変数やリストの名前, "has": 書かれた値, "nth": 何番目（0から）, "input": 入力欄}` で選びます。
- `edit` は変更です。`set` と `to` で値を変え、`remove` で外し、`add` と `item` ですぐ下にリストへの追加を足します。
- `npm run figures:guide -- 単元ID` が、実際の Plus Editor で変更後の作品を動かし、その結果から図を作ります。結果を手で書かず、出力された値と `see` を照らし合わせます。先に `npm i --no-save playwright` が要ります。図はコミットします。
- ビルドでは `scripts/guide.mjs` が台本に台詞を入れ直します。台本の `-guide-` の付いた台詞は直接直さず、`story/guide.json` を直します。
- 会話中は旗が話の進行に使われるので、作品は「実習スタートを送る」のクリックで動かしてもらいます。

- 二分探索とバブルソートは「データ構造の観察」の画面も写します。`panel` に、写すタブ（`tab`）、選ぶ履歴の番号（`row`）、赤い枠を付ける文字（`mark`）、見出し（`label`）を書きます。画面からSVGへの写し取りは `scripts/ui-svg.mjs` です。

## 英語版

[英語版を開く](https://kubohiroya.github.io/turbowarp-plus-guides-algorithms/en/)

英語版は、日本語の正本に `story/locales/en/` の訳を当てて作ります。`docs/en/` を直接編集しません。

- `<単元ID>.yml`: 会話、実習の作品、目標、課題、図解の中の文の訳。`common.yml` は全単元で共通の訳、`course.yml` は講座名と追加ページの名前。
- `practice/glossary.yml`: 用語索引。`practice/theory.yml`: 発展実習のページの出力とブロック作品。`practice/figures.yml`: 操作結果の図の見出しと、観察パネルのページの図。
- `pages/`: 手書きの発展実習「計算と式の実験室」と「観察パネルの使い方」。`observation-open.png` は英語のエディターの実画面です。
- `figures/guide/`: 英語の操作結果の図。`npm run figures:guide -- 単元ID --locale=en` が英語のエディターから作ります。コミットします。図解 `story/lessons/figures/<単元ID>.svg` の英語版は、ビルドが日本語の図の文を置き換えて作るので、置きません。

どの訳にも原文 `ja` と訳文 `en` を書きます。日本語の原文を変えたのに訳を直していないと、ビルドが止まります。`npm run check:locales` は、日本語版とのブロック構造の一致、残った日本語、リンクを検査します。用語索引などこの講座だけの部分は `scripts/locales.mjs` が仕上げます。

## 教材の更新と公開

- 台本・順序: `story/lessons/*.k4.yml`、`story/course.json`
- 実習・到達目標: `story/lessons/*.presentation.json`、`scripts/practice.py`
- 確認問題・評価: `story/activities.json`
- 二分探索・バブルソートの実習単体SB3は共通テンプレート0.5.0の生成物。
- ビルドではguides-template（版は package.json を参照）と kamishibai-app 4.0.125を固定。
  ランタイムは版・ハッシュで参照する。将来のランタイム公開に自動追従しない。
- GitHub Pagesではビルド結果を配布。大きな生成物や同じランタイムの複製をGit履歴に保存しない。
  `docs/work` と生成HTMLは再ビルドする。

Node.js 24・Python 3.12:

```sh
npm ci --ignore-scripts
npm run build
npm run check:locales
npm test
```

`npm test` は共通の `npm run check:variable-panel` を実行します。実習単体と会話付き作品を照合し、変数・リストの表示対象がある15単元に「変数」ボタンの案内があることも確認します。

テストは15実習のScratchブロック接続と命令の限定的な解釈、入力変更、
単元・課題の契約をチェックする。公開Editor上の描画・実操作・記録UIの実機検証とは区別する。

用語索引の正本は `story/glossary.json`。共通テンプレートの会話行に元台本の
アンカーを付け、統合用語索引から該当の会話へ移動できるようにする。
完成例の利用・条件変更・独力実装は別の活動として記録し、課題を開いたことだけで
独力実装済みとは判定しない。
