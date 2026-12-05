#!/usr/bin/env python3
"""할인 예약 메뉴 클릭 고치기 (2026-12-05): VIEWS에 "deals"가 없어서 go("deals")가 관광지로 바뀌던 문제.
html·pre 둘 다, 여러 번 돌려도 안전. region_inject 뒤에 다시 돌려 주세요."""
import sys
FILES = ['/home/claude/tabishiori.html', '/home/claude/i18n_work/backup/tabishiori.pre.html']
A = ('"airport","stay","drink"];', '"airport","stay","drink","deals"];')
B = ('!["home","saved","map","guide","itin","place","about","contact","privacy"].includes(seg[2])',
     '!["home","saved","map","guide","itin","place","about","contact","privacy","deals"].includes(seg[2])')
for f in FILES:
    s = open(f, encoding='utf-8').read(); o = s
    for old, new in (A, B):
        if new in s: continue
        if s.count(old) != 1: sys.exit(f'{f}: 바꿀 곳을 못 찾음 {old[:40]}')
        s = s.replace(old, new)
    if s != o: open(f, 'w', encoding='utf-8').write(s); print('patched', f)
    else: print('already', f)
