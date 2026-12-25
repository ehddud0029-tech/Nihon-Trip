# 트립닷컴 도시별 인기 호텔 (2026-12-25, 사용자 요청: 인기 숙소 추가 + 추천 일정 연결)
# - 출처: kr.trip.com/hotels/<도시>-hotels-list-<id>/ 의 FAQ '가장 인기있는 호텔' 3곳(도쿄·삿포로는 사이트에 이미 있는 마이리얼트립 숙소 1곳 빼고,
#   도쿄는 같은 페이지 '가성비 좋은 호텔'의 몬토레 긴자를 더함). 링크는 그 호텔 상세 페이지 + gonihontrip SID(338752058).
# - 할인 예약 숙소 탭 아래 '트립닷컴 인기 호텔', 추천 일정 상세 '이 일정에 묵기 좋은 인기 호텔'. 한국어만, 가격·평점 안 적음, 광고 문구 함께.
# - patch_mrthot.py 다음에 돌려 주세요. html·backup pre·deals_view.js·itin_view.js에 같이 적용, 여러 번 돌려도 안전.
import re
W = '/home/claude'
HTML = [f'{W}/tabishiori.html', f'{W}/i18n_work/backup/tabishiori.pre.html']
DVIEW, IVIEW = f'{W}/sitegen/deals_view.js', f'{W}/sitegen/itin_view.js'

BLOCK = r'''/*TRIPHOT_BEGIN*/
/* 트립닷컴 도시별 인기 호텔 (한국어만, i18n_work/patch_triphot.py, 2026-12-25 Trip.com 도시 호텔 페이지 '가장 인기있는 호텔') */
const TRIP_HOT_Q = "?Allianceid=11318805&SID=338752058&trip_sub1=gonihon_hot";
const TRIP_HOT = {
  tokyo:[["호텔 빌라 폰테인 그랜드 하네다 공항","tokyo-hotel-detail-49509069/hotel-villa-fontaine-grand-haneda-airport-directly-connected-to-haneda-airport-terminal-3","하네다공항 3터미널 바로 연결 · 온천"],
         ["썬샤인 시티 프린스 호텔","tokyo-hotel-detail-994584/sunshine-city-prince-hotel-ikebukuro-tokyo","이케부쿠로"],
         ["호텔 몬토레 긴자","tokyo-hotel-detail-1438372/hotel-monterey-ginza","긴자"]],
  osaka:[["호텔 한큐 레스파이어 오사카","osaka-hotel-detail-37082416/hotel-hankyu-respire-osaka","우메다"],
         ["핫 스프링 오사카 히노데 호텔 닛폰바시","osaka-hotel-detail-10836901/hot-spring-osaka-hinode-hotel-nipponbashi","닛폰바시 · 온천"],
         ["리버 호텔 오사카","osaka-hotel-detail-29538280/liber-hotel-osaka","오사카만 · 온천"]],
  kyoto:[["미야코 호텔 교토 하치조","kyoto-hotel-detail-737157/miyako-hotel-kyoto-hachijo","교토"],
         ["알라 호텔 교토","kyoto-hotel-detail-104937999/ala-hotel-kyoto","교토 · 온천"],
         ["온야도 노노 교토시치조 내추럴 핫 스프링스","kyoto-hotel-detail-52661643/onyado-nono-kyotonanajyo-hot-springs","교토 시치조 · 천연 온천"]],
  fukuoka:[["호텔 몬토레 후쿠오카","fukuoka-hotel-detail-49507812/hotel-monterey-fukuoka","후쿠오카 · 온천"],
           ["호텔 몬테 에르마나 후쿠오카","fukuoka-hotel-detail-6505478/hotel-monte-hermana-fukuoka","후쿠오카"],
           ["호텔 오리엔탈 익스프레스 후쿠오카 텐진","fukuoka-hotel-detail-71965416/hotel-oriental-express-fukuoka-tenjin","텐진"]],
  hokkaido:[["호텔 에미온 삿포로","sapporo-hotel-detail-112955989/hotel-emion-sapporo","삿포로 · 온천"],
            ["코코 호텔 삿포로 스스키노 2호점","sapporo-hotel-detail-134742309/koko-hotel-sapporo-susukino-2nd","스스키노"]],
  okinawa:[["오키나와 히노 데 리조트","naha-hotel-detail-67309116/chong-sheng-yi-zhi-cai-wen-quan-du-jia-jiu-dian","나하 · 수영장 · 온천"],
           ["INFINISIS NAHA SHURIJO by Hewitt Resort","naha-hotel-detail-22257228/infinisis-naha-shurijo-by-hewitt-resort","나하 슈리성 쪽 · 수영장"],
           ["더 네스트 나하","naha-hotel-detail-128771047/the-nest-naha","나하 · 수영장"]],
  nagoya:[["미쓰이 가든 호텔 나고야 프리미어","nagoya-hotel-detail-5086203/mitsui-garden-hotel-nagoya-premier","나고야 · 온천"],
          ["호텔 마이스테이즈 나고야 사카에","nagoya-hotel-detail-846854/hotel-mystays-nagoya-sakaerenewed-in-september-2026-all-guest-rooms-breakfast","사카에 · 2026년 9월 리뉴얼"],
          ["더 로얄 파크 호텔 아이코닉 나고야","nagoya-hotel-detail-109048419/the-royal-park-hotel-iconic-nagoya","나고야"]],
};
const TRIP_HOT_CY = {tokyo:"tokyo",osaka:"osaka",kyoto:"osaka",fukuoka:"fukuoka",hokkaido:"hokkaido",okinawa:"okinawa",nagoya:"nagoya"};
const TRIP_HOT_NM = {tokyo:"도쿄",osaka:"오사카",kyoto:"교토",fukuoka:"후쿠오카",hokkaido:"삿포로",okinawa:"오키나와",nagoya:"나고야"};
const tripHotU = p => "https://kr.trip.com/hotels/"+p+"/"+TRIP_HOT_Q;
function tripHotDeals(){
  if(!((window.I18N&&window.I18N.lang)||"ko").startsWith("ko")) return "";
  const l = Object.keys(TRIP_HOT).filter(k=>dealCy(TRIP_HOT_CY[k])).flatMap(k=>TRIP_HOT[k].map(h=>dealA(tripHotU(h[1]), `<span class="dlk"><span>인기 호텔 · 트립닷컴</span><span class="dlcy">${TRIP_HOT_NM[k]}</span></span><b>${esc(h[0])}</b><span class="dld">${esc(h[2])}</span><span class="dlgo">트립닷컴에서 요금 보기 →</span>`))).join("");
  return l ? `<h4 class="dlh">트립닷컴 인기 호텔</h4><p class="dld">트립닷컴 도시별 호텔 페이지에서 '가장 인기 있는 호텔'로 꼽힌 곳이에요 (2026년 12월 25일 확인).</p><div class="dlgrid">${l}</div>${adNote}` : "";
}
function itinHotels(c){
  if(!((window.I18N&&window.I18N.lang)||"ko").startsWith("ko")) return "";
  const k = /^kyoto/.test(c.key) ? "kyoto" : /^(sapporo)/.test(c.key) ? "hokkaido" : /^okinawa/.test(c.key) ? "okinawa" : /^nagoya/.test(c.key) ? "nagoya" : /^(osaka|kansai)/.test(c.key) ? "osaka" : /^(tokyo)/.test(c.key) ? "tokyo" : /^(fukuoka|kyushu)/.test(c.key) ? "fukuoka" : "";
  const hs = (TRIP_HOT[k]||[]); if(!hs.length || !c.n) return "";
  return `<div class="ieat ihot ihtl"><span class="ieh">이 일정에 묵기 좋은 ${TRIP_HOT_NM[k]} 인기 호텔 · 광고</span>${hs.map(h=>`<a class="ieatc" href="${tripHotU(h[1])}" target="_blank" rel="sponsored noopener"><b>${esc(h[0])}</b><em>${esc(h[2])}</em><span>트립닷컴</span><i>›</i></a>`).join("")}<small class="ihotn">트립닷컴 '가장 인기 있는 호텔' 기준 · 제휴 링크로 예약하면 수수료를 받을 수 있어요.</small></div>`;
}
/*TRIPHOT_END*/
'''
CSS = '.ihtl .ieh::before{content:"🏨 "}\n'

def sub1(s, a, b, tag):
    if b in s: return s
    assert a in s, tag; return s.replace(a, b, 1)
ST_A = 'stay: () => sec("stay","숙소", dealStay()),'
ST_B = 'stay: () => sec("stay","숙소", dealStay() + (typeof tripHotDeals==="function"?tripHotDeals():"")),'
IT_A = '${typeof itinAds==="function"?itinAds(c):""}'
IT_B = '${typeof itinAds==="function"?itinAds(c):""}${typeof itinHotels==="function"?itinHotels(c):""}'
for f in HTML:
    s = open(f, encoding='utf-8').read()
    s = re.sub(r'/\*TRIPHOT_BEGIN\*/.*?/\*TRIPHOT_END\*/\n', '', s, flags=re.S)
    assert '/*MRTHOT_BEGIN*/' in s, f
    s = s.replace('/*MRTHOT_BEGIN*/', BLOCK + '/*MRTHOT_BEGIN*/', 1)
    if CSS not in s: s = s.replace('</style>', CSS + '</style>', 1)
    s = sub1(s, ST_A, ST_B, 'stay'); s = sub1(s, IT_A, IT_B, 'itin')
    open(f, 'w', encoding='utf-8').write(s); print('ok', f)
for f, pairs in [(DVIEW, [(ST_A, ST_B)]), (IVIEW, [(IT_A, IT_B)])]:
    s = open(f, encoding='utf-8').read()
    for a, b in pairs: s = sub1(s, a, b, f)
    open(f, 'w', encoding='utf-8').write(s); print('ok', f)
