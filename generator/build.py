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
ML=LOC['melbourne']; JX=LOC['jacksonville']
DTEL='+1'+DIRECT.replace('-','')
def call(loc,cls='nv',label=None): return f'<a class="btn {cls}" href="tel:{loc["tel"]}">{IC["phone"]}<span>{label or "Call "+loc["name"]}</span></a>'
def text(cls='gh',label='Text us'): return f'<a class="btn {cls}" href="sms:{DTEL}">{IC["text"]}<span>{label}</span></a>'
def img(key,pre,cls='',eager=False,sizes='(max-width:760px) 92vw, 44vw'):
    alt,w,h=P[key]; ld='loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img class="{cls}" src="{pre}img/{key}-800.webp" srcset="{pre}img/{key}-800.webp 800w, {pre}img/{key}.webp {w}w" sizes="{sizes}" width="{w}" height="{h}" alt="{E(alt)}" {ld} decoding="async">'
def fig(key,pre,cls='ph',sizes='(max-width:760px) 92vw, 44vw'): return f'<figure class="{cls}">{img(key,pre,sizes=sizes)}</figure>'
def marker(s,pre):
    red=s['loc']=='melbourne'
    return f'<a class="mk {"nun" if red else "can"}" href="{pre}services/{s["slug"]}/"><span class="day" aria-hidden="true"><b>{s["mk"]}</b></span><span class="ico">{IC[s["icon"]]}</span><h3>{E(s["name"])}</h3><p>{E(s["short"])}</p><span class="where">{"Melbourne service dept." if red else "Both stores"}</span></a>'
def brand(pre,light=False):
    return f'<a class="brand" href="{pre or "./"}" aria-label="{E(NAME)} home"><img src="{pre}img/{"mark-cream" if light else "mark-navy"}.png" alt="" width="150" height="40"><span><b>BOATHOUSE</b><small>Discount Marine · Melbourne &amp; Jacksonville</small></span></a>'
NAV=[('services/','Services'),('melbourne-fl/','Melbourne'),('jacksonville-fl/','Jacksonville'),('gallery/','Gallery'),('reviews/','Reviews'),('about/','About'),('contact/','Contact')]
def header(pre,cur):
    dd=''.join(f'<a href="{pre}services/{s["slug"]}/"><span class="ico">{IC[s["icon"]]}</span><span><b>{E(s["name"])}</b><small>{E(s["short"])}</small></span></a>' for s in S)
    links=''
    for h,l in NAV:
        ac=' aria-current="page"' if cur==h else ''
        if h=='services/': links+=f'<div class="dd"><a href="{pre}{h}"{ac}>{l}</a><button class="dd-btn" type="button" aria-expanded="false" aria-label="Show all services">{IC["down"]}</button><div class="dd-panel">{dd}</div></div>'
        else: links+=f'<a href="{pre}{h}"{ac}>{l}</a>'
    msub=''.join(f'<a href="{pre}services/{s["slug"]}/">{E(s["name"])}</a>' for s in S)
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="gauge" aria-hidden="true"><i></i><span>0 ft</span></div>
<header class="hd"><div class="wrap">{brand(pre)}
<nav class="nav" aria-label="Main">{links}</nav>
<div class="hd-r"><a class="hcall" href="tel:{ML["tel"]}">{IC["phone"]}<span><small>Melbourne</small><em>{ML["phone"]}</em></span></a><a class="hcall" href="tel:{JX["tel"]}">{IC["phone"]}<span><small>Jacksonville</small><em>{JX["phone"]}</em></span></a><button class="mtog" type="button" aria-expanded="false" aria-controls="mnav" aria-label="Menu">{IC["menu"]}</button></div></div></header>
<nav class="mnav" id="mnav" aria-label="Mobile"><a href="{pre or "./"}">Home</a><button class="acc" type="button" aria-expanded="false">Services {IC["down"]}</button><div class="sub" hidden><a href="{pre}services/">All services</a>{msub}</div>{"".join(f'<a href="{pre}{h}">{l}</a>' for h,l in NAV[1:])}<div class="ctas">{call(ML)}{call(JX)}</div></nav>'''
def footer(pre,cta):
    sv=''.join(f'<li><a href="{pre}services/{s["slug"]}/">{E(s["name"])}</a></li>' for s in S)
    q=f'{pre}contact/#quote'
    return f'''<section class="cta-band" aria-labelledby="cta-h"><div class="rose" aria-hidden="true"></div><div class="wrap">
<p class="kick">Two ports · one Boathouse</p><h2 id="cta-h">{E(cta[0])}</h2><p class="lead">{E(cta[1])}</p>
<div class="ctas">{call(ML,"rd xl","Call Melbourne")}{call(JX,"gr xl","Call Jacksonville")}<a class="btn lt xl" href="{q}"><span>Ask about a part</span></a></div></div></section>
<footer class="ft"><div class="wrap"><div class="cols">
<div class="fbx">{brand(pre,True)}<p>Marine supplies, a huge in-stock inventory of OEM engine parts, outboard motors, Continental trailers and a full trailer department in Melbourne and Jacksonville, plus the service department in Melbourne.</p><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div><h4>Services</h4><ul>{sv}</ul></div>
<div><h4>Melbourne</h4><p>{ML["addr"]}<br>Melbourne, FL {ML["zip"]}</p><a class="big" href="tel:{ML["tel"]}">{ML["phone"]}</a><p><a href="{pre}melbourne-fl/">Melbourne store &amp; areas</a></p></div>
<div><h4>Jacksonville</h4><p>{JX["addr"]}<br>Jacksonville, FL {JX["zip"]}</p><a class="big" href="tel:{JX["tel"]}">{JX["phone"]}</a><p><a href="{pre}jacksonville-fl/">Jacksonville store &amp; areas</a></p></div>
</div><p class="hrs">Both stores: Monday to Saturday 8:30 AM to 5:30 PM, Sunday 9 AM to 5 PM.</p>
<div class="legal"><span>© <span data-year>2026</span> {E(LEGAL)}.</span><span><a href="{pre}about/">About</a> · <a href="{pre}gallery/">Gallery</a> · <a href="{pre}reviews/">Reviews</a> · <a href="{pre}contact/">Contact</a></span><span class="egg">psst… type “ahoy”</span></div></div></footer>
<div class="mbar" role="region" aria-label="Call, text or ask for a quote">{call(ML,"rd","Call MLB")}{call(JX,"gr","Call JAX")}{text("lt","Text")}<a class="btn nv" href="{q}"><span>Quote</span></a></div>
<div class="demo">Design preview by RGWebD <button type="button" aria-label="Dismiss design preview label">×</button></div>'''
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Anton&family=Source+Sans+3:ital,wght@0,400;0,600;0,700;0,800;1,400&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">'
ORG={'@type':'Organization','@id':BASE+'#org','name':NAME,'legalName':LEGAL,'url':BASE,'email':EMAIL,'logo':BASE+'img/mark-navy.png','department':[{'@id':BASE+'melbourne-fl/#store'},{'@id':BASE+'jacksonville-fl/#store'}]}
def store_ld(k):
    L=LOC[k]
    d={'@type':['Store','AutoPartsStore'] if False else 'Store','@id':BASE+L['slug']+'/#store','name':f'{NAME} {L["name"]}','url':BASE+L['slug']+'/','telephone':L['phone'],'email':EMAIL,'image':BASE+'img/storefront.webp',
     'address':{'@type':'PostalAddress','streetAddress':L['addr'],'addressLocality':L['city'],'addressRegion':'FL','postalCode':L['zip'],'addressCountry':'US'},
     'geo':{'@type':'GeoCoordinates','latitude':L['lat'],'longitude':L['lng']},'hasMap':L['gmaps'],'parentOrganization':{'@id':BASE+'#org'},
     'openingHoursSpecification':[{'@type':'OpeningHoursSpecification','dayOfWeek':['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'],'opens':'08:30','closes':'17:30'},{'@type':'OpeningHoursSpecification','dayOfWeek':'Sunday','opens':'09:00','closes':'17:00'}],
     'areaServed':[a[1]+', FL' for a in A if a[2]==k]}
    if k=='melbourne': d['@type']=['Store','AutoRepair']; d['makesOffer']=[{'@type':'Offer','itemOffered':{'@type':'Service','name':s['name']}} for s in S if s['loc']=='melbourne']
    return d
def faq_html(F,hid='faq-h',title='Questions boaters ask'):
    it=''.join(f'<details class="qa"><summary><h3>{E(q)}</h3><span aria-hidden="true">+</span></summary><p>{E(a)}</p></details>' for q,a in F)
    return f'<section class="sec faq" aria-labelledby="{hid}"><div class="wrap narrow"><p class="kick">Soundings</p><h2 id="{hid}">{E(title)}</h2>{it}</div></section>'
def faq_ld(F,url): return {'@type':'FAQPage','@id':url+'#faq','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in F]}
def quote_form(pre,hid='quote-h',sel='melbourne'):
    opts=''.join(f'<option value="{k}"{" selected" if k==sel else ""}>{LOC[k]["name"]} · {LOC[k]["phone"]}</option>' for k in LOC)
    need=''.join(f'<option>{x}</option>' for x in ['An OEM engine part','Outboard or I/O service (Melbourne)','An outboard motor','A boat trailer or trailer parts','Marine supplies or accessories','Something else'])
    return f'''<form class="qf" data-qf novalidate data-ml="{ML["tel"]}" data-jx="{JX["tel"]}" data-mail="{EMAIL}">
<div class="f"><label for="qf-n">Your name</label><input id="qf-n" name="name" autocomplete="name" required></div>
<div class="f"><label for="qf-p">Phone</label><input id="qf-p" name="phone" type="tel" autocomplete="tel" inputmode="tel" required></div>
<div class="f"><label for="qf-s">Which store?</label><select id="qf-s" name="store">{opts}</select></div>
<div class="f"><label for="qf-w">What do you need?</label><select id="qf-w" name="need">{need}</select></div>
<div class="f wide"><label for="qf-d">Engine or boat details</label><textarea id="qf-d" name="details" rows="3" placeholder="Make, model, horsepower, year, serial number or part number"></textarea></div>
<p class="fmsg" role="status" aria-live="polite"></p>
<div class="fbtns"><button class="btn rd" type="submit" data-via="sms">{IC["text"]}<span>Send as a text</span></button><button class="btn gh" type="submit" data-via="mail">{IC["mail"]}<span>Send as an email</span></button></div>
<p class="fnote">Opens your own text or email app with the details filled in. Nothing is stored on this site. Texts go to the store line you pick; if your carrier can't text that line, call it instead.</p></form>'''
def crumbs(path):
    return '<nav class="crumbs" aria-label="Breadcrumb">'+' <span aria-hidden="true">/</span> '.join(f'<a href="{h}">{E(n)}</a>' if h else f'<span aria-current="page">{E(n)}</span>' for n,h in path)+'</nav>'
PAGES=[]
def page(rel,title,desc,body,cur='',ld=None,cta=('Need a part, a motor or a trailer?','Call the store nearest you, or send the details and we will look it up.'),crumb=None,og='storefront',robots='index,follow',extra=''):
    assert 46<=len(title)<=62,(rel,len(title),title); assert 115<=len(desc)<=155,(rel,len(desc),desc)
    depth=rel.count('/'); pre='../'*depth; url=BASE+rel.replace('index.html','')
    g=[ORG,{'@type':'WebSite','@id':BASE+'#site','url':BASE,'name':NAME,'publisher':{'@id':BASE+'#org'}},
       {'@type':'WebPage','@id':url+'#page','url':url,'name':title,'description':desc,'isPartOf':{'@id':BASE+'#site'},'about':{'@id':BASE+'#org'},'primaryImageOfPage':BASE+f'img/{og}.webp','speakable':{'@type':'SpeakableSpecification','cssSelector':['h1','.answer']}}]
    if crumb: g.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':n,'item':BASE+u} for i,(n,u) in enumerate(crumb)]})
    g+=ld or []
    h=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><meta name="robots" content="{robots}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}img/og.jpg"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#00224D">
<link rel="icon" href="{pre}img/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{pre}img/favicon-180.png">{FONTS}<link rel="stylesheet" href="{pre}styles.css">
<script type="application/ld+json">{J({"@context":"https://schema.org","@graph":g})}</script>{extra}</head><body>
{header(pre,cur)}<main id="main">{body.replace("__P__",pre)}</main>{footer(pre,cta)}<script src="{pre}script.js" defer></script></body></html>'''
    p=os.path.join(OUT,rel); os.makedirs(os.path.dirname(p) or OUT,exist_ok=True); open(p,'w').write(h)
    if robots.startswith('index'): PAGES.append((rel.replace('index.html',''),title,desc))
def hero_sub(kick,h1,answer,photo,pre,ctas=None):
    c=ctas or f'{call(ML,"rd")}{call(JX,"gr")}<a class="btn lt" href="{pre}contact/#quote"><span>Ask about a part</span></a>'
    return f'''<section class="sh"><div class="wrap sh-g"><div><p class="kick">{kick}</p><h1>{E(h1)}</h1><p class="answer">{E(answer)}</p><div class="ctas">{c}</div></div>
<div class="port sm">{img(photo,pre,eager=True,sizes="(max-width:760px) 80vw, 34vw")}</div></div></section>'''
def stores_block(pre,only=None):
    out=''
    for k in (only or ['melbourne','jacksonville']):
        L=LOC[k]
        out+=f'''<article class="store {'red' if k=='melbourne' else 'grn'}"><p class="coord">{L["lat"]:.4f}° N · {abs(L["lng"]):.4f}° W</p><h3>{E(L["name"])} store</h3><p class="role">{E(L["role"])}</p>
<p>{IC["pin"]} <a href="{L["gmaps"]}" rel="noopener">{L["addr"]}, {L["city"]}, FL {L["zip"]}</a></p><p>{IC["clock"]} Mon to Sat 8:30 AM to 5:30 PM · Sun 9 AM to 5 PM</p>
<p class="sound"><b>{L["rating"]}</b> stars on Google from <b>{L["count"]}</b> reviews</p><div class="ctas">{call(L,"rd" if k=="melbourne" else "gr","Call "+L["phone"])}<a class="btn gh" href="{pre}{L["slug"]}/"><span>{L["name"]} store page</span></a></div></article>'''
    return out
def svc_cards(pre,which=None): return '<div class="mks">'+''.join(marker(s,pre) for s in S if not which or s['slug'] in which)+'</div>'
# ---------- HOME
HOME_FAQ=[('Where are the Boathouse Discount Marine stores?',f'There are two: Melbourne at {ML["addr"]}, Melbourne, FL {ML["zip"]}, {ML["phone"]}, and Jacksonville at {JX["addr"]}, Jacksonville, FL {JX["zip"]}, {JX["phone"]}.'),
 ('What are the store hours?','Both stores are open Monday to Saturday 8:30 AM to 5:30 PM and Sunday 9 AM to 5 PM. Holiday hours can differ, so call ahead on holidays.'),
 ('Which store does boat engine service?','The service department is at the Melbourne store. It handles routine service, warranty repair and general service on outboards and I/O engines.'),
 ('What engine brands do you carry parts for?','Yamaha, Mercury, Honda, Suzuki, Tohatsu, Volvo Penta, MerCruiser and more, from a huge in-stock inventory of OEM marine engine parts.'),
 ('Do you sell boat trailers?','Yes. Boathouse carries Continental boat trailers and a full trailer department with everything from axles to springs.')]
def home():
    pre=''
    bolts=''.join(f'<i style="--k:{n}"></i>' for n in range(8))
    slides=['storefront','partsbins','honda','jonboats','rods','lifejackets']
    port=''.join(f'<div class="sl{" on" if i==0 else ""}">{img(k,pre,eager=i==0,sizes="(max-width:760px) 86vw, 520px")}</div>' for i,k in enumerate(slides))
    brands=''.join(f'<li><i></i>{b}</li>' for b in BRANDS)
    cats=''.join(f'<li><span>{i+1:02d}</span>{E(c)}</li>' for i,c in enumerate(SUPPLY_CATS))
    revs=''.join(f'<article class="log"><p class="lh">LOG · {E(src)}</p><blockquote>“{E(q)}”</blockquote><p class="who">{E(n)}</p></article>' for n,src,q in REVIEWS)
    hl=''.join(f'<li>“{E(h)}”</li>' for h in HIGHLIGHTS)
    body=f'''<div class="intro" aria-hidden="true"><div class="rose big"><i></i></div><p>Two ports. <b>One Boathouse.</b></p></div>
<section class="hero"><div class="chart" aria-hidden="true"></div><div class="wrap hero-g">
<div class="hcopy"><p class="kick"><span class="dot r"></span>Melbourne <span class="dot g"></span>Jacksonville · Florida</p>
<h1>Marine parts, motors, trailers and service in <em>Melbourne</em> &amp; <em>Jacksonville</em></h1>
<p class="answer">Boathouse Discount Marine is a Florida marine supply store with two locations, Melbourne and Jacksonville, carrying a huge in-stock inventory of OEM engine parts, boating supplies, Yamaha, Mercury and Honda outboards, Continental trailers and a full trailer department. The Melbourne store also runs a full-service department.</p>
<div class="ctas">{call(ML,"rd xl","Call Melbourne")}{call(JX,"gr xl","Call Jacksonville")}<a class="btn lt xl" href="contact/#quote"><span>Ask about a part</span></a></div>
<p class="hrs-s">{IC["clock"]} Open 7 days · Mon to Sat 8:30 to 5:30 · Sun 9 to 5</p></div>
<div class="porthole" data-port><div class="ring">{bolts}</div><div class="glass">{port}</div>
<div class="pctl"><button type="button" data-pnav="-1" aria-label="Previous photo">{IC["left"]}</button><span aria-live="polite"><b data-pn>1</b> / {len(slides)}</span><button type="button" data-pnav="1" aria-label="Next photo">{IC["right"]}</button></div></div></div></section>
<div class="buoys" aria-label="Brands"><ul>{brands}{brands.replace("<li>","<li aria-hidden=\"true\">")}</ul></div>
<section class="sec sound-sec" aria-labelledby="snd-h"><div class="wrap"><h2 id="snd-h" class="sr">Boathouse by the numbers</h2><div class="sounds">
<div><b data-c="4.4">4.4</b><span>Jacksonville Google rating</span></div><div><b data-c="395">395</b><span>Jacksonville Google reviews</span></div><div><b data-c="4.2">4.2</b><span>Melbourne Google rating</span></div><div><b data-c="279">279</b><span>Melbourne Google reviews</span></div><div><b data-c="2">2</b><span>Florida stores</span></div><div><b data-c="7">7</b><span>days a week open</span></div></div></div></section>
<section class="sec" aria-labelledby="svc-h"><div class="wrap"><div class="sec-hd"><p class="kick">Day markers</p><h2 id="svc-h">What can you get at Boathouse?</h2><p class="lead">Red nuns mark the work done at the Melbourne service department. Green cans mark what both stores carry. Red right returning: pick your channel.</p></div>
{svc_cards(pre)}<div class="ctas c"><a class="btn nv" href="services/"><span>All services</span>{IC["arrow"]}</a></div></div></section>
<section class="sec ports" aria-labelledby="ports-h"><div class="wrap"><div class="sec-hd"><p class="kick">Two ports of call</p><h2 id="ports-h">Which Boathouse store is closer to you?</h2><p class="lead">Melbourne covers Brevard County and the Space Coast, up to Cocoa Beach, down toward Vero Beach and inland to Orlando. Jacksonville covers the Westside, Orange Park and Clay County from Blanding Blvd.</p></div>
<div class="stores">{stores_block(pre)}</div></div></section>
<section class="sec split" aria-labelledby="sup-h"><div class="wrap sp-g">{fig("maintshelf",pre)}<div><p class="kick">Ten departments</p><h2 id="sup-h">What marine supplies are in stock?</h2><p class="answer">Both stores carry anchor and docking gear, cleaning supplies, electrical, lighting, cosmetic and driveability maintenance products, marine safety equipment, plumbing and ventilation, seating and covers, and much more, alongside a huge OEM engine parts inventory.</p><ol class="cats">{cats}</ol><a class="btn gh" href="services/marine-supplies/"><span>Marine supplies</span>{IC["arrow"]}</a></div></div></section>
<section class="sec logbook" aria-labelledby="rv-h"><div class="wrap"><div class="sec-hd"><p class="kick">Ship's log</p><h2 id="rv-h">What do customers say about Boathouse?</h2><p class="lead">Straight from Google reviews and the shop's own testimonials. Google's review summary for the Jacksonville store highlights the knowledgeable staff and variety:</p><ul class="hl">{hl}</ul></div>
<div class="logs">{revs}</div><div class="ctas c"><a class="btn gh" href="reviews/"><span>Read more reviews</span>{IC["arrow"]}</a><a class="btn nv" href="{JX["gmaps"]}" rel="noopener"><span>See Jacksonville on Google</span></a></div></div></section>
<section class="sec course" aria-labelledby="crs-h"><div class="wrap"><div class="sec-hd"><p class="kick">Plotting a course</p><h2 id="crs-h">How do you get the right part the first time?</h2></div>
<ol class="legs"><li><b>01</b><h3>Write down the numbers</h3><p>Engine make, model, horsepower, year and serial number. For trailers: hub size, bolt pattern and spring length.</p></li><li><b>02</b><h3>Bring the old part</h3><p>Or a clear photo of it. It is the fastest way to match a gasket, impeller or bearing.</p></li><li><b>03</b><h3>Call or text ahead</h3><p>Ask the store nearest you to check stock before you drive, or send the quote form below.</p></li><li><b>04</b><h3>Back on the water</h3><p>Pick it up, or in Melbourne, leave the install to the service department.</p></li></ol></div></section>
<section class="sec gal-t" aria-labelledby="gt-h"><div class="wrap"><div class="sec-hd"><p class="kick">From the store floor</p><h2 id="gt-h">What does the store look like inside?</h2><p class="lead">Aisles of parts bins, walls of maintenance supplies, racks of life jackets and rods, new outboards and jon boats out front.</p></div>
<div class="gt">{"".join(fig(k,pre,"ph",sizes="(max-width:760px) 46vw, 23vw") for k in ["partsbins","oils","lifejackets","alumacraft"])}</div><div class="ctas c"><a class="btn nv" href="gallery/"><span>Open the gallery</span>{IC["arrow"]}</a></div></div></section>
{faq_html(HOME_FAQ)}
<section class="sec quote" id="quote" aria-labelledby="quote-h"><div class="wrap q-g"><div><p class="kick">Hail the store</p><h2 id="quote-h">Ask about a part, motor, trailer or service</h2><p class="answer">Tell us the store, what you need and your engine or boat details. The form opens a text or an email to Boathouse with everything filled in, so the counter can check stock before you drive over.</p>{text("gh","Text the direct line")}</div>{quote_form(pre)}</div></section>'''
    page('index.html','Boathouse Discount Marine | Melbourne & Jacksonville FL','Marine parts, OEM engine parts, outboard motors, Continental trailers and boat service at two Florida stores, Melbourne and Jacksonville.',body,'',
         ld=[store_ld('melbourne'),store_ld('jacksonville'),faq_ld(HOME_FAQ,BASE)],cta=('Two stores. Seven days. Huge in-stock inventory.','Call Melbourne or Jacksonville, or ask about a part online.'))
# ---------- SERVICES
def services_hub():
    pre='../'
    body=hero_sub('Services','Boat parts, motors, trailers and service','Boathouse Discount Marine offers marine supplies, OEM engine parts, outboard motors, Continental trailers, trailer parts and fishing and boating accessories at both Florida stores, plus outboard, I/O and warranty service at the Melbourne service department.','partsbins',pre)
    body+=f'''<section class="sec"><div class="wrap">{crumbs([("Home","../"),("Services",None)])}<div class="sec-hd"><h2>Which services are at the Melbourne service department?</h2><p class="lead">These four are handled in Melbourne only, at 557 N. Harbor City Blvd. The Jacksonville store does not list engine service; call it for parts.</p></div>{svc_cards(pre,[s["slug"] for s in S if s["loc"]=="melbourne"])}
<div class="sec-hd"><h2>What do both stores carry?</h2><p class="lead">Parts, supplies, motors and trailers are at Melbourne and Jacksonville alike.</p></div>{svc_cards(pre,[s["slug"] for s in S if s["loc"]=="both"])}
<div class="prose"><h2>Why buy parts and service in one place?</h2><p>When the parts counter and the service bay share a building, a missing gasket does not turn into a week-long wait. In Melbourne, the shop can pull the part from the shelf and keep working. In Jacksonville, the counter can match your part from a serial number or a photo so your own project keeps moving. Either way, the goal is the same one Boathouse has always used: we have what you need to keep you on the water.</p></div></div></section>'''
    F=[('Does Jacksonville offer engine service?','Engine service is handled by the Melbourne service department. The Jacksonville store carries parts, supplies, motors and trailers.'),('Which engine brands are serviced in Melbourne?','Yamaha, Mercury, Honda, Suzuki, Tohatsu, Volvo Penta, MerCruiser and BRP engines, plus Minn Kota and MotorGuide trolling motors.'),('How do I check if a part is in stock?','Call Melbourne at (321) 254-2535 or Jacksonville at (904) 778-7775, or send the quote form.')]
    body+=faq_html(F)
    page('services/index.html','Boat Parts, Motors & Marine Service | Boathouse Discount','All Boathouse services: OEM marine parts, supplies, outboard motors, Continental trailers, trailer parts and outboard and I/O service in Melbourne.',body,'services/',ld=[faq_ld(F,BASE+'services/')],crumb=[('Home',''),('Services','services/')])
def svc_page(s):
    pre='../../'; mel=s['loc']=='melbourne'
    inc=''.join(f'<li>{IC["check"]}{E(x)}</li>' for x in s['inc'])
    rel=[x for x in S if x['slug']!=s['slug'] and (x['loc']==s['loc'])][:3]
    areas=[a for a in A if s['slug'] in a[6] and (a[2]=='melbourne' if mel else True)][:8]
    al=''.join(f'<a href="{pre}{LOC[a[2]]["slug"]}/{a[0]}/">{E(a[1])}</a>' for a in areas)
    where=stores_block(pre,['melbourne'] if mel else None)
    ctas=f'{call(ML,"rd","Call Melbourne")}<a class="btn lt" href="{pre}contact/#quote"><span>Book or ask</span></a>' if mel else None
    body=hero_sub(('Red nun · Melbourne service department' if mel else 'Green can · Both stores'),s['h1'],s['answer'],s['ph'],pre,ctas)
    body+=f'''<section class="sec"><div class="wrap">{crumbs([("Home",pre),("Services",pre+"services/"),(s["name"],None)])}<div class="sp-g"><div class="prose"><h2>What does {E(s["name"].lower())} at Boathouse include?</h2><ul class="ticks">{inc}</ul>{"".join(f"<p>{E(p)}</p>" for p in s["paras"])}
<h2>Which brands does Boathouse work with?</h2><p>The brands on the Boathouse floor and in the service bay include {", ".join(BRANDS[:9])} and {BRANDS[9]}, with Continental trailers and Alumacraft boats on the lot. Stock changes, so call ahead.</p></div>{fig(s["ph"] if s["ph"]!="partsbins" else "oils",pre)}</div></div></section>
<section class="sec ports"><div class="wrap"><div class="sec-hd"><h2>Where can you get {E(s["name"].lower())}?</h2><p class="lead">{"Only at the Melbourne store." if mel else "At both Boathouse stores."}</p></div><div class="stores">{where}</div>
{f'<div class="arealinks"><h3>Nearby areas</h3><div>{al}</div></div>' if al else ''}</div></section>
<section class="sec"><div class="wrap"><div class="sec-hd"><h2>What else do boaters ask for?</h2></div>{svc_cards(pre,[x["slug"] for x in rel])}</div></section>'''
    body+=faq_html(s['faq'])
    body+=f'<section class="sec quote" id="quote"><div class="wrap q-g"><div><h2>Ask about {E(s["name"].lower())}</h2><p>Send the details and the store will get back to you.</p></div>{quote_form(pre)}</div></section>'
    ld=[faq_ld(s['faq'],BASE+f'services/{s["slug"]}/'),{'@type':'Service','name':s['name'],'serviceType':s['name'],'provider':{'@id':BASE+'melbourne-fl/#store'} if mel else [{'@id':BASE+'melbourne-fl/#store'},{'@id':BASE+'jacksonville-fl/#store'}],'areaServed':['Brevard County, FL'] if mel else ['Brevard County, FL','Duval County, FL','Clay County, FL'],'description':s['answer']}]
    page(f'services/{s["slug"]}/index.html',s['title'],s['desc'],body,'services/',ld=ld,crumb=[('Home',''),('Services','services/'),(s['name'],f'services/{s["slug"]}/')],og=s['ph'])
# ---------- LOCATIONS
def hub(k):
    L=LOC[k]; pre='../'; mel=k=='melbourne'; ar=[a for a in A if a[2]==k]
    al=''.join(f'<a class="ar" href="{a[0]}/"><b>{E(a[1])}</b><small>{E(a[4][:60])}</small></a>' for a in ar)
    ans=(f'Boathouse Discount Marine Melbourne is at {L["addr"]}, Melbourne, FL {L["zip"]}, on US-1 in Brevard County. It carries marine supplies, OEM engine parts, Yamaha, Mercury and Honda outboards, Continental trailers and trailer parts, and runs the Boathouse service department. Call {L["phone"]}.' if mel else
         f'Boathouse Discount Marine Jacksonville is at {L["addr"]}, Jacksonville, FL {L["zip"]}, on the Westside near I-295. It carries marine supplies, a huge in-stock OEM engine parts inventory, Yamaha, Mercury and Honda outboards, Continental trailers and a full trailer department. Call {L["phone"]}.')
    sv=[s['slug'] for s in S] if mel else [s['slug'] for s in S if s['loc']=='both']
    body=hero_sub(f'{L["lat"]:.4f}° N · {abs(L["lng"]):.4f}° W',f'Boathouse Discount Marine {L["name"]}, FL',ans,'storefront' if not mel else 'oils',pre,f'{call(L,"rd" if mel else "gr","Call "+L["phone"])}<a class="btn gh" href="{L["gmaps"]}" rel="noopener"><span>Directions</span></a><a class="btn lt" href="../contact/#quote"><span>Ask about a part</span></a>')
    blurb=('The Melbourne store is the Boathouse home port on the Space Coast, and the only location with the service department. Brevard boaters can buy the part, the motor or the trailer and get the engine serviced in one stop.' if mel else
           'The Jacksonville store sits on Blanding Blvd. in the Wesconnett area of the Westside, a quick hop from I-295, Orange Park and Clay County. It is a big parts-and-supplies store: aisles of labeled parts bins, walls of oils and maintenance products, racks of life jackets and rods, new Honda outboards on stands and aluminum jon boats out front. Engine service is handled by the Melbourne service department; Jacksonville is the place for parts, supplies, motors and trailers.')
    body+=f'''<section class="sec"><div class="wrap">{crumbs([("Home","../"),(L["name"]+" store",None)])}<div class="sp-g"><div class="prose"><h2>What is at the {L["name"]} store?</h2><p>{E(blurb)}</p><p>Hours are Monday to Saturday 8:30 AM to 5:30 PM and Sunday 9 AM to 5 PM. The store holds a {L["rating"]}-star rating on Google from {L["count"]} reviews.</p></div>{fig("storefront" if mel else "partsbins",pre)}</div>
<div class="stores one">{stores_block(pre,[k])}</div></div></section>
<section class="sec"><div class="wrap"><div class="sec-hd"><h2>What can you get at the {L["name"]} store?</h2></div>{svc_cards(pre,sv)}</div></section>
<section class="sec ports"><div class="wrap"><div class="sec-hd"><h2>Which areas does the {L["name"]} store serve?</h2><p class="lead">Boaters come from across {L["county"]} and beyond. Pick your area for drive routes, local waters and what boaters there shop for most.</p></div><div class="ars">{al}</div></div></section>'''
    F=[(f'Where is the {L["name"]} Boathouse store?',f'{L["addr"]}, {L["city"]}, FL {L["zip"]}. Phone {L["phone"]}.'),(f'What are the {L["name"]} store hours?','Monday to Saturday 8:30 AM to 5:30 PM, Sunday 9 AM to 5 PM.'),
       ('Does this store do engine service?','Yes. The Melbourne store is home to the Boathouse service department for outboards and I/O engines.' if mel else 'Engine service is handled at the Melbourne store. The Jacksonville store carries parts, supplies, motors and trailers.')]
    body+=faq_html(F)+f'<section class="sec quote" id="quote"><div class="wrap q-g"><div><h2>Ask the {L["name"]} store</h2><p>Send your part or boat details and the counter can check stock before you drive over.</p></div>{quote_form(pre,sel=k)}</div></section>'
    t={'melbourne':'Boathouse Discount Marine Melbourne, FL | Parts & Service','jacksonville':'Boathouse Discount Marine Jacksonville, FL | Marine Parts'}[k]
    d={'melbourne':'Boathouse Melbourne at 557 N. Harbor City Blvd.: marine parts, supplies, outboard motors, trailers and the service department. (321) 254-2535.',
       'jacksonville':'Boathouse Jacksonville at 5615 Blanding Blvd.: OEM marine parts, supplies, outboard motors, Continental trailers and trailer parts. (904) 778-7775.'}[k]
    page(f'{L["slug"]}/index.html',t,d,body,L['slug']+'/',ld=[store_ld(k),faq_ld(F,BASE+L['slug']+'/')],crumb=[('Home',''),(L['name']+' store',L['slug']+'/')])
def area_page(a):
    slug,name,k,drive,waters,angle,foc,fq=a; L=LOC[k]; pre='../../'; mel=k=='melbourne'
    rel=f'{L["slug"]}/{slug}/index.html'; url=BASE+rel.replace('index.html','')
    hub_name='Melbourne' if mel else 'Jacksonville'
    ans=f'Boaters in {name} can get marine parts, supplies, outboard motors and trailers at Boathouse Discount Marine {hub_name}, {L["addr"]}, {L["city"]}, FL {L["zip"]}{", which also runs the Boathouse service department" if mel else ""}. {drive.split(";")[0].rstrip(".")}. Call {L["phone"]}.'
    nb=[x for x in A if x[2]==k and x[0]!=slug]; i=[x[0] for x in A].index(slug); nb=sorted(nb,key=lambda x:abs([y[0] for y in A].index(x[0])-i))[:5]
    nbl=''.join(f'<a href="../{x[0]}/">{E(x[1])}</a>' for x in nb)
    F=[fq,(f'What are the store hours for {name} boaters?','The '+hub_name+' store is open Monday to Saturday 8:30 AM to 5:30 PM and Sunday 9 AM to 5 PM.'),
       (f'Can {name} boaters get engine service?',f'Yes. The Boathouse service department at the Melbourne store handles routine service, warranty repair and general service on outboards and I/O engines, a short trip from {name}.' if mel else f'Engine service is handled at the Melbourne store. For {name} boaters, the Jacksonville store on Blanding Blvd. is the stop for OEM parts, supplies, motors, Continental trailers and trailer parts.')]
    body=hero_sub(f'{name} · {L["county"] if slug not in ("vero-beach","orlando","orange-park","lakeside","fleming-island","middleburg") else ("Indian River County" if slug=="vero-beach" else "Orange County" if slug=="orlando" else "Clay County")}',f'Marine parts{" and boat service" if mel else " and supplies"} for {name} boaters',ans,['storefront','partsbins','oils','maintshelf','electrical','lifejackets','jonboats','alumacraft','honda','rods'][i%10],pre,None if mel else f'{call(JX,"gr")}<a class="btn lt" href="{pre}contact/#quote"><span>Ask about a part</span></a>{call(ML,"gh","Melbourne service")}')
    body+=f'''<section class="sec"><div class="wrap">{crumbs([("Home",pre),(hub_name+" store","../"),(name,None)])}<div class="sp-g"><div class="prose">
<h2>How do {E(name)} boaters get to Boathouse?</h2><p>{E(drive)} The store is at {L["addr"]}, {L["city"]}, FL {L["zip"]}, open seven days a week.</p>
<h2>What waters do {E(name)} boaters run?</h2><p>Boats from {E(name)} spend their days on {E(waters)}. {E(angle)}</p>
<h2>What do {E(name)} boaters come in for?</h2><p>The most useful pages for {E(name)} are below: {", ".join(SV[f]["name"] for f in foc)}. {"All of them are available at the Melbourne store." if mel else "Engine service is handled at the Melbourne store; Jacksonville is the stop for parts, supplies, motors and trailers."}</p></div>
<div class="chartcard"><p class="coord">{L["lat"]:.4f}° N · {abs(L["lng"]):.4f}° W</p><p class="cc-h">Course to {E(hub_name)}</p><p>{E(name)} <span aria-hidden="true">→</span> {E(L["addr"])}</p><div class="ctas">{call(L,"rd" if mel else "gr","Call "+L["phone"])}<a class="btn gh" href="{L["gmaps"]}" rel="noopener"><span>Directions</span></a></div></div></div></div></section>
<section class="sec"><div class="wrap"><div class="sec-hd"><h2>Which Boathouse services fit {E(name)}?</h2></div>{svc_cards(pre,foc)}<div class="arealinks"><h3>Nearby areas</h3><div>{nbl}<a href="../">All {hub_name} areas</a></div></div></div></section>'''
    body+=faq_html(F,title=f'{name} boater questions')+f'<section class="sec quote" id="quote"><div class="wrap q-g"><div><h2>Ask from {E(name)}</h2><p>Send your part or boat details to the {hub_name} store.</p></div>{quote_form(pre,sel=k)}</div></section>'
    t=f'Marine Parts & Boat Service near {name}, FL | Boathouse' if mel else f'Marine Parts & Supplies near {name}, FL | Boathouse'
    if len(t)>62: t=t.replace(' | Boathouse','')
    if len(t)<46: t=t.replace('| Boathouse','| Boathouse Discount Marine')
    d=f'{name} boaters: OEM marine parts, supplies, outboard motors and trailers{", plus engine service," if mel else ""} at Boathouse {hub_name}. Call {L["phone"]}.'
    if len(d)<115: d=d.replace('trailers','Continental trailers')
    if len(d)<115: d=d.replace('Boathouse '+hub_name,'Boathouse Discount Marine '+hub_name)
    if len(d)>155: d=d.replace(' Call '+L['phone']+'.','')
    page(rel,t,d,body,L['slug']+'/',ld=[{'@id':BASE+L['slug']+'/#store','@type':store_ld(k)['@type']},faq_ld(F,url)],crumb=[('Home',''),(hub_name+' store',L['slug']+'/'),(name,rel.replace('index.html',''))],og='storefront')
# ---------- ABOUT / REVIEWS / GALLERY / CONTACT
def about_page():
    pre='../'
    body=hero_sub('About Boathouse','About Boathouse Discount Marine','Boathouse Discount Marine is a Florida marine supply company with two stores, Melbourne and Jacksonville. Its goal is outstanding customer service for any boat repair or maintenance project, backed by a huge in-stock inventory of OEM engine parts, boating supplies, outboard motors and trailers.','storefront',pre)
    body+=f'''<section class="sec"><div class="wrap">{crumbs([("Home","../"),("About",None)])}<div class="sp-g"><div class="prose">
<h2>What is Boathouse Discount Marine?</h2><p>Boathouse is a boating supply store in the old sense: a place where the person behind the counter knows a water pump impeller from a lower unit seal and can find the one for your engine. The shelves hold OEM engine parts, oils and lubes, electrical and lighting, safety equipment, docking gear, fishing tackle and more.</p>
<p>Out front and on the floor you will find new Yamaha, Mercury and Honda outboards, Continental boat trailers and aluminum jon boats. Behind it all is a full trailer department with everything from axles to springs.</p>
<h2>Why two stores?</h2><p>Melbourne serves Brevard County and the Space Coast and is home to the service department, which handles routine service, warranty repair and general service on outboards and I/O engines. Jacksonville, on Blanding Blvd., serves the Westside, Orange Park and Clay County with the same deep parts and supplies inventory.</p>
<h2>What does Boathouse promise?</h2><p>The same line has been on the Boathouse website for years: we have what you need to keep you on the water. Customers say it back in their reviews: knowledgeable people, a wide variety of products and personal service.</p></div>{fig("partsbins",pre)}</div></div></section>
<section class="sec ports"><div class="wrap"><div class="stores">{stores_block(pre)}</div></div></section>'''
    F=[('Is Boathouse a locally owned business?','Customers describe it that way in their reviews, and the company is registered as Boathouse Discount Marine LLC.'),('How do I contact Boathouse by email?',f'Email {EMAIL}.'),('Which store has the service department?','The Melbourne store at 557 N. Harbor City Blvd.')]
    body+=faq_html(F)
    page('about/index.html','About Boathouse Discount Marine | Two Florida Stores','About Boathouse Discount Marine: two Florida stores in Melbourne and Jacksonville for OEM marine parts, supplies, motors, trailers and service.',body,'about/',ld=[faq_ld(F,BASE+'about/')],crumb=[('Home',''),('About','about/')])
def reviews_page():
    pre='../'
    revs=''.join(f'<article class="log"><p class="lh">LOG · {E(src)}</p><blockquote>“{E(q)}”</blockquote><p class="who">{E(n)}</p></article>' for n,src,q in REVIEWS)
    hl=''.join(f'<li>“{E(h)}”</li>' for h in HIGHLIGHTS)
    body=hero_sub('Ship\'s log','Boathouse Discount Marine reviews','Boathouse Discount Marine holds a 4.4-star Google rating from 395 reviews at the Jacksonville store and a 4.2-star rating from 279 reviews at the Melbourne store. Customers most often mention the variety of the inventory, the knowledgeable staff and help finding parts.','rods',pre)
    body+=f'''<section class="sec logbook"><div class="wrap">{crumbs([("Home","../"),("Reviews",None)])}<div class="sec-hd"><h2>What do Google reviewers say?</h2><p class="lead">Review highlights quoted from Google's summary of the Jacksonville listing:</p><ul class="hl">{hl}</ul></div><div class="logs">{revs}</div>
<div class="prose"><h2>Where can you read every review?</h2><p>The full, unfiltered review history for both stores lives on Google. The Jacksonville listing has {JX["count"]} reviews and the Melbourne listing has {ML["count"]}. Reading them gives a fair picture of both stores, the praise for the inventory and the staff and the occasional complaint, which is exactly how a real store should look. If you have shopped at Boathouse, leaving a review on Google helps other boaters find the right store.</p>
<div class="ctas"><a class="btn gr" href="{JX["gmaps"]}" rel="noopener"><span>Jacksonville on Google</span></a><a class="btn rd" href="{ML["gmaps"]}" rel="noopener"><span>Melbourne on Google</span></a></div></div></div></section>'''
    F=[('What is the Boathouse Google rating?','Jacksonville: 4.4 stars from 395 reviews. Melbourne: 4.2 stars from 279 reviews.'),('What do customers praise most?','The variety of the inventory, knowledgeable staff and help sourcing the right part.'),('Where can I leave a review?','On the Google listing for the store you visited.')]
    body+=faq_html(F)
    page('reviews/index.html','Boathouse Discount Marine Reviews | Melbourne & Jax','Read Google reviews of Boathouse Discount Marine: 4.4 stars from 395 reviews in Jacksonville and 4.2 stars from 279 reviews in Melbourne, FL.',body,'reviews/',ld=[faq_ld(F,BASE+'reviews/')],crumb=[('Home',''),('Reviews','reviews/')])
def gallery_page():
    pre='../'
    fall=''.join(f'<a class="gi" href="{pre}img/{k}.webp" data-full="{pre}img/{k}.webp">{img(k,pre,sizes="(max-width:760px) 46vw, 30vw")}</a>' for k in P)
    body=hero_sub('From the store floor','Boathouse Discount Marine photo gallery','This gallery shows the inside and outside of the Boathouse stores: aisles of OEM parts bins, walls of oils and maintenance supplies, life jackets, fishing rods, new Honda outboards and aluminum jon boats. The store team manages these photos from its own gallery manager.','lifejackets',pre)
    body+=f'''<section class="sec"><div class="wrap">{crumbs([("Home","../"),("Gallery",None)])}<div class="sec-hd"><h2>What does Boathouse look like inside?</h2><p class="lead">Tap any photo to open it full size. Use the arrow keys to move between photos.</p></div>
<div class="gal" data-gal data-sb="{SB_URL}" data-key="{SB_KEY}" aria-live="polite">{fall}</div>
<div class="prose"><h2>Why look before you drive over?</h2><p>A store this size is hard to picture until you walk it. The photos give a feel for how deep the inventory goes: drawers of small engine parts, shelves of lower unit lube and fuel treatment, racks of life jackets in every size and color, and a fishing aisle that runs the length of the store. If you see something you need, call the store to check stock before you make the trip.</p><h2>What will I find at each store?</h2><p>Both stores carry OEM engine parts, oils and lubes, electrical and lighting, docking gear, safety equipment, fishing tackle and accessories, plus new outboard motors and Continental trailers. The Melbourne store also has the service department for outboards and I/O engines. Jacksonville, on Blanding Blvd., is the stop for parts, supplies, motors and trailers on the Westside.</p></div></div></section>
<dialog class="lb" data-lb><button class="lbx" type="button" aria-label="Close">{IC["x"]}</button><button class="lbp" type="button" aria-label="Previous photo">{IC["left"]}</button><img alt=""><button class="lbn" type="button" aria-label="Next photo">{IC["right"]}</button></dialog>'''
    F=[('Are these real photos of the store?','Yes. They are photos of the Boathouse stores and inventory.'),('Who updates the gallery?','The Boathouse team adds, removes and reorders photos from a private gallery manager.'),('Can I send a photo of a part I need?','Yes. Use the text option or the quote form on the contact page.')]
    body+=faq_html(F)
    page('gallery/index.html','Boathouse Discount Marine Photo Gallery | Store & Gear','Photos from Boathouse Discount Marine: OEM parts aisles, oils and maintenance supplies, life jackets, fishing rods, Honda outboards and jon boats.',body,'gallery/',ld=[faq_ld(F,BASE+'gallery/')],crumb=[('Home',''),('Gallery','gallery/')],og='partsbins')
def contact_page():
    pre='../'
    body=hero_sub('Hail the store','Contact Boathouse Discount Marine',f'Call Boathouse Melbourne at {ML["phone"]} or Boathouse Jacksonville at {JX["phone"]}, email {EMAIL}, or use the form to send your part, motor, trailer or service request by text or email. Both stores are open Monday to Saturday 8:30 to 5:30 and Sunday 9 to 5.','storefront',pre)
    body+=f'''<section class="sec quote" id="quote" aria-labelledby="quote-h"><div class="wrap q-g"><div>{crumbs([("Home","../"),("Contact",None)])}<h2 id="quote-h">How do I ask about a part or book service?</h2><p class="answer">Pick the store, choose what you need and add your engine or boat details. The form opens your text or email app with the message filled in. Service requests go to Melbourne, where the service department is.</p><p>Direct contact line listed on the Boathouse website: <a href="tel:{DTEL}">{DIRECT}</a>.</p></div>{quote_form(pre)}</div></section>
<section class="sec ports"><div class="wrap"><div class="sec-hd"><h2>Where are the two stores?</h2></div><div class="stores">{stores_block(pre)}</div>
<div class="maps"><iframe title="Map of the Melbourne store" loading="lazy" src="https://www.google.com/maps?q=557+N+Harbor+City+Blvd,+Melbourne,+FL+32935&output=embed"></iframe><iframe title="Map of the Jacksonville store" loading="lazy" src="https://www.google.com/maps?q=5615+Blanding+Blvd,+Jacksonville,+FL+32244&output=embed"></iframe></div>
<div class="prose"><h2>What should I have ready when I call?</h2><p>For engine parts, the make, model, horsepower, year and serial number. For trailers, the hub size, bolt pattern or spring length, or just bring the old part. For service in Melbourne, a short description of what the engine is doing and when it started.</p></div></div></section>'''
    F=[('What is the Boathouse email?',EMAIL),('Can I text the store?',f'The Boathouse website lists a direct contact line, {DIRECT}. If a text does not go through, call the store.'),('Are both stores open on Sunday?','Yes, 9 AM to 5 PM.')]
    body+=faq_html(F)
    page('contact/index.html','Contact Boathouse Discount Marine | Melbourne & Jax FL',f'Call Melbourne at {ML["phone"]} or Jacksonville at {JX["phone"]}, or text or email Boathouse Discount Marine about a part, motor or service.',body,'contact/',ld=[faq_ld(F,BASE+'contact/')],crumb=[('Home',''),('Contact','contact/')])
def nf_page():
    body=f'''<section class="nf"><div class="wrap"><div class="rose big" aria-hidden="true"><i></i></div><p class="kick">Uncharted waters</p><h1>Run aground: this page isn't on the chart</h1><p class="answer">The page you were looking for has moved or never existed. Head back to the home page, check the services list, or call the store nearest you and the counter will point you in the right direction.</p><div class="ctas"><a class="btn nv" href="./"><span>Back to the home port</span></a><a class="btn gh" href="services/"><span>All services</span></a>{call(ML,"rd")}{call(JX,"gr")}</div></div></section>'''
    page('404.html','Page Not Found | Boathouse Discount Marine Melbourne & Jax','That page is not on the chart. Head back to Boathouse Discount Marine for marine parts, motors, trailers and service in Melbourne and Jacksonville.',body,robots='noindex,follow',extra=f'<base href="/{REPO}/">')
def admin_page():
    h=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Gallery manager | Boathouse</title><meta name="robots" content="noindex,nofollow"><link rel="icon" href="../img/favicon.svg">{FONTS}<link rel="stylesheet" href="../styles.css"><link rel="stylesheet" href="admin.css"></head>
<body class="adm" data-sb="{SB_URL}" data-key="{SB_KEY}"><main class="aw"><header class="ah"><img src="../img/mark-navy.png" alt="" width="120" height="32"><div><h1>Gallery manager</h1><p>Boathouse Discount Marine · <a href="../gallery/">View public gallery</a></p></div><button class="btn gh" type="button" id="out" hidden>Log out</button></header>
<form id="login" class="card"><label for="pw">Password</label><input id="pw" type="password" autocomplete="current-password" required><button class="btn nv" type="submit">Log in</button><p class="msg" id="lmsg" role="status"></p></form>
<section id="app" hidden><div class="card up"><h2>Add photos</h2><label class="drop" for="file"><b>Choose photos</b> or drop them here<small>JPG, PNG or WebP. Resized to 1600 px before upload.</small></label><input id="file" type="file" accept="image/*" multiple><label for="nalt">Alt text for new photos (describe what is in the photo)</label><input id="nalt" placeholder="e.g. Aisle of marine oils and lubes"><p class="msg" id="umsg" role="status"></p></div>
<div class="card"><div class="row"><h2>Photos <span id="cnt"></span></h2><button class="btn rd" type="button" id="save" disabled>Save order</button></div><p class="hint">Use the arrows to reorder, edit alt text and press Save alt, or delete a photo. Changes show on the public gallery right away.</p><ol id="list" class="alist"></ol></div></section></main><script src="admin.js" defer></script></body></html>'''
    os.makedirs(OUT+'/admin',exist_ok=True); open(OUT+'/admin/index.html','w').write(h)
    shutil.copy(SRC+'/admin.js',OUT+'/admin/admin.js'); shutil.copy(SRC+'/admin.css',OUT+'/admin/admin.css')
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
    og=Image.new('RGB',(1200,630),'#00224D'); ph=Image.open(SRC+'/img/storefront.webp').convert('RGB'); ph=ph.resize((1120,630)).crop((300,0,930,630)); og.paste(ph,(570,0))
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
