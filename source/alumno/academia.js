/* Sprint ACADEMIA · equipo, eventos y horario */
/* ---------- Academia ---------- */
function st87AcadV(){const A=st87Acad();if(!A)return `<div class="pad st87">${st87Head(L('Academia','Academy'))}<div class="st87-c"><p>${L('Aún no estás en una academia. Pide el código a tu profe y únete desde tu perfil.','You are not in an academy yet. Ask your coach for the code and join from your profile.')}</p><button class="cta lx sm" data-act="tab" data-v="perfil87">${L('Ir a mi perfil','Go to my profile')}</button></div></div>`;
 let card='';try{card=ac85Card()}catch(e){}const d=A.d,dn=scDN();const cl=(d.classes||[]).slice().sort((a,b)=>a.dow-b.dow||String(a.time).localeCompare(String(b.time)));
 const sched=cl.length?`<section class="st87-c"><p class="st87-l">${L('Horario','Timetable')}</p><ul class="st87-sch">${cl.map(c=>`<li><b>${esc(dn[(c.dow+6)%7]||'')}</b><span>${esc(c.time||'')}</span><span>${esc(c.name||'')}</span></li>`).join('')}</ul></section>`:'';
 return `<div class="pad st87">${st87Head(esc(A.k.name||L('Tu academia','Your academy')))}${card}${sched}</div>`}
