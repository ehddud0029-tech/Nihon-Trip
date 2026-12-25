/*POPULAR_BEGIN*/
/* 여행 추천(첫 화면) > 계절별로 많이 가는 지역 (한국어만). 계절 버튼과 내용 버튼(지역·축제·붐비는 달)으로 나눠 보여줘요. 붙이는 스크립트: i18n_work/patch_popular.py
   nights = 일본 관광청 숙박여행통계조사 2025년 확정값 표 2-1 '외국인 연숙박자 수' 1~12월 (단위: 명×박). 시코쿠는 4개 현을 더한 값 */
const POP = {
 nights:[
  ["홋카이도","hokkaido",[1984710,1818540,981650,647740,710590,822310,1191800,1017160,709390,941900,683560,1793280]],
  ["도쿄","tokyo",[4694550,4257990,5163040,5608530,5483380,5092990,4683310,4692040,4507750,5356980,5001320,5573850]],
  ["나고야","nagoya",[434070,376630,388290,495050,444670,370160,368930,384760,336900,457850,417160,385160]],
  ["교토","osaka",[1133490,1020520,1522030,2077260,1786400,1522290,1471920,1488730,1476450,1833930,1592310,1365890]],
  ["오사카","osaka",[2135890,1878250,2001850,2502230,2319260,2052840,2010480,1956030,1500790,2179470,2054950,1925690]],
  ["히로시마","hiroshima",[93460,83080,179780,288570,226720,145830,144330,160820,176890,249290,222380,144510]],
  ["시코쿠","shikoku",[140480,124610,191060,223590,199200,143730,133610,133700,142010,245820,225990,174950]],
  ["후쿠오카","fukuoka",[686360,627590,733990,753970,817660,688370,587890,671870,621190,757790,688940,785500]],
  ["오키나와","okinawa",[629020,619050,691110,780640,797130,824410,879010,1017330,894190,989040,571010,519750]]
 ],
 /* areas: [이름, 추천 일정 도시, 숫자 근거, 설명, 관광지 id]
    fests: [축제 id, 2027년 날짜(공식 발표), 끝나는 날, 덧붙일 말] — 끝나는 날이 지나면 축제 데이터의 평소 시기로 자동으로 바뀜 */
 seasons:[
  {k:"spring",n:"봄",m:[3,4,5],c:"--shu",sum:"벚꽃과 골든위크 축제",
   areas:[
    ["교토·오사카","osaka","두 곳 모두 4월에 외국인 숙박이 가장 많아요. 교토의 4월은 한 달 평균의 1.4배예요.","벚꽃 철 교토는 이른 아침에 움직이면 덜 붐벼요.",["s_tetsugaku","kiyomizu","arashiyama","s_osakajo_park"]],
    ["도쿄","tokyo","4월에 외국인 숙박이 가장 많아요.","우에노와 메구로강이 대표 벚꽃 자리예요.",["s_uenopark","gyoen","meguro","sensoji"]],
    ["히로시마","hiroshima","4월은 한 달 평균의 1.6배예요. 봄과 가을에 몰리는 지역이에요.","미야지마와 오노미치를 함께 돌기 좋아요.",["h_itsukushima","h_peacepark","h_senkoji"]]],
   fests:[["fkjosakura"],["hanami"],["miyakoodori"],["f_takayama_spring"],["dontaku",,,"해마다 200만 명 안팎이 모이는 축제예요."],["aoi"],["sanja"]]},
  {k:"summer",n:"여름",m:[6,7,8],c:"--matsu",sum:"바다, 라벤더, 불꽃놀이",
   areas:[
    ["오키나와","okinawa","8월에 외국인 숙박이 가장 많아요. 한 달 평균의 1.3배예요.","태풍이 잦은 때라 바꿀 수 있는 항공권과 숙소가 좋아요.",["churaumi","kouri","s_kabira","s_maehama"]],
    ["홋카이도","hokkaido","일본인까지 더한 전체 숙박은 8월과 7월이 1년 중 가장 많아요.","라벤더는 7월 중순이 절정이에요.",["s_tomita","s_aoiike","s_shikisai"]]],
   fests:[
    ["yosakoi","2027년 6월 9~13일","2027-06-13"],
    ["yamakasa"],["gion-m",,,"2026년 전야제(7월 16일)에 38만 명이 모였어요."],["tenjin-m"],["sumida"],["okuribi"],["eisa"]]},
  {k:"autumn",n:"가을",m:[9,10,11],c:"--yamabuki",sum:"단풍과 가마 축제",
   areas:[
    ["교토","osaka","교토시 조사에서 2025년 관광객이 가장 많은 달은 11월이었어요(약 587만 명).","단풍 절정은 보통 11월 중순에서 12월 초예요.",["s_tofukuji","kiyomizu","s_nanzenji","arashiyama"]],
    ["히로시마","hiroshima","10월이 4월 다음으로 외국인 숙박이 많아요.","미야지마 단풍은 11월 중순부터 하순이 좋아요.",["h_misen","h_itsukushima","h_shukkeien"]],
    ["시코쿠","shikoku","10월에 외국인 숙박이 가장 많아요.","나오시마의 미술관은 쉬는 날을 먼저 확인하세요.",["k_ritsurin","k_chichu","k_dogo"]]],
   fests:[["autumnfest",,,"2026년에는 241만 명이 찾았어요."],["danjiri"],["f_takayama_autumn"],["tsunahiki"],["jidai"],["f_korankei"],["momiji"]]},
  {k:"winter",n:"겨울",m:[12,1,2],c:"--ai",sum:"눈 축제와 설경, 온천",
   areas:[
    ["홋카이도","hokkaido","외국인 숙박이 가장 많은 달이 1월, 2월, 12월이에요. 1월은 한 달 평균의 1.8배예요.","2월 초에 삿포로·오타루·아사히카와 축제가 겹쳐요. 이때 간다면 숙소부터 잡으세요.",["otaru","s_jozankei","s_asahiyama","s_moerenuma"]],
    ["후쿠오카","fukuoka","12월이 5월 다음으로 외국인 숙박이 많아요.","크리스마스 마켓과 온천을 짧은 일정에 묶기 좋아요.",["s_nakasu","dazaifu","s_kinrinko","s_jigoku"]]],
   fests:[
    ["f_shirakawa_light","2027년 1월 11·17·24·31일","2027-01-31","미리 예약해야 볼 수 있어요."],
    ["yaedake","2027년 1월 16~31일","2027-01-31"],
    ["yamayaki","2027년 1월 23일","2027-01-23"],
    ["luminarie","2027년 1월 29일~2월 7일","2027-02-07"],
    ["snowfes","2027년 2월 4~11일","2027-02-11","2026년에는 253만 명이 찾았어요."],
    ["asahifuyu","2027년 2월 6~11일","2027-02-11"],
    ["yukiakari","2027년 2월 6~13일","2027-02-13"]]}
 ],
 src:[["일본 관광청 숙박여행통계조사(2025년 확정값)","https://www.mlit.go.jp/kankocho/tokei_hakusyo/shukuhakutokei.html"],["교토시 관광종합조사(2025년)","https://www.city.kyoto.lg.jp/sankan/cmsfiles/contents/0000354/354591/honsatsu.pdf"]]
};
/* 고른 버튼: s=계절(null이면 위에서 고른 달의 계절), t=내용 */
const popUI = {s:null,t:"area"};
const POPT = [["area","인기 지역·관광지"],["fest","축제"],["heat","붐비는 달"]];
/* 붐비는 달 단계: [클래스, 이름, 한 달 평균=100일 때 이 값 이상, 설명] */
const POPLV = [["hi","혼잡",110,"평균보다 10% 이상 많음"],["mid","보통",90,"평균과 비슷함"],["lo","원활",0,"평균보다 10% 넘게 적음"]];
const popMonths = s => `${s.m[0]}~${s.m[2]}월`;
const popFest = r => { const x=byId(r[0]), on=r[1]&&new Date()<=new Date(r[2]+"T23:59:59+09:00"); return x&&{x,when:on?r[1]:x.when,note:r[3]||""}; };
const popWhere = x => { const q=placeOf(x), p=q.includes("(")?CITIES[x.city].ko:q, a=x.area||""; return !a||p.includes(a) ? p : a.includes(p) ? a : `${p} · ${a}`; };
const popOn = () => ((window.I18N&&window.I18N.lang)||"ko")==="ko";
/* 내용은 모두 그려 두고(검색엔진도 읽음) 고른 칸만 보여줘요 */
function popShow(box){
  box.querySelectorAll("[data-pops]").forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.pops===popUI.s)));
  box.querySelectorAll("[data-popt]").forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.popt===popUI.t)));
  box.querySelectorAll("[data-poppane]").forEach(d=>{ const [t,s]=d.dataset.poppane.split(":"); d.hidden = t!==popUI.t || (s&&s!==popUI.s); });
}
function popularBox(M){
  if(!popOn()||st.view!=="home") return "";   // 다른 화면의 숨은 첫 화면 칸에는 넣지 않아요 (중복 글 방지)
  const cur=popUI.s||POP.seasons.find(s=>s.m.includes(M)).k, hid=(t,k)=>t===popUI.t&&(!k||k===cur)?"":" hidden";
  const heat=`<div data-poppane="heat"${hid("heat")}><p class="popnote">그 지역의 한 달 평균과 비교해 외국인이 얼마나 많이 묵었는지를 세 단계로 나눴어요.</p>
   <ul class="poplv">${POPLV.map(([k,n,,d])=>`<li><i class="lv-${k}"></i><b>${n}</b> ${d}</li>`).join("")}</ul>
   <table class="popheat"><thead><tr><th scope="col">지역</th>${Array.from({length:12},(_,i)=>`<th scope="col"${i+1===M?' class="now"':""}>${i+1}<i>월</i></th>`).join("")}</tr></thead><tbody>${POP.nights.map(([n,c,v])=>{
     const avg=v.reduce((a,b)=>a+b,0)/12;
     return `<tr><th scope="row">${n}</th>${v.map(x=>{ const r=Math.round(x/avg*100), l=POPLV.find(q=>r>=q[2]); return `<td class="lv-${l[0]}"><span>${l[1]}</span></td>`; }).join("")}</tr>`; }).join("")}</tbody></table>
   <p class="popnote">같은 지역 안에서 달끼리 비교한 값이라, '원활'이어도 도쿄처럼 원래 사람이 많은 곳은 붐빌 수 있어요. 한국인만이 아니라 외국인 전체 기준이고, 일본인까지 더하면 홋카이도는 8월과 7월에 가장 많이 묵어요. 나고야는 아이치현, 시코쿠는 4개 현을 더한 값이에요.<br>자료: ${POP.src.map(([n,u])=>`<a href="${u}" target="_blank" rel="noopener">${esc(n)} ↗</a>`).join(", ")}</p></div>`;
  const panes=POP.seasons.map(s=>`<div data-poppane="area:${s.k}" style="--c:var(${s.c})"${hid("area",s.k)}><div class="popareas">${s.areas.map(([n,c,why,tip,ids])=>`<article><b>${esc(n)}</b><p>${esc(why)}</p><p>${esc(tip)}</p><div class="popchips">${ids.map(byId).filter(Boolean).map(x=>`<a href="${placeHref(x.id)}" data-open="${x.id}">${esc(x.name)}</a>`).join("")}</div><a class="popgo" href="${itinHref(c)}" data-itin="${c}">${c==="osaka"?"오사카·교토":esc(CITIES[c].ko)} 추천 일정 →</a></article>`).join("")}</div></div>
    <div data-poppane="fest:${s.k}" style="--c:var(${s.c})"${hid("fest",s.k)}><ul class="popfests">${s.fests.map(popFest).filter(Boolean).map(f=>`<li><a href="${placeHref(f.x.id)}" data-open="${f.x.id}"><span class="pfw">${esc(f.when)}</span><span class="pfn"><b>${esc(f.x.name)}</b> <small>${esc(popWhere(f.x))}</small>${f.note?`<em>${esc(f.note)}</em>`:""}</span></a></li>`).join("")}</ul>
     <p class="popmon">월별 축제 전체 보기 ${s.m.map(m=>`<a href="${ROUTED?`${window.NT_BASE+LPRE}festivals/${m}/`:"#"}">${m}월</a>`).join("")}</p>
     <p class="popnote">연도가 적힌 날짜는 2026년 12월에 공식 발표로 확인했어요. 연도가 없으면 해마다 열리는 시기라, 가기 전에 공식 사이트에서 확인하세요. 방문객 수는 주최 측과 현지 언론 발표예요.</p></div>`).join("");
  return `<div class="brec popbox"><dt>계절별로 많이 가는 지역</dt>
   <div class="popseas" role="group" aria-label="계절 선택">${POP.seasons.map(s=>`<button type="button" data-pops="${s.k}" aria-pressed="${s.k===cur}" style="--c:var(${s.c})"><b>${s.n}</b><small>${popMonths(s)}</small></button>`).join("")}</div>
   <div class="poptabs" role="group" aria-label="내용 선택">${POPT.map(([k,n])=>`<button type="button" data-popt="${k}" aria-pressed="${k===popUI.t}">${n}</button>`).join("")}</div>
   ${panes}${heat}</div>`;
}
document.addEventListener("click",e=>{
  if(e.target.closest("[data-hm]")){ popUI.s=null; return; }   // 달을 바꾸면 그 달의 계절로
  const b=e.target.closest("[data-pops],[data-popt]"); if(!b) return;
  const box=b.closest(".popbox");
  if(b.dataset.pops){ popUI.s=b.dataset.pops; if(popUI.t==="heat") popUI.t="area"; }
  else { popUI.t=b.dataset.popt; if(!popUI.s) popUI.s=box.querySelector('[data-pops][aria-pressed="true"]')?.dataset.pops; }
  popShow(box);
});
/*POPULAR_END*/
