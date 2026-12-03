#!/usr/bin/env python3
"""Update the static professional cards after adding VERIFIED, CONSENTED information.
Usage: python3 scripts/update_professionisti.py
Only profiles with published=true render. Photos must already exist in public/assets/team/.
Requires Python standard library only.
"""
from pathlib import Path
import html,json,re
ROOT=Path(__file__).resolve().parents[1]
PUB=ROOT/'public'
profiles=json.loads((ROOT/'content/professionisti.json').read_text(encoding='utf-8'))
paths={'it':'professionisti/index.html','en':'en/team/index.html','zh':'zh/tuandui/index.html'}
def card(p,lang):
    esc=html.escape
    photo=p.get('photo','').strip()
    if photo and photo.startswith('/assets/team/') and (PUB/photo.lstrip('/')).is_file():
        pic=f'<img src="{esc(photo,quote=True)}" alt="{esc(p["name"])}" loading="lazy" width="220" height="260">'
    else:
        pic=f'<div class="team-initials" aria-hidden="true">{esc(p.get("initials",""))}</div>'
    li=''.join('<li>'+esc(item)+'</li>' for item in p['specialties'][lang])
    return f'<article class="team-card"><div class="team-photo">{pic}</div><div class="team-bio"><span class="team-role">{esc(p["role"][lang])}</span><h2>{esc(p["name"])}</h2><p class="team-languages">{esc(p["languages"][lang])}</p><p>{esc(p["qualification"][lang])}</p><ul>{li}</ul></div></article>'
for lang,path in paths.items():
    target=PUB/path
    raw=target.read_text(encoding='utf-8')
    rendered='<div class="team-cards">'+''.join(card(p,lang) for p in profiles if p.get('published') is True)+'</div>'
    new,count=re.subn(r'(?<=<!-- TEAM_CARDS_START -->).*?(?=<!-- TEAM_CARDS_END -->)',lambda _:rendered,raw,flags=re.S)
    if count!=1: raise ValueError(f'Team marker missing or duplicated: {target}')
    target.write_text(new,encoding='utf-8')
    print('Updated:',target.relative_to(ROOT))
