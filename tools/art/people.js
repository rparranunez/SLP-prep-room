// ---- Drawings of people (SVG). face(o) = head and shoulders; fig(o) = whole body ----
const SKIN={fair:'#f6d7c0',light:'#efc4a1',olive:'#d6a476',brown:'#a8714a',dark:'#6e4630'};
const HAIRC={black:'#1f1a1c',dark:'#3b2619',brown:'#6b4428',light:'#9a6a3c',blond:'#e2b85c',red:'#b5502a',grey:'#a8a4a3',white:'#e9e6e2'};
function face(o={}){
  const sk=SKIN[o.skin||'light'],hc=HAIRC[o.hair||'brown'],st=o.style||'short',sh=o.shape||'oval',shirt=o.shirt||'#4f7cc4',ink='#2b2230';
  const head={oval:'<ellipse cx="60" cy="62" rx="29" ry="36"/>',round:'<ellipse cx="60" cy="64" rx="34" ry="33"/>',square:'<path d="M31 40q0-16 29-16t29 16v34q0 24-29 24T31 74z"/>',long:'<ellipse cx="60" cy="62" rx="25" ry="41"/>'}[sh];
  let back='',front='';
  const cap='<path d="M30 58Q27 22 60 22T90 58Q86 36 60 35T30 58z"/>';
  if(st==='long')back='<path d="M25 58Q22 18 60 18T95 58l6 74q-41 10-82 0z"/>',front='<path d="M30 60Q30 24 60 24T90 60Q84 36 63 33l-3-3q-20 4-30 30z"/>';
  if(st==='shoulder')back='<path d="M26 58Q23 19 60 19T94 58l3 46q-37 8-74 0z"/>',front='<path d="M30 60Q30 24 60 24T90 60Q84 36 63 33l-3-3q-20 4-30 30z"/>';
  if(st==='wavy')back='<path d="M26 58Q22 18 60 18T94 58q6 10 0 18t2 18-4 16q-32 10-64 0-6-8-2-16t-2-18 2-18z"/>',front='<path d="M30 60Q30 24 60 24T90 60Q84 36 63 33l-3-3q-20 4-30 30z"/>';
  if(st==='curly'){let c='';[[34,30],[46,22],[60,19],[74,22],[86,30],[92,44],[28,44],[94,58],[26,58],[96,72],[24,72],[40,26],[80,26]].forEach(([x,y])=>c+=`<circle cx="${x}" cy="${y}" r="11"/>`);back=c;front='<path d="M32 56q4-18 28-20 24 2 28 20-4-8-28-10-24 2-28 10z"/>'}
  if(st==='short')front=cap;
  if(st==='fringe')front='<path d="M30 60Q27 22 60 22T90 60l-2-12q-28 4-56 0z"/>';
  if(st==='ponytail')back='<path d="M88 46q22 6 16 44-2 12-10 18 4-26-10-46z"/>',front='<path d="M31 58Q29 24 60 24T89 58Q84 37 60 36T31 58z"/>';
  if(st==='bun')back='<circle cx="60" cy="22" r="13"/>',front='<path d="M31 58Q29 24 60 24T89 58Q84 37 60 36T31 58z"/>';
  if(st==='receding')front='<path d="M30 56Q28 22 60 22T90 56Q87 42 78 42 70 28 60 34 50 28 42 42q-9 0-12 14z"/>';
  if(st==='bald')front='<path d="M29 54q-2 10 2 16l3-14zM91 54q2 10-2 16l-3-14z"/>';
  if(st==='shaved')front='<path d="M30 58Q27 22 60 22T90 58Q86 36 60 35T30 58z" opacity=".35"/>';
  const ey=o.shape==='long'?58:60;
  let feat=`<g fill="${ink}"><circle cx="48" cy="${ey}" r="3.2"/><circle cx="72" cy="${ey}" r="3.2"/></g>`;
  const bw=o.brows==='bushy'?4.5:2.6;
  feat+=`<path d="M41 ${ey-9}q7-4 14 0M65 ${ey-9}q7-4 14 0" stroke="${o.old?HAIRC.grey:hc}" stroke-width="${bw}" fill="none" stroke-linecap="round"/>`;
  feat+=`<path d="M60 ${ey+3}q-4 9 1 11" stroke="${ink}" stroke-width="2" fill="none" stroke-linecap="round" opacity=".6"/>`;
  if(o.old)feat+=`<path d="M36 ${ey-2}l-5-2M36 ${ey+3}l-5 1M84 ${ey-2}l5-2M84 ${ey+3}l5 1M48 40h24M50 45h20" stroke="${ink}" stroke-width="1.4" opacity=".45" fill="none" stroke-linecap="round"/>`;
  if(o.freckles)feat+=`<g fill="#a0522d" opacity=".55">${[[42,70],[46,73],[50,69],[70,69],[74,73],[78,70]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="1.3"/>`).join('')}</g>`;
  if(o.rosy)feat+=`<g fill="#ff8a7a" opacity=".35"><circle cx="42" cy="73" r="6"/><circle cx="78" cy="73" r="6"/></g>`;
  if(o.scar)feat+=`<path d="M74 44l6 12M75 49l4-2M77 53l4-2" stroke="#9b5a4a" stroke-width="1.6" fill="none"/>`;
  let beard='';const bc=o.old?HAIRC.grey:hc;
  if(o.beard==='beard')beard=`<path d="M31 66q2 40 29 40t29-40q-4 20-16 20-13-6-26 0-12 0-16-20z" fill="${bc}"/>`;
  if(o.beard==='stubble')beard=`<path d="M33 68q2 34 27 34t27-34q-4 18-14 18-13-5-26 0-10 0-14-18z" fill="${bc}" opacity=".3"/>`;
  if(o.beard==='beard'||o.beard==='moustache')beard+=`<path d="M47 79q13-8 26 0-13-3-26 0z" fill="${bc}" stroke="${bc}" stroke-width="4" stroke-linejoin="round"/>`;
  const mouth=o.mouth==='flat'?`<path d="M52 85h16" stroke="${ink}" stroke-width="2.2" stroke-linecap="round"/>`:`<path d="M51 83q9 7 18 0" stroke="${ink}" stroke-width="2.2" fill="none" stroke-linecap="round"/>`;
  const gl=o.glasses?`<g fill="rgb(255 255 255 / .25)" stroke="${ink}" stroke-width="2.2"><circle cx="48" cy="${ey}" r="9"/><circle cx="72" cy="${ey}" r="9"/><path d="M57 ${ey}h6M39 ${ey-2}l-8-3M81 ${ey-2}l8-3" fill="none"/></g>`:'';
  const ear=`<g fill="${sk}"><ellipse cx="${sh==='round'?26:31}" cy="64" rx="5" ry="8"/><ellipse cx="${sh==='round'?94:89}" cy="64" rx="5" ry="8"/></g>`;
  return `<svg class="pp" viewBox="0 0 120 140" role="img" aria-label="${o.label||'Drawing of a person'}"><g fill="${hc}">${back}</g><path d="M14 140q2-34 46-38 44 4 46 38z" fill="${shirt}"/><rect x="51" y="88" width="18" height="18" rx="6" fill="${sk}"/>${ear}<g fill="${sk}">${head}</g>${o.beard==='beard'?beard+mouth:mouth+beard}${feat}<g fill="${hc}">${front}</g>${gl}</svg>`}
// Whole body: fig({w:width 0.8–1.6, h:height 0.85–1.15, skin, hair, shirt, trousers, muscle, old})
function fig(o={}){const w=o.w||1,h=o.h||1,sk=SKIN[o.skin||'light'],hc=HAIRC[o.hair||'brown'],sh=o.shirt||'#4f7cc4',tr=o.trousers||'#3a3a4a';
  const H=150*h,top=190-H,hr=15,cx=50,bw=18*w,tw=(o.muscle?24:bw);
  const neck=top+hr*2,shoulder=neck+6,waist=top+H*.55,feet=190;
  const f=w>1.3?1.05:.9,bulge=w>1.3?1.8:(o.muscle?.95:1),mid=(shoulder+waist)/2+6;const body=`<path d="M${cx-tw} ${shoulder}q0-6 ${tw} -6 ${tw} 0 ${tw} 6Q${cx+bw*bulge} ${mid} ${cx+bw*f} ${waist}H${cx-bw*f}Q${cx-bw*bulge} ${mid} ${cx-tw} ${shoulder}z" fill="${sh}"/>`;
  const lw=bw*.75*(w>1.3?1.1:1);const legs=`<rect x="${cx-lw-1}" y="${waist-2}" width="${lw}" height="${feet-waist+1}" rx="3" fill="${tr}"/><rect x="${cx+1}" y="${waist-2}" width="${lw}" height="${feet-waist+1}" rx="3" fill="${tr}"/>`;
  const arms=`<path d="M${cx-tw} ${shoulder+2}l-${6+3*w} ${H*.38}M${cx+tw} ${shoulder+2}l${6+3*w} ${H*.38}" stroke="${sh}" stroke-width="${8*Math.min(w,1.3)+(o.muscle?4:0)}" stroke-linecap="round"/>`;
  return `<svg class="pf" viewBox="0 0 100 200" role="img" aria-label="${o.label||'Drawing of a person'}"><path d="M5 191h90" stroke="#cfc6bf" stroke-width="2"/>${arms}${legs}${body}<rect x="${cx-4}" y="${neck-3}" width="8" height="10" fill="${sk}"/><circle cx="${cx}" cy="${top+hr}" r="${hr}" fill="${sk}"/><path d="M${cx-hr} ${top+hr}a${hr} ${hr} 0 0 1 ${hr*2} 0q-${hr} -6 -${hr*2} 0z" fill="${o.old?HAIRC.grey:hc}"/></svg>`}
