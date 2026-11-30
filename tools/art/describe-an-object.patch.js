/*OBJECTS_ART*/
(function(){
const st=document.createElement('style');st.textContent='.mat-grid .shape svg.ob{height:74px;width:74px}.mat-grid .shape .adj{display:block;color:#b8321a;font-weight:700;font-size:14px}.mart{float:right;width:120px;height:120px;margin:0 0 10px 16px;background:#fff1ec;border-radius:18px;padding:8px}.mart svg{width:100%;height:100%}#topicart{width:150px;height:150px;margin:12px 0 0;background:#fff1ec;border-radius:22px;padding:12px}#topicart svg{width:100%;height:100%}@media(max-width:600px){.mart{width:84px;height:84px}}';document.head.appendChild(st);
const oW=pages.words;pages.words=()=>oW().replace('<h2>Materials: what is it made of?</h2>',`<h2>Materials: what is it made of?</h2><p class="note">It is made of <b>wood</b> → It is a <b>wooden</b> box. Some materials have an adjective; others use the same word: <i>a plastic bottle, a leather boot</i>.</p><div class="shape-grid mat-grid">${MAT.map(([n,a,es,svg])=>`<div class="shape">${svg}<b>made of ${n}</b><span class="adj">→ ${a}</span><span class="note">${es}</span></div>`).join('')}</div>`);
const ART=[OBJ.bottle,OBJ.rucksack,OBJ.radio];
const oM=pages.models;pages.models=()=>{let i=0;return oM().replace(/<article class="model">/g,m=>m+(ART[i]?`<div class="mart">${ART[i++]}</div>`:''))};
const TOP={'Water bottle':'bottle','Torch':'torch','Rucksack':'rucksack','Compass':'compass','Helmet':'helmet','Training radio':'radio','Broom':'broom','Laptop computer':'laptop','Binoculars':'binoculars'};
function topicArt(){const t=document.getElementById('topic');if(!t)return;let box=document.getElementById('topicart');if(!box){box=document.createElement('div');box.id='topicart';t.insertAdjacentElement('afterend',box)}box.innerHTML=OBJ[TOP[t.value]]||OBJ.mystery}
document.addEventListener('change',e=>{if(e.target&&e.target.id==='topic')topicArt()});
const oR=render;render=function(){oR.apply(this,arguments);topicArt()};
render();
})();
