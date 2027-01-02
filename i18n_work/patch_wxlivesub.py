#!/usr/bin/env python3
"""소도시(교토·나라·다카야마·하코다테·이시가키) 날씨 페이지에도 '지금 OO 날씨 (실시간)' 칸 표시 (2027-01-02, 사용자 요청).
원인: renderCities가 CITIES에 있는 큰 도시 8곳일 때만 실시간 칸을 만들었음. 실시간 값(WX)은 소도시 것도 이미 받아 오고 있었음.
시간별·주간 칸 만드는 코드를 wxLiveHTML(w)로 빼서 큰 도시와 소도시가 같이 써요.
html·pre에 적용, 여러 번 돌려도 안전. patch_weather·patch_wxsub 다음, region_inject 뒤에 다시 돌려 주세요."""
W = '/home/claude/'
HEAD = '      const hours = hourlyChart(h, hi);\n'
TAIL = '      window.WX_LIVE_HTML = wxBox.innerHTML;\n'
OUT = '      wxBox.innerHTML = `${hours}'
FN = '''/* 실시간 시간별·주간 날씨 칸: 큰 도시·소도시 공용 (patch_wxlivesub.py) */
function wxLiveHTML(w){
  const j = jstParts(), d = w.daily, di = Math.max(0, d.time.indexOf(j.date));
  const h = w.hourly, hi = Math.max(0, h.time.indexOf(`${j.date}T${j.hour}:00`));
'''
ANCH = 'function renderCities(){\n'
CALL = '  if(c){\n    $("#brief").classList.remove("ball","bthemed");\n'
for f in ['tabishiori.html', 'i18n_work/backup/tabishiori.pre.html']:
    s = open(W + f, encoding='utf-8').read()
    if 'function wxLiveHTML(' in s: print('이미 적용', f); continue
    for x in (HEAD, TAIL, OUT, ANCH, CALL): assert s.count(x) == 1, (f, s.count(x), x)
    i, j = s.index(HEAD), s.index(TAIL) + len(TAIL)
    body = s[i:j - len(TAIL)].replace(OUT, '      return `${hours}')
    fn = FN + '\n'.join(l[4:] if l.startswith('    ') else l for l in body.split('\n')) + '}\n'
    s = s[:i] + '      window.WX_LIVE_HTML = wxLiveHTML(w);\n' + s[j:]
    s = s.replace(ANCH, fn + ANCH)
    s = s.replace(CALL, '  if(!c && st.view==="weather" && WX && WX[st.city]) window.WX_LIVE_HTML = wxLiveHTML(WX[st.city]);   // 교토·나라 등 소도시\n' + CALL)
    open(W + f, 'w', encoding='utf-8').write(s); print('ok', f)
