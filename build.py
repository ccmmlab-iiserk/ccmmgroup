from pathlib import Path
from docx import Document
from html import escape
from urllib.parse import urlsplit, quote
import shutil
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'_site'
def read(name):
    doc=Document(ROOT/'data'/f'{name}.docx'); records=[]; record={}
    for p in doc.paragraphs:
        s=p.text.strip()
        if s=='---':
            if record: records.append(record); record={}
        elif ':' in s:
            k,v=s.split(':',1); record[k.strip().lower()]=v.strip()
    if record: records.append(record)
    return [r for r in records if r.get('title') or r.get('name')]
def e(s): return escape(str(s),quote=True)
def link(s,label):
    return f'<a href="{e(s)}">{e(label)}</a>' if urlsplit(s).scheme in ('https','http') else ''
def img(s):
    p=ROOT/s
    if s and p.is_file() and p.resolve().is_relative_to(ROOT/'images'):
        return f'<img loading="lazy" src="{e(quote(s))}" alt="">'
    return ''
def cards(records,kind):
    result=[]
    for r in records:
        title=r.get('title',r.get('name','')); meta=' · '.join(r.get(k,'') for k in ('year','date','role','journal','volume','pages') if r.get(k))
        result.append(f'<article class="entry" data-year="{e(r.get("year",""))}">{img(r.get("image",""))}<div><small>{e(meta)}</small><h3>{e(title)}</h3><p>{e(r.get("authors",""))}</p><p>{e(r.get("description",""))}</p><p>{link(r.get("doi",r.get("link","")),"Read more")} {link(r.get("website",""),"Profile")}</p></div></article>')
    return ''.join(result) or '<p class="empty">Content will be added by the laboratory.</p>'
nav={'index':'Home','leader':'Group leader','research':'Research','members':'Members','publications':'Publications','news':'Lab news','gallery':'Gallery','contact':'Contact'}
def page(key,body):
    menu=''.join(f'<a href="{k}.html"'+(' aria-current="page"' if k==key else '')+f'>{v}</a>' for k,v in nav.items())
    (OUT/f'{key}.html').write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{nav[key]} | CCMM Lab</title><link rel="stylesheet" href="style.css"></head><body><header><div class="brand">CCMM <span>RESEARCH GROUP</span></div><p>Computational Chemistry &amp; Molecular Modelling · IISER Kolkata</p><nav>{menu}</nav></header><main>{body}</main><footer>CCMM Research Group · Department of Chemical Sciences · IISER Kolkata<br>Research Complex, S-332</footer><script src="site.js"></script></body></html>''',encoding='utf-8')
def build():
    if OUT.exists(): shutil.rmtree(OUT)
    OUT.mkdir()
    for d in ('images','gallery'): shutil.copytree(ROOT/d,OUT/d,ignore=shutil.ignore_patterns('.gitkeep','README.md'))
    for f in ('style.css','site.js'): shutil.copy(ROOT/f,OUT/f)
    pubs=sorted(read('publications'),key=lambda r:r.get('year',''),reverse=True); news=sorted(read('lab-news'),key=lambda r:r.get('date',''),reverse=True)
    research=cards(read('research'),'research')
    page('index',f'<section class="hero"><small>DEPARTMENT OF CHEMICAL SCIENCES</small><h1>Understanding chemistry<br>at the molecular level.</h1><p>Quantum chemistry, molecular modelling and mechanistic investigations at IISER Kolkata.</p><a class="cta" href="research.html">Explore our research</a></section><h2>Research interests</h2>{research}<div class="columns"><section><h2>Selected publications</h2>{cards(pubs[:3],"pub")}<a href="publications.html">All publications →</a></section><section><h2>Latest news</h2>{cards(news[:3],"news")}<a href="news.html">All news →</a></section></div>')
    page('research','<h1>Research</h1>'+research)
    page('leader','<h1>Group leader</h1>'+cards(read('leader'),'member'))
    page('members','<h1>Our team</h1><h2>Current members</h2>'+cards(read('current-members'),'member')+'<h2>Alumni</h2>'+cards(read('alumni'),'member'))
    years=sorted({r.get('year','') for r in pubs if r.get('year')},reverse=True)
    page('publications','<h1>Publications</h1><div class="filters"><input id="search" aria-label="Search publications" placeholder="Search authors, titles, journals"><select id="year" aria-label="Publication year"><option value="">All years</option>'+''.join(f'<option>{e(y)}</option>' for y in years)+'</select></div><div id="entries">'+cards(pubs,'pub')+'</div><p id="no-results" hidden>No matching publications.</p>')
    page('news','<h1>Lab news</h1>'+cards(news,'news'))
    albums=[]
    for folder in sorted((ROOT/'gallery').iterdir(),reverse=True):
        if not folder.is_dir(): continue
        photos=[p for p in sorted(folder.iterdir()) if p.is_file() and p.suffix.lower() in ('.jpg','.jpeg','.png','.webp','.gif')]
        if photos: albums.append('<section><h2>'+e(folder.name.replace('-',' '))+'</h2><div class="photos">'+''.join(f'<a href="{e(quote(p.relative_to(ROOT).as_posix()))}"><img loading="lazy" src="{e(quote(p.relative_to(ROOT).as_posix()))}" alt="{e(p.stem)}"></a>' for p in photos)+'</div></section>')
    page('gallery','<h1>Gallery</h1>'+(''.join(albums) or '<p>Lab photographs will appear here when uploaded.</p>')+'<dialog id="viewer"><button id="close">Close</button><button id="prev">Previous</button><button id="next">Next</button><img alt="Gallery photograph"></dialog>')
    page('contact','<h1>Contact us</h1><article><h2>CCMM Research Lab</h2><p>Department of Chemical Sciences<br>Research Complex, Lab S-332<br>IISER Kolkata, India</p><p><a href="https://ccmmlab072.wixsite.com/my-site">Original laboratory website</a></p></article>')
    print(f'Built {len(nav)} pages, {len(pubs)} publications, {len(news)} news items, {len(albums)} albums.')
if __name__=='__main__': build()
