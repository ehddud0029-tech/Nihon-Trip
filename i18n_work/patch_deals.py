# 할인·예약 모음 페이지(deals/, 탭 stay·attractions·tours·esim) 추가 (2026-12-05, 사용자 요청).
# 화면 코드 sitegen/deals_view.js → html·backup pre의 DEALS 블록. 메뉴·하단 탭 '할인 예약'(한국어·영어에서만 보임).
# gen.py 경로(한·영만), index_rules.py(검색 제외), verify2.py에도 적용. 여러 번 돌려도 안전. 번역 tr_67(영어).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from patch_weather import block
W = '/home/claude'
FILES = [f'{W}/tabishiori.html', f'{W}/i18n_work/backup/tabishiori.pre.html']
VIEW = '/*DEALS_BEGIN*/\n' + open(f'{W}/sitegen/deals_view.js', encoding='utf-8').read().strip() + '\n/*DEALS_END*/'
CSS = """/*DLCSS_BEGIN*/
html:not([lang=ko]):not([lang=en]) [data-view=deals]{display:none!important}
.dlsec{margin-top:22px}.dlh{margin:16px 0 8px;font-size:15px}.dltop{margin:6px 0 4px}
.dlgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px}.dlgrid.one{grid-template-columns:minmax(0,1fr)}
.dlc{display:flex;flex-direction:column;gap:4px;padding:14px 16px;border:1px solid var(--line);border-radius:var(--r);background:var(--surface);color:inherit;text-decoration:none}
.dlc:hover{border-color:#287DFA}.dlc b{font-size:15.5px;line-height:1.4}.dlk{font-size:11.5px;font-weight:700;color:#287DFA}.dld{font-size:13.5px;color:var(--ink-2);line-height:1.55}
.dlgo{margin-top:auto;padding-top:8px;font-size:13.5px;font-weight:700;color:#287DFA}
.dlbig{background:linear-gradient(135deg,#eef4ff,#fff);border-color:#b9d1ff}.dlbig b{font-size:19px}.dlbig .dlgo{color:#B5452B}
.dlmore{margin:10px 0 0}.dlmore a{font-weight:600}
.dlk{display:flex;gap:6px;flex-wrap:wrap}.dlcy{color:var(--ink-2);font-weight:600}.dlcy::before{content:"·";margin-right:6px;color:var(--line)}
.dlcities{margin:12px 0 2px;flex-wrap:wrap}.dlnone{margin:12px 0;color:var(--ink-2)}
.dlph{padding:0;overflow:hidden}.dlimg{display:block;width:100%;aspect-ratio:16/10;object-fit:cover;background:var(--line)}.dlbody{display:flex;flex-direction:column;gap:4px;padding:12px 16px 14px;flex:1}.dlphs{margin:6px 0 0;font-size:12px}.dldiff{font-size:12.5px;color:#B5452B;font-weight:600}
.dlt{font-size:12.5px;font-weight:600}.dlpi{margin:0 0 10px}.dlnv{margin:12px 0 0}
/*DLCSS_END*/"""
ICON = '<path d="M3 12V5a2 2 0 0 1 2-2h7l9 9-9 9-9-9z"/><circle cx="8" cy="8" r="1.5"/>'
NAV = ('<a href="#deals" data-view="deals"><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">'
       + ICON + '</svg><span>할인 예약</span></a>\n      ')
MTAB = ('<a href="#deals" data-view="deals"><i><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'
        + ICON + '</svg></i>할인 예약</a>\n')
META = """/*DLMETA_BEGIN*/
function dealsMeta(L){
  const M = {ko:{"":["일본 여행 할인·예약 모음 – 호텔 특가·입장권·투어·eSIM","도쿄·오사카·교토·삿포로·후쿠오카 호텔 할인, 디즈니·USJ·팀랩 입장권, 후지산·교토 근교 투어, 일본 eSIM 특가 링크를 한곳에 모았어요."],
    stay:["일본 호텔 할인 예약 – 도시별 숙소 특가","도쿄·오사카·교토·나고야·삿포로·후쿠오카 호텔 할인과 역 가까운 추천 숙소 예약 링크."],
    attractions:["일본 어트랙션 입장권 – 디즈니·USJ·팀랩·시부야 스카이","도쿄 디즈니 리조트, 유니버설 스튜디오 재팬, 팀랩, 시부야 스카이, 추라우미 수족관 입장권과 교통 패스."],
    tours:["일본 근교 투어·체험 – 후지산·교토·비에이·유후인","후지산 당일 투어, 교토·나라 투어, 기모노 체험, 비에이·후라노, 유후인·벳푸, 미야지마 투어 예약 링크."],
    pkg:["일본 패키지 여행 – 도쿄·오사카·후쿠오카·삿포로·오키나와·나고야","네이버 여행에서 고른 도쿄·후지산, 오사카·교토, 후쿠오카·규슈, 삿포로·홋카이도, 오키나와, 나고야 한국 출발 인기 패키지 여행 상품."],
    air:["일본 항공권·부산 후쿠오카 배편 예약","서울에서 오사카·도쿄·후쿠오카·삿포로·오키나와로 가는 항공권과 부산–후쿠오카 배편 예약 링크."],
    esim:["일본 eSIM 특가 – 바로 개통되는 데이터 eSIM","QR로 바로 개통되는 일본 eSIM 특가와 eSIM·포켓와이파이·유심 비교."]},
   en:{"":["Japan Travel Deals – Hotels, Attraction Tickets, Tours & eSIM","Hotel deals in Tokyo, Osaka, Kyoto, Sapporo and Fukuoka, Disney, USJ and teamLab tickets, day tours from Tokyo and Kyoto, and Japan eSIM offers in one place."],
    stay:["Japan Hotel Deals – Discounted Stays by City","Hotel deals in Tokyo, Osaka, Kyoto, Nagoya, Sapporo and Fukuoka, plus recommended hotels near stations."],
    attractions:["Japan Attraction Tickets – Disney, USJ, teamLab & Shibuya Sky","Tickets for Tokyo Disney Resort, Universal Studios Japan, teamLab, Shibuya Sky and Churaumi Aquarium, plus sightseeing passes."],
    tours:["Japan Day Tours & Experiences – Mt Fuji, Kyoto, Biei, Yufuin","Mt Fuji day tours, Kyoto and Nara tours, kimono rental, Biei and Furano, Yufuin and Beppu, and Miyajima tours."],
    esim:["Japan eSIM Deals – Data eSIM You Can Activate Instantly","Japan eSIM offers that activate by QR code, plus a comparison of eSIM, pocket Wi-Fi and SIM cards."]}};
  const m = (M[L]||M.en)[dealTabs().some(x=>x[0]===st.sub)?st.sub:""];
  return {title:m[0]+" | Go Nihon Trip", desc:m[1]};
}
/*DLMETA_END*/"""
R = [
 ('  if(s.view==="drink") return DRINK_CITIES', '  if(s.view==="deals") return "deals/";\n  if(s.view==="drink") return DRINK_CITIES'),
 ('  if(seg[0]==="drink"){', '  if(seg[0]==="deals"){ st.view="deals"; st.city="all"; return; }\n  if(seg[0]==="drink"){'),
 ('||st.view==="drink");', '||st.view==="drink"||st.view==="deals");'),
 ('  if(st.view==="drink") return drinkMeta(L,T);', '  if(st.view==="drink") return drinkMeta(L,T);\n  if(st.view==="deals") return dealsMeta(L);'),
 ('  if(s.view==="drink") return !DRINK_CITIES', '  if(s.view==="deals") return ["stay","attractions","tours","esim",...(dealKo()?["pkg","air"]:[])].includes(t)?t:"";\n  if(s.view==="drink") return !DRINK_CITIES'),
 ('  if(seg[0]==="drink"&&n===2&&', '  if(seg[0]==="deals"&&n===2&&["stay","attractions","tours","esim",...(dealKo()?["pkg","air"]:[])].includes(l)) return l;\n  if(seg[0]==="drink"&&n===2&&'),
 ('<a href="#guide" data-view="guide"><svg', NAV + '<a href="#guide" data-view="guide"><svg'),
 ('  <a href="#guide" data-view="guide"><i>', MTAB + '  <a href="#guide" data-view="guide"><i>'),
]
for fn in FILES:
    s = open(fn, encoding='utf-8').read()
    s = block(s, '/*DLCSS_BEGIN*/', '/*DLCSS_END*/', CSS, 'footer{border-top:1px solid var(--line);')
    s = block(s, '/*DEALS_BEGIN*/', '/*DEALS_END*/', VIEW, '/*SUBTAB_BEGIN*/')
    s = block(s, '/*DLMETA_BEGIN*/', '/*DLMETA_END*/', META, 'function setMeta(sel,val)')
    for a, b in R:
        if b in s: continue
        if b.startswith(('<a href="#deals"', '  <a href="#deals"')) or a.lstrip().startswith('<a href="#guide"'):
            if s.count('<a href="#deals" data-view="deals">') >= 2: continue   # 메뉴 칸은 이미 있음(자리는 아래에서 옮김)
        assert s.count(a) == 1, (fn, a[:60], s.count(a)); s = s.replace(a, b)
    # 메뉴 순서: '할인 예약'을 '추천 일정' 바로 다음 칸으로 (2026-12-05, 사용자 요청) — PC 상단 메뉴·모바일 하단 탭 둘 다
    L = s.split('\n')
    for _ in range(2):
        di = [i for i, x in enumerate(L) if 'data-view="deals"><' in x and x.lstrip().startswith('<a href="#deals"')]
        ii = [i for i, x in enumerate(L) if x.lstrip().startswith('<a href="#itin" data-view="itin">')]
        assert len(di) == 2 and len(ii) == 2, (fn, di, ii)
        for d, it in zip(di, ii):
            if d == it + 1: continue
            line = L.pop(d); L.insert(it + 1, line); break
    s = '\n'.join(L)
    open(fn, 'w', encoding='utf-8').write(s); print('ok', fn)

# gen.py: 한·영만 경로 생성
g = f'{W}/sitegen/gen.py'; s = open(g, encoding='utf-8').read()
a = 'r.push("drink/","drink/types/","drink/visit/","drink/carry/");'
b = a + ' if(typeof dealOn==="function"&&dealOn()) for(const t of dealTabs().map(x=>x[0])) r.push(`deals/${t?t+"/":""}`);'
if b not in s:
    assert s.count(a) == 1; s = s.replace(a, b); open(g, 'w', encoding='utf-8').write(s); print('ok gen')
# index_rules.py: 제휴 링크 모음이라 검색 제외
p = f'{W}/sitegen/index_rules.py'; s = open(p, encoding='utf-8').read()
a = "    if a in JP_TOPIC_DROP: return False\n"
b = a + "    if a == 'deals': return False   # 할인·예약 모음(제휴 링크만, patch_deals.py)\n"
if b not in s:
    assert s.count(a) == 1; s = s.replace(a, b); open(p, 'w', encoding='utf-8').write(s); print('ok rules')
# verify2.py: 영어에서 탭까지 돌기
v = f'{W}/i18n_work/verify2.py'; s = open(v, encoding='utf-8').read()
a = ' for(const t of ["types","visit","carry"]){ st.view="drink"; st.city="all"; st.sub=t; await R(); } st.sub="";'
b = a + ' if(typeof dealOn==="function"&&dealOn()){ for(const t of dealTabs().map(x=>x[0])){ st.view="deals"; st.city="all"; st.sub=t; await R(); } st.sub=""; }'
if b not in s:
    assert s.count(a) == 1; s = s.replace(a, b); open(v, 'w', encoding='utf-8').write(s); print('ok verify2')
