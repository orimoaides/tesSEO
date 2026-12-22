# build：資料を作った元と、測ったデータ

資料を作り直すときや、数字の出どころを確かめるときに使うフォルダです。読むだけなら `docs/` と `deliverables/` で足ります。

フォルダの並びは、プログラムどうしが相対の位置で読み合うので、変えないでください。

## deck/project：スライドの元

| ファイル | 中身 |
|---|---|
| `deck.json` | スライドの並び順と章 |
| `deck.css` | 見た目の指定 |
| `slides/*.html` | スライド1枚ずつ。1920×1080 の枠に置く HTML |

画像は `/_blob/…` という書き方で参照しています。対応する画像ファイルは `deckbuild/img/` にあり、対応表は `deckbuild/render.mjs` の先頭にあります。

## deckbuild：描画と検査

| ファイル | 中身 |
|---|---|
| `render.mjs` | 全スライドを描画して1枚ずつ画像にし、枠からのはみ出しを数え、PDF を書き出す |
| `comp_build.py` | 競合比較の章（13枚）を `comp2/summary.json` から作る |
| `pdfpage.js`、`sheet.sh` | PDF のページを画像に取り出す、画像を並べて1枚にする（macOS 用） |
| `img/` | スライドに使った画面の画像。`b_` と `s_` は iot.softbank.jp、`c_` は競合との比較、`ex_` は良い例と悪い例 |

```bash
node render.mjs --pdf deck.pdf
```

Node.js と Google Chrome が要ります。Chrome の場所は macOS の標準の位置を決め打ちしています。

検査で指摘が残るのは `rules-b` と `ex-title` の2枚です。依頼者が手で位置を調整したページなので、そのままにしてあります。

### 注意

`comp_build.py` は流すたびに、競合比較の章の13枚を作り直し、`compare`・`d-date`・`consult`・`date-design`・`guide` の5枚と `deck.css`・`deck.json`・`render.mjs` を書き換えます。手で直した所が消えるので、流す前に差分を取れる状態にしてください。

## comp2：競合の測定

| ファイル | 中身 |
|---|---|
| `measure.mjs` | ページを開いて測るプログラム。読み取りだけ |
| `shot3.mjs`、`spec_c*.json` | 画面を撮って印を付けるプログラムと、撮る場所の指定 |
| `all.json`、`add_part1.json`、`add2.json` | 記事ごとの測定結果（前からの6媒体と iot.softbank.jp、追加した2媒体） |
| `topic.json` | 同じ題材の他社ページの測定結果 |
| `speed0.json` 〜 `speed3d.json` | 表示の速さの測定結果（6本に分けて測った） |
| `agg.py` → `summary.json` | 媒体ごとの集計 |
| `build_csv.py` → `csv/` | 比較表の CSV。Excel の新しいシートと同じ中身 |

測定結果には、著者の名前は入っていません（著者の欄があるかどうかだけを記録しています）。

## iot：自サイトの測定

| ファイル | 中身 |
|---|---|
| `sb_urls.txt` | 測った56ページの URL |
| `audit.py` → `sb_results.json` | ページごとの題名、説明文、見出し、構造化データ、画像などの読み取り結果 |
| `sb_matrix.json` | 記事27本の一覧表（日付、題名の一致、図の数、先頭の画像など） |
| `verify/` | 別の方式（ブラウザで開いて読む）で確かめ直したときのプログラム |

測り方の条件は `docs/method.md` にあります。
