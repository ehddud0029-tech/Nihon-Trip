# 여행 추천(첫 화면)의 '계절별로 많이 가는 지역' 칸(2026-12-25 사용자 요청: 여행 추천에 넣고, 버튼으로 나눠 보기). 한국어만.
# 내용·화면은 sitegen/popular_view.js(POP·popularBox). html·pre에 같이, 여러 번 돌려도 안전. region_inject 뒤에 다시 돌려 주세요.
W = '/home/claude'
JS = open(f'{W}/sitegen/popular_view.js', encoding='utf-8').read().strip()
CSS = '''/*POPCSS_BEGIN*/
.brief.ball .popbox div{padding:0}
.brief.ball .popbox dt::before{content:"📅"}
.popbox [hidden]{display:none!important}
.popseas{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin:12px 0 10px}
.popseas button{display:flex;flex-direction:column;align-items:center;gap:2px;font:inherit;padding:10px 4px;border:1px solid var(--line);border-radius:10px;background:var(--surface);color:var(--ink);cursor:pointer}
.popseas b{font-size:17px;color:var(--c)}
.popseas small{font-size:12.5px;color:var(--ink-2)}
.popseas button[aria-pressed="true"]{border-color:var(--c);background:color-mix(in srgb,var(--c) 14%,var(--surface))}
.poptabs{display:flex;gap:4px;border-bottom:1px solid var(--line);margin-bottom:14px}
.poptabs button{font:inherit;font-size:15px;font-weight:600;padding:10px 12px;border:0;border-bottom:3px solid transparent;margin-bottom:-1px;background:none;color:var(--ink-2);cursor:pointer;white-space:nowrap}
.poptabs button[aria-pressed="true"]{color:var(--shu);border-bottom-color:var(--shu)}
.popseas button:focus-visible,.poptabs button:focus-visible{outline:2px solid var(--ai);outline-offset:2px}
.popnote{margin:8px 0;font-size:13px;line-height:1.65;color:var(--ink-2)}
.popnote a{color:inherit}
.popheat{width:100%;border-collapse:separate;border-spacing:2px;table-layout:fixed;font-size:13px;font-variant-numeric:tabular-nums}
.popheat thead th{font-weight:600;color:var(--ink-2);padding:4px 0;text-align:center}
.popheat thead th i{font-style:normal}
.popheat thead th.now{color:var(--shu);font-weight:800}
.popheat th:first-child{width:104px;text-align:left}
.popheat tbody th{font-size:14.5px;line-height:1.3;white-space:nowrap}
.popheat td{position:relative;height:38px;text-align:center;border-radius:4px;font-weight:600}
.poplv{list-style:none;display:flex;flex-wrap:wrap;gap:6px 18px;margin:0 0 10px;padding:0;font-size:13.5px;color:var(--ink-2)}
.poplv li{display:flex;align-items:center;gap:6px}
.poplv b{color:var(--ink)}
.poplv i{width:18px;height:18px;border-radius:4px}
.lv-hi{background:#C4452C;color:#fff}
.lv-mid{background:#F3D58A;color:#4A3500}
.lv-lo{background:#DCEBDD;color:#2F5A3A}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .lv-mid{background:#8A6A1E;color:#fff}:root:not([data-theme="light"]) .lv-lo{background:#24382B;color:#A9CDB1}}
:root[data-theme="dark"] .lv-mid{background:#8A6A1E;color:#fff}
:root[data-theme="dark"] .lv-lo{background:#24382B;color:#A9CDB1}
.popareas{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:10px}
.popareas article{display:flex;flex-direction:column;gap:6px;border:1px solid var(--line);border-radius:10px;padding:14px}
.popareas article>b{font-size:17px}
.popareas p{margin:0;font-size:14px;line-height:1.6;word-break:keep-all}
.popareas p+p{color:var(--ink-2)}
.popchips{display:flex;flex-wrap:wrap;gap:6px;margin-top:4px}
.popchips a{font-size:13px;line-height:1.4;border:1px solid var(--line);border-radius:999px;padding:5px 11px;color:var(--ink);text-decoration:none}
.popchips a:hover{border-color:var(--c);color:var(--c)}
.popgo{margin-top:auto;padding-top:6px;font-size:13.5px;font-weight:700;color:var(--shu);text-decoration:none}
.popfests{list-style:none;margin:0;padding:0}
.popfests li{border-top:1px solid var(--line)}
.popfests a{display:grid;grid-template-columns:230px minmax(0,1fr);gap:12px;padding:10px 2px;text-decoration:none;color:var(--ink);font-size:14.5px;line-height:1.5}
.popfests a:hover b{color:var(--c)}
.pfw{color:var(--ink-2);word-break:keep-all}
.pfn small{color:var(--ink-2);font-size:13px}
.pfn em{display:block;font-style:normal;font-size:13.5px;color:var(--ink-2)}
.popmon{margin:10px 0 0;font-size:13.5px;color:var(--ink-2)}
.popmon a{display:inline-block;margin-left:6px;padding:4px 8px;color:var(--shu);font-weight:700;text-decoration:none}
@media (max-width:640px){
.poptabs button{font-size:14px;padding:10px 8px}
.popseas{gap:6px}.popseas small{font-size:11px}
.popheat td{height:34px;border-radius:3px}.popheat td span{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
.poplv{flex-direction:column;gap:5px}
.popheat{border-spacing:1px}
.popheat th:first-child{width:70px}
.popheat thead th{font-size:11.5px}.popheat thead th i{display:none}
.popheat tbody th{font-size:13px}
.popfests a{grid-template-columns:1fr;gap:1px}
}
@media (max-width:360px){.poptabs{gap:0}.poptabs button{font-size:13px;padding:10px 5px}.popheat thead th{font-size:10px}.popheat th:first-child{width:60px}}
/*POPCSS_END*/'''
OLD = '<dd class="sub">이름을 누르면 자세히 볼 수 있어요</dd></div>${typeof adMonth==="function"?adMonth(M):""}'
NEW = OLD.replace('</dd></div>$', '</dd></div>${popularBox(M)}$')
def block(s, b, e, new, before):
    if b in s:
        i = s.index(b); return s[:i] + new + s[s.index(e, i) + len(e):]
    i = s.index(before); return s[:i] + new + '\n' + s[i:]
for fn in [f'{W}/tabishiori.html', f'{W}/i18n_work/backup/tabishiori.pre.html']:
    s = open(fn, encoding='utf-8').read()
    if NEW not in s:
        assert s.count(OLD) == 1, fn
        s = s.replace(OLD, NEW)
    assert s.count('\nfunction setNav(){') == 1, fn
    s = block(s, '/*POPULAR_BEGIN*/', '/*POPULAR_END*/', JS, 'function setNav(){')
    s = block(s, '/*POPCSS_BEGIN*/', '/*POPCSS_END*/', CSS, '</style>')
    open(fn, 'w', encoding='utf-8').write(s); print('ok', fn)
