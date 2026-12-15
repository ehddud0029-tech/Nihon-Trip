# 추천 일정 상세에 '이 지역 인기 패키지 여행'(네이버 여행 커넥트, 사진 카드) 붙이기 (2026-12-15, 사용자 요청).
# 화면 함수 itinPkg는 sitegen/deals_view.js(DEALS 블록, patch_deals.py가 넣음). 여기선 호출만 html·backup pre·itin_view.js에 넣어요. 여러 번 돌려도 안전.
W = '/home/claude'
A = '${typeof itinAds==="function"?itinAds(c):""}'
B = A + '${typeof itinPkg==="function"?itinPkg(c):""}'
for fn in (f'{W}/tabishiori.html', f'{W}/i18n_work/backup/tabishiori.pre.html', f'{W}/sitegen/itin_view.js'):
    s = open(fn, encoding='utf-8').read()
    if B not in s:
        assert s.count(A) == 1, fn
        s = s.replace(A, B); open(fn, 'w', encoding='utf-8').write(s)
    print('ok', fn)
