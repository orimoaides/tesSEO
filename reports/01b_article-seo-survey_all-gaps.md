# 不足点の全一覧

> **この文書は作成時点（2026年12月22日）のままです。** あとの測り直しで変わった点は [docs/limits.md](../docs/limits.md) の「訂正の履歴」にあります。いちばん新しい内容は `deliverables/` の PDF と [docs/slides_text.md](../docs/slides_text.md) です。文中の「*Image: …*」は元の文書にあった画像の位置で、同じ画面は PDF と `build/deckbuild/img/` にあります。


iot.softbank.jp で Google の公式文書に照らして不足している点は30項目あり、うち23項目は優先順位表の10項目のどれかに含まれる。残り7項目は影響の小さい追加の指摘である。計測日は2026年12月22日、対象はサイトマップ上の全56ページ（記事27本）。

## サイト全体の不足

「優先順位」の列は、レポート本体の優先順位表の番号を指す。「—」は順位表に入れていない小さな点。

| 分類 | 不足していること | 実測 | Google の根拠 | 優先順位 |
| --- | --- | --- | --- | --- |
| 構造化データ | 記事の構造化データがない | 27記事すべて | [Article](https://developers.google.com/search/docs/appearance/structured-data/article?hl=ja) | 1 |
| 構造化データ | パンくずの構造化データがない | 56ページすべて。パンくず自体は記事の画面に表示されている | [パンくずリスト](https://developers.google.com/search/docs/appearance/structured-data/breadcrumb?hl=ja) | 1 |
| 構造化データ | トップページにサイト名の構造化データがない | 0件。og:site\_name は設定済み | [サイト名](https://developers.google.com/search/docs/appearance/site-names?hl=ja) | — |
| 著者と日付 | 著者欄がない | 27記事中26記事 | [有用で信頼性の高いコンテンツ](https://developers.google.com/search/docs/fundamentals/creating-helpful-content?hl=ja) | 2 |
| 著者と日付 | 著者の紹介ページがない | 著者ページへのリンクは全記事で0件 | [有用で信頼性の高いコンテンツ](https://developers.google.com/search/docs/fundamentals/creating-helpful-content?hl=ja) | 2 |
| 著者と日付 | 日付にラベルがない | 27記事すべて | [署名日](https://developers.google.com/search/docs/appearance/publication-dates?hl=ja) | 3 |
| 著者と日付 | 更新日が画面に出ていない | 27記事すべて。データ上は13記事に更新日があり、うち5記事は公開日と別の日 | [署名日](https://developers.google.com/search/docs/appearance/publication-dates?hl=ja) | 3 |
| タイトルと説明文 | title と h1 が別文言 | 16記事 | [タイトルリンク](https://developers.google.com/search/docs/appearance/title-link?hl=ja) | 6 |
| タイトルと説明文 | og:title も別文言 | 15記事 | [タイトルリンク](https://developers.google.com/search/docs/appearance/title-link?hl=ja) | 6 |
| タイトルと説明文 | タイトル末尾の二重ブランド名 | 記事27本とカテゴリ7ページ。約30文字 | [タイトルリンク](https://developers.google.com/search/docs/appearance/title-link?hl=ja) | 6 |
| タイトルと説明文 | ブランド表記の不統一 | /special/1nce/ だけ末尾が「｜ ソフトバンク ｜ SoftBank」 | [タイトルリンク](https://developers.google.com/search/docs/appearance/title-link?hl=ja) | — |
| タイトルと説明文 | 説明文が長い | 10記事が160文字超、最長316文字 | [SEO スターター ガイド](https://developers.google.com/search/docs/fundamentals/seo-starter-guide?hl=ja) | — |
| タイトルと説明文 | 説明文がない | /news/ と /policy/ | [スニペット](https://developers.google.com/search/docs/appearance/snippet?hl=ja) | 9 |
| タイトルと説明文 | 説明文が重複 | /blog/ と /business/ が同じ文 | [スニペット](https://developers.google.com/search/docs/appearance/snippet?hl=ja) | 9 |
| タイトルと説明文 | h1 がない | トップページと /blog/ | [タイトルリンク](https://developers.google.com/search/docs/appearance/title-link?hl=ja) | 9 |
| 画像 | 冒頭画像に幅と高さの指定がない | 27記事すべて | [Web Vitals](https://web.dev/articles/vitals?hl=ja) | 5 |
| 画像 | 本文エリアの画像に幅と高さの指定がない | 39枚中31枚 | [Web Vitals](https://web.dev/articles/vitals?hl=ja) | 5 |
| 画像 | 代替テキストが空 | 重複を除くと本文エリア37枚中18枚（本文の図5枚、ソリューション紹介欄11枚、問い合わせ欄2枚）。12記事 | [画像の SEO](https://developers.google.com/search/docs/appearance/google-images?hl=ja) | — |
| 画像 | 画面サイズ別の画像の指定がない | 記事本文エリアで0件 | [画像の SEO](https://developers.google.com/search/docs/appearance/google-images?hl=ja) | 5 |
| 画像 | 冒頭画像が重い | 481KB、横2560px（1記事で計測） | [ページ エクスペリエンス](https://developers.google.com/search/docs/appearance/page-experience?hl=ja) | 5 |
| 画像 | ファイル名が内容を表していない | 例：fig\_blog-2026-0032\_01-scaled.webp | [画像の SEO](https://developers.google.com/search/docs/appearance/google-images?hl=ja) | — |
| 内部リンク | カテゴリ名とタグがリンクになっていない | 27記事すべて | [リンク](https://developers.google.com/search/docs/crawling-indexing/links-crawlable?hl=ja) | 7 |
| 内部リンク | パンくずにカテゴリの段がない | 27記事すべて | [SEO スターター ガイド](https://developers.google.com/search/docs/fundamentals/seo-starter-guide?hl=ja) | 7 |
| 内部リンク | サービスページへのリンクがない | 4記事 | [SEO スターター ガイド](https://developers.google.com/search/docs/fundamentals/seo-starter-guide?hl=ja) | 8 |
| 内部リンク | 本文中に他の記事へのリンクがない | 20記事 | [SEO スターター ガイド](https://developers.google.com/search/docs/fundamentals/seo-starter-guide?hl=ja) | — |
| 表示速度 | テキストが圧縮されていない | HTML 43KB・CSS 130KB・JS 120KB | [ページ エクスペリエンス](https://developers.google.com/search/docs/appearance/page-experience?hl=ja) | 4 |
| 表示速度 | キャッシュの保存期間が指定されていない | HTML・CSS・JS・画像 | [ページ エクスペリエンス](https://developers.google.com/search/docs/appearance/page-experience?hl=ja) | 4 |
| 表示速度 | スマホの表示が遅い | 推定スコア51〜54。最大要素の表示9.9〜10.7秒（良好は2.5秒以内）、レイアウトのずれ0.181〜0.195（良好は0.1未満）。1記事を2回計測 | [Web Vitals](https://web.dev/articles/vitals?hl=ja) | 4、5 |
| サーバー | http からの転送が一時的 | 302 を返す | [重複 URL の統合](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls?hl=ja) | 10 |
| サーバー | ファビコンが小さい | favicon.ico は16×16。Google は48×48より大きいものを勧めている。180×180のアイコンは別に設定済みで、Google はその指定も読むため優先度は低い | [ファビコン](https://developers.google.com/search/docs/appearance/favicon-in-search?hl=ja) | — |

## 記事別の不足

27記事を新しい順に並べた。著者欄があるのは1記事、title と h1 が別文言なのは16記事で、9月以降の記事に集中している。説明文が160文字を超える10記事は、8月以前の記事に集中している。

| 記事 | 公開日 | 著者欄 | 更新日のデータ | title と h1 | 説明文の文字数 | サービスページへのリンク（本） | 本文中の他記事へのリンク（本） | 代替テキストのない画像（枚） |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [LPガスの配送計画作成が属人化する理由と改…](https://iot.softbank.jp/blog/lpg-delivery-planning-improvement/) | 12月22日 | なし | なし | 別 | 119 | 1 | 0 | 1 |
| [ドローンシェアモデルとは？共同利用のメリッ…](https://iot.softbank.jp/blog/drone-sharing-model/) | 12月15日 | なし | なし | 別 | 119 | 1 | 1 | 1 |
| [LPガスの請求業務を効率化するには？デジタ…](https://iot.softbank.jp/blog/lpg-billing-digitalization/) | 12月8日 | なし | なし | 別 | 122 | 2 | 2 | 1 |
| [RTK方式とは？高精度測位の仕組みと代表的…](https://iot.softbank.jp/blog/rtk-positioning-explained/) | 12月1日 | なし | なし | 別 | 98 | 1 | 0 | 1 |
| [LTE Cat.1 bisとは？Cat.1…](https://iot.softbank.jp/blog/lte-cat1-bis-iot/) | 11月25日 | なし | あり | 別 | 130 | 2 | 0 | 0 |
| [携帯電話の電波が弱い原因とは？法人施設・現…](https://iot.softbank.jp/blog/mobile-signal-problems-causes-solutions/) | 11月18日 | なし | なし | 別 | 95 | 1 | 0 | 1 |
| [その料金通知は本物？LPガス事業者のなりす…](https://iot.softbank.jp/blog/lpg-billing-notification-security/) | 11月11日 | なし | なし | 別 | 101 | 1 | 0 | 0 |
| [録音・録画を活用したカスハラ対策｜事実確認…](https://iot.softbank.jp/blog/customer-harassment-recording-evidence/) | 10月20日 | なし | なし | 別 | 109 | 1 | 2 | 1 |
| [分散型電源のJC-STAR要件化とは？太陽…](https://iot.softbank.jp/blog/jc-star-solar-battery-requirements/) | 10月13日 | なし | あり | 別 | 112 | 4 | 0 | 3 |
| [カスハラ発生時の事実確認！企業が確認・記録…](https://iot.softbank.jp/blog/customer-harassment-fact-finding/) | 10月7日 | なし | なし | 別 | 105 | 0 | 2 | 0 |
| [カスハラ対策が2026年10月から義務化｜…](https://iot.softbank.jp/blog/customer-harassment-mandatory-measures/) | 9月30日 | なし | なし | 別 | 114 | 0 | 2 | 2 |
| [売り切り型からストック型へ！ハードウェアメ…](https://iot.softbank.jp/blog/iot-stock-business-remote-monitoring/) | 9月8日 | なし | あり | 別 | 112 | 1 | 0 | 1 |
| [LPガス配送はなぜAIで代替できない？自動…](https://iot.softbank.jp/blog/lpg-delivery-ai-challenges/) | 9月1日 | あり | あり | 別 | 101 | 1 | 0 | 0 |
| [既存IoT製品にIoT SIMを導入！企画…](https://iot.softbank.jp/blog/iot-remote-maintenance-connectivity/) | 8月25日 | なし | あり | 別 | 100 | 2 | 0 | 5 |
| [見落とされがちな訪問コストとは？ガス検針業…](https://iot.softbank.jp/blog/lpg-meter-reading-visit-cost/) | 8月18日 | なし | なし | 同じ | 191 | 1 | 0 | 0 |
| [属人化や過剰配送をなくす！LPガス業務の課…](https://iot.softbank.jp/blog/lpg-delivery-optimization/) | 8月4日 | なし | なし | 同じ | 300 | 1 | 0 | 0 |
| [毎回の飛行申請を簡略化！ドローン国家資格を…](https://iot.softbank.jp/blog/drone-license-benefits/) | 7月28日 | なし | なし | 同じ | 240 | 1 | 0 | 0 |
| [自販機やATMの通信断を防ぐ！低コストなサ…](https://iot.softbank.jp/blog/iot-sim-backup-connectivity/) | 7月21日 | なし | なし | 同じ | 316 | 2 | 0 | 0 |
| [業務負担と顧客接点を両立！ガス検針業務の流…](https://iot.softbank.jp/blog/lpg-meter-reading-efficiency/) | 7月14日 | なし | なし | 別 | 110 | 1 | 1 | 0 |
| [災害対応を迅速化！防災分野におけるドローン…](https://iot.softbank.jp/blog/drone-disaster-response/) | 7月7日 | なし | あり | 同じ | 203 | 2 | 0 | 0 |
| [基礎から解説！ドローンの飛行レベル1〜4と…](https://iot.softbank.jp/blog/drone-flight-level/) | 6月30日 | なし | あり | 同じ | 216 | 0 | 1 | 0 |
| [基礎から学ぶLPWAとは！IoT通信方式の…](https://iot.softbank.jp/blog/lpwa-connectivity-selection/) | 6月23日 | なし | あり | 同じ | 252 | 1 | 0 | 0 |
| [基礎からわかるクラウドカメラ！仕組みや従来…](https://iot.softbank.jp/blog/cloud-camera-overview/) | 6月16日 | なし | あり | 同じ | 148 | 1 | 0 | 0 |
| [Wi-Fi依存は不安定？太陽光の遠隔監視を…](https://iot.softbank.jp/blog/solar-monitoring-wifi-vs-cellular/) | 6月9日 | なし | あり | 同じ | 219 | 1 | 0 | 0 |
| [AIカメラとは？防犯カメラとの違いや業務改…](https://iot.softbank.jp/blog/ai-camera-what-is/) | 6月1日 | なし | あり | 同じ | 242 | 0 | 0 | 0 |
| [ドローンの国家資格(免許)は必要？業務利用…](https://iot.softbank.jp/blog/drone-license-required/) | 6月1日 | なし | あり | 同じ | 260 | 1 | 0 | 0 |
| [運用コストを左右するIoT SIMの基礎知…](https://iot.softbank.jp/blog/iot-sim-what-is/) | 6月1日 | なし | あり | 別 | 124 | 1 | 0 | 2 |

表の読み方

- **更新日のデータ**：ページのメタタグに更新日時が入っているか。画面にはどの記事も出ていない。
- **サービスページへのリンク**：記事ページ全体から事業紹介ページなどへ張られたリンクの数。ソリューション紹介欄を含む。
- **本文中の他記事へのリンク**：本文の文章の中から他の記事へ張られたリンクの数。ページ下部の新着記事や前後の記事の欄は含まない。
- **代替テキストのない画像**：本文エリア（本文の図とソリューション紹介欄）の画像のうち、代替テキストが空の枚数。
