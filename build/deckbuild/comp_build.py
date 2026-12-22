# 競合比較の章をスライドに足す。何度流しても同じ結果になる。
# 使い方: python3 -I comp_build.py   （comp2/summary.json を読む）
import json, os, re, html
HERE = os.path.dirname(os.path.abspath(__file__))
DECK = os.path.join(HERE, '..', 'deck', 'project')
S = json.load(open(os.path.join(HERE, '..', 'comp2', 'summary.json')))
ST, SP, TP = S['sites'], S['speed'], S['topic']
FOOT = '<p class="foot">SEO の課題と投稿のルール ｜ iot.softbank.jp ｜ 2026年12月22日に測定</p>\n<div class="pg"></div>'
ORDER = ['iot.softbank.jp', 'SORACOM', 'KDDI', 'ドコモビジネス', 'ドコモビジネス IoTコラム', 'MEEQ コラム', 'さくらのナレッジ', 'SmartHR Mag.', 'LISKUL']
SHORT = {'iot.softbank.jp': 'iot', 'SORACOM': 'SORACOM', 'KDDI': 'KDDI', 'ドコモビジネス': 'ドコモ', 'ドコモビジネス IoTコラム': 'ドコモIoT', 'MEEQ コラム': 'MEEQ', 'さくらのナレッジ': 'さくら', 'SmartHR Mag.': 'SmartHR', 'LISKUL': 'LISKUL'}
COMP = ORDER[1:]
N = sum(ST[k]['n'] for k in ORDER)
assert N == 107, N
BLOB = {'date_iot': '12a22cde24e822ba24c25f0265938a22', 'date_sakura': '10134d34cffbb69113fdbee606d5fd2f', 'date_liskul': 'c3e7c72fc94c98f83c9e4ddadd87fa96',
        'rel_iot': 'f318811f31e57dfb2bcbb5dad2670f26', 'rel_soracom': 'eca211e0c08afc066a4230955539c062', 'rel_kddi': '715bbbb9d5795120a1a4c7c547e5817d',
        'tag_iot': '34cf0a193be20a0438fc677f7667b4c2', 'tag_soracom': '488bb3e954e1343e173e514323544f5d', 'tag_sakura': '2f939c793b48076d277b57e2fb6ebb10',
        'hero_iot': 'ed4ae15d291ec8cd58cb05f6fa25c47e', 'hero_kddi': '45d2eb22e4192a667bf7527e05f0e74d', 'hero_liskul': '73b58eac6a7f80869410f16ef63fed91'}

def write(sid, body):
    open(os.path.join(DECK, 'slides', sid + '.html'), 'w', encoding='utf-8').write(body.strip() + '\n')
FOOT2 = FOOT.replace('2026年12月22日に測定', '競合は2026年12月23日に測定')
def slide(sid, eyebrow, title, inner):
    write(sid, f'<section id="{sid}" lang="ja">\n<div class="head">\n<p class="eyebrow">{eyebrow}</p>\n<h2 class="title">{title}</h2>\n</div>\n{inner}\n{FOOT2}\n</section>')
def mark(v, n):
    """○＝ほぼ全記事、△＝一部、×＝ほぼなし"""
    if n == 0: return '－'
    r = v / n
    return '○' if r >= 0.9 else ('×' if r <= 0.1 else '△')
def cell(m): return f'<p class="mx-c mx-{ {"○": "o", "×": "x", "△": "t", "－": "n"}[m] }">{m}</p>'
def comma(v): return f'{round(v):,}'

# ---------- 扉 ----------
write('div-comp', f'''<section id="div-comp" class="divider dark" lang="ja">
<p class="div-n">5</p>
<div class="div-main">
<p class="div-kicker">参考 ／ ほかのサイトと比べる</p>
<h2 class="div-title">競合との比較</h2>
<p class="div-desc">9つの媒体の記事{N}本を、同じ方法で測りました。<br>画面の違いは、スクショに印を付けて示します。</p>
</div>
{FOOT.replace('2026年12月22日に測定', '競合は2026年12月23日に測定')}
</section>''')

# ---------- 調べ方 ----------
HOW = [('iot.softbank.jp', 'この資料の対象', '27本', '公開中の全記事'),
       ('SORACOM 公式ブログ', '直接の競合（IoT）', '10本', '公開日の新しい順'),
       ('KDDI 法人向けコラム', '直接の競合（通信）', '10本', '一覧の6本と、サイトマップから等間隔に4本'),
       ('ドコモビジネス（Biz ON）', '直接の競合（通信）', '10本', '一覧に出ていた記事から10本'),
       ('ドコモビジネス IoTコラム', '直接の競合（IoT）・今回追加', '10本', '一覧の上から10本'),
       ('MEEQ コラム', '直接の競合（IoT）・今回追加', '10本', '番号の新しい10本'),
       ('さくらのナレッジ', '作りの参考', '10本', 'サイトマップの更新日が新しい順'),
       ('SmartHR Mag.', '作りの参考', '10本', 'サイトマップの更新日が新しい順'),
       ('LISKUL', '作りの参考', '10本', 'サイトマップの更新日が新しい順')]
rows = ''.join(f'<div class="tr cols-how"><p class="td-b">{a}</p><p class="td">{b}</p><p class="td">{c}</p><p class="td">{d}</p></div>\n' for a, b, c, d in HOW)
slide('comp-how', '競合との比較 ／ 調べ方', f'9つの媒体の記事{N}本を、同じ方法で測った', f'''<div class="tbl tight tbl-how">
<div class="thr cols-how"><p class="th">媒体</p><p class="th">位置づけ（仮置き）</p><p class="th">測った記事</p><p class="th">記事の選び方</p></div>
{rows}<p class="note" style="padding-top:14px">同じプログラムで、スマホの画面設定（幅375px・密度2倍）で1回ずつ開いて読み取りました。どの媒体を競合とみなすかは仮置きです。<br>前の章までの「競合6サイト」は、今回追加の2媒体を除く6つを指します。</p>
</div>''')

# ---------- 言葉の説明 ----------
WORDS = [('検索エンジン向けのデータ', 'ページの裏側に書く、記事の「名札」。<br>画面には出ない（構造化データ）', '検索エンジンが、題名・日付・著者を<br>取り違えにくくなる'),
         ('パンくず', 'いまサイトのどこにいるかを示す道しるべ。<br>例：トップ › Magazine › 記事の題名', '読む人も検索エンジンも、<br>サイトのつくりが分かる'),
         ('関連記事', '内容が近い、別の記事へ進む欄', '読む人が次の記事へ進める。<br>検索エンジンも記事を見つけやすい'),
         ('カテゴリ・タグ', '同じ話題の記事をまとめる札', '押して一覧へ進めると、<br>話題ごとに記事がつながる'),
         ('先頭の画像', '記事の最初に出る、大きい画像', '重いと、ページが出るまでの<br>時間が長くなる'),
         ('圧縮', '文字やプログラムを、小さくして送る設定', '同じ中身を、少ない通信量で送れる'),
         ('表示の速さ', '最初の画面の主役（多くは先頭の画像）が<br>出るまでの時間（LCP）', 'Google が、ページの使いやすさを<br>測る指標の1つにしている')]
wrows = ''.join(f'<div class="tr cols-words"><p class="td-b">{a}</p><p class="td">{b}</p><p class="td">{c}</p></div>\n' for a, b, c in WORDS)
slide('comp-words', '競合との比較 ／ この章で出てくる言葉', 'SEO の言葉を、ひとことで言うと', f'''<div class="tbl tight tbl-words">
<div class="thr cols-words"><p class="th">言葉</p><p class="th">ひとことで言うと</p><p class="th">なぜ大事か</p></div>
{wrows}</div>''')

# ---------- 1枚まとめ（○×の表） ----------
DATE_LABEL = {'iot.softbank.jp': '×', 'SORACOM': '△', 'KDDI': '×', 'ドコモビジネス': '×', 'ドコモビジネス IoTコラム': '×', 'MEEQ コラム': '×', 'さくらのナレッジ': '○', 'SmartHR Mag.': '○', 'LISKUL': '○'}
for k in ('さくらのナレッジ', 'SmartHR Mag.', 'LISKUL'): assert ST[k]['date_label'] == ST[k]['n']
for k in ('ドコモビジネス', 'ドコモビジネス IoTコラム', 'MEEQ コラム'): assert ST[k]['date_label'] == 0
CATTAG = {'iot.softbank.jp': '×', 'SORACOM': '○', 'KDDI': '○', 'ドコモビジネス': '○', 'ドコモビジネス IoTコラム': '－', 'MEEQ コラム': '－', 'さくらのナレッジ': '○', 'SmartHR Mag.': '○', 'LISKUL': '○'}
ENC = {k: ('×' if ST[k]['enc'] == ['なし'] else '○') for k in ORDER}
MX = [('検索エンジン向けの「記事」データ', {k: mark(ST[k]['ld_article'], ST[k]['n']) for k in ORDER}),
      ('検索エンジン向けの「パンくず」データ', {k: mark(ST[k]['ld_bread'], ST[k]['n']) for k in ORDER}),
      ('日付のラベル（公開日・更新日）', DATE_LABEL),
      ('関連記事の欄', {k: mark(ST[k]['related'], ST[k]['n']) for k in ORDER}),
      ('カテゴリ・タグから一覧へのリンク', CATTAG),
      ('題名に、大見出しの文をそのまま使う', {k: mark(ST[k]['title_has_h1'], ST[k]['n']) for k in ORDER}),
      ('先頭の画像に、幅と高さの指定', {k: mark(ST[k]['hero_wh'], ST[k]['hero_n']) for k in ORDER}),
      ('文字とプログラムを圧縮して送る', ENC)]
assert all(r[1]['iot.softbank.jp'] in ('×', '△') for r in MX), [(r[0], r[1]['iot.softbank.jp']) for r in MX]
head = '<div class="mx-r mx-h"><p class="th">比べた項目</p>' + ''.join(f'<p class="th mx-hc{" mx-me" if k == ORDER[0] else ""}">{SHORT[k]}</p>' for k in ORDER) + '<p class="th mx-hc">○の数</p></div>\n'
body = ''
MXCOUNT = {}
for name, d in MX:
    cnt = sum(1 for k in COMP if d[k] == '○'); MXCOUNT[name] = cnt
    body += f'<div class="mx-r"><p class="td-b">{name}</p>' + ''.join((f'<div class="mx-me">{cell(d[k])}</div>' if k == ORDER[0] else cell(d[k])) for k in ORDER) + f'<p class="mx-c mx-cnt">{cnt}／8</p></div>\n'
slide('comp-sum', '競合との比較 ／ 1枚まとめ', '競合にあって、iot.softbank.jp にないもの', f'''<div class="mx">
{head}{body}</div>
<p class="note">○＝ほぼ全記事にある　△＝一部の記事だけ、または画面に出ない形　×＝ない　－＝自動では確かめられなかった。<br>「○の数」は競合8媒体のうちの数。「iot」は iot.softbank.jp、「ドコモ」はドコモビジネス、「さくら」はさくらのナレッジ。</p>''')

# ---------- スクショ3枚（1.4倍に切り出して大きく見せる）＋説明 ----------
Y0 = {'date_iot': 22, 'date_sakura': 46, 'date_liskul': 24, 'rel_iot': 58, 'rel_soracom': 30, 'rel_kddi': 30,
      'tag_iot': 124, 'tag_soracom': 60, 'tag_sakura': 180, 'hero_iot': 168, 'hero_kddi': 40, 'hero_liskul': 170}
def phones(sid, eyebrow, title, lead, items, cap):
    cols = ''
    for n, b, alt, text in items:
        me = n == 'iot.softbank.jp'
        cols += (f'<div class="ph"><p class="ph-n">{n}</p>'
                 f'<img class="shot ph-crop" src="/_blob/{BLOB[b]}" alt="{html.escape(alt)}" style="object-position:0 -{round(Y0[b] * 523 / 375)}px">'
                 f'<p class="ph-c{" ph-me" if me else ""}">{text}</p></div>\n')
    slide(sid, eyebrow, title, f'<p class="ph-lead"><b>何の話か</b>{lead}</p>\n<div class="phones">\n{cols}</div>\n<p class="note">{cap}　画面はスマホの幅（375px）で撮影。</p>')

phones('comp-date', '競合との比較 ／ 画面で見る ／ 日付', '日付：競合の3媒体は、何の日付かを書いている',
       '日付が、公開した日なのか直した日なのかを、読む人に分かるようにすること。',
       [('iot.softbank.jp', 'date_iot', 'iot.softbank.jp の記事の冒頭。日付に赤枠があり、ラベルがないと書かれている', '27記事すべてが日付だけ。<br>公開日か更新日かが分からない'),
        ('さくらのナレッジ', 'date_sakura', 'さくらのナレッジの記事の冒頭。公開日のラベルに赤枠がある', '日付の前に「公開日」と書いてある'),
        ('LISKUL', 'date_liskul', 'LISKUL の記事の冒頭。最終更新日のラベルに赤枠がある', '「最終更新日」と書いてある。<br>SmartHR Mag. は公開日と更新日の両方を出す')],
       'SORACOM は画面には日付だけで、読み上げ用の文字に「投稿日」と入っています。')

rel_n = MXCOUNT['関連記事の欄']
phones('comp-related', '競合との比較 ／ 画面で見る ／ 関連記事', f'関連記事：競合8媒体のうち{rel_n}媒体に、欄がある',
       '読み終えた人を、内容が近い別の記事へ案内する欄。検索エンジンも、このリンクをたどって記事を見つけます。',
       [('iot.softbank.jp', 'rel_iot', 'iot.softbank.jp の記事の下。前の記事と次の記事の欄に赤枠がある', '前後の記事（公開順）と最新記事だけ。<br>内容が近い記事へ進む欄がない'),
        ('SORACOM', 'rel_soracom', 'SORACOM の記事の下。関連記事の見出しに赤枠がある', '記事の下に「関連記事」の欄がある'),
        ('KDDI', 'rel_kddi', 'KDDI の記事の下。関連記事の見出しに赤枠がある', '記事の下に「関連記事」の欄がある')],
       '欄があるかどうかは、見出しの文字で自動で確かめました。MEEQ コラムでは見つかりませんでした。')

phones('comp-tag', '競合との比較 ／ 画面で見る ／ カテゴリとタグ', 'カテゴリとタグ：競合は、押すと記事の一覧へ進める',
       'カテゴリ名やタグを押すと、同じ話題の記事の一覧へ進めること。話題ごとに記事がつながります。',
       [('iot.softbank.jp', 'tag_iot', 'iot.softbank.jp の記事の冒頭。カテゴリ名とタグに赤枠があり、押せないと書かれている', 'カテゴリ名とタグが、ただの文字で押せない。<br>一覧ページは7つ既にある'),
        ('SORACOM', 'tag_soracom', 'SORACOM の記事の冒頭。カテゴリ名に赤枠がある', 'カテゴリ名を押すと、<br>同じカテゴリの記事一覧へ進む'),
        ('さくらのナレッジ', 'tag_sakura', 'さくらのナレッジの記事の下。タグに赤枠がある', 'タグを押すと、<br>同じタグの記事一覧へ進む')],
       '前から比べている6媒体は、すべて一覧へ進めます。追加の2媒体は、自動の検出が不確かなため判定していません。')

io = ST['iot.softbank.jp']
light = sorted(COMP, key=lambda k: ST[k]['hero_kb']['med'])
phones('comp-hero', '競合との比較 ／ 画面で見る ／ 先頭の画像', '先頭の画像：大きさが同じでも、重さは4倍ちがう',
       '記事の最初に出る大きい画像。重いと、ページが出るまでの時間が長くなります。',
       [('iot.softbank.jp', 'hero_iot', 'iot.softbank.jp の記事の先頭の画像。横2560ピクセル、473キロバイトと書かれている', f'横2560px・473KB。27本のうち{io["hero_over200"]}本が<br>200KB超で、最大は{comma(io["hero_kb"]["max"]/1000)}KB'),
        ('KDDI', 'hero_kddi', 'KDDI の記事の先頭の画像。横2880ピクセル、121キロバイトと書かれている', '横2880pxと大きいが、<br>軽い形式（AVIF）で121KB'),
        ('LISKUL', 'hero_liskul', 'LISKUL の記事の先頭の画像。横490ピクセル、32キロバイトと書かれている', '横490pxと小さく、32KB')],
       f'容量は届いたファイルの大きさ。記事ごとの中央の値は iot.softbank.jp が{comma(io["hero_kb"]["med"]/1000)}KB、競合8媒体は{comma(ST[light[0]]["hero_kb"]["med"]/1000)}〜{comma(ST[light[-1]]["hero_kb"]["med"]/1000)}KB です。')

# ---------- 裏側のデータ ----------
def frac(v, n): return f'{v}／{n}'
LD = [('記事の種類（Article など）', 'ld_article'), ('公開日', 'ld_published'), ('更新日', 'ld_modified'), ('著者', 'ld_author'), ('画像', 'ld_image'), ('発行元', 'ld_publisher'), ('パンくず', 'ld_bread')]
head = '<div class="mx-r mx-h"><p class="th">名札に書いてある項目</p>' + ''.join(f'<p class="th mx-hc{" mx-me" if k == ORDER[0] else ""}">{SHORT[k]}</p>' for k in ORDER) + '</div>\n'
body = ''
for name, key in LD:
    body += f'<div class="mx-r"><p class="td-b">{name}</p>' + ''.join((f'<div class="mx-me">{cell(mark(ST[k][key], ST[k]["n"]))}</div>' if k == ORDER[0] else cell(mark(ST[k][key], ST[k]['n']))) for k in ORDER) + '</div>\n'
ld_n = MXCOUNT['検索エンジン向けの「記事」データ']
slide('comp-data', '競合との比較 ／ 画面に出ない違い', f'検索エンジン向けの名札：競合8媒体のうち{ld_n}媒体が付けている', f'''<div class="band"><p class="band-k">何の話か</p><p class="band-p" style="font-weight:400">ページの見た目には出ない、検索エンジン向けの記述です（構造化データ）。題名・公開日・著者などを決まった形で書いた「名札」で、検索エンジンが記事の中身を取り違えにくくなります。</p></div>
<div class="mx mx-9">
{head}{body}</div>
<p class="note">○＝ほぼ全記事にある　×＝ない。IoT の話題を扱う追加の2媒体（ドコモIoT、MEEQ）も、「記事」の名札は付けていません。</p>''')

# ---------- 記事の中身の量 ----------
order_w = sorted(ORDER, key=lambda k: -ST[k]['words']['med'])
mx = ST[order_w[0]]['words']['med']
bars = ''.join(f'<div class="hb"><p class="hb-n{" hb-me" if k == ORDER[0] else ""}">{k}</p><div class="hb-b"><div class="bar {"bar-red" if k == ORDER[0] else "bar-navy"}" style="width:{round(ST[k]["words"]["med"] / mx * 100, 1)}%"></div></div><p class="hb-v{" c-red" if k == ORDER[0] else ""}">{comma(ST[k]["words"]["med"])}</p></div>\n' for k in order_w)
assert order_w[-1] == 'iot.softbank.jp', order_w
def low(key, f=lambda s: s['med']):
    vals = {k: ST[k][key]['med'] for k in ORDER}
    return vals, sorted(ORDER, key=lambda k: vals[k])
iv, io_ = low('imgs'); lv, lo_ = low('links_internal'); hv, ho_ = low('h2')
def rr(vals): c = [vals[k] for k in COMP]; return f'{comma(min(c))}〜{comma(max(c))}'
facts = [('本文の文字数', f'{comma(ST[ORDER[0]]["words"]["med"])}文字', f'{rr({k: ST[k]["words"]["med"] for k in ORDER})}文字'),
         ('中見出し（h2）の数', f'{comma(hv[ORDER[0]])}個', f'{rr(hv)}個'),
         ('本文の図の枚数', f'{comma(iv[ORDER[0]])}枚', f'{rr(iv)}枚'),
         ('自社のページへのリンク', f'{comma(lv[ORDER[0]])}本', f'{rr(lv)}本')]
frows = ''.join(f'<div class="tr cols-vol"><p class="td-b">{a}</p><p class="td-b c-red">{b}</p><p class="td">{c}</p></div>\n' for a, b, c in facts)
assert io_[0] == 'iot.softbank.jp' and lo_[0] == 'iot.softbank.jp', (io_[:2], lo_[:2])
slide('comp-volume', '競合との比較 ／ 記事の中身の量', '記事の長さ：9媒体のなかで、いちばん短い', f'''<div class="vol">
<div class="vol-l">
<p class="vol-k">本文の文字数（記事の中央の値）</p>
<div class="hbs">
{bars}</div>
</div>
<div class="vol-r">
<div class="tbl">
<div class="thr cols-vol"><p class="th">1記事あたり（中央の値）</p><p class="th">iot</p><p class="th">競合8媒体</p></div>
{frows}</div>
<p class="note">図の枚数と、自社のページへのリンクの本数も、9媒体でいちばん少ない値です。iot.softbank.jp の27本は、{comma(ST[ORDER[0]]["words"]["min"])}〜{comma(ST[ORDER[0]]["words"]["max"])}文字の幅があります。</p>
</div>
</div>
<p class="note note-line">長いほど良いという決まりはありません。Google は<a href="https://developers.google.com/search/docs/fundamentals/creating-helpful-content?hl=ja">「優先する文字数はない」と明記</a>しています。同じ題材で、他社がどこまで書いているかの目安です。</p>''')

# ---------- 同じ題材 ----------
T = {t['label']: t for t in TP if not t.get('error')}
def tcell(label, show_words=True, extra=''):
    t = T[label]; site = label.split('｜')[1]
    parts = []
    if show_words: parts.append(f'{comma(t["words"])}文字')
    parts.append(f'図{t["imgs"]}枚')
    if t['tables']: parts.append(f'表{t["tables"]}個')
    return f'<p class="tp-i"><b>{site}</b>　{"・".join(parts)}{extra}</p>'
TOP = [('カスハラ対策の義務化', ['SmartHR Mag.', 'ドコモビジネス', 'LINE WORKS'], []),
       ('AIカメラとは', ['ドコモビジネス IoTコラム', 'ALSOK', 'キヤノン'], ['ソフトバンク ビジネスブログ']),
       ('RTK（高精度の測位）', ['Artec 3D'], ['ソフトバンク ビジネスブログ']),
       ('LTE Cat.1 bis', ['IIJ エンジニアブログ'], [])]
KEY = {'カスハラ対策の義務化': 'カスハラ対策の義務化', 'AIカメラとは': 'AIカメラ', 'RTK（高精度の測位）': 'RTK', 'LTE Cat.1 bis': 'LTE Cat.1 bis'}
trs = ''
for name, others, same in TOP:
    k = KEY[name]; me = T[f'{k}｜iot.softbank.jp']
    oc = ''.join(tcell(f'{k}｜{o}') for o in others)
    sc = ''.join(f'<p class="tp-i tp-same"><b>{o}</b>　同じ会社の別の媒体に、同じ題材の記事がある</p>' for o in same)
    parts = [f'{comma(me["words"])}文字', f'図{me["imgs"]}枚'] + ([f'表{me["tables"]}個'] if me['tables'] else [])
    trs += f'<div class="tr cols-tp"><p class="td-b">{name}</p><p class="td-b c-red">{"・".join(parts)}</p><div class="tp-c">{oc}{sc}</div></div>\n'
slide('comp-topic', '競合との比較 ／ 同じ題材の記事どうし', '同じ題材では、他社の記事のほうが長いものが多い', f'''<div class="tbl tight">
<div class="thr cols-tp"><p class="th">題材</p><p class="th">iot.softbank.jp の記事</p><p class="th">同じ題材の、ほかの記事</p></div>
{trs}<p class="note" style="padding-top:16px">ほかの記事は、検索ツールで題材を調べて見つけたものです。Google の検索順位そのものではありません。</p>
<p class="note">ソフトバンク ビジネスブログは、下に送ると続きが読み込まれる作りで、自動の測定では全文の文字数が取れませんでした。</p>
</div>''')

# ---------- 速さと重さ ----------
if all(k in SP and len(SP[k]['pages']) >= 3 and all(p['runs'] >= 3 for p in SP[k]['pages']) for k in ORDER):
    order_s = sorted(ORDER, key=lambda k: -SP[k]['lcp'])
    mxs = SP[order_s[0]]['lcp']
    sbars = ''.join(f'<div class="hb"><p class="hb-n{" hb-me" if k == ORDER[0] else ""}">{k}</p><div class="hb-b"><div class="bar {"bar-red" if k == ORDER[0] else "bar-navy"}" style="width:{round(SP[k]["lcp"] / mxs * 100, 1)}%"></div></div><p class="hb-v{" c-red" if k == ORDER[0] else ""}">{SP[k]["lcp"] / 1000:.1f}秒</p></div>\n' for k in order_s)
    order_k = sorted(ORDER, key=lambda k: -ST[k]['kb_early']['med'])
    mxk = ST[order_k[0]]['kb_early']['med']
    kbars = ''.join(f'<div class="hb"><p class="hb-n{" hb-me" if k == ORDER[0] else ""}">{k}</p><div class="hb-b"><div class="bar {"bar-red" if k == ORDER[0] else "bar-navy"}" style="width:{round(ST[k]["kb_early"]["med"] / mxk * 100, 1)}%"></div></div><p class="hb-v{" c-red" if k == ORDER[0] else ""}">{ST[k]["kb_early"]["med"] / 1e6:.1f}MB</p></div>\n' for k in order_k)
    me = SP[ORDER[0]]; pg = sorted(me['pages'], key=lambda p: p['lcp']); pl = [p['lcp'] for p in pg]
    kbs = [round(p['lcp_kb'] / 1000) for p in pg]
    rank = order_s.index(ORDER[0]) + 1
    slide('comp-speed', '競合との比較 ／ 表示の速さと重さ', SPEED_TITLE if (SPEED_TITLE := os.environ.get('SPEED_TITLE')) else f'表示の速さ：9媒体のなかで、{rank}番目に遅い', f'''<div class="vol">
<div class="vol-l">
<p class="vol-k">最初の画面の主役が出るまでの時間（遅い回線をまねた測定）</p>
<div class="hbs hbs-s">
{sbars}</div>
</div>
<div class="vol-l">
<p class="vol-k">ページの重さ（開いた直後に読み込む量）</p>
<div class="hbs hbs-s">
{kbars}</div>
</div>
</div>
<div class="spd-facts">
<p class="spd-fact"><b>iot.softbank.jp</b>先頭の画像が重い2記事（{kbs[1]}KB・{kbs[2]}KB）は{pl[1] / 1000:.0f}秒、軽い1記事（{kbs[0]}KB）は{pl[0] / 1000:.0f}秒。</p>
<p class="spd-fact"><b>iot.softbank.jp</b>文字とプログラムを圧縮せずに送っている（9媒体で1つだけ）。全記事の一覧データ（390KB）を2回読んでいる。</p>
</div>
<p class="note">時間は、遅めの4G回線と遅い端末をまねた設定で、各媒体の3記事を3回ずつ開いた中央の値。実際の利用者の値ではありません。<br>ドコモビジネスの2媒体は、45秒で読み込みが終わらず、その時点までの値。重さは各媒体10記事（iot は27記事）の中央の値。</p>''')
    SPEED_OK = True
else:
    SPEED_OK = False
    print('速さのデータがそろっていないので、comp-speed は作らない', {k: [p['runs'] for p in SP.get(k, {}).get('pages', [])] for k in ORDER})

# ---------- 言えること・言えないこと ----------
slide('comp-limits', '競合との比較 ／ 範囲と限界', 'この比較で言えること、言えないこと', f'''<div class="cols2">
<div class="lcol">
<h3 class="l-head">言えること</h3>
<p class="l-item">9つの媒体の記事{N}本を、同じ方法で測った結果</p>
<p class="l-item">名札は前から比べている6媒体すべてにあり、圧縮がないのは iot.softbank.jp だけ</p>
<p class="l-item">記事の長さ・図の枚数・リンクの本数は、9媒体でいちばん少ない</p>
<p class="l-item">同じ条件の試しでは、表示の速さは9媒体で2番目に遅い</p>
<p class="l-item">前の版からの訂正：日付のラベルがある競合は3サイト（4サイトとしていた）</p>
</div>
<div class="lcol">
<h3 class="l-head">言えないこと</h3>
<p class="l-item">検索順位やアクセス数の差。比べたのはページの作りだけ</p>
<p class="l-item">作りを直せば順位が上がる、という約束</p>
<p class="l-item">実際の利用者の表示の速さ。測ったのは、同じ条件での試し</p>
<p class="l-item">各媒体の10本が、その媒体の全記事を代表しているか</p>
<p class="l-item">どの媒体を競合とみなすか。ここでは仮置き</p>
</div>
</div>''')

# ---------- 既存スライドの直し（新しい測定に合わせる） ----------
def edit(sid, pairs):
    p = os.path.join(DECK, 'slides', sid + '.html'); s = open(p, encoding='utf-8').read(); o = s
    for a, b in pairs:
        if a in s: s = s.replace(a, b)
        else: assert b in s, (sid, a)
    if s != o: open(p, 'w', encoding='utf-8').write(s)
edit('d-date', [('競合6サイトのうち、<br>4サイトがラベル付き', '競合6サイトのうち、<br>3サイトがラベル付き')])
edit('consult', [('競合6サイトのうち<br>4サイトに、日付のラベルがある', '競合6サイトのうち<br>3サイトに、日付のラベルがある')])
edit('guide', [('：結論と分担、4 開発側との連携、<br>最後の「どこまで言い切れるか」</p>', '：結論と分担、4 開発側との連携、<br>5 競合との比較、最後の「どこまで言い切れるか」</p>')])
edit('date-design', [('競合6サイトのうち4サイトに、日付のラベルがあります', '競合6サイトのうち3サイトに、日付のラベルがあります')])

# 先頭の画像の比較表（19枚目）を、10記事ずつの値に入れ替える
def fmt(k):
    s = ST[k]; f = s['hero_fileW']; kb = s['hero_kb']
    w = f'{comma(f["med"])}px' if f['min'] == f['max'] else f'{comma(f["min"])}〜{comma(f["max"])}px'
    r = s['hero_ratio']; rt = f'{r["med"]:.1f}倍' if abs(r['min'] - r['max']) < 0.05 else f'{r["min"]:.1f}〜{r["max"]:.1f}倍'
    fm = '・'.join(x.upper().replace('JPEG', 'JPEG').replace('WEBP', 'WebP') for x in s['hero_fmt'])
    yn = lambda v, n: 'あり' if v == n else ('なし' if v == 0 else f'{n}本中{v}本')
    return w, rt, f'{comma(kb["med"]/1000)}KB（{comma(kb["min"]/1000)}〜{comma(kb["max"]/1000)}）・{fm}', yn(s['hero_srcset'], s['hero_n']), yn(s['hero_wh'], s['hero_n'])
crow = ''
for k in ['iot.softbank.jp'] + sorted(COMP, key=lambda k: ST[k]['hero_kb']['med']):
    w, rt, kb, ss, wh = fmt(k); c = 'td-b' if k == 'iot.softbank.jp' else 'td'
    crow += f'<div class="tr cols-cmp2"><p class="td-b">{k}</p><p class="{c}">{w}</p><p class="{c}">{rt}</p><p class="{c}">{kb}</p><p class="{c}">{ss}</p><p class="{c}">{wh}</p></div>\n'
write('compare', f'''<section id="compare" lang="ja">
<div class="head">
<p class="eyebrow">ソースコード ／ テンプレートの直し ／ 競合比較</p>
<h2 class="title">軽い競合は、小さい寸法か軽い形式で軽くしている</h2>
</div>
<div class="tbl tight tbl-cmp2">
<div class="thr cols-cmp2"><p class="th">サイト</p><p class="th">届いた横幅</p><p class="th">要る幅の何倍</p><p class="th">容量（中央と幅）・形式</p><p class="th">出し分けの指定</p><p class="th">幅・高さの指定</p></div>
{crow}<p class="note" style="padding-top:12px">各サイトの記事10本（iot.softbank.jp は27本）の先頭の画像を、スマホの画面設定（幅375px・密度2倍）で2026年12月23日に測定。競合は軽い順。<br>「出し分けの指定」は、画面に合う大きさを選ばせる記述があるか。SmartHR Mag. は指定があっても、届くのは横2,360px。</p>
</div>
{FOOT}
</section>''')

# ---------- 根拠の文書に1本足す（文字数の注意に使った） ----------
p = os.path.join(DECK, 'slides', 'sources-g.html'); s = open(p, encoding='utf-8').read()
print('sources-g: 12本' , s.count('12本'), '| creating-helpful-content', 'creating-helpful-content' in s)

# ---------- CSS ----------
CSS = '''
/* === 競合比較の章 === */
#comp-limits .l-item { text-wrap: balance; word-break: auto-phrase; }
.cols-how { grid-template-columns: 420px 420px 170px 1fr; }
.cols-words { grid-template-columns: 400px 1fr 560px; gap: 40px; }
.tbl-words .tr { padding: 6px 0; }
.tbl-words .td, .tbl-words .td-b { font-size: 26px; line-height: 1.4; }
.mx { display: flex; flex-direction: column; }
.mx-r { display: grid; grid-template-columns: 500px repeat(9, 1fr) 110px; align-items: center; border-bottom: 1px solid var(--line); min-height: 58px; }
.mx-9 .mx-r { grid-template-columns: 500px repeat(9, 1fr); min-height: 41px; }
.mx-9 .mx-c { font-size: 27px; }
.mx-9 .mx-h { min-height: 0; }
.tbl-how .tr { padding: 6px 0; }
.mx-h { border-bottom: 2px solid var(--ink); align-items: end; min-height: 0; padding-bottom: 10px; }
.mx-h .mx-me { background: none; }
.mx-hc { text-align: center; }
.mx-c { font-size: 30px; font-weight: 700; line-height: 1; text-align: center; }
.mx-o { color: var(--ink); }
.mx-x { color: var(--red); }
.mx-t { color: var(--mute); }
.mx-n { color: var(--mute); font-weight: 400; }
.mx-cnt { font-size: 26px; color: var(--navy); }
.mx-me { background: var(--paper2); align-self: stretch; display: flex; align-items: center; justify-content: center; }
.mx .td-b { line-height: 1.3; }
.ph-lead { font-size: 26px; line-height: 1.4; margin: -6px 0 -14px; }
.ph-lead b { font-size: 24px; color: var(--mute); padding-right: 22px; }
.phones { display: grid; grid-template-columns: repeat(3, 525px); justify-content: space-between; align-items: start; }
.ph { display: flex; flex-direction: column; }
.ph-n { font-size: 25px; font-weight: 700; line-height: 1.4; padding-bottom: 6px; }
.ph-crop { width: 525px; height: 400px; box-sizing: border-box; object-fit: cover; display: block; }
.ph-c { font-size: 25px; line-height: 1.4; padding-top: 8px; min-height: 70px; }
.ph-me { font-weight: 700; color: var(--red); }
.phones + .note { margin-top: -16px; }
.vol { display: grid; grid-template-columns: 1fr 1fr; gap: 72px; align-items: start; }
.vol-l, .vol-r { display: flex; flex-direction: column; gap: 14px; }
.vol-k { font-size: 24px; font-weight: 700; line-height: 1.4; color: var(--mute); border-bottom: 2px solid var(--ink); padding-bottom: 10px; }
.hbs { display: flex; flex-direction: column; gap: 20px; padding-top: 8px; }
.hb { display: grid; grid-template-columns: 300px 1fr 120px; gap: 16px; align-items: center; }
.hb-n { font-size: 25px; line-height: 1.3; white-space: nowrap; }
.hb-me { font-weight: 700; }
.hb-b { height: 34px; }
.hb-b .bar { height: 34px; min-width: 3px; }
.hb-v { font-size: 26px; font-weight: 700; line-height: 1; text-align: right; }
.hbs-s { gap: 5px; padding-top: 0; }
.hbs-s .hb-b, .hbs-s .hb-b .bar { height: 20px; }
.hbs-s .hb-n { line-height: 1.12; }
.hbs-s .hb-v { font-size: 25px; }
.bar-navy { background: var(--navy); }
.spd-facts { display: flex; flex-direction: column; border-top: 1px solid var(--line); margin-top: -18px; }
.spd-fact { font-size: 26px; line-height: 1.4; padding: 6px 0; border-bottom: 1px solid var(--line); }
.spd-fact b { color: var(--red); padding-right: 20px; }
.spd-facts + .note { margin-top: -20px; line-height: 1.45; }
.cols-vol { grid-template-columns: 1fr 160px 250px; gap: 20px; }
.vol-r .tr { padding: 19px 0; }
.cols-tp { grid-template-columns: 330px 330px 1fr; align-items: start; }
.tbl .tr.cols-tp { padding: 11px 0; }
.tp-i { font-size: 26px; }
.tp-c { display: flex; flex-direction: column; gap: 2px; }
.tp-i { font-size: 25px; line-height: 1.5; }
.tp-same { color: var(--teal-deep); }
.cols-cmp2 { grid-template-columns: 340px 230px 180px 1fr 180px 180px; gap: 20px; }
.tbl-cmp2 .tr { padding: 7px 0; }
.tbl-cmp2 .td, .tbl-cmp2 .td-b { font-size: 25px; }
.note a { color: inherit; text-decoration: underline; text-underline-offset: 5px; }
'''
p = os.path.join(DECK, 'deck.css'); s = open(p, encoding='utf-8').read()
s = re.sub(r'\n/\* === 競合比較の章 === \*/.*$', '', s, flags=re.S).rstrip() + '\n' + CSS
open(p, 'w', encoding='utf-8').write(s)

# ---------- 並びと章 ----------
p = os.path.join(DECK, 'deck.json'); d = json.load(open(p, encoding='utf-8'))
NEW = ['div-comp', 'comp-how', 'comp-words', 'comp-sum', 'comp-date', 'comp-related', 'comp-tag', 'comp-hero', 'comp-data', 'comp-volume', 'comp-topic'] + (['comp-speed'] if SPEED_OK else []) + ['comp-limits']
ALLNEW = ['div-comp', 'comp-how', 'comp-words', 'comp-sum', 'comp-date', 'comp-related', 'comp-tag', 'comp-hero', 'comp-data', 'comp-volume', 'comp-topic', 'comp-speed', 'comp-limits']
order = [x for x in d['order'] if x not in ALLNEW]
i = order.index('confidence'); d['order'] = order[:i] + NEW + order[i:]
sec = d['sections']
sec['s8'] = {'description': '参考：競合との比較。9つの媒体の記事107本を同じ方法で測った結果。言葉の説明、1枚のまとめ、画面で見る違い、画面に出ない違い、記事の量、同じ題材の記事、速さ、言えることと言えないこと。', 'start': 'div-comp'}
sec['s9'] = {'description': '根拠と限界。どこまで言い切れるか、測った範囲、根拠にした Google と WordPress の公式文書の一覧。', 'start': 'confidence'}
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

# ---------- 手元の描画の画像対応表 ----------
p = os.path.join(HERE, 'render.mjs'); s = open(p, encoding='utf-8').read()
add = ''.join(f"  '{v}': 'c_{k}.jpg',\n" for k, v in BLOB.items() if v not in s)
if add: s = s.replace("const BLOBS = {\n", "const BLOBS = {\n" + add, 1); open(p, 'w', encoding='utf-8').write(s)
print('ok', len(d['order']), '枚', 'speed' if SPEED_OK else 'speed なし')
