#!/usr/bin/env python3
"""한 페이지 안 중복 정리 (2027-01-02, 사용자 요청). html·pre·sitegen 화면 코드에 적용, 여러 번 돌려도 안전.
 1) 여행 준비: 맨 아래 '다른 준비 정보'(위 메뉴와 같음) 뺌
 2) 도시별 술: 맨 아래 탭 이동 버튼(위 탭과 같음) 뺌, '술 살 때 팁' 제목 하나만
 3) 숙소 동네: 장단점과 답이 똑같은 '자주 묻는 질문', 제목 아래 '이런 분께' 반복 문장 뺌
 4) 추천 일정: 같은 마이리얼트립 상품은 처음 나오는 날에만
 5) 장소: 쇼핑·관광지 등에 따로 등록된 같은 곳(TWINS)은 '같은 지역의 다른 곳'에 한 장만, 자기 자신의 짝은 안 보임
사용자 결정: '전체' 목록과 주제별·지역별 목록에 함께 나오는 것은 그대로 둠
 (첫 화면 테마별 여행·추천 일정, 추천 일정 '처음이라면'·'모든 일정', 요약 TOP 3·목록, 쇼핑 탭·관광지 탭).
순서: patch_mrthot·patch_staynb·patch_drink·patch_itinnear 다음. region_inject 뒤에 다시 돌려 주세요."""
import re
R = '/home/claude/'
TWINS = [("amemura","s_amemura"),("asaichi","s_asaichi"),("canal","s_canal"),("denden","s_nipponbashi"),("f_hokudai_ginkgo","s_hokudai"),("kappabashi","s_kappabashi"),("kanemori_shop","s_kanemori"),("kuromon","s_kuromon"),("naramachi","s_naramachi"),("nishiki_shop","nishiki"),("pineapple","s_nagohpine"),("sannenzaka","s_ninenzaka"),("shinsaibashi","s_shinsaibashi"),("tanuki","s_tanukikoji"),("tenjinbashi","s_tenjinbashi"),("tenjin","s_tenjinchika"),("yachimun","s_tsuboya"),("yunotsubo","s_yunotsubo"),("akiba","s_akihabara"),("americanvillage","s_americanvillage"),("daimyo","s_daimyo"),("floral","s_floral"),("komachi","s_komachi"),("makishi","s_makishi"),("sakaimachi","s_sakaimachi"),("tomita_shop","s_tomita")]
TW = '/*TWINS_BEGIN*/\nconst TWIN = {' + ','.join(f'{b}:"{a}"' for a, b in TWINS) + '};   // 같은 곳이 두 번 등록된 짝 (patch_dupclean.py)\nconst twinKey = x => TWIN[x.id]||x.id;\n/*TWINS_END*/\n'
NEAR = '...pool.filter(x=>x.type===it.type)])].slice(0,8);'
E = {
 'guide': [('   <div class="gmore"><h4>다른 준비 정보</h4><div>${GUIDE.secs.filter(s=>s.key!==sec.key&&s.key!=="stay").map(s=>`<a href="${gsecHref(s.key)}" data-gsec="${s.key}">${gsvg(s.icon)}<span>${esc(s.name)}</span> →</a>`).join("")}</div></div>\n', '')],
 'drink': [('${DRINK_TABS.filter(k=>k!==t).map(k=>drinkA(c,`${esc(DRINK_TAB_LABEL[k])}<i> →</i>`,"btn ghost",k)).join("")}', ''),
           ('   <h3 class="sgh"><span>${esc(DRINK_TAB_LABEL[t])}</span></h3>\n   ${body}', '   ${t==="tips"?"":`<h3 class="sgh"><span>${esc(DRINK_TAB_LABEL[t])}</span></h3>`}\n   ${body}')],
 'stay': [(re.compile(r'   <section class="gblk faq"[^\n]*<h4>자주 묻는 질문</h4><dl>\n    \$\{qa\(`\$\{n\}에 묵으면 좋은 점은.*?\n   </dl></section>\n', re.S), ''),
          ('<h2>${n} 숙소 추천</h2><p>${esc(o.for)}</p></div>', '<h2>${n} 숙소 추천</h2></div>'),
          (re.compile(r'(function stayNbPage\(c,o\)\{\n[^\n]*\n)  const qa=[^\n]*\n'), r'\1')],
 'hot': [('  const u = [...new Set(ids)].slice(0,3); if(!u.length) return "";\n  return `<div class="ieat ihot"><span class="ieh">이날 쓰기 좋은', '  if(i===0) itinHot.seen = new Set();   // 같은 상품은 처음 나오는 날에만 (patch_dupclean.py)\n  const u = [...new Set(ids)].filter(k=>!itinHot.seen.has(k)).slice(0,3); if(!u.length) return ""; u.forEach(k=>itinHot.seen.add(k));\n  return `<div class="ieat ihot"><span class="ieh">이날 쓰기 좋은')],
 'place': [(NEAR, '...pool.filter(x=>x.type===it.type)])].filter((x,i,a)=>twinKey(x)!==twinKey(it) && a.findIndex(y=>twinKey(y)===twinKey(x))===i).slice(0,8);'),
           ('V.place = function(){\n', TW + 'V.place = function(){\n')],
}
DONE = {'guide':'다른 준비 정보', 'stay':'에 묵으면 좋은 점은'}   # 이 글자가 없으면 이미 적용됨
F = {'tabishiori.html': list(E), 'i18n_work/backup/tabishiori.pre.html': list(E), 'sitegen/guide_view.js': ['guide'], 'sitegen/drink_view.js': ['drink'], 'sitegen/stay_view.js': ['stay']}
MARK = {'drink':'t==="tips"?"":`<h3', 'hot':'itinHot.seen', 'place':'TWINS_BEGIN'}
for f, ks in F.items():
    s = open(R + f, encoding='utf-8').read()
    if 'place' in ks: s = re.sub(r'/\*TWINS_BEGIN\*/.*?/\*TWINS_END\*/\n', TW.replace('\\', r'\\'), s, flags=re.S)
    for k in ks:
        if (MARK[k] in s) if k in MARK else (DONE[k] not in s): print('이미 적용', f, k); continue
        for a, b in E[k]:
            n = len(a.findall(s)) if hasattr(a, 'findall') else s.count(a)
            assert n == 1, (f, k, n, str(a)[:80])
            s = a.sub(b, s) if hasattr(a, 'sub') else s.replace(a, b)
    open(R + f, 'w', encoding='utf-8').write(s); print('ok', f)
