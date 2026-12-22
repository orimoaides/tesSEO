import sys,re,json,subprocess,os,urllib.parse as U
from html.parser import HTMLParser
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
VOID={'area','base','br','col','embed','hr','img','input','link','meta','source','track','wbr'}
class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True)
        s.title='';s.meta={};s.canon=None;s.lang=None;s.h={1:[],2:[],3:[]};s.cur=None;s.buf=[]
        s.ld=[];s.inld=0;s.ldbuf=[];s.intitle=0;s.skip=0
        s.scope={'article':0,'main':0};s.has={'article':0,'main':0,'time':0,'nav':0}
        s.imgs=[];s.links=[];s.a=None;s.abuf=[];s.text=[];s.maintext=[];s.micro=set();s.head=1
    def inmain(s):
        if s.has['article'] or s.has['main']:
            return s.scope['article']>0 or s.scope['main']>0
        return True
    def handle_starttag(s,t,a):
        a=dict(a)
        if t=='html': s.lang=a.get('lang')
        if t=='body': s.head=0
        if t=='title' and s.head and not s.title: s.intitle=1
        if t=='meta':
            k=(a.get('name') or a.get('property') or '').lower()
            if k and k not in s.meta: s.meta[k]=a.get('content') or ''
        if t=='link' and 'canonical' in (a.get('rel') or '').lower(): s.canon=a.get('href')
        if t=='script':
            if 'ld+json' in (a.get('type') or ''): s.inld=1;s.ldbuf=[]
            else: s.skip+=1
        if t in('style','noscript','template'): s.skip+=1
        if t in s.scope: s.scope[t]+=1;s.has[t]=1
        if t in('time','nav'): s.has[t]+=1
        if a.get('itemtype'): s.micro.add(a['itemtype'].rstrip('/').split('/')[-1])
        if a.get('typeof'): s.micro.add(a['typeof'])
        if t in('h1','h2','h3'): s.cur=int(t[1]);s.buf=[]
        if t=='img' and s.inmain():
            s.imgs.append({'alt':a.get('alt'),'wh':bool(a.get('width') and a.get('height')),'lazy':a.get('loading')=='lazy','src':a.get('src') or a.get('data-src') or ''})
            if s.a is not None: s.abuf.append(a.get('alt') or '')
        if t=='a' and a.get('href') and s.inmain(): s.a=a['href'];s.abuf=[]
    def handle_endtag(s,t):
        if t=='title': s.intitle=0
        if t=='script':
            if s.inld: s.ld.append(''.join(s.ldbuf));s.inld=0
            else: s.skip=max(0,s.skip-1)
        if t in('style','noscript','template'): s.skip=max(0,s.skip-1)
        if t in s.scope: s.scope[t]=max(0,s.scope[t]-1)
        if t in('h1','h2','h3') and s.cur: s.h[s.cur].append(re.sub(r'\s+',' ',''.join(s.buf)).strip());s.cur=None
        if t=='a' and s.a is not None: s.links.append((s.a,re.sub(r'\s+',' ',''.join(s.abuf)).strip()));s.a=None
    def handle_data(s,d):
        if s.intitle: s.title+=d
        if s.inld: s.ldbuf.append(d);return
        if s.skip: return
        if s.cur: s.buf.append(d)
        if s.a is not None: s.abuf.append(d)
        s.text.append(d)
        if s.inmain(): s.maintext.append(d)
def flat(o,out):
    if isinstance(o,list):
        for x in o: flat(x,out)
    elif isinstance(o,dict):
        if '@graph' in o: flat(o['@graph'],out)
        if '@type' in o: out.append(o)
        for k,v in o.items():
            if k!='@graph' and isinstance(v,(dict,list)) and k in('mainEntity','mainEntityOfPage','hasPart','isPartOf'): flat(v,out)
def types(o):
    t=o.get('@type');return t if isinstance(t,list) else [t]
def audit(name,url):
    os.makedirs('pages',exist_ok=True);f=f'pages/{name}.html'
    if os.path.exists(f) and os.path.exists(f+'.meta'):
        class _R: pass
        r=_R();r.stdout=open(f+'.meta').read()
    else:
      r=subprocess.run(['curl','-sL','-m','30','--compressed','-A',UA,'-o',f,'-w','%{http_code} %{url_effective}',url],capture_output=True,text=True)
      open(f+'.meta','w').write(r.stdout)
    code,final=(r.stdout.split(' ',1)+[''])[:2]
    raw=open(f,'rb').read();h=raw.decode('utf-8',errors='ignore')
    p=P()
    try: p.feed(h)
    except Exception as e: pass
    R={'name':name,'url':url,'status':code,'final':final,'bytes':len(raw)}
    R['https']=final.startswith('https://')
    R['title']=re.sub(r'\s+',' ',p.title).strip();R['title_len']=len(R['title'])
    d=p.meta.get('description','');R['desc_len']=len(d);R['desc']=d[:80]
    R['canonical']=p.canon
    n=lambda u:(u or '').split('#')[0].split('?')[0].rstrip('/').replace('http://','https://')
    R['canonical_self']=bool(p.canon) and n(U.urljoin(final,p.canon))==n(final)
    R['noindex']='noindex' in p.meta.get('robots','').lower()
    R['robots']=p.meta.get('robots','')
    R['lang']=p.lang;R['viewport']='viewport' in p.meta
    R['h1_n']=len(p.h[1]);R['h1']=(p.h[1][0] if p.h[1] else '')[:70];R['h2_n']=len(p.h[2]);R['h3_n']=len(p.h[3])
    R['h1_in_title']=bool(p.h[1]) and (p.h[1][0][:15] in R['title'])
    objs=[];allobjs=[]
    bad=0
    for s in p.ld:
        try:
            j=json.loads(s.strip());flat(j,objs)
            def walk(o):
                if isinstance(o,dict):
                    allobjs.append(o)
                    for v in o.values(): walk(v)
                elif isinstance(o,list):
                    for v in o: walk(v)
            walk(j)
        except Exception: bad+=1
    R['ld_blocks']=len(p.ld);R['ld_bad']=bad
    ts=sorted({t for o in objs for t in types(o) if t});R['ld_types']=ts;R['micro']=sorted(p.micro)
    art=next((o for o in objs if set(types(o))&{'Article','BlogPosting','NewsArticle','TechArticle','Report','ScholarlyArticle'}),None)
    R['art']=bool(art)
    if art:
        ids={o.get('@id'):o for o in allobjs if isinstance(o,dict) and o.get('@id') and len(o)>1}
        au=art.get('author');au=au if isinstance(au,list) else [au] if au else []
        au=[ids.get(x.get('@id'),x) if (isinstance(x,dict) and set(x.keys())<={'@id'}) else x for x in au]
        au=[x for x in au if isinstance(x,dict)]
        R['art_type']=types(art)
        R['art_headline']=bool(art.get('headline'));R['art_image']=bool(art.get('image'))
        R['art_pub']=str(art.get('datePublished') or '')[:25];R['art_mod']=str(art.get('dateModified') or '')[:25]
        R['art_author']=[(str(x.get('@type')),str(x.get('name'))[:24],bool(x.get('url') or x.get('sameAs'))) for x in au][:3]
        R['art_publisher']=bool(art.get('publisher'))
    R['breadcrumb_ld']=('BreadcrumbList' in ts) or ('BreadcrumbList' in p.micro)
    txt=re.sub(r'\s+',' ',''.join(p.text));mt=re.sub(r'\s+',' ',''.join(p.maintext))
    R['text_len']=len(txt);R['main_len']=len(mt);R['has_article']=bool(p.has['article']);R['has_main']=bool(p.has['main']);R['time_tags']=p.has['time']
    dm=re.findall(r'(公開日?|投稿日?|掲載日?|作成日?|更新日?|最終更新日?|Published|Updated|Posted)[^0-9]{0,12}(20\d\d[./年\-]\s?\d{1,2}[./月\-]\s?\d{1,2})',txt)
    R['date_labeled']=sorted({a for a,b in dm})[:6]
    R['date_any']=len(re.findall(r'20\d\d[./年\-]\s?\d{1,2}[./月\-]\s?\d{1,2}',mt))
    R['author_words']=sorted(set(re.findall(r'監修者?|執筆者?|著者|ライター|編集部|この記事を書いた人|プロフィール|筆者|Written by|Author',mt)))[:8]
    R['author_links']=len({l for l,_ in p.links if re.search(r'/(author|authors|writer|writers|profile|member|supervisor|people|editor)s?/',l)})
    R['toc']=bool(re.search(r'目次|Table of contents|INDEX',mt)) or bool(re.search(r'class="[^"]*(toc|table-of-contents|mokuji)',h,re.I))
    im=[i for i in p.imgs if not i['src'].startswith('data:')]
    R['img_n']=len(im);R['img_alt']=sum(1 for i in im if i['alt'] and i['alt'].strip());R['img_alt_missing']=sum(1 for i in im if i['alt'] is None);R['img_wh']=sum(1 for i in im if i['wh']);R['img_lazy']=sum(1 for i in im if i['lazy'])
    host=U.urlparse(final).netloc
    il=[(l,t) for l,t in p.links if U.urlparse(U.urljoin(final,l)).netloc==host and not l.startswith('#')]
    el=[(l,t) for l,t in p.links if U.urlparse(U.urljoin(final,l)).netloc not in('',host) and l.startswith('http')]
    R['links_int']=len(il);R['links_ext']=len(el)
    R['links_generic']=sum(1 for l,t in p.links if re.fullmatch(r'(こちら|コチラ|ここ|詳細|詳しくはこちら|詳細はこちら|こちらから|click here|here|more|read more|続きを読む)[\s>»→]*',t,re.I))
    R['links_empty']=sum(1 for l,t in p.links if not t and not l.startswith('#'))
    R['og']=[k for k in('og:title','og:description','og:image','og:type','twitter:card','article:published_time','article:modified_time') if k in p.meta]
    R['meta_keywords']='keywords' in p.meta
    return R
if __name__=='__main__':
    out=[]
    for line in open(sys.argv[1]):
        line=line.strip()
        if not line or line.startswith('#'): continue
        name,url=line.split()[:2]
        try: out.append(audit(name,url))
        except Exception as e: out.append({'name':name,'url':url,'error':repr(e)})
    json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
    print(len(out),'audited')
