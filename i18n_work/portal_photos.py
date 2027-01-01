# 새 디자인용 사진 보강: 시안에서 고른 위키미디어 파일을 photo_static.json 에 넣고 patch_photos.py 를 다시 돌려요.
import time,json,hashlib,urllib.parse,subprocess,re
from concurrent.futures import ThreadPoolExecutor
W='/home/claude'
js=open('/mnt/project-files/portal-design/site/photos.js',encoding='utf-8').read()
PH=json.loads(js[js.index('{'):js.rindex('}')+1]); S=json.load(open(W+'/site/photo_static.json',encoding='utf-8'))
NEW='f_yukitouro f_hakodate_fw f_beppu_hatto f_usokae f_hiro_food f_tomamu f_yumatsuri f_kankan f_bluecanal p_ujiomotesando yosakoi jidai tsunahiki dezome f_itoman_hare s_hozenji s_hokudai k_kanamaruza f_jakoten motomachi yachimun'.split()
def go(k):
    time.sleep(4)
    _,a,l,f,_x=PH[k]; n=f.replace(' ','_'); h=hashlib.md5(n.encode()).hexdigest(); q=urllib.parse.quote(n)
    for u in (f'https://thumb.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/960px-{q}',f'https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{q}'):
        c=subprocess.run(['curl','-s','-o','/dev/null','-w','%{http_code}','-A','Mozilla/5.0',u],capture_output=True,text=True).stdout
        if c=='429': break
        if c=='200': return k,{'src':u,'file':f,'artist':a,'license':l,'commons':True}
    return k,c
with ThreadPoolExecutor(1) as ex: R=list(ex.map(go,[k for k in NEW if k not in S or S[k]['file']!=PH[k][3]]))
for k,v in R:
    if isinstance(v,dict): S[k]=v; print(k,v['src'][:22])
    else: print('FAIL',k,v)
json.dump(S,open(W+'/site/photo_static.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
