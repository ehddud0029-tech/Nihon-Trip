/* 할인·예약 모음: deals/ (전체) · deals/stay/ · deals/attractions/ · deals/tours/ · deals/esim/ (i18n_work/patch_deals.py)
   제휴 링크만 모은 페이지라 한국어·영어에서만 보여요(메뉴도 숨김). 검색에서는 뺌(index_rules.py).
   '할인' 문구는 2026-12-05 링크 페이지에서 할인 표시를 확인한 곳에만: Trip.com 호텔 목록(특별 할인 N%)·호텔 특가 페이지(최대 80%)·마이리얼트립 eSIM(전 상품 특가). 투어·입장권은 '최저가 보기'. */
const DEAL_TABS = [["","전체"],["stay","숙소"],["attractions","어트랙션·입장권"],["tours","투어·체험"],["pkg","패키지 여행"],["esim","eSIM"]];
/* 패키지 여행(네이버 여행 커넥트, 2026-12-12 사용자 요청): 한국 출발 상품이라 한국어에서만 탭·경로가 생겨요. */
const dealKo = () => ((window.I18N&&window.I18N.lang)||"ko")==="ko";
const dealTabs = () => dealKo() ? DEAL_TABS : DEAL_TABS.filter(x=>x[0]!=="pkg");
/* 품목 탭 안에서 지역(도시)별로 걸러 보기: st.dcity (2026-12-05, 사용자 요청). 지역 버튼은 그 탭에 상품이 있는 도시만. */
const DEAL_ATTR = ["disney","usj","teamlab","shibuyasky","skytree","harrypotter","sanrio","kaiyukan","harukas","umedasky","churaumi","okinawaworld","fukuokatower","huistenbosch","asahiyama","legoland","amazing","jrkansai","subway","skyliner","rapit","hakone"];
const DEAL_PASS = ["amazing","jrkansai","subway","skyliner","rapit","hakone"];
const DEAL_TOURS = ["fuji","nikko","kamakura","kyotonara","arashiyama","kimono","biei","otaru","noboribetsu","yufuin","aso","kouri","whale","snorkel","ghibli","shirakawago","miyajima","naoshima"];
const DEAL_EXP = ["kimono","snorkel","whale"];
const DEAL_CITY = {disney:"tokyo",teamlab:"tokyo",shibuyasky:"tokyo",skytree:"tokyo",harrypotter:"tokyo",sanrio:"tokyo",subway:"tokyo",skyliner:"tokyo",hakone:"tokyo",fuji:"tokyo",nikko:"tokyo",kamakura:"tokyo",
  usj:"osaka",kaiyukan:"osaka",harukas:"osaka",umedasky:"osaka",amazing:"osaka",jrkansai:"osaka",rapit:"osaka",kyotonara:"osaka",arashiyama:"osaka",kimono:"osaka",
  fukuokatower:"fukuoka",huistenbosch:"fukuoka",yufuin:"fukuoka",aso:"fukuoka",asahiyama:"hokkaido",biei:"hokkaido",otaru:"hokkaido",noboribetsu:"hokkaido",
  churaumi:"okinawa",okinawaworld:"okinawa",kouri:"okinawa",whale:"okinawa",snorkel:"okinawa",legoland:"nagoya",ghibli:"nagoya",shirakawago:"nagoya",miyajima:"hiroshima",naoshima:"shikoku"};
const DEAL_CITIES = ["tokyo","osaka","fukuoka","hokkaido","okinawa","nagoya","hiroshima","shikoku"];
const DEAL_ESIM = "https://myrealt.rip/10FBq6a";
/* 네이버 여행 커넥트 링크(브랜드커넥트에서 발급, 2026-12-12). 링크 클릭 후 24시간 안에 네이버 패키지 상품을 예약하면 실적(패키지 3%, 가이드 투어 5%).
   가격·출발일은 자주 바뀌어 숫자는 적지 않아요. 확인 당시 네 상품 모두 할인 표시(5%)가 있었어요. */
const DEAL_PKG = [
  {city:"fukuoka", u:"https://naver.me/xNpwzufs", n:"후쿠오카 3일 – 힐튼 1박 + 료칸 1박", d:"유후인·벳푸·다자이후를 도는 2박 3일 패키지예요. 하루는 온천 료칸에서 묵어요.", t:"해외 패키지 · 2박 3일"},
  {city:"fukuoka", u:"https://naver.me/x4lg7DqW", n:"규슈 3일 – 후쿠오카·구마모토·아소·유후인·벳푸", d:"온천 료칸(가족탕)과 특식이 들어간 2박 3일 규슈 일주 패키지예요.", t:"해외 패키지 · 2박 3일"},
  {city:"osaka", u:"https://naver.me/FTdlyNKd", n:"오사카 3일 – 교토·고베·오사카 풀패키지", d:"교토 기모노 숲, 고베 야경, 오사카성·도톤보리를 도는 2박 3일 패키지예요. 온천 호텔에서 묵어요.", t:"해외 패키지 · 2박 3일"},
  {city:"hokkaido", u:"https://naver.me/Gi03MzIl", n:"삿포로 4일 – 후라노·비에이·오타루·노보리베츠", d:"부산 출발 3박 4일 홋카이도 일주 패키지예요. 스노우 래프팅과 온천 호텔이 들어 있어요.", t:"해외 패키지 · 3박 4일 · 부산 출발"},
];
const DEAL_PKG_NOTE = "이 포스팅은 네이버 여행 커넥트 활동의 일환으로, 예약 발생 시 수수료를 제공받습니다.";
const dealOn = () => ["ko","en"].includes((window.I18N&&window.I18N.lang)||"ko");
const dealA = (u, inner, cls) => `<a class="${cls||"dlc"}" href="${u}" target="_blank" rel="sponsored noopener">${inner}</a>`;
const dealK = (kind, c) => `<span class="dlk"><span>${kind}</span>${c&&CITIES[c]?`<span class="dlcy">${esc(CITIES[c].ko)}</span>`:""}</span>`;
const dealCy = c => !st.dcity || !c || c===st.dcity;
function dealTour(k, kind){
  const t = typeof AD_T!=="undefined" && AD_T[k]; if(!t) return "";
  return dealA(adUrl(t[0]), `${dealK(kind, DEAL_CITY[k])}<b>${esc(t[1])}</b><span class="dld">${esc(t[2])}</span><span class="dlgo">Trip.com에서 최저가 보기 →</span>`);
}
const dealTripCities = () => typeof TRIP_LINKS!=="undefined" ? DEAL_CITIES.filter(c=>TRIP_LINKS[c]).flatMap(c=>TRIP_LINKS[c].map(x=>[c,...x])) : [];
const dealHotels = () => typeof HOTELS!=="undefined" ? HOTELS : [];
/* 탭별로 상품이 있는 도시 */
function dealCitiesOf(t){
  const ks = t==="attractions" ? DEAL_ATTR : t==="tours" ? DEAL_TOURS : t==="stay"||t==="pkg" ? [] : t==="esim" ? null : DEAL_ATTR.concat(DEAL_TOURS);
  if(ks===null) return [];
  const set = new Set(ks.map(k=>DEAL_CITY[k]));
  if(t==="stay"||!t){ dealTripCities().forEach(x=>set.add(x[0])); dealHotels().forEach(h=>set.add(h.city)); }
  if((t==="pkg"||!t)&&dealKo()) DEAL_PKG.forEach(p=>set.add(p.city));
  return DEAL_CITIES.filter(c=>set.has(c));
}
function dealCityBar(t){
  const cs = dealCitiesOf(t); if(!cs.length) return "";
  const b = (k,l) => `<button type="button" class="chip" data-dlcity="${k}" aria-pressed="${(st.dcity||"")===k}">${esc(l)}</button>`;
  return `<div class="hometo dlcities" role="group" aria-label="지역 선택">${b("","전체")}${cs.map(c=>b(c,CITIES[c].ko)).join("")}</div>`;
}
const dealNone = `<p class="dlnone">이 지역 상품은 아직 없어요. 다른 지역을 골라 보세요.</p>`;
function dealStay(){
  const lang = (window.I18N&&window.I18N.lang)||"ko";
  const big = lang==="ko" && typeof TRIP_DEAL!=="undefined" ? dealA(TRIP_DEAL, `<span class="dlk">Trip.com 호텔 특가</span><b>기간 한정 호텔 특가 – 최대 80% 할인</b><span class="dld">Trip.com이 모아 둔 호텔 할인 상품이에요. 할인 폭과 수량은 상품마다 달라요.</span><span class="dlgo">할인 특가 보러 가기 →</span>`, "dlc dlbig") : "";
  const city = dealTripCities().filter(x=>dealCy(x[0])).map(([c,n,u])=>dealA(u, `${dealK("숙소 · Trip.com", c)}<b>${esc(n)} 숙소</b><span class="dld">날짜를 고르면 여러 호텔 요금을 한 번에 비교할 수 있어요.</span><span class="dlgo">할인가로 숙소 예약하기 ↗</span>`)).join("");
  const mrt = dealHotels().filter(h=>dealCy(h.city)).map(h=>dealA(h.url, `${dealK("추천 숙소 · 마이리얼트립", h.city)}<b>${esc(h.ko)}</b><span class="dld">${esc(h.st||h.area||"")}</span><span class="dlgo">마이리얼트립에서 가격 보기 →</span>`)).join("");
  return `${big?`<div class="dlgrid one">${big}</div>`:""}
   ${city?`<h4 class="dlh">도시별 호텔 할인</h4><div class="dlgrid">${city}</div>`:""}
   ${mrt?`<h4 class="dlh">역 가까운 추천 숙소</h4><div class="dlgrid">${mrt}</div>`:""}
   ${!city&&!mrt?dealNone:""}
   <p class="dlmore"><a href="${ROUTED?window.NT_BASE+LPRE+"stay/":"#stay"}" data-view="stay">지역별로 묵기 좋은 동네 비교하기 →</a></p>`;
}
function dealList(ks, kindOf){
  const l = ks.filter(k=>dealCy(DEAL_CITY[k])).map(k=>dealTour(k, kindOf(k))).join("");
  return l ? `<div class="dlgrid">${l}</div>` : dealNone;
}
function dealPkg(){
  const l = DEAL_PKG.filter(p=>dealCy(p.city)).map(p=>dealA(p.u, `${dealK("패키지 · 네이버 여행", p.city)}<b>${esc(p.n)}</b><span class="dld">${esc(p.d)}</span><span class="dld dlt">${esc(p.t)}</span><span class="dlgo">네이버에서 출발일·가격 보기 →</span>`)).join("");
  return `<p class="dld dlpi">항공·숙소·일정이 묶인 한국 출발 패키지예요. 출발일마다 가격과 남은 자리가 달라서 네이버 여행 상품 페이지에서 확인하세요.</p>
   ${l?`<div class="dlgrid">${l}</div>`:dealNone}
   <p class="adnote dlnv">${DEAL_PKG_NOTE}</p>`;
}
function dealEsim(){
  return `<div class="dlgrid one">${dealA(DEAL_ESIM, `<span class="dlk">eSIM · 마이리얼트립</span><b>일본 eSIM – 전 상품 특가</b><span class="dld">QR을 찍으면 바로 개통돼요. 기기를 들고 다니거나 반납할 필요가 없고, 한국 번호도 그대로 켜 둘 수 있어요. eSIM을 지원하는 휴대폰만 쓸 수 있어요.</span><span class="dlgo">특가로 eSIM 사기 →</span>`, "dlc dlbig")}</div>
   <p class="dlmore"><a href="${ROUTED?window.NT_BASE+LPRE+"guide/connect/":"#guide"}">eSIM·포켓와이파이·유심·로밍 비교 보기 →</a></p>`;
}
V.deals = function(){
  if(!dealOn()) return `<div class="wx"><div class="ghead"><h2>할인·예약 모음</h2><p>이 페이지는 한국어·영어에서만 볼 수 있어요.</p></div></div>`;
  const t = dealTabs().some(x=>x[0]===st.sub) ? st.sub : "";
  if(st.dcity && !dealCitiesOf(t).includes(st.dcity)) st.dcity = "";
  const sec = (k, h, body) => `<section class="dlsec" id="dl-${k}"><h3 class="sgh"><span>${h}</span></h3>${body}</section>`;
  const S = {
    stay: () => sec("stay","숙소", dealStay()),
    attractions: () => sec("attractions","어트랙션·입장권", dealList(DEAL_ATTR, k=>DEAL_PASS.includes(k)?"교통·관광 패스":"입장권")),
    tours: () => sec("tours","투어·체험", dealList(DEAL_TOURS, k=>DEAL_EXP.includes(k)?"체험":"투어")),
    pkg: () => sec("pkg","패키지 여행", dealPkg()),
    esim: () => sec("esim","eSIM", dealEsim()),
  };
  const body = t ? S[t]() : ["stay","attractions","tours",...(dealKo()?["pkg"]:[]),"esim"].map(k=>S[k]()).join("");
  return `<div class="wx deals">
   <div class="ghead"><h2>할인·예약 모음 – 숙소·입장권·투어·${dealKo()?"패키지·":""}eSIM</h2><p>일본 여행에서 미리 예약하면 좋은 숙소, 테마파크·전망대 입장권, 근교 투어, ${dealKo()?"패키지 여행, ":""}eSIM을 한곳에 모았어요. 가격과 할인은 예약 날짜와 상품마다 달라서 링크한 페이지에서 꼭 확인하세요.</p></div>
   <p class="adnote dltop"><b>광고</b> 제휴 링크예요. 이 링크로 예약하면 Go Nihon Trip이 수수료를 받을 수 있고, 가격은 같아요.</p>
   ${subTabs(dealTabs(), t)}
   ${dealCityBar(t)}
   ${!t&&!st.dcity&&typeof mrtDeals==="function"?mrtDeals():""}
   ${body}
   <p class="sisrc">2026년 12월 5일 기준이에요. 할인 표시는 Trip.com 호텔·마이리얼트립 eSIM 페이지에서 확인했고, 투어·입장권은 Trip.com 검색 결과의 최저가로 연결돼요.${dealKo()?" 패키지 여행은 2026년 12월 12일 네이버 여행 상품을 골랐어요.":""}</p>
  </div>`;
};
document.addEventListener("click", e=>{ const b=e.target.closest("[data-dlcity]"); if(!b) return; e.preventDefault(); st.dcity=b.dataset.dlcity; render(); });
