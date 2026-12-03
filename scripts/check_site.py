#!/usr/bin/env python3
"""Offline audit for the deploy-ready static site, using Python stdlib only.
Run from the root of this extracted repository: python3 scripts/check_site.py
This validates source files; it cannot establish Google's live index status.
"""
from pathlib import Path
from urllib.parse import urlparse, unquote
import json, re, sys, xml.etree.ElementTree as ET
from html.parser import HTMLParser
ROOT=Path(__file__).resolve().parents[1]
PUB=ROOT/'public'
BASE='https://traduzionigiuratemilano.com'
class H(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True);self.tags=[];self.attr=[]
    def handle_starttag(self,tag,attributes):self.tags.append(tag);self.attr.append((tag,dict(attributes)))
def page_path(url):
    p=urlparse(url).path
    return PUB / (unquote(p).lstrip('/')+'index.html' if p.endswith('/') else unquote(p).lstrip('/'))
errors=[]; pages=list(PUB.rglob('index.html'))
urls=set();hreflangs={};idx={}
for f in pages:
    path='/'+f.relative_to(PUB).parent.as_posix().strip('.')
    path=path.replace('//','/')
    if not path.endswith('/'):path+='/'
    expected=BASE+path
    h=H(); h.feed(f.read_text('utf-8'))
    get=lambda tag,**kv: [d for t,d in h.attr if t==tag and all(d.get(k)==v for k,v in kv.items())]
    title=bool(get('title')) # title text checked by separate regex
    raw=f.read_text('utf-8')
    if not re.search(r'<title>[^<]+</title>',raw):errors.append(f'{f}: missing page title')
    if len(get('h1'))!=1:errors.append(f'{f}: expected exactly one h1')
    can=[x.get('href') for x in get('link',rel='canonical')]
    if can!=[expected]:errors.append(f'{f}: canonical {can} vs {expected}')
    robots=[x.get('content','') for x in get('meta',name='robots')]
    indexing=not any('noindex' in x.lower() for x in robots)
    idx[expected]=indexing
    if not get('meta',name='description'):errors.append(f'{f}: missing meta description')
    if not get('html'):errors.append(f'{f}: no html element')
    for tag,d in h.attr:
        if tag in ('a','link','script','img'):
            val=d.get('href') or d.get('src')
            if val and val.startswith('/') and not val.startswith('//'):
                target=page_path(val)
                if not target.is_file() and not (PUB/val.lstrip('/')).is_file():errors.append(f'{f}: broken URL {val}')
    hreflangs[expected]={x['hreflang']:x['href'] for x in get('link',rel='alternate') if x.get('hreflang') and x.get('href')}
    urls.add(expected)
# Reciprocation: every hreflang variant should point back to all equivalents
for src,alts in hreflangs.items():
    for language,dest in alts.items():
        if dest not in urls:errors.append(f'{src}: missing hreflang destination {dest}')
        elif language!='x-default' and src not in hreflangs.get(dest,{}).values():errors.append(f'{src}: hreflang not reciprocal: {dest}')
xt=ET.parse(PUB/'sitemap.xml')
sm=[x.text for x in xt.iter() if x.tag.endswith('}loc') or x.tag=='loc']
if len(sm)!=len(set(sm)):errors.append('sitemap contains duplicate loc')
for u in sm:
    if u not in urls:errors.append(f'sitemap URL has no page: {u}')
    if not idx.get(u):errors.append(f'sitemap contains noindex URL: {u}')
for u in urls:
    if idx[u] and u not in sm:errors.append(f'indexable page missing sitemap: {u}')
robots=(PUB/'robots.txt').read_text('utf-8')
if 'Sitemap: '+BASE+'/sitemap.xml' not in robots:errors.append('robots sitemap incorrect')
if 'Disallow: /' in robots:errors.append('robots blocks site')
conf=json.loads((ROOT/'vercel.json').read_text('utf-8'))
if conf.get('outputDirectory')!='public' or conf.get('trailingSlash') is not True:errors.append('vercel output/trailingSlash config mismatch')
if errors:
    print('FAIL',len(errors),'problems');print('\n'.join(errors));sys.exit(1)
print(f'PASS: {len(pages)} HTML pages, {len(sm)} indexable sitemap URLs, canonical/hreflang/internal links, robots and deployment config')
