ML=LOC['melbourne']; JX=LOC['jacksonville']
DTEL='+1'+DIRECT.replace('-','')
def call(loc,cls='nv',label=None): return f'<a class="btn {cls}" href="tel:{loc["tel"]}">{IC["phone"]}<span>{label or "Call "+loc["name"]}</span></a>'
def text(cls='gh',label='Text us'): return f'<a class="btn {cls}" href="sms:{DTEL}">{IC["text"]}<span>{label}</span></a>'
def img(key,pre,cls='',eager=False,sizes='(max-width:760px) 92vw, 44vw'):
    alt,w,h=P[key]; ld='loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    src=f'{pre}img/{key}-800.webp'; ss=f'{pre}img/{key}-800.webp 800w, {pre}img/{key}.webp {w}w' if w>800 else f'{pre}img/{key}-800.webp {w}w'
    return f'<img class="{cls}" src="{src}" srcset="{ss}" sizes="{sizes}" width="{w}" height="{h}" alt="{E(alt)}" {ld} decoding="async">'
def fig(key,pre,cls='ph',sizes='(max-width:760px) 92vw, 44vw'): return f'<figure class="{cls}"><div class="ph-in">{img(key,pre,sizes=sizes)}</div></figure>'
def aisle(s,pre,n):
    mel=s['loc']=='melbourne'; tag="Service bay · Melbourne" if mel else "Both ports"; no=f'{n:02d}'
    return f'''<a class="aisle {"bay" if mel else "both"}" href="{pre}services/{s["slug"]}/"><div class="a-ph">{img(s["ph"],pre,sizes="(max-width:760px) 80vw, 380px")}</div>
<span class="a-no" aria-hidden="true">AISLE {no}</span><span class="a-tag">{tag}</span>
<div class="a-tx"><span class="ico">{IC[s["icon"]]}</span><h3>{E(s["name"])}</h3><p>{E(s["short"])}</p><span class="a-go">Pull up {IC["arrow"]}</span></div></a>'''
def brand(pre,light=True):
    return f'<a class="brand" href="{pre or "./"}" aria-label="{E(NAME)} home"><img src="{pre}img/mark-cream.png" alt="" width="150" height="40"><span><b>BOATHOUSE</b><small>Discount Marine</small></span></a>'
NAV=[('services/','Services'),('melbourne-fl/','Melbourne'),('jacksonville-fl/','Jacksonville'),('gallery/','Gallery'),('reviews/','Reviews'),('about/','About'),('contact/','Contact')]
def header(pre,cur):
    dd=''.join(f'<a href="{pre}services/{s["slug"]}/"><span class="ico">{IC[s["icon"]]}</span><span><b>{E(s["name"])}</b><small>{E(s["short"])}</small></span></a>' for s in S)
    links=''
    for h,l in NAV:
        ac=' aria-current="page"' if cur==h else ''
        if h=='services/': links+=f'<div class="dd"><a href="{pre}{h}"{ac}>{l}</a><button class="dd-btn" type="button" aria-expanded="false" aria-label="Show all services">{IC["down"]}</button><div class="dd-panel">{dd}</div></div>'
        else: links+=f'<a href="{pre}{h}"{ac}>{l}</a>'
    msub=''.join(f'<a href="{pre}services/{s["slug"]}/">{E(s["name"])}</a>' for s in S)
    tach=''.join(f'<i style="--i:{i}"></i>' for i in range(24))
    ml=''.join(f'<a href="{pre}{h}">{l}</a>' for h,l in NAV[1:])
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="tach" aria-hidden="true"><div class="tach-s">{tach}</div><span>RPM</span></div>
<header class="hd"><div class="wrap">{brand(pre)}
<nav class="nav" aria-label="Main">{links}</nav>
<div class="hd-r"><a class="hcall r" href="tel:{ML["tel"]}">{IC["phone"]}<span><small>Melbourne</small><em>{ML["phone"]}</em></span></a><a class="hcall g" href="tel:{JX["tel"]}">{IC["phone"]}<span><small>Jacksonville</small><em>{JX["phone"]}</em></span></a><button class="mtog" type="button" aria-expanded="false" aria-controls="mnav" aria-label="Menu"><i></i><i></i><i></i></button></div></div></header>
<nav class="mnav" id="mnav" aria-label="Mobile"><a href="{pre or "./"}">Home</a><button class="acc" type="button" aria-expanded="false">Services {IC["down"]}</button><div class="sub" hidden><a href="{pre}services/">All services</a>{msub}</div>{ml}<div class="ctas">{call(ML,"or")}{call(JX,"tl")}</div></nav>'''
def footer(pre,cta):
    sv=''.join(f'<li><a href="{pre}services/{s["slug"]}/">{E(s["name"])}</a></li>' for s in S)
    q=f'{pre}contact/#quote'
    return f'''<section class="cta-band" aria-labelledby="cta-h"><div class="cb-water" aria-hidden="true"><svg viewBox="0 0 1440 120" preserveAspectRatio="none"><path d="M0 60 Q 180 20 360 60 T 720 60 T 1080 60 T 1440 60 V120 H0Z"/></svg><svg viewBox="0 0 1440 120" preserveAspectRatio="none"><path d="M0 70 Q 180 30 360 70 T 720 70 T 1080 70 T 1440 70 V120 H0Z"/></svg></div>
<div class="cb-ghost" aria-hidden="true">THROTTLE UP</div><div class="wrap cb-g"><div class="throttle" aria-hidden="true"><div class="th-base"><span>F</span><span>N</span><span>R</span></div><div class="th-arm"><b></b></div></div>
<div><p class="kick">Throttle up · two ports open 7 days</p><h2 id="cta-h">{E(cta[0])}</h2><p class="lead">{E(cta[1])}</p>
<div class="ctas">{call(ML,"or xl","Call Melbourne")}{call(JX,"tl xl","Call Jacksonville")}<a class="btn lt xl" href="{q}"><span>Write a pick ticket</span></a></div></div></div></section>
<footer class="ft"><div class="wrap"><div class="ft-big" aria-hidden="true">KEEP YOU ON THE WATER</div><div class="cols">
<div class="fbx">{brand(pre)}<p>Marine supplies, a huge in-stock inventory of OEM engine parts, outboard motors, Continental trailers and a full trailer department in Melbourne and Jacksonville, plus the service department in Melbourne.</p><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div><h4>Aisles</h4><ul>{sv}</ul></div>
<div><h4>Port · Melbourne</h4><p>{ML["addr"]}<br>Melbourne, FL {ML["zip"]}</p><a class="big" href="tel:{ML["tel"]}">{ML["phone"]}</a><p><a href="{pre}melbourne-fl/">Melbourne store &amp; areas</a></p></div>
<div><h4>Port · Jacksonville</h4><p>{JX["addr"]}<br>Jacksonville, FL {JX["zip"]}</p><a class="big" href="tel:{JX["tel"]}">{JX["phone"]}</a><p><a href="{pre}jacksonville-fl/">Jacksonville store &amp; areas</a></p></div>
</div><p class="hrs">Both stores: Monday to Saturday 8:30 AM to 5:30 PM, Sunday 9 AM to 5 PM.</p>
<div class="legal"><span>© <span data-year>2026</span> {E(LEGAL)}.</span><span><a href="{pre}about/">About</a> · <a href="{pre}gallery/">Gallery</a> · <a href="{pre}reviews/">Reviews</a> · <a href="{pre}contact/">Contact</a></span><span class="egg">No wake zone… unless you type “wake”</span></div></div></footer>
<div class="mbar" role="region" aria-label="Call, text or ask for a quote">{call(ML,"or","Call MLB")}{call(JX,"tl","Call JAX")}{text("lt","Text")}<a class="btn nv" href="{q}"><span>Quote</span></a></div>
<div class="demo">Design preview by RGWebD <button type="button" aria-label="Dismiss design preview label">×</button></div>'''
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@700;800;900&family=Manrope:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">'
ORG={'@type':'Organization','@id':BASE+'#org','name':NAME,'legalName':LEGAL,'url':BASE,'email':EMAIL,'logo':BASE+'img/mark-navy.png','department':[{'@id':BASE+'melbourne-fl/#store'},{'@id':BASE+'jacksonville-fl/#store'}]}
def store_ld(k):
    L=LOC[k]
    d={'@type':'Store','@id':BASE+L['slug']+'/#store','name':f'{NAME} {L["name"]}','url':BASE+L['slug']+'/','telephone':L['phone'],'email':EMAIL,'image':BASE+('img/mlbfront.webp' if k=='melbourne' else 'img/storefront.webp'),
     'address':{'@type':'PostalAddress','streetAddress':L['addr'],'addressLocality':L['city'],'addressRegion':'FL','postalCode':L['zip'],'addressCountry':'US'},
     'geo':{'@type':'GeoCoordinates','latitude':L['lat'],'longitude':L['lng']},'hasMap':L['gmaps'],'parentOrganization':{'@id':BASE+'#org'},
     'openingHoursSpecification':[{'@type':'OpeningHoursSpecification','dayOfWeek':['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'],'opens':'08:30','closes':'17:30'},{'@type':'OpeningHoursSpecification','dayOfWeek':'Sunday','opens':'09:00','closes':'17:00'}],
     'areaServed':[a[1]+', FL' for a in A if a[2]==k]}
    if k=='melbourne': d['@type']=['Store','AutoRepair']; d['makesOffer']=[{'@type':'Offer','itemOffered':{'@type':'Service','name':s['name']}} for s in S if s['loc']=='melbourne']
    return d
def faq_html(F,hid='faq-h',title='Questions boaters ask'):
    it=''.join(f'<details class="qa"><summary><h3>{E(q)}</h3><span aria-hidden="true"></span></summary><p>{E(a)}</p></details>' for q,a in F)
    return f'<section class="sec faq" aria-labelledby="{hid}"><div class="wrap fq-g"><div class="fq-h"><p class="kick">Dockside Q&amp;A</p><h2 id="{hid}">{E(title)}</h2><div class="buoy" aria-hidden="true"><i></i></div></div><div>{it}</div></div></section>'
def faq_ld(F,url): return {'@type':'FAQPage','@id':url+'#faq','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in F]}
def quote_form(pre,hid='quote-h',sel='melbourne'):
    opts=''.join(f'<option value="{k}"{" selected" if k==sel else ""}>{LOC[k]["name"]} · {LOC[k]["phone"]}</option>' for k in LOC)
    need=''.join(f'<option>{x}</option>' for x in ['An OEM engine part','Outboard or I/O service (Melbourne)','An outboard motor','A boat trailer or trailer parts','Marine supplies or accessories','Something else'])
    return f'''<div class="tk-wrap"><form class="qf tk" data-qf novalidate data-ml="{ML["tel"]}" data-jx="{JX["tel"]}" data-mail="{EMAIL}">
<div class="tk-hd" aria-hidden="true"><b>PICK TICKET</b><span>No. <em data-tkn>0001</em></span></div>
<div class="f"><label for="qf-n">Your name</label><input id="qf-n" name="name" autocomplete="name" required></div>
<div class="f"><label for="qf-p">Phone</label><input id="qf-p" name="phone" type="tel" autocomplete="tel" inputmode="tel" required></div>
<div class="f"><label for="qf-s">Which store?</label><select id="qf-s" name="store">{opts}</select></div>
<div class="f"><label for="qf-w">What do you need?</label><select id="qf-w" name="need">{need}</select></div>
<div class="f wide"><label for="qf-d">Engine or boat details</label><textarea id="qf-d" name="details" rows="3" placeholder="Make, model, horsepower, year, serial number or part number"></textarea></div>
<p class="fmsg" role="status" aria-live="polite"></p>
<div class="fbtns"><button class="btn or" type="submit" data-via="sms">{IC["text"]}<span>Send as a text</span></button><button class="btn gh dk" type="submit" data-via="mail">{IC["mail"]}<span>Send as an email</span></button></div>
<p class="fnote">Opens your own text or email app with the ticket filled in. Nothing is stored on this site.</p></form></div>'''
def crumbs(path):
    return '<nav class="crumbs" aria-label="Breadcrumb">'+' <span aria-hidden="true">›</span> '.join(f'<a href="{h}">{E(n)}</a>' if h else f'<span aria-current="page">{E(n)}</span>' for n,h in path)+'</nav>'
PAGES=[]
def page(rel,title,desc,body,cur='',ld=None,cta=('Need a part, a motor or a trailer?','Call the store nearest you, or write a pick ticket and the counter will look it up.'),crumb=None,og='storefront',robots='index,follow',extra='',bodycls=''):
    assert 46<=len(title)<=62,(rel,len(title),title); assert 115<=len(desc)<=155,(rel,len(desc),desc)
    depth=rel.count('/'); pre='../'*depth; url=BASE+rel.replace('index.html','')
    g=[ORG,{'@type':'WebSite','@id':BASE+'#site','url':BASE,'name':NAME,'publisher':{'@id':BASE+'#org'}},
       {'@type':'WebPage','@id':url+'#page','url':url,'name':title,'description':desc,'isPartOf':{'@id':BASE+'#site'},'about':{'@id':BASE+'#org'},'primaryImageOfPage':BASE+f'img/{og}.webp','speakable':{'@type':'SpeakableSpecification','cssSelector':['h1','.answer']}}]
    if crumb: g.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':n,'item':BASE+u} for i,(n,u) in enumerate(crumb)]})
    g+=ld or []
    h=f'''<!doctype html><html lang="en"><head><meta charset="utf-8">{extra}<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><meta name="robots" content="{robots}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}img/og.jpg"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#031520">
<link rel="icon" href="{pre}img/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{pre}img/favicon-180.png">{FONTS}<link rel="stylesheet" href="{pre}styles.css">
<script type="application/ld+json">{J({"@context":"https://schema.org","@graph":g})}</script></head><body class="{bodycls}">
{header(pre,cur)}<main id="main">{body.replace("__P__",pre)}</main>{footer(pre,cta)}<script src="{pre}script.js" defer></script></body></html>'''
    p=os.path.join(OUT,rel); os.makedirs(os.path.dirname(p) or OUT,exist_ok=True); open(p,'w').write(h)
    if robots.startswith('index'): PAGES.append((rel.replace('index.html',''),title,desc))
def mfd(keys,pre,osd,eager=True,big=False):
    sz="(max-width:760px) 88vw, 600px" if big else "(max-width:760px) 84vw, 480px"
    sl=''.join(f'<div class="sl{" on" if i==0 else ""}" data-osd="{E(osd[i] if i<len(osd) else osd[-1])}">{img(k,pre,eager=(eager and i==0),sizes=sz)}</div>' for i,k in enumerate(keys))
    if len(keys)>1: ctl=f'<div class="mfd-keys"><button type="button" data-pnav="-1" aria-label="Previous photo">{IC["left"]}</button><button type="button" data-pnav="1" aria-label="Next photo">{IC["right"]}</button></div>'
    else: ctl='<div class="mfd-keys" aria-hidden="true"><span></span><span></span></div>'
    big_c=" big" if big else ""
    return f'''<div class="mfd{big_c}" data-port role="region" aria-roledescription="carousel" aria-label="Store photos"><div class="mfd-bz"><div class="mfd-top" aria-hidden="true"><b>BOATHOUSE</b><span>GPS ● 12 SAT</span></div>
<div class="mfd-scr">{sl}<canvas class="sonar" width="200" height="150" aria-hidden="true"></canvas><div class="osd"><span class="osd-l" aria-live="polite">{E(osd[0])}</span><span class="osd-r" aria-hidden="true">SOG <b>0.0</b> KN</span></div><div class="grid-ov" aria-hidden="true"></div></div>
<div class="mfd-side">{ctl}<span class="mfd-led" aria-hidden="true"></span></div></div></div>'''
def water(): return '<canvas class="water" data-water aria-hidden="true"></canvas>'
def hero_sub(kick,h1,answer,photo,pre,ctas=None,osd=None,ghost=None):
    c=ctas or f'{call(ML,"or")}{call(JX,"tl")}<a class="btn lt" href="{pre}contact/#quote"><span>Write a pick ticket</span></a>'
    keys=photo if isinstance(photo,list) else [photo]
    g=(ghost or kick.split(' · ')[0]).upper()
    o=osd or ['WPT · '+kick.split(' · ')[0].upper()[:26]]
    return f'''<section class="sh">{water()}<div class="sh-ghost" aria-hidden="true"><span>{E(g)}</span></div><div class="wrap sh-g"><div class="sh-tx"><p class="kick">{kick}</p><h1 class="kin">{E(h1)}</h1><p class="answer">{E(answer)}</p><div class="ctas">{c}</div></div>
{mfd(keys,pre,o)}</div><div class="sh-wave" aria-hidden="true"></div></section>'''
def frow(key,pre,h2,html_,flip=False,kick=''):
    k=f'<p class="kick">{kick}</p>' if kick else ''
    fl=' flip' if flip else ''
    return f'<section class="frow{fl}"><div class="wrap fr-g"><div class="fr-ph">{fig(key,pre,"ph tilt")}</div><div class="fr-tx">{k}<h2>{h2}</h2>{html_}</div></div></section>'
def stores_block(pre,only=None):
    out=''
    for k in (only or ['melbourne','jacksonville']):
        L=LOC[k]; ph='mlbfront' if k=='melbourne' else 'storefront'; cl='mlb' if k=='melbourne' else 'jax'
        flag='MLB' if k=='melbourne' else 'JAX'; bc='or' if k=='melbourne' else 'tl'
        out+=f'''<article class="port-card {cl}"><div class="pc-ph">{img(ph,pre,sizes="(max-width:760px) 92vw, 560px")}<span class="pc-flag" aria-hidden="true">PORT · {flag}</span></div><div class="pc-tx"><p class="coord">{L["lat"]:.4f}° N · {abs(L["lng"]):.4f}° W</p><h3>{E(L["name"])} store</h3><p class="role">{E(L["role"])}</p>
<p class="pl">{IC["pin"]} <a href="{L["gmaps"]}" rel="noopener">{L["addr"]}, {L["city"]}, FL {L["zip"]}</a></p><p class="pl">{IC["clock"]} Mon to Sat 8:30 AM to 5:30 PM · Sun 9 AM to 5 PM</p>
<p class="sound"><b>{L["rating"]}</b> stars on Google from <b>{L["count"]}</b> reviews</p><div class="ctas">{call(L,bc,"Call "+L["phone"])}<a class="btn gh" href="{pre}{L["slug"]}/"><span>{L["name"]} store page</span></a></div></div></article>'''
    return out
def svc_cards(pre,which=None):
    order=[x['slug'] for x in S]; lst=[s for s in S if not which or s['slug'] in which]
    return '<div class="aisles">'+''.join(aisle(s,pre,order.index(s['slug'])+1) for s in lst)+'</div>'
