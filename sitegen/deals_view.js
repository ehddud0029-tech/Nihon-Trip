/* 할인·예약 모음: deals/ (전체) · deals/stay/ · deals/attractions/ · deals/tours/ · deals/esim/ (i18n_work/patch_deals.py)
   제휴 링크만 모은 페이지라 한국어·영어에서만 보여요(메뉴도 숨김). 검색에서는 뺌(index_rules.py).
   '할인' 문구는 2026-12-05 링크 페이지에서 할인 표시를 확인한 곳에만: Trip.com 호텔 목록(특별 할인 N%)·호텔 특가 페이지(최대 80%)·마이리얼트립 eSIM(전 상품 특가). 투어·입장권은 '최저가 보기'. */
const DEAL_TABS = [["","전체"],["stay","숙소"],["attractions","어트랙션·입장권"],["tours","투어·체험"],["air","항공권·배편"],["pkg","패키지 여행"],["esim","eSIM"]];
/* 패키지 여행(네이버 여행 커넥트, 2026-12-12 사용자 요청): 한국 출발 상품이라 한국어에서만 탭·경로가 생겨요. */
const dealKo = () => ((window.I18N&&window.I18N.lang)||"ko")==="ko";
const dealTabs = () => dealKo() ? DEAL_TABS : DEAL_TABS.filter(x=>x[0]!=="pkg"&&x[0]!=="air");
/* 품목 탭 안에서 지역(도시)별로 걸러 보기: st.dcity (2026-12-05, 사용자 요청). 지역 버튼은 그 탭에 상품이 있는 도시만. */
const DEAL_ATTR = ["disney","usj","teamlab","shibuyasky","skytree","harrypotter","sanrio","kaiyukan","harukas","umedasky","churaumi","okinawaworld","fukuokatower","huistenbosch","asahiyama","legoland","amazing","jrkansai","subway","skyliner","rapit","hakone"];
const DEAL_PASS = ["amazing","jrkansai","subway","skyliner","rapit","hakone"];
const DEAL_TOURS = ["fuji","nikko","kamakura","kyotonara","arashiyama","kimono","biei","otaru","bieiwinter","shikotsu","sapporoski","noboribetsu","yufuin","aso","kouri","whale","snorkel","ghibli","shirakawago","miyajima","naoshima"];
const DEAL_EXP = ["kimono","snorkel","whale"];
const DEAL_CITY = {disney:"tokyo",teamlab:"tokyo",shibuyasky:"tokyo",skytree:"tokyo",harrypotter:"tokyo",sanrio:"tokyo",subway:"tokyo",skyliner:"tokyo",hakone:"tokyo",fuji:"tokyo",nikko:"tokyo",kamakura:"tokyo",
  usj:"osaka",kaiyukan:"osaka",harukas:"osaka",umedasky:"osaka",amazing:"osaka",jrkansai:"osaka",rapit:"osaka",kyotonara:"osaka",arashiyama:"osaka",kimono:"osaka",
  fukuokatower:"fukuoka",huistenbosch:"fukuoka",yufuin:"fukuoka",aso:"fukuoka",asahiyama:"hokkaido",biei:"hokkaido",otaru:"hokkaido",noboribetsu:"hokkaido",bieiwinter:"hokkaido",shikotsu:"hokkaido",sapporoski:"hokkaido",
  churaumi:"okinawa",okinawaworld:"okinawa",kouri:"okinawa",whale:"okinawa",snorkel:"okinawa",legoland:"nagoya",ghibli:"nagoya",shirakawago:"nagoya",miyajima:"hiroshima",naoshima:"shikoku"};
const DEAL_CITIES = ["tokyo","osaka","fukuoka","hokkaido","okinawa","nagoya","hiroshima","shikoku"];
const DEAL_ESIM = "https://myrealt.rip/10FBq6a";
/* 네이버 여행 커넥트 링크(브랜드커넥트에서 발급, 2026-12-12·12-15). 사진(img)은 각 상품 페이지 대표 사진(og:image, pkgtour-phinf.pstatic.net) – 그 상품 카드에만, 그 상품 링크와 함께 써요.
   2026-12-15: 투어·티켓의 가이드 투어(투어비스·유투어 등)는 크리에이터 도구에서 '링크 발급 대상 아님'이라 넣지 않았어요. 여기어때 판매 패키지도 대상 아님. 링크 클릭 후 24시간 안에 네이버 패키지 상품을 예약하면 실적(패키지 3%, 가이드 투어 5%).
   가격·출발일은 자주 바뀌어 숫자는 적지 않아요. */
const PKG_IMG = "https://pkgtour-phinf.pstatic.net/";
const DEAL_PKG = [
  {city:"tokyo", u:"https://naver.me/xdMOKD8I", img:"MjAyNjEwMjBfMTM5/MDAxNzkyNDcxMTIzNDM2.nuef_IS3GwNfqBFb63PtGxvdGQiCIgvnFh2W4wDHDZgg.KbsCdaHkMylfyGII1vPAqXUMGQ1YGTds3YFXVfS5wfQg.JPEG/82fb4d400243598d74ee72e484866eb0.tn.900x657.jpg?type=w1280_jpg", n:"도쿄 4일 – 시내 호텔 3연박 + 1일 자유", d:"시내 호텔에서 3박 연속 묵고, 하루는 자유 일정이나 하코네·요코하마 관광 중에서 골라요. 시부야·하라주쿠도 들러요.", t:"해외 패키지 · 3박 4일 · 세미패키지"},
  {city:"tokyo", u:"https://naver.me/IGsXf64B", img:"MjAyNjAzMTdfMTE5/MDAxNzczNzMyMzQ2MTYx.5kl7-gCJ2uZnin-7DPMfY2f7i3HfFtMlDl40JMUzAQAg.6UrmnP9YW-GpxPp2D3WVnYH_RhRryE8tVKenzm7g5pgg.JPEG/38601769.jpg?type=w1280_jpg", n:"도쿄·시즈오카·하코네 4일 – 후지산·온천 호텔", d:"도쿄와 시즈오카·하코네를 돌며 후지산을 보는 3박 4일 패키지예요. 온천 호텔에서 묵는 날이 있어요.", t:"해외 패키지 · 3박 4일"},
  {city:"osaka", u:"https://naver.me/FTdlyNKd", img:"MjAyNjExMTNfMTY4/MDAxNzk0NDk4MzEyOTAx.HMzBEz5m_acwWByLMEJMQa5QD2Co0whSrMytY13BLU4g.UTqZG8ZRmUr6KVJnpZhoYluN-W__Liyr-NOzGvlGdN8g.PNG/1794468294732_%EA%B3%A0%EB%B2%A0%2B%ED%95%AD%EA%B5%AC%EC%9D%98%2B%EB%B3%84%EB%B9%9B%2B%EC%95%BC%EA%B2%BD%2Bpanorama%2B%282%29-1.png?type=w1280_jpg", n:"오사카 3일 – 교토·고베·오사카 풀패키지", d:"교토 기모노 숲, 고베 야경, 오사카성·도톤보리를 도는 2박 3일 패키지예요. 온천 호텔에서 묵어요.", t:"해외 패키지 · 2박 3일"},
  {city:"osaka", u:"https://naver.me/GfrW7dBG", img:"MjAyNjAzMDVfMTc1/MDAxNzcyNzE1NTc2ODA4.-WXBMeZv2xj7Uvb6XcRy_h-m3ymqJ7obkTPnafqnmJMg.RIYugjbeikyuipiiRyrg2vzmO1O0F-VERketrxs3gIUg.JPEG/1900700.jpg?type=w1280_jpg", n:"오사카 4일 – 시내 호텔 3연박, 매일 밤 온천", d:"시내 호텔에 3박 연속 묵으며 오사카·교토·고베·나라를 도는 패키지예요. 매일 밤 온천과 주류 무제한, 가이드 팁 포함. 유니버설 스튜디오를 고를 수 있어요.", t:"해외 패키지 · 3박 4일"},
  {city:"fukuoka", u:"https://naver.me/xNpwzufs", img:"MjAyNjA5MThfMjIx/MDAxNzg5NjkxMjI3Njc3.eveCIS4WwbiW1pnwjcxs7WBX-a-QStJluoeLGBDfla4g.x7aIax8SmmJs2QmHPrItyLXVQNjtSEtzG0klZJzCeVEg.PNG/f98b7db137a2cc22e3cf5c9fb6964954.tn.900x657.png?type=w1280_jpg", n:"후쿠오카 3일 – 힐튼 1박 + 료칸 1박", d:"유후인·벳푸·다자이후를 도는 2박 3일 패키지예요. 하루는 온천 료칸에서 묵어요.", t:"해외 패키지 · 2박 3일"},
  {city:"fukuoka", u:"https://naver.me/x4lg7DqW", img:"MjAyNjA4MDZfODYg/MDAxNzg2MDAwNzQ3NzAw.FygIAUrKKUNrBc4PMuMo7oiDcuuojc5ZJXO5voWUqW4g.x5846cxsXpW39Qw1FHLnCTdRHamXUJEm-5R6eqOg9JAg.PNG/638546979801896949.png?type=w1280_jpg", n:"규슈 3일 – 후쿠오카·구마모토·아소·유후인·벳푸", d:"온천 료칸(가족탕)과 특식이 들어간 2박 3일 규슈 일주 패키지예요.", t:"해외 패키지 · 2박 3일"},
  {city:"hokkaido", u:"https://naver.me/Gi03MzIl", img:"MjAyNjAzMDdfMTAz/MDAxNzcyODQyNzY5OTY4.ihB2K4W2AObPXKLhu1deyq5Bg5xkMk251uhAFLMlekIg.ZgHJyehrKSvZH4chZo4t3pz-4DmXyx4VfzSmNM1huuUg.JPEG/071a159cc31fe9da7895ef76000fcaf2.tn.900x657.jpg?type=w1280_jpg", n:"삿포로 4일 – 후라노·비에이·오타루·노보리베츠", d:"부산 출발 3박 4일 홋카이도 일주 패키지예요. 스노우 래프팅과 온천 호텔이 들어 있어요.", t:"해외 패키지 · 3박 4일 · 부산 출발"},
  {city:"hokkaido", u:"https://naver.me/FmGyCTHr", img:"MjAyNjEwMDJfNyAg/MDAxNzkwOTM5NzEzODQx.hqehZg5CuuSsC7s7fpE631cn6flVbwAtiwDz2qQfWWog.M47XtmlynpN8INTNSsF3PMdTteXB3UVu9KUoWQBMuhwg.PNG/1996748.png?type=w1280_jpg", n:"홋카이도 4일 – 온천 2박 + 시내 스파 1박", d:"비에이·오비히로를 도는 3박 4일 패키지예요. 가이드 팁, 게 뷔페, 주류 무제한이 들어 있어요.", t:"해외 패키지 · 3박 4일"},
  {city:"okinawa", u:"https://naver.me/FCZm6YPP", img:"MjAyNjA5MThfMTgw/MDAxNzg5NzE1MDg3MDIz.pcmDd_1mhdgLnafgo3KC_mzU2Kh_aoACFZa4cs8epBUg.PAipaUR0HiN-lFw0f5fdMHW07rc0LJdqqag1xQ0nB4gg.JPEG/65ab28133316bcf71a3dae0ac11dfb6f.tn.900x657.jpg?type=w1280_jpg", n:"오키나와 4일 – 리조트 숙박 + 1일 자유", d:"그랜드 머큐어 잔파 비치 리조트에 묵는 3박 4일 패키지예요. 하루는 자유 일정이고 대욕장·라운지·디너 뷔페·주류 무제한이 들어 있어요. 선택 관광은 없어요.", t:"해외 패키지 · 3박 4일 · 세미패키지"},
  {city:"nagoya", u:"https://naver.me/x1ubFQ9i", img:"MjAyNjExMjdfOTUg/MDAxNzk1NzA3ODI1NTU0.Rchp9rIalJyQyx_6h9TO0ToCC7ztJU6WE9MW0mblY_4g.ud8WbwNzZ78cq1pPFcM4TP9HMhB9Pa9dNl2Yidxay9gg.PNG/1795665941949_%EC%8B%A0%ED%98%B8%ED%83%80%EC%B9%B4%2B%EB%A1%9C%ED%94%84%EC%9B%A8%EC%9D%B4%2B%28%EA%B8%B0%ED%9A%8D%EC%A0%84%2B%EB%A9%94%EC%9D%B8%EC%82%AC%EC%A7%84%29.png?type=w1280_jpg", n:"나고야 4일 – 시라카와고 + 게로 온천", d:"눈 덮인 시라카와고 합장촌을 보고 일본 3대 온천 게로에서 묵는 3박 4일 패키지예요.", t:"해외 패키지 · 3박 4일"},
];
const DEAL_PKG_NOTE = "이 포스팅은 네이버 여행 커넥트 활동의 일환으로, 예약 발생 시 수수료를 제공받습니다.";
/* 마이리얼트립 인기 투어(사진 포함, 2026-12-13 사용자 요청): 파트너 실험실 '상품 사진 모음'에 있는 상품만 골랐어요(공급사가 사진 사용을 허락한 상품).
   사진은 그 상품 소개에만, 그 상품 링크(마이링크)와 함께 써야 해요 → 사진과 링크를 한 카드에 묶어 둠. 사진 주소는 상품 페이지 대표 사진(og:image).
   한국어 가이드 상품이라 한국어에서만 보여요. 가격·별점·후기 수는 바뀌니 적지 않아요. */
const MRT_IMG = "https://dry7pvlp22cox.cloudfront.net/mrt-images-prod/";
const DEAL_MRT = [
  {city:"tokyo", u:"https://myrealt.rip/1E5hN65", dup:["fuji"], img:"2026/05/20/XacJ/2lH5lwjrAQ.JPG",more:"2025/08/21/FZGn/NiCaPJv3Ey.jpg|2024/11/27/D2Ux/G1s12oFeFH.jpg", n:"후지산 하이라이트 포토스팟 일일 버스투어", d:"도쿄·신주쿠에서 출발해 후지산이 잘 보이는 곳을 도는 하루 버스투어예요. 한국어 가이드, 1명도 출발.", k:"투어"},
  {city:"tokyo", u:"https://myrealt.rip/1E5i6d2", dup:["kamakura"], img:"2026/02/09/n3uN/OdHjwXcmxO.jpg",more:"2026/08/20/6bbd/lcmaNBjiMr.jpg|2026/02/09/rO7b/85NK6be0qR.jpg", n:"가마쿠라 필수 명소 & 요코하마 1일 버스투어", d:"가마쿠라 명소와 요코하마를 하루에 도는 버스투어예요. 에노덴 티켓이 들어 있고 1명도 출발해요.", k:"투어"},
  {city:"osaka", u:"https://myrealt.rip/1E5i863", dup:["arashiyama"], img:"2024/11/26/7vx5/gjTXg0kIYx.jpg",more:"2024/07/02/0aFy/JSJQStcxVv.jpg|2024/07/02/NsVh/Nl0ITzz7Wb.jpg", n:"교토 버스투어 – 아라시야마·금각사·여우신사·청수사", d:"오사카에서 출발해 교토 대표 명소 네 곳을 하루에 도는 버스투어예요. 사진 촬영이 포함돼요.", k:"투어"},
  {city:"osaka", u:"https://myrealt.rip/1E5i914", img:"2024/05/22/omMG/E7hiK4FxrJ.jpg",more:"2024/05/22/eLEg/BX9uKJHPIo.jpg|2024/05/22/hKz5/j1I3frsglA.jpg", n:"나라·고베 버스투어 – 사슴공원·동대사·아리마 온천", d:"오사카에서 출발해 나라 사슴공원·동대사와 고베 아리마 온천을 도는 버스투어예요. 한국인 가이드.", k:"투어", diff:"아래 Trip.com '교토·나라 당일 투어'와 달리 교토 대신 고베(아리마 온천)에 가요."},
  {city:"fukuoka", u:"https://myrealt.rip/1E5iFa3", dup:["yufuin"], img:"2024/05/22/5xfV/hQxEnCgPDp.jpg",more:"2024/05/22/9elG/5yYsgQnBEZ.jpg|2024/05/22/uO7w/aqAFM3y401.jpg", n:"다자이후·유후인·벳푸 버스투어", d:"후쿠오카에서 매일 출발해 다자이후·유후인·벳푸를 도는 하루 버스투어예요. 입장료가 포함돼요.", k:"투어"},
  {city:"fukuoka", u:"https://myrealt.rip/1E5iG9e", img:"2026/01/26/7NTb/P3VsAjBR5i.jpg",more:"2026/03/18/izKh/gnNDhylU90.png|2025/05/14/lQQ9/miy7EjM5ll.jpg", n:"이토시마 반나절 버스투어", d:"후쿠오카 근교 바닷가 마을 이토시마를 반나절에 도는 버스투어예요. 한국인 가이드, 1명부터 출발.", k:"투어"},
  {city:"hokkaido", u:"https://myrealt.rip/1E5iH9e", dup:["biei"], img:"2026/12/09/Xx4E/3Xc8GSS0KL.jpg",more:"2026/09/30/eR9G/ntosB75edP.jpg|2026/09/30/WVny/hSi8l2mik4.jpg", n:"비에이·후라노 버스투어", d:"삿포로에서 출발해 비에이·후라노를 도는 하루 버스투어예요. 1명부터 출발.", k:"투어"},
  {city:"hokkaido", u:"https://myrealt.rip/1E5iI44", dup:["otaru"], img:"2026/12/09/uAu8/VzVUh55gj4.jpg",more:"2024/05/22/5aKo/MwteKPcYRI.jpg|2026/12/09/4674/aktM8k3nTp.jpg", n:"삿포로 출발 오타루 일일 버스투어 (겨울 코스)", d:"삿포로에서 출발해 부처의 언덕·오타루(자유시간 약 4시간)·시로이 코이비토 파크를 도는 겨울 코스예요. 1월 30일~2월 23일엔 시코츠코 얼음 축제에 가요. 한국인 가이드.", k:"투어"},
  {city:"okinawa", u:"https://myrealt.rip/1E5iLe2", dup:["kouri"], img:"2026/02/03/jcIr/MDDFmKRvPH.jpg",more:"2026/11/16/8Nr7/OuGXczgBa2.jpg|2024/05/22/SPM2/9Z6dXOcvPE.jpg", n:"오키나와 북부 1일 버스투어 – 츄라우미 수족관 티켓 포함", d:"나하·차탄에서 출발해 만좌모·츄라우미 수족관(입장권 포함)·고우리 대교·아메리칸 빌리지를 하루에 도는 버스투어예요.", k:"투어"},
  {city:"okinawa", u:"https://myrealt.rip/1E5iMa9", dup:["snorkel"], img:"2024/09/09/hSFp/N0h242HHKl.jpg",more:"2024/09/09/EmH7/ycBAmnPVep.jpg|2024/09/09/H0g3/jorxhoapoK.jpg", n:"푸른동굴 보트 스노클링 올인원팩", d:"한국어로 진행하는 푸른동굴 보트 스노클링이에요. 나하·차탄 왕복 셔틀이 있어요.", k:"체험"},
  {city:"nagoya", u:"https://myrealt.rip/1E5iN20", dup:["shirakawago"], img:"2026/12/03/x3Lk/qiSraRvlMf.jpg",more:"2024/12/10/CMcp/tWKlujTJZQ.jpg|2024/12/10/Km2M/LmJSHMQybz.jpg", n:"다카야마·시라카와고 버스투어", d:"나고야에서 출발해 히다 다카야마 옛 거리와 시라카와고 합장촌을 도는 하루 버스투어예요.", k:"투어"},
];
/* 겹치는 Trip.com 투어(2026-12-13 사용자 결정): 코스가 비슷하면 마이리얼트립만 남기고(dup), 다르면 두 카드 모두에 차이 설명(diff·DEAL_TRIP_DIFF). */
const DEAL_TRIP_DIFF = {kyotonara:"마이리얼트립 '나라·고베 버스투어'와 달리 나라에 교토를 더한 코스예요."};
const dealDup = () => dealKo() ? new Set(DEAL_MRT.flatMap(p=>p.dup||[])) : new Set();
const dealMrt = () => dealKo() ? DEAL_MRT.filter(p=>dealCy(p.city)) : [];
function dealMrtCards(){
  const l = dealMrt().map(p=>dealA(p.u, `<span class="dlpics"${p.more?` data-sls="${p.more.split("|").map(x=>MRT_IMG+x+"?width=480").join("|")}"`:""}><img class="dlimg" data-ph="mrt" src="${MRT_IMG}${p.img}" alt="${esc(p.n)}" loading="lazy" decoding="async" referrerpolicy="no-referrer"></span><span class="dlbody">${dealK(p.k+" · 마이리얼트립", p.city)}<b>${esc(p.n)}</b><span class="dld">${esc(p.d)}</span>${p.diff?`<span class="dld dldiff">${esc(p.diff)}</span>`:""}<span class="dlgo">마이리얼트립에서 일정·가격 보기 →</span></span>`, "dlc dlph")).join("");
  return l ? `<h4 class="dlh">마이리얼트립 인기 투어</h4><div class="dlgrid">${l}</div><p class="dld dlphs">사진: 마이리얼트립 상품 페이지 (공급사 제공)</p>` : "";
}
const dealOn = () => ["ko","en"].includes((window.I18N&&window.I18N.lang)||"ko");
const dealA = (u, inner, cls) => `<a class="${cls||"dlc"}" href="${u}" target="_blank" rel="sponsored noopener">${inner}</a>`;
const dealK = (kind, c) => `<span class="dlk"><span>${kind}</span>${c&&CITIES[c]?`<span class="dlcy">${esc(CITIES[c].ko)}</span>`:""}</span>`;
const dealCy = c => !st.dcity || !c || c===st.dcity;
function dealTour(k, kind){
  const t = typeof AD_T!=="undefined" && AD_T[k]; if(!t) return "";
  return dealA(adUrl(t[0]), `${dealK(kind, DEAL_CITY[k])}<b>${esc(t[1])}</b><span class="dld">${esc(t[2])}</span>${dealKo()&&DEAL_TRIP_DIFF[k]?`<span class="dld dldiff">${esc(DEAL_TRIP_DIFF[k])}</span>`:""}<span class="dlgo">Trip.com에서 최저가 보기 →</span>`);
}
const dealTripCities = () => typeof TRIP_LINKS!=="undefined" ? DEAL_CITIES.filter(c=>TRIP_LINKS[c]).flatMap(c=>TRIP_LINKS[c].map(x=>[c,...x])) : [];
const dealHotels = () => typeof HOTELS!=="undefined" ? HOTELS : [];
/* 탭별로 상품이 있는 도시 */
function dealCitiesOf(t){
  const ks = t==="attractions" ? DEAL_ATTR : t==="tours" ? DEAL_TOURS : t==="stay"||t==="pkg"||t==="air" ? [] : t==="esim" ? null : DEAL_ATTR.concat(DEAL_TOURS);
  if(ks===null) return [];
  const set = new Set(ks.map(k=>DEAL_CITY[k]));
  if(t==="stay"||!t){ dealTripCities().forEach(x=>set.add(x[0])); dealHotels().forEach(h=>set.add(h.city)); }
  if(t==="air") FLIGHT_ADS.forEach(f=>set.add(f[0]));
  if((t==="pkg"||!t)&&dealKo()) DEAL_PKG.forEach(p=>set.add(p.city));
  if((t==="tours"||!t)&&dealKo()) DEAL_MRT.forEach(p=>set.add(p.city));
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
  const big = lang==="ko" && typeof TRIP_DEAL!=="undefined" && (typeof tripDealOn!=="function" || tripDealOn()) ? dealA(TRIP_DEAL, `<span class="dlk">Trip.com 호텔 특가</span><b>기간 한정 호텔 특가 – 최대 80% 할인</b><span class="dld">Trip.com이 모아 둔 호텔 할인 상품이에요. 할인 폭과 수량은 상품마다 달라요.</span><span class="dlgo">할인 특가 보러 가기 →</span>`, "dlc dlbig") : "";
  const city = dealTripCities().filter(x=>dealCy(x[0])).map(([c,n,u])=>dealA(typeof tripU==="function"?tripU(u):u, `${dealK("숙소 · Trip.com", c)}<b>${esc(n)} 숙소</b><span class="dld">날짜를 고르면 여러 호텔 요금을 한 번에 비교할 수 있어요.</span><span class="dlgo">할인가로 숙소 예약하기 ↗</span>`)).join("");
  const mrt = dealHotels().filter(h=>dealCy(h.city)).map(h=>dealA(h.url, `${dealK("추천 숙소 · 마이리얼트립", h.city)}<b>${esc(h.ko)}</b><span class="dld">${esc(h.st||h.area||"")}</span><span class="dlgo">마이리얼트립에서 가격 보기 →</span>`)).join("");
  return `${typeof hsBox==="function"?hsBox(st.dcity||""):""}${big?`<div class="dlgrid one">${big}</div>`:""}
   ${city?`<h4 class="dlh">도시별 호텔 할인</h4><div class="dlgrid">${city}</div>`:""}
   ${mrt?`<h4 class="dlh">역 가까운 추천 숙소</h4><div class="dlgrid">${mrt}</div>`:""}
   ${!city&&!mrt?dealNone:""}
   <p class="dlmore"><a href="${ROUTED?window.NT_BASE+LPRE+"stay/":"#stay"}" data-view="stay">지역별로 묵기 좋은 동네 비교하기 →</a></p>`;
}
function dealList(ks, kindOf){
  const dd = dealDup(); const l = ks.filter(k=>!dd.has(k) && dealCy(DEAL_CITY[k])).map(k=>dealTour(k, kindOf(k))).join("");
  return l ? `<div class="dlgrid">${l}</div>` : dealNone;
}
const pkgCard = p => dealA(p.u, `<img class="dlimg" src="${PKG_IMG}${p.img}" alt="${esc(p.n)}" loading="lazy" decoding="async" referrerpolicy="no-referrer"><span class="dlbody">${dealK("패키지 · 네이버 여행", p.city)}<b>${esc(p.n)}</b><span class="dld">${esc(p.d)}</span><span class="dld dlt">${esc(p.t)}</span><span class="dlgo">네이버에서 출발일·가격 보기 →</span></span>`, "dlc dlph");
function dealPkg(){
  const l = DEAL_PKG.filter(p=>dealCy(p.city)).map(pkgCard).join("");
  return `<p class="dld dlpi">항공·숙소·일정이 묶인 한국 출발 패키지예요. 출발일마다 가격과 남은 자리가 달라서 네이버 여행 상품 페이지에서 확인하세요.</p>
   ${l?`<div class="dlgrid">${l}</div><p class="dld dlphs">사진: 네이버 패키지 상품 페이지 (여행사 제공)</p>`:dealNone}
   <p class="adnote dlnv">${DEAL_PKG_NOTE}</p>`;
}
/* 추천 일정 상세: 같은 도시 패키지(한국어만, 2026-12-15 사용자 요청). 당일치기·이시가키·미야코·하코다테 일정엔 안 보여요. 교토·나라·고베 일정은 오사카 패키지. */
function itinPkg(c){
  if(!dealKo() || /(-day$|^ishigaki|^miyako|^hakodate)/.test(c.key)) return "";
  const l = DEAL_PKG.filter(p=>p.city===c.city).map(pkgCard).join(""); if(!l) return "";
  return `<div class="gblk adblk"><h4><span class="gbi">${gsvg("list")}</span>이 지역 인기 패키지 여행</h4><p class="dld dlpi">항공·숙소·일정이 묶인 한국 출발 패키지예요. 가격과 출발일은 네이버 여행 상품 페이지에서 확인하세요.</p><div class="dlgrid">${l}</div><p class="dld dlphs">사진: 네이버 패키지 상품 페이지 (여행사 제공)</p><p class="adnote dlnv">${DEAL_PKG_NOTE}</p></div>`;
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
    stay: () => sec("stay","숙소", dealStay() + (typeof tripHotDeals==="function"?tripHotDeals():"")),
    attractions: () => sec("attractions","어트랙션·입장권", (typeof mrtHotDeals==="function"?mrtHotDeals(MRT_HOT_ATTR,"마이리얼트립 인기 입장권·교통 패스"):"") + (typeof klookDeals==="function"?klookDeals(KLOOK_ATTR,"클룩 인기 입장권·패스")+(klookOn()?'<h4 class="dlh">Trip.com 입장권·패스</h4>':""):"") + dealList(DEAL_ATTR, k=>DEAL_PASS.includes(k)?"교통·관광 패스":"입장권")),
    tours: () => sec("tours","투어·체험", (typeof mrtTours==="function"&&!st.dcity?mrtTours("deals"):"") + dealMrtCards() + (typeof mrtHotDeals==="function"?mrtHotDeals(MRT_HOT_TOUR,"마이리얼트립 인기 투어 더 보기"):"") + (typeof klookDeals==="function"?klookDeals(KLOOK_TOUR,"클룩 인기 투어·체험"):"") + (dealMrt().length?`<h4 class="dlh">Trip.com 투어·체험</h4>`:"") + dealList(DEAL_TOURS, k=>DEAL_EXP.includes(k)?"체험":"투어")),
    air: () => sec("air","항공권·배편", (flightCards()?`<h4 class="dlh">서울 출발 항공권</h4><div class="dlgrid">${flightCards()}</div>`:"") + (typeof klookDeals==="function"?klookDeals(["camellia"],"부산–후쿠오카 배편"):"") + `<p class="dlmore"><a href="${ROUTED?window.NT_BASE+LPRE+"guide/flight/":"#guide"}">일본 직항 도시와 예약 전에 볼 것 →</a></p>`),
    pkg: () => sec("pkg","패키지 여행", dealPkg()),
    esim: () => sec("esim","eSIM", dealEsim()),
  };
  const body = t ? S[t]() : ["stay","attractions","tours",...(dealKo()?["air","pkg"]:[]),"esim"].map(k=>S[k]()).join("");
  return `<div class="wx deals">
   <div class="ghead"><h2>할인·예약 모음 – 숙소·입장권·투어·${dealKo()?"패키지·":""}eSIM</h2><p>일본 여행에서 미리 예약하면 좋은 숙소, 테마파크·전망대 입장권, 근교 투어, ${dealKo()?"패키지 여행, ":""}eSIM을 한곳에 모았어요. 가격과 할인은 예약 날짜와 상품마다 달라서 링크한 페이지에서 꼭 확인하세요.</p></div>
   <p class="adnote dltop"><b>광고</b> 제휴 링크예요. 이 링크로 예약하면 Go Nihon Trip이 수수료를 받고, 가격은 같아요.</p>
   ${subTabs(dealTabs(), t)}
   ${dealCityBar(t)}
   ${typeof kcpBox==="function"?kcpDeals(t)+tcpDeals(t):""}
   ${!t&&!st.dcity&&typeof mrtDeals==="function"?mrtDeals():""}
   ${body}
   <p class="sisrc">2026년 12월 5일 기준이에요. 할인 표시는 Trip.com 호텔·마이리얼트립 eSIM 페이지에서 확인했고, 투어·입장권은 Trip.com 검색 결과의 최저가로 연결돼요.${dealKo()?" 마이리얼트립 인기 투어는 2026년 12월 13일 마이리얼트립 파트너 상품 사진 모음에서 골랐어요.":""}${dealKo()?" 패키지 여행은 2026년 12월 12일·15일 네이버 여행 인기 상품을 골랐어요.":""}</p>
  </div>`;
};
document.addEventListener("click", e=>{ const b=e.target.closest("[data-dlcity]"); if(!b) return; e.preventDefault(); st.dcity=b.dataset.dlcity; render(); });
