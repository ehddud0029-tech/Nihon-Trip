# 여행 준비 > '병원·약' 페이지(guide/medicine/, 2026-12-25 사용자 요청으로 별도 페이지): 병원 가는 법, 일본에 약 가져갈 때, 한국으로 가져올 때. 한국어만(다른 언어는 탭·경로·hreflang 없음). html·pre·guide_data.js·guide_view.js·index_rules.py에 같이, 여러 번 돌려도 안전.
# - 한국 약사법 제68조 6항(전문의약품 대중광고 금지) 때문에 처방약 제품 이름·효능·용량·가격·병원을 적지 않음
# - 근거: 정책브리핑 2026-11-12(newsId 148975557)·2026-11-19(148976068), 병원은 JNTO mi_guide·후생노동성 newpage_32041·kojinyunyu tp010401-1
# guide_emit.py로 guide_data.js를 다시 만든 뒤에는 이 스크립트도 다시 돌려 주세요.
import json, re
FILES = ['/home/claude/tabishiori.html', '/home/claude/i18n_work/backup/tabishiori.pre.html', '/home/claude/sitegen/guide_data.js']
BLK = [{"type": "list", "only": "ko", "mark": "med", "h": "일본에서 산 약·처방약, 한국으로 가져올 때",
 "sub": "2026년 11월 12일부터 본인이 쓸 약을 직접 들고 들어오는 기준이 바뀌었어요.",
 "items": [
  "총 6병까지 가져올 수 있어요. 6병이 넘으면 용법에 적힌 3개월 복용량까지예요. 주 1회 1개씩 맞는 GLP-1 계열 비만치료 주사제라면 12개예요.",
  "일본에서 정식 허가를 받은 약을, 병원 처방이나 약국 구매처럼 정상적인 방법으로 산 경우만 해당해요.",
  "입국할 때 직접 들고 오는 약에만 적용되는 기준이에요. 해외 직구는 들어가지 않아요.",
  "3개월 안에 3개월분을 여러 번 들여오는 것처럼 짧은 기간에 반복하면 본인 치료용으로 보지 않아요. 기준을 넘거나 반복하면 통관이 보류될 수 있어요.",
  "마약류로 관리되는 성분이 든 약은 이 기준과 상관없이 가져올 수 없어요. 일본 진통제 '이브' 일부 제품에 든 알릴이소프로필아세틸우레아도 여기에 들어가요.",
  "세관에서 물어볼 때를 대비해 처방전과 구매 영수증을 챙기고, 약은 원래 포장째 가져오세요.",
  "냉장 보관하는 약은 이동 중 온도가 중요해요. 약을 받을 때 보관 조건을 확인하세요."],
 "foot": "해외에서 산 약으로 피해가 생기면 회수나 보상 같은 법적 보호를 받기 어려워요. 식약처·관세청 안내(2026년 11월) 기준이고, 통관은 세관이 최종 판단해요."}]
HOSP = {"type": "steps", "only": "ko", "mark": "med", "icon": "list", "h": "일본에서 병원 가는 법",
 "sub": "여행 중 몸이 안 좋을 때, 병원을 찾고 약을 받기까지의 순서예요.",
 "items": [
  "일본정부관광국(JNTO) 의료기관 검색에서 지역·언어·진료과목을 골라 병원을 찾아요. 한국어로 진료하는 곳도 고를 수 있어요.",
  "가기 전에 병원에 연락해 진료 시간, 예약이 필요한지, 한국어나 영어가 되는지, 예상 비용을 물어보세요.",
  "여권, 여행자 보험 서류, 지금 먹는 약 이름을 챙겨 가요.",
  "접수하고 문진표를 써요. 앓고 있는 병, 알레르기, 먹는 약, 임신 여부를 빠짐없이 적으세요.",
  "진찰을 받고, 약이 필요하면 의사가 처방해요. 처방전을 받으면 진료비를 낸 뒤 약국에 내고 약을 받아요. 약값은 따로 내요.",
  "처방전은 받은 날을 포함해 4일 안에 약국에 내야 해요. 주말과 공휴일도 날짜에 들어가요."],
 "tips": [
  "병원을 못 찾겠으면 재팬 비지터 핫라인(050-3816-2787)에 전화하세요. 24시간 한국어로 상담하고, 외국어가 되는 병원을 알려 줘요.",
  "급하면 119로 구급차를 부르세요. 가벼운 증상은 약국이나 드럭스토어에서 약사와 상담해도 돼요.",
  "작은 병원은 현금만 받는 곳이 많아요. 치료비가 크게 나올 수 있으니 출발 전에 여행자 보험에 들어 두세요."],
 "link": ["https://www.jnto.go.jp/emergency/kor/mi_guide.html", "JNTO 의료기관 검색 (한국어)"]}
BLK.insert(0, HOSP)
BLK.insert(1, {"type": "list", "h": "먹던 약, 일본에 가져갈 때", "items": [
  "처방약은 1개월분, 처방 없이 산 약은 2개월분까지 따로 서류 없이 가져갈 수 있어요.",
  "이보다 많으면 출발 전에 일본 지방후생국에서 '수입확인증'을 받아야 해요.",
  "일부 감기약·코막힘약과 ADHD 약처럼 규제 성분이 든 약은 양이 적어도 안 되거나 사전 허가가 필요해요. 성분표를 먼저 확인하세요."]})
for b in BLK: b.pop('only', None); b.pop('mark', None)
SEC = {"key": "medicine", "only": "ko", "icon": "med", "name": "병원·약", "upd": "2026년 12월 기준",
 "lead": "일본에서 병원을 찾아 진료받고 약을 받는 순서와, 약을 가지고 오갈 때의 기준을 정리했어요.", "blocks": BLK}
TITLE = '일본에서 병원 가고 약 받는 법 – 진료 순서, 처방전, 한국 반입 기준'
DESC = '일본 여행 중 병원 찾는 법, 예약과 준비물, 진료와 처방전, 약국에서 약 받는 순서, 일본에서 산 약을 한국으로 가져올 때 6병·3개월분 기준까지 정리했어요.'
STEP_END = '${(b.tips||[]).map(t=>`<p class="gtip">${esc(t)}</p>`).join("")}'
VIEW = [   # 화면 코드 (html·pre·guide_view.js)
 (STEP_END + '</div>`;', STEP_END + '${b.link?`<p class="gfoot"><a href="${esc(b.link[0])}" target="_blank" rel="noopener">${esc(b.link[1])} ↗</a></p>`:""}</div>`;'),
 ('<p class="gupd">${esc(GUIDE.page.upd)}</p>', '<p class="gupd">${esc(sec.upd||GUIDE.page.upd)}</p>'),
 ("  passport:'<rect", "  med:'<rect x=\"4\" y=\"4\" width=\"16\" height=\"16\" rx=\"3\"/><path d=\"M12 8v8M8 12h8\"/>',\n  passport:'<rect"),
 ('const GKEYS = ', 'if(((window.I18N&&window.I18N.lang)||"ko")!=="ko") GUIDE.secs = GUIDE.secs.filter(s=>s.only!=="ko");   // 한국어만 있는 페이지 (patch_medicine.py)\nconst GKEYS = '),
]
META = [
 ('guide_entry:"입국 준비 – ', f'guide_medicine:"{TITLE}",guide_entry:"입국 준비 – '),
 ('guide_entry:"일본 입국 전에', f'guide_medicine:"{DESC}",guide_entry:"일본 입국 전에'),
]
RULE = [("    if lang in NOINDEX_LANGS: return False\n", "    if lang in NOINDEX_LANGS: return False\n    if path == 'guide/medicine/' and lang != 'ko': return False   # 한국어만 있는 페이지 (patch_medicine.py)\n")]
def sub(fn, rules):
    s = open(fn, encoding='utf-8').read()
    for old, new in rules:
        if new in s: continue
        assert s.count(old) == 1, (fn, old[:50], s.count(old))
        s = s.replace(old, new)
    open(fn, 'w', encoding='utf-8').write(s)
for fn in FILES[:2]: sub(fn, VIEW + META)
sub('/home/claude/sitegen/guide_view.js', VIEW)
sub('/home/claude/sitegen/index_rules.py', RULE)
for fn in FILES:
    s = open(fn, encoding='utf-8').read()
    m = re.search(r'^const GUIDE = (.*?);?$', s, re.M)
    g = json.loads(m.group(1).rstrip(';'))
    assert 'const GUIDE = ' + json.dumps(g, ensure_ascii=False) + ';' == m.group(0), fn
    e = next(x for x in g['secs'] if x['key'] == 'entry')
    e['blocks'] = [b for b in e['blocks'] if b.get('mark') != 'med']
    g['secs'] = [x for x in g['secs'] if x['key'] != 'medicine']
    g['secs'].insert([x['key'] for x in g['secs']].index('entry') + 1, SEC)
    s = s[:m.start()] + 'const GUIDE = ' + json.dumps(g, ensure_ascii=False) + ';' + s[m.end():]
    open(fn, 'w', encoding='utf-8').write(s); print('ok', fn)
