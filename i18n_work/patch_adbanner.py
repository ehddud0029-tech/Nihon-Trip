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
AFF = 'Allianceid=11318805&SID=338752058&trip_sub1=gonihontrip'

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
 "bieiwinter": ("Biei Christmas tree tour", "비에이 겨울 당일 투어", "크리스마스트리 나무·흰수염 폭포·청의 호수 조명", "Biei winter day tour", "Christmas Tree, Shirahige Falls and the lit-up Blue Pond"),
 "shikotsu": ("Shikotsu Ice Festival", "시코쓰호 얼음 축제 당일 투어", "노보리베쓰 지옥계곡·도야호를 함께 도는 코스가 많아요", "Lake Shikotsu Ice Festival day tour", "Many include Noboribetsu's Hell Valley and Lake Toya"),
 "sapporoski": ("Sapporo ski day tour", "삿포로 스키 당일 투어", "삿포로 국제 스키장 등, 강습·온천을 묶은 상품도 있어요", "Sapporo ski day tour", "Sapporo Kokusai and more; some add lessons or an onsen"),
 "otaru": ("Otaru tour", "오타루 투어", "운하와 유리 공방 거리", "Otaru tour", "The canal and glass-workshop streets"),
 "shirakawago": ("Shirakawa-go tour", "시라카와고 투어", "갓쇼즈쿠리 마을 당일 투어", "Shirakawa-go tour", "Day tour to the gassho-zukuri village"),
 "churaumi": ("Okinawa Churaumi Aquarium", "추라우미 수족관 입장권", "고래상어가 있는 오키나와 대표 수족관", "Okinawa Churaumi Aquarium tickets", "Okinawa's famous aquarium with whale sharks"),
 "snorkel": ("Okinawa snorkeling", "오키나와 스노클링", "푸른 동굴 등 바다 체험", "Okinawa snorkeling", "Blue Cave and other sea trips"),
 "yufuin": ("Yufuin Beppu tour", "유후인·벳푸 버스 투어", "후쿠오카 출발 온천 마을 투어", "Yufuin & Beppu bus tour", "Hot-spring towns tour from Fukuoka"),
 "miyajima": ("Miyajima tour", "미야지마 투어", "이쓰쿠시마 신사와 히로시마", "Miyajima tour", "Itsukushima Shrine and Hiroshima"),
 "naoshima": ("Naoshima", "나오시마 투어·입장권", "예술의 섬 나오시마", "Naoshima tours & tickets", "The art island of Naoshima"),
 "nagoya": ("Nagoya", "나고야 투어·입장권", "나고야성과 근교 명소", "Nagoya tours & tickets", "Nagoya Castle and nearby sights"),
 "matsuyama": ("Matsuyama", "마쓰야마 투어·입장권", "도고온천과 마쓰야마성", "Matsuyama tours & tickets", "Dogo Onsen and Matsuyama Castle"),
 # 할인 예약 페이지 추가 상품 (2026-12-05, Trip.com 검색에서 상품이 나오는지 확인)
 "skytree": ("Tokyo Skytree", "도쿄 스카이트리 전망대", "350m·450m 전망대 입장권", "Tokyo Skytree observation decks", "Tickets for the 350 m and 450 m decks"),
 "harrypotter": ("Warner Bros Studio Tour Tokyo", "워너 브라더스 스튜디오 투어 도쿄 – 해리 포터", "날짜·시간 지정 입장권", "Warner Bros. Studio Tour Tokyo – Harry Potter", "Date- and time-specific tickets"),
 "sanrio": ("Sanrio Puroland", "산리오 퓨로랜드", "헬로키티와 산리오 캐릭터 실내 테마파크", "Sanrio Puroland", "Indoor theme park of Hello Kitty and Sanrio characters"),
 "subway": ("Tokyo Subway Ticket", "도쿄 지하철 24·48·72시간권", "도쿄메트로·도에이 지하철 무제한", "Tokyo Subway Ticket (24/48/72 h)", "Unlimited Tokyo Metro and Toei subway rides"),
 "skyliner": ("Keisei Skyliner", "게이세이 스카이라이너", "나리타 공항 ↔ 우에노·닛포리 특급", "Keisei Skyliner", "Express between Narita Airport and Ueno/Nippori"),
 "nikko": ("Nikko day tour", "닛코 당일 투어", "도쿄 출발, 도쇼구·주젠지호·게곤 폭포", "Nikko day tour", "From Tokyo: Toshogu, Lake Chuzenji and Kegon Falls"),
 "kamakura": ("Kamakura day tour", "가마쿠라·에노시마 당일 투어", "도쿄 출발, 대불과 에노덴 해안선", "Kamakura & Enoshima day tour", "From Tokyo: the Great Buddha and the Enoden coast line"),
 "kaiyukan": ("Osaka Kaiyukan Aquarium", "가이유칸 수족관 입장권", "고래상어가 있는 오사카 대형 수족관", "Osaka Kaiyukan Aquarium tickets", "Osaka's big aquarium with whale sharks"),
 "harukas": ("Abeno Harukas 300", "아베노 하루카스 300 전망대", "300m 높이에서 보는 오사카 야경", "Abeno Harukas 300 observatory", "Osaka night views from 300 m up"),
 "umedasky": ("Umeda Sky Building", "우메다 스카이 빌딩 공중정원", "우메다 야경 전망대", "Umeda Sky Building Floating Garden", "Night-view observatory in Umeda"),
 "jrkansai": ("JR Kansai Area Pass", "JR 간사이 패스", "교토·나라·고베·간사이 공항 JR 무제한", "JR Kansai Area Pass", "Unlimited JR rides to Kyoto, Nara, Kobe and Kansai Airport"),
 "rapit": ("Nankai Rapi:t", "난카이 라피트 티켓", "간사이 공항 ↔ 난바 특급", "Nankai Rapi:t ticket", "Express between Kansai Airport and Namba"),
 "arashiyama": ("Arashiyama day tour", "교토 아라시야마 당일 투어", "대나무 숲·도게쓰교와 교토 명소", "Kyoto Arashiyama day tour", "Bamboo grove, Togetsukyo Bridge and more of Kyoto"),
 "huistenbosch": ("Huis Ten Bosch", "하우스텐보스 입장권·투어", "나가사키 네덜란드풍 테마파크", "Huis Ten Bosch tickets & tours", "Dutch-style theme park in Nagasaki"),
 "fukuokatower": ("Fukuoka Tower", "후쿠오카 타워 전망대", "모모치 해변 옆 야경 명소", "Fukuoka Tower observatory", "Night-view spot by Momochi Beach"),
 "aso": ("Aso Kumamoto day tour", "아소·다카치호 당일 투어", "후쿠오카 출발, 화산과 협곡", "Aso & Takachiho day tour", "From Fukuoka: the volcano and the gorge"),
 "asahiyama": ("Asahiyama Zoo", "아사히야마 동물원", "겨울 펭귄 산책으로 유명한 동물원", "Asahiyama Zoo", "Famous for its winter penguin walk"),
 "noboribetsu": ("Noboribetsu day tour", "노보리베쓰·도야호 당일 투어", "삿포로 출발, 지옥계곡과 호수", "Noboribetsu & Lake Toya day tour", "From Sapporo: Hell Valley and the lake"),
 "okinawaworld": ("Okinawa World", "오키나와 월드 입장권", "종유동 굴과 전통 공예 마을", "Okinawa World tickets", "Limestone cave and a traditional crafts village"),
 "whale": ("Okinawa whale watching", "오키나와 고래 관찰 투어", "겨울철 게라마 바다 혹등고래", "Okinawa whale watching", "Humpback whales off Kerama in winter"),
 "kouri": ("Kouri Island day tour", "오키나와 북부 당일 투어", "고우리섬·만좌모·추라우미 수족관", "Northern Okinawa day tour", "Kouri Island, Cape Manzamo and Churaumi Aquarium"),
 "ghibli": ("Ghibli Park", "지브리 파크 투어", "나고야 출발, 입장권이 포함된 당일 투어", "Ghibli Park tours", "Day tours from Nagoya with park tickets"),
 "legoland": ("LEGOLAND Japan", "레고랜드 재팬 입장권", "나고야 항구의 레고 테마파크", "LEGOLAND Japan tickets", "LEGO theme park at Nagoya port"),
}
# 달별 추천: (투어 3개, 숙소 도시 키)
MONTH = {
 1: (["bieiwinter", "sapporoski", "shirakawago"], "hokkaido"), 2: (["shikotsu", "bieiwinter", "otaru"], "hokkaido"),
 3: (["fuji", "usj", "kimono"], "osaka"), 4: (["kimono", "fuji", "disney"], "osaka"),
 5: (["hakone", "kyotonara", "teamlab"], "tokyo"), 6: (["teamlab", "shibuyasky", "churaumi"], "tokyo"),
 7: (["biei", "churaumi", "usj"], "hokkaido"), 8: (["snorkel", "churaumi", "disney"], "osaka"),
 9: (["usj", "kyotonara", "hakone"], "osaka"), 10: (["fuji", "shirakawago", "disney"], "tokyo"),
 11: (["kimono", "kyotonara", "hakone"], "osaka"), 12: (["disney", "bieiwinter", "usj"], "tokyo"),
}
# 추천 일정: 일정 key(앞부분) 또는 도시 → 투어 목록
ITIN = {
 "hakone": ["hakone", "fuji"], "tokyo-fuji": ["fuji", "hakone", "disney"], "fuji-day": ["fuji", "hakone"],
 "tokyo-sakura": ["skytree", "shibuyasky", "fuji"], "osaka-kyoto-sakura": ["kimono", "umedasky", "amazing"], "fukuoka-sakura": ["fukuokatower"],
 "kyoto": ["kimono", "kyotonara"], "nara": ["kyotonara", "amazing"], "kobe": ["amazing", "usj"],
 "takamatsu": ["naoshima"], "matsuyama": ["matsuyama"], "takayama": ["shirakawago", "nagoya"],
 "sapporo-winter": ["bieiwinter", "sapporoski", "otaru"], "sapporo-snowfes": ["shikotsu", "otaru", "bieiwinter"],
 "furano": ["biei", "bieiwinter"], "hakodate": [], "ishigaki": ["snorkel"], "miyako": ["snorkel"], "itoshima": [],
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
const adCard = k => { const t=AD_T[k]; return t?`<a class="adrec" href="${adUrl(t[0])}" target="_blank" rel="sponsored noopener"><span class="adk">투어·입장권</span><b>${esc(t[1])}</b><span class="add">${esc(t[2])}</span><span class="adgo">Trip.com에서 최저가 보기 →</span></a>`:""; };
const adHotel = (c,nm) => { let l=(typeof TRIP_LINKS!=="undefined"&&TRIP_LINKS[c])||[]; if(nm) l=l.filter(x=>x[0]===nm); return l.slice(0,1).map(([n,u])=>`<a class="adrec h" href="${u}" target="_blank" rel="sponsored noopener"><span class="adk">숙소 · Trip.com</span><b>${esc(n)} 숙소</b><span class="add">날짜를 고르면 여러 호텔 요금을 한 번에 비교할 수 있어요.</span><span class="adgo">Trip.com 할인가로 숙소 예약하기 ↗</span></a>`).join(""); };
const adNote = `<p class="adnote"><b>광고</b> 제휴 링크예요. 이 링크로 예약하면 Go Nihon Trip이 수수료를 받고, 가격은 같아요.</p>`;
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
        if b in s or (i == 0 and 'adMonth(M)' in s) or (i == 1 and 'itinAds(c)' in s): continue   # 뒤에 돌린 패치가 같은 줄을 고쳤으면 그대로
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

rows = [("투어·입장권", "Tours & tickets"), ("숙소 · Trip.com", "Stay · Trip.com"), ("Trip.com 할인가로 숙소 예약하기 ↗", "Book hotels at a discount on Trip.com ↗"), ("날짜를 고르면 여러 호텔 요금을 한 번에 비교할 수 있어요.", "Pick your dates to compare prices across many hotels."), ("Trip.com에서 최저가 보기 →", "See lowest prices on Trip.com →"),
        ("이 일정에 필요한 투어·입장권", "Tours & tickets for this itinerary"),
        ("제휴 링크예요. 이 링크로 예약하면 Go Nihon Trip이 수수료를 받고, 가격은 같아요.", "These are affiliate links. If you book through them, Go Nihon Trip may earn a commission at no extra cost to you.")]
rows += [(v[1], v[3]) for v in T.values()] + [(v[2], v[4]) for v in T.values()]
rows += [(f"{m}월 추천 투어·숙소", f"Top tours & stays for {NUM_EN[m-1]}") for m in range(1, 13)]
for c, en in (("도쿄", "Tokyo"), ("오사카", "Osaka"), ("교토", "Kyoto"), ("나고야", "Nagoya"), ("삿포로", "Sapporo"), ("후쿠오카", "Fukuoka")):
    rows.append((f"{c} 숙소", f"{en} hotels"))
seen = set(); out = []
for ko, en in rows:
    if ko in seen: continue
    seen.add(ko); out.append('\t'.join([ko, en, en, en, en]) + '\n')
open(f'{W}/i18n_work/tr_66.tsv', 'w', encoding='utf-8').write(''.join(out)); print('tr rows', len(out))
