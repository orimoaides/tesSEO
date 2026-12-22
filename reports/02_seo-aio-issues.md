# iot.softbank.jp の SEO・AIO 課題レポート

> **この文書は作成時点（2026年12月22日）のままです。** あとの測り直しで変わった点は [docs/limits.md](../docs/limits.md) の「訂正の履歴」にあります。いちばん新しい内容は `deliverables/` の PDF と [docs/slides_text.md](../docs/slides_text.md) です。画像は `reports/img/` にあります。


Dec 22, 2026

## 要点

iot.softbank.jp の記事ページで SEO の観点から直す点は20項目あり、デザイン4、ソースコード9、投稿者7に分かれる。

- **デザイン**：著者が誰か、日付が何の日付かが画面から分からない。カテゴリ名とタグがリンクになっていない。
- **ソースコード**：構造化データが全56ページで0件。テキストの圧縮とキャッシュが無効で、スマホの推定スコアは51〜54。
- **投稿者**：16記事でタイトルが3種類の文言に分かれている。本文の図13枚のうち5枚に代替テキストがない。
- **AIO**：Google は AI の回答に載るための最適化を SEO の一部としている。20項目のうち7項目は AI 機能向けのガイドにも明記があり、構造化データは「不要」と明記されている。

計測日は2026年12月22日、対象はサイトマップ上の全56ページ（記事27本）。

同じ日に全項目を別の方法で確かめ直し、誤り2か所と根拠の弱い記載を直した。直した箇所は「検証記録」タブ、「SEO改善のまとめ」の12項目との照合は「12項目の裏取り」タブ、競合6サイトとの比較は「競合比較」タブにある。

## SEO と AIO の見方

このレポートは SEO を主軸にし、各課題に「AIO との関係」を1列で添えている。Google は公式ガイド「[Google 検索の生成 AI 機能向けにウェブサイトを最適化する](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide?hl=ja)」で、AI の回答向けの最適化は SEO であることに変わりはないとしている。

| 表の印 | 意味 | 該当する内容 |
| --- | --- | --- |
| 明記あり | AI 機能向けのガイドにも、同じ対応が書かれている | 表示速度などのページ体験、画像、見出しによる整理、情報を最新に保つこと、独自性のある内容 |
| 明記なし | SEO の公式文書にはあるが、AI 機能向けのガイドには個別の記載がない | 著者の表示、日付のラベル、タイトル、説明文、内部リンク |
| 不要と明記 | AI の回答に載るためには必要ないと書かれている | 構造化データ。検索結果での見え方のためには引き続き勧められている |

対象は Google 検索の AI 機能（AI による概要、AI モード）である。ChatGPT など他社の AI が出典をどう選ぶかは確認していない。

## デザインの課題

画面の見せ方で直す点は4つで、どれも記事テンプレートのデザインを1回直せば全27記事に反映される。

![記事の冒頭。パンくず、カテゴリ名、日付、タグに赤枠](img/d1_article_head.jpg)

*記事の冒頭。パンくず、カテゴリ名、日付、タグに赤枠*

図1：記事の冒頭（PC表示）。赤枠と番号は説明のために足したもの。

![「この記事を書いた人」の欄。氏名と経歴はぼかしてある](img/d2_author_box.jpg)

*「この記事を書いた人」の欄。氏名と経歴はぼかしてある*

図2：著者欄。27記事のうち、表示されているのはこの1記事だけ。

| 番号 | 課題 | 実測 | 直し方 | Google の根拠 | AIO との関係 |
| --- | --- | --- | --- | --- | --- |
| D1 | 著者が誰か分からない | 著者欄があるのは27記事中1記事。著者の紹介ページへのリンクは全記事で0件 | タイトルの近くに著者名、本文の終わりに著者欄を置き、著者の紹介ページへつなぐ。著者欄の部品は図2のとおり既にある | [有用で信頼性の高いコンテンツ](https://developers.google.com/search/docs/fundamentals/creating-helpful-content?hl=ja) | 明記なし |
| D2 | 日付が何の日付か分からない | 27記事すべてで日付にラベルがない。更新日は画面に出ていない（公開日より後に更新された記事は5本） | 「公開日」「最終更新日」のラベルを付けて両方を表示する | [署名日](https://developers.google.com/search/docs/appearance/publication-dates?hl=ja) | 明記なし |
| D3 | カテゴリとタグから一覧へ進めない | 27記事すべてで、カテゴリ名とタグがただの文字。パンくずは「トップ＞IoT Magazine＞記事名」で、カテゴリの段がない | カテゴリ名とタグをリンクにし、パンくずにカテゴリを入れる。カテゴリの一覧ページは7つ既にある | [リンク](https://developers.google.com/search/docs/crawling-indexing/links-crawlable?hl=ja) | 明記なし |
| D4 | 画像の読み込みで画面がずれる | レイアウトのずれは検査2回で0.181と0.195、良好の目安は0.1未満。最も大きくずれるのは冒頭画像のすぐ下の要約欄。冒頭画像の枠に縦横比の指定がない（27記事すべて） | 冒頭画像と本文の図の縦横比をデザインで決め、読み込み前から枠を確保する。実装は S3 とセット | [Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals?hl=ja) | 明記あり |

できている点もある。27記事すべてに目次があり、h1 は1つで、スマホ表示に対応している。

## ソースコードの課題

HTML とサーバー設定で直す点は9つで、上の3つ（S1〜S3）がテンプレートかサーバー設定の1か所で全記事に効く。

![schema.org の検証ツールの結果。アイテムが検出されませんでした、と表示](img/s0_validator.jpg)

*schema.org の検証ツールの結果。アイテムが検出されませんでした、と表示*

図3：schema.org の検証ツールに記事のURLを入れた結果。

![記事ページの head の抜粋。構造化データは0件](img/s1_card_head.jpg)

*記事ページの head の抜粋。構造化データは0件*

図4：記事ページの head の抜粋。ソースを整形して表示したもの。

![応答ヘッダー。302 の転送、圧縮とキャッシュの指定なし](img/s2_card_headers.jpg)

*応答ヘッダー。302 の転送、圧縮とキャッシュの指定なし*

図5：サーバーの応答ヘッダー。コマンドの実行結果を整形して表示したもの。

![スマホ表示の記事冒頭。冒頭画像に赤枠](img/s3_mobile_top.jpg)

*スマホ表示の記事冒頭。冒頭画像に赤枠*

図6：記事の冒頭（スマホ表示、幅390px）。

![記事一覧ページの冒頭。見出しタグが1つもない](img/s4_blog_noh1.jpg)

*記事一覧ページの冒頭。見出しタグが1つもない*

図7：記事一覧ページ（/blog/）の冒頭。

| 番号 | 課題 | 実測 | 直し方 | Google の根拠 | AIO との関係 |
| --- | --- | --- | --- | --- | --- |
| S1 | 構造化データが入っていない（図3・図4） | 記事・パンくず・サイト名のどれも、全56ページで0件 | 記事テンプレートに「記事」と「パンくず」の構造化データを入れる。コードは調査レポートの「記事の構造化データの入れ方」にある | [Article](https://developers.google.com/search/docs/appearance/structured-data/article?hl=ja)、[パンくずリスト](https://developers.google.com/search/docs/appearance/structured-data/breadcrumb?hl=ja) | 不要と明記 |
| S2 | テキストが圧縮されず、キャッシュの指定もない（図5） | HTML 43KB・CSS 130KB・JS 120KB が無圧縮。HTML・CSS・JS・画像に保存期間の指定がない | サーバーで圧縮（gzip か Brotli）を有効にし、CSS・JS・画像にキャッシュの保存期間を付ける | [Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals?hl=ja)。圧縮とキャッシュの直接の記載はなく、PageSpeed Insights の指摘による | 明記あり |
| S3 | 画像が重く、大きさの指定がない（図6） | 冒頭画像は横2560px・481KBで、スマホでは幅336pxで表示。幅と高さの指定は冒頭画像0/27、本文の図は13枚中2枚で、その2枚は実物と違う値。画面サイズ別の画像指定は0件 | img に width と height を入れ、srcset で画面サイズ別の画像を出し分ける | [画像の SEO](https://developers.google.com/search/docs/appearance/google-images?hl=ja)、[ページ エクスペリエンス](https://developers.google.com/search/docs/appearance/page-experience?hl=ja) | 明記あり |
| S4 | タイトルの末尾にブランド名が2つ続く（図8） | 記事27本とカテゴリ7ページで、末尾が「｜ソフトバンクのIoT Magazine｜ソフトバンクのIoT」（約30文字） | テンプレートが付ける末尾を1つにする | [タイトルリンク](https://developers.google.com/search/docs/appearance/title-link?hl=ja) | 明記なし |
| S5 | ページの主題を示す見出しがない（図7） | 記事一覧（/blog/）は見出しタグが0個。トップページは h1 がない | 各ページに、主題を表す h1 を1つ入れる。Google は見出しの数や順序は重視しないとしており、優先度は低い | [タイトルリンク](https://developers.google.com/search/docs/appearance/title-link?hl=ja) | 明記あり |
| S6 | 説明文の抜けと重複 | /news/ と /policy/ は説明文なし。/blog/ と /business/ は同じ文 | ページごとに固有の説明文を入れる | [スニペット](https://developers.google.com/search/docs/appearance/snippet?hl=ja) | 明記なし |
| S7 | http からの転送が一時的（図5） | http でアクセスすると 302 を返す。正規URLは https を指しており、影響は小さい | 恒久的な転送（301）に変える | [リダイレクト](https://developers.google.com/search/docs/crawling-indexing/301-redirects?hl=ja) | 明記なし |
| S8 | 記事一覧の2・3ページ目が1ページ目と同じ内容 | /blog/page/2/ と /blog/page/3/ が、正規URLの1行を除いて /blog/ と同じ内容を返す。どのページからもリンクされていない。画面のページ送り（/blog/?listpage=2）も同じ HTML を返すが、こちらは正規URLが /blog/ を指している | ページごとに別の記事を出し、リンクで順につなぐ。使わないなら 404 にする | [ページネーション](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading?hl=ja) | 明記あり |
| S9 | 小さな不ぞろい | /special/1nce/ だけタイトル末尾の表記が違い、他のどのページからもリンクされていない。記事のパンくずの「トップ」は別タブで開く | 末尾の表記をそろえ、関連するページからリンクする。パンくずは同じタブで開くようにする | [リンク](https://developers.google.com/search/docs/crawling-indexing/links-crawlable?hl=ja) | 明記なし |

S2 と S3 の結果として、スマホの表示が遅い。1記事（/blog/lte-cat1-bis-iot/）を PageSpeed Insights で2回測ると、推定スコアは54と51、最大要素の表示は9.9秒と10.7秒（良好の目安は2.5秒以内）だった。

できている点もある。全56ページで正規URL（canonical）が自分自身を指し、noindex はなく、タイトルの重複もない。

## 投稿者が注意すべきこと

記事を入稿するときに気をつける点は7つで、テンプレートを直しても記事ごとの入力が変わらなければ残る。

![title、og:title、h1 の3つの文言の比較](img/p2_card_title.jpg)

*title、og:title、h1 の3つの文言の比較*

図8：同じ記事に入っている3つのタイトル。ソースを整形して表示したもの。

![316文字の説明文。160文字を超えた部分が赤字](img/p3_card_desc.jpg)

*316文字の説明文。160文字を超えた部分が赤字*

図9：説明文が長い例。ソースを整形して表示したもの。

![本文の図。代替テキストが空で、ファイル名は管理番号](img/p1_figure_noalt.jpg)

*本文の図。代替テキストが空で、ファイル名は管理番号*

図10：本文の図。文字の多い図だが、代替テキストが空になっている。

| 番号 | 注意すること | 実測 | 入稿時の対応 | Google の根拠 | AIO との関係 |
| --- | --- | --- | --- | --- | --- |
| P1 | タイトルを1本に決める（図8） | 16記事で title・og:title・h1 が別の文言。9月以降の記事に集中している | 3つの欄に同じ文言を入れる。検索結果に出したい文言を1つ決めてから書く | [タイトルリンク](https://developers.google.com/search/docs/appearance/title-link?hl=ja) | 明記なし |
| P2 | 説明文は1〜2文にまとめる（図9） | 3文以上の説明文が15記事。160文字を超えるのは10記事で、最長316文字（8月以前の記事に集中）。160文字は目安で、Google は長さに上限はないとしている | 記事の要点を1〜2文で書く。本文の冒頭をそのまま貼らない | [スニペット](https://developers.google.com/search/docs/appearance/snippet?hl=ja) | 明記なし |
| P3 | 図に代替テキストを入れる（図10） | 本文の図13枚のうち5枚で代替テキストが空（4記事）。別の1枚は、図の内容と合わない説明が入っている | 図が伝えている内容を1文で入れる。文字の多い図は、同じ内容を本文にも書く | [画像の SEO](https://developers.google.com/search/docs/appearance/google-images?hl=ja) | 明記あり |
| P4 | 画像のファイル名を内容が分かる名前にする（図10） | 管理番号の名前になっている。例：fig\_blog-2026-0023\_02.webp | 内容が分かる短い名前にする | [画像の SEO](https://developers.google.com/search/docs/appearance/google-images?hl=ja) | 明記あり |
| P5 | 本文から関連する記事へリンクする | 20記事で、本文中に他の記事へのリンクが0本 | 関連する記事があれば、該当する文の中からリンクする | [SEO スターター ガイド](https://developers.google.com/search/docs/fundamentals/seo-starter-guide?hl=ja) | 明記なし |
| P6 | 関連するソリューションを設定する | 4記事でソリューション紹介欄がなく、その4記事はサービスページへのリンクが0本 | 記事の内容に合うサービスページを1つ以上つなぐ | [SEO スターター ガイド](https://developers.google.com/search/docs/fundamentals/seo-starter-guide?hl=ja) | 明記なし |
| P7 | 著者の情報を入れ、直したら更新日を残す | 著者欄があるのは1記事。公開日より後に更新された記事は5本 | 著者名と経歴を入力する。内容を直したら更新日を更新する。画面への表示は D1・D2 の対応後になる | [有用で信頼性の高いコンテンツ](https://developers.google.com/search/docs/fundamentals/creating-helpful-content?hl=ja) | 明記なし |

### AI の回答に載るために Google が勧めていること

Google は AI 機能向けのガイドで、次の点を挙げている。この調査では記事の内容の質は評価していないため、入稿前の確認項目として載せる。

- **独自の視点を入れる**：自社の実測、導入事例、担当者の経験など、他のサイトにない情報を入れる。Google はガイド内の他のどの提案よりも長期的に効くとしている
- **正確で最新の状態に保つ**：制度や料金、仕様が変わったら記事を直す
- **見出しで整理する**：段落とセクションに分け、内容が分かる見出しを付ける
- **画像や動画を添える**：本文を補う図を入れ、画像の SEO の基本に従う（P3・P4）

### やらなくてよいこと

Google が不要と明記しているため、時間をかけなくてよい。

- 文字数を目標にすること。Google は理想の文字数はないとしている
- AI 向けに文章を書き換えること、内容を細かく分割すること
- 検索語のバリエーションごとに似た記事を量産すること。順位や AI の回答の操作を主な目的に行うと、スパムに関するポリシーに違反する
- llms.txt などの特別なファイルを用意すること

## 確認方法と出典

各ページの HTML を取得して項目ごとに機械判定し、画面は Chrome で撮影した。

- **計測日**：2026年12月22日
- **対象**：サイトマップ上の全56ページ（記事27本、カテゴリ7ページ、事業紹介ほか）
- **画面の撮影**：PC は幅1280px、スマホは幅390px。赤枠と赤いラベルは説明のために足したもので、実際の画面にはない
- **著者欄の画像（図2）**：氏名と経歴をぼかしている
- **図4・図5・図8・図9**：サイトの画面ではなく、取得したソースとコマンドの実行結果を整形して表示したもの
- **表示速度**：PageSpeed Insights で1記事をスマホ条件で2回測った値。実際の利用者のデータは同ツールで「データなし」だった。結果画面の画像は取得できなかったため載せていない
- **対象外**：記事の内容の質、実際の検索順位、Google 以外の AI サービスでの扱い

記事ごとの数字と構造化データのコードは、調査レポートにある：Doc

### 出典

- [Google 検索の生成 AI 機能向けにウェブサイトを最適化する](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide?hl=ja)
- [SEO スターター ガイド](https://developers.google.com/search/docs/fundamentals/seo-starter-guide?hl=ja)
- [有用で信頼性の高い、ユーザー第一のコンテンツの作成](https://developers.google.com/search/docs/fundamentals/creating-helpful-content?hl=ja)
- [Article の構造化データ](https://developers.google.com/search/docs/appearance/structured-data/article?hl=ja)
- [パンくずリストの構造化データ](https://developers.google.com/search/docs/appearance/structured-data/breadcrumb?hl=ja)
- [署名日](https://developers.google.com/search/docs/appearance/publication-dates?hl=ja)
- [タイトルリンク](https://developers.google.com/search/docs/appearance/title-link?hl=ja)
- [スニペット](https://developers.google.com/search/docs/appearance/snippet?hl=ja)
- [画像の SEO](https://developers.google.com/search/docs/appearance/google-images?hl=ja)
- [ページ エクスペリエンス](https://developers.google.com/search/docs/appearance/page-experience?hl=ja)
- [リンクに関するベスト プラクティス](https://developers.google.com/search/docs/crawling-indexing/links-crawlable?hl=ja)
- [リダイレクトと Google 検索](https://developers.google.com/search/docs/crawling-indexing/301-redirects?hl=ja)、[ページネーション](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading?hl=ja)
- [Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals?hl=ja)
- [schema.org の検証ツール](https://validator.schema.org/)（図3）
