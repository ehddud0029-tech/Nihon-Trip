# 마이리얼트립 이번 주 인기 티켓·패스·투어 + 추천 일정 날짜별 연결 (2026-12-25, 사용자 요청)
# - 상품: 파트너 실험실 '이번 주 추천 글감'(일본·판매순, 12/14~12/20 데이터)과 12-19에 만든 마이링크. 가격·평점 안 적음.
# - 할인 예약: 어트랙션·입장권 탭에 '마이리얼트립 인기 입장권·교통 패스', 투어·체험 탭에 '마이리얼트립 인기 투어 더 보기'.
# - 추천 일정: 그날 일정에 맞는 상품(USJ 날 → USJ 입장권, 비에이 날 → 비에이 투어, 1일차 → 공항 열차 등)을 '이날 쓰기 좋은 티켓·투어'로.
# - 한국어만, 사진 없이 글 카드(사진 모음에 없는 상품), 경제적 이해관계 문구(mrtNote) 함께. 여러 번 돌려도 안전.
# - patch_hsbox.py 다음에 돌려 주세요. html·backup pre·deals_view.js·itin_view.js에 같이 적용.
import re
W = '/home/claude'
HTML = [f'{W}/tabishiori.html', f'{W}/i18n_work/backup/tabishiori.pre.html']
DVIEW, IVIEW = f'{W}/sitegen/deals_view.js', f'{W}/sitegen/itin_view.js'

BLOCK = r'''/*MRTHOT_BEGIN*/
/* 마이리얼트립 인기 티켓·패스·투어 (한국어만, i18n_work/patch_mrthot.py, 2026-12-25 판매순) */
const MRT_HOT = {
  usj:{city:"osaka", u:"https://myrealt.rip/1LDaNa2", k:"입장권", n:"유니버설 스튜디오 재팬(USJ) 1일 입장권", d:"USJ에 하루 동안 들어가는 1일권이에요."},
  usjx:{city:"osaka", u:"https://myrealt.rip/1I1Jt2e", k:"입장권", n:"USJ 익스프레스 패스 4", d:"인기 어트랙션 4개를 짧은 줄로 타는 패스예요. 입장권은 따로 필요해요."},
  amazing:{city:"osaka", u:"https://myrealt.rip/1LDbjd7", k:"교통·관광 패스", n:"오사카 주유패스 1일권·2일권", d:"오사카 지하철·버스를 타고 오사카성 천수각·도톤보리 크루즈 등 시설에 들어가는 패스예요."},
  rapit:{city:"osaka", u:"https://myrealt.rip/1LDak01", k:"공항 열차", n:"난카이 라피트 편도 E-티켓 (간사이공항↔난바)", d:"간사이공항에서 난바까지 지정석 특급으로 바로 가요."},
  haruka:{city:"osaka", u:"https://myrealt.rip/1LDbA15", k:"공항 열차", n:"하루카 특급열차 티켓 (간사이공항↔덴노지·오사카·교토)", d:"간사이공항에서 오사카역·교토역으로 가는 JR 특급이에요. QR로 바로 타요."},
  skyliner:{city:"tokyo", u:"https://myrealt.rip/1LDbR24", k:"공항 열차", n:"나리타공항 스카이라이너 티켓", d:"나리타공항에서 우에노·닛포리까지 가장 빠른 특급이에요."},
  skymetro:{city:"tokyo", u:"https://myrealt.rip/1I1Fkb6", k:"공항 열차+패스", n:"스카이라이너 왕복 + 도쿄 지하철 패스 콤보", d:"공항 왕복과 도쿄 지하철 무제한 패스를 한 번에 사요."},
  metro:{city:"tokyo", u:"https://myrealt.rip/1LDc75d", k:"교통 패스", n:"도쿄 메트로 패스 (24·48·72시간)", d:"도쿄 메트로·도에이 지하철을 정해진 시간 동안 마음껏 타요."},
  musky:{city:"nagoya", u:"https://myrealt.rip/1LDcGcb", k:"공항 열차", n:"나고야 뮤스카이 메이테츠 공항철도 편도", d:"주부공항에서 나고야역까지 메이테츠 특급 뮤스카이로 가요."},
  junpei:{city:"hokkaido", u:"https://myrealt.rip/1LDbpb5", k:"투어", n:"쥰페이 식사 포함 삿포로 비에이·후라노 버스투어", d:"삿포로에서 출발해 비에이·후라노를 돌고 쥰페이에서 식사해요. DSLR 사진 촬영 포함."},
  churaumi:{city:"okinawa", u:"https://myrealt.rip/1I1PAab", k:"입장권", n:"츄라우미 수족관 입장권", d:"북부 모토부의 츄라우미 수족관 입장권을 미리 사 둘 수 있어요."},
  kerama:{city:"okinawa", u:"https://myrealt.rip/1I1O2f5", k:"체험", n:"케라마 제도 1일 투어 (스노클링)", d:"케라마 제도에서 스노클링을 하는 1일 투어예요."},
  hita:{city:"fukuoka", u:"https://myrealt.rip/1I1PD55", k:"투어", n:"히타·유후인·유후다케·벳푸 버스투어", d:"후쿠오카에서 출발해 히타 옛 거리·유후인·벳푸를 하루에 돌아요."},
  irori:{city:"nagoya", u:"https://myrealt.rip/1I1PJ53", k:"투어", n:"나고야 출발 시라카와고·다카야마 버스투어 (이로리 식사)", d:"나고야에서 출발해 시라카와고 합장촌과 다카야마 옛 거리를 돌아요."},
  osakyo:{city:"osaka", u:"https://myrealt.rip/1I1Iu88", k:"투어", n:"오사카 출발 교토 1일 버스투어", d:"오사카에서 출발해 교토 명소를 하루에 도는 버스투어예요."},
};
const MRT_HOT_ATTR = ["usj","usjx","amazing","churaumi","rapit","haruka","skyliner","skymetro","metro","musky"];
const MRT_HOT_TOUR = ["junpei","hita","irori","osakyo","kerama"];
/* 그날 일정의 장소 → 상품 */
const MRT_HOT_SPOT = {s_universal:["usj","usjx"], osakajo:["amazing"], dotonbori:["amazing"], s_aoiike:["junpei"], s_patchwork:["junpei"], churaumi:["churaumi"], s_yunotsubo:["hita"], n_shirakawa:["irori"], s_kinkakuji:["osakyo"], fushimi:["osakyo"]};
/* 첫날(공항 도착) → 공항 열차, 도쿄는 지하철 패스까지 */
const MRT_HOT_ARR = {tokyo:["skyliner","skymetro","metro"], osaka:["rapit","haruka"], kyoto:["haruka"], nagoya:["musky"], okinawa:["kerama"]};
const mrtHotOn = () => ((window.I18N&&window.I18N.lang)||"ko")==="ko";
function mrtHotCard(id){ const p = MRT_HOT[id]; if(!p) return "";
  return dealA(p.u, `${dealK(p.k+" · 마이리얼트립", p.city)}<b>${esc(p.n)}</b><span class="dld">${esc(p.d)}</span><span class="dlgo">마이리얼트립에서 보기 →</span>`); }
function mrtHotDeals(ids, h){
  if(!mrtHotOn()) return "";
  const l = ids.filter(k=>MRT_HOT[k]&&dealCy(MRT_HOT[k].city)).map(mrtHotCard).join("");
  return l ? `<h4 class="dlh">${h}</h4><div class="dlgrid">${l}</div>${mrtNote}` : "";
}
function itinHot(c, d, i){
  if(!mrtHotOn() || typeof adOn==="function" && !adOn()) return "";
  const ids = [];
  if(i===0 && c.n>0){ const a = c.key.startsWith("kyoto") ? "kyoto" : /^(hakone|kobe|nara|fuji|itoshima|hakodate|furano|ishigaki|miyako|takayama)/.test(c.key) ? "" : c.city; (MRT_HOT_ARR[a]||[]).forEach(k=>ids.push(k)); }
  d.s.forEach(s=>(MRT_HOT_SPOT[s]||[]).forEach(k=>{ if(!(k==="osakyo"&&c.key==="kyoto-2n3d")) ids.push(k); }));   // 교토에 묵는 일정엔 오사카 출발 투어 안 붙임
  const u = [...new Set(ids)].slice(0,3); if(!u.length) return "";
  return `<div class="ieat ihot"><span class="ieh">이날 쓰기 좋은 티켓·투어 · 광고</span>${u.map(k=>{const p=MRT_HOT[k];return `<a class="ieatc" href="${p.u}" target="_blank" rel="sponsored noopener"><b>${esc(p.n)}</b><em>${esc(p.k)}</em><span>마이리얼트립</span><i>›</i></a>`;}).join("")}<small class="ihotn">마이리얼트립 마케팅 파트너십으로 구매 시 일정 비율의 수수료를 받아요.</small></div>`;
}
/*MRTHOT_END*/
'''
CSS = '.ihot .ieh::before{content:"🎟️ "}.ihot .ieatc em{font-style:normal;font-size:12px;color:var(--accent,#c0392b)}.ihot .ihotn{font-size:11.5px;color:var(--ink-2)}\n'

def sub1(s, a, b, tag):
    if b in s: return s
    assert a in s, tag; return s.replace(a, b, 1)

ATTR_A = 'sec("attractions","어트랙션·입장권", dealList('
ATTR_B = 'sec("attractions","어트랙션·입장권", (typeof mrtHotDeals==="function"?mrtHotDeals(MRT_HOT_ATTR,"마이리얼트립 인기 입장권·교통 패스"):"") + dealList('
TOUR_A = '+ dealMrtCards() +'
TOUR_B = '+ dealMrtCards() + (typeof mrtHotDeals==="function"?mrtHotDeals(MRT_HOT_TOUR,"마이리얼트립 인기 투어 더 보기"):"") +'
DAY_A = '${itinEat(d,i,c.city,ieSeen)}</li>'
DAY_B = '${typeof itinHot==="function"?itinHot(c,d,i):""}${itinEat(d,i,c.city,ieSeen)}</li>'

for f in HTML:
    s = open(f, encoding='utf-8').read()
    s = re.sub(r'/\*MRTHOT_BEGIN\*/.*?/\*MRTHOT_END\*/\n', '', s, flags=re.S)
    assert '/*HSBOX_BEGIN*/' in s, f
    s = s.replace('/*HSBOX_BEGIN*/', BLOCK + '/*HSBOX_BEGIN*/', 1)
    if CSS not in s: s = s.replace('</style>', CSS + '</style>', 1)
    s = sub1(s, ATTR_A, ATTR_B, 'attr'); s = sub1(s, TOUR_A, TOUR_B, 'tour'); s = sub1(s, DAY_A, DAY_B, 'day')
    open(f, 'w', encoding='utf-8').write(s); print('ok', f)
for f, pairs in [(DVIEW, [(ATTR_A, ATTR_B), (TOUR_A, TOUR_B)]), (IVIEW, [(DAY_A, DAY_B)])]:
    s = open(f, encoding='utf-8').read()
    for a, b in pairs: s = sub1(s, a, b, f)
    open(f, 'w', encoding='utf-8').write(s); print('ok', f)
