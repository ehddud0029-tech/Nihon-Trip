# 장소마다 위키미디어 공용의 추가 사진 후보를 모으고 눈으로 확인할 모음 그림을 만들어요 (GitHub Actions에서 실행)
import json,time,urllib.request,urllib.parse,re,html,io,os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
UA='photo-candidate-fetch/1.0'
def get(url,n=3):
    for k in range(n):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':UA}),timeout=20) as r: return r.read()
        except Exception as e: err=e; time.sleep(1.5*(k+1))
    print('fail',url[:120],err); return b''
def api(base,**p):
    for k in range(3):
        b=get(base+'?'+urllib.parse.urlencode(dict(p,format='json',formatversion='2')))
        try: j=json.loads(b)
        except Exception: continue
        if 'error' in j: print('apierr',j['error'].get('code')); time.sleep(2); continue
        return j.get('query',{})
    return {}
C='https://commons.wikimedia.org/w/api.php'
strip=lambda s: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',s or ''))).strip()
II=dict(prop='imageinfo',iiprop='url|size|mime|extmetadata',iiurlwidth=250,iiextmetadatafilter='Artist|LicenseShortName|ImageDescription|Categories|DateTimeOriginal')
BAD=re.compile(r'map|logo|plan|diagram|icon|svg|route|地図|路線|interior plan|ticket|sign|stamp|poster|flag|portrait|ukiyo|painting|print|edo|1[89]\d\d|hiroshige|hokusai|満員|toilet|QR|model|figure|manhole|マンホール',re.I)
def pick(p):
    ii=(p.get('imageinfo') or [{}])[0]; m=ii.get('extmetadata') or {}
    if not ii: return None
    g=lambda k: strip((m.get(k) or {}).get('value'))
    return {'file':p['title'][5:],'thumb':ii.get('thumburl'),'w':ii.get('width',0),'h':ii.get('height',0),'mime':ii.get('mime'),'artist':g('Artist')[:80],'license':g('LicenseShortName'),'desc':g('ImageDescription')[:200],'cats':g('Categories'),'date':g('DateTimeOriginal')[:10]}
SKIP=re.compile(r'^(Files|Photographs? |Images |Taken |Quality|Featured|Valued|Uploaded|Self|CC|Flickr|Panoramio|Pages|Media|\d{4}|.* in \d{4}|\d{4} in|.*(photographs|taken|by User|by Canon|by Nikon|with ).*)',re.I)
def ok(c):
    return c and c['mime']=='image/jpeg' and c['w']>=1000 and 1.15<=c['w']/max(c['h'],1)<=2.1 and re.match(r'(CC0|CC BY|Public domain|PD)',c['license'] or '') and 'NC' not in c['license'] and not BAD.search(c['file'])
def one(a):
    k,x=a; pool={}
    def add(pages,why,w):
        for p in pages or []:
            c=pick(p)
            if ok(c) and c['file']!=x['file']:
                o=pool.setdefault(c['file'],dict(c,why=[],s=0))
                if why not in o['why']: o['why'].append(why); o['s']+=w
    q=api(C,action='query',titles='File:'+x['file'],prop='categories',clshow='!hidden',cllimit=30)
    cats=[c['title'][9:] for p in q.get('pages',[]) for c in p.get('categories',[])]
    cats=[c for c in cats if not SKIP.match(c)][:5]
    for c in cats:
        r=api(C,action='query',generator='search',gsrsearch=f'incategory:"{c}" filetype:bitmap',gsrnamespace=6,gsrlimit=30,**II); add(r.get('pages'),'c:'+c,2)
    term=x['jp'].split('（')[0] or x['name']
    if x['jp']:
        r=api(C,action='query',generator='search',gsrsearch=f'"{term}" filetype:bitmap',gsrnamespace=6,gsrlimit=20,**II); add(r.get('pages'),'q',2)
    for t in (x['wiki'] or (['ja:'+term] if x['jp'] else []))[:1]:
        l,t=(t.split(':',1) if re.match(r'[a-z]{2}:',t) else ('en',t))
        r=api(f'https://{l}.wikipedia.org/w/api.php',action='query',generator='images',titles=t,redirects=1,gimlimit=40,**II); add(r.get('pages'),'w',3)
    for o in pool.values():
        if term and term in o['file']: o['s']+=3
        elif term and (term in o['desc'] or term in o['cats']): o['s']+=1
        if re.search('Quality images|Featured pictures',o['cats']): o['s']+=2
        if o['w']<1600: o['s']-=1
        if (o['date'][:4] or '2015')<'2006': o['s']-=1
    out=[];art={};pre=set()
    for o in sorted(pool.values(),key=lambda o:-o['s']):
        kk=re.sub(r'[\d\W_]+','',o['file'].rsplit('.',1)[0].lower())[:22]
        if art.get(o['artist'],0)>=2 or kk in pre: continue
        art[o['artist']]=art.get(o['artist'],0)+1; pre.add(kk); o.pop('cats'); o['why']=o['why'][:3]; out.append(o)
        if len(out)>=6: break
    return k,{'cats':cats,'c':out}
import sys
SH=int(sys.argv[1]); IT=json.load(open('items.json',encoding='utf-8')); IT=dict(list(IT.items())[SH*60:SH*60+60]); T0=time.time()
with ThreadPoolExecutor(4) as ex: R=dict(ex.map(one,IT.items()))
os.makedirs('out',exist_ok=True)
json.dump(R,open(f'out/more{SH}.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
print('items',len(R),'with2',sum(len(v['c'])>=2 for v in R.values()),'zero',sum(not v['c'] for v in R.values()))
print('api sec',time.time()-T0)
import hashlib
def turl(f,w=250):
    n=f.replace(' ','_'); h=hashlib.md5(n.encode()).hexdigest(); q=urllib.parse.quote(n)
    return f'https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{w}px-{q}'
F=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',13)
def im(u):
    if not u: return None
    b=get(u,2)
    try: return Image.open(io.BytesIO(b)).convert('RGB')
    except Exception: return None
os.makedirs('out',exist_ok=True)
ks=list(IT); TW,TH=190,122; RW=TW*7
for n in range(0,len(ks),10):
    S=Image.new('RGB',(RW,10*(TH+20)),'white'); D=ImageDraw.Draw(S)
    jobs=[(r,c,u) for r,k in enumerate(ks[n:n+10]) for c,u in enumerate([turl(IT[k]['file'])]+[x['thumb'] for x in R[k]['c']])]
    with ThreadPoolExecutor(5) as ex: pics=list(ex.map(lambda j:im(j[2]),jobs))
    for (r,c,u),p in zip(jobs,pics):
        if p:
            p.thumbnail((TW-4,TH-2)); S.paste(p,(c*TW,r*(TH+20)+18))
    for r,k in enumerate(ks[n:n+10]):
        D.text((2,r*(TH+20)),f"[{k}] {IT[k]['name']} {IT[k]['jp']} ({IT[k]['area']})",fill='red',font=F)
    S.save(f'out/s{SH*6+n//10:02d}.jpg',quality=82)

print('all sec',time.time()-T0)
