import os
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
SRC='/usr/share/fonts/truetype/google-fonts/ofl/dmsans/DMSans[opsz,wght].ttf'
os.makedirs('btfontbeja',exist_ok=True)
FL={400:9,500:10,700:12}; RUN=105
for wght,style in [(400,'Regular'),(500,'Medium'),(700,'Bold')]:
    f=instancer.instantiateVariableFont(TTFont(SRC),{'wght':wght,'opsz':16})
    glyf=f['glyf']; upm=f['head'].unitsPerEm; os2=f['OS/2']
    k=upm/1000; levels=[0,os2.sxHeight,os2.sCapHeight,f['hhea'].ascent and None]
    bm=glyf[f.getBestCmap()[ord('l')]]; asc=bm.yMax; desc=glyf[f.getBestCmap()[ord('p')]].yMin
    levels=[0,os2.sxHeight,os2.sCapHeight,asc,desc]
    maxw=(wght*0.2+40)*k; count=0
    letters={n for c,n in f.getBestCmap().items() if chr(c).isalpha() and c<0x250}
    for name in letters:
        g=glyf[name]
        if g.isComposite() or g.numberOfContours<=0: continue
        pts=list(g.coordinates); fl=list(g.flags); ends=g.endPtsOfContours
        newp=[];newf=[];newe=[];s=0;changed=False
        for e in ends:
            c=pts[s:e+1]; cf=fl[s:e+1]; n=len(c); before={}; after={}; move={}
            for i in range(n):
                j=(i+1)%n; a,b=c[i],c[j]
                if not(cf[i]&1 and cf[j]&1 and a[1]==b[1]): continue
                if min(abs(a[1]-l) for l in levels)>3 or not 30*k<abs(a[0]-b[0])<=maxw: continue
                for end,other,nb,store in [(i,j,(i-1)%n,before),(j,i,(j+1)%n,after)]:
                    p,q=c[end],c[nb]
                    if cf[nb]&1 and abs(p[0]-q[0])<=1 and abs(p[1]-q[1])>RUN*k*1.5:
                        sy=1 if q[1]>p[1] else -1; out=1 if p[0]>c[other][0] else -1
                        store[end]=[((p[0],p[1]+sy*round(RUN*k)),1),((p[0],p[1]+sy*round(RUN*k*.4)),0)]
                        if store is after: store[end].reverse()
                        move[end]=(p[0]+out*round(FL[wght]*k),p[1]); changed=True; count+=1
            for i in range(n):
                for p,x in before.get(i,[]): newp.append(p);newf.append(x)
                newp.append(move.get(i,c[i]));newf.append(cf[i])
                for p,x in after.get(i,[]): newp.append(p);newf.append(x)
            newe.append(len(newp)-1); s=e+1
        if changed:
            g.coordinates=GlyphCoordinates(newp); g.flags=bytearray(newf); g.endPtsOfContours=newe
            g.program.fromBytecode(b''); g.recalcBounds(glyf)
    for a in [n for n in f.getGlyphOrder() if n.endswith(('.ss06','.ss07'))]:
        b=a.rsplit('.',1)[0]; glyf[b]=glyf[a]; f['hmtx'][b]=f['hmtx'][a]
    f['head'].fontRevision=1.0
    nm=f['name']; nm.setName('Version 1.000',5,3,1,0x409); old=nm.getDebugName(0)
    nm.names=[r for r in nm.names if r.nameID not in (1,2,3,4,6,16,17,25)]
    for i,v in {0:old+' | Modifications (c) 2026 Ahmed Taboubi / BT.',1:'btfontbeja' if style!='Medium' else 'btfontbeja Medium',
        2:style if style!='Medium' else 'Regular',3:'btfontbeja-%s-1.0'%style,4:'btfontbeja '+style,6:'btfontbeja-'+style,16:'btfontbeja',17:style}.items():
        nm.setName(v,i,3,1,0x409)
    os2.usWeightClass=wght
    os2.fsSelection=(os2.fsSelection&~0x61)|(0x20 if style=='Bold' else 0x40 if style=='Regular' else 0)
    f['head'].macStyle=1 if style=='Bold' else 0
    if 'STAT' in f: del f['STAT']
    f.save(f'btfontbeja/btfontbeja-{style}.ttf')
    f.flavor='woff'; f.save(f'btfontbeja/btfontbeja-{style}.woff')
    print(style,'flared ends',count, old)
