# 장소 페이지 '방문자들이 자주 하는 말' 칸 (2026-12-26). 여러 방문자 글에서 반복되는 내용만 새 문장으로 요약해요.
# 규칙: 직접 다녀온 글 4~5편 이상을 읽고 2편 이상에서 겹치는 내용만. 문장·개인 경험담을 옮기거나 바꿔 쓰지 않음. 별점·리뷰 수 저장 안 함.
#       구글 지도·트립어드바이저 리뷰, 이용 조건이 막는 곳(영리 이용 금지 등), 투어·상품 판매 글은 출처로 쓰지 않음.
# 운영자 글('직접 다녀온 이야기', visit_notes.py)과는 다른 칸이에요.
# 장소 id → good·bad·tip(각 문장 목록, 괄호 주석 = 근거 출처 번호)·src(이름, 주소)
CHECKED = "2026년 12월"
REVIEWS = {
"kiyomizu": dict(
  good=["본당 무대에서 바라보는 교토 시내와 숲 풍경",            # 2 3 4
        "산넨자카·니넨자카의 옛 거리를 구경하며 올라가는 길"],     # 1 3 4
  bad=["낮과 단풍철에는 사람이 아주 많음",                        # 1 2 3 4
       "역이나 정류장에서 오르막을 걸어야 하고 계단도 있음",         # 1 3 4
       "절로 가는 버스가 붐빔"],                                 # 1 3 5
  tip=["아침 8시 전에 도착하면 훨씬 여유로워요. 다만 단풍철에는 이른 아침에도 붐볐다는 글이 있어요."],  # 1 2 3 5, 단서 4
  src=[("The Manduls", "https://themanduls.com/kiyomizu-dera-temple-kyoto/"),
       ("enscribes", "https://enscribes.pages.dev/blog/japan-retrospective/day-3"),
       ("Travel Caffeine", "https://www.travelcaffeine.com/?p=1103"),
       ("Roving Sun", "https://www.rovingsun.com/?p=12651"),
       ("SoraNews24", "https://soranews24.com/2025/09/04/is-kyoto-really-as-crowded-with-foreign-tourists-as-they-say/")]),
"fushimi": dict(
  good=["위로 올라갈수록 사람이 줄어 도리이 길을 한적하게 걸을 수 있음",  # 1 2 3 4 5
        "산 중턱에서 내려다보는 교토 시내 전망"],                       # 1 3 5
  bad=["입구 쪽 도리이 길은 사람이 몰려 사진 찍기 어려움",               # 1 2 4 5
       "정상까지 계단이 계속 이어져 힘듦",                             # 1 2 3 4 5
       "정상 풍경은 평가가 갈림 (전망이 좋았다는 글도, 나무에 가려 안 보였다는 글도 있음)"],  # 2 / 5
  tip=["해 뜰 무렵이나 이른 아침에 가고, 편한 신발을 신으세요.",          # 2 3 / 1 2
       "내려올 때 올라온 길과 다른 길을 고르라는 글도 있어요."],           # 1 4
  src=[("Wowiwalkers", "https://wowiwalkers.com/hiking-fushimi-inari-kyoto/"),
       ("Girl on a Zebra", "https://girlonazebra.com/fushimi-inari-taisha-shrine-is-it-worth-it/"),
       ("Hokkaido Kudasai", "https://hokkaidokudasai.blogspot.com/2022/12/kyoto-fushimi-inari-shrine.html"),
       ("CIEE", "https://www.ciee.org/go-abroad/college-study-abroad/blog/quiet-weekend-day-fushimi-inari"),
       ("The Spectator", "https://www.spectatornews.com/arts-life/2024/11/across-the-pond-fushimi-inari-taisha/")]),
"sensoji": dict(
  good=["밤에는 사람이 적고 조명이 켜진 절 분위기가 좋음",               # 1 2 3 5
        "나카미세 거리에서 간식과 기념품을 구경하는 재미"],              # 2 4 5
  bad=["낮에는 나카미세부터 본당까지 붐빔",                            # 1 4 5
       "밤에는 나카미세 가게가 대부분 문을 닫음"],                      # 1 2 3
  tip=["사람을 피하려면 아침 일찍 가는 게 좋아요.",                     # 4 5
       "쇼핑은 낮에, 야경은 밤에 보도록 두 번 들르는 방법도 있어요."],     # 1 2
  src=[("SoraNews24", "https://soranews24.com/2023/12/30/why-sensoji-temple-in-asakusa-is-better-at-night/"),
       ("Thursday's Child", "https://ninadeljueves.blogspot.com/2017/07/senso-ji-night-and-day.html"),
       ("산타쓰", "https://san-tatsu.jp/articles/489353/"),
       ("Pikturenama", "https://pikturenama.com/things-to-do-in-asakusa-tokyo-travel-diary/"),
       ("The Manduls", "https://themanduls.com/asakusa/")]),
"osakajo": dict(
  good=["층마다 오사카성의 역사를 보여 주는 전시",                       # 1 2 4 5
        "해자와 돌담, 성 밖 공원은 무료로 둘러볼 수 있음"],               # 1 5
  bad=["안은 현대식 박물관이라 옛 성 내부를 기대하면 아쉬움",             # 1 3 4 5
       "입장과 엘리베이터 줄이 길고 안에서도 붐빔",                      # 1 2 3 5
       "사진을 찍을 수 없는 층이 있음"],                               # 1 2 4
  tip=["문 여는 시간에 맞춰 가면 덜 붐벼요.",                           # 1 5
       "입장권을 온라인으로 미리 사 두면 표 사는 시간을 줄일 수 있어요."],  # 1 4
  src=[("Passaporte no Bolso", "https://passaportenobolso.com/en/osaka-castle/"),
       ("Brad the Traveller", "https://bradthetraveller.blogspot.com/2025/06/japan-tour-2025-day-3-osaka-castle-and.html"),
       ("TravelBlog", "https://www.travelblog.org/Asia/Japan/Osaka/Osaka/blog-1085332.html"),
       ("아메바 블로그", "https://ameblo.jp/moebiuszero/entry-12945196167.html"),
       ("Osakaa", "https://osakaa.net/osaka-city/osaka-castle-area/osaka-castle-worth-visit-reality-check/")]),
# --- 2026-12-26 도쿄·오사카 10곳 추가 (사용자 요청) ---
"meiji": dict(
  good=["도심 한가운데서 조용한 숲길을 걷는 느낌",                      # 2 3 4 5
        "운이 좋으면 전통 혼례 행렬을 볼 수 있음"],                     # 1 2 3 4 5
  bad=["입구에서 본전까지 10분쯤 걸어야 함",                          # 3 5
       "때에 따라 관광객이나 단체 버스 손님으로 북적임"],               # 2 5
  tip=["본전에 가기 전에 손을 씻고, 길과 도리이의 한가운데는 비켜서 걸으세요."],  # 2 4 5 / 2 5
  src=[("DangerMouse", "https://dangermouse.net/travel/japan2025/day02.html"),
       ("2 Aussie Travellers", "https://www.2aussietravellers.com/a-visit-to-meiji-shrine-in-tokyo/"),
       ("Duck Soup", "https://ducksoupeasytravel.blogspot.com/2021/12/meiji-shrine-meiji-jingu-tokyo-japan.html"),
       ("Scrumpdillyicious", "https://scrumpdillyicious.blogspot.com/2018/09/meiji-jingu-shinto-shrine-jewel-in.html"),
       ("USC Dornsife", "https://dornsife-blogs.usc.edu/gea-japan/?p=446")]),
"skytree": dict(
  good=["아주 높은 곳에서 도쿄를 내려다보는 전망"],                     # 1 2 4 5
  bad=["표 사는 줄이 길거나 전망대 안이 붐빌 때가 있음",                 # 1 3 5
       "요금에 비해 아쉬웠다는 글이 있음",                            # 1 3
       "흐리거나 공기가 뿌연 날에는 멀리까지 보이지 않음"],              # 1 4
  tip=["해가 지기 전에 올라가면 낮 풍경과 야경을 함께 볼 수 있어요.",      # 2 4
       "표는 미리 사는 게 편하고, 가는 날의 날씨를 먼저 확인하세요."],     # 2 3 4 / 2 4
  src=[("Zooming Japan", "https://zoomingjapan.com/travel/tokyo-skytree-worth-it/"),
       ("Girl Eat World", "https://girleatworld.net/tokyo-skytree-visit/"),
       ("eTramping", "https://etramping.com/tokyo-skytree-tower-is-it-worth-it/"),
       ("Travel Caffeine", "https://www.travelcaffeine.com/?p=2369"),
       ("SoraNews24", "https://soranews24.com/2020/10/01/our-reporter-takes-a-sightseeing-trip-up-tokyo-skytree-admits-he-only-has-one-regret/amp/")]),
"s_shibuyasky": dict(
  good=["사방으로 펼쳐지는 도쿄 전망",                                # 2 4 5
        "바람이 불거나 추울 때 쉬어 갈 수 있는 실내 전망층"],            # 1 2 4
  bad=["해 질 무렵 표는 금방 매진되고 옥상도 붐빔",                     # 1 2 3
       "인기 사진 자리는 줄을 서야 함",                              # 1 2 3 4
       "옥상에 올라가기 전에 가방과 소지품을 사물함에 넣어야 함"],        # 1 2 3 4
  tip=["노을을 보려면 해 지기 1시간 이상 전 시간으로 예약하세요.",         # 1 3
       "옥상은 춥거나 바람이 셀 수 있으니 겉옷을 챙기세요."],            # 1 2
  src=[("Girl Eat World", "https://girleatworld.net/shibuya-sky-visiting/"),
       ("Third Eye Traveller", "https://thirdeyetraveller.com/shibuya-sky-review-tokyo-viewpoint-worth-it/"),
       ("Travel Caffeine", "https://www.travelcaffeine.com/?p=8472"),
       ("타비이로", "https://en.tabiiro.travel/activities/taiken/the-roof-shibuya-sky"),
       ("Medium", "https://medium.com/@treveleta/title-exploring-shibuya-sky-in-tokyo-breathtaking-views-and-unforgettable-memories-82247bd6f50d")]),
"gyoen": dict(
  good=["도심 속에서 여유롭게 쉴 수 있는 넓은 공원",                    # 1 2 4
        "일본식과 서양식 정원을 한곳에서 볼 수 있음",                   # 1 5
        "벚꽃·철쭉·단풍 등 계절마다 다른 풍경"],                       # 1 2 3 4 5
  bad=["벚꽃철에는 신주쿠문에 줄이 길 때가 있음",                       # 2 (4: 줄 대비 시설)
       "2025년 벚꽃철에는 주말 낮에 온라인 예약이 필요했음"],            # 4
  tip=["붐비는 날에는 신주쿠문 대신 오키도문이나 센다가야문으로 들어가세요.", # 2 4
       "넓어서 두 시간 이상 잡는 게 좋아요."],                        # 1 2
  src=[("TravelBlog", "https://www.travelblog.org/Asia/Japan/Tokyo/Shinjuku/blog-1036070.html"),
       ("Elin Chow", "https://elinchow.blogspot.com/2019/06/japan-2019-tokyo-shinjuku-gyoen.html"),
       ("Medium", "https://medium.com/travel-japan/cherry-blossoms-in-tokyo-an-afternoon-in-shinjuku-gyoen-b4f10b3b773d"),
       ("SoraNews24", "https://soranews24.com/2025/03/29/tokyo-sakura-report-why-shinjuku-gyoen-beats-ueno-park-for-hanami-cherry-blossom-viewing/amp"),
       ("yotsub4", "https://yotsub4.blogspot.com/2017/01/momiji-gari-17-shinjuku-gyoen.html")]),
"s_teamlab": dict(
  good=["맨발로 물속을 걷는 등 몸으로 즐기는 체험",                     # 1 2 3 4
        "아이와 어른이 함께 즐길 수 있음"],                          # 2 4 5
  bad=["사람이 많아 작품 앞이 붐빔",                                 # 1 2 3 4 5
       "시간을 예약하고 가도 기다리는 구간이 있음"],                   # 3 4
  tip=["평일이나 문 여는 첫 시간대가 덜 붐벼요.",                       # 1 2 5
       "걷어 올리기 쉬운 바지나 반바지를 입고, 여벌 양말이나 옷을 챙기세요."],  # 1 3 5 / 3 5
  src=[("Never Ending Voyage", "https://neverendingvoyage.com/teamlab-planets-review"),
       ("Travel Caffeine", "https://www.travelcaffeine.com/?p=8343"),
       ("no compass", "https://plum-trout-prld.squarespace.com/blog/teamlab-planets-review"),
       ("ahilldore", "https://ahilldore.blogspot.com/2025/05/vacation-sunday1-teamlab-planet.html"),
       ("That Mum Travel Life", "https://thatmumtravellife.com/2025/06/08/reviewing-the-epic-new-athletics-forest-expansion-at-teamlabs-planets-tokyo/")]),
"dotonbori": dict(
  good=["네온 간판과 운하가 어우러진 화려한 밤거리",                     # 1 2 3 4 5
        "타코야키 같은 길거리 음식을 먹으며 걷는 재미"],                 # 1 2 3 5
  bad=["사람이 많아 걷기 힘들 때가 있음",                              # 1 2 3 5
       "인기 가게와 관람차는 줄이 긺",                                # 1 2 4 5
       "값에 비해 실망스러운 음식도 있음"],                            # 1 2
  tip=["간판 불빛을 보려면 해 질 무렵부터 저녁에 가세요."],               # 1 4 5
  src=[("The Manduls", "https://themanduls.com/dotonbori/"),
       ("Bobbie Schmobbie", "https://bobbieschmobbie.blogspot.com/2016/08/dotonbori-overture-to-osaka.html"),
       ("The Poor Traveler", "https://thepoortraveler.net/2013/07/dotonbori-food-nightlife-osaka-japan/amp"),
       ("Travels with Rarecat", "https://travelswithrarecat.blogspot.com/2025/12/japan-in-autumn-osaka.html"),
       ("Museum of Wander", "https://museumofwander.com/?p=19662")]),
"umeda": dict(
  good=["유리창 없이 바깥에서 사방을 둘러보는 전망",                     # 1 3 4
        "불이 켜진 오사카 야경",                                    # 1 2 3
        "공중에 놓인 투명한 터널형 에스컬레이터"],                      # 2 3 4
  bad=["옥상은 바람이 불고 추울 수 있음",                              # 3 4
       "흐린 날에는 전망이 아쉬움"],                                 # 3 4
  tip=["해가 지기 전에 올라가 야경까지 보는 게 좋아요."],     # 1 4
  src=[("2 Aussie Travellers", "https://www.2aussietravellers.com/umeda-sky-building"),
       ("Travelens", "https://travelens.github.io/japan-2018/08-osaka-night"),
       ("Wanderlex", "https://wanderlex.com/travel/umeda-sky-building"),
       ("Osaka Metro NiNE", "https://metronine.osaka/en/article_tour/sightseeing-umeda-sky-building/")]),
"shinsekai": dict(
  good=["옛 분위기와 화려한 간판이 섞인 거리",                          # 2 4 5
        "구시카쓰 같은 꼬치 요리를 맛보는 재미"],                       # 3 4
  bad=["주말 쓰텐카쿠 전망대와 인기 구시카쓰 가게는 줄을 서야 함",          # 2 3
       "밤 분위기는 평가가 갈림 (밤에 더 멋지다는 글도, 문 닫은 가게가 많아 불안했다는 글도 있음)"],  # 4 / 3
  tip=["구시카쓰를 함께 쓰는 소스에 찍을 때는 한 번만 찍으세요."],         # 2 3
  src=[("JOC Japan Travel", "https://www.jocjapantravel.com/kansai-osaka-tsutenkaku-tower/"),
       ("Adam and Linds", "https://adamandlinds.com/blog/tennoji-shinsekai-osaka.md"),
       ("Evacomics", "https://evacomics.blogspot.com/2015/11/osaka-trip-shinsekai.html"),
       ("Museum of Wander", "https://museumofwander.com/?p=19662"),
       ("Travels with Rarecat", "https://travelswithrarecat.blogspot.com/2025/12/japan-in-autumn-osaka.html")]),
"s_universal": dict(
  good=["게임 속에 들어온 듯한 슈퍼 닌텐도 월드",                       # 1 3 5
        "더 플라잉 다이너소어 같은 짜릿한 놀이기구"],                   # 1 4 5
  bad=["사람이 많고 인기 놀이기구는 오래 기다림",                       # 1 2 3 4
       "익스프레스 패스가 비쌈",                                    # 2 3 4
       "여름부터 초가을까지는 더위도 힘듦"],                          # 1 2 3
  tip=["익스프레스 패스를 살 거라면 일찍 매진되니 미리 사세요.",           # 2 4
       "닌텐도 월드 입장 방법은 공식 앱에서 그날 확인하세요."],           # 2 3 4
  src=[("reisewarnung", "https://reisewarnung.blogspot.com/2025/10/japan-2025-part-5.html"),
       ("Trip by Trip", "https://tripbytrip.org/2026/07/02/kansai-one-day-at-universal-studios-japan-in-osaka/"),
       ("David William Rosales", "https://davidwilliamrosales.com/2026/08/27/universal-studios-japan-guide/"),
       ("Lisa J King", "https://lisajking.blogspot.com/2025/04/universal-studios-japan.html"),
       ("Parkz", "https://www.parkz.com.au/forums/topic/36059-japan-trip-report-september-october-2025")]),
"s_kaiyukan": dict(
  good=["큰 수조에서 헤엄치는 고래상어",                               # 1 2 3 4 5
        "수달·해파리 등 다른 볼거리도 다양함"],                        # 2 4
  bad=["주말과 공휴일에는 많이 붐빔",                                 # 1 3
       "당일 표는 줄이 길거나 원하는 시간이 매진될 수 있음",              # 4 5
       "큰 상어를 실내 수조에 두는 점이 마음에 걸렸다는 글도 있음"],       # 1 5
  tip=["입장 시간을 골라 온라인으로 미리 예매하세요.",                    # 4 5
       "다 보는 데 2~3시간쯤 잡으세요."],                             # 1 3
  src=[("Travel Caffeine", "https://www.travelcaffeine.com/osaka-aquarium-kaiyukan-review-info-tips/"),
       ("Rollins College", "https://blogs.rollins.edu/letters/?p=4320"),
       ("Animal Scene", "https://animalscene.mb.com.ph/the-osaka-aquarium-kaiyukan/"),
       ("Hawaii Mom Blog", "https://www.hawaiimomblog.com/2026/04/visit-japan-osaka-aquarium-kaiyukan.html?m=0"),
       ("Laura Brain", "https://laurabrain.squarespace.com/travel-journal/tag/Osaka")]),
}
