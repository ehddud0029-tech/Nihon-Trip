/* 할인·예약 모음: deals/ (전체) · deals/stay/ · deals/attractions/ · deals/tours/ · deals/esim/ (i18n_work/patch_deals.py)
   제휴 링크만 모은 페이지라 한국어·영어에서만 보여요(메뉴도 숨김). 검색에서는 뺌(index_rules.py).
   '할인' 문구는 2026-12-05 링크 페이지에서 할인 표시를 확인한 곳에만: Trip.com 호텔 목록(특별 할인 N%)·호텔 특가 페이지(최대 80%)·마이리얼트립 eSIM(전 상품 특가). 투어·입장권은 '최저가 보기'. */
const DEAL_TABS = [["","전체"],["stay","숙소"],["attractions","어트랙션·입장권"],["tours","투어·체험"],["esim","eSIM"]];
const DEAL_ATTR = ["disney","usj","teamlab","shibuyasky","churaumi","amazing","hakone"];
const DEAL_TOURS = ["fuji","kyotonara","kimono","biei","otaru","shirakawago","yufuin","miyajima","naoshima","snorkel"];
const DEAL_ESIM = "https://myrealt.rip/10FBq6a";
const dealOn = () => ["ko","en"].includes((window.I18N&&window.I18N.lang)||"ko");
const dealA = (u, inner, cls) => `<a class="${cls||"dlc"}" href="${u}" target="_blank" rel="sponsored noopener">${inner}</a>`;
function dealTour(k, kind){
  const t = typeof AD_T!=="undefined" && AD_T[k]; if(!t) return "";
  return dealA(adUrl(t[0]), `<span class="dlk">${kind}</span><b>${esc(t[1])}</b><span class="dld">${esc(t[2])}</span><span class="dlgo">Trip.com에서 최저가 보기 →</span>`);
}
function dealStay(){
  const lang = (window.I18N&&window.I18N.lang)||"ko";
  const big = lang==="ko" && typeof TRIP_DEAL!=="undefined" ? dealA(TRIP_DEAL, `<span class="dlk">Trip.com 호텔 특가</span><b>기간 한정 호텔 특가 – 최대 80% 할인</b><span class="dld">Trip.com이 모아 둔 호텔 할인 상품이에요. 할인 폭과 수량은 상품마다 달라요.</span><span class="dlgo">할인 특가 보러 가기 →</span>`, "dlc dlbig") : "";
  const cities = typeof TRIP_LINKS!=="undefined" ? Object.values(TRIP_LINKS).flat() : [];
  const city = cities.map(([n,u])=>dealA(u, `<span class="dlk">숙소 · Trip.com</span><b>${esc(n)} 숙소</b><span class="dld">날짜를 고르면 여러 호텔 요금을 한 번에 비교할 수 있어요.</span><span class="dlgo">할인가로 숙소 예약하기 ↗</span>`)).join("");
  const mrt = typeof HOTELS!=="undefined" ? HOTELS.map(h=>dealA(h.url, `<span class="dlk">추천 숙소 · 마이리얼트립</span><b>${esc(h.ko)}</b><span class="dld">${esc(CITIES[h.city]?CITIES[h.city].ko:"")} · ${esc(h.st||h.area||"")}</span><span class="dlgo">마이리얼트립에서 가격 보기 →</span>`)).join("") : "";
  return `${big?`<div class="dlgrid one">${big}</div>`:""}
   <h4 class="dlh">도시별 호텔 할인</h4><div class="dlgrid">${city}</div>
   ${mrt?`<h4 class="dlh">역 가까운 추천 숙소</h4><div class="dlgrid">${mrt}</div>`:""}
   <p class="dlmore"><a href="${ROUTED?window.NT_BASE+LPRE+"stay/":"#stay"}" data-view="stay">지역별로 묵기 좋은 동네 비교하기 →</a></p>`;
}
function dealEsim(){
  return `<div class="dlgrid one">${dealA(DEAL_ESIM, `<span class="dlk">eSIM · 마이리얼트립</span><b>일본 eSIM – 전 상품 특가</b><span class="dld">QR을 찍으면 바로 개통돼요. 기기를 들고 다니거나 반납할 필요가 없고, 한국 번호도 그대로 켜 둘 수 있어요. eSIM을 지원하는 휴대폰만 쓸 수 있어요.</span><span class="dlgo">특가로 eSIM 사기 →</span>`, "dlc dlbig")}</div>
   <p class="dlmore"><a href="${ROUTED?window.NT_BASE+LPRE+"guide/connect/":"#guide"}">eSIM·포켓와이파이·유심·로밍 비교 보기 →</a></p>`;
}
V.deals = function(){
  if(!dealOn()) return `<div class="wx"><div class="ghead"><h2>할인·예약 모음</h2><p>이 페이지는 한국어·영어에서만 볼 수 있어요.</p></div></div>`;
  const t = DEAL_TABS.some(x=>x[0]===st.sub) ? st.sub : "";
  const sec = (k, h, body) => `<section class="dlsec" id="dl-${k}"><h3 class="sgh"><span>${h}</span></h3>${body}</section>`;
  const S = {
    stay: () => sec("stay","숙소", dealStay()),
    attractions: () => sec("attractions","어트랙션·입장권", `<div class="dlgrid">${DEAL_ATTR.map(k=>dealTour(k,["amazing","hakone"].includes(k)?"교통·관광 패스":"입장권")).join("")}</div>`),
    tours: () => sec("tours","투어·체험", `<div class="dlgrid">${DEAL_TOURS.map(k=>dealTour(k,k==="kimono"||k==="snorkel"?"체험":"투어")).join("")}</div>`),
    esim: () => sec("esim","eSIM", dealEsim()),
  };
  const body = t ? S[t]() : ["stay","attractions","tours","esim"].map(k=>S[k]()).join("");
  return `<div class="wx deals">
   <div class="ghead"><h2>할인·예약 모음 – 숙소·입장권·투어·eSIM</h2><p>일본 여행에서 미리 예약하면 좋은 숙소, 테마파크·전망대 입장권, 근교 투어, eSIM을 한곳에 모았어요. 가격과 할인은 예약 날짜와 상품마다 달라서 링크한 페이지에서 꼭 확인하세요.</p></div>
   <p class="adnote dltop"><b>광고</b> 제휴 링크예요. 이 링크로 예약하면 Go Nihon Trip이 수수료를 받을 수 있고, 가격은 같아요.</p>
   ${subTabs(DEAL_TABS, t)}
   ${body}
   <p class="sisrc">2026년 12월 5일 기준이에요. 할인 표시는 Trip.com 호텔·마이리얼트립 eSIM 페이지에서 확인했고, 투어·입장권은 Trip.com 검색 결과의 최저가로 연결돼요.</p>
  </div>`;
};
