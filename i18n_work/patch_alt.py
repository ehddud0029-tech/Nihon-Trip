# 이미지 alt 채우기(2026-12-05, 네이버 서치어드바이저 'Alt 속성 누락' 1.1천): 지도·일정 작은 사진, 장소 카드 배경 사진, 교통카드 사진.
# html·backup pre에 같이 적용, 여러 번 돌려도 안전.
W='/home/claude'
R=[
 ('''<img src="${esc(smallImg(ph.src))}" alt="" loading="lazy" decoding="async"''',
  '''<img src="${esc(smallImg(ph.src))}" alt="${esc(x.name||(byId(x.id)||{}).name||"")}" loading="lazy" decoding="async"'''),
 ('''<img class="bg" src="${esc(PHOTO[it.id].src)}" alt="" aria-hidden="true"''',
  '''<img class="bg" src="${esc(PHOTO[it.id].src)}" alt="${esc(it.name||"")}" aria-hidden="true"'''),
 ('''${ic.img?`<img src="${ic.img}" alt="" loading="lazy"''',
  '''${ic.img?`<img src="${ic.img}" alt="${esc(ic.name)}" loading="lazy"'''),
]
for fn in (f'{W}/tabishiori.html', f'{W}/i18n_work/backup/tabishiori.pre.html'):
    s=open(fn,encoding='utf-8').read()
    for a,b in R:
        if a in s: s=s.replace(a,b)
    assert 'alt=""' not in s, (fn, s.count('alt=""'))
    open(fn,'w',encoding='utf-8').write(s); print('ok',fn)
