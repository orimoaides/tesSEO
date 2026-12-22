# WordPress 運用の SEO ルールとチェックリスト（iot.softbank.jp）

> **この文書は作成時点（2026年12月22日）のままです。** あとの測り直しで変わった点は [docs/limits.md](../docs/limits.md) の「訂正の履歴」にあります。いちばん新しい内容は `deliverables/` の PDF と [docs/slides_text.md](../docs/slides_text.md) です。文中の「*Image: …*」は元の文書にあった画像の位置で、同じ画面は PDF と `build/deckbuild/img/` にあります。


Dec 22, 2026

## 前提：今のサイトは WordPress で管理されている

iot.softbank.jp は、WordPress で記事を管理し、できあがったページをファイルとして書き出して公開している作りだと判断しました。外から見える痕跡が3つあります。管理画面は見ていません。

| 痕跡 | 見えたもの |
| --- | --- |
| 画像のファイル名 | 記事の画像99種類のうち42種類に、WordPress が自動で作る別サイズの印（-scaled、-300x200、-1024x683）が付いている |
| 存在しないページの応答 | WordPress に特有の応答ヘッダーが返る（1984年の日付が入った expires と、shortlink） |
| 通常ページの応答 | 記事まわりの36ページは、最終更新時刻がすべて2026年12月22日の15時台（日本時間）。ファイルをそのまま返す形で、開くたびに WordPress が作るページではない |

この作りだと、WordPress の標準の動きのうち、次の2つは当てはまらないことがあります。

- **開いたときに動く機能**：ページ送り、URLを変えたときの自動転送などは、書き出されたページでは働かないことがあります。
- **公開のタイミング**：公開や修正が画面に出るのは、書き出しが走ったあとです。

判断が違っていた場合は、「WordPress で起きやすい SEO の障害」の章の「WordPress の動き」の列だけが変わります。チェックリストとルールはそのまま使えます。

## 使い方

チェックリストは3つあり、使う人と使う時が違います。

| チェックリスト | 使う人 | いつ |
| --- | --- | --- |
| 記事を入れるたび | 記事を書く人、入稿する人 | 公開ボタンを押す前 |
| 公開・改修のとき | サイトを管理する人、制作側 | 新しいサイトを公開する日、作りを変えた日 |
| 月1回の点検 | サイトを管理する人 | 毎月1回 |

各項目の根拠は「運用ルール」と「WordPress で起きやすい SEO の障害」の章にあります。数値の目安（200KB など）は案で、Google が決めた数字ではありません。

## 記事を入れるたびのチェックリスト

公開ボタンを押す前に、上から順に確かめます。22項目あります。

### 画像

- [ ] 横幅は1600px以内にした（案）。撮った写真や作った図を、元の大きさのまま入れていない
- [ ] 形式は WebP にした。容量は1枚200KB以内（案）で、書き出したあとに容量を見た
- [ ] ファイル名は半角の英数字・ハイフン・アンダーバーだけにした。決まりの形（fig\_blog-年-記事番号\_連番）に合っている
- [ ] 本文の図すべてに、図の説明文（代替テキスト）を入れた。図が伝える内容を1文で書いた
- [ ] 文字の多い図は、同じ内容を本文にも書いた
- [ ] 先頭の画像（アイキャッチ）を設定した

### 題名と説明文

- [ ] 大見出し（記事のタイトル）を先に決めた
- [ ] 検索結果用の題名とSNS用の題名に、大見出しと同じ文を入れた。変える場合は理由を言える
- [ ] 題名にサイト名を手で入れていない。サイト名はテンプレートが付ける
- [ ] 説明文を1〜2文で書いた。本文の冒頭をそのまま貼っていない
- [ ] 説明文が、ほかの記事と同じ文になっていない

### URL と分類

- [ ] URLの末尾（スラッグ）を、半角の英小文字とハイフンで付けた。日本語のままにしていない
- [ ] カテゴリを1つ選んだ。「未分類」になっていない
- [ ] タグは今ある11種類から2〜3個選んだ。新しいタグが要るときは、作る前に相談する

### 本文

- [ ] 本文の中で大見出し（H1）を使っていない。見出しは H2 から始めた
- [ ] 内容が近い自社の記事へ、1本以上リンクした
- [ ] リンクの文字は「こちら」ではなく、行き先が分かる言葉にした
- [ ] 「この記事に関連するソリューション」を1つ以上設定した
- [ ] 外部の資料を引いた箇所に、出典へのリンクを付けた

### 日付と公開

- [ ] 既存の記事を直すときは、誤字の直しか内容の更新かを先に決めた。更新日を出すのは内容の更新だけ
- [ ] 公開した記事のURLは変えていない。変える必要があるときは、管理する人に転送を頼む
- [ ] 公開後に実際のページをスマホとPCで開き、画像・題名・日付を目で見た。予約投稿は、その日時に出たかを見た

## 運用ルール

記事を入れる人が守る決まりを12個にまとめました。「なぜ」の列は、2026年12月22日に今のサイトを測った結果です。

| 番号 | ルール | なぜ | 確かめ方 | 根拠 |
| --- | --- | --- | --- | --- |
| 1 | 画像は横1600px以内・WebP・200KB以内で入れる（数値は案） | 記事27本のうち12本で、先頭の画像が200KBを超えている。最大は1,668KB | 書き出したファイルの容量を見る | [画像の SEO](https://developers.google.com/search/docs/appearance/google-images?hl=ja)、[Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals?hl=ja) |
| 2 | 画像のファイル名は半角の英数字にし、決まりの形にそろえる | 決まりの形から外れた名前が8種類ある。1つは全角のマイナス記号が入っている | アップロード前にファイル名を見る | [画像の SEO](https://developers.google.com/search/docs/appearance/google-images?hl=ja) |
| 3 | 本文の図には、図の説明文を必ず入れる。飾りの画像は空でよい | 本文の図13枚のうち5枚が空。1枚は図の中身と合っていない | 記事の編集画面で、図を選んで説明文の欄を見る | [画像の SEO](https://developers.google.com/search/docs/appearance/google-images?hl=ja) |
| 4 | 大見出しを先に決め、題名とSNS用の題名には同じ文を入れる | 27記事のうち16記事で、題名と大見出しが別の文 | 公開後のページで、タブに出る題名と大見出しを見比べる | [タイトルリンク](https://developers.google.com/search/docs/appearance/title-link?hl=ja) |
| 5 | 説明文は記事ごとに1〜2文で書く。本文の冒頭を貼らない | 10記事が160文字を超え、最長は316文字 | 説明文の欄の文の数を数える | [スニペット](https://developers.google.com/search/docs/appearance/snippet?hl=ja) |
| 6 | URLの末尾は英小文字とハイフンで付ける | 今の27記事はすべて守れている。続けるための決まり | 公開前にURLの欄を見る | [スターターガイド](https://developers.google.com/search/docs/fundamentals/seo-starter-guide?hl=ja) |
| 7 | 公開した記事のURLは変えない。変えるときは転送を先に決める | 変えると、元のURLへのリンクや検索結果からたどれなくなる | 変更後に元のURLを開き、新しいURLに移るかを見る | [リダイレクト](https://developers.google.com/search/docs/crawling-indexing/301-redirects?hl=ja) |
| 8 | カテゴリは今ある7つから1つ、タグは今ある11種類から選ぶ。増やすときは管理する人が決める | 記事が1本しかないカテゴリが3つ、タグが2つある | 月1回、カテゴリとタグごとの記事数を見る | [スターターガイド](https://developers.google.com/search/docs/fundamentals/seo-starter-guide?hl=ja) |
| 9 | 更新日を出すのは、内容を更新したときだけにする | 更新日の情報が入っている13記事のうち、公開日より後の日付は5記事だけ | 誤字の直しのあとで、画面の更新日が変わっていないかを見る | [署名日](https://developers.google.com/search/docs/appearance/publication-dates?hl=ja) |
| 10 | 記事には、内容が近い記事と事業ページへのリンクを入れる | 本文からほかの記事へのリンクがない記事が20本、事業ページへのリンクがない記事が4本 | 公開前に、本文とソリューションの欄のリンクを数える | [リンク](https://developers.google.com/search/docs/crawling-indexing/links-crawlable?hl=ja) |
| 11 | リンクの文字は、行き先が分かる言葉にする | Google はリンクの文字を、リンク先の内容を知る手がかりにする | 「こちら」「詳しくは」だけのリンクがないかを見る | [リンク](https://developers.google.com/search/docs/crawling-indexing/links-crawlable?hl=ja) |
| 12 | 公開したら、実際のページをスマホとPCで開いて見る | 公開されるページは書き出されたファイルで、編集画面の見た目と同じとは限らない | 画像・題名・日付の3つを目で見る | このサイトの作りによる |

2番のファイル名について、Google は管理番号よりも内容が分かる短い名前を勧めています。今の決まり（fig\_blog-2026-0023\_02 の形）は管理番号だけなので、「fig\_blog-2026-0023\_02-migration-steps」のように内容を表す英単語を足す案があります。すでに入っている画像の名前は変えなくて構いません。

## WordPress で起きやすい SEO の障害

WordPress の標準の動きが原因で起きやすい障害を、16個にまとめました。「WordPress の動き」は WordPress の公式文書かソースコードで確かめた内容で、プラグインを入れていない状態の話です。「ソース読み」と書いたものは、ソースコードを読んで分かったことで、実際の管理画面では試していません。

### 画像

| 起きること | WordPress の動き | 防ぎ方 | このサイトの今 |
| --- | --- | --- | --- |
| 大きい画像がそのまま表示される | 画像を入れると、幅の違う別サイズを自動で作る。2560pxを超える画像は2560pxに縮めた「-scaled」を元の画像の代わりに使う（[出典](https://make.wordpress.org/core/2019/10/09/introducing-handling-of-big-images-in-wordpress-5-3/)）。容量（KB）の上限はなく、WebP への変換も標準ではしない（[出典](https://make.wordpress.org/core/2022/09/11/webp-in-core-for-6-1/)） | 入れる前に軽くする。テンプレートで別サイズを出し分ける | 先頭の画像27本のうち10本が -scaled（横2560px）。1記事で確かめると、-scaled は472KBで、同じ画像の幅768px版（61KB）と幅1024px版（106KB）が既にサーバーにあった |
| 出し分け・幅と高さ・遅延読み込み・優先読み込みの指定が出ない | 標準の出力を通した画像にだけ、これらの指定を自動で付ける。本文の画像は「wp-image-番号」という印が付いたものが対象（[出し分け](https://developer.wordpress.org/apis/responsive-images/)、[幅と高さ・遅延読み込み](https://make.wordpress.org/core/2020/07/14/lazy-loading-images-in-5-5/)、[優先読み込み](https://make.wordpress.org/core/2023/07/13/image-performance-enhancements-in-wordpress-6-3/)） | テンプレートで標準の出力を使う。書き出しのあとに指定と印が残っているかを見る | 記事内の画像256個のうち、幅と高さの指定があるのは11個、遅延読み込みは1個。先頭の画像27本は、どれも画像の場所と説明文だけ。「wp-image-番号」の印は0件 |
| メディア一覧で図の説明文を直しても、記事に反映されない | 本文の画像の説明文は、記事に入れた時点で記事の側に写される。あとからメディア一覧で直しても、入れ済みの記事は変わらない（ソース読み、[関連する報告](https://github.com/WordPress/gutenberg/issues/56135)） | 説明文は、記事の編集画面で図を選んで直す | 説明文が空の図5枚と、中身と合わない1枚がある |
| 図の説明文の入れ忘れに気づけない | 公開前の確認にも、サイトの状態を調べる機能にも、説明文が空かどうかの検査はない（ソース読み） | チェックリストで確かめる。「仕組みで守る」の章の方法を検討する | 上と同じ |
| 日本語や記号の入ったファイル名がURLになる | ファイル名は、一部の記号を除いてそのまま使われる。日本語も残る（ソース読み） | 半角の英数字で名前を付けてから入れる | 全角のマイナス記号が入った名前が1件ある |

### 検索に出る・出ない

| 起きること | WordPress の動き | 防ぎ方 | このサイトの今 |
| --- | --- | --- | --- |
| サイト全体が検索に出なくなる | 「設定 ＞ 表示設定」の「検索エンジンがサイトをインデックスしないようにする」にチェックがあると、全ページに「登録しないで」の指定（noindex）が出る（[設定画面](https://wordpress.org/documentation/article/settings-reading-screen/)、[仕組み](https://make.wordpress.org/core/2019/09/02/changes-to-prevent-search-engines-indexing-sites/)） | 公開する日にチェックを外す。月1回ソースを見る | 問題なし。記事まわりの35ページは「登録してよい」の指定 |
| 説明文と検索エンジン向けのデータが出ない | WordPress 本体は、説明文も構造化データも出力しない。テーマかプラグインが出す（ソース読み） | テンプレートかプラグインで出す。入力欄を用意する | 説明文は /news/ と /policy/ で空。構造化データは56ページすべてで0件 |
| 使っていない一覧ページが自動で増える | カテゴリ・タグ・著者・日付ごとの一覧ページ用の型がある（[出典](https://developer.wordpress.org/themes/basics/template-hierarchy/)）。管理画面に、著者別と日付別を止める設定はない（ソース読み）。添付ファイルのページは、6.4以降に作ったサイトでは無効（[出典](https://make.wordpress.org/core/2023/10/16/changes-to-attachment-pages/)） | 使わない種類は書き出さない | サイトマップにあるのはカテゴリの一覧7つだけ。ほかの種類のURLは試していない |
| 一覧の2ページ目が1ページ目と同じ内容になる | 固定ページに独自の一覧を置く場合、ページ番号を一覧の取得に渡す必要がある（[リファレンス](https://developer.wordpress.org/reference/classes/wp_query/)。今回、このページは再確認できなかった） | テンプレートでページ番号を渡す。2ページ目のURLを開いて確かめる | /blog/page/2/ と /blog/page/3/ が /blog/ と同じ内容。原因がこれかどうかは、外からは断定できない |

### URL

| 起きること | WordPress の動き | 防ぎ方 | このサイトの今 |
| --- | --- | --- | --- |
| URLを変えると元のURLが切れる | 投稿のURLの末尾を変えると、元のURLを覚えて新しいURLへ転送する。固定ページとカテゴリ・タグは対象外（ソース読み）。書き出したファイルで公開している場合、この転送が働くとは限らない | 公開後は変えない。変えるときは転送を設定する | 外からは分からない |
| 日本語の長いURLになる | URLの末尾を空のままにすると題名から作られ、日本語は「%E3…」の長い符号になる（[出典](https://developer.wordpress.org/reference/functions/sanitize_title_with_dashes/)） | 英小文字とハイフンで手で付ける | 問題なし。27記事すべて英字 |
| URLの形を変えると全記事のURLが変わる | 「設定 ＞ パーマリンク」を変えると全記事のURLが変わる。旧URLと新URLの対応表は保存されない（ソース読み） | 変えない。変えるときは転送表を作る | 外からは分からない |

### 日付・題名・公開

| 起きること | WordPress の動き | 防ぎ方 | このサイトの今 |
| --- | --- | --- | --- |
| 誤字を直しただけで更新日が変わる | 記事を保存するたびに、更新日時が今の時刻になる。変えずに保存する標準の方法はない（ソース読み） | 画面に出す更新日は、内容を更新した日を別の欄で持つ | 更新日の情報が入っている13記事のうち、公開日より後の日付は5記事 |
| 予約投稿が時刻どおりに出ない | 予約投稿は、サイトが開かれたときに動く仕組みで公開される（[出典](https://developer.wordpress.org/plugins/cron/)）。書き出しで公開するサイトでは、書き出しの時刻にも左右される | 予約した記事は、翌日に出たかを見る | 外からは分からない |
| 更新をためて、改ざんされる | 小さな更新は自動で入る（[出典](https://developer.wordpress.org/advanced-administration/upgrade/upgrading/)）。プラグインやテーマは設定による。改ざんされたページは、Google の[スパムに関するポリシー](https://developers.google.com/search/docs/essentials/spam-policies?hl=ja)の対象になる | 月1回、更新がたまっていないかを見る | 外からは分からない |
| 題名にサイト名が2回入る | 題名は「記事名 – サイト名」の形で WordPress が組み立てる。テーマやプラグインがさらにサイト名を足すと二重になる（ソース読み） | 題名を組み立てる場所を1か所にする | 34ページで「ソフトバンクのIoT」が2回入っている。原因がこれかどうかは、外からは断定できない |

## 公開・改修のときのチェックリスト

新しいサイトを公開する日と、作りを変えた日に、サイトを管理する人と制作側が確かめます。21項目あります。

### 検索エンジンに見せる設定

- [ ] 管理画面の「設定 ＞ 表示設定」で、「検索エンジンがサイトをインデックスしないようにする」のチェックが外れている
- [ ] 公開したページのソースに noindex が入っていない
- [ ] テスト用のサイトは、検索エンジンに見せない設定か、パスワードで守られている
- [ ] robots.txt がサイトマップの場所を指していて、画像や CSS を止めていない

### URL

- [ ] URL の形（パーマリンク設定）を変えていない。変える場合は、旧URLから新URLへの転送表を作った
- [ ] 旧URLからの転送は恒久的な転送（301）で、一時的な転送（302）になっていない
- [ ] カテゴリやタグのURLを変えた場合、転送を手で設定した
- [ ] 正規URL（canonical）が全ページに入っていて、そのページ自身を指している
- [ ] 一覧の2ページ目のURLを開くと、2ページ目の記事が出る。使わないURLは「見つかりません」（404）を返す

### 題名・説明文・検索エンジン向けのデータ

- [ ] 題名に入るサイト名が1回だけになっている
- [ ] 一覧・お知らせ・ポリシーを含む全ページに、説明文が入っている
- [ ] 記事ページに「記事」と「パンくず」のデータが入っていて、Google のリッチリザルト テストで検出される
- [ ] 画面の日付にラベルが付いていて、データの日付と同じ値になっている

### 画像と速度

- [ ] 先頭の画像に、画面幅ごとの出し分け・幅と高さ・優先読み込みの指定が出ている
- [ ] 本文の画像に、幅と高さの指定が出ている
- [ ] サーバーで圧縮とキャッシュが有効になっている
- [ ] PageSpeed Insights でスマホの記事ページを測り、表示完了が2.5秒以内か見た

### サイトマップと書き出し

- [ ] サイトマップに公開中の記事がすべて入っていて、下書きやテスト用のページが入っていない
- [ ] Search Console にサイトマップを送信した
- [ ] 書き出しのあと、新しい記事・一覧・サイトマップの3つが更新されているのを見た
- [ ] 使わない自動ページ（著者別、日付別、添付ファイルのページ）が公開されていない

## 月1回の点検チェックリスト

サイトを管理する人が、毎月1回確かめます。11項目あります。

- [ ] Search Console の「ページ」で、登録されていないページとその理由を見た
- [ ] サイトマップのURLの数と、公開中のページの数が合っている（2026年12月22日は35件：記事27、カテゴリ7、一覧1）
- [ ] その月に入れた記事の先頭の画像に、200KBを超えたものがない
- [ ] その月に入れた記事に、説明文が空の図がない
- [ ] 題名や説明文が、ほかのページと同じになっているページがない
- [ ] リンク先が見つからないリンクがない
- [ ] 予約投稿で、出ていない記事がない
- [ ] 記事1本を PageSpeed Insights で測り、前の月と比べた
- [ ] 記事1本を Google のリッチリザルト テストにかけた
- [ ] WordPress 本体・プラグイン・テーマの更新がたまっていない
- [ ] 記事が1本しかないカテゴリとタグを見直した（今はカテゴリ3つ、タグ2つ）

## 仕組みで守る

人が守るルールは、忙しいと抜けます。次の8つは仕組みに置き換えられます。効果がいちばん大きいのは1番です。どれを入れるかは、制作側と相談して決めます。

| 番号 | 守りたいこと | 仕組み | 補足 |
| --- | --- | --- | --- |
| 1 | 先頭の画像を、画面の幅に合った大きさで出す | テンプレートを、WordPress の標準の画像出力に変える | 別サイズは既にサーバーにあるので、画像の入れ直しは要らない。1記事で確かめた例では、スマホに届く画像が472KBから61KB（幅768px版）になる |
| 2 | 重い画像を入れさせない | アップロードのときに、決めた容量と横幅を超えた画像を止める | WordPress 本体にこの設定はなく、追加の作り込みかプラグインが要る |
| 3 | 図の説明文の入れ忘れをなくす | 公開前に、説明文が空の図があれば知らせる | WordPress 本体にこの検査はない |
| 4 | 題名と大見出しをそろえる | 題名の欄を空にすると、大見出しがそのまま使われる設定にする | 変えたい記事だけ、欄に入力する |
| 5 | 説明文の入れ忘れをなくす | 説明文の欄を必須にする。文字数を欄の横に出す | Google に文字数の決まりはないので、目安として出す |
| 6 | 更新日を正しく出す | 「内容を更新した日」の入力欄を作り、画面と検索エンジン向けのデータにはその欄の値を使う | WordPress の更新日時は、保存するたびに変わる |
| 7 | カテゴリとタグを増やしすぎない | 新しく作れる人を、権限の設定で絞る | 記事を入れる人は、今あるものから選ぶ |
| 8 | 公開後の状態を見張る | 書き出しのあとに、新しい記事を自動で開き、画像の容量・空の説明文・題名の重複・「登録しないで」の指定を数える | このレポートの数字は、同じ考え方の点検で出したもの |

## 制作側に確かめたいこと

外からは分からず、管理画面や設定を見られる人に確かめたい点が10個あります。

1. 公開しているページは、WordPress から書き出したファイルか。書き出しはいつ走るか（公開のたびか、決まった時刻か）。
2. 先頭の画像を出しているテンプレートを、WordPress の標準の画像出力に変えられるか。
3. 題名・SNS用の題名・説明文は、どの入力欄から出ているか。題名の末尾のサイト名は、どこで付けているか。
4. 記事一覧のページ送り（/blog/?listpage=2 と /blog/page/2/）は、どう作られているか。
5. 記事のURLを変えたとき、元のURLは新しいURLへ転送されるか。
6. 更新日のデータはどこから来ているか。27記事のうち13記事にだけ入っている理由は何か。
7. 予約投稿を使っているか。使っている場合、書き出しとの順番はどうなっているか。
8. 著者別・日付別・タグ別・添付ファイルのページは、書き出されているか。
9. アップロードする画像に、容量と横幅の上限を付けられるか。
10. WordPress 本体・プラグイン・テーマの更新は、誰がいつ行っているか。

## 根拠と限界

WordPress の動きは WordPress の公式文書とソースコード、SEO の判断は Google 検索セントラルの公式文書を根拠にしました。2026年12月22日に確認しています。

### 限界

- **管理画面は見ていません**：WordPress で管理されているという判断は、公開ページに残る痕跡からのものです。
- **「ソース読み」の項目**：WordPress のソースコードを読んで分かったことで、実際のサイトでは試していません。
- **出典の再確認**：リンクを付けた WordPress の文書13本をもう一度開き、12本で記述を確かめました。WP\_Query のリファレンス1本は、ページが読み込めず再確認できていません。WebP への自動変換の取りやめは、その記事のコメント欄にある開発者の発言が根拠です。
- **別サイズの画像**：サーバーにあることを確かめたのは1記事だけです。
- **プラグイン**：どのプラグインが入っているかは調べていません。特定のプラグインは勧めていません。

### WordPress の公式文書

- [Responsive Images](https://developer.wordpress.org/apis/responsive-images/)（画像の出し分け）
- [Introducing handling of big images in WordPress 5.3](https://make.wordpress.org/core/2019/10/09/introducing-handling-of-big-images-in-wordpress-5-3/)（2560px への縮小）
- [Lazy-loading images in 5.5](https://make.wordpress.org/core/2020/07/14/lazy-loading-images-in-5-5/)（幅と高さ、遅延読み込み）
- [Image performance enhancements in WordPress 6.3](https://make.wordpress.org/core/2023/07/13/image-performance-enhancements-in-wordpress-6-3/)（優先読み込み）
- [WebP in Core for 6.1](https://make.wordpress.org/core/2022/09/11/webp-in-core-for-6-1/)（WebP への自動変換の取りやめ）
- [Settings Reading Screen](https://wordpress.org/documentation/article/settings-reading-screen/)（検索エンジンに見せない設定）
- [Changes to prevent search engines indexing sites](https://make.wordpress.org/core/2019/09/02/changes-to-prevent-search-engines-indexing-sites/)（noindex の出力）
- [Changes to attachment pages](https://make.wordpress.org/core/2023/10/16/changes-to-attachment-pages/)（添付ファイルのページ）
- [Template Hierarchy](https://developer.wordpress.org/themes/basics/template-hierarchy/)（一覧ページの種類）
- [WP\_Query](https://developer.wordpress.org/reference/classes/wp_query/)（一覧のページ番号。再確認できず）
- [sanitize\_title\_with\_dashes](https://developer.wordpress.org/reference/functions/sanitize_title_with_dashes/)（URLの末尾の作られ方）
- [Cron](https://developer.wordpress.org/plugins/cron/)（予約投稿の仕組み）
- [Upgrading WordPress](https://developer.wordpress.org/advanced-administration/upgrade/upgrading/)（自動更新）
- [WordPress のソースコード](https://github.com/WordPress/wordpress-develop/tree/trunk/src)（「ソース読み」の項目）

### Google の公式文書

- [画像の SEO](https://developers.google.com/search/docs/appearance/google-images?hl=ja)
- [Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals?hl=ja)
- [タイトルリンク](https://developers.google.com/search/docs/appearance/title-link?hl=ja)
- [スニペット](https://developers.google.com/search/docs/appearance/snippet?hl=ja)
- [署名日](https://developers.google.com/search/docs/appearance/publication-dates?hl=ja)
- [リンク](https://developers.google.com/search/docs/crawling-indexing/links-crawlable?hl=ja)
- [リダイレクト](https://developers.google.com/search/docs/crawling-indexing/301-redirects?hl=ja)
- [スターターガイド](https://developers.google.com/search/docs/fundamentals/seo-starter-guide?hl=ja)
- [スパムに関するポリシー](https://developers.google.com/search/docs/essentials/spam-policies?hl=ja)
