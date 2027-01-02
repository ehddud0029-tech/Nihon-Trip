#!/usr/bin/env python3
"""첫 화면 클룩 숙소 특가 팝업 (2027-01-02, 사용자 요청)
- 내용은 클룩 제휴 포털 '기타 툴 > 숙소 프로모션 > 위젯 생성'(제휴 ID 150228 Go Nihon Trip, 국가 일본 1012, BEST 프로모션 tag 0, 원화, 6개)의 공식 위젯.
  사진·가격·링크는 클룩이 열 때마다 새로 채움. 클룩 사진은 이 위젯 안에서만 쓸 수 있으니 따로 저장해 쓰지 말 것.
- 위젯이 준비됐다는 신호(sync-height)를 받은 뒤에만 팝업을 띄움(광고 차단 등으로 안 오면 안 띄움). 숙소가 있는데도 높이를 0으로 알려 주는 때가 많아(클룩 쪽 측정 오류, 2027-01-02 확인) 그때는 6곳 기준 높이를 씀.
- 8개 언어 첫 화면과 숙소 화면(stay)에서 들어온 지 2.5초 뒤(KPOP.wait), 방문(탭)마다 화면별로 한 번씩(사용자 요청 2027-01-02). KPT에 문구·통화가 있는 언어만. 위젯 안 글자는 data-lang이 아니라 방문자 브라우저 언어를 따름(2027-01-02 확인). '오늘 하루 보지 않기'는 그날 하루 숨김. PC는 가운데 창, 모바일(700px 이하)은 화면 아래 작은 창에서 옆으로 넘겨 봄.
- 페이지 생성(gen.py)처럼 자동 조작 브라우저에서는 안 뜸(navigator.webdriver). 시험할 때는 window.NT_KPOP=1.
html·pre에 적용, 여러 번 돌려도 안전. patch_klook.py·patch_portal.py 뒤에 실행."""
import re
W = '/home/claude'
FILES = [f'{W}/tabishiori.html', f'{W}/i18n_work/backup/tabishiori.pre.html']
CSS = '''/*KPOPCSS_BEGIN*/
.kpop{position:fixed;inset:0;z-index:90;display:flex;align-items:center;justify-content:center;background:rgba(15,23,42,.55);visibility:hidden;opacity:0;pointer-events:none;transition:opacity .2s}
.kpop.on{visibility:visible;opacity:1;pointer-events:auto}
.kpopb{display:flex;flex-direction:column;max-width:calc(100vw - 24px);max-height:calc(100vh - 24px);border-radius:16px;background:#fff;color:#1b2433;overflow:hidden;box-shadow:0 20px 60px rgba(0,0,0,.3)}
.kpoph{display:flex;align-items:center;gap:8px;padding:12px 10px 10px 20px}
.kpoph h2{margin:0;font-size:18px;line-height:1.35;color:#1b2433}
.kpoph small{flex:none;padding:2px 8px;border-radius:6px;background:#f3ead6;font-size:12px;font-weight:600;color:#1b2433}
.kpopx{flex:none;width:44px;height:44px;margin-left:auto;border:0;border-radius:10px;background:transparent;color:#1b2433;font-size:26px;line-height:1;cursor:pointer}.kpopx:hover{background:#f1f3f5}
.kpopw{overflow:auto;overscroll-behavior:contain;-webkit-overflow-scrolling:touch}
.kpops{position:relative;overflow:hidden}.kpops ins{position:absolute;left:0;top:0;display:block;transform-origin:0 0;text-decoration:none}
.kpopl{position:absolute;left:60px;top:70px;margin:0;font-size:13px;color:#56606e}
.kpopf{display:flex;align-items:center;gap:12px;padding:8px 12px 8px 20px;border-top:1px solid #e5e8ec}
.kpopf p{flex:1;margin:0;font-size:12px;line-height:1.5;color:#56606e}
.kpopf button{flex:none;min-height:44px;padding:0 14px;border:1px solid #d5dae1;border-radius:10px;background:#fff;color:#1b2433;font:inherit;font-size:13.5px;cursor:pointer}.kpopf button:hover{background:#f1f3f5}
@media (max-width:700px){.kpop{align-items:flex-end;background:none}.kpop.on{pointer-events:none}.kpopb{width:100%;max-width:none;border-radius:16px 16px 0 0;box-shadow:0 -8px 30px rgba(0,0,0,.25);pointer-events:none;padding-bottom:env(safe-area-inset-bottom,0px)}.kpop.on .kpopb{pointer-events:auto}.kpoph{padding:4px 4px 0 16px}.kpoph h2{font-size:16px}.kpopf{padding:6px 12px 6px 16px}.kpopf p{font-size:11.5px}.kpopf button{padding:0 10px;font-size:13px}}
@media (prefers-reduced-motion:reduce){.kpop{transition:none}}
/*KPOPCSS_END*/
'''
JS = r'''/*KPOP_BEGIN*/
/* 첫 화면 클룩 숙소 특가 팝업 (i18n_work/patch_kpop.py) */
const KPOP = {on:false, h:0, mob:false, n:6, wait:2500, at:0, done:{}};   // at: 지금 화면에 들어온 시각
const kpKey = v => v==="home"?"nt_kpop":"nt_kpop_"+v;
/* [제목, 광고 표시, 닫기, 오늘 하루 보지 않기, 불러오는 중, 제휴 안내, 통화, 위젯 언어] */
const KPT = {
  ko:["일본 숙소 특가","광고","닫기","오늘 하루 보지 않기","숙소를 불러오고 있어요.",KLOOK_NOTE,"KRW","ko"],
  en:["Japan hotel deals","Ad","Close","Don't show again today","Loading hotels…","Klook affiliate links. Go Nihon Trip earns a commission when you book through them.","USD","en-US"],
  ja:["日本のホテル特集","広告","閉じる","今日は表示しない","ホテルを読み込んでいます…","Klookのアフィリエイトリンクです。予約されるとGo Nihon Tripが手数料を受け取ります。","JPY","ja"],
  zh:["日本酒店特惠","广告","关闭","今天不再显示","正在加载酒店…","此为Klook联盟链接。通过链接预订后，Go Nihon Trip会获得佣金。","CNY","zh-CN"],
  tw:["日本飯店特惠","廣告","關閉","今天不再顯示","正在載入飯店…","此為Klook聯盟連結。透過連結預訂後，Go Nihon Trip會獲得佣金。","TWD","zh-TW"],
  es:["Ofertas de hoteles en Japón","Publicidad","Cerrar","No mostrar más hoy","Cargando hoteles…","Enlaces de afiliado de Klook. Go Nihon Trip recibe una comisión si reservas a través de ellos.","EUR","es"],
  fr:["Offres d'hôtels au Japon","Publicité","Fermer","Ne plus afficher aujourd'hui","Chargement des hôtels…","Liens affiliés Klook. Go Nihon Trip perçoit une commission si vous réservez via ces liens.","EUR","fr"],
  th:["ดีลโรงแรมในญี่ปุ่น","โฆษณา","ปิด","ไม่แสดงอีกในวันนี้","กำลังโหลดโรงแรม…","ลิงก์พันธมิตรของ Klook เมื่อจองผ่านลิงก์นี้ Go Nihon Trip จะได้รับค่าคอมมิชชัน","THB","th"],
};
const kpT = () => KPT[(window.I18N&&window.I18N.lang)||"ko"];
const kpGet = (s,k) => { try{ return s().getItem(k); }catch(e){ return null; } }, kpSet = (s,k,v) => { try{ s().setItem(k,v); }catch(e){} };
const kpDay = () => { const d=new Date(); return d.getFullYear()+"-"+(d.getMonth()+1)+"-"+d.getDate(); };
function kpFit(){
  const el=$("#kpop"); if(!el || !KPOP.h) return; const box=el.querySelector(".kpops"), ins=el.querySelector("ins"), f=ins.querySelector("iframe"); if(!f) return;
  const w=KPOP.mob?Math.max(innerWidth/.8,KPOP.n*294+26):900, h=KPOP.mob?384:KPOP.h;
  const s=KPOP.mob?.8:Math.min(1,(innerWidth-24)/900,Math.max(.66,(innerHeight-24-132)/h));
  ins.style.width=w+"px"; ins.style.height=h+"px"; f.style.height=h+"px"; ins.style.transform=`scale(${s})`;
  box.style.width=Math.floor(w*s)+"px"; box.style.height=Math.floor(h*s)+"px";
}
function kpClose(day){ const el=$("#kpop"); if(!el) return; if(day) kpSet(()=>localStorage,"nt_kpop",kpDay()); const b=KPOP.back; el.remove(); clearTimeout(KPOP.t); clearTimeout(KPOP.s); KPOP.on=false; KPOP.h=0; KPOP.v=""; if(b&&b.isConnected&&b!==document.body) b.focus({preventScroll:true}); }
function kpShow(){
  const el=$("#kpop"); if(!el || KPOP.on) return; if(st.view!==KPOP.v || document.body.classList.contains("is-search")){ kpClose(); return; }
  KPOP.on=true; KPOP.back=document.activeElement; kpFit(); el.classList.add("on"); el.removeAttribute("aria-hidden"); kpSet(()=>sessionStorage,kpKey(KPOP.v),"1");
  if(!KPOP.mob) el.querySelector(".kpopx").focus({preventScroll:true});
}
function kpLoad(){
  const el=$("#kpop"); if(!el) return; KPOP.mob=innerWidth<=700;
  const box=el.querySelector(".kpops");
  box.innerHTML=`<p class="kpopl">${kpT()[4]}</p><ins class="klk-aff-widget" style="width:${KPOP.mob?300:900}px" data-aid="${KLOOK_AID}" data-dest_id="1012" data-tag_id="0" data-currency="${kpT()[6]}" data-lang="${kpT()[7]}" data-label1="" data-label2="" data-label3="" data-prod="deals_widget" data-total="6"></ins>`;
  const s=document.createElement("script"); s.async=true; s.src="https://affiliate.klook.com/widget/fetch-iframe-init.js"; s.onload=s.onerror=()=>s.remove(); document.head.append(s);
  clearTimeout(KPOP.t); KPOP.t=setTimeout(()=>{ if(!KPOP.on) kpClose(); },10000);
}
window.addEventListener("message",e=>{
  if(e.origin!=="https://affiliate.klook.com" || !e.data || e.data.event!=="sync-height") return;
  const f=document.querySelector("#kpop iframe"); if(!f || f.contentWindow!==e.source) return;
  let h=+e.data.data||0; if(h<200){ if(KPOP.h) return; h=KPOP.mob?2118:740; }
  clearTimeout(KPOP.t); if(KPOP.mob) KPOP.n=Math.max(1,Math.min(6,Math.round(h/353))); KPOP.h=h; clearTimeout(KPOP.s); KPOP.s=setTimeout(()=>{ kpFit(); kpShow(); },Math.max(300,KPOP.at+KPOP.wait-performance.now()));
});
function kpStart(){
  const v=st.view;
  if(!["home","stay"].includes(v) || KPOP.done[v] || !KLOOK_AID || !kpT() || (navigator.webdriver && !window.NT_KPOP)) return;
  KPOP.done[v]=true;
  if(kpGet(()=>sessionStorage,kpKey(v)) || kpGet(()=>localStorage,"nt_kpop")===kpDay()) return;
  const go=()=>setTimeout(()=>{ if(st.view!==v || $("#kpop")){ KPOP.done[v]=false; return; }
    KPOP.v=v; const el=document.createElement("div"); const t=kpT(); el.className="kpop notranslate"; el.id="kpop"; el.setAttribute("aria-hidden","true");
    el.innerHTML=`<div class="kpopb" role="dialog" aria-labelledby="kpopt"><div class="kpoph"><h2 id="kpopt">${t[0]}</h2><small>${t[1]}</small><button type="button" class="kpopx" data-kpx="1" aria-label="${t[2]}">×</button></div><div class="kpopw"><div class="kpops"></div></div><div class="kpopf"><p>${esc(t[5])}</p><button type="button" data-kpx="day">${t[3]}</button></div></div>`;
    document.body.append(el); kpLoad(); },100);
  if(document.readyState==="complete") go(); else window.addEventListener("load",go,{once:true});
}
document.addEventListener("click",e=>{ const b=e.target.closest("[data-kpx]"); if(b) kpClose(b.dataset.kpx==="day"); else if(e.target.id==="kpop") kpClose(); });
document.addEventListener("keydown",e=>{ if(!KPOP.on) return; if(e.key==="Escape") kpClose(); });
window.addEventListener("resize",()=>{ if(!KPOP.on) return; if((innerWidth<=700)!==KPOP.mob) kpClose(); else kpFit(); });
const _kpRender = render; render = function(){ _kpRender();
  if(KPOP.cur!==st.view){ if(KPOP.cur) KPOP.at=performance.now(); KPOP.cur=st.view; }
  if(KPOP.v && st.view!==KPOP.v){ if(!KPOP.on) KPOP.done[KPOP.v]=false; kpClose(); }
  kpStart(); };
/*KPOP_END*/
'''
for f in FILES:
    s = open(f, encoding='utf-8').read()
    s = re.sub(r'/\*KPOPCSS_BEGIN\*/.*?/\*KPOPCSS_END\*/\n', '', s, flags=re.S)
    s = re.sub(r'/\*KPOP_BEGIN\*/.*?/\*KPOP_END\*/\n', '', s, flags=re.S)
    i = s.index('</style>'); s = s[:i] + CSS + s[i:]
    a = 'if(ROUTED) readPath();\nelse {'; assert s.count(a) == 1, f
    s = s.replace(a, JS + a)
    open(f, 'w', encoding='utf-8').write(s); print('ok', f)
