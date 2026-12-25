# Trip.com 링크를 gonihontrip 사이트 코드(SID 338752058)로 통일 (2026-12-25, 사용자 요청)
# 전에는 japanadviser.org 사이트 코드(SID 335739587)로 만든 단축 링크·파라미터였어요. 단축 링크 대신 호텔 목록 주소에 코드를 직접 붙여요.
# 영어 페이지에서는 tripU()가 www.trip.com 영어·USD 주소로 바꿔요. html·pre·stay_view.js·deals_view.js·patch_tripad.py·patch_adbanner.py. 여러 번 돌려도 안전.
W = '/home/claude'
H = lambda i: f'https://kr.trip.com/hotels/list?city={i}&Allianceid=11318805&SID=338752058&trip_sub1=gonihon_city'
R = [("https://www.trip.com/t/30BKzQBdAX2", H(228)), ("https://www.trip.com/t/VfjGSLDdAX2", H(219)), ("https://www.trip.com/t/jVdM5pDdAX2", H(734)),
     ("https://www.trip.com/t/SLSPyREdAX2", H(360)), ("https://www.trip.com/t/nk7WKaFdAX2", H(641)), ("https://www.trip.com/t/frLQ2FGdAX2", H(248)),
     ("Allianceid=11318805&SID=335739587&trip_sub1=gonihontrip&trip_sub3=P21198942", "Allianceid=11318805&SID=338752058&trip_sub1=gonihontrip"),
     ("Allianceid=11318805&SID=335739587&trip_sub1=&trip_sub3=P21198942", "Allianceid=11318805&SID=338752058&trip_sub1=gonihontrip"),
     ('/* 동네 페이지: 동네 키 → 보여 줄 링크 이름', '/* 영어 페이지는 www.trip.com 영어·USD로 */\nconst tripU = u => ((window.I18N&&window.I18N.lang)||"ko")==="en" ? u.replace("https://kr.trip.com/","https://www.trip.com/")+"&locale=en-US&curr=USD" : u;\n/* 동네 페이지: 동네 키 → 보여 줄 링크 이름'),
     ('<a class="btn tpbtn" href="${u}"', '<a class="btn tpbtn" href="${tripU(u)}"'),
     ('.map(([c,n,u])=>dealA(u,', '.map(([c,n,u])=>dealA(typeof tripU==="function"?tripU(u):u,')]
for fn in ['tabishiori.html','i18n_work/backup/tabishiori.pre.html','sitegen/stay_view.js','sitegen/deals_view.js','i18n_work/patch_tripad.py','i18n_work/patch_adbanner.py']:
    p=f'{W}/{fn}'; s=open(p,encoding='utf-8').read(); o=s
    for a,b in R:
        if a.startswith('Allianceid') or b not in s: s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s); print(fn, s!=o)
