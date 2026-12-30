/* Sprint YO · resumen personal, entrenamiento físico, plan de 12 semanas, perfil */
/* ---------- Yo ---------- */
function st87Yo(){let nm='';try{nm=prof().name||''}catch(e){}const H=st87Hist(),mk=iso(today()).slice(0,7),mes=H.filter(h=>h.ds.slice(0,7)===mk).length;let run=0;try{run=strCalc().run}catch(e){try{run=streak()}catch(e2){}}
 const c=st87Counts(),li=(v,i,t,s)=>`<button class="st87-li" data-act="tab" data-v="${v}">${ic(i)}<span><b>${t}</b>${s?`<small>${s}</small>`:''}</span><i>›</i></button>`;
 return `<div class="pad st87">${st87Head(esc(nm||L('Tu perfil','Your profile')),S.a&&S.a.belt?L('Cinturón ','Belt ')+esc(String(S.a.belt)):'')}
<div class="st87-k"><div><b>${mes}</b><span>${L('Clases este mes','Classes this month')}</span></div><div><b>${run}</b><span>${L('Semanas de racha','Week streak')}</span></div><div><b>${c.d}</b><span>${L('Dominadas','Mastered')}</span></div></div>
<div class="st87-ls">${li('hoy','Dumbbell',L('Entrenamiento físico de hoy','Today’s physical training'),L('Tu sesión de fuerza y movilidad','Your strength and mobility session'))}${li('plan','CalendarDays',L('Plan físico de 12 semanas','12-week physical plan'),L('Fases y semanas','Phases and weeks'))}${li('perfil87','Settings',L('Perfil y ajustes','Profile and settings'),L('Datos, academia, privacidad','Details, academy, privacy'))}</div></div>`}
