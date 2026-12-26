# 2027년 벚꽃 일정 3개 (2026-12-26, 사용자 요청): 도쿄 3박 4일·오사카·교토 3박 4일·후쿠오카 2박 3일 + 토롯코 새 차량 요금.
# 데이터·출처는 sakura.py. html·backup pre에 같이 적용, 여러 번 돌려도 안전(블록만 교체).
# 순서: patch_itinwhy·patch_adbanner·patch_hkwinter 다음. region_inject 뒤에 다시 돌려 주세요.
import json, re, sys
sys.path.insert(0, '/home/claude/i18n_work')
import sakura as S
W = '/home/claude'
J = lambda o: json.dumps(o, ensure_ascii=False)
rows = []
def k(t): rows.append(t); return t[0]
def loc(t): rows.append(t); return dict(zip(('ko', 'en', 'ja', 'es', 'fr'), t))

itins, why = [], {}
for c in S.ITIN:
    itins.append(dict(key=c["key"], city=c["city"], n=c["n"], title=k(c["title"]), sum=k(c["sum"]), plan=[dict(t=k(t), s=s) for t, s in c["plan"]], tips=[k(t) for t in c["tips"]]))
    why[c["key"]] = [k(t) for t in c["why"]]
train = dict(f=[[loc(S.TOROKKO_SEAT), 1500], [loc(S.TOROKKO_DECK), 880]], h=[["date"]], c=[dict(d=[[12, 30], [2, 28]])], x=loc(S.TOROKKO_X))
BEG, END, ANCHOR = '/*SAKURA_BEGIN*/', '/*SAKURA_END*/', '/*HKWITIN_END*/\n'
B = f'''{BEG}
/* 2027년 벚꽃 일정 (i18n_work/sakura.py·patch_sakura.py, 2026-12-26) */
ITIN.push(...{J(itins)});
Object.assign(ITIN_WHY, {J(why)});
SPOT_INFO.s_torokko = {J(train)};
{END}
'''
for f in [f'{W}/tabishiori.html', f'{W}/i18n_work/backup/tabishiori.pre.html']:
    s = open(f, encoding='utf-8').read()
    s = re.sub(re.escape(BEG) + r'.*?' + re.escape(END) + r'\n', '', s, flags=re.S)
    assert s.count(ANCHOR) == 1, (f, s.count(ANCHOR))
    open(f, 'w', encoding='utf-8').write(s.replace(ANCHOR, ANCHOR + B)); print('ok', f)

# 새 일정에 들어간 장소는 검색에 내놓아요 (추천 일정 장소 규칙)
p = f'{W}/site/place_keep.json'; cur = set(json.load(open(p)))
new = {x.replace('_', '-') for c in S.ITIN for _, s in c["plan"] for x in s}
json.dump(sorted(cur | new), open(p, 'w'), ensure_ascii=False, indent=0); print('place_keep +', sorted(new - cur))

seen = {}
for r in rows: assert len(r) == 7 and all(r), r[0]; seen.setdefault(r[0], r)
D = f'{W}/i18n_work'
open(f'{D}/tr_sakura.tsv', 'w', encoding='utf-8').write(''.join('\t'.join(r[:5]) + '\n' for r in seen.values()))
open(f'{D}/zh_sakura.tsv', 'w', encoding='utf-8').write(''.join(f'{r[0]}\t{r[5]}\n' for r in seen.values()))
open(f'{D}/th_sakura.tsv', 'w', encoding='utf-8').write(''.join(f'{r[0]}\t{r[6]}\n' for r in seen.values()))
print('rows', len(seen))
