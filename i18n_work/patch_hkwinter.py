# 홋카이도 겨울 보강 (2026-12-25, 사용자 요청): 겨울 축제 10개·관광지 3곳 추가, 기존 축제 날짜·관광지 팁 고침, 겨울 일정 2개, 겨울 투어 연결.
# 데이터·출처는 hk_winter.py. html·backup pre에 같이 적용, 여러 번 돌려도 안전(블록만 교체).
# 순서: patch_festmore·patch_itinwhy·patch_adbanner·patch_deals·patch_mrthot 다음, patch_festurl·patch_photos 앞. region_inject 뒤에 다시 돌려 주세요.
import json, re, sys
sys.path.insert(0, '/home/claude/i18n_work')
import hk_winter as H
W = '/home/claude'
HTML = [f'{W}/tabishiori.html', f'{W}/i18n_work/backup/tabishiori.pre.html']
J = lambda o: json.dumps(o, ensure_ascii=False)
rows = []
def k(t): rows.append(t); return t[0]

fests, spots, geo, wiki, si, urls = [], [], {}, {}, {}, {}
for (i, sub, m, lat, lng, jp, url, name, when, desc, area, tip) in H.FEST:
    fests.append(dict(id=i, type="fest", city="hokkaido", month=m, k="", name=k(name), jp=jp, when=k(when), desc=k(desc), area=k(area), tip=k(tip), sub=sub))
    geo[i] = [lat, lng]; urls[i] = url
for (i, sub, cat, kj, lat, lng, jp, wk, info, name, desc, area, station, tip) in H.SPOT:
    spots.append(dict(id=i, type="spot", city="hokkaido", sub=sub, cat=cat, k=kj, name=k(name), jp=jp, desc=k(desc), area=k(area), station=k(station), tip=k(tip)))
    geo[i] = [lat, lng]
    if info: si[i] = info
up = {i: {f: k(t) for f, t in d.items()} for i, d in {**H.FEST_UP, **H.SPOT_UP}.items()}
for i, a in H.FAR.items(): up.setdefault(i, {})['far'] = a   # 번역은 area와 같은 문장
for t in H.PICK.values(): k(t)
k(H.SEASON)
A = f'''/*HKWINTER_BEGIN*/
/* 홋카이도 겨울 보강: 축제·관광지 (i18n_work/hk_winter.py·patch_hkwinter.py, 2026-12-25) */
FESTS.push(...{J(fests)});
SPOTS.push(...{J(spots)});
Object.entries({J(up)}).forEach(([id,o])=>{{ const x=FESTS.find(f=>f.id===id)||SPOTS.find(s=>s.id===id); if(x) Object.assign(x,o); }});
window.GEO = Object.assign(window.GEO||{{}}, {J(geo)});
{{ const p=m=>MONTH_PICKS[m-1].find(r=>r[0]==="hokkaido"), a=p(1), b=p(2), c=p(12);
  if(a){{ a[1]={J(H.PICK[1][0])}; a[2]={{area:"sapporoeki",view:"spots",ids:["s_noboribetsu","s_xmastree","s_otarucanal_night"]}}; }}
  if(b) b[2].ids=["snowfes","yukiakari","f_shikotsu"];
  if(c) c[2].ids=["illumi","f_munich","f_kankan"];
  MONTH_ONLY[0].push(["s_otarucanal_night",{J(H.PICK["canal_w"][0])},{J(H.PICK["canal_d"][0])}]);
  const y=MONTH_ONLY[1].find(r=>r[0]==="s_otarucanal_night"); if(y) y[1]={J(H.FEST_UP["yukiakari"]["when"][0])}; }}
/*HKWINTER_END*/
'''
itins, why = [], {}
for c in H.ITIN:
    itins.append(dict(key=c["key"], city="hokkaido", n=c["n"], title=k(c["title"]), sum=k(c["sum"]), plan=[dict(t=k(t), s=s) for t, s in c["plan"]], tips=[k(t) for t in c["tips"]]))
    why[c["key"]] = [k(t) for t in c["why"]]
B = f'''/*HKWITIN_BEGIN*/
ITIN.push(...{J(itins)});
Object.assign(ITIN_WHY, {J(why)});
for(const [k,t] of {J([[a, k(t)] for a, t in H.ITIN_TIP])}){{ const c=ITIN.find(x=>x.key===k); if(c&&!c.tips.includes(t)) c.tips.push(t); }}
Object.assign(SPOT_INFO, {{{",".join(f"{a}:{b}" for a, b in si.items())}}});
/*HKWITIN_END*/
'''
# 겨울 투어(마이리얼트립, 이미 할인 예약에 있는 상품과 같은 마이링크)를 겨울 일정 날짜에 연결 — 한국어만
C = '''/*HKWTOUR_BEGIN*/
Object.assign(MRT_HOT, {
  bieiw:{city:"hokkaido", u:"https://myrealt.rip/1E5iH9e", k:"투어", n:"비에이·후라노 버스투어", d:"삿포로에서 출발해 비에이·후라노를 도는 하루 버스투어예요."},
  otaruw:{city:"hokkaido", u:"https://myrealt.rip/1E5iI44", k:"투어", n:"삿포로 출발 오타루 일일 버스투어 (1/30~2/23 시코쓰호 얼음 축제 포함)", d:"겨울 코스예요."}
});
Object.assign(MRT_HOT_SPOT, {s_xmastree:["bieiw","junpei"], yukiakari:["otaruw"], f_shikotsu:["otaruw"]});
/*HKWTOUR_END*/
'''
def put(s, beg, end, new, anchor, after=False):
    s = re.sub(re.escape(beg) + r'.*?' + re.escape(end) + r'\n', '', s, flags=re.S)
    assert s.count(anchor) == 1, (anchor, s.count(anchor))
    return s.replace(anchor, anchor + new if after else new + anchor)
FA, FB = '<small>${esc((it.sub&&AREA[it.sub]?.ko)||', '<small>${esc(it.far||(it.sub&&AREA[it.sub]?.ko)||'
def far(s):
    if FB not in s: assert s.count(FA) == 1, s.count(FA); s = s.replace(FA, FB)
    return s
for f in HTML:
    s = open(f, encoding='utf-8').read()
    s = put(s, '/*HKWINTER_BEGIN*/', '/*HKWINTER_END*/', A, 'const ALL = [...SPOTS')
    s = put(s, '/*HKWITIN_BEGIN*/', '/*HKWITIN_END*/', B, '/*ITINWHY_END*/\n', True)
    s = put(s, '/*HKWTOUR_BEGIN*/', '/*HKWTOUR_END*/', C, '/*MRTHOT_END*/\n', True)
    s = far(s.replace(H.SEASON_OLD, H.SEASON[0])); assert H.SEASON[0] in s, f
    open(f, 'w', encoding='utf-8').write(s); print('ok', f)
for f in [f'{W}/sitegen/itin_view.js', f'{W}/sitegen/itin_city.js']:
    s = open(f, encoding='utf-8').read().replace(H.SEASON_OLD, H.SEASON[0])
    if f.endswith('itin_view.js'): s = far(s)
    assert H.SEASON[0] in s, f
    open(f, 'w', encoding='utf-8').write(s)

p = f'{W}/site/fest_urls.json'; d = json.load(open(p, encoding='utf-8')); d.update(urls)
open(p, 'w', encoding='utf-8').write('{\n' + ',\n'.join(f'{J(a)}:{J(b)}' for a, b in d.items()) + '\n}\n')
# 새 일정에 들어간 장소는 검색에 내놓아요 (추천 일정 장소 규칙)
p = f'{W}/site/place_keep.json'; cur = set(json.load(open(p)))
new = {x.replace('_', '-') for c in H.ITIN for _, s in c["plan"] for x in s}
json.dump(sorted(cur | new), open(p, 'w'), ensure_ascii=False, indent=0); print('place_keep +', sorted(new - cur))

seen = {}
for r in rows: assert len(r) == 7 and all(r), r[0]; seen.setdefault(r[0], r)
D = f'{W}/i18n_work'
open(f'{D}/tr_hkwinter.tsv', 'w', encoding='utf-8').write(''.join('\t'.join(r[:5]) + '\n' for r in seen.values()))
open(f'{D}/zh_hkwinter.tsv', 'w', encoding='utf-8').write(''.join(f'{r[0]}\t{r[5]}\n' for r in seen.values()))
open(f'{D}/th_hkwinter.tsv', 'w', encoding='utf-8').write(''.join(f'{r[0]}\t{r[6]}\n' for r in seen.values()))
print('rows', len(seen))
