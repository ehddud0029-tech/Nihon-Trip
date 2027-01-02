/* 사진 슬라이드 (2027-01-02, 사용자 요청): 화면에 보이는 사진 칸을 2.5초마다 다음 사진으로 밀어요.
   추가 사진은 PHOTO_MORE(장소 id 또는 "drink:이름" → [[파일, 해시 앞 2자, 저작자, 라이선스]], 위키미디어 공용).
   정적 페이지에는 첫 사진만 들어가고 나머지는 방문자 브라우저에서 칸이 보일 때만 받아요. 움직임 줄이기·데이터 절약을 켠 기기에서는 안 움직여요.
   자동 조작 브라우저에서는 꺼짐(시험: window.NT_SLIDE=1). */
const SL = {ms:2500, boxes:new Set()};
const phUrl = (m,w) => { const n=encodeURIComponent(m[0].replace(/ /g,"_")); return `https://thumb.wikimedia.org/wikipedia/commons/thumb/${m[1][0]}/${m[1]}/${n}/${w}px-${n}`; };
const phPage = m => `https://commons.wikimedia.org/wiki/File:${encodeURIComponent(m[0].replace(/ /g,"_"))}`;
const moreCredit = id => (PHOTO_MORE[id]||[]).map(m=>`<div class="credit">사진: ${esc(m[2]||"저작자 정보는 원본 참고")}${m[3]?" · "+esc(m[3]):""} · <a href="${phPage(m)}" target="_blank" rel="noopener">사진 원본 ↗</a></div>`).join("");
function slItin(key,cover){ /* 추천 일정 카드: 표지 + 그 일정에서 들르는 다른 곳 2장(날짜가 다른 곳부터) */
  const c=ITIN.find(x=>x.key===key); if(!c) return [];
  const ok=x=>x!==cover&&PHOTO[x]&&PHOTO[x].commons&&["spot","fest"].includes((byId(x)||{}).type), out=[];
  for(let i=0;i<9&&out.length<2;i++) for(const d of c.plan){ const l=d.s.filter(ok); if(l[i]&&!out.includes(l[i])&&out.length<2) out.push(l[i]); }
  return out.map(x=>({src:String(PHOTO[x].src).split("?")[0].replace(/\/960px-([^/]+)$/,"/500px-$1"),alt:(window.__tr||(y=>y))(byId(x).name)})); }
function slList(im,box){
  if(box.dataset.sls) return box.dataset.sls.split("|").map(src=>({src,alt:im.alt}));
  const it=box.closest("[data-itin]"); if(it) return slItin(it.dataset.itin,im.dataset.ph);
  const w=box.clientWidth*Math.min(devicePixelRatio||1,2)>640?960:500;
  return (PHOTO_MORE[im.dataset.ph]||[]).map(m=>({src:phUrl(m,w),alt:im.alt})); }
const slIO = "IntersectionObserver" in window ? new IntersectionObserver(l=>l.forEach(e=>{ const s=e.target._sl; if(!s) return; s.on=e.isIntersecting; if(s.on){ s.at=performance.now(); slNext(s); } }),{threshold:.4}) : null;
function slNext(s){ /* 다음 사진 미리 받기 */
  const i=(s.i+1)%s.l.length, x=s.l[i]; if(x.el||x.bad) return;
  const el=new Image(); el.className="sl"; el.alt=x.alt; el.decoding="async"; el.referrerPolicy="no-referrer"; el.style.transform="translateX(101%)";
  el.onerror=()=>{ x.bad=true; }; x.el=el; s.l[i-1].el.after(el); el.src=x.src; }
function slStep(s){
  s.l=s.l.filter((x,i)=>!x.bad||i===s.i); if(s.l.length<2){ s.dots?.remove(); s.dots=null; return; }
  if(s.dots&&s.dots.children.length!==s.l.length) s.dots.innerHTML="<i></i>".repeat(s.l.length);
  const n=(s.i+1)%s.l.length, a=s.l[s.i].el, b=s.l[n].el; slNext(s);
  if(!b||!b.complete||!b.naturalWidth) return;
  const o={duration:480,easing:"cubic-bezier(.4,0,.2,1)"};
  a.style.transform="translateX(-101%)"; b.style.transform="none";
  a.animate([{transform:"none"},{transform:"translateX(-101%)"}],o); b.animate([{transform:"translateX(101%)"},{transform:"none"}],o);
  s.i=n; if(s.bg) s.bg.src=b.currentSrc||b.src; slMark(s); slNext(s); }
function slMark(s){ [...(s.dots?.children||[])].forEach((d,i)=>d.classList.toggle("on",i===s.i)); const k=s.l[s.i].k; s.cr?.forEach((c,i)=>c.classList.toggle("on",i===k)); }
function slScan(){
  SL.boxes.forEach(b=>{ if(!b.isConnected){ slIO.unobserve(b); SL.boxes.delete(b); } });
  document.querySelectorAll("#main img[data-ph],#psearch img[data-ph],.drawer img[data-ph]").forEach(im=>{
    const box=im.parentElement; if(box._sl||im.classList.contains("bg")) return;
    const more=slList(im,box); if(!more.length){ box._sl=null; return; }
    const s=box._sl={i:0,on:false,at:0,l:[{el:im,alt:im.alt,k:0},...more.map((x,i)=>({...x,k:i+1}))],bg:box.querySelector("img.bg")};
    const cr=[...(box.matches(".gphoto")?box.nextElementSibling:box).querySelectorAll(".slc")]; if(cr.length) s.cr=cr;
    box.classList.add("slbox"); s.dots=document.createElement("span"); s.dots.className="sldots"; s.dots.setAttribute("aria-hidden","true"); s.dots.innerHTML="<i></i>".repeat(s.l.length); box.append(s.dots);
    slMark(s); SL.boxes.add(box); slIO.observe(box); });
}
if(slIO && !(navigator.webdriver&&!window.NT_SLIDE) && !matchMedia("(prefers-reduced-motion: reduce)").matches && !navigator.connection?.saveData){
  let t=0; new MutationObserver(()=>{ if(!t) t=setTimeout(()=>{ t=0; slScan(); },60); }).observe(document.body,{childList:true,subtree:true});
  setInterval(()=>{ if(document.hidden) return; const now=performance.now(); SL.boxes.forEach(b=>{ const s=b._sl; if(s.on&&b.isConnected&&now-s.at>1200) slStep(s); }); },SL.ms);
}
