"""King Gorath for the last level of the ogres: the biggest figure of the chapter, in two forms.
king = the concept art, cut larger than before, with a green face, a red cape and a crown of real gold.
king_burning = his second form: the armour above the belt is gone, golden life burns out of the cracks in his skin.
Usage: python build_king.py [show]      writes Game/assets/characters/enemies/king and king_burning"""
from paths import *
import sys, pickle, math
from px import *
from build_warden import H_, R_
B16=16; GRN=R_('24403c','3d6148','608650','8bac62','bccc8c'); ARM=R_('221c36','3b3353','5b5272','857a98','b5aac0','ece4ea'); RED=R_('401b34','6a2844','983e52','c06264'); GOLD=R_('8a5230','cf8f3c','ffcf6a','fff3bc'); DRK=R_('1b1a2c','2b3340','3f5450','5e7a62','8ba47c'); LEG=R_('1f1a30','342c48','544a66','7a7088'); FIR=R_('b8501e','ff9a2c','ffd95c','fffbe0')
def grid(D,n,k=16):
    import build_ogres as B
    i,m,rgb,L=B.simplify(n,k); P=type('P',(),dict(rgb=rgb,L=L)); return down(i.astype(np.int32),m,B16,P,.46)
def kinds(a):
    c=a[...,:3].astype(int); on=a[...,3]>0; r,g,b=c[...,0],c[...,1],c[...,2]; L=lab(a[...,:3])[...,0]; olive=on&(g>=b+8)&(r-g<34); gold=on&(r-b>55)&(L>50); return on,olive&~gold,gold,L
def put(a,m,R,t,L):
    for k,col in enumerate(R): a[m&(np.digitize(L,t)==k)]=(*col,255)
FACE=('BBBBBBBB','BB3223BB','1EB22BE1','12233221','13244231','1T3223T1','1TMMMMT1','1TM11MT1','12333321','.122221.'); SIDE=('BBBBB.','1BBBB.','12BE1.','122331','123342','122TT.','12MTM.','123T2.','.1221.')
def face(a,v,burn):
    """the head, set by hand: heavy brow, small tired eyes, tusks. In the second form the eyes and the mouth burn"""
    if v=='up': return
    G=DRK if burn else GRN; C={**{str(i):G[i] for i in range(len(G))},'B':H_('16121f'),'E':FIR[3] if burn else GOLD[2],'T':H_('fff3dc'),'M':FIR[1] if burn else H_('16121f')}
    X,Y=({'down':(30,9),'right':(24,8)} if burn else {'down':(28,8),'right':(22,8)})[v]
    for y,r in enumerate(FACE if v=='down' else SIDE):
        for x,c in enumerate(r):
            if c!='.' and X+x<a.shape[1]: a[Y+y,X+x]=(*C[c],255)
def king(a,v):
    a=a.copy(); on,ol,gd,L=kinds(a); h,w=a.shape[:2]; yy=np.mgrid[0:h,0:w][0]; put(a,on&~ol&~gd,ARM,(25,39,52,65,79),L); put(a,ol,RED,(34,46,58),L); put(a,gd,GOLD,(52,66,82),L); face_=a.copy(); return a
def cracks(a,v,seed,m,n=9):
    """branching lines of light over a mask, brightest near the heart"""
    r=np.random.RandomState(seed); h,w=a.shape[:2]; cx,cy=w*(.5 if v!='right' else .52),h*.34
    for i in range(n):
        an=2*math.pi*i/n+r.uniform(-.3,.3); x,y=cx+math.cos(an)*2,cy+math.sin(an)*2; Ln=r.randint(int(h*.16),int(h*.40))
        for k in range(Ln):
            X,Y=int(round(x)),int(round(y))
            if 0<=X<w and 0<=Y<h and m[Y,X]:
                a[Y,X]=(*FIR[3 if k<Ln*.22 else 2 if k<Ln*.55 else 1 if k<Ln*.85 else 0],255)
                if k<Ln*.5 and r.rand()<.35 and X+1<w and m[Y,X+1]: a[Y,X+1]=(*FIR[1],255)
            an+=r.uniform(-.75,.75)*.55; x+=math.cos(an); y+=math.sin(an)*.95
    c=((np.mgrid[0:h,0:w][1]-cx)**2+((np.mgrid[0:h,0:w][0]-cy)*1.1)**2)<(h*.028)**2; a[c&m]=(*FIR[3],255)
def burning(a,v):
    a=a.copy(); on,ol,gd,L=kinds(a); h,w=a.shape[:2]; yy,xx=np.mgrid[0:h,0:w]; belt=h*.545; up=yy<belt; arm=on&~ol&~gd; crownz=yy<h*.105
    put(a,arm&up&~crownz,DRK,(24,36,50,66),L); put(a,arm&~up,LEG,(24,38,54),L); arms=arm&~up&((xx<w*.24)|(xx>w*.76)) if v!='right' else arm&~up&(yy<h*.70)&(xx>w*.10)&(xx<w*.95); put(a,arms,DRK,(24,36,50,66),L)
    put(a,ol&up,DRK,(30,40,50,62),L); put(a,ol&~up,RED,(36,48,60),L); put(a,gd&up&~crownz,DRK,(30,42,56,70),L); put(a,gd&~up,GOLD,(52,66,82),L); put(a,on&crownz,FIR,(30,50,68),L)
    m=on&(yy>h*.20)&(yy<h*.86)&~(ol&~up); cracks(a,v,{'down':5,'right':8,'up':11}[v],m,11 if v!='right' else 8)
    r=np.random.RandomState(3)      # drops of the molten crown, burnt edge of the cape
    for x in range(w):
        q=np.where(on[:,x])[0]
        if len(q) and h*.08<q[0]<h*.2 and r.rand()<.3: a[q[0]:q[0]+2,x]=(*FIR[1],255)
    return a
def entry(a):
    m=a[...,3]>0; pal,inv=np.unique(a[m][:,:3],axis=0,return_inverse=True); i=np.zeros(m.shape,np.int32); i[m]=inv.ravel(); up=lambda q:np.repeat(np.repeat(q,B16,0),B16,1); pal=pal.astype(np.uint8); return up(i).astype(np.int32),up(m),pal,to_labc(pal.astype(np.float32))
def scaled(v,f):
    if isinstance(v,(int,float)): return v*f
    if isinstance(v,str): return v
    if isinstance(v,tuple): return tuple(x*f for x in v)
    return [scaled(x,f) for x in v]
def moves(B,burn):
    P,seq,mix,st=B.P,B.seq,B.mix,B.st; g=B.gorath(); m={k:g[k] for k in('idle','walk','combo','leap','land','fissure','roar','spin','hurt','down')}
    if not burn: s=[P(sq=.62,wide=6,hy=h_,L=(12,30,1,1,0),R=(12,30,1,1,0),ha=2) for h_ in(3,3,2,1,1,2)]; m['sit']=(s,s)
    else:
        # both hands over the head, then into the floor: pillars of light; and a blow with the open hand that throws fire
        u=P(L=(158,-24,1.05,1.1,0),R=(158,-24,1.05,1.1,0),by=-4,hy=-3); d=P(L=(0,0,1,1,1),R=(0,0,1,1,1),sq=.6,hy=5,by=2); us=P(N=(170,10,1.05,1.1,0),F=(162,10,1.05,1.1,0),lean=11,by=-4,**st(12,12)); ds=P(N=(58,-10,1.05,1.1,0),F=(66,-10,1.05,1.1,0),lean=-28,sq=.70,bx=6,ha=12)
        m['burst']=(seq(18,{0:P(),3:P(sq=.8,L=(-14,70,1,1,0),R=(-14,70,1,1,0),hy=6),8:u,11:dict(u,by=-7),12:mix(u,d,.6),13:d,15:dict(d,sq=.66),17:P(sq=.94)}),seq(18,{0:P(),3:P(sq=.82,N=(30,80,1,1,0),F=(30,80,1,1,0),lean=-10),8:us,11:dict(us,lean=14),12:mix(us,ds,.6),13:ds,15:dict(ds,sq=.76),17:P(sq=.94)}))
        a=P(R=(110,40,1,1,0),L=(24,60,.95,1,0),lean=-9,bx=-5,sq=.92); b=P(R=(-46,8,1.08,1.25,0),L=(50,30,1,1,0),lean=10,bx=5,by=4); a2=P(N=(-96,40,1,1,0),F=(40,70,1,1,0),lean=11,bx=-5,**st(12,14)); b2=P(N=(92,0,1.1,1.25,0),F=(-40,40,1,1,0),lean=-13,bx=10,**st(26,20))
        m['sweep']=(seq(12,{0:P(),4:a,5:a,7:b,9:b,11:P()}),seq(12,{0:P(),4:a2,5:a2,7:b2,9:b2,11:P()}))
    return m
if __name__=='__main__':
    import figs, build_figs as BF
    from rigs import R
    import build_ogres as B
    J0={v:dict(B.J['gorath_'+v]) for v in('down','right','up')}; show=[]
    for name,ht,paint in(('king',168,king),('king_burning',184,burning)):
        f=ht/128; D={}
        for v in('down','right','up'):
            n=f'{name}_{v}'; F=figs.F['gorath_'+v]; figs.F[n]=(F[0],F[1],F[2],ht,F[4],F[5],F[6]); i,mm,p=figs.cut(n); D[n]=(i,mm,p.rgb,p.L); R[n]={k:(x if k in('kind','dir') else scaled(x,f)) for k,x in R['gorath_'+v].items()}; B.J[n]={k:tuple(tuple(c*f for c in q) for q in x) for k,x in J0[v].items() if k in 'LRN'}
        BF.D=D; B.D=D; B.S,CH=8,2; N={}
        for v in('down','right','up'):
            n=f'{name}_{v}'; a=grid(D,n); a=paint(a,v); face(a,v,name!='king'); N[v]=a; show.append(a); D[n]=entry(a)
        if 'show' in sys.argv: continue
        keep=B.simplify; B.D=D; B.simplify=lambda n,k:D[n]; fn=moves(B,name!='king'); pad=(int(60*f),int(56*f)); res=[]; idx=[]; B._f={}
        from multiprocessing import Pool
        jobs=[]
        for d in('down','right','up'):
            for mv,(fr,sd) in fn.items():
                for q in(sd if d=='right' else fr): jobs.append((f'{name}_{d}',16,pad,q)); idx.append((mv,d))
        with Pool(2) as pool: res=pool.map(B.job,jobs,chunksize=8)
        hh=max(r[0].shape[0]-r[2][1] for r in res); up=max(r[2][1] for r in res); hw=max(max(r[2][0],r[0].shape[1]-r[2][0]) for r in res); frames,anch={},{}
        for(key,(im,an,ft,sz)) in zip(idx,res):
            c=np.zeros((int(up+hh)+1,int(hw*2)+4,4),np.uint8); y=int(round(up-ft[1])); x=int(round(hw+1-ft[0])); c[y:y+im.shape[0],x:x+im.shape[1]]=im; frames.setdefault(key,[]).append(c); anch.setdefault(key,[]).append(an)
        B.FALL[name]=11; B.LOOPS=(*B.LOOPS,'sit'); B.FPS['sit']=4; size=(max(r[3][0] for r in res),max(r[3][1] for r in res)); print(B.pack(name,frames,B.LOOPS,B.FPS,anch,(hw+1,up),size,f'{GAME}/assets/characters/enemies/{name}',CH)[:3]); B.simplify=keep
    if show:
        W=np.zeros((210,250,4),np.uint8); W[:]=(86,80,110,255); x=y=2
        for k,a in enumerate(show):
            if k==3: x=2; y=104
            m=a[...,3]>0; W[y:y+a.shape[0],x:x+a.shape[1]][m]=a[m]; x+=a.shape[1]+4
        Image.fromarray(W).resize((1250,1050),0).save('/tmp/wd/king.png')
