import json,re,collections,sys
D=json.load(open(sys.argv[1]))
print('pages',len(D),'errors',[r['reqUrl'] for r in D if 'error' in r],'not loaded',[r['reqUrl'] for r in D if not r.get('loaded')])
D=[r for r in D if 'error' not in r]
A=[r for r in D if r.get('isArticle')]
P=lambda r:r['reqUrl'].split('.jp')[1]
print('articles',len(A))
print('S1 jsonld>0:',sum(1 for r in D if r['jsonld']),'microdata>0:',sum(1 for r in D if r['microdata']),'rdfa>0:',[(P(r),r['rdfa']) for r in D if r['rdfa']][:3])
print('main doc content-encoding:',dict(collections.Counter(str(r['mainNet'].get('ce')) for r in D)),'cache-control:',dict(collections.Counter(str(r['mainNet'].get('cc')) for r in D)))
print('status:',dict(collections.Counter(r['mainNet'].get('status') for r in D)))
print('canonical self:',sum(1 for r in D if r['canonical']==r['reqUrl']),'/',len(D),' noindex:',sum(1 for r in D if r['robots'] and 'noindex' in r['robots']),' robots none:',[P(r) for r in D if not r['robots']])
t=collections.Counter(r['title'] for r in D); print('dup titles:',[k for k,v in t.items() if v>1])
print('h1 count dist (all):',dict(collections.Counter(len(r['h']['h1']) for r in D))); print('no h1 pages:',[P(r) for r in D if len(r['h']['h1'])==0]); print('multi h1:',[(P(r),r['h']['h1']) for r in D if len(r['h']['h1'])>1])
print('zero headings:',[P(r) for r in D if sum(len(v) for v in r['h'].values())==0])
print('h1 articles dist:',dict(collections.Counter(len(r['h']['h1']) for r in A)))
print('desc none:',[P(r) for r in D if not r['desc']])
d=collections.defaultdict(list)
for r in D:
    if r['desc']: d[r['desc']].append(P(r))
print('dup desc:',[v for v in d.values() if len(v)>1])
print('lang:',dict(collections.Counter(r['lang'] for r in D)),'viewport none:',sum(1 for r in D if not r['viewport']),'charset',dict(collections.Counter(r['charset'] for r in D)))
print('js errors pages:',[(P(r),r['jsErrors'][:1]) for r in D if r['jsErrors']][:5])
print('failed reqs:',[(P(r),x['url'][:80],x.get('failed') or x.get('status')) for r in D for x in r['net'] if (x.get('failed') and 'ABORTED' not in x.get('failed')) or (x.get('status') or 200)>=400][:12])
print('time els:',sum(len(r['sem']['time']) for r in D),'article els:',sum(r['sem']['article'] for r in D))
suf='｜ソフトバンクのIoT Magazine｜ソフトバンクのIoT'
print('title suffix double:',sum(1 for r in D if r['title'].endswith(suf)), 'non-article:',[P(r) for r in D if r['title'].endswith(suf) and not r.get('isArticle')])
print('title endings:',dict(collections.Counter(('｜'+r['title'].split('｜')[-1]) if '｜' in r['title'] else r['title'][-25:] for r in D)))
print('titles of key pages:',[(P(r),r['title']) for r in D if P(r) in('/','/blog/','/news/','/policy/','/special/1nce/','/business/','/blog/ai/')])
