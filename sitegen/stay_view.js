/*STAY_BEGIN*/
/* 숙소: stay/ (전체·예약 방법), <도시>/stay/ (묵기 좋은 동네 + 추천 숙소). 동네 비교 데이터는 GUIDE 숙소 섹션에 있지만 여행 준비 화면에는 숙소 탭이 없어요(GKEYS에서 뺌, 예전 guide/stay/ 주소는 stay/로 보냄).
   추천 숙소 링크는 마이리얼트립 제휴 링크라 한국어·영어 페이지에만 보여요. */
const STAY_CITIES = ["tokyo","osaka","fukuoka","hokkaido","okinawa","nagoya","hiroshima","shikoku"];
const STAY_GUIDE_IDX = {tokyo:1, osaka:2, fukuoka:3, hokkaido:4, okinawa:5, nagoya:6, hiroshima:7, shikoku:8};   // GUIDE 숙소 섹션의 compare 블록 순서
const HOTELS = [
 {city:"osaka", area:"난바", ko:"APA호텔&리조트 오사카 난바 역앞 타워", ja:"アパホテル&リゾート〈大阪難波駅前タワー〉", url:"https://myrealt.rip/101a94d",
  st:"난바역 앞", pts:["객실 2,000실이 넘는 대형 타워 호텔","노천탕·사우나가 있는 대욕장 (투숙객 무료)","40층 수영장 (여름 시즌)"]},
 {city:"osaka", area:"교토역 주변", ko:"교토 우메코지 카덴쇼", ja:"京都 梅小路 花伝抄", url:"https://myrealt.rip/101bF2d",
  st:"JR 우메코지교토니시역 도보 약 1분 (교토역에서 한 정거장)", pts:["천연 온천 대욕장","무료 전세탕 5곳 (예약 없이 빈 곳 이용)","교토 철도박물관이 바로 옆"]},
 {city:"tokyo", area:"신주쿠", ko:"신주쿠 워싱턴 호텔 본관", ja:"新宿ワシントンホテル本館", url:"https://myrealt.rip/101aG3e",
  st:"JR 신주쿠역 남쪽 출구 도보 약 8분 (지하도 연결)", pts:["공항 리무진버스가 호텔에 바로 서요","도쿄도청 전망실까지 걸어갈 수 있어요","건물 안에 편의점·식당"]},
 {city:"fukuoka", area:"텐진", ko:"컴포트 인 후쿠오카 텐진", ja:"コンフォートイン福岡天神", url:"https://myrealt.rip/101aC05",
  st:"덴진미나미역 도보 약 1분 · 덴진역 도보 약 5분", pts:["나카스 야타이 거리까지 걸어서 약 7분","1층 코메다 커피에서 조식","24시간 코인 세탁 (세제 무료)"]},
 {city:"fukuoka", area:"유후인", ko:"유후인 바이엔 가든 리조트", ja:"由布院 梅園 GARDEN RESORT", url:"https://myrealt.rip/101bJ18",
  st:"JR 유후인역에서 택시 약 5분", pts:["유후다케가 보이는 노천 대욕장","노천탕이 딸린 별채 객실","경사·계단이 많아 걷기 불편하면 확인하세요"]},
 {city:"hokkaido", area:"삿포로역", ko:"삿포로 호텔 바이 그랑벨", ja:"札幌ホテル by グランベル", url:"https://myrealt.rip/101aUe8",
  st:"JR 삿포로역 북쪽 출구 도보 약 7분", pts:["25층 천연 온천 대욕장·사우나 (투숙객 무료)","1층 24시간 편의점","삿포로역에서 신치토세공항까지 열차로 약 37분"]},
 {city:"okinawa", area:"차탄", ko:"레쿠 오키나와 차탄 스파&리조트", ja:"レクー沖縄北谷スパ&リゾート", url:"https://myrealt.rip/101bB24",
  st:"아메리칸 빌리지 안 · 나하공항에서 차로 약 40분", pts:["천연 온천 대욕장 (투숙객 무료)","옥상 인피니티 풀 (시즌·유료)","선셋 비치까지 걸어서 몇 분"]},
 {city:"nagoya", area:"사카에", ko:"컴포트 인 나고야 사카에", ja:"コンフォートイン名古屋栄", url:"https://myrealt.rip/101bG56",
  st:"사카에역 2번 출구 도보 약 1분", pts:["주부공항에서 리무진버스로 약 55분 (사카에 오아시스21)","나고야 명물 요리가 나오는 조식 (조식 포함 요금)","전 객실 금연"]}
];
const stayShowHotels = () => { const l=(window.I18N&&window.I18N.lang)||"ko"; return l==="ko"||l==="en"; };
function stayAreas(c){
  const sec = (GUIDE.secs||[]).find(x=>x.key==="stay"); const b = sec && sec.blocks[STAY_GUIDE_IDX[c]];
  return b ? {h:b.h, sub:b.sub, opts:b.opts} : {h:"", sub:"", opts:[]};
}
const stayHref = (c,t) => ROUTED ? window.NT_BASE + LPRE + (c && c!=="all" ? `${c}/stay/` : "stay/") + (t?t+"/":"") : "#stay";
const stayA = (c,inner,cls,t) => `<a${cls?` class="${cls}"`:""} href="${stayHref(c,t)}" data-stayc="${c||"all"}" data-sub="${t||""}">${inner}</a>`;
const stayTabList = () => [["", "묵기 좋은 동네"], ...(stayShowHotels()?[["hotels","추천 숙소"]]:[]), ["booking","예약 방법"]];
/*TRIPAD_BEGIN*/
/* Trip.com 호텔 제휴 링크 (2026-11-15, 사용자 제공). 도시 키 → [이름, 주소] */
const TRIP_LINKS = {
 tokyo:[["도쿄","https://kr.trip.com/hotels/list?city=228&Allianceid=11318805&SID=338752058&trip_sub1=gonihon_city"]],
 osaka:[["오사카","https://kr.trip.com/hotels/list?city=219&Allianceid=11318805&SID=338752058&trip_sub1=gonihon_city"],["교토","https://kr.trip.com/hotels/list?city=734&Allianceid=11318805&SID=338752058&trip_sub1=gonihon_city"]],
 nagoya:[["나고야","https://kr.trip.com/hotels/list?city=360&Allianceid=11318805&SID=338752058&trip_sub1=gonihon_city"]],
 hokkaido:[["삿포로","https://kr.trip.com/hotels/list?city=641&Allianceid=11318805&SID=338752058&trip_sub1=gonihon_city"]],
 fukuoka:[["후쿠오카","https://kr.trip.com/hotels/list?city=248&Allianceid=11318805&SID=338752058&trip_sub1=gonihon_city"]]
};
/* 영어 페이지는 www.trip.com 영어·USD로 */
const tripU = u => ((window.I18N&&window.I18N.lang)||"ko")==="en" ? u.replace("https://kr.trip.com/","https://www.trip.com/")+"&locale=en-US&curr=USD" : u;
/* 동네 페이지: 동네 키 → 보여 줄 링크 이름 (없으면 도시 첫 링크, null이면 안 보임) */
const TRIP_NB = {kyotoeki:"교토",kawaramachi:"교토",namba:"오사카",umeda:"오사카",tennoji:"오사카",hakodate:null,takayama:null};
function tripBox(list){
  if(!list || !list.length || !stayShowHotels()) return "";
  return `<aside class="tripad"><div class="tpt"><span class="tptag">광고</span><b>Trip.com</b></div>
   <p class="tpd">날짜를 고르면 여러 호텔 요금을 한 번에 비교할 수 있어요.</p>
   <div class="tpbs">${list.map(([n,u])=>`<a class="btn tpbtn" href="${tripU(u)}" target="_blank" rel="sponsored noopener">Trip.com에서 ${esc(n)} 호텔 보기 ↗</a>`).join("")}</div></aside>`;
}
const tripCity = c => TRIP_LINKS[c] || [];
const tripNb = (c,k) => { if(k in TRIP_NB){ const n=TRIP_NB[k]; return n ? tripCity(c).filter(x=>x[0]===n) : []; } return tripCity(c).slice(0,1); };
const tripAll = () => STAY_CITIES.flatMap(k=>tripCity(k));
/* Trip.com 할인 예약 링크 (2026-11-15, 사용자 제공, 한국어 원화 페이지라 한국어에서만): 숙소 '예약 방법' 맨 위 */
const TRIP_DEAL = "https://kr.trip.com/sale/w/27435/holidaydeals2025.html?locale=ko-kr&curr=krw&transparentBar=1&Allianceid=11318805&SID=338752058&trip_sub1=gonihontrip";
/* 호텔 최대 80% 캠페인 종료일(Trip.com 파트너 캠페인 프로모션, 2026-12-19 확인): 지나면 자동으로 숨김 */
const TRIP_DEAL_END = Date.parse("2026-12-31T23:59:59+09:00");
const tripDealOn = () => Date.now() <= TRIP_DEAL_END;
function tripDeal(){
  if(((window.I18N&&window.I18N.lang)||"ko")!=="ko" || !tripDealOn()) return "";
  return `<aside class="tripad tpdeal"><div class="tpt"><span class="tptag">광고</span><b>Trip.com</b><span class="tpdt">할인 예약</span></div>
   <p class="tpd">Trip.com 할인 페이지에서 숙소를 할인된 요금으로 예약할 수 있어요. 할인 조건과 기간은 페이지에서 확인하세요.</p>
   <div class="tpbs"><a class="btn tpbtn" href="${TRIP_DEAL}" target="_blank" rel="sponsored noopener">할인 받고 예약하기 ↗</a></div></aside>${STAY_AD}`;
}
/*TRIPAD_END*/
function hotelCard(h){
  return `<article class="hcard"><div class="htop"><span class="harea">${esc(h.area)}</span></div>
   <h3>${esc(h.ko)}</h3><p class="hja notranslate" lang="ja">${esc(h.ja)}</p>
   <p class="hst">${esc(h.st)}</p><ul class="gul">${h.pts.map(p=>`<li>${esc(p)}</li>`).join("")}</ul>
   <a class="btn hbtn" href="${h.url}" target="_blank" rel="sponsored noopener">마이리얼트립에서 예약하기 ↗</a></article>`;
}
const STAY_AD = `<p class="sisrc">이 링크로 예약하면 Go Nihon Trip이 제휴 수수료를 받아요. 숙박 요금은 같아요.</p>`;
function stayChips(cur,t){ return `<div class="wxmon">${STAY_CITIES.map(k=>stayA(k,esc(CITIES[k].ko),k===cur?"on":"",t)).join("")}</div>`; }
const STAY_SITES = ["아고다: 아시아 숙소가 많고 한국어로 예약할 수 있어요.","부킹닷컴: 무료 취소 요금이 많아 일정이 바뀔 수 있을 때 좋아요.",
 "라쿠텐 트래블·자란: 일본 예약 사이트라 료칸·온천 숙소가 많고 할인 쿠폰이 자주 나와요.","에어비앤비: 가족·친구끼리 집을 통째로 빌리기 좋아요. 청소비·수수료가 따로 붙으니 총액으로 비교하고, 숙소 설명에 일본 민박 신고 번호가 있는지 확인하세요.",
 "호텔 공식 사이트: 회원 요금이나 조식 같은 특전이 있는지 비교해 보세요."];
const STAY_CHECK = ["무료 취소 기한: 일본 시간 기준인지, 며칠 전까지인지 확인하세요.","표시된 금액이 1인 요금인지 1실 요금인지 확인하세요. 일본 사이트는 1인 요금으로 보여 주는 경우가 많아요.",
 "숙박세: 도쿄·오사카·교토·후쿠오카·삿포로 등은 1인 1박마다 숙박세가 붙고, 현장에서 따로 내는 경우도 있어요.","체크인은 보통 15시, 체크아웃은 10~11시예요. 일찍 도착하면 프런트에 짐을 맡길 수 있는지 확인하세요.",
 "침대 크기: '세미더블'은 1인용에 가까운 크기라 둘이 쓰기엔 좁아요."];
/* 캡슐호텔 (한국어만, 2026-12-27, 근거 gotokyo.org 캡슐호텔 안내) */
const STAY_CAPSULE = ["값: 도쿄 관광 공식 안내 기준 1박 2,000~5,000엔 정도예요. 성수기엔 더 올라요.","크기: 폭 약 1.2m, 길이 2m, 높이 1m예요. 누워서 쉬는 공간이라고 보면 돼요.","남녀 구분: 남성 전용이 많고, 여성 전용이나 층을 나눈 곳도 있어요. 둘이 가면 따로 자는 곳이 많으니 먼저 확인하세요.","짐: 가방은 사물함에 넣고, 큰 캐리어는 보통 프런트에 맡겨요.","캡슐 문은 잠기지 않아요. 여권과 지갑은 사물함에 넣어 두세요."];
const STAY_TYPES = ["비즈니스호텔: 방은 작지만 역 가깝고 깔끔해요. 짧은 일정에 가장 무난해요.","료칸: 다다미방과 온천, 저녁·아침 2식이 포함된 경우가 많아요. 저녁 시간에 맞춰 도착하세요.",
 "캡슐호텔: 가장 저렴하지만 짐 둘 곳이 작고 남녀 층이 나뉘어요.","민박(민파쿠): 가족 여행에 넓은 방이 좋지만, 허가 번호가 있는 숙소인지 확인하세요."];
const stayAreaCard = (o,c) => `<article class="gblk starea"><h4>${c?stayA(c,esc(o.name),"",o.key):esc(o.name)}</h4>
     <dl><dt>장점</dt><dd>${esc(o.pros)}</dd><dt>단점</dt><dd>${esc(o.cons)}</dd><dt>이런 분께</dt><dd>${esc(o.for)}</dd></dl>${c?`<p class="stmore">${stayA(c,`${esc(o.name)} 숙소 자세히 보기<i> →</i>`,"more",o.key)}</p>`:""}</article>`;
const stayAreaCardC = (o,i,_,c) => `<article class="gblk starea stc"><h4>${c?stayA(c,esc(o.name),"",o.key):esc(o.name)}</h4><p class="stfor"><span>이런 분께</span> ${esc(o.for)}</p>
     <dl class="stpc"><dt>장점</dt><dd>${esc(o.pros)}</dd><dt>단점</dt><dd>${esc(o.cons)}</dd></dl></article>`;
const hotelMini = h => `<div class="hmini"><div class="hmt"><span class="harea">${esc(h.area)}</span><b>${esc(h.ko)}</b><small>${esc(h.st)}</small></div>
     <a class="btn hbtn" href="${h.url}" target="_blank" rel="sponsored noopener">마이리얼트립에서 예약하기 ↗</a></div>`;
const stayList = (h,items) => `<div class="gblk"><h4>${h}</h4><ul class="gul">${items.map(x=>`<li>${esc(x)}</li>`).join("")}</ul></div>`;
/* 동네별 숙소 페이지 <도시>/stay/<동네>/ (2026-11): 장단점·이런 분께·공항에서 가는 법·근처 관광지·맛집·추천 숙소·자주 묻는 질문 */
const STAY_NB_AREA = {shinjuku:"shinjuku",shibuya:"shibuya",ueno:"asakusa",tokyoeki:"tokyoeki",namba:"dotonbori",umeda:"umeda",tennoji:"shinsekai",kyotoeki:"kyotoeki",kawaramachi:"kyoto",
 hakata:"hakata",tenjin:"tenjin",nakasu:"nakasu",sapporoeki:"sapporoeki",susukino:"susukino",hakodate:"hakodate",naha:"kokusai",chubu:"chubu",hokubu:"hokubu",
 meieki:"meieki",sakae:"meieki",takayama:"takayama",hirosta:"hirocity",hatchobori:"hirocity",miyajima:"miyajima",dogo:"matsuyama",okaido:"matsuyama",takamatsu:"takamatsu"};
const stayNb = (c,k) => c && k ? stayAreas(c).opts.find(o=>o.key===k) : null;
const stayNbHotels = (c,o) => HOTELS.filter(h=>h.city===c && (o.name.includes(h.area) || h.area.includes(o.name.split(/[·( ]/)[0])));
function stayNbPage(c,o){
  const a = stayAreas(c), ak = STAY_NB_AREA[o.key], n = esc(o.name), cn = esc(CITIES[c].ko);
  const qa=(q,x)=>`<div class="faqi" itemscope itemprop="mainEntity" itemtype="https://schema.org/Question"><dt itemprop="name">${q}</dt><dd itemscope itemprop="acceptedAnswer" itemtype="https://schema.org/Answer"><div itemprop="text">${x}</div></dd></div>`;
  const aps = typeof APS!=="undefined" && ak ? Object.keys(APS).filter(ap=>apOpts(ap,ak).length) : [];
  const apRows = aps.map(ap=>{ const op=apOpts(ap,ak)[0]; return `<li>${apA(ap,ak,`<b>${esc(apName(ap))}</b><span class="mode m-${op[0].mode}">${op[0].mode}</span><span class="aptm">${apMin(apSum(op))}</span><i class="apgo">›</i>`,"apm")}</li>`; }).join("");
  const spots = ak ? SPOTS.filter(x=>x.type==="spot" && x.sub===ak).slice(0,4) : [];
  const fk = ak && typeof vgRep==="function" ? vgRep(ak,"food") : ak, shops = fk && (window.AR_SLUG||{})[fk] ? arShops(fk,"all",3) : [];
  const hs = stayShowHotels() ? stayNbHotels(c,o) : [];
  const near = (items) => `<ul class="stnear">${items}</ul>`;
  return `<div class="wx stnb">
   <nav class="wxcrumb" itemscope itemtype="https://schema.org/BreadcrumbList"><span itemprop="itemListElement" itemscope itemtype="https://schema.org/ListItem">${stayA("all",'<span itemprop="name">일본 숙소 추천과 예약 방법</span>').replace("<a ",'<a itemprop="item" ')}<meta itemprop="position" content="1"></span> › <span itemprop="itemListElement" itemscope itemtype="https://schema.org/ListItem">${stayA(c,`<span itemprop="name">${cn} 숙소 추천</span>`).replace("<a ",'<a itemprop="item" ')}<meta itemprop="position" content="2"></span></nav>
   <div class="ghead"><h2>${n} 숙소 추천</h2><p>${esc(o.for)}</p></div>${typeof hsBox==="function"?hsBox(c,o.key):""}
   <nav class="wxmon stjump">${a.opts.map(x=>stayA(c,esc(x.name),x.key===o.key?"on":"",x.key)).join("")}</nav>
   <article class="gblk starea"><dl><dt>장점</dt><dd>${esc(o.pros)}</dd><dt>단점</dt><dd>${esc(o.cons)}</dd><dt>이런 분께</dt><dd>${esc(o.for)}</dd></dl></article>${typeof stayNote==="function"?stayNote(c,o.key):""}
   ${apRows?`<section class="stsec"><h3 class="sgh"><span>공항에서 시내 가는 법</span></h3><ul class="apmini">${apRows}</ul></section>`:""}
   ${spots.length?`<section class="stsec"><h3 class="sgh"><span>근처 관광지</span></h3>${near(spots.map(x=>`<li><a href="${placeHref(x.id)}" data-open="${x.id}"><b>${esc(x.name)}</b><span>${esc(x.desc)}</span></a></li>`).join(""))}</section>`:""}
   ${shops.length?`<section class="stsec"><h3 class="sgh"><span>근처 맛집</span></h3>${near(shops.map(x=>`<li><a href="${esc(shopHref(x)||"#")}" target="_blank" rel="noopener"><b>${esc(x.n)}</b><span>${esc([x.dish,x.feat].filter(Boolean).join(" · "))}</span></a></li>`).join(""))}</section>`:""}
   ${hs.length||tripBox(tripNb(c,o.key))?`<section class="stsec"><h3 class="sgh"><span>추천 숙소</span></h3>${hs.length?`<div class="hgrid">${hs.map(hotelCard).join("")}</div>`:""}${tripBox(tripNb(c,o.key))}${STAY_AD}</section>`:""}
   <section class="gblk faq" itemscope itemtype="https://schema.org/FAQPage"><h4>자주 묻는 질문</h4><dl>
    ${qa(`${n}에 묵으면 좋은 점은 무엇인가요?`, esc(o.pros))}
    ${qa(`${n}에 묵을 때 아쉬운 점은 무엇인가요?`, esc(o.cons))}
    ${qa(`${n}는 어떤 여행자에게 맞나요?`, esc(o.for))}
   </dl></section>
   <div class="wxlinks">${stayA(c,`${cn} 숙소 추천<i> →</i>`,"btn ghost")}${stayA(c,`예약 방법<i> →</i>`,"btn ghost","booking")}</div>
  </div>`;
}
V.stay = function(){
  const c = STAY_CITIES.includes(st.city) ? st.city : "";
  const show = stayShowHotels();
  const tabs = stayTabList(), t = tabs.some(x=>x[0]===st.sub) ? st.sub : "";
  const nb0 = stayNb(c, st.sub); if(nb0) return stayNbPage(c, nb0);
  const bc=(i,h)=>`<span itemprop="itemListElement" itemscope itemtype="https://schema.org/ListItem">${h.replace("<a ",'<a itemprop="item" ').replace(/>([^<]*)<\/a>$/,'><span itemprop="name">$1</span></a>')}<meta itemprop="position" content="${i}"></span>`;
  const note = `<p class="sisrc">숙소 정보와 요금은 바뀔 수 있어요. 예약 전에 숙소 페이지에서 다시 확인하세요.</p>`;
  const booking = `<section id="booking">${tripDeal()}${stayList("예약 사이트 고르기", STAY_SITES)}</section>${stayList("예약할 때 꼭 확인할 것", STAY_CHECK)}${stayList("숙소 종류", STAY_TYPES)}${((window.I18N&&window.I18N.lang)||"ko")==="ko"?stayList("캡슐호텔 예약 전에 알아 둘 점", STAY_CAPSULE):""}`;
  if(!c){
    const sec = (GUIDE.secs||[]).find(x=>x.key==="stay");
    let body;
    if(t==="hotels") body = `${tripBox(tripAll())}${STAY_CITIES.map(k=>{ const hs=HOTELS.filter(h=>h.city===k); return hs.length?`<section class="stsec"><h3 class="sgh"><span>${esc(CITIES[k].ko)}</span></h3>
        <div class="hminis">${hs.map(hotelMini).join("")}</div><p class="stmore">${stayA(k,`${esc(CITIES[k].ko)} 추천 숙소 자세히 보기<i> →</i>`,"more","hotels")}</p></section>`:""; }).join("")}${STAY_AD}`;
    else if(t==="booking") body = booking;
    else body = `<nav class="wxmon stjump">${STAY_CITIES.map(k=>`<a href="#st-${k}" data-stjump="${k}">${esc(CITIES[k].ko)}</a>`).join("")}</nav>
     ${sec?stayList(esc(sec.blocks[0].h), sec.blocks[0].items):""}
     ${STAY_CITIES.map(k=>{ const a=stayAreas(k);
       return `<section class="stsec" id="st-${k}"><h3 class="sgh"><span>${esc(a.h||CITIES[k].ko)}</span></h3>${a.sub?`<p class="stsub">${esc(a.sub)}</p>`:""}
        <div class="stgrid">${a.opts.map((o,i)=>stayAreaCardC(o,i,0,k)).join("")}</div>
        <button type="button" class="stxbtn" data-sttog="${k}"><span class="o">장단점 펼쳐 보기</span><span class="c">장단점 접기</span></button>
        <p class="stmore">${stayA(k,`${esc(CITIES[k].ko)} 숙소 자세히 보기<i> →</i>`,"more")}</p></section>`; }).join("")}`;
    return `<div class="wx">
     <div class="ghead"><h2>일본 숙소 추천과 예약 방법</h2><p>${esc(sec?sec.lead:"")}</p></div>${typeof hsBox==="function"?hsBox(""):""}${typeof kcpBox==="function"?kcpBox(["hotel"])+tcpBox(["hotel","stay3"])+mcpBox(["stay"]):""}
     ${subTabs(tabs,t)}
     ${body}
     ${note}
    </div>`;
  }
  const a = stayAreas(c), hs = HOTELS.filter(h=>h.city===c), n = esc(CITIES[c].ko);
  const qa=(q,x)=>`<div class="faqi" itemscope itemprop="mainEntity" itemtype="https://schema.org/Question"><dt itemprop="name">${q}</dt><dd itemscope itemprop="acceptedAnswer" itemtype="https://schema.org/Answer"><div itemprop="text">${x}</div></dd></div>`;
  let body, faq = "";
  if(t==="hotels") body = `${hs.length?`<div class="hgrid">${hs.map(hotelCard).join("")}</div>`:(tripCity(c).length?"":`<p class="stsub">추천 숙소를 준비하고 있어요.</p>`)}${tripBox(tripCity(c))}${hs.length||tripCity(c).length?STAY_AD:""}`;
  else if(t==="booking"){ body = booking; faq = qa(`숙소 예약할 때 무엇을 확인해야 하나요?`, STAY_CHECK.slice(0,3).map(x=>`<span>${esc(x)}</span>`).join(" ")); }
  else { body = `<div class="stgrid">${a.opts.map(o=>stayAreaCard(o,c)).join("")}</div>`; faq = qa(`${n}에서는 어느 동네에 묵는 게 좋나요?`, a.opts.map(o=>`<span><b>${esc(o.name)}</b>: <span>${esc(o.for)}</span></span>`).join(" / ")); }
  return `<div class="wx">
   <nav class="wxcrumb" itemscope itemtype="https://schema.org/BreadcrumbList">${bc(1,stayA("all","일본 숙소 추천과 예약 방법"))}</nav>
   <div class="ghead"><h2>${n} 숙소 추천</h2><p>${esc(a.sub)}</p></div>${typeof hsBox==="function"?hsBox(c):""}${typeof kcpBox==="function"?kcpBox(["hotel"])+tcpBox(["hotel","stay3"])+mcpBox(["stay"]):""}
   ${stayChips(c,t)}
   ${subTabs(tabs,t)}
   ${t===""&&typeof stayNote==="function"?stayNote(c,""):""}
   <h3 class="sgh"><span>${esc((tabs.find(x=>x[0]===t)||tabs[0])[1])}</span></h3>
   ${body}
   ${faq?`<section class="gblk faq" itemscope itemtype="https://schema.org/FAQPage"><h4>자주 묻는 질문</h4><dl>${faq}</dl></section>`:""}
   ${t===""&&typeof apLinks==="function"?apLinks([c]):""}
   <div class="wxlinks">${tabs.filter(x=>x[0]!==t).map(x=>stayA(c,`${esc(x[1])}<i> →</i>`,"btn ghost",x[0])).join("")}</div>
  </div>`;
};
/*STAY_END*/
