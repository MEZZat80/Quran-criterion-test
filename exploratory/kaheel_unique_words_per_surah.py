import json,re,random,sys,collections,glob
C='/home/claude/corpora/'
q=json.load(open(C+'quran-json/data/tanzil/simple-clean.json'))
def norm(w):
    w=re.sub('[ً-ْٰـ]','',w)
    w=re.sub('[إأآٱ]','ا',w); return w
surahs=[]
for s in sorted(q,key=int):
    v=q[s]; ayat=v.values() if isinstance(v,dict) else v
    toks=[norm(t) for a in ayat for t in (a['text'] if isinstance(a,dict) else a).split()]
    if s not in ('1','9') and toks[:4]==['بسم','الله','الرحمن','الرحيم']: toks=toks[4:]
    surahs.append(toks)
# bismillah prefix in tanzil simple-clean? check
print('surah1 first',surahs[0][:5],'surah2 first',surahs[1][:5])
def stats(chunks):
    cnt=collections.Counter()
    for ch in chunks:
        for w in set(ch): cnt[w]+=1
    uniq=[sum(1 for w in set(ch) if cnt[w]==1) for ch in chunks]
    return uniq
qu=stats(surahs)
sizes=[len(s) for s in surahs]
print('Quran words',sum(sizes),'types',len(set(w for s in surahs for w in s)))
print('Quran: surahs with >=1 unique form:',sum(u>0 for u in qu),'/114; min',min(qu),'at surah',qu.index(min(qu))+1)
print('last 4 surahs unique counts (falaq..nas?):',qu[110:114],' kawthar(108):',qu[107])
def load_text(paths):
    txt=''
    for p in paths:
        t=open(p,encoding='utf-8',errors='ignore').read()
        t=t.split('#META#Header#End#')[-1]
        txt+=' '+t
    toks=[norm(w) for w in re.findall('[ء-يٱً-ْٰ]+',txt)]
    return [w for w in toks if len(w)>0]
def control(name,toks,trials=200):
    need=sum(sizes)
    res=[]
    rnd=random.Random(20261201)
    for t in range(trials):
        f=min(1.0,len(toks)/need); sz=[max(1,round(s*f)) for s in sizes]; n=sum(sz)
        start=rnd.randrange(0,max(1,len(toks)-n+1))
        seg=toks[start:start+n]
        chunks=[];i=0
        for s in sz: chunks.append(seg[i:i+s]); i+=s
        u=stats(chunks); res.append(sum(x>0 for x in u))
    print(name,'scale',round(min(1,len(toks)/need),3),'P(all 114)=',sum(r==114 for r in res)/len(res),'tokens',len(toks),'chunks with >=1 unique form: min',min(res),'median',sorted(res)[len(res)//2],'max',max(res),'/114')
nahj=load_text([C+'0425AH/data/0406SharifRadi/0406SharifRadi.NahjBalagha/0406SharifRadi.NahjBalagha.Shia20200618-ara1.mARkdown'])
control('Nahj al-Balagha',nahj,200)
jah=[p for p in glob.glob(C+'0025AH/data/*/*/*-ara1*') if 'AbuTalib' not in p]
jt=load_text(jah); control('Jahili poetry (pooled, '+str(len(jah))+' files)',jt,300)
