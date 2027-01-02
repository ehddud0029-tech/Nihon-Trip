#!/usr/bin/env python3
"""사진 2~3장 슬라이드 (2027-01-02, 사용자 요청): 2.5초마다 다음 사진.
- 추가 사진: site/photo_more.json (장소 id 또는 "drink:술 이름" -> [[파일, 해시2, 저작자, 라이선스]], 위키미디어 공용, 눈으로 확인하고 고름)
- 추천 일정 카드는 그 일정에서 들르는 다른 곳 사진, 마이리얼트립 투어는 그 상품 페이지의 상품 사진(공급사 제공, 후기 사진 아님).
- 움직임은 photoslide.js, 모양은 photoslide.css.
html·pre·deals_view.js·drink_view.js에 적용, 여러 번 돌려도 안전.
patch_photos·patch_deals·patch_drink·patch_portal·region_inject 뒤에 다시 돌려 주세요."""
import json, os, re
W = '/home/claude'; D = os.path.dirname(os.path.abspath(__file__)); rd = lambda p: open(p, encoding='utf-8').read()
FILES = [f'{W}/tabishiori.html', f'{W}/i18n_work/backup/tabishiori.pre.html']
MORE = json.load(open(f'{W}/site/photo_more.json', encoding='utf-8'))
CSS = '/*PHSLIDECSS_BEGIN*/\n' + rd(f'{D}/photoslide.css').strip() + '\n/*PHSLIDECSS_END*/\n'
JS = '/*PHSLIDE_BEGIN*/\nconst PHOTO_MORE = ' + json.dumps(MORE, ensure_ascii=False, separators=(',', ':')) + ';\n' + rd(f'{D}/photoslide.js').strip() + '\n/*PHSLIDE_END*/\n'
# 마이리얼트립 투어 11개: 상품 페이지 대표 사진 묶음에서 고른 2장 (2027-01-02 확인)
MRT = {
 '1E5hN65': '2025/08/21/FZGn/NiCaPJv3Ey.jpg|2024/11/27/D2Ux/G1s12oFeFH.jpg',
 '1E5i6d2': '2026/08/20/6bbd/lcmaNBjiMr.jpg|2026/02/09/rO7b/85NK6be0qR.jpg',
 '1E5i863': '2024/07/02/0aFy/JSJQStcxVv.jpg|2024/07/02/NsVh/Nl0ITzz7Wb.jpg',
 '1E5i914': '2024/05/22/eLEg/BX9uKJHPIo.jpg|2024/05/22/hKz5/j1I3frsglA.jpg',
 '1E5iFa3': '2024/05/22/9elG/5yYsgQnBEZ.jpg|2024/05/22/uO7w/aqAFM3y401.jpg',
 '1E5iG9e': '2026/03/18/izKh/gnNDhylU90.png|2025/05/14/lQQ9/miy7EjM5ll.jpg',
 '1E5iH9e': '2026/09/30/eR9G/ntosB75edP.jpg|2026/09/30/WVny/hSi8l2mik4.jpg',
 '1E5iI44': '2024/05/22/5aKo/MwteKPcYRI.jpg|2026/12/09/4674/aktM8k3nTp.jpg',
 '1E5iLe2': '2026/11/16/8Nr7/OuGXczgBa2.jpg|2024/05/22/SPM2/9Z6dXOcvPE.jpg',
 '1E5iMa9': '2024/09/09/EmH7/ycBAmnPVep.jpg|2024/09/09/H0g3/jorxhoapoK.jpg',
 '1E5iN20': '2024/12/10/CMcp/tWKlujTJZQ.jpg|2024/12/10/Km2M/LmJSHMQybz.jpg',
}
def swap(s, a, b, must=True):
    if b in s: return s
    assert s.count(a) == 1 or not must, (a[:60], s.count(a))
    return s.replace(a, b)
def deals(s):
    s = re.sub(r',more:"[^"]*"(?=, )', '', s)
    for k, v in MRT.items():
        s, n = re.subn(r'(u:"https://myrealt\.rip/%s"(?:, dup:\[[^\]]*\])?, img:"[^"]+")' % k, lambda m: m.group(1) + f',more:"{v}"', s); assert n == 1, (k, n)
    return swap(s, 'dealA(p.u, `<img class="dlimg" src="${MRT_IMG}${p.img}" alt="${esc(p.n)}" loading="lazy" decoding="async" referrerpolicy="no-referrer"><span class="dlbody">',
      'dealA(p.u, `<span class="dlpics"${p.more?` data-sls="${p.more.split("|").map(x=>MRT_IMG+x+"?width=480").join("|")}"`:""}><img class="dlimg" data-ph="mrt" src="${MRT_IMG}${p.img}" alt="${esc(p.n)}" loading="lazy" decoding="async" referrerpolicy="no-referrer"></span><span class="dlbody">')
def drink(s):
    s = swap(s, '<figure class="dph"><img src="${esc(ph.src)}"', '<figure class="dph"><img data-ph="drink:${esc(v.n)}" src="${esc(ph.src)}"')
    return swap(s, 'decoding="async"><figcaption><a href="https://commons.wikimedia.org/wiki/File:${encodeURIComponent(ph.file.replace(/ /g,"_"))}" target="_blank" rel="noopener">사진</a> <span class="notranslate">${esc(ph.artist)} · ${esc(ph.license)}</span></figcaption>',
      'decoding="async"><figcaption class="slcs"><span class="slc on"><a href="https://commons.wikimedia.org/wiki/File:${encodeURIComponent(ph.file.replace(/ /g,"_"))}" target="_blank" rel="noopener">사진</a> <span class="notranslate">${esc(ph.artist)} · ${esc(ph.license)}</span></span>${(PHOTO_MORE["drink:"+v.n]||[]).map(m=>`<span class="slc"><a href="${phPage(m)}" target="_blank" rel="noopener">사진</a> <span class="notranslate">${esc(m[2])} · ${esc(m[3])}</span></span>`).join("")}</figcaption>')
for f in FILES:
    s = rd(f)
    s = re.sub(r'/\*PHSLIDECSS_BEGIN\*/.*?/\*PHSLIDECSS_END\*/\n', '', s, flags=re.S)
    s = re.sub(r'/\*PHSLIDE_BEGIN\*/.*?/\*PHSLIDE_END\*/\n', '', s, flags=re.S)
    i = s.index('</style>'); s = s[:i] + CSS + s[i:]
    a = 'if(ROUTED) readPath();\nelse {'; assert s.count(a) == 1, f
    s = s.replace(a, JS + a)
    s = swap(s, 'const imgTag = id => PHOTO[id] ? `<img src=', 'const imgTag = id => PHOTO[id] ? `<img data-ph="${esc(id)}" src=')
    s = s.replace('<div class="credit">사진:${esc(PHOTO[it.id].artist', '<div class="credit">사진: ${esc(PHOTO[it.id].artist')  # 띄어쓰기가 있어야 외국어에서 번역돼요
    s = swap(s, '<div class="gcredit">사진: ${esc(PHOTO[x.id].artist||"")}${PHOTO[x.id].license?" · "+esc(PHOTO[x.id].license):""} · <a href="https://commons.wikimedia.org/wiki/File:${encodeURIComponent(PHOTO[x.id].file)}" target="_blank" rel="noopener">위키미디어 공용</a></div>',
      '<div class="gcredit slcs"><span class="slc on">사진: ${esc(PHOTO[x.id].artist||"")}${PHOTO[x.id].license?" · "+esc(PHOTO[x.id].license):""} · <a href="https://commons.wikimedia.org/wiki/File:${encodeURIComponent(PHOTO[x.id].file)}" target="_blank" rel="noopener">위키미디어 공용</a></span>${(PHOTO_MORE[x.id]||[]).map(m=>`<span class="slc">사진: ${esc(m[2])} · ${esc(m[3])} · <a href="${phPage(m)}" target="_blank" rel="noopener">위키미디어 공용</a></span>`).join("")}</div>')
    s = swap(s, 'target="_blank" rel="noopener">사진 원본 ↗</a></div>`:""}`;\n}', 'target="_blank" rel="noopener">사진 원본 ↗</a></div>${moreCredit(it.id)}`:""}`;\n}')
    s = drink(deals(s))
    open(f, 'w', encoding='utf-8').write(s); print('ok', f, len(MORE))
for n, fn in (('deals_view.js', deals), ('drink_view.js', drink)):
    p = f'{W}/sitegen/{n}'; s = fn(rd(p)); open(p, 'w', encoding='utf-8').write(s); print('ok', n)
