#!/usr/bin/env python3
"""쇼핑 'marinoa' 항목: 폐점한 마리노아 시티 후쿠오카 → 미쓰이 아웃렛 파크 후쿠오카 마리노아(2027년 4월 개장 예정) (2026-12-26 사용자 요청).
근거: 공식 https://mitsui-shopping-park.com/mop/fukuoka/teaser/ , https://www.watch.impress.co.jp/docs/news/2152200.html , 폐점 https://www.fashionsnap.com/article/2024-05-16/outlet-fukuoka/ · https://www.crossroadfukuoka.jp/spot/12679
html·pre·shop_info.js·shop_picks.py·photo_static.json·parking_osm.json에 적용, 번역 tr/zh/th_marinoa.tsv 생성. 여러 번 돌려도 안전.
옛 건물 사진과 옛 주차장 거리는 뺌. 면세(tf)는 아직 확인되지 않아 뺌. 개장하면 이름의 '개장 예정'·소개·팁·영업시간(h)·면세를 고치고 다시 돌리기."""
import json, re
W = '/home/claude'
NAME, JP = "미쓰이 아웃렛 파크 후쿠오카 마리노아 (2027년 4월 개장 예정)", "三井アウトレットパーク 福岡マリノア"
DESC = "2027년 4월에 문을 여는 바다 앞 대형 아웃렛. 아직 개장 전이라 이용할 수 없어요."
TIP = "개장 전에는 일정에 넣지 마세요. 정확한 개장일은 공식 사이트에서 확인하세요."
WAY = "메이노하마역에서 버스로 약 10분 걸릴 예정이에요. 하카타역과 텐진역에서도 버스가 다닐 예정이에요."
MORE = "2024년 8월 18일에 문을 닫은 마리노아 시티 후쿠오카 자리에 새로 생기는 아웃렛이에요. 매장 약 220곳과 약 1,080석 푸드코트가 들어올 예정이에요."
PICKS = ["해외·일본 브랜드 아웃렛 상품", "로피아 슈퍼마켓 식료품"]
ROW = f'["marinoa", "fukuoka", "아웃렛", "海", "{NAME}", "{JP}", "{DESC}", "메이노하마역 · 버스", "{TIP}", "itoshima"]'
INFO = 'marinoa:{u:"https://www.mitsui-shopping-park.com/mop/fukuoka/"}'
PLUS = f'marinoa:{{a:"福岡県福岡市西区小戸2-12ほか",w:"{WAY}",m:"{MORE}"}}'
def sub(s, pat, new, fn):
    s, n = re.subn(pat, lambda m: new, s); assert n == 1, (fn, pat, n); return s
def info(s, fn):
    s = sub(s, r'(?m)(?<=^ )marinoa:\{(?:tf:1,)?u:"[^"]*"(?:,f:1)?\}', INFO, fn)
    s = re.sub(r'(?m)^ marinoa:\{a:.*\},\n', '', s)
    return s.replace('const PLACE_PLUS = {\n', 'const PLACE_PLUS = {\n ' + PLUS + ',\n', 1)
for fn in (f'{W}/tabishiori.html', f'{W}/i18n_work/backup/tabishiori.pre.html'):
    s = open(fn, encoding='utf-8').read()
    s = sub(s, r'\["marinoa", "fukuoka",[^\]]*\]', ROW, fn)
    s = sub(s, r'"marinoa": \["해외[^\]]*\]', '"marinoa": ' + json.dumps(PICKS, ensure_ascii=False), fn)
    s = s.replace(' "marinoa":["ja:マリノアシティ福岡"],\n', '')
    s = re.sub(r'"marinoa":\{"src":[^}]*\},', '', s)
    s = re.sub(r'"marinoa":\[\d+,\d+\],', '', s)
    s = info(s, fn)
    open(fn, 'w', encoding='utf-8').write(s); print('patched', fn)
fn = f'{W}/sitegen/shop_info.js'; s = info(open(fn, encoding='utf-8').read(), fn); open(fn, 'w', encoding='utf-8').write(s)
fn = f'{W}/site/photo_static.json'; s = re.sub(r'"marinoa": \{[^}]*\},\n', '', open(fn, encoding='utf-8').read()); json.loads(s); open(fn, 'w', encoding='utf-8').write(s)
fn = f'{W}/site/parking_osm.json'; s = re.sub(r'"marinoa": \[[^\]]*\], ', '', open(fn, encoding='utf-8').read()); json.loads(s); open(fn, 'w', encoding='utf-8').write(s)
fn = f'{W}/i18n_work/shop_picks.py'; s = open(fn, encoding='utf-8').read()
s = re.sub(r' I\("스포츠·아웃도어 용품"[^\n]*\n I\("아동복"[^\n]*\)\],\n("itosaisai")', r' I("로피아 슈퍼마켓 식료품","Groceries at the Lopia supermarket","スーパー「ロピア」の食品","Alimentos del supermercado Lopia","Produits du supermarché Lopia")],\n\1', s)
assert '로피아' in s; open(fn, 'w', encoding='utf-8').write(s)
rows = [
 (NAME, "Mitsui Outlet Park Fukuoka Marinoa (opening April 2027)", "三井アウトレットパーク 福岡マリノア（2027年4月開業予定）", "Mitsui Outlet Park Fukuoka Marinoa (abre en abril de 2027)", "Mitsui Outlet Park Fukuoka Marinoa (ouverture en avril 2027)", "三井奥特莱斯 福冈Marinoa（预计2027年4月开业）", "มิตซุยเอาท์เล็ตพาร์ค ฟุกุโอกะ มาริโนอา (มีกำหนดเปิดเมษายน 2027)"),
 (DESC, "A large seaside outlet mall opening in April 2027. It is not open yet.", "2027年4月に開業する海辺の大型アウトレット。まだ開業前のため利用できません。", "Gran outlet junto al mar que abrirá en abril de 2027. Todavía no está abierto.", "Grand outlet en bord de mer qui ouvrira en avril 2027. Il n'est pas encore ouvert.", "2027年4月开业的海边大型奥特莱斯。目前尚未开业，无法使用。", "เอาท์เล็ตขนาดใหญ่ริมทะเลที่จะเปิดในเดือนเมษายน 2027 ขณะนี้ยังไม่เปิดให้บริการ"),
 (TIP, "Leave it out of your plans until it opens. Check the official site for the exact opening date.", "開業前は旅程に入れないでください。正確な開業日は公式サイトでご確認ください。", "No lo incluyas en tu ruta hasta que abra. Consulta la fecha exacta de apertura en la web oficial.", "Ne l'ajoutez pas à votre programme avant l'ouverture. Vérifiez la date exacte sur le site officiel.", "开业前请不要排入行程。具体开业日期请查看官方网站。", "อย่าเพิ่งใส่ในแผนเที่ยวก่อนเปิด ตรวจสอบวันเปิดที่แน่นอนได้ที่เว็บไซต์ทางการ"),
 (WAY, "A bus from Meinohama Station is planned and should take about 10 minutes. Buses from Hakata and Tenjin stations are also planned.", "姪浜駅からバスで約10分の予定です。博多駅・天神駅からもバスが運行される予定です。", "Está previsto un autobús desde la estación de Meinohama (unos 10 minutos). También habrá autobuses desde Hakata y Tenjin.", "Un bus est prévu depuis la gare de Meinohama (environ 10 minutes). Des bus sont aussi prévus depuis Hakata et Tenjin.", "预计从姪滨站乘巴士约10分钟。博多站和天神站也计划开通巴士。", "มีแผนให้บริการรถบัสจากสถานีเมโนะฮามะ ใช้เวลาประมาณ 10 นาที และมีแผนให้บริการจากสถานีฮากาตะและเท็นจินด้วย"),
 (MORE, "This new outlet is on the site of Marinoa City Fukuoka, which closed on August 18, 2024. About 220 shops and a food court with about 1,080 seats are planned.", "2024年8月18日に閉館したマリノアシティ福岡の跡地にできる新しいアウトレットです。約220店舗と約1,080席のフードコートが入る予定です。", "Este nuevo outlet ocupa el lugar de Marinoa City Fukuoka, que cerró el 18 de agosto de 2024. Se prevén unas 220 tiendas y una zona de restauración con unas 1080 plazas.", "Ce nouvel outlet remplace Marinoa City Fukuoka, fermé le 18 août 2024. Environ 220 boutiques et une aire de restauration d'environ 1 080 places sont prévues.", "这座新奥特莱斯建在2024年8月18日闭馆的Marinoa City福冈原址。预计有约220家店铺和约1,080个座位的美食广场。", "เอาท์เล็ตใหม่บนพื้นที่เดิมของมาริโนอาซิตี้ฟุกุโอกะ ซึ่งปิดเมื่อวันที่ 18 สิงหาคม 2024 มีแผนเปิดร้านค้าประมาณ 220 ร้านและฟู้ดคอร์ทประมาณ 1,080 ที่นั่ง"),
 (PICKS[1], "Groceries at the Lopia supermarket", "スーパー「ロピア」の食品", "Alimentos del supermercado Lopia", "Produits du supermarché Lopia", "LOPIA超市的食品", "ของกินจากซูเปอร์มาร์เก็ตโลเปีย"),
]
for k, f in (('tr', lambda r: r[:5]), ('zh', lambda r: (r[0], r[5])), ('th', lambda r: (r[0], r[6]))):
    open(f'{W}/i18n_work/{k}_marinoa.tsv', 'w', encoding='utf-8').write('\n'.join('\t'.join(f(r)) for r in rows) + '\n')
