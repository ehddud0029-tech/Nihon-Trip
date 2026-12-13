#!/usr/bin/env python3
"""모바일 글자 잘림·칸 넘침 고치기 (2026-12-13). html과 backup pre에 같이 적용, 다시 돌리면 블록만 교체."""
import re
CSS = """/*MOBFIX_BEGIN*/
.dcard dl{grid-template-columns:auto minmax(0,1fr)}
.dcard dd{min-width:0;overflow-wrap:anywhere}
.dcard .dnote{white-space:normal}
@media (max-width:640px){
.brief .rt{white-space:normal}
.isn b,.isn small{white-space:normal;overflow:visible;text-overflow:clip}
.ieat .ieatc{grid-template-columns:minmax(0,1fr) auto 10px;row-gap:1px}
.ieat .ieatc b{grid-column:1;grid-row:1;min-width:0;overflow-wrap:anywhere}
.ieat .ieatc em{grid-column:2;grid-row:1}
.ieat .ieatc i{grid-column:3;grid-row:1/span 2}
.ieat .ieatc span{grid-column:1/3;grid-row:2;white-space:normal;overflow:visible;text-overflow:clip}
.card .meta .feeb{white-space:normal;overflow:visible;text-overflow:clip;max-width:100%}
.dph figcaption{white-space:normal;text-align:right}
.gcredit,.gift .gcredit{white-space:normal;overflow:visible;text-overflow:clip}
}
@media (max-width:400px){
.top .wrap{gap:8px}
.brand{gap:8px}
.brand b{font-size:17px}
.langbtn{padding:8px 7px;gap:4px}
.savedbtn{padding:8px 8px;gap:5px}
}
@media (max-width:350px){
.brand>span:not(.seal){display:none}
}
/*MOBFIX_END*/
"""
for f in ['/home/claude/tabishiori.html', '/home/claude/i18n_work/backup/tabishiori.pre.html']:
    s = open(f, encoding='utf-8').read()
    s = re.sub(r'/\*MOBFIX_BEGIN\*/.*?/\*MOBFIX_END\*/\n', '', s, flags=re.S)
    i = s.index('</style>')
    s = s[:i] + CSS + s[i:]
    open(f, 'w', encoding='utf-8').write(s)
    print('ok', f)
