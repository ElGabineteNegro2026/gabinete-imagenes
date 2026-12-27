import json,sys,os,fitz,io
sys.path.insert(0,'/home/user/gabinete-imagenes/scripts')
from PIL import Image,ImageOps,ImageChops
from multiprocessing import Pool
OUT='/home/user/gabinete-imagenes/web/fichas/img'
ps={p['id']:p['slug'] for p in json.load(open('/tmp/live/all.json')) if p['id'] not in(624,588)}
def slug(i):
    s=ps[i]
    while len(s)>48: s=s.rsplit('-',1)[0]
    return s
ap={int(k):v for k,v in json.load(open('ap.json')).items()}
S=dict(eval('{'+"1040:15,1042:13,1277:13,1300:17,1303:13,1307:20,1319:13,1321:11,1327:11,1329:11,1342:11,1344:10,1349:13,1402:19,1431:7,1435:13,1503:16,1505:9,424:8,432:9,441:9,443:8,50:8,514:9,52:19,54:9,572:11,635:9,637:9,639:9,641:9,644:9,646:16,69:9,71:7,74:6,874:7,876:8,878:7,880:12,882:11,884:10,886:13,888:9,890:11,892:11,895:11,897:11,899:11,901:11,905:15,1283:35"+'}'))
# (página, 'i' imagen | 'p' página)
L={1402:[(38,'i'),(146,'i')],1349:[(12,'i'),(64,'i')],1435:[(40,'i'),(154,'i')],572:[(10,'i'),(256,'i')],1042:[(11,'p'),(115,'p')],1277:[(292,'p'),(303,'p')],1283:[(51,'i'),(93,'i')],901:[(35,'p'),(249,'p')],905:[(26,'p'),(82,'p')],1040:[(45,'p'),(94,'p')],50:[(30,'i'),(48,'i')],888:[(32,'i'),(82,'i')],886:[(19,'i'),(295,'i')],892:[(10,'i'),(11,'p')],54:[(8,'i'),(9,'p')],639:[(376,'p'),(377,'p')],1307:[(17,'p'),(20,'p')]}
for k,v in json.load(open('otra.json')).items(): L[int(k)]=[tuple(x) for x in v]
def crema(im):
    im=im.convert('L'); return ImageOps.colorize(im,(24,20,16),(245,236,216))
def uno(i):
    import estilo as E
    r={}
    if i!=1503:
        f,l=f'cara/{i}_f.jpg',f'cara/{i}_l.jpg'
        A={1283:('alt/1283b.jpg',True),69:('alt/69.jpg',False),878:('alt/878.jpg',False),1344:('alt/1344.jpg',False),572:('alt/572.jpg',True)}
        if i in A:
            im=Image.open(A[i][0]).convert('RGB');W,H=im.size;d=A[i][1]
            s=H/(10.42 if d else 9.25);w=W/s
            if d: sp=w-13.575;x0=w/2-sp/2;x1=w/2+sp/2;F=(x1,.709,w-.709,9.711);G=(x0,.709,x1,9.711)
            else: sp=w-12.25;x0=6.125;x1=x0+sp;F=(x1,.125,w-.125,9.125);G=(x0,.125,x1,9.125)
            f,l=f'cara/{i}_F.jpg',f'cara/{i}_L.jpg'
            im.crop([round(v*s) for v in F]).save(f,quality=94);im.crop([round(v*s) for v in G]).save(l,quality=94)
            if i==572: Image.open('web/572.img').convert('RGB').save(f,quality=95)
        if i==880: Image.open('web/880.img').convert('RGB').resize((1200,1800)).save('cara/880_F.jpg',quality=95); f='cara/880_F.jpg'
        b=E.libro_3d(f,l,-24,alto=1200);bb=b.getchannel('A').point(lambda v:255 if v>6 else 0).getbbox();b=b.crop(bb)
        b=b.resize((800,round(b.height*800/b.width)),Image.LANCZOS)
        n=slug(i)+'_libro-3d.webp';b.save(f'{OUT}/{n}',quality=84,method=5);r['libro']=[n,*b.size]
        d=fitz.open(f'pdf/{i}_int.pdf');r['lam']=[]
        for pg,m in L.get(i,[(S[i],'p'),(ap.get(i,S[i]),'p')]):
            P=d[pg-1];clip=P.rect
            if m=='i':
                bs=[x for im in P.get_images(full=True) for x in P.get_image_rects(im[0])]
                if bs: clip=max(bs,key=lambda q:q.width*q.height)&P.rect
            z=900/clip.width;px=P.get_pixmap(matrix=fitz.Matrix(z,z),clip=clip)
            im=Image.frombytes('RGB',(px.width,px.height),px.samples)
            if m=='p': im=crema(im)
            n=f"{slug(i)}_pagina-{pg}.webp" if m=='p' else f"{slug(i)}_lamina-{pg}.webp"
            im.save(f'{OUT}/{n}',quality=80,method=5);r['lam'].append([n,*im.size,m,pg])
    return i,r
if __name__=='__main__':
    ids=[int(a) for a in sys.argv[1:]] or list(ps)
    with Pool(4) as p: R=dict(p.imap_unordered(uno,ids))
    o=json.load(open('img.json')) if os.path.exists('img.json') else {}
    o.update({str(k):v for k,v in R.items()});json.dump(o,open('img.json','w'))
