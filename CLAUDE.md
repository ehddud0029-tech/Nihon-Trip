# Go Nihon Trip 작업 안내

일본 여행 정보 사이트 (한국어·영어·일본어·중국어 간체/번체·태국어·스페인어·프랑스어). 배포 주소: https://gonihontrip.com/ (GitHub Pages 사용자 도메인, `sitegen/gen.py`의 ORIGIN·DOMAIN·BASE와 CNAME 파일로 연결)

## 브랜치
- `main`: GitHub Pages로 배포되는 완성된 사이트 (생성 결과물만 있음, 직접 고치지 않음)
- `source`: 원본과 작업 도구 전부 (이 브랜치를 고쳐요)

## 폴더 (작업 공간 /home/claude 기준)
- `tabishiori.html` — 사이트 원본 한 파일 (HTML·CSS·JS). 화면·데이터 대부분이 여기 있어요.
- `site/` — areas.js(지역 목록), geo.js(지도 좌표), autoreserve.js(맛집 순위), google_picks.js, i18n/(언어별 사전, 생성물), README.md
- `sitegen/gen.py` — tabishiori.html을 언어×지역×주제 정적 페이지로 미리 그려 `sitegen/dist`에 만듦 (Playwright 필요)
- `sitegen/*_data.js, *_view.js` — 여행 준비(guide)·추천 일정(itin)·입장료(spot_info) 데이터와 화면 코드 원본
- `i18n_work/` — 번역 원본(`tr_*.tsv`: 한국어/영어/일본어/스페인어/프랑스어 5칸), `build.py emit`(사전 생성), `verify2.py`(번역 누락 검사), 지역 데이터(`region_*.py`)와 주입 스크립트(`region_inject.py`)

## 주의
- `region_inject.py`는 `i18n_work/backup/tabishiori.pre.html`(새 지역 넣기 전 원본)에서 tabishiori.html을 **다시 만들어요**. tabishiori.html을 직접 고친 뒤 이 스크립트를 돌리면 고친 내용이 사라지니, 같은 수정을 backup의 pre 파일에도 적용하세요 (예: `i18n_work/patch_cityarrows.py`처럼 두 파일에 같은 패치).
- 화면 문구는 한국어로 쓰고, 번역은 DOM 텍스트 일치 방식이에요. 새 문구를 넣으면 `tr_*.tsv`에 5개 언어 줄을 추가하고 `python3 i18n_work/build.py emit /home/claude/site/i18n` → `cp site/i18n/*.js /home/claude/i18n/`.
- 번역 누락 확인: `python3 i18n_work/verify2.py en` (ja/es/fr/zh/tw도) → `i18n_work/left_*.json` 이 비어 있어야 해요.
- 제3자 글을 그대로 옮기지 않고, 별점·리뷰 수는 저장하지 않아요. API 키는 넣지 않아요.

## 중국어 (간체 zh · 번체 tw)
- 주소는 `/zh/`(간체)·`/tw/`(번체), html lang과 hreflang은 `zh-Hans`·`zh-Hant`.
- 간체 번역은 `i18n_work/zh_*.tsv`(한국어 \t 간체)와 `zhtpl.tsv`(문장 틀). 번체는 `build.py`가 `s2tw.py`(OpenCC 사전, `i18n_work/opencc/`)로 자동 변환해요. 번체만 고칠 땐 `tw_fix.tsv`(한국어 \t 번체)를 만들면 덮어써요.
- 가게 이름(arnames)은 중국어에서도 일본어 원래 이름을 써요.
- 새 문구를 넣을 땐 `tr_*.tsv` 5칸에 더해 `zh_*.tsv`에도 한 줄 추가하세요. 빠진 문구는 `python3 i18n_work/zh_inventory.py`로 `zh_src/`에 모아 볼 수 있어요.
- 다국어 객체(입장료 안내 등)는 중국어일 때 사전에서 한국어 문장으로 찾아요(`t()` 함수).
- 화면 코드의 중국어 처리는 `i18n_work/patch_zh.py` (html과 backup pre 파일에 같이 적용).

## 태국어 (th)
- 주소 `/th/`, html lang `th`, og:locale `th_TH`. 번역은 `i18n_work/th_*.tsv`(한국어 \t 태국어)와 `thtpl.tsv`(문장 틀). 가게·장소 이름 기본값은 영어(names_en·arnames), th_*.tsv가 덮어써요.
- 새 문구를 넣을 땐 `tr_*.tsv`·`zh_*.tsv`에 더해 `th_*.tsv`에도 한 줄 추가. 빠진 문구는 `python3 i18n_work/th_inventory.py 300` → `th_src/`에 모아 번역 → `th_out/NN.txt`(번호 \t 태국어) → `python3 i18n_work/th_merge.py`.
- 화면 코드의 태국어 처리(엔 표기·날짜·메타 제목 등)는 `i18n_work/patch_th.py` (html, backup pre, sitegen 화면 코드, gen.py에 같이 적용). region_inject.py가 일정 제목(IM) 태국어도 넣어요.
- 번역은 원어민 검수 전이에요.

## 기타 설정
- Google Analytics 4 측정 ID는 `sitegen/gen.py`의 `GA_ID` (모든 생성 페이지 head에 들어감).
- 공유 미리보기 이미지: `sitegen/og/og-<언어>.png` (`python3 sitegen/og/make_og.py`로 다시 생성), gen.py가 dist로 복사하고 og:image를 넣어요.
- 사이트 소개·문의·개인정보처리방침 페이지(about/contact/privacy)는 `i18n_work/patch_info.py`로 추가했어요. 문의 메일: sdyoung0029@gmail.com. 방침 내용을 바꾸면 시행일도 바꿔 주세요.

- 장소 페이지 검색 제목·설명(`pageMeta()`): 관광지는 동네(it.area)와 입장료·운영 시간·가는 길, 쇼핑은 가는 길과 추천 쇼핑 목록을 넣어요. `i18n_work/patch_placemeta.py` (html과 backup pre 파일에 같이 적용).
- 후지산·가와구치코(도쿄 아래)와 교토 5개 지역 나누기: `i18n_work/region_fuji_kyoto.py` (region_inject.py가 읽음). 새 교토 지역(kyotoeki·arashiyama·nanzenji·uji)과 fuji는 AutoReserve 목록 대신 구글 지도 기준 추천 가게(`i18n_work/gp_add.py`, AR_SLUG 값이 `gp/…`)를 보여줘요. 가게 이름은 arnames_5.tsv, 메뉴·특징 번역은 tr_35·zh_35 (region_inject.py가 만듦).

- 월별 날씨·옷차림 페이지(`weather/`, `weather/<월>/`, `<도시>/weather/`, `<도시>/weather/<월>/`): 화면 코드와 기상청 평년값(1991~2020) 데이터는 `sitegen/weather_view.js`, 붙이는 스크립트는 `i18n_work/patch_weather.py` (html과 backup pre에 같이 적용, 다시 돌리면 블록만 교체). 옷차림·준비물 문장은 기온·강수량 규칙으로 골라요. 번역은 tr_37·zh_37·th_37, 문장 틀은 tpl.tsv 맨 앞 5줄.

- 공항에서 시내 가는 법 페이지(`airport/`, `airport/<공항>/`, `airport/<공항>/<지역>/`): 경로는 사이트의 TO_AREA를 그대로 쓰고, 공항 목록(APS)과 화면은 `sitegen/airport_view.js`, 붙이는 스크립트는 `i18n_work/patch_airport.py` (html과 backup pre에 같이 적용). 교통 화면에도 공항 링크가 붙어요. 번역은 tr_38·zh_38·th_38. 사이트 TO_AREA에 없는 다른 방법은 airport_view.js의 AP_EXTRA(번역 tr_39·zh_40·th_40), 요금은 고정값 대신 구글 지도 대중교통 길찾기 링크(APJ 공항 일본어 이름)로 보여줘요.
- 추가 추천 일정 10개는 `i18n_work/itin_more.py` (7개 언어 문구를 한곳에), `itin_emit.py`가 합쳐서 itin_data.js·tr_27과 zh_39·th_39를 만들어요. 그다음 html·pre의 `const ITIN =` 줄을 itin_data.js로 바꿔요 (region_inject.py도 같은 일을 해요).

- 모바일 하단 탭바 색(--bar)·선택 표시·날씨 탭, 모든 언어에서 가로 스크롤(칸 최소 58px, 지금 탭이 화면 안으로): `i18n_work/patch_tabbar.py` (html과 backup pre에 같이 적용).
- 모바일 글자 잘림·칸 넘침 고침(2026-12-13): 교통 요약 경로 줄바꿈, 추천 일정 장소·식당 이름 줄바꿈, 입장료 배지·사진 출처 안 자름, 술 구매 카드 가격 칸, 좁은 화면(≤400px) 머리말 여백 축소·≤350px 로고 글자 숨김. `i18n_work/patch_mobfix.py`(CSS 블록 MOBFIX, html·pre, 다시 돌리면 블록만 교체). 카드 설명 2줄 말줄임(.pdx)은 의도된 디자인이라 그대로.

- 도쿄 영상 참고 보완: 도청 전망실 시간·휴무·프로젝션 매핑, 센소지 팁(아사쿠사 문화관광센터 전망 테라스)은 `i18n_work/patch_tokyo_video.py`, 도쿄돔 시티(s_tokyodome)는 region_fuji_kyoto.py의 POPULAR. 번역 tr_40·zh_41·th_41.
- **region_inject.py를 돌린 뒤에는** `patch_th.py → patch_weather.py → patch_airport.py → patch_tabbar.py → patch_tokyo_video.py`를 차례로 다시 돌려 주세요 (region_inject가 DESC 등 일부 줄을 다시 써요. 각 패치는 여러 번 돌려도 안전해요).

- 사이트 아이콘 파일(favicon.ico·icon-*.png, 네이버 검색 결과 아이콘용)은 `sitegen/icons/` (`make_icons.py`로 다시 생성), gen.py가 dist 맨 위로 복사해요. 네이버 서치어드바이저용 RSS(`rss.xml`, 한국어 일정·날씨·공항·여행 준비·축제 달력 페이지)는 gen.py의 `write_rss()`가 만들어요.

- AI·검색 인용용: 날씨(도시·월)·공항 경로 페이지의 "자주 묻는 질문"(FAQPage 마이크로데이터)과 이동 경로(BreadcrumbList)는 weather_view.js·airport_view.js, 추천 일정 상세의 TouristTrip 마이크로데이터는 `i18n_work/patch_aio.py`. 번역 tr_41·zh_42·th_42, 문장 틀은 tpl.tsv 맨 앞. gen.py가 `llms.txt`(AI용 사이트 안내)와 IndexNow 키 파일(`<INDEXNOW_KEY>.txt`), `.github/workflows/indexnow.yml`(main에 올라가면 GitHub Pages에 새 버전이 뜰 때까지 `build.txt`로 기다린 뒤, 버전 번호·현재 시각 줄만 바뀐 페이지는 빼고 실제로 바뀐 페이지만 IndexNow로 알림. 전체를 한 번 다시 보내려면 `INDEXNOW_FULL=1 python3 deploy.py ...`)을 만들어요. region_inject 뒤에는 patch_aio.py도 다시 돌려 주세요.

- 숙소 페이지(`stay/`, `<도시>/stay/`, 도시 8곳: 도쿄·오사카·후쿠오카·홋카이도·오키나와·나고야·히로시마·시코쿠): 화면·추천 숙소(HOTELS, 마이리얼트립 제휴 링크)·나고야 동네 데이터는 `sitegen/stay_view.js`, 붙이는 스크립트는 `i18n_work/patch_stay.py`. 동네 비교 데이터는 GUIDE stay 섹션(guide_data.js)에 그대로 두고 숙소 페이지가 읽어요. 숙소 전체 페이지(`stay/`)에 지역별 동네 비교가 모두 보이고(도시별 섹션 `#st-<도시>`, 위 지역 버튼은 같은 페이지 안으로 이동, 모바일에선 "이런 분께"만 보이고 "장단점 펼쳐 보기"로 펼침, 한국어·영어는 추천 숙소 카드+예약 버튼, 자세히 보기 → 도시 페이지), 여행 준비에는 숙소 탭이 없어요(GKEYS·탭에서 뺌). 예전 주소 `guide/stay/`는 gen.py `MOVED`/`write_moved()`가 만든 안내 페이지로 `stay/`에 보내요. 숙소 페이지는 RSS·llms.txt에도 들어가요. 제휴 링크와 추천 숙소는 **한국어·영어 페이지에만** 보이고(사용자 결정), 아래에 제휴 수수료 안내를 붙여요. 번역 tr_42·zh_43·th_43 (호텔 문구는 영어만). PC 상단 메뉴와 모바일 하단 탭바(11칸, 날씨와 준비 사이)에 "숙소"가 들어가요. region_inject 뒤에는 patch_stay.py도 다시 돌려 주세요.

- 검색 클릭률 개선(2026-11, 서치콘솔 분석): 장소 페이지 검색 설명은 소개 문장 먼저, 입장료·운영·가는 길·추천 쇼핑은 뒤에(`pageMeta()`). 쇼핑 장소 33곳의 영업시간·식당가 시간·공식 사이트(층별 안내) 데이터는 `sitegen/shop_info.js`(SHOP_INFO, 2026년 11월 공식 사이트 기준), 붙이는 스크립트 `i18n_work/patch_shopinfo.py`(html·pre, 여러 번 돌려도 안전). 영업시간이 있으면 제목이 '영업시간·추천 쇼핑·가는 길'(PTH)로 바뀌고 JSON-LD에 url·openingHours가 들어가요. 번역 tr_43·zh_44·th_44. 영어·스페인어·프랑스어 사전은 `build.py emit`이 붙여 쓴 가운뎃점(A·B·C)을 'A, B & C'로 바꿔요(amp). region_inject 뒤에는 patch_shopinfo.py도 다시 돌려 주세요.

- 상위 페이지 보강(2026-11): `sitegen/shop_info.js`의 PLACE_PLUS(주소·가는 길 보충·층별 구성·추가 소개, 교토역은 매장별 안내 subs)와 TAXFREE(2026년 11월 1일 시작한 환급 방식 면세 안내), 쇼핑 장소 '자주 묻는 질문'(FAQPage). SHOP_INFO의 tf=면세 안내를 보여줄 큰 시설. 번역 tr_43·zh_44·th_44.
- 검색 제목 클릭률 보강(2026-11-10): `i18n_work/patch_ctrtitle.py`(html·pre, CTRT 블록 ctrTitle). 관광지 = 어른 한 가지 요금이면 '입장료 350엔', 무료면 '입장 무료', 큰 쇼핑 시설(SHOP_INFO h·f·tf) = '영업시간·층별 안내·면세', 맛집 = 'TOP 5 – 라멘·스시·야키니쿠'(8개 언어), 한국어 월 축제 '1월월' 오류 고침, 영어 쇼핑 제목 줄임. region_inject 뒤에 다시 돌려 주세요.
- 사이트 점검(2026-11-10) 고침: `i18n_work/patch_auditfix.py`(html·pre, patch_tabs·patch_navfix·patch_festcity·patch_ttabs 다음에): 메뉴 '날씨' 주소 /tokyo/weather/, 교통 탭·교통카드 안내 링크는 도시 첫 지역 주소, 메뉴를 누르면 축제 달도 이번 달로, 지역 이름이 도시 이름으로 시작하면 맨 위 제목에 도시를 두 번 쓰지 않기('도쿄 시내 여행, …'), 날씨 출처 줄(#wxnote)은 여행 추천·나의 여행에서만, 다른 h1이 있는 화면(장소 상세·지도·소개)은 맨 위 제목을 div로(fixH1). 장소 상세 창(drawer)은 열 때 기록을 하나 쌓아서 뒤로 가기로 닫혀요(closeDrawer, X·바깥·Esc도 같은 길, 2026-11-11). 맛집 특징의 타베로그 언급 1곳 뺌(autoreserve.js 267). 숙소 동네 페이지 이동 경로(BreadcrumbList)에 name 추가(stay_view.js). 점검 스크립트는 scratchpad audit/(audit.py 전체 페이지 오류·링크·넘침, menu.py 메뉴 이동, click.py 버튼).
- 맛집 목록의 똑같이 반복되는 틀 문장 특징(feat)은 `i18n_work/ar_dedupe.py`가 비워요(region_inject 뒤에 다시 돌려 주세요).
- 비어 있던 맛집 특징(feat) 282곳은 `i18n_work/ar_feat_fill.py`가 채워요(2026-11, AutoReserve 가게 페이지의 동네·영업시간·결제·예약 여부·소개 요지를 바탕으로 직접 짧게 다시 쓴 문장, 소개문 그대로 옮기지 않음). 번역 원본 `ar_feat_tr1~6.tsv`(번호 \t 영·일·스·프·간체·태국어) → tr_51·zh_52·th_52. 못 찾은 8곳(42·73·168·205·274·409·514·683)은 비워 둠. region_inject → ar_dedupe 뒤에 이 스크립트도 다시 돌려 주세요.
- `i18n_work/patch_navfix.py`: 메뉴의 '추천 일정' 링크는 항상 일정 목록, '여행 준비'는 첫 섹션(전에는 정적 생성 때 남은 상태 때문에 오키나와 일정으로 가 있었어요). 추천 일정의 장소는 장소 페이지 링크(<a class="istop">), 장소 페이지에는 '이 장소가 들어간 추천 일정'(placeItins). html·pre·itin_view.js에 같이 적용, region_inject 뒤에 다시 돌려 주세요. 메뉴(상단·하단 탭)를 누르면 어느 메뉴든 항상 첫 페이지(전체)로 가요(도시·동네·날씨 월·공항 선택을 넘기지 않음, 같은 파일의 MENU_RESET).

- 축제·맛집 지역 묶기(2026-11, 예전 '축제는 도시 단위'를 바꿈): 축제는 `<도시>/festivals/`(도시 전체, 위 '전체' 버튼) + 지역 묶음 `<도시>/<대표 지역>/festivals/`(도쿄 시내·요코하마·가마쿠라·하코네·후지산 등, 축제 0개 묶음은 숨김). 맛집은 교토 5개 지역을 '교토' 하나로(기온 AutoReserve 목록 아래에 교토역·아라시야마·난젠지·우지 구글 지도 인기 가게), 같은 목록을 쓰던 우메다·덴마, 하카타·나카스, 국제거리·나하도 하나로. 묶음 데이터 VGROUPS·vgOf·vgFood는 `i18n_work/patch_festcity.py`(html·pre·gen.py·verify2, 묶음 안 다른 지역 주소는 gen.py MOVED로 대표 주소에, 일본 전체 화면의 지역 고르기 regionChooser도 묶음대로). 맨 위 축제 목록 칸 PC 줄 맞춤은 이름 칸이 줄바꿈되고 날짜 칸은 최소 9em(patch_brief.py). 번역 tr_54·zh_55·th_55. patch_tgroup.py·patch_brief.py 다음에 돌리고, region_inject 뒤에 다시 돌려 주세요.
- 여행 추천(첫 화면) '지역 고르기'는 고른 주제에 맞춰 버튼이 바뀌어요: 축제·맛집 = VGROUPS 묶음(축제는 묶음별 축제 수), 교통 = tgroups.json 묶음(도쿄 시내 등). `i18n_work/patch_homepick.py`(html·pre, homeAreas), patch_tgroup.py·patch_festcity.py 다음에. compare.py는 `CMP_CLICK='[data-hometo=festivals]'`처럼 찍기 전에 한 번 누를 수 있어요.
- 날씨 메뉴는 바로 도쿄 날씨(2026-11, 일본 전체 날씨 첫 화면 삭제): 날씨 화면에서 도시가 '전체'면 도쿄로, '전체' 도시 버튼 숨김, `weather/`·`weather/<월>/`은 gen.py MOVED로 `tokyo/weather/…`에 보내요. `i18n_work/patch_wxtokyo.py`(html·pre·gen.py), region_inject 뒤에 다시 돌려 주세요.
- 일본 전체 월별 날씨 되살림(2026-11-16, 사용자 결정: 하락 전 '日本3月天氣' 등 노출이 많던 페이지): `weather/`·`weather/<월>/`은 다시 실제 페이지(MOVED에서 뺌), '전체' 도시 버튼·이동 경로 첫 칸 복구, 메뉴 '날씨'는 그대로 도쿄. `i18n_work/patch_wxjapan.py`(html·pre·gen.py, **patch_wxtokyo.py 다음에**).
- 검색 정리(2026-11-19 적용, 사용자 결정: 저품질 판정 대응 1·2번): `sitegen/index_rules.py`(idx_ok 규칙)를 gen.py가 써서 noindex·사이트맵·hreflang·RSS·llms.txt에서 뺌(페이지는 그대로 볼 수 있음). 빼는 것: 간체(zh) 전체, 일본 전체 교통·쇼핑·지도·관광지·맛집 화면과 교통 탭, 숙소·술 전체의 하위 탭, 공항 탭(all·faq)과 공항×지역 경로, 도시 날씨 옷차림·FAQ 탭, 도시 숙소 탭·동네 페이지, 도시 술 '살 때 팁' 탭, 지역 쇼핑·축제, 지역 교통 탭. 예외로 남기는 주소(하락 전 11/1~9 노출 있던 51곳)는 `site/index_keep.json`. 정리안 표는 sitegen/prune_plan_2026-11-19.xlsx(검색 가능 6,785 / 제외 3,159). 2단계(2026-11-22 적용, site: 검색 결과 28개로 줄어 사용자 결정): 장소 상세는 추천 일정 장소·영업시간 있는 쇼핑 시설(`site/place_keep.json`, ITIN·SHOP_INFO가 바뀌면 다시 만들기) 또는 노출 있던 주소만, 지역 관광지·맛집·교통 목록은 노출 있던 주소만 → 검색 가능 약 4,080. `site/index_keep.json`은 이제 하락 전 노출이 있던 모든 주소. 장소별 결정표 sitegen/prune_stage2_2026-11-22.xlsx. 사용자가 직접 가 본 곳의 글을 보내 주면 그 장소 페이지에 넣고 place_keep.json에 더해 다시 검색에 내놓기. 남은 후보: 옮긴 주소(MOVED) 안내 페이지 noindex 빼기. 새 페이지 종류를 만들면 index_rules.py에서 남길지 정해 주세요.
- 직접 다녀온 이야기(2026-11-22~): 사용자가 보내 준 경험담을 다듬어 장소 페이지 설명 아래 '직접 다녀온 이야기' 칸(.vnote, 운영자 방문 표시)에 넣어요. 글은 `i18n_work/visit_notes.py`(NOTES: 키 → 장소 id 목록, 7개 언어), 붙이는 스크립트 `i18n_work/patch_visitnotes.py`(html·pre, 번역 tr_65·zh_66·th_66, 글 있는 장소는 site/place_keep.json에 더해 검색에 내놓음). 지금: 하카타역 쇼핑(amu_hakata·hakatahankyu), 유후인(s_kinrinko·s_yufudake·s_floral·floral), HEP FIVE 관람차(s_hepfive·hepfive), 우메다 공중정원(umeda), 도톤보리(dotonbori), 기요미즈데라 가는 길(kiyomizu·sannenzaka·s_ninenzaka), 하카타 돈코츠 라멘(hakataramen). 숙소 페이지용은 visit_notes.py의 STAY_NOTES(대상 '도시' 또는 '도시/동네키', 도시 숙소 첫 탭·동네 페이지에 stayNote, stay_view.js·html·pre 같이 고침): 오사카 숙소 고르기(osaka·osaka/namba·osaka/umeda, 두 동네 페이지는 index_keep.json에 더해 검색에 내놓음). region_inject 뒤에 다시 돌려 주세요.
- 방문자들이 자주 하는 말(2026-12-26, 사용자 승인): 여러 여행자의 방문 글에서 겹치는 장점·아쉬운 점·팁을 새 문장으로 요약한 칸(.rvsum, 운영자 글 .vnote와 구분). 글·출처·규칙은 `i18n_work/review_notes.py`(REVIEWS), 붙이는 스크립트 `i18n_work/patch_reviewsum.py`(html·pre, patch_visitnotes 다음, region_inject 뒤에 다시 돌려 주세요). 지금 14곳: kiyomizu·fushimi·sensoji·osakajo·meiji·skytree·s_shibuyasky·gyoen·s_teamlab·dotonbori·umeda·shinsekai·s_universal·s_kaiyukan, 한국어 화면에만 보여요(다른 언어는 번역을 넣은 뒤 LANG 조건 빼기). 남의 후기를 바꿔 쓰지 않고, 구글 지도·트립어드바이저 리뷰와 이용 조건이 막는 곳은 출처로 쓰지 않아요.
- 페이지 안 중복 정리(2026-11): 쇼핑 요약 칸 = '사 갈 만한 선물' 3개(아래 #gifts로) + '쇼핑 팁'(팁·영업시간·결제, 면세 설명은 아래 TAX FREE 칸에만), 맛집 요약 칸 = 지금 메뉴를 뺀 다른 메뉴 1위(누르면 그 메뉴로, AutoReserve 예약 링크는 아래 목록에만): `i18n_work/patch_dedupe.py`(html·pre, patch_brief·patch_festcity 다음에). 교통 '한눈에 보기' 아래 탭 이동 버튼 삭제, 교통 탭 3개(이동별 걸리는 시간·공항에서 시내 가는 법·교통카드 안내)는 내용이 도시마다 같아서 도시 단위(하위 지역 버튼 숨김, 주소는 도시 첫 지역 `<도시>/<첫 지역>/transport/<탭>/`, 나머지는 gen.py MOVED — patch_festcity.py, '한눈에 보기'만 지역별)이고, 공항 탭은 공항별 모든 목적지 한 줄씩(.apmini, 이름 | 이동수단 | 시간 칸 맞춤, 누르면 공항 경로 상세 `airport/<공항>/<지역>/`)+'모든 목적지와 방법 보기': patch_ttabs.py. 번역 tr_55·zh_56·th_56, 문장 틀 tpl 맨 앞 '{x} 사 갈 만한 선물'.
- 추천 일정 상세: 날마다 '이날 추천 식당' 1~2곳(그날 장소의 지역 맛집 목록 1위를 메뉴를 바꿔 가며, 일정 안 중복 없음, 누르면 그 지역·메뉴 맛집 페이지 — data-goarea+data-menu). `i18n_work/patch_itineat.py`(html·pre·itin_view.js, patch_itincity·patch_aio 다음에). 번역 tr_55·zh_56·th_56.
- 추천 일정 보강(2026-11-16): 일정마다 '이 일정을 추천하는 이유'(제목 아래, 점 3개 = 굵은 소제목 + 설명, 2026-11-17 문단에서 바꿈, `i18n_work/itin_why_points.py`에 '소제목::설명' 8개 언어; 팁은 itin_why_text.py), 장소 카드 아래 휴무 표시(itinClosed: SPOT_INFO의 요일·계절 휴무만, 연중무휴·연말연시·점검·부정기 빼고), 동선 고침(도쿄 3박 4일 셋째 날 도요스→팀랩→오다이바→하마리큐, 벳푸 우미지고쿠 중복 삭제, 나고야 셋째 날 메이지무라 먼저)과 새 팁 7개(고쿄 히가시교엔 월·금 휴원 등). ITIN 줄 바로 아래 ITINWHY 블록에서 실행 중에 고쳐요. `i18n_work/patch_itinwhy.py`(html·pre·itin_view.js), 번역 tr_64·zh_65·th_65. region_inject 뒤에 다시 돌려 주세요.
- 관광지 카드 입장료 배지(2026-11): SPOT_INFO 요금 첫 줄 — 유료 주황('입장료 1,000엔'), 무료 초록, 휴관 회색. 비어 있던 시키사이노오카(7~9월 800엔)·랜드마크 스카이가든(휴관) 데이터는 FEEBDATA 블록. `i18n_work/patch_feebadge.py`(html·pre). 날씨 월 페이지 검색 제목은 최고·최저 기온 숫자를 넣은 형식(patch_weather.py WM cm, 8개 언어).
- 숙소 동네별 페이지(2026-11, `<도시>/stay/<동네 키>/`, 27곳: namba·kyotoeki 등 GUIDE stay opts의 key): 장단점·이런 분께·공항에서 가는 법(STAY_NB_AREA로 지역 연결)·근처 관광지·근처 맛집·추천 숙소(한·영)·자주 묻는 질문. 화면은 stay_view.js의 stayNbPage, 주소·검색 제목(NBM_ 8개 언어)·gen 경로·verify2는 `i18n_work/patch_staynb.py`(patch_stay·patch_tabs 다음에). 숙소·날씨·공항·술 화면의 숨은 h1은 검색 제목과 같게(syncUrl). 도시 숙소 페이지 동네 카드에 '{x} 숙소 자세히 보기'. 번역 tr_56·zh_57·th_57, 문장 틀 tpl 맨 앞 4줄.
- 소도시 날씨(2026-11): 교토·나라·다카야마·하코다테·이시가키(`kyoto/weather/` 등, 지역 키와 같은 이름, WX_SUB에 parent 도시). 데이터는 weather_view.js WXN(각 지역 관측소 평년값 1991~2020), 이름은 wxNm(). CITIES[...]로 이름·주소를 읽던 곳은 `i18n_work/patch_wxsub.py`가 고쳐요(patch_weather → patch_wxtokyo → patch_tabs 다음에). 축제 보기 링크는 parent 도시의 그 지역 묶음으로.
- 맛집 가게 링크(2026-11): shopHref(x) — AutoReserve 가게 페이지(AR_GEO id), 없으면 구글 지도 검색(AR_JP: 가게 일본어 이름+도도부현, ja 사전에서 만듦), 구글 기준 가게는 구글 지도. 맛집 요약 칸·TOP 5 목록 이름·추천 일정 '이날 추천 식당'·숙소 동네 '근처 맛집'이 모두 새 창으로 가게 페이지를 열어요. SHOPHREF 블록은 patch_dedupe.py.
- 주차장 정보(2026-11): 장소 상세(관광지·쇼핑) facts dl의 '주차장' 줄(parkRow, 8개 언어 문장 PARK_T는 코드 안, 출처 줄 parkSrc). 데이터 ① `site/parking_curated.json`(공식 사이트·관광협회 안내를 읽고 직접 정리한 77곳: t o/n/m, 대수, 무료·유료, 기본 요금) ② 나머지는 `site/parking_osm.json`(오픈스트리트맵 주변 주차장, photo-job 브랜치 `osmpark.py`+osm.json → osm_park.json, 장소 600m·맛집 300m, 이어서 돌릴 수 있음) → 가장 가까운 거리만 표시 + 구글 지도 '駐車場' 링크. 붙이는 스크립트 `i18n_work/patch_parking.py`(html·pre, 데이터 바꾸면 다시 돌리기). 출처 © OpenStreetMap contributors 표시. 맛집 목록에는 넣지 않기로(사용자 결정). 검색 방식(parking2.py 야후·빙)은 막혀서 43곳만 모여 중단. 번역 tr_57·zh_58·th_58.
- 여행 추천 오늘 날씨 칸 작게(아이콘·기온 한 줄)와 여행 메모 소제목 크게(왼쪽 색 막대): `i18n_work/patch_tcity.py`(CSS 블록, html·pre).
- 여행 추천 '여행하기 좋은 도시' 칸: '추천 1/2' 표시 없이 도시·이유 아래에 그달 가면 좋은 관광지·축제 이름 칩(MONTH_PICKS 추천 장소 + 그 도시 그달 축제, 최대 5개, 누르면 자세히). `i18n_work/patch_bcity.py`(html·pre).
- 여행 추천 'N월에만 즐길 수 있는 것' 칸: 이름 | 지역 | 기간 줄 맞춤 + 설명 2줄(`i18n_work/patch_bnow.py`, html·pre, patch_brief.py 다음에).
- 여행 추천 '여행하기 좋은 도시'로 들어간 뒤의 'N월 추천' 칸(st.focus)은 메뉴·도시·지역·분류를 눌러도 남아요(같은 화면 종류일 때 그 도시와 일본 전체 화면에 보임). `i18n_work/patch_focus.py`(html·pre, patch_navfix.py 다음에, MENU_RESET에서 focus:null 뺌). compare.py의 CMP_CLICK은 'A >> B'로 여러 번 누를 수 있어요.
- 축제 화면에서 도시를 고르면 아래 월 버튼(.months)은 숨겨요(맨 위 '축제 달력' 칸과 같은 내용, 일본 전체 화면은 그대로). `i18n_work/patch_festmonths.py`(html·pre).
- 축제·계절 행사 39개 추가(2026-11, 비어 있던 달 채우기: 도쿄 3·오사카 4·홋카이도 4·후쿠오카 3·오키나와 8·나고야 7·히로시마 7·시코쿠 3). 데이터 `i18n_work/fest_more.py`(7개 언어 글·좌표), 붙이는 스크립트 `i18n_work/patch_festmore.py`(html·pre의 FESTMORE 블록에 FESTS.push·GEO, 번역 tr_53·zh_54·th_54 생성). 날짜가 해마다 바뀌는 행사는 when에 '해마다 확인' 등으로 적었어요. region_inject 뒤에 다시 돌려 주세요.
- 축제 공식 사이트·사진(2026-11): 공식 사이트는 `site/fest_urls.json`(88곳, 주최·신사/절·관광협회 공식. 위키데이터 P856·위키 외부 링크·검색으로 후보를 모아 photo-job 브랜치의 `linkcheck.py`(links.json → links_result.json)로 접속·제목 확인, 도메인이 다른 사이트로 넘어간 곳(예: 예전 tenjinmatsuri.com)은 뺌), `i18n_work/patch_festurl.py`가 html·pre에 FEST_URL과 장소 상세의 '공식 사이트 ↗' 버튼(festBtn)을 넣어요. 사진은 photo-job 브랜치 `fests.py`(fest_search.json → fest_candidates.json: ja 위키 문서 사진·공용 검색 후보)에서 직접 골라 `site/photo_static.json`에 더하고 patch_photos.py로 넣어요(사진 없는 축제: 우소카에·벳푸 핫토·푸드 페스티벌·도카산 등). 교토 하나토로(히가시야마·아라시야마)는 2021~22년에 끝난 행사라 세이료지 오타이마쓰(3월)·지온인 제야의 종(12월)으로 바꿨어요. region_inject 뒤에 patch_festmore → patch_festurl → patch_photos 다시 돌려 주세요.
- 도시별 추천 일정 페이지(2026-11, `itinerary/<도시>/`, 8곳): 도시 소개·처음이라면 이 일정·모든 일정·자주 묻는 질문(FAQPage: 며칠·처음·숙소·시기)·숙소/날씨 링크. 데이터·화면 `sitegen/itin_city.js`(ICITY_INFO·itinCityPage, 직접 쓴 안내), 붙이는 스크립트 `i18n_work/patch_itincity.py`(html·pre·itin_view.js·gen.py·verify2, 주소 처리·검색 제목 8개 언어). 목록 위 도시 버튼·도시 제목·'{도시} 일정 안내 보기'와 일정 상세의 '{도시} 일정 안내'가 도시 페이지로 가요. 번역 `i18n_work/itin_city_tr.py` → tr_52·zh_53·th_53, 문장 틀 tpl.tsv 맨 앞 7줄. `patch_itinjump.py` → `patch_itincity.py` 순서, region_inject 뒤에 다시 돌려 주세요.

- 사진을 페이지에 미리 넣기(2026-11): 작업 공간·페이지 생성은 위키 사이트에 못 붙어서, 사진 주소·저작자·라이선스는 GitHub의 `photo-job` 브랜치(photos.py + titles.json·search.json, push하면 Actions가 돌고 photo_cache.json·photo_candidates.json을 커밋)로 받아요. 결과 중 위키미디어 공용 사진만 `site/photo_static.json`에 모으고(사진 없던 곳은 후보 중 직접 고른 파일), `i18n_work/patch_photos.py`가 html·pre에 PHOTO_STATIC으로 넣어요(사진 alt=장소 이름, 장소 JSON-LD image → gen.py가 og:image로 사용). gen.py·compare.py는 위키 이미지 요청에 1px 이미지로 답해서 img 태그가 지워지지 않게 해요(비교 이미지에서는 사진 자리가 비어 보여요). region_inject 뒤에는 patch_photos.py도 다시 돌려 주세요.

- 사진 없던 곳 보충(2026-11-11): photo-job 브랜치 fest_search.json에 장소·축제·술 48개를 넣어 fests.py로 후보를 받고 직접 골라 장소 14·축제 1(도카산)을 site/photo_static.json에, 술 16종을 site/drink_photos.json(→ drink_view.js DRPHOTO 블록)에 더함. 공용에 맞는 사진이 없어 남은 곳: 난조인·시마노에키 미야코·뵤도인 오모테산도·우소카에·벳푸 핫토·히로시마 푸드 페스티벌, 술 12종(초야·아키시카·시게마스·하쿠타케·다나카 로쿠주고·가미카와 다이세쓰·유빙 드래프트·잔파·긴샤치·히다 다카야마 맥주·미야지마 맥주·나루토타이).
- 술 여행 페이지(2026-11, `drink/`, `<도시>/drink/`, 도시 8곳): 일본 술 종류·사케 라벨 읽는 법·주문 말·견학 팁·가지고 올 때 규칙(한국 세관 문구는 한국어에서만, 다른 언어는 "나라마다 다름"), 지역별 견학·시음 장소 23곳(DRINKS, 2026년 11월 공식 사이트 기준, 별점 없음). 화면·데이터는 `sitegen/drink_view.js`, 붙이는 스크립트 `i18n_work/patch_drink.py`(html·pre, 메뉴·하단 탭 "술", 메타 제목·설명 8개 언어). 번역 tr_44·zh_45·th_45(`i18n_work/drink_tr.py`로 생성), 문장 틀 tpl.tsv 맨 앞 3줄. RSS·llms.txt·verify2에도 들어가요. 아사히 하카타·나고야 공장은 견학 종료라 뺐어요. 도시별 '사 가면 좋은 술'(DRINK_BUY: 종류·이름·일본어 이름·설명·살 수 있는 곳)과 '술 살 때 팁'(DRINK_SHOP), 도시 페이지 FAQ '{x}에서 사 갈 만한 술은 무엇인가요?'도 drink_view.js에 있어요(번역 tr_45·zh_46·th_46, `i18n_work/drink_tr2.py`). 카드마다 가격대(p, 2026년 11월 일본 매장 기준 대략)·맛 한 줄(t)·사진(DRINK_PHOTO, `site/drink_photos.json`에서 넣음: 위키미디어 공용 자유 라이선스 사진만, 카드에 저작자·라이선스 표시. 후보는 photo-job 브랜치의 drinks.py+drink_search.json → drink_candidates.json, 직접 보고 고름. 사진 없는 술: 시게마스·잔파·긴샤치·초야 → 종류별 술병 그림 DRINK_ART(SVG)를 대신 보여 줌). 카드마다 '구글 지도에서 파는 곳 찾기'(일본어 이름+도시 일본어 이름 검색), 매장 탭은 매장 종류별 지도 검색(DRINK_STORE_Q)과 추천 술별 '지도' 링크(번역 tr_50·zh_51·th_51, 문장 틀 tpl.tsv 맨 앞). 번역 tr_46·zh_47·th_47(`i18n_work/drink_tr3.py`). 도시 술 페이지는 탭 4개로 나눠요(st.dtab, DRINK_TABS): `<도시>/drink/`(견학·시음), `/buy/`(사 가면 좋은 술), `/tips/`(술 살 때 팁·라벨·가지고 올 때), `/shops/`(매장 종류 DRINK_STORES + 추천 술별 구매처 + 직매장 있는 양조장). 탭별 검색 제목은 patch_drink.py의 TABM, gen.py 경로·verify2도 탭까지 돌아요. 번역 tr_47·zh_48·th_48. region_inject 뒤에는 patch_drink.py도 다시 돌려 주세요.

- 술 전체 페이지(`drink/`) 지역 버튼은 그 도시 술 페이지로 가고(전에는 같은 페이지 안 이동), 지역 칸 아래에 도시 탭 4개(견학·시음할 수 있는 곳·사 가면 좋은 술·술 살 때 팁·술을 사는 매장) 버튼(.dsub, 2026-11-11, drink_view.js). 지역 칸의 '사 가면 좋은 술' 이름 줄은 버튼과 겹쳐서 뺐어요(사용자 요청). '사 가면 좋은 술' 추가 24개(도시마다 3개)는 `i18n_work/drink_more.py`(7개 언어 글을 한곳에 → drink_view.js DRMORE 블록, tr_58·zh_59·th_59) → patch_drink.py. 추가한 술은 사진이 없어 술병 그림(DRINK_ART)으로 보여요. 위스키 가격은 2026-11-11 확인값으로 고침(야마자키 NV 8,250·12년 17,600·18년 67,100엔, 2026년 4월 인상 반영 / 요이치 NV 7,700엔 / 후지 싱글 그레인 7,750엔 / 가쿠빈 2,000~2,200엔 / 이치로즈 화이트 3,700~5,000엔, 모두 세금 포함). 가격대 칸은 ' · '로 나눠 줄마다 표시(.dpl), 번역 tr_59·zh_60·th_60. 사케·소주·아와모리 16종 가격도 판매 사이트(라쿠텐·야후·요도바시 등) 가격으로 고침: `i18n_work/drink_price_fix.py`(원래 술은 drink_view.js, 추가 술은 drink_more.py의 가격을 바꾸고 tr_60·zh_61·th_61, 가격 번역 함수 tr()은 drink_more.py도 씀). 맥주·리큐어·와인·즈이센·구메센·나루토타이·다케쓰루와 지역 묶음(나다·후시미 등) 25종은 확인하지 못해서 가격 끝에 '(매장마다 달라요)'를 붙였어요: `i18n_work/drink_price_note.py`(tr_61·zh_62·th_62, drink_more.py가 import해서 메모 번역을 씀). 가격 끝 메모 '(…)'는 다음 줄에 작은 글씨로(.dnote, 줄바꿈 없음): 화면은 drink_view.js가 나누고, 앞부분·메모 번역은 `i18n_work/drink_price_split.py`(tr_62·zh_63·th_63, 가격을 바꾸면 다시 돌리기). **주의: patch_tabs.py를 혼자 다시 돌리면 patch_ttabs·patch_wxsub가 고친 줄이 되돌아가요** — 돌렸다면 patch_ttabs → patch_brief → patch_wxsub → patch_staynb → patch_auditfix까지 다시.
- Trip.com 제휴(2026-11-15, 사용자 제공 링크): 도시별 호텔 링크(도쿄·오사카·교토·나고야·삿포로·후쿠오카)는 숙소 '추천 숙소' 탭(도시·전체)과 동네 페이지 '추천 숙소'에 광고 칸(.tripad, 한국어·영어만), 할인 예약 링크(kr.trip.com 원화 페이지)는 숙소 '예약 방법' 맨 위(한국어만). `i18n_work/patch_tripad.py`(stay_view.js의 TRIPAD 블록과 규칙 → html·pre의 STAY 블록 동기화, CSS TRIPCSS). 번역 tr_63·zh_64·th_64. patch_stay.py를 다시 돌리면 이 스크립트도 다시 돌려 주세요.
- 여행 준비 > 통신 > eSIM 구매 링크(마이리얼트립 제휴, https://myrealt.rip/10FBq6a): `i18n_work/patch_esim.py`(guide_data.js·html·pre·guide_view.js). 비교(compare) 블록의 구매 링크는 한국어·영어에서만 보이고 아래 제휴 수수료 안내가 붙어요. region_inject 뒤에는 patch_esim.py도 다시 돌려 주세요.
- patch_drink.py는 R2(이미 붙은 줄을 탭용으로 고치는 규칙)가 있어서, R의 같은 규칙이 다시 끼어들지 않게 막아 두었어요(중복 선언으로 페이지 생성이 멈춘 적 있음). 패치 후 `node --check`로 app.js 문법을 확인하면 안전해요.

- 페이지 안 탭(하위 페이지, 2026-11): `i18n_work/patch_tabs.py`(공통: st.sub, subTabs(), subOk()/subFromSeg()로 주소 끝 탭 처리, data-subtab 클릭, 메뉴·다른 화면 링크는 첫 탭, 탭별 검색 제목 subMeta). 화면은 각 view 파일이 st.sub로 그려요.
  - 숙소: `stay/`(묵기 좋은 동네) · `stay/hotels/`(추천 숙소, 한국어·영어만) · `stay/booking/`(예약 방법), 도시도 같은 3탭(`<도시>/stay/hotels/`…).
  - 술 전체: `drink/`(지역별 견학·시음) · `drink/types/` · `drink/visit/` · `drink/carry/`. (도시 술 페이지는 따로 st.dtab의 buy/tips/shops)
  - 날씨 도시: `<도시>/weather/`(월별 기온·강수) · `/outfit/`(월별 옷차림) · `/faq/`(가장 더운·추운·비 많은 달, 여행하기 좋은 달). 월 페이지는 그대로.
  - 공항: `airport/<공항>/`(시내 가는 법) · `/all/`(모든 방법 비교) · `/faq/`(목적지별 걸리는 시간·교통카드).
  - gen.py 경로·verify2도 탭까지 돌아요. 번역 tr_48·zh_49·th_49, 문장 틀 tpl.tsv 맨 앞 4줄. region_inject 뒤에는 patch_tabs.py도(맨 마지막에) 다시 돌려 주세요. patch_navfix의 MENU_RESET에 sub:"" 포함.

- 교통 화면 지역 묶기(2026-11): 이동 방법이 거의 같은 하위 지역은 교통 화면에서만 하나로 보여요. 묶음은 `site/tgroups.json`(도쿄 시내·오사카 시내·교토·후쿠오카 시내·삿포로·나하, 첫 지역이 대표 주소), 스크립트 `i18n_work/patch_tgroup.py`(지역 버튼 묶기, 공항 직행편·시내 이동 합치기(종류별 2줄, 최대 6줄), 묶음 안 다른 지역은 대표로). gen.py는 묶인 지역의 `<도시>/<지역>/transport/`를 만들지 않고 MOVED로 대표 주소에 보내요. 번역 tr_49·zh_50·th_50. region_inject 뒤에는 patch_tgroup.py도 다시 돌려 주세요.

- 교통 페이지 탭(2026-11): 한눈에 보기 / 이동별 걸리는 시간(`times/`) / 공항에서 시내 가는 법(`airport/`, 공항별 목적지 가장 빠른 길) / 교통카드 안내(`ic/`). 주소는 `transport/…`, `<도시>/<지역>/transport/…`. `i18n_work/patch_ttabs.py`가 원래 V.transport 결과에서 탭에 맞는 부분만 골라 보여 주고(원래 코드는 그대로), 맨 위 요약 칸은 '한눈에 보기'에서만(body.tsub). patch_tabs.py의 subOk·subFromSeg·subMeta에 교통 탭을 더하므로 **patch_tabs.py 다음에** 돌려 주세요. 탭별 검색 제목 TTABM, gen.py·verify2도 탭까지. 번역 tr_50·zh_51·th_51.

- 페이지 맨 위 요약 칸(2026-11): 날씨·시내 이동을 빼고 주제 내용만. 관광지 = 추천 관광지 TOP 3(설명 2줄 .pdx, 모든 주제 목록: 이름 | 분류 표시 | 지역·설명 세로 구분선, 분류 표시는 가장 긴 이름 뒤에서 줄 맞춤(PC)) · 추천 여행 경로, 축제 목록도 설명 2줄·구분선, 맛집·축제·쇼핑·나의 여행 = 주제 칸 두 개, 교통 = 공항 가는 법·시내 이동(교통카드는 교통 '한눈에 보기' 본문 .ovic 카드로 옮김, patch_ttabs.py; 시내 이동 제목은 '도쿄 시내 시내 이동'이 안 되게 끝의 ' 시내'를 뗌). 도시를 고른 화면에선 날씨 출처 줄(#wxnote)도 숨김(body.nowx). `i18n_work/patch_brief.py` (**patch_ttabs.py 다음에** 돌리기).
- 추천 숙소 탭(stay/hotels/)은 한국어·영어만 있어서 다른 언어 주소는 404였어요(네이버 '접근 불가' 20곳, 11/19 전 사이트맵에 들어 있던 주소). gen.py write_moved()가 그 언어의 숙소 첫 탭(stay/)으로 보내는 안내 페이지(noindex)를 만들어요(2026-12-05).
- 할인·예약 모음 페이지(2026-12-05, 사용자 요청): `deals/`(전체)·`deals/stay/`·`deals/attractions/`·`deals/tours/`·`deals/esim/`. 메뉴·하단 탭 '할인 예약'(한국어·영어만 보이고 경로도 한·영만 생성, 검색 제외 index_rules). 숙소 = Trip.com 호텔 특가 페이지(한국어만)·도시별 호텔 링크(TRIP_LINKS)·마이리얼트립 추천 숙소(HOTELS), 어트랙션·투어 = ADBANNER의 AD_T(Trip.com 검색 링크), eSIM = 마이리얼트립 eSIM. '할인' 문구는 링크 페이지에서 할인 표시를 확인한 곳만(호텔 특가 최대 80%, 호텔 목록 특별 할인, eSIM 전 상품 특가 – 2026-12-05). 화면 `sitegen/deals_view.js`, 붙이는 스크립트 `i18n_work/patch_deals.py`(html·pre·gen.py·index_rules·verify2, patch_adbanner·patch_tripad 다음에). 번역 tr_67·zh_67·th_67. region_inject 뒤에 다시 돌려 주세요.
- 이미지 alt 채우기(2026-12-05, 네이버 서치어드바이저 'Alt 속성 누락' 대응): 지도·추천 일정 작은 사진(mapThumb)·장소 카드 배경 사진·교통카드 사진에 이름을 alt로. `i18n_work/patch_alt.py`(html·pre, alt="" 남으면 멈춤). region_inject 뒤에 다시 돌려 주세요.
- Trip.com 제휴 배너(2026-12-05, 사용자 요청): 첫 화면 맨 위 요약 칸 끝에 '{M}월 추천 투어·숙소'(.brec, 고른 달의 투어 3개 + 숙소 1개), 추천 일정 상세의 일정 팁 위에 '이 일정에 필요한 투어·입장권'(.adblk, 일정 key 앞부분·도시별 투어 + 도시 숙소 링크, 하코다테·다카야마·이시가키·미야코는 숙소 없음). 투어는 Trip.com 검색 링크(제휴 ID, trip_sub1=gonihontrip), 숙소는 patch_tripad.py의 TRIP_LINKS. 한국어·영어만, rel="sponsored", '광고' 표시와 수수료 안내. 버튼 문구는 Trip.com 페이지 확인 결과대로(2026-12-05): 투어는 상품별 할인 표시가 없어 '최저가 보기', 숙소는 목록에 '특별 할인 N%'가 떠서 '할인가로 숙소 예약하기'. 데이터·스크립트 `i18n_work/patch_adbanner.py`(html·pre·itin_view.js, 여러 번 돌려도 안전), 번역 tr_66(영어). region_inject 뒤에 다시 돌려 주세요.

- 할인 예약 지역 버튼·상품 추가(2026-12-05, 사용자 요청): 품목 탭마다 도시 버튼(st.dcity, data-dlcity, 그 탭에 상품 있는 도시만, eSIM은 전국이라 없음). 상품→도시는 deals_view.js의 DEAL_CITY, 상품 데이터는 patch_adbanner.py의 T(23개 추가: 스카이트리·해리 포터 스튜디오·산리오·지하철권·스카이라이너·닛코·가마쿠라·가이유칸·하루카스·우메다 스카이·JR 간사이 패스·라피트·아라시야마·하우스텐보스·후쿠오카 타워·아소·아사히야마·노보리베쓰·오키나와 월드·고래 관찰·북부 투어·지브리 파크·레고랜드, Trip.com 검색 결과에 상품이 나오는지 확인). patch_adbanner → patch_deals 순서. 번역 tr_66(자동)·tr_67.
- 할인 예약 메뉴 자리(2026-12-05, 사용자 요청): PC 상단 메뉴·모바일 하단 탭 모두 '추천 일정' 바로 다음 칸. patch_deals.py가 옮겨요(여러 번 돌려도 안전).
- 할인 예약 메뉴 클릭(2026-12-05): VIEWS에 "deals"가 빠져 메뉴를 누르면 관광지로 가던 문제를 `i18n_work/patch_dealsnav.py`(html·pre)로 고침. region_inject 뒤에 다시 돌려 주세요. 새 화면(view)을 추가할 때는 VIEWS 목록에도 꼭 넣기.

- 마이리얼트립 다이나믹 배너(2026-12-12, 사용자 요청): 파트너 계정 배너 id 633(고객 관심 기반 추천, 680×200, 도메인 gonihontrip.com 등록). 첫 화면 'N월 추천 투어·숙소' 아래(mrtHome, subId=home)와 할인 예약 '전체' 탭 맨 위(mrtDeals, subId=deals, 지역 미선택 시). g.js 대신 같은 widgets.html iframe을 직접 넣고 resize 메시지 처리. 한국어만, 배너 옆 공정위 권장 문구. `i18n_work/patch_mrtbanner.py`(html·pre·deals_view.js, 여러 번 돌려도 안전). region_inject·patch_deals 뒤에 다시 돌려 주세요. 상품 내용은 마이리얼트립이 자동 교체(코드 변경 불필요), 크기·테두리를 바꾸면 MRT_SRC도 바꿔야 해요.
- 네이버 여행 커넥트(브랜드커넥트) 패키지(2026-12-12, 사용자 요청): 할인 예약에 '패키지 여행' 탭(`deals/pkg/`, 한국어만 — 탭·경로·전체 탭 섹션 모두 `dealKo()`로 거름, 영어는 `dealTabs()`에서 빠짐). 데이터 `DEAL_PKG`(sitegen/deals_view.js, naver.me 링크 4개: 후쿠오카 2·오사카 1·삿포로 1), 대가성 문구 `DEAL_PKG_NOTE`(네이버 지정 문구 그대로) 필수. 링크 클릭 후 24시간 내 네이버 패키지 아무 상품 예약이면 실적(패키지 3%·가이드투어 5%, 티켓/패스 제외). 가격은 자주 바뀌어 숫자는 안 적음. 링크 발급은 브랜드커넥트 여행 커넥트 > 상품 찾기(Mato). patch_deals.py로 반영.

## 수정 전·후 비교 (사용자 요청: 사이트를 고치면 항상 보여주기)
- 날씨 값은 비교용 예시로 채워요(실제 예보 아님). 화면이 바뀌는 수정을 하면 배포 전에 `python3 sitegen/compare.py <이름> <언어:주소> ... [--mobile] [--ref main]`로 비교 이미지를 만들어 사용자에게 보내요 (왼쪽 수정 전 = 배포된 main, 오른쪽 수정 후 = 작업 공간 원본). 결과는 `sitegen/compare_out/<이름>_<번호>.png`.
- 바뀐 페이지의 대표 주소 1~3개를 고르고, 모바일 화면이 바뀌면 `--mobile`도 같이 만들어요.

- 검색 제목·설명 보강(2026-12-25): `i18n_work/patch_seotitle.py`(html·pre, patch_info·patch_staynb·region_inject 다음에) — 추천 일정·여행 준비의 숨은 h1 = 검색 제목(숙소·날씨·공항·술 포함 6개 화면은 날씨 로딩 뒤에도 유지, renderCities), 홈 한국어 제목·설명(설명은 gen.py HOME_DESC['ko']와 같게), 에티켓 한국어 설명, 일본어 월별 축제 설명(행사 수 {k}). 월별 축제 h1은 화면에 보여서 그대로 둠.

## 배포
```
python3 /home/claude/deploy.py "변경 내용" --trailer "Co-Authored-By: ..."
```
원본을 `source` 브랜치에 백업하고, 페이지를 생성해 `main`에 올려요.

## 새 작업 공간에서 되살리기
```
git clone -b source https://github.com/ehddud0029-tech/Nihon-Trip.git /home/claude/nihon-src
python3 /home/claude/nihon-src/restore.py
```
(내 컴퓨터에서 Claude Code로 작업할 때는 스크립트 안의 `/home/claude` 경로를 작업 폴더로 바꿔야 해요.)
- 마이리얼트립 인기 투어(사진 포함, 2026-12-13 사용자 요청): 할인 예약 '투어·체험' 탭(전체 탭 포함) 맨 위 `DEAL_MRT`(sitegen/deals_view.js) 11개, 6개 도시. 파트너 실험실 '상품 사진 모음'에 있는 상품만 넣어요(사진은 그 상품 소개에만, 그 상품 마이링크와 함께 써야 함, 후기 사진 금지). 사진은 상품 페이지 대표 사진(og:image, cloudfront)을 그대로 불러와요. 한국어에서만 보여요. 가격·별점은 적지 않아요. CSS는 patch_deals.py(.dlph·.dlimg).
  - 겹치는 투어 정리(2026-12-13 사용자 결정): 코스가 비슷한 Trip.com 투어는 한국어 할인 예약 투어 탭에서 숨김(DEAL_MRT의 dup: fuji·kamakura·arashiyama·yufuin·biei·otaru·kouri·snorkel·shirakawago), 코스가 다르면 두 카드 모두 차이 설명(DEAL_MRT diff, DEAL_TRIP_DIFF: 나라·고베 ↔ 교토·나라). 다른 화면(첫 화면 배너·일정 광고)의 AD_T는 그대로.

- 네이버 여행 커넥트 패키지(2026-12-15): `sitegen/deals_view.js`의 DEAL_PKG(도시·naver.me 링크·상품 대표 사진 img·이름·설명). 할인 예약 '패키지 여행' 탭은 사진 카드, 추천 일정 상세에는 '이 지역 인기 패키지 여행'(itinPkg, 한국어만, 당일치기·이시가키·미야코·하코다테 제외)이 붙어요. 호출은 `i18n_work/patch_naverpkg.py`(html·pre·itin_view.js). 대가성 문구(DEAL_PKG_NOTE) 필수, 가격 숫자는 안 적어요. 투어·티켓 가이드 투어와 여기어때 패키지는 크리에이터 도구에서 '발급 대상 아님'. region_inject 뒤에는 patch_deals.py·patch_naverpkg.py도 다시 돌려 주세요.

- 라이브재팬 비교 후 고침(2026-12-25, 사용자 결정 A안): `i18n_work/patch_arealink.py`(html·pre·itin_view.js·itin_city.js, 여러 번 돌려도 안전, 번역 tr_68·zh_68·th_68). ① 지역 버튼(.area, 첫 화면·일본 전체·도시 화면, 쇼핑 '지역별로 보기')을 실제 주소가 있는 `<a href>`로(areaA, 클릭 동작은 그대로). ② 추천 일정 첫 화면 '도시별 한눈에 비교' 표(AREACMP·itinCompare, 일수는 ICITY_INFO.first 일정). ③ 장소 상세·추천 일정(도시·상세) 이동 경로 BreadcrumbList(bcItem·itinCrumb, '← 전체 일정' 링크를 대신함). 사용자가 광고 위치는 그대로 두기로 함. region_inject 뒤에 맨 마지막으로 다시 돌려 주세요.

- 여행 준비 '병원·약' 페이지(2026-12-25, 사용자 요청): `guide/medicine/`, 한국어만(다른 언어는 GUIDE.secs에서 빠져 탭·경로가 없고 index_rules로 hreflang도 뺌). 병원 가는 법(JNTO 의료기관 검색 링크)·일본에 약 가져갈 때·한국으로 가져올 때(6병·3개월분). `i18n_work/patch_medicine.py`(html·pre·guide_data.js·guide_view.js·index_rules.py, 여러 번 돌려도 안전). 약사법 제68조 6항 때문에 처방약 제품 이름·구매 방법·가격·병원 이름은 넣지 않아요. guide_emit·region_inject 뒤에 다시 돌려 주세요.
- 숙소 최저가 검색창 + 마이리얼트립 '일본 인기 투어' 배너(2026-12-25, 사용자 요청: govietnam.org와 같은 모양): `i18n_work/patch_hsbox.py`(html·pre·stay_view.js·deals_view.js, patch_mrtbanner.py 다음에, 여러 번 돌려도 안전). 검색창은 kr.trip.com/hotels/list로 도시·날짜·성인 수를 넘기고 Trip.com 사이트 'gonihontrip'(SID 338752058, trip_sub1=gonihon_box). 도시 ID 10곳은 스크립트 주석. 투어 배너는 마이리얼트립 다이나믹 배너 id 927(상품 직접 선택 '일본 인기 투어 10', carousel, 너비는 자리 폭). 자리: 첫 화면 맨 위(검색창+투어), 숙소 전체·도시·동네 페이지 제목 아래(검색창), 할인 예약 숙소 맨 위(검색창)·투어 탭 맨 위(투어 배너). 한국어만. region_inject·patch_stay·patch_deals 뒤에 다시 돌려 주세요.
- Trip.com 사이트 코드 통일(2026-12-25, 사용자 요청): 모든 Trip.com 링크를 gonihontrip(SID 338752058)으로. 도시별 호텔 버튼은 단축 링크 대신 kr.trip.com/hotels/list?city=ID(영어 페이지는 tripU()가 www.trip.com 영어·USD로). `i18n_work/patch_tripsid.py`(patch_tripad.py·patch_adbanner.py 원본도 같이 고쳐서 다시 돌려도 유지).
- 마이리얼트립 인기 상품·일정 연결(2026-12-25, 사용자 요청, i18n_work/patch_mrthot.py): 파트너 실험실 판매순 상품 15개(MRT_HOT, 마이링크)를 할인 예약 어트랙션 탭(입장권·교통 패스)·투어 탭(인기 투어 더 보기)과 추천 일정 날짜별 "이날 쓰기 좋은 티켓·투어"(첫날 공항 열차, 장소별 MRT_HOT_SPOT)에 연결. 한국어만, 사진·가격 없음, 수수료 문구 함께. patch_hsbox.py 다음에 실행.
- 트립닷컴 인기 호텔(2026-12-25, 사용자 요청, i18n_work/patch_triphot.py): 도시별 Trip.com 호텔 페이지 FAQ "가장 인기있는 호텔"(TRIP_HOT, 상세 페이지+SID 338752058) → 할인 예약 숙소 탭 아래 + 추천 일정 "이 일정에 묵기 좋은 인기 호텔". 한국어만, 가격·평점 없음. patch_mrthot.py 다음에 실행.
- 홋카이도 겨울 보강(2026-12-25, 사용자 요청): `i18n_work/hk_winter.py`(7개 언어 글·출처·날짜) + `i18n_work/patch_hkwinter.py`(html·pre·itin_view.js·itin_city.js, 여러 번 돌려도 안전, 번역 tr/zh/th_hkwinter.tsv). 겨울 축제 10개·관광지 3곳(노보리베쓰·비에이 크리스마스트리 나무·삿포로 국제 스키장) 추가, 눈축제 등 날짜는 2026~27년 겨울 공식 날짜(다음 겨울엔 hk_winter.py 날짜부터 고치기), 새 일정 sapporo-winter-3n4d·sapporo-snowfes-3n4d, 겨울 투어(AD_T bieiwinter·shikotsu·sapporoski는 patch_adbanner.py). 순서: patch_festmore·patch_itinwhy·patch_adbanner·patch_deals·patch_mrthot 다음, 그 뒤 patch_festurl·patch_photos. region_inject 뒤에 다시 돌려 주세요.
- 클룩 인기 상품(2026-12-25, 사용자 요청, i18n_work/patch_klook.py): klook.com/ko 도시별 인기 목록 중 사이트에 없던 19개(KLOOK, aid=150228) → 할인 예약 어트랙션·투어 탭 + 추천 일정 '근처에서 할 만한 것'. 한국어만, 클룩 사진·글 사용 금지 규정 때문에 사진 없이 직접 쓴 설명만, 가격·평점 없음. patch_triphot.py 다음에 실행.
- 여행 추천(첫 화면) '계절별로 많이 가는 지역'(2026-12-25, 사용자 요청): 계절 버튼 4개 + 내용 버튼 3개(인기 지역·관광지/축제/붐비는 달), 고른 칸만 보임. 한국어만. 데이터·화면 `sitegen/popular_view.js`(POP: 관광청 숙박여행통계 2025 확정값, 2027년 축제 날짜는 끝나는 날이 지나면 평소 시기로 자동 전환), 붙이는 스크립트 `i18n_work/patch_popular.py`(html·pre, 여러 번 돌려도 안전). region_inject 뒤에 다시 돌려 주세요. '붐비는 달'은 숫자 없이 혼잡(그 지역 한 달 평균의 110% 이상)·보통(90~109%)·원활(90% 미만) 세 단계로만 표시(사용자 요청, 기준은 POPLV).
- 2027년 벚꽃 일정(2026-12-26, 사용자 요청): `i18n_work/sakura.py`(7개 언어 글·출처·날짜) + `i18n_work/patch_sakura.py`(html·pre, 여러 번 돌려도 안전, 번역 tr/zh/th_sakura.tsv). 새 일정 tokyo-sakura-3n4d·osaka-kyoto-sakura-3n4d·fukuoka-sakura-2n3d, 토롯코 새 차량 요금(SPOT_INFO.s_torokko). 투어 연결은 patch_adbanner.py의 ITIN. 개화 예상일은 2026-12-17 1차 예상이라 새 예상(2027-01-05~)과 축제 날짜가 나오면 sakura.py를 고치고 다시 돌리기. 순서: patch_itinwhy·patch_adbanner·patch_hkwinter 다음. region_inject 뒤에 다시 돌려 주세요.
