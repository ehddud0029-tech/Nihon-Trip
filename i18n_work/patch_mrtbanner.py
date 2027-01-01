# 마이리얼트립 다이나믹 배너 (2026-12-12, 사용자 요청: 광고 배너 업데이트 → 다이나믹 배너 선택)
# 파트너 계정 배너 id 633 '고객 관심 기반 추천'(추천 상품 피드, 680×200, 테두리), 도메인 gonihontrip.com 등록됨.
# g.js가 하는 일(widgets.html iframe 삽입)을 그대로 iframe으로 넣어요(SPA·정적 생성에서 document.currentScript 문제 없음).
# 자리: 첫 화면 'N월 추천 투어·숙소' 아래, 할인 예약 '전체' 탭 맨 위. 한국어만(위젯 상품이 한국어).
# 공정위 지침에 따라 배너 바로 옆에 경제적 이해관계 문구. html·backup pre·deals_view.js에 같이 적용, 여러 번 돌려도 안전.
# 2027-01-01(사용자 요청: 일본 상품만): 633은 방문자 관심사로 전 세계 상품이 나와서, 상품 직접 선택 배너 id 1012 '일본 인기 티켓·패스'(MRT_HOT_ATTR 10개)로 바꿈. 아래 투어 탭의 927(일본 투어)과 안 겹침.
W = '/home/claude'
FILES = [f'{W}/tabishiori.html', f'{W}/i18n_work/backup/tabishiori.pre.html']
DVIEW = f'{W}/sitegen/deals_view.js'
ID, CODE, WD, HT = 1012, 'MRTW-2b8d5cec2d30482bab7d9f9f56ead017', 680, 200

BLOCK = '''/*MRTBANNER_BEGIN*/
/* 마이리얼트립 다이나믹 배너 (한국어만, i18n_work/patch_mrtbanner.py) */
const MRT_SRC = "https://ads-partners.myrealtrip.com/widgets.html?id=%d&trackingCode=%s&template=carousel&height=%d&bordered=true";
const mrtOn = () => ((window.I18N&&window.I18N.lang)||"ko")==="ko";
const mrtNote = `<p class="adnote"><b>광고</b> 마이리얼트립과 함께하는 마케팅 파트너십을 통해, 여행자가 구매할 때마다 일정 비율의 수수료를 지급받습니다.</p>`;
const mrtFrame = sub => `<iframe class="mrtb mrtc" data-src="${MRT_SRC}&subId=${sub}" height="%d" scrolling="no" referrerpolicy="origin" loading="lazy" title="마이리얼트립 일본 인기 티켓·패스"></iframe>`;
function mrtHome(){ return ""; }   // 2026-12-25 사용자 요청: 첫 화면 위 '일본 인기 투어'(927)와 겹쳐서 아래 633 배너는 뺌
function mrtDeals(){ return mrtOn() ? `<section class="dlsec mrtsec"><h3 class="sgh"><span>마이리얼트립 일본 인기 티켓·패스</span></h3>${mrtFrame("deals")}${mrtNote}</section>` : ""; }
window.addEventListener("message", e=>{ if(e.origin!=="https://ads-partners.myrealtrip.com") return; const m=e.data||{}; if(m.type!=="mrt-widget-resize") return;
  document.querySelectorAll("iframe.mrtb").forEach(f=>{ if(f.contentWindow===e.source){ if(m.width) f.width=String(m.width); if(m.height) f.height=String(m.height); } }); });
/*MRTBANNER_END*/''' % (ID, CODE, HT, HT)
CSS = '/*MRTCSS*/iframe.mrtb{display:block;border:0;max-width:100%;margin-top:6px}.mrtsec .adnote{margin-top:6px}/*MRTCSS_END*/'

HOME = ('${typeof adMonth==="function"?adMonth(M):""}', '${typeof adMonth==="function"?adMonth(M):""}${typeof mrtHome==="function"?mrtHome():""}')
DEAL = ('   ${dealCityBar(t)}\n   ${body}', '   ${dealCityBar(t)}\n   ${!t&&!st.dcity&&typeof mrtDeals==="function"?mrtDeals():""}\n   ${body}')

def rep(s, a, b, fn):
    if b in s or (a is DEAL[0] and '${!t&&!st.dcity&&typeof mrtDeals==="function"?mrtDeals():""}' in s): return s   # 사이에 쿠폰 배너(patch_klookcp)가 들어와도 통과
    assert s.count(a) == 1, (fn, a[:40], s.count(a)); return s.replace(a, b)

for fn in FILES:
    s = open(fn, encoding='utf-8').read()
    s = rep(s, *HOME, fn); s = rep(s, *DEAL, fn)
    for beg, end, new, anchor in (('/*MRTBANNER_BEGIN*/', '/*MRTBANNER_END*/', BLOCK, '/*VISITNOTE_BEGIN*/'), ('/*MRTCSS*/', '/*MRTCSS_END*/', CSS, '</style>')):
        if beg in s:
            i = s.index(beg); j = s.index(end) + len(end); s = s[:i] + new + s[j:]
        else:
            i = s.index(anchor); s = s[:i] + new + '\n' + s[i:]
    open(fn, 'w', encoding='utf-8').write(s); print('ok', fn)
d = open(DVIEW, encoding='utf-8').read(); open(DVIEW, 'w', encoding='utf-8').write(rep(d, *DEAL, DVIEW)); print('ok', DVIEW)
