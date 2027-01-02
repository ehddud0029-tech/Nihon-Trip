#!/usr/bin/env python3
"""쇼핑 '사 갈 만한 선물'을 소도시(지역 51곳)마다 3개 이상으로 (2027-01-02, 사용자 요청). 여러 번 돌려도 안전.
 - 데이터: i18n_work/gift_more.tsv ('|' 16칸, 설명은 파일 첫 줄). 고친 뒤 이 스크립트 → build.py emit 순서로 돌리기.
 - 선물 id는 gm_<지역>_<번호>. 일본 전체 쇼핑 화면에는 기존 대표 선물만, 지역 화면에는 그 지역 것 + 접힌 칸에 같은 도시의 대표 선물.
 - 요약 칸의 도시 표시(.pm)는 이름과 같은 줄 오른쪽 끝에 세로로 맞춤 (CSS 블록 GIFTCSS).
 - 번역 tr/zh/th_giftmore.tsv 생성 (다른 파일에 이미 있는 문구는 건드리지 않음).
html에는 전부, pre에는 화면·CSS만 적용(데이터는 region_inject가 넣는 선물 번호가 밀리지 않게 html에만). region_inject 뒤에 다시 돌려 주세요."""
import json, re, glob
W = '/home/claude'; J = lambda x: json.dumps(x, ensure_ascii=False)
CITY = {c: a.split() for c, a in {
 'tokyo': 'shinjuku shibuya ginza asakusa tokyoeki yokohama kamakura hakone fuji',
 'osaka': 'dotonbori umeda shinsekai tenma kyoto kyotoeki arashiyama nanzenji uji nara kobe',
 'fukuoka': 'hakata tenjin nakasu dazaifu itoshima yufuin beppu',
 'hokkaido': 'susukino sapporoeki otaru hakodate asahikawa furano',
 'okinawa': 'kokusai naha chubu hokubu ishigaki miyako',
 'nagoya': 'meieki inuyama takayama shirakawago',
 'hiroshima': 'hirocity miyajima onomichi kurashiki',
 'shikoku': 'matsuyama takamatsu naoshima kotohira'}.items()}
A2C = {a: c for c, l in CITY.items() for a in l}
R = [l.rstrip('\n').split('|') for l in open(f'{W}/i18n_work/gift_more.tsv', encoding='utf-8') if l.strip() and l[0] != '#']
assert all(len(r) == 16 for r in R), [r for r in R if len(r) != 16]
n = {}; rows = []
for r in R:
    a = r[0]; n[a] = n.get(a, 0) + 1
    rows.append([f'gm_{a}_{n[a]}', A2C[a], a, r[1], r[2], r[3], r[6], [[r[13], r[14]]]])
DATA = ('/*GIFTMORE_BEGIN*/\nGIFT_ICON["술"]=\'<path d="M10 3h4M10.5 3v5L8 11.5V20a1 1 0 0 0 1 1h6a1 1 0 0 0 1-1v-8.5L13.5 8V3M8 14h8"/>\'; GIFT_ICON["잡화"]=MICON.shop; GIFT_C["술"]="--ai"; GIFT_C["잡화"]="--matsu";\n'
        'GIFTS.push(...[' + ',\n'.join(map(J, rows)) + '].map(([id,city,sub,cat,name,jp,desc,where])=>({id,city,sub,cat,name,jp,desc,where,more:1})));   // 소도시별 선물 (patch_giftmore.py)\n/*GIFTMORE_END*/\n')
CSS = ('/*GIFTCSS_BEGIN*/\n.brief.brief .bgift ol.picks{grid-template-columns:auto minmax(0,1fr) auto;column-gap:10px;padding-right:0}'
       '.brief.brief .bgift ol.picks .pick b{grid-column:2;border:0;padding:0;align-self:center}'
       '.brief.brief .bgift ol.picks .pick .pm{grid-column:3;justify-self:stretch;align-self:center;text-align:center;margin:0;white-space:nowrap}'
       '.brief.brief .bgift ol.picks .pick .pdx{grid-column:2/-1}\n'
       '.giftgrid.gfew{grid-template-columns:repeat(auto-fill,minmax(210px,1fr))}.giftgrid.gnop .gphoto.gnone{height:64px}.giftgrid.gnop .gphoto.gnone svg{width:32px;height:32px}.giftgrid.gnop .gcredit{display:none}.giftgrid.gnop .gh{margin-top:8px}\n'
       '.gmoreg{margin-top:14px}.gmoreg summary{cursor:pointer;font-weight:700;color:var(--ai);padding:10px 0}.gmoreg[open] summary{margin-bottom:6px}\n/*GIFTCSS_END*/\n')
TAG = 'esc((AREA[x.sub]&&AREA[x.sub].ko.split("·")[0])||CITIES[x.city].ko)}</em><span class="pdx">'
E = [
 (TAG, 'esc((AREA[x.sub]&&AREA[x.sub].ko.replace(/\\s*\\(.*$/,"").split("·")[0])||CITIES[x.city].ko)}</em><span class="pdx">'),
 ('let g = GIFTS.filter(x=>st.city==="all"||x.city===st.city);\n', 'let g = GIFTS.filter(x=>(st.city==="all"&&!x.more)||(x.city===st.city&&(!x.more||!A||x.sub===A.key)));   // 다른 지역 것은 대표 선물만 (patch_giftmore.py)\n'),
 ('const place = x => (AREA[x.sub]?.ko.split("·")[0])||CITIES[x.city].ko;\n    return `<section class="gifts"', 'const place = x => (AREA[x.sub]?.ko.replace(/\\s*\\(.*$/,"").split("·")[0])||CITIES[x.city].ko;\n    const own = A ? g.filter(x=>x.sub===A.key) : g, rest = A ? g.filter(x=>x.sub!==A.key) : [];\n    const gcards = l => `<div class="giftgrid${l.length<5?" gfew":""}${l.some(x=>PHOTO[x.id])?"":" gnop"}">${l.map(x=>@@CARD@@).join("")}</div>`;\n    return `<section class="gifts"'),
]
def patch(s, data):
    s = re.sub(r'/\*GIFTMORE_BEGIN\*/.*?/\*GIFTMORE_END\*/\n', '', s, flags=re.S)
    s = re.sub(r'/\*GIFTCSS_BEGIN\*/.*?/\*GIFTCSS_END\*/\n', '', s, flags=re.S)
    assert s.count('/*DDCSS_END*/\n') == 1; s = s.replace('/*DDCSS_END*/\n', '/*DDCSS_END*/\n' + CSS)
    if 'const gcards = l =>' not in s:
        m = re.search(r'<div class="giftgrid">\$\{g\.map\(x=>(`<article class="gift.*?</article>`)\)\.join\(""\)\}</div>\n', s, re.S); assert m
        s = s[:m.start()] + '${gcards(own.length?own:rest)}${own.length&&rest.length?`<details class="gmoreg"><summary>다른 지역의 대표 선물도 보기</summary>${gcards(rest)}</details>`:""}\n' + s[m.end():]
        for a, b in E:
            assert s.count(a) == 1, (s.count(a), a[:60]); s = s.replace(a, b.replace('@@CARD@@', m.group(1)))
        c = '재고는 구글 지도 링크에서 확인하세요.</p></section>'; assert s.count(c) == 1
        s = s.replace(c, '재고는 구글 지도 링크에서 확인하세요.</p><p class="credit">고기가 든 먹거리(부타만·시우마이 등)와 생과일은 한국을 비롯한 많은 나라에 가지고 들어갈 수 없어요. 일본에서 드세요.</p></section>')
    if data:
        assert s.count('const PAGE_LABEL') == 1; s = s.replace('const PAGE_LABEL', DATA + 'const PAGE_LABEL')
    return s
for f, d in (('tabishiori.html', 1), ('i18n_work/backup/tabishiori.pre.html', 0)):
    s = open(f'{W}/{f}', encoding='utf-8').read(); s = patch(s, d); open(f'{W}/{f}', 'w', encoding='utf-8').write(s); print('ok', f)
# ── 번역
T = []   # ko, en, ja, es, fr, zh, th
for r in R:
    T.append((r[2], r[4], r[3], r[4], r[4], r[5], r[4])); T.append((r[6], r[7], r[8], r[9], r[10], r[11], r[12])); T.append((r[13], r[15], r[14], r[15], r[15], r[14], r[15]))
T += [("술", "Alcohol", "お酒", "Alcohol", "Alcool", "酒类", "เครื่องดื่มแอลกอฮอล์"), ("잡화", "Goods", "雑貨", "Artículos", "Objets", "杂货", "ของใช้"),
 ("중부", "Central Okinawa", "中部", "Centro de Okinawa", "Centre d'Okinawa", "中部", "โอกินาวากลาง"), ("북부", "Northern Okinawa", "北部", "Norte de Okinawa", "Nord d'Okinawa", "北部", "โอกินาวาเหนือ"), ("구라시키", "Kurashiki", "倉敷", "Kurashiki", "Kurashiki", "仓敷", "คุราชิกิ"),
 ("다른 지역의 대표 선물도 보기", "See signature gifts from nearby areas", "ほかのエリアの定番土産も見る", "Ver regalos típicos de otras zonas", "Voir les cadeaux phares d'autres quartiers", "查看其他地区的代表伴手礼", "ดูของฝากขึ้นชื่อของย่านอื่น"),
 ("고기가 든 먹거리(부타만·시우마이 등)와 생과일은 한국을 비롯한 많은 나라에 가지고 들어갈 수 없어요. 일본에서 드세요.", "Many countries do not let you bring in foods containing meat (such as pork buns and shumai) or fresh fruit. Enjoy them in Japan.", "肉を使った食品（豚まん・シウマイなど）や生の果物は、多くの国で持ち込みが禁止されています。日本で楽しみましょう。", "Muchos países no permiten entrar con alimentos con carne (bollos de cerdo, shumai…) ni fruta fresca. Disfrútalos en Japón.", "De nombreux pays interdisent d'importer des aliments contenant de la viande (brioches au porc, shumai…) et des fruits frais. Savourez-les au Japon.", "许多国家禁止携带含肉食品（猪肉包、烧卖等）和新鲜水果入境，请在日本享用。", "หลายประเทศห้ามนำอาหารที่มีเนื้อสัตว์ (เช่น ซาลาเปาหมู ชูไม) และผลไม้สดเข้าประเทศ ควรกินที่ญี่ปุ่น")]
def have(pats):
    return {l.split('\t')[0] for p in pats for f in glob.glob(f'{W}/i18n_work/{p}') if 'giftmore' not in f for l in open(f, encoding='utf-8')}
H = {'tr': have(['tr_*.tsv', 'ui.tsv']), 'zh': have(['zh_*.tsv']), 'th': have(['th_*.tsv'])}
for k, f in (('tr', lambda t: t[:5]), ('zh', lambda t: (t[0], t[5])), ('th', lambda t: (t[0], t[6]))):
    out = {t[0]: '\t'.join(f(t)) for t in T if t[0] not in H[k]}
    print(k, len(out), '기존 문구 사용:', [t[0] for t in T if t[0] in H[k]])
    open(f'{W}/i18n_work/{k}_giftmore.tsv', 'w', encoding='utf-8').write('\n'.join(out.values()) + '\n')
