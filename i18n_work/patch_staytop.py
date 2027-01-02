#!/usr/bin/env python3
"""숙소: 지역을 누르면 추천 숙소가 바로 아래에 (2027-01-02, 사용자 요청). html·pre·stay_view.js에 적용, 여러 번 돌려도 안전.
 1) 동네 페이지(<도시>/stay/<동네>/): '추천 숙소' 칸을 맨 아래에서 동네 버튼 바로 아래(장단점 위)로 옮김
 2) 도시 페이지(<도시>/stay/) 첫 탭: 탭 바로 아래에 추천 숙소를 짧게(hotelMini) 먼저 보여 줌
 쿠폰 칸은 지역 버튼 위에서 추천 숙소 아래로(다른 탭은 본문 아래로) 내림
 3) 전체 페이지(stay/): 지역 버튼을 누르면 가는 칸마다 제목 바로 아래에 추천 숙소, 광고 안내는 지역 버튼 아래에 한 번
추천 숙소는 한국어·영어만(stayShowHotels). patch_stay.py가 stay_view.js를 다시 넣어도 그대로. patch_dupclean.py 뒤에 실행."""
W = '/home/claude'
NB = '   ${hs.length||tripBox(tripNb(c,o.key))?`<section class="stsec"><h3 class="sgh"><span>추천 숙소</span></h3>${hs.length?`<div class="hgrid">${hs.map(hotelCard).join("")}</div>`:""}${tripBox(tripNb(c,o.key))}${STAY_AD}</section>`:""}\n'
AREA = '   <article class="gblk starea"><dl><dt>장점</dt><dd>${esc(o.pros)}</dd>'
CP = '${typeof kcpBox==="function"?kcpBox(["hotel"])+tcpBox(["hotel","stay3"]):""}'
E = [
 ('${typeof hsBox==="function"?hsBox(c):""}' + CP, '${typeof hsBox==="function"?hsBox(c):""}'),
 ('   ${body}\n   ${faq?', '   ${body}${t===""?"":' + CP[2:-1] + '}\n   ${faq?'),
 (NB, ''),
 (AREA, NB.replace('class="stsec"', 'class="stsec sttop"') + AREA),
 ('const stayList = (h,items) =>', '''/* 지역 바로 아래 추천 숙소 (i18n_work/patch_staytop.py) */
const stayTop = c => { const hs = stayShowHotels() ? HOTELS.filter(h=>h.city===c) : []; return hs.length ? `<div class="hminis sttop">${hs.map(hotelMini).join("")}</div>` : ""; };
const stayList = (h,items) =>'''),
 ('   ${t===""&&typeof stayNote==="function"?stayNote(c,""):""}\n', '   ${t===""&&stayTop(c)?`<section class="stsec sttop"><h3 class="sgh"><span>추천 숙소</span></h3>${stayTop(c)}${STAY_AD}</section>`:""}${t===""?' + CP[2:-1].replace(':""', ':""') + ':""}\n   ${t===""&&typeof stayNote==="function"?stayNote(c,""):""}\n'),
 ('data-stjump="${k}">${esc(CITIES[k].ko)}</a>`).join("")}</nav>\n', 'data-stjump="${k}">${esc(CITIES[k].ko)}</a>`).join("")}</nav>${stayShowHotels()?adNote:""}\n'),
 ('${a.sub?`<p class="stsub">${esc(a.sub)}</p>`:""}\n        <div class="stgrid">', '${stayTop(k)}${a.sub?`<p class="stsub">${esc(a.sub)}</p>`:""}\n        <div class="stgrid">'),
]
for f in ['tabishiori.html', 'i18n_work/backup/tabishiori.pre.html', 'sitegen/stay_view.js']:
    s = open(f'{W}/{f}', encoding='utf-8').read()
    if 'const stayTop' in s: print('이미 적용', f); continue
    for a, b in E:
        assert s.count(a) == 1, (f, s.count(a), a[:80])
        s = s.replace(a, b)
    if f.endswith('.html'):
        assert s.count('/*STCSS_END*/\n') == 1
        s = s.replace('/*STCSS_END*/\n', '/*STCSS_END*/\n.stsec.sttop{margin-top:0}.stsec .hminis.sttop{margin:0 0 14px}section.sttop .hminis.sttop{margin:0}   /* patch_staytop.py */\n')
    open(f'{W}/{f}', 'w', encoding='utf-8').write(s); print('ok', f)
