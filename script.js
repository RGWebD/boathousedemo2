(()=>{const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
$$('[data-year]').forEach(e=>e.textContent=new Date().getFullYear());
const mt=$('.mtog'),mn=$('#mnav');if(mt)mt.addEventListener('click',()=>{const o=mn.classList.toggle('open');mt.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':''});
$$('.mnav .acc').forEach(b=>b.addEventListener('click',()=>{const s=b.nextElementSibling,o=s.hidden;s.hidden=!o;b.setAttribute('aria-expanded',o)}));
$$('.dd-btn').forEach(b=>b.addEventListener('click',()=>{const d=b.parentElement,o=d.classList.toggle('open');b.setAttribute('aria-expanded',o)}));
document.addEventListener('keydown',e=>{if(e.key==='Escape'){$$('.dd.open').forEach(d=>d.classList.remove('open'));if(mn&&mn.classList.contains('open'))mt.click()}});
const dm=$('.demo button');if(dm)dm.addEventListener('click',()=>dm.parentElement.remove());
// intro once per session
const it=$('.intro');if(it){if(sessionStorage.getItem('bh-intro'))it.remove();else{sessionStorage.setItem('bh-intro','1');setTimeout(()=>it.remove(),2300)}}
// depth gauge
const g=$('.gauge');if(g){const sp=g.querySelector('span');const u=()=>{const h=document.documentElement,p=Math.min(1,h.scrollTop/((h.scrollHeight-h.clientHeight)||1));g.style.setProperty('--g',(p*100).toFixed(1)+'%');sp.textContent=Math.round(p*60)+' ft'};addEventListener('scroll',u,{passive:true});u()}
// porthole
const ph=$('[data-port]');if(ph){const sl=$$('.sl',ph),n=$('[data-pn]',ph);let i=0,t;const go=d=>{sl[i].classList.remove('on');i=(i+d+sl.length)%sl.length;sl[i].classList.add('on');n.textContent=i+1};
const auto=()=>{clearInterval(t);if(!matchMedia('(prefers-reduced-motion: reduce)').matches)t=setInterval(()=>go(1),4200)};
$$('[data-pnav]',ph).forEach(b=>b.addEventListener('click',()=>{go(+b.dataset.pnav);auto()}));auto()}
// reveal
const io='IntersectionObserver' in window?new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12}):null;
$$('.mk,.log,.legs li,.store,.ar,.gt .ph').forEach(e=>{if(io){e.setAttribute('data-r','');io.observe(e)}});
// counters
const cs=$$('[data-c]');if(cs.length&&io){const co=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;co.unobserve(e.target);const el=e.target,v=parseFloat(el.dataset.c),dec=el.dataset.c.includes('.')?1:0,t0=performance.now();
const st=now=>{const p=Math.min(1,(now-t0)/1200),x=v*(1-Math.pow(1-p,3));el.textContent=x.toFixed(dec);if(p<1)requestAnimationFrame(st)};requestAnimationFrame(st)}),{threshold:.5});cs.forEach(c=>co.observe(c))}
// quote form
$$('[data-qf]').forEach(f=>{let via='sms';$$('button[type=submit]',f).forEach(b=>b.addEventListener('click',()=>via=b.dataset.via));
f.addEventListener('submit',e=>{e.preventDefault();const d=Object.fromEntries(new FormData(f)),m=$('.fmsg',f);
if(!d.name.trim()||!d.phone.trim()){m.textContent='Please add your name and phone number.';(d.name.trim()?f.phone:f.name).focus();return}m.textContent='';
const store=f.store.options[f.store.selectedIndex].text.split(' · ')[0];
const body=`Hi Boathouse ${store}, this is ${d.name} (${d.phone}). I need: ${d.need}.${d.details?' Details: '+d.details:''}`;
if(via==='sms'){location.href=`sms:${d.store==='jacksonville'?f.dataset.jx:f.dataset.ml}?&body=${encodeURIComponent(body)}`}
else location.href=`mailto:${f.dataset.mail}?subject=${encodeURIComponent('Website request: '+d.need+' ('+store+')')}&body=${encodeURIComponent(body)}`})});
// gallery (live from the gallery manager)
const gal=$('[data-gal]');const lb=$('[data-lb]');
const bindLb=()=>{if(!lb)return;const items=$$('.gi',gal);let k=0;const show=j=>{k=(j+items.length)%items.length;const im=$('img',lb);im.src=items[k].dataset.full;im.alt=$('img',items[k]).alt};
items.forEach((a,j)=>a.onclick=e=>{e.preventDefault();show(j);lb.showModal()});$('.lbx',lb).onclick=()=>lb.close();$('.lbp',lb).onclick=()=>show(k-1);$('.lbn',lb).onclick=()=>show(k+1);
lb.onkeydown=e=>{if(e.key==='ArrowLeft')show(k-1);if(e.key==='ArrowRight')show(k+1)};lb.onclick=e=>{if(e.target===lb)lb.close()}};
if(gal){bindLb();fetch(gal.dataset.sb+'/rest/v1/boathousedemo2_gallery?select=id,url,alt,sort&order=sort.asc',{headers:{apikey:gal.dataset.key,Authorization:'Bearer '+gal.dataset.key},cache:'no-store'})
.then(r=>r.ok?r.json():Promise.reject(r.status)).then(rows=>{if(!Array.isArray(rows))return;gal.innerHTML='';if(!rows.length){gal.innerHTML='<p>New photos are on the way. Check back soon.</p>';return}
rows.forEach(r=>{const a=document.createElement('a');a.className='gi';a.href=r.url;a.dataset.full=r.url;const im=new Image();im.src=r.url;im.alt=r.alt||'';im.loading='lazy';im.decoding='async';a.append(im);gal.append(a)});gal.dataset.live='1';bindLb()}).catch(()=>{})}
// ahoy
let buf='';addEventListener('keydown',e=>{if(e.target.closest('input,textarea,select'))return;buf=(buf+e.key.toLowerCase()).slice(-4);if(buf==='ahoy'){const d=document.createElement('div');d.className='ahoy';d.innerHTML='<span>AHOY! ⚓</span>';document.body.append(d);setTimeout(()=>d.remove(),2300)}});
})();
