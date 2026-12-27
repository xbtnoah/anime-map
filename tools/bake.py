# Builds places.json with ready English names.  python3 bake.py raw.json
# raw.json: {dev:[{id,jp,color,total,pts:[[id,name,lat,lon,episode,second,origin]]}], en:{id:[english title, popularity]}}
import json,re,math,collections,sys
import names as N
R=N.R;D=R['dev'];en=R['en']
TT=json.load(open('titles.json'))
nk=lambda s:re.sub(r'[\s・!！?？。、.,~～\-ー]','',__import__('unicodedata').normalize('NFKC',s)).lower()
TT=sorted([(nk(a),b) for a,b in TT],key=lambda x:-len(x[0]));got={t['en'] for t in D if t.get('en')}
HERO=json.loads(re.search(r'HERO=(\{.*?\});',open('../src/hero.js').read()).group(1))
for t in D:
    if not t.get('en'):
        n=nk(t['jp']);h=next((b for a,b in TT if a==n),None) or next((b for a,b in TT if len(a)>3 and n.startswith(a)),None)
        if h and h not in got:t['en']=h;got.add(h)
    e=en.get(str(t['id']))
    if e:
        t['en']=t.get('en') or e[0];t['pop']=e[1]
TIT={'CLANNAD':'Clannad','叛逆の物語':'Madoka Magica: Rebellion','始まりの物語':'Madoka Magica: Beginnings','メイドラゴンS':"Miss Kobayashi's Dragon Maid S",'負荷領域':'Steins;Gate: Load Region of Déjà Vu','プラスティック・メモリーズ':'Plastic Memories','レゼ篇':'Chainsaw Man: Reze Arc','3月のライオン 第2':'March Comes In Like a Lion 2','魔術の禁書目録Ⅱ':'A Certain Magical Index II','魔術の禁書目録Ⅲ':'A Certain Magical Index III','I.presage':"Fate/stay night: Heaven's Feel I",'III.spring':"Fate/stay night: Heaven's Feel III",'GOSICK':'Gosick','俯瞰風景':'The Garden of Sinners 1','殺人考察':'The Garden of Sinners 2','暗殺教室 第2':'Assassination Classroom 2','夢∞みた':'BanG Dream!','ゆめ∞みた':'BanG Dream! Yume Mita','超電磁砲 OVA':'A Certain Scientific Railgun OVA','銀の匙':'Silver Spoon','古見さん':"Komi Can't Communicate 2",'ゆるゆり さん':'YuruYuri 3'}
for t in D:
    if not t.get('en'):t['en']=next((v for k,v in TIT.items() if k in t['jp']),'')
for t in D:
    if t['en']=='JUJUTSU KAISEN Season 2':t['en']='Jujutsu Kaisen'
JAPAN=lambda p:24<p[2]<46 and 122.9<p[3]<146.2 and not(p[2]>33.2 and p[3]<129) 
JUNK=re.compile('封面|补截图|海报|截图|圣地巡礼图|test|イラスト|ポスター|未確定|不明')
for t in D:t['pts']=[p for p in t['pts'] if JAPAN(p) and not JUNK.search(p[1])]
D[:]=[t for t in D if t['pts']]
GEN=set(v for v in N.V.values() if v)|{'Park Bench'}
gen=lambda x:x in GEN and x not in N.B.values()
memo={};P=[]
for t in D:
    for p in t['pts']:
        k=p[1];memo.setdefault(k,N.name(k));P.append((t,p,memo[k]))
# good names become landmarks for their unnamed neighbours
GOOD=re.compile(r'(Station|Shrine|Temple|Park|Bridge|Castle|Museum|Aquarium|Tower|Beach|School|University|Library|Lake|Market|Building|Crossing|Exit)$')
grid=collections.defaultdict(list)
for t,p,x in P:
    if x and GOOD.search(x) and not gen(x) and not re.match('Near|Around|In front|View|Next|Behind|Inside|Toward|Under|Opposite|Across|Along|Outside|Past|Corner|On ',x) and len(x)<30:
        grid[(int(p[2]*50),int(p[3]*50))].append((p[2],p[3],re.sub(r' (North|South|East|West|Central|New South) Exit$','',x),x.endswith('Station')))
def near(p,lim=1.2):
    b=None;bd=lim;a,o=int(p[2]*50),int(p[3]*50)
    for i in(-1,0,1):
        for j in(-1,0,1):
            for la,lo,x,s in grid[(a+i,o+j)]:
                d=math.hypot((la-p[2])*111,(lo-p[3])*91)*(1 if s else 1.8)
                if d<bd:bd=d;b=x
    return b,bd
st=collections.Counter();out=[]
for t,p,x in P:
    if not x or gen(x):
        q,d=near(p)
        if x and q:y=(x+' at '+q if x.endswith(('Exit','Gate','Platform')) else x+' near '+q) if not x.endswith(q) else x
        elif q:y='Near '+q
        else:y=x or ''
        st['generic' if x else 'unnamed',bool(q)]+=1
        x=y
    p[:]=[p[0],p[1].replace('\u200b','').strip()[:40],round(p[2],4),round(p[3],4),p[4] if p[4] else 0,p[5] if len(p)>5 else 0,(p[6] if len(p)>6 else '')[:28],x,3]
    st['empty' if not x else 'ok']+=1
S=[{'id':t['id'],'jp':t['jp'],'en':t.get('en') or '','color':t['color'],'total':t['total'],'pop':t.get('pop',0),'pts':t['pts']} for t in D if t['pts']]
json.dump(S,open('../places.json','w'),ensure_ascii=False,separators=(',',':'))
import os,gzip
print(st,len(S),sum(len(t['pts']) for t in S),os.path.getsize('../places.json'),len(gzip.compress(open('../places.json','rb').read())))
print('no english title:',[t['jp'] for t in S if not t['en']])
