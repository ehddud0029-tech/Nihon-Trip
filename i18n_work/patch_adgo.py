#!/usr/bin/env python3
"""추천 일정 광고 칸(마이리얼트립·클룩·트립닷컴)의 화살표를 '예약가기'·'구매하기' 버튼으로 (2026-12-25 사용자 요청)
투어·체험·호텔 = 예약가기, 티켓·패스·열차 등 = 구매하기. 식당 칸은 화살표 그대로."""
P = '/home/claude/tabishiori.html'
s = open(P, encoding='utf-8').read()
if 'const adGo' in s: raise SystemExit('이미 적용됨')
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)
rep('<span>트립닷컴</span><i>›</i>', '<span>트립닷컴</span><i>예약가기</i>')
rep('<span>클룩</span><i>›</i>', '<span>클룩</span><i>${adGo(p.k)}</i>')
rep('<span>마이리얼트립</span><i>›</i>', '<span>마이리얼트립</span><i>${adGo(p.k)}</i>')
rep('const KLOOK_AID =', 'const adGo = k => /투어|체험/.test(k) ? "예약가기" : "구매하기";   // 일정 광고 칸 버튼 문구\nconst KLOOK_AID =')
rep('.ihtl .ieh::before{content:"🏨 "}', '''.ihtl .ieh::before{content:"🏨 "}
.ihot .ieatc{grid-template-columns:minmax(0,max-content) auto minmax(0,1fr) auto}
.ihot .ieatc i{font-size:12px;font-weight:600;line-height:1.4;white-space:nowrap;color:var(--paper);background:var(--ai);border-radius:6px;padding:4px 10px}
.ihot .ieatc:hover i{background:var(--shu)}
@media (max-width:640px){.ihot .ieatc{grid-template-columns:auto minmax(0,1fr) auto}.ihot .ieatc b{grid-column:1/3}.ihot .ieatc em{grid-column:1;grid-row:2}.ihot .ieatc span{grid-column:2}}''')
open(P, 'w', encoding='utf-8').write(s)
