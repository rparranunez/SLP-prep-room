// Speaking studio: studio(hostId,{prompts:[[emoji,text]],plan:[labels],check:[items],secs})
function studio(id,o){
  const host=$(id);let pi=-1,left=o.secs||60,tid=null;
  host.innerHTML=`<div class="studio"><div style="display:grid;gap:14px"><div class="prompt"><span class="em" data-em></span><div><div class="pq" data-pq></div><button type="button" class="btn btn-primary" data-new style="margin-top:12px">New task →</button></div></div>
  <div class="card"><h3>📝 Plan with keywords</h3><p class="note" style="margin-bottom:8px">Keywords only, not a script.</p>${o.plan.map((l,i)=>`<label style="font-weight:700;font-size:14.5px;display:block;margin-top:8px">${l}<textarea class="notes" data-note="${i}"></textarea></label>`).join('')}</div></div>
  <div style="display:grid;gap:14px;align-content:start"><div class="card tbox"><h3>⏱️ Speak for ${Math.round((o.secs||60)/60*10)/10===1?'one minute':(o.secs||60)+' seconds'}</h3><div class="t" data-t></div><div style="display:flex;gap:8px;justify-content:center"><button type="button" class="btn btn-primary" data-go>▶ Start</button><button type="button" class="btn btn-secondary" data-reset>↺</button></div></div>
  <div class="card"><h3>✅ Check yourself</h3><ul class="checklist">${o.check.map(c=>`<li><label><input type="checkbox"><span>${c}</span></label></li>`).join('')}</ul></div></div></div>`;
  const q=s=>host.querySelector(s);
  const paint=()=>{q('[data-t]').textContent=`${Math.floor(left/60)}:${String(left%60).padStart(2,'0')}`;q('[data-t]').classList.toggle('low',left<=10)};
  const reset=()=>{clearInterval(tid);tid=null;left=o.secs||60;q('[data-go]').textContent='▶ Start';paint()};
  const next=()=>{let j;do{j=Math.floor(Math.random()*o.prompts.length)}while(j===pi&&o.prompts.length>1);pi=j;q('[data-em]').textContent=o.prompts[j][0];q('[data-pq]').textContent=o.prompts[j][1];host.querySelectorAll('[data-note]').forEach(t=>t.value='');host.querySelectorAll('.checklist input').forEach(c=>c.checked=false);reset()};
  q('[data-new]').onclick=next;q('[data-reset]').onclick=reset;
  q('[data-go]').onclick=()=>{if(tid){clearInterval(tid);tid=null;q('[data-go]').textContent='▶ Resume';return}if(left<=0)left=o.secs||60;q('[data-go]').textContent='⏸ Pause';tid=setInterval(()=>{left--;paint();if(left<=0){clearInterval(tid);tid=null;q('[data-go]').textContent='▶ Again';try{const a=new AudioContext(),os=a.createOscillator(),g=a.createGain();os.connect(g);g.connect(a.destination);g.gain.value=.15;os.frequency.value=700;os.start();os.stop(a.currentTime+.4)}catch(e){}}},1000)};
  next();
}
// Model answers with highlights and a listen button
function models(id,list){$(id).innerHTML=list.map((m,i)=>`<div class="model"><div class="mh"><div><div class="kicker">${m.k}</div><h3 style="margin:2px 0 0">${m.t}</h3></div><button type="button" class="btn btn-secondary" data-ml="${i}" style="flex:none">🔊 Listen</button></div><p id="mt${i}">${m.p}</p>${m.leg?`<div class="legend">${m.leg}</div>`:''}</div>`).join('');
  $(id).addEventListener('click',e=>{const b=e.target.closest('[data-ml]');if(b)speak($('mt'+b.dataset.ml).textContent,b)})}
// Phrase cards: phrases(id,[[emoji,title,[[en,es,note?]]]])
function phrases(id,groups){$(id).innerHTML=groups.map(([e,t,l])=>`<div class="card"><h3><span>${e}</span>${t}</h3><ul>${l.map(([en,es,n])=>`<li><span class="en">${en}</span><span class="es">${es}</span>${n?`<span class="note">${n}</span>`:''}${sayBtn(en.replace(/<[^>]+>/g,''))}</li>`).join('')}</ul></div>`).join('')}
// Put steps in order: order(id,steps[]) shows shuffled list with up/down buttons
function orderTask(id,steps,title){const host=$(id);let cur;
  const shuffleIdx=()=>{let a;do{a=steps.map((_,i)=>i).sort(()=>Math.random()-.5)}while(a.every((v,i)=>v===i));return a};
  const draw=(checked)=>{host.innerHTML=`<h3>${title}</h3><div class="order">${cur.map((s,k)=>`<div class="it ${checked?(s===k?'ok':'ko'):''}"><span class="num">${k+1}</span><span class="mv"><button type="button" data-up="${k}" aria-label="Move up">▲</button><button type="button" data-dn="${k}" aria-label="Move down">▼</button></span><span>${steps[s]}</span></div>`).join('')}</div><div style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="btn btn-primary" data-chk>Check order</button><button type="button" class="btn btn-secondary" data-sh>🔀 Shuffle again</button><span class="note" data-msg style="align-self:center"></span></div>`;
    if(checked){const ok=cur.filter((s,k)=>s===k).length;host.querySelector('[data-msg]').textContent=ok===steps.length?'✅ Perfect order!':`${ok} / ${steps.length} in the right place. Move the red ones.`}};
  cur=shuffleIdx();draw(false);
  host.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
    if(b.dataset.up!==undefined){const k=+b.dataset.up;if(k>0){[cur[k-1],cur[k]]=[cur[k],cur[k-1]];draw(false)}}
    else if(b.dataset.dn!==undefined){const k=+b.dataset.dn;if(k<cur.length-1){[cur[k+1],cur[k]]=[cur[k],cur[k+1]];draw(false)}}
    else if(b.dataset.chk!==undefined)draw(true);else if(b.dataset.sh!==undefined){cur=shuffleIdx();draw(false)}})}
