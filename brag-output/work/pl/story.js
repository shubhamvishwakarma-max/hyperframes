// ===== Story: DoubleTick × PL Capital — WhatsApp lead generation, nurture & virtual RM =====
const NAVY='#0000A0',PLG='#1FB15A',WAG='#1DAA61',CUST='Riya Shah',DP='assets/pl_dp.png';
const PLLOGO=h=>`<img src="assets/pl_logo.svg" style="height:${h}px;width:${h*247.2/85}px;display:block">`;
// co-branded header: DoubleTick × PL Capital
function header2(parent){return el('div','abs','left:64px;top:44px;display:flex;align-items:center;gap:22px',`${LOGOFULL(30)}<span style="font-size:26px;color:#A8A49B;font-weight:300">×</span>${PLLOGO(46)}`,parent)}
const G_={qr:'<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3h-3zM18 18h3v3h-3zM14 20h2M20 14v2"/>',
 globe:'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.5 3.8 5.5 3.8 9s-1.3 6.5-3.8 9c-2.5-2.5-3.8-5.5-3.8-9S9.5 5.5 12 3z"/>',
 store:'<path d="M4 9l1.5-5h13L20 9"/><path d="M4 9v11h16V9M4 9c0 1.7 1.3 3 3 3s3-1.3 3-3c0 1.7 1.3 3 3 3s3-1.3 3-3c0 1.7 1.3 3 3 3"/><path d="M10 20v-5h4v5"/>',
 walk:'<circle cx="13" cy="4.5" r="2"/><path d="M9 21l3-7 3 3v4M7 12l3-4 4 1 3 4M12 14l-1-4"/>',
 card:'<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M7 10h6M7 13h4"/><circle cx="17" cy="11.5" r="1.6"/>',
 sheet:'<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M4 9h16M4 15h16M10 3v18"/>',
 link:'<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
 ad:'<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 15l2.5-6L12 15M7.8 13h3.4M15 9v6M15 9h1.5a3 3 0 0 1 0 6H15"/>',
 sync:'<path d="M4 12a8 8 0 0 1 13.7-5.6L20 9"/><path d="M20 4v5h-5"/><path d="M20 12a8 8 0 0 1-13.7 5.6L4 15"/><path d="M4 20v-5h5"/>',
 cal:'<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>',
 doc:'<path d="M6 3h8l5 5v13H6z"/><path d="M14 3v5h5M9 13h6M9 17h6"/>',
 shield:'<path d="M12 3l8 3v6c0 4.5-3.4 8.2-8 9-4.6-.8-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 user:'<circle cx="12" cy="8" r="3.5"/><path d="M5 20c0-3.9 3.1-6.5 7-6.5s7 2.6 7 6.5"/>',
 handoff:'<circle cx="7" cy="7" r="3"/><circle cx="17" cy="7" r="3"/><path d="M2 20c0-3 2.2-5 5-5s5 2 5 5M12 20c0-3 2.2-5 5-5s5 2 5 5"/>',
 zzz:'<path d="M4 4h6l-6 7h6M13 10h7l-7 9h7"/>',
 chart:'<path d="M4 20V4M4 20h16"/><path d="M8 16v-4M12 16V8M16 16v-6"/>',
 bell:'<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4z"/><path d="M10 21h4"/>',
 brief:'<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 12h18"/>'};
const QR=(s,seed=3)=>{let d='';const N=21,c=s/N;const fz=(x,y)=>(x<8&&y<8)||(x>12&&y<8)||(x<8&&y>12);
  for(let y=0;y<N;y++)for(let x=0;x<N;x++){if(fz(x,y))continue;if(hash(x*31+y*17+seed)>.52)d+=`M${x*c} ${y*c}h${c}v${c}h-${c}z`}
  const f=(x,y)=>`<rect x="${x*c+c/2}" y="${y*c+c/2}" width="${6*c}" height="${6*c}" fill="none" stroke="#111" stroke-width="${c}"/><rect x="${x*c+2*c}" y="${y*c+2*c}" width="${3*c}" height="${3*c}" fill="#111"/>`;
  return `<svg width="${s}" height="${s}" viewBox="0 0 ${s} ${s}" style="display:block;flex:none"><path d="${d}" fill="#111"/>${f(0,0)}${f(14,0)}${f(0,14)}</svg>`};
// chat flow inside a waA screen: items appear at their time, stack top-down with an even gap and scroll up when the screen fills
function flow(items,t,top=46,H=748,gap=10){let y=top;const L=items.map(m=>{const on=m.until==null||t<m.until;const k=on?eo5(p(t,m.a,.45)):0;const h=m.e.offsetHeight+gap;const tp=y;y+=h*k;return{m,k,tp}});
  const sc=Math.max(0,y-H);L.forEach(({m,k,tp})=>{m.e.style.top='0px';m.e.style.opacity=k;m.e.style.transform=`translateY(${tp-sc+(1-k)*14}px)`;m.e.style.display=k>0?'block':'none'})}
const AIHD=`<div style="display:flex;align-items:center;gap:7px;font-size:13px;font-weight:600;color:${NAVY};margin-bottom:4px">${GAV(18)}Virtual RM · AI agent</div>`;
const DOCB=(name,meta)=>`<div style="display:flex;align-items:center;gap:10px;background:#F5F6F6;border-radius:6px;padding:9px 10px;margin:-2px -4px 6px"><span style="width:34px;height:40px;border-radius:4px;background:#E5484D;color:#fff;font-size:10px;font-weight:800;display:flex;align-items:flex-end;justify-content:center;padding-bottom:5px;flex:none">PDF</span><div style="min-width:0"><div style="font-size:14.5px;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">${name}</div><div style="font-size:12px;color:#667781;margin-top:2px">${meta}</div></div></div>`;
const IMGH=(a,b,bg=`linear-gradient(135deg,${NAVY},#3B3BD6)`)=>`<div style="height:132px;margin:-4px -6px 8px;border-radius:6px;background:${bg};color:#fff;padding:16px 16px;position:relative;overflow:hidden"><div style="font-size:12px;letter-spacing:.12em;opacity:.75;font-weight:600">PL CAPITAL RESEARCH</div><div style="font-size:21px;font-weight:700;margin-top:8px;line-height:1.2">${a}</div><div style="font-size:13px;opacity:.8;margin-top:6px">${b}</div><svg width="150" height="60" viewBox="0 0 150 60" style="position:absolute;right:10px;bottom:10px;opacity:.55"><path d="M0 50L20 42L38 46L58 30L78 34L98 18L120 22L150 6" fill="none" stroke="${PLG}" stroke-width="3"/></svg></div>`;
const stepRow=(ico,a,b,cls='rw')=>`<div class="${cls}" style="display:flex;align-items:center;gap:16px;padding:0 26px;height:92px;border-bottom:1px solid #F1EFEA"><span class="ib" style="width:46px;height:46px;border-radius:12px;background:#EEF1EF;display:flex;align-items:center;justify-content:center;flex:none">${ic(ico,24,'#8E948F')}</span><div style="flex:1;min-width:0"><div style="font-size:21px;font-weight:700">${a}</div><div style="font-size:16.5px;color:#8E948F;margin-top:3px">${b}</div></div><span class="ok" style="opacity:0">${tick(30,TG)}</span></div>`;
function lightRow(r,t,a){const k=eo(p(t,a,.45));r.style.opacity=.32+.68*k;const ib=r.querySelector('.ib');if(ib){ib.style.background=k>.5?'#E3F1EC':'#EEF1EF';ib.querySelector('svg').setAttribute('stroke',k>.5?TG:'#8E948F')}const ok=r.querySelector('.ok');if(ok){ok.style.opacity=eo(p(t,a+.15,.35));ok.style.transform=`scale(${lerp(.5,1,back(p(t,a+.15,.4)))})`}}
const chip=(txt,on)=>`<span style="display:inline-flex;align-items:center;gap:6px;height:36px;padding:0 14px;border-radius:18px;border:1.5px solid ${on?WAG:'#D1D7DB'};background:${on?'#E7F8EE':'#fff'};font-size:15px;color:${on?'#0B6B3A':'#3B4A54'};font-weight:${on?600:500}">${on?ic('<path d="M5 12.5l4.5 4.5L19 7.5"/>',14,WAG,3):''}${txt}</span>`;

// ===== 0 · Today: leads arrive from everywhere, then get lost =====
const SRC=[['Events','Head-office events & kiosks',G_.store,2.9],['Website','Lead form → Zoho → call centre',G_.globe,3.7],['Franchisees','60–70% of the business',G_.handoff,4.5],['Field','Feet-on-street teams',G_.walk,5.6]];
scene(0,(r,sc)=>{el('div','stage','',null,r);sc.glow=glowBg(r,[[1350,560,1300,'rgba(229,72,77,.18)'],[300,980,1100,'rgba(214,92,60,.10)'],[1700,40,900,'rgba(232,163,61,.12)']]);
  header2(r);
  sc.L=lowerThird(r,RED,'Today',['Leads come from<br>everywhere.','Most land on cards<br>and Excel sheets.','30–40% of new<br>accounts never trade.']);
  sc.L.lt.style.top='420px';sc.L.ts.forEach(x=>{x.style.color='#1C1F1D';x.style.fontSize='66px'});
  sc.src=SRC.map(([a,b,d],i)=>el('div','card',`left:${1000+i*212}px;top:150px;width:198px;height:178px;padding:20px 18px`,`${iconBox(ic(d,24,NAVY,1.8),'#ECECFA')}<div style="font-size:21px;font-weight:700;margin-top:16px">${a}</div><div style="font-size:15px;color:#8E948F;margin-top:4px;line-height:1.3">${b}</div>`,r));
  sc.vc=el('div','abs','left:1010px;top:384px;width:360px;height:206px;background:#FFFDF6;border:1px solid rgba(19,19,22,.16);border-radius:10px;padding:24px 26px;transform-origin:50% 50%',
   `<div style="font-size:23px;font-weight:700;font-family:Georgia,serif">Riya Shah</div><div style="font-size:15px;color:#6F756F;margin-top:4px">Investor Meet · Ahmedabad</div><div style="margin-top:22px;font-size:16px;color:#3C403D;line-height:1.6">+91 98250 4•••• <br><span style="font-family:'Comic Sans MS',cursive;color:#2F55C9;font-size:17px">interested in PMS?? call back</span></div>`,r);
  sc.xl=el('div','card','left:1420px;top:380px;width:420px;height:220px;overflow:hidden;border-radius:10px',
   `<div style="height:38px;background:#1D6F42;color:#fff;font-size:15px;font-weight:600;display:flex;align-items:center;gap:8px;padding:0 14px">${ic(G_.sheet,18,'#fff')}event_leads_final_v3.xlsx</div>
    <div style="display:grid;grid-template-columns:40px 1.3fr 1.3fr 1fr;font-size:14px">${['','Name','Phone','Interest','1','Riya Shah','98250 4…','PMS?','2','Amit P.','—','Broking','3','K. Desai','99099 …','?','4','','',''].map((c,i)=>`<div style="height:36px;border-right:1px solid #E4E4E4;border-bottom:1px solid #E4E4E4;padding:0 8px;display:flex;align-items:center;${i<4?'background:#F3F3F3;font-weight:600;color:#555':''}${i%4==0?';color:#999;justify-content:center;background:#F3F3F3':''}">${c}</div>`).join('')}</div>`,r);
  sc.ho=el('div','abs','left:1000px;top:626px;width:840px;display:flex;align-items:center;gap:12px',`<span class="pill" style="background:#fff;color:${RED};border:1px solid rgba(229,72,77,.35);font-size:16px;padding:8px 16px">${I.alert(18,RED)} Manual hand-offs</span><span class="pill" style="background:#fff;color:${RED};border:1px solid rgba(229,72,77,.35);font-size:16px;padding:8px 16px">No real-time follow-up</span><span class="pill" style="background:#fff;color:${RED};border:1px solid rgba(229,72,77,.35);font-size:16px;padding:8px 16px">Leads leak between teams</span>`,r);
  sc.st=el('div','card','left:1000px;top:700px;width:840px;height:200px;padding:26px 32px;display:flex;align-items:center;gap:34px',
   `<div style="font-size:92px;font-weight:800;letter-spacing:-.04em;color:${RED};font-variant-numeric:tabular-nums;width:300px;white-space:nowrap"><span id="pct">0</span>%</div><div style="flex:1"><div style="font-size:24px;font-weight:700;line-height:1.3">of newly opened accounts<br>never place a trade</div><div style="display:flex;gap:8px;margin-top:18px">${Array.from({length:10},(_,i)=>`<i class="ac" style="display:block;width:38px;height:12px;border-radius:6px;background:#D6D2CA"></i>`).join('')}</div></div>`,r);
},(sc,t)=>{glowUp(sc.glow,t);ltUpdate(sc.L,t,[.3,6.4,11.1],B[1]-B[0]);
  sc.src.forEach((c,i)=>ap(c,t,SRC[i][3],.55,30,.96));
  const kv=ap(sc.vc,t,7.5,.6,30,.94);sc.vc.style.transform+=` rotate(${lerp(-9,-4,eo5(kv))}deg)`;ap(sc.xl,t,8.5,.6,30,.96);ap(sc.ho,t,9.8,.5,14,1);
  [...sc.ho.children].forEach((c,i)=>{c.style.opacity=eo(p(t,9.8+i*.35,.4))});
  ap(sc.st,t,11.2,.6,30,.96);const v=Math.round(lerp(0,40,eio(p(t,11.5,1.4))));$('pct').textContent=v<30?v:'30–'+v;
  sc.st.querySelectorAll('.ac').forEach((a,i)=>{const k=p(t,11.9+i*.09,.3);a.style.background=i<6?(k>0?TG:'#D6D2CA'):(k>0?RED:'#D6D2CA')})});

// ===== 1 · Every lead source onto WhatsApp =====
const ENT=[['Event QR codes','Investor Meet · Ahmedabad kiosk',3.6,'qr'],['Website WhatsApp button','On every product page',4.9,'web'],['Click-to-WhatsApp ads','Free 72-hour messaging window',6.1,'ad'],['Campaign links','LinkedIn · newspaper QR · broadcasts',7.6,'link']];
const ENTV={qr:QR(92,5),
 web:`<div style="width:120px;height:86px;border-radius:8px;border:1px solid #DADADA;overflow:hidden;background:#fff"><div style="height:18px;background:#F1F1F1;font-size:9px;color:#888;display:flex;align-items:center;padding-left:8px">plindia.com</div><div style="padding:8px"><div style="height:6px;width:70px;border-radius:3px;background:#E3E3EE"></div><div style="height:6px;width:50px;border-radius:3px;background:#E3E3EE;margin-top:5px"></div><div style="margin-top:10px;height:22px;border-radius:11px;background:${WAG};color:#fff;font-size:9.5px;font-weight:700;display:flex;align-items:center;justify-content:center;gap:4px">${WAICON(11)}Chat on WhatsApp</div></div></div>`,
 ad:`<div style="width:120px;height:86px;border-radius:8px;border:1px solid #DADADA;overflow:hidden;background:#fff"><div style="height:52px;background:linear-gradient(135deg,${NAVY},#3B3BD6);color:#fff;font-size:12px;font-weight:700;padding:8px">PL Capital<br><span style="font-weight:500;opacity:.8;font-size:10px">PMS · Sponsored</span></div><div style="height:34px;display:flex;align-items:center;justify-content:center;gap:5px;font-size:10.5px;font-weight:700;color:${WAG}">${WAICON(12)}Send message</div></div>`,
 link:`<div style="width:120px;height:86px;display:flex;align-items:center;justify-content:center;gap:10px"><span style="width:44px;height:44px;border-radius:9px;background:#0A66C2;color:#fff;font-weight:800;font-size:22px;display:flex;align-items:center;justify-content:center;font-family:Arial">in</span><span style="width:44px;height:44px;border-radius:9px;background:#EEF1EF;display:flex;align-items:center;justify-content:center">${ic(G_.doc,24,'#3C403D')}</span></div>`};
const PX1=1360,PY1=150,PS1=.84;
scene(1,(r,sc)=>{el('div','stage','',null,r);header2(r);sc.tr=tracker(r);
  sc.P=waA(r,PX1,PY1,PS1,{name:'PL Capital',logo:DP});sc.vl=vlabel(r,PX1+497*PS1/2,104,'Customer view','WhatsApp');
  sc.svg=el('div','abs','left:0;top:0;width:1920px;height:1080px;pointer-events:none',`<svg width="1920" height="1080">${ENT.map((e,i)=>`<path id="ep${i}" d="M1170 ${255+i*146} C1260 ${255+i*146} 1270 520 ${PX1+8} 520" fill="none" stroke="${TG}" stroke-width="2.5" stroke-dasharray="6 7" opacity="0"/>`).join('')}</svg>`,r);
  sc.dots=ENT.map(()=>el('div','abs',`left:0;top:0;width:14px;height:14px;border-radius:50%;background:${TG};border:3px solid #fff;opacity:0`,null,r));
  sc.ti=ENT.map(([a,b,,k],i)=>el('div','card',`left:540px;top:${190+i*146}px;width:630px;height:130px;padding:0 22px;display:flex;align-items:center;gap:22px`,`<div style="width:120px;display:flex;justify-content:center;flex:none">${ENTV[k]}</div><div><div style="font-size:22px;font-weight:700">${a}</div><div style="font-size:16.5px;color:#8E948F;margin-top:4px">${b}</div></div>`,r));
  const n=sc.P.bg;sc.c=[
   {e:waB(n,'out','Hi PL Capital! I\'m at the Investor Meet 👋','11:02 am',0,{w:330}),a:2.5},
   {e:waB(n,'in',`Welcome to PL Capital 🙏 Thanks for visiting us at the Investor Meet. Let's get you to the right team.${BTN('Fill a quick form',G_.doc)}${BTN('Not your main number? Switch')}`,'11:02 am',0,{w:340}),a:4.2}];
  sc.toast=el('div','card',`left:540px;top:784px;width:630px;height:108px;padding:0 24px;display:flex;align-items:center;gap:16px`,`${iconBox(ic(G_.user,24,TG,1.9),'#E3F1EC')}<div style="flex:1"><div style="font-size:20px;font-weight:700">Soft lead created in Zoho</div><div style="font-size:16px;color:#8E948F;margin-top:3px">Source: Event QR · Campaign: Investor Meet</div></div><span class="pill" style="background:#E3F1EC;color:${TG};font-size:15px;padding:7px 14px">${ic(G_.sync,15,TG,2.2)} Synced</span>`,r);
},(sc,t)=>{setTracker(sc.tr,1,t);ap(sc.P.f,t,.2,.7,60,.97);ap(sc.vl,t,.3,.5,10,1);
  sc.ti.forEach((c,i)=>{ap(c,t,ENT[i][2],.5,24,.96);const k=p(t,ENT[i][2]+.3,.9);const path=$('ep'+i);path.setAttribute('opacity',(eo(p(t,ENT[i][2]+.2,.3))*.8).toFixed(2));
    const d=sc.dots[i];if(k>0&&k<1){const L=path.getTotalLength(),pt=path.getPointAtLength(L*eio(k));d.style.opacity=1;d.style.transform=`translate(${pt.x-7}px,${pt.y-7}px)`}else d.style.opacity=0});
  flow(sc.c,t);ap(sc.toast,t,8.4,.55,20,.96)});

// ===== 2 · Quick WhatsApp form (WhatsApp Flow) =====
const INT=[['Broking',3.4],['PMS',3.9],['Wealth'],['NBFC'],['INSTI'],['Become a partner']];
const LANG=[['English'],['Hindi'],['ગુજરાતી',4.7]];
const typed=(s,t,a,d)=>s.slice(0,Math.floor(s.length*clamp((t-a)/d)));
scene(2,(r,sc)=>{el('div','stage','',null,r);header2(r);sc.tr=tracker(r);
  sc.P=waA(r,560,140,.86,{name:'PL Capital',logo:DP});sc.vl=vlabel(r,560+497*.86/2,96,'Customer view','WhatsApp Flow');
  const n=sc.P.n,bg=sc.P.bg;
  sc.c=[{e:waB(bg,'in',`Welcome, Riya 🙏 Tell us what you're interested in, it takes 30 seconds.${BTN('Fill a quick form',G_.doc)}`,'11:03 am',0,{w:340}),a:.3},
        {e:waB(bg,'out','✅ Form submitted','11:04 am',0,{w:240}),a:8.0},
        {e:waB(bg,'in','Thanks Riya! Our Broking and PMS teams will reach out shortly.','11:04 am',0,{w:340}),a:8.6}];
  sc.dim=el('div','abs','left:3px;top:3px;width:491px;height:932px;border-radius:24px;background:rgba(0,0,0,.4);opacity:0',null,n);
  const sh=el('div','abs','left:3px;top:150px;width:491px;height:785px;background:#fff;border-radius:20px 20px 24px 24px;overflow:hidden;font-size:16px;color:#111B21',null,n);sc.sh=sh;
  el('div','abs','left:0;right:0;top:0;height:62px;border-bottom:1px solid #E9EDEF;display:flex;align-items:center;justify-content:center;font-size:18px;font-weight:600',`<span style="position:absolute;left:20px">${ic('<path d="M6 6l12 12M18 6L6 18"/>',22,'#54656F',2)}</span>PL Capital<span style="position:absolute;right:20px">${I.kebab(22,'#54656F')}</span>`,sh);
  const lab=s=>`<div style="font-size:14px;font-weight:600;color:#54656F;margin:18px 0 8px">${s}</div>`;
  sc.p1=el('div','abs','left:22px;right:22px;top:66px',`<div style="font-size:22px;font-weight:700;margin-top:6px">Quick form</div><div style="font-size:14px;color:#667781;margin-top:3px">Step 1 of 2</div>
    ${lab('Full name')}<div style="height:46px;border:1.5px solid #D1D7DB;border-radius:8px;display:flex;align-items:center;padding:0 14px"><span id="fnm"></span></div>
    ${lab('Email (optional)')}<div style="height:46px;border:1.5px solid #D1D7DB;border-radius:8px;display:flex;align-items:center;padding:0 14px"><span id="fem"></span></div>
    ${lab('I\'m interested in')}<div id="fint" style="display:flex;flex-wrap:wrap;gap:8px"></div>
    ${lab('Preferred language')}<div id="flang" style="display:flex;flex-wrap:wrap;gap:8px"></div>`,sh);
  sc.p2=el('div','abs','left:22px;right:22px;top:66px;opacity:0',`<div style="font-size:22px;font-weight:700;margin-top:6px">A few quick questions</div><div style="font-size:14px;color:#667781;margin-top:3px">Step 2 of 2</div>
    ${lab('Broking · How often do you trade?')}<div id="q1" style="display:flex;flex-direction:column;gap:8px"></div>
    ${lab('PMS · Investable amount')}<div id="q2" style="display:flex;flex-direction:column;gap:8px"></div>`,sh);
  sc.btn=el('div','abs',`left:22px;right:22px;bottom:22px;height:50px;border-radius:25px;background:${WAG};color:#fff;font-weight:600;font-size:17px;display:flex;align-items:center;justify-content:center`,'Continue',sh);
  // lead record on the right
  sc.rec=el('div','card','left:1110px;top:150px;width:730px;height:640px;overflow:hidden',
   `${cardHd(iconBox(ic(G_.user,24,NAVY,1.8),'#ECECFA'),'Lead record','Riya Shah · +91 98250 4••••',`<span class="pill" style="margin-left:auto;background:#F3F1EC;color:#6F756F;font-size:14px;padding:6px 12px">Zoho CRM</span>`)}
    <div style="display:flex;gap:10px;padding:20px 26px 6px">${['Soft lead','Lead','Qualified'].map((s,i)=>`<span class="stg" style="flex:1;height:44px;border-radius:22px;display:flex;align-items:center;justify-content:center;font-size:17px;font-weight:700;background:#F3F1EC;color:#A8A49B">${s}</span>`).join('')}</div>
    <div style="padding:6px 26px">${[['Name','Riya Shah',2.9],['Email','riya.shah@gmail.com',3.3],['Interests','Broking · PMS',4.0],['Language','Gujarati',4.8],['Broking','Trades weekly',6.5],['PMS','Investable ₹50L – 1Cr',7.1]].map(([a,b])=>`<div class="fr" style="display:flex;align-items:center;height:62px;border-bottom:1px solid #F1EFEA;font-size:19px"><span style="width:150px;color:#8E948F">${a}</span><span class="fv" style="font-weight:600">${b}</span><span class="ok" style="margin-left:auto;opacity:0">${tick(24,TG)}</span></div>`).join('')}</div>`,r);
  sc.q=el('div','abs',`left:1110px;top:812px;width:730px;display:flex;gap:10px`,`<span class="pill" style="background:${TG};color:#fff;font-size:17px;padding:10px 18px">${ic('<path d="M5 12.5l4.5 4.5L19 7.5"/>',16,'#fff',3)} Qualified for Broking</span><span class="pill" style="background:${TG};color:#fff;font-size:17px;padding:10px 18px">${ic('<path d="M5 12.5l4.5 4.5L19 7.5"/>',16,'#fff',3)} Qualified for PMS</span>`,r);
},(sc,t)=>{setTracker(sc.tr,2,t);ap(sc.P.f,t,.15,.7,60,.97);ap(sc.vl,t,.2,.5,10,1);ap(sc.rec,t,.5,.6,40,.96);
  flow(sc.c,t);
  const up=eo5(p(t,1.9,.6)),down=eio(p(t,7.6,.45));const k=up*(1-down);sc.sh.style.transform=`translateY(${(1-k)*800}px)`;sc.dim.style.opacity=k;
  $('fnm').textContent=typed('Riya Shah',t,2.6,.5);$('fem').textContent=typed('riya.shah@gmail.com',t,3.0,.6);
  $('fint').innerHTML=INT.map(([s,a])=>chip(s,a!=null&&t>a)).join('');$('flang').innerHTML=LANG.map(([s,a])=>chip(s,a!=null&&t>a)).join('');
  const pg2=t>5.5;sc.p1.style.opacity=1-eo(p(t,5.5,.3));sc.p2.style.opacity=eo(p(t,5.6,.3));sc.p1.style.transform=`translateX(${-eo(p(t,5.5,.4))*40}px)`;sc.p2.style.transform=`translateX(${(1-eo(p(t,5.6,.4)))*40}px)`;
  const rad=(s,on)=>`<div style="height:46px;border:1.5px solid ${on?WAG:'#D1D7DB'};border-radius:8px;display:flex;align-items:center;gap:12px;padding:0 14px;background:${on?'#F2FBF6':'#fff'}"><span style="width:20px;height:20px;border-radius:50%;border:2px solid ${on?WAG:'#8696A0'};display:flex;align-items:center;justify-content:center">${on?`<i style="display:block;width:10px;height:10px;border-radius:50%;background:${WAG}"></i>`:''}</span>${s}</div>`;
  $('q1').innerHTML=['Daily','Weekly','Occasionally'].map((s,i)=>rad(s,i==1&&t>6.3)).join('');$('q2').innerHTML=['Under ₹50L','₹50L – 1Cr','Above ₹1Cr'].map((s,i)=>rad(s,i==1&&t>6.9)).join('');
  sc.btn.textContent=pg2?'Submit':'Continue';const press=(t>5.2&&t<5.45)||(t>7.3&&t<7.55);sc.btn.style.transform=`scale(${press?.96:1})`;sc.btn.style.background=press?'#168A4E':WAG;
  const stg=t<5.4?0:t<8.1?1:2;sc.rec.querySelectorAll('.stg').forEach((s,i)=>{const on=i===stg,done=i<stg;s.style.background=on?TG:done?'#E3F1EC':'#F3F1EC';s.style.color=on?'#fff':done?TG:'#A8A49B'});
  const FT=[2.9,3.3,4.0,4.8,6.5,7.1];sc.rec.querySelectorAll('.fr').forEach((f,i)=>{const kk=eo(p(t,FT[i],.4));f.querySelector('.fv').style.opacity=kk;f.querySelector('.ok').style.opacity=eo(p(t,FT[i]+.2,.3))});
  [...sc.q.children].forEach((c,i)=>pop(c,t,8.2+i*.3,.5))});

// ===== 3 · Routed to the right team, two-way Zoho sync =====
const DEST=[['Broking','Zoho CRM',1,1.1],['PMS','AMC team CRM',1,1.5],['Wealth','Wealth CRM',0],['NBFC','Google Sheet',0],['INSTI','Email to desk',0]];
const STG=['Soft lead','Lead','Qualified','Appointment','Customer'];
scene(3,(r,sc)=>{el('div','stage','',null,r);header2(r);sc.tr=tracker(r);
  sc.lead=el('div','card','left:560px;top:260px;width:400px;height:270px;padding:26px 28px',`<div style="display:flex;align-items:center;gap:14px"><span style="width:58px;height:58px;border-radius:50%;background:#ECECFA;color:${NAVY};font-weight:800;font-size:21px;display:flex;align-items:center;justify-content:center">RS</span><div><div style="font-size:23px;font-weight:700">Riya Shah</div><div style="font-size:16px;color:#8E948F;margin-top:2px">Investor Meet · Gujarati</div></div></div>
    <div style="margin-top:22px;font-size:14px;font-weight:700;letter-spacing:.12em;color:#8E948F">INTERESTS</div><div style="display:flex;gap:10px;margin-top:10px"><span class="pill" style="background:#ECECFA;color:${NAVY};font-size:17px;padding:8px 16px">Broking</span><span class="pill" style="background:#ECECFA;color:${NAVY};font-size:17px;padding:8px 16px">PMS</span></div>
    <div style="margin-top:20px"><span class="pill" style="background:#E3F1EC;color:${TG};font-size:15px;padding:6px 12px">${ic('<path d="M5 12.5l4.5 4.5L19 7.5"/>',14,TG,3)} Qualified</span></div>`,r);
  sc.svg=el('div','abs','left:0;top:0;width:1920px;height:1080px',`<svg width="1920" height="1080">${DEST.map((d,i)=>`<path id="rp${i}" d="M960 395 C1080 395 1100 ${193+i*104} 1230 ${193+i*104}" fill="none" stroke="${d[2]?TG:'#CFCBC2'}" stroke-width="${d[2]?3:2}" ${d[2]?'':'stroke-dasharray="5 7"'}/>`).join('')}</svg>`,r);
  sc.dots=[0,1].map(()=>el('div','abs',`left:0;top:0;width:16px;height:16px;border-radius:50%;background:${TG};border:3px solid #fff;opacity:0`,null,r));
  sc.d=DEST.map(([a,b,on],i)=>el('div','card',`left:1230px;top:${150+i*104}px;width:610px;height:88px;padding:0 22px;display:flex;align-items:center;gap:16px`,`${iconBox(ic(on&&i==0?G_.sync:on?G_.brief:i==3?G_.sheet:i==4?MAILP:G_.brief,22,on?TG:'#A8A49B',1.8),on?'#E3F1EC':'#F3F1EC')}<div><div style="font-size:20px;font-weight:700;color:${on?'#1C1F1D':'#A8A49B'}">${a} team</div><div style="font-size:15.5px;color:#8E948F;margin-top:2px">${b}</div></div><span class="ok" style="margin-left:auto;opacity:0">${on?`<span class="pill" style="background:#E3F1EC;color:${TG};font-size:15px;padding:6px 12px">Record created</span>`:''}</span>`,r));
  sc.sync=el('div','card','left:560px;top:704px;width:1280px;height:200px;padding:22px 34px',
   `<div style="display:flex;align-items:center;gap:12px;font-size:20px;font-weight:700"><span id="syi" style="display:flex">${ic(G_.sync,24,TG,2)}</span>Two-way Zoho sync<span style="font-size:16px;font-weight:500;color:#8E948F;margin-left:6px">updated at every stage, read back from Zoho</span><span class="pill" style="margin-left:auto;background:#F3F1EC;color:#6F756F;font-size:14px;padding:6px 12px">Mobile number = unique key</span></div>
    <div style="position:relative;height:110px;margin-top:6px"><div style="position:absolute;left:40px;right:40px;top:38px;height:4px;border-radius:2px;background:#E6E2DA"></div><div id="syf" style="position:absolute;left:40px;top:38px;height:4px;border-radius:2px;background:${TG};width:0"></div>
    ${STG.map((s,i)=>`<div class="sn" style="position:absolute;left:${40+i*(1212-80)/4}px;top:24px;transform:translateX(-50%);text-align:center;width:180px"><span class="sd" style="display:block;margin:0 auto;width:32px;height:32px;border-radius:50%;background:#fff;border:3px solid #D6D2CA"></span><div style="font-size:17px;font-weight:600;margin-top:10px;color:#A8A49B">${s}</div></div>`).join('')}</div>`,r);
},(sc,t)=>{setTracker(sc.tr,3,t);ap(sc.lead,t,.2,.6,30,.96);
  DEST.forEach((d,i)=>{const c=sc.d[i];ap(c,t,.5+i*.12,.45,16,.97);if(!d[2]){c.style.opacity=Math.min(+c.style.opacity,.55);return}
    const path=$('rp'+i);const L=path.getTotalLength();path.style.strokeDasharray=L;path.style.strokeDashoffset=L*(1-eio(p(t,d[3],.7)));
    const k=p(t,d[3]+.1,.8),dt=sc.dots[i];if(k>0&&k<1){const pt=path.getPointAtLength(L*eio(k));dt.style.opacity=1;dt.style.transform=`translate(${pt.x-8}px,${pt.y-8}px)`}else dt.style.opacity=0;
    const ok=c.querySelector('.ok');ok.style.opacity=eo(p(t,d[3]+.85,.3));c.style.borderColor=t>d[3]+.85?'rgba(0,122,90,.45)':''});
  DEST.forEach((d,i)=>{if(!d[2])$('rp'+i).style.opacity=eo(p(t,.6,.6))*.8});
  ap(sc.sync,t,2.5,.6,30,.96);const fk=eio(p(t,3.1,2.4));$('syf').style.width=(fk*(1212-80))+'px';$('syi').style.transform=`rotate(${t*90}deg)`;
  sc.sync.querySelectorAll('.sn').forEach((s,i)=>{const on=fk>=i/4-.001&&t>3.0;const d=s.querySelector('.sd');d.style.background=on?TG:'#fff';d.style.borderColor=on?TG:'#D6D2CA';s.lastElementChild.style.color=on?'#1C1F1D':'#A8A49B'})});
const MAILP='<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M3.5 6.5l8.5 6.5 8.5-6.5"/>';

// ===== 4 · PMS campaign journey =====
const PMSR=[[G_.user,'Qualify','Investable amount: ₹50L – 1Cr',2.0],[G_.doc,'Brochure shared','PMS brochure · PDF',3.9],[G_.cal,'Expert call booked','Thu, 19 Dec · 11:00 am',6.2]];
scene(4,(r,sc)=>{el('div','stage','',null,r);header2(r);sc.tr=tracker(r);
  sc.P=waA(r,560,140,.86,{name:'PL Capital',logo:DP});sc.vl=vlabel(r,560+497*.86/2,96,'Customer view','Click-to-WhatsApp ad');
  const n=sc.P.bg;
  sc.c=[{e:waB(n,'out',`<div style="background:#D6F0C4;border-radius:6px;overflow:hidden;margin:-4px -6px 7px;display:flex"><div style="width:72px;background:linear-gradient(135deg,${NAVY},#3B3BD6);color:#fff;font-weight:800;font-size:15px;display:flex;align-items:center;justify-content:center">PMS</div><div style="padding:7px 9px;font-size:13.5px;line-height:18px"><b>Portfolio Management Services</b><br><span style="color:#55695A">Ad · plindia.com</span></div></div>I'd like to know more about PMS`,'11:20 am',0,{w:340}),a:.5},
   {e:waB(n,'in',`Great choice, Riya! 👋 What's your investable amount?${BTN('Choose amount','<path d="M4 6h16M4 12h16M4 18h16"/>')}`,'11:20 am',0,{w:330}),a:1.5},
   {e:waB(n,'out','₹50L – 1Cr','11:21 am',0,{w:200}),a:2.3},
   {e:waB(n,'in',`${DOCB('PL_Capital_PMS_Brochure.pdf','8 pages · PDF · 2 MB')}Here's our PMS brochure 📘`,'11:21 am',0,{w:330}),a:3.6},
   {e:waB(n,'in',`Would you like to speak with a PMS expert?${BTN('Book a call',G_.cal)}${BTN('Not yet')}`,'11:21 am',0,{w:330}),a:4.6},
   {e:waB(n,'out','Book a call · Thu, 19 Dec, 11:00 am','11:22 am',0,{w:300}),a:5.6},
   {e:waB(n,'in','✅ Booked! A PMS expert will call you on Thu, 19 Dec at 11:00 am.','11:22 am',0,{w:330}),a:6.6}];
  sc.card=el('div','card','left:1110px;top:150px;width:730px;height:372px;overflow:hidden',`${cardHd(iconBox(ic(G_.brief,24,NAVY,1.8),'#ECECFA'),'PMS campaign journey','Interest known from the campaign')}${PMSR.map(([d,a,b])=>stepRow(d,a,b)).join('')}`,r);
  sc.crm=el('div','card','left:1110px;top:546px;width:730px;height:150px;padding:22px 26px',`<div style="display:flex;align-items:center;gap:14px">${iconBox(ic(G_.sync,22,TG,1.9),'#E3F1EC')}<div><div style="font-size:20px;font-weight:700">Appointment pushed to CRM</div><div style="font-size:16px;color:#8E948F;margin-top:2px">Riya Shah · PMS desk · Thu 19 Dec, 11:00 am</div></div></div><div style="display:flex;gap:10px;margin-top:16px"><span class="pill" style="background:#E3F1EC;color:${TG};font-size:15px;padding:7px 14px">Stage: Appointment</span><span class="pill" style="background:#ECECFA;color:${NAVY};font-size:15px;padding:7px 14px">Expert call triggered</span></div>`,r);
  sc.note=el('div','abs','left:1110px;top:724px;font-size:19px;color:#6F756F;display:flex;align-items:center;gap:10px',`${ic('<path d="M4 12a8 8 0 0 1 13.7-5.6L20 9"/><path d="M20 4v5h-5"/>',22,TG,2)}Same journey, reused for every product`,r);
},(sc,t)=>{setTracker(sc.tr,4,t);ap(sc.P.f,t,.15,.7,60,.97);ap(sc.vl,t,.2,.5,10,1);ap(sc.card,t,.4,.6,40,.96);
  flow(sc.c,t);sc.card.querySelectorAll('.rw').forEach((x,i)=>lightRow(x,t,PMSR[i][3]));ap(sc.crm,t,7.0,.55,24,.96);ap(sc.note,t,8.0,.5,12,1)});

// ===== 5 · Nurture by interest and language =====
const NUR=[['Day 1','Retail broking report','Broking',1.7],['Day 3','Sector view: Banking & IT','Broking',2.4],['Day 7','Weekly market outlook · ગુજરાતી','Broking',4.6],['Day 10','Ready to talk? Book a call','Re-offer',5.6]];
const PX5=1360;
scene(5,(r,sc)=>{el('div','stage','',null,r);header2(r);sc.tr=tracker(r);
  sc.P=waA(r,PX5,150,.84,{name:'PL Capital',logo:DP});sc.vl=vlabel(r,PX5+497*.84/2,104,'Customer view','WhatsApp');
  const n=sc.P.bg;
  sc.c=[{e:waB(n,'in',`${IMGH('Retail broking report','December · 6 min read')}Hi Riya, here's this month's retail broking report 📈`,'9:00 am',0,{w:340}),a:1.9},
   {e:waB(n,'in',`${IMGH('સાપ્તાહિક બજાર અહેવાલ','આ અઠવાડિયાના મુખ્ય મુદ્દા')}નમસ્તે રિયા! 🙏 આ અઠવાડિયાનો બજાર અહેવાલ તમારા માટે તૈયાર છે.${BTN('અહેવાલ જુઓ',G_.doc)}`,'9:00 am',0,{w:340}),a:4.8},
   {e:waB(n,'in',`Ready to talk to an expert?${BTN('Book a call',G_.cal)}`,'10:30 am',0,{w:300}),a:6.0}];
  sc.card=el('div','card','left:540px;top:150px;width:760px;height:620px;overflow:hidden',
   `${cardHd(iconBox(ic(G_.bell,24,NAVY,1.8),'#ECECFA'),'Nurture series','For leads not ready to book yet')}
    <div style="display:flex;align-items:center;gap:10px;padding:18px 26px 8px"><span style="font-size:16px;color:#8E948F;margin-right:6px">Language</span><span id="lg" style="display:flex;gap:8px"></span></div>
    <div style="padding:4px 26px 0">${NUR.map(([d,a,b])=>`<div class="nr" style="display:flex;align-items:center;gap:16px;height:94px;border-bottom:1px solid #F1EFEA"><span style="width:76px;font-size:15px;font-weight:700;color:#8E948F;letter-spacing:.04em">${d.toUpperCase()}</span><div style="flex:1"><div style="font-size:20px;font-weight:700">${a}</div><div style="margin-top:6px"><span class="pill" style="background:${b=='Re-offer'?'#E3F1EC':'#ECECFA'};color:${b=='Re-offer'?TG:NAVY};font-size:14px">${b=='Re-offer'?'Appointment re-offered':'Matched to: '+b}</span></div></div><span class="ok" style="opacity:0">${tick(28,TG)}</span></div>`).join('')}</div>`,r);
  sc.ft=el('div','abs','left:540px;top:796px;width:760px;display:flex;gap:10px',['Only relevant content','Capped frequency','Opt-out anytime'].map(s=>`<span class="pill" style="background:#fff;border:1px solid rgba(19,19,22,.14);color:#3C403D;font-size:16px;padding:9px 16px">${s}</span>`).join(''),r);
},(sc,t)=>{setTracker(sc.tr,4,t);ap(sc.P.f,t,.15,.7,60,.97);ap(sc.vl,t,.2,.5,10,1);ap(sc.card,t,.3,.6,40,.96);
  const gu=t>4.6;$('lg').innerHTML=[['English',!gu],['Hindi',0],['ગુજરાતી',gu]].map(([s,on])=>chip(s,on)).join('');
  sc.card.querySelectorAll('.nr').forEach((x,i)=>{ap(x,t,NUR[i][3],.45,12,1);x.querySelector('.ok').style.opacity=eo(p(t,NUR[i][3]+.3,.3))});
  flow(sc.c,t);[...sc.ft.children].forEach((c,i)=>ap(c,t,6.8+i*.3,.45,12,1))});

// ===== 6 · Virtual RM (AI agent) =====
const VRM=[[G_.zzz,'Reactivates dormant accounts','New accounts that never traded, lapsed traders',3.0],[G_.bell,'Answers service & market questions','Knowledge base + PL research library',4.8],[G_.shield,'Stays within compliance','Guardrails on investment advice',6.8],[G_.handoff,'Hands over to a human RM','With the full conversation and form data',7.8]];
scene(6,(r,sc)=>{el('div','stage','',null,r);header2(r);sc.tr=tracker(r);
  sc.P=waA(r,560,140,.86,{name:'PL Capital',logo:DP});sc.vl=vlabel(r,560+497*.86/2,96,'Customer view','WhatsApp');
  const n=sc.P.bg;
  sc.c=[{e:waB(n,'in',`${AIHD}Hi Riya 👋 Your PL Capital account is ready, but you haven't placed a trade yet. Want a quick walkthrough?${BTN('Show me how')}`,'10:05 am',0,{w:340}),a:2.8},
   {e:waB(n,'out','How do I check my available margin?','10:07 am',0,{w:300}),a:4.4},
   {e:waB(n,'in',`${AIHD}Open the PL app → Funds. Your available margin is shown at the top.`,'10:07 am',0,{w:330}),a:5.0},
   {e:waB(n,'out','Should I buy IT stocks now?','10:08 am',0,{w:300}),a:5.8},
   {e:waB(n,'in',`${AIHD}I can't give personal investment advice. Here's our latest IT sector view 📄${DOCB('IT_Sector_View_Dec.pdf','PL Capital Research · 4 pages').replace('margin:-2px -4px 6px','margin:8px -4px 2px')}`,'10:08 am',0,{w:340}),a:6.6},
   {e:waB(n,'in',`${AIHD}I'll connect you with your RM, Karan Mehta. He can see our full chat.`,'10:08 am',0,{w:330}),a:7.9},
   {e:waB(n,'in',`<div style="font-size:13px;font-weight:600;color:#C77B12;margin-bottom:3px">Karan Mehta · Relationship Manager</div>Hi Riya, Karan here. Happy to help you plan your first trade.`,'10:09 am',0,{w:330}),a:9.3}];
  sc.card=el('div','card','left:1110px;top:150px;width:730px;height:464px;overflow:hidden',`${cardHd(GAV(44),'Virtual RM · AI agent','On a PL Capital number, with its own persona')}${VRM.map(([d,a,b])=>stepRow(d,a,b)).join('')}`,r);
  sc.rm=el('div','card','left:1110px;top:640px;width:730px;height:170px;padding:22px 26px',`<div style="font-size:14px;font-weight:700;letter-spacing:.12em;color:#8E948F">RM INBOX · KARAN MEHTA</div><div style="display:flex;align-items:center;gap:14px;margin-top:14px"><span style="width:50px;height:50px;border-radius:50%;background:#ECECFA;color:${NAVY};font-weight:800;font-size:18px;display:flex;align-items:center;justify-content:center">RS</span><div style="flex:1"><div style="font-size:20px;font-weight:700">Riya Shah <span style="font-weight:500;color:#8E948F;font-size:16px">· Broking · Qualified</span></div><div style="font-size:16px;color:#6F756F;margin-top:3px">Context: margin query, interested in IT sector</div></div><span class="pill" style="background:#E3F1EC;color:${TG};font-size:15px;padding:7px 14px">Handed over</span></div>`,r);
},(sc,t)=>{setTracker(sc.tr,5,t);ap(sc.P.f,t,.15,.7,60,.97);ap(sc.vl,t,.2,.5,10,1);ap(sc.card,t,.4,.6,40,.96);
  flow(sc.c,t);sc.card.querySelectorAll('.rw').forEach((x,i)=>lightRow(x,t,VRM[i][3]));ap(sc.rm,t,9.0,.55,24,.96)});

// ===== 7 · Channel partners + funnel reporting =====
const PTN=[['Chose "Become a partner"','From the master event journey',.5],['Shared PAN & documents','Uploaded on WhatsApp',1.0],['Signed partner agreement','Nudged at the drop-off point',2.2],['Onboarded','Separate partner bot for engagement',2.8]];
const FUN=[['Soft leads',12480],['Leads',7310],['Qualified',3940],['Appointments',1620],['Customers',840]];
const BRK={src:[['Event QR',38],['Website',24],['CTWA ads',27],['Links',11]],cmp:[['Investor Meet',31],['PMS Q4',26],['LinkedIn',18],['Newspaper',25]],biz:[['Broking',54],['PMS',21],['Wealth',15],['INSTI',10]]};
scene(7,(r,sc)=>{el('div','stage','',null,r);header2(r);
  sc.pc=el('div','card','left:80px;top:170px;width:700px;height:720px;overflow:hidden',`${cardHd(iconBox(ic(G_.handoff,24,NAVY,1.8),'#ECECFA'),'Channel partner onboarding','Franchisees and remisiers, on WhatsApp')}${PTN.map(([a,b])=>stepRow(G_.user,a,b)).join('')}
    <div id="nudge" class="abs" style="left:26px;right:26px;top:520px;height:68px;border-radius:12px;background:#FDF4E6;border:1px solid rgba(232,163,61,.4);display:flex;align-items:center;gap:12px;padding:0 18px;font-size:17px;color:#8A5A10">${ic(G_.bell,22,'#C98A1E',1.9)}Reminder sent: "Just one step left, sign your agreement"</div>`,r);
  sc.fc=el('div','card','left:820px;top:170px;width:1020px;height:720px;overflow:hidden',`${cardHd(iconBox(ic(G_.chart,24,TG,1.9),'#E3F1EC'),'Funnel reporting','Last 30 days · sample data',`<span id="flt" style="margin-left:auto;display:flex;gap:8px"></span>`)}
    <div style="padding:22px 30px 0">${FUN.map(([a,v],i)=>`<div style="display:flex;align-items:center;height:66px"><span style="width:170px;font-size:19px;font-weight:600">${a}</span><div style="flex:1;height:40px;position:relative"><div class="fb" style="position:absolute;left:0;top:0;height:40px;border-radius:8px;background:${i==4?TG:`rgba(0,122,90,${.75-i*.13})`};width:0"></div></div><span class="fv" style="width:110px;text-align:right;font-size:21px;font-weight:700;font-variant-numeric:tabular-nums">0</span></div>`).join('')}</div>
    <div id="brk" style="display:flex;gap:14px;padding:22px 30px 0"></div>`,r);
},(sc,t)=>{ap(sc.pc,t,.2,.6,40,.96);ap(sc.fc,t,2.9,.6,40,.96);
  sc.pc.querySelectorAll('.rw').forEach((x,i)=>{lightRow(x,t,PTN[i][2]);if(i==2){const ib=x.querySelector('.ib');if(t>1.5&&t<2.2){ib.style.background='#FDF4E6';ib.querySelector('svg').setAttribute('stroke','#C98A1E');x.style.opacity=1}}});
  const nk=p(t,1.5,.4)*(1-p(t,2.4,.4));$('nudge').style.opacity=eo(nk);$('nudge').style.transform=`translateY(${(1-eo(nk))*12}px)`;
  const mode=t<5.0?'src':t<5.7?'cmp':'biz';$('flt').innerHTML=[['src','By source'],['cmp','By campaign'],['biz','By business']].map(([k,s])=>`<span class="pill" style="font-size:15px;padding:7px 14px;${k===mode&&t>3.9?`background:${TG};color:#fff`:'background:#F3F1EC;color:#6F756F'}">${s}</span>`).join('');
  const fb=sc.fc.querySelectorAll('.fb'),fv=sc.fc.querySelectorAll('.fv');FUN.forEach(([a,v],i)=>{const k=eio(p(t,3.2+i*.15,1.0));fb[i].style.width=(v/12480*100*k)+'%';fv[i].textContent=Math.round(v*k).toLocaleString('en-IN')});
  const bk=eo(p(t,4.0,.4));$('brk').innerHTML=BRK[mode].map(([a,v])=>`<div style="flex:1;height:104px;border-radius:14px;background:#F7F5F0;padding:16px 18px;opacity:${bk}"><div style="font-size:16px;color:#6F756F">${a}</div><div style="font-size:30px;font-weight:800;margin-top:6px">${v}%</div></div>`).join('')});

// ===== 8 · How we start + close =====
const APP=[['01','Pick 4–5 priority use cases','With your team',1.2],['02','Review them as mockups','Refine the journeys together',3.5],['03','Run a pilot','On the chosen use cases',5.9],['04','Expand','More businesses and journeys',6.9]];
scene(8,(r,sc)=>{el('div','stage','',null,r);sc.a=el('div','abs','inset:0',null,r);header2(sc.a);
  sc.h=el('div','abs','left:0;right:0;top:250px;text-align:center',`<div class="lbl" style="color:${TG};font-size:19px">How we start</div><div style="font-size:64px;font-weight:800;letter-spacing:-.03em;margin-top:16px">Start focused. <span class="g">Then expand.</span></div>`,sc.a);
  sc.ln=el('div','abs',`left:240px;top:557px;height:3px;width:0;background:${TG};border-radius:2px`,null,sc.a);
  sc.st=APP.map(([n,a,b],i)=>el('div','card',`left:${140+i*420}px;top:480px;width:380px;height:240px;padding:30px 30px`,`<div style="width:56px;height:56px;border-radius:50%;background:${TG};color:#fff;font-weight:800;font-size:20px;display:flex;align-items:center;justify-content:center">${n}</div><div style="font-size:25px;font-weight:700;margin-top:24px;line-height:1.25">${a}</div><div style="font-size:18px;color:#8E948F;margin-top:8px">${b}</div>`,sc.a));
  sc.e=el('div','abs','inset:0',null,r);
  sc.lk=el('div','abs','left:0;right:0;top:330px;display:flex;justify-content:center;align-items:center;gap:34px',`${LOGOC(64)}<span style="font-size:48px;color:#A8A49B;font-weight:300">×</span>${PLLOGO(96)}`,sc.e);
  sc.tg=el('div','abs','left:0;right:0;top:500px;text-align:center;font-size:64px;font-weight:800;letter-spacing:-.03em;line-height:1.15',`Every lead <span class="w1">answered</span>, <span class="w2">routed</span><br>and <span class="w3">tracked</span>, on WhatsApp.`,sc.e);
  sc.cta=el('div','abs','left:0;right:0;top:700px;text-align:center;font-size:26px;color:#6F756F',`Lead generation, nurture and a virtual RM · <span style="color:${TG};font-weight:700">doubletick.io</span>`,sc.e);
},(sc,t)=>{const out=eio(p(t,7.6,.5));sc.a.style.opacity=1-out;sc.a.style.transform=`scale(${1-out*.03})`;ap(sc.h,t,.3,.6,24,.98);
  sc.st.forEach((c,i)=>{ap(c,t,APP[i][3],.5,30,.96);c.firstElementChild.style.transform=`scale(${lerp(.6,1,back(p(t,APP[i][3]+.1,.5)))})`});sc.ln.style.width=(1260*eio(p(t,1.2,6.2)))+'px';
  sc.e.style.opacity=eo(p(t,7.9,.5));ap(sc.lk,t,7.9,.7,20,.96);ap(sc.tg,t,8.3,.7,30,.98);
  [['w1',8.3],['w2',9.1],['w3',9.6]].forEach(([c,a])=>{const k=eo(p(t,a,.35));const e=sc.tg.querySelector('.'+c);e.style.color=k>.5?TG:'#1C1F1D'});
  ap(sc.cta,t,11.0,.6,14,1)});
