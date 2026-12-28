import fitz,re,json
S={1040:15,1042:13,1277:13,1300:17,1303:13,1307:20,1319:13,1321:11,1327:11,1329:11,1342:11,1344:10,1349:13,1402:19,1431:7,1435:13,1503:16,1505:9,424:8,432:9,441:9,443:8,50:8,514:9,52:19,54:9,572:11,635:9,637:9,639:9,641:9,644:9,646:16,69:9,71:7,74:6,874:7,876:8,878:7,880:12,882:11,884:10,886:13,888:9,890:11,892:11,895:11,897:11,899:11,901:11,905:15}
pag=json.load(open('pag.json'))
S[1283]=next(n for n,t,a in pag['1283'] if n>22 and re.search('Jonathan Harker',t[:200]))
F={}
for k,s in S.items():
    d=fitz.open(f'pdf/{k}_int.pdf');P=[];
    for q in (s,s+1,s+2):
        L=[]
        for b in d[q-1].get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                t=''.join(('*'+x['text'].strip()+'*' if x['flags']&2 and x['text'].strip() else x['text']) for x in l['spans'])
                if t.strip() and not re.fullmatch(r'\s*\d+\s*',t):L.append((l['bbox'][1],l['bbox'][0],l['bbox'][2],l['bbox'][3],t))
        L.sort(key=lambda v:(round(v[3]/4),v[1]))
        R=max(l[2] for l in L)if L else 0
        py=None;px=0
        for y0,x0,x1,y1,t in L:
            new= py is None and (not P or q==s) or (py is not None and (y1-py>17.8 or px<R-25))
            if py is None and P and q!=s: new = prevend
            if py is not None and abs(y1-py)<3: P[-1]+=t
            elif new or not P:P.append(t)
            else:P[-1]=P[-1][:-1]+t.lstrip() if re.search(r'[a-záéíóúñü][-\u00ad]$',P[-1].rstrip()) and (P.__setitem__(-1,P[-1].rstrip()) or True) else P[-1].rstrip()+' '+t.lstrip()
            py=y1;px=x1
        prevend= px<R-25
        if sum(len(x.split()) for x in P)>330:break
    F[k]=[re.sub(r'\s+',' ',x.replace('**','')).strip() for x in P]
json.dump(F,open('frag.json','w'),ensure_ascii=False)
for k,P in F.items():
    print('##',k,S[k]);n=0
    for i,x in enumerate(P):
        w=x.split();print(f'  [{i}]',' '.join(w[:max(20,240-n)]));n+=len(w)
        if n>210:break
