/*PLACES_ART*/
(function(){
const st=document.createElement('style');st.textContent='.pgal{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px;margin:14px 0 22px}.pgal .pc{border:1px solid var(--line)!important;border-radius:16px!important;background:#fff!important;padding:10px;text-align:center;font:inherit;color:#22192f!important;cursor:pointer;overflow:hidden}.pgal .pc svg{width:100%;height:auto;display:block;margin-bottom:6px}.pgal .pc b{display:block;font-size:15px}.pgal .pc span{font-size:13px;color:var(--muted)}.pgal.small{grid-template-columns:repeat(auto-fill,minmax(118px,1fr))}.bfig{background:#fff;border:1px solid var(--line);border-radius:18px;padding:12px;margin:14px 0 22px}.bfig svg{width:100%;height:auto;display:block}';document.head.appendChild(st);
const say=t=>{try{speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(t.replace(/\//g,', '));u.lang='en-GB';u.rate=.9;speechSynthesis.speak(u)}catch(e){}};
document.addEventListener('click',e=>{const b=e.target.closest('.pgal .pc');if(b)say(b.dataset.w)});
const gal=(list,cls='')=>`<div class="pgal ${cls}">${list.map(([en,es,svg])=>`<button type="button" class="pc" data-w="${en}">${svg}<b>${en}</b><span>${es}</span></button>`).join('')}</div>`;
const wrap=(k,find,html)=>{const o=pages[k];if(!o)return;pages[k]=()=>{const s=o();return s.includes(find)?s.replace(find,html+find):s}};
wrap('town','<h2>Build your description</h2>','<h2>Where is it?</h2><p class="note">Click a picture to hear the words.</p>'+gal(TOWNS));
wrap('home','<h2>Give your listener a tour</h2>','<h2>Types of home: picture it</h2><p class="note">Click a picture to hear the words.</p>'+gal(HOUSES));
wrap('room','<h2>Explore the room</h2>','<h2>Prepositions of place: picture it</h2><p class="note">Where is the ball? Click a picture to hear the preposition.</p>'+gal(PREP,'small'));
wrap('building','<div class="grid"><div class="card"><h3>Materials</h3>','<h2>The parts of a building</h2><div class="bfig">'+BUILDING+'</div>');
render();
})();
