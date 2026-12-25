#!/usr/bin/env python3
"""추천 일정 광고 칸에서 줄마다 있던 업체명을 뺌 (2026-12-25 사용자 요청). 제목의 '광고'와 칸 아래 수수료 문장(업체명 포함)은 반드시 유지.
수수료 안내는 '받을 수 있어요' 같은 조건부 표현 금지(공정위 추천·보증 심사지침) → '받아요'."""
P = '/home/claude/tabishiori.html'
s = open(P, encoding='utf-8').read()
if '/*ADNAME*/' in s: raise SystemExit('이미 적용됨')
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)
for n in ('트립닷컴', '클룩', '마이리얼트립'):
    rep(f'<span>{n}</span><i>', '<i>')
rep('/*ADCOL_END*/', '/*ADCOL_END*/\n/*ADNAME*/.ihot .ieatc em{grid-column:2/4}@media (max-width:640px){.ihot .ieatc em{grid-column:1/3}}')
open(P, 'w', encoding='utf-8').write(s)
