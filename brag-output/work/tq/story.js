// ===== Story: AI-powered travel quotations for Thailand & Vietnam =====
const CUST='Rahul Mehta',BRAND='Wanderlane Holidays',DP='assets/wander_dp.png',QID='Q-27104',ZTK='#61842';
const glowBg=(r,cols)=>cols.map(([x,y,d,c])=>el('div','abs',`left:${x-d/2}px;top:${y-d/2}px;width:${d}px;height:${d}px;border-radius:50%;background:radial-gradient(circle,${c} 0%,transparent 68%)`,null,r));
const glowUp=(g,t)=>g.forEach((e,i)=>{e.style.transform=`translate(${Math.sin(t*.35+i*2.1)*60}px,${Math.cos(t*.3+i*1.3)*40}px) scale(${1+.08*Math.sin(t*.5+i)})`});
const tick=(s=22,c=G)=>`<span style="width:${s}px;height:${s}px;border-radius:50%;background:${c};display:inline-flex;align-items:center;justify-content:center;flex:none">${ic('<path d="M5 12.5l4.5 4.5L19 7.5"/>',s*.62,'#fff',3)}</span>`;
const cardHd=(icon,title,sub,right='')=>`<div style="display:flex;align-items:center;gap:12px;padding:20px 24px 16px;border-bottom:1px solid #EEECE7">${icon}<div><div style="font-size:19px;font-weight:700">${title}</div>${sub?`<div style="font-size:16px;color:#8E948F;margin-top:2px">${sub}</div>`:''}</div>${right}</div>`;
const MAIL=(s,c='#5F6B7A',w=1.8)=>ic('<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M3.5 6.5l8.5 6.5 8.5-6.5"/>',s,c,w);
const ZMARK=(s,c='#03363D')=>`<svg width="${s}" height="${(s*153.37/202.36).toFixed(1)}" viewBox="80.34 0 202.36 153.37" style="flex:none" fill="${c}"><path d="M173.82 40.5v112.86H80.34L173.82 40.5zm0-40.5a46.74 46.74 0 1 1-93.48 0h93.48zm15.4 153.37a46.74 46.74 0 0 1 93.48 0h-93.48zm0-40.5V0h93.5l-93.5 112.86z"/></svg>`;
const iconBox=(html,bg)=>`<span style="width:44px;height:44px;border-radius:11px;background:${bg};display:flex;align-items:center;justify-content:center;flex:none">${html}</span>`;
const vlabel=(parent,cx,top,a,b)=>el('div','abs',`left:${cx}px;top:${top}px;transform:translateX(-50%);font-size:20px;font-weight:600;color:#1C1F1D;white-space:nowrap`,`${a} <span style="color:#8E948F;font-weight:500">· ${b}</span>`,parent);
const STAT=(c,s)=>`<span style="display:inline-flex;align-items:center;gap:6px;color:${c};font-weight:600;font-size:${s||16}px">`;
const DTM=s=>`<span style="width:${s*1.55}px;height:${s}px;overflow:hidden;display:block;flex:none"><img src="assets/dt_logo.svg" style="height:${s}px;display:block"></span>`;
const thumb=(src,w,h,r=10)=>`<img src="assets/${src}" style="width:${w}px;height:${h}px;object-fit:cover;border-radius:${r}px;display:block;flex:none">`;
const inr=n=>'₹'+Math.round(n).toLocaleString('en-IN');
const P_={hotel:'<path d="M3 21V8l9-5 9 5v13"/><path d="M9 21v-5h6v5M8 10h.01M12 10h.01M16 10h.01M8 13h.01M16 13h.01"/>',cal:'<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>',users:'<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.4 2.7-5.6 6-5.6s6 2.2 6 5.6"/><circle cx="17" cy="9" r="2.4"/><path d="M16 14.6c2.8.2 5 2 5 5"/>',pin:'<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',phone:'<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',sheet:'<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M4 9h16M4 15h16M10 3v18"/>',tag:'<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="7.5" r="1.5"/>',route:'<circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.5 6H15a3.5 3.5 0 0 1 0 7H9a3.5 3.5 0 0 0 0 7h6.5"/>',rule:'<path d="M4 6h10M4 12h16M4 18h7"/><circle cx="17" cy="6" r="2.5"/><circle cx="14" cy="18" r="2.5"/>'};
// stack chat bubbles top-down with an even gap (only the ones already on screen)
function stack(list,top,gap=16){let y=top;list.forEach(b=>{b.style.top=y+'px';y+=b.offsetHeight+gap})}
const BTN=(txt,ico)=>`<div style="border-top:1px solid rgba(0,0,0,.12);height:40px;display:flex;align-items:center;justify-content:center;gap:8px;color:#0096DE;font-weight:500">${ic(ico||'<path d="M9 14L4 9l5-5"/><path d="M4 9h10.5a5.5 5.5 0 0 1 0 11H11"/>',18,'#0096DE',2)}${txt}</div>`;
const C1=`Hi! Planning a family holiday to Thailand 🇹🇭 2 nights in Bangkok, then 2 nights in Pattaya. 2 adults + 1 child (8 yrs). 4-star hotels, please.`;
const A1=`Sounds wonderful, Rahul! Let me put your itinerary together ✈️`;
const A2=`Just one more detail: which dates would you like to travel? 🗓️`;
const C2=`12 to 16 January`;

// ===== 0 · The challenge: planning multi-destination trips =====
const DEST=[['bangkok.jpg','Bangkok','Thailand',.5],['pattaya.jpg','Pattaya','Thailand',.85],['halong.jpg','Ha Long Bay','Vietnam',1.2]];
const NEEDS=[['Hotel preferences',P_.hotel,4.1],['Travel dates',P_.cal,5.2],['Group size',P_.users,6.1],['Destination requirements',P_.pin,7.1]];
const MANUAL=[['Coordinate details over calls and email',P_.phone,11.0],['Check supplier pricing one by one',P_.hotel,12.6],['Calculate totals by hand',P_.sheet,14.1]];
scene(0,(r,sc)=>{el('div','stage','',null,r);sc.glow=glowBg(r,[[1350,520,1300,'rgba(229,72,77,.2)'],[300,980,1100,'rgba(214,92,60,.11)'],[1700,40,900,'rgba(232,163,61,.12)']]);
  header(r);
  sc.L=lowerThird(r,RED,'The challenge',['Multi-destination trips<br>have many details.','Quotations are<br>built by hand.']);
  sc.L.lt.style.top='420px';sc.L.ts.forEach(x=>x.style.color='#1C1F1D');
  sc.ph=DEST.map(([src,a,b],i)=>el('div','card',`left:${1000+i*286}px;top:150px;width:268px;height:270px;overflow:hidden`,`${thumb(src,268,196,0)}<div style="padding:13px 18px"><div style="font-size:20px;font-weight:700">${a}</div><div style="font-size:16px;color:#8E948F;margin-top:2px">${b}</div></div>`,r));
  sc.nd=NEEDS.map(([n,d],i)=>el('div','card',`left:${1000+(i%2)*430}px;top:${450+((i/2)|0)*84}px;width:410px;height:70px;padding:0 20px;display:flex;align-items:center;gap:14px;font-size:20px;font-weight:600`,`${iconBox(ic(d,24,'#B4690E',1.8),'#FDF1E2')}${n}<span style="margin-left:auto;width:10px;height:10px;border-radius:50%;background:${AMB}"></span>`,r));
  sc.mc=el('div','card','left:1000px;top:640px;width:840px;height:270px;overflow:hidden',
   `${cardHd(iconBox(ic(P_.sheet,24,'#5F6B7A'),'#EEF1F4'),'Preparing a quotation today','Every step done manually',`<span class="pill" style="margin-left:auto;background:#FDECEC;color:${RED};font-size:16px;padding:7px 14px">${ic('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',16,RED,2)} Time-consuming</span>`)}
    ${MANUAL.map(([s,d])=>`<div class="mr" style="display:flex;align-items:center;gap:14px;height:62px;padding:0 24px;border-bottom:1px solid #F1EFEA;font-size:19px;font-weight:600">${ic(d,22,'#8E948F')}<span style="flex:1">${s}</span><span class="pill" style="background:#F1EFEA;color:#6F756F;font-size:14px">Manual</span></div>`).join('')}`,r);
},(sc,t)=>{glowUp(sc.glow,t);ltUpdate(sc.L,t,[.3,8.7],B[1]-B[0]);
  sc.ph.forEach((c,i)=>{ap(c,t,DEST[i][3],.6,30,.96);c.querySelector('img').style.transform=`scale(${1.08-.06*eo(p(t,DEST[i][3],8))})`});
  sc.nd.forEach((c,i)=>ap(c,t,NEEDS[i][2],.5,24,.96));
  ap(sc.mc,t,8.7,.6,40,.96);sc.mc.querySelectorAll('.mr').forEach((x,i)=>{ap(x,t,MANUAL[i][2],.45,12,1);x.style.background=t>MANUAL[i][2]&&t<MANUAL[i][2]+1.4?'rgba(229,72,77,.05)':'transparent'})});

// ===== 1 · Share travel requirements on WhatsApp =====
const AGT=[['Customers share plans in their own words',2.0],['A complete quotation, automatically',4.7],['Just like chatting with a travel consultant',12.2]];
scene(1,(r,sc)=>{el('div','stage','',null,r);header(r);sc.tr=tracker(r);
  sc.P=waA(r,560,140,.86,{name:BRAND,logo:DP});vlabel(r,774,96,'Customer view','WhatsApp');
  sc.in=el('div','abs','left:0;right:0;top:0',null,sc.P.bg);
  sc.c1=waB(sc.in,'out',C1,'11.02 AM',47,{w:330});sc.ty=waB(sc.in,'in',`<span class="dots" style="display:inline-flex;gap:5px;padding:4px 2px">${[0,1,2].map(()=>'<i style="display:block;width:8px;height:8px;border-radius:50%;background:#8696A0"></i>').join('')}</span>`,'',0,{w:80});sc.ty.lastElementChild.previousElementSibling.remove();
  sc.a1=waB(sc.in,'in',A1,'11.02 AM',0,{w:330});
  sc.cd=el('div','card','left:1110px;top:250px;width:730px;height:420px;overflow:hidden',
   `${cardHd(GAV(44),'DoubleTick AI Agent',`On ${BRAND}' WhatsApp number`)}
    <div style="padding:16px 28px">${AGT.map(([s])=>`<div class="ag" style="display:flex;align-items:center;gap:16px;height:72px;border-bottom:1px solid #F1EFEA;font-size:21px;font-weight:600">${tick(28,TG)}${s}</div>`).join('')}
     <div class="nf" style="margin-top:26px;display:flex;align-items:center;gap:12px;font-size:18px;color:#6F756F">${ic('<path d="M4 6h16M4 12h10M4 18h6"/>',22,'#8E948F')}No forms · no calls · a natural conversation</div></div>`,r);
},(sc,t)=>{setTracker(sc.tr,1,t);ap(sc.P.f,t,.2,.7,60,.97);ap(sc.cd,t,.6,.6,40,.96);
  ap(sc.c1,t,1.7,.45,14,.97);const ty=t>3.4&&t<6.5;sc.ty.style.display=ty?'block':'none';sc.ty.querySelectorAll('.dots i').forEach((d,i)=>d.style.opacity=.35+.65*Math.pow(.5+.5*Math.sin(t*7-i*1.1),2));
  stack([sc.c1,ty?sc.ty:sc.a1],47);sc.ty.style.opacity=eo(p(t,3.4,.3));ap(sc.a1,t,6.6,.45,14,.97);
  sc.cd.querySelectorAll('.ag').forEach((x,i)=>ap(x,t,AGT[i][1],.45,12,1));ap(sc.cd.querySelector('.nf'),t,10.9,.45,12,1)});

// ===== 2 · AI understands every requirement, asks for what is missing =====
const REQ=[['Destination 1','Bangkok · 2 nights','bangkok.jpg',1.8],['Destination 2','Pattaya · 2 nights','pattaya.jpg',3.7],['Hotel category','4-star',null,4.6],['Travellers','2 adults · 1 child (8 yrs)',null,6.6],['Travel dates','12–16 Jan 2027',null,8.2]];
scene(2,(r,sc)=>{el('div','stage','',null,r);header(r);sc.tr=tracker(r);
  sc.P=waA(r,560,140,.86,{name:BRAND,logo:DP});vlabel(r,774,96,'Customer view','WhatsApp');
  sc.in=el('div','abs','left:0;right:0;top:0',null,sc.P.bg);
  sc.c1=waB(sc.in,'out',C1,'11.02 AM',47,{w:330});sc.a1=waB(sc.in,'in',A1,'11.02 AM',0,{w:330});
  sc.a2=waB(sc.in,'in',A2,'11.03 AM',0,{w:330});sc.c2=waB(sc.in,'out',C2,'11.04 AM',0,{w:250});
  sc.cd=el('div','card','left:1110px;top:170px;width:730px;height:640px;overflow:hidden',
   `${cardHd(GAV(44),'Trip requirements','Captured by the AI Agent from the chat',`<span class="cnt pill" style="margin-left:auto;background:#F1EFEA;color:#6F756F;font-size:16px;padding:7px 14px"><span><span class="cn">0</span>/5 captured</span></span>`)}
    <div style="padding:8px 28px">${REQ.map(([a,b,img],i)=>`<div class="rq" style="display:flex;align-items:center;gap:16px;height:88px;border-bottom:1px solid #F1EFEA">${img?thumb(img,64,48,8):iconBox(ic([P_.hotel,P_.users,P_.cal][i-2],24,TG,1.8),'#E8F6EE')}<div style="flex:1"><div style="font-size:16px;color:#8E948F">${a}</div><div class="rv" style="font-size:21px;font-weight:700;margin-top:2px">${b}</div></div><span class="rs">${tick(26,TG)}</span></div>`).join('')}
    <div class="dn" style="margin-top:22px;display:flex;align-items:center;gap:12px;font-size:20px;font-weight:600;color:#3C403D;opacity:0">${tick(26,TG)} Itinerary complete · ready to price</div></div>`,r);
},(sc,t)=>{setTracker(sc.tr,2,t);ap(sc.P.f,t,.2,.7,60,.97);ap(sc.cd,t,.5,.6,40,.96);
  const vis=[sc.c1,sc.a1];if(t>11.6)vis.push(sc.a2);if(t>13.8)vis.push(sc.c2);[sc.a2,sc.c2].forEach(b=>b.style.display=vis.includes(b)?'block':'none');stack(vis,47);
  ap(sc.a2,t,11.6,.45,14,.97);ap(sc.c2,t,13.8,.45,14,.97);
  const rows=[...sc.cd.querySelectorAll('.rq')];let n=0;
  rows.forEach((x,i)=>{const miss=i===4&&t<14.4;const on=t>REQ[i][3];ap(x,t,REQ[i][3],.45,12,1);const v=x.querySelector('.rv'),s=x.querySelector('.rs');
    if(i===4){v.innerHTML=miss?`<span style="color:${RED}">Missing</span>`:REQ[4][1];s.innerHTML=miss?`<span class="pill" style="background:#FDECEC;color:${RED};font-size:14px">Ask customer</span>`:tick(26,TG);x.style.background=miss&&t>10.9?`rgba(229,72,77,${.05+.03*Math.sin(t*5)})`:(t>14.4&&t<15.6?'rgba(31,168,85,.06)':'transparent')}
    if(on&&!miss)n++;s.style.opacity=on?1:0;if(!miss)s.style.transform=`scale(${lerp(.4,1,back(p(t,i===4?14.4:REQ[i][3]+.2,.4)))})`});
  sc.cd.querySelector('.cn').textContent=n;const full=n===5;const cnt=sc.cd.querySelector('.cnt');cnt.style.background=full?'#E8F6EE':'#F1EFEA';cnt.style.color=full?TG:'#6F756F';
  ap(sc.cd.querySelector('.dn'),t,15.0,.45,12,1)});

// ===== 3 · Supplier pricing and quotation building =====
const SUP=[['sup_hotel.png','Hotel supplier','Bangkok · 4-star · 2 nights',18400,2.9],['sup_hotel.png','Hotel supplier','Pattaya · 4-star · 2 nights',15600,3.4],['sup_transfer.png','Transfer supplier','Airport + Bangkok → Pattaya',6200,3.9],['sup_tour.png','Tour supplier','City tour · Coral Island trip',9800,4.4]];
scene(3,(r,sc)=>{el('div','stage','',null,r);header(r);sc.tr=tracker(r);
  sc.hd=el('div','abs','left:520px;top:150px;font-size:20px;font-weight:600;color:#3C403D;display:flex;align-items:center;gap:10px',`${ic(P_.route,22,TG,2)} Component-level pricing from suppliers`,r);
  sc.sp=SUP.map(([img,a,b],i)=>el('div','card',`left:520px;top:${200+i*150}px;width:560px;height:128px;padding:0 24px;display:flex;align-items:center;gap:18px`,`<img src="assets/${img}" style="width:64px;height:64px;border-radius:14px;flex:none"><div style="flex:1"><div style="font-size:16px;color:#8E948F">${a}</div><div style="font-size:20px;font-weight:700;margin-top:3px">${b}</div></div><div class="pr" style="font-size:24px;font-weight:700;font-variant-numeric:tabular-nums">₹0</div>`,r));
  sc.ar=SUP.map((_,i)=>el('div','abs',`left:1080px;top:${262+i*150}px;width:100px;height:4px`,`<div style="position:absolute;inset:0;background-image:linear-gradient(90deg,${TG} 50%,transparent 0);background-size:12px 4px;opacity:.45"></div><i class="pk" style="position:absolute;top:-4px;width:12px;height:12px;border-radius:50%;background:${TG};opacity:0"></i>`,r));
  sc.qb=el('div','card','left:1180px;top:170px;width:660px;height:590px;overflow:hidden',
   `<div style="position:relative;height:170px;overflow:hidden">${thumb('hotel.jpg',660,170,0)}<div style="position:absolute;left:0;right:0;bottom:0;padding:14px 24px;background:linear-gradient(transparent,rgba(0,0,0,.55));color:#fff"><div style="font-size:15px;opacity:.85">Quotation ${QID} · draft</div><div style="font-size:24px;font-weight:700">Thailand family holiday · 4 nights</div></div></div>
    <div style="padding:10px 26px">${SUP.map(([,,b,v])=>`<div class="ql" style="display:flex;align-items:center;gap:12px;height:64px;border-bottom:1px solid #F1EFEA;font-size:19px">${tick(22,TG)}<span style="flex:1">${b}</span><b style="font-variant-numeric:tabular-nums">${inr(v)}</b></div>`).join('')}
     <div style="display:flex;align-items:center;height:76px;font-size:21px;font-weight:700"><span style="flex:1">Net cost</span><span class="nt" style="font-size:30px;font-variant-numeric:tabular-nums">₹0</span></div>
     <div class="bt" style="display:flex;align-items:center;gap:12px;font-size:19px;font-weight:600;color:#3C403D;opacity:0">${tick(24,TG)} Customised quotation built automatically</div></div>`,r);
},(sc,t)=>{setTracker(sc.tr,3,t);ap(sc.hd,t,.3,.45,12,1);ap(sc.qb,t,.6,.6,40,.96);
  let net=0;sc.sp.forEach((c,i)=>{const s=SUP[i];ap(c,t,s[4],.5,24,.96);c.querySelector('.pr').textContent=inr(s[3]*eio(p(t,s[4]+.3,.8)));
    const a=sc.ar[i];a.style.opacity=eo(p(t,s[4]+.4,.3));const pp=p(t,5.5+i*.5,.6),pk=a.querySelector('.pk');pk.style.opacity=pp>0&&pp<1?1:0;pk.style.left=(pp*88)+'px';
    const ql=sc.qb.querySelectorAll('.ql')[i];ap(ql,t,6.0+i*.5,.4,10,1);if(t>6.0+i*.5)net+=s[3]*eo(p(t,6.0+i*.5,.4))});
  sc.qb.querySelector('.nt').textContent=inr(net);sc.qb.querySelector('.nt').style.color=t>8.6?TG:'#1C1F1D';ap(sc.qb.querySelector('.bt'),t,9.4,.45,12,1)});

// ===== 4 · Destination-based margin rules =====
const RULES=[['Thailand','Bangkok · Pattaya · Phuket','pattaya.jpg','2%',5.4],['Vietnam','Hanoi · Ha Long Bay · Da Nang','halong.jpg','3%',7.7]];
scene(4,(r,sc)=>{el('div','stage','',null,r);header(r);sc.tr=tracker(r);
  sc.rl=el('div','card','left:520px;top:170px;width:600px;height:410px;overflow:hidden',
   `${cardHd(iconBox(ic(P_.rule,24,TG,1.9),'#E8F6EE'),'Pricing rules','Margin by destination · auto-applied')}
    <div style="padding:10px 26px">${RULES.map(([a,b,img,m])=>`<div class="ru" style="display:flex;align-items:center;gap:16px;height:110px;border-bottom:1px solid #F1EFEA;border-radius:12px;padding:0 10px;margin:0 -10px">${thumb(img,78,58,10)}<div style="flex:1"><div style="font-size:22px;font-weight:700">${a}</div><div style="font-size:16px;color:#8E948F;margin-top:3px">${b}</div></div><div class="mg" style="font-size:30px;font-weight:800;color:${TG}">${m}</div><span style="width:44px;height:26px;border-radius:13px;background:${G};position:relative;flex:none"><i style="position:absolute;right:3px;top:3px;width:20px;height:20px;border-radius:50%;background:#fff"></i></span></div>`).join('')}
     <div class="ap" style="margin-top:28px;display:flex;align-items:center;gap:12px;font-size:19px;font-weight:600;color:#3C403D">${ic('<path d="M13 3L5 14h6l-1 7 8-11h-6z"/>',22,TG,2)}Applied to every quote, no manual math</div></div>`,r);
  sc.q=el('div','card','left:1180px;top:170px;width:660px;height:500px;overflow:hidden',
   `${cardHd(iconBox(ic(P_.tag,24,TG,1.9),'#E8F6EE'),`Final quotation · ${QID}`,`${CUST} · 2 adults, 1 child · 4 nights`)}
    <div style="padding:10px 28px">
     <div class="qr" style="display:flex;align-items:center;height:70px;border-bottom:1px solid #F1EFEA;font-size:20px"><span style="flex:1;color:#6F756F">Net supplier cost</span><b style="font-variant-numeric:tabular-nums">₹50,000</b></div>
     <div class="qr" style="display:flex;align-items:center;height:70px;border-bottom:1px solid #F1EFEA;font-size:20px"><span style="flex:1;color:#6F756F">Destination</span><b style="display:flex;align-items:center;gap:10px">${thumb('bangkok.jpg',40,30,6)}Thailand</b></div>
     <div class="qr" style="display:flex;align-items:center;height:70px;border-bottom:1px solid #F1EFEA;font-size:20px"><span style="flex:1;color:#6F756F">Destination margin <span class="pill" style="background:#E8F6EE;color:${TG};font-size:15px;margin-left:8px">2% · Thailand rule</span></span><b style="font-variant-numeric:tabular-nums;color:${TG}">+<span class="mv">₹0</span></b></div>
     <div class="qf" style="display:flex;align-items:center;height:110px;font-size:24px;font-weight:700"><span style="flex:1">Final quotation</span><span class="fv" style="font-size:44px;font-weight:800;letter-spacing:-.02em;font-variant-numeric:tabular-nums">₹50,000</span></div>
     <div class="cs" style="opacity:0"><span class="pill" style="background:#E8F6EE;color:${TG};font-size:18px;padding:9px 16px;border:1px solid rgba(31,168,85,.25)">${tick(20)} Consistent pricing on every quotation</span></div></div>`,r);
},(sc,t)=>{setTracker(sc.tr,4,t);ap(sc.rl,t,.3,.6,40,.96);ap(sc.q,t,.7,.6,40,.96);
  sc.rl.querySelectorAll('.ru').forEach((x,i)=>{ap(x,t,RULES[i][4]-1.4,.45,12,1);pop(x.querySelector('.mg'),t,RULES[i][4],.5);x.style.background=i===0&&t>8.9&&t<11.2?'rgba(31,168,85,.07)':'transparent';x.style.outline=i===0&&t>8.9&&t<11.2?`2px solid ${TG}`:'none'});
  ap(sc.rl.querySelector('.ap'),t,8.4,.45,12,1);
  sc.q.querySelectorAll('.qr').forEach((x,i)=>ap(x,t,[1.2,2.7,9.2][i],.45,12,1));
  const mk=eio(p(t,9.5,.8));sc.q.querySelector('.mv').textContent=inr(1000*mk);ap(sc.q.querySelector('.qf'),t,10.2,.45,12,1);
  const fv=sc.q.querySelector('.fv');fv.textContent=inr(50000+1000*eio(p(t,10.4,.8)));fv.style.color=t>11.2?TG:'#1C1F1D';ap(sc.q.querySelector('.cs'),t,11.8,.45,12,1)});

// ===== 5 · Quotation on WhatsApp + routing to the destination expert team =====
function waQuote(parent,time){const b=el('div','abs',`left:13px;top:0;width:350px;background:#fff;border-radius:8px;border-top-left-radius:0;font-size:16px;line-height:21.5px;color:#000;filter:drop-shadow(.67px .67px .67px rgba(0,0,0,.15))`,
  `<div style="padding:3px 3px 0">${thumb('hotel.jpg',344,150,6)}</div><div style="padding:7px 10px 6px"><div style="font-weight:600">Your Thailand holiday · ${QID}</div>
   <div style="margin-top:4px">🏙️ Bangkok · 2 nights · 4★<br>🏖️ Pattaya · 2 nights · 4★<br>🚐 Transfers + 2 tours included<br>👨‍👩‍👦 2 adults, 1 child · 12–16 Jan</div>
   <div style="margin-top:6px;font-weight:600">Total: ₹51,000</div><div style="font-size:12px;color:rgba(0,0,0,.4);text-align:right;line-height:15px">${time}</div></div>
   <div class="bt1">${BTN('Confirm booking')}</div><div class="bt2">${BTN('Talk to an expert')}</div>${WTAIL('in','#fff')}`,parent);return b}
const TEAMS=[['Thailand experts','Bangkok · Pattaya · Phuket','pattaya.jpg'],['Vietnam experts','Hanoi · Ha Long Bay · Da Nang','halong.jpg']];
scene(5,(r,sc)=>{el('div','stage','',null,r);header(r);sc.tr=tracker(r);
  sc.P=waA(r,560,140,.86,{name:BRAND,logo:DP});vlabel(r,774,96,'Customer view','WhatsApp');
  sc.in=el('div','abs','left:0;right:0;top:0',null,sc.P.bg);
  sc.c2=waB(sc.in,'out',C2,'11.04 AM',47,{w:250});sc.qt=waQuote(sc.in,'11.05 AM');
  sc.c3=waB(sc.in,'out',`<div style="background:rgba(0,0,0,.05);border-left:4px solid #06CF9C;border-radius:6px;padding:5px 8px;margin:-2px -4px 6px;font-size:14px;line-height:19px"><div style="color:#06CF9C;font-weight:600">${BRAND}</div><div style="color:#555;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:220px">Your Thailand holiday · ${QID}</div></div>Confirm booking`,'11.06 AM',0,{w:260});
  sc.a4=waB(sc.in,'in','Thank you! Connecting you with our Thailand expert team 🌴','11.06 AM',0,{w:330});
  sc.tap=el('div','abs','left:0;top:0;width:64px;height:64px;border-radius:50%;background:rgba(0,150,222,.25);opacity:0',null,sc.in);
  sc.rc=el('div','card','left:1110px;top:170px;width:730px;height:660px;overflow:hidden',
   `${cardHd(iconBox(ic(P_.route,24,TG,1.9),'#E8F6EE'),'Lead routing','To the relevant destination expert team')}
    <div style="padding:14px 28px">
     <div class="ls" style="display:flex;align-items:center;gap:12px;height:60px;font-size:19px"><span style="color:#6F756F">Lead</span><b>${CUST}</b><span class="lp pill" style="margin-left:auto;background:#F1EFEA;color:#6F756F;font-size:16px;padding:7px 14px">Quotation sent</span></div>
     ${TEAMS.map(([a,b,img])=>`<div class="tm" style="display:flex;align-items:center;gap:16px;height:100px;border-radius:14px;border:2px solid #EEECE7;padding:0 18px;margin-top:14px">${thumb(img,72,54,8)}<div style="flex:1"><div style="font-size:21px;font-weight:700">${a}</div><div style="font-size:16px;color:#8E948F;margin-top:3px">${b}</div></div><span class="as pill" style="background:${TG};color:#fff;font-size:15px;opacity:0">Assigned</span></div>`).join('')}
     <div class="zw" style="margin-top:22px;border-radius:14px;background:#F7F5F1;padding:16px 18px;display:flex;align-items:center;gap:14px;font-size:17px;color:#3C403D;opacity:0">${iconBox(ZMARK(26),'#E9F1F2')}<div><div style="font-weight:700">Zendesk webhook · ticket ${ZTK}</div><div style="color:#8E948F;margin-top:2px">Assigned to Thailand experts · chat history attached</div></div></div></div>`,r);
},(sc,t)=>{setTracker(sc.tr,5,t);ap(sc.P.f,t,.2,.7,60,.97);ap(sc.rc,t,.5,.6,40,.96);
  const vis=[sc.c2,sc.qt];if(t>6.7)vis.push(sc.c3);if(t>9.6)vis.push(sc.a4);[sc.c3,sc.a4].forEach(b=>b.style.display=vis.includes(b)?'block':'none');stack(vis,47);
  ap(sc.qt,t,1.0,.55,20,.97);sc.qt.style.outline=t>2.0&&t<4.2?`2px solid rgba(31,168,85,${.45+.3*Math.sin(t*6)})`:'none';sc.qt.style.outlineOffset='3px';
  const b1=sc.qt.querySelector('.bt1');b1.style.background=t>6.0&&t<6.7?'rgba(0,150,222,.08)':'transparent';
  const tk=p(t,6.0,.6);sc.tap.style.left=(175-32)+'px';sc.tap.style.top=(sc.qt.offsetTop+b1.offsetTop+20-32)+'px';sc.tap.style.opacity=tk>0&&tk<1?(1-tk):0;sc.tap.style.transform=`scale(${lerp(.3,1.4,tk)})`;
  ap(sc.c3,t,6.7,.4,12,.97);ap(sc.a4,t,9.6,.4,12,.97);
  ap(sc.rc.querySelector('.ls'),t,.9,.4,10,1);const lp=sc.rc.querySelector('.lp');const rdy=t>6.9;lp.textContent=rdy?'Ready to confirm':'Quotation sent';lp.style.background=rdy?'#E8F6EE':'#F1EFEA';lp.style.color=rdy?TG:'#6F756F';
  sc.rc.querySelectorAll('.tm').forEach((x,i)=>{ap(x,t,1.6+i*.35,.45,12,1);const on=i===0&&t>9.9;x.style.borderColor=on?TG:'#EEECE7';x.style.background=on?'#F2FAF5':'#fff';x.style.opacity=t>9.9&&i===1?.45:x.style.opacity;pop(x.querySelector('.as'),t,i===0?10.1:99,.4)});
  ap(sc.rc.querySelector('.zw'),t,10.8,.45,12,1)});

// ===== 6 · Closing: Zendesk webhooks + DoubleTick AI Agents =====
const PIL=[['Customer conversations','On WhatsApp, with the AI Agent',4.6],['Automated quotations','Supplier pricing + margin rules',6.4],['Destination experts','Leads routed to the right team',7.8]];
scene(6,(r,sc)=>{el('div','stage','',null,r);header(r);
  sc.h=el('div','abs','left:0;right:0;top:200px;text-align:center;font-size:60px;font-weight:800;letter-spacing:-.025em;line-height:1.12',`Powered by Zendesk webhooks<br><span class="g">and DoubleTick AI Agents.</span>`,r);
  sc.lk=el('div','abs','left:0;right:0;top:395px;display:flex;justify-content:center;align-items:center;gap:22px',`<span class="pill" style="background:#fff;border:1px solid rgba(19,19,22,.16);font-size:19px;padding:10px 18px;color:#3C403D">${ZMARK(24)} Zendesk</span><span style="color:${TG};font-size:24px">+</span><span class="pill" style="background:#fff;border:1px solid rgba(19,19,22,.16);font-size:19px;padding:10px 18px;color:#3C403D">${DTM(16)} DoubleTick</span><span style="color:${TG};font-size:24px">+</span><span class="pill" style="background:#fff;border:1px solid rgba(19,19,22,.16);font-size:19px;padding:10px 18px;color:#3C403D">${WAICON(22)} WhatsApp</span>`,r);
  sc.pl=PIL.map(([a,b],i)=>el('div','card',`left:${300+i*450}px;top:510px;width:420px;height:200px;padding:30px`,`<div style="width:54px;height:54px;border-radius:14px;background:#E8F6EE;display:flex;align-items:center;justify-content:center">${[WAICON(32),ic(P_.tag,28,TG,1.9),ic(P_.users,28,TG,1.9)][i]}</div><div style="font-size:26px;font-weight:700;margin-top:20px">${a}</div><div style="font-size:18px;color:#8E948F;margin-top:6px">${b}</div>`,r));
  sc.rv=el('div','abs','left:0;right:0;top:760px;display:flex;justify-content:center',`<span class="pill" style="background:#E8F6EE;color:${TG};font-size:21px;padding:12px 22px;border:1px solid rgba(31,168,85,.25)">${ic('<path d="M4 17l6-6 4 4 7-7M15 8h6v6"/>',22,TG,2.2)} Travel enquiries into revenue opportunities</span>`,r);
  sc.ek=el('div','abs','inset:0;background:radial-gradient(1200px 800px at 50% 45%,#FBFAF7 0%,#F2EFE9 60%,#ECE8E0 100%)',null,r);
  sc.lg=el('div','abs','left:0;right:0;top:250px;display:flex;justify-content:center',LOGOC(76),sc.ek);
  sc.ln=['From travel enquiry to instant quotation.','AI-powered conversations.','Automated pricing.','More bookings.'].map((x,i)=>el('div','abs',`left:0;right:0;top:${410+i*80+(i?24:0)}px;text-align:center;font-size:${i?54:60}px;font-weight:700;letter-spacing:-.02em;color:${i==0?IG:'#1C1F1D'}`,x,sc.ek));
},(sc,t)=>{ap(sc.h,t,.2,.7,30,.97);ap(sc.lk,t,1.4,.5,16,.97);
  sc.pl.forEach((c,i)=>ap(c,t,PIL[i][2],.55,40,.95));ap(sc.rv,t,9.5,.5,16,.97);
  const ek=eio(p(t,12.3,.7));sc.ek.style.opacity=ek;sc.ek.style.display=ek>0?'block':'none';
  ap(sc.lg,t,12.6,.7,20,.96);sc.ln.forEach((x,i)=>ap(x,t,13.1+i*.45,.6,30,.97))});
