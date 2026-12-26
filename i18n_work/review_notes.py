# 장소 페이지 '방문자들이 자주 하는 말' 칸 (2026-12-26). 여러 방문자 글에서 반복되는 내용만 새 문장으로 요약해요.
# 규칙: 직접 다녀온 글 5편 이상을 읽고 2편 이상에서 겹치는 내용만. 문장·개인 경험담을 옮기거나 바꿔 쓰지 않음. 별점·리뷰 수 저장 안 함.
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
}
