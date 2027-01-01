#!/usr/bin/env python3
"""2027-01-01 점검 고침 (2027-01-01, 사용자 승인): 같은 id(s_sumiyoshi)를 쓰던 두 신사를 나누고 틀린 사진 4장을 바꿈.
- 후쿠오카 스미요시 신사 = s_sumiyoshi 그대로, 오사카 스미요시 다이샤 = s_sumiyoshitaisha (주소 place/s-sumiyoshitaisha/).
  오사카 쪽이 후쿠오카 좌표·안내로, 후쿠오카 쪽이 오사카 사진·참배 시간으로 나오던 문제.
- 사진: 추라우미(로고)·텐진(지도 그림)·우에노 벚꽃(히메지성)·베니이모 타르트(생 참마).
여러 번 돌려도 안전. region_inject.py 뒤에 다시 돌리고, 이어서 patch_photos.py 를 돌려 주세요."""
import json, re
W = '/home/claude'; O, N = 's_sumiyoshi', 's_sumiyoshitaisha'
def sub(f, pairs):
    s = open(f, encoding='utf-8').read(); n = 0
    for a, b in pairs:
        if b in s: continue
        assert s.count(a) == 1, (f, a, s.count(a)); s = s.replace(a, b); n += 1
    open(f, 'w', encoding='utf-8').write(s); print('ok', f, n)
sub(f'{W}/tabishiori.html', [
  (f'{{"id": "{O}", "type": "spot", "city": "osaka"', f'{{"id": "{N}", "type": "spot", "city": "osaka"'),
  (f'"{O}": ["Sumiyoshi-taisha"]', f'"{N}": ["Sumiyoshi-taisha"]'),
  (f'"{O}": {{"f": "F", "h": [["6:00", "17:00", 0, [4, 9]]', f'"{N}": {{"f": "F", "h": [["6:00", "17:00", 0, [4, 9]]')])
sub(f'{W}/i18n_work/region_fuji_kyoto.py', [(f'("{O}", "shinsekai"', f'("{N}", "shinsekai"'), (f'{{"{O}": {{"f": "F"', f'{{"{N}": {{"f": "F"')])
for g in (f'{W}/site/geo.js', f'{W}/geo.js'): sub(g, [(f'"{O}": [33.5862, 130.4138]', f'"{N}": [34.6126, 135.493]')])
T = 'https://thumb.wikimedia.org/wikipedia/commons/thumb/'
p = f'{W}/site/photo_static.json'; raw = open(p, encoding='utf-8').read(); d = json.loads(raw)
if N not in d: d[N] = d.pop(O)
def ph(k, src, file, artist, lic): d[k] = {"src": src, "file": file, "artist": artist, "license": lic, "commons": True}
ph('churaumi', T + '0/00/Whale_shark_at_Churauma_Aquarium%2C_Okinawa.jpg/960px-Whale_shark_at_Churauma_Aquarium%2C_Okinawa.jpg', 'Whale shark at Churauma Aquarium, Okinawa.jpg', 'Mokkie', 'CC BY-SA 3.0')
ph('hanami', T + '2/29/Ueno-Park.JPG/960px-Ueno-Park.JPG', 'Ueno-Park.JPG', 'Ukiyoe', 'Public domain')
d['tenjin'] = dict(d['s_tenjinchika'])
from urllib.parse import quote
b = 'JP 日本 Japan 沖繩 OKINAWA 那霸 Naha 國際通 Kokusai-dori shop 御菓子御殿 おかしごてん Okashigoten food January 2025 R12S 22.jpg'; q = quote(b.replace(' ', '_'))
ph('beniimo', f'{T}a/ae/{q}/960px-{q}', b, 'Naha Mama Pavilionz', 'CC0')
open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=0) if raw.startswith('{\n"') else json.dumps(d, ensure_ascii=False, indent=1)); print('photos', len(d))
