/* 포털형 새 디자인: 첫 화면 보드·옆 위젯·검색 (i18n_work/portal.js, patch_portal.py 가 붙임) */
const PT = {now:"fest", th:"winter", it:"all", pg:{}};
const PT_COVER = {"tokyo-3n4d":"shibuya","tokyo-kamakura-4n5d":"s_daibutsu","hakone-1n2d":"s_hakonejinja","kansai-4n5d":"s_todaiji","osaka-2n3d":"dotonbori","kobe-1n2d":"s_arima","fukuoka-2n3d":"s_nakasu","kyushu-3n4d":"s_kinrinko","itoshima-day":"s_futamigaura","sapporo-3n4d":"otaru","hakodate-1n2d":"s_hakodateyama","furano-2n3d":"s_aoiike","okinawa-3n4d":"shuri","ishigaki-2n3d":"s_kabira","miyako-2n3d":"s_maehama","nagoya-2n3d":"n_inuyamajo","takayama-shirakawago-2n3d":"n_shirakawa","hiroshima-miyajima-1n2d":"h_itsukushima","setouchi-3n4d":"h_bikan","matsuyama-1n2d":"k_dogo","takamatsu-naoshima-2n3d":"k_ritsurin","tokyo-2n3d":"sensoji","tokyo-fuji-4n5d":"s_chureito","fuji-day":"s_chureito","osaka-kyoto-3n4d":"fushimi","kyoto-2n3d":"s_kinkakuji","kyoto-day":"kiyomizu","nara-day":"s_narapark","fukuoka-1n2d":"dazaifu","sapporo-2n3d":"clock","okinawa-2n3d":"s_manzamo","sapporo-winter-3n4d":"s_shirahige","sapporo-snowfes-3n4d":"snowfes","tokyo-sakura-3n4d":"s_nakameguro","osaka-kyoto-sakura-3n4d":"s_kemasakuranomiya","fukuoka-sakura-2n3d":"s_nokonoshima"};
const PT_THEME = [["winter","겨울 여행",["sapporo-snowfes-3n4d","sapporo-winter-3n4d","okinawa-3n4d"]],["sakura","벚꽃",["tokyo-sakura-3n4d","osaka-kyoto-sakura-3n4d","fukuoka-sakura-2n3d"]],["onsen","온천",["hakone-1n2d","kyushu-3n4d","kobe-1n2d"]],["day","당일치기",["fuji-day","kyoto-day","nara-day"]],["sea","바다·섬",["ishigaki-2n3d","miyako-2n3d","itoshima-day"]]];
const ptMix = l => { const o=[], g=Object.keys(CITIES).map(k=>l.filter(x=>x.city===k)); for(let i=0;o.length<l.length&&i<99;i++) g.forEach(a=>{ if(a[i]) o.push(a[i]); }); return o; };
const ptTabs = (k,l) => `<div class="pttabs" role="group">${l.map(([v,n])=>`<button type="button" data-ptt="${k}" data-v="${v}" aria-pressed="${PT[k]===v}">${n}</button>`).join("")}</div>`;
const ptBoard = (t,tabs,body) => `<section class="ptb"><div class="ptbh"><h2>${t}</h2>${tabs}</div>${body}</section>`;
const ptMore = (v,n) => `<a class="ptmore"${ROUTED?` href="${window.NT_BASE+LPRE+pathOf({...st,view:v,city:"all",area:"all",itin:null,sub:""})}"`:' href="#"'} data-view="${v}">${n} 전체 보기</a>`;
const ptPager = (k,l,n,draw,more) => { const t=Math.max(1,Math.ceil(l.length/n)), p=Math.min(PT.pg[k]||0,t-1);
  return draw(l.slice(p*n,p*n+n))+`<div class="ptpg">${t>1?`<button type="button" data-ptp="${k}" data-v="${(p-1+t)%t}" aria-label="이전">‹</button><span><b>${p+1}</b> / ${t}</span><button type="button" data-ptp="${k}" data-v="${(p+1)%t}" aria-label="다음">›</button>`:""}${more}</div>`; };
function ptItin(c){ const id=PT_COVER[c.key], x=byId(id)||byId(c.plan[0].s[0]);
  return `<a class="card" href="${itinHref(c.key)}" data-itin="${c.key}" style="--c:var(--ai)"><div class="plate"><span class="tag">${esc(nightsLabel(c.n))}</span><span class="k">${x?itemIcon(x):""}</span>${x?imgTag(x.id):""}</div><div class="body"><h3>${esc(c.title)}</h3><p>${esc(c.sum)}</p></div></a>`; }
const ptFest = x => `<a class="card" href="${placeHref(x.id)}" data-open="${x.id}" style="--c:var(--yamabuki)"><div class="plate"><span class="tag">${x.month}월 축제</span><span class="k">${itemIcon(x)}</span>${imgTag(x.id)}</div><div class="body"><h3>${esc(x.name)}</h3><p>${esc(placeOf(x))}</p><p class="ptwhen">${esc(x.when)}</p></div></a>`;
function ptHome(){
  const grid = l => `<div class="grid">${l.map(x=>x.type==="fest"?ptFest(x):card(x)).join("")}</div>`, M = NOW_M, N = M%12+1;
  const src = {fest:()=>[...FESTS.filter(x=>x.month===M),...FESTS.filter(x=>x.month===N)], spot:()=>ptMix(SPOTS), food:()=>ptMix(FOODS), shop:()=>ptMix(SHOPS)}[PT.now]();
  const th = PT_THEME.find(x=>x[0]===PT.th), its = k => ITIN.find(x=>x.key===k);
  const il = PT.it==="all" ? ptMix(ITIN) : ITIN.filter(x=>x.city===PT.it);
  return ptBoard(`${M}월의 일본`, ptTabs("now",[["fest","축제"],["spot","관광지"],["food","맛집"],["shop","쇼핑"]]), ptPager("now",src,8,grid,ptMore(TYPE_VIEW[PT.now],PAGE_LABEL[TYPE_VIEW[PT.now]])))
   + ptBoard("테마별 여행", ptTabs("th",PT_THEME), `<div class="grid pt3">${th[2].map(its).filter(Boolean).map(ptItin).join("")}</div>`)
   + ptBoard("추천 일정", ptTabs("it",[["all","전체"],...Object.entries(CITIES).map(([k,c])=>[k,c.ko])]), ptPager("it",il,8,l=>`<div class="grid">${l.map(ptItin).join("")}</div>`,ptMore("itin","추천 일정")));
}
const _ptCard = itinCard; itinCard = c => { const x=byId(PT_COVER[c.key])||byId(c.plan[0].s[0]); return _ptCard(c).replace('<div class="ich">',`<div class="plate" style="--c:var(--ai)"><span class="k">${x?itemIcon(x):""}</span>${x?imgTag(x.id):""}</div><div class="ich">`); };
const _ptHome = V.home; V.home = function(){ return ptHome()+`<section class="ptb">${_ptHome.call(this)}</section>`; };
/* 옆 위젯: 방문자 브라우저에서만 */
const ptStart = x => { const m=/^(?:(\d{4})년 )?(\d+)월 (\d+)[일~]/.exec(x.when); if(!m||/무렵/.test(x.when)) return null; const t=new Date(); t.setHours(0,0,0,0); let d=new Date(m[1]?+m[1]:t.getFullYear(),m[2]-1,+m[3]); if(!m[1]&&d<t) d=new Date(t.getFullYear()+1,m[2]-1,+m[3]); return d<t?null:Math.round((d-t)/864e5); };
/* 모바일(한 줄 화면)에서는 위젯을 숨기고, 그 메뉴에 맞는 쿠폰만 보여요 */
function ptMob(){
  const v=st.view, osaka=["all","osaka"].includes(st.city), spot=["park",...(osaka?["usj"]:[])], it=v==="place"?byId(st.place):null;
  const ic=v==="itin"&&st.itin&&ITIN.find(x=>x.key===st.itin), iu=ic&&ic.plan.some(d=>d.s.includes("s_universal"));
  if(it) return it.type==="spot" ? ["park",...(it.id==="s_universal"?["usj"]:[])] : it.type==="fest" ? ["hotel"] : [];
  if(v==="itin") return ["park","hotel",...(iu?["usj"]:[])];
  if(v==="guide") return {flight:["air"],budget:["air","hotel"],onsen:["hotel"],rentcar:["car"]}[st.gsec]||[];
  return {home:["park","air","hotel"],spots:spot,festivals:["air","hotel"],transport:["bus","pickup","car"],airport:["pickup","bus"]}[v]||[];
}
function ptSide(){
  const el=$("#pside"); if(!el || st.view==="map") return; const M=NOW_M, ko=LANG==="ko";
  const wc = WXN[st.city]?st.city:"tokyo", hi=WXN[wc].hi[M-1], lo=WXN[wc].lo[M-1];
  const cr = POP.nights.map(([n,c,v])=>[n,v[M-1]/(v.reduce((a,b)=>a+b)/12)*100]).sort((a,b)=>b[1]-a[1]);
  const lv = p => p>=110?["혼잡","--shu"]:p>=90?["보통","--ai"]:["원활","--matsu"];
  const fs = FESTS.map(x=>[x,ptStart(x)]).filter(x=>x[1]!=null).sort((a,b)=>a[1]-b[1]).slice(0,8);
  const on = e => !e || Date.now()<=Date.parse(e+"T23:59:59+09:00");
  const cps = ko && !document.querySelector("#main .tcp") ? [...(on(TCP_END)?["park","air","hotel","usj","pickup","car"].map(k=>({...TCP[k],k,u:TCP_URL,s:"트립닷컴"})):[]), {...KCP.bus,k:"bus",u:"https://www.klook.com/ko/"+KCP.bus.u+"?aid="+KLOOK_AID,s:"클룩 · 코드 "+KCP.bus.c}].filter(p=>on(p.end)) : [];
  const mk=ptMob().filter(k=>k!=="bus"||!document.querySelector("#main .kcp")), mob=cps.some(p=>mk.includes(p.k));
  el.classList.toggle("ptno",!mob);
  el.innerHTML = `<section class="ptb ptmy"><a class="ptcta" data-view="saved"${ROUTED?` href="${window.NT_BASE+LPRE}saved/"`:' href="#"'}>나의 여행</a></section>`
   +(cps.length?`<section class="ptb ptcps"><div class="ptsh"><h2>할인 쿠폰</h2><small class="ptad">광고</small></div>${cps.map(p=>`<a class="ptcp${mk.includes(p.k)?"":" ptpc"}" href="${esc(p.u)}" target="_blank" rel="sponsored noopener"><b>${esc(p.v.replace(" 할인",""))}</b><span><strong>${esc(p.n)}</strong><small>${esc(p.s)} · ${esc(p.d)}</small></span></a>`).join("")}<p class="ptn">제휴 링크로 예약하면 Go Nihon Trip이 수수료를 받아요.</p></section>`:"")
   +`<section class="ptb"><div class="ptsh"><h2>${esc(wxNm(wc))} · ${M}월</h2></div><div class="ptwx"><span>최고 기온 <b>${Math.round(hi)}°</b></span><span>최저 기온 <b>${Math.round(lo)}°</b></span></div></section>`
   +`<section class="ptb"><div class="ptsh"><h2>${M}월 혼잡도</h2><small>한 달 평균과 비교</small></div><div class="pttri">${cr.map(([n,p])=>{ const a=lv(p); return `<div><span>${esc(n)}</span><b>${Math.round(p)}%</b><em style="--c:var(${a[1]})">${a[0]}</em></div>`; }).join("")}</div><p class="ptn">일본 관광청 2025년 외국인 숙박 통계</p></section>`
   +(fs.length?`<section class="ptb"><div class="ptsh"><h2>곧 열리는 축제</h2></div>${fs.map(([x,n])=>`<a class="ptf" href="${placeHref(x.id)}" data-open="${x.id}"><b>${n?"D-"+n:"D-day"}</b><span><strong>${esc(x.name)}</strong><small>${esc(x.when)}</small></span></a>`).join("")}</section>`:"");
}
function ptSearch(q){
  const el=$("#psearch"), T=window.__tr||(x=>x), k=q.trim().toLowerCase(); if(!k) return;
  const l=ALL.filter(x=>PLACE_TYPES.includes(x.type)&&[x.name,T(x.name),x.jp,x.desc,x.area,CITIES[x.city].ko,T(CITIES[x.city].ko),x.sub&&AREA[x.sub]?AREA[x.sub].ko:""].join(" ").toLowerCase().includes(k));
  el.innerHTML=`<div class="sechead"><div><h2>검색 결과 <span class="notranslate">${l.length}</span></h2><p class="notranslate">${esc(q.trim())}</p></div><button type="button" class="chip" data-ptx>검색 닫기</button></div>${l.length?`<div class="grid">${l.slice(0,48).map(card).join("")}</div>`:'<div class="empty">찾는 곳이 없어요. 지역 이름이나 음식 이름으로 다시 검색해 보세요.</div>'}`;
  el.hidden=false; document.body.classList.add("is-search"); window.scrollTo({top:0});
}
const ptClose = () => { const el=$("#psearch"); if(el){ el.hidden=true; el.replaceChildren(); } document.body.classList.remove("is-search"); };
const _ptRender = render; render = function(){ ptClose(); document.body.classList.toggle("is-home", st.view==="home"); _ptRender(); ptSide(); const n=document.querySelector("nav.main a[aria-current]"); if(n){ const w=n.parentNode; if(w.scrollWidth>w.clientWidth) w.scrollLeft=n.offsetLeft-w.clientWidth/2+n.offsetWidth/2; } };
document.addEventListener("submit",e=>{ if(e.target.id!=="ptq") return; e.preventDefault(); ptSearch($("#ptqi").value); });
document.addEventListener("click",e=>{ const b=e.target.closest("[data-ptt],[data-ptp],[data-ptx]"); if(!b) return;
  if("ptx" in b.dataset){ ptClose(); return; }
  if(b.dataset.ptt){ PT[b.dataset.ptt]=b.dataset.v; PT.pg[b.dataset.ptt]=0; } else PT.pg[b.dataset.ptp]=+b.dataset.v;
  const y=scrollY, sl=[...document.querySelectorAll(".pttabs")].map(x=>x.scrollLeft), s=b.dataset.ptt?`[data-ptt="${b.dataset.ptt}"][data-v="${b.dataset.v}"]`:`[data-ptp="${b.dataset.ptp}"][aria-label="${b.getAttribute("aria-label")}"]`; render(); window.scrollTo(0,y); document.querySelectorAll(".pttabs").forEach((x,i)=>{ x.scrollLeft=sl[i]||0; }); document.querySelector(s)?.focus({preventScroll:true}); });
