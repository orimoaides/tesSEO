# iot.softbank.jp 記事ページSEO調査レポート

> **この文書は作成時点（2026年12月22日）のままです。** あとの測り直しで変わった点は [docs/limits.md](../docs/limits.md) の「訂正の履歴」にあります。いちばん新しい内容は `deliverables/` の PDF と [docs/slides_text.md](../docs/slides_text.md) です。文中の「*Image: …*」は元の文書にあった画像の位置で、同じ画面は PDF と `build/deckbuild/img/` にあります。


Dec 22, 2026

## 要点

iot.softbank.jp の記事ページは基本の作りは整っているが、Google が公式に勧める「構造化データ」と「ラベル付きの日付」が全27記事で欠けており、著者の表示も26記事にない。

- **最優先は3つ**：構造化データの追加、著者と日付の表示、表示速度の改善。どれもテンプレートかサーバー設定の1か所を直せば全記事に効く。
- **手本にできるサイト**：さくらのナレッジ、LISKUL、SmartHR Mag。同業の通信 BtoB ではドコモビジネス Bizon と SORACOM 公式ブログが近い。比較した手本7サイトはすべて、記事とパンくずの構造化データを入れている。
- **表示速度**：スマホの推定スコアは51〜54、最大要素の表示に9.9〜10.7秒かかっている。テキストの圧縮とキャッシュが無効になっている。
- **この調査の範囲**：ページの作りが Google の基準に沿っているかを測ったもので、内容の質と実際の検索順位は対象外。

## 調査の方法と物差し

物差しは Google 検索セントラルの公式文書だけから取り、各ページの HTML を取得して項目ごとに機械判定した。

- **iot.softbank.jp**：サイトマップに載っている全56ページ（うち記事27本）
- **比較サイト**：BtoB のオウンドメディアを中心に22サイト、記事42本（各サイト2本の抜き取り）
- **表示速度**：PageSpeed Insights のスマホ計測（2サイトのみ）

| 物差し | Google の記述 | 出典 |
| --- | --- | --- |
| 誰が書いたか | 著者を明確にし、経歴の分かるページへつなぐ | [有用で信頼性の高いコンテンツ](https://developers.google.com/search/docs/fundamentals/creating-helpful-content?hl=ja) |
| 記事の構造化データ | 必須項目はない。著者・公開日・更新日・画像などの推奨項目をできるだけ入れる | [Article](https://developers.google.com/search/docs/appearance/structured-data/article?hl=ja) |
| 日付 | 目立つ位置に「公開日」「最終更新日」とラベルを付けて出し、構造化データにも入れる | [署名日](https://developers.google.com/search/docs/appearance/publication-dates?hl=ja) |
| タイトル | ページごとに固有で簡潔に。ブランド名の繰り返しは短く | [タイトルリンク](https://developers.google.com/search/docs/appearance/title-link?hl=ja) |
| 画像・リンク・URL | 代替テキスト、分かりやすいリンク文言、パンくず、重複URLの整理 | [SEO スターター ガイド](https://developers.google.com/search/docs/fundamentals/seo-starter-guide?hl=ja) |
| ページ体験 | 表示速度の指標、スマホ表示、HTTPS | [ページ エクスペリエンス](https://developers.google.com/search/docs/appearance/page-experience?hl=ja) |

文字数、見出しの数や順序、メタキーワードは、同じスターターガイドが「重要でない」と明記しているため物差しに入れていない。

## 手本になるサイト

22サイトのうち、Google の物差しに最もよく沿っていたのは次の7サイトで、すべて記事とパンくずの構造化データ、目次を備えている。

| サイト | 記事の構造化データ | 著者 | 日付（データ） | 画面の日付ラベル | 代替テキスト |
| --- | --- | --- | --- | --- | --- |
| [さくらのナレッジ](https://knowledge.sakura.ad.jp/51847/) | あり | 個人＋プロフィールへのリンク | 公開・更新 | 公開日 | 1/5 |
| [LISKUL](https://liskul.com/btob-marketing-2-60817) | あり | 個人、「この記事を書いた人」欄 | 公開・更新 | 最終更新日 | 13/17 |
| [SmartHR Mag](https://mag.smarthr.jp/hr-management/hr-development/daitokentaku-quota/) | あり | 個人＋執筆者ページ | 公開のみ | 公開日 | 7/12 |
| [マネーフォワード 会計の基礎知識](https://biz.moneyforward.com/accounting/basic/120/) | あり | 個人、監修者も表示 | 更新のみ | 更新日 | 5/16 |
| [freee](https://www.freee.co.jp/kb/kb-kaigyou/annual-income-freelance/) | あり | 組織 | 公開・更新 | 最終更新日 | 20/20 |
| [ドコモビジネス Bizon](https://www.ntt.com/bizon/ai-cyberattack.html) | あり | 組織（編集部） | 公開・更新 | 作成日 | 44/49 |
| [SORACOM 公式ブログ](https://blog.soracom.com/ja-jp/2026/09/14/iot-sim-transfer-communication-impact/) | あり | 個人＋著者ページ | 公開・更新 | 投稿日 | 2/5 |
| iot.softbank.jp | なし | 27記事中1記事のみ | メタタグに公開日 | ラベルなし | 74/283 |

代替テキストの列は「入っている枚数 / 本文エリアの画像枚数」で、リンク先の1記事の値（iot.softbank.jp は27記事の合計）。

- **著者の見せ方**の手本は、さくらのナレッジと LISKUL。
- **企業名義で出す場合**は、ドコモビジネスと freee の形が近い。
- **画像の扱い**は freee が最も揃っていて、全画像に代替テキスト・幅と高さ・遅延読み込みが入っている。

Google 自身の検索セントラルブログには記事の構造化データが入っていなかった。構造化データは推奨であって必須ではない、という公式の説明と一致する。

## iot.softbank.jp の現状

タイトル・説明文・正規URL・目次などの基本は全記事で揃っている一方、「誰が・いつ」を伝える要素と表示速度に欠けがある。

### できている点

| 項目 | 実測 |
| --- | --- |
| タイトルの固有性 | 56ページで重複なし |
| 説明文 | 記事27本すべてにあり |
| 正規URL | 56ページすべてで自分自身を指定 |
| 目次 | 記事27本すべてにあり |
| 大見出し（h1） | 記事27本すべてで1つ |
| スマホ対応・HTTPS | 56ページすべて対応 |
| サイトマップ | 56ページを掲載、存在しないURLは404を返す |

### 欠けている点

| 項目 | 実測 |
| --- | --- |
| 構造化データ | 56ページすべてで0件。パンくずは画面に出ているがデータ化されていない |
| 著者の表示 | 27記事中1記事のみ「この記事を書いた人」欄あり。残り26記事はなし |
| 日付のラベル | 27記事すべてで日付だけを表示。「公開日」などのラベルなし |
| 更新日 | メタタグには13記事分あるが（公開日より後の日付は5記事）、画面には0記事 |
| タイトルの不一致 | 16記事で title と h1 が別文言、15記事で og:title も別文言 |
| タイトルの長さ | 53〜72文字。末尾の「｜ソフトバンクのIoT Magazine｜ソフトバンクのIoT」が約30文字を占める |
| テキストの圧縮 | HTML 43KB・CSS 130KB・JS 120KB がすべて無圧縮 |
| キャッシュ | HTML・CSS・JS・画像のいずれにも保存期間の指定なし |
| 画像の重さ | 記事冒頭の画像が481KB、横2560px（1記事で計測） |
| 画像の幅と高さ | 本文エリアの画像283枚中38枚のみ指定 |
| 表示速度（スマホ） | 推定スコア51〜54、最大要素の表示9.9〜10.7秒、レイアウトのずれ0.181〜0.195（1記事を2回計測） |
| カテゴリとタグ | 記事上のカテゴリ名とタグがリンクになっていない |
| サービスページへのリンク | 1記事あたり平均1.15本、4記事は0本 |
| トップと記事一覧 | どちらも h1 なし。/blog/ と /business/ の説明文が同一、/news/ と /policy/ は説明文なし |
| http からの転送 | 一時的な転送（302）になっている |

著者欄は1記事ですでに使われているため、部品はテンプレートに存在する。代替テキストは283枚中74枚に入っており、本文エリアに限ると、重複を除いた37枚中18枚が空で、うち5枚は本文の図である。

不足点の全30項目と、記事27本それぞれの不足は別タブにまとめた：不足点の全一覧

## 改善点と優先順位

優先順位は「Google の公式文書に明記されているか」「全記事に一括で効くか」「手間が小さいか」の3点でつけた。上位5項目はテンプレートかサーバー設定の変更で全記事に反映される。

| 順位 | 直すこと | 現状 | 手間 |
| --- | --- | --- | --- |
| 1 | 記事とパンくずの構造化データを入れる | 56ページすべてで0件 | 小 |
| 2 | 著者欄を全記事に入れ、紹介ページへつなぐ | 27記事中1記事のみ | 中 |
| 3 | 日付に「公開日」「最終更新日」のラベルを付ける | ラベルなし、更新日は画面に出ていない | 小 |
| 4 | テキストの圧縮とキャッシュを有効にする | HTML・CSS・JS が無圧縮、保存期間の指定なし | 小 |
| 5 | 画像を軽くし、幅と高さを指定する | 冒頭画像481KB、幅・高さの指定は283枚中38枚 | 中 |
| 6 | タイトルを1本にそろえ、末尾を短くする | 16記事で title と h1 が別文言、末尾に約30文字の二重ブランド名 | 小 |
| 7 | カテゴリとタグをリンクにし、パンくずにカテゴリを入れる | どちらもただの文字 | 中 |
| 8 | 記事からサービスページへのリンクを増やす | 平均1.15本、4記事は0本 | 中 |
| 9 | トップと記事一覧に h1 を入れ、説明文の抜けと重複を直す | h1 なし2ページ、説明文なし2ページ、重複2ページ | 小 |
| 10 | http からの転送を恒久（301）にする | 一時的な転送（302） | 小 |

1〜3は検索結果での見え方と、内容の理解のされ方を良くする施策であり、Google は順位の上昇を保証していない。

順位表に入れていない小さな点として、説明文の長さがある。27記事で95〜316文字と幅があり、10記事が160文字を超える。Google は説明文を「通常は簡潔で1〜2文」としているため、長いものは短くする余地がある。

## 上位6項目の根拠と進め方

### 1. 構造化データ

記事テンプレートに「記事」と「パンくず」の2種類を入れる。Google は必須項目を設けず、推奨項目をできるだけ入れるよう求めている（[Article](https://developers.google.com/search/docs/appearance/structured-data/article?hl=ja)）。

- 記事：見出し、画像、公開日、更新日、著者の名前と紹介ページのURL、発行元
- パンくず：画面に出ている「トップ ＞ IoT Magazine ＞ 記事名」をそのままデータ化する
- 入れたあとは Google のリッチリザルト テストで読み取れることを確かめる

### 2. 著者欄

1記事で使われている「この記事を書いた人」欄を、残り26記事にも入れる。Google は著者を明確にし、経歴や専門分野が分かるページへつなぐことを勧めている（[有用で信頼性の高いコンテンツ](https://developers.google.com/search/docs/fundamentals/creating-helpful-content?hl=ja)）。

- 個人名で出すか、編集部名で出すかを決める必要がある
- どちらの場合も、紹介ページを1つ用意して著者欄からリンクする
- 画面の著者と構造化データの著者を一致させる
- 架空の名前や虚偽の経歴は使わない（Google が明確に禁じている）

### 3. 日付のラベル

日付の前に「公開日」を付け、更新した記事には「最終更新日」も並べる。Google は目立つ位置にラベル付きで出し、構造化データとそろえることを勧めている（[署名日](https://developers.google.com/search/docs/appearance/publication-dates?hl=ja)）。内容を実質的に変えていないのに日付だけ更新することは避ける。

### 4. 圧縮とキャッシュ

サーバー設定でテキストの圧縮を有効にし、CSS・JS・画像に保存期間を指定する。Google は表示速度の指標をランキングに使うと明記している（[ページ エクスペリエンス](https://developers.google.com/search/docs/appearance/page-experience?hl=ja)）。PageSpeed Insights の推定では、キャッシュの指定で約1.9MB、表示を止めている読み込みの見直しで約2.6秒を削減できる。

### 5. 画像

記事冒頭の画像を表示サイズに合わせて小さくし、すべての画像に幅と高さを指定する。幅と高さがないと読み込み中にレイアウトがずれる。計測したずれは0.181〜0.195で、良好の目安である0.1未満に収まっていない（[Web Vitals](https://web.dev/articles/vitals?hl=ja)）。

### 6. タイトル

title・h1・og:title を1つの文言にそろえ、末尾のブランド名を1つにする。Google は3つすべてを検索結果の見出しの材料にし、食い違うと自動で書き換えることがある（[タイトルリンク](https://developers.google.com/search/docs/appearance/title-link?hl=ja)）。

## 記事の構造化データの入れ方

記事テンプレートの `<head>` に次の2つのコードを入れ、記事ごとに値を差し替える。コードは実在の記事（[LTE Cat.1 bisとは？](https://iot.softbank.jp/blog/lte-cat1-bis-iot/)）の値で作ってあり、schema.org の検証ツールでエラー0・警告0を確認している。

### コード1：記事

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "mainEntityOfPage": "https://iot.softbank.jp/blog/lte-cat1-bis-iot/",
  "headline": "LTE Cat.1 bisとは？Cat.1・LTE-M・NB-IoTとの違いやIoT機器への採用ポイントを解説",
  "image": [
    "https://iot.softbank.jp/assets/images/blog/fig_blog-2026-0032_01-scaled.webp"
  ],
  "datePublished": "2026-11-25T10:00:00+09:00",
  "dateModified": "2026-11-26T18:31:27+09:00",
  "author": [
    {
      "@type": "Organization",
      "name": "ソフトバンク IoT Magazine",
      "url": "https://iot.softbank.jp/blog/"
    }
  ],
  "publisher": {
    "@type": "Organization",
    "name": "ソフトバンク株式会社",
    "url": "https://www.softbank.jp/"
  }
}
</script>
```

### コード2：パンくず

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "name": "トップ",
      "item": "https://iot.softbank.jp/"
    },
    {
      "@type": "ListItem",
      "position": 2,
      "name": "IoT Magazine",
      "item": "https://iot.softbank.jp/blog/"
    },
    {
      "@type": "ListItem",
      "position": 3,
      "name": "LTE Cat.1 bisとは？Cat.1・LTE-M・NB-IoTとの違いやIoT機器への採用ポイントを解説"
    }
  ]
}
</script>
```

### 記事ごとに差し替える値

| 項目 | 入れる値 | 今のページのどこにあるか | 注意 |
| --- | --- | --- | --- |
| mainEntityOfPage | 記事の正規URL | canonical タグ | そのまま使える |
| headline | 記事の大見出し | h1 | title と文言をそろえる（優先順位6） |
| image | 記事冒頭の画像のURL | og:image | 今は 3:2（2560×1707）の1種類。Google は 16:9・4:3・1:1 の3種類を勧めている。1枚でも有効 |
| datePublished | 公開日時 | article:published\_time | 今のメタタグは世界標準時（+00:00）で、指定としては正しい。日本時間（+09:00）で書くと画面の日付と見比べやすい |
| dateModified | 最終更新日時 | article:modified\_time | メタタグにあるのは13記事だけ。ない記事は公開日時と同じ値を入れる |
| author | 著者 | 著者欄（今は1記事のみ） | 名前だけを入れる。役職や「投稿者：」などの言葉は入れない |
| publisher | 発行元の会社 | なし | Google の推奨項目ではないが、著者名に会社名を混ぜないために分けて書く |
| パンくずの3番目 | 記事の大見出し | 画面のパンくず | 画面に出ているパンくずと同じ並びにする |

### 個人名で出す記事の著者

著者欄に個人名を出す記事では、author の中身を次の形に差し替える。url には、その人の紹介ページを入れる。

```json
{
  "@type": "Person",
  "name": "（著者の氏名）",
  "url": "https://iot.softbank.jp/blog/author/（著者ページ）/"
}
```

### 進め方

1. 著者の名義を決める。コード内の「ソフトバンク IoT Magazine」は、今のページの og:site\_name の表記を使った仮の値である。
2. 記事テンプレートに2つのコードを入れ、上の表の値を記事データから自動で差し込む。
3. 1記事だけ公開し、[リッチリザルト テスト](https://search.google.com/test/rich-results)でエラーがないことを確かめる。
4. サーチコンソールの URL 検査で、Google からページと画像が読めることを確かめる。
5. 全記事に広げる。反映には、Google が再び巡回するまで数日かかることがある。

### 注意点

- **画面と一致させる**：著者・日付・パンくずは、画面に表示されている内容と同じにする。画面の著者欄と日付ラベル（優先順位2・3）と同時に入れるのが安全。
- **カテゴリを足す場合**：パンくずにカテゴリを入れるときは、画面のパンくずとコード2の両方に同じ段を足す（優先順位7）。
- **既存の仕組みの確認**：今のメタタグの並び方は、WordPress 系の SEO プラグインが出す形に似ている。そうであれば、プラグイン側の構造化データの出力が止められているだけの可能性がある。これは外から見た推測で、確認はできていない。
- **検証の範囲**：schema.org の検証は書き方の確認であり、Google の検索結果での表示を保証するものではない。

## SEO と AIO の違い

Google の公式見解では、AI の回答に載るための最適化（AIO）は SEO と別物ではなく、SEO の一部である。根拠は Google のガイド「[Google 検索の生成 AI 機能向けにウェブサイトを最適化する](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide?hl=ja)」。

| 観点 | SEO | AIO |
| --- | --- | --- |
| 狙う場所 | 検索結果の一覧 | AI による概要や AI モードなど、AI が作る回答文とその出典リンク |
| 成果の形 | 順位とクリック | 回答の中で引用・リンクされること |
| Google の仕組み | コアのランキングシステムがページを順位づける | 同じランキングシステムで選んだページを AI が読み、回答を作る |
| 呼び名 | SEO | AIO、AEO、GEO など。Google の文書は AEO と GEO を挙げ、「SEO であることに変わりはない」としている |
| 測り方 | サーチコンソール | サーチコンソール（AI 機能での表示も確認できる） |

### Google が効くとしていること

- 独自性があり役に立つコンテンツを作る。Google は、ガイド内の他のどの提案よりも長期的に効くとしている
- ページがインデックスに登録され、スニペットが表示でき、クロールできる状態にする
- 重要な情報を正確かつ最新の状態に保つ
- ページ体験を良くする（どの端末でも適切に表示し、遅延を減らす）
- 重複コンテンツを減らす
- 高品質の画像や動画を添える

### Google が不要としていること

- llms.txt などの特別なファイルやマークアップを作ること
- AI が読みやすいようにコンテンツを細かく分割すること
- AI 向けに文章を書き換えること
- 自作自演の言及を集めること
- 構造化データに過剰に取り組むこと。生成 AI 検索に構造化データは必要ないと明記されている。ただしリッチリザルトのため、SEO の一部として使い続けることは勧められている

### iot.softbank.jp への当てはめ

- **優先順位表の施策はそのまま AI 機能の土台になる**。表示速度（優先順位4・5）は、AI 機能向けのガイドにも明記されている。
- **構造化データ（優先順位1）は検索結果での見え方のための施策**であり、AI の回答に載るために必要なものではない。
- **AI の回答に載るうえで最も効くとされるのは内容の独自性**で、この調査では評価していない。自社の技術者の知見や実例のように、他のサイトにない情報がどれだけあるかが分かれ目になる。
- **対象の範囲**：以上は Google 検索の AI 機能についての Google の説明である。ChatGPT など他社の AI サービスが出典をどう選ぶかは、この文書の対象外で、今回は確認していない。

## 直さなくてよい点

次の項目は Google の基準を満たしているか、Google が重要でないと明記しているため、手を入れる必要はない。

- 固有のタイトルと説明文、正規URL、目次、スマホ対応、HTTPS、サイトマップ、404の返し方
- 記事の文字数（Google は、魔法の文字数も最小・最大の文字数も存在しないと明記）
- 見出しの数や順序（Google 検索にとっては順番どおりでなくても問題ないと明記）

## この調査で分からないこと

この調査はページの作りを機械的に測ったもので、次の4点は範囲外にある。

- **内容の質**：独自性や役に立つかどうかは Google が最も重く見る点だが、機械では判定できないため評価していない。
- **実際の検索での状況**：どの語句で表示されているか、何ページが登録されているかはサーチコンソールでしか分からない。そこを見ると優先順位が入れ替わる可能性がある。
- **実ユーザーの速度データ**：Google 側に蓄積がなく、速度の数字は1記事の推定値である。比較サイトで速度を測れたのはドコモビジネス Bizon だけで、推定スコアは22だった。
- **比較サイトの全体像**：各サイト2本の抜き取りのため、サイト全体で同じとは限らない。

## 出典

Google 検索セントラルの公式文書（日本語版、2026年12月22日に取得）

- [SEO スターター ガイド](https://developers.google.com/search/docs/fundamentals/seo-starter-guide?hl=ja)
- [有用で信頼性の高い、ユーザー第一のコンテンツの作成](https://developers.google.com/search/docs/fundamentals/creating-helpful-content?hl=ja)
- [記事（Article）の構造化データ](https://developers.google.com/search/docs/appearance/structured-data/article?hl=ja)
- [Google 検索で署名日に影響を与える](https://developers.google.com/search/docs/appearance/publication-dates?hl=ja)
- [タイトルリンク](https://developers.google.com/search/docs/appearance/title-link?hl=ja)
- [スニペット](https://developers.google.com/search/docs/appearance/snippet?hl=ja)
- [ページ エクスペリエンス](https://developers.google.com/search/docs/appearance/page-experience?hl=ja)
- [Web Vitals（web.dev）](https://web.dev/articles/vitals?hl=ja)

* [Google 検索の生成 AI 機能向けにウェブサイトを最適化する](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide?hl=ja)
* [パンくずリストの構造化データ](https://developers.google.com/search/docs/appearance/structured-data/breadcrumb?hl=ja)
* [構造化データの一般的なガイドライン](https://developers.google.com/search/docs/appearance/structured-data/sd-policies?hl=ja)
* [サイト名](https://developers.google.com/search/docs/appearance/site-names?hl=ja)
* [ファビコン](https://developers.google.com/search/docs/appearance/favicon-in-search?hl=ja)
* [画像の SEO](https://developers.google.com/search/docs/appearance/google-images?hl=ja)
* [リンクに関するベスト プラクティス](https://developers.google.com/search/docs/crawling-indexing/links-crawlable?hl=ja)
* [重複 URL の統合](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls?hl=ja)
* [schema.org の検証ツール](https://validator.schema.org/)（構造化データのコードの確認に使用）

計測に使ったもの

- [iot.softbank.jp のサイトマップ](https://iot.softbank.jp/sitemap.xml)に載っている56ページの HTML
- [PageSpeed Insights](https://pagespeed.web.dev/) のスマホ計測（対象記事：[LTE Cat.1 bisとは？](https://iot.softbank.jp/blog/lte-cat1-bis-iot/)）
- 比較サイトの記事は「手本になるサイト」の表のリンク先
