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
// highlight the tab of the section in view
(function(){const tabs=[...document.querySelectorAll('.tab[href^="#"]')];if(!tabs.length||!window.IntersectionObserver)return;
const io=new IntersectionObserver(es=>{es.forEach(en=>{if(en.isIntersecting){tabs.forEach(t=>t.classList.toggle('on',t.getAttribute('href')==='#'+en.target.id));const on=tabs.find(t=>t.classList.contains('on'));if(on&&on.scrollIntoView&&on.parentElement.scrollWidth>on.parentElement.clientWidth){on.parentElement.scrollTo({left:on.offsetLeft-20,behavior:'smooth'})}}})},{rootMargin:'-40% 0px -55% 0px'});
tabs.forEach(t=>{const s=document.querySelector(t.getAttribute('href'));if(s)io.observe(s)})})();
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
