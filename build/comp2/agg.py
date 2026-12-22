# 競合比較の集計。使い方: python3 -I agg.py  → summary.json と画面への表示
import json, re, statistics as st, os, sys, unicodedata
D = os.path.dirname(os.path.abspath(__file__))
def load(f):
    p = os.path.join(D, f)
    return json.load(open(p)) if os.path.exists(p) else []
rows = load('all.json') + load('add_part1.json') + load('add2.json')
rows = [r for r in rows if r.get('G') and not r.get('error')]
ORDER = ['iot.softbank.jp', 'SORACOM', 'KDDI', 'ドコモビジネス', 'ドコモビジネス IoTコラム', 'MEEQ コラム', 'さくらのナレッジ', 'SmartHR Mag.', 'LISKUL']
by = {k: [r for r in rows if r['site'] == k] for k in ORDER}
med = lambda xs: (st.median(xs) if xs else None)
def norm(s): return re.sub(r'[\s　]+', '', unicodedata.normalize('NFKC', s or ''))
def cnt(rs, f): return sum(1 for r in rs if f(r))
def rng(xs, unit='', div=1, nd=0):
    xs = [x for x in xs if x is not None]
    if not xs: return None
    f = lambda v: (f'{v/div:.{nd}f}' if nd else f'{round(v/div):,}')
    return {'med': med(xs), 'min': min(xs), 'max': max(xs), 'text': f'{f(med(xs))}{unit}（{f(min(xs))}〜{f(max(xs))}）'}

S = {}
for site, rs in by.items():
    n = len(rs)
    if not n: continue
    G = [r['G'] for r in rs]
    art = [g['ldArticle'] for g in G]
    def h1text(g):
        v = [h for h in g['h1'] if h['vis']] or g['h1']
        return (v[0]['t'] or v[0].get('imgAlt') or '') if v else ''
    title_has_h1 = cnt(rs, lambda r: len(norm(h1text(r['G']))) >= 6 and norm(h1text(r['G'])) in norm(r['G']['title']))
    heroes = [r for r in rs if r['G'].get('hero')]
    def ratio(r):
        h = r['G']['hero']; need = h['shownW'] * r['G']['dpr']; fw = h.get('fileW') or h.get('realW')
        return fw / need if need and fw else None
    s = {
        'n': n,
        'ld_article': cnt(rs, lambda r: r['G']['ldArticle'] is not None),
        'ld_types': sorted({a['type'] for a in art if a}),
        'ld_published': cnt(rs, lambda r: (r['G']['ldArticle'] or {}).get('datePublished')),
        'ld_modified': cnt(rs, lambda r: (r['G']['ldArticle'] or {}).get('dateModified')),
        'ld_author': cnt(rs, lambda r: (r['G']['ldArticle'] or {}).get('author')),
        'ld_author_types': sorted({x['type'] for a in art if a for x in a['author']}),
        'ld_image': cnt(rs, lambda r: (r['G']['ldArticle'] or {}).get('image')),
        'ld_publisher': cnt(rs, lambda r: (r['G']['ldArticle'] or {}).get('publisher')),
        'ld_bread': cnt(rs, lambda r: r['G']['ldBreadcrumb'] > 0 or r['G']['microBreadcrumb'] > 0),
        'ld_bread_how': sorted({('JSON-LD' if g['ldBreadcrumb'] > 0 else 'microdata') for g in G if g['ldBreadcrumb'] > 0 or g['microBreadcrumb'] > 0}),
        'ld_faq': cnt(rs, lambda r: 'FAQPage' in r['G']['ldTypes']),
        'ld_all_types': sorted({t for g in G for t in g['ldTypes']}),
        'date_label': cnt(rs, lambda r: r['G']['dateLabels']),
        'date_labels': sorted({x for g in G for x in g['dateLabels']}),
        'date_text': cnt(rs, lambda r: r['G']['dateTexts'] or r['G']['timeEls']),
        'time_el': cnt(rs, lambda r: r['G']['timeDatetime'] > 0),
        'bread': cnt(rs, lambda r: r['G']['bread']),
        'related': cnt(rs, lambda r: r['G']['relatedHeads']),
        'related_heads': sorted({x for g in G for x in g['relatedHeads']})[:6],
        'cattag': cnt(rs, lambda r: r['G']['catTagLinks'] > 0),
        'toc': cnt(rs, lambda r: r['G']['toc'] >= 3),
        'h1_one': cnt(rs, lambda r: len(r['G']['h1']) == 1),
        'title_has_h1': title_has_h1,
        'title_len': rng([len(g['title'] or '') for g in G], '文字'),
        'desc_has': cnt(rs, lambda r: r['G']['desc']),
        'desc_len': rng([len(g['desc']) for g in G if g['desc']], '文字'),
        'desc_over160': cnt(rs, lambda r: r['G']['desc'] and len(r['G']['desc']) > 160),
        'canonical_self': cnt(rs, lambda r: r['G']['canonical'] and r['G']['canonical'].rstrip('/') == r['G']['url'].split('?')[0].split('#')[0].rstrip('/')),
        'canonical_has': cnt(rs, lambda r: r['G']['canonical']),
        'og_image': cnt(rs, lambda r: r['G']['og'].get('og:image')),
        'tw_card': cnt(rs, lambda r: r['G']['og'].get('twitter:card')),
        'feed': cnt(rs, lambda r: r['G']['feed'] > 0),
        'lang_ja': cnt(rs, lambda r: (r['G']['lang'] or '').lower().startswith('ja')),
        # 中身の量
        'words': rng([g['words'] for g in G], '文字'),
        'h2': rng([g['headings']['h2'] for g in G], '個'),
        'h3': rng([g['headings']['h3'] for g in G], '個'),
        'imgs': rng([g['imgs']['n'] for g in G], '枚'),
        'tables_any': cnt(rs, lambda r: r['G']['tables'] > 0),
        'faq_head': cnt(rs, lambda r: r['G']['faqHeads'] > 0),
        'summary_head': cnt(rs, lambda r: r['G']['summaryHeads'] > 0),
        'links_internal': rng([g['links']['internal'] + g['links']['sameCompany'] for g in G], '本'),
        'links_external': rng([g['links']['external'] for g in G], '本'),
        'cta_any': cnt(rs, lambda r: r['G']['cta']),
        'img_total': sum(g['imgs']['n'] for g in G),
        'img_alt_empty': sum(g['imgs']['altEmpty'] + g['imgs']['altMissing'] for g in G),
        'img_wh': sum(g['imgs']['wh'] for g in G),
        'img_srcset': sum(g['imgs']['srcset'] for g in G),
        'img_lazy': sum(g['imgs']['lazy'] for g in G),
        # 先頭の画像
        'hero_n': len(heroes),
        'hero_fileW': rng([(r['G']['hero'].get('fileW') or r['G']['hero'].get('realW')) for r in heroes], 'px'),
        'hero_ratio': rng([ratio(r) for r in heroes], '倍', 1, 1),
        'hero_kb': rng([r.get('heroBytes') for r in heroes if r.get('heroBytes')], 'KB', 1000),
        'hero_fmt': sorted({(r.get('heroMime') or '').replace('image/', '') for r in heroes if r.get('heroMime')}),
        'hero_wh': cnt(heroes, lambda r: r['G']['hero']['w'] and r['G']['hero']['h']),
        'hero_srcset': cnt(heroes, lambda r: r['G']['hero']['srcset'] or r['G']['hero']['picture']),
        'hero_lazy': cnt(heroes, lambda r: r['G']['hero']['loading'] == 'lazy'),
        'hero_prio': cnt(heroes, lambda r: r['G']['hero']['fetchpriority'] == 'high'),
        # 重さ（開いた直後）
        'kb_early': rng([r['netEarly']['bytes'] for r in rs], 'KB', 1000),
        'kb_all': rng([r['netAll']['bytes'] for r in rs], 'KB', 1000),
        'req_early': rng([r['netEarly']['n'] for r in rs], '個'),
        'img_kb': rng([r['netEarly'].get('img', 0) for r in rs], 'KB', 1000),
        'js_kb': rng([r['netEarly'].get('js', 0) for r in rs], 'KB', 1000),
        'third': rng([r['netEarly'].get('third', 0) for r in rs], '個'),
        'dom': rng([g['domNodes'] for g in G], '個'),
        'proto': sorted({(r.get('doc') or {}).get('proto') or '?' for r in rs}),
        'enc': sorted({(r.get('doc') or {}).get('ce') or 'なし' for r in rs}),
        'root_how': sorted({g['rootHow'] for g in G}),
        'status': sorted({(r.get('doc') or {}).get('status') for r in rs}, key=str),
        'redir': cnt(rs, lambda r: (r.get('doc') or {}).get('redir')),
        'font': sorted({g['pFont'] for g in G if g['pFont']}),
        'hero_over200': cnt(heroes, lambda r: (r.get('heroBytes') or 0) > 200000),
        'xhr_kb': rng([r['netEarly'].get('xhr', 0) for r in rs], 'KB', 1000),
        'font_kb': rng([r['netEarly'].get('font', 0) for r in rs], 'KB', 1000),
        'css_kb': rng([r['netEarly'].get('css', 0) for r in rs], 'KB', 1000),
        'tables_n': rng([g['tables'] for g in G], '個'),
    }
    S[site] = s

# 速さ（遅い回線と遅い端末をまねて、同じページを3回）
sp = [r for r in load('speed0.json') + load('speed1.json') + load('speed2.json') + load('speed3a.json') + load('speed3c.json') + load('speed3d.json') if r.get('timing')]
SP = {}
for site in ORDER:
    rs = [r for r in sp if r['site'] == site]
    if not rs: continue
    pages = {}
    for r in rs: pages.setdefault(r['reqUrl'], []).append(r)
    pm = []
    for u, runs in pages.items():
        l = [x['timing']['lcp']['t'] for x in runs if x['timing'].get('lcp')]
        pm.append({'url': u, 'runs': len(runs), 'lcp': med(l), 'lcp_all': l, 'fcp': med([x['timing']['fcp'] for x in runs if x['timing'].get('fcp')]),
                   'ttfb': med([x['timing']['ttfb'] for x in runs if x['timing'].get('ttfb') is not None]), 'cls': med([x['timing']['cls'] for x in runs]),
                   'kb': med([x['netEarly']['bytes'] for x in runs]) / 1000, 'lcp_tag': sorted({(x['timing'].get('lcp') or {}).get('tag') for x in runs}, key=str),
                   'lcp_kb': med([x['lcpBytes'] for x in runs if x.get('lcpBytes')]) , 'loaded': all(x.get('loaded') for x in runs)})
    SP[site] = {'pages': pm, 'lcp': med([p['lcp'] for p in pm if p['lcp']]), 'fcp': med([p['fcp'] for p in pm if p['fcp']]), 'ttfb': med([p['ttfb'] for p in pm if p['ttfb'] is not None]),
                'cls': med([p['cls'] for p in pm]), 'kb': med([p['kb'] for p in pm]), 'lcp_min': min([p['lcp'] for p in pm if p['lcp']] or [None], default=None), 'lcp_max': max([p['lcp'] for p in pm if p['lcp']] or [None], default=None)}

# 同じ題材
TP = []
for r in load('topic.json'):
    if not r.get('G'): TP.append({'label': r['site'], 'url': r['reqUrl'], 'error': r.get('error') or 'no data'}); continue
    g = r['G']; a = g['ldArticle'] or {}
    h = g.get('hero') or {}
    TP.append({'label': r['site'], 'url': r['reqUrl'], 'final': g['url'], 'status': (r.get('doc') or {}).get('status'), 'title': g['title'], 'h1': [x['t'] for x in g['h1']][:2], 'words': g['words'], 'h2': g['headings']['h2'], 'h3': g['headings']['h3'], 'imgs': g['imgs']['n'],
               'tables': g['tables'], 'ld': g['ldTypes'], 'pub': a.get('datePublished'), 'mod': a.get('dateModified'), 'author': [x['type'] for x in a.get('author', [])], 'dateLabels': g['dateLabels'], 'dateTexts': g['dateTexts'],
               'bread': bool(g['bread']) , 'ldBread': g['ldBreadcrumb'] > 0 or g['microBreadcrumb'] > 0, 'related': g['relatedHeads'], 'toc': g['toc'], 'desc_len': len(g['desc'] or ''), 'title_len': len(g['title'] or ''),
               'internal': g['links']['internal'] + g['links']['sameCompany'], 'external': g['links']['external'], 'heroW': h.get('fileW') or h.get('realW'), 'heroKB': round(r['heroBytes'] / 1000) if r.get('heroBytes') else None, 'kb': round(r['netEarly']['bytes'] / 1000), 'faq': g['faqHeads'], 'rootHow': g['rootHow'], 'rootTag': g['rootTag']})

json.dump({'sites': S, 'speed': SP, 'topic': TP}, open(os.path.join(D, 'summary.json'), 'w'), ensure_ascii=False, indent=1)
if '-q' not in sys.argv:
    for k, s in S.items():
        print(f"== {k} n={s['n']} root={s['root_how']} status={s['status']} redir={s['redir']}")
        print(f"   構造化: Article {s['ld_article']} {s['ld_types']} 公開日{s['ld_published']} 更新日{s['ld_modified']} 著者{s['ld_author']}{s['ld_author_types']} 画像{s['ld_image']} 発行元{s['ld_publisher']} パンくず{s['ld_bread']}{s['ld_bread_how']} FAQ{s['ld_faq']} 全種類{s['ld_all_types']}")
        print(f"   画面: 日付ラベル{s['date_label']}{s['date_labels']} 日付の文字{s['date_text']} time{s['time_el']} パンくず{s['bread']} 関連{s['related']}{s['related_heads']} カテゴリ/タグ{s['cattag']} 目次{s['toc']} h1が1つ{s['h1_one']} 題名にh1{s['title_has_h1']}")
        print(f"   題名{s['title_len']['text']} 説明文あり{s['desc_has']} {s['desc_len'] and s['desc_len']['text']} 160超{s['desc_over160']} canonical{s['canonical_has']}/自分{s['canonical_self']} og画像{s['og_image']} tw{s['tw_card']} feed{s['feed']}")
        print(f"   中身: {s['words']['text']} h2 {s['h2']['text']} h3 {s['h3']['text']} 図 {s['imgs']['text']} 表あり{s['tables_any']} FAQ見出し{s['faq_head']} まとめ見出し{s['summary_head']} 内部リンク {s['links_internal']['text']} 外部 {s['links_external']['text']} CTA{s['cta_any']}")
        print(f"   図: 合計{s['img_total']} alt空{s['img_alt_empty']} 幅高さ{s['img_wh']} 出し分け{s['img_srcset']} 遅延{s['img_lazy']}")
        print(f"   先頭の画像: {s['hero_n']}本 横{s['hero_fileW'] and s['hero_fileW']['text']} 倍率{s['hero_ratio'] and s['hero_ratio']['text']} {s['hero_kb'] and s['hero_kb']['text']} {s['hero_fmt']} 幅高さ{s['hero_wh']} 出し分け{s['hero_srcset']} 遅延{s['hero_lazy']} 優先{s['hero_prio']}")
        print(f"   重さ: 直後 {s['kb_early']['text']} 全体 {s['kb_all']['text']} 通信 {s['req_early']['text']} 画像 {s['img_kb']['text']} JS {s['js_kb']['text']} 外部 {s['third']['text']} DOM {s['dom']['text']} {s['proto']} {s['enc']} 文字{s['font']}")
    for k, v in SP.items():
        print(f"速さ {k}: LCP {v['lcp']} ({v['lcp_min']}〜{v['lcp_max']}) FCP {v['fcp']} TTFB {v['ttfb']} CLS {v['cls']} {round(v['kb'])}KB", [(p['lcp_all'], p['lcp_tag'], p['loaded']) for p in v['pages']])
    for t in TP: print(json.dumps(t, ensure_ascii=False)[:600])
