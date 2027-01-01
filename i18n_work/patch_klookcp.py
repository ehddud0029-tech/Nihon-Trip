#!/usr/bin/env python3
# 클룩 쿠폰 배너 (2027-01-01, 사용자 요청)
# - 출처: 클룩 제휴 포털 '쿠폰 코드'(affiliate.klook.com/ko/my_ads/ad_promo_code)를 '대한민국'으로 거른 목록 + 각 쿠폰 '모든 정보 보기'의 이용약관.
#   이 목록에 없는 코드는 수수료가 안 쌓이고, 나라 제한이 있는 코드(JPWIN100OFF2=홍콩·마카오, BUSLAUNCH10=구미·호주 등, SHINKANSEN4U=일본)는 한국에서 못 써서 뺌.
# - 끝나는 날(end, 한국 시각)이 지나면 그 쿠폰은 자동으로 안 보임. 새 쿠폰은 KCP에 한 줄 추가하고 KCP_* 에 키를 넣음.
# - 트립닷컴 Go 재팬(TCP): 코드 입력이 아니라 '받기'형이라 코드 칸 없이 버튼 하나. 출처: kr.trip.com/sale/w/37676/gojapan.html(2027-01-01 확인). TRIPNAVER는 네이버 블로그 전용이라 넣지 않음.
# - 마이리얼트립(MCP): 파트너용 '범용 쿠폰 페이지' 2개(투어·티켓, 숙소)를 사용자 마이링크로 바꾼 것. 금액·조건은 2027-01-01 페이지에서 확인. 종료일 표시 없음, 예산 소진 시 종료.
# - 한국어만. patch_klook.py 다음에 실행(KLOOK_AID·klookOn 사용), 여러 번 돌려도 안전.
import re
W = '/home/claude'
HTML = [f'{W}/tabishiori.html', f'{W}/i18n_work/backup/tabishiori.pre.html']
SG = f'{W}/sitegen'

CSS = '''/*KCPCSS_BEGIN*/
.kcp{margin:14px 0 18px;padding:14px 16px 12px;border:1px solid #FFCDB0;border-radius:14px;background:#FFF6F0;min-width:0}
.kcph{display:flex;flex-wrap:wrap;align-items:baseline;gap:2px 8px;margin:0 0 10px}.kcph b{font-size:16px;color:var(--ink)}.kcph span{font-size:12.5px;color:var(--ink-2)}
.kcpl{display:grid;gap:8px;margin:0;padding:0;list-style:none}
.kcpl li{display:grid;grid-template-columns:124px minmax(0,1fr) 168px 96px;gap:14px;align-items:center;padding:10px 14px;border:1px solid var(--line);border-radius:10px;background:var(--surface)}
.kcpv{font-size:19px;font-weight:700;line-height:1.25;color:#C2410C;white-space:nowrap}
.kcpn b{display:block;font-size:14.5px;line-height:1.4}.kcpn small{display:block;font-size:12.5px;line-height:1.5;color:var(--ink-2)}
.kcpc{display:flex;flex-direction:column;align-items:center;gap:1px;width:100%;padding:6px 8px;border:1.5px dashed #E2733A;border-radius:8px;background:transparent;color:var(--ink);font:inherit;cursor:pointer}
.kcpc b{font-size:14px;letter-spacing:.3px}.kcpc small{font-size:11.5px;font-weight:600;color:#C2410C}.kcpc:hover{background:#FFF6F0}
.kcpg{display:block;padding:10px 6px;border-radius:8px;background:#C2410C;color:#fff;font-size:13.5px;font-weight:700;text-align:center;text-decoration:none;white-space:nowrap}.kcpg:hover{background:#9A3412}
.tcp{border-color:#B9CCF5;background:#F3F7FF}.tcp .kcpv{color:#1D4ED8}.tcp .kcpl li{grid-template-columns:124px minmax(0,1fr) 278px}.kcpw{font-size:13.5px;line-height:1.5;color:var(--ink)}.tcp .kcpg{margin-top:10px;padding:12px;font-size:15px;background:#1D4ED8}.tcp .kcpg:hover{background:#1E3A8A}
.mcp{border-color:#A9DDD3;background:#EFFAF7}.mcp .kcpv{color:#0F766E}.mcp .kcpl li{grid-template-columns:124px minmax(0,1fr) 278px}.mcp .kcpg{padding:12px;font-size:14.5px;background:#0F766E}.mcp .kcpg:hover{background:#115E59}
.kcp .adnote{margin-top:9px}
:root[data-theme="dark"] .kcp{background:#2A1E18;border-color:#5B3A28}:root[data-theme="dark"] .kcpv,:root[data-theme="dark"] .kcpc small{color:#FDA172}:root[data-theme="dark"] .kcpc:hover{background:#2A1E18}:root[data-theme="dark"] .tcp{background:#17203A;border-color:#33477A}:root[data-theme="dark"] .tcp .kcpv{color:#93B4FF}:root[data-theme="dark"] .mcp{background:#12302B;border-color:#27594F}:root[data-theme="dark"] .mcp .kcpv{color:#5EEAD4}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .kcp{background:#2A1E18;border-color:#5B3A28}:root:not([data-theme="light"]) .kcpv,:root:not([data-theme="light"]) .kcpc small{color:#FDA172}:root:not([data-theme="light"]) .kcpc:hover{background:#2A1E18}:root:not([data-theme="light"]) .tcp{background:#17203A;border-color:#33477A}:root:not([data-theme="light"]) .tcp .kcpv{color:#93B4FF}:root:not([data-theme="light"]) .mcp{background:#12302B;border-color:#27594F}:root:not([data-theme="light"]) .mcp .kcpv{color:#5EEAD4}}
@media (max-width:640px){.kcp{padding:12px}.kcpl li{grid-template-columns:minmax(0,1fr) 96px;gap:8px 10px;padding:12px}.kcpv,.kcpn{grid-column:1/-1}.kcpv{font-size:18px}.kcpn{margin-top:-6px}.tcp .kcpl li,.mcp .kcpl li{grid-template-columns:minmax(0,1fr)}.tcp .kcpw{margin-top:-4px;font-size:13px}}
/*KCPCSS_END*/
'''

JS = r'''/*KCP_BEGIN*/
/* 클룩 쿠폰 배너 (한국어만, i18n_work/patch_klookcp.py). end: 마지막 사용일(한국 날짜), 지나면 자동으로 숨김 */
const KCP = {
  bus:{v:"5% 할인", n:"일본 고속버스·공항버스", d:"한 번에 최대 7달러 할인 · 1인 5회까지", c:"BUSLAUNCH5", end:"2027-01-31", u:"japan-bus/", city:["tokyo","osaka"]},
  takayama:{v:"3,000엔 할인", n:"JR 다카야마·호쿠리쿠 패스(5일)", d:"'후쿠이 패스 포함' 패키지를 골라야 적용 · 1인 1회", c:"TAKAYAMA2800", end:"2027-03-31", u:"activity/2969-5-day-jr-takayama-hokuriku-area-tourist-pass-jr-pass/", city:["nagoya"]},
  luggage:{v:"6,000엔 할인", n:"신칸센 당일 짐 배송", d:"오사카·교토 ↔ 히로시마·후쿠오카 구간 · 1인 1회", c:"JRWDELIVERY", end:"2027-03-31", u:"activity/219194-same-day-delivery-west/", city:["osaka","hiroshima","fukuoka"]},
  htb:{v:"5% 할인", n:"하우스텐보스 1일권 + 하카타 왕복 열차", d:"최대 15달러 할인", c:"JRBUSAN26", end:"2027-03-31", u:"activity/221924-enjoy-huis-ten-bosch-ticket-round-trip-express-1-day-passport/", city:["fukuoka"]},
  hotel:{v:"5% 할인", n:"클룩 앱 첫 숙소 예약", d:"클룩 앱에서 숙소를 처음 예약할 때만 적용", c:"HOTELONAPP", end:"", u:"hotels/", city:null},
};
const KCP_DEALS = {"":["bus","takayama","luggage","htb","hotel"], stay:["hotel"], attractions:["bus","takayama","luggage","htb"]};
const KCP_ITIN = {"tokyo-fuji-4n5d":["bus"], "fuji-day":["bus"], "takayama-shirakawago-2n3d":["takayama"], "hiroshima-miyajima-1n2d":["luggage"]};
const kcpLive = k => !KCP[k].end || Date.now() <= Date.parse(KCP[k].end+"T23:59:59+09:00");
const kcpDay = e => { const [,m,d]=e.split("-"); return `${+m}월 ${+d}일까지`; };
function kcpBox(keys){
  if(typeof klookOn!=="function" || !klookOn()) return "";
  const l = (keys||[]).filter(kcpLive); if(!l.length) return "";
  return `<aside class="kcp" aria-label="클룩 할인 쿠폰"><p class="kcph"><b>🎫 클룩 할인 쿠폰</b><span>코드를 복사해서 클룩 결제 화면에 넣으세요.</span></p><ul class="kcpl">${l.map(k=>{ const p=KCP[k];
    return `<li><span class="kcpv">${esc(p.v)}</span><span class="kcpn"><b>${esc(p.n)}</b><small>${esc(p.d)}</small>${p.end?`<small>${kcpDay(p.end)}</small>`:""}</span><button type="button" class="kcpc" data-kcp="${p.c}" aria-label="쿠폰 코드 ${p.c} 복사"><b>${p.c}</b><small>코드 복사</small></button><a class="kcpg" href="https://www.klook.com/ko/${p.u}?aid=${KLOOK_AID}" target="_blank" rel="sponsored noopener">상품 보기</a></li>`; }).join("")}</ul>
   <p class="adnote"><b>광고</b> ${l.some(k=>KCP[k].end)?"선착순 쿠폰은 날짜 전에 끝날 수 있어요. ":""}${KLOOK_NOTE}</p></aside>`;
}
/* 트립닷컴 Go 재팬 쿠폰: 받기형(코드 없음). end 지나면 숨김 */
const TCP_URL = "https://kr.trip.com/sale/w/37676/gojapan.html?locale=ko-kr&curr=krw&Allianceid=11318805&SID=338752058&trip_sub1=gonihon_coupon";
const TCP_END = "2027-09-01";
const TCP = {
  air:{v:"50% 할인", n:"한국 출발 일본 항공권", d:"최대 10만원 할인", w:"매주 수요일 오전 11시 선착순"},
  hotel:{v:"50% 할인", n:"일본 호텔", d:"최대 10만원 할인", w:"매주 수요일 오전 11시 선착순"},
  usj:{v:"1+1", n:"유니버설 스튜디오 재팬 티켓", d:"2월 14일까지", w:"선착순, 쿠폰을 받고 예약", end:"2027-02-14"},
  stay3:{v:"5% 할인", n:"일본 호텔 3박 이상", d:"'일본 여행 쿠폰팩'에 들어 있어요", w:"'모두 발급받기'로 받기"},
};
const TCP_DEALS = {"":["air","hotel","usj","stay3"], stay:["hotel","stay3"], air:["air"], attractions:["usj"]};
function tcpBox(keys){
  if(((window.I18N&&window.I18N.lang)||"ko")!=="ko") return "";
  const on = e => !e || Date.now() <= Date.parse(e+"T23:59:59+09:00");
  const l = on(TCP_END) ? (keys||[]).filter(k=>on(TCP[k].end)) : []; if(!l.length) return "";
  return `<aside class="kcp tcp" aria-label="트립닷컴 일본 할인 쿠폰"><p class="kcph"><b>🎫 트립닷컴 일본 할인 쿠폰</b><span>코드 입력 없이, 로그인하고 쿠폰을 받으면 돼요.</span></p><ul class="kcpl">${l.map(k=>{ const p=TCP[k];
    return `<li><span class="kcpv">${esc(p.v)}</span><span class="kcpn"><b>${esc(p.n)}</b><small>${esc(p.d)}</small></span><span class="kcpw">${esc(p.w)}</span></li>`; }).join("")}</ul>
   <a class="kcpg" href="${esc(TCP_URL)}" target="_blank" rel="sponsored noopener">쿠폰 받으러 가기</a>
   <p class="adnote"><b>광고</b> 선착순 쿠폰은 금방 소진될 수 있어요. Trip.com 제휴 링크예요. 이 링크로 예약하면 Go Nihon Trip이 수수료를 받아요.</p></aside>`;
}
const tcpDeals = t => tcpBox((TCP_DEALS[t]||[]).filter(k=>k!=="usj" || !st.dcity || st.dcity==="osaka"));
/* 마이리얼트립 쿠폰: 받기형, 금액은 파트너용 쿠폰 페이지 기준 */
const MCP = {
  tour:{n:"해외 투어·티켓", u:"https://myrealt.rip/1Mqxa19"},
  stay:{n:"해외 숙소", u:"https://myrealt.rip/1Mqxg78"},
};
const MCP_DEALS = {"":["tour","stay"], stay:["stay"], attractions:["tour"], tours:["tour"]};
function mcpBox(keys){
  if(((window.I18N&&window.I18N.lang)||"ko")!=="ko" || !(keys||[]).length) return "";
  return `<aside class="kcp mcp" aria-label="마이리얼트립 할인 쿠폰"><p class="kcph"><b>🎫 마이리얼트립 할인 쿠폰</b><span>코드 입력 없이, 로그인하고 쿠폰을 받으면 돼요.</span></p><ul class="kcpl">${keys.map(k=>{ const p=MCP[k];
    return `<li><span class="kcpv">최대 3,000원</span><span class="kcpn"><b>${esc(p.n)}</b><small>15만원 이상 3,000원 · 5만원 이상 1,000원 할인</small><small>받은 날부터 7일 안에 사용</small></span><a class="kcpg" href="${p.u}" target="_blank" rel="sponsored noopener">쿠폰 받으러 가기</a></li>`; }).join("")}</ul>
   <p class="adnote"><b>광고</b> 선착순이라 일찍 끝날 수 있고, 일부 상품에는 쓸 수 없어요. 마이리얼트립 마케팅 파트너십으로 구매 시 일정 비율의 수수료를 받아요.</p></aside>`;
}
const mcpDeals = t => mcpBox(MCP_DEALS[t]);
const kcpDeals = t => kcpBox((KCP_DEALS[t]||[]).filter(k=>!KCP[k].city || !st.dcity || KCP[k].city.includes(st.dcity)));
const kcpCity = c => kcpBox(Object.keys(KCP).filter(k=>KCP[k].city && KCP[k].city.includes(c)));
document.addEventListener("click", async e=>{
  const b = e.target.closest("[data-kcp]"); if(!b) return; e.preventDefault();
  const c = b.dataset.kcp; let ok = false;
  try{ await navigator.clipboard.writeText(c); ok = true; }catch(_){
    const t=document.createElement("textarea"); t.value=c; t.style.cssText="position:fixed;opacity:0"; document.body.appendChild(t); t.select(); try{ ok=document.execCommand("copy"); }catch(_){} t.remove(); b.focus(); }
  const s = b.querySelector("small"); s.textContent = ok ? "복사했어요 ✓" : "직접 입력해 주세요"; clearTimeout(b._t); b._t = setTimeout(()=>{ s.textContent="코드 복사"; }, 2000);
});
/*KCP_END*/
'''
G = lambda call: '${typeof kcpBox==="function"?' + call + ':""}'
DX = 'kcpDeals(t)+tcpDeals(t)+mcpDeals(t)'
SX = 'kcpBox(["hotel"])+tcpBox(["hotel","stay3"])+mcpBox(["stay"])'
R = [  # (붙일 곳, 바꿀 글, 화면 코드 파일)
  ('   ${dealCityBar(t)}\n', '   ${dealCityBar(t)}\n   ' + G(DX) + '\n', 'deals_view.js'),
  ('${itinWhy(c)}${(ieSeen=new Set(),"")}', '${itinWhy(c)}' + G('kcpBox(KCP_ITIN[c.key])') + '${(ieSeen=new Set(),"")}', 'itin_view.js'),
  ('${typeof hsBox==="function"?hsBox(""):""}\n', '${typeof hsBox==="function"?hsBox(""):""}' + G(SX) + '\n', 'stay_view.js'),
  ('${typeof hsBox==="function"?hsBox(c):""}\n', '${typeof hsBox==="function"?hsBox(c):""}' + G(SX) + '\n', 'stay_view.js'),
  ('   ${subTabs(TTABS,t)}\n   ${body}`;', '   ${subTabs(TTABS,t)}\n   ' + G('(t===""?kcpCity(st.city):"")') + '\n   ${body}`;', None),
]
# 이전 판(클룩만, 클룩+트립닷컴)에서 지금 판으로
OLD = [(G(x), G(DX)) for x in ('kcpDeals(t)', 'kcpDeals(t)+tcpDeals(t)')] + [(G(x), G(SX)) for x in ('kcpBox(["hotel"])', 'kcpBox(["hotel"])+tcpBox(["hotel","stay3"])')]
def put(s, a, b, tag):
    for o, n in OLD: s = s.replace(o, n)
    if b in s: return s
    assert s.count(a) == 1, (tag, a, s.count(a))
    return s.replace(a, b)
for f in HTML:
    s = open(f, encoding='utf-8').read()
    s = re.sub(r'/\*KCPCSS_BEGIN\*/.*?/\*KCPCSS_END\*/\n', '', s, flags=re.S)
    s = re.sub(r'/\*KCP_BEGIN\*/.*?/\*KCP_END\*/\n', '', s, flags=re.S)
    i = s.index('</style>'); s = s[:i] + CSS + s[i:]
    assert s.count('/*KLOOK_END*/\n') == 1, f
    s = s.replace('/*KLOOK_END*/\n', '/*KLOOK_END*/\n' + JS)
    for a, b, _ in R: s = put(s, a, b, f)
    open(f, 'w', encoding='utf-8').write(s); print('ok', f)
for a, b, v in R:
    if not v: continue
    p = f'{SG}/{v}'; s = open(p, encoding='utf-8').read(); open(p, 'w', encoding='utf-8').write(put(s, a, b, p)); print('ok', v)
