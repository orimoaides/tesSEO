import json,re,collections,sys
D=json.load(open(sys.argv[1])); P=lambda r:r['reqUrl'].split('.jp')[1]
A=[r for r in D if r.get('isArticle')]
BY={P(r):r for r in D}
suf='｜ソフトバンクのIoT Magazine｜ソフトバンクのIoT'
strip=lambda s:(s or '').replace(suf,'').strip()
print('== P1/#12 title vs h1 vs og')
t_h1=[r for r in A if strip(r['title'])!=r['h1']]; og_t=[r for r in A if strip(r['og']['og:title'])!=strip(r['title'])]; og_h1=[r for r in A if strip(r['og']['og:title'])!=r['h1']]
three=[r for r in A if len({strip(r['title']),r['h1'],strip(r['og']['og:title'])})==3]
any_=[r for r in A if len({strip(r['title']),r['h1'],strip(r['og']['og:title'])})>1]
print(' title!=h1',len(t_h1),' og!=title',len(og_t),' og!=h1',len(og_h1),' all three differ',len(three),' any mismatch',len(any_))
pub=lambda r:(r['og']['article:published_time'] or '')[:10]
print(' title!=h1 by month:',sorted(collections.Counter(pub(r)[:7] for r in t_h1).items()))
print(' all by month:',sorted(collections.Counter(pub(r)[:7] for r in A).items()))
print('== P2 desc')
L=sorted([(len(r['desc'] or ''),len(re.findall('[。！？]',r['desc'] or '')),pub(r),P(r)) for r in A])
print(' len>160:',sum(1 for x in L if x[0]>160),' max',L[-1][0],' len>120:',sum(1 for x in L if x[0]>120),' sentences>=3:',sum(1 for x in L if x[1]>=3),' sent dist:',sorted(collections.Counter(x[1] for x in L).items()))
print(' >160:',[(x[0],x[1],x[2]) for x in L if x[0]>160])
print(' desc==og:desc',sum(1 for r in A if r['desc']==r['og']['og:description']),' desc is prefix of body? n/a')
print('== dates')
mod=[r for r in A if r['og']['article:modified_time']]
print(' published meta',sum(1 for r in A if r['og']['article:published_time']),' modified meta',len(mod))
print(' modified==published(date):',sum(1 for r in mod if r['og']['article:modified_time'][:10]==pub(r)),' modified later:',sum(1 for r in mod if r['og']['article:modified_time'][:10]>pub(r)))
print(' top block texts:',collections.Counter(re.sub(r'\d','N',r['top']['text'])[-12:] for r in A), ' top has links:',sum(1 for r in A if r['top']['links']))
print(' date label words on page:',collections.Counter(tuple(sorted(set(re.findall('公開日|更新日|最終更新',json.dumps(r['top'],ensure_ascii=False))))) for r in A))
print('== breadcrumb')
print(' item counts:',collections.Counter(len([i for i in r['bread']['items'] if i['tag']=='A']) for r in A if r['bread']),' none:',sum(1 for r in A if not r['bread']),' nav?',collections.Counter(r['bread']['isNav'] for r in A if r['bread']),' target=_blank on top:',sum(1 for r in A if 'target="_blank"' in r['bread']['html']))
print(' pages without bread:',[P(r) for r in D if not r['bread']])
print('== author')
print(' authorEls:',[(P(r),r['authorEls']) for r in A if r['authorEls']],' authorText:',[(P(r),r['authorText'][:2]) for r in A if r['authorText']])
print('== toc/sections: toc>0',sum(1 for r in A if r['toc']>0),' summary',sum(1 for r in A if r['summary']))
print('== hero')
print(' hero present',sum(1 for r in A if r['hero']),' w/h attr',sum(1 for r in A if r['hero'] and r['hero']['w'] and r['hero']['h']),' srcset',sum(1 for r in A if r['hero'] and r['hero']['srcset']),' loading',collections.Counter(r['hero']['loading'] for r in A if r['hero']),' fetchpriority',collections.Counter(r['hero']['fetchpriority'] for r in A if r['hero']),' alt empty',sum(1 for r in A if r['hero'] and not r['hero']['alt']),' alt==h1',sum(1 for r in A if r['hero'] and r['hero']['alt']==r['h1']))
hb=[]
for r in A:
    if not r['hero']: continue
    n=[x for x in r['net'] if x['url']==r['hero']['cur']]
    b=int(n[0].get('cl') or n[0].get('encLen') or 0) if n else 0
    hb.append((b,r['hero']['nw'],r['hero']['nh'],r['hero']['cw'],P(r),r['hero']['src'].split('/')[-1]))
hb.sort()
print(' hero bytes: min',hb[0][0],' median',hb[len(hb)//2][0],' max',hb[-1][0],' >200KB:',sum(1 for x in hb if x[0]>200*1000),' >200KiB:',sum(1 for x in hb if x[0]>200*1024),' >=1MB:',sum(1 for x in hb if x[0]>1e6))
print(' natural widths:',collections.Counter(x[1] for x in hb))
print(' top5:',hb[-5:])
print(' ext:',collections.Counter(x[5].split('.')[-1] for x in hb))
print('== figures (c-blogSingle-image__item)')
F=[(P(r),f) for r in A for f in r['figImgs']]
print(' n',len(F),' alt empty',sum(1 for p,f in F if f['alt']==''),' alt missing attr',sum(1 for p,f in F if not f['hasAlt']),' w/h',sum(1 for p,f in F if f['w'] and f['h']),' srcset',sum(1 for p,f in F if f['srcset']),' lazy',sum(1 for p,f in F if f['loading']=='lazy'))
for p,f in F:
    if not f['alt']: print('   EMPTY',p,f['src'].split('/')[-1],f['nw'],'x',f['nh'])
M=[(P(r),f) for r in A for f in r['mainImgs']]
print(' main-area imgs n',len(M),' alt nonempty',sum(1 for p,f in M if f['alt']),' alt empty',sum(1 for p,f in M if f['alt']==''),' missing',sum(1 for p,f in M if not f['hasAlt']),' w/h',sum(1 for p,f in M if f['w'] and f['h']),' srcset/picture',sum(1 for p,f in M if f['srcset'] or f['inPicture']),' articles with any empty alt',len({p for p,f in M if not f['alt']}))
print(' empty-alt by parent class:',collections.Counter(f['parentCls'].split(' ')[0] for p,f in M if not f['alt']))
print(' filenames pattern fig_blog-:',sum(1 for p,f in M if re.search(r'fig_blog-\d{4}',f['src'])),'/',len(M))
print('== links in article body')
def blog(l): return l['host']=='iot.softbank.jp' and re.match(r'^/blog/[a-z0-9-]+/$',l['path'] or '') 
def biz(l): return l['host']=='iot.softbank.jp' and (l['path'] or '').startswith(('/business/','/special/'))
body=lambda r:[l for l in r['links'] if not l['contact']]
print(' articles w/ 0 blog links in main (excl contact box):',sum(1 for r in A if not any(blog(l) for l in body(r))),' in whole main:',sum(1 for r in A if not any(blog(l) for l in r['links'])))
print(' articles w/ 0 business links in whole main:',[P(r) for r in A if not any(biz(l) for l in r['links'])])
print(' solution v2 present:',sum(1 for r in A if r['solution']['v2']),' any solution cls:',sum(1 for r in A if r['solution']['any']),' none:',[P(r) for r in A if not r['solution']['any']])
print(' external ref links avg:',sum(len([l for l in r['links'] if l['host']!='iot.softbank.jp']) for r in A)/len(A))
print('== below article: pager',collections.Counter(len(r['pager']) for r in A),' related(api list) counts',collections.Counter(len(r['related']) for r in A),' newArticles',collections.Counter(len(set(r['newArticles'])) for r in A))
print('== category/tag elements inside article')
print(' catTag sample:',[x for x in A[0]['catTag'] if 'Header' not in x['cls']][:6])
print('== words: min/median/max',sorted(r['words'] for r in A)[0],sorted(r['words'] for r in A)[13],sorted(r['words'] for r in A)[-1])
print('== CLS desktop: ',sorted(r['cls'] for r in A)[::3],' LCP tag',collections.Counter((r['lcp'] or {}).get('tag') for r in A))
print('== news page:', {k:BY['/news/'][k] for k in ('title','desc')}, 'bread',BY['/news/']['bread'] and BY['/news/']['bread']['html'][:200], 'h',{k:len(v) for k,v in BY['/news/']['h'].items()}, 'time',len(BY['/news/']['sem']['time']), 'internal',[p for p in BY['/news/']['internal'] if 'news' in p][:8])
allint=set(p for r in D for p in r['internal']); sm=set(P(r) for r in D)
print('== internal paths linked but not in sitemap:',sorted(p for p in allint if p not in sm)[:40])
print('== sitemap pages never linked from other pages:',sorted(p for p in sm if not any(p in r['internal'] and P(r)!=p for r in D)))
