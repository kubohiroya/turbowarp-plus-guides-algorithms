"""15単元の説明図。数値は実習作品の初期値にそろえる。python3 scripts/figures.py で書き出す。"""
from figure_kit import *

FIGURES = {}   # 単元ID: (図を添える発言, 図の見出し, 代替テキスト, SVG)
def add(ident, anchor, alt, f): FIGURES[ident] = (anchor, f.title, alt, f.svg())

f = Fig(214, '合計は、そこまでの値の和')
for i, (n, v, s) in enumerate([('開始', '―', 0), ('1回目', 3, 3), ('2回目', 1, 4), ('3回目', 4, 8)]):
    x = 18 + i * 114
    f.box(x, 48, 100, 34, n, GRAY)
    f.t(x + 50, 112, '合計を0にする' if i == 0 else f'{v} を足す', 14)
    f.box(x, 128, 100, 48, s, GREEN if i == 3 else BLUE, 22, bold=True)
    if i: f.arrow((x - 14, 152), (x, 152))
f.t(240, 201, '数列 3、1、4 の長さと同じ3回で止まる', 14, MUTE)
add('algorithm', 'algorithm-more-1', '合計は0から始まり、3を足して3、1を足して4、4を足して8になる。数列の長さと同じ3回で止まる。', f)

f = Fig(250, '途中に入れると、後ろの位置がずれる')
f.t(18, 82, '最初', 15, anchor='start').cells(150, 56, [10, 20, 30], 56, first=1)
f.t(18, 149, '2番目に15を挿入', 15, anchor='start').cells(150, 123, [10, 15, 20, 30], 56, first=1, color={1: GREEN})
f.arrow((234, 96), (272, 121), color=GREEN).arrow((290, 96), (328, 121), color=GREEN)
f.t(18, 216, '4番目を削除', 15, anchor='start').cells(150, 190, [10, 15, 20], 56, first=1)
f.rect(318, 190, 56, 38, 'none', RED, 0, dash=True).t(346, 215, 30, 17, RED).line((324, 222), (368, 196), color=RED)
add('arrays', 'arrays-feature-2', '10、20、30の2番目に15を入れると、20と30の位置が一つずつ後ろへずれる。4番目を削除すると30だけが消え、10、15、20が残る。', f)

f = Fig(218, '先頭から順に、9と比べる')
f.cells(108, 62, [7, 2, 9, 4], 66, 44, first=1, color={2: GREEN})
for i, (a, c) in enumerate([('違う', GRAY), ('違う', GRAY), ('同じ', GREEN)]):
    x = 141 + i * 66
    f.arrow((x, 140), (x, 109), color=c).t(x, 158, f'{i+1}回目', 13, c, bold=True).t(x, 176, a, 14, c)
f.t(339, 158, '調べない', 13, MUTE).t(240, 205, '見つけた位置 3 を返す。末尾まで無ければ 0', 14, MUTE)
add('linear-search', 'linear-search-feature-2', '7、2、9、4を先頭から比べる。1回目の7、2回目の2は違い、3回目に位置3の9が見つかる。4は調べない。', f)

f = Fig(286, '読むたびに、候補が半分ほどになる')
vals = [1, 3, 5, 7, 9, 11, 13, 15]
for r, (lo, hi, mid, note) in enumerate([(0, 7, 3, '7 ＜ 9 → 左を外す'), (4, 7, 5, '11 ＞ 9 → 右を外す'), (4, 4, 4, '9 ＝ 9 → 発見')]):
    y = 66 + r * 72
    f.t(12, y + 24, f'{r+1}回目', 14, anchor='start', bold=True)
    for i, v in enumerate(vals):
        x = 66 + i * 32; live = lo <= i <= hi; c = (GREEN if r == 2 else AMBER) if i == mid else None
        f.rect(x, y, 32, 36, TINT[c] if c else ('#fff' if live else '#e3e8ec'), c or LINE, 0, sw=2.5 if c else 1.2)
        f.t(x + 16, y + 24, v, 15, INK if live else '#6d7b86', bold=i == mid)
        if r == 0: f.t(x + 16, y - 6, i, 12, MUTE)
    f.t(334, y + 24, note, 14, anchor='start')
f.t(240, 270, '枠の色：読んだ値　灰色：候補から外した値　上の数字：位置（0始まり）', 12, MUTE)
add('binary-search', 'moreMoko', '9を探す。位置3の7を読んで左半分を外し、位置5の11を読んで右側を外し、位置4で9を見つける。', f)

f = Fig(334, '隣同士を6回比べ、3回交換する')
a = [3, 1, 3, 2]; f.t(16, 72, '最初', 14, anchor='start').cells(100, 50, a, 46, 32); y = 92
for end in (3, 2, 1):
    for j in range(end):
        sw = a[j] > a[j + 1]
        if sw: a[j], a[j + 1] = a[j + 1], a[j]
        c = GREEN if sw else GRAY
        f.t(16, y + 22, f'{4-end}周 {j+1}組目', 14, anchor='start').cells(100, y, a, 46, 32, color={j: c, j + 1: c})
        f.t(300, y + 22, '交換した' if sw else ('同じ値なのでそのまま' if a[j] == a[j + 1] else '順番どおり、そのまま'), 14, c, 'start', sw)
        y += 38
add('bubble-sort', 'morePura', '3、1、3、2の隣同士を左から比べる。6回の比較のうち、左が大きい3回だけ交換し、1、2、3、3になる。同じ3同士は交換しない。', f)

f = Fig(262, '入れるのも出すのも、topの側だけ')
for i, v in enumerate([11, 22, 33]):
    f.rect(70, 176 - i * 42, 120, 42, TINT[BLUE], BLUE, 0).t(130, 203 - i * 42, v, 18, bold=True).t(56, 203 - i * 42, i + 1, 13, MUTE)
f.line((62, 220), (198, 220), sw=3)
f.arrow((252, 113), (194, 113), color=GREEN).t(258, 118, 'top = 3', 16, GREEN, 'start', True)
f.box(258, 46, 58, 34, 44, RED).t(326, 60, '容量3で満杯。', 14, RED, 'start').t(326, 78, 'topを増やさず拒否', 14, RED, 'start')
f.t(258, 160, '使用中の範囲は 1〜top', 14, anchor='start').t(258, 184, 'top = 0 なら空', 14, anchor='start').t(130, 246, '先に入れた値ほど下', 13, MUTE)
add('stack', 'stack-feature-2', '容量3のスタック。下から11、22、33が入り、topは3を指す。満杯なので44は拒否する。topが0なら空である。', f)

f = Fig(272, '末尾の次は、位置1へ戻る')
for i, (v, x, y) in enumerate([('空き', 130, 88), (22, 206, 200), (33, 54, 200)]):
    f.dot(x, y, 34, v, GRAY if i == 0 else BLUE, size=17, dash=i == 0).t(x, y - 41 if i == 0 else y + 52, f'位置{i+1}', 13, MUTE)
f.arrow((153, 118), (187, 168)).arrow((168, 200), (92, 200)).arrow((73, 168), (107, 118))
f.t(276, 92, 'head = 2', 16, GREEN, 'start', True).t(276, 112, '次に取り出す位置', 13, anchor='start')
f.t(276, 146, 'tail = 1', 16, AMBER, 'start', True).t(276, 166, '次に書く位置', 13, anchor='start')
f.t(276, 200, 'size = 2', 16, BLUE, 'start', True).t(276, 220, '0なら空、3なら満杯', 13, anchor='start')
add('queue', 'queue-feature-2', '容量3のリングキュー。位置1が空き、位置2に22、位置3に33。headは2、tailは1、sizeは2。位置は1、2、3、1と循環する。', f)

f = Fig(258, '場所の順と、たどる順は別')
f.t(16, 62, '保存した場所', 13, MUTE, 'start')
for i, (v, n) in enumerate([(10, 3), (30, 0), (20, 2)]):
    x = 112 + i * 118
    f.t(x + 46, 50, f'位置{i+1}', 13, MUTE).rect(x, 58, 48, 38, '#fff', LINE, 0).t(x + 24, 84, v, 18, bold=True)
    f.rect(x + 48, 58, 48, 38, TINT[AMBER], AMBER, 0).t(x + 72, 83, f'次 {n}', 14)
f.t(16, 178, 'たどる順', 13, MUTE, 'start').t(74, 156, 'head=1', 14, GREEN, bold=True)
for i, (v, p) in enumerate([(10, 1), (20, 3), (30, 2)]):
    x = 132 + i * 104
    f.arrow((x - 40 if i else 92, 172), (x - 2, 172), color=GREEN).box(x, 150, 62, 44, v, GREEN, 18, bold=True).t(x + 31, 212, f'位置{p}', 13, MUTE)
f.arrow((402, 172), (426, 172), color=GREEN).t(448, 177, '終端', 14).t(240, 242, '「次」が0なら終わり。値を動かさずに順番を変えられる', 14, MUTE)
add('linked-list', 'linked-list-feature-2', '位置1は値10で次が3、位置2は値30で次が0、位置3は値20で次が2。headの位置1から3、2とたどると10、20、30の順になる。', f)

f = Fig(276, '左は小さく、右は大きい')
P = {1: (150, 72, 8), 2: (84, 144, 4), 3: (216, 144, 12), 4: (44, 220, 2), 5: (124, 220, 6)}
for a, b in ((1, 2), (1, 3), (2, 4), (2, 5)): f.line(P[a][:2], P[b][:2])
for k, (x, y, v) in P.items(): f.dot(x, y, 23, v)
f.t(76, 100, '小さい', 13, GREEN).t(226, 100, '大きい', 13, AMBER)
for j, h in enumerate(['位置', '値', '左', '右']): f.box(268 + j * 50, 48, 50, 30, h, GRAY, 14)
for i, row in enumerate([(1, 8, 2, 3), (2, 4, 4, 5), (3, 12, 0, 0), (4, 2, 0, 0), (5, 6, 0, 0)]):
    f.cells(268, 78 + i * 32, row, 50, 32, size=15)
f.t(368, 262, '左・右は子の位置。0は子がない', 13, MUTE)
add('tree', 'tree-feature-2', '根の8の左に4、右に12。4の左に2、右に6がある二分探索木。右の表は、位置1から5の値と、左の子・右の子の位置を示す。0は子がない。', f)

f = Fig(300, '末尾に足した値を、親と比べる')
P = {1: (240, 66, 2), 2: (150, 124, 5), 3: (330, 124, 4), 4: (105, 186, 9), 5: (195, 186, 8), 6: (285, 186, 1)}
for k in range(2, 7): f.line(P[k][:2], P[k // 2][:2], color=GREEN if k == 6 else MUTE, sw=3 if k == 6 else 2)
for k, (x, y, v) in P.items(): f.dot(x, y, 21, v, GREEN if k in (3, 6) else BLUE, dash=k == 6)
f.t(366, 160, '1 ＜ 4 なら', 14, GREEN, 'start').t(366, 180, '交換して上へ', 14, GREEN, 'start').t(64, 260, '配列', 13, MUTE)
f.cells(108, 240, [2, 5, 4, 9, 8, 1], 46, 34, first=1, color={2: GREEN, 5: GREEN})
f.t(436, 262, '6の親は 3', 14, GREEN)
add('heap', 'heap-feature-2', '最小ヒープ2、5、4、9、8の末尾、位置6に1を加えたところ。親は6÷2の位置3にある4。1が4より小さいので交換して上へ進む。', f)

f = Fig(288, '呼び出して小さくし、戻りながら掛ける')
for i, (n, r) in enumerate([(4, '4×6 = 24'), (3, '3×2 = 6'), (2, '2×1 = 2'), (1, '1')]):
    y = 48 + i * 56
    f.box(56 + i * 22, y, 124, 36, f'階乗({n})', GREEN if n == 1 else BLUE, 16, bold=True).box(300 - i * 0, y, 124, 36, r, GREEN if n == 1 else AMBER, 16)
    if i < 3:
        f.arrow((118 + i * 22, y + 36), (132 + i * 22, y + 56), color=BLUE).arrow((362, y + 56), (362, y + 36), color=AMBER)
f.arrow((246, 234), (298, 234), color=GREEN).t(272, 226, '停止', 13, GREEN, bold=True)
f.t(118, 274, '呼び出し：上から下', 13, BLUE).t(362, 274, '復帰：下から上', 13, AMBER)
add('recursion', 'recursion-feature-2', '階乗4は3、2、1の順に呼び出される。1で止まり、戻りながら1、2×1=2、3×2=6、4×6=24を計算する。', f)

f = Fig(290, '同じ関係を、図と行列で表す')
P = {1: (110, 72), 2: (52, 140), 3: (168, 140), 4: (110, 212), 5: (204, 216)}
E5 = [(1, 2), (1, 3), (2, 4), (3, 4), (3, 5)]
for a, b in E5: f.line(P[a], P[b], color=GREEN if (a, b) == (2, 4) else MUTE, sw=4 if (a, b) == (2, 4) else 2)
for k, (x, y) in P.items(): f.dot(x, y, 21, k)
for i in range(5):
    f.t(287 + i * 36, 62, i + 1, 13, MUTE).t(256, 92 + i * 36, i + 1, 13, MUTE)
    f.cells(269, 69 + i * 36, [int((min(i, j) + 1, max(i, j) + 1) in E5) for j in range(5)], 36, 36, color={j: GREEN for j in range(5) if (i + 1, j + 1) in ((2, 4), (4, 2))}, size=15)
f.t(359, 270, '2行4列は (2−1)×5+4 = 9番目', 13, GREEN).t(120, 270, '辺 2–4', 14, GREEN, bold=True)
add('graph', 'graph-feature-2', '頂点1から5と辺1–2、1–3、2–4、3–4、3–5のグラフと、対応する5行5列の行列。辺2–4は2行4列と4行2列の1に当たる。', f)

f = Fig(318, '候補の取り出し方で、訪問順が変わる')
P = {1: (110, 92), 2: (52, 150), 3: (168, 150), 4: (90, 212), 5: (196, 212)}
for dx, name, order, c, note in ((0, '幅優先（キュー）', [1, 2, 3, 4, 5], BLUE, '先に入れた候補から'), (240, '深さ優先（スタック）', [1, 3, 5, 4, 2], AMBER, '最後に入れた候補から')):
    f.t(120 + dx, 54, name, 15, c, bold=True)
    for a, b in E5: f.line((P[a][0] + dx, P[a][1]), (P[b][0] + dx, P[b][1]))
    for k, (x, y) in P.items():
        f.dot(x + dx, y, 19, k, c).dot(x + dx + 20, y - 17, 10, order.index(k) + 1, INK, size=12)
    f.t(120 + dx, 260, note, 13, MUTE).t(120 + dx, 284, ' → '.join(map(str, order)), 16, c, bold=True)
f.t(240, 308, '小さい丸の数字が訪問の順番', 13, MUTE)
add('graph-search', 'graph-search-more-1', '同じグラフの訪問順。幅優先探索は1、2、3、4、5。深さ優先探索は1、3、5、4、2。', f)

f = Fig(304, '整列済みの2列を、幅を倍にして合わせる')
rows = [('幅1', [7, 2, 5, 2, 9, 1, 4, 3], 1), ('幅2', [2, 7, 2, 5, 1, 9, 3, 4], 2), ('幅4', [2, 2, 5, 7, 1, 3, 4, 9], 4), ('完成', [1, 2, 2, 3, 4, 5, 7, 9], 8)]
for r, (n, v, k) in enumerate(rows):
    y = 48 + r * 62
    f.t(18, y + 23, n, 15, anchor='start', bold=True)
    for i, x in enumerate(v):
        g = i // k; f.rect(76 + i * 46 + (0 if k == 8 else 4 * (i % k == 0)), y, 46 - (0 if k == 8 else 4 * (i % k == 0)), 34, TINT[GREEN if k == 8 else (BLUE, AMBER)[g % 2]], GREEN if k == 8 else (BLUE, AMBER)[g % 2], 0)
        f.t(99 + i * 46, y + 23, x, 16, bold=True)
    if r < 3:
        for g in range(0, 8, 2 * k): f.arrow((76 + (g + k) * 46, y + 36), (76 + (g + k) * 46, y + 60))
f.t(240, 292, '青と橙の先頭同士を比べ、小さい方から取り出す', 13, MUTE)
add('merge-sort', 'merge-sort-feature-1', '7、2、5、2、9、1、4、3を幅1、2、4の順に合わせる。3周で1、2、2、3、4、5、7、9になる。', f)

f = Fig(262, '見つからないときの比較回数')
for i, (n, b) in enumerate([(8, 4), (16, 5), (32, 6)]):
    y = 50 + i * 62
    f.t(16, y + 26, f'n = {n}', 15, anchor='start', bold=True)
    f.rect(84, y, n * 10.4, 20, BLUE, BLUE, 2).t(92 + n * 10.4, y + 15, f'{n}回', 14, BLUE, 'start', True)
    f.rect(84, y + 24, b * 10.4, 20, GREEN, GREEN, 2).t(92 + b * 10.4, y + 39, f'{b}回', 14, GREEN, 'start', True)
f.rect(84, 238, 14, 14, BLUE, BLUE, 2).t(104, 250, '線形探索', 14, anchor='start').rect(204, 238, 14, 14, GREEN, GREEN, 2).t(224, 250, '二分探索（整列済みが前提）', 14, anchor='start')
add('complexity', 'complexity-more-1', '値が見つからないときの比較回数。nが8、16、32のとき、線形探索は8、16、32回、二分探索は4、5、6回。', f)
