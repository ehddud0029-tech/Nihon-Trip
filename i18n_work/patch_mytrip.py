#!/usr/bin/env python3
"""'나의 여행' 팝업 + 상품 저장 (2027-01-02, 사용자 요청)
- 옆 위젯의 빨간 '나의 여행' 버튼(ptmy)을 빼고, 머리의 '나의 여행'(#savedBtn)을 누르면 페이지 이동 대신 팝업(#mytrip)이 열림.
- 팝업: 저장한 상품(nt_goods)과 관광지·맛집·축제·쇼핑(tabishiori-saved)을 사진·이름·지역으로 보여 주고 바로 뺄 수 있음. 저장은 그 브라우저에만.
- 상품 저장: 제휴 상품 카드(SV_SEL)마다 하트 단추를 붙임. 카드가 링크라서 단추는 링크 밖에 둠(.svw로 감쌈). 저장 내용은 이름·종류·지역·링크·사진(카드에 있던 것만)이고 가격은 저장하지 않음.
  마이리얼트립·네이버 사진은 그 상품 링크와 함께만 쓸 수 있으니 팝업에서도 사진과 링크를 한 줄에 둠. 제휴 링크라 '광고' 표시와 수수료 문구를 꼭 유지.
- saved/ 주소는 예전 링크 때문에 그대로 둠(메뉴에서는 안 감).
- 하트는 방문자 브라우저에서만 붙임(gen.py 같은 자동 브라우저에서는 안 붙음). 시험할 때는 window.NT_MT=1.
html·pre·portal.js·portal.css에 적용, 여러 번 돌려도 안전. patch_portal.py·patch_kpop.py 뒤에 실행."""
import re
W = '/home/claude'
FILES = [f'{W}/tabishiori.html', f'{W}/i18n_work/backup/tabishiori.pre.html']
CSS = '''/*MYTRIPCSS_BEGIN*/
.svw{position:relative;display:grid;min-width:0}.ieat .svw{display:block}
.svb{display:grid;place-items:center;width:40px;height:40px;padding:0;border:0;border-radius:20px;background:none;color:var(--ink-2);cursor:pointer}
.svb svg{width:21px;height:21px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linejoin:round}@media (hover:hover){.svb:hover{background:var(--paper);color:var(--shu)}}
.svb[aria-pressed="true"]{color:var(--shu)}.svb[aria-pressed="true"] svg{fill:currentColor}
.svw>.svb{position:absolute;right:3px;bottom:4px}.svw .dlgo,.svw .adgo{padding-right:22px;letter-spacing:-.3px}
.ieat .svw>.svb{right:76px;top:50%;bottom:auto;margin-top:-20px}.ihot .svw .ieatc em{padding-right:44px}
.hcard{position:relative}.hcard>.svb{position:absolute;right:8px;top:8px}.hcard .htop{padding-right:40px}.hmini>.svb{margin-left:auto}
.mtbg{position:fixed;inset:0;z-index:95;background:rgba(15,23,42,.4)}
.mt{position:fixed;z-index:96;display:flex;flex-direction:column;width:420px;max-width:calc(100vw - 24px);border-radius:16px;background:var(--surface);color:var(--ink);overflow:hidden;box-shadow:0 20px 60px rgba(0,0,0,.3)}
.mth{display:flex;align-items:center;gap:8px;padding:10px 8px 10px 20px;border-bottom:1px solid var(--line)}.mth h2{margin:0;font-size:18px;line-height:1.35}.mth b{color:var(--shu);font-size:16px}
.mtx{width:44px;height:44px;margin-left:auto;border:0;border-radius:10px;background:none;color:inherit;font-size:26px;line-height:1;cursor:pointer}.mtx:hover{background:var(--paper)}
.mtb{overflow-y:auto;overscroll-behavior:contain;padding:4px 20px 14px}
.mtb h3{display:flex;align-items:center;gap:7px;margin:16px 0 4px;font-size:15px;line-height:1.4}.mtb h3 span{color:var(--ink-2);font-weight:500}.mtb h3 small{padding:2px 8px;border-radius:6px;background:color-mix(in srgb,var(--yamabuki) 16%,var(--surface));font-size:12px;font-weight:600}
.mtl{margin:0;padding:0;list-style:none}.mtl li{display:grid;grid-template-columns:minmax(0,1fr) 40px;align-items:center}.mtl li+li{border-top:1px solid var(--line)}
.mtl a{display:grid;grid-template-columns:60px minmax(0,1fr);gap:12px;align-items:center;padding:10px 0;color:inherit;text-decoration:none}
.mtp{position:relative;display:grid;place-items:center;width:60px;height:60px;border-radius:10px;background:var(--paper);color:var(--ink-2);overflow:hidden}.mtp img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.mtp svg{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:1.6;stroke-linejoin:round}
.mtl strong{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;font-size:15px;line-height:1.4;font-weight:600}.mtl a small{display:block;margin-top:2px;font-size:13px;line-height:1.45;color:var(--ink-2)}.mtl a:hover strong{text-decoration:underline}
.mtr{width:40px;height:44px;border:0;border-radius:10px;background:none;color:var(--ink-2);font-size:20px;line-height:1;cursor:pointer}.mtr:hover{background:var(--paper);color:var(--shu)}
.mtn{margin:6px 0 0;font-size:12.5px;line-height:1.5;color:var(--ink-2)}.mte{margin:0;padding:28px 0 18px;text-align:center;font-size:15px;line-height:1.7}.mtf{margin:0;padding:10px 20px calc(10px + env(safe-area-inset-bottom,0px));border-top:1px solid var(--line);font-size:12.5px;color:var(--ink-2)}
@media (max-width:640px){.hmini{position:relative}.hmini .hmt{padding-right:40px}.hmini>.svb{position:absolute;right:8px;top:8px}.ihot .svw .ieatc b{padding-right:44px}
.mt{left:0!important;right:0!important;top:auto!important;bottom:0;width:auto;max-width:none;max-height:86vh!important;border-radius:16px 16px 0 0}}
/*MYTRIPCSS_END*/
'''
JS = r'''/*MYTRIP_BEGIN*/
/* '나의 여행' 팝업과 상품 저장 (i18n_work/patch_mytrip.py) */
/* [나의 여행, 닫기, 저장한 상품, 광고, 수수료 안내, 비었을 때, 저장 위치 안내, 상품 저장하기, 저장한 상품에서 빼기, 빼기] */
const MTT = ({
  ko:["나의 여행","닫기","저장한 상품","광고","제휴 링크로 예약하면 Go Nihon Trip이 수수료를 받아요.","아직 저장한 것이 없어요.<br>상품은 하트를, 관광지는 상세 화면의 '나의 여행에 저장'을 눌러 보세요.","이 브라우저에만 저장돼요.","상품 저장하기","저장한 상품에서 빼기","빼기"],
  en:["My Trip","Close","Saved deals","Ad","Go Nihon Trip earns a commission when you book through these affiliate links.","Nothing saved yet.<br>Tap the heart on a deal, or save a place from its details.","Saved in this browser only.","Save this deal","Remove from saved deals","Remove"],
  ja:["わたしの旅","閉じる","保存した商品","広告","アフィリエイトリンクから予約されるとGo Nihon Tripが手数料を受け取ります。","まだ保存したものがありません。<br>商品はハートを、スポットは詳細画面の保存ボタンを押してください。","このブラウザにのみ保存されます。","商品を保存","保存した商品から外す","外す"],
  zh:["我的旅行","关闭","已保存的商品","广告","通过联盟链接预订后，Go Nihon Trip会获得佣金。","还没有保存任何内容。<br>商品请点心形图标，景点请在详情中点保存。","仅保存在此浏览器中。","保存商品","从已保存的商品中移除","移除"],
  tw:["我的旅行","關閉","已儲存的商品","廣告","透過聯盟連結預訂後，Go Nihon Trip會獲得佣金。","還沒有儲存任何內容。<br>商品請點愛心圖示，景點請在詳細資訊中點儲存。","僅儲存在此瀏覽器中。","儲存商品","從已儲存的商品中移除","移除"],
  es:["Mi viaje","Cerrar","Ofertas guardadas","Publicidad","Go Nihon Trip recibe una comisión si reservas a través de estos enlaces de afiliado.","Aún no has guardado nada.<br>Toca el corazón de una oferta o guarda un lugar desde su ficha.","Se guarda solo en este navegador.","Guardar oferta","Quitar de las ofertas guardadas","Quitar"],
  fr:["Mon voyage","Fermer","Offres enregistrées","Publicité","Go Nihon Trip perçoit une commission si vous réservez via ces liens affiliés.","Rien d'enregistré pour l'instant.<br>Touchez le cœur d'une offre ou enregistrez un lieu depuis sa fiche.","Enregistré dans ce navigateur uniquement.","Enregistrer l'offre","Retirer des offres enregistrées","Retirer"],
  th:["ทริปของฉัน","ปิด","สินค้าที่บันทึกไว้","โฆษณา","เมื่อจองผ่านลิงก์พันธมิตร Go Nihon Trip จะได้รับค่าคอมมิชชัน","ยังไม่มีรายการที่บันทึก<br>แตะรูปหัวใจที่สินค้า หรือบันทึกสถานที่จากหน้ารายละเอียด","บันทึกไว้ในเบราว์เซอร์นี้เท่านั้น","บันทึกสินค้า","นำออกจากสินค้าที่บันทึก","นำออก"],
})[(window.I18N&&window.I18N.lang)||"ko"];
const SV_SEL = 'a.dlc[rel~="sponsored"],a.adrec[rel~="sponsored"],a.ieatc[rel~="sponsored"],a.hbtn[rel~="sponsored"]';
const SV_HEART = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20.3 4.6 13a4.7 4.7 0 0 1 0-6.7 4.7 4.7 0 0 1 6.7 0l.7.7.7-.7a4.7 4.7 0 0 1 6.7 0 4.7 4.7 0 0 1 0 6.7z"/></svg>';
const svOk = u => typeof u==="string" && /^https:\/\//.test(u);
let goods = [];
try{ goods = JSON.parse(localStorage.getItem("nt_goods")||"[]"); }catch(e){}
goods = Array.isArray(goods) ? goods.filter(p=>p && svOk(p.u) && p.n) : [];
const svSave = () => { try{ localStorage.setItem("nt_goods",JSON.stringify(goods)); }catch(e){} };
const svHas = u => goods.some(p=>p.u===u);
const mtPlaces = () => saved.map(byId).filter(Boolean);
const mtCount = () => { const n=$("#savedN"); if(n) n.textContent = mtPlaces().length+goods.length; };
const svMall = u => { const h=new URL(u).hostname; return /myreal/.test(h)?"마이리얼트립":/trip\.com$/.test(h)?(LANG==="ko"?"트립닷컴":"Trip.com"):/klook/.test(h)?"클룩":/naver/.test(h)?"네이버 여행":""; };
function svRead(a){
  const t = (r,q) => { const e=r&&r.querySelector(q); return e?e.textContent.trim():""; }, box=a.closest(".hcard,.hmini")||a, img=a.querySelector("img.dlimg");
  const kind = (t(box,".dlk>span:first-child")||t(box,".adk")||t(box,"em")||t(box,".harea")).split(" · ").filter(x=>!/^(마이리얼트립|트립닷컴|Trip\.com|클룩|네이버 여행)$/.test(x)).join(" · ");
  return {u:a.href, n:t(box,"b")||t(box,"h3"), k:[t(box,".dlcy"),kind].filter(Boolean).join(" · "), m:svMall(a.href), i:img&&svOk(img.src)?img.src:""};
}
function svMark(b){ const on=svHas(b._a.href); b.setAttribute("aria-pressed",String(on)); b.title=on?MTT[8]:MTT[7]; b.setAttribute("aria-label",b.title+": "+svRead(b._a).n); }
function svDeco(){
  if(navigator.webdriver && !window.NT_MT) return;
  document.querySelectorAll("#main,#drawer").forEach(r=>r.querySelectorAll(SV_SEL).forEach(a=>{
    if(a._sv || !svOk(a.href)) return; a._sv=true;
    const b=document.createElement("button"); b.type="button"; b.className="svb notranslate"; b.innerHTML=SV_HEART; b._a=a; svMark(b);
    if(a.classList.contains("hbtn")){ a.before(b); return; }
    const w=document.createElement("div"); w.className="svw"; a.replaceWith(w); w.append(a,b);
  }));
}
function svToggle(p){ goods = svHas(p.u) ? goods.filter(x=>x.u!==p.u) : [p,...goods]; svSave(); mtCount(); document.querySelectorAll(".svb").forEach(b=>{ if(b._a) svMark(b); }); }
function mtBody(){
  const T=window.__tr||(x=>x), pl=mtPlaces(), row=(a,pic,n,k,rm)=>`<li><a ${a}><span class="mtp">${SV_HEART}${pic}</span><span><strong>${esc(n)}</strong><small>${esc(k)}</small></span></a><button type="button" class="mtr" ${rm} title="${MTT[9]}" aria-label="${esc(MTT[9]+": "+n)}">×</button></li>`;
  const g = goods.length ? `<section><h3>${MTT[2]} <span>${goods.length}</span><small>${MTT[3]}</small></h3><ul class="mtl">${goods.map(p=>row(`href="${esc(p.u)}" target="_blank" rel="sponsored noopener"`, svOk(p.i)?`<img src="${esc(p.i)}" alt="" loading="lazy" referrerpolicy="no-referrer">`:"", p.n, [p.k,p.m].filter(Boolean).join(" · "), `data-mtg="${esc(p.u)}"`)).join("")}</ul><p class="mtn">${MTT[4]}</p></section>` : "";
  const s = [["spot","관광지"],["fest","축제"],["rest","맛집"],["shop","쇼핑"]].map(([t,l])=>{ const x=pl.filter(i=>i.type===t||t==="rest"&&i.type==="food"); return x.length ? `<section><h3>${esc(T(l))} <span>${x.length}</span></h3><ul class="mtl">${x.map(i=>row(`href="${PLACE_TYPES.includes(i.type)?placeHref(i.id):"#"}" data-open="${i.id}"`, imgTag(i.id), T(i.name), [CITIES[i.city]?T(CITIES[i.city].ko):"", T(tagOf(i))].filter(Boolean).join(" · "), `data-mts="${i.id}"`)).join("")}</ul></section>` : ""; }).join("");
  return g+s || `<p class="mte">${MTT[5]}</p>`;
}
function mtDraw(){ const el=$("#mytrip"); if(!el) return; el.querySelector(".mth b").textContent=mtPlaces().length+goods.length; el.querySelector(".mtb").innerHTML=mtBody(); }
function mtPos(){ const el=$("#mytrip"); if(!el) return; const r=$("#savedBtn").getBoundingClientRect(), top=Math.max(12,Math.min(r.bottom+8,innerHeight*.3)); el.style.top=top+"px"; el.style.right=Math.max(12,document.documentElement.clientWidth-r.right)+"px"; el.style.maxHeight=(innerHeight-top-16)+"px"; }
function mtClose(){ const el=$("#mytrip"); if(!el) return; el.remove(); $("#mytripbg").remove(); $("#savedBtn").setAttribute("aria-expanded","false"); $("#savedBtn").focus({preventScroll:true}); if(KPOP.hold){ KPOP.done[KPOP.hold]=false; KPOP.hold=""; kpStart(); } }
function mtOpen(){
  if($("#mytrip")) return mtClose();
  if($("#kpop") && !KPOP.on){ KPOP.hold=KPOP.v; kpClose(); }   // 아직 안 뜬 숙소 팝업은 이 창을 닫은 뒤에
  const bg=document.createElement("div"); bg.className="mtbg"; bg.id="mytripbg";
  const el=document.createElement("div"); el.className="mt notranslate"; el.id="mytrip"; el.setAttribute("role","dialog"); el.setAttribute("aria-modal","true"); el.setAttribute("aria-labelledby","mytript");
  el.innerHTML=`<div class="mth"><h2 id="mytript">${MTT[0]}</h2><b></b><button type="button" class="mtx" aria-label="${MTT[1]}">×</button></div><div class="mtb"></div><p class="mtf">${MTT[6]}</p>`;
  document.body.append(bg,el); mtDraw(); mtPos(); $("#savedBtn").setAttribute("aria-expanded","true"); el.querySelector(".mtx").focus({preventScroll:true});
}
document.addEventListener("click",e=>{
  const b=e.target.closest(".svb"); if(b&&b._a){ svToggle(svRead(b._a)); return; }
  if(e.target.id==="mytripbg" || e.target.closest(".mtx")){ mtClose(); return; }
  const g=e.target.closest("[data-mtg]"), s=e.target.closest("[data-mts]");
  if(g||s){ const l=[...document.querySelectorAll("#mytrip .mtr")], i=l.indexOf(g||s);
    if(g) svToggle({u:g.dataset.mtg}); else { saved=saved.filter(x=>x!==s.dataset.mts); persist(); render(); }
    mtDraw(); const m=document.querySelectorAll("#mytrip .mtr"); (m[Math.min(i,m.length-1)]||$("#mytrip .mtx")).focus({preventScroll:true}); }
});
document.addEventListener("click",e=>{ if(e.target.closest("#mytrip [data-open]") && !(e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)) mtClose(); },true);   // 장소를 누르면 창을 닫고 상세 화면을 엶
document.addEventListener("keydown",e=>{ const el=$("#mytrip"); if(!el) return;
  if(e.key==="Escape"){ e.stopImmediatePropagation(); mtClose(); }
  else if(e.key==="Tab"){ const f=el.querySelectorAll("a,button"), a=f[0], z=f[f.length-1]; if(e.shiftKey&&document.activeElement===a){ e.preventDefault(); z.focus(); } else if(!e.shiftKey&&document.activeElement===z){ e.preventDefault(); a.focus(); } } },true);
window.addEventListener("resize",mtPos);
window.addEventListener("storage",e=>{ if(e.key!=="nt_goods"&&e.key!=="tabishiori-saved") return; try{ const v=JSON.parse(e.newValue||"[]"); if(Array.isArray(v)){ if(e.key==="nt_goods") goods=v.filter(p=>p&&svOk(p.u)&&p.n); else saved=v; } }catch(_){} mtCount(); mtDraw(); document.querySelectorAll(".svb").forEach(b=>{ if(b._a) svMark(b); }); });
$("#savedBtn").onclick=mtOpen; $("#savedBtn").setAttribute("aria-haspopup","dialog"); $("#savedBtn").setAttribute("aria-expanded","false");
const _mtRender = render; render = function(){ _mtRender(); mtCount(); svDeco(); };
new MutationObserver(svDeco).observe(document.body,{childList:true,subtree:true});
/*MYTRIP_END*/
'''
OLD = '`<section class="ptb ptmy"><a class="ptcta" data-view="saved"${ROUTED?` href="${window.NT_BASE+LPRE}saved/"`:\' href="#"\'}>나의 여행</a></section>`\n   +(cps.length?'
OLDCSS = '.ptcta{display:grid;place-items:center;min-height:48px;border-radius:8px;background:#C4452C;color:#fff;text-decoration:none;font-weight:600}\n'
def drop(s, f):
    assert s.count(OLD) + s.count('el.innerHTML = (cps.length?') == (0 if f.endswith('.css') else 1), f
    return s.replace(OLD, '(cps.length?').replace(OLDCSS, '')
for f in [f'{W}/i18n_work/portal.js', f'{W}/i18n_work/portal.css']:
    s = open(f, encoding='utf-8').read(); open(f, 'w', encoding='utf-8').write(drop(s, f)); print('ok', f)
for f in FILES:
    s = drop(open(f, encoding='utf-8').read(), f)
    s = re.sub(r'/\*MYTRIPCSS_BEGIN\*/.*?/\*MYTRIPCSS_END\*/\n', '', s, flags=re.S)
    s = re.sub(r'/\*MYTRIP_BEGIN\*/.*?/\*MYTRIP_END\*/\n', '', s, flags=re.S)
    i = s.index('</style>'); s = s[:i] + CSS + s[i:]
    a = 'if(ROUTED) readPath();\nelse {'; assert s.count(a) == 1, f
    s = s.replace(a, JS + a)
    open(f, 'w', encoding='utf-8').write(s); print('ok', f)
