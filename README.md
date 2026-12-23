# プラとモコのアルゴリズムとデータ構造講座

[講座の目次](https://kubohiroya.github.io/turbowarp-plus-guides-algorithms/talk-lessons/)
・[学習パス](https://kubohiroya.github.io/turbowarp-plus-guides-algorithms/learning-path.html)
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
開かない場合は「コード → データ構造の観察」、それも利用できなければ紙で追う。
観察の記録・描画は任意。初期化の書込を含めた回数と探索のみの書込0回を区別する。
その他13単元では標準Scratchリストのモニターを使う。木・グラフの専用観察表示や
名前付き関数の呼出し履歴は未統合であり、学習者の独力実装の評価も今後の課題。
関連: [#245](https://github.com/kubohiroya/turbowarp-plus-packages/issues/245)
・[#253](https://github.com/kubohiroya/turbowarp-plus-packages/issues/253)
・[#279](https://github.com/kubohiroya/turbowarp-plus-packages/issues/279)
・[#303](https://github.com/kubohiroya/turbowarp-plus-packages/issues/303)。

## 教材の更新と公開

- 台本・順序: `story/lessons/*.k4.yml`、`story/course.json`
- 実習・到達目標: `story/lessons/*.presentation.json`、`scripts/practice.py`
- 確認問題・評価: `story/activities.json`
- 二分探索・バブルソートの実習単体SB3は共通テンプレート0.5.0の生成物。
- ビルドではnpm公開版 guides-template 0.5.0と kamishibai-app 4.0.125を固定。
  ランタイムは版・ハッシュで参照する。将来のランタイム公開に自動追従しない。
- GitHub Pagesではビルド結果を配布。大きな生成物や同じランタイムの複製をGit履歴に保存しない。
  `docs/work` と生成HTMLは再ビルドする。

Node.js 24・Python 3.12:

```sh
npm ci --ignore-scripts
npm run build
npm test
```

テストは15実習のScratchブロック接続と命令の限定的な解釈、入力変更、
単元・課題の契約をチェックする。公開Editor上の描画・実操作・記録UIの実機検証とは区別する。

用語索引の正本は `story/glossary.json`。共通テンプレートの会話行に元台本の
アンカーを付け、統合用語索引から該当の会話へ移動できるようにする。
完成例の利用・条件変更・独力実装は別の活動として記録し、課題を開いたことだけで
独力実装済みとは判定しない。
