# 검색 제목·설명 보강 (2026-12-25, 사용자 승인). html·pre에 같이, 여러 번 돌려도 안전. patch_info.py·patch_staynb.py·region_inject.py 다음에.
# - 추천 일정·여행 준비 화면의 숨은 h1을 검색 제목과 같게. 숙소·날씨·공항·술까지 6개 화면은 날씨를 받은 뒤 다시 그려도(renderCities) 유지
# - 홈 한국어 검색 제목·설명 (다른 언어는 그대로). 설명은 sitegen/gen.py의 HOME_DESC['ko']와 같게 유지
# - 에티켓 한국어 설명, 일본어 월별 축제 설명(행사 수 {k})
FILES = ['/home/claude/tabishiori.html', '/home/claude/i18n_work/backup/tabishiori.pre.html']
HOME_T = '일본 여행 가이드 – 도쿄·오사카·후쿠오카·홋카이도 지역별 관광지·맛집·교통 | Go Nihon Trip'
HOME_D = '도쿄·오사카·나고야·히로시마·시코쿠·후쿠오카·홋카이도·오키나와와 근교 도시의 관광지, 축제, 맛집, 교통, 쇼핑 정보를 지역별로 모았어요. 실시간 날씨도 함께 볼 수 있어요.'
H1_OLD = '  if(["stay","weather","airport","drink"].includes(st.view)){'
CITY_OLD = '"어느 지역부터 둘러볼까요?";\n'
HOME_OLD = '  if(st.view==="home") return {title:T("Go Nihon Trip · 일본 여행 가이드"), desc:null};'
RULES = [
 (H1_OLD, '  if(["itin","guide"].includes(st.view)){ const h1=document.getElementById("heroTitle"); if(h1) h1.textContent = pm.title.replace(/ \\| Go Nihon Trip$/,""); }   // 숨은 h1을 검색 제목과 같게 (patch_seotitle.py)\n' + H1_OLD),
 (CITY_OLD, CITY_OLD + '  if(ROUTED&&["itin","guide","stay","weather","airport","drink"].includes(st.view)) $("#heroTitle").textContent = document.title.replace(/ \\| Go Nihon Trip$/,"");   // 날씨를 받은 뒤 다시 그려도 h1 유지 (patch_seotitle.py)\n'),
 (HOME_OLD, f'  if(st.view==="home"&&L==="ko") return {{title:"{HOME_T}", desc:"{HOME_D}"}};   // patch_seotitle.py\n' + HOME_OLD),
 ('일본 온천 이용법, 신사·절 참배법, 쓰레기 분리, 열차 매너, 식당 매너를 한눈에.',
  '일본 온천 이용법과 문신 주의점, 신사·절 참배 순서, 쓰레기 분리, 열차·에스컬레이터 매너, 식당에서 지킬 점까지 일본 여행 전에 알아 둘 에티켓을 정리했어요.'),
 ('日本で{m}に開かれる祭りと季節の行事{L}。', '日本で{m}に開かれる祭りと季節の行事{L}{k}件を、開催日・地域・見どころと一緒に紹介します。'),
 ('.replace(/\\{m\\}/g,mon).replace("{L}",Ls);', '.replace(/\\{m\\}/g,mon).replace("{k}",document.querySelectorAll("#main .fest h3").length).replace("{L}",Ls);'),
]
for fn in FILES:
    s = open(fn, encoding='utf-8').read()
    for old, new in RULES:
        if new in s: continue
        assert s.count(old) == 1, (fn, old[:50], s.count(old))
        s = s.replace(old, new)
    open(fn, 'w', encoding='utf-8').write(s); print('ok', fn)
