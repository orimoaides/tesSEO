# 比較表（スプレッドシート）に足すシートを CSV で書き出す。python3 -I build_csv.py
import json, csv, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
S = json.load(open(os.path.join(HERE, 'summary.json')))
ST, SP, TP = S['sites'], S['speed'], S['topic']
ORDER = ['iot.softbank.jp', 'SORACOM', 'KDDI', 'ドコモビジネス', 'ドコモビジネス IoTコラム', 'MEEQ コラム', 'さくらのナレッジ', 'SmartHR Mag.', 'LISKUL']
OUT = os.path.join(HERE, 'csv'); os.makedirs(OUT, exist_ok=True)
def w(name, rows):
    width = max(len(r) for r in rows)
    with open(os.path.join(OUT, name + '.csv'), 'w', encoding='utf-8', newline='') as f:
        csv.writer(f).writerows([list(r) + [''] * (width - len(r)) for r in rows])
    print(name, len(rows), '行', width, '列')
def of(v, n): return f'{n}本中{v}本'
def r0(x): return round(x)

# ---- 1. 9媒体の比較 ----
def row(kind, name, what, key, note='', nkey='n', override=None):
    cells = []
    for k in ORDER:
        if override and k in override: cells.append(override[k])
        else: cells.append(of(ST[k][key], ST[k][nkey]))
    return [kind, name, what] + cells + [note]
DL = {'iot.softbank.jp': '27本中0本', 'SORACOM': '10本中0本（読み上げ用の文字にはある）', 'KDDI': '10本中0本'}
rows = [['各媒体の記事10本（iot.softbank.jp は27本）を、2026年12月23日に同じプログラムで測った結果。「10本中10本」は、10本すべてにあるという意味。'],
        [],
        ['区分', '比べた項目', '何の話か', *ORDER, '補足'],
        row('検索エンジン向けのデータ', '記事のデータ（Article など）', 'ページの裏側に書く、記事の名札。題名・日付・著者を決まった形で書く', 'ld_article', 'LISKUL は BlogPosting、ほかは Article。'),
        row('検索エンジン向けのデータ', '公開日', '名札の中の公開日', 'ld_published'),
        row('検索エンジン向けのデータ', '更新日', '名札の中の更新日', 'ld_modified', 'KDDI は公開日だけ。SmartHR Mag. は10本中1本だけ更新日がある。'),
        row('検索エンジン向けのデータ', '著者', '名札の中の著者', 'ld_author', 'KDDI とドコモビジネスは組織名、さくらのナレッジ・SmartHR Mag.・LISKUL は個人名の形式。'),
        row('検索エンジン向けのデータ', '画像', '名札の中の画像', 'ld_image'),
        row('検索エンジン向けのデータ', '発行元', '名札の中の発行元', 'ld_publisher'),
        row('検索エンジン向けのデータ', 'パンくずのデータ', 'サイトの中の位置を、検索エンジン向けに書いたデータ', 'ld_bread', 'KDDI と LISKUL は microdata、ほかは JSON-LD。'),
        row('検索エンジン向けのデータ', 'よくある質問のデータ（FAQPage）', '質問と答えを、検索エンジン向けに書いたデータ', 'ld_faq', '必須ではない。ドコモビジネスの2媒体が一部の記事で使っている。'),
        row('画面', '日付のラベル（公開日・更新日）', '日付が、公開した日か直した日かを画面に書いているか', 'date_label', 'さくらのナレッジ「公開日」、SmartHR Mag.「更新日・公開日」、LISKUL「最終更新日」。SORACOM は画面には日付だけで、読み上げ用の文字に「投稿日」とある。iot.softbank.jp と KDDI は、自動の検出が本文中の語を1本ずつ拾ったが、画面にラベルはない。', override=DL),
        row('画面', '関連記事の欄', '内容が近い別の記事へ進む欄', 'related', '見出しの文字（関連記事・おすすめ記事・あわせて読みたい記事）で自動で確かめた。KDDI は10本中9本。'),
        row('画面', 'カテゴリ・タグから一覧へのリンク', 'カテゴリ名やタグを押すと、同じ話題の記事の一覧へ進めるか', 'cattag', '自動の検出は本文中の語も拾うので不確か。iot.softbank.jp の1本は誤検出（カテゴリ名とタグはリンクでない）。前から比べている6媒体は、目で確かめて「ある」。追加の2媒体は判定していない。', override={'iot.softbank.jp': '27本中0本', 'ドコモビジネス IoTコラム': '判定していない', 'MEEQ コラム': '判定していない'}),
        row('画面', 'パンくず（画面）', 'いまサイトのどこにいるかを示す、上部の道しるべ', 'bread', 'SORACOM・ドコモビジネス IoTコラム・MEEQ コラムは、自動では検出できなかった。'),
        row('画面', '目次', '記事の見出しへ飛べる一覧', 'toc', '見出しへのリンクの並びを自動で検出した結果。'),
        row('題名と説明文', '大見出し（h1）が1つ', '記事の題にあたる見出しが、ページに1つだけあるか', 'h1_one'),
        row('題名と説明文', '題名に、大見出しの文がそのまま入る', '検索結果に出る題名と、記事の大見出しが同じ文か', 'title_has_h1', 'iot.softbank.jp は27本中16本が別の文。'),
        row('題名と説明文', '記事ごとの説明文', '検索結果の題名の下に出ることがある紹介文', 'desc_has'),
        row('題名と説明文', '説明文が160文字を超える', '長い説明文は、検索結果で途中で切れることがある', 'desc_over160', '少ないほうが良い項目。'),
        row('題名と説明文', '正規のURLの指定（canonical）が自分を指す', 'このページの正式なURLを検索エンジンに伝える記述', 'canonical_self'),
        row('先頭の画像', '幅と高さの指定', '画像の場所を先に確保して、読み込み中のがたつきを防ぐ記述', 'hero_wh', '先頭の画像を測れた記事の数が分母。', nkey='hero_n'),
        row('先頭の画像', '出し分けの指定（srcset など）', '画面に合う大きさの画像を選ばせる記述', 'hero_srcset', 'SmartHR Mag. は指定があっても、届くのは横2,360px。', nkey='hero_n'),
        row('先頭の画像', '優先して読み込む指定', '先頭の画像を先に読み込ませる記述（fetchpriority）', 'hero_prio', nkey='hero_n'),
        ['送り方', '文字とプログラムを圧縮して送る', 'HTML・CSS・JavaScript を小さくして送る設定（gzip や Brotli）', *[('なし' if ST[k]['enc'] == ['なし'] else '・'.join(ST[k]['enc'])) for k in ORDER], 'iot.softbank.jp は HTML・CSS・JavaScript・記事一覧のデータのどれも圧縮されずに届く（2026年12月23日に確認）。'],
        ]
w('1_9媒体の比較', rows)

# ---- 2. 記事の中身の量 ----
rows = [['各媒体の記事の本文を、同じ方法で数えた結果（関連記事・パンくず・共有ボタンなどは除く）。長いほど良いという決まりはなく、Google は「優先する文字数はない」と明記している。'],
        [],
        ['媒体', '測った記事', '本文の文字数（中央）', '最短', '最長', '中見出し h2（中央）', '小見出し h3（中央）', '本文の図（中央）', '表のある記事', '自社のページへのリンク（中央）', '外部へのリンク（中央）', '題名の文字数（中央）', '説明文の文字数（中央）']]
for k in ORDER:
    s = ST[k]
    rows.append([k, s['n'], r0(s['words']['med']), r0(s['words']['min']), r0(s['words']['max']), r0(s['h2']['med']), r0(s['h3']['med']), r0(s['imgs']['med']), of(s['tables_any'], s['n']), r0(s['links_internal']['med']), r0(s['links_external']['med']), r0(s['title_len']['med']), r0(s['desc_len']['med'])])
w('2_記事の中身の量', rows)

# ---- 3. 先頭の画像 ----
rows = [['各媒体の記事の先頭の画像を、スマホの画面設定（幅375px・密度2倍）で2026年12月23日に測定。要る幅は750px（375px×2倍）。'],
        [],
        ['媒体', '測れた記事', '届いた横幅 px（中央）', '最小', '最大', '要る幅の何倍（中央）', '容量 KB（中央）', '最小', '最大', '200KBを超える記事', '形式', '出し分けの指定', '幅・高さの指定']]
for k in ORDER:
    s = ST[k]; n = s['hero_n']
    rows.append([k, n, r0(s['hero_fileW']['med']), r0(s['hero_fileW']['min']), r0(s['hero_fileW']['max']), round(s['hero_ratio']['med'], 1), r0(s['hero_kb']['med'] / 1000), r0(s['hero_kb']['min'] / 1000), r0(s['hero_kb']['max'] / 1000), of(s['hero_over200'], n), '・'.join(x.upper() for x in s['hero_fmt']), of(s['hero_srcset'], n), of(s['hero_wh'], n)])
w('3_先頭の画像', rows)

# ---- 4. 重さと速さ ----
rows = [['重さは、ページを開いた直後に読み込んだ量（各媒体10記事、iot.softbank.jp は27記事の中央の値）。速さは、遅めの4G回線と遅い端末をまねた設定（遅延150ms・1.6Mbps・CPU 4倍遅く）で、各媒体の3記事を3回ずつ開いた値。実際の利用者の値ではない。'],
        [],
        ['媒体', 'ページの重さ KB（中央）', '通信の数（中央）', '画像 KB', 'プログラム（JS）KB', '文字の形（フォント）KB', 'あとから読むデータ KB', '外部への通信の数', '圧縮', '最初の画面の主役が出るまで 秒（3記事の中央）', '記事1', '記事2', '記事3', '最初に何か出るまで 秒', 'がたつき（CLS）']]
for k in ORDER:
    s = ST[k]; p = SP.get(k)
    sp = ['', '', '', '', '', '']
    if p and len(p['pages']) >= 3:
        ls = [round(x['lcp'] / 1000, 1) for x in p['pages']]
        sp = [round(p['lcp'] / 1000, 1), *ls[:3], round(p['fcp'] / 1000, 1), round(st.median([x['cls'] for x in p['pages']]), 3)]
    rows.append([k, r0(s['kb_early']['med'] / 1000), r0(s['req_early']['med']), r0(s['img_kb']['med'] / 1000), r0(s['js_kb']['med'] / 1000), r0(s['font_kb']['med'] / 1000), r0(s['xhr_kb']['med'] / 1000), r0(s['third']['med']), ('なし' if s['enc'] == ['なし'] else '・'.join(s['enc'])), *sp])
w('4_重さと速さ', rows)

# ---- 5. 同じ題材 ----
SKIP = {'LTE Cat.1 bis｜Quectel（日本語）': 'ページが見つからなかった（404）ため除外', 'RTK｜クボタ 営農情報': '本文の範囲を自動で決められず、文字数が不確かなため除外'}
rows = [['iot.softbank.jp の4記事と、同じ題材を扱うほかの記事を、同じ方法で数えた結果。ほかの記事は検索ツールで題材を調べて見つけたもので、Google の検索順位そのものではない。'],
        [],
        ['題材', '媒体', 'URL', '本文の文字数', '中見出し h2', '小見出し h3', '本文の図', '表', '記事のデータ（構造化データ）', '補足']]
for t in TP:
    topic, site = t['label'].split('｜')
    if t['label'] in SKIP: rows.append([topic, site, t.get('url', ''), '', '', '', '', '', '', SKIP[t['label']]]); continue
    note = ''; words = t.get('words', '')
    if site == 'ソフトバンク ビジネスブログ': words = ''; note = '同じ会社の別の媒体。下に送ると続きが読み込まれる作りで、全文の文字数は取れなかった。'
    rows.append([topic, site, t['url'], words, t.get('h2', ''), t.get('h3', ''), t.get('imgs', ''), t.get('tables', ''), '・'.join(t.get('ld') or []) or 'なし', note])
w('5_同じ題材', rows)

# ---- 6. 前回との違い ----
rows = [['前の版（各サイト2記事、2026年12月22日）と、今回（各媒体10記事、12月23日）で、結果が変わった所と変わらなかった所。'],
        [],
        ['項目', '前の版', '今回', 'どう扱ったか'],
        ['日付のラベルがある競合', '6サイトのうち4サイト（SORACOM を「投稿日」ありとしていた）', '6サイトのうち3サイト。SORACOM の「投稿日」は読み上げ用の文字で、画面には日付だけ', 'スライドの3か所と、比較シートの SORACOM の欄を直した'],
        ['先頭の画像の値', '各サイト2記事の値', '各媒体10記事の中央・最小・最大', 'スライドの比較表を入れ替えた。前の値は「スマホの先頭画像」のシートに残している'],
        ['iot.softbank.jp の先頭の画像', '3記事で110〜482KB', f'27記事で{r0(ST[ORDER[0]]["hero_kb"]["min"]/1000)}〜{r0(ST[ORDER[0]]["hero_kb"]["max"]/1000):,}KB（中央{r0(ST[ORDER[0]]["hero_kb"]["med"]/1000)}KB）。200KB超は{ST[ORDER[0]]["hero_over200"]}本', '中央の値は競合と同じくらい。問題は記事ごとの差と、寸法・指定がないこと'],
        ['記事と、パンくずのデータ', '競合6サイトすべてにある', '6サイトは変わらず、60本すべてにある。追加した IoT の2媒体（20本）にはない', '「競合6サイトはすべて入れている」はそのまま。追加の2媒体は入れていないと明記した'],
        ['関連記事の欄', '競合6サイトすべてにある', '6サイトは変わらず。追加の2媒体は、ドコモビジネス IoTコラムにあり、MEEQ コラムにはない', 'そのまま'],
        ['比べた範囲', '6サイト・各2記事（12本）と一覧', '9媒体・107本と、同じ題材の16ページ', '媒体を2つ足し、記事の量・重さ・速さ・同じ題材を新しく比べた'],
        ['表示の速さ', '競合は測っていない', '同じ条件をまねた設定で、各媒体3記事を3回ずつ測った', '実際の利用者の値ではない。Google の検査ツールは利用枠の上限で使えなかった']]
w('6_前回との違い', rows)

# ---- 7. 測ったページ ----
def load(n):
    p = os.path.join(HERE, n)
    return json.load(open(p)) if os.path.exists(p) else []
rows = [['2026年12月23日に、スマホの画面設定（幅375px・密度2倍）で1回ずつ開いて測ったページ。'],
        [],
        ['媒体', 'URL', '本文の文字数', '先頭の画像 KB', '開いた直後の重さ KB']]
seen = set()
for r in load('all.json') + load('add_part1.json') + load('add2.json'):
    if not r.get('G') or r['reqUrl'] in seen: continue
    seen.add(r['reqUrl'])
    hb = r.get('heroBytes')
    rows.append([r['site'], r['reqUrl'], r['G'].get('words', ''), r0(hb / 1000) if hb else '', r0(r['netEarly']['bytes'] / 1000)])
rows = rows[:3] + sorted(rows[3:], key=lambda x: ORDER.index(x[0]))
assert len(rows) - 3 == 107, len(rows)
w('7_測ったページ', rows)
