#!/usr/bin/env python3
"""추천 일정 날짜별 칸을 '들르는 곳 주변 맛집'으로 바꿈 (2026-12-26 사용자 요청).
그날 들르는 관광지마다 걸어갈 수 있는(직선 800m 안) 가게를 관광지 이름으로 묶어 보여 줌(관광지당 최대 2곳, 하루 최대 6곳, 일정 안 중복 없음).
걸어갈 가게가 없는 날은 예전 '이날 추천 식당'(itinEat) 그대로.
카페(2026-12-26 요청, 대형 프랜차이즈 제외)는 관광지당 1곳·하루 최대 3곳을 같은 묶음 끝에 붙임. 글 near_cafe.py.
데이터 site/near_eat.json(관광지→가게·걷는 분), 새 가게 글 near_eat.py. html·backup pre에 적용, 번역 tr/zh/th_itinnear.tsv 생성. 여러 번 돌려도 안전.
patch_itineat.py·patch_mrthot.py·patch_adcol.py 다음에, region_inject 뒤에 다시 돌려 주세요."""
import json, sys
W = '/home/claude'
sys.path.insert(0, f'{W}/i18n_work')
from near_eat import SHOPS, DISH as FOOD
from near_cafe import CAFES, OLD, AREA, DISH as CDISH
assert not set(FOOD) & set(CDISH); DISH = {**FOOD, **CDISH}
data = json.load(open(f'{W}/site/near_eat.json', encoding='utf-8')); near, cafe = data['near'], data['cafe']
new = {k: {'n': v[0], 'jp': v[1], 'dish': DISH[v[4]][0]} for k, v in SHOPS.items()}
newc = {k: {'n': v[0], 'jp': v[1] + (' ' + AREA[k] if k in AREA else ''), 'dish': DISH[v[3]][0]} for k, v in CAFES.items()}
old = {k: DISH[v[0]][0] for k, v in OLD.items()}
J = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':'))
BLK = '/*ITINNEAR_BEGIN*/\nconst NEAR_EAT = ' + J(near) + ';\nconst NEAR_CAFE = ' + J(cafe) + ';\nconst NEAR_NEW = ' + J(new) + ';\nconst NEAR_CNEW = ' + J(newc) + ';\nconst NEAR_CDISH = ' + J(old) + ''';
function nearShop(i){
  if(i.startsWith("n:")){ const x=NEAR_NEW[i.slice(2)]; return x&&{g:true,...x}; }
  if(i.startsWith("c:")){ const x=NEAR_CNEW[i.slice(2)]; return x&&{g:true,...x}; }
  if(i.startsWith("g:")){ const [,s,m,n]=i.split(":"), x=(((window.GOOGLE_PICKS||{})[s]||{})[m]||[])[n]; return x&&{g:true,n:x[0],jp:x[1],dish:x[2]}; }
  const x=(window.AR_SHOPS||{})[i]; return x&&{id:i,...x,...(NEAR_CDISH[i]&&{dish:NEAR_CDISH[i]})};
}
function itinNear(d, i, city, seen){
  const got={}, all=d.s.filter(byId), stops=all.filter(s=>NEAR_EAT[s]), used=new Set(), best={}; let n=0;
  stops.forEach(s=>NEAR_EAT[s].forEach(([k,,w])=>{ if(!(k in best)||w<best[k]) best[k]=w; }));   // 같은 가게는 그날 가장 가까운 관광지에 붙임
  for(let r=0;r<2;r++) for(const s of stops){ if(n>=6) break;
    const c=NEAR_EAT[s].filter(([k,,w])=>!r||w===best[k]).map(([k,m,w])=>({m,w,b:w===best[k],x:nearShop(k)})).filter(o=>o.x&&o.x.n&&!seen.has(o.x.n)), o=c.find(o=>o.b&&!used.has(o.m))||c.find(o=>o.b)||c[0];
    if(!o) continue; seen.add(o.x.n); used.add(o.m); (got[s]=got[s]||[]).push(o); n++; }
  const cs=all.filter(s=>NEAR_CAFE[s]), cb={}; let cn=0;
  cs.forEach(s=>NEAR_CAFE[s].forEach(([k,,w])=>{ if(!(k in cb)||w<cb[k]) cb[k]=w; }));
  for(const s of cs){ if(cn>=3) break;
    const k=NEAR_CAFE[s].find(([k,,w])=>w===cb[k]&&(x=>x&&!seen.has(x.n))(nearShop(k))); if(!k) continue;
    const x=nearShop(k[0]); seen.add(x.n); (got[s]=got[s]||[]).push({m:"cafe",w:k[2],x}); cn++; }
  const eat=n?"":itinEat(d,i,city,seen);
  if(!n&&!cn) return eat;
  return `${eat}<div class="ieat inear"><span class="ieh">${n?(cn?"들르는 곳 주변 맛집·카페":"들르는 곳 주변 맛집"):"들르는 곳 주변 카페"}</span>${[...new Set(all)].filter(s=>got[s]).map(s=>`<div class="ineg"><b class="inep">${esc(byId(s).name)}</b>${got[s].map(({m,w,x})=>`<a class="ieatc" href="${esc(shopHref(x))}" target="_blank" rel="noopener"><b>${esc(x.n)}</b><em class="pm">${esc(MENU[m].ko.split("·")[0])}</em><span>${esc(x.dish||"")}</span><i>${w>0?`도보 ${w}분`:w?"같은 호텔 부지":"관광지 안"}</i></a>`).join("")}</div>`).join("")}<small class="inen">도보 시간은 직선거리로 어림한 값이에요. 쉬는 날과 영업시간은 가기 전에 확인하세요.</small></div>`;
}
/*ITINNEAR_END*/'''
CSS = '''/*INCSS*/.inear{gap:0}.inear .ieh{margin-bottom:4px}.inear .ineg{display:grid;gap:6px;padding:9px 0;border-top:1px solid var(--line)}.inear .inep{font-size:13px;font-weight:700;color:var(--ink-2)}
.inear .ieatc i{font-size:12.5px;white-space:nowrap}.inear .inen{padding-top:8px;border-top:1px solid var(--line);color:var(--ink-2);font-size:11.5px;line-height:1.5}
@media (max-width:640px){.inear .ineg{gap:10px}}/*INCSS_END*/'''
A, B = '${itinEat(d,i,c.city,ieSeen)}', '${itinNear(d,i,c.city,ieSeen)}'
for fn in [f'{W}/tabishiori.html', f'{W}/i18n_work/backup/tabishiori.pre.html', f'{W}/sitegen/itin_view.js']:
    s = open(fn, encoding='utf-8').read()
    if B not in s:
        assert s.count(A) == 1, (fn, s.count(A)); s = s.replace(A, B)
    if fn.endswith('.html'):
        for beg, end, blk, anchor in (('/*ITINNEAR_BEGIN*/', '/*ITINNEAR_END*/', BLK, '/*ITINEAT_END*/'), ('/*INCSS*/', '/*INCSS_END*/', CSS, '/*ADCOL_END*/')):
            if beg in s: a = s.index(beg); b = s.index(end) + len(end); s = s[:a] + blk + s[b:]
            else:
                if anchor not in s: anchor = '/*IECSS_END*/'   # pre 파일에는 ADCOL 블록이 없음
                assert s.count(anchor) == 1, (fn, anchor, s.count(anchor)); s = s.replace(anchor, anchor + '\n' + blk)
    open(fn, 'w', encoding='utf-8').write(s); print('patched', fn)
rows = [("들르는 곳 주변 맛집", "Where to eat near today's stops", "立ち寄り先周辺のおすすめ店", "Dónde comer cerca de las visitas del día", "Où manger près des visites du jour", "当天景点附近的美食", "ร้านอาหารใกล้จุดที่แวะวันนี้"),
 ("들르는 곳 주변 맛집·카페", "Restaurants and cafés near today's stops", "立ち寄り先周辺のお店・カフェ", "Restaurantes y cafés cerca de las visitas del día", "Restaurants et cafés près des visites du jour", "当天景点附近的美食与咖啡馆", "ร้านอาหารและคาเฟ่ใกล้จุดที่แวะวันนี้"),
 ("들르는 곳 주변 카페", "Cafés near today's stops", "立ち寄り先周辺のカフェ", "Cafés cerca de las visitas del día", "Cafés près des visites du jour", "当天景点附近的咖啡馆", "คาเฟ่ใกล้จุดที่แวะวันนี้"),
 ("같은 호텔 부지", "Same hotel grounds", "同じホテルの敷地内", "En el mismo hotel", "Même domaine hôtelier", "同一酒店园区", "ในบริเวณโรงแรมเดียวกัน"),
 ("관광지 안", "On site", "施設内", "En el recinto", "Sur place", "景点内", "ในสถานที่"),
 ("도보 시간은 직선거리로 어림한 값이에요. 쉬는 날과 영업시간은 가기 전에 확인하세요.", "Walking times are estimates based on straight-line distance. Check closing days and hours before you go.", "徒歩時間は直線距離からの目安です。定休日と営業時間は行く前にご確認ください。", "Los tiempos a pie son estimaciones según la distancia en línea recta. Consulta los días de cierre y el horario antes de ir.", "Les temps à pied sont estimés à vol d'oiseau. Vérifiez les jours de fermeture et les horaires avant d'y aller.", "步行时间按直线距离估算。出发前请确认休息日和营业时间。", "เวลาเดินเป็นค่าประมาณจากระยะเส้นตรง โปรดตรวจสอบวันหยุดและเวลาเปิดก่อนไป")]
rows += [(f"도보 {n}분", f"{n} min walk", f"徒歩{n}分", f"{n} min a pie", f"{n} min à pied", f"步行{n}分钟", f"เดิน {n} นาที") for n in range(1, 17)]
rows += [(v[0], v[2], v[1].split(' ')[0] if v[1].split(' ')[-1] in ('嵐山','伏見稲荷','龍安寺','有馬温泉','藻岩山','万座毛','竹富島','宮島','栗林公園','忍野八海','登別','谷中','京都','能古島','明治村','三溪園','元箱根') else v[1], v[2], v[2], None, v[2]) for v in SHOPS.values()]
rows += [(v[0], v[2], v[1], v[2], v[2], None, v[2]) for v in CAFES.values()]
rows += [d for d in DISH.values()]
import glob
seen = {l.split('\t')[0] for f in glob.glob(f'{W}/i18n_work/tr_*.tsv') + [f'{W}/i18n_work/ui.tsv', f'{W}/i18n_work/names_en.tsv'] if 'itinnear' not in f for l in open(f, encoding='utf-8')}   # 이미 번역이 있는 말은 그대로 씀
out = {'tr': [], 'zh': [], 'th': []}
for r in rows:
    if r[0] in seen: continue
    seen.add(r[0]); out['tr'].append('\t'.join(r[:5])); out['zh'].append(f'{r[0]}\t{r[5] or r[2]}'); out['th'].append(f'{r[0]}\t{r[6]}')
for k, v in out.items(): open(f'{W}/i18n_work/{k}_itinnear.tsv', 'w', encoding='utf-8').write('\n'.join(v) + '\n')
print('관광지', len(near), '새 가게', len(SHOPS))
