# 競合比較

> **この文書は作成時点（2026年12月22日）のままです。** あとの測り直しで変わった点は [docs/limits.md](../docs/limits.md) の「訂正の履歴」にあります。いちばん新しい内容は `deliverables/` の PDF と [docs/slides_text.md](../docs/slides_text.md) です。文中の「*Image: …*」は元の文書にあった画像の位置で、同じ画面は PDF と `build/deckbuild/img/` にあります。


記事ページを同じ方法で測ると、構造化データ、HTML の圧縮、関連記事の欄は競合6サイトすべてが対応済みで、iot.softbank.jp だけが未対応だった。

比べたのは、通信とクラウドの法人向けメディア4サイト（SORACOM、KDDI、ドコモビジネス、さくらのナレッジ）と、記事の作りが手本になる2サイト（SmartHR Mag.、LISKUL）である。

## 項目ごとの結果

| 項目 | iot.softbank.jp | SORACOM | KDDI | ドコモビジネス | さくらのナレッジ | SmartHR Mag. | LISKUL |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 記事の構造化データ | なし | あり | あり | あり | あり | あり | あり |
| パンくずの構造化データ | なし | あり | あり | あり | あり | あり | あり |
| 構造化データ内の著者 | なし | 個人名 | 会社名 | 会社名 | 個人名 | 個人名・編集部名 | 個人名・編集部名 |
| 日付のラベル | なし | 投稿日 | 検出できず | なし（日付のみ） | 公開日 | 公開日 | 最終更新日 |
| 関連記事の欄 | なし | あり | あり | あり | あり | あり | あり |
| 記事からカテゴリ・タグへのリンク | なし | あり | あり | あり | あり | 1記事のみ | 1記事のみ |
| HTML の圧縮 | なし | gzip | gzip | gzip | gzip | Brotli | gzip |
| 画像の幅と高さの指定 | 先頭画像はなし | あり | あり | なし | あり | あり | あり |
| 一覧ページの h1 | なし | 文字なし | 文字の見出し | 文字なし（非表示） | 文字の見出し | 文字の見出し | ロゴ画像 |
| 題名に大見出しをそのまま使用（2記事中） | 0 | 2 | 2 | 1 | 2 | 2 | 2 |
| 説明文の長さ（文字） | 95〜316（27記事） | 70・74 | 106・108 | 98・132 | 114・114 | 58・99 | 120・121 |
| 1ページの総転送量（MB） | 4.1〜4.2 | 5.2〜5.7 | 4.9〜5.1 | 12.4〜14.0 | 2.8〜3.0 | 4.2〜4.6 | 1.6〜1.8 |

iot.softbank.jp が劣っていない点もある。ページの重さは7サイトの中ほどで、ドコモビジネスは画像に幅と高さの指定がなく、総転送量も約3倍ある。

説明文を1〜2文に収めているかは競合でもまちまちで、3文以上の記事が3サイト（KDDI、さくらのナレッジ、LISKUL）にあった。差がはっきり出るのは長さで、競合12記事は最長132文字、iot.softbank.jp は10記事が160文字を超える。

## 測り方と限界

- **計測日**：2026年12月22日
- **対象**：各サイトの記事2本と一覧ページ1つ。iot.softbank.jp は同じ方法で全56ページを測った
- **条件**：Chrome でスマホ幅（390px）を再現し、ページを最後まで送ってから描画後の状態を記録した。計測は各ページ1回
- **判定**：構造化データ、圧縮、画像の指定は機械判定。日付のラベルと関連記事の欄は、画面上の文字（公開日、関連記事など）で判定した
- **限界**：1サイト2記事なので、サイト全体の傾向とは限らない。KDDI の日付は自動では見つけられなかった。順位や流入数は比べていない

## 測ったページ

- SORACOM：[記事1](https://blog.soracom.com/ja-jp/2026/09/14/iot-sim-transfer-communication-impact/)、[記事2](https://blog.soracom.com/ja-jp/2026/11/27/finding-iot-bug-with-ai-and-model-checking/)、[一覧](https://blog.soracom.com/ja-jp/)
- KDDI：[記事1](https://biz.kddi.com/content/column/smartwork/what-is-drone/)、[記事2](https://biz.kddi.com/content/column/facility/telecom-bcp/)、[一覧](https://biz.kddi.com/content/column/)
- ドコモビジネス：[記事1](https://www.ntt.com/bizon/ai-cyberattack.html)、[記事2](https://www.ntt.com/bizon/bcp/business-continuity-planning.html)、[一覧](https://www.ntt.com/bizon.html)
- さくらのナレッジ：[記事1](https://knowledge.sakura.ad.jp/51847/)、[記事2](https://knowledge.sakura.ad.jp/51935/)、[一覧](https://knowledge.sakura.ad.jp/)
- SmartHR Mag.：[記事1](https://mag.smarthr.jp/hr-management/hr-development/daitokentaku-quota/)、[記事2](https://mag.smarthr.jp/guide/function/succession_careerdaicho_simulation/)、[一覧](https://mag.smarthr.jp/)
- LISKUL：[記事1](https://liskul.com/btob-marketing-2-60817)、[記事2](https://liskul.com/agenda-149002)、[一覧](https://liskul.com/)
- iot.softbank.jp：[記事1](https://iot.softbank.jp/blog/lte-cat1-bis-iot/)、[記事2](https://iot.softbank.jp/blog/rtk-positioning-explained/)、[一覧](https://iot.softbank.jp/blog/)
