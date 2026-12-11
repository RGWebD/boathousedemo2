(()=>{const B=document.body,FN=B.dataset.sb+'/functions/v1/boathousedemo2-gallery',K=B.dataset.key,$=s=>document.querySelector(s);
let pw=sessionStorage.getItem('bh-admin')||'',items=[],dirty=false;
const api=async(action,extra={})=>{const r=await fetch(FN,{method:'POST',headers:{'Content-Type':'application/json',apikey:K,Authorization:'Bearer '+K},body:JSON.stringify({password:pw,action,...extra})});const j=await r.json().catch(()=>({}));if(!r.ok)throw new Error(j.error||('Error '+r.status));return j};
const esc=s=>(s||'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const render=()=>{$('#cnt').textContent='('+items.length+')';$('#save').disabled=!dirty;$('#list').innerHTML=items.map((it,i)=>`<li data-id="${it.id}"><span class="n">${i+1}</span><img src="${esc(it.url)}" alt="${esc(it.alt)}"><div class="alt"><label class="sr" for="a-${it.id}">Alt text</label><input id="a-${it.id}" value="${esc(it.alt)}"><button type="button" data-a="alt">Save alt</button></div><div class="b"><button type="button" data-a="up" aria-label="Move up"${i?'':' disabled'}>↑</button><button type="button" data-a="down" aria-label="Move down"${i<items.length-1?'':' disabled'}>↓</button><button type="button" class="del" data-a="del">Delete</button></div></li>`).join('')};
const show=()=>{$('#login').hidden=true;$('#app').hidden=false;$('#out').hidden=false;render()};
const login=async()=>{try{const j=await api('list');items=j.items;sessionStorage.setItem('bh-admin',pw);show()}catch(e){$('#lmsg').textContent=/password|unauthorized/i.test(e.message)?'Wrong password. Try again.':e.message;sessionStorage.removeItem('bh-admin')}};
$('#login').addEventListener('submit',e=>{e.preventDefault();pw=$('#pw').value;$('#lmsg').textContent='Checking…';login()});
$('#out').onclick=()=>{sessionStorage.removeItem('bh-admin');location.reload()};
if(pw)login();
$('#list').addEventListener('click',async e=>{const b=e.target.closest('button');if(!b)return;const li=b.closest('li'),id=li.dataset.id,i=items.findIndex(x=>x.id===id),a=b.dataset.a;
if(a==='up'||a==='down'){const j=a==='up'?i-1:i+1;[items[i],items[j]]=[items[j],items[i]];dirty=true;render();return}
const m=$('#umsg');try{if(a==='del'){if(!confirm('Delete this photo from the gallery?'))return;items=(await api('delete',{id})).items;m.className='msg ok';m.textContent='Photo deleted.'}
if(a==='alt'){items=(await api('alt',{id,alt:li.querySelector('input').value})).items;m.className='msg ok';m.textContent='Alt text saved.'}dirty=false;render()}catch(err){m.className='msg';m.textContent=err.message}});
$('#save').onclick=async()=>{const m=$('#umsg');try{items=(await api('reorder',{ids:items.map(x=>x.id)})).items;dirty=false;render();m.className='msg ok';m.textContent='Order saved. The public gallery now shows this order.'}catch(err){m.className='msg';m.textContent=err.message}};
const resize=f=>new Promise((res,rej)=>{const im=new Image();im.onload=()=>{const s=Math.min(1,1600/Math.max(im.width,im.height)),c=document.createElement('canvas');c.width=Math.round(im.width*s);c.height=Math.round(im.height*s);c.getContext('2d').drawImage(im,0,0,c.width,c.height);URL.revokeObjectURL(im.src);res(c.toDataURL('image/webp',.84))};im.onerror=()=>rej(new Error('Could not read '+f.name));im.src=URL.createObjectURL(f)});
const upload=async files=>{const m=$('#umsg');m.className='msg';let n=0;for(const f of files){if(!f.type.startsWith('image/'))continue;m.textContent=`Uploading ${++n} of ${files.length}…`;
try{const data=await resize(f);items=(await api('upload',{data,alt:$('#nalt').value.trim()||f.name.replace(/\.[^.]+$/,'').replace(/[-_]+/g,' ')})).items;render()}catch(err){m.textContent=err.message;return}}
m.className='msg ok';m.textContent=n+' photo'+(n>1?'s':'')+' added. Edit the alt text below if needed.';$('#file').value=''};
$('#file').addEventListener('change',e=>upload([...e.target.files]));
const d=$('.drop');['dragover','dragenter'].forEach(t=>d.addEventListener(t,e=>{e.preventDefault();d.classList.add('over')}));['dragleave','drop'].forEach(t=>d.addEventListener(t,e=>{e.preventDefault();d.classList.remove('over')}));d.addEventListener('drop',e=>upload([...e.dataTransfer.files]));
})();
