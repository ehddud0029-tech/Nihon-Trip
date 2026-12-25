# 숙소 최저가 검색창(Trip.com) + 마이리얼트립 '일본 인기 투어' 캐러셀 배너 (2026-12-25, 사용자 요청: govietnam.org와 같은 모양)
# - 검색창: kr.trip.com/hotels/list 로 도시·체크인·체크아웃·성인 수를 넘겨 새 창. Trip.com 사이트 'gonihontrip'(SID 338752058).
#   도시 ID는 2026-12-25 Trip.com 호텔 목록 페이지 제목으로 확인(도쿄 228·오사카 219·교토 734·후쿠오카 248·삿포로 641·나하 92573·
#   나고야 360·히로시마 262·마쓰야마 1698·다카마쓰 5999).
# - 투어 배너: 마이리얼트립 다이나믹 배너 id 927 '일본 인기 투어 10'(상품 직접 선택, carousel 680×200, 할인 예약 투어 탭의 DEAL_MRT 10개).
#   너비는 넣을 자리 폭에 맞춰(300~1400) 그려요. 경제적 이해관계 문구(mrtNote)를 배너 바로 아래에.
# - 자리: 첫 화면 맨 위(검색창+투어), 숙소 전체·도시·동네 페이지 제목 아래(검색창, 그 도시 선택), 할인 예약 숙소 탭 맨 위(검색창)·투어 탭 맨 위(투어 배너).
# - 한국어에서만 보여요(kr.trip.com 원화 페이지·한국어 상품). html·backup pre·stay_view.js·deals_view.js에 같이 적용, 여러 번 돌려도 안전.
# - patch_mrtbanner.py 다음에 돌려 주세요(mrtNote·resize 메시지 처리 재사용). region_inject·patch_stay·patch_deals 뒤에도 다시.
W = '/home/claude'
HTML = [f'{W}/tabishiori.html', f'{W}/i18n_work/backup/tabishiori.pre.html']
SVIEW, DVIEW = f'{W}/sitegen/stay_view.js', f'{W}/sitegen/deals_view.js'

BLOCK = r'''/*HSBOX_BEGIN*/
/* 숙소 최저가 검색창 + 마이리얼트립 일본 인기 투어 배너 (한국어만, i18n_work/patch_hsbox.py) */
const HS_CITIES = [["도쿄",228],["오사카",219],["교토",734],["후쿠오카",248],["삿포로",641],["오키나와(나하)",92573],["나고야",360],["히로시마",262],["마쓰야마",1698],["다카마쓰",5999]];
const HS_OF = {tokyo:228,osaka:219,fukuoka:248,hokkaido:641,okinawa:92573,nagoya:360,hiroshima:262,shikoku:1698,kyotoeki:734,kawaramachi:734};
const HS_Q = "Allianceid=11318805&SID=338752058&trip_sub1=gonihon_box";
const hsOn = () => ((window.I18N&&window.I18N.lang)||"ko")==="ko";
const hsYmd = d => d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0");
function hsBox(c, nb){
  if(!hsOn()) return "";
  const id = HS_OF[nb] || HS_OF[c] || 228, t = new Date(), a = new Date(+t+14*864e5), b = new Date(+t+17*864e5);
  return `<form class="hsbox" data-hsbox><p class="hst"><b>숙소 최저가 검색</b><span>트립닷컴 실시간 요금 · 광고</span></p><div class="hsr">
   <label class="hsf hsc"><span>도시</span><select name="city">${HS_CITIES.map(([n,v])=>`<option value="${v}"${v===id?" selected":""}>${n}</option>`).join("")}</select></label>
   <label class="hsf"><span>체크인</span><input type="date" name="in" min="${hsYmd(t)}" value="${hsYmd(a)}" required></label>
   <label class="hsf"><span>체크아웃</span><input type="date" name="out" min="${hsYmd(t)}" value="${hsYmd(b)}" required></label>
   <label class="hsf hsg"><span>성인</span><select name="ad"><option>1</option><option selected>2</option><option>3</option><option>4</option></select></label>
   <button type="submit">검색 ↗</button></div></form>`;
}
document.addEventListener("change", e=>{ const f=e.target.form; if(!f||!f.hasAttribute("data-hsbox")||e.target.name!=="in") return;
  const o=f.elements.out; if(o.value<=e.target.value){ const d=new Date(e.target.value); d.setDate(d.getDate()+3); o.value=hsYmd(d); } });
document.addEventListener("submit", e=>{ const f=e.target; if(!f.hasAttribute||!f.hasAttribute("data-hsbox")) return; e.preventDefault();
  const v=n=>f.elements[n].value;
  window.open(`https://kr.trip.com/hotels/list?city=${v("city")}&checkin=${v("in")}&checkout=${v("out")}&adult=${v("ad")}&crn=1&children=0&${HS_Q}`, "_blank", "noopener"); });
const MRT_TOURS = "https://ads-partners.myrealtrip.com/widgets.html?id=927&trackingCode=MRTW-2b8d5cec2d30482bab7d9f9f56ead017&template=carousel&height=200&bordered=true";
function mrtTours(sub){
  if(!hsOn()) return "";
  return `<div class="mrtt"><p class="hst"><b>일본 인기 투어</b><span>광고</span></p><iframe class="mrtb mrtc" data-src="${MRT_TOURS}&subId=${sub}" height="200" scrolling="no" referrerpolicy="origin" loading="lazy" title="마이리얼트립 일본 인기 투어"></iframe>${typeof mrtNote!=="undefined"?mrtNote:""}</div>`;
}
function mrtFit(){ document.querySelectorAll("iframe.mrtc[data-src]").forEach(f=>{ const p=f.parentNode; let w=Math.round(p&&p.clientWidth||0); if(!w) return;
  w=Math.max(300,Math.min(1400,w)); f.width=String(w); f.src=f.dataset.src+"&width="+w; f.removeAttribute("data-src"); }); }
new MutationObserver(()=>{ if(document.querySelector("iframe.mrtc[data-src]")) requestAnimationFrame(mrtFit); }).observe(document.documentElement,{childList:true,subtree:true});
["click","popstate","resize"].forEach(ev=>window.addEventListener(ev,()=>setTimeout(()=>{ if(document.querySelector("iframe.mrtc[data-src]")) mrtFit(); },60)));
/*HSBOX_END*/'''
CSS = ('/*HSCSS*/.hsbox{margin:14px 0 10px;padding:14px 16px;border:1px solid var(--line);border-radius:14px;background:var(--surface);box-shadow:0 1px 2px rgba(0,0,0,.04)}'
 '.hst{margin:0 0 10px;display:flex;align-items:baseline;gap:8px;flex-wrap:wrap}.hst b{font-size:15.5px;color:var(--ink)}.hst span{font-size:12.5px;font-weight:400;color:var(--ink-2)}'
 '.hsr{display:grid;grid-template-columns:1.2fr 1fr 1fr .6fr auto;gap:8px;align-items:end}.hsf{display:flex;flex-direction:column;gap:3px;min-width:0}'
 '.hsf span{font-size:11.5px;font-weight:600;color:var(--ink-2)}.hsf select,.hsf input{width:100%;min-width:0;height:42px;padding:0 10px;border:1px solid var(--line);border-radius:10px;background:#fff;font:inherit;font-size:14.5px;font-weight:400;color:var(--ink)}'
 '.hsbox button{height:42px;padding:0 18px;border:0;border-radius:10px;background:#287dfa;color:#fff;font:inherit;font-weight:700;font-size:15px;cursor:pointer;white-space:nowrap}.hsbox button:hover{background:#1f6ad8}'
 '.mrtt{margin:14px 0 10px;min-width:0}.mrtt .hst{margin-bottom:6px}iframe.mrtc{display:block;border:0;width:100%;max-width:100%;border-radius:12px;background:var(--surface)}'
 '.brief .hsrec{padding:12px 16px}.brief .hsrec div{padding:0;background:none}.brief .hsrec .hsbox,.brief .hsrec .mrtt{margin:0}.brief .hsrec .hsbox{border:0;box-shadow:none;padding:0}'
 '@media(max-width:700px){.hsbox{padding:12px}.hst{margin-bottom:8px}.hsr{grid-template-columns:1fr 1fr 68px;gap:6px}.hsc{grid-column:1/3;grid-row:1}.hsg{grid-column:3;grid-row:1}'
 '.hsr>label:nth-child(2){grid-column:1;grid-row:2}.hsr>label:nth-child(3){grid-column:2;grid-row:2}.hsbox button{grid-column:3;grid-row:2;height:40px;padding:0 6px;font-size:14px}.hsf select,.hsf input{height:40px;padding:0 6px;font-size:13.5px}}'
 '/*HSCSS_END*/')

HOME = ('$("#brief").innerHTML = `\n      <nav class="hmsel"',
        '$("#brief").innerHTML = `${typeof hsBox==="function"&&hsOn()?`<div class="brec hsrec">${hsBox("")}</div><div class="brec hsrec">${mrtTours("home")}</div>`:""}\n      <nav class="hmsel"')
G = 'typeof hsBox==="function"?'
STAY = [
 ('<div class="ghead"><h2>${n} 숙소 추천</h2><p>${esc(o.for)}</p></div>', '<div class="ghead"><h2>${n} 숙소 추천</h2><p>${esc(o.for)}</p></div>${' + G + 'hsBox(c,o.key):""}'),
 ('<div class="ghead"><h2>일본 숙소 추천과 예약 방법</h2><p>${esc(sec?sec.lead:"")}</p></div>', '<div class="ghead"><h2>일본 숙소 추천과 예약 방법</h2><p>${esc(sec?sec.lead:"")}</p></div>${' + G + 'hsBox(""):""}'),
 ('<div class="ghead"><h2>${n} 숙소 추천</h2><p>${esc(a.sub)}</p></div>', '<div class="ghead"><h2>${n} 숙소 추천</h2><p>${esc(a.sub)}</p></div>${' + G + 'hsBox(c):""}'),
]
DEAL = [
 ('  return `${big?`<div class="dlgrid one">${big}</div>`:""}', '  return `${' + G + 'hsBox(st.dcity||""):""}${big?`<div class="dlgrid one">${big}</div>`:""}'),
 ('tours: () => sec("tours","투어·체험", dealMrtCards() +', 'tours: () => sec("tours","투어·체험", (typeof mrtTours==="function"&&!st.dcity?mrtTours("deals"):"") + dealMrtCards() +'),
]

def rep(s, a, b, fn):
    if b in s: return s
    assert s.count(a) == 1, (fn, a[:50], s.count(a)); return s.replace(a, b)

for fn in HTML:
    s = open(fn, encoding='utf-8').read()
    s = rep(s, *HOME, fn)
    for a, b in STAY + DEAL: s = rep(s, a, b, fn)
    for beg, end, new, anchor in (('/*HSBOX_BEGIN*/', '/*HSBOX_END*/', BLOCK, '/*MRTBANNER_BEGIN*/'), ('/*HSCSS*/', '/*HSCSS_END*/', CSS, '</style>')):
        if beg in s:
            i = s.index(beg); j = s.index(end) + len(end); s = s[:i] + new + s[j:]
        else:
            i = s.index(anchor); s = s[:i] + new + '\n' + s[i:]
    open(fn, 'w', encoding='utf-8').write(s); print('ok', fn)
for fn, pairs in ((SVIEW, STAY), (DVIEW, DEAL)):
    s = open(fn, encoding='utf-8').read()
    for a, b in pairs: s = rep(s, a, b, fn)
    open(fn, 'w', encoding='utf-8').write(s); print('ok', fn)
