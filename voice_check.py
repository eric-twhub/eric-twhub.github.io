#!/usr/bin/env python3
"""檢查站上文字的 AI 腔。只讀檔、只出報告，不改任何頁面。

用法：python3 -I voice_check.py <網站資料夾> [--traffic 流量.tsv] [--out 報告.md] [--json 明細.json]
      python3 -I voice_check.py <git 倉庫> --new   只看還沒提交的頁裡新增的句子（CI 用，只提醒，一律正常結束）
只看 Google 會收錄的中文頁：noindex、轉址頁與 /en/ 跳過；選單、頁尾、廣告區塊、程式碼不算。
同一句出現在 5 頁以上算「共用句」，只列一次，改一處就全站生效。
"""
import argparse, collections, json, os, re, subprocess, sys
from html.parser import HTMLParser

# (類別, 重量, 規則)。重量 3＝幾乎一定要改，2＝多半要改，1＝要看上下文
RULES = [
 ('空泛開頭', 3, r'快節奏的|你是否(?:曾|也)|大家一定不陌生|讓我們(?:一起|來)|一起來看看|在這個.{0,8}時代'),
 ('套話結尾', 3, r'總而言之|綜上所述|總的來說|希望(?:這篇|本文|這頁|以上).{0,8}(?:幫助|幫上)|(?:趕快|趕緊|快)收藏|不看後悔|千萬別錯過|不容錯過'),
 ('浮誇形容', 3, r'絕美|必訪|必去|極致|無與倫比|一站式|全方位|深度探索|沉浸式|賦能|宛如|仙境|夢幻般|無可比擬|令人(?:驚嘆|難忘|屏息)'),
 ('浮誇形容', 2, r'完美|打造|旅程|解鎖|輕鬆(?:抵達|搞定|享受|入手)|盡情(?:享受|享用)|絕佳'),
 ('固定句型', 2, r'不僅.{1,24}(?:更|還|也)|不只是.{1,20}(?:更是|也是|還是)|不單(?:單)?是|無論(?:是|你)?.{1,24}(?:還是|或是|都)|值得(?:一提|注意)的是|需要注意的是|要注意的是'),
 ('沒有資訊的形容', 2, r'(?:非常|十分|相當|很|超級?)(?:方便|便利|實惠|划算|豐富|多元|受歡迎|熱門|值得)'),
 ('中國用語', 3, r'視頻|性價比|打卡|攻略大全|小夥伴|親測|種草|拔草|寶藏|網紅店|地鐵口|質量|屏幕|默認|軟件|信息|網絡|便利店|酒店式|立減'),
 ('誘餌互動', 3, r'留言\s*[+＋]\s*1|快分享|分享給(?:你的)?(?:朋友|親友)|轉發給'),
 ('破折號', 2, r'——|\S\s*—\s*\S'),
 # 聯盟與廣告標示（本站沒有分潤、可能獲得分潤）是必要揭露，不算
 ('講網站自己', 1, r'本站(?:沒有(?!分潤|合作|販售)|沒(?!有)|查不到|抓不到|只|還沒|未|目前)|(?:這一頁|本頁|這頁)(?:只|沒有(?!分潤)|把|幫|一起)'),
 ('查證聲明', 1, r'查不到的就說查不到|是兩件事|不代表(?:一定)?(?:沒有|沒這|不能|不行)|不一定跟上|可能有疏漏|照實寫|逐(?:一|項|家|店|頁)(?:查|核對|抄|對過)'),
]
RULES = [(a, b, re.compile(c)) for a, b, c in RULES]
# 官方名稱與詞的本義：整段比對，命中就不算
ALLOW = [r'完美行', r'極致(?:無限|御璽|世界|之秋|商務|卡)[^，。]{0,4}', r'奇岩遊仙境', r'旅程(?:取消|更改|延誤|縮短)', r'全方位眺望', r'來店打卡', r'打卡、任務', r'5G網絡|原生網絡', r'(?:手機|SIM|網路|門號|帳號|機器|門鎖|車門).{0,8}解鎖', r'解鎖.{0,6}(?:手機|SIM|車|門)', r'打卡制', r'信息學']
ALLOW = [re.compile(x) for x in ALLOW]
EMOJI = re.compile(r'^\s*[\U0001F300-\U0001FAFF☀-➿⭐⬆]')
BLOCK = {'p','li','h1','h2','h3','h4','td','th','dt','dd','figcaption','summary','div','section','tr','ul','ol','table','article','aside','details','blockquote','br'}
VOID = {'br','img','input','meta','link','hr','source','wbr','col','area','base','embed','track'}
SKIP_TAG = {'script','style','svg','nav','footer','template','noscript','select','button','iframe'}
SKIP_CLS = re.compile(r'^(?:ad[a-z]*|ag[ita]|crumb|foot|ft|srch|burger|toc|atoc)$')

class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True)
        s.st=[]; s.out=[]; s.buf=''; s.bold=0; s.title=''; s.desc=''; s.n=collections.Counter(); s.kind='p'
    def flush(s):
        t=re.sub(r'\s+',' ',s.buf).strip(); s.buf=''
        if t: s.out.append((s.kind,t))
    def skip(s): return any(x[1] for x in s.st)
    def handle_starttag(s,t,a):
        a=dict(a)
        if t=='meta' and a.get('name')=='description': s.desc=a.get('content') or ''
        if t in BLOCK: s.flush()
        if t in VOID: return
        sk = t in SKIP_TAG or any(SKIP_CLS.match(c) for c in (a.get('class') or '').split())
        s.st.append((t,sk))
        if not s.skip():
            if t in ('p','li','h2','h3','table','details'): s.n[t]+=1
            if t in ('p','li','h1','h2','h3','h4','td','th','summary','figcaption'): s.kind=t
    def handle_endtag(s,t):
        if t in BLOCK: s.flush()
        for i in range(len(s.st)-1,-1,-1):
            if s.st[i][0]==t: del s.st[i:]; break
        if t in ('li','td','th','h2','h3','summary'): s.kind='p'
    def handle_data(s,d):
        if any(x[0]=='title' for x in s.st): s.title+=d; return
        if s.skip() or any(x[0]=='head' for x in s.st): return
        s.buf+=d
        if any(x[0] in ('b','strong','mark') for x in s.st): s.bold+=len(d.strip())

def parse(url,h):
    """回傳 (頁面內容, 跳過原因)，其中一個是 None。"""
    if url.startswith('/en/'): return None,'英文'
    if re.search(r'<meta[^>]+robots[^>]+noindex',h): return None,'noindex'
    if re.search(r'http-equiv="?refresh',h,re.I): return None,'轉址'
    p=P(); p.feed(h); p.flush()
    segs=[('標題',p.title.strip()),('搜尋說明',p.desc.strip())]+p.out
    return dict(segs=[x for x in segs if x[1]],n=p.n,bold=p.bold,chars=sum(len(t) for _,t in p.out)),None

def load(root):
    pages={}; skipped=collections.Counter()
    for dp,dn,fn in os.walk(root):
        dn[:]=[d for d in dn if not d.startswith('.') and d not in ('node_modules','cards')]
        if 'index.html' not in fn: continue
        rel=os.path.relpath(dp,root); url='/' if rel=='.' else '/'+rel.replace(os.sep,'/')+'/'
        h=open(os.path.join(dp,'index.html'),encoding='utf-8',errors='replace').read()
        pg,why=parse(url,h)
        if why: skipped[why]+=1
        else: pages[url]=pg
    return pages,skipped

def hits(t):
    r=[]
    for cat,w,rx in RULES:
        for m in rx.finditer(t):
            if any(a.start()<=m.start() and m.end()<=a.end() for x in ALLOW for a in x.finditer(t)): continue
            q=t.rfind('「',0,m.start()); quoted=q>=0 and t.find('」',q)>=m.end()
            r.append((cat,w,m.group(),quoted,m.start()))
    return r

def ctx(t,i,n=34):
    a=max(0,i-n); b=min(len(t),i+n+8); return ('…' if a else '')+t[a:b]+('…' if b<len(t) else '')

# 新增句子的重量加起來到這個數才跳提醒（約兩句幾乎一定要改的）；一頁多出這麼多「沒寫」也提醒
WARN_SCORE, WARN_BLANK = 6, 10

def norm(t):
    """票價、日期每天變，圖示也會換，這些不同不算新句子。"""
    return re.sub(r'[\d,.:/\-–～]+','#',re.sub(r'[^\w，。；：、？！「」（）#,.:/\-–～—]','',t))

def git(root,*args,**kw):
    return subprocess.run(['git','-C',root,'-c','core.quotepath=off',*args],check=True,capture_output=True,**kw).stdout

def check_new(root):
    fs=(git(root,'diff','--name-only','-z','--diff-filter=AMR','HEAD')+git(root,'ls-files','-z','--others','--exclude-standard')).decode().split('\0')
    fs=sorted({f for f in fs if f.rsplit('/',1)[-1]=='index.html' and not f.startswith(('.','cards/'))})
    raw=git(root,'cat-file','--batch',input=''.join(f'HEAD:{f}\n' for f in fs).encode()) if fs else b''
    old={}; i=0
    for f in fs:
        j=raw.index(b'\n',i); head=raw[i:j]; i=j+1
        if head.endswith(b' missing'): continue
        n=int(head.split()[-1]); old[f]=raw[i:i+n].decode('utf-8','replace'); i+=n+1
    pg={}; known=set(); blank={}
    for f in fs:
        u='/'+f[:-len('index.html')]
        pg[u]=parse(u,open(os.path.join(root,f),encoding='utf-8',errors='replace').read())[0]
        o=parse(u,old[f])[0] if f in old else None
        if o: known|={norm(t) for _,t in o['segs']}
        if pg[u]: blank[u]=sum(t.count('沒寫') for _,t in pg[u]['segs'])-(sum(t.count('沒寫') for _,t in o['segs']) if o else 0)
    found={}
    for u,p in pg.items():
        for k,t in (p['segs'] if p else []):
            if norm(t) in known: continue
            for cat,w,m,q,pos in hits(t):
                if not q: found.setdefault((norm(ctx(t,pos,12)),cat,m),dict(w=w,cat=cat,m=m,text=ctx(t,pos),pages=set()))['pages'].add(u)
    hs=sorted(found.values(),key=lambda h:-h['w']); score=sum(h['w'] for h in hs)
    many=[(n,u) for u,n in blank.items() if n>=WARN_BLANK]
    L=[f'文字檢查：{len(fs)} 頁有變動，新增的句子命中 {len(hs)} 處，分數 {score}（{WARN_SCORE} 分以上提醒）']
    L+=[f"- {h['cat']}「{h['m']}」：{h['text']}（{sorted(h['pages'])[0]}"+(f" 等 {len(h['pages'])} 頁" if len(h['pages'])>1 else '')+'）' for h in hs[:40]]
    L+=[f'- 「沒寫」多了 {n} 次：{u}' for n,u in sorted(many,reverse=True)[:15]]
    print('\n'.join(L))
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'],'a',encoding='utf-8') as f: f.write('\n'.join(L[:1]+['']+L[1:])+'\n')
    if score>=WARN_SCORE or many:
        print(f'::warning title=文字有 AI 腔::新增的句子命中 {len(hs)} 處、{len(many)} 頁「沒寫」變多，清單在這次執行的摘要。只是提醒，不影響更新。')

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('root'); ap.add_argument('--traffic'); ap.add_argument('--out'); ap.add_argument('--json'); ap.add_argument('--new',action='store_true')
    a=ap.parse_args()
    if a.new: return check_new(a.root)
    pages,sk=load(a.root)
    if not pages: sys.exit('沒有找到可檢查的頁面')
    tr={}
    if a.traffic:
        for l in open(a.traffic,encoding='utf-8'):
            if l.startswith('/'): u,c,i=l.split('\t'); tr[u]=(int(c),int(i))
    seen=collections.defaultdict(set)
    for u,p in pages.items():
        for _,t in p['segs']: seen[t].add(u)
    shared=[]; rows=[]; done=set()
    for u,p in pages.items():
        hs=[]
        for k,t in p['segs']:
            for cat,w,m,q,pos in hits(t):
                rec=dict(where=k,cat=cat,w=w,m=m,quoted=q,text=ctx(t,pos))
                if len(seen[t])>=5:
                    if (t,cat,m) not in done: done.add((t,cat,m)); shared.append(dict(rec,pages=len(seen[t]),eg=sorted(seen[t])[0]))
                else: hs.append(rec)
        # 標題與搜尋說明和內文常是同一句，同樣的命中只算一次
        uq=[];s2=set()
        for h in hs:
            key=(h['cat'],h['m'],h['text'][:20])
            if key not in s2: s2.add(key); uq.append(h)
        c,i=tr.get(u,(0,0)); ch=max(p['chars'],1)
        li=sum(len(t) for k,t in p['segs'] if k=='li')
        rows.append(dict(url=u,clicks=c,imp=i,chars=ch,score=sum(h['w'] for h in uq if not h['quoted']),hits=uq,
            bold=p['bold']/ch,li=li/ch,head=(p['n']['h2']+p['n']['h3'])/ch*1000,
            emoji=sum(1 for k,t in p['segs'] if EMOJI.match(t))))
    # 重要程度：首頁最前，再看點擊、曝光，最後看命中分數
    rows.sort(key=lambda r:(r['url']!='/',-r['clicks'],-r['imp'],-r['score']))
    shared.sort(key=lambda s:(-s['w'],-s['pages']))
    res=dict(pages=len(pages),skipped=sk,shared=shared,rows=rows)
    if a.json: json.dump(res,open(a.json,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    cats=collections.Counter(); pc=collections.defaultdict(set)
    for r in rows:
        for h in r['hits']:
            if not h['quoted']: cats[h['cat']]+=1; pc[h['cat']].add(r['url'])
    L=[f'檢查 {len(pages)} 頁（跳過：'+'、'.join(f'{k} {v}' for k,v in sk.items())+'）','','| 類別 | 命中 | 頁數 |','|---|---|---|']
    L+=[f'| {k} | {v} | {len(pc[k])} |' for k,v in cats.most_common()]
    L+=['','## 共用句（改一處，全部頁面生效）','']+[f"- {s['pages']} 頁｜{s['cat']}「{s['m']}」：{s['text']}（例 {s['eg']}）" for s in shared]
    nw=sorted(((sum(t.count('沒寫') for _,t in pages[r['url']]['segs']),r['url']) for r in rows),reverse=True)
    L+=['','## 「沒寫」出現最多的頁','']+[f'- {n} 次 {u}' for n,u in nw[:15] if n]
    L+=['','## 各頁命中（首頁、流量高的在前）','']
    for r in rows:
        hs=[h for h in r['hits'] if not h['quoted']]
        if not hs: continue
        L.append(f"### {r['url']}（點擊 {r['clicks']}、曝光 {r['imp']}、分數 {r['score']}）")
        L+=[f"- {h['cat']}「{h['m']}」：{h['text']}" for h in hs]+['']
    t='\n'.join(L)
    if a.out: open(a.out,'w',encoding='utf-8').write(t+'\n')
    else: print(t)

if __name__=='__main__': main()
