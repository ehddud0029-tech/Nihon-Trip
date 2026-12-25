#!/usr/bin/env python3
"""추천 일정의 티켓·투어/식당/호텔 칸을 같은 열(이름·종류·판매처·버튼)로 맞춤 (2026-12-25 사용자 요청)"""
P = '/home/claude/tabishiori.html'
CSS = """/*ADCOL*/.ieat .ieatc,.ihot .ieatc{grid-template-columns:minmax(0,5fr) minmax(0,2.8fr) minmax(0,3fr) 70px;column-gap:12px;min-height:28px}
.ieat .ieatc b{min-width:0;overflow-wrap:anywhere}.ieat .ieatc em{justify-self:start;min-width:0}
.ieat .ieatc span{white-space:normal;overflow:visible}
.ieat .ieatc i{justify-self:end}.ihot .ieatc i{justify-self:stretch;text-align:center;padding:4px 0}
.ieat .ieatc .pm{min-width:84px;box-sizing:border-box;text-align:center}
@media (max-width:640px){
.ieat{gap:10px}
.ieat .ieatc,.ihot .ieatc{grid-template-columns:auto minmax(0,1fr) 70px;column-gap:8px;row-gap:3px}
.ieat .ieatc b,.ihot .ieatc b{grid-column:1/3;grid-row:1}
.ieat .ieatc em{grid-column:1;grid-row:2}.ieat .ieatc span{grid-column:2;grid-row:2}
.ihot .ieatc span{grid-column:1;white-space:nowrap}.ihot .ieatc em{grid-column:2}
.ieat .ieatc i,.ihot .ieatc i{grid-column:3;grid-row:1/span 2}}/*ADCOL_END*/"""
s = open(P, encoding='utf-8').read()
if '/*ADCOL*/' in s: raise SystemExit('이미 적용됨')
a = '.ihot .ieatc:hover i{background:var(--shu)}\n'
assert s.count(a) == 1
i = s.index('\n', s.index('@media (max-width:640px){.ihot .ieatc', s.index(a)))
s = s[:i+1] + CSS + '\n' + s[i+1:]
open(P, 'w', encoding='utf-8').write(s)
