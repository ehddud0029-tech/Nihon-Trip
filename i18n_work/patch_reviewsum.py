# 장소 페이지 '방문자들이 자주 하는 말' 칸. 글·출처는 review_notes.py. html·backup pre에 같이 적용, 여러 번 돌려도 안전(블록만 교체).
# 지금은 한국어 화면에만 보여요(다른 언어는 번역을 넣은 뒤 LANG 조건을 빼기). patch_visitnotes.py 다음에, region_inject 뒤에 다시 돌려 주세요.
import json, sys
sys.path.insert(0, '/home/claude/i18n_work')
from review_notes import REVIEWS, CHECKED
W = '/home/claude'
for k, v in REVIEWS.items():
    assert len(v['src']) >= 4 and all(u.startswith('https://') for _, u in v['src']), k
BLOCK = '''/*REVSUM_BEGIN*/
const REVIEW_SUM = %s;
function reviewSum(it){ const r=it&&REVIEW_SUM[it.id]; if(!r||LANG!=="ko") return "";
  const row=(k,a)=>`<dt>${k}</dt><dd><ul>${a.map(x=>`<li>${esc(x)}</li>`).join("")}</ul></dd>`;
  return `<section class="rvsum"><h4>방문자들이 자주 하는 말</h4><p class="rvby">다른 여행자들이 쓴 방문 글 ${r.src.length}편을 읽고 겹치는 내용을 중심으로 정리했어요. 운영자가 직접 쓴 후기가 아니에요.</p><dl>${row("좋았던 점",r.good)}${row("아쉬운 점",r.bad)}${row("팁",r.tip)}</dl><p class="rvsrc">참고한 글(%s 확인): ${r.src.map(([n,u])=>`<a href="${esc(u)}" target="_blank" rel="nofollow noopener">${esc(n)}</a>`).join(", ")}</p></section>`; }
/*REVSUM_END*/''' % (json.dumps(REVIEWS, ensure_ascii=False), CHECKED)
CSS = '/*RVCSS*/.rvsum{margin:18px 0;padding:14px 16px;background:var(--surface);border:1px solid var(--line);border-radius:10px}.rvsum h4{margin:0;font-size:15px}.rvsum .rvby{margin:2px 0 10px;color:var(--ink-2);font-size:12.5px}.rvsum dl{display:grid;grid-template-columns:72px minmax(0,1fr);margin:0}.rvsum dt,.rvsum dd{margin:0;padding:8px 0;border-top:1px solid var(--line)}.rvsum dt{font-weight:600;font-size:13.5px;line-height:1.7}.rvsum ul{margin:0;padding-left:16px}.rvsum li{line-height:1.7;font-size:14px}.rvsum .rvsrc{margin:0;padding-top:8px;border-top:1px solid var(--line);color:var(--ink-2);font-size:12px;overflow-wrap:anywhere}/*RVCSS_END*/'
A = '   ${typeof placeItins==="function"?placeItins(it):""}\n'
B = '   ${typeof reviewSum==="function"?reviewSum(it):""}\n' + A
for fn in [f'{W}/tabishiori.html', f'{W}/i18n_work/backup/tabishiori.pre.html']:
    s = open(fn, encoding='utf-8').read()
    if B not in s:
        assert s.count(A) == 1, (fn, s.count(A)); s = s.replace(A, B)
    for beg, end, new, anchor in (('/*REVSUM_BEGIN*/', '/*REVSUM_END*/', BLOCK, '/*PITIN*/'), ('/*RVCSS*/', '/*RVCSS_END*/', CSS, '</style>')):
        if beg in s:
            i = s.index(beg); j = s.index(end) + len(end); s = s[:i] + new + s[j:]
        else:
            i = s.index(anchor); s = s[:i] + new + '\n' + s[i:]
    open(fn, 'w', encoding='utf-8').write(s); print('ok', fn)
print('places', len(REVIEWS))
