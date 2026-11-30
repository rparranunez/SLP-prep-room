const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
const $=id=>document.getElementById(id);
const SPK='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 5 6 9H3v6h3l5 4z"/><path d="M15.5 8.5a5 5 0 0 1 0 7M18.5 5.5a9 9 0 0 1 0 13"/></svg>';
let speakingBtn=null;
function speak(text,btn){
  if(!window.speechSynthesis||!window.SpeechSynthesisUtterance)return;
  if(speakingBtn===btn&&speechSynthesis.speaking){speechSynthesis.cancel();btn.classList.remove('speaking');speakingBtn=null;return}
  speechSynthesis.cancel();if(speakingBtn)speakingBtn.classList.remove('speaking');
  const u=new SpeechSynthesisUtterance(text.replace(/…/g,'...').replace(/\s*\/\s*/g,', '));u.lang='en-GB';u.rate=.9;
  const vs=speechSynthesis.getVoices();const v=vs.find(v=>/^en-GB/i.test(v.lang))||vs.find(v=>/^en/i.test(v.lang));if(v)u.voice=v;
  u.onend=u.onerror=()=>{btn&&btn.classList.remove('speaking');speakingBtn=null};
  if(btn){btn.classList.add('speaking');speakingBtn=btn}
  speechSynthesis.speak(u);
}
if(window.speechSynthesis)speechSynthesis.getVoices();
document.addEventListener('click',e=>{const b=e.target.closest('[data-say]');if(b)speak(b.dataset.say,b)});
const sayBtn=t=>`<button type="button" class="say" data-say="${esc(t)}" aria-label="Listen: ${esc(t)}">${SPK}</button>`;
// Paged sections: each tab shows one section (no endless scrolling), with previous / next buttons
(function(){const tabs=[...document.querySelectorAll('.tabs .tab[href^="#"]')];if(!tabs.length)return;
  const secs=tabs.map(t=>document.querySelector(t.getAttribute('href'))).filter(Boolean);if(!secs.length)return;
  document.body.classList.add('paged');
  secs.forEach((s,i)=>{const prev=secs[i-1],next=secs[i+1];const lab=x=>tabs.find(t=>t.getAttribute('href')==='#'+x.id).textContent.trim();
    const nav=document.createElement('div');nav.className='pager';
    nav.innerHTML=(prev?`<a class="btn btn-secondary" href="#${prev.id}">← ${esc(lab(prev))}</a>`:'<span></span>')+(next?`<a class="btn btn-primary" href="#${next.id}">${esc(lab(next))} →</a>`:'<span></span>');s.appendChild(nav)});
  const bar=document.querySelector('.tabs');
  function show(id,el,scroll){const sec=secs.find(s=>s.id===id)||secs.find(s=>el&&s.contains(el))||secs[0];
    secs.forEach(s=>s.hidden=s!==sec);tabs.forEach(t=>t.classList.toggle('on',t.getAttribute('href')==='#'+sec.id));
    const on=tabs.find(t=>t.classList.contains('on'));if(on&&on.parentElement.scrollWidth>on.parentElement.clientWidth)on.parentElement.scrollTo({left:on.offsetLeft-20});
    if(el&&el!==sec)setTimeout(()=>el.scrollIntoView({behavior:'smooth',block:'start'}),30);
    else if(scroll){const top=bar.getBoundingClientRect().top+scrollY;if(scrollY>top)scrollTo({top,behavior:'auto'})}
    if(window.speechSynthesis&&speechSynthesis.speaking)speechSynthesis.cancel()}
  document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(!a)return;const id=a.getAttribute('href').slice(1);const el=id&&document.getElementById(id);if(!el)return;
    if(secs.includes(el)||secs.some(s=>s.contains(el))){e.preventDefault();history.replaceState(null,'','#'+id);show(secs.includes(el)?id:null,secs.includes(el)?null:el,true)}});
  const h=location.hash.slice(1),he=h&&document.getElementById(h);show(he&&secs.includes(he)?h:null,he&&!secs.includes(he)?he:null,false);
})();
// generic self-correcting multiple choice: items [{q, opts:[...], a:index, why}]
function quiz(el,items,scoreEl){
  let done=0,right=0;
  el.innerHTML=items.map((it,i)=>`<div class="q" data-i="${i}"><p><b>${i+1}.</b> ${it.q}</p><div class="opts">${it.opts.map((o,j)=>`<button type="button" class="opt" data-j="${j}">${o}</button>`).join('')}</div><div class="why" hidden></div></div>`).join('');
  const paint=()=>{if(scoreEl)scoreEl.textContent=`${right} / ${items.length}`};paint();
  el.addEventListener('click',e=>{const b=e.target.closest('.opt');if(!b)return;const box=b.closest('.q');if(box.dataset.done)return;
    const it=items[+box.dataset.i],j=+b.dataset.j;box.dataset.done=1;done++;
    box.querySelectorAll('.opt').forEach((o,k)=>{o.disabled=true;if(k===it.a)o.classList.add('ok')});
    if(j===it.a){right++;box.querySelector('.why').innerHTML='✅ '+it.why}else{b.classList.add('ko');box.querySelector('.why').innerHTML='❌ '+it.why}
    box.querySelector('.why').hidden=false;paint()});
  return()=>{const f=el.cloneNode(false);el.replaceWith(f);return quiz(f,items,scoreEl)};
}
