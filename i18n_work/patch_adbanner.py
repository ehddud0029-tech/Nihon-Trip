# Trip.com 제휴 배너 (2026-12-05, 사용자 요청: 타비노트처럼 광고·제휴 배너)
# 1) 여행 추천(첫 화면) 맨 위 요약 칸 아래 'N월 추천 투어·숙소' 카드 4개 (고른 달 기준)
# 2) 추천 일정 상세 '이 일정에 필요한 투어·입장권' 카드 (일정 팁 위)
# 한국어·영어에서만 보여요(사용자 결정: 제휴 링크는 한·영). 링크는 rel="sponsored", '광고' 표시와 수수료 안내.
# 투어는 Trip.com 검색 결과 링크(제휴 ID), 숙소는 patch_tripad.py의 TRIP_LINKS(도시별 사용자 제공 링크).
# html·backup pre·itin_view.js에 같이 적용, 여러 번 돌려도 안전. 번역 tr_66 (영어만 쓰임).
import json
W = '/home/claude'
FILES = [f'{W}/tabishiori.html', f'{W}/i18n_work/backup/tabishiori.pre.html']
VIEW = f'{W}/sitegen/itin_view.js'
AFF = 'Allianceid=11318805&SID=335739587&trip_sub1=gonihontrip&trip_sub3=P21198942'

# 키 → (Trip.com 검색어, 한국어 이름, 한국어 설명, 영어 이름, 영어 설명)
T = {
 "disney": ("Tokyo Disney Resort", "도쿄 디즈니 리조트 입장권", "디즈니랜드·디즈니씨 날짜 지정 티켓", "Tokyo Disney Resort tickets", "Date-specific Disneyland and DisneySea tickets"),
 "usj": ("Universal Studios Japan", "유니버설 스튜디오 재팬 입장권", "날짜 지정 입장권과 익스프레스 패스", "Universal Studios Japan tickets", "Date-specific tickets and Express Passes"),
 "teamlab": ("teamLab Planets", "팀랩 플래닛 도쿄", "물속을 걸으며 보는 디지털 아트 전시", "teamLab Planets Tokyo", "Walk-through digital art, partly in water"),
 "shibuyasky": ("Shibuya Sky", "시부야 스카이 전망대", "해 질 녘 시간대는 일찍 매진돼요", "Shibuya Sky observatory", "Sunset slots sell out early"),
 "fuji": ("Mt Fuji day tour", "후지산·가와구치코 당일 투어", "도쿄 출발 버스 투어", "Mt Fuji & Lake Kawaguchi day tour", "Bus tour from Tokyo"),
 "hakone": ("Hakone Freepass", "하코네 프리패스", "열차 왕복과 하코네 안 탈것 무제한", "Hakone Free Pass", "Return train plus unlimited rides in Hakone"),
 "kimono": ("Kyoto kimono rental", "교토 기모노 체험", "기요미즈데라·기온 산책용 대여", "Kyoto kimono rental", "Rent one for a walk around Kiyomizu-dera and Gion"),
 "kyotonara": ("Kyoto Nara day tour", "교토·나라 당일 투어", "오사카 출발, 사찰과 사슴 공원", "Kyoto & Nara day tour", "From Osaka: temples and the deer park"),
 "amazing": ("Osaka Amazing Pass", "오사카 주유패스", "지하철 무제한과 관광지 무료 입장", "Osaka Amazing Pass", "Unlimited subway rides and free entry to sights"),
 "biei": ("Biei Furano tour", "비에이·후라노 당일 투어", "삿포로 출발, 청의 호수와 언덕길", "Biei & Furano day tour", "From Sapporo: the Blue Pond and rolling hills"),
 "otaru": ("Otaru tour", "오타루 투어", "운하와 유리 공방 거리", "Otaru tour", "The canal and glass-workshop streets"),
 "shirakawago": ("Shirakawa-go tour", "시라카와고 투어", "갓쇼즈쿠리 마을 당일 투어", "Shirakawa-go tour", "Day tour to the gassho-zukuri village"),
 "churaumi": ("Okinawa Churaumi Aquarium", "추라우미 수족관 입장권", "고래상어가 있는 오키나와 대표 수족관", "Okinawa Churaumi Aquarium tickets", "Okinawa's famous aquarium with whale sharks"),
 "snorkel": ("Okinawa snorkeling", "오키나와 스노클링", "푸른 동굴 등 바다 체험", "Okinawa snorkeling", "Blue Cave and other sea trips"),
 "yufuin": ("Yufuin Beppu tour", "유후인·벳푸 버스 투어", "후쿠오카 출발 온천 마을 투어", "Yufuin & Beppu bus tour", "Hot-spring towns tour from Fukuoka"),
 "miyajima": ("Miyajima tour", "미야지마 투어", "이쓰쿠시마 신사와 히로시마", "Miyajima tour", "Itsukushima Shrine and Hiroshima"),
 "naoshima": ("Naoshima", "나오시마 투어·입장권", "예술의 섬 나오시마", "Naoshima tours & tickets", "The art island of Naoshima"),
 "nagoya": ("Nagoya", "나고야 투어·입장권", "나고야성과 근교 명소", "Nagoya tours & tickets", "Nagoya Castle and nearby sights"),
 "matsuyama": ("Matsuyama", "마쓰야마 투어·입장권", "도고온천과 마쓰야마성", "Matsuyama tours & tickets", "Dogo Onsen and Matsuyama Castle"),
}
# 달별 추천: (투어 3개, 숙소 도시 키)
MONTH = {
 1: (["biei", "shirakawago", "usj"], "hokkaido"), 2: (["otaru", "biei", "disney"], "hokkaido"),
 3: (["fuji", "usj", "kimono"], "osaka"), 4: (["kimono", "fuji", "disney"], "osaka"),
 5: (["hakone", "kyotonara", "teamlab"], "tokyo"), 6: (["teamlab", "shibuyasky", "churaumi"], "tokyo"),
 7: (["biei", "churaumi", "usj"], "hokkaido"), 8: (["snorkel", "churaumi", "disney"], "osaka"),
 9: (["usj", "kyotonara", "hakone"], "osaka"), 10: (["fuji", "shirakawago", "disney"], "tokyo"),
 11: (["kimono", "kyotonara", "hakone"], "osaka"), 12: (["disney", "biei", "usj"], "tokyo"),
}
# 추천 일정: 일정 key(앞부분) 또는 도시 → 투어 목록
ITIN = {
 "hakone": ["hakone", "fuji"], "tokyo-fuji": ["fuji", "hakone", "disney"], "fuji-day": ["fuji", "hakone"],
 "kyoto": ["kimono", "kyotonara"], "nara": ["kyotonara", "amazing"], "kobe": ["amazing", "usj"],
 "takamatsu": ["naoshima"], "matsuyama": ["matsuyama"], "takayama": ["shirakawago", "nagoya"],
 "furano": ["biei"], "hakodate": [], "ishigaki": ["snorkel"], "miyako": ["snorkel"], "itoshima": [],
 "kansai": ["usj", "kyotonara", "amazing"], "kyushu": ["yufuin"], "setouchi": ["miyajima", "naoshima"], "sapporo": ["biei", "otaru"],
 "tokyo": ["disney", "teamlab", "shibuyasky"], "osaka": ["usj", "amazing", "kyotonara"],
 "fukuoka": ["yufuin"], "hokkaido": ["biei", "otaru"], "okinawa": ["churaumi", "snorkel"],
 "nagoya": ["nagoya", "shirakawago"], "hiroshima": ["miyajima"], "shikoku": ["naoshima", "matsuyama"],
}
NUM_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

T_KO = {k: [v[0], v[1], v[2]] for k, v in T.items()}
BLOCK = '''/*ADBANNER_BEGIN*/
/* Trip.com 제휴 배너: 첫 화면 'N월 추천 투어·숙소', 추천 일정 '이 일정에 필요한 투어·입장권' (한국어·영어만, i18n_work/patch_adbanner.py) */
const AD_T = %s;
const AD_MONTH = %s;
const AD_ITIN = %s;
const adLang = () => (window.I18N&&window.I18N.lang)||"ko";
const adOn = () => ["ko","en"].includes(adLang());
const adUrl = kw => (adLang()==="en" ? "https://www.trip.com/things-to-do/list?locale=en-US&curr=USD&keyword=" : "https://kr.trip.com/things-to-do/list?keyword=") + encodeURIComponent(kw) + "&%s";
const adCard = k => { const t=AD_T[k]; return t?`<a class="adrec" href="${adUrl(t[0])}" target="_blank" rel="sponsored noopener"><span class="adk">투어·입장권</span><b>${esc(t[1])}</b><span class="add">${esc(t[2])}</span><span class="adgo">Trip.com 할인가로 구매하기 →</span></a>`:""; };
const adHotel = (c,nm) => { let l=(typeof TRIP_LINKS!=="undefined"&&TRIP_LINKS[c])||[]; if(nm) l=l.filter(x=>x[0]===nm); return l.slice(0,1).map(([n,u])=>`<a class="adrec h" href="${u}" target="_blank" rel="sponsored noopener"><span class="adk">숙소 · Trip.com</span><b>${esc(n)} 숙소</b><span class="add">날짜를 고르면 여러 호텔 요금을 한 번에 비교할 수 있어요.</span><span class="adgo">Trip.com 할인가로 숙소 예약하기 ↗</span></a>`).join(""); };
const adNote = `<p class="adnote"><b>광고</b> 제휴 링크예요. 이 링크로 예약하면 Go Nihon Trip이 수수료를 받을 수 있고, 가격은 같아요.</p>`;
function adMonth(M){ if(!adOn()) return ""; const m=AD_MONTH[M]; if(!m) return "";
  return `<div class="brec"><dt>${M}월 추천 투어·숙소</dt><dd><div class="adrecs">${m[0].map(adCard).join("")}${adHotel(m[1])}</div>${adNote}</dd></div>`; }
function itinAds(c){ if(!adOn()) return ""; const k=Object.keys(AD_ITIN).find(p=>c.key===p||c.key.startsWith(p+"-"))||c.city, ts=AD_ITIN[k]||[];
  const ky = c.key.startsWith("kyoto");
  const h = /^(hakodate|takayama|ishigaki|miyako)/.test(c.key) ? "" : adHotel(ky?"osaka":c.city, ky?"교토":""); if(!ts.length&&!h) return "";
  return `<div class="gblk adblk"><h4><span class="gbi">${gsvg("list")}</span>이 일정에 필요한 투어·입장권</h4><div class="adrecs">${ts.map(adCard).join("")}${h}</div>${adNote}</div>`; }
/*ADBANNER_END*/''' % (json.dumps(T_KO, ensure_ascii=False), json.dumps({m: v for m, v in MONTH.items()}), json.dumps(ITIN), AFF)

CSS = ('/*ADCSS*/.brec{grid-column:1/-1}.adrecs{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:10px;margin-top:6px}'
       '.adrec{display:flex;flex-direction:column;gap:3px;padding:12px 14px;border:1px solid var(--line,#E3E6EC);border-radius:10px;background:var(--surface,#fff);color:inherit;text-decoration:none}'
       '.adrec:hover{border-color:#287DFA}.adrec b{font-size:15px;line-height:1.4}.adk{font-size:11px;font-weight:700;color:#287DFA}.add{font-size:13px;color:var(--mute,#5A6272);line-height:1.5}'
       '.adgo{margin-top:auto;padding-top:6px;font-size:13px;font-weight:700;color:#287DFA}.adrec.h .adk,.adrec.h .adgo{color:#B5452B}'
       '.adblk{margin-bottom:16px}.adnote{margin:8px 0 0;font-size:12px;color:var(--mute,#5A6272)}.adnote b{display:inline-block;margin-right:6px;padding:0 6px;border:1px solid var(--line,#E3E6EC);border-radius:4px;font-size:11px}/*ADCSS_END*/')

R = [
 # 첫 화면 요약 칸 끝 (N월에만 즐길 수 있는 것 다음)
 ('''        <dd class="sub">이름을 누르면 자세히 볼 수 있어요</dd></div>`;
  }
  $("#wxnote")''',
  '''        <dd class="sub">이름을 누르면 자세히 볼 수 있어요</dd></div>${typeof adMonth==="function"?adMonth(M):""}`;
  }
  $("#wxnote")'''),
 # 추천 일정: 일정 팁 위
 ('''   ${c.tips.length?`<div class="gblk"><h4><span class="gbi">${gsvg("list")}</span>일정 팁</h4>''',
  '''   ${typeof itinAds==="function"?itinAds(c):""}${c.tips.length?`<div class="gblk"><h4><span class="gbi">${gsvg("list")}</span>일정 팁</h4>'''),
]
def rules(s, fn, only=None):
    for i, (a, b) in enumerate(R):
        if only is not None and i not in only: continue
        if b in s: continue
        assert s.count(a) == 1, (fn, a[:50], s.count(a)); s = s.replace(a, b)
    return s

for fn in FILES:
    s = open(fn, encoding='utf-8').read()
    s = rules(s, fn)
    for beg, end, new, anchor in (('/*ADBANNER_BEGIN*/', '/*ADBANNER_END*/', BLOCK, '/*VISITNOTE_BEGIN*/'), ('/*ADCSS*/', '/*ADCSS_END*/', CSS, '</style>')):
        if beg in s:
            i = s.index(beg); j = s.index(end) + len(end); s = s[:i] + new + s[j:]
        else:
            i = s.index(anchor); s = s[:i] + new + '\n' + s[i:]
    open(fn, 'w', encoding='utf-8').write(s); print('ok', fn)
v = open(VIEW, encoding='utf-8').read(); open(VIEW, 'w', encoding='utf-8').write(rules(v, VIEW, only={1})); print('ok view')

rows = [("투어·입장권", "Tours & tickets"), ("숙소 · Trip.com", "Stay · Trip.com"), ("Trip.com 할인가로 숙소 예약하기 ↗", "Book hotels at a discount on Trip.com ↗"), ("날짜를 고르면 여러 호텔 요금을 한 번에 비교할 수 있어요.", "Pick your dates to compare prices across many hotels."), ("Trip.com 할인가로 구매하기 →", "Buy at a discount on Trip.com →"),
        ("이 일정에 필요한 투어·입장권", "Tours & tickets for this itinerary"),
        ("제휴 링크예요. 이 링크로 예약하면 Go Nihon Trip이 수수료를 받을 수 있고, 가격은 같아요.", "These are affiliate links. If you book through them, Go Nihon Trip may earn a commission at no extra cost to you.")]
rows += [(v[1], v[3]) for v in T.values()] + [(v[2], v[4]) for v in T.values()]
rows += [(f"{m}월 추천 투어·숙소", f"Top tours & stays for {NUM_EN[m-1]}") for m in range(1, 13)]
for c, en in (("도쿄", "Tokyo"), ("오사카", "Osaka"), ("교토", "Kyoto"), ("나고야", "Nagoya"), ("삿포로", "Sapporo"), ("후쿠오카", "Fukuoka")):
    rows.append((f"{c} 숙소", f"{en} hotels"))
seen = set(); out = []
for ko, en in rows:
    if ko in seen: continue
    seen.add(ko); out.append('\t'.join([ko, en, en, en, en]) + '\n')
open(f'{W}/i18n_work/tr_66.tsv', 'w', encoding='utf-8').write(''.join(out)); print('tr rows', len(out))
