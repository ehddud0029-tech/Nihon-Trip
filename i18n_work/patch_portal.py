#!/usr/bin/env python3
"""포털형 새 디자인 (2027-01-01, 사용자 승인 시안 기준). 주소·내용·언어는 그대로 두고 겉모양만 바꿈.
- 머리(후지산 그림 + 가운데 검색창 + 알약 메뉴), 2단 배치(본문 + 옆 위젯), 흰 카드, 사진 카드.
- 첫 화면 위에 'N월의 일본'·'테마별 여행'·'추천 일정' 보드.
- 옆 위젯(#pside)은 방문자 브라우저에서만 그림(gen.py GRAB이 비움): 날짜에 따라 바뀌고 모든 페이지에 반복되는 내용이라 정적 페이지에 넣지 않음.
- 검색(#psearch)은 주소를 바꾸지 않고 화면 안에서 결과를 보여 줌.
html·pre·gen.py에 적용, 여러 번 돌려도 안전. 다른 모든 패치 뒤, 맨 마지막에 실행."""
import re, json, os
W = '/home/claude'
FILES = [f'{W}/tabishiori.html', f'{W}/i18n_work/backup/tabishiori.pre.html']
D = os.path.dirname(os.path.abspath(__file__))
CSS = '/*PORTALCSS_BEGIN*/\n' + open(f'{D}/portal.css', encoding='utf-8').read().strip() + '\n/*PORTALCSS_END*/\n'
JS = '/*PORTAL_BEGIN*/\n' + open(f'{D}/portal.js', encoding='utf-8').read().strip() + '\n/*PORTAL_END*/\n'
ART = '''<!--PT_ART--><svg class="ptart" viewBox="0 0 380 96" aria-hidden="true"><circle cx="190" cy="52" r="42" fill="#c4452c"/><path d="M70 96 152 44q8-5 15-4h46q7-1 15 4l82 52z" fill="#23395b"/><path d="m152 44 15-4h46l15 4 15 10-13-2-10 9-12-9-12 12-13-11-12 9-10-9-14 3z" fill="#fff"/><path class="pthill" d="M0 96q60-20 120-7t130-3 130 10z"/></svg>'''
FORM = '''<form class="ptq" id="ptq" role="search"><input id="ptqi" type="search" placeholder="관광지, 축제, 맛집 검색" aria-label="검색" autocomplete="off"><button type="submit" aria-label="검색"><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/></svg></button></form>'''
for f in FILES:
    s = open(f, encoding='utf-8').read()
    s = re.sub(r'/\*PORTALCSS_BEGIN\*/.*?/\*PORTALCSS_END\*/\n', '', s, flags=re.S)
    s = re.sub(r'/\*PORTAL_BEGIN\*/.*?/\*PORTAL_END\*/\n', '', s, flags=re.S)
    i = s.index('</style>'); s = s[:i] + CSS + s[i:]
    a = 'if(ROUTED) readPath();\nelse {'; assert s.count(a) == 1, f
    s = s.replace(a, JS + a)
    s = re.sub(r'<!--PT_ART--><svg class="ptart".*?</svg>\n', '', s, flags=re.S)
    s = re.sub(r'\n?    <form class="ptq".*?</form>', '', s, flags=re.S)
    a = '<header class="top">\n'; assert s.count(a) == 1; s = s.replace(a, a + ART + '\n')
    a = '\n    <div class="lang" id="lang">'; assert s.count(a) == 1; s = s.replace(a, '\n    ' + FORM + a)
    if 'id="pside"' not in s:
        a = '<section class="hero wrap">'; assert s.count(a) == 1
        s = s.replace(a, '<div class="ptg"><div class="ptc"><section id="psearch" hidden></section>\n' + a)
        a = '<main class="wrap" id="main"></main>'; assert s.count(a) == 1
        s = s.replace(a, a + '\n</div><aside class="pts" id="pside" aria-label="여행 위젯"></aside></div>')
    s = s.replace('(SATELLITE.includes(x.sub)&&AREA[x.sub]?.ko.split("·")[0])', '(SATELLITE.includes(x.sub)&&!AREA[x.sub]?.ko.includes("(")&&AREA[x.sub]?.ko.split("·")[0])')  # "북부 (모토부" 처럼 잘리던 이름
    # 할인 예약: 겹치는 상품은 싼 쪽만 (2027-01-01 성인 1명 가격 비교, 한국어 페이지)
    for a, b in [('const MRT_HOT_ATTR = ["usj","usjx","amazing","churaumi","rapit","haruka","skyliner","skymetro","metro","musky"];', 'const MRT_HOT_ATTR = ["usjx","amazing","haruka","skymetro","musky"];'),
                 ('const MRT_HOT_TOUR = ["junpei","hita","irori","osakyo","kerama"];', 'const MRT_HOT_TOUR = ["hita","osakyo","kerama"];'),
                 ('new Set(DEAL_MRT.flatMap(p=>p.dup||[]))', 'new Set(["amazing",...DEAL_MRT.flatMap(p=>p.dup||[])])'),
                 ('DEAL_MRT.filter(p=>dealCy(p.city))', 'DEAL_MRT.filter(p=>dealCy(p.city)&&!p.u.endsWith("1E5i863"))')]:
        assert s.count(a) + s.count(b) == 1, a[:40]
        s = s.replace(a, b)
    open(f, 'w', encoding='utf-8').write(s); print('ok', f)
g = f'{W}/sitegen/gen.py'; s = open(g, encoding='utf-8').read()
if '#pside' not in s:
    a = '''  b.querySelector("#langMenu")?.setAttribute("hidden","");\n'''; assert s.count(a) == 1
    s = s.replace(a, a + '''  b.querySelector("#pside")?.replaceChildren(); { const q=b.querySelector("#psearch"); if(q){ q.replaceChildren(); q.setAttribute("hidden",""); } }   // 포털형 디자인 (patch_portal.py)\n''')
    open(g, 'w', encoding='utf-8').write(s)
print('ok gen.py')
