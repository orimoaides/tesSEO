# 根拠にした文書（Google 公式・WordPress 公式）

スライドの最後の2ページと同じ内容です。文書そのものの写しは入れていません。リンク先を読んでください。

## 68. `sources-g`

出典 ／ developers.google.com/search/docs（2026年12月22日に確認）

**根拠にした Google の公式文書 12本**

パンくずリストの構造化データ <https://developers.google.com/search/docs/appearance/structured-data/breadcrumb?hl=ja>（項目1・8）
パンくずのデータの書き方と、必須の項目

ページネーション <https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading?hl=ja>（項目2・9）
2ページ目以降にも固有のURLを付け、リンクでたどれるようにする

署名日 <https://developers.google.com/search/docs/appearance/publication-dates?hl=ja>（項目3）
見える位置に日付を出し、公開日・更新日のラベルを付ける

リンク <https://developers.google.com/search/docs/crawling-indexing/links-crawlable?hl=ja>（項目4・9）
Google がたどれるのは、href のある a 要素のリンク

Core Web Vitals <https://developers.google.com/search/docs/appearance/core-web-vitals?hl=ja>（項目5）
表示の速さの指標。最大の要素の表示は2.5秒以内が良好

タイトルリンク <https://developers.google.com/search/docs/appearance/title-link?hl=ja>（項目6・7・12）
題名はページごとに固有にし、サイト名は簡潔に入れる

SEO スターターガイド <https://developers.google.com/search/docs/fundamentals/seo-starter-guide?hl=ja>（項目6）
内容の分かるURLと見出しで、ページの中身を伝える

スニペット <https://developers.google.com/search/docs/appearance/snippet?hl=ja>（項目7・12）
説明文はページごとに固有に書く。長さの決まりはない

Article の構造化データ <https://developers.google.com/search/docs/appearance/structured-data/article?hl=ja>（項目8）
記事のデータに入れる題名・画像・日付・著者

画像の SEO <https://developers.google.com/search/docs/appearance/google-images?hl=ja>（項目10・11）
説明文（alt）の書き方、内容の分かるファイル名、出し分け

リダイレクト <https://developers.google.com/search/docs/crawling-indexing/301-redirects?hl=ja>（運用ルール7）
URLを変えるときは、恒久的な転送を使う

スパムに関するポリシー <https://developers.google.com/search/docs/essentials/spam-policies?hl=ja>（障害の一覧）
改ざんされたページは、ポリシーの対象になる

SEO の課題と投稿のルール ｜ iot.softbank.jp ｜ 2026年12月22日に測定

## 69. `sources-wp`

出典 ／ wordpress.org（2026年12月22日に確認）

**WordPress の動きの根拠にした公式文書 13本**

Responsive Images <https://developer.wordpress.org/apis/responsive-images/>：画像の出し分け

Handling of big images in 5.3 <https://make.wordpress.org/core/2019/10/09/introducing-handling-of-big-images-in-wordpress-5-3/>：2560px への縮小

Lazy-loading images in 5.5 <https://make.wordpress.org/core/2020/07/14/lazy-loading-images-in-5-5/>：幅と高さ、遅延読み込み

Image performance enhancements in 6.3 <https://make.wordpress.org/core/2023/07/13/image-performance-enhancements-in-wordpress-6-3/>：優先読み込み

WebP in Core for 6.1 <https://make.wordpress.org/core/2022/09/11/webp-in-core-for-6-1/>：WebP への自動変換の取りやめ

Settings Reading Screen <https://wordpress.org/documentation/article/settings-reading-screen/>：検索エンジンに見せない設定

Prevent search engines indexing sites <https://make.wordpress.org/core/2019/09/02/changes-to-prevent-search-engines-indexing-sites/>：noindex の出力

Changes to attachment pages <https://make.wordpress.org/core/2023/10/16/changes-to-attachment-pages/>：添付ファイルのページ

Template Hierarchy <https://developer.wordpress.org/themes/basics/template-hierarchy/>：一覧ページの種類

WP_Query <https://developer.wordpress.org/reference/classes/wp_query/>：一覧のページ番号

sanitize_title_with_dashes <https://developer.wordpress.org/reference/functions/sanitize_title_with_dashes/>：URLの末尾の作られ方

Cron <https://developer.wordpress.org/plugins/cron/>：予約投稿の仕組み

Upgrading WordPress <https://developer.wordpress.org/advanced-administration/upgrade/upgrading/>：自動更新

WordPress のソースコード：「ソース読み」の項目

「ソース読み」は WordPress のソースコードを読んで分かったことで、実際のサイトでは試していません。 WP_Query の文書は、12月22日の再確認でページが読み込めず、記述を確かめ直せていません。 WebP への自動変換の取りやめは、その記事のコメント欄にある開発者の発言が根拠です。

SEO の課題と投稿のルール ｜ iot.softbank.jp ｜ 2026年12月22日に測定
