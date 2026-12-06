from pathlib import Path
from bs4 import BeautifulSoup
import json, copy, xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1]; P=R/'public'; base='https://traduzionigiuratemilano.com'; roots={'it':'/it/news-blog/','en':'/en/insights/','zh':'/zh/insights/'}
source={'law':('https://aci.gov.it/codice-della-strada/art-135/','ACI – Art. 135'),'mit':('https://mit.gov.it/index.php/traduzione-ufficiale-della-patente-di-guida','MIT – Traduzione ufficiale della patente'),'court':('https://tribunale-milano.giustizia.it/it/traduzioni_e_perizie.page','Tribunale di Milano – Asseverazioni'),'hcch':('https://www.hcch.net/en/news-archive/details/?varevent=947','HCCH – Apostille China'),'culture':('https://ca-milano.giustizia.it/it/la_fronte_del_palazzo.page','Corte d’Appello di Milano – La fronte del palazzo'),'sixt':('https://www.sixt.it/help-center/articles/ho-bisogno-della-patente-internazionale-per-noleggiare-con-sixt/','SIXT Help Centre')}
labels={'it':('Guide giuridiche','Casi e pratica','Cultura giuridica','Fonti e approfondimenti','Servizi e guide correlate','Adattamento editoriale da precedenti temi divulgativi dello Studio (WeChat e Xiaohongshu); link e date originali non ancora verificati.'),'en':('Legal guides','Cases and practice','Legal culture','Sources and further reading','Related services and guides','Editorial adaptation of earlier studio educational topics (WeChat and Xiaohongshu); original links and publication dates are not yet verified.'),'zh':('法律解读','实务案例与指南','法律文化','官方资料及参考','相关服务与专业指南','根据工作室此前微信公众号（tesoromilano）及小红书科普主题整理；原始发表链接和日期尚未核实。')}
items=[]
for line in (R/'content/social-articles.txt').read_text().splitlines():
 if line.startswith('@@ '):
  slug,cat=map(str.strip,line[3:].split('|')); a={'slug':slug,'category':cat,'translations':{}};items.append(a)
 elif line[:3] in ('IT|','EN|','ZH|'):
  lang,title,desc=line.split('|',2); lang=lang.lower(); t={'title':title,'description':desc,'sections':[]};a['translations'][lang]=t
 elif line.startswith('# '): t['sections'].append(line[2:].split('|',1))
old=json.loads((R/'content/insights.json').read_text()); old=[a for a in old if a['slug'] not in {b['slug'] for b in items}]
for a in items:
 slug=a['slug']; keys=['law','mit'];
 if slug=='precetti-palazzo-giustizia': keys=['culture','court']
 elif slug=='patente-inglese-apostille': keys+=['hcch']
 elif slug in ('come-asseverare-patente','patente-traduzione-indiretta','traduzioni-urgenti-festivita'): keys+=['court']
 elif slug in ('noleggio-rifiutato-aeroporto','ritiro-patente-aeroporto'):keys+=['sixt']
 a['sources']=[source[k] for k in keys]; a['related']=[{'it':'/traduzione-giurata-patente-estera/','en':'/en/driving-licence-translation/','zh':'/zh/patente/'},{'it':'/ritiro-documenti/','en':'/en/pickup/','zh':'/zh/lingqu/'}]
 if slug=='precetti-palazzo-giustizia':a['related']=[{'it':'/it/interprete-legale-cinese-milano/','en':'/en/legal-interpreter-milan/','zh':'/zh/falv-gongzheng-kouyi/'},{'it':'/chi-siamo/','en':'/en/team/','zh':'/zh/tuandui/'}]
 if slug=='patente-inglese-apostille':a['related'].append({'it':'/it/apostille-milano/','en':'/en/apostille-services-milan/','zh':'/zh/apostille-italy/'})
 for l,r in roots.items():
  t=a['translations'][l];path=r+slug+'/'; url=base+path
  s=BeautifulSoup((P/(r.strip('/')+'/sixt-patente-cinese/index.html')).read_text(),'html.parser'); oldurl=s.select_one('link[rel=canonical]')['href']; s.title.string=t['title']+' | Studio TesoroMilano';s.select_one('meta[name=description]')['content']=t['description']; s.select_one('link[rel=canonical]')['href']=url
  for key,val in [('og:title',t['title']),('og:description',t['description']),('og:url',url)]:s.select_one(f'meta[property="{key}"]')['content']=val
  for key,val in [('twitter:title',t['title']),('twitter:description',t['description'])]:s.select_one(f'meta[name="{key}"]')['content']=val
  for x in s.select('link[hreflang], .lang a[hreflang]'):
   ll=x['hreflang']; target=roots['en' if ll=='x-default' else ll]+slug+'/';x['href']=(base if x.name=='link' else '')+target
  schema=json.loads(s.select_one('script[type="application/ld+json"]').string);schema.update(name=t['title'],headline=t['title'],description=t['description'],url=url,mainEntityOfPage=url,articleSection=labels[l][['legal','practice','culture'].index(a['category'])]);s.select_one('script[type="application/ld+json"]').string=json.dumps(schema,ensure_ascii=False)
  s.h1.string=t['title'];s.select_one('main .intro').string=t['description']; box=s.select_one('main section .container');box.clear()
  def add(tag,txt,parent=box):
   x=s.new_tag(tag);x.string=txt;parent.append(x);return x
  def links(pairs):
   u=s.new_tag('ul');box.append(u)
   for link,text in pairs:
    li=s.new_tag('li');x=s.new_tag('a',href=link);x.string=text;li.append(x);u.append(li)
  for h,p in t['sections']:add('h2',h);add('p',p)
  add('h2',labels[l][3]);links(a['sources']);add('h2',labels[l][4]); pairs=[]
  for rr in a['related']:
   href=rr[l]; target=BeautifulSoup((P/href.strip('/')/'index.html').read_text(),'html.parser');pairs.append((href,target.h1.get_text(' ',strip=True)))
  if slug!='precetti-palazzo-giustizia':
   for ss in ['articolo-135-patenti-extra-ue','sixt-patente-cinese']:
    tt=next(i for i in old if i['slug']==ss);pairs.append((r+ss+'/',tt['translations'][l]['title']))
  pairs.append(('https://www.studiotesoromilano.com/','Studio TesoroMilano'));links(pairs);add('p',labels[l][5]); links([(r,{'it':'Approfondimenti e novità','en':'Legal Insights & News','zh':'法律语言与跨境文件资讯'}[l])]);dest=P/path.strip('/')/'index.html';dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(str(s),encoding='utf-8')
for l,r in roots.items():
 f=P/r.strip('/')/'index.html';s=BeautifulSoup(f.read_text(),'html.parser');box=s.select_one('main section .container');existing={x.get('href') for x in box.select('a')}
 for i,cat in enumerate(['legal','practice','culture']):
  heading=s.new_tag('h2');heading.string=labels[l][i];box.append(heading)
  for a in items:
   if a['category']!=cat or r+a['slug']+'/' in existing:continue
   t=a['translations'][l];h=s.new_tag('h3');x=s.new_tag('a',href=r+a['slug']+'/');x.string=t['title'];h.append(x);box.append(h);p=s.new_tag('p');p.string=t['description'];box.append(p)
 f.write_text(str(s),encoding='utf-8')
 rss=ET.parse(P/f'rss-{l}.xml');channel=rss.getroot().find('channel'); existing={i.findtext('link') for i in channel.findall('item')}
 for a in items:
  url=base+r+a['slug']+'/';t=a['translations'][l]
  if url in existing:continue
  e=ET.SubElement(channel,'item')
  for k,v in [('title',t['title']),('link',url),('guid',url),('description',t['description']),('category',labels[l][['legal','practice','culture'].index(a['category'])])]:ET.SubElement(e,k).text=v
 rss.write(P/f'rss-{l}.xml',encoding='utf-8',xml_declaration=True)
# add cross links to pre-existing high-value articles and primary licence services
for l,r in roots.items():
 for path in [r+'sixt-patente-cinese/',r+'articolo-135-patenti-extra-ue/']:
  f=P/path.strip('/')/'index.html';s=BeautifulSoup(f.read_text(),'html.parser');box=s.select_one('main section .container');u=s.new_tag('ul');
  for a in items[:6]:
   href=r+a['slug']+'/'
   if s.select_one(f'a[href="{href}"]'):continue
   li=s.new_tag('li');x=s.new_tag('a',href=href);x.string=a['translations'][l]['title'];li.append(x);u.append(li)
  if u.contents:box.append(u)
  f.write_text(str(s),encoding='utf-8')
ns='http://www.sitemaps.org/schemas/sitemap/0.9';ET.register_namespace('',ns);sm=ET.parse(P/'sitemap.xml');root=sm.getroot();seen={x.text for x in root.iter('{'+ns+'}loc')}
for a in items:
 for l,r in roots.items():
  url=base+r+a['slug']+'/'
  if url not in seen:ET.SubElement(ET.SubElement(root,'{'+ns+'}url'),'{'+ns+'}loc').text=url
sm.write(P/'sitemap.xml',encoding='utf-8',xml_declaration=True)
(R/'content/insights.json').write_text(json.dumps(old+items,ensure_ascii=False,indent=2),encoding='utf-8')
