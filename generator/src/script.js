(()=>{const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;const D=document.documentElement;
$$('[data-year]').forEach(e=>e.textContent=new Date().getFullYear());
const mt=$('.mtog'),mn=$('#mnav');if(mt)mt.addEventListener('click',()=>{const o=mn.classList.toggle('open');mt.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':''});
$$('.mnav .acc').forEach(b=>b.addEventListener('click',()=>{const s=b.nextElementSibling,o=s.hidden;s.hidden=!o;b.setAttribute('aria-expanded',o)}));
$$('.dd-btn').forEach(b=>b.addEventListener('click',()=>{const d=b.parentElement,o=d.classList.toggle('open');b.setAttribute('aria-expanded',o)}));
document.addEventListener('keydown',e=>{if(e.key==='Escape'){$$('.dd.open').forEach(d=>d.classList.remove('open'));if(mn&&mn.classList.contains('open'))mt.click()}});
const dm=$('.demo button');if(dm)dm.addEventListener('click',()=>dm.parentElement.remove());
// ignition intro
const ig=$('.ign');if(ig){let seen=false;try{seen=sessionStorage.getItem('bh-ign')}catch(e){}
 if(RM||seen)ig.remove();else{try{sessionStorage.setItem('bh-ign','1')}catch(e){}ig.hidden=false;const end=()=>{if(!ig.isConnected)return;ig.classList.add('out');setTimeout(()=>ig.remove(),550)};
 ig.addEventListener('click',end);addEventListener('keydown',end,{once:true});setTimeout(end,2300)}}
// WebGL water
const VS='attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}';
const FS=`precision mediump float;uniform vec2 r;uniform float t;uniform vec2 m;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float v=0.,a=.5;for(int i=0;i<5;i++){v+=a*n(p);p*=2.03;a*=.5;}return v;}
void main(){vec2 uv=gl_FragCoord.xy/r;vec2 p=uv*vec2(r.x/r.y,1.);
float d=1.-uv.y;vec2 q=vec2(p.x*1.4,p.y*3.2/(0.35+uv.y*1.6));
float w=fb(q+vec2(t*.05,t*.12))+.5*fb(q*2.1-vec2(t*.09,-t*.07));
vec3 deep=vec3(.012,.08,.125),mid=vec3(.03,.24,.30),top=vec3(.06,.36,.42);
vec3 c=mix(deep,mid,smoothstep(.0,1.,uv.y+w*.25));c=mix(c,top,smoothstep(.55,1.,uv.y)*.6);
float cau=pow(abs(sin(w*9.+t*.6)),14.)*smoothstep(.15,.9,uv.y);c+=vec3(.18,.9,.78)*cau*.28;
float gl=pow(max(0.,fb(q*3.+t*.3)-.55),3.)*18.*smoothstep(.35,1.,uv.y);c+=vec3(1.,.72,.42)*gl*(.5+.5*sin(t*3.+p.x*40.));
float sun=exp(-length((uv-vec2(.78+m.x*.04,1.02))*vec2(1.,2.2))*3.2);c+=vec3(1.,.55,.25)*sun*.35;
c*=1.-.35*pow(d,2.);gl_FragColor=vec4(c,1.);}`;
$$('[data-water]').forEach(cv=>{const gl=cv.getContext('webgl',{antialias:false,alpha:false,powerPreference:'low-power'});if(!gl)return;
 const sh=(ty,s)=>{const o=gl.createShader(ty);gl.shaderSource(o,s);gl.compileShader(o);return o};const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,VS));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS));gl.linkProgram(pr);if(!gl.getProgramParameter(pr,gl.LINK_STATUS))return;gl.useProgram(pr);
 const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);const l=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);
 const ur=gl.getUniformLocation(pr,'r'),ut=gl.getUniformLocation(pr,'t'),um=gl.getUniformLocation(pr,'m');let mx=0,vis=true,raf=0;
 const sc=innerWidth<760?.45:.6;const size=()=>{cv.width=Math.max(2,cv.clientWidth*sc|0);cv.height=Math.max(2,cv.clientHeight*sc|0);gl.viewport(0,0,cv.width,cv.height)};size();addEventListener('resize',size);
 addEventListener('pointermove',e=>mx=e.clientX/innerWidth-.5,{passive:true});
 const draw=ts=>{gl.uniform2f(ur,cv.width,cv.height);gl.uniform1f(ut,(ts||8000)/1000);gl.uniform2f(um,mx,0);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)};
 const loop=ts=>{draw(ts);if(vis&&!document.hidden)raf=requestAnimationFrame(loop)};
 if(RM){draw(8000);return}new IntersectionObserver(es=>{vis=es[0].isIntersecting;cancelAnimationFrame(raf);if(vis)raf=requestAnimationFrame(loop)}).observe(cv);
 document.addEventListener('visibilitychange',()=>{cancelAnimationFrame(raf);if(!document.hidden&&vis)raf=requestAnimationFrame(loop)})});
// MFD carousel with sonar sweep
$$('[data-port]').forEach(ph=>{const sl=$$('.sl',ph),lab=$('.osd-l',ph),cv=$('.sonar',ph),sog=$('.osd-r b',ph);if(sl.length<2)return;let i=0,t,busy=false;const cx=cv.getContext('2d');
 const sonar=cb=>{if(RM){cb();return}cv.classList.add('on');let f=0;const W=cv.width,H=cv.height;const st=()=>{cx.clearRect(0,0,W,H);const a=f/14*Math.PI*2;cx.save();cx.translate(W/2,H/2);
  for(let k=0;k<4;k++){cx.beginPath();cx.arc(0,0,(k+1)*W/8+f*2,0,Math.PI*2);cx.strokeStyle=`rgba(47,230,200,${.5-k*.1})`;cx.lineWidth=1;cx.stroke()}
  const g=cx.createConicGradient?cx.createConicGradient(a,0,0):null;if(g){g.addColorStop(0,'rgba(47,230,200,.7)');g.addColorStop(.12,'rgba(47,230,200,0)');g.addColorStop(1,'rgba(47,230,200,0)');cx.fillStyle=g;cx.beginPath();cx.arc(0,0,W,0,Math.PI*2);cx.fill()}
  cx.restore();f++;if(f===7)cb();if(f<14)setTimeout(()=>requestAnimationFrame(st),28);else{cv.classList.remove('on');cx.clearRect(0,0,W,H)}};st()};
 let manualUntil=0;
 const go=d=>{if(busy)return;busy=true;const j=(i+d+sl.length)%sl.length;const im=$('img',sl[j]);im.loading='eager';
  const swap=()=>{sl[i].classList.remove('on');i=j;sl[i].classList.add('on');busy=false};
  try{sonar(swap)}catch(e){swap()}
  setTimeout(()=>{if(busy&&!sl[j].classList.contains('on'))swap()},900)};
 const auto=()=>{clearInterval(t);if(!RM)t=setInterval(()=>{if(!document.hidden&&!ph.matches(':hover')&&!ph.querySelector(':focus-visible')&&Date.now()>manualUntil)go(1)},4800)};
 $$('[data-pnav]',ph).forEach(btn=>{let armed=false,pt=false;
  const act=d=>{manualUntil=Date.now()+8000;go(d);auto()};
  btn.addEventListener('pointerdown',e=>{if(e.button!==0)return;armed=true;pt=true;btn.classList.add('pressed');try{btn.setPointerCapture(e.pointerId)}catch(_){}});
  btn.addEventListener('pointerup',e=>{btn.classList.remove('pressed');if(!armed)return;armed=false;const r=btn.getBoundingClientRect();
   if(e.clientX>=r.left-12&&e.clientX<=r.right+12&&e.clientY>=r.top-12&&e.clientY<=r.bottom+12)act(+btn.dataset.pnav)});
  btn.addEventListener('pointercancel',()=>{armed=false;btn.classList.remove('pressed')});
  btn.addEventListener('click',e=>{if(pt&&e.detail!==0){pt=false;return}act(+btn.dataset.pnav)});
 });
 auto();setTimeout(()=>sl.forEach(s=>$('img',s).loading='eager'),1500)});
// scroll-driven
const tach=$$('.tach-s i');const gh=$$('[data-gx], .sh-ghost span');const rt=$('.route');const ramp=$('.launch');
const rtp=rt&&$('.rt-trail',rt),boat=rt&&$('.boat',rt),rtLen=rtp?rtp.getTotalLength():0;if(rtp){rtp.style.strokeDasharray=rtLen;rtp.style.strokeDashoffset=rtLen}
const pars=$$('.fr-ph');const mfds=$$('.hero .mfd, .sh .mfd');const floats=$$('.float');
let tick=false;const onS=()=>{tick=false;const y=scrollY,H=innerHeight,p=Math.min(1,y/((D.scrollHeight-H)||1));
 const on=Math.round(p*tach.length);tach.forEach((e,k)=>e.classList.toggle('on',k<on));
 if(!RM){gh.forEach(e=>{const d=e.dataset.gx?+e.dataset.gx:-1;e.style.setProperty('--gx',(y*.35*d).toFixed(1))});
  pars.forEach(e=>{const r=e.getBoundingClientRect();if(r.bottom<0||r.top>H)return;e.style.setProperty('--par',((r.top+r.height/2-H/2)/H).toFixed(3))})}

 if(rt){const r=rt.getBoundingClientRect();let q=Math.min(1,Math.max(0,(H*.85-r.top)/(r.height*.75)));if(RM)q=1;
  rtp.style.strokeDashoffset=rtLen*(1-q);const pt=rtp.getPointAtLength(rtLen*q),p2=rtp.getPointAtLength(Math.min(rtLen,rtLen*q+2));const ang=Math.atan2(p2.y-pt.y,p2.x-pt.x)*180/Math.PI;boat.setAttribute('transform',`translate(${pt.x} ${pt.y}) rotate(${ang})`);
  $$('.rt-c',rt).forEach((c,k)=>c.classList.toggle('on',k===0?q<.55:q>=.55))}
 if(ramp){const r=ramp.getBoundingClientRect();const q=RM?1:Math.min(1,Math.max(0,(H*.85-r.top)/(r.height*.8)));ramp.style.setProperty('--q',q.toFixed(3));$$('.legs li',ramp).forEach((l,k)=>{if(q>=k/4+.05)l.classList.add('on')})}};
addEventListener('scroll',()=>{if(!tick){tick=true;requestAnimationFrame(onS)}},{passive:true});onS();
// pointer parallax / tilt (hover devices only)
if(!RM&&matchMedia('(hover:hover)').matches){addEventListener('pointermove',e=>{const x=e.clientX/innerWidth-.5,y=e.clientY/innerHeight-.5;
 mfds.forEach(m=>{m.style.setProperty('--ry',(-8+x*10).toFixed(2)+'deg');m.style.setProperty('--rx',(4-y*8).toFixed(2)+'deg')});
 floats.forEach(f=>{const d=+f.dataset.depth;f.style.setProperty('--px',(x*-40*d).toFixed(1)+'px');f.style.setProperty('--py',(y*-30*d).toFixed(1)+'px')})},{passive:true})}
// reveals
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12,rootMargin:'0px 0px -5% 0px'});
if(!RM){$$('.aisles,.ports,.vhfs,.legs,.gauges,.wps,.mosaic').forEach(g=>[...g.children].forEach((c,k)=>{c.classList.add('rv');c.style.setProperty('--i',k%6);io.observe(c)}));
 $$('.fr-tx,.sec-hd,.port-card').forEach(e=>{if(!e.classList.contains('rv')){e.classList.add('rv');io.observe(e)}});
 $$('.ph-in').forEach(e=>{const f=e.parentElement;const im=e.querySelector('img');if(im)im.loading='eager';e.style.setProperty('--clip','100%');f.style.setProperty('--rv','0');const o=new IntersectionObserver(es=>{if(es[0].isIntersecting){e.style.setProperty('--clip','0%');f.style.setProperty('--rv','1');o.disconnect()}},{threshold:.15});o.observe(f.closest('.fr-ph')||f)})}
// gauges
const go2=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;go2.unobserve(e.target);e.target.classList.add('on');const el=$('[data-c]',e.target);if(!el||RM)return;const v=parseFloat(el.dataset.c),dec=el.dataset.c.includes('.')?1:0,t0=performance.now();
 const st=n=>{const p=Math.min(1,(n-t0)/1500),x=v*(1-Math.pow(1-p,3));el.textContent=x.toFixed(dec);if(p<1)requestAnimationFrame(st);else el.textContent=el.dataset.c};requestAnimationFrame(st)}),{threshold:.4});$$('.gauge').forEach(g=>RM?g.classList.add('on'):go2.observe(g));
// typewriter radio
if(!RM){const to=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;to.unobserve(e.target);const b=e.target,full=b.getAttribute('aria-label');b.style.minHeight=b.offsetHeight+'px';const tx='“'+full+'”';let k=0;const n=70,step=Math.ceil(tx.length/n);
 const iv=setInterval(()=>{k+=step;b.textContent=tx.slice(0,k);if(k>=tx.length){clearInterval(iv);b.textContent=tx}},18)}),{threshold:.5});$$('.tw').forEach(b=>to.observe(b))}
// throttle CTA + footer text
const cb=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('on');cb.unobserve(e.target)}}),{threshold:.35});$$('.cta-band,.ft-big').forEach(e=>cb.observe(e));
// pick ticket form
$$('[data-qf]').forEach(f=>{let via='sms';const tn=$('[data-tkn]',f);if(tn)tn.textContent=String(1000+Math.floor(Math.random()*8999));$$('button[type=submit]',f).forEach(b=>b.addEventListener('click',()=>via=b.dataset.via));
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
// easter egg: type "wake"
let buf='';addEventListener('keydown',e=>{if(e.target.closest&&e.target.closest('input,textarea,select'))return;buf=(buf+(e.key||'').toLowerCase()).slice(-4);if(buf==='wake'){const m=document.createElement('div');m.className='wakemsg';m.textContent='Full throttle!';document.body.append(m);
 if(!RM){const b=document.createElement('div');b.className='wakefx';b.innerHTML='<svg viewBox="0 0 60 24"><path d="M2 8 H44 L58 14 L44 22 H8Z"/><rect x="18" y="2" width="14" height="7" rx="2"/></svg>';document.body.append(b);setTimeout(()=>b.remove(),3200)}setTimeout(()=>m.remove(),3200)}});
})();
