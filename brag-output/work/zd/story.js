// ===== Story: WhatsApp-powered Zendesk ticket follow-ups =====
const CUST='Neha Sharma',AGENCY='Skyline Travels',TKT='#58214',BKG='HS-48213',HOTEL='The Grand Palm Resort';
const BLUE='#2F6BFF',ZB={NEW:'#FFB648',OPEN:'#E34F32',PENDING:'#3091EC',SOLVED:'#87929D',CLOSED:'#5C6970'};
const glowBg=(r,cols)=>cols.map(([x,y,d,c])=>el('div','abs',`left:${x-d/2}px;top:${y-d/2}px;width:${d}px;height:${d}px;border-radius:50%;background:radial-gradient(circle,${c} 0%,transparent 68%)`,null,r));
const glowUp=(g,t)=>g.forEach((e,i)=>{e.style.transform=`translate(${Math.sin(t*.35+i*2.1)*60}px,${Math.cos(t*.3+i*1.3)*40}px) scale(${1+.08*Math.sin(t*.5+i)})`});
const tick=(s=22,c=G)=>`<span style="width:${s}px;height:${s}px;border-radius:50%;background:${c};display:inline-flex;align-items:center;justify-content:center;flex:none">${ic('<path d="M5 12.5l4.5 4.5L19 7.5"/>',s*.62,'#fff',3)}</span>`;
const cardHd=(icon,title,sub)=>`<div style="display:flex;align-items:center;gap:12px;padding:20px 24px 16px;border-bottom:1px solid #EEECE7">${icon}<div><div style="font-size:19px;font-weight:700">${title}</div>${sub?`<div style="font-size:16px;color:#8E948F;margin-top:2px">${sub}</div>`:''}</div></div>`;
const MAIL=(s,c='#5F6B7A',w=1.8)=>ic('<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M3.5 6.5l8.5 6.5 8.5-6.5"/>',s,c,w);
const ZMARK=(s,c='#03363D')=>`<svg width="${s}" height="${s*.75}" viewBox="0 0 32 24" style="flex:none"><path d="M0 1h14A7 7 0 0 1 0 1z" fill="${c}"/><path d="M17 1h15L17 12z" fill="${c}"/><path d="M0 23h15L0 12z" fill="${c}"/><path d="M18 23a7 7 0 0 1 14 0z" fill="${c}"/></svg>`;
const iconBox=(html,bg)=>`<span style="width:44px;height:44px;border-radius:11px;background:${bg};display:flex;align-items:center;justify-content:center;flex:none">${html}</span>`;
const vlabel=(parent,cx,top,a,b)=>el('div','abs',`left:${cx}px;top:${top}px;transform:translateX(-50%);font-size:20px;font-weight:600;color:#1C1F1D;white-space:nowrap`,`${a} <span style="color:#8E948F;font-weight:500">· ${b}</span>`,parent);

// ---------- Zendesk agent workspace: one ticket ----------
function zdTicket(parent,x,y,w,h){const z=el('div','zd',`left:${x}px;top:${y}px;width:${w}px;height:${h}px`,null,parent);
  const nav=el('div','abs','left:0;top:0;bottom:0;width:58px;background:#03363D',null,z);
  el('div','abs','left:13px;top:16px',ZMARK(32,'#fff'),nav);
  [['<path d="M3.5 11L12 4l8.5 7M6 9.5V20h12V9.5"/>',0],['<path d="M4 6h16M4 12h16M4 18h10"/>',1],['<circle cx="12" cy="8" r="3.5"/><path d="M5 20c0-3.9 3.1-6.5 7-6.5s7 2.6 7 6.5"/>',0],['<path d="M4 20V8l6-3v15M10 9h10v11M13 12h4M13 16h4"/>',0],['<path d="M5 20V12M10 20V6M15 20v-9M20 20V9"/>',0]].forEach(([d,on],i)=>el('div','abs',`left:9px;top:${70+i*50}px;width:40px;height:40px;border-radius:6px;display:flex;align-items:center;justify-content:center;${on?'background:rgba(255,255,255,.14)':''}`,ic(d,22,on?'#fff':'rgba(255,255,255,.62)',1.7),nav));
  const top=el('div','abs','left:58px;right:0;top:0;height:50px;border-bottom:1px solid #D8DCDE;background:#F8F9F9',null,z);
  el('div','abs','left:10px;top:9px;width:310px;height:42px;background:#fff;border:1px solid #D8DCDE;border-bottom:none;border-radius:6px 6px 0 0;display:flex;align-items:center;gap:8px;padding:0 12px;font-size:13.5px',`<span class="ztd" style="width:9px;height:9px;border-radius:2px;background:${ZB.OPEN};flex:none"></span><span style="flex:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-weight:600">Date change · ${BKG}</span><span style="color:#68737D;font-size:12px">${TKT}</span><span style="color:#68737D">×</span>`,top);
  el('div','abs','right:14px;top:10px;display:flex;gap:16px;align-items:center',`${ic('<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>',20,'#68737D')}<span style="width:30px;height:30px;border-radius:50%;background:#5EB0B0;color:#03363D;font-size:12px;font-weight:700;display:flex;align-items:center;justify-content:center">AM</span>`,top);
  el('div','abs','left:58px;right:0;top:50px;height:46px;border-bottom:1px solid #D8DCDE;display:flex;align-items:center;gap:10px;padding:0 16px;font-size:13.5px;color:#49545C',`<span style="border:1px solid #D8DCDE;border-radius:4px;padding:3px 9px">${AGENCY}</span>›<span style="border:1px solid #D8DCDE;border-radius:4px;padding:3px 9px">${CUST}</span>›<span style="border:1px solid #D8DCDE;border-radius:4px;padding:3px 9px;display:flex;gap:7px;align-items:center"><span class="zbdg zb" style="color:#fff;background:${ZB.OPEN}">OPEN</span>Ticket ${TKT}</span>`,z);
  const pr=el('div','abs','left:58px;top:96px;bottom:56px;width:236px;background:#F8F9F9;border-right:1px solid #D8DCDE;padding:16px 14px',null,z);
  pr.innerHTML=`<div class="zfl">Requester</div><div class="zfv"><span style="width:20px;height:20px;border-radius:50%;background:#C77B12;color:#fff;font-size:10px;font-weight:700;display:flex;align-items:center;justify-content:center">NS</span>${CUST}</div>
   <div class="zfl">Assignee</div><div class="zfv">Stays support / Arjun M.</div>
   <div class="zfl">Ticket status</div><div class="zfv zst" style="gap:8px"><span class="zsd" style="width:10px;height:10px;border-radius:2px;background:${ZB.OPEN}"></span><span class="zsn">Open</span><span class="cv">${I.chevD(14,'#68737D')}</span></div>
   <div class="zfl">Tags</div><div class="zfv ztg" style="gap:5px;padding:0 6px;height:auto;min-height:34px;flex-wrap:wrap;padding:5px 6px"><span class="ztag">date_change</span><span class="ztag">b2b</span></div>
   <div style="display:flex;gap:10px"><div style="flex:1"><div class="zfl">Type</div><div class="zfv">Task</div></div><div style="flex:1"><div class="zfl">Priority</div><div class="zfv">Normal</div></div></div>`;
  const cv=el('div','abs','left:294px;right:0;top:96px;bottom:56px;padding:18px 22px;overflow:hidden',`<div style="font-size:20px;font-weight:600;color:#2F3941">Date change · ${BKG}</div><div style="font-size:12.5px;color:#68737D;margin-top:4px;display:flex;align-items:center;gap:6px">${MAIL(14,'#68737D')} Via email · ${AGENCY}</div>`,z);
  const ev=(av,avc,name,meta,body,top,note)=>el('div','abs',`left:22px;right:22px;top:${top}px;display:flex;gap:12px;${note?'background:#FFF8E5;border:1px solid #F5D88A;border-radius:6px;padding:12px':''}`,`<span style="width:34px;height:34px;border-radius:50%;background:${avc};color:#fff;font-size:12px;font-weight:700;display:flex;align-items:center;justify-content:center;flex:none">${av}</span><div style="flex:1;min-width:0"><div style="display:flex;align-items:center;gap:8px;font-size:14px"><b style="font-weight:600">${name}</b><span style="color:#68737D;font-size:12.5px;display:flex;align-items:center;gap:5px">${meta}</span></div><div style="font-size:15px;line-height:1.45;margin-top:5px;color:#2F3941">${body}</div></div>`,cv);
  const bar=el('div','abs','left:58px;right:0;bottom:0;height:56px;border-top:1px solid #D8DCDE;background:#F8F9F9;display:flex;align-items:center;padding:0 14px;gap:10px;font-size:13.5px;color:#49545C',`<span>Close tab ▾</span><span style="margin-left:auto;border:1px solid #D8DCDE;border-radius:4px;padding:7px 12px;background:#fff">Apply macro</span><span class="zsub" style="display:flex;align-items:center;border-radius:4px;background:#03363D;color:#fff;font-weight:600;overflow:hidden"><span style="padding:9px 14px;display:flex;align-items:center;gap:8px">Submit as <span class="zsb">Open</span></span><span style="padding:9px 10px;border-left:1px solid rgba(255,255,255,.25)">▾</span></span>`,z);
  const setStatus=(key,label)=>{const c=ZB[key];z.querySelector('.zb').textContent=key;z.querySelector('.zb').style.background=c;z.querySelector('.ztd').style.background=c;z.querySelector('.zsd').style.background=c;z.querySelector('.zsn').textContent=label;z.querySelector('.zsb').textContent=label.split(' ')[0]};
  return {z,cv,ev,setStatus,st:z.querySelector('.zst'),tags:z.querySelector('.ztg'),sub:z.querySelector('.zsub')}}
const AGENT_MSG=`Hi Neha, the hotel can move booking ${BKG} to 18–20 Mar at no extra cost. Please confirm so we can update it.`;
// WhatsApp template from the business, with quick-reply buttons (styled like the supplied WhatsApp screen)
function waTpl(parent,top,time){const b=el('div','abs',`left:13px;top:${top}px;width:350px;background:#fff;border-radius:8px;border-top-left-radius:0;font-size:16px;line-height:21.5px;color:#000;filter:drop-shadow(.67px .67px .67px rgba(0,0,0,.15))`,
  `<div style="padding:8px 10px 6px"><div style="font-weight:600">Action needed on request ${TKT}</div><div style="margin-top:4px">Hi Neha 👋 The hotel can move booking ${BKG} (${HOTEL}) to 18–20 Mar at no extra cost. Please confirm.</div><div style="font-size:13px;color:rgba(0,0,0,.45);margin-top:4px">Horizon Stays Support</div><div style="font-size:12px;color:rgba(0,0,0,.4);text-align:right;line-height:15px">${time}</div></div>
   <div class="bt1" style="border-top:1px solid rgba(0,0,0,.12);height:40px;display:flex;align-items:center;justify-content:center;gap:8px;color:#0096DE;font-weight:500">${ic('<path d="M9 14L4 9l5-5"/><path d="M4 9h10.5a5.5 5.5 0 0 1 0 11H11"/>',18,'#0096DE',2)}Confirm</div>
   <div class="bt2" style="border-top:1px solid rgba(0,0,0,.12);height:40px;display:flex;align-items:center;justify-content:center;gap:8px;color:#0096DE;font-weight:500">${ic('<path d="M9 14L4 9l5-5"/><path d="M4 9h10.5a5.5 5.5 0 0 1 0 11H11"/>',18,'#0096DE',2)}Do not confirm</div>${WTAIL('in','#fff')}`,parent);return b}
const STAT=(c,s)=>`<span style="display:inline-flex;align-items:center;gap:6px;color:${c};font-weight:600;font-size:${s||16}px">`;

// ===== 0 · The problem =====
const TYPES=[['Insurance confirmation','<path d="M12 3l7 3v6c0 4.5-3 7.6-7 9-4-1.4-7-4.5-7-9V6z"/><path d="M9 12l2 2 4-4"/>',6.5],['Date changes','<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>',7.3],['New bookings','<path d="M3 18v-6a3 3 0 0 1 3-3h12a3 3 0 0 1 3 3v6M3 15h18M7 9V6h4v3"/>',8.6],['Amendments','<path d="M4 20h4l11-11-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>',9.9]];
scene(0,(r,sc)=>{el('div','stage','',null,r);sc.glow=glowBg(r,[[1350,520,1300,'rgba(229,72,77,.22)'],[300,980,1100,'rgba(214,92,60,.12)'],[1700,40,900,'rgba(229,72,77,.11)']]);
  header(r);
  sc.L=lowerThird(r,RED,'The problem',['Tickets stuck<br>waiting on customers.','Customers miss<br>the email.']);
  sc.L.lt.style.top='420px';sc.L.ts.forEach(x=>x.style.color='#1C1F1D');
  sc.st=el('div','card','left:1000px;top:160px;width:840px;height:300px;padding:34px 38px',
   `<div style="display:flex;gap:40px;align-items:center"><div style="flex:none;width:400px"><div style="font-size:118px;font-weight:800;letter-spacing:-.04em;line-height:1"><span id="n1">0</span>–<span id="n2">0</span>%</div><div style="font-size:21px;color:#3C403D;margin-top:16px;line-height:1.35">of stay-related support tickets are <b style="color:#B4690E">waiting for a customer response</b></div></div>
    <div class="grid" style="display:grid;grid-template-columns:repeat(10,26px);gap:9px">${Array.from({length:50},(_,i)=>`<i style="display:block;width:26px;height:26px;border-radius:6px;background:#ECE8E0"></i>`).join('')}</div></div>`,r);
  sc.ty=TYPES.map(([n,d],i)=>el('div','card',`left:${1000+(i%2)*430}px;top:${490+((i/2)|0)*84}px;width:410px;height:70px;padding:0 20px;display:flex;align-items:center;gap:14px;font-size:20px;font-weight:600`,`${iconBox(ic(d,24,'#B4690E',1.8),'#FDF1E2')}${n}<span style="margin-left:auto;width:10px;height:10px;border-radius:50%;background:${AMB}"></span>`,r));
  sc.em=el('div','card','left:1000px;top:680px;width:840px;height:270px;overflow:hidden',
   `<div style="display:flex;align-items:center;gap:12px;padding:18px 24px;border-bottom:1px solid #EEECE7">${iconBox(MAIL(24,'#5F6B7A'),'#EEF1F4')}<div><div style="font-size:19px;font-weight:700">Inbox</div><div style="font-size:16px;color:#8E948F">neha@skylinetravels.in</div></div><span class="pill" style="margin-left:auto;background:#FDECEC;color:${RED};font-size:16px;padding:7px 14px">1,284 unread</span></div>
    ${[['Supplier invoices · March batch','09:02',0],[`Horizon Stays Support · Re: Date change ${BKG}`,'08:15',1],['Weekly fare alerts','Yesterday',0]].map(([s,tm,h])=>`<div class="${h?'er':''}" style="display:flex;align-items:center;gap:14px;height:58px;padding:0 24px;border-bottom:1px solid #F1EFEA;font-size:18px;${h?'font-weight:700;':'color:#6F756F;'}"><span style="width:9px;height:9px;border-radius:50%;background:${BLUE};flex:none"></span><span style="flex:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">${s}</span>${h?`<span class="miss pill" style="background:${RED};color:#fff;font-size:14px;opacity:0">Not opened</span>`:''}<span style="font-size:15px;color:#8E948F;font-weight:500">${tm}</span></div>`).join('')}`,r);
},(sc,t)=>{glowUp(sc.glow,t);ltUpdate(sc.L,t,[.3,14.6],B[1]-B[0]);
  ap(sc.st,t,.6,.6,30,.96);const k=eio(p(t,1.1,1.5));$('n1').textContent=Math.round(16*k);$('n2').textContent=Math.round(20*k);
  sc.st.querySelectorAll('.grid i').forEach((c,i)=>{const on=[3,8,14,21,27,33,38,44,49].indexOf(i);const kk=on<0?0:eo(p(t,4.2+on*.12,.3));c.style.background=kk>0?`rgba(232,163,61,${kk})`:'#ECE8E0';c.style.transform=`scale(${on<0?1:lerp(1,1.12,Math.sin(Math.PI*clamp(kk)))})`});
  sc.ty.forEach((c,i)=>ap(c,t,TYPES[i][2],.5,24,.96));
  ap(sc.em,t,14.6,.6,40,.96);const er=sc.em.querySelector('.er');const m=eo(p(t,16.2,.4));er.style.background=`rgba(229,72,77,${.07*m})`;er.querySelector('.miss').style.opacity=m});

// ===== 1 · Today's process: email every 6 h, auto-close at 48 h =====
scene(1,(r,sc)=>{el('div','stage','',null,r);sc.glow=glowBg(r,[[1350,520,1200,'rgba(232,163,61,.18)'],[300,980,1100,'rgba(214,92,60,.10)']]);
  header(r);
  sc.L=lowerThird(r,'#B4690E',"Today's process",['Email every 6 hours.<br>Auto-close at 48.','B2B bookers rarely<br>check email.']);
  sc.L.lt.style.top='420px';sc.L.ts.forEach(x=>x.style.color='#1C1F1D');
  sc.tl=el('div','card','left:1000px;top:160px;width:840px;height:330px;overflow:hidden',
   `${cardHd(iconBox(ZMARK(26),'#E9F1F2'),'Zendesk follow-up cycle',`Ticket ${TKT} · Pending`)}
    <div style="position:absolute;left:60px;right:60px;top:190px;height:4px;border-radius:2px;background:#ECE8E0"></div><div class="tlf" style="position:absolute;left:60px;top:190px;height:4px;border-radius:2px;background:#B4690E;width:0"></div>
    ${Array.from({length:9},(_,i)=>{const x=60+i*90;const last=i===8;return `<div class="tn" style="position:absolute;left:${x-22}px;top:170px;width:44px;height:44px;border-radius:50%;background:${last?'#fff':'#fff'};border:2px solid ${last?'#D6D2CA':'#D6D2CA'};display:flex;align-items:center;justify-content:center">${last?ic('<path d="M6 6l12 12M18 6L6 18"/>',20,'#B3AFA6',2.4):MAIL(20,'#B3AFA6')}</div><div style="position:absolute;left:${x-30}px;top:226px;width:60px;text-align:center;font-size:15px;color:#8E948F;font-weight:600">${i*6}h</div>`}).join('')}
    <div class="cl" style="position:absolute;right:30px;top:262px;opacity:0" class="pill">${STAT(RED,17)}${ic('<circle cx="12" cy="12" r="9"/><path d="M6 6l12 12"/>',18,RED,2)}Auto-closed at 48h · unresolved</span></div>
    <div class="no" style="position:absolute;left:40px;top:262px;opacity:0;font-size:16px;color:#8E948F">8 email reminders · 0 opened</div>`,r);
  sc.ib=el('div','card','left:1000px;top:530px;width:840px;height:400px;overflow:hidden',
   `<div style="display:flex;align-items:center;gap:12px;padding:18px 24px;border-bottom:1px solid #EEECE7"><span style="width:44px;height:44px;border-radius:50%;background:#E3E6F6;color:#5560C2;font-weight:700;display:flex;align-items:center;justify-content:center;font-size:18px">NS</span><div><div style="font-size:19px;font-weight:700">${CUST} · B2B booker</div><div style="font-size:16px;color:#8E948F">${AGENCY} · lives on WhatsApp, not email</div></div><span class="pill" style="margin-left:auto;background:#FDECEC;color:${RED};font-size:16px;padding:7px 14px"><span id="unr">1,276</span>&nbsp;unread</span></div>
    ${['Reminder 3 · Your request '+TKT+' is awaiting your reply','Reminder 2 · Your request '+TKT+' is awaiting your reply','Reminder 1 · Your request '+TKT+' is awaiting your reply'].map((s,i)=>`<div class="rm" style="display:flex;align-items:center;gap:14px;height:62px;padding:0 24px;border-bottom:1px solid #F1EFEA;font-size:18px;font-weight:700"><span style="width:9px;height:9px;border-radius:50%;background:${BLUE};flex:none"></span>${MAIL(20,'#5F6B7A')}<span style="flex:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">${s}</span><span style="font-size:15px;color:#8E948F;font-weight:500">${['18h ago','24h ago','30h ago'][i]}</span></div>`).join('')}
    <div class="un" style="position:absolute;left:24px;bottom:22px;opacity:0">${STAT(RED,18)}${ic('<circle cx="12" cy="12" r="9"/><path d="M12 7v6M12 16.5v.5"/>',20,RED,2.2)}Request unanswered</span></div>
    <div class="cy" style="position:absolute;right:24px;bottom:16px;opacity:0"><span class="pill" style="background:#FDF1E2;color:#B4690E;font-size:17px;padding:9px 16px">${ic('<path d="M20 12a8 8 0 1 1-2.3-5.7M20 4v4.5h-4.5"/>',18,'#B4690E',2)} Stuck in the follow-up cycle</span></div>`,r);
},(sc,t)=>{glowUp(sc.glow,t);ltUpdate(sc.L,t,[.3,7.1],B[2]-B[1]);
  ap(sc.tl,t,.5,.6,30,.96);const pr=eio(p(t,1.8,4.3));sc.tl.querySelector('.tlf').style.width=(720*pr)+'px';
  sc.tl.querySelectorAll('.tn').forEach((n,i)=>{const on=pr*8>=i-.001&&t>1.8;const last=i===8;n.style.borderColor=on?(last?RED:'#B4690E'):'#D6D2CA';n.style.background=on&&last?'#FDECEC':'#fff';
    n.innerHTML=last?ic('<path d="M6 6l12 12M18 6L6 18"/>',20,on?RED:'#B3AFA6',2.4):MAIL(20,on?'#B4690E':'#B3AFA6');n.style.transform=`scale(${on?lerp(1.25,1,eo(p(t,1.8+4.3*(i/8),.35))):1})`});
  sc.tl.querySelector('.cl').style.opacity=eo(p(t,6.1,.4));sc.tl.querySelector('.no').style.opacity=eo(p(t,4.0,.4));
  ap(sc.ib,t,7.0,.6,40,.96);$('unr').textContent=Math.round(lerp(1276,1284,eio(p(t,7.4,2)))).toLocaleString('en-IN');
  sc.ib.querySelectorAll('.rm').forEach((x,i)=>ap(x,t,7.6+i*.35,.4,12,1));
  ap(sc.ib.querySelector('.un'),t,9.7,.4,10,1);ap(sc.ib.querySelector('.cy'),t,11.9,.45,10,1);
  const cy=sc.ib.querySelector('.cy svg');if(cy)cy.style.transform=`rotate(${t>11.9?(t-11.9)*180:0}deg)`});

// ===== Tracker steps (scenes 2–5) =====
// ===== 2 · Ticket goes Pending → WhatsApp notification =====
scene(2,(r,sc)=>{el('div','stage','',null,r);header(r);sc.tr=tracker(r);
  sc.Z=zdTicket(r,470,150,800,760);vlabel(r,870,104,'Agent view','Zendesk');
  sc.e1=sc.Z.ev('AM','#5EB0B0','Arjun M.','Public reply · Today 10:04',AGENT_MSG,86);
  sc.e2=sc.Z.ev('DT','#1FA855','DoubleTick',`Internal note · ${WAICON(13)} Today 10:10`,`WhatsApp notification sent to ${CUST} (+91 98765 43210) with Confirm / Do not confirm buttons.`,206,1);
  sc.e2.querySelector('span').innerHTML=`<img src="assets/dt_logo.svg" style="height:13px;width:${13*2000/254}px;object-fit:cover;object-position:0 0;clip-path:inset(0 85% 0 0)">`;sc.e2.querySelector('span').style.background='#fff';sc.e2.querySelector('span').style.border='1px solid #E2E5E8';
  sc.dd=el('div','abs','left:0;top:0;width:220px;background:#fff;border:1px solid #D8DCDE;border-radius:6px;overflow:hidden;font-size:14px;color:#2F3941',[['OPEN','Open'],['PENDING','Pending with customer'],['SOLVED','Solved']].map(([k,l])=>`<div class="ddi" style="display:flex;align-items:center;gap:9px;height:36px;padding:0 12px"><span style="width:10px;height:10px;border-radius:2px;background:${ZB[k]}"></span>${l}</div>`).join(''),sc.Z.z);
  sc.dd.style.left='72px';sc.dd.style.top='292px';
  sc.P=waA(r,1440,150,.8,{name:'Horizon Stays',logo:'assets/horizon.png'});vlabel(r,1639,104,'Customer view','WhatsApp');
  sc.in=el('div','abs','left:0;right:0;top:0',null,sc.P.bg);sc.tp=waTpl(sc.in,47,'10.10 AM');
  sc.nt=el('div','abs','left:14px;right:14px;top:10px;background:#fff;border-radius:18px;border:1px solid rgba(19,19,22,.14);padding:12px 14px;display:flex;gap:12px;align-items:center;font-family:Inter,sans-serif;z-index:5',`${WAICON(34)}<div style="min-width:0"><div style="font-size:15px;color:#555">WhatsApp · now</div><div style="font-size:17px;font-weight:600">Horizon Stays</div><div style="font-size:16px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">Action needed on request ${TKT}</div></div>`,sc.P.n);
  sc.br=el('div','abs','left:1282px;top:470px;width:146px;display:flex;flex-direction:column;align-items:center;gap:10px',`<div class="dtb" style="width:84px;height:84px;border-radius:22px;background:#fff;border:1px solid rgba(19,19,22,.16);display:flex;align-items:center;justify-content:center"><span style="width:52px;height:34px;overflow:hidden;display:block"><img src="assets/dt_logo.svg" style="height:34px;display:block"></span></div><div style="font-size:16px;font-weight:600;color:#3C403D;text-align:center;line-height:1.25">DoubleTick<br><span style="color:#8E948F;font-weight:500">trigger</span></div>`,r);
  sc.ln=el('div','abs','left:1270px;top:510px;width:170px;height:4px',`<div style="position:absolute;inset:0;background-image:linear-gradient(90deg,${TG} 50%,transparent 0);background-size:12px 4px;opacity:.5"></div><i class="pk" style="position:absolute;top:-4px;width:12px;height:12px;border-radius:50%;background:${TG};opacity:0"></i>`,r);sc.ln.style.zIndex=0;
},(sc,t)=>{const a2=t>8.2;setTracker(sc.tr,a2?2:1,a2?t-8.2+.9:t);if(a2){sc.tr.t.style.opacity=1;sc.tr.t.style.transform='none'}
  ap(sc.Z.z,t,.2,.7,50,.97);ap(sc.P.f,t,.6,.8,60,.96);ap(sc.br,t,1.0,.5,20,.95);sc.ln.style.opacity=eo(p(t,1.4,.5));
  ap(sc.e1,t,.9,.4,10,1);
  const ddk=t>5.0&&t<6.6;sc.dd.style.display=ddk?'block':'none';sc.dd.style.opacity=eo(p(t,5.0,.2));sc.dd.querySelectorAll('.ddi').forEach((d,i)=>d.style.background=i===1&&t>5.6?'#EDF7FF':'transparent');
  const pend=t>6.0;sc.Z.setStatus(pend?'PENDING':'OPEN',pend?'Pending with customer':'Open');
  sc.Z.st.style.outline=t>4.8&&t<7.6?`2px solid ${ZB.PENDING}`:'none';
  ap(sc.e2,t,9.6,.45,12,1);
  const pk=sc.ln.querySelector('.pk');const pp=p(t,8.4,.9);pk.style.opacity=pp>0&&pp<1?1:0;pk.style.left=(pp*158)+'px';
  sc.br.querySelector('.dtb').style.borderColor=t>8.3&&t<9.6?TG:'rgba(19,19,22,.16)';
  const nk=eio(p(t,9.0,.45))*(1-eio(p(t,10.9,.4)));sc.nt.style.opacity=nk;sc.nt.style.transform=`translateY(${(1-nk)*-40}px)`;
  ap(sc.tp,t,10.0,.5,16,.97);sc.tp.style.outline=t>11.8&&t<13.6?`2px solid rgba(0,150,222,${.5+.3*Math.sin(t*6)})`:'none';sc.tp.style.outlineOffset='3px'});

// ===== 3 · One-tap replies on WhatsApp =====
scene(3,(r,sc)=>{el('div','stage','',null,r);header(r);sc.tr=tracker(r);
  sc.P=waA(r,560,140,.86,{name:'Horizon Stays',logo:'assets/horizon.png'});vlabel(r,774,96,'Customer view','WhatsApp');
  sc.in=el('div','abs','left:0;right:0;top:0',null,sc.P.bg);sc.tp=waTpl(sc.in,47,'10.10 AM');
  sc.rp=waB(sc.in,'out',`<div style="background:rgba(0,0,0,.05);border-left:4px solid #06CF9C;border-radius:6px;padding:5px 8px;margin:-2px -4px 6px;font-size:14px;line-height:19px"><div style="color:#06CF9C;font-weight:600">Horizon Stays</div><div style="color:#555;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:220px">Action needed on request ${TKT}</div></div>Confirm`,'10.12 AM',360,{w:260});
  sc.tap=el('div','abs','left:0;top:0;width:64px;height:64px;border-radius:50%;background:rgba(0,150,222,.25);opacity:0',null,sc.in);
  sc.cd=el('div','card','left:1110px;top:150px;width:730px;height:760px;overflow:hidden',
   `${cardHd(iconBox(ic('<path d="M9 14L4 9l5-5"/><path d="M4 9h10.5a5.5 5.5 0 0 1 0 11H11"/>',24,TG,2),'#E8F6EE'),'A simple way to respond','Reply buttons inside the WhatsApp message')}
    <div style="padding:22px 28px">
     <div class="cmp" style="display:flex;align-items:center;gap:16px;height:72px;border-bottom:1px solid #F1EFEA">${iconBox(MAIL(24,'#8E948F'),'#F1EFEA')}<div style="flex:1"><div class="st1" style="font-size:20px;font-weight:600;color:#6F756F;position:relative;display:inline-block">Email: open, find the thread, type a reply<i class="strk" style="position:absolute;left:0;top:50%;height:2px;background:${RED};width:0"></i></div></div></div>
     <div class="cmp" style="display:flex;align-items:center;gap:16px;height:72px">${iconBox(WAICON(26),'#E8F6EE')}<div style="font-size:20px;font-weight:700">WhatsApp: tap one button</div><span style="margin-left:auto">${tick(26)}</span></div>
     <div style="display:flex;gap:18px;margin-top:26px">
      <div class="op op1" style="flex:1;height:170px;border-radius:16px;border:2px solid #E3DFD7;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px"><span style="width:56px;height:56px;border-radius:50%;background:#E8F6EE;display:flex;align-items:center;justify-content:center">${ic('<path d="M5 12.5l4.5 4.5L19 7.5"/>',30,TG,2.6)}</span><div style="font-size:24px;font-weight:700">Confirm</div></div>
      <div class="op op2" style="flex:1;height:170px;border-radius:16px;border:2px solid #E3DFD7;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px"><span style="width:56px;height:56px;border-radius:50%;background:#FDECEC;display:flex;align-items:center;justify-content:center">${ic('<path d="M7 7l10 10M17 7L7 17"/>',28,RED,2.6)}</span><div style="font-size:24px;font-weight:700">Do not confirm</div></div></div>
     <div class="fw" style="margin-top:30px;opacity:0;display:flex;align-items:center;gap:12px;font-size:20px;font-weight:600;color:#3C403D">${tick(26,TG)} Reply received · ticket ${TKT} moves forward</div>
    </div>`,r);
},(sc,t)=>{setTracker(sc.tr,3,t);ap(sc.P.f,t,.2,.7,60,.97);ap(sc.cd,t,.5,.6,40,.96);
  sc.cd.querySelectorAll('.cmp').forEach((c,i)=>ap(c,t,[.9,2.6][i],.45,12,1));sc.cd.querySelector('.strk').style.width=(100*eio(p(t,2.2,.5)))+'%';
  const o1=sc.cd.querySelector('.op1'),o2=sc.cd.querySelector('.op2');pop(o1,t,6.6,.45);pop(o2,t,7.4,.45);
  const sel=t>10.3;o1.style.borderColor=sel?TG:'#E3DFD7';o1.style.background=sel?'#F2FAF5':'#fff';
  const b1=sc.tp.querySelector('.bt1'),b2=sc.tp.querySelector('.bt2');b1.style.background=t>6.6&&t<8.0||t>10.0&&t<10.6?'rgba(0,150,222,.08)':'transparent';b2.style.background=t>7.4&&t<8.6?'rgba(0,150,222,.08)':'transparent';
  const tk=p(t,10.0,.6);sc.tap.style.left=(175-32)+'px';sc.tap.style.top=(47+b1.offsetTop+20-32)+'px';sc.tap.style.opacity=tk>0&&tk<1?(1-tk):0;sc.tap.style.transform=`scale(${lerp(.3,1.4,tk)})`;
  ap(sc.rp,t,10.6,.4,12,.97);ap(sc.cd.querySelector('.fw'),t,12.6,.45,12,1)});

// ===== 4 · Response synced back to Zendesk =====
scene(4,(r,sc)=>{el('div','stage','',null,r);header(r);sc.tr=tracker(r);
  sc.Z=zdTicket(r,470,150,960,760);vlabel(r,950,104,'Agent view','Zendesk');sc.Z.setStatus('PENDING','Pending with customer');
  sc.e1=sc.Z.ev('AM','#5EB0B0','Arjun M.','Public reply · Today 10:04',AGENT_MSG,86);
  sc.e2=sc.Z.ev('DT','#1FA855','DoubleTick',`Internal note · ${WAICON(13)} Today 10:10`,`WhatsApp notification sent to ${CUST}.`,206,1);
  sc.e3=sc.Z.ev('NS','#C77B12',CUST,`${WAICON(13)} via WhatsApp · Today 10:12`,`<span style="display:inline-flex;align-items:center;gap:8px;background:#E7FFD9;border-radius:6px;padding:4px 10px;font-weight:600">${ic('<path d="M9 14L4 9l5-5"/><path d="M4 9h10.5a5.5 5.5 0 0 1 0 11H11"/>',16,'#2F3941',2)}Confirm</span>`,300);
  sc.e4=sc.Z.ev('DT','#1FA855','DoubleTick',`Internal note · Today 10:12`,`Customer confirmed on WhatsApp. Status set to <b>Open</b>, tag <b>wa_confirmed</b> added.`,396,1);
  [sc.e2,sc.e4].forEach(e=>{const a=e.querySelector('span');a.innerHTML=`<span style="width:22px;height:15px;overflow:hidden;display:block"><img src="assets/dt_logo.svg" style="height:15px;display:block"></span>`;a.style.background='#fff';a.style.border='1px solid #E2E5E8'});
  sc.tg=el('span','ztag','background:#E8F6EE;color:#1F7A4D','wa_confirmed',sc.Z.tags);
  sc.oc=[['If confirmed','Ticket reopened for the agent · tag wa_confirmed',TG,'#E8F6EE','<path d="M5 12.5l4.5 4.5L19 7.5"/>'],['If declined','Ticket reopened · tag wa_declined · agent follows up',RED,'#FDECEC','<path d="M7 7l10 10M17 7L7 17"/>']].map(([a,b,c,bg,d],i)=>el('div','card',`left:1470px;top:${250+i*230}px;width:370px;height:200px;padding:26px`,`${iconBox(ic(d,24,c,2.6),bg)}<div style="font-size:23px;font-weight:700;margin-top:16px">${a}</div><div style="font-size:17px;color:#6F756F;margin-top:6px;line-height:1.4">${b}</div>`,r));
  sc.mn=el('div','abs','left:1470px;top:740px',`<span class="pill" style="background:#E8F6EE;color:${TG};font-size:18px;padding:9px 16px;border:1px solid rgba(31,168,85,.25)">${tick(20)} 0 manual updates</span>`,r);
  sc.sy=el('div','abs','left:1470px;top:180px;font-size:18px;font-weight:600;color:#3C403D;display:flex;align-items:center;gap:10px',`${WAICON(24)}<span style="color:${TG}">→</span>${ZMARK(26)} Synced automatically`,r);
},(sc,t)=>{setTracker(sc.tr,4,t);ap(sc.Z.z,t,.2,.7,50,.97);ap(sc.sy,t,1.6,.45,12,1);
  ap(sc.e3,t,1.9,.45,14,.97);sc.e3.style.background=t>1.9&&t<4.0?`rgba(37,211,102,${.08*(1-p(t,3.2,.8))})`:'transparent';
  sc.oc.forEach((c,i)=>{ap(c,t,[4.6,6.0][i],.5,30,.96);c.style.borderColor=i===0&&t>6.8?TG:'rgba(19,19,22,.16)'});
  const up=t>6.9;sc.Z.setStatus(up?'OPEN':'PENDING',up?'Open':'Pending with customer');sc.Z.st.style.outline=t>6.7&&t<8.6?`2px solid ${TG}`:'none';
  pop(sc.tg,t,7.3,.4);ap(sc.e4,t,7.8,.45,12,1);ap(sc.mn,t,11.2,.45,12,1)});

// ===== 5 · Six-hour WhatsApp reminders =====
const RMD=[['10:10 AM','Notification sent','Ticket moved to Pending',.6],['4:10 PM','Reminder 1 · 6 hours later','No reply yet',2.4],['10:10 PM','Reminder 2 · 12 hours later','Read · replying now',3.4],['10:14 PM','Customer replied: Confirm','Synced back to Zendesk',8.4]];
scene(5,(r,sc)=>{el('div','stage','',null,r);header(r);sc.tr=tracker(r);
  sc.P=waA(r,540,140,.86,{name:'Horizon Stays',logo:'assets/horizon.png'});vlabel(r,754,96,'Customer view','WhatsApp');
  sc.in=el('div','abs','left:0;right:0;top:0',null,sc.P.bg);sc.tp=waTpl(sc.in,47,'10.10 AM');
  const rem=(txt,tm,top)=>waB(sc.in,'in',`<span style="font-weight:600">Reminder</span> · ${txt}`,tm,top,{w:330});
  sc.r1=rem(`Request ${TKT} is still waiting for your confirmation.`,'4.10 PM',360);sc.r2=rem(`Please confirm the new dates for ${BKG} so we can update it.`,'10.10 PM',468);
  sc.rp=waB(sc.in,'out','Confirm','10.14 PM',578,{w:200});
  sc.cd=el('div','card','left:1090px;top:150px;width:750px;height:640px;overflow:hidden',
   `${cardHd(iconBox(ic('<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2.5M9 3h6"/>',24,TG,2),'#E8F6EE'),'If there is no reply','Automated WhatsApp reminder every 6 hours')}
    <div style="position:relative;padding:14px 30px">
     <div style="position:absolute;left:51px;top:46px;width:2px;height:330px;background:#E3DFD7"></div><div class="vf" style="position:absolute;left:51px;top:46px;width:2px;height:0;background:${G}"></div>
     ${RMD.map(([tm,a,b],i)=>`<div class="rr" style="position:relative;display:flex;align-items:center;gap:20px;height:110px"><span class="rd" style="width:44px;height:44px;border-radius:50%;background:#fff;border:2px solid #E3DFD7;display:flex;align-items:center;justify-content:center;z-index:1;flex:none">${i===3?ic('<path d="M5 12.5l4.5 4.5L19 7.5"/>',22,'#fff',3):WAICON(26)}</span><div style="flex:1"><div style="font-size:21px;font-weight:700">${a}</div><div style="font-size:17px;color:#8E948F;margin-top:3px">${b}</div></div><span style="font-size:17px;color:#6F756F;font-weight:600">${tm}</span></div>`).join('')}
    </div>
    <div class="rpl" style="position:absolute;left:30px;right:30px;bottom:24px;height:70px;border-radius:14px;background:#F7F5F1;display:flex;align-items:center;gap:14px;padding:0 20px;font-size:19px;color:#6F756F">${MAIL(24,'#B3AFA6')}<span style="position:relative">Email nudge every 6 hours<i class="strk" style="position:absolute;left:0;top:50%;height:2px;background:${RED};width:0"></i></span><span style="margin-left:auto;color:${TG};font-weight:700;display:flex;align-items:center;gap:8px">${WAICON(22)} Replaced by WhatsApp</span></div>`,r);
},(sc,t)=>{setTracker(sc.tr,5,t);ap(sc.P.f,t,.2,.7,60,.97);ap(sc.cd,t,.5,.6,40,.96);
  ap(sc.r1,t,2.5,.45,14,.97);ap(sc.r2,t,3.5,.45,14,.97);ap(sc.rp,t,8.5,.45,14,.97);
  const rows=[...sc.cd.querySelectorAll('.rr')];let last=-1;rows.forEach((x,i)=>{const on=t>RMD[i][3];if(on)last=i;x.style.opacity=on?1:.35;const d=x.querySelector('.rd');d.style.borderColor=on?(i===3?G:'#25D366'):'#E3DFD7';d.style.background=on&&i===3?G:'#fff';if(on)d.style.transform=`scale(${lerp(.6,1,back(p(t,RMD[i][3],.4)))})`});
  sc.cd.querySelector('.vf').style.height=(110*Math.max(0,last)*1+0)+'px';
  ap(sc.cd.querySelector('.rpl'),t,5.6,.45,14,1);sc.cd.querySelector('.rpl .strk').style.width=(100*eio(p(t,6.1,.5)))+'%'});

// ===== 6 · Closing =====
const PIL=[['WhatsApp automation','Notifications, reply buttons, reminders',3.6],['Zendesk integration','Responses synced back to the ticket',5.0],['Faster resolution','Fewer tickets stuck in follow-up',9.9]];
scene(6,(r,sc)=>{el('div','stage','',null,r);header(r);
  sc.h=el('div','abs','left:0;right:0;top:220px;text-align:center;font-size:60px;font-weight:800;letter-spacing:-.025em;line-height:1.12',`From pending tickets<br><span class="g">to customer confirmations.</span>`,r);
  sc.fl=el('div','abs','left:0;right:0;top:420px;display:flex;justify-content:center;align-items:center;gap:18px',['Pending ticket','WhatsApp notification','One-tap reply','Zendesk updated','6h reminders'].map((x,i)=>`<span class="fs pill" style="background:#fff;border:1px solid rgba(19,19,22,.16);font-size:18px;padding:10px 18px;color:#3C403D">${x}</span>${i<4?`<span class="fa" style="color:${TG};font-size:22px">→</span>`:''}`).join(''),r);
  sc.pl=PIL.map(([a,b],i)=>el('div','card',`left:${300+i*450}px;top:540px;width:420px;height:200px;padding:30px`,`<div style="width:54px;height:54px;border-radius:14px;background:#E8F6EE;display:flex;align-items:center;justify-content:center">${[WAICON(32),ZMARK(32,'#03363D'),ic('<path d="M13 3L5 14h6l-1 7 8-11h-6z"/>',28,TG)][i]}</div><div style="font-size:26px;font-weight:700;margin-top:20px">${a}</div><div style="font-size:18px;color:#8E948F;margin-top:6px">${b}</div>`,r));
  sc.ek=el('div','abs','inset:0;background:radial-gradient(1200px 800px at 50% 45%,#FBFAF7 0%,#F2EFE9 60%,#ECE8E0 100%)',null,r);
  sc.lg=el('div','abs','left:0;right:0;top:300px;display:flex;justify-content:center',LOGOC(76),sc.ek);
  sc.ln=['Fewer missed responses.','Faster ticket resolutions.','Seamless customer follow-ups.'].map((x,i)=>el('div','abs',`left:0;right:0;top:${470+i*84}px;text-align:center;font-size:62px;font-weight:700;letter-spacing:-.02em;color:${i==0?IG:'#1C1F1D'}`,x,sc.ek));
},(sc,t)=>{ap(sc.h,t,.2,.7,30,.97);
  sc.fl.querySelectorAll('.fs').forEach((x,i)=>pop(x,t,.6+i*.32,.4));sc.fl.querySelectorAll('.fa').forEach((x,i)=>{x.style.opacity=eo(p(t,.8+i*.32,.3))});
  sc.pl.forEach((c,i)=>ap(c,t,PIL[i][2],.55,40,.95));
  const ek=eio(p(t,11.5,.7));sc.ek.style.opacity=ek;sc.ek.style.display=ek>0?'block':'none';
  ap(sc.lg,t,11.8,.7,20,.96);sc.ln.forEach((x,i)=>ap(x,t,12.3+i*.45,.6,30,.97))});

