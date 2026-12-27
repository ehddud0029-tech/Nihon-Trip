# 검색 키워드 보강 (2026-12-27, 사용자 요청: '일본 여행 검색 키워드 점검표'에서 사이트에 없던 내용·상품)
# - 여행 준비에 한국어만 5쪽: guide/flight/ 항공권·직항, guide/ferry/ 부산–후쿠오카 배편, guide/budget/ 여행 경비, guide/onsen/ 온천, guide/rentcar/ 오키나와 렌터카
# - 계절 페이지에 오키나와 태풍 표, 숙소 '예약 방법'에 캡슐호텔 안내, 할인 예약에 '항공권·배편' 탭(한국어만). 도쿄 타워·배편 상품은 patch_klook.py
# - 항공권 가격·여행 총액 추정은 안 적음. 렌터카 광고도 안 넣음(사용자 결정 2026-12-25)
# 순서: patch_medicine·patch_stay·patch_deals·patch_klook·patch_adgo·patch_adcol·patch_adname 뒤에 돌리기(region_inject 뒤에도). 여러 번 돌려도 안전.
# 할인 예약·숙소·클룩 고침(EDITS)은 html·pre와 원본(deals_view.js·stay_view.js·patch_deals.py·patch_klook.py)에 같이 들어가요.
# 근거(2026-12-26~27 확인)
#  배편: koreaferry.kr schedule·passenger-fare·baggage-fee·user-guide·notice 55, camellia-line.co.jp/qa (부산 수속 마감이 18:30/19:00으로 달라 이른 쪽을 적음)
#  출국세: japan.travel/ko 2026-07-01 안내 / 숙박세: 도쿄 soumu.go.jp 001080178, 오사카부·교토시·후쿠오카시·삿포로시·오키나와현 공식, 히로시마현 pref.hiroshima.lg.jp(재확인 2026-12-27)
#  도쿄 지하철권: 도쿄도 교통국 2026-01-30 발표 / 라피트: nankai.co.jp(특급권)+2차 자료(합계) / 스카이라이너: 2차 자료
#  직항(재확인 2026-12-27): 국토교통성 2026년 겨울 국제선 표 mlit.go.jp/koku/content/002028812.pdf, 삿포로 대구편 홋카이도에어포트 261026, 하코다테 city.hakodate 2026101500025 / 이전: 대한항공·인천·김해 노선 목록, 피치 공식(flypeach.com), 삼진트래블·nowboarding(12월 확인) – 두 곳 이상에서 겹치는 도시 위주
#  온천 교통: jozankei.jp, donanbus.co.jp, nishitetsu.jp, hakonenavi.jp, enjoy-osaka-kyoto-kobe.com(2026-01), matcha(별부 시간)
#  면허: npa.go.jp, safedriving.or.kr / NOC: 닛산렌터카 보상 안내 / 고속도로: navitime, w-nexco.co.jp / 태풍: 기상청 평년값 1991~2020 / 캡슐호텔: gotokyo.org·japan.travel(캐리어)
#  재확인(2026-12-27): 도쿄 숙박세 tax.metro.tokyo.lg.jp / 입욕세 총무성 149767_20·삿포로·고베·노보리베쓰·벳푸시 / 운전 규칙 npa.go.jp r8_followtherules·교통 교칙 / 디즈니 tokyodisneyresort.jp / 시부야 스카이 20250227scsq.pdf·gotokyo.org / 도쿄 타워·오사카성·추라우미 공식 / 청수사 ja.kyoto.travel / USJ는 공식 페이지를 못 읽어 언론 보도(2026-06-30)로만 확인
import json, re
W = '/home/claude'
HTML = [f'{W}/tabishiori.html', f'{W}/i18n_work/backup/tabishiori.pre.html']
T = lambda h, cols, rows, sub='', foot='', icon='ratio': {"type": "table", "icon": icon, "h": h, "sub": sub, "cols": cols, "rows": rows, "foot": foot}
L = lambda h, items, icon='list', foot='': {"type": "list", "icon": icon, "h": h, "items": items, **({"foot": foot} if foot else {})}
S = lambda h, items, tips=()  : {"type": "steps", "icon": "list", "h": h, "items": items, "tips": list(tips)}
WARN = lambda h, items: {"type": "warn", "h": h, "items": items}
LINKS = lambda h, links: {"type": "links", "icon": "list", "h": h, "links": links}
UPD = "2026년 12월 27일 확인"
SECS = [
 {"key": "flight", "icon": "plane", "name": "항공권·직항", "lead": "한국에서 일본 어느 도시로 바로 갈 수 있는지, 예약 전에 무엇을 확인할지 정리했어요.",
  "t": "일본 항공권 예약 전 확인할 것 – 인천·김포·부산·대구·청주 직항 도시",
  "d": "도쿄·오사카·후쿠오카·삿포로·오키나와 등 일본 도시별 한국 직항 출발 공항, 피치항공 한국 노선, 출국세 3,000엔, 항공권 예약 전 확인할 점을 정리했어요.",
  "blocks": [
   T("일본 도시별 직항 출발 공항", ["도착 도시", "출발 공항"], [
     ["도쿄 (나리타·하네다)", "인천, 김포(하네다), 부산, 대구, 청주, 제주"], ["오사카 (간사이)", "인천, 김포, 부산, 대구, 청주, 제주"],
     ["후쿠오카", "인천, 부산, 대구, 청주, 제주"], ["삿포로 (신치토세)", "인천, 부산, 청주, 대구(일부 기간)"], ["오키나와 (나하)", "인천, 부산, 청주"],
     ["나고야 (주부)", "인천, 김포, 부산, 청주"], ["히로시마", "인천, 청주"], ["다카마쓰 · 마쓰야마", "인천, 부산"],
     ["오이타 (벳푸·유후인)", "인천"], ["구마모토", "인천, 부산, 청주"], ["미야코지마 (시모지시마)", "인천, 부산"], ["이시가키", "인천"], ["하코다테", "인천 (2027년 3월 2일까지)"]],
     "2026년 10월 25일~2027년 3월 27일 겨울 일정 기준이에요. 매일 뜨지 않는 노선도 있어요.", "노선은 3월 말에 여름 일정으로 바뀌고, 중간에 쉬는 노선도 있어요. 예약 전에 항공사나 공항 사이트에서 날짜를 확인하세요.", "plane"),
   {"type": "ads", "k": "flight", "icon": "card", "h": "서울 출발 항공권 비교"},
   L("예약 전에 볼 것", ["도쿄는 공항부터 고르세요. 하네다가 시내에서 더 가깝고, 나리타는 저비용항공사 편이 많아요.",
     "저비용항공사는 짐값이 따로인 경우가 많아요. 맡기는 짐을 더한 총액으로 비교하세요.",
     "도착 시간이 밤늦으면 공항 열차가 끊길 수 있어요. 숙소까지 가는 막차를 먼저 확인하세요.",
     "일본 출국세는 3,000엔이고 보통 항공권 값에 들어 있어요. 만 2세 미만은 내지 않아요.",
     "여름 휴가철에 오키나와로 간다면 태풍에 대비해 날짜를 바꿀 수 있는 항공권이 좋아요."], "list"),
   L("항공사 알아 두기", ["아시아나항공은 2026년 12월 17일 대한항공으로 통합됐어요. 전에 산 아시아나 항공권은 대한항공에서 편명과 예약을 확인하세요.",
     "피치항공은 인천에서 오사카·도쿄(나리타·하네다), 김포에서 오사카·나고야로 가요. 2027년 3월 27일까지의 일정이에요.",
     "스카이스캐너 같은 비교 사이트는 값을 찾을 때 쓰고, 결제 전에 항공사 공식 사이트 값과 취소 수수료를 한 번 더 비교하세요."], "plane"),
   LINKS("이어서 보기", [["airport/", "공항에서 시내 가는 법"], ["guide/ferry/", "부산–후쿠오카 배편"], ["guide/budget/", "일본 여행 경비"], ["itinerary/", "도시별 추천 일정"]])]},
 {"key": "ferry", "icon": "ship", "name": "부산 배편", "lead": "부산항에서 후쿠오카 하카타항까지 가는 여객선 '뉴카멜리아'의 시간, 요금, 휴항일이에요.",
  "t": "부산 후쿠오카 배편 – 뉴카멜리아 시간표·요금·수속·2027년 휴항일",
  "d": "부산에서 후쿠오카(하카타)로 가는 뉴카멜리아호 출발·도착 시간, 객실별 편도 요금, 터미널 이용료와 출국세, 수속 마감, 짐 규정, 2027년 휴항일을 정리했어요.",
  "blocks": [
   T("시간표", ["구간", "출발", "도착"], [["부산 → 하카타", "밤 10시 30분", "다음 날 아침 7시 30분"], ["하카타 → 부산", "낮 12시 30분", "같은 날 저녁 6시 30분"]],
     "하루 한 편씩 오가요. 갈 때는 배에서 자고 아침에 도착해요.", "날씨에 따라 늦거나 쉴 수 있어요. 출발 전날 운항사 공지를 확인하세요.", "ship"),
   T("편도 요금 (어른 1명)", ["객실", "요금"], [["2등실 (여럿이 쓰는 방)", "150,000원"], ["2등 침대", "170,000원"], ["1등실", "210,000원"], ["특등실 2~3인", "280,000원"], ["특등실 1인", "300,000원"], ["특별실", "330,000원"]],
     "운항사 정상 요금이에요. 만 6~11세 2등실은 75,000원이에요.", "운항사 홈페이지나 여행사에서 사는 표는 할인 요금이 따로 있어요. 유류할증료는 별도이고 금액은 운항사 공지로 나와요.", "card"),
   L("요금 말고 더 내는 돈", ["부산에서 탈 때: 터미널 이용료 6,000원, 출국세 1,000원", "하카타에서 탈 때: 터미널 이용료 500엔, 일본 출국세 3,000엔", "표에 들어 있는지는 산 곳마다 달라요. 예약 화면에서 확인하세요."], "card"),
   {"type": "ads", "k": "ferry", "icon": "card", "h": "배표 예약"},
   S("타는 순서", ["부산은 부산항 국제여객터미널 3층, 하카타는 하카타항 국제터미널 1층 창구에서 여권을 보여 주고 표를 받아요.", "부산은 저녁 6시 30분, 하카타는 오전 11시 30분까지 수속을 마치세요.", "큰 짐은 창구에 맡기고, 보안 검색과 출국 심사를 거쳐 타요.", "하카타항에 내리면 입국 심사 뒤 시내버스나 택시로 하카타역·텐진으로 가요."],
     ["부산 수속 마감은 운항사 한국 안내에 저녁 7시, 일본 안내에 6시 30분으로 적혀 있어요. 이른 시간에 맞추면 안전해요."]),
   L("짐 규정", ["들고 타는 짐: 무료, 30kg까지. 세 변의 합 200cm, 한 변 90cm를 넘으면 안 돼요.", "맡기는 짐: 20kg까지 1개에 8,000원(하카타 800엔). 10kg 넘을 때마다 3,000원(300엔)이 더 붙고 30kg까지예요.", "부산에서 짐을 맡기는 시간은 오후 3시~5시 30분이에요."], "list"),
   T("2027년 상반기 쉬는 날", ["달", "부산 출발", "하카타 출발"], [["1월", "없음", "없음"], ["2월", "13일, 20일", "14일, 21일"], ["3월", "6일, 13일", "7일, 14일"], ["4월", "13~28일 (정기 점검)", "13~28일 (정기 점검)"], ["5월", "15일, 22일", "16일, 23일"], ["6월", "12일, 26일", "13일, 27일"]],
     "", "2월 13·20일, 3월 6·13일, 5월 22일, 6월 26일은 하카타 출발이 밤 10시로 바뀌고 다음 날 아침 7시 30분에 도착해요.", "warn"),
   LINKS("이어서 보기", [["itinerary/fukuoka/", "후쿠오카 추천 일정"], ["fukuoka/stay/", "후쿠오카 숙소"], ["guide/flight/", "일본 직항 도시"], ["guide/entry/", "일본 입국 준비"]])]},
 {"key": "budget", "icon": "yen", "name": "여행 경비", "lead": "여행자마다 다른 총액 대신, 금액이 정해져 있는 항목만 모았어요. 여기에 항공권·숙소·식비를 더해 예산을 짜세요.",
  "t": "일본 여행 경비 – 출국세·숙박세·교통비·입장료 정해진 요금 모음",
  "d": "일본 출국세 3,000엔, 도쿄·오사카·교토·후쿠오카·삿포로·오키나와 숙박세, 공항 열차와 도쿄 지하철 패스 요금, 인기 관광지 입장료를 한곳에 모았어요.",
  "blocks": [
   T("도시별 숙박세 (1명 1박)", ["지역", "숙박세"], [
     ["도쿄", "1만 엔 미만 없음 · 1만~1만 4,999엔 100엔 · 1만 5,000엔부터 200엔"], ["도쿄 (2027년 4월 1일부터)", "1만 3,000엔 미만 없음 · 1만 3,000엔부터 숙박비의 3%"],
     ["오사카", "5,000엔 미만 없음 · 1만 4,999엔까지 200엔 · 1만 9,999엔까지 400엔 · 2만 엔부터 500엔"],
     ["교토", "6,000엔 미만 200엔 · 1만 9,999엔까지 400엔 · 4만 9,999엔까지 1,000엔 · 9만 9,999엔까지 4,000엔 · 10만 엔부터 1만 엔"],
     ["후쿠오카시", "2만 엔 미만 200엔 · 2만 엔부터 500엔"], ["삿포로", "2만 엔 미만 300엔 · 4만 9,999엔까지 400엔 · 5만 엔부터 1,000엔"],
     ["히로시마현", "6,000엔 미만 없음 · 6,000엔부터 200엔"], ["오키나와 (2027년 2월 1일부터)", "숙박비의 2%, 많아도 2,000엔"]],
     "금액 구간은 1명 1박 숙박비(식사 빼고) 기준이에요. 삿포로는 홋카이도 몫을 더한 값이에요.", "예약할 때 이미 냈는지, 호텔에서 따로 내는지는 예약 사이트마다 달라요. 오키나와는 시작 전에 예약했어도 2월 1일부터 묵는 날엔 내요.", "yen"),
   L("일본 출국세", ["일본을 떠날 때 한 명에 3,000엔이에요(2026년 7월 1일부터). 보통 항공권이나 배표 값에 들어 있어요.", "만 2세 미만은 내지 않아요.", "2026년 6월 30일까지 발권한 표는 예전 금액인 1,000엔이에요."], "plane"),
   T("공항 열차와 도쿄 지하철 패스", ["표", "어른 요금"], [["스카이라이너 (나리타공항–우에노)", "2,580엔 · 2027년 3월 13일부터 2,780엔"], ["라피트 (간사이공항–난바)", "창구 1,670엔 (일반석)"], ["도쿄 서브웨이 티켓 24시간", "1,000엔"], ["도쿄 서브웨이 티켓 48시간", "1,500엔"], ["도쿄 서브웨이 티켓 72시간", "2,000엔"]],
     "", "도쿄 서브웨이 티켓은 도쿄메트로와 도에이 지하철에서 써요. JR 야마노테선은 탈 수 없어요.", "train"),
   T("인기 관광지 입장료 (어른)", ["장소", "입장료"], [["도쿄 디즈니 리조트 1일권", "8,900엔부터 (날짜마다 다름)"], ["유니버설 스튜디오 재팬 1일권", "8,400엔부터 (날짜마다 다름)"], ["도쿄 타워 메인 데크", "1,500엔"], ["시부야 스카이 (온라인 예매)", "오후 3시 전 2,700엔 · 3시부터 3,400엔"], ["오사카성 천수각", "1,200엔"], ["기요미즈데라(청수사)", "500엔"], ["추라우미 수족관", "2,180엔"]],
     "", "각 장소 페이지에 운영 시간과 쉬는 날도 있어요. 성수기엔 값이 오르는 곳이 있으니 예매 화면에서 확인하세요.", "torii"),
   L("예산 짤 때 순서", ["항공권(또는 배표)과 숙소 값을 먼저 정해요. 날짜에 따라 가장 크게 달라지는 두 가지예요.", "위 표에서 숙박세, 공항 열차, 갈 곳의 입장료를 더해요.", "현금은 하루 1만~2만 엔 정도 들고 다니고 나머지는 카드로 쓰면 편해요."], "list"),
   LINKS("이어서 보기", [["guide/money/", "환전과 트래블카드"], ["guide/flight/", "항공권·직항"], ["stay/", "숙소 고르기"], ["deals/", "할인 예약 모음"]])]},
 {"key": "onsen", "icon": "onsen", "name": "온천 여행", "lead": "많이 가는 도시에서 갈 수 있는 온천을 모았어요. 가까운 도시를 먼저 고르고, 당일로 갈지 하룻밤 묵을지 정하세요.",
  "t": "일본 온천 여행 – 삿포로·후쿠오카·오사카·도쿄에서 가는 온천과 가는 법",
  "d": "조잔케이·노보리베쓰(삿포로), 유후인·벳푸(후쿠오카), 아리마(오사카·고베), 하코네(도쿄), 도고(마쓰야마) 온천의 특징과 버스·열차 시간, 온천 이용법을 정리했어요.",
  "blocks": [
   T("도시별 가까운 온천", ["온천", "가는 법", "이런 분께"], [
     ["조잔케이 (삿포로)", "삿포로역 앞에서 예약제 버스로 60분", "삿포로에서 당일로 다녀오고 싶은 분"],
     ["노보리베쓰 (삿포로)", "삿포로역 앞에서 예약제 고속버스로 약 1시간 50분, 편도 2,800~3,800엔", "유황 온천과 지옥계곡을 보고 싶은 분"],
     ["유후인 (후쿠오카)", "하카타·텐진에서 고속버스로 약 2시간 20분, 편도 3,250엔", "작은 마을 산책과 료칸을 좋아하는 분"],
     ["벳푸 (후쿠오카)", "하카타역에서 특급 소닉으로 약 2시간", "지옥 온천 구경과 여러 가지 탕을 즐길 분"],
     ["아리마 (오사카·고베)", "오사카 우메다에서 버스로 약 1시간 1,400엔, 고베 산노미야에서 약 30분", "오사카 여행 중 하루만 온천을 넣을 분"],
     ["하코네 (도쿄)", "신주쿠에서 특급 로망스카로 약 75분 이상 (하코네유모토역)", "도쿄 여행에 1박 온천을 더할 분"],
     ["도고 (마쓰야마)", "마쓰야마 시내에서 노면전차", "오래된 온천 건물과 소도시를 좋아하는 분"]],
     "", "버스는 자리가 정해져 있거나 편수가 적은 곳이 많아요. 돌아오는 편까지 먼저 예약하세요.", "onsen"),
   L("당일치기와 1박, 고르는 법", ["당일치기라면 조잔케이와 아리마가 편해요. 도시에서 한 시간 안팎이에요.", "노보리베쓰·유후인·벳푸는 왕복에 네 시간 안팎이 걸려서 하룻밤 묵으면 여유로워요.", "료칸은 저녁 시간이 정해져 있는 곳이 많아요. 늦어도 저녁 전에 도착하게 잡으세요.", "온천에서는 입욕세를 따로 받아요. 1명 하루 150엔이 기본이지만 곳마다 달라요. 묵을 때 조잔케이·아리마는 150엔, 노보리베쓰는 300엔이고, 벳푸는 숙박·식사비에 따라 50~500엔이에요."], "list"),
   L("아리마 당일 온천 요금", ["은탕(긴노유): 평일 550엔, 주말·공휴일 700엔. 오전 9시~밤 9시, 입장은 8시 30분까지예요.", "금탕(킨노유): 평일 650엔, 주말·공휴일 800엔.", "은탕은 첫째·셋째 화요일과 1월 1일에 쉬어요. 화요일이 공휴일이면 다음 날 쉬어요."], "yen"),
   L("처음이라면 알아 둘 것", ["탕에 들어가기 전에 몸을 씻고, 수영복은 입지 않아요.", "문신이 있으면 들어갈 수 없는 곳이 있어요. 개인탕이나 전세탕이 있는 숙소를 고르면 편해요.", "수건은 탕 물에 넣지 않아요."], "onsen"),
   LINKS("온천별 자세히 보기", [["place/s-jozankei/", "조잔케이 온천"], ["place/s-noboribetsu/", "노보리베쓰 지옥계곡"], ["place/s-kinrinko/", "유후인 긴린코"], ["place/s-umijigoku/", "벳푸 바다지옥"], ["place/s-arima/", "아리마 온천"], ["place/s-hakoneyumoto/", "하코네유모토"], ["itinerary/kyushu-3n4d/", "규슈 3박 4일 일정"], ["guide/etiquette/", "온천 이용법"]])]},
 {"key": "rentcar", "icon": "car", "name": "오키나와 렌터카", "lead": "오키나와에서 차를 빌릴 때 필요한 면허, 보험, 고속도로 요금을 정리했어요.",
  "t": "오키나와 렌터카 – 국제운전면허증·보험(NOC)·고속도로 요금·태풍 주의",
  "d": "오키나와 렌트카를 빌릴 때 필요한 국제운전면허증과 발급 방법, 면책보상과 NOC 차이, 나하–북부 고속도로 요금, 사고 때 할 일, 태풍 시기까지 정리했어요.",
  "blocks": [
   L("꼭 가져갈 것 3가지", ["국제운전면허증, 한국 운전면허증, 여권. 셋 다 실물로 챙기세요.", "한국 영문 운전면허증만으로는 일본에서 운전할 수 없어요. 제네바 협약에 따른 국제운전면허증이 있어야 해요.", "국제운전면허증은 발급일부터 1년 동안 쓸 수 있어요. 예전에 만든 게 있다면 날짜를 확인하세요."], "passport"),
   L("국제운전면허증 만드는 곳", ["운전면허시험장, 경찰서, 인천·김해공항 발급센터에서 만들 수 있고 온라인 신청도 돼요.", "수수료는 9,000원이에요. 여권, 운전면허증, 여권용 사진 1장을 준비하세요.", "여권과 면허증의 영문 이름이 같아야 해요."], "list"),
   L("보험: 면책보상과 NOC는 달라요", ["면책보상: 사고 때 내가 내야 하는 수리비 부담금(면책금)을 없애 주는 상품이에요.", "NOC(휴업 보상료): 수리하는 동안 회사가 차를 못 빌려주는 손해를 내는 돈이에요. 면책보상에 들어도 따로 낼 수 있어요.", "닛산렌터카 일반 승용차는 직접 몰고 돌아오면 2만 엔, 못 몰고 오면 5만 엔이에요. 금액은 회사와 차종마다 달라요.", "NOC까지 없애 주는 상품이 있는지 예약할 때 확인하세요."], "card"),
   S("사고가 나면", ["다친 사람이 있는지 보고, 차를 안전한 곳에 세워요. 다친 사람이 있으면 119에 전화하세요.", "작게 긁혔어도 110(경찰)에 신고해요. 신고하지 않으면 보험과 보상을 못 받을 수 있어요.", "렌터카 회사에 바로 전화해서 안내를 받아요. 상대방과 그 자리에서 돈으로 합의하지 마세요."]),
   T("나하에서 북부까지 고속도로", ["구간", "일반 승용차"], [["나하 IC → 교다(許田) IC, 약 56km", "현금 1,610엔"], ["같은 구간, ETC 카드", "1,040엔"]],
     "추라우미 수족관이나 나고 쪽으로 갈 때 쓰는 구간이에요.", "ETC 요금은 2027년 3월 31일까지로 예정된 오키나와 특별 할인(35.5%)이 들어간 값이에요. 렌터카에서 ETC 카드를 빌릴 수 있는지 예약할 때 물어보세요.", "car"),
   L("운전할 때", ["차는 왼쪽으로 다녀요. 특히 우회전한 뒤 오른쪽 차로로 들어가지 않게 조심하세요.", "빨간불에서는 좌회전도 할 수 없어요. 초록 화살표가 있을 때만 갈 수 있어요.", "술을 마셨다면 절대 운전하지 마세요. 같이 탄 사람도 처벌받을 수 있어요.", "나하 시내만 다닌다면 유이레일로 충분해요. 북부로 가는 날만 빌리는 방법도 있어요."], "car"),
   {"type": "typhoon"},
   LINKS("이어서 보기", [["itinerary/okinawa/", "오키나와 추천 일정"], ["okinawa/stay/", "오키나와 숙소"], ["okinawa/weather/", "오키나와 월별 날씨"], ["airport/", "공항에서 시내 가는 법"]])]},
]
TYPHOON = T("오키나와 태풍, 언제 많이 오나", ["달", "평균 태풍 수"], [["5월", "0.4개"], ["6월", "0.6개"], ["7월", "1.5개"], ["8월", "2.2개"], ["9월", "1.9개"], ["10월", "1.1개"], ["11월", "0.3개"]],
  "일본 기상청 평년값(1991~2020년)이고, 오키나와에 가까이 온 태풍 수예요. 한 해 평균 7.7개가 오고, 7~10월에 몰려 있어요.", "태풍이 오면 비행기와 배가 멈추고 관광지가 문을 닫아요. 이때 간다면 취소나 변경이 되는 항공권·숙소·렌터카를 고르세요.", "warn")
TYPHOON["only"] = "ko"; TYPHOON["mark"] = "typh"
for s in SECS:
    s["only"] = "ko"; s["upd"] = UPD
    s["blocks"] = [{k: v for k, v in TYPHOON.items() if k not in ("only", "mark")} if b.get("type") == "typhoon" else b for b in s["blocks"]]
    for b in s["blocks"]:
        for k in ("sub", "foot"):
            if b.get(k) == "": del b[k]
KEYS = [s["key"] for s in SECS]

ICONS = """  plane:'<path d="M21 3 3 10.5l6.5 3L12.500 20 21 3z"/><path d="M9.500 13.500 21 3"/>',
  ship:'<path d="M4 15h16l-2.500 5h-11z"/><path d="M7 15V9h10v6M12 9V4"/>',
  car:'<path d="M4 16v-4l2-5h12l2 5v4zM4 12h16"/><circle cx="7.500" cy="17" r="1.800"/><circle cx="16.500" cy="17" r="1.800"/>',
""".replace('.500', '.5').replace('.800', '.8')
ADS = '''/*KWADS_BEGIN*/
/* 항공권·배편 상품 (한국어만, i18n_work/patch_keywords.py). Trip.com 항공권 페이지 5곳은 2026-12-27 열리는 것 확인. 가격은 안 적음. */
const FLIGHT_ADS = [["osaka","서울 → 오사카","seoul-to-osaka/airfares-sel-osa"],["tokyo","서울 → 도쿄","seoul-to-tokyo/airfares-sel-tyo"],["fukuoka","서울 → 후쿠오카","seoul-to-fukuoka/airfares-sel-fuk"],["hokkaido","서울 → 삿포로","seoul-to-sapporo/airfares-sel-spk"],["okinawa","서울 → 오키나와","seoul-to-okinawa/airfares-sel-oka"]];
const flightU = p => "https://kr.trip.com/flights/"+p+"/?Allianceid=11318805&SID=338752058&trip_sub1=gonihon_flight";
function flightCards(all){
  return FLIGHT_ADS.filter(f=>all||dealCy(f[0])).map(f=>dealA(flightU(f[2]), `<span class="dlk"><span>항공권 · Trip.com</span></span><b>${esc(f[1])} 항공권</b><span class="dld">날짜를 고르면 항공사별 요금을 비교할 수 있어요.</span><span class="dlgo">Trip.com에서 보기 →</span>`)).join("");
}
function gAds(b){
  if(((window.I18N&&window.I18N.lang)||"ko")!=="ko") return "";
  const h = `<h4><span class="gbi">${gsvg(b.icon)}</span>${esc(b.h)}</h4>`;
  if(b.k==="flight") return `<div class="gblk">${h}<div class="dlgrid">${flightCards(true)}</div><p class="adnote"><b>광고</b> Trip.com 제휴 링크예요. 이 링크로 예약하면 Go Nihon Trip이 수수료를 받아요.</p></div>`;
  const p = typeof KLOOK!=="undefined" && klookOn() && KLOOK.camellia; if(!p) return "";
  return `<div class="gblk">${h}<div class="dlgrid">${dealA(klookU(p.p), `<span class="dlk"><span>${esc(p.k)} · 클룩</span></span><b>${esc(p.n)}</b><span class="dld">${esc(p.d)}</span><span class="dlgo">클룩에서 보기 →</span>`)}</div><p class="adnote"><b>광고</b> ${KLOOK_NOTE}</p></div>`;
}
const gLinks = b => `<div class="gblk"><h4><span class="gbi">${gsvg(b.icon)}</span>${esc(b.h)}</h4><p class="kwl">${b.links.map(l=>`<a href="${ROUTED?window.NT_BASE+LPRE+l[0]:"#"}">${esc(l[1])} →</a>`).join("")}</p></div>`;
/*KWADS_END*/
'''
CSS = '/*KWCSS_BEGIN*/.kwl{display:flex;flex-wrap:wrap;gap:8px;margin:0}.kwl a{padding:9px 14px;border:1px solid var(--line);border-radius:999px;background:var(--surface);color:var(--ai);font-size:14px;font-weight:600;text-decoration:none}/*KWCSS_END*/\n'

def rep(s, a, b, tag):
    if b in s: return s
    assert s.count(a) == 1, (tag, a[:60], s.count(a)); return s.replace(a, b)
def view(s, tag):   # gBlock: links·ads 종류, 좁은 표
    s = re.sub(r'/\*KWADS_BEGIN\*/.*?/\*KWADS_END\*/\n', '', s, flags=re.S)
    s = rep(s, 'function gBlock(b){\n', 'function gBlock(b){\n  if(b.type==="links") return gLinks(b); if(b.type==="ads") return gAds(b);\n', tag)
    s = s.replace('function gBlock(b){\n', ADS + 'function gBlock(b){\n', 1)
    s = re.sub(r'(  if\(b\.type==="table"\) return .*</table></div>)(</div>`;)', lambda m: m.group(1) + '${b.foot?`<p class="gfoot">${esc(b.foot)}</p>`:""}' + m.group(2), s)   # 표 아래 주의 문구
    if "  plane:'" not in s: s = rep(s, "  passport:'<rect", ICONS + "  passport:'<rect", tag)
    return s
def data(s, tag):
    m = re.search(r'^const GUIDE = (.*?);?$', s, re.M); g = json.loads(m.group(1).rstrip(';'))
    g['secs'] = [x for x in g['secs'] if x['key'] not in KEYS]
    i = [x['key'] for x in g['secs']].index('entry')
    g['secs'][i+1:i+1] = [{k: v for k, v in x.items() if k not in ('t', 'd')} for x in SECS]
    e = next(x for x in g['secs'] if x['key'] == 'season')
    e['blocks'] = [b for b in e['blocks'] if b.get('mark') != 'typh'] + [TYPHOON]
    return s[:m.start()] + 'const GUIDE = ' + json.dumps(g, ensure_ascii=False) + ';' + s[m.end():]

EDITS = [   # (원본 파일, 찾을 글, 바꿀 글): html·pre와 원본에 똑같이 적용
 ('sitegen/deals_view.js', '["tours","투어·체험"],["pkg","패키지 여행"],', '["tours","투어·체험"],["air","항공권·배편"],["pkg","패키지 여행"],'),
 ('sitegen/deals_view.js', 'DEAL_TABS.filter(x=>x[0]!=="pkg")', 'DEAL_TABS.filter(x=>x[0]!=="pkg"&&x[0]!=="air")'),
 ('sitegen/deals_view.js', 't==="stay"||t==="pkg" ? []', 't==="stay"||t==="pkg"||t==="air" ? []'),
 ('sitegen/deals_view.js', '  if((t==="pkg"||!t)&&dealKo())', '  if(t==="air") FLIGHT_ADS.forEach(f=>set.add(f[0]));\n  if((t==="pkg"||!t)&&dealKo())'),
 ('sitegen/deals_view.js', '    pkg: () => sec("pkg"', '    air: () => sec("air","항공권·배편", (flightCards()?`<h4 class="dlh">서울 출발 항공권</h4><div class="dlgrid">${flightCards()}</div>`:"") + (typeof klookDeals==="function"?klookDeals(["camellia"],"부산–후쿠오카 배편"):"") + `<p class="dlmore"><a href="${ROUTED?window.NT_BASE+LPRE+"guide/flight/":"#guide"}">일본 직항 도시와 예약 전에 볼 것 →</a></p>`),\n    pkg: () => sec("pkg"'),
 ('sitegen/deals_view.js', '["stay","attractions","tours",...(dealKo()?["pkg"]:[]),"esim"].map', '["stay","attractions","tours",...(dealKo()?["air","pkg"]:[]),"esim"].map'),
 ('i18n_work/patch_deals.py', '["stay","attractions","tours","esim",...(dealKo()?["pkg"]:[])]', '["stay","attractions","tours","esim",...(dealKo()?["pkg","air"]:[])]'),
 ('i18n_work/patch_deals.py', '    esim:["일본 eSIM 특가 – 바로', '    air:["일본 항공권·부산 후쿠오카 배편 예약","서울에서 오사카·도쿄·후쿠오카·삿포로·오키나와로 가는 항공권과 부산–후쿠오카 배편 예약 링크."],\n    esim:["일본 eSIM 특가 – 바로'),
 ('i18n_work/patch_klook.py', '  joypass:{city:"osaka"', '  tokyotower:{city:"tokyo", p:"4911-tokyo-tower-main-observatory-ticket-tokyo", k:"입장권", n:"도쿄 타워 전망대 티켓", d:"도쿄 시내를 내려다보는 붉은 탑의 전망대 입장권이에요."},\n  camellia:{city:"fukuoka", p:"92564-camellia-line-fukuoka-busan", k:"배편", n:"부산–후쿠오카 뉴카멜리아 편도 승선권", d:"출발지를 부산이나 후쿠오카로 고를 수 있어요. 객실 등급마다 값이 달라요."},\n  joypass:{city:"osaka"'),
 ('i18n_work/patch_klook.py', 'const KLOOK_ATTR = ["tokyopass",', 'const KLOOK_ATTR = ["tokyopass","tokyotower",'),
 ('i18n_work/patch_klook.py', 'const KLOOK_SPOT = {arashiyama', 'const KLOOK_SPOT = {s_tokyotower:["tokyotower"], arashiyama'),
 ('sitegen/stay_view.js', '${stayList("숙소 종류", STAY_TYPES)}`;', '${stayList("숙소 종류", STAY_TYPES)}${((window.I18N&&window.I18N.lang)||"ko")==="ko"?stayList("캡슐호텔 예약 전에 알아 둘 점", STAY_CAPSULE):""}`;'),
 ('sitegen/stay_view.js', 'const STAY_TYPES = [', '/* 캡슐호텔 (한국어만, 2026-12-27, 근거 gotokyo.org 캡슐호텔 안내) */\nconst STAY_CAPSULE = ["값: 도쿄 관광 공식 안내 기준 1박 2,000~5,000엔 정도예요. 성수기엔 더 올라요.","크기: 폭 약 1.2m, 길이 2m, 높이 1m예요. 누워서 쉬는 공간이라고 보면 돼요.","남녀 구분: 남성 전용이 많고, 여성 전용이나 층을 나눈 곳도 있어요. 둘이 가면 따로 자는 곳이 많으니 먼저 확인하세요.","짐: 가방은 사물함에 넣고, 큰 캐리어는 보통 프런트에 맡겨요.","캡슐 문은 잠기지 않아요. 여권과 지갑은 사물함에 넣어 두세요."];\nconst STAY_TYPES = ['),
]
def edits(s, only, tag):
    for f, a, b in EDITS:
        if only and f != only: continue
        if b in s: continue
        assert a in s, (tag, a[:60]); s = s.replace(a, b)
    return s
for fn in HTML:
    s = open(fn, encoding='utf-8').read()
    s = data(view(s, fn), fn)
    for x in SECS:
        s = re.sub(r'guide_%s:"[^"]*",' % x['key'], '', s)
    s = rep(s, 'guide_medicine:"일본에서', ''.join(f'guide_{x["key"]}:"{x["t"]}",' for x in SECS) + 'guide_medicine:"일본에서', fn)
    s = rep(s, 'guide_medicine:"일본 여행 중', ''.join(f'guide_{x["key"]}:"{x["d"]}",' for x in SECS) + 'guide_medicine:"일본 여행 중', fn)
    s = re.sub(r'/\*KWCSS_BEGIN\*/.*?/\*KWCSS_END\*/\n', '', s, flags=re.S)
    s = rep(s, '/*DLCSS_BEGIN*/', CSS + '/*DLCSS_BEGIN*/', fn)
    s = edits(s, '', fn)
    open(fn, 'w', encoding='utf-8').write(s); print('ok', fn)
fn = f'{W}/sitegen/guide_view.js'; s = view(open(fn, encoding='utf-8').read(), fn); open(fn, 'w', encoding='utf-8').write(s)
fn = f'{W}/sitegen/guide_data.js'; s = data(open(fn, encoding='utf-8').read(), fn); open(fn, 'w', encoding='utf-8').write(s)
fn = f'{W}/sitegen/index_rules.py'; s = open(fn, encoding='utf-8').read()
a = "    if path == 'guide/medicine/' and lang != 'ko': return False   # 한국어만 있는 페이지 (patch_medicine.py)\n"
b = a + "    if lang != 'ko' and path in {" + ', '.join(f"'guide/{k}/'" for k in KEYS) + "}: return False   # 한국어만 (patch_keywords.py)\n"
s = rep(s, a, b, fn); open(fn, 'w', encoding='utf-8').write(s)
for f in sorted({e[0] for e in EDITS}):
    fn = f'{W}/{f}'; s = edits(open(fn, encoding='utf-8').read(), f, fn); open(fn, 'w', encoding='utf-8').write(s)
print('done')
