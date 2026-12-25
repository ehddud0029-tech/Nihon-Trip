#!/usr/bin/env python3
"""라이브재팬 비교 후 고침 (2026-12-25 사용자 결정 A안). html·backup pre·itin_view.js·itin_city.js에 같이 적용, 여러 번 돌려도 안전.
1) 지역 버튼을 진짜 링크(<a href>)로: 첫 화면·일본 전체 화면의 지역 고르기, 도시 화면 위 지역 버튼, 쇼핑 '지역별로 보기'
2) 추천 일정 첫 화면에 도시별 비교표(AREACMP). 일수는 ICITY_INFO.first 일정, 시기는 ICITY_INFO·여행 준비 '계절' 표 기준
3) 장소 상세·추천 일정(도시·상세)에 이동 경로 BreadcrumbList
번역은 tr_68·zh_68·th_68."""
W = '/home/claude'
HELP = '''/*AREALINK_BEGIN*/
/* 지역 버튼: 검색엔진도 따라갈 수 있게 실제 주소가 있는 링크로 (클릭 동작은 data-area·data-goarea 그대로) */
const areaA = (city,key,view,data,body,cur) => `<a class="area" href="${ROUTED?window.NT_BASE+LPRE+pathOf({...st,view,city,area:key,sub:""}):"#"}" ${data}${cur?' aria-current="true"':""}>${body}</a>`;
/* 이동 경로 한 칸 (BreadcrumbList). 마지막 칸은 링크 없이 이름만 */
const bcItem = (i,name,attrs) => `<span itemprop="itemListElement" itemscope itemtype="https://schema.org/ListItem">${attrs?`<a itemprop="item"${attrs}><span itemprop="name">${name}</span></a>`:`<span itemprop="name">${name}</span>`}<meta itemprop="position" content="${i}"></span>`;
const itinCrumb = (city,title) => { const a=k=>` href="${itinHref(k)}" data-itin="${k}"`, n=esc(CITIES[city].ko);
  return `<nav class="wxcrumb" aria-label="breadcrumb" itemscope itemtype="https://schema.org/BreadcrumbList">${bcItem(1,"추천 일정",a(""))} <i>›</i> ${title?`${bcItem(2,n,a(city))} <i>›</i> ${bcItem(3,esc(title))}`:bcItem(2,n)}</nav>`; };
/* 추천 일정 첫 화면: 도시별 비교 [잘 맞는 여행, 좋은 때] */
const AREACMP = {
 tokyo:["첫 일본 여행, 쇼핑과 전망대","3월 말~4월 초, 11월 말~12월 초"],
 osaka:["먹거리, 교토·나라의 절과 옛 거리","4월 초, 11월 중순~12월 초"],
 fukuoka:["짧은 여행, 라멘과 포장마차, 온천","봄과 가을"],
 hokkaido:["눈 축제와 라벤더, 넓은 자연","2월(눈축제), 7월(라벤더)"],
 okinawa:["바다와 섬, 렌터카 드라이브","4~10월 (7~9월은 태풍 확인)"],
 nagoya:["성과 박물관, 산속 옛 마을","10월 하순(다카야마 단풍), 1~2월(시라카와고 설경)"],
 hiroshima:["평화기념공원과 바다 위 도리이","3월 말~4월 초, 11월 중순~하순"],
 shikoku:["예술 섬과 온천, 느긋한 여행","3월 말~4월 초, 11월 중순~하순"]
};
function itinCompare(){
  const cols=["지역","잘 맞는 여행","처음이라면","좋은 때"], td=(i,h)=>`<td><span class="tl">${cols[i]}</span><span>${h}</span></td>`;
  return `<section class="icmp"><h3 class="sgh"><span>도시별 한눈에 비교</span></h3><div class="gtbl"><table><thead><tr>${cols.map(c=>`<th scope="col">${c}</th>`).join("")}</tr></thead><tbody>${ICITY_ORDER.filter(k=>AREACMP[k]).map(k=>{ const f=ITIN.find(x=>x.key===(ICITY_INFO[k]||{}).first); return `<tr><th scope="row"><a href="${itinHref(k)}" data-itin="${k}">${esc(CITIES[k].ko)}</a></th>${td(1,esc(AREACMP[k][0]))}${td(2,f?`<a href="${itinHref(f.key)}" data-itin="${f.key}">${esc(nightsLabel(f.n))}</a>`:"")}${td(3,esc(AREACMP[k][1]))}</tr>`; }).join("")}</tbody></table></div></section>`;
}
/*AREALINK_END*/'''
CSS = '''/*ALCSS_BEGIN*/
a.area{display:inline-block;text-decoration:none}
a.area[aria-current="true"]{background:var(--shu);border-color:var(--shu);color:#fff;font-weight:600}
.icmp{margin:22px 0 8px}
.icmp .gtbl a{color:var(--shu);font-weight:700;text-decoration:none}
.icmp .gtbl a:hover,.icmp .gtbl a:focus-visible{text-decoration:underline;text-underline-offset:3px}
.itin>.wxcrumb{margin-bottom:12px}
/*ALCSS_END*/'''
Q = '`'
R = [
 # 1) 지역 버튼 → 링크
 ('return `<button class="area" type="button" data-area="${a.key}" data-region="${k}">${a.ko}${n?` <span class="acount">${n}</span>`:""}</button>`;',
  'return areaA(k,a.key,st.view,`data-area="${a.key}" data-region="${k}"`,`${a.ko}${n?` <span class="acount">${n}</span>`:""}`);'),
 ('return `<button class="area" type="button" data-goarea="${a.key}" data-region="${k}">${a.ko}${n?` <span class="acount">${n}</span>`:""}</button>`;',
  'return areaA(k,a.key,to,`data-goarea="${a.key}" data-region="${k}"`,`${a.ko}${n?` <span class="acount">${n}</span>`:""}`);'),
 ('`<button class="area" type="button" data-area="all" aria-pressed="${st.area==="all"}">전체</button>`',
  'areaA(st.city,"all",st.view,`data-area="all"`,"전체",st.area==="all")'),
 ('return `<button class="area" type="button" data-area="${a.key}" aria-pressed="${st.area===a.key}">${g?g.name:v?v.name:a.ko}</button>`;',
  'const nm=g?g.name:v?v.name:a.ko, on=st.area===a.key; return PAGE_LABEL[st.view] ? areaA(st.city,a.key,st.view,`data-area="${a.key}"`,nm,on) : `<button class="area" type="button" data-area="${a.key}" aria-pressed="${on}">${nm}</button>`;'),
 ('<button type="button" class="sgmore" data-goarea="${areasOf(k)[0]?.key}" data-region="${k}" data-to="shopping">지역별로 보기 →</button>',
  '<a class="sgmore" href="${ROUTED?window.NT_BASE+LPRE+pathOf({...st,view:"shopping",city:k,area:areasOf(k)[0]?.key,sub:""}):"#"}" data-goarea="${areasOf(k)[0]?.key}" data-region="${k}" data-to="shopping">지역별로 보기 →</a>'),
 # 새 탭으로 열기(Ctrl·⌘ 클릭)는 브라우저에 맡기고, 그냥 누르면 지금처럼 화면만 바꿔요
 ('  const ga = e.target.closest("[data-goarea]");\n  if(ga){ st.city',
  '  if((e.metaKey||e.ctrlKey||e.shiftKey||e.altKey) && e.target.closest("a.area,a.sgmore")) return;\n  const ga = e.target.closest("[data-goarea]");\n  if(ga){ e.preventDefault(); st.city'),
 ('if(ar){ if(ar.dataset.region) st.city', 'if(ar){ e.preventDefault(); if(ar.dataset.region) st.city'),
 # 2) 비교표
 ('itinHref(k)}" data-itin="${k}">${esc(CITIES[k].ko)}</a>`).join("")}</nav>\n     ${ICITY_ORDER.map(',
  'itinHref(k)}" data-itin="${k}">${esc(CITIES[k].ko)}</a>`).join("")}</nav>\n     ${itinCompare()}\n     ${ICITY_ORDER.map('),
 # 3) 이동 경로
 ('<a class="iback" href="${itinHref("")}" data-itin=""><i>← </i>전체 일정</a> <a class="iback" href="${itinHref(c.city)}" data-itin="${c.city}">${esc(CITIES[c.city].ko)} 일정 안내</a>',
  '${itinCrumb(c.city,c.title)}'),
 ('<div class="itin icity">\n   <a class="iback" href="${itinHref("")}" data-itin=""><i>← </i>전체 일정</a>', '<div class="itin icity">\n   ${itinCrumb(k)}'),
 ('<nav class="crumb" aria-label="breadcrumb"><a${hv("home")} data-view="home">Go Nihon Trip</a><i>›</i><a${hv(view)} data-view="${view}"><span>${esc(c.ko)}</span>${A?`<i>·</i><span>${esc(A.ko)}</span>`:""}</a><i>›</i><a${hv(view)} data-view="${view}">${esc(PAGE_LABEL[view])}</a></nav>',
  '<nav class="crumb" aria-label="breadcrumb" itemscope itemtype="https://schema.org/BreadcrumbList">${bcItem(1,"Go Nihon Trip",hv("home")+\' data-view="home"\')}<i>›</i>${bcItem(2,`<span>${esc(c.ko)}</span>${A?`<i> · </i><span>${esc(A.ko)}</span>`:""}<i> · </i><span>${esc(PAGE_LABEL[view])}</span>`,`${hv(view)} data-view="${view}"`)}<i>›</i>${bcItem(3,`<span>${esc(it.name)}</span>`)}</nav>'),
]
def block(s, b, e, new, anchor):
    if b in s:
        i = s.index(b); return s[:i] + new + s[s.index(e, i) + len(e):]
    assert s.count(anchor) == 1, anchor
    return s.replace(anchor, new + '\n' + anchor)
def main():
    for f in ['tabishiori.html', 'i18n_work/backup/tabishiori.pre.html']:
        p = f'{W}/{f}'; s = open(p, encoding='utf-8').read()
        s = block(s, '/*AREALINK_BEGIN*/', '/*AREALINK_END*/', HELP, 'V.itin = function(){')
        s = block(s, '/*ALCSS_BEGIN*/', '/*ALCSS_END*/', CSS, '/*MOBFIX_BEGIN*/')
        for a, b in R:
            if b in s: continue
            assert s.count(a) == 1, (f, s.count(a), a[:90]); s = s.replace(a, b)
        open(p, 'w', encoding='utf-8').write(s); print('patched', f)
    for f in ['sitegen/itin_view.js', 'sitegen/itin_city.js']:   # 화면 코드 원본도 같게
        p = f'{W}/{f}'; s = open(p, encoding='utf-8').read(); n = 0
        for a, b in R[7:10]:
            if b not in s and s.count(a) == 1: s = s.replace(a, b); n += 1
        open(p, 'w', encoding='utf-8').write(s); print('patched', f, n)
if __name__ == '__main__': main()
