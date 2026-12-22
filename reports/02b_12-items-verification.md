# 「SEO改善のまとめ」12項目の裏取り

> **この文書は作成時点（2026年12月22日）のままです。** あとの測り直しで変わった点は [docs/limits.md](../docs/limits.md) の「訂正の履歴」にあります。いちばん新しい内容は `deliverables/` の PDF と [docs/slides_text.md](../docs/slides_text.md) です。文中の「*Image: …*」は元の文書にあった画像の位置で、同じ画面は PDF と `build/deckbuild/img/` にあります。


「SEO改善のまとめ」の12項目は、12項目とも2026年12月22日の実測と一致した。数字の直しは5番の1か所で、「約9秒」は2回の計測で9.9秒と10.7秒だった。

根拠の強さは、Google の公式文書にその対応が明記されていれば「強」、趣旨からの解釈なら「中」とした。競合は、同じ日に同じ方法で測った6サイトの結果である。

各項目の該当箇所のスクリーンショットと直し方の具体例は「12項目の直し方」タブにある。

## 12項目の判定

| 番号 | 項目 | 今日の実測 | Google の根拠 | 根拠の強さ | 競合6サイト |
| --- | --- | --- | --- | --- | --- |
| 1 | パンくずを置く（お知らせ一覧） | /news/ にパンくずがない。記事ページと記事一覧にはある | [パンくずリスト](https://developers.google.com/search/docs/appearance/structured-data/breadcrumb?hl=ja)。画面に置くこと自体は必須ではなく、8番の土台になる | 中 | お知らせ一覧は測っていない |
| 2 | ページ送りを付ける（お知らせ一覧） | /news/ は10件を1ページに表示し、ページ送りがない | [ページネーション](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading?hl=ja)。ページごとに固有のURLを持たせ、リンクでつなぐと明記 | 強 | お知らせ一覧は測っていない |
| 3 | 公開日・更新日にラベルを付ける | 27記事すべて日付だけでラベルがない。更新日は画面に出ていない。公開日より後に更新された記事は5本 | [署名日](https://developers.google.com/search/docs/appearance/publication-dates?hl=ja)。「公開日」「最終更新日」などのラベルを付けると明記 | 強 | 4サイトがラベル付き。ドコモビジネスは日付だけ、KDDI は検出できず |
| 4 | 関連記事・事業ページへのリンクを置く | 記事の下は前後の記事と最新記事5本だけで、関連記事の欄がない。本文から他の記事へのリンクがない記事は20本、事業ページへのリンクがない記事は4本 | [リンク](https://developers.google.com/search/docs/crawling-indexing/links-crawlable?hl=ja)。内部リンクを勧めているが、置き場所の指定はない | 中 | 6サイトすべてに関連記事の欄がある |
| 5 | 先頭の画像を速く表示する | スマホ条件の検査2回で、最大要素の表示は9.9秒と10.7秒。先頭画像は横2560pxか1536pxで、スマホでは幅336pxで表示。優先して読み込む指定がない | [Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals?hl=ja)。2.5秒以内と明記。測った値は検査ツールの推定値で、実際の利用者のデータは「データなし」 | 強 | 5サイトが画像に幅と高さを指定。ドコモビジネスは指定なし |
| 6 | 大見出し（H1）を入れる | トップページは h1 がなく h2 から始まる。記事一覧（/blog/）は見出しタグが0個 | [タイトルリンク](https://developers.google.com/search/docs/appearance/title-link?hl=ja)。大見出しを明確にとある一方、[スターターガイド](https://developers.google.com/search/docs/fundamentals/seo-starter-guide?hl=ja)は見出しの数や順序は気にしなくてよいとしている | 中 | 6サイトすべてに h1 要素がある。文字の見出しは3サイトで、残る3サイトはロゴ画像など |
| 7 | 題名と説明文の設定を直す | 34ページ（記事27、カテゴリ7）の題名の末尾が「｜ソフトバンクのIoT Magazine｜ソフトバンクのIoT」。/news/ と /policy/ は説明文が空。/blog/ と /business/ は同じ文 | [タイトルリンク](https://developers.google.com/search/docs/appearance/title-link?hl=ja)、[スニペット](https://developers.google.com/search/docs/appearance/snippet?hl=ja)。ブランド名は簡潔に、説明はページごとに固有にと明記 | 強 | ドコモビジネスは媒体名と会社名の2段。ほか5サイトはブランド名が1回 |
| 8 | 日付とパンくずを検索エンジンにも伝える | 構造化データは全56ページで0件。ブラウザで描画した後の状態でも0件 | [Article](https://developers.google.com/search/docs/appearance/structured-data/article?hl=ja)、[パンくずリスト](https://developers.google.com/search/docs/appearance/structured-data/breadcrumb?hl=ja)。検索結果での見え方のために勧められている | 強 | 記事の構造化データ、パンくずの構造化データとも6サイトすべてが実装 |
| 9 | カテゴリ・タグ・ページ送りをたどれるようにする | 記事上のカテゴリ名とタグは27記事すべてリンクでない。/blog/page/2/ と /blog/page/3/ は、正規URLの1行を除いて /blog/ と同じ内容。画面のページ送り（/blog/?listpage=2）も1ページ目と同じ HTML を返す。27記事へのリンクは1ページ目の HTML にすべて入っている | [リンク](https://developers.google.com/search/docs/crawling-indexing/links-crawlable?hl=ja)、[ページネーション](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading?hl=ja)。リンクは a 要素と href で書くと明記 | 強 | 4サイトは2記事とも、SmartHR Mag. と LISKUL は1記事でカテゴリかタグへリンク |
| 10 | 画像を軽くしてから入れる | 先頭画像は最大1,668KB。200KB超が12本、1MB超が3本。表示幅はPCで840px、スマホで336px | [画像の SEO](https://developers.google.com/search/docs/appearance/google-images?hl=ja)。速度のための最適化を勧めている。「横1600px・200KB」は Google の数字ではなく運用ルール | 中 | 測っていない |
| 11 | 図に説明文（alt）を入れる | 本文の図13枚のうち5枚で alt が空（4記事）。別の1枚は、4手順の流れ図に「話し合う様子」の説明が入っている | [画像の SEO](https://developers.google.com/search/docs/appearance/google-images?hl=ja)。代替テキストを最も重要な属性としている | 強 | 自動判定では比べられない |
| 12 | 題名と説明文を記事ごとに書く | 16記事で題名（title）と大見出し（h1）が別の文。9月以降の12記事はすべて別の文。説明文は10記事が160文字を超え、最長316文字 | [タイトルリンク](https://developers.google.com/search/docs/appearance/title-link?hl=ja)、[スニペット](https://developers.google.com/search/docs/appearance/snippet?hl=ja)。Google は title・h1・og:title を材料に見出しを作る。そろえる義務はない | 中 | 競合12記事のうち11記事は題名に大見出しをそのまま使用。説明文は58〜132文字 |

10番の「横1600px」は、PCでの表示幅840pxの約2倍にあたるので、根拠を添えて説明できる。

8番は、AI の回答に載るための対策としては説明しないほうがよい。Google は[生成 AI 機能向けのガイド](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide?hl=ja)で、生成 AI 検索に構造化データは必要ないとしている。

## 12項目に足す候補

実測で確認できたが、12項目に入っていない点は5つある。上の2つは5番の原因にあたる。

| 候補 | 実測 | Google の根拠 | 入れ先の案 |
| --- | --- | --- | --- |
| テキストの圧縮とキャッシュ | HTML・CSS・JS が無圧縮で、Googlebot の名義で要求しても同じ。自社のファイル41件すべてに保存期間の指定がない。検査ツールはキャッシュだけで1,948KiBの削減余地を示す | [Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals?hl=ja)。圧縮やキャッシュの直接の記載はなく、検査ツールの指摘が根拠 | 5番に含める。サーバー設定で済む |
| 読み込み中の画面のずれ | 検査2回で0.181と0.195（良好は0.1未満）。最も大きくずれるのは先頭画像のすぐ下の要約欄。PC幅の自前計測でも、1記事で同じ要約欄が0.191ずれた。先頭画像に幅と高さの指定がない | [Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals?hl=ja)。0.1未満と明記 | 5番に含める |
| 著者の表示 | 著者欄があるのは27記事中1記事 | [有用で信頼性の高いコンテンツ](https://developers.google.com/search/docs/fundamentals/creating-helpful-content?hl=ja)。著者を明確にすることを強く勧めている | 方針の判断が要るので「ご相談」に置く。競合6サイトは構造化データに著者を入れている（個人名か編集部名4、会社名2） |
| http からの転送が一時的 | http でアクセスすると 302 を返す | [リダイレクト](https://developers.google.com/search/docs/crawling-indexing/301-redirects?hl=ja)。一時的な転送は、転送先が正規であるというシグナルに使われない | 小さい。サーバー設定のついでに直す |
| 幅と高さの指定が実物と違う画像 | 2記事の図で、指定は3268×1763、実物は1774×887と2048×768 | 検査ツールが「不適切なアスペクト比」と指摘 | 10番の確認項目に足す |

## 入れなくてよいもの

調べた結果、課題として挙げる根拠が弱いものは4つある。

- **ファビコン**：favicon.ico は16×16だが、180×180のアイコンも指定されている。Google はその指定方法も読むとしている（[ファビコン](https://developers.google.com/search/docs/appearance/favicon-in-search?hl=ja)）
- **日時の UTC 表記**：公開日時は +00:00 付きで書かれており、タイムゾーンの指定として正しい
- **説明文の文字数の上限**：Google は長さに上限はないとしている。160文字は目安であり、Google の数字ではない
- **文字数の目標、AI 向けの書き換え、llms.txt**：Google が不要と明記している

## 資料に入れると強くなる材料

各項目に次の3つを1行ずつ添えると、一般論ではなくこのサイトの話になる。

1. 上の表の「今日の実測」の数字と、該当するページ名
2. 「競合6サイト」の事実。例：記事の構造化データは6サイトすべてが実装
3. Google の公式文書へのリンク

例えば8番は、次のように書ける。

> 構造化データが全56ページで0件。同じ日に測った競合6サイトは、記事とパンくずの構造化データをすべて入れている。

ほかに次の2つを資料のどこかに入れると、調べたうえで選んだ提案だと伝わる。

- **効く範囲**：テンプレートを1回直せば全記事に反映されるもの（3、4、5、7、8、9番）と、記事ごとに手を入れるもの（10、11、12番）を分けて示す
- **入れなかったもの**：上の「入れなくてよいもの」の4つと、その理由

競合の内訳は「競合比較」タブ、確かめ方と直した箇所は「検証記録」タブにある。
