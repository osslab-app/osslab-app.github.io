/* Alumno · estructura común: navegación (barra inferior y lateral), cabeceras, tarjetas, filas de técnica y estados.
   Se compila dentro de index.html y demo/index.html con build/build.py. */
/* ================= v87 · App de alumno simplificada: la técnica vista en clase es el centro · de momento solo en /demo/ =================
   4 destinos: Hoy · Técnicas · Academia · Yo. Sin popups al abrir, sin karma, sin reto de clips, sin Pro-Lab en la barra. */
const ST87_NAV=[['hoy87','House',['Hoy','Today']],['tecn','BookOpen',['Técnicas','Techniques']],['acad87','Building2',['Academia','Academy']],['yo87','UserRound',['Yo','Me']]];
const ST87_OWN=['hoy87','tecn','acad87','yo87','perfil87'];
const ST87_OF={hoy87:'hoy87',tecn:'tecn',tec:'tecn',acad87:'acad87',yo87:'yo87',plan:'yo87',hoy:'yo87',perfil87:'yo87',prog:'yo87'};
/* Laboratorio de sprint: /lab/<seccion>/ abre la app de demo encerrada en una sola sección (sin navegación) */
const ST87_LAB=(window.OSS_LAB&&{hoy:'hoy87',tecnicas:'tecn',academia:'acad87',yo:'yo87'}[window.OSS_LAB])||null;
function st87LabBar(){const it=ST87_NAV.find(x=>x[0]===ST87_LAB);return `<div class="st87-lab" role="note"><b>${L('Laboratorio','Lab')} · ${esc(LL(it[2]))}</b><span>${L('Sprint en curso: solo esta sección','Sprint in progress: this section only')}</span><a href="../../demo/?como=alumno">${L('App completa','Full app')} ›</a></div>`}
function st87Ok(){return !!window.OSS_DEMO&&!!S.phaseApp&&!!S.a}
function st87Acad(){try{const k=myLink();return k&&k.status==='vinculado'&&k.mid&&linkAcad()?{k,d:linkAcad()}:null}catch(e){return null}}
/* Historial de técnicas: cada clase a la que fuiste (asistencia validada por tu profe) con lo que se enseñó */
function st87Hist(){const A=st87Acad();if(!A)return [];const {k,d}=A,mid=k.mid,m=(d.members||[]).find(x=>x.id===mid)||{},tw=m.tw||{},out=[],hoy=iso(today());
 Object.keys(d.log||{}).forEach(key=>{const l=d.log[key]||{};if(!(l.att||[]).includes(mid))return;const ds=key.slice(0,10);if(ds>hoy)return;
  const c=(d.classes||[]).find(x=>x.id===key.split('|')[1])||{};let ts=tw[key]?[tw[key]]:(l.taught||[]).slice();
  if(!ts.length){const t1=d.wkTech&&d.wkTech[monK(fromIso(ds))];if(t1)ts=[t1]}
  ts=ts.filter(id=>techById(id));out.push({key,ds,c,ts})});
 return out.sort((a,b)=>a.key<b.key?1:-1)}
function st87Seen(){const n={};st87Hist().forEach(h=>h.ts.forEach(id=>{n[id]=(n[id]||0)+1}));return n}
const ST87_STC={new:'s0',vis:'s1',prac:'s2',dom:'s3'};
function st87Chip(id){const st=tState(id);return `<span class="st87-st ${ST87_STC[st]||'s0'}">${esc(T(TST_L[st]||TST_L.new))}</span>`}
function st87Date(ds){const x=fromIso(ds);return `${scDN()[(x.getDay()+6)%7]} ${x.getDate()} ${scMN()[x.getMonth()].slice(0,3).toLowerCase()}`}
function st87TRow(id,extra){const t=techById(id);if(!t)return '';const pend=(()=>{try{return tvApply().find(p=>p.id===id)}catch(e){return null}})();
 return `<li class="st87-tr"><button class="st87-tb" data-act="tec-open" data-v="${esc(id)}"><b>${esc(T(t.n))}</b>${extra?`<small>${extra}</small>`:''}</button>${st87Chip(id)}${pend?`<button class="st87-test" data-act="tq-start" data-v="${esc(id)}">${ic('Brain')}${L('Test','Test')}</button>`:''}</li>`}
function st87Head(t,sub){return `<div class="st87-h"><h2>${t}</h2>${sub?`<p>${sub}</p>`:''}</div>`}
function st87Counts(){const ids=new Set(Object.keys(S.tvista||{}).concat(Object.keys(S.tprac||{}),Object.keys(S.mastered||{})));let v=0,p=0,dm=0;ids.forEach(id=>{const s=tState(id);if(s==='vis')v++;else if(s==='prac')p++;else if(s==='dom')dm++});return {v,p,d:dm}}
function st87Stats(){const c=st87Counts();return `<div class="st87-k"><div><b>${c.v}</b><span>${L('Vistas','Seen')}</span></div><div><b>${c.p}</b><span>${L('Practicando','Practising')}</span></div><div><b>${c.d}</b><span>${L('Dominadas','Mastered')}</span></div></div>`}
function st87Own(){const k=S.tab;if(k==='hoy87')return st87Hoy();if(k==='tecn')return st87Tec();if(k==='acad87')return st87AcadV();if(k==='yo87')return st87Yo();if(k==='perfil87'){try{return profileView()}catch(e){return ''}}return ''}
/* Paso 1 · fuera ruido: ni popups al abrir, ni karma, ni Tatami IQ, ni Pro-Lab en la barra */
const _vh87=viewHTML;viewHTML=function(){const v=_vh87();if(v)return v;if(st87Ok()&&!S.view&&ST87_OWN.includes(S.tab))return st87Own();return v};
const _qz87=qzPop;qzPop=function(){return st87Ok()?'':_qz87.apply(this,arguments)};
const _lv87=lvlUpHTML;lvlUpHTML=function(){return st87Ok()?'':_lv87.apply(this,arguments)};
const _in87=instHTML;instHTML=function(){return st87Ok()?'':_in87.apply(this,arguments)};
const _fl87=flHTML;flHTML=function(){return st87Ok()?'':_fl87.apply(this,arguments)};
const _sk87=skHTML;skHTML=function(){return st87Ok()?'':_sk87.apply(this,arguments)};
const _fb87=fbHTML;fbHTML=function(){return st87Ok()?'':_fb87.apply(this,arguments)};
const _hoy87=hoyTab;hoyTab=function(){let h=_hoy87();if(st87Ok()){for(const id of ['tk70','ac85']){const i=h.indexOf(`id="${id}"`);if(i<0)continue;const s0=h.lastIndexOf('<section',i),e=h.indexOf('</section>',i);if(s0>=0&&e>=0)h=h.slice(0,s0)+h.slice(e+10)}}return h};
const _bar87=barHTML;barHTML=function(){let h=_bar87();if(!st87Ok())return h;
 h=h.replace(/<span class="wbadge">[\s\S]*?<\/span>/,'').replace(/<button[^>]*class="(kbadge|qziq|placcess)[^"]*"[^>]*>[\s\S]*?<\/button>/g,'');
 if(ST87_LAB)return h+st87LabBar();
 const cur=ST87_OF[S.tab]||'hoy87';return h+`<aside class="st87-side"><div class="st87-brand">${osslabLogo(26)}</div>${ST87_NAV.map(([k,i,n])=>`<button class="st87-ni${k===cur?' on':''}" data-act="tab" data-v="${k}" aria-current="${k===cur?'page':'false'}">${ic(i)}<span>${esc(LL(n))}</span></button>`).join('')}</aside>`};
const _tab87=tabbar;tabbar=function(){if(!st87Ok())return _tab87();if(ST87_LAB)return '';const cur=ST87_OF[S.tab]||'hoy87';
 return `<nav class="tabbar st87-bar" aria-label="${L('Navegación','Navigation')}">${ST87_NAV.map(([k,i,n])=>`<button data-act="tab" data-v="${k}" aria-current="${k===cur?'page':'false'}"><span class="ic">${ic(i)}${k===cur?led('on'):''}</span>${esc(LL(n))}</button>`).join('')}</nav>`};
let st87Init=false;
const _ren87=render;render=function(){if(st87Ok()&&!st87Init){st87Init=true;if(!S.view)S.tab='hoy87'}
 if(st87Ok()&&!ST87_OF[S.tab]&&!S.view)S.tab='hoy87';
 if(st87Ok()&&ST87_LAB&&ST87_OF[S.tab]!==ST87_LAB&&!S.view)S.tab=ST87_LAB;
 const r=_ren87.apply(this,arguments);try{document.body.classList.toggle('st87',st87Ok())}catch(e){}return r};
const _act87=act26;act26=function(e,a,v){if(a==='st87-seg'){if(v==='tem'){S.tab='tec';S.tecOpen=null}else{S.st87seg=v;S.tab='tecn'}save();render();window.scrollTo(0,0);return true}
 if(a==='tab'&&st87Ok()&&v==='tec'&&S.tab!=='tec')S.tecOpen=null;return _act87.apply(this,arguments)};
