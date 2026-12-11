# -*- coding: utf-8 -*-
import os, json, shutil, html, re
from data import *
from svc import S
from areas import A
OUT='site'; SRC='src'; E=html.escape
SV={s['slug']:s for s in S}
def J(o): return json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
I=lambda d,fill=False:f'<svg viewBox="0 0 24 24" fill="{"currentColor" if fill else "none"}" stroke="{"none" if fill else "currentColor"}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
IC={'phone':I('<path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/>',True),
 'text':I('<path d="M12 3C6.5 3 2 6.6 2 11c0 2.4 1.3 4.6 3.4 6.1L4.5 21l4.3-2.4c1 .3 2.1.4 3.2.4 5.5 0 10-3.6 10-8s-4.5-8-10-8z"/>',True),
 'mail':I('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>'),
 'motor':I('<path d="M8 3h7l2 4v5h-3v6l-2 3-2-3v-6H7V7z"/><path d="M10 7h4"/>'),
 'motor2':I('<path d="M9 2h6v6H9zM10 8v7l2 3 2-3V8M8 18h8"/>'),
 'shield':I('<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>'),
 'prop':I('<circle cx="12" cy="12" r="2"/><path d="M12 10c-1-4 0-7 2-7s2 4-2 7zM13.7 13c3.5 1.6 5.5 4 4.5 5.7s-4.3-.2-6.2-3.8zM10.3 13c-3.5 1.6-5.5 4-4.5 5.7s4.3-.2 6.2-3.8z"/>'),
 'wrench':I('<path d="M14.7 6.3a4 4 0 0 0-5.4 5.2L3 17.8V21h3.2l6.3-6.3a4 4 0 0 0 5.2-5.4l-2.5 2.5-2.4-.6-.6-2.4z"/>'),
 'gear':I('<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/>'),
 'anchor':I('<circle cx="12" cy="5" r="2"/><path d="M12 7v14M8 11h8M4 14a8 7 0 0 0 16 0"/>'),
 'trailer':I('<path d="M2 15h15l4-4M5 15V9h10v6"/><circle cx="9" cy="18" r="2"/>'),
 'wheel':I('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3"/><path d="M12 3v6M12 15v6M3 12h6M15 12h6"/>'),
 'fish':I('<path d="M3 12c3-4 8-6 12-4l4-3v14l-4-3c-4 2-9 0-12-4z"/><circle cx="8" cy="11" r=".5" fill="currentColor"/>'),
 'pin':I('<path d="M12 22s7-7.5 7-13A7 7 0 0 0 5 9c0 5.5 7 13 7 13z"/><circle cx="12" cy="9" r="2.5"/>'),
 'clock':I('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
 'menu':I('<path d="M4 7h16M4 12h16M4 17h10"/>'),'down':I('<path d="M6 9l6 6 6-6"/>'),
 'left':I('<path d="M15 5l-7 7 7 7"/>'),'right':I('<path d="M9 5l7 7-7 7"/>'),
 'arrow':I('<path d="M4 12h15M13 6l6 6-6 6"/>'),'check':I('<path d="M5 12.5l4.5 4.5L19 7.5"/>'),'x':I('<path d="M6 6l12 12M18 6L6 18"/>'),
}
exec(open('theme.py').read())
exec(open('pages2.py').read())
def seo():
    sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{BASE}{u}</loc><lastmod>2026-12-11</lastmod></url>\n' for u,_,_ in PAGES)+'</urlset>\n'
    open(OUT+'/sitemap.xml','w').write(sm)
    open(OUT+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nDisallow: /{REPO}/admin/\n\nSitemap: {BASE}sitemap.xml\n')
    L=[f'# {NAME}','',f'> Florida marine supply company with two stores, Melbourne and Jacksonville: OEM marine engine parts, boating supplies, Yamaha, Mercury and Honda outboards, Continental trailers and trailer parts. Engine service (outboard, I/O, warranty) is at the Melbourne store only.','',
       '## Stores',f'- Melbourne: {ML["addr"]}, Melbourne, FL {ML["zip"]}. {ML["phone"]}. Parts, supplies, motors, trailers, service department.',f'- Jacksonville: {JX["addr"]}, Jacksonville, FL {JX["zip"]}. {JX["phone"]}. Parts, supplies, motors, trailers.',f'- Hours (both): Mon to Sat 8:30 AM to 5:30 PM, Sun 9 AM to 5 PM.',f'- Email: {EMAIL}','','## Pages']
    L+=[f'- [{t}]({BASE}{u}): {d}' for u,t,d in PAGES]+['','## FAQ']
    for q,a in HOME_FAQ: L+=[f'**{q}**',a,'']
    open(OUT+'/llms.txt','w').write('\n'.join(L))
def assets():
    os.makedirs(OUT+'/img',exist_ok=True)
    for f in os.listdir(SRC+'/img'):
        if f!='logo.jpg': shutil.copy(SRC+'/img/'+f,OUT+'/img/'+f)
    for f in os.listdir('logo'):
        if f.endswith(('.png','.svg')) and f!='logo.png': shutil.copy('logo/'+f,OUT+'/img/'+f)
    shutil.copy(SRC+'/styles.css',OUT+'/styles.css'); shutil.copy(SRC+'/script.js',OUT+'/script.js')
    from PIL import Image
    og=Image.new('RGB',(1200,630),'#031520'); ph=Image.open(SRC+'/img/mercury.webp').convert('RGB'); ph=ph.resize((1120,630)).crop((300,0,930,630)); og.paste(ph,(570,0))
    mk=Image.open('logo/mark-cream.png'); mk=mk.resize((480,int(480*mk.height/mk.width))); og.paste(mk,(45,200),mk)
    from PIL import ImageDraw, ImageFont
    d=ImageDraw.Draw(og)
    try: f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',46); f2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',26)
    except: f=f2=ImageFont.load_default()
    d.text((45,350),'BOATHOUSE',font=f,fill='#F3EEDF'); d.text((45,410),'Discount Marine',font=f2,fill='#F3EEDF'); d.text((45,450),'Melbourne · Jacksonville',font=f2,fill='#B08A3E')
    og.save(OUT+'/img/og.jpg',quality=86)
    open(OUT+'/.nojekyll','w').write('')
if __name__=='__main__':
    if os.path.isdir(OUT):
        for f in os.listdir(OUT):
            p=os.path.join(OUT,f)
            if f=='.git': continue
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    os.makedirs(OUT,exist_ok=True); assets()
    home(); services_hub()
    for s in S: svc_page(s)
    hub('melbourne'); hub('jacksonville')
    for a in A: area_page(a)
    about_page(); reviews_page(); gallery_page(); contact_page(); nf_page(); admin_page(); seo()
    print('built',len(PAGES),'indexable pages')

import re as _re,hashlib as _h2
_v=_h2.md5(b"".join(open(SRC+"/"+f,"rb").read() for f in ["styles.css","script.js","admin.css","admin.js"])).hexdigest()[:8]
for _root,_d,_fs in os.walk(OUT):
    for _f in _fs:
        if _f.endswith(".html"):
            _p=os.path.join(_root,_f);_s=open(_p).read()
            _n=_re.sub(r'((?:styles|script|admin)\.(?:css|js))(?:\?v=[0-9a-f]+)?"',lambda m:m.group(1)+'?v='+_v+'"',_s)
            if _n!=_s: open(_p,"w").write(_n)
