# 클룩 인기 상품 (2026-12-25, 사용자 요청)
# - 상품: klook.com/ko 일본·도시별 '인기 액티비티' 목록에 나온 것 중 사이트에 아직 없던 19개. 상품 페이지가 열리는 것까지 확인.
# - 클룩 규정: 포털 도구로 만든 것 말고는 클룩 사진·글을 쓸 수 없음 → 사진 없이, 설명은 직접 씀. 가격·평점·예약 수 안 적음.
# - 제휴 ID(AID)는 웹사이트마다 따로 나옴(내 계정 > 웹사이트 관리). 링크 형식 ?aid= 는 포털 링크 변환기 안내문에서 확인(s.klook.com 짧은 링크는 추적 안 됨). KLOOK_AID가 비어 있으면 카드가 아예 안 보임.
# - 할인 예약 어트랙션 탭·투어 탭 + 추천 일정 날짜별. 한국어만. patch_triphot.py 다음에 실행, 여러 번 돌려도 안전.
import re
W = '/home/claude'
HTML = [f'{W}/tabishiori.html', f'{W}/i18n_work/backup/tabishiori.pre.html']
DVIEW, IVIEW = f'{W}/sitegen/deals_view.js', f'{W}/sitegen/itin_view.js'

BLOCK = r'''/*KLOOK_BEGIN*/
/* 클룩 인기 상품 (한국어만, i18n_work/patch_klook.py) */
const KLOOK_AID = "150228";   // 클룩 웹사이트 "Go Nihon Trip"(gonihontrip.com)
const KLOOK = {
  tokyopass:{city:"tokyo", p:"74574-klook-pass-greater-tokyo", k:"관광 패스", n:"클룩 도쿄 패스", d:"도쿄 명소 30여 곳 중 2~7곳을 골라 묶어 사는 패스예요. 명소마다 예약이 필요해요."},
  chiikawa:{city:"tokyo", p:"171099-chiikawa-park", k:"입장권", n:"치이카와 파크 티켓", d:"이케부쿠로에 있는 치이카와 실내 테마파크예요. 1~2시간이면 둘러봐요."},
  nex:{city:"tokyo", p:"173165-narita-express-n-ex-round-trip-train-ticket-narita-airport-tokyo", k:"공항 열차", n:"나리타 익스프레스(N'EX) 왕복 티켓", d:"나리타공항과 도쿄 시내를 지정석으로 오가는 JR 특급 왕복권이에요."},
  tokyotower:{city:"tokyo", p:"4911-tokyo-tower-main-observatory-ticket-tokyo", k:"입장권", n:"도쿄 타워 전망대 티켓", d:"도쿄 시내를 내려다보는 붉은 탑의 전망대 입장권이에요."},
  camellia:{city:"fukuoka", p:"92564-camellia-line-fukuoka-busan", k:"배편", n:"부산–후쿠오카 뉴카멜리아 편도 승선권", d:"출발지를 부산이나 후쿠오카로 고를 수 있어요. 객실 등급마다 값이 달라요."},
  joypass:{city:"osaka", p:"80315-have-fun-in-kansai-pass-one-week-free-pass-haruka", k:"관광 패스", n:"간사이 조이 패스", d:"오사카·교토 등 간사이 시설 중 3곳이나 6곳을 골라 들어가는 패스예요."},
  naniwa:{city:"osaka", p:"176566-osaka-dotonbori-river-cruise", k:"유람선", n:"도톤보리 나니와 관광선", d:"도톤보리강을 약 20분 동안 도는 배예요. 글리코 간판을 물 위에서 볼 수 있어요."},
  biovortex:{city:"kyoto", p:"167098-teamlab-kyoto", k:"입장권", n:"팀랩 바이오보텍스 교토 티켓", d:"교토역 남쪽에 있는 팀랩 전시관이에요. 1~2시간쯤 걸려요."},
  torokko:{city:"kyoto", p:"17066-sagano-romantic-train-ticket-kyoto", k:"관광 열차", n:"사가노 토롯코 열차 티켓", d:"아라시야마에서 가메오카까지 호즈강 계곡을 따라 약 25분 달리는 관광 열차예요."},
  hozu:{city:"kyoto", p:"74947-kyoto-arashiyama-hozugawa-river-boat-ride", k:"체험", n:"호즈강 뱃놀이", d:"나무배를 타고 호즈강 협곡을 약 2시간 내려와요. 날씨나 강물에 따라 쉬는 날이 있어요."},
  marine:{city:"fukuoka", p:"28959-uminonakamichi-marine-world-ticket-fukuoka", k:"입장권", n:"마린월드 우미노나카미치 입장권", d:"후쿠오카 바닷가에 있는 수족관이에요. 2~3시간쯤 잡으면 돼요."},
  nakasu:{city:"fukuoka", p:"81471-nakasu-river-cruise-ticket-in-fukuoka", k:"유람선", n:"나카스 유람선 티켓", d:"나카스 강변과 캐널시티 앞을 약 30분 도는 배예요."},
  yanagawa:{city:"fukuoka", p:"132921-yanagawa-river-cruise-experience-by-hakushu-kanko", k:"체험", n:"야나가와 뱃놀이", d:"사공이 노 젓는 작은 배로 물길 마을 야나가와를 40분~1시간 돌아요."},
  goryokaku:{city:"hokkaido", p:"45064-goryokaku-tower-ticket-hokkaido", k:"입장권", n:"하코다테 고료카쿠 타워 입장권", d:"별 모양 성곽 고료카쿠를 위에서 내려다보는 전망대예요."},
  jrhok:{city:"hokkaido", p:"3067-jr-hokkaido-rail-pass-jr-pass", k:"교통 패스", n:"JR 홋카이도 레일패스", d:"정해진 기간 동안 JR 홋카이도 열차를 마음껏 타요. 실물 패스로 바꿔서 써요."},
  nagoyaaqua:{city:"nagoya", p:"1759-port-of-nagoya-public-aquarium-nagoya", k:"입장권", n:"나고야항 수족관 입장권", d:"범고래·흰돌고래·펭귄을 볼 수 있는 큰 수족관이에요. 3~4시간쯤 걸려요."},
  junglia:{city:"okinawa", p:"141671-junglia-okinawa", k:"입장권", n:"정글리아 오키나와 티켓", d:"오키나와 북부 숲속 테마파크예요. 어트랙션은 앱 추첨이나 별도 패스로 예약해요."},
  okipass:{city:"okinawa", p:"77147-klook-fun-pass-okinawa", k:"관광 패스", n:"클룩 오키나와 패스", d:"오키나와 명소·체험 20여 개 중 2~5개를 골라 묶어 사는 패스예요. 미리 예약해야 해요."},
  pineapple:{city:"okinawa", p:"14671-nago-pineapple-park-ticket-okinawa-ishigaki", k:"입장권", n:"나고 파인애플 파크 입장권", d:"카트를 타고 파인애플 밭을 도는 북부 나고의 공원이에요. 1~2시간이면 충분해요."},
  safari:{city:"fukuoka", p:"214760-fukuoka-african-safari-yufuin-beppu-scenic-day-bus-tour", k:"투어", n:"아프리칸 사파리·유후인·벳푸 버스투어", d:"후쿠오카에서 출발하는 한국어 가이드 하루 투어예요. 사파리와 가마도 지옥 입장권이 들어 있어요."},
  kitakyu:{city:"fukuoka", p:"136535-all-seats-charged-wi-fi-karato-mojiko-kokura-fukuoka-bus-wakuwaku", k:"투어", n:"가라토 시장·모지코·고쿠라성 버스투어", d:"후쿠오카에서 출발해 시모노세키와 기타큐슈를 도는 한국어 가이드 투어예요."},
};
const KLOOK_ATTR = ["tokyopass","tokyotower","chiikawa","nex","joypass","naniwa","biovortex","torokko","marine","nakasu","goryokaku","jrhok","nagoyaaqua","junglia","okipass","pineapple"];
const KLOOK_TOUR = ["safari","kitakyu","hozu","yanagawa"];
/* 그날 일정의 장소 → 상품 (걸어가거나 바로 옆에 있는 것만) */
const KLOOK_SPOT = {s_tokyotower:["tokyotower"], arashiyama:["torokko","hozu"], dotonbori:["naniwa"], s_kyototower:["biovortex"], s_nakasu:["nakasu"], s_goryokaku:["goryokaku"]};
const KLOOK_CY = {kyoto:"osaka"}, KLOOK_NM = {kyoto:"교토"};   // 교토는 할인 예약에서 오사카 지역에 묶여 있음
const KLOOK_NOTE = "클룩 제휴 링크예요. 이 링크로 예약하면 Go Nihon Trip이 수수료를 받아요.";
const klookOn = () => !!KLOOK_AID && ((window.I18N&&window.I18N.lang)||"ko")==="ko";
const klookU = p => "https://www.klook.com/ko/activity/"+p+"/?aid="+KLOOK_AID;
function klookDeals(ids, h){
  if(!klookOn()) return "";
  const l = ids.map(k=>KLOOK[k]).filter(p=>dealCy(KLOOK_CY[p.city]||p.city)).map(p=>dealA(klookU(p.p), `<span class="dlk"><span>${esc(p.k)} · 클룩</span><span class="dlcy">${esc(KLOOK_NM[p.city]||CITIES[p.city].ko)}</span></span><b>${esc(p.n)}</b><span class="dld">${esc(p.d)}</span><span class="dlgo">클룩에서 보기 →</span>`)).join("");
  return l ? `<h4 class="dlh">${h}</h4><div class="dlgrid">${l}</div><p class="adnote"><b>광고</b> ${KLOOK_NOTE}</p>` : "";
}
function itinKlook(d){
  if(!klookOn() || typeof adOn==="function" && !adOn()) return "";
  const u = [...new Set(d.s.flatMap(s=>KLOOK_SPOT[s]||[]))].slice(0,2); if(!u.length) return "";
  return `<div class="ieat ihot"><span class="ieh">근처에서 할 만한 것 · 광고</span>${u.map(k=>{const p=KLOOK[k];return `<a class="ieatc" href="${klookU(p.p)}" target="_blank" rel="sponsored noopener"><b>${esc(p.n)}</b><em>${esc(p.k)}</em><span>클룩</span><i>›</i></a>`;}).join("")}<small class="ihotn">${KLOOK_NOTE}</small></div>`;
}
/*KLOOK_END*/
'''

def sub1(s, a, b, tag):
    if b in s: return s
    assert a in s, tag; return s.replace(a, b, 1)
AT_A = 'mrtHotDeals(MRT_HOT_ATTR,"마이리얼트립 인기 입장권·교통 패스"):"") +'
AT_B = AT_A + ' (typeof klookDeals==="function"?klookDeals(KLOOK_ATTR,"클룩 인기 입장권·패스")+(klookOn()?\'<h4 class="dlh">Trip.com 입장권·패스</h4>\':""):"") +'
TO_A = 'mrtHotDeals(MRT_HOT_TOUR,"마이리얼트립 인기 투어 더 보기"):"") +'
TO_B = TO_A + ' (typeof klookDeals==="function"?klookDeals(KLOOK_TOUR,"클룩 인기 투어·체험"):"") +'
DA_A = '${typeof itinHot==="function"?itinHot(c,d,i):""}'
DA_B = DA_A + '${typeof itinKlook==="function"?itinKlook(d):""}'
for f in HTML:
    s = open(f, encoding='utf-8').read()
    s = re.sub(r'/\*KLOOK_BEGIN\*/.*?/\*KLOOK_END\*/\n', '', s, flags=re.S)
    assert '/*MRTHOT_BEGIN*/' in s, f
    s = s.replace('/*MRTHOT_BEGIN*/', BLOCK + '/*MRTHOT_BEGIN*/', 1)
    s = sub1(s, AT_A, AT_B, 'attr'); s = sub1(s, TO_A, TO_B, 'tour'); s = sub1(s, DA_A, DA_B, 'day')
    open(f, 'w', encoding='utf-8').write(s); print('ok', f)
for f, pairs in [(DVIEW, [(AT_A, AT_B), (TO_A, TO_B)]), (IVIEW, [(DA_A, DA_B)])]:
    s = open(f, encoding='utf-8').read()
    for a, b in pairs: s = sub1(s, a, b, f)
    open(f, 'w', encoding='utf-8').write(s); print('ok', f)
